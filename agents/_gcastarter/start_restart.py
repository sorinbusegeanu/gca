"""Independent CPU lifecycle recognition and recovery policy for GCA Starter V2.

This module only reads screenshots and public controls.  It returns one native
input proposal at a time; the GGA runtime remains responsible for dispatch and
the shared execution verifier supplies physical confirmation on the next call.
"""
from __future__ import annotations

from dataclasses import dataclass
from concurrent.futures import Future, ThreadPoolExecutor
from io import BytesIO
import json
import math
from pathlib import Path
import re
from difflib import SequenceMatcher
import shutil
import subprocess
import time
import uuid
from difflib import SequenceMatcher
from typing import Any, Mapping, Sequence

from PIL import Image, ImageChops, ImageEnhance, ImageOps, ImageStat


SAMPLE_INTERVAL_S = 0.20
SIMILARITY_THRESHOLD = 0.80
SAMPLES_REQUIRED = 3
RECOVERY_REFERENCE_THRESHOLD = 0.80
OCR_TOTAL_BUDGET_S = 5.0
OCR_PASS_TIMEOUT_S = 3.0
MAX_BUTTON_OCR_ATTEMPTS = 3
OCR_LOCAL_REGION_SIZE = (90, 60)
OCR_LOCAL_CHANGE_THRESHOLD = 10.0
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
_START_TEXT = re.compile(r"\b(title screen|start game|new game|click to start)\b", re.I)
_RESTART_TEXT = re.compile(r"\b(game over|you died|try again|play again|mission\s*success|mission\s*complete|level\s*complete|victory)\b", re.I)
_COMPLETION_TEXT = re.compile(r"\b(congratulations?|you win|earned\s+(?:a\s+)?reward|level\s*complete|mission\s*complete|victory)\b", re.I)
_ACTIVE_HUD = re.compile(r"\b(?:score|health|lives?|energy|level|time)\s*[:#]?\s*\d+", re.I)
_BUTTON = re.compile(r"\b(ok|start|begin|play|continue|restart|try again|play again)\b", re.I)


def _fuzzy_phrase(text: str, phrase: str) -> bool:
    """Match word-level OCR typos without turning unrelated text into cues."""
    words = re.findall(r"[a-z0-9]+", text.casefold())
    target = phrase.casefold().split()
    if len(words) < len(target) or not target:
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

    for offset in range(len(words) - len(target) + 1):
        candidate = words[offset:offset + len(target)]
        if all(word == expected or (min(len(word), len(expected)) >= 4 and
                one_edit_apart(word, expected))
                for word, expected in zip(candidate, target)):
            return True
    return False


def _lifecycle_cues(text: str) -> tuple[bool, bool]:
    restart = bool(_RESTART_TEXT.search(text) or _COMPLETION_TEXT.search(text)) or any(
        _fuzzy_phrase(text, phrase) for phrase in (
            "game over", "try again", "play again", "you died", "mission complete",
            "mission success", "level complete", "you win", "congratulations"))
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
    elif start_cue:
        state = "start"
    elif menu_start:
        state = "start"
    elif active_hud:
        state = "active"
    elif button is not None and (re.search(r"\b(?:play|start|begin|continue)\b", text, re.I)
            or _has_start_context(text)):
        # A labeled button is positive lifecycle evidence only when it is
        # visually grounded by a detected button rectangle above. This accepts
        # a sparse initial screen whose only OCR text is "Play".
        state = "start"
    else:
        state = "unknown"
    restart_key = (_normalize_key(restart_match.group(1)) if restart_match else
        _instruction_key(text, r"restart|play\s+again|start\s+over|try\s+again"))
    start_key = (_normalize_key(start_match.group(1)) if start_match and
        start_match.group(1).casefold() != "any key" else
        _instruction_key(text, r"start|begin|play"))
    button_regions = tuple((label, (float(box[0]) / image_size[0],
        float(box[1]) / image_size[1], float(box[2]) / image_size[0],
        float(box[3]) / image_size[1])) for label, box in verified_buttons
        if image_size[0] > 0 and image_size[1] > 0)
    return LifecycleRecognition(state, text, button, restart_key, start_key,
        alternative_buttons=tuple(position for _label, position in button_candidates[1:]),
        button_regions_normalized=button_regions)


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


def _visual_button_label(image_bytes: bytes, *, deadline: float | None = None) -> tuple[str, tuple[int, int, int, int]] | None:
    """OCR labels only inside visually detected rectangular button candidates."""
    try:
        import cv2
        import numpy as np
        image = Image.open(BytesIO(image_bytes)).convert("RGB")
        array = np.asarray(image)
        height, width = array.shape[:2]
        bounds_list = _visual_button_rectangles(array)
        executable = shutil.which("tesseract")
        if not executable:
            return None
        seen = set()
        attempts = 0
        for bounds in bounds_list:
            x, y, x1, y1 = bounds
            w, h = x1 - x, y1 - y
            if attempts >= MAX_BUTTON_OCR_ATTEMPTS:
                break
            if deadline is not None and time.monotonic() >= deadline:
                break
            bounds = (x, y, x + w, y + h)
            if any(all(abs(bounds[i] - prior[i]) < 8 for i in range(4))
                    for prior in seen):
                continue
            seen.add(bounds)
            pad_x, pad_y = max(2, w // 20), max(2, h // 8)
            crop = image.crop((max(0, x - pad_x), max(0, y - pad_y),
                min(width, x + w + pad_x), min(height, y + h + pad_y)))
            crop = ImageOps.grayscale(crop).resize((crop.width * 4, crop.height * 4),
                Image.Resampling.LANCZOS)
            buffer = BytesIO()
            crop.save(buffer, format="PNG")
            attempts += 1
            timeout = (min(OCR_PASS_TIMEOUT_S, max(.01, deadline - time.monotonic()))
                if deadline is not None else OCR_PASS_TIMEOUT_S)
            try:
                result = subprocess.run([executable, "stdin", "stdout", "--psm", "7"],
                    input=buffer.getvalue(), stdout=subprocess.PIPE,
                    stderr=subprocess.DEVNULL, timeout=timeout, check=False)
            except subprocess.TimeoutExpired:
                continue
            label = re.sub(r"[^a-z ]", "", result.stdout.decode("utf-8", "replace").casefold()).strip()
            labels = ("ok", "start", "begin", "play", "continue", "restart", "try again", "play again")
            if any(SequenceMatcher(None, label, target).ratio() >= .90 for target in labels):
                return label, bounds
    except (ImportError, OSError, ValueError, subprocess.SubprocessError):
        return None
    return None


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
            if 1.4 <= ratio <= 8.0 and .004 <= area_fraction <= .12:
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
                recognition_ready: bool = True) -> list[dict[str, Any]]:
        # The policy already runs the independent StartRestart recognizer on
        # this screenshot. Reuse that screenshot-only result here: repeating
        # Tesseract synchronously can push the policy callback past the GGA
        # decision deadline, so no recovery input is dispatched. Direct
        # evaluator users may omit it and retain independent recognition.
        if recognition is None and recognition_ready:
            recognition = evaluate_lifecycle_evidence(image_bytes)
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
        visual_transition = bool(self.pending is not None and self._action_confirmed and
            image is not None and self._pending_source_image is not None and
            raw_state == "unknown" and
            _visual_similarity(self._pending_source_image, image) < SIMILARITY_THRESHOLD)
        active_candidate = raw_state == "active" or visual_transition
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


