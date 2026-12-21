"""Independent CPU lifecycle recognition and recovery policy for GCA Starter V2.

This module only reads screenshots and public controls.  It returns one native
input proposal at a time; the GGA runtime remains responsible for dispatch and
the shared execution verifier supplies physical confirmation on the next call.
"""
from __future__ import annotations

from dataclasses import dataclass
from concurrent.futures import Future, ThreadPoolExecutor
from io import BytesIO
from pathlib import Path
import re
import shutil
import subprocess
import uuid
from typing import Any, Mapping, Sequence

from PIL import Image, ImageChops, ImageEnhance, ImageOps, ImageStat


SAMPLE_INTERVAL_S = 0.20
SIMILARITY_THRESHOLD = 0.80
SAMPLES_REQUIRED = 3
_OCR_POOL = ThreadPoolExecutor(max_workers=2, thread_name_prefix="gcastarter-start-restart")

_KEY = r"space(?:bar)?|enter|return|escape|esc|[a-z]"
_RESTART_KEY = re.compile(
    rf"\bpress\s+['\"`‘’“”]*({_KEY})['\"`‘’“”]*\s+to\s+(?:restart|play\s+again|start\s+over|try\s+again)\b",
    re.I,
)
_START_KEY = re.compile(
    rf"\bpress\s+['\"`‘’“”]*(any\s+(?:keyboard\s+)?key|{_KEY})['\"`‘’“”]*\s+to\s+(?:start|begin|play)\b",
    re.I,
)
_START_TEXT = re.compile(r"\b(title|start game|new game|play|click to start|press .* to start)\b", re.I)
_RESTART_TEXT = re.compile(r"\b(game over|you died|dead|try again|restart|play again|mission success|level complete|victory)\b", re.I)
_ACTIVE_HUD = re.compile(r"\b(?:score|health|lives?|energy|level|time)\s*[:#]?\s*\d+", re.I)
_BUTTON = re.compile(r"\b(start|begin|play|continue|restart|try again|play again)\b", re.I)


@dataclass(frozen=True, slots=True)
class LifecycleRecognition:
    state: str
    text: str
    button: tuple[float, float] | None = None
    restart_key: str | None = None
    start_key: str | None = None


@dataclass(frozen=True, slots=True)
class StartRestartDecision:
    state: str
    owns_input: bool
    action: Mapping[str, Any] | None = None
    reason: str = ""
    transition_confirmed: bool = False
    attempt_id: str | None = None


