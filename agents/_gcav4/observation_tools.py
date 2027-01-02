"""V4 screenshot and lifecycle observation primitives."""
from __future__ import annotations

from dataclasses import dataclass, field
from io import BytesIO
from typing import Any, Generic, Literal, Mapping, Protocol, Sequence, TypeVar
import numpy as np
from PIL import Image

ToolStatus = Literal["found", "missing", "uncertain", "measured", "error"]
T = TypeVar("T")

class LifecycleDecision(Protocol):
    state: str
    action: Mapping[str, Any] | None
    owns_input: bool
    reason: str
    transition_confirmed: bool
    attempt_id: str | None

class LifecycleController(Protocol):
    def observe(self, image_bytes: bytes, *, elapsed_s: float, observation_id: str | None,
                instructions: str, allowed_keys: Sequence[str], lifecycle_keys: Sequence[str],
                start_keys: Sequence[str], restart_keys: Sequence[str], allow_mouse: bool,
                previous_execution_status: str | None, previous_execution_attempt_id: str | None,
                previous_execution_pending: bool, lifecycle_ocr: Mapping[str, Any] | None = None,
                lifecycle_ocr_observation_id: str | None = None,
                lifecycle_ocr_image_bytes: bytes | None = None) -> LifecycleDecision: ...

@dataclass(frozen=True)
class ScreenshotEvidence:
    image_bytes: bytes
    observation_id: str | None
    screenshot_path: str | None
    timestamp_s: float | None

@dataclass(frozen=True)
class SourceEvidence:
    observation_id: str | None = None
    screenshot_path: str | None = None
    timestamp_s: float | None = None
    related_observation_ids: tuple[str, ...] = ()
    recognition: Mapping[str, Any] | None = None
    regions: tuple[Mapping[str, Any], ...] = ()
    image_size: tuple[int, int] | None = None

@dataclass(frozen=True)
class ToolResult(Generic[T]):
    status: ToolStatus
    measurements: Mapping[str, Any]
    source: SourceEvidence
    uncertainty: tuple[str, ...] = ()
    value: T | None = None

@dataclass(frozen=True)
class StartRestartInput:
    controller: LifecycleController
    source: ScreenshotEvidence
    elapsed_s: float
    instructions: str = ""
    allowed_keys: tuple[str, ...] = ()
    lifecycle_keys: tuple[str, ...] = ()
    start_keys: tuple[str, ...] = ()
    restart_keys: tuple[str, ...] = ()
    allow_mouse: bool = True
    previous_execution_status: str | None = None
    previous_execution_attempt_id: str | None = None
    previous_execution_pending: bool = False
    lifecycle_ocr: Mapping[str, Any] | None = None
    lifecycle_ocr_observation_id: str | None = None
    lifecycle_ocr_image_bytes: bytes | None = None

def _source(evidence: ScreenshotEvidence, *, related: Sequence[str] = ()) -> SourceEvidence:
    return SourceEvidence(evidence.observation_id, evidence.screenshot_path,
        evidence.timestamp_s, tuple(value for value in related if value))

def StartRestart(request: StartRestartInput) -> ToolResult[LifecycleDecision]:
    try:
        result = request.controller.observe(request.source.image_bytes, elapsed_s=request.elapsed_s,
            observation_id=request.source.observation_id, instructions=request.instructions,
            allowed_keys=request.allowed_keys, lifecycle_keys=request.lifecycle_keys,
            start_keys=request.start_keys, restart_keys=request.restart_keys,
            allow_mouse=request.allow_mouse, previous_execution_status=request.previous_execution_status,
            previous_execution_attempt_id=request.previous_execution_attempt_id,
            previous_execution_pending=request.previous_execution_pending, lifecycle_ocr=request.lifecycle_ocr,
            lifecycle_ocr_observation_id=request.lifecycle_ocr_observation_id,
            lifecycle_ocr_image_bytes=request.lifecycle_ocr_image_bytes)
    except Exception as exc:
        reason = f"{type(exc).__name__}: {exc}"
        return ToolResult("error", {"reason": reason}, _source(request.source), (reason,))
    state = str(getattr(result, "state", "unknown"))
    reason = str(getattr(result, "reason", "") or "")
    return ToolResult("uncertain" if state == "unknown" else "found",
        {"state": state, "action": getattr(result, "action", None),
         "owns_input": bool(getattr(result, "owns_input", False)), "reason": reason},
        _source(request.source), ((reason,) if state == "unknown" else ()), result)

@dataclass(frozen=True)
class VisualChangeInput:
    previous: np.ndarray
    current: np.ndarray
    previous_observation_id: str | None = None
    observation_id: str | None = None
    timestamp_s: float | None = None

@dataclass(frozen=True)
class ScreenStabilityInput:
    screenshots: Sequence[Image.Image | ScreenshotEvidence]
    observation_ids: tuple[str, ...] = ()
    similarity_threshold: float = 0.80

@dataclass(frozen=True)
class VisualReferenceInput:
    screenshot: Image.Image
    reference: Image.Image
    source: SourceEvidence = field(default_factory=SourceEvidence)
    localized_threshold: float = 0.94
    global_threshold: float = 0.80
    include_localized: bool = True
    screenshot_thumbnail: np.ndarray | None = None
    reference_thumbnail: np.ndarray | None = None


def visual_reference_thumbnail(image: Image.Image) -> np.ndarray:
    """Prepare the historical 96x60 grayscale comparison image once."""
    return np.asarray(image.convert("L").resize((96, 60), Image.Resampling.BILINEAR),
        dtype=np.uint8)


