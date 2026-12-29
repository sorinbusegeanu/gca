"""Independent CPU lifecycle recognition and recovery policy for GCA V4.

This module only reads screenshots and public controls.  It returns one native
input proposal at a time; the GGA runtime remains responsible for dispatch and
the shared execution verifier supplies physical confirmation on the next call.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from io import BytesIO
import json
import math
from pathlib import Path
import re
import time
import uuid
from difflib import SequenceMatcher
from typing import Any, Mapping

from PIL import Image, ImageChops, ImageEnhance, ImageOps, ImageStat


SAMPLE_INTERVAL_S = 0.20
SIMILARITY_THRESHOLD = 0.80
SAMPLES_REQUIRED = 3
RECOVERY_REFERENCE_THRESHOLD = 0.80
OCR_LOCAL_REGION_SIZE = (90, 60)
OCR_LOCAL_CHANGE_THRESHOLD = 10.0

_KEY = r"space(?:bar)?|enter|return|escape|esc|[a-z]"
_RESTART_KEY = re.compile(
    rf"\bpress\s+['\"`‘’“”]*({_KEY})['\"`‘’“”]*\s+to\s+(?:restart|play\s+again|start\s+over|try\s+again)\b",
    re.I,
)
_START_KEY = re.compile(
    rf"\bpress\s+['\"`‘’“”]*(any\s+(?:keyboard\s+)?key|{_KEY})['\"`‘’“”]*\s+to\s+(?:start|begin|play)\b",
    re.I,
)
_START_PROMPT_END = re.compile(
    r"(?:\s+(?:(?:the|a|new)\s+)?(?:game|round|match)\b)?"
    r"(?=\s*(?:$|[.!?:\n]|(?:high\s*score|score|health|lives?|energy|level|time)\s*[:#]?\s*\d))",
    re.I,
)
_START_TEXT = re.compile(r"\b(title screen|start game|new game|click to start)\b", re.I)
_RESTART_TEXT = re.compile(r"\b(game over|you died|try again|play again|mission\s*success|mission\s*complete|level\s*complete|victory)\b", re.I)
_RESTART_INSTRUCTION = re.compile(
    r"\bpress\s+(?:[a-z]\s+)?to\s*restart\b", re.I)
_COMPLETION_TEXT = re.compile(r"\b(congratulations?|you win|earned\s+(?:a\s+)?reward|level\s*complete|mission\s*complete|victory)\b", re.I)
_ACTIVE_HUD = re.compile(r"\b(?:score|health|lives?|energy|level|time)\s*[:#]?\s*\d+", re.I)
_BUTTON = re.compile(r"\b(ok|start|begin|play|continue|restart|try again|play again)\b", re.I)


def _fuzzy_phrase(text: str, phrase: str) -> bool:
    """Match bounded word or fused-token OCR typos in lifecycle phrases."""
    words = re.findall(r"[a-z0-9]+", text.casefold())
    target = phrase.casefold().split()
    if not target:
        return False
    def one_edit_apart(first: str, second: str) -> bool:
        if first == second:
            return True
        if abs(len(first) - len(second)) > 1:
            return False
        previous = list(range(len(second) + 1))
        for i, left in enumerate(first, 1):
            current = [i]
            for j, right in enumerate(second, 1):
                current.append(min(current[-1] + 1, previous[j] + 1,
                    previous[j - 1] + (left != right)))
            previous = current
        return previous[-1] <= 1

    def token_matches(word: str, expected: str) -> bool:
        return word == expected or (min(len(word), len(expected)) >= 4 and
            one_edit_apart(word, expected))

    # OCR may emit one isolated glyph between phrase words. Permit exactly one
    # short noise token while still matching every phrase word in order.
    for offset in range(len(words) - len(target) + 1):
        candidate = words[offset:offset + len(target)]
        if all(token_matches(word, expected)
                for word, expected in zip(candidate, target)):
            return True
    for offset in range(max(0, len(words) - len(target))):
        candidate = words[offset:offset + len(target) + 1]
        for skipped in range(len(candidate)):
            if len(candidate[skipped]) <= 2 and all(
                    token_matches(word, expected) for word, expected in zip(
                        candidate[:skipped] + candidate[skipped + 1:], target)):
                return True
    # OCR sometimes removes the word boundary and absorbs a nearby glyph into
    # the final token (for example, "MISSIONSUCCESSF"). Compare one bounded
    # character window so a single OCR edit does not hide a known lifecycle cue.
    compact_text = "".join(words)
    compact_target = "".join(target)
    if len(compact_target) >= 8:
        for length in range(len(compact_target) - 1, len(compact_target) + 2):
            for offset in range(max(0, len(compact_text) - length + 1)):
                if one_edit_apart(compact_text[offset:offset + length], compact_target):
                    return True
    return False


def _lifecycle_cues(text: str) -> tuple[bool, bool]:
    restart_instruction = bool(_RESTART_KEY.search(text) or _RESTART_INSTRUCTION.search(text) or
        re.search(r"\b(?:press|click|tap|use|select)\b.{0,48}\b(?:restart|play\s+again|"
            r"start\s+over|try\s+again)\b", text, re.I))
    confirmed_termination = bool(_COMPLETION_TEXT.search(text)) or any(
        _fuzzy_phrase(text, phrase) for phrase in ("game over", "you died",
            "mission complete", "mission success", "level complete", "you win",
            "congratulations"))
    restart = (confirmed_termination or
        (bool(_RESTART_TEXT.search(text)) or _fuzzy_phrase(text, "restart")) and
        not restart_instruction)
    start = bool(_START_TEXT.search(text) or _START_KEY.search(text) or
        _instruction_key(text, r"start|begin|play")) or any(
        _fuzzy_phrase(text, phrase) for phrase in ("start game", "new game", "click to start"))
    return restart, start


def _has_start_context(text: str) -> bool:
    return bool(_START_KEY.search(text) or re.search(
        r"\b(?:use|move|aim|shoot|controls?|keyboard|mouse|wasd|arrow keys)\b"
        r".{0,100}\b(?:move|aim|shoot|start|play|begin)\b", text, re.I) or
        re.search(r"\bplay\b.{0,80}\b(?:settings|credits|exit)\b|"
                  r"\b(?:settings|credits|exit)\b.{0,80}\bplay\b", text, re.I))


def _has_explicit_start_prompt(text: str) -> bool:
    # A direct prompt can share a title screen with a score summary. Avoid
    # treating gameplay instructions such as "press F to start firing" as one.
    return any(_START_PROMPT_END.match(text, match.end()) for match in _START_KEY.finditer(text))


def _classify_lifecycle(text: str, boxes, image_size) -> LifecycleRecognition:
    restart_match = _RESTART_KEY.search(text)
    start_match = _START_KEY.search(text)
    restart_cue, start_cue = _lifecycle_cues(text)
    menu_start = bool(re.search(r"\b(?:play|continue)\b", text, re.I) and re.search(
        r"\b(?:settings|credits|exit|main menu)\b", text, re.I))
    defeat_context = _fuzzy_phrase(text, "defeat")
    # OCR text bounds are not button bounds. A word such as "Play" in an
    # instruction becomes a click target only when visual localization tagged
    # a containing rectangle as BUTTON.
    verified_buttons = [(token.removeprefix("BUTTON:"), box)
        for token, box in boxes if token.startswith("BUTTON:")]
    button_candidates = _button_candidates_from_boxes(verified_buttons, image_size)
    button = button_candidates[0][1] if button_candidates else None
    ok_button = any(label == "ok" for label, _position in button_candidates)
    defeat_result = (defeat_context and (ok_button or
        (re.search(r"\bgame\s+duration\b", text, re.I) and
         re.search(r"\btiles?\s+excavated\b", text, re.I))))
    active_hud = bool(_ACTIVE_HUD.search(text))
    if restart_cue or defeat_result:
        state = "restart"
    elif _has_explicit_start_prompt(text):
        state = "start"
    elif active_hud:
        state = "active"
    elif start_cue:
        state = "start"
    elif menu_start:
        state = "start"
    elif button is not None and (re.search(r"\b(?:play|start|begin|continue)\b", text, re.I)
            or _has_start_context(text)):
        # A labeled button is positive lifecycle evidence only when it is
        # visually grounded by a detected button rectangle above. This accepts
        # a sparse initial screen whose only OCR text is "Play".
        state = "start"
    else:
        state = "unknown"
    button_candidates = _rank_lifecycle_buttons(button_candidates, state)
    button = button_candidates[0][1] if button_candidates else None
    if state == "restart":
        button_priority = {label: index for index, label in enumerate((
            "restart", "try again", "play again", "continue", "ok"))}
    else:
        button_priority = {label: index for index, label in enumerate((
            "play", "start", "begin", "continue", "ok", "restart", "try again",
            "play again"))}
    verified_buttons = sorted(verified_buttons, key=lambda row: button_priority.get(
        row[0].casefold(), len(button_priority)))
    restart_key = (_normalize_key(restart_match.group(1)) if restart_match else
        _instruction_key(text, r"restart|play\s+again|start\s+over|try\s+again"))
    start_key = (_normalize_key(start_match.group(1)) if start_match and
        start_match.group(1).casefold() != "any key" else
        _instruction_key(text, r"start|begin|play"))
    # "any key" is a control description, never a literal keyboard key.
    if start_key and start_key.casefold() in {"any", "any key"}:
        start_key = None
    if restart_key and restart_key.casefold() in {"any", "any key"}:
        restart_key = None
    button_regions = tuple((label, (float(box[0]) / image_size[0],
        float(box[1]) / image_size[1], float(box[2]) / image_size[0],
        float(box[3]) / image_size[1])) for label, box in verified_buttons
        if image_size[0] > 0 and image_size[1] > 0)
    return LifecycleRecognition(state, text, button, restart_key, start_key,
        alternative_buttons=tuple(position for _label, position in button_candidates[1:]),
        button_regions_normalized=button_regions)


def _rank_lifecycle_buttons(candidates, state):
    """Prioritize visually grounded buttons that match the recognized screen."""
    if state == "restart":
        priority = {label: index for index, label in enumerate((
            "restart", "try again", "play again", "continue", "ok"))}
    else:
        priority = {label: index for index, label in enumerate((
            "play", "start", "begin", "continue", "ok", "restart", "try again",
            "play again"))}
    return sorted(candidates, key=lambda row: priority.get(row[0], len(priority)))


def _button_candidates_from_boxes(boxes, image_size):
    width, height = image_size
    labels = {"ok", "start", "begin", "play", "continue", "restart", "try again", "play again"}
    candidates = []
    for token, box in boxes:
        normalized = re.sub(r"[^a-z ]", "", token.casefold()).strip()
        label = max(labels, key=lambda expected: SequenceMatcher(None,
            normalized, expected).ratio(), default="")
        if SequenceMatcher(None, normalized, label).ratio() < .90:
            continue
        position = ((box[0] + box[2]) / (2 * width),
            (box[1] + box[3]) / (2 * height))
        if not any(candidate_label == label and
                abs(candidate[0] - position[0]) < .02 and
                abs(candidate[1] - position[1]) < .02
                for candidate_label, candidate in candidates):
            candidates.append((label, position))
    return candidates


def _button_from_boxes(boxes, image_size):
    candidates = _button_candidates_from_boxes(boxes, image_size)
    return candidates[0][1] if candidates else None


def _ground_ocr_button_labels_in_visual_rectangles(boxes, image_bytes):
    """Tag OCR labels only when their text box is inside a visible button shape."""
    try:
        image = Image.open(BytesIO(image_bytes)).convert("RGB")
        rectangles = _visual_button_rectangles(image_bytes)
    except (OSError, ValueError):
        return list(boxes)
    labels = {"ok", "start", "begin", "play", "continue", "restart",
        "try again", "play again"}
    grounded = list(boxes)
    for text, text_box in boxes:
        normalized = re.sub(r"[^a-z ]", "", str(text).casefold()).strip()
        label = max(labels, key=lambda expected: SequenceMatcher(
            None, normalized, expected).ratio(), default="")
        if not normalized or SequenceMatcher(None, normalized, label).ratio() < .90:
            continue
        center_x = (float(text_box[0]) + float(text_box[2])) / 2
        center_y = (float(text_box[1]) + float(text_box[3])) / 2
        rect = next((candidate for candidate in rectangles if
            candidate[0] <= center_x <= candidate[2] and
            candidate[1] <= center_y <= candidate[3]), None)
        if rect is not None:
            grounded.append((f"BUTTON:{label}", rect))
    return grounded


def _fuzzy_key_match(value: str) -> str | None:
    token = value.casefold().replace(" ", "")
    known = ("space", "spacebar", "enter", "return", "escape", "esc", *tuple("abcdefghijklmnopqrstuvwxyz"))
    matches = [(SequenceMatcher(None, token, key).ratio(), key) for key in known]
    score, key = max(matches, default=(0, ""))
    return _normalize_key(key) if score >= .72 else None


def _instruction_key(text: str, ending: str) -> str | None:
    match = re.search(r"\bpress\s+([a-z0-9 ]{1,12}?)\s+to\s+(?:" + ending + r")\b", text, re.I)
    return _fuzzy_key_match(match.group(1)) if match and match.group(1) else None


def _visual_button_rectangles(image_or_bytes) -> list[tuple[int, int, int, int]]:
    """Find screen-space rectangular UI targets using the existing contour rule."""
    try:
        import cv2
        import numpy as np
        if isinstance(image_or_bytes, (bytes, bytearray)):
            image = Image.open(BytesIO(image_or_bytes)).convert("RGB")
            array = np.asarray(image)
        else:
            array = np.asarray(image_or_bytes)
        height, width = array.shape[:2]
        gray = cv2.cvtColor(array, cv2.COLOR_RGB2GRAY)
        edges = cv2.Canny(gray, 40, 120)
        edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE,
            np.ones((5, 5), dtype=np.uint8), iterations=2)
        contours, _hierarchy = cv2.findContours(edges, cv2.RETR_TREE,
            cv2.CHAIN_APPROX_SIMPLE)
        candidates = []
        for contour in contours:
            x, y, box_width, box_height = cv2.boundingRect(contour)
            ratio = box_width / max(1, box_height)
            area_fraction = (box_width * box_height) / max(1, width * height)
            rectangularity = cv2.contourArea(contour) / max(1, box_width * box_height)
            if (1.4 <= ratio <= 8.0 and .004 <= area_fraction <= .12 and
                    rectangularity >= .88):
                candidates.append((box_width * box_height,
                    (x, y, x + box_width, y + box_height)))
        unique = {}
        for _area, bounds in sorted(candidates, reverse=True):
            if not any(all(abs(bounds[i] - prior[i]) < 8 for i in range(4))
                    for prior in unique):
                unique[bounds] = None
        return list(unique)
    except (ImportError, OSError, ValueError, TypeError):
        return []


@dataclass(frozen=True, slots=True)
class LifecycleRecognition:
    state: str
    text: str
    button: tuple[float, float] | None = None
    restart_key: str | None = None
    start_key: str | None = None
    alternative_restart_keys: tuple[str, ...] = ()
    alternative_start_keys: tuple[str, ...] = ()
    alternative_buttons: tuple[tuple[float, float], ...] = ()
    button_regions_normalized: tuple[tuple[str, tuple[float, float, float, float]], ...] = ()


class RecoveryStatus(str, Enum):
    ACTIVE_CONFIRMED = "active_confirmed"
    UNKNOWN = "unknown"
    INVALID_SCREEN = "invalid_screen"
    WAITING_STABLE_SCREEN = "waiting_stable_screen"
    WAITING_EXECUTION = "waiting_execution"
    WAITING_ACTIVE_CONFIRMATION = "waiting_active_confirmation"
    RECOVERY_PROGRESS = "recovery_progress"
    WAITING_RECOVERY_TRANSITION = "waiting_recovery_transition"
    WAITING_FOR_EXECUTION_EVIDENCE = "waiting_for_execution_evidence"
    OCR_PENDING = "ocr_pending"
    OCR_STALE = "ocr_stale"
    CANDIDATES_EXHAUSTED = "candidates_exhausted"
    NO_SUPPORTED_CONTROL = "no_supported_control"
    ACTION_SELECTED = "action_selected"
    OWNERSHIP_RELEASED = "ownership_released"


@dataclass(frozen=True, slots=True)
class StartRestartDecision:
    state: str
    owns_input: bool
    action: Mapping[str, Any] | None = None
    reason: str = ""
    transition_confirmed: bool = False
    attempt_id: str | None = None
    status: RecoveryStatus | None = None
    active_evidence_current: bool | None = None
    active_observation_id: str | None = None
    start_reference_similarity: float | None = None
    visual_reference_matches: tuple[Mapping[str, Any], ...] = ()

    def __post_init__(self) -> None:
        if isinstance(self.status, RecoveryStatus):
            return
        reason_status = {
            "invalid screenshot": RecoveryStatus.INVALID_SCREEN,
            "awaiting stable screenshots": RecoveryStatus.WAITING_STABLE_SCREEN,
            "waiting for prior native execution": RecoveryStatus.WAITING_EXECUTION,
            "awaiting fresh active-game confirmation": RecoveryStatus.WAITING_ACTIVE_CONFIRMATION,
            "recovery screen changed; assessing current state": RecoveryStatus.RECOVERY_PROGRESS,
            "recovery progress observed; awaiting active confirmation": RecoveryStatus.RECOVERY_PROGRESS,
            "waiting for recovery transition": RecoveryStatus.WAITING_RECOVERY_TRANSITION,
            "waiting for execution evidence": RecoveryStatus.WAITING_FOR_EXECUTION_EVIDENCE,
            "OCR assessment pending": RecoveryStatus.OCR_PENDING,
            "OCR source screenshot is stale": RecoveryStatus.OCR_STALE,
            "recovery candidates exhausted": RecoveryStatus.CANDIDATES_EXHAUSTED,
            "candidates exhausted": RecoveryStatus.CANDIDATES_EXHAUSTED,
            "no supported recovery control": RecoveryStatus.NO_SUPPORTED_CONTROL,
            "grounded lifecycle recovery": RecoveryStatus.ACTION_SELECTED,
        }
        status = reason_status.get(self.reason)
        if status is None:
            status = (RecoveryStatus.ACTIVE_CONFIRMED if self.state == "active" else
                RecoveryStatus.UNKNOWN if self.state == "unknown" else
                RecoveryStatus.ACTION_SELECTED if self.action is not None else
                RecoveryStatus.OWNERSHIP_RELEASED)
        object.__setattr__(self, "status", status)


class StartRestartEvaluationMonitor:
    """Evaluate lifecycle opportunities from OCR evidence and runtime feedback.

    This monitor owns no actions and never reads the StartRestart controller's
    state. It consumes source-correlated asynchronous OCR classifications and relates
    observed transitions to physical execution feedback.
    """

    def __init__(self, max_opportunities: int = 5,
                 screenshot_directory: Path | None = None):
        self.max_opportunities = max(1, int(max_opportunities))
        self.screenshot_directory = (Path(screenshot_directory)
            if screenshot_directory is not None else None)
        self.opportunities: list[dict[str, Any]] = []
        self.pending: dict[str, Any] | None = None
        self.last_state = "unknown"
        self._last_raw_state = "unknown"
        self._last_observation_id: str | None = None
        self._active_observation_count = 0
        self.false_activations = 0
        self._false_active = False
        self._action_confirmed = False
        self._pending_source_image: Image.Image | None = None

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
                previous_execution_status: str | None = None,
                previous_execution_record: Mapping[str, Any] | None = None,
                feature_attempt_id: str | None = None,
                previous_execution_attempt_id: str | None = None,
                recognition: LifecycleRecognition | None = None,
                ) -> list[dict[str, Any]]:
        # The evaluation monitor consumes the same source-correlated OCR
        # classification as the controller. It does not start a second OCR engine.
        raw_state = recognition.state if recognition is not None else None
        if self.pending is not None and previous_execution_status and previous_execution_attempt_id:
            matched = next((attempt for attempt in reversed(self.pending["attempts"])
                if attempt.get("attempt_id") == previous_execution_attempt_id), None)
            if matched is not None:
                matched["physical_execution_status"] = previous_execution_status
                if previous_execution_record is not None:
                    matched["execution_record"] = dict(previous_execution_record)
                if previous_execution_status == "completed":
                    self._action_confirmed = True
        if recognition is None:
            return []
        try:
            image = Image.open(BytesIO(image_bytes)).convert("RGB")
        except (OSError, ValueError):
            image = None
        active_candidate = (raw_state == "active" and
            bool(_ACTIVE_HUD.search(recognition.text if recognition is not None else "")))
        fresh = observation_id != self._last_observation_id
        if fresh:
            if active_candidate:
                self._active_observation_count += 1
            else:
                self._active_observation_count = 0
            self._last_observation_id = observation_id
            self._last_raw_state = "active" if active_candidate else raw_state
        state = ("active" if self._active_observation_count >= 2 else "unknown") \
            if active_candidate else raw_state
        emitted: list[dict[str, Any]] = []
        screenshot_path = (self._retain_screenshot(image_bytes, observation_id)
            if state in {"start", "restart"} or self.pending is not None or
                feature_action is not None else None)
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
            self._pending_source_image = image.copy() if image is not None else None
            self._action_confirmed = False
            emitted.append({"phase": "opportunity_started", **self.pending})
        if feature_action is not None and self.pending is not None and state != "active":
            self.pending["attempts"].append({"observation_id": observation_id,
                "screenshot_path": screenshot_path,
                "elapsed_s": float(elapsed_s), "action": dict(feature_action),
                "attempt_id": feature_attempt_id,
                "physical_execution_status": "pending"})
        elif state == "active" and self.pending is not None:
            duration = max(0.0, float(elapsed_s) - float(self.pending["started_at_s"]))
            success = bool(self._action_confirmed)
            for attempt in self.pending["attempts"]:
                if attempt.get("physical_execution_status") == "pending":
                    attempt["physical_execution_status"] = "unverified"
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
            self._pending_source_image = None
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
        self._pending_source_image = None
        return record


def _normalize_key(value: str) -> str:
    token = value.strip().casefold()
    return {"spacebar": "Space", "space": "Space", "return": "Enter",
            "enter": "Enter", "esc": "Escape", "escape": "Escape"}.get(token, value.strip().lower())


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


def _localized_similarity(first: Image.Image, second: Image.Image) -> float:
    """Compare the best-matching tile majority, tolerating animated regions."""
    if first.size != second.size:
        return 0.0
    a = ImageOps.grayscale(first).resize((96, 60), Image.Resampling.BILINEAR)
    b = ImageOps.grayscale(second).resize((96, 60), Image.Resampling.BILINEAR)
    similarities = []
    for top in range(0, 60, 6):
        for left in range(0, 96, 8):
            difference = ImageStat.Stat(ImageChops.difference(
                a.crop((left, top, left + 8, top + 6)),
                b.crop((left, top, left + 8, top + 6)))).mean[0]
            similarities.append(1.0 - difference / 255.0)
    stable_region = sorted(similarities, reverse=True)[:max(1, int(len(similarities) * .70))]
    return sum(stable_region) / len(stable_region)


def _visual_similarity(first: Image.Image, second: Image.Image) -> float:
    """Read the existing global similarity metric through its tool interface."""
    from agents._gcav4.observation_tools import (
        MatchVisualReference, VisualReferenceInput)
    return float(MatchVisualReference(VisualReferenceInput(screenshot=second,
        reference=first, include_localized=False, global_threshold=0.0)).measurements[
            "global_similarity"])


def _ocr_cache_matches(first: Image.Image, second: Image.Image,
                       threshold: float) -> bool:
    """Reuse OCR only when the global image and every local change check agree."""
    if _visual_similarity(first, second) < threshold:
        return False
    return not _has_local_ocr_change(first, second)


def _recovery_target_matches(first: Image.Image, second: Image.Image,
                             action: Mapping[str, Any] | None,
                             recognitions: Sequence[Any], threshold: float) -> bool:
    """Check a delayed click against the OCR-labeled target region only.

    Recovery screens can animate elsewhere while a button remains unchanged.
    The click must still lie inside a previously OCR-labeled button, and that
    button crop must match in the source and current screenshots.
    """
    if first.size != second.size or not isinstance(action, Mapping):
        return False
    coordinates = action.get("click_coordinates")
    if not isinstance(coordinates, (tuple, list)) or len(coordinates) != 2:
        return False
    try:
        x, y = float(coordinates[0]), float(coordinates[1])
    except (TypeError, ValueError):
        return False
    if not (math.isfinite(x) and math.isfinite(y) and 0 <= x <= 1 and 0 <= y <= 1):
        return False
    width, height = first.size
    for recognition in recognitions:
        regions = getattr(recognition, "button_regions_normalized", ()) or ()
        for _label, bounds in regions:
            if not isinstance(bounds, (tuple, list)) or len(bounds) != 4:
                continue
            try:
                left, top, right, bottom = (float(value) for value in bounds)
            except (TypeError, ValueError):
                continue
            if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1 and
                    left <= x <= right and top <= y <= bottom):
                continue
            crop = (round(left * width), round(top * height),
                round(right * width), round(bottom * height))
            if (crop[2] > crop[0] and crop[3] > crop[1] and
                    _visual_similarity(first.crop(crop), second.crop(crop)) >= threshold):
                return True
    return False


def _has_local_ocr_change(first: Image.Image, second: Image.Image) -> bool:
    """Detect meaningful changes in overlapping source-resolution 90x60 regions.

    Whole-screen downsampling can erase small lifecycle instructions. This uses
    the same per-region MAE limit as the existing screen matcher, but checks
    overlapping regions before treating a cached OCR result as current.
    """
    if first.size != second.size:
        return True

    import numpy as np

    a = np.asarray(ImageOps.grayscale(first), dtype=np.int16)
    b = np.asarray(ImageOps.grayscale(second), dtype=np.int16)
    height, width = a.shape
    patch_width = min(OCR_LOCAL_REGION_SIZE[0], width)
    patch_height = min(OCR_LOCAL_REGION_SIZE[1], height)
    stride_x = max(1, patch_width // 2)
    stride_y = max(1, patch_height // 2)
    xs = list(range(0, max(1, width - patch_width + 1), stride_x))
    ys = list(range(0, max(1, height - patch_height + 1), stride_y))
    if not xs or xs[-1] != width - patch_width:
        xs.append(width - patch_width)
    if not ys or ys[-1] != height - patch_height:
        ys.append(height - patch_height)

    difference = np.abs(a - b).astype(np.int64)
    integral = np.pad(difference.cumsum(axis=0).cumsum(axis=1),
        ((1, 0), (1, 0)))
    for top in ys:
        bottom = top + patch_height
        for left in xs:
            right = left + patch_width
            total = (integral[bottom, right] - integral[top, right] -
                integral[bottom, left] + integral[top, left])
            if total / (patch_width * patch_height) > OCR_LOCAL_CHANGE_THRESHOLD:
                return True
    return False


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
        return _visual_similarity(self.reference, candidate)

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
        self.state = "unknown"
        self._has_been_active = False
        self._samples: list[tuple[float, Image.Image, str | None]] = []
        self._last_assessment_at: float | None = None
        self._reference_start: Image.Image | None = None
        self._reference_start_observation_id: str | None = None
        self._last_start_reference_similarity: float | None = None
        self._recovery_from: Image.Image | None = None
        self._recovery_screen_image: Image.Image | None = None
        self._candidates: list[dict[str, Any]] = []
        self._candidate_index = 0
        self._candidate_failures = 0
        self._recovery_candidates_dirty = False
        self._recovery_context_initialized = False
        self._recovery_attempt_history: list[dict[str, Any]] = []
        self._recovery_screen_generation = 0
        self._awaiting_transition = 0
        self._previous_attempt: dict[str, Any] | None = None
        self._deferred_execution_feedback: dict[str, Any] | None = None
        self._active_confirmations = 0
        self._active_observation_id: str | None = None
        self._last_recovery_observation_id: str | None = None
        self._last_recognition = LifecycleRecognition("unknown", "")
        self._last_raw_recognition: LifecycleRecognition | None = None
        self._last_raw_recognition_observation_id: str | None = None
        self._last_raw_recognition_source_observation_id: str | None = None
        self._recovery_started_at: float | None = None
        self._last_confirmed_action: dict[str, Any] | None = None
        self._yield_gameplay_after_attempt = False
        self.successful_lifecycle_actions: list[dict[str, Any]] = []
        self._matched_recovery_reference: dict[str, Any] | None = None
        self.last_visual_reference_matches: tuple[dict[str, Any], ...] = ()
        self._last_observed_image: Image.Image | None = None
        self._visual_reference_thumbnail_cache: dict[int, tuple[Image.Image, Any]] = {}

    def report_execution_feedback(self, attempt_id: str | None, status: str) -> bool:
        """Retain terminal feedback for the currently selected recovery action."""
        terminal = {"completed", "failed", "partial", "mismatch", "interrupted",
            "unverified", "unavailable"}
        if (not attempt_id or status not in terminal or self._previous_attempt is None or
                self._previous_attempt.get("attempt_id") != attempt_id):
            return False
        self._deferred_execution_feedback = {"attempt_id": attempt_id,
            "status": status}
        return True

    def _owns_recovery_input(self) -> bool:
        # A terminal start attempt yields to gameplay while fresh observations
        # assess the transition. Dispatching another recovery candidate clears
        # this flag and reacquires ownership. Restart screens retain ownership.
        return (self.state == "restart" or
            (self.state == "start" and not self._yield_gameplay_after_attempt))

    def _confirm_active_handoff(self, image: Image.Image, elapsed_s: float) -> None:
        """Retire lifecycle recovery state after visual evidence confirms gameplay."""
        confirmed = self._last_confirmed_action
        if confirmed is not None:
            self.successful_lifecycle_actions.append({
                **confirmed,
                "transition_confirmed": True,
                "completed_at_s": float(elapsed_s)})
            self.successful_lifecycle_actions = self.successful_lifecycle_actions[-32:]
        self.state = "active"
        self._has_been_active = True
        self._previous_attempt = None
        self._deferred_execution_feedback = None
        self._candidates = []
        self._candidate_index = 0
        self._candidate_failures = 0
        self._recovery_attempt_history = []
        self._recovery_candidates_dirty = False
        self._recovery_context_initialized = False
        self._awaiting_transition = 0
        self._active_confirmations = 0
        self._active_observation_id = None
        self._yield_gameplay_after_attempt = False
        self._last_confirmed_action = None

    def _unsuccessful_actions_for_current_screen(self):
        generation = int(getattr(self, "_recovery_screen_generation", 0))
        return [item.get("action") for item in self._recovery_attempt_history
            if isinstance(item, Mapping) and
            item.get("screen_generation", generation) == generation]

    def _stable(self, image: Image.Image, elapsed_s: float,
                observation_id: str | None) -> bool:
        if (self._last_assessment_at is not None and
                elapsed_s - self._last_assessment_at + 1e-9 < self.sample_interval_s):
            return False
        self._last_assessment_at = elapsed_s
        from agents._gcav4.observation_tools import (
            DetectScreenStability, ScreenStabilityInput)
        previous = self._samples[-2:]
        candidate = [sample for _, sample, _ in previous] + [image]
        observation_ids = tuple(value for _, _, value in previous) + (observation_id,)
        assessment = DetectScreenStability(ScreenStabilityInput(
            screenshots=tuple(candidate), observation_ids=observation_ids,
            similarity_threshold=self.similarity_threshold))
        stable = (assessment.status == "measured" and
            assessment.measurements.get("is_stable") is True)
        if stable:
            self._samples.append((elapsed_s, image.copy(), observation_id))
        else:
            self._samples = [(elapsed_s, image.copy(), observation_id)]
        self._samples = self._samples[-SAMPLES_REQUIRED:]
        return len(self._samples) == SAMPLES_REQUIRED

    def raw_recognition_for(self, observation_id: str | None) -> LifecycleRecognition | None:
        """Return screenshot-only OCR validated for this observation, if ready."""
        if (observation_id is None or
                observation_id != self._last_raw_recognition_observation_id):
            return None
        return self._last_raw_recognition

    def _apply_visual_reference(self, recognition, image, observation_id=None,
                                elapsed_s=None):
        # Historical references cannot change an explicitly recognized active
        # observation. Avoid scanning the growing recovery history in that case.
        if recognition.state == "active":
            self._matched_recovery_reference = None
            self.last_visual_reference_matches = ()
            return recognition
        from agents._gcav4.observation_tools import (
            MatchVisualReference, SourceEvidence, VisualReferenceInput,
            visual_reference_thumbnail)
        screenshot_thumbnail = visual_reference_thumbnail(image)
        live_references = [reference.get("screen_reference", reference.get("image"))
            for reference in self.successful_lifecycle_actions]
        live_ids = {id(reference) for reference in live_references if reference is not None}
        self._visual_reference_thumbnail_cache = {
            key: value for key, value in self._visual_reference_thumbnail_cache.items()
            if key in live_ids and any(reference is value[0] for reference in live_references)}
        source = SourceEvidence(observation_id=observation_id,
            timestamp_s=elapsed_s,
            related_observation_ids=tuple(value for value in (
                reference.get("source_observation_id") for reference in
                self.successful_lifecycle_actions) if value),
            image_size=getattr(image, "size", None))
        matches = []
        for reference in self.successful_lifecycle_actions:
            reference_image = reference.get("screen_reference", reference.get("image"))
            if reference_image is None:
                continue
            cached = self._visual_reference_thumbnail_cache.get(id(reference_image))
            if cached is None or cached[0] is not reference_image:
                reference_thumbnail = visual_reference_thumbnail(reference_image)
                self._visual_reference_thumbnail_cache[id(reference_image)] = (
                    reference_image, reference_thumbnail)
            else:
                reference_thumbnail = cached[1]
            result = MatchVisualReference(VisualReferenceInput(
                screenshot=image, reference=reference_image, source=source,
                localized_threshold=.94, global_threshold=RECOVERY_REFERENCE_THRESHOLD,
                screenshot_thumbnail=screenshot_thumbnail,
                reference_thumbnail=reference_thumbnail))
            matches.append((reference, result))
        self.last_visual_reference_matches = tuple({
            "source_observation_id": observation_id,
            "reference_observation_id": reference.get("source_observation_id"),
            "status": str(result.status),
            "similarity": (float(result.measurements["similarity"])
                if isinstance(result.measurements.get("similarity"), (int, float)) else None),
            "matches": result.measurements.get("matches")
                if type(result.measurements.get("matches")) is bool else None,
        } for reference, result in matches)
        best, _ = max(
            (item for item in matches if item[1].status == "found" and
                item[1].measurements.get("matches") is True and
                isinstance(item[1].measurements.get("similarity"), (int, float))),
            key=lambda item: (
                item[1].measurements["similarity"],
                recognition.state in {"start", "restart"} and
                    item[0].get("state") == recognition.state), default=(None, None))
        self._matched_recovery_reference = best
        if (self._matched_recovery_reference is not None and
                recognition.state == "unknown" and self.state != "active"):
            reference = self._matched_recovery_reference
            return LifecycleRecognition(reference["state"], recognition.text,
                recognition.button, recognition.restart_key, recognition.start_key)
        return recognition

    @staticmethod
    def _build_candidates(recognition: LifecycleRecognition, *, allowed_keys: Sequence[str],
                    lifecycle_keys: Sequence[str], start_keys: Sequence[str],
                    restart_keys: Sequence[str], allow_mouse: bool,
                    instructions: str,
                    preferred_action: Mapping[str, Any] | None = None) -> list[dict[str, Any]]:
        role = "restart" if recognition.state == "restart" else "start"
        declared = list(restart_keys if role == "restart" else start_keys)
        named = recognition.restart_key if role == "restart" else recognition.start_key
        alternatives = (recognition.alternative_restart_keys if role == "restart"
            else recognition.alternative_start_keys)
        permitted = [*allowed_keys, *lifecycle_keys, *start_keys, *restart_keys]
        allowed = {str(value).casefold() for value in permitted if value}
        ranked: dict[tuple[Any, ...], tuple[int, dict[str, Any]]] = {}

        def add(action: Mapping[str, Any], priority: int) -> None:
            keys = [str(value) for value in action.get("keys", ()) or ()]
            buttons = [str(value) for value in action.get("buttons", ()) or ()]
            if (any(value.casefold() not in allowed for value in keys) or
                    buttons and not allow_mouse):
                return
            clean = {"keys": keys, "buttons": buttons,
                "wheel": int(action.get("wheel", 0) or 0),
                "duration_ms": max(1, int(action.get("duration_ms", 100) or 100))}
            position = action.get("mouse_position")
            if position is not None:
                try:
                    x, y = float(position[0]), float(position[1])
                except (TypeError, ValueError, IndexError):
                    return
                if not (math.isfinite(x) and math.isfinite(y) and 0 <= x <= 1 and 0 <= y <= 1):
                    return
                clean["mouse_position"] = [x, y]
            identity = (tuple(value.casefold() for value in clean["keys"]),
                tuple(value.casefold() for value in clean["buttons"]), clean["wheel"],
                tuple(clean["mouse_position"]) if "mouse_position" in clean else None,
                clean["duration_ms"])
            if identity not in ranked or priority < ranked[identity][0]:
                ranked[identity] = (priority, clean)

        def key_action(key: str) -> dict[str, Any]:
            return {"keys": [str(key)], "buttons": [], "wheel": 0, "duration_ms": 100}

        def click_action(position: Sequence[float]) -> dict[str, Any]:
            return {"keys": [], "buttons": ["left"],
                "mouse_position": [float(position[0]), float(position[1])],
                "wheel": 0, "duration_ms": 50}

        def normalized_label(value: Any) -> str:
            words = re.findall(r"[a-z]+", str(value).casefold())
            if words and words[0] == "button":
                words = words[1:]
            if words and words[-1] == "button":
                words = words[:-1]
            return " ".join(words)

        lifecycle_labels = ({"restart", "try again", "play again", "continue", "ok"}
            if role == "restart" else {"start", "begin", "play", "continue", "ok"})
        instruction_labels: list[str] = []
        labels_pattern = "try again|play again|continue|restart|begin|start|play|ok"
        click_patterns = (
            rf"\b(?:click|tap|select|choose)\s+(?:(?:on|the)\s+)*(?P<label>{labels_pattern})"
            r"(?:\s+button)?\b",
            rf"\b(?:click|tap|select|choose)\s+(?:the\s+)?button\s+"
            rf"(?:labelled|labeled|named)\s+(?P<label>{labels_pattern})\b")
        for pattern in click_patterns:
            instruction_labels.extend(match.group("label").casefold()
                for match in re.finditer(pattern, instructions, re.I))

        button_regions: list[tuple[str, tuple[float, float, float, float]]] = []
        for label, bounds in recognition.button_regions_normalized:
            normalized = normalized_label(label)
            try:
                box = tuple(float(value) for value in bounds)
            except (TypeError, ValueError):
                continue
            if (len(box) == 4 and all(math.isfinite(value) and 0 <= value <= 1
                    for value in box) and box[0] <= box[2] and box[1] <= box[3]):
                button_regions.append((normalized, box))

        # Priority 1: the public instruction names a button that OCR located
        # inside a visible button rectangle. Dispatch the rectangle center.
        if allow_mouse:
            for label in instruction_labels:
                if label not in lifecycle_labels:
                    continue
                for region_label, box in button_regions:
                    if region_label == label:
                        add(click_action(((box[0] + box[2]) / 2,
                            (box[1] + box[3]) / 2)), 1)

        # Priority 2: explicit keyboard instructions in public controls or OCR.
        explicit_key = _instruction_key(instructions,
            r"restart|play\s+again|start\s+over|try\s+again" if role == "restart"
            else r"start|begin|play")
        for key in (named, *alternatives, explicit_key):
            if key and str(key).casefold() in allowed:
                add(key_action(str(key)), 2)

        # Priority 3: lifecycle buttons recognized and grounded by current OCR.
        visible_positions = [position for position in
            (recognition.button, *recognition.alternative_buttons) if position is not None]
        visible_positions.extend(((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
            for label, box in button_regions if label in lifecycle_labels)
        if allow_mouse:
            for position in visible_positions:
                add(click_action(position), 3)

        # A verified native action for this matching screen gets the first
        # opportunity, subject to current control and target checks.
        if isinstance(preferred_action, Mapping):
            preferred_keys = [str(value) for value in preferred_action.get("keys", ()) or ()]
            preferred_buttons = [str(value) for value in preferred_action.get("buttons", ()) or ()]
            preferred_position = preferred_action.get("mouse_position")
            grounded = preferred_position is None
            if preferred_position is not None:
                try:
                    px, py = (float(preferred_position[0]), float(preferred_position[1]))
                    grounded = any(abs(px - float(position[0])) <= .02 and
                        abs(py - float(position[1])) <= .02 for position in visible_positions)
                    grounded = grounded or any(label in lifecycle_labels and
                        box[0] <= px <= box[2] and box[1] <= py <= box[3]
                        for label, box in button_regions)
                except (TypeError, ValueError, IndexError):
                    grounded = False
            if (all(key.casefold() in allowed for key in preferred_keys) and
                    (not preferred_buttons or allow_mouse) and grounded and
                    (preferred_keys or preferred_buttons or preferred_action.get("wheel"))):
                add(preferred_action, 0)

        # Priority 5: controls specifically declared by the game engine.
        for key in (*declared, *lifecycle_keys):
            if key and str(key).casefold() in allowed:
                add(key_action(str(key)), 5)

        # Priority 6: generic lifecycle keys and remaining permitted controls.
        generic_keys = (["r", "Space", "Enter"] if role == "restart"
            else ["Space", "Enter"])
        if role == "start" and re.search(r"\bany\s+(?:keyboard\s+)?key\b", instructions, re.I):
            generic_keys.extend(allowed_keys)
        for key in generic_keys:
            if key and str(key).casefold() in allowed:
                add(key_action(str(key)), 6)

        return [action for _priority, action in sorted(ranked.values(), key=lambda item: item[0])]

    @staticmethod
    def _external_recognition(lifecycle: Mapping[str, Any] | None,
                           source_observation_id: str | None,
                           source_image_bytes: bytes | None,
                           current_image: Image.Image,
                           observation_id: str | None,
                           threshold: float, source_timestamp_s: float | None = None,
                           current_timestamp_s: float | None = None) -> LifecycleRecognition | None:
        """Accept asynchronous lifecycle OCR only for this or a matching frame."""
        if not isinstance(lifecycle, Mapping):
            return None
        state = str(lifecycle.get("state") or "unknown").casefold()
        if state not in {"start", "restart", "active"}:
            return None
        same_observation = bool(observation_id and source_observation_id and
            str(observation_id) == str(source_observation_id))
        source_image = None
        frame_matches = same_observation
        if not same_observation:
            if not isinstance(source_image_bytes, (bytes, bytearray)):
                return None
            try:
                source_image = Image.open(BytesIO(source_image_bytes)).convert("RGB")
            except (OSError, ValueError):
                return None
            frame_matches = _ocr_cache_matches(source_image, current_image, threshold)
        try:
            button_raw = lifecycle.get("button_coordinates_normalized")
            button = (tuple(float(value) for value in button_raw[:2])
                if isinstance(button_raw, (list, tuple)) and len(button_raw) >= 2 else None)
            if button is not None and not all(0.0 <= value <= 1.0 for value in button):
                button = None
        except (TypeError, ValueError):
            button = None
        button_candidates = []
        for value in lifecycle.get("button_candidates_normalized", ()) or ():
            try:
                position = (float(value[0]), float(value[1]))
            except (TypeError, ValueError, IndexError):
                continue
            if all(0.0 <= component <= 1.0 for component in position):
                button_candidates.append(position)
        positions = tuple(dict.fromkeys(position for position in (button,
            *button_candidates) if position is not None))
        button_regions = []
        for item in lifecycle.get("button_regions_normalized", ()) or ():
            if not isinstance(item, Mapping):
                continue
            label = str(item.get("label") or "")
            raw_box = item.get("bbox")
            try:
                box = tuple(float(value) for value in raw_box)
            except (TypeError, ValueError):
                continue
            if len(box) == 4 and 0 <= box[0] < box[2] <= 1 and 0 <= box[1] < box[3] <= 1:
                button_regions.append((label, box))
        recognition = LifecycleRecognition(state, str(lifecycle.get("text") or ""), button,
            str(lifecycle["restart_key"]) if lifecycle.get("restart_key") else None,
            str(lifecycle["start_key"]) if lifecycle.get("start_key") else None,
            alternative_buttons=tuple(position for position in positions if position != button),
            button_regions_normalized=tuple(button_regions))
        source_is_fresh = (state == "active" and
            isinstance(source_timestamp_s, (int, float)) and
            isinstance(current_timestamp_s, (int, float)) and
            0 <= float(current_timestamp_s) - float(source_timestamp_s) <= 1.5 and
            bool(_ACTIVE_HUD.search(str(lifecycle.get("text") or ""))))
        if not frame_matches and source_is_fresh:
            frame_matches = True
        if not frame_matches:
            # OCR can finish after a menu frame has changed elsewhere, for
            # example while animated art moves. Keep delayed lifecycle evidence
            # only if its OCR-labeled recovery target is still visually present.
            action = ({"click_coordinates": button} if button is not None else None)
            if (state not in {"start", "restart"} or source_image is None or
                    not _recovery_target_matches(source_image, current_image,
                        action, (recognition,), threshold)):
                return None
        return recognition

    def observe(self, image_bytes: bytes, *, elapsed_s: float, observation_id: str | None,
                instructions: str = "", allowed_keys: Sequence[str] = (),
                lifecycle_keys: Sequence[str] = (), start_keys: Sequence[str] = (),
                restart_keys: Sequence[str] = (), allow_mouse: bool = True,
                previous_execution_status: str | None = None,
                previous_execution_attempt_id: str | None = None,
                previous_execution_action: Mapping[str, Any] | None = None,
                previous_execution_dispatched: bool = False,
                previous_execution_pending: bool = False,
                lifecycle_ocr: Mapping[str, Any] | None = None,
                lifecycle_ocr_observation_id: str | None = None,
                lifecycle_ocr_image_bytes: bytes | None = None,
                lifecycle_ocr_source_timestamp_s: float | None = None,
                decoded_image: Image.Image | None = None
                ) -> StartRestartDecision:
        """Assess lifecycle and return at most one grounded recovery input."""
        if decoded_image is not None:
            image = decoded_image.convert("RGB")
        else:
            try:
                image = Image.open(BytesIO(image_bytes)).convert("RGB")
            except (OSError, ValueError):
                return StartRestartDecision(self.state, self._owns_recovery_input(), reason="invalid screenshot")
        initial = not self._samples
        observation_key = observation_id or f"t:{elapsed_s:.6f}"
        prior_observed_image = self._last_observed_image
        self._last_observed_image = image.copy()
        if initial:
            self._samples = [(float(elapsed_s), image.copy(), observation_key)]
            self._last_assessment_at = float(elapsed_s)
        was_recovering = self.state in {"start", "restart"}
        stable = initial or self._stable(image, float(elapsed_s), observation_key)
        lifecycle_recognition = self._external_recognition(lifecycle_ocr,
            lifecycle_ocr_observation_id, lifecycle_ocr_image_bytes, image,
            observation_id, self.similarity_threshold,
            lifecycle_ocr_source_timestamp_s, float(elapsed_s))
        recovery_fresh = was_recovering and observation_key != self._last_recovery_observation_id
        if recovery_fresh:
            self._last_recovery_observation_id = observation_key
        terminal_statuses = {"completed", "failed", "partial", "mismatch",
            "interrupted", "unverified", "unavailable"}
        verification_deadline = None
        if self._previous_attempt is not None:
            attempt_action = self._previous_attempt.get("action") or {}
            try:
                duration_s = max(0.0, float(attempt_action.get("duration_ms", 100)) / 1000)
            except (TypeError, ValueError):
                duration_s = .1
            deadline_s = self._previous_attempt.get("verification_deadline_s")
            if deadline_s is None:
                deadline_s = float(self._previous_attempt.get("elapsed_s", elapsed_s)) + \
                    max(.5, duration_s) + 1.0
                self._previous_attempt["verification_deadline_s"] = deadline_s
            verification_deadline = float(deadline_s)
        if (self._previous_attempt is not None and
                previous_execution_attempt_id == self._previous_attempt.get("attempt_id") and
                previous_execution_status == "not_dispatched"):
            # A proposal rejected before physical input did not test this
            # recovery control. Retain its candidate position and retry it.
            self._previous_attempt = None
            if (self._deferred_execution_feedback is not None and
                    self._deferred_execution_feedback.get("attempt_id") ==
                    previous_execution_attempt_id):
                self._deferred_execution_feedback = None
        if (self._previous_attempt is not None and
                previous_execution_attempt_id == self._previous_attempt.get("attempt_id") and
                previous_execution_status in terminal_statuses):
            self._deferred_execution_feedback = {
                "attempt_id": previous_execution_attempt_id,
                "status": previous_execution_status}
            if (self.state in {"start", "restart"} and
                    previous_execution_status == "completed" and
                    previous_execution_dispatched):
                self._yield_gameplay_after_attempt = True
        if (self._previous_attempt is not None and verification_deadline is not None and
                float(elapsed_s) >= verification_deadline and
                not (previous_execution_attempt_id == self._previous_attempt.get("attempt_id")
                    and previous_execution_status in terminal_statuses) and
                not (self._deferred_execution_feedback is not None and
                    self._deferred_execution_feedback.get("attempt_id") ==
                        self._previous_attempt.get("attempt_id"))):
            previous_execution_attempt_id = str(self._previous_attempt.get("attempt_id"))
            previous_execution_status = "unavailable"
            previous_execution_pending = False
            self._deferred_execution_feedback = None
        if (not stable and not recovery_fresh and
                not (lifecycle_recognition is not None and
                    lifecycle_recognition.state in {"start", "restart"}) and
                not (self.state == "unknown" and previous_execution_status == "completed"
                    and isinstance(previous_execution_action, Mapping) and
                    (previous_execution_action.get("keys") or
                     previous_execution_action.get("buttons"))) and
                not (self.asynchronous_ocr and self.state == "active")):
            return StartRestartDecision(self.state,
                self._owns_recovery_input(), reason="awaiting stable screenshots")
        recognition = lifecycle_recognition or LifecycleRecognition("unknown", "")
        raw_observation_id = observation_key if lifecycle_recognition is not None else None
        raw_source_observation_id = (str(lifecycle_ocr_observation_id)
            if lifecycle_recognition is not None and lifecycle_ocr_observation_id else None)
        self._last_raw_recognition = lifecycle_recognition
        self._last_raw_recognition_observation_id = raw_observation_id
        self._last_raw_recognition_source_observation_id = raw_source_observation_id
        recognition = self._apply_visual_reference(recognition, image,
            observation_id=observation_key, elapsed_s=float(elapsed_s))
        if (recognition.state == "active" and
                not _ACTIVE_HUD.search(recognition.text)):
            recognition = LifecycleRecognition("unknown", recognition.text,
                recognition.button, recognition.restart_key, recognition.start_key,
                recognition.alternative_restart_keys, recognition.alternative_start_keys,
                recognition.alternative_buttons, recognition.button_regions_normalized)
        start_reference_similarity = None
        current_ocr_source = (lifecycle_ocr_observation_id == observation_key)
        if (self.state == "active" and
                (recognition.state != "active" or not current_ocr_source) and
                self._reference_start is not None):
            start_reference_similarity = _visual_similarity(self._reference_start, image)
        self._last_start_reference_similarity = start_reference_similarity
        self._samples = self._samples[-SAMPLES_REQUIRED:]
        self._last_recognition = recognition
        deferred = self._deferred_execution_feedback
        deferred_attempt_id = None
        if (deferred is not None and self._previous_attempt is not None and
                deferred.get("attempt_id") == self._previous_attempt.get("attempt_id")):
            previous_execution_attempt_id = str(deferred["attempt_id"])
            previous_execution_status = str(deferred["status"])
            deferred_attempt_id = str(deferred["attempt_id"])
        matched_attempt = (self._previous_attempt is not None and
            previous_execution_attempt_id == self._previous_attempt.get("attempt_id"))
        if matched_attempt and previous_execution_status in terminal_statuses:
            attempt_id = str(self._previous_attempt.get("attempt_id"))
            if not any(item.get("attempt_id") == attempt_id
                    for item in self._recovery_attempt_history):
                self._recovery_attempt_history.append({"attempt_id": attempt_id,
                    "action": dict(self._previous_attempt.get("action") or {}),
                    "status": str(previous_execution_status),
                    "screen_generation": int(getattr(
                        self, "_recovery_screen_generation", 0))})
        if matched_attempt and previous_execution_status == "completed":
            source = self._previous_attempt.get("screen_reference")
            if source is not None:
                self._last_confirmed_action = {
                    "action": dict(self._previous_attempt["action"]),
                    "screen_reference": source,
                    "source_observation_id": self._previous_attempt.get("source_observation_id"),
                    "state": self._previous_attempt["state"],
                    "dispatch_confirmed": bool(previous_execution_dispatched)}
        prior_state = self.state
        lifecycle_state_changed = False
        if self.state == "unknown":
            action_has_input = bool(isinstance(previous_execution_action, Mapping) and
                (previous_execution_action.get("keys") or
                 previous_execution_action.get("buttons")))
            action_changed_screen = (prior_observed_image is not None and
                previous_execution_status == "completed" and action_has_input and
                _visual_similarity(prior_observed_image, image) < self.similarity_threshold)
            if recognition.state == "unknown" and action_changed_screen:
                # Unknown is a conservative startup state. A completed, correlated
                # native input followed by a visibly changed frame establishes the
                # gameplay handoff without requiring OCR/HUD recognition.
                self.state = "active"
                self._has_been_active = True
                return StartRestartDecision("active", False,
                    reason="completed gameplay input changed unknown screen",
                    transition_confirmed=True, active_evidence_current=True,
                    active_observation_id=observation_key)
            self.state = recognition.state
            if self.state == "start":
                self._reference_start = image.copy()
                self._reference_start_observation_id = observation_key
            elif self.state == "active":
                self._has_been_active = True
        elif self.state == "active":
            # A coarse visual match to the initial screen is not enough to
            # override an active controller state. Static game backgrounds can
            # match the start reference even when the current OCR is delayed or
            # inconclusive. Require positive lifecycle recognition before the
            # reference can accelerate this transition.
            returned_to_start = (recognition.state == "start" and
                start_reference_similarity is not None and
                start_reference_similarity >= self.similarity_threshold)
            recognized_start_screen = (recognition.state == "start" and
                (returned_to_start or (stable and
                    (not _ACTIVE_HUD.search(recognition.text) or
                     _has_explicit_start_prompt(recognition.text)))))
            if recognition.state == "restart" or recognized_start_screen or returned_to_start:
                next_state = ("restart" if self._has_been_active and
                    (recognized_start_screen or returned_to_start) else
                    recognition.state if recognition.state in {"restart", "start"} else "restart")
                lifecycle_state_changed = next_state != self.state
                self.state = next_state
                # Capture the new opportunity before the pending-native-action
                # gate below can return. On the next observation prior_state
                # already equals this lifecycle state, so deferred candidate
                # initialization cannot reliably detect the context change.
                self._recovery_from = image.copy()
                self._recovery_screen_image = image.copy()
                self._recovery_context_initialized = False
                self._recovery_started_at = float(elapsed_s)
                # Confirmed input from the previous lifecycle cycle cannot
                # establish progress for this new recovery opportunity.
                self._last_confirmed_action = None
        elif self.state in {"start", "restart"}:
            if recognition.state in {"start", "restart"}:
                # Distinct lifecycle screens can be sequential steps in one
                # recovery opportunity, such as a defeat dialog followed by a
                # menu. Keep the opportunity reference, but refresh candidates
                # for the new classification after any pending native action
                # finishes.
                next_state = ("restart" if recognition.state == "start" and
                    self._has_been_active else recognition.state)
                if next_state != self.state or recognition.state != prior_state:
                    self._recovery_candidates_dirty = True
                    lifecycle_state_changed = True
                self.state = next_state
            active_evidence = (recognition.state == "active" and
                bool(_ACTIVE_HUD.search(recognition.text)))
            recovery_progress = (recognition.state == "unknown" and
                ((self._last_confirmed_action is not None and
                    self._last_confirmed_action.get("dispatch_confirmed")) or
                    matched_attempt and previous_execution_dispatched) and
                self._recovery_from is not None and
                _visual_similarity(self._recovery_from, image) < self.similarity_threshold)
            if recovery_progress:
                # A changed screen establishes recovery progress, not active
                # gameplay. A completed start attempt has already yielded
                # input while its transition is assessed; preserve that yield
                # when OCR cannot classify the new screen. Explicit lifecycle
                # cues or a grounded candidate below can still reacquire it.
                self._active_confirmations = 0
                self._recovery_candidates_dirty = True
                if matched_attempt and previous_execution_dispatched:
                    self._previous_attempt = None
                    self._yield_gameplay_after_attempt = True
                    self._deferred_execution_feedback = None
                if self._yield_gameplay_after_attempt and prior_state in {"start", "restart"}:
                    # A changed, unclassified screen after the start input
                    # is a gameplay handoff. Declared lifecycle keys alone
                    # do not establish that another recovery screen exists.
                    self._confirm_active_handoff(image, float(elapsed_s))
                    self._recovery_screen_image = image.copy()
                    return StartRestartDecision("active", False,
                        reason="completed lifecycle input yielded gameplay",
                        transition_confirmed=True, active_evidence_current=True,
                        active_observation_id=observation_key,
                        visual_reference_matches=self.last_visual_reference_matches)
            if active_evidence:
                recognized_observation_id = (lifecycle_ocr_observation_id
                    if lifecycle_recognition is not None and lifecycle_ocr_observation_id
                    else observation_id)
                if recognized_observation_id != self._active_observation_id:
                    self._active_observation_id = recognized_observation_id
                    self._active_confirmations += 1
                confirmed_handoff = (matched_attempt and
                    previous_execution_status == "completed" and
                    previous_execution_dispatched)
                if self._active_confirmations >= (1 if confirmed_handoff else 2):
                    self._confirm_active_handoff(image, float(elapsed_s))
                    return StartRestartDecision("active", False, reason="active screen transition confirmed",
                        transition_confirmed=True, active_evidence_current=True,
                        active_observation_id=observation_key,
                        visual_reference_matches=self.last_visual_reference_matches)
                if matched_attempt and previous_execution_status == "completed":
                    # Physical completion has already been correlated. Retire
                    # the attempt now so a later OCR-ready observation can
                    # confirm the transition without the runtime's expired
                    # action ID being required again.
                    self._previous_attempt = None
                return StartRestartDecision(self.state, self._owns_recovery_input(),
                    reason="awaiting fresh active-game confirmation")
            else:
                self._active_confirmations = 0

        if self.state == "active":
            current_active = ((recognition.state == "active" and current_ocr_source) or
                start_reference_similarity is None or
                start_reference_similarity < self.similarity_threshold)
            return StartRestartDecision("active", False,
                reason="active gameplay confirmed" if prior_state != "unknown" else "no lifecycle cue",
                active_evidence_current=current_active,
                active_observation_id=observation_key if current_active else None,
                start_reference_similarity=start_reference_similarity,
                visual_reference_matches=self.last_visual_reference_matches)
        if self.state not in {"start", "restart"}:
            return StartRestartDecision("unknown", False, reason="lifecycle state unverified")

        # The runtime may still be completing a native action when the
        # lifecycle screen is first recognized. Do not create a recovery attempt
        # that the integration layer cannot dispatch until that action ends.
        if previous_execution_pending:
            return StartRestartDecision(self.state, True,
                reason="waiting for prior native execution")

        new_recovery_context = (not was_recovering or
            not self._recovery_context_initialized)
        if new_recovery_context:
            recovery_context_changed = not was_recovering
            if recovery_context_changed:
                self._deferred_execution_feedback = None
            self._recovery_attempt_history = []
            self._recovery_screen_generation = int(getattr(
                self, "_recovery_screen_generation", 0)) + 1
            self._candidates = self._candidates_for_current(recognition, allowed_keys,
                lifecycle_keys, start_keys, restart_keys, allow_mouse, instructions)
            self._candidate_index = 0
            self._candidate_failures = 0
            self._awaiting_transition = 0
            self._yield_gameplay_after_attempt = False
            self._previous_attempt = None
            self._recovery_candidates_dirty = False
            self._active_confirmations = 0
            self._active_observation_id = None
            self._last_recovery_observation_id = observation_key
            if recovery_context_changed or self._recovery_from is None:
                self._recovery_from = image.copy()
                self._recovery_started_at = float(elapsed_s)
                self._last_confirmed_action = None
            self._recovery_screen_image = image.copy()
            self._recovery_context_initialized = True

        screen_changed = (self._recovery_candidates_dirty or
            self._recovery_screen_image is not None and
            not _ocr_cache_matches(self._recovery_screen_image, image,
                self.similarity_threshold))

        advance_to_untried = False
        if self._previous_attempt is not None:
            matched_attempt = (previous_execution_attempt_id ==
                self._previous_attempt.get("attempt_id"))
            if not matched_attempt:
                return StartRestartDecision(self.state, True,
                    reason="execution evidence belongs to another recovery action")
            if screen_changed and previous_execution_status in terminal_statuses:
                # The current screen has changed since this action was chosen.
                # Retire its correlation before deriving a new candidate pool
                # from the new screen, rather than retrying an obsolete target.
                self._previous_attempt = None
                if (self._deferred_execution_feedback is not None and
                        self._deferred_execution_feedback.get("attempt_id") == deferred_attempt_id):
                    self._deferred_execution_feedback = None
            if screen_changed and previous_execution_status in terminal_statuses:
                # Candidate refresh below will replace the old screen's pool.
                pass
            elif previous_execution_status == "completed":
                # The state classifier above has already had a chance to confirm
                # a transition. If the old lifecycle cue remains, retry this
                # candidate once, then move to another supported control.
                self._candidate_failures += 1
                if self._candidate_failures < 2:
                    self._previous_attempt = None
                    self._awaiting_transition = 2 if self._active_confirmations == 0 else 0
                    if (self._deferred_execution_feedback is not None and
                            self._deferred_execution_feedback.get("attempt_id") == deferred_attempt_id):
                        self._deferred_execution_feedback = None
                    return StartRestartDecision(self.state, self._owns_recovery_input(),
                        reason="waiting for recovery transition")
            elif previous_execution_status in {
                    "failed", "partial", "mismatch", "interrupted", "unverified",
                    "unavailable"}:
                self._candidate_failures += 1
                advance_to_untried = True
                if self._yield_gameplay_after_attempt:
                    self._awaiting_transition = 2
            else:
                return StartRestartDecision(self.state, True, reason="waiting for execution evidence")
            if ((self._candidate_failures >= 1 and previous_execution_status != "completed") or
                    self._candidate_failures >= 2):
                self._candidate_index += 1
                self._candidate_failures = 0
                advance_to_untried = True
            self._previous_attempt = None
            if (self._deferred_execution_feedback is not None and
                    self._deferred_execution_feedback.get("attempt_id") == deferred_attempt_id):
                self._deferred_execution_feedback = None

        if screen_changed:
            meaningful_transition = (lifecycle_state_changed and was_recovering and
                not new_recovery_context)
            if meaningful_transition:
                self._recovery_screen_generation = int(getattr(
                    self, "_recovery_screen_generation", 0)) + 1
                self._candidate_failures = 0
                self._awaiting_transition = 0
            old_candidates = list(self._candidates)
            old_selected = (old_candidates[self._candidate_index]
                if 0 <= self._candidate_index < len(old_candidates) else None)
            refreshed = self._candidates_for_current(recognition, allowed_keys,
                lifecycle_keys, start_keys, restart_keys, allow_mouse, instructions)
            allowed = {str(key).casefold() for key in
                (*allowed_keys, *lifecycle_keys, *start_keys, *restart_keys) if key}
            retained = []
            for candidate in old_candidates:
                keys = candidate.get("keys", ())
                buttons = candidate.get("buttons", ())
                if (all(str(key).casefold() in allowed for key in keys) and
                        (not buttons or allow_mouse)):
                    retained.append(candidate)
            refreshed_ids = {json.dumps(candidate, sort_keys=True,
                separators=(",", ":")) for candidate in refreshed}
            self._candidates = [*refreshed, *(candidate for candidate in retained
                if json.dumps(candidate, sort_keys=True, separators=(",", ":"))
                not in refreshed_ids and not candidate.get("buttons"))]
            if meaningful_transition:
                self._candidate_index = 0
            else:
                old_identity = (json.dumps(old_selected, sort_keys=True,
                    separators=(",", ":")) if old_selected is not None else None)
                selected_index = next((index for index, candidate in
                    enumerate(self._candidates) if json.dumps(candidate, sort_keys=True,
                        separators=(",", ":")) == old_identity), None)
                if selected_index is None:
                    selected_index = self._next_untried_candidate_index(self._candidates)
                self._candidate_index = selected_index
            self._recovery_screen_image = image.copy()
            self._recovery_candidates_dirty = False
        else:
            old_candidates = list(self._candidates)
            old_selected = (old_candidates[self._candidate_index]
                if 0 <= self._candidate_index < len(old_candidates) else None)
            refreshed = self._candidates_for_current(recognition, allowed_keys,
                lifecycle_keys, start_keys, restart_keys, allow_mouse, instructions)
            allowed = {str(key).casefold() for key in
                (*allowed_keys, *lifecycle_keys, *start_keys, *restart_keys) if key}
            retained = [candidate for candidate in old_candidates
                if all(str(key).casefold() in allowed
                    for key in candidate.get("keys", ())) and
                    (not candidate.get("buttons") or allow_mouse)]
            refreshed_ids = {json.dumps(candidate, sort_keys=True,
                separators=(",", ":")) for candidate in refreshed}
            self._candidates = [*refreshed, *(candidate for candidate in retained
                if json.dumps(candidate, sort_keys=True, separators=(",", ":"))
                not in refreshed_ids and not candidate.get("buttons"))]
            if old_selected is not None:
                old_identity = json.dumps(old_selected, sort_keys=True,
                    separators=(",", ":"))
                selected_index = next((index for index, candidate in
                    enumerate(self._candidates) if json.dumps(candidate, sort_keys=True,
                        separators=(",", ":")) == old_identity), None)
                self._candidate_index = (selected_index if selected_index is not None else
                    self._next_untried_candidate_index(self._candidates))
            else:
                self._candidate_index = self._next_untried_candidate_index(self._candidates)
        if advance_to_untried:
            self._candidate_index = self._next_untried_candidate_index(self._candidates)

        if self._awaiting_transition > 0:
            self._awaiting_transition -= 1
            if self._awaiting_transition > 0:
                return StartRestartDecision(self.state, self._owns_recovery_input(),
                    reason="waiting for recovery transition")

        if self._candidates and self._candidate_index >= len(self._candidates):
            return StartRestartDecision(self.state, False,
                reason="recovery candidates exhausted")
        if not self._candidates:
            if self._last_confirmed_action is not None:
                return StartRestartDecision(self.state, self._owns_recovery_input(),
                    reason="recovery progress observed; awaiting active confirmation")
            return StartRestartDecision(self.state, False,
                reason="no supported recovery control")
        if (self._deferred_execution_feedback is not None and
                self._deferred_execution_feedback.get("attempt_id") !=
                (self._previous_attempt or {}).get("attempt_id")):
            self._deferred_execution_feedback = None
        action = self._candidates[self._candidate_index]
        attempt_id = uuid.uuid4().hex
        self._yield_gameplay_after_attempt = False
        try:
            duration_s = max(0.0, float(action.get("duration_ms", 100)) / 1000)
        except (TypeError, ValueError):
            duration_s = .1
        self._previous_attempt = {"action": action, "elapsed_s": float(elapsed_s),
            "attempt_id": attempt_id, "state": self.state, "screen_reference": image.copy(),
            "source_observation_id": observation_id,
            "verification_deadline_s": float(elapsed_s) + max(.5, duration_s) + 1.0}
        return StartRestartDecision(self.state, True, action=action,
            reason="grounded lifecycle recovery", attempt_id=attempt_id)

    def _candidates_for_current(self, recognition, allowed_keys, lifecycle_keys,
                                start_keys, restart_keys, allow_mouse, instructions):
        preferred = (self._matched_recovery_reference.get("action")
            if self._matched_recovery_reference is not None else None)
        candidate_recognition = recognition
        if recognition.state not in {"start", "restart"}:
            candidate_recognition = LifecycleRecognition(self.state, recognition.text,
                recognition.button, recognition.restart_key, recognition.start_key,
                recognition.alternative_restart_keys, recognition.alternative_start_keys,
                recognition.alternative_buttons, recognition.button_regions_normalized)
        candidates = self._build_candidates(candidate_recognition, allowed_keys=allowed_keys,
            lifecycle_keys=lifecycle_keys, start_keys=start_keys,
            restart_keys=restart_keys, allow_mouse=allow_mouse, instructions=instructions,
            preferred_action=preferred)
        attempted = {json.dumps(item.get("action"), sort_keys=True, separators=(",", ":"))
            for item in self._recovery_attempt_history
            if isinstance(item, Mapping) and isinstance(item.get("action"), Mapping) and
            item.get("screen_generation", getattr(self,
                "_recovery_screen_generation", 0)) == getattr(self,
                    "_recovery_screen_generation", 0)}
        untried = [candidate for candidate in candidates if json.dumps(candidate,
            sort_keys=True, separators=(",", ":")) not in attempted]
        tried = [candidate for candidate in candidates if json.dumps(candidate,
            sort_keys=True, separators=(",", ":")) in attempted]
        if untried:
            candidates = [*untried, *tried]
        return candidates

    def _next_untried_candidate_index(self, candidates):
        attempted = {json.dumps(item.get("action"), sort_keys=True,
            separators=(",", ":")) for item in self._recovery_attempt_history
            if isinstance(item, Mapping) and item.get("screen_generation",
                self._recovery_screen_generation) == self._recovery_screen_generation}
        return next((index for index, candidate in enumerate(candidates)
            if json.dumps(candidate, sort_keys=True, separators=(",", ":"))
                not in attempted), len(candidates))