class StartRestartEvaluationMonitor:
    """Evaluate lifecycle opportunities directly from screenshots and runtime feedback.

    This monitor owns no actions and never reads the StartRestart controller's
    state. It independently re-recognizes screenshots and correlates visible
    transitions with the prior action's physical execution result.
    """

    def __init__(self, max_opportunities: int = 5,
                 screenshot_directory: Path | None = None):
        self.max_opportunities = max(1, int(max_opportunities))
        self.screenshot_directory = (Path(screenshot_directory)
            if screenshot_directory is not None else None)
        self.opportunities: list[dict[str, Any]] = []
        self.pending: dict[str, Any] | None = None
        self.last_state = "unknown"
        self.false_activations = 0
        self._false_active = False
        self._action_confirmed = False

    def _retain_screenshot(self, image_bytes: bytes, observation_id: str | None) -> str | None:
        if self.screenshot_directory is None:
            return None
        self.screenshot_directory.mkdir(parents=True, exist_ok=True)
        safe_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", str(observation_id or "unknown"))
        path = self.screenshot_directory / f"{safe_id}.png"
        if not path.exists():
            path.write_bytes(image_bytes)
        return str(path)

    @property
    def complete(self) -> bool:
        return len(self.opportunities) >= self.max_opportunities

    def observe(self, image_bytes: bytes, *, elapsed_s: float,
                observation_id: str | None, feature_action: Mapping[str, Any] | None,
                previous_execution_status: str | None,
                previous_execution_record: Mapping[str, Any] | None = None,
                feature_attempt_id: str | None = None,
                previous_execution_attempt_id: str | None = None) -> list[dict[str, Any]]:
        recognition = evaluate_lifecycle_evidence(image_bytes)
        state = recognition.state
        emitted: list[dict[str, Any]] = []
        screenshot_path = (self._retain_screenshot(image_bytes, observation_id)
            if state in {"start", "restart"} or self.pending is not None or
                feature_action is not None else None)
        if self.pending is not None and previous_execution_status and previous_execution_attempt_id:
            matched = next((attempt for attempt in reversed(self.pending["attempts"])
                if attempt.get("attempt_id") == previous_execution_attempt_id), None)
            if matched is not None:
                matched["physical_execution_status"] = previous_execution_status
                if previous_execution_record is not None:
                    matched["execution_record"] = dict(previous_execution_record)
                if previous_execution_status == "completed":
                    self._action_confirmed = True
        if state == "active":
            if feature_action is not None and not self._false_active:
                self.false_activations += 1
                emitted.append({"phase": "false_activation", "state": state,
                    "recognition_text": recognition.text,
                    "action": dict(feature_action),
                    "observation_id": observation_id,
                    "screenshot_path": screenshot_path,
                    "elapsed_s": float(elapsed_s)})
                self._false_active = True
        else:
            self._false_active = False
        if state in {"start", "restart"} and self.pending is None and not self.complete:
            opportunity_id = f"start-restart-{len(self.opportunities) + 1:02d}"
            self.pending = {"opportunity_id": opportunity_id, "kind": state,
                "started_at_s": float(elapsed_s), "source_observation_id": observation_id,
                "source_screenshot_path": screenshot_path,
                "recognition_text": recognition.text, "attempts": []}
            self._action_confirmed = False
            emitted.append({"phase": "opportunity_started", **self.pending})
        if feature_action is not None and self.pending is not None:
            self.pending["attempts"].append({"observation_id": observation_id,
                "screenshot_path": screenshot_path,
                "elapsed_s": float(elapsed_s), "action": dict(feature_action),
                "attempt_id": feature_attempt_id,
                "physical_execution_status": "pending"})
        elif state == "active" and self.pending is not None:
            duration = max(0.0, float(elapsed_s) - float(self.pending["started_at_s"]))
            success = bool(self._action_confirmed)
            record = {**self.pending, "success": success,
                "duration_s": duration,
                "reason": "active transition after confirmed input" if success else
                    "active transition without confirmed recovery input",
                "result_observation_id": observation_id,
                "result_screenshot_path": screenshot_path,
                "result_recognition_text": recognition.text}
            self.opportunities.append(record)
            emitted.append({"phase": "opportunity_evaluated", **record})
            self.pending = None
            self._action_confirmed = False
        self.last_state = state
        return emitted

    def finish(self, *, elapsed_s: float, reason: str = "duration_expired") -> dict[str, Any] | None:
        if self.pending is None or self.complete:
            return None
        record = {**self.pending, "success": False,
            "duration_s": max(0.0, float(elapsed_s) - float(self.pending["started_at_s"])),
            "reason": reason, "result_observation_id": None,
            "result_recognition_text": ""}
        self.opportunities.append(record)
        self.pending = None
        return record


def _normalize_key(value: str) -> str:
    token = value.strip().casefold()
    return {"spacebar": "Space", "space": "Space", "return": "Enter",
            "enter": "Enter", "esc": "Escape", "escape": "Escape"}.get(token, value.strip().lower())


def _ocr(image_bytes: bytes) -> tuple[str, list[tuple[str, tuple[int, int, int, int]]]]:
    executable = shutil.which("tesseract")
    if not executable:
        return "", []
    try:
        image = Image.open(BytesIO(image_bytes)).convert("RGB")
        enhanced = ImageEnhance.Contrast(ImageOps.grayscale(image)).enhance(1.6)
        buffer = BytesIO()
        enhanced.save(buffer, format="PNG")
        result = subprocess.run([executable, "stdin", "stdout", "--psm", "11",
                                 "-c", "tessedit_create_tsv=1"],
            input=buffer.getvalue(), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            timeout=2.0, check=False)
        text: list[str] = []
        boxes: list[tuple[str, tuple[int, int, int, int]]] = []
        lines = result.stdout.decode("utf-8", "replace").splitlines()
        for line in lines[1:]:
            parts = line.split("\t")
            if len(parts) < 12 or not parts[11].strip():
                continue
            token = parts[11].strip()
            text.append(token)
            try:
                left, top, width, height = map(int, parts[6:10])
            except ValueError:
                continue
            boxes.append((token, (left, top, left + width, top + height)))
        return " ".join(text), boxes
    except (OSError, subprocess.SubprocessError, ValueError):
        return "", []


