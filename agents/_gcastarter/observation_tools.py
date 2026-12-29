"""Typed interfaces for existing GCA Starter screenshot-analysis tools.

The module adapts existing OCR, lifecycle and visual algorithms. It does not
own inference cadence or gameplay input ownership.
"""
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
    def observe(self, image_bytes: bytes, *, elapsed_s: float,
                observation_id: str | None, instructions: str,
                allowed_keys: Sequence[str], lifecycle_keys: Sequence[str],
                start_keys: Sequence[str], restart_keys: Sequence[str], allow_mouse: bool,
                previous_execution_status: str | None, previous_script_id: str | None,
                previous_execution_attempt_id: str | None,
                previous_execution_pending: bool,
                ppocr_lifecycle: Mapping[str, Any] | None = None,
                ppocr_source_observation_id: str | None = None,
                ppocr_source_image_bytes: bytes | None = None) -> LifecycleDecision: ...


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
    objective_indicators: tuple[Mapping[str, Any], ...] = ()


@dataclass(frozen=True)
class ToolResult(Generic[T]):
    status: ToolStatus
    measurements: Mapping[str, Any]
    source: SourceEvidence
    uncertainty: tuple[str, ...] = ()
    value: T | None = None


@dataclass(frozen=True)
class OCRToolInput:
    source: ScreenshotEvidence
    regions: Sequence[Mapping[str, Any]] = ()
    capabilities: Mapping[str, Mapping[str, Any]] = field(default_factory=dict)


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
    previous_script_id: str | None = None
    previous_execution_attempt_id: str | None = None
    previous_execution_pending: bool = False
    ppocr_lifecycle: Mapping[str, Any] | None = None
    ppocr_source_observation_id: str | None = None
    ppocr_source_image_bytes: bytes | None = None
    strategic_recovery_action: Mapping[str, Any] | None = None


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


def _source(evidence: ScreenshotEvidence, *, related: Sequence[str] = ()) -> SourceEvidence:
    return SourceEvidence(evidence.observation_id, evidence.screenshot_path,
        evidence.timestamp_s, tuple(value for value in related if value))


def _capability(request: OCRToolInput, name: str) -> ToolResult[None]:
    capability = request.capabilities.get(name)
    source = _source(request.source)
    if not isinstance(capability, Mapping):
        return ToolResult("uncertain", {}, source,
            (f"{name} OCR result is unavailable",))
    status = str(capability.get("status") or "uncertain")
    if status not in {"found", "missing", "uncertain", "error"}:
        status = "uncertain"
    uncertainty = (() if status == "found" else
        (str(capability.get("reason") or f"{name} result is {status}"),))
    return ToolResult(status, dict(capability), source, uncertainty)


def GetTextRegions(request: OCRToolInput) -> ToolResult[None]:
    """Expose PP-OCR region boxes, text and confidence for one source frame."""
    regions = tuple(dict(region) for region in request.regions
        if isinstance(region, Mapping)) if isinstance(request.regions, Sequence) else ()
    malformed_regions = (not isinstance(request.regions, Sequence)
        or any(not isinstance(region, Mapping) for region in request.regions))
    raw = request.capabilities.get("GetTextRegions", {})
    if not isinstance(raw, Mapping):
        return ToolResult("uncertain", {"count": len(regions), "regions": regions},
            _source(request.source), ("GetTextRegions OCR result is unavailable",))
    status = str(raw.get("status") or ("found" if regions else "uncertain"))
    if status not in {"found", "missing", "uncertain", "error"}:
        status = "uncertain"
    if malformed_regions and status == "found":
        status = "uncertain"
    uncertain = (() if status == "found" else
        (str(raw.get("reason") or ("Malformed text region evidence" if malformed_regions
            else "Text region evidence is unavailable or empty")),))
    return ToolResult(status, {"count": len(regions), "regions": regions},
        _source(request.source), uncertain)


def ReadInstructions(request: OCRToolInput) -> ToolResult[None]:
    """Expose the existing OCR instruction extraction with its source regions."""
    return _capability(request, "ReadInstructions")