def _ocr(image_bytes: bytes) -> tuple[str, list[tuple[str, tuple[int, int, int, int]]]]:
    executable = shutil.which("tesseract")
    if not executable:
        return "", []
    try:
        image = Image.open(BytesIO(image_bytes)).convert("RGB")
        deadline = time.monotonic() + OCR_TOTAL_BUDGET_S
        gray = ImageOps.grayscale(image)

        # Keep the proven V2.4.0 pass first: contrast-enhanced source resolution,
        # sparse-text segmentation. Escalate only when its evidence is unclear.
        primary = _run_ocr_pass(executable,
            ImageEnhance.Contrast(gray).enhance(1.6), scale=1, psm="11",
            deadline=deadline)
        results = [primary] if primary is not None else []
        primary_state = (_classify_lifecycle(primary[0], primary[1], image.size).state
            if primary is not None else "unknown")
        if primary is not None and primary_state in {"start", "restart"}:
            grounded_boxes = _ground_ocr_button_labels_in_visual_rectangles(
                primary[1], image_bytes)
            if _classify_lifecycle(primary[0], grounded_boxes, image.size).button:
                return primary[0], grounded_boxes
            primary_recognition = _classify_lifecycle(primary[0], primary[1], image.size)
            if (primary_recognition.button is None and
                    _BUTTON.search(primary[0]) and _has_start_context(primary[0])):
                visual_button = _visual_button_label(bytes(image_bytes), deadline=deadline)
                if visual_button is not None:
                    label, bounds = visual_button
                    return primary[0], [*primary[1], (f"BUTTON:{label}", bounds)]
            return primary[0], primary[1]
        if (primary is not None and not _START_KEY.search(primary[0]) and
                _has_start_context(primary[0]) and _BUTTON.search(primary[0])):
            visual_button = _visual_button_label(bytes(image_bytes), deadline=deadline)
            if visual_button is not None:
                label, bounds = visual_button
                boxes = [*primary[1], (f"BUTTON:{label}", bounds)]
                if _classify_lifecycle(primary[0], boxes, image.size).state == "start":
                    return primary[0], boxes

        # Busy pixel-art screens obscure short instructions in whole-frame OCR.
        # Detect text-line shapes from the image, then OCR only a bounded number
        # of high-contrast lines before trying broader preprocessing.
        line_results = _ocr_text_lines(executable, image, deadline=deadline)
        results.extend(line_results)
        contextual_lines = [result for result in line_results
            if _classify_lifecycle(result[0], result[1], image.size).state
            in {"start", "restart"}]
        if contextual_lines:
            chosen = max(contextual_lines, key=lambda result: result[2])
            return chosen[0], chosen[1]

        upscaled = gray.resize((max(1, gray.width * 2), max(1, gray.height * 2)),
            Image.Resampling.LANCZOS)
        thresholded = upscaled.point(lambda value: 255 if value >= 155 else 0)
        # These alternatives target low-resolution/low-contrast text seen in the
        # retained Blarglike title and are run only after an inconclusive pass.
        for prepared, scale, psm in ((upscaled, 2, "11"), (thresholded, 2, "6")):
            if time.monotonic() >= deadline:
                break
            candidate = _run_ocr_pass(executable, prepared, scale=scale, psm=psm,
                deadline=deadline)
            if candidate is not None:
                results.append(candidate)

        contextual = [result for result in results
            if _classify_lifecycle(result[0], result[1], image.size).state
            in {"start", "restart"}]
        active = [result for result in results
            if _classify_lifecycle(result[0], result[1], image.size).state == "active"]
        pool = contextual or active or [result for result in results if result[0].strip()]
        best_text, best_boxes, _confidence = max(pool,
            key=lambda result: result[2], default=("", [], 0.0))
        has_explicit_start = bool(_START_KEY.search(best_text) or _START_TEXT.search(best_text))
        if (not has_explicit_start and _has_start_context(best_text) and
                _BUTTON.search(best_text) and time.monotonic() < deadline):
            visual_button = _visual_button_label(bytes(image_bytes), deadline=deadline)
            if visual_button is not None:
                label, bounds = visual_button
                best_boxes.append((f"BUTTON:{label}", bounds))
        return best_text, _ground_ocr_button_labels_in_visual_rectangles(
            best_boxes, image_bytes)
    except (OSError, ValueError):
        return "", []