def recognize_lifecycle(image_bytes: bytes) -> LifecycleRecognition:
    """Recognize generic start/terminal cues and localize a visible button."""
    text, boxes = _ocr(bytes(image_bytes))
    restart_match = _RESTART_KEY.search(text)
    start_match = _START_KEY.search(text)
    if _RESTART_TEXT.search(text):
        state = "restart"
    elif _START_TEXT.search(text) or start_match:
        state = "start"
    elif _ACTIVE_HUD.search(text):
        state = "active"
    else:
        state = "unknown"
    button = None
    width, height = Image.open(BytesIO(image_bytes)).size
    for token, box in boxes:
        if _BUTTON.fullmatch(token.strip(".,:;!?()[]{}")):
            button = ((box[0] + box[2]) / (2 * width), (box[1] + box[3]) / (2 * height))
            break
    return LifecycleRecognition(state, text,
        button=button,
        restart_key=_normalize_key(restart_match.group(1)) if restart_match else None,
        start_key=_normalize_key(start_match.group(1)) if start_match and
            start_match.group(1).casefold() != "any key" else None)


def evaluate_lifecycle_evidence(image_bytes: bytes) -> LifecycleRecognition:
    """Independent, conservative assessor used by start/restart evaluation."""
    text, boxes = _ocr(bytes(image_bytes))
    restart = _RESTART_TEXT.search(text)
    start = _START_TEXT.search(text) or _START_KEY.search(text)
    active = _ACTIVE_HUD.search(text)
    state = "restart" if restart else "start" if start else "active" if active else "unknown"
    button = None
    try:
        width, height = Image.open(BytesIO(image_bytes)).size
        for token, box in boxes:
            if _BUTTON.fullmatch(token.strip(".,:;!?()[]{}")):
                button = ((box[0] + box[2]) / (2 * width),
                    (box[1] + box[3]) / (2 * height))
                break
    except (OSError, ValueError):
        pass
    return LifecycleRecognition(state, text, button,
        _normalize_key(restart.group(1)) if restart and restart.lastindex else None,
        None)


def _screen_similarity(first: Image.Image, second: Image.Image) -> float:
    """Historical V2 tile match: fraction of 8x6 tiles within MAE 10."""
    if first.size != second.size:
        return 0.0
    a = ImageOps.grayscale(first).resize((96, 60), Image.Resampling.BILINEAR)
    b = ImageOps.grayscale(second).resize((96, 60), Image.Resampling.BILINEAR)
    matching = total = 0
    for top in range(0, 60, 6):
        for left in range(0, 96, 8):
            crop_a = a.crop((left, top, left + 8, top + 6))
            crop_b = b.crop((left, top, left + 8, top + 6))
            if ImageStat.Stat(ImageChops.difference(crop_a, crop_b)).mean[0] <= 10.0:
                matching += 1
            total += 1
    return matching / total if total else 0.0


class VisualTitleMatcher:
    """Compatibility view of the feature's historical tile similarity rule."""

    TILE_WIDTH = 8
    TILE_HEIGHT = 6
    TILE_MAE_LIMIT = 10.0
    MATCH_FRACTION = SIMILARITY_THRESHOLD

    def __init__(self, reference):
        import numpy as np
        array = np.asarray(reference, dtype=np.uint8)
        self.reference = Image.fromarray(array, mode="L").convert("RGB")

    def similarity(self, image) -> float:
        import numpy as np
        array = np.asarray(image, dtype=np.uint8)
        if array.ndim != 2:
            return 0.0
        candidate = Image.fromarray(array, mode="L").convert("RGB")
        return _screen_similarity(self.reference, candidate)

    def matches(self, image) -> bool:
        return self.similarity(image) >= self.MATCH_FRACTION