def GetScore(request: OCRToolInput) -> ToolResult[None]:
    """Extract a numeric cumulative score, or report None when it is not reliable."""
    result = _capability(request, "GetScore")
    raw_value = result.measurements.get("value")
    score: int | float | None = None
    raw_text = str(raw_value).strip() if raw_value is not None else ""
    decimal_head, decimal_separator, decimal_tail = raw_text.rpartition(".")
    ambiguous_separator = ("," in raw_text or
        (bool(decimal_separator) and decimal_head and decimal_tail.isdigit() and
         len(decimal_tail) == 3))
    if (result.status == "found" and raw_value is not None and
            not isinstance(raw_value, bool) and not ambiguous_separator):
        try:
            parsed = float(raw_text)
            if np.isfinite(parsed):
                score = int(parsed) if parsed.is_integer() else parsed
        except (TypeError, ValueError, OverflowError):
            pass
    status = result.status
    uncertainty = result.uncertainty
    if status == "found" and score is None:
        status = "uncertain"
        uncertainty = ("Score OCR did not produce a reliable numeric value",)
    return ToolResult(status, {**result.measurements, "value": score},
        result.source, uncertainty)


def GetHealth(request: OCRToolInput) -> ToolResult[None]:
    """Expose recognized health/resource indicators and their source regions."""
    return _capability(request, "GetHealth")


def StartRestart(request: StartRestartInput | OCRToolInput) -> ToolResult[LifecycleDecision | None]:
    """Expose OCR shadow evidence or run the stateful lifecycle controller."""
    if isinstance(request, OCRToolInput):
        return _capability(request, "StartRestart")
    result = request.controller.observe(request.source.image_bytes,
        elapsed_s=request.elapsed_s, observation_id=request.source.observation_id,
        instructions=request.instructions, allowed_keys=request.allowed_keys,
        lifecycle_keys=request.lifecycle_keys, start_keys=request.start_keys,
        restart_keys=request.restart_keys, allow_mouse=request.allow_mouse,
        previous_execution_status=request.previous_execution_status,
        previous_script_id=request.previous_script_id,
        previous_execution_attempt_id=request.previous_execution_attempt_id,
        previous_execution_pending=request.previous_execution_pending,
        ppocr_lifecycle=request.ppocr_lifecycle,
        ppocr_source_observation_id=request.ppocr_source_observation_id,
        ppocr_source_image_bytes=request.ppocr_source_image_bytes,
        strategic_recovery_action=request.strategic_recovery_action)
    state = str(getattr(result, "state", "unknown"))
    reason = str(getattr(result, "reason", "") or "")
    status: ToolStatus = "uncertain" if state == "unknown" else "found"
    uncertainty = (reason or "Lifecycle state is unknown",) if state == "unknown" else ()
    return ToolResult(status, {"state": state,
        "action": getattr(result, "action", None),
        "owns_input": bool(getattr(result, "owns_input", False)),
        "reason": reason,
        "transition_confirmed": bool(getattr(result, "transition_confirmed", False)),
        "attempt_id": getattr(result, "attempt_id", None)},
        _source(request.source), uncertainty, result)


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
    from agents._gcastarter.start_restart import _screen_similarity
    frames = tuple(request.screenshots)
    decoded = []
    for frame in frames:
        if isinstance(frame, Image.Image):
            decoded.append(frame)
        else:
            with Image.open(BytesIO(frame.image_bytes)) as image:
                decoded.append(image.convert("RGB"))
    images = tuple(decoded)
    ids = tuple(request.observation_ids) or tuple(frame.observation_id
        for frame in frames if isinstance(frame, ScreenshotEvidence) and frame.observation_id)
    similarities = tuple(float(_screen_similarity(a, b))
        for a, b in zip(images, images[1:]))
    enough = len(images) >= 2
    stable = enough and all(score >= request.similarity_threshold for score in similarities)
    source = SourceEvidence(observation_id=(ids[-1] if ids else None),
        related_observation_ids=ids)
    uncertainty = (() if enough else ("At least two sampled frames are required",))
    return ToolResult("measured" if enough else "uncertain", {
        "is_stable": bool(stable), "similarities": similarities,
        "similarity_threshold": float(request.similarity_threshold)}, source, uncertainty)


def MatchVisualReference(request: VisualReferenceInput) -> ToolResult[None]:
    """Compare a frame with a reference using StartRestart's existing metrics."""
    from agents._gcastarter.start_restart import _localized_similarity, _screen_similarity
    localized = (float(_localized_similarity(request.reference, request.screenshot))
        if request.include_localized else None)
    global_similarity = float(_screen_similarity(request.reference, request.screenshot))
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