def _ocr_text_lines(executable: str, image: Image.Image, *, deadline: float):
    try:
        import cv2
        import numpy as np
    except ImportError:
        return []
    if time.monotonic() >= deadline:
        return []
    array = np.asarray(image.convert("RGB"))
    gray = cv2.cvtColor(array, cv2.COLOR_RGB2GRAY)
    _, binary = cv2.threshold(gray, 155, 255, cv2.THRESH_BINARY)
    horizontal_span = max(3, image.width // 64)
    merged = cv2.morphologyEx(binary, cv2.MORPH_CLOSE,
        cv2.getStructuringElement(cv2.MORPH_RECT, (horizontal_span, 3)))
    count, _labels, stats, _centroids = cv2.connectedComponentsWithStats(merged, 8)
    candidates = []
    for x, y, width, height, area in stats[1:count]:
        if width / max(1, height) > 4 and width >= image.width / 10 and 6 <= height <= image.height / 15:
            candidates.append((int(area), int(x), int(y), int(width), int(height)))
    results = []
    seen = set()
    for _area, x, y, width, height in sorted(candidates, reverse=True):
        if time.monotonic() >= deadline:
            break
        bounds = (x, y, x + width, y + height)
        if any(all(abs(bounds[i] - prior[i]) < 8 for i in range(4)) for prior in seen):
            continue
        seen.add(bounds)
        pad_x, pad_y = max(3, width // 12), max(3, height // 2)
        crop = image.crop((max(0, x - pad_x), max(0, y - pad_y),
            min(image.width, x + width + pad_x), min(image.height, y + height + pad_y)))
        # Small overlay messages on detailed gameplay scenes were washed into
        # the background by contrast enhancement. Plain grayscale preserves
        # their bright glyphs for the enlarged line-level OCR pass.
        crop_gray = ImageOps.grayscale(crop)
        upscaled = crop_gray.resize((crop.width * 3, crop.height * 3), Image.Resampling.LANCZOS)
        thresholded = upscaled.point(lambda value: 255 if value >= 155 else 0)
        result = _run_ocr_pass(executable, thresholded, scale=3, psm="7", deadline=deadline)
        if result is None:
            continue
        text, local_boxes, confidence = result
        offset_x, offset_y = max(0, x - pad_x), max(0, y - pad_y)
        boxes = [(token, (box[0] + offset_x, box[1] + offset_y,
            box[2] + offset_x, box[3] + offset_y)) for token, box in local_boxes]
        results.append((text, boxes, confidence))
    return results


def _run_ocr_pass(executable: str, prepared: Image.Image, *, scale: int, psm: str,
                  deadline: float) -> tuple[str, list[tuple[str, tuple[int, int, int, int]]], float] | None:
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        return None
    buffer = BytesIO()
    prepared.save(buffer, format="PNG")
    try:
        result = subprocess.run([executable, "stdin", "stdout", "--psm", psm,
                "-c", "tessedit_create_tsv=1"], input=buffer.getvalue(),
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            timeout=min(OCR_PASS_TIMEOUT_S, remaining), check=False)
    except (OSError, subprocess.TimeoutExpired):
        return None
    tokens: list[str] = []
    boxes: list[tuple[str, tuple[int, int, int, int]]] = []
    confidences: list[float] = []
    for line in result.stdout.decode("utf-8", "replace").splitlines()[1:]:
        parts = line.split("\t")
        if len(parts) < 12 or not parts[11].strip():
            continue
        token = parts[11].strip()
        tokens.append(token)
        try:
            left, top, width, height = map(int, parts[6:10])
            confidence = float(parts[10])
        except ValueError:
            continue
        if confidence >= 0:
            confidences.append(confidence)
        boxes.append((token, (left // scale, top // scale,
            (left + width) // scale, (top + height) // scale)))
    mean_confidence = sum(confidences) / len(confidences) if confidences else 0.0
    return " ".join(tokens), boxes, mean_confidence


def recognize_lifecycle(image_bytes: bytes) -> LifecycleRecognition:
    """Recognize generic start/terminal cues and localize a visible button."""
    text, boxes = _ocr(bytes(image_bytes))
    try:
        size = Image.open(BytesIO(image_bytes)).size
    except (OSError, ValueError):
        return LifecycleRecognition("unknown", text)
    return _classify_lifecycle(text, boxes, size)


def evaluate_lifecycle_evidence(image_bytes: bytes) -> LifecycleRecognition:
    """Independent conservative assessment for start/restart evaluation.

    This uses the OCR evidence and its own rule set; it never reads the policy
    recognizer's classification or visual-reference cache.
    """
    return recognize_lifecycle(image_bytes)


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
    from agents._gcastarter.observation_tools import (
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
                 asynchronous_ocr: bool = False,
                 tesseract_enabled: bool = True):
        self.sample_interval_s = float(sample_interval_s)
        self.similarity_threshold = float(similarity_threshold)
        self.asynchronous_ocr = bool(asynchronous_ocr)
        self.tesseract_enabled = bool(tesseract_enabled)
        self.reset()

    def reset(self) -> None:
        pending = getattr(self, "_ocr_future", None)
        if pending is not None and not pending.done():
            pending.cancel()
        self.state = "unknown"
        self._has_been_active = False
        self._samples: list[tuple[float, Image.Image]] = []
        self._last_assessment_at: float | None = None
        self._reference_start: Image.Image | None = None
        self._recovery_from: Image.Image | None = None
        self._recovery_screen_image: Image.Image | None = None
        self._candidates: list[dict[str, Any]] = []
        self._candidate_index = 0
        self._candidate_failures = 0
        self._recovery_candidates_dirty = False
        self._recovery_attempt_history: list[dict[str, Any]] = []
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
        self.last_successful_script_id: str | None = None
        self.last_successful_action: dict[str, Any] | None = None
        self._last_confirmed_script_id: str | None = None
        self._last_confirmed_action: dict[str, Any] | None = None
        self._yield_gameplay_after_attempt = False
        self._ocr_future: Future | None = None
        self._ocr_future_image: Image.Image | None = None
        self._ocr_future_observation_id: str | None = None
        self._ocr_future_initial = False
        self._recognized_image: Image.Image | None = None
        self._recognition_cached_source_observation_id: str | None = None
        self._recognition_cached: LifecycleRecognition | None = None
        self._learned_recovery_references: list[dict[str, Any]] = []
        self._matched_recovery_reference: dict[str, Any] | None = None

    def report_execution_feedback(self, attempt_id: str | None, status: str,
                                  script_id: str | None = None) -> bool:
        """Retain terminal feedback for the currently selected recovery action."""
        terminal = {"completed", "failed", "partial", "mismatch", "interrupted", "unverified"}
        if (not attempt_id or status not in terminal or self._previous_attempt is None or
                self._previous_attempt.get("attempt_id") != attempt_id):
            return False
        self._deferred_execution_feedback = {"attempt_id": attempt_id,
            "status": status, "script_id": script_id}
        return True

    def _owns_recovery_input(self) -> bool:
        # A terminal start attempt yields to gameplay while fresh observations
        # assess the transition. Dispatching another recovery candidate clears
        # this flag and reacquires ownership. Restart screens retain ownership.
        return (self.state == "restart" or
            (self.state == "start" and not self._yield_gameplay_after_attempt))

    @property
    def needs_strategic_assistance(self) -> bool:
        """Whether recovery is exhausted or a completed attempt did not confirm play."""
        exhausted = not self._candidates or self._candidate_index >= len(self._candidates)
        unconfirmed = bool(self._recovery_attempt_history)
        return (self.state in {"start", "restart"} and self._previous_attempt is None and
            (exhausted or unconfirmed))

    def _stable(self, image: Image.Image, elapsed_s: float) -> bool:
        if (self._last_assessment_at is not None and
                elapsed_s - self._last_assessment_at + 1e-9 < self.sample_interval_s):
            return False
        self._last_assessment_at = elapsed_s
        from agents._gcastarter.observation_tools import (
            DetectScreenStability, ScreenStabilityInput)
        candidate = [sample for _, sample in self._samples[-2:]] + [image]
        assessment = DetectScreenStability(ScreenStabilityInput(
            screenshots=tuple(candidate), similarity_threshold=self.similarity_threshold))
        if assessment.measurements["is_stable"]:
            self._samples.append((elapsed_s, image.copy()))
        else:
            self._samples = [(elapsed_s, image.copy())]
        self._samples = self._samples[-SAMPLES_REQUIRED:]
        return len(self._samples) == SAMPLES_REQUIRED

    def _recognition_with_references(self, image_bytes: bytes, image: Image.Image):
        return self._apply_visual_reference(recognize_lifecycle(image_bytes), image)

    def raw_recognition_for(self, observation_id: str | None) -> LifecycleRecognition | None:
        """Return screenshot-only OCR validated for this observation, if ready."""
        if (observation_id is None or
                observation_id != self._last_raw_recognition_observation_id):
            return None
        return self._last_raw_recognition

    def _apply_visual_reference(self, recognition, image):
        from agents._gcastarter.observation_tools import (
            MatchVisualReference, SourceEvidence, VisualReferenceInput)
        matches = [(reference, MatchVisualReference(VisualReferenceInput(
            screenshot=image, reference=reference["image"], source=SourceEvidence(),
            localized_threshold=.94, global_threshold=RECOVERY_REFERENCE_THRESHOLD)))
            for reference in self._learned_recovery_references]
        best, assessment = max(matches, key=lambda item:
            item[1].measurements["similarity"], default=(None, None))
        self._matched_recovery_reference = (best if assessment is not None and
            assessment.measurements["matches"] else None)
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
        keys = [named, *alternatives, *declared, *lifecycle_keys]
        if role == "start" and re.search(r"\bany\s+(?:keyboard\s+)?key\b", instructions, re.I):
            keys.extend(allowed_keys)
        elif role == "restart":
            keys.extend(["r", "Space", "Enter"])
        else:
            keys.extend(["Space", "Enter"])
        unique_keys = []
        seen_keys = set()
        for key in keys:
            normalized = str(key).casefold() if key else ""
            if normalized and normalized not in seen_keys:
                unique_keys.append(key)
                seen_keys.add(normalized)
        keys = unique_keys
        candidates: list[dict[str, Any]] = []
        # Lifecycle controls may intentionally be absent from ordinary gameplay
        # controls (Off Line declares arrows for play and Space for start).
        permitted = [*allowed_keys, *lifecycle_keys, *start_keys, *restart_keys]
        allowed = {str(value).casefold() for value in permitted if value}
        if lifecycle_keys:
            # Try declared lifecycle keys and visible targets first, then keep
            # permitted gameplay keys available as fallbacks if recovery fails.
            declared = list(restart_keys if role == "restart" else start_keys)
            keys = declared if declared else list(lifecycle_keys)
            key_candidates = [{"keys": [str(key)], "buttons": [], "wheel": 0,
                     "duration_ms": 100}
                    for key in dict.fromkeys(keys)
                    if key and str(key).casefold() in allowed]
            button_candidates = ([{"keys": [], "buttons": ["left"],
                    "mouse_position": list(position), "wheel": 0,
                    "duration_ms": 50} for position in dict.fromkeys(
                        (recognition.button, *recognition.alternative_buttons))
                        if position is not None] if allow_mouse else [])
            primary_keys = {str(key).casefold() for key in keys if key}
            fallback_candidates = [{"keys": [str(key)], "buttons": [], "wheel": 0,
                    "duration_ms": 100}
                for key in allowed_keys if key and str(key).casefold() not in primary_keys]
            return [*key_candidates, *button_candidates, *fallback_candidates]
        if role == "restart" and preferred_action is not None:
            preferred_keys = [str(value) for value in preferred_action.get("keys", ()) or ()]
            preferred_buttons = [str(value) for value in preferred_action.get("buttons", ()) or ()]
            preferred_position = preferred_action.get("mouse_position")
            # Successful actions may be reused as a preference only when the
            # current screenshot independently grounds that same target. A
            # coordinate from a previous screen must never outrank (or stand in
            # for) the button visible on this recovery screen.
            current_buttons = tuple(position for position in (
                recognition.button, *recognition.alternative_buttons) if position is not None)
            try:
                preferred_position_pair = (tuple(float(value) for value in preferred_position)
                    if isinstance(preferred_position, (list, tuple)) and
                    len(preferred_position) == 2 else None)
            except (TypeError, ValueError):
                preferred_position_pair = None
            preferred_is_currently_grounded = (preferred_position is None or
                preferred_position_pair is not None and any(
                    all(abs(preferred_position_pair[i] - float(position[i])) <= .02
                        for i in (0, 1)) for position in current_buttons))
            if (all(value.casefold() in allowed for value in preferred_keys) and
                    (not preferred_buttons or allow_mouse) and
                    preferred_is_currently_grounded):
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
        if allow_mouse:
            positions = tuple(dict.fromkeys(position for position in (
                recognition.button, *recognition.alternative_buttons) if position is not None))
            button_actions = [{"keys": [], "buttons": ["left"],
                "mouse_position": list(position), "wheel": 0, "duration_ms": 50}
                for position in positions]
            candidates[0:0] = button_actions
        return candidates

    @staticmethod
    def _ppocr_recognition(lifecycle: Mapping[str, Any] | None,
                           source_observation_id: str | None,
                           source_image_bytes: bytes | None,
                           current_image: Image.Image,
                           observation_id: str | None,
                           threshold: float) -> LifecycleRecognition | None:
        """Accept PP-OCR lifecycle evidence only for this or a matching frame."""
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
        if not frame_matches:
            # PP-OCR can finish after a menu frame has changed elsewhere, for
            # example while animated art moves. Keep delayed lifecycle evidence
            # only if its OCR-labeled recovery target is still visually present.
            action = ({"click_coordinates": button} if button is not None else None)
            if (state not in {"start", "restart"} or source_image is None or
                    not _recovery_target_matches(source_image, current_image,
                        action, (recognition,), threshold)):
                return None
        return recognition

    @staticmethod
    def _combine_lifecycle_evidence(tesseract: LifecycleRecognition,
                                    ppocr: LifecycleRecognition | None
                                    ) -> LifecycleRecognition:
        """Prefer recovery evidence from either OCR engine over generic active cues."""
        if ppocr is None:
            return tesseract
        if tesseract.state in {"start", "restart"} or ppocr.state in {"start", "restart"}:
            state = ("restart" if "restart" in {tesseract.state, ppocr.state}
                else "start")
            recovery_evidence = [candidate for candidate in (tesseract, ppocr)
                if candidate.state in {"start", "restart"}]
            matches = [candidate for candidate in recovery_evidence
                if candidate.state == state]
            primary = matches[0]
            secondary = next((candidate for candidate in recovery_evidence
                if candidate is not primary), None)
            all_buttons = tuple(dict.fromkeys(position for candidate in recovery_evidence
                for position in (candidate.button, *candidate.alternative_buttons)
                if position is not None))
            all_regions = tuple(dict.fromkeys(region for candidate in recovery_evidence
                for region in candidate.button_regions_normalized))
            all_keys = tuple(dict.fromkeys(key for candidate in recovery_evidence
                for key in (candidate.restart_key, candidate.start_key,
                    *candidate.alternative_restart_keys,
                    *candidate.alternative_start_keys) if key))
            resolved_key = (primary.restart_key or primary.start_key)
            alternate_keys = tuple(key for key in all_keys if key != resolved_key)
            primary_button = primary.button or (secondary.button if secondary else None)
            return LifecycleRecognition(state,
                " ".join(text for text in (tesseract.text, ppocr.text) if text),
                primary_button,
                resolved_key if state == "restart" else None,
                resolved_key if state == "start" else None,
                alternate_keys if state == "restart" else (),
                alternate_keys if state == "start" else (),
                tuple(position for position in all_buttons
                    if position != primary_button), all_regions)
        if tesseract.state == "active" or ppocr.state == "active":
            active = tesseract if tesseract.state == "active" else ppocr
            other = ppocr if active is tesseract else tesseract
            return LifecycleRecognition("active",
                " ".join(text for text in (tesseract.text, ppocr.text) if text),
                active.button or other.button, active.restart_key or other.restart_key,
                active.start_key or other.start_key,
                alternative_buttons=tuple(dict.fromkeys(position for candidate in
                    (active, other) for position in (candidate.button,
                    *candidate.alternative_buttons)
                    if position is not None and position != active.button)),
                button_regions_normalized=tuple(dict.fromkeys(region for candidate in
                    (active, other) for region in candidate.button_regions_normalized)))
        return LifecycleRecognition("unknown",
            " ".join(text for text in (tesseract.text, ppocr.text) if text),
            tesseract.button or ppocr.button,
            tesseract.restart_key or ppocr.restart_key,
            tesseract.start_key or ppocr.start_key,
            alternative_buttons=tuple(dict.fromkeys(position for candidate in
                (tesseract, ppocr) for position in (candidate.button,
                *candidate.alternative_buttons)
                if position is not None and position != (tesseract.button or ppocr.button))),
            button_regions_normalized=tuple(dict.fromkeys(region for candidate in
                (tesseract, ppocr) for region in candidate.button_regions_normalized)))

    def observe(self, image_bytes: bytes, *, elapsed_s: float, observation_id: str | None,
                instructions: str = "", allowed_keys: Sequence[str] = (),
                lifecycle_keys: Sequence[str] = (), start_keys: Sequence[str] = (),
                restart_keys: Sequence[str] = (), allow_mouse: bool = True,
                previous_execution_status: str | None = None,
                previous_script_id: str | None = None,
                previous_execution_attempt_id: str | None = None,
                previous_execution_pending: bool = False,
                ppocr_lifecycle: Mapping[str, Any] | None = None,
                ppocr_source_observation_id: str | None = None,
                ppocr_source_image_bytes: bytes | None = None,
                strategic_recovery_action: Mapping[str, Any] | None = None
                ) -> StartRestartDecision:
        """Assess lifecycle and return at most one grounded recovery input."""
        try:
            image = Image.open(BytesIO(image_bytes)).convert("RGB")
        except (OSError, ValueError):
            return StartRestartDecision(self.state, self._owns_recovery_input(), reason="invalid screenshot")
        strategic_source_matches = False
        if isinstance(strategic_recovery_action, Mapping):
            source_id = strategic_recovery_action.get("source_observation_id")
            source_path = strategic_recovery_action.get("source_screenshot_path")
            strategic_source_matches = bool(source_id and str(source_id) == str(observation_id))
            if source_path:
                try:
                    with Image.open(source_path) as source:
                        source_image = source.convert("RGB")
                    known_recognitions = (getattr(self, "_recognition_cached", None),
                        getattr(self, "_last_recognition", None))
                    strategic_source_matches = (
                        _ocr_cache_matches(source_image, image, self.similarity_threshold) or
                        _recovery_target_matches(source_image, image,
                            strategic_recovery_action, known_recognitions,
                            self.similarity_threshold))
                except (OSError, TypeError, ValueError):
                    strategic_source_matches = False
            if not strategic_source_matches:
                strategic_recovery_action = None
        initial = not self._samples
        if initial:
            self._samples = [(float(elapsed_s), image.copy())]
            self._last_assessment_at = float(elapsed_s)
        was_recovering = self.state in {"start", "restart"}
        stable = initial or self._stable(image, float(elapsed_s))
        observation_key = observation_id or f"t:{elapsed_s:.6f}"
        ppocr_recognition = self._ppocr_recognition(ppocr_lifecycle,
            ppocr_source_observation_id, ppocr_source_image_bytes, image,
            observation_id, self.similarity_threshold)
        recovery_fresh = was_recovering and observation_key != self._last_recovery_observation_id
        if recovery_fresh:
            self._last_recovery_observation_id = observation_key
        initial_assessment_ready = (self.tesseract_enabled and self.asynchronous_ocr and
            self._ocr_future_initial and
            self._ocr_future is not None and self._ocr_future.done())
        # Native completion can arrive while OCR is still in flight. Retain the
        # correlation until a fresh recognition lets the lifecycle state
        # machine apply the execution result. The runtime drops the previous
        # action after this observation, so losing this ID here strands the
        # controller in recovery with no way to match the completed attempt.
        terminal_statuses = {"completed", "failed", "partial", "mismatch",
            "interrupted", "unverified"}
        if (self._previous_attempt is not None and
                previous_execution_attempt_id == self._previous_attempt.get("attempt_id") and
                previous_execution_status in terminal_statuses):
            self._deferred_execution_feedback = {
                "attempt_id": previous_execution_attempt_id,
                "status": previous_execution_status,
                "script_id": previous_script_id}
            if self.state == "start":
                # After the start sequence terminates, gameplay can run while
                # screenshots assess it. A retry reacquires ownership only when
                # Start_Restart dispatches the next recovery candidate.
                self._yield_gameplay_after_attempt = True
        if (not stable and not recovery_fresh and not initial_assessment_ready and
                not (ppocr_recognition is not None and
                    ppocr_recognition.state in {"start", "restart"}) and
                not (self.asynchronous_ocr and self.state == "active")):
            return StartRestartDecision(self.state,
                self._owns_recovery_input(),
                reason="awaiting stable screenshots")
        raw_recognition = None
        raw_observation_id = observation_key
        raw_source_observation_id = observation_key
        if self.tesseract_enabled and self.asynchronous_ocr:
            if (self._recognition_cached is not None and self._recognized_image is not None and
                    _ocr_cache_matches(self._recognized_image, image,
                        self.similarity_threshold)):
                recognition = self._recognition_cached
                # The cached OCR is accepted for this frame only because the
                # controller has just confirmed visual similarity.
                raw_observation_id = observation_key
                raw_source_observation_id = self._recognition_cached_source_observation_id
            elif self._ocr_future is None:
                self._ocr_future_image = image.copy()
                self._ocr_future_initial = initial
                self._ocr_future = _OCR_POOL.submit(recognize_lifecycle,
                    bytes(image_bytes))
                self._ocr_future_observation_id = observation_key
                if ppocr_recognition is None and not was_recovering:
                    return StartRestartDecision(self.state, self._owns_recovery_input(), reason="OCR assessment pending")
                recognition = LifecycleRecognition("unknown", "")
            elif not self._ocr_future.done():
                if ppocr_recognition is None and not was_recovering:
                    return StartRestartDecision(self.state, self._owns_recovery_input(), reason="OCR assessment pending")
                recognition = LifecycleRecognition("unknown", "")
            else:
                try:
                    recognition = self._ocr_future.result()
                except Exception:
                    recognition = LifecycleRecognition("unknown", "")
                source_image = self._ocr_future_image
                source_observation_id = self._ocr_future_observation_id
                source_was_initial = self._ocr_future_initial
                self._ocr_future = None
                self._ocr_future_image = None
                self._ocr_future_observation_id = None
                self._ocr_future_initial = False
                source_matches_current = (source_image is not None and
                    _ocr_cache_matches(source_image, image, self.similarity_threshold))
                if not source_matches_current and not source_was_initial and ppocr_recognition is None:
                    target_still_matches = (strategic_source_matches and
                        isinstance(strategic_recovery_action, Mapping) and
                        _recovery_target_matches(source_image, image,
                            strategic_recovery_action,
                            (recognition, getattr(self, "_recognition_cached", None),
                                getattr(self, "_last_recognition", None)),
                            self.similarity_threshold))
                    if not target_still_matches:
                        if not was_recovering:
                            return StartRestartDecision(self.state, self._owns_recovery_input(),
                                reason="OCR source screenshot is stale")
                        # Recovery already has a recognized lifecycle context.
                        # Do not let a delayed OCR result block processing of
                        # physical execution feedback or visual transition
                        # evidence; the stale text itself is not reused.
                        recognition = LifecycleRecognition("unknown", "")
                    # The whole frame changed, but the click's OCR-labeled UI
                    # target is still visually matched. Preserve that grounded
                    # region while the new full-frame OCR result catches up.
                    else:
                        regions = list(getattr(recognition,
                            "button_regions_normalized", ()) or ())
                        for known in (getattr(self, "_recognition_cached", None),
                                getattr(self, "_last_recognition", None)):
                            for region in getattr(known,
                                    "button_regions_normalized", ()) or ():
                                if region not in regions:
                                    regions.append(region)
                        if regions:
                            recognition = LifecycleRecognition(recognition.state,
                                recognition.text, recognition.button, recognition.restart_key,
                                recognition.start_key, recognition.alternative_restart_keys,
                                recognition.alternative_start_keys,
                                recognition.alternative_buttons, tuple(regions))
                if source_matches_current or source_was_initial:
                    self._recognition_cached = recognition
                    self._recognized_image = source_image.copy()
                    self._recognition_cached_source_observation_id = source_observation_id
                raw_observation_id = observation_key if source_matches_current else None
                raw_source_observation_id = source_observation_id
            raw_recognition = recognition
        elif self.tesseract_enabled:
            raw_recognition = recognize_lifecycle(bytes(image_bytes))
            recognition = self._apply_visual_reference(raw_recognition, image)
        else:
            # Production GCA can use the asynchronously correlated PP-OCR result
            # as its sole text recognizer. A missing PP-OCR result stays unknown;
            # never fall back to a hidden synchronous or background Tesseract call.
            recognition = ppocr_recognition or LifecycleRecognition("unknown", "")
            raw_recognition = recognition
            raw_observation_id = observation_key if ppocr_recognition is not None else None
            raw_source_observation_id = (str(ppocr_source_observation_id)
                if ppocr_recognition is not None and ppocr_source_observation_id else None)
        self._last_raw_recognition = raw_recognition
        self._last_raw_recognition_observation_id = raw_observation_id
        self._last_raw_recognition_source_observation_id = raw_source_observation_id
        recognition = self._combine_lifecycle_evidence(recognition, ppocr_recognition)
        if self.asynchronous_ocr:
            recognition = self._apply_visual_reference(recognition, image)
        start_instruction = bool(re.search(
            r"\b(?:press|hit|tap|click|use)\b.{0,45}\b(?:start|begin|play)\b|"
            r"\b(?:start|begin|play)\b.{0,45}\b(?:button|key|to start|to begin)\b|"
            r"\bany\s+(?:keyboard\s+)?key\b.{0,40}\b(start|begin|play)\b",
            instructions, re.I))
        if (initial and recognition.state in {"active", "unknown"} and start_instruction and
                not _ACTIVE_HUD.search(recognition.text)):
            recognition = LifecycleRecognition("start", recognition.text,
                recognition.button, recognition.restart_key, recognition.start_key)
        self._samples = self._samples[-SAMPLES_REQUIRED:]
        self._last_recognition = recognition
        deferred = self._deferred_execution_feedback
        deferred_attempt_id = None
        if (deferred is not None and self._previous_attempt is not None and
                deferred.get("attempt_id") == self._previous_attempt.get("attempt_id")):
            previous_execution_attempt_id = str(deferred["attempt_id"])
            previous_execution_status = str(deferred["status"])
            previous_script_id = deferred.get("script_id")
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
                    "script_id": previous_script_id})
        if matched_attempt and previous_execution_status == "completed" and previous_script_id:
            self._last_confirmed_script_id = str(previous_script_id)
            self._last_confirmed_action = dict(self._previous_attempt["action"])
        prior_state = self.state
        if self.state == "unknown":
            self.state = recognition.state
            if self.state == "start":
                self._reference_start = image.copy()
            elif self.state == "active":
                self._has_been_active = True
        elif self.state == "active":
            # A coarse visual match to the initial screen is not enough to
            # override an active controller state. Static game backgrounds can
            # match the start reference even when the current OCR is delayed or
            # inconclusive. Require positive lifecycle recognition before the
            # reference can accelerate this transition.
            returned_to_start = (recognition.state == "start" and
                self._reference_start is not None and
                _visual_similarity(self._reference_start, image) >= self.similarity_threshold)
            recognized_start_screen = (recognition.state == "start" and
                (returned_to_start or (stable and
                    not _ACTIVE_HUD.search(recognition.text))))
            if recognition.state == "restart" or recognized_start_screen or returned_to_start:
                self.state = ("restart" if self._has_been_active and
                    (recognized_start_screen or returned_to_start) else
                    recognition.state if recognition.state in {"restart", "start"} else "restart")
                # Capture the new opportunity before the pending-native-action
                # gate below can return. On the next observation prior_state
                # already equals this lifecycle state, so deferred candidate
                # initialization cannot reliably detect the context change.
                self._recovery_from = image.copy()
                self._recovery_screen_image = image.copy()
                self._recovery_started_at = float(elapsed_s)
                # Confirmed input from the previous lifecycle cycle cannot
                # establish progress for this new recovery opportunity.
                self._last_confirmed_script_id = None
                self._last_confirmed_action = None
        elif self.state in {"start", "restart"}:
            if recognition.state in {"start", "restart"}:
                # Distinct lifecycle screens can be sequential steps in one
                # recovery opportunity, such as a defeat dialog followed by a
                # menu. Keep the opportunity reference, but refresh candidates
                # for the new classification after any pending native action
                # finishes.
                if recognition.state != self.state:
                    self._recovery_candidates_dirty = True
                self.state = recognition.state
            active_evidence = (recognition.state == "active" and
                bool(_ACTIVE_HUD.search(recognition.text)))
            if (not active_evidence and recognition.state == "unknown" and
                    self.state == "start" and
                    self._yield_gameplay_after_attempt and self._recovery_from is not None):
                active_evidence = (_visual_similarity(self._recovery_from, image) <
                    self.similarity_threshold)
            if (not active_evidence and recognition.state == "unknown" and
                    self._last_confirmed_action is not None and
                    self._recovery_from is not None):
                # A confirmed recovery input followed by a fresh screen that is
                # visibly unlike the recognized lifecycle screen is contextual
                # transition evidence. Requiring this on two observations avoids
                # treating isolated OCR failure or a transient frame as gameplay.
                active_evidence = (_visual_similarity(self._recovery_from, image) <
                    self.similarity_threshold)
            if active_evidence:
                if observation_id != self._active_observation_id:
                    self._active_observation_id = observation_id
                    self._active_confirmations += 1
                if self._active_confirmations >= 2:
                    if (self._recovery_from is not None and self._last_confirmed_action is not None):
                        self._learned_recovery_references.append({
                            "image": self._recovery_from.copy(),
                            "state": self.state,
                            "action": dict(self._last_confirmed_action),
                            "script_id": self._last_confirmed_script_id})
                        self._learned_recovery_references = self._learned_recovery_references[-16:]
                    self.state = "active"
                    self._has_been_active = True
                    self._previous_attempt = None
                    self._deferred_execution_feedback = None
                    self._candidates = []
                    self._candidate_index = 0
                    self._yield_gameplay_after_attempt = False
                    self.last_successful_action = self._last_confirmed_action
                    self.last_successful_script_id = self._last_confirmed_script_id
                    return StartRestartDecision("active", False, reason="active screen transition confirmed",
                                                transition_confirmed=True)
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
            return StartRestartDecision("active", False,
                reason="active gameplay confirmed" if prior_state != "unknown" else "no lifecycle cue")
        if self.state not in {"start", "restart"}:
            return StartRestartDecision("unknown", False, reason="lifecycle state unverified")

        # The runtime may still be completing a gameplay script when the
        # lifecycle screen is first recognized. Do not create a recovery attempt
        # that the integration layer cannot dispatch until that script ends.
        if previous_execution_pending:
            return StartRestartDecision(self.state, True,
                reason="waiting for prior native execution")

        new_recovery_context = (not was_recovering or
            self._recovery_screen_image is None)
        if new_recovery_context:
            recovery_context_changed = not was_recovering
            if recovery_context_changed:
                self._deferred_execution_feedback = None
            self._candidates = self._candidates_for_current(recognition, allowed_keys,
                lifecycle_keys, start_keys, restart_keys, allow_mouse, instructions,
                strategic_recovery_action)
            self._candidate_index = 0
            self._candidate_failures = 0
            self._recovery_attempt_history = []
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
                self._last_confirmed_script_id = None
                self._last_confirmed_action = None
            self._recovery_screen_image = image.copy()

        screen_changed = (self._recovery_candidates_dirty or
            self._recovery_screen_image is not None and
            not _ocr_cache_matches(self._recovery_screen_image, image,
                self.similarity_threshold))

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
                    "failed", "partial", "mismatch", "interrupted", "unverified"}:
                self._candidate_failures += 1
                if self._yield_gameplay_after_attempt:
                    self._awaiting_transition = 2
            else:
                return StartRestartDecision(self.state, True, reason="waiting for execution evidence")
            if ((self._candidate_failures >= 1 and previous_execution_status != "completed") or
                    self._candidate_failures >= 2):
                self._candidate_index += 1
                self._candidate_failures = 0
            self._previous_attempt = None
            if (self._deferred_execution_feedback is not None and
                    self._deferred_execution_feedback.get("attempt_id") == deferred_attempt_id):
                self._deferred_execution_feedback = None

        if screen_changed:
            refreshed = self._candidates_for_current(recognition, allowed_keys,
                lifecycle_keys, start_keys, restart_keys, allow_mouse, instructions,
                strategic_recovery_action)
            self._candidates = refreshed
            self._candidate_index = 0
            self._candidate_failures = 0
            self._awaiting_transition = 0
            self._recovery_screen_image = image.copy()
            self._recovery_candidates_dirty = False
        else:
            refreshed = self._candidates_for_current(recognition, allowed_keys,
                lifecycle_keys, start_keys, restart_keys, allow_mouse, instructions,
                strategic_recovery_action)
            existing = {json.dumps(candidate, sort_keys=True) for candidate in self._candidates}
            additions = [candidate for candidate in refreshed
                if json.dumps(candidate, sort_keys=True) not in existing]
            if additions:
                resume_index = len(self._candidates)
                self._candidates.extend(additions)
                if self._candidate_index >= resume_index:
                    self._candidate_index = resume_index
                    self._candidate_failures = 0
                    self._awaiting_transition = 0

        recommended = self._ground_strategic_recovery_action(
            strategic_recovery_action, self._candidates, allow_mouse=allow_mouse,
            button_regions=recognition.button_regions_normalized,
            unsuccessful_actions=[item.get("action") for item in
                self._recovery_attempt_history])
        if recommended is not None:
            recommended_index = next((index for index, candidate in
                enumerate(self._candidates) if candidate == recommended), None)
            if recommended_index is None:
                self._candidates.append(recommended)
                recommended_index = len(self._candidates) - 1
            if (self._previous_attempt is None and self._awaiting_transition == 0):
                # Select the exact recommended action, not whichever candidate
                # happens to occupy index zero. Appending a novel click also
                # reopens an otherwise exhausted candidate pool.
                self._candidate_index = recommended_index
                self._candidate_failures = 0

        if self._awaiting_transition > 0:
            self._awaiting_transition -= 1
            if self._awaiting_transition > 0:
                return StartRestartDecision(self.state, self._owns_recovery_input(),
                    reason="waiting for recovery transition")

        if self._candidates and self._candidate_index >= len(self._candidates):
            return StartRestartDecision(self.state, False,
                reason="recovery candidates exhausted")
        if not self._candidates:
            return StartRestartDecision(self.state, False, reason="no supported recovery control")
        if (self._deferred_execution_feedback is not None and
                self._deferred_execution_feedback.get("attempt_id") !=
                (self._previous_attempt or {}).get("attempt_id")):
            self._deferred_execution_feedback = None
        action = self._candidates[self._candidate_index]
        recommended = self._ground_strategic_recovery_action(
            strategic_recovery_action, self._candidates, allow_mouse=allow_mouse,
            button_regions=recognition.button_regions_normalized,
            unsuccessful_actions=[item.get("action") for item in
                self._recovery_attempt_history])
        is_recommended = recommended is not None and action == recommended
        attempt_id = uuid.uuid4().hex
        self._yield_gameplay_after_attempt = False
        self._previous_attempt = {"action": action, "elapsed_s": float(elapsed_s),
            "attempt_id": attempt_id}
        return StartRestartDecision(self.state, True, action=action,
            reason=("strategic recovery recommendation" if is_recommended else
                "grounded lifecycle recovery"), attempt_id=attempt_id)

    def _candidates_for_current(self, recognition, allowed_keys, lifecycle_keys,
                                start_keys, restart_keys, allow_mouse, instructions,
                                strategic_recovery_action=None):
        preferred = (self._matched_recovery_reference.get("action")
            if self._matched_recovery_reference is not None else self.last_successful_action)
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
            if isinstance(item, Mapping) and isinstance(item.get("action"), Mapping)}
        untried = [candidate for candidate in candidates if json.dumps(candidate,
            sort_keys=True, separators=(",", ":")) not in attempted]
        tried = [candidate for candidate in candidates if json.dumps(candidate,
            sort_keys=True, separators=(",", ":")) in attempted]
        if untried:
            candidates = [*untried, *tried]
        recommendation = self._ground_strategic_recovery_action(
            strategic_recovery_action, candidates, allow_mouse=allow_mouse,
            button_regions=recognition.button_regions_normalized,
            unsuccessful_actions=[item.get("action") for item in
                self._recovery_attempt_history])
        if recommendation is not None:
            return [recommendation, *(item for item in candidates if item != recommendation)]
        return candidates

    @staticmethod
    def _ground_strategic_recovery_action(action, candidates, *, allow_mouse=False,
            button_regions=(), unsuccessful_actions=()):
        """Accept only a candidate already grounded in the current screen."""
        if not isinstance(action, Mapping) or not isinstance(candidates, list):
            return None
        key = action.get("key")
        if isinstance(key, str):
            normalized = key.strip().casefold()
            return next((dict(candidate) for candidate in candidates
                if len(candidate.get("keys", ())) == 1 and
                str(candidate["keys"][0]).casefold() == normalized), None)
        coordinates = action.get("click_coordinates")
        if allow_mouse and isinstance(coordinates, (list, tuple)) and len(coordinates) == 2:
            if any(not isinstance(value, (int, float)) or isinstance(value, bool)
                    for value in coordinates):
                return None
            try:
                x, y = float(coordinates[0]), float(coordinates[1])
            except (TypeError, ValueError):
                return None
            if not (math.isfinite(x) and math.isfinite(y) and
                    0 <= x <= 1 and 0 <= y <= 1):
                return None
            existing = next((dict(candidate) for candidate in candidates
                if candidate.get("mouse_position") is not None and
                abs(float(candidate["mouse_position"][0]) - x) <= .02 and
                abs(float(candidate["mouse_position"][1]) - y) <= .02), None)
            if existing is not None:
                failed = any(item.get("mouse_position") is not None and
                    abs(float(item["mouse_position"][0]) - x) <= .02 and
                    abs(float(item["mouse_position"][1]) - y) <= .02
                    for item in unsuccessful_actions if isinstance(item, Mapping))
                if failed and any(candidate.get("mouse_position") is not None and
                        (abs(float(candidate["mouse_position"][0]) - x) > .02 or
                         abs(float(candidate["mouse_position"][1]) - y) > .02) and
                        not any(old.get("mouse_position") is not None and
                            abs(float(old["mouse_position"][0]) -
                                float(candidate["mouse_position"][0])) <= .02 and
                            abs(float(old["mouse_position"][1]) -
                                float(candidate["mouse_position"][1])) <= .02
                            for old in unsuccessful_actions if isinstance(old, Mapping))
                        for candidate in candidates):
                    return None
                return existing
            # A fresh recommendation may introduce coordinates when the same
            # current screenshot contains a visually boxed and OCR-labeled UI
            # target. Instruction text alone never establishes this grounding.
            matching_region = next((box for _label, box in button_regions
                if box[0] <= x <= box[2] and box[1] <= y <= box[3]), None)
            if matching_region is None:
                return None
            # A recommendation may point anywhere inside a target rectangle,
            # but dispatch the geometric center to avoid edge coordinates and
            # keep the executed click grounded in the actual localized control.
            x = (float(matching_region[0]) + float(matching_region[2])) / 2
            y = (float(matching_region[1]) + float(matching_region[3])) / 2
            action_candidate = {"keys": [], "buttons": ["left"],
                "mouse_position": [x, y], "wheel": 0, "duration_ms": 50}
            failed = [item for item in unsuccessful_actions if isinstance(item, Mapping) and
                item.get("mouse_position") is not None and
                abs(float(item["mouse_position"][0]) - x) <= .02 and
                abs(float(item["mouse_position"][1]) - y) <= .02]
            untried_targets = [candidate for candidate in candidates
                if candidate.get("mouse_position") is not None and not any(
                    old.get("mouse_position") is not None and
                    abs(float(old["mouse_position"][0]) -
                        float(candidate["mouse_position"][0])) <= .02 and
                    abs(float(old["mouse_position"][1]) -
                        float(candidate["mouse_position"][1])) <= .02
                    for old in unsuccessful_actions if isinstance(old, Mapping))]
            return None if failed and untried_targets else action_candidate
        return None