def visual_reference_metrics(first: np.ndarray, second: np.ndarray
                             ) -> tuple[float, float]:
    """Return global and localized scores equivalent to StartRestart's tile loops."""
    if first.shape != (60, 96) or second.shape != (60, 96):
        return 0.0, 0.0
    difference = np.abs(first.astype(np.int16) - second.astype(np.int16))
    tile_mae = difference.reshape(10, 6, 12, 8).mean(axis=(1, 3)).reshape(-1)
    global_similarity = float(np.count_nonzero(tile_mae <= 10.0) / 120.0)
    tile_similarity = 1.0 - tile_mae / 255.0
    localized_similarity = float(np.partition(tile_similarity, -84)[-84:].mean())
    return global_similarity, localized_similarity

def DetectVisualChange(request: VisualChangeInput) -> ToolResult[None]:
    """Measure the same thumbnail pixel delta used by the CPU explorer."""
    prior = np.asarray(request.previous, dtype=np.float32)
    current = np.asarray(request.current, dtype=np.float32)
    if prior.shape != current.shape or prior.size == 0:
        return ToolResult("uncertain", {}, SourceEvidence(
            observation_id=request.observation_id, timestamp_s=request.timestamp_s,
            related_observation_ids=tuple(value for value in
                (request.previous_observation_id, request.observation_id) if value)),
            ("Visual frames are empty or have different dimensions",))
    if not np.isfinite(prior).all() or not np.isfinite(current).all():
        return ToolResult("uncertain", {}, SourceEvidence(
            observation_id=request.observation_id, timestamp_s=request.timestamp_s,
            related_observation_ids=tuple(value for value in
                (request.previous_observation_id, request.observation_id) if value)),
            ("Visual frames contain non-finite pixel values",))
    delta = np.abs(current - prior)
    return ToolResult("measured", {
        "mean_absolute_pixel_change": float(delta.mean()),
        "changed_fraction": float((delta > 12.0).mean())},
        SourceEvidence(observation_id=request.observation_id,
            timestamp_s=request.timestamp_s,
            related_observation_ids=tuple(value for value in
                (request.previous_observation_id, request.observation_id) if value)))


def DetectScreenStability(request: ScreenStabilityInput) -> ToolResult[None]:
    """Assess consecutive sampled frames using StartRestart's tile similarity."""
    from agents._gcav4.start_restart import _screen_similarity
    frames = tuple(request.screenshots)
    supplied_ids = tuple(request.observation_ids)
    embedded_ids = tuple(frame.observation_id if isinstance(frame, ScreenshotEvidence) else None
        for frame in frames)
    known_embedded = tuple(value for value in embedded_ids if value)
    source_ids = supplied_ids or known_embedded
    source = SourceEvidence(observation_id=(source_ids[-1] if source_ids else None),
        related_observation_ids=source_ids)
    if supplied_ids and (len(supplied_ids) != len(frames) or
            any(not value for value in supplied_ids)):
        return ToolResult("uncertain", {}, source,
            ("Supplied observation identifiers do not correspond one-to-one with screenshots",))
    if supplied_ids and any(embedded and embedded != supplied
            for embedded, supplied in zip(embedded_ids, supplied_ids)):
        return ToolResult("uncertain", {}, source,
            ("Embedded and supplied observation identifiers disagree",))
    if not supplied_ids and known_embedded and len(known_embedded) != len(frames):
        return ToolResult("uncertain", {}, source,
            ("Screenshot observation identifiers are incomplete",))
    if len(set(source_ids)) != len(source_ids):
        return ToolResult("uncertain", {}, source,
            ("Screen stability requires distinct source observations",))
    source_unavailable = bool(frames and not source_ids)
    decoded = []
    try:
        for frame in frames:
            if isinstance(frame, Image.Image):
                decoded.append(frame)
            else:
                with Image.open(BytesIO(frame.image_bytes)) as image:
                    image.load()
                    decoded.append(image.convert("RGB"))
    except Exception as exc:
        reason = f"{type(exc).__name__}: {exc}"
        return ToolResult("error", {"reason": reason}, source, (reason,))
    images = tuple(decoded)
    similarities = tuple(float(_screen_similarity(a, b))
        for a, b in zip(images, images[1:]))
    enough = len(images) >= 2
    stable = enough and all(score >= request.similarity_threshold for score in similarities)
    uncertainty = (() if enough else ("At least two sampled frames are required",))
    if source_unavailable:
        uncertainty += ("Screenshot source observation identifiers are unavailable",)
    return ToolResult("measured" if enough and not source_unavailable else "uncertain", {
        "is_stable": bool(stable), "similarities": similarities,
        "similarity_threshold": float(request.similarity_threshold)}, source, uncertainty)


def MatchVisualReference(request: VisualReferenceInput) -> ToolResult[None]:
    """Compare a frame with a reference using StartRestart's existing metrics."""
    if request.reference.size != request.screenshot.size:
        global_similarity, localized = 0.0, (0.0 if request.include_localized else None)
    else:
        screenshot = (request.screenshot_thumbnail if request.screenshot_thumbnail is not None
            else visual_reference_thumbnail(request.screenshot))
        reference = (request.reference_thumbnail if request.reference_thumbnail is not None
            else visual_reference_thumbnail(request.reference))
        global_similarity, localized_value = visual_reference_metrics(reference, screenshot)
        localized = localized_value if request.include_localized else None
    matched = (global_similarity >= request.global_threshold and
        (localized is None or localized >= request.localized_threshold))
    return ToolResult("found" if matched else "missing", {
        "matches": bool(matched), "similarity": (localized if localized is not None
            else global_similarity),
        "localized_similarity": localized,
        "global_similarity": global_similarity,
        "localized_threshold": float(request.localized_threshold),
        "global_threshold": float(request.global_threshold)}, request.source,
        () if matched else ("Visual reference did not meet the existing match thresholds",))