class StartRestart:
    """Generic screenshot-driven lifecycle controller with bounded candidate retries."""

    def __init__(self, *, sample_interval_s: float = SAMPLE_INTERVAL_S,
                 similarity_threshold: float = SIMILARITY_THRESHOLD,
                 asynchronous_ocr: bool = False):
        self.sample_interval_s = float(sample_interval_s)
        self.similarity_threshold = float(similarity_threshold)
        self.asynchronous_ocr = bool(asynchronous_ocr)
        self.reset()

    def reset(self) -> None:
        pending = getattr(self, "_ocr_future", None)
        if pending is not None and not pending.done():
            pending.cancel()
        self.state = "unknown"
        self._samples: list[tuple[float, Image.Image]] = []
        self._last_assessment_at: float | None = None
        self._reference_start: Image.Image | None = None
        self._recovery_from: Image.Image | None = None
        self._candidates: list[dict[str, Any]] = []
        self._candidate_index = 0
        self._candidate_failures = 0
        self._awaiting_transition = 0
        self._previous_attempt: dict[str, Any] | None = None
        self._active_confirmations = 0
        self._active_observation_id: str | None = None
        self._last_recognition = LifecycleRecognition("unknown", "")
        self._recovery_started_at: float | None = None
        self.last_successful_script_id: str | None = None
        self.last_successful_action: dict[str, Any] | None = None
        self._last_confirmed_script_id: str | None = None
        self._last_confirmed_action: dict[str, Any] | None = None
        self._ocr_future: Future | None = None
        self._ocr_future_image: Image.Image | None = None
        self._recognized_image: Image.Image | None = None
        self._recognition_cached: LifecycleRecognition | None = None

    def _stable(self, image: Image.Image, elapsed_s: float) -> bool:
        if (self._last_assessment_at is not None and
                elapsed_s - self._last_assessment_at + 1e-9 < self.sample_interval_s):
            return False
        self._last_assessment_at = elapsed_s
        if self._samples and _screen_similarity(self._samples[-1][1], image) >= self.similarity_threshold:
            self._samples.append((elapsed_s, image.copy()))
        else:
            self._samples = [(elapsed_s, image.copy())]
        self._samples = self._samples[-SAMPLES_REQUIRED:]
        return len(self._samples) == SAMPLES_REQUIRED

    @staticmethod
    def _build_candidates(recognition: LifecycleRecognition, *, allowed_keys: Sequence[str],
                    lifecycle_keys: Sequence[str], start_keys: Sequence[str],
                    restart_keys: Sequence[str], allow_mouse: bool,
                    instructions: str,
                    preferred_action: Mapping[str, Any] | None = None) -> list[dict[str, Any]]:
        role = "restart" if recognition.state == "restart" else "start"
        declared = list(restart_keys if role == "restart" else start_keys)
        named = recognition.restart_key if role == "restart" else recognition.start_key
        keys = [named, *declared, *lifecycle_keys]
        if role == "start" and re.search(r"\bany\s+(?:keyboard\s+)?key\b", instructions, re.I):
            keys.extend(allowed_keys)
        elif role == "restart":
            keys.extend(["r", "Space", "Enter"])
        else:
            keys.extend(["Space", "Enter"])
        candidates: list[dict[str, Any]] = []
        # Lifecycle controls may intentionally be absent from ordinary gameplay
        # controls (Off Line declares arrows for play and Space for start).
        permitted = [*allowed_keys, *lifecycle_keys, *start_keys, *restart_keys]
        allowed = {str(value).casefold() for value in permitted if value}
        if role == "restart" and preferred_action is not None:
            preferred_keys = [str(value) for value in preferred_action.get("keys", ()) or ()]
            preferred_buttons = [str(value) for value in preferred_action.get("buttons", ()) or ()]
            if (all(value.casefold() in allowed for value in preferred_keys) and
                    (not preferred_buttons or allow_mouse)):
                preferred = {"keys": preferred_keys, "buttons": preferred_buttons,
                    "wheel": int(preferred_action.get("wheel", 0)),
                    "duration_ms": int(preferred_action.get("duration_ms", 100))}
                if preferred_action.get("mouse_position") is not None:
                    preferred["mouse_position"] = list(preferred_action["mouse_position"])
                candidates.append(preferred)
        for key in keys:
            if not key or str(key).casefold() not in allowed:
                continue
            action = {"keys": [str(key)], "buttons": [], "wheel": 0,
                      "duration_ms": 100}
            if action not in candidates:
                candidates.append(action)
        if allow_mouse and recognition.button is not None:
            candidates.insert(0, {"keys": [], "buttons": ["left"],
                "mouse_position": list(recognition.button), "wheel": 0, "duration_ms": 50})
        return candidates

    def observe(self, image_bytes: bytes, *, elapsed_s: float, observation_id: str | None,
                instructions: str = "", allowed_keys: Sequence[str] = (),
                lifecycle_keys: Sequence[str] = (), start_keys: Sequence[str] = (),
                restart_keys: Sequence[str] = (), allow_mouse: bool = True,
                previous_execution_status: str | None = None,
                previous_script_id: str | None = None,
                previous_execution_pending: bool = False) -> StartRestartDecision:
        """Assess lifecycle and return at most one grounded recovery input."""
        try:
            image = Image.open(BytesIO(image_bytes)).convert("RGB")
        except (OSError, ValueError):
            return StartRestartDecision(self.state, self.state in {"start", "restart"}, reason="invalid screenshot")
        initial = not self._samples
        if initial:
            self._samples = [(float(elapsed_s), image.copy())]
            self._last_assessment_at = float(elapsed_s)
        stable = initial or self._stable(image, float(elapsed_s))
        if not stable:
            return StartRestartDecision(self.state,
                self.state in {"unknown", "start", "restart"},
                reason="awaiting stable screenshots")
        if self.asynchronous_ocr:
            if (self._recognition_cached is not None and self._recognized_image is not None and
                    _screen_similarity(self._recognized_image, image) >= self.similarity_threshold):
                recognition = self._recognition_cached
            elif self._ocr_future is None:
                self._ocr_future_image = image.copy()
                self._ocr_future = _OCR_POOL.submit(recognize_lifecycle, bytes(image_bytes))
                return StartRestartDecision(self.state, True, reason="OCR assessment pending")
            elif not self._ocr_future.done():
                return StartRestartDecision(self.state, True, reason="OCR assessment pending")
            else:
                try:
                    recognition = self._ocr_future.result()
                except Exception:
                    recognition = LifecycleRecognition("active", "")
                source_image = self._ocr_future_image
                self._ocr_future = None
                self._ocr_future_image = None
                if (source_image is not None and _screen_similarity(source_image, image) <
                        self.similarity_threshold):
                    return StartRestartDecision(self.state, True, reason="OCR source screenshot is stale")
                self._recognition_cached = recognition
                self._recognized_image = image.copy()
        else:
            recognition = recognize_lifecycle(image_bytes)
        start_instruction = bool(re.search(
            r"\b(?:press|hit|tap|click|use)\b.{0,45}\b(?:start|begin|play)\b|"
            r"\b(?:start|begin|play)\b.{0,45}\b(?:button|key|to start|to begin)\b|"
            r"\bany\s+(?:keyboard\s+)?key\b.{0,40}\b(start|begin|play)\b",
            instructions, re.I))
        if (initial and recognition.state == "active" and start_instruction and
                not _ACTIVE_HUD.search(recognition.text)):
            recognition = LifecycleRecognition("start", recognition.text,
                recognition.button, recognition.restart_key, recognition.start_key)
        self._samples = self._samples[-SAMPLES_REQUIRED:]
        self._last_recognition = recognition
        if previous_execution_status == "completed" and previous_script_id:
            self._last_confirmed_script_id = str(previous_script_id)
            if self._previous_attempt is not None:
                self._last_confirmed_action = dict(self._previous_attempt["action"])
        prior_state = self.state
        if self.state == "unknown":
            self.state = recognition.state
            if self.state == "start":
                self._reference_start = image.copy()
        elif self.state == "active":
            returned_to_start = (self._reference_start is not None and
                _screen_similarity(self._reference_start, image) >= self.similarity_threshold)
            if recognition.state == "restart" or returned_to_start:
                self.state = "restart"
        elif self.state in {"start", "restart"}:
            active_evidence = recognition.state == "active" and bool(
                _ACTIVE_HUD.search(recognition.text) or
                (self._recovery_from is not None and
                 _screen_similarity(self._recovery_from, image) < self.similarity_threshold))
            if active_evidence:
                if observation_id != self._active_observation_id:
                    self._active_observation_id = observation_id
                    self._active_confirmations += 1
                if self._active_confirmations >= 2:
                    self.state = "active"
                    self._previous_attempt = None
                    self._candidates = []
                    self._candidate_index = 0
                    self.last_successful_action = self._last_confirmed_action
                    self.last_successful_script_id = self._last_confirmed_script_id
                    return StartRestartDecision("active", False, reason="active screen transition confirmed",
                                                transition_confirmed=True)
            else:
                self._active_confirmations = 0

        if self.state == "active":
            return StartRestartDecision("active", False,
                reason="active gameplay confirmed" if prior_state != "unknown" else "no lifecycle cue")
        if self.state not in {"start", "restart"}:
            self.state = "active"
            return StartRestartDecision("active", False, reason="unclassified screen")

        if prior_state != self.state or not self._candidates:
            self._candidates = self._candidates_for_current(recognition, allowed_keys,
                lifecycle_keys, start_keys, restart_keys, allow_mouse, instructions)
            self._candidate_index = 0
            self._candidate_failures = 0
            self._previous_attempt = None
            self._recovery_from = image.copy()
            self._recovery_started_at = float(elapsed_s)

        if previous_execution_pending and self._previous_attempt is not None:
            return StartRestartDecision(self.state, True,
                reason="waiting for native execution completion")

        if self._previous_attempt is not None:
            if previous_execution_status == "completed":
                # The state classifier above has already had a chance to confirm
                # a transition. If the old lifecycle cue remains, retry this
                # candidate once, then move to another supported control.
                self._candidate_failures += 1
                if self._candidate_failures < 2:
                    self._previous_attempt = None
                    self._recovery_from = image.copy()
                    self._awaiting_transition = 2
                    return StartRestartDecision(self.state, True, reason="waiting for recovery transition")
            elif previous_execution_status in {
                    "failed", "partial", "mismatch", "interrupted", "unverified"}:
                self._candidate_failures += 1
            else:
                return StartRestartDecision(self.state, True, reason="waiting for execution evidence")
            if ((self._candidate_failures >= 1 and previous_execution_status != "completed") or
                    self._candidate_failures >= 2):
                self._candidate_index = (self._candidate_index + 1) % max(1, len(self._candidates))
                self._candidate_failures = 0
            self._previous_attempt = None

        if self._awaiting_transition > 0:
            self._awaiting_transition -= 1
            if self._awaiting_transition > 0:
                return StartRestartDecision(self.state, True, reason="waiting for recovery transition")

        if not self._candidates:
            return StartRestartDecision(self.state, True, reason="no supported recovery control")
        action = self._candidates[self._candidate_index]
        self._previous_attempt = {"action": action, "elapsed_s": float(elapsed_s)}
        return StartRestartDecision(self.state, True, action=action, reason="grounded lifecycle recovery")

    def _candidates_for_current(self, recognition, allowed_keys, lifecycle_keys,
                                start_keys, restart_keys, allow_mouse, instructions):
        return self._build_candidates(recognition, allowed_keys=allowed_keys,
            lifecycle_keys=lifecycle_keys, start_keys=start_keys,
            restart_keys=restart_keys, allow_mouse=allow_mouse, instructions=instructions,
            preferred_action=self.last_successful_action)

