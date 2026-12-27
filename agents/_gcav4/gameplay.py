"""GCA Starter gameplay coordination and strategic execution."""
from __future__ import annotations

import asyncio
import hashlib
import inspect
import json
import math
import os
import queue
import re
import time
import tempfile
import threading
import uuid
from io import BytesIO
from collections import deque
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Mapping

import numpy as np
from PIL import Image

from harnesses.actions import ActionPlan, normalize_key
from harnesses.base import Decision
from agents._gcav4.strategic_scripts import (
    MAX_GAMEPLAY_PLAN_WORDS, STRATEGIC_RESPONSE_SCHEMA, ScriptLibrary, ScriptPriorityQueue,
    action_to_script, cpu_arm_to_script, is_complete_gameplay_plan,
    format_execution_history, extract_execution_history_text, limit_findings_words,
    _limit_findings_preserving_spatial_records, merge_objective_indicators,
    script_step_to_action, select_strategic_script_catalogue, strategic_response_schema,
    retain_gameplay_plan, script_has_spatial_target, validate_recovery_action,
    format_strategic_prompt_evidence,
)
from agents._gcav4.episode_memory import (
    apply_memory_updates, apply_memory_updates_compacted,
    expire_spatial_memory, format_episode_memory, validate_spatial_identity_updates,
    format_episode_memory_budget,
    legacy_findings_updates,
)
from agents._gcav4.strategic_memory import (
    DEFAULT_MEMORY_PATH, load_memory)
from agents._gcav4.strategic_images import prepare_strategic_screenshot
from agents._gcav4.visuals import grayscale_thumbnail as _gray
from agents.runtime_quantization import quantize_duration_frames
from agents._gcav4.start_restart import (StartRestart, StartRestartEvaluationMonitor,
    LifecycleRecognition, RecoveryStatus, _recovery_target_matches)
from agents._gcav4.observation_tools import (
    ScreenshotEvidence, StartRestart as StartRestartTool, StartRestartInput)


def _format_prompt_screenshot_index(screenshots: list[tuple[Any, str, Any]]) -> str:
    """Show compact observation numbers while retaining their chronological order."""
    numbers = [str(observation_id).rsplit(":", 1)[-1]
        for _timestamp, observation_id, _path in screenshots if observation_id]
    if len(numbers) > 4:
        numbers = [*numbers[:2], "...", numbers[-1]]
    return ", ".join(numbers)


def _omit_empty_prompt_sections(prompt: str) -> str:
    """Drop optional prompt sections whose only content is an empty-state marker."""
    optional = {"Objective indicators", "Gameplay feedback", "Execution history",
        "Available scripts", "Current gameplay plan", "Transferable knowledge",
        "Episode memory", "Current objective values"}
    empty_markers = {"none", "none yet", "no transferable advice has been recorded yet.",
        "no transferable knowledge.", "no transferable advice has been recorded yet"}
    pattern = re.compile(r"(?ms)^(## [^\n]+\n)(.*?)(?=^## |\Z)")
    kept: list[str] = []
    cursor = 0
    for match in pattern.finditer(prompt):
        kept.append(prompt[cursor:match.start()])
        heading = match.group(1)[3:].strip()
        body = match.group(2)
        lines = [line.strip() for line in body.splitlines() if line.strip()]
        first = lines[0].casefold() if lines else ""
        last = lines[-1].casefold() if lines else ""
        empty = not lines or first in empty_markers or (
            heading == "Current objective values" and last in empty_markers)
        if heading in optional and empty:
            kept.append("\n")
        else:
            kept.append(match.group(0))
        cursor = match.end()
    kept.append(prompt[cursor:])
    return re.sub(r"\n{3,}", "\n\n", "".join(kept)).strip()

STRATEGIC_INTERVAL_S = 10.0
STRATEGIC_SCREENSHOT_INTERVAL_S = 0.6
STRATEGIC_TEXT_INPUT_TOKEN_LIMIT = 3000
FAILURE_ATTRIBUTION_WINDOW_S = 0.5
# Preserve enough compact episode evidence for summaries in later strategic
# requests. At the maximum 600-second benchmark duration, the CPU can execute
# around 3,000 200 ms scripts; 4,096 records retain that full history while
# keeping memory bounded.
MAX_EPISODE_EVIDENCE_RECORDS = 4096
_EXPLICIT_FAILURE_TEXT = re.compile(
    r"(?:^|\b)(?:error\s*:|failed\b|failure\b|can't\b|cannot\b|unable\s+to\b|"
    r"blocked\b|unreachable\b|collision\b|hit\s+(?:a\s+)?wall\b|out\s+of\s+range\b|"
    r"no\s+(?:path|space|room)\b|invalid\b)", re.I)


def _is_explicit_failure_message(text: str) -> bool:
    return bool(_EXPLICIT_FAILURE_TEXT.search(" ".join(str(text).split())))


_SPATIAL_TARGET_LINE = re.compile(
    r"^\s*SPATIAL:\s*target\s*=\s*(?P<target>[^;\n]{1,100});\s*"
    r"coordinates\s*=\s*\(\s*(?P<x>0(?:\.\d+)?|1(?:\.0+)?)\s*,\s*"
    r"(?P<y>0(?:\.\d+)?|1(?:\.0+)?)\s*\);\s*"
    r"persistence\s*=\s*(?P<persistence>moving|persistent)\s*;\s*"
    r"evidence\s*=\s*(?P<evidence>[^\n]{3,240})\s*$", re.I)


def _parse_spatial_target_findings(text: str, source: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Read only explicitly structured, normalized target evidence from this response."""
    screenshots = [str(value) for value in
        source.get("screenshot_observation_ids", ()) or () if value]
    if not screenshots:
        return []
    rows = []
    for line in str(text or "").splitlines():
        match = _SPATIAL_TARGET_LINE.match(line)
        if not match:
            continue
        rows.append({
            "target_id": " ".join(match.group("target").casefold().split()),
            "target": " ".join(match.group("target").split()),
            "coordinates": (float(match.group("x")), float(match.group("y"))),
            "persistence": match.group("persistence").casefold(),
            "visual_evidence": " ".join(match.group("evidence").split()),
            "source_observation_ids": screenshots,
            "source_timestamp_s": source.get("source_timestamp_s"),
            "source_timestamp_monotonic_s": source.get("source_timestamp_monotonic_s"),
            "context_generation": source.get("context_generation"),
        })
    return rows


def _execution_history_key(row: Mapping[str, Any]) -> tuple[Any, ...]:
    """Identify one recorded action so submitted history can be consumed exactly."""
    return (str(row.get("script_execution_id") or row.get("execution_id") or ""),
        str(row.get("script_id") or ""), row.get("step_index"),
        str(row.get("before_observation_id") or ""),
        str(row.get("after_observation_id") or ""), row.get("t"))


def _execution_history_rows_in_prompt(history: list[Mapping[str, Any]],
        prompt: str) -> list[dict[str, Any]]:
    """Return only script groups visibly retained after prompt-budget compaction."""
    section = extract_execution_history_text(prompt)
    included_ids = {line.split(":", 1)[0].strip() for line in section.splitlines()
        if ":" in line and not line.lstrip().startswith("[")}
    return [dict(row) for row in history if isinstance(row, Mapping) and
        str(row.get("script_id") or "unknown") in included_ids]


def _classify_spatial_target_motion(previous: Mapping[str, Any] | None,
        current: dict[str, Any], *, minimum_displacement: float = .015) -> bool:
    """Mark a target mobile only after distinct grounded observations move it."""
    if (not isinstance(previous, Mapping) or
            previous.get("source_observation_ids") == current.get("source_observation_ids")):
        return False
    old, new = previous.get("coordinates"), current.get("coordinates")
    if (not isinstance(old, (tuple, list)) or len(old) != 2 or
            not isinstance(new, (tuple, list)) or len(new) != 2):
        return False
    try:
        displacement = math.dist(tuple(map(float, old)), tuple(map(float, new)))
    except (TypeError, ValueError, OverflowError):
        return False
    if displacement <= max(0.0, float(minimum_displacement)):
        return False
    current["persistence"] = "moving"
    return True


def _resolve_spatial_template(source_image: Image.Image, current_image: Image.Image,
        coordinates: tuple[float, float]) -> tuple[float, float] | None:
    """Find a source-frame colour and shape patch in the current screenshot."""
    try:
        import cv2
        source = np.asarray(source_image.convert("RGB"))
        current = np.asarray(current_image.convert("RGB"))
        height, width = source.shape[:2]
        center_x, center_y = round(coordinates[0] * width), round(coordinates[1] * height)
        patch_w, patch_h = max(12, round(width * .035)), max(12, round(height * .05))
        x0, y0 = max(0, center_x - patch_w // 2), max(0, center_y - patch_h // 2)
        x1, y1 = min(width, x0 + patch_w), min(height, y0 + patch_h)
        patch = source[y0:y1, x0:x1]
        if patch.shape[0] < 8 or patch.shape[1] < 8 or min(current.shape[:2]) < min(patch.shape[:2]):
            return None
        scores = cv2.matchTemplate(current, patch, cv2.TM_CCOEFF_NORMED)
        _minimum, maximum, _minimum_location, location = cv2.minMaxLoc(scores)
        if not math.isfinite(maximum) or maximum < .86:
            return None
        masked = scores.copy()
        margin_x, margin_y = patch.shape[1] // 2, patch.shape[0] // 2
        left, top = max(0, location[0] - margin_x), max(0, location[1] - margin_y)
        right = min(masked.shape[1], location[0] + margin_x + 1)
        bottom = min(masked.shape[0], location[1] + margin_y + 1)
        masked[top:bottom, left:right] = -1
        second = float(masked.max()) if masked.size else -1.0
        if maximum - second < .035:
            return None
        return ((location[0] + patch.shape[1] / 2) / current.shape[1],
            (location[1] + patch.shape[0] / 2) / current.shape[0])
    except (ImportError, AttributeError, TypeError, ValueError, cv2.error if "cv2" in locals() else Exception):
        return None


def _instruction_recovery_keys(instructions: str, state: str) -> tuple[str, ...]:
    """Extract explicitly named public controls without classifying the screen."""
    action_words = ("restart|retry|again|continue|resume" if state == "restart"
        else "start|begin|play")
    pattern = (r"\b(?:press|hit|tap|use|hold)\s+([A-Za-z0-9]+)\b.{0,48}\b(?:" +
        action_words + r")\b")
    aliases = {"spacebar": "Space", "space": "Space", "enter": "Enter",
        "return": "Enter", "escape": "Escape", "esc": "Escape",
        "up": "ArrowUp", "down": "ArrowDown", "left": "ArrowLeft",
        "right": "ArrowRight"}
    values = []
    for match in re.finditer(pattern, str(instructions or ""), re.I):
        raw = match.group(1)
        if raw.casefold() in {"any", "key"}:
            continue
        key = aliases.get(raw.casefold(), raw.upper() if len(raw) == 1 else raw)
        if key.casefold() not in {item.casefold() for item in values}:
            values.append(key)
    return tuple(values)


def _verified_script_step_record(observation: Any, previous: Mapping[str, Any],
                                accumulator: Any | None = None) -> dict[str, Any]:
    """Serialize the shared authoritative physical execution record."""
    from agents._gcav4.execution_verification import verify_script_step

    outcome = getattr(observation, "action_outcome", None)
    if outcome is None and isinstance(getattr(observation, "previous_result", None), Mapping):
        outcome = observation.previous_result.get("action_outcome")
    if isinstance(outcome, Mapping):
        dispatches = list(outcome.get("input_events", ()) or ())
        completions = list(outcome.get("execution_events", ()) or ())
    else:
        dispatches = list(getattr(outcome, "input_events", ()) or ()) if outcome else []
        completions = list(getattr(outcome, "execution_events", ()) or ()) if outcome else []
    step = previous.get("step") if isinstance(previous.get("step"), Mapping) else {}
    requested = {"keys": step.get("keys", ()),
            "mouse_buttons": step.get("mouse_buttons", ()),
            "mouse_position": step.get("mouse_position"), "wheel": step.get("wheel", 0)}
    arguments = {"script_id": previous.get("script_id"),
        "script_execution_id": previous.get("script_execution_id"),
        "step_index": int(previous.get("step_index", 0)),
        "requested_inputs": requested,
        "requested_duration_ms": float(step.get("duration_ms",
            previous.get("step_duration_ms", previous.get("dispatched_ms", 0)))),
        "dispatch_events": [row for row in dispatches if isinstance(row, Mapping)],
        "completion_events": [row for row in completions if isinstance(row, Mapping)],
        "frame_duration_ms": float(previous.get("frame_duration_ms", 50.0)),
        "viewport": tuple(previous.get("viewport", (1280.0, 720.0))),
        "final_chunk": previous.get("final_chunk")}
    record = (accumulator.add(dispatch_events=arguments.pop("dispatch_events"),
        completion_events=arguments.pop("completion_events"),
        final_chunk=arguments.pop("final_chunk")) if accumulator is not None
        else verify_script_step(**arguments))
    return record.to_dict()


def _verified_script_step_outcome(observation: Any, previous: Mapping[str, Any]) -> str:
    return str(_verified_script_step_record(observation, previous)["status"])


def _indicator_progress_attribution(executions: list[Mapping[str, Any]]) -> str:
    """Attribute a delta conservatively to overlapping verified input executions."""
    input_executions = []
    for execution in executions:
        if execution.get("physical_execution_status", "completed") != "completed":
            return "uncertain"
        input_bearing = execution.get("input_bearing")
        if input_bearing is None:
            return "uncertain"
        if input_bearing:
            input_executions.append(execution)
    if not input_executions:
        return "passive"
    return "action-associated" if len(input_executions) == 1 else "uncertain"


class GcaStarterGameplayMixin:
    """Strategic script, lifecycle and execution decisions."""

    def _initialize_configuration(self, config: Mapping[str, Any]) -> None:
        self._strategic_interval_s = float(config.get(
            "gcastarter_llm_frequency_s", STRATEGIC_INTERVAL_S))
        self._strategic_initial_wait_s = float(config.get(
            "gcastarter_initial_wait_s", STRATEGIC_INTERVAL_S))
        self._strategic_max_scripts = int(config.get("gcastarter_max_scripts", 30))
        self._strategic_max_words = int(config.get("gcastarter_max_words", 300))
        self._strategic_max_images = int(config.get("gcastarter_max_images", 10))
        self._strategic_memory_path = Path(config.get(
            "gcastarter_memory_path", DEFAULT_MEMORY_PATH))
        self._strategic_screenshot_frequency_s = float(config.get(
            "gcastarter_screenshot_frequency_s", STRATEGIC_SCREENSHOT_INTERVAL_S))
        if not np.isfinite(self._strategic_interval_s) or self._strategic_interval_s <= 0:
            raise ValueError("GCA Starter LLM frequency must be a positive number of seconds")
        if not np.isfinite(self._strategic_initial_wait_s) or self._strategic_initial_wait_s < 0:
            raise ValueError("GCA Starter initial LLM wait must be a non-negative number of seconds")
        if (self._strategic_max_scripts < 0 or self._strategic_max_words < 0 or
                self._strategic_max_words > 300):
            raise ValueError("GCA Starter script limit must be non-negative and findings limit must be 0-300")
        if self._strategic_max_images < 1:
            raise ValueError("GCA Starter maximum strategic images must be a positive integer")
        if (not np.isfinite(self._strategic_screenshot_frequency_s) or
                self._strategic_screenshot_frequency_s <= 0):
            raise ValueError("GCA Starter screenshot frequency must be a positive number of seconds")

    def _reset_episode_state(self) -> None:
        self._script_library = None
        self._script_queue = ScriptPriorityQueue()
        self._lifecycle_script_ids = set()
        self._lifecycle_keys = set()
        self._start_restart = StartRestart(asynchronous_ocr=True)
        self._start_restart_eval = (StartRestartEvaluationMonitor(
            int(getattr(self, "_start_restart_eval_limit", 5)))
            if getattr(self, "eval_start_restart", False) else None)
        self._start_restart_eval_complete_emitted = False
        self._start_restart_eval_last_elapsed = 0.0
        self._lifecycle_start_indicated = False
        self._lifecycle_detection_enabled = False
        self._ppocr_lifecycle_lock = threading.Lock()
        self._ppocr_lifecycle_results: dict[str, dict[str, Any]] = {}
        self._ppocr_lifecycle_revision = 0
        self._lifecycle_seen_non_title = False
        self._lifecycle_state = "start"
        self._gameplay_confirmed = False
        # OCR evidence becomes eligible when a completed lifecycle action
        # yields input to CPU gameplay, even if lifecycle OCR stays unconfirmed.
        self._gameplay_evidence_eligible_since = None
        self._episode_memory: list[dict[str, str]] = []
        self._gameplay_plan = ""
        self._active_target = None
        navigator = getattr(self, "target_navigator", None)
        if navigator is not None:
            navigator.set_target(None)
        tracker = getattr(self, "_target_visual_tracker", None)
        if tracker is not None:
            tracker.reset()
        observer = getattr(self, "_target_semantic_observer", None)
        if observer is not None:
            observer.reset()
        labels = getattr(self, "_target_semantic_labels", None)
        if isinstance(labels, dict):
            labels.clear()
        self._strategic_recommendation_generation = 0
        self._required_capabilities = ()
        self._preferred_target_types = ()
        self._objective_indicators: list[dict[str, Any]] = []
        self._last_successful_restart_script_id = None
        self._lifecycle_recovery = None
        self._next_recovery_strategic_at = None
        self._strategic_recovery_recommendation = None
        self._strategic_task = None
        self._strategic_completed = None
        self._strategic_completed_queue = deque()
        self._strategic_text_context_messages: list[dict[str, str]] = []
        self._strategic_text_context_episode_id: str | None = None
        self._strategic_scheduler_task = None
        self._strategic_last_scheduler_trace_key = None
        self._strategic_scheduler_wake = asyncio.Event()
        self._strategic_response_processed = asyncio.Event()
        self._strategic_latest_snapshot = None
        self._strategic_previous_submit_monotonic = None
        self._strategic_schedule_due_monotonic = None
        self._strategic_scheduler_wake_monotonic = None
        self._strategic_callback_cpu_started = None
        self._strategic_last_prep_metrics = {}
        self._strategic_debug_tasks = set()
        self._strategic_worker_tasks = set()
        self._strategic_request_id = None
        self._strategic_request_started_at = None
        self._next_strategic_at = self._strategic_initial_wait_s
        self._strategic_screenshots = deque(maxlen=32)
        self._strategic_observation_capture_monotonic = {}
        self._strategic_capture_counter = 0
        self._strategic_history = deque(maxlen=MAX_EPISODE_EVIDENCE_RECORDS)
        self._previous_recommended_script_ids = []
        self._newly_registered_script_ids = []
        self._pending_initial_script_ids = set()
        self._previous_script = None
        self._active_script = None
        self._active_script_step = 0
        self._active_script_source = "gcastarter_cpu_script"
        self._active_script_request_id = None
        self._active_script_execution_id = None
        self._active_script_selection_details = {}
        self._failed_active_script_execution_ids: set[str] = set()
        self._queued_batch_request_id = None
        self._script_origin_request_ids = {}
        self._script_recommendation_request_ids = {}
        self._script_applicability_request_ids = {}
        self._expired_cpu_recommendation_applicability: set[str] = set()
        self._spatial_target_evidence = {}
        self._script_provenance = {}
        self._strategic_request_sources: dict[str, dict[str, Any]] = {}
        self._active_step_total_frames = 0
        self._active_step_remaining_frames = 0
        self._active_step_fps = 20.0
        self._strategic_submission = None
        self._strategic_submissions = {}
        self._strategic_context_generation = 0
        self._gameplay_title_invalidated = False
        self._strategic_scene_id = None
        self._pending_score_results = queue.SimpleQueue()
        self._latest_valid_score_reading = None
        self._score_suspect_value = None
        self._score_suspect_count = 0
        self._score_context_generation = 0
        self._score_source_generations = {}
        self._indicator_source_generations = {}
        self._indicator_source_definitions = {}
        self._gameplay_text_source_generations = {}
        self._score_source_lock = threading.Lock()
        self._score_execution_history = deque(maxlen=2048)
        self._score_source_execution_snapshots = {}
        self._indicator_source_execution_snapshots = {}
        self._cpu_failure_execution_history = deque(maxlen=1024)
        self._pending_indicator_results = queue.SimpleQueue()
        self._pending_gameplay_text_results = queue.SimpleQueue()
        self._recovery_measurement_buffers = {
            "score": deque(maxlen=MAX_EPISODE_EVIDENCE_RECORDS),
            "indicators": deque(maxlen=MAX_EPISODE_EVIDENCE_RECORDS),
            "text": deque(maxlen=MAX_EPISODE_EVIDENCE_RECORDS)}
        self._recovery_execution_evidence = deque(maxlen=512)
        self._lifecycle_confirmed_at = None
        self._lifecycle_active_observation_ids = set()
        self._lifecycle_attempt_context_open = False
        self._indicator_baselines: dict[str, dict[str, Any]] = {}
        self._gameplay_text_observations = deque(maxlen=MAX_EPISODE_EVIDENCE_RECORDS)
        self._failure_message_events = deque(maxlen=128)
        self._failure_message_states: dict[str, dict[str, Any]] = {}
        self._failure_event_sequence = 0
        self._processed_failure_event_ids: set[str] = set()
        self._pending_failure_event_ids: set[str] = set()
        self._failure_feedback_delivered_revisions: dict[str, int] = {}
        self._pending_cpu_failure_feedback = deque(maxlen=128)
        self._failure_assessment_keys: set[tuple[Any, ...]] = set()
        self._debug_score_changes = deque(maxlen=MAX_EPISODE_EVIDENCE_RECORDS)
        self._strategic_objective_changes = deque(maxlen=MAX_EPISODE_EVIDENCE_RECORDS)
        self._debug_indicator_changes = deque(maxlen=MAX_EPISODE_EVIDENCE_RECORDS)
        self._debug_failure_assessments = deque(maxlen=128)
        self._a05_current_state = {"context_generation": self._score_context_generation,
            "score": None, "indicators": {}, "failure_messages": []}

    def _activate_episode(self, context, game, player_context) -> None:
        self._reset_episode_state()
        self._start_restart = StartRestart(asynchronous_ocr=True)
        if getattr(self, "eval_start_restart", False):
            from pathlib import Path
            root = Path(os.environ.get("GCA_GGA_TRACE_ROOT", "."))
            run_id = os.environ.get("GCA_GGA_RUN_ID", "episode")
            game_id = str(getattr(game, "game_id", None) or "game")
            episode_id = str(getattr(context, "episode_id", None) or "episode")
            directory = root / "start_restart_eval" / f"{run_id}_{game_id}_{episode_id}"
            self._start_restart_eval = StartRestartEvaluationMonitor(
                int(getattr(self, "_start_restart_eval_limit", 5)), directory)
        controls = getattr(getattr(context.game, "player", None), "controls", None)
        allowed = set(self._allowed_keys)
        allowed.update(str(key) for key in (getattr(controls, "lifecycle_keys", ()) or ()))
        allowed.update(str(key) for key in (getattr(controls, "start_keys", ()) or ()))
        allowed.update(str(key) for key in (getattr(controls, "restart_keys", ()) or ()))
        self._lifecycle_keys = {normalize_key(str(key)) for key in (
            *(getattr(controls, "lifecycle_keys", ()) or ()),
            *(getattr(controls, "start_keys", ()) or ()),
            *(getattr(controls, "restart_keys", ()) or ()))}
        self._script_library = ScriptLibrary(allowed_keys=allowed,
            allow_mouse=self._allow_mouse)
        script_arms = []
        for arm in list(self.explorer.arms):
            try:
                candidate = cpu_arm_to_script(arm)
                if self._script_uses_declared_lifecycle_key(candidate):
                    continue
                script = self._script_library.register_cpu_script(candidate)
            except ValueError:
                continue
            provenance = getattr(self, "_script_provenance", None)
            if not isinstance(provenance, dict):
                provenance = self._script_provenance = {}
            provenance[script["script_id"]] = "cpu_generated"
            script_arms.append(("script", script["script_id"]))
        declared_start = list(getattr(controls, "start_keys", ()) or ())
        declared_restart = list(getattr(controls, "restart_keys", ()) or ())
        instructions = " ".join((str(getattr(player_context, "control_notes", "") or ""),
            str(getattr(game, "game_rules", None) or getattr(game, "description", "") or "")))
        any_key_starts = bool(re.search(
            r"\bany\s+(?:keyboard\s+)?key\b.{0,40}\b(start|begin|play)\b|"
            r"\b(start|begin|play)\b.{0,40}\bany\s+(?:keyboard\s+)?key\b",
            instructions, flags=re.IGNORECASE))
        start_indicated = bool(self._lifecycle_keys or declared_start or any_key_starts or re.search(
            r"\b(?:press|hit|tap|click|use)\b.{0,45}\b(?:start|begin|play)\b|"
            r"\b(?:start|begin|play)\b.{0,45}\b(?:button|key|to start|to begin)\b",
            instructions, flags=re.IGNORECASE))
        self._lifecycle_start_indicated = start_indicated
        self._lifecycle_detection_enabled = bool(
            self._lifecycle_keys or declared_start or declared_restart or any_key_starts)
        self._lifecycle_seen_non_title = False
        # Static instructions define supported recovery controls. The initial
        # lifecycle state is still decided from the current screenshot.
        self._lifecycle_state = "unknown"
        self._gameplay_confirmed = False
        self._gameplay_evidence_eligible_since = None
        self.explorer.arms = self._exploration_arms(list(dict.fromkeys(script_arms)))
        self.explorer.last_elapsed = -1.0
        if getattr(self, "_strategic_temp", None) is not None:
            self._strategic_temp.cleanup()
        self._strategic_temp = tempfile.TemporaryDirectory(
            prefix="gcastarter-strategic-scripts-")



    @staticmethod
    def _cpu_action(action: Mapping[str, Any]) -> dict[str, Any]:
        return dict(action)

    def _submit_ppocr_service(self, observation, *, previous=None,
                             reward_eligible: bool = False) -> bool:
        """Submit the latest screen for asynchronous score OCR and debug reporting."""
        writer = getattr(self, "debug_dump_writer", None)
        worker = getattr(self, "_ppocr_service", None)
        if worker is None:
            return False
        context = getattr(self, "_context", None)
        game = getattr(context, "game", None)
        run_id = os.environ.get("GCA_GGA_RUN_ID", "episode")
        game_id = str(getattr(game, "game_id", None) or
            getattr(game, "game_name", None) or "game")
        observation_id = getattr(observation, "observation_id", None)
        track_gameplay_measurements = bool(getattr(
            worker, "enable_gameplay_measurements", True))
        if observation_id and track_gameplay_measurements:
            with self._score_source_lock:
                # A score delta spans two OCR timestamps, so the immediately
                # preceding action is not a reliable causal attribution.
                self._score_source_generations[str(observation_id)] = \
                    self._score_context_generation
                snapshots = getattr(self, "_score_source_execution_snapshots", None)
                if not isinstance(snapshots, dict):
                    snapshots = self._score_source_execution_snapshots = {}
                snapshots[str(observation_id)] = tuple(dict(item) for item in
                    getattr(self, "_score_execution_history", ())
                    if item.get("context_generation") == self._score_context_generation and
                    item.get("physical_execution_status") == "completed")
                indicator_snapshots = getattr(self,
                    "_indicator_source_execution_snapshots", None)
                if not isinstance(indicator_snapshots, dict):
                    indicator_snapshots = self._indicator_source_execution_snapshots = {}
                indicator_snapshots[str(observation_id)] = snapshots[str(observation_id)]
                self._indicator_source_generations[str(observation_id)] = \
                    self._score_context_generation
                definitions = getattr(self, "_indicator_source_definitions", None)
                if not isinstance(definitions, dict):
                    definitions = self._indicator_source_definitions = {}
                definitions[str(observation_id)] = [
                    dict(item) for item in getattr(self, "_objective_indicators", ())
                    if isinstance(item, Mapping)]
                text_generations = getattr(self, "_gameplay_text_source_generations", None)
                if not isinstance(text_generations, dict):
                    text_generations = self._gameplay_text_source_generations = {}
                text_generations[str(observation_id)] = self._score_context_generation
                # Keep mappings until their asynchronous workers publish results.
                # A fixed count silently discarded valid slow OCR completions;
                # lifecycle invalidation clears all mappings for obsolete context.
        objective_indicators = (list(getattr(self, "_objective_indicators", ()))
            if track_gameplay_measurements else [])
        def discard_tracking(discarded_id):
            if not discarded_id:
                return
            with self._score_source_lock:
                self._score_source_generations.pop(discarded_id, None)
                self._indicator_source_generations.pop(discarded_id, None)
                self._indicator_source_definitions.pop(discarded_id, None)
                getattr(self, "_gameplay_text_source_generations", {}).pop(
                    discarded_id, None)
        if objective_indicators:
            submitted = bool(worker.submit(observation, run_id=run_id,
                game_id=game_id, objective_indicators=objective_indicators,
                on_discard=discard_tracking))
        else:
            submitted = bool(worker.submit(observation, run_id=run_id, game_id=game_id,
                on_discard=discard_tracking))
        if not submitted and observation_id and track_gameplay_measurements:
            with self._score_source_lock:
                self._score_source_generations.pop(str(observation_id), None)
                self._indicator_source_generations.pop(str(observation_id), None)
                self._indicator_source_definitions.pop(str(observation_id), None)
                getattr(self, "_gameplay_text_source_generations", {}).pop(
                    str(observation_id), None)
        return submitted

    def _receive_lifecycle_result(self, result: Any, source: Any,
                                     image_bytes: bytes) -> None:
        """Retain PP-OCR lifecycle evidence with its exact source screenshot."""
        observation_id = getattr(source, "observation_id", None)
        measurements = getattr(result, "measurements", None)
        if (not observation_id or not isinstance(measurements, Mapping) or
                str(measurements.get("state") or "unknown") not in {
                    "start", "restart", "active"}):
            return
        record = {"lifecycle": dict(measurements),
            "source_observation_id": str(observation_id),
            "source_timestamp_s": getattr(source, "timestamp_s", None),
            "source_image_bytes": bytes(image_bytes)}
        with self._ppocr_lifecycle_lock:
            self._ppocr_lifecycle_results[str(observation_id)] = record
            self._ppocr_lifecycle_revision = int(getattr(
                self, "_ppocr_lifecycle_revision", 0)) + 1
            if str(measurements.get("state") or "unknown") == "active":
                active_ids = getattr(self, "_lifecycle_active_observation_ids", None)
                if active_ids is None:
                    active_ids = self._lifecycle_active_observation_ids = set()
                active_ids.add(str(observation_id))
                if len(active_ids) > MAX_EPISODE_EVIDENCE_RECORDS:
                    active_ids.clear()
                    active_ids.add(str(observation_id))
            while len(self._ppocr_lifecycle_results) > MAX_EPISODE_EVIDENCE_RECORDS:
                self._ppocr_lifecycle_results.pop(next(iter(
                    self._ppocr_lifecycle_results)))

    def _take_lifecycle_buffered_evidence(self, kind: str, pending: Any,
                                             now: float) -> list[Any] | None:
        """Buffer OCR until active confirmation or a completed gameplay handoff.

        Recovery-screen values are discarded at confirmation. Rows from an OCR
        source explicitly classified active, or captured after confirmation,
        retain their source ID and timestamp and can enter gameplay scoring.
        """
        buffers = getattr(self, "_recovery_measurement_buffers", None)
        if buffers is None:
            buffers = self._recovery_measurement_buffers = {
                name: deque(maxlen=MAX_EPISODE_EVIDENCE_RECORDS)
                for name in ("score", "indicators", "text")}
        buffer = buffers[kind]
        while True:
            try:
                buffer.append(pending.get_nowait())
            except queue.Empty:
                break
        confirmed = (getattr(self, "_lifecycle_state", "active") == "active" and
            bool(getattr(self, "_gameplay_confirmed", True)))
        handoff_at = getattr(self, "_gameplay_evidence_eligible_since", None)
        if not confirmed and not isinstance(handoff_at, (int, float)):
            return None
        if not confirmed:
            ready, deferred = [], deque(maxlen=buffer.maxlen)
            while buffer:
                item = buffer.popleft()
                if not isinstance(item, (tuple, list)) or len(item) < 4:
                    continue
                source_time = item[2]
                if isinstance(source_time, (int, float)) and float(source_time) > float(now):
                    deferred.append(item)
                elif isinstance(source_time, (int, float)) and float(source_time) >= float(handoff_at):
                    ready.append(item)
            buffer.extend(deferred)
            return ready
        confirmed_at = getattr(self, "_lifecycle_confirmed_at", None)
        if confirmed_at is None:
            ready, deferred = [], deque(maxlen=buffer.maxlen)
            while buffer:
                item = buffer.popleft()
                if (isinstance(item, (tuple, list)) and len(item) >= 4 and
                        (not isinstance(item[2], (int, float)) or
                            float(item[2]) <= float(now))):
                    ready.append(item)
                else:
                    deferred.append(item)
            buffer.extend(deferred)
            return ready
        active_ids = getattr(self, "_lifecycle_active_observation_ids", set())
        lifecycle_results = getattr(self, "_ppocr_lifecycle_results", {})
        ready, deferred = [], deque(maxlen=buffer.maxlen)
        while buffer:
            item = buffer.popleft()
            if not isinstance(item, (tuple, list)) or len(item) < 4:
                continue
            source_time, source_id = item[2], str(item[3])
            if isinstance(source_time, (int, float)) and float(source_time) > float(now):
                deferred.append(item)
                continue
            result = lifecycle_results.get(source_id, {})
            lifecycle = result.get("lifecycle", {}) if isinstance(result, Mapping) else {}
            explicitly_active = (source_id in active_ids or isinstance(lifecycle, Mapping) and
                str(lifecycle.get("state") or "").casefold() == "active")
            post_confirmation = (isinstance(confirmed_at, (int, float)) and
                isinstance(source_time, (int, float)) and
                float(source_time) >= float(confirmed_at))
            if explicitly_active or post_confirmation:
                ready.append(item)
        buffer.extend(deferred)
        return ready

    def _fresh_lifecycle_evidence(self, observation: Any,
                                     image_bytes: bytes,
                                     controller: Any) -> dict[str, Any] | None:
        """Return the newest PP-OCR result for this or a visually matching frame."""
        lock = getattr(self, "_ppocr_lifecycle_lock", None)
        if lock is None:
            return None
        with lock:
            records = list(getattr(self, "_ppocr_lifecycle_results", {}).values())
        if not records:
            return None
        observation_id = getattr(observation, "observation_id", None)
        try:
            from io import BytesIO
            from PIL import Image
            current = Image.open(BytesIO(image_bytes)).convert("RGB")
        except (OSError, ValueError):
            return None
        from agents._gcav4.start_restart import _ocr_cache_matches
        for record in reversed(records):
            if observation_id and record["source_observation_id"] == str(observation_id):
                return record
            try:
                source = Image.open(BytesIO(record["source_image_bytes"])).convert("RGB")
            except (OSError, ValueError):
                continue
            if _ocr_cache_matches(source, current, float(controller.similarity_threshold)):
                return record
            lifecycle = record.get("lifecycle")
            if isinstance(lifecycle, Mapping) and str(lifecycle.get("state") or "").casefold() in {
                    "start", "restart"}:
                try:
                    button_raw = lifecycle.get("button_coordinates_normalized")
                    button = (tuple(float(value) for value in button_raw[:2])
                        if isinstance(button_raw, (list, tuple)) and len(button_raw) >= 2 else None)
                    regions = tuple((str(item.get("label") or ""),
                        tuple(float(value) for value in item.get("bbox", ())))
                        for item in lifecycle.get("button_regions_normalized", ()) or ()
                        if isinstance(item, Mapping) and len(item.get("bbox", ())) == 4)
                except (TypeError, ValueError):
                    button, regions = None, ()
                recognition = LifecycleRecognition(str(lifecycle["state"]).casefold(),
                    str(lifecycle.get("text") or ""), button,
                    str(lifecycle["restart_key"]) if lifecycle.get("restart_key") else None,
                    str(lifecycle["start_key"]) if lifecycle.get("start_key") else None,
                    button_regions_normalized=regions)
                if (button is not None and _recovery_target_matches(source, current,
                        {"click_coordinates": button}, (recognition,),
                        float(controller.similarity_threshold))):
                    return record
        return None


    def _apply_strategic_measurements(self, parsed: Mapping[str, Any],
            submission: Mapping[str, Any], observation: Any) -> None:
        """Queue V6 measurements through existing score and indicator feedback."""
        images = submission.get("image_index", ())
        source = next((row for row in reversed(images)
            if isinstance(row, Mapping) and row.get("observation_id")), None)
        if source is None:
            return
        source_id = str(source["observation_id"])
        source_time = source.get("timestamp_s", source.get("t"))
        if not isinstance(source_time, (int, float)) or isinstance(source_time, bool):
            source_time = float(getattr(observation, "t", 0.0))
        source_time = float(source_time)
        generation = int(getattr(self, "_score_context_generation", 0))
        history = tuple(dict(row) for row in getattr(
            self, "_score_execution_history", ())
            if isinstance(row, Mapping) and isinstance(row.get("started_at_s"),
                (int, float)) and float(row["started_at_s"]) <= source_time)
        score = parsed.get("score")
        if (isinstance(score, (int, float)) and not isinstance(score, bool) and
                math.isfinite(float(score))):
            self._pending_score_results.put((generation, score, source_time,
                source_id, None, (), (), None, history))

        definitions = [dict(row) for row in getattr(self, "_objective_indicators", ())
            if isinstance(row, Mapping)]
        by_name = {str(row.get("name") or "").casefold(): row for row in definitions}
        values = []
        for item in parsed.get("indicator_values", ()):
            if not isinstance(item, Mapping):
                continue
            name = str(item.get("name") or "").strip()
            definition = by_name.get(name.casefold())
            if not name or definition is None:
                continue
            value, maximum = item.get("value"), item.get("max_value")
            if isinstance(value, bool) or not (value is None or
                    isinstance(value, (int, float)) and math.isfinite(float(value))):
                value = None
            if isinstance(maximum, bool) or not (maximum is None or
                    isinstance(maximum, (int, float)) and math.isfinite(float(maximum))):
                maximum = None
            values.append({"name": str(definition.get("name") or name),
                "kind": definition.get("kind"), "value": value,
                "max_value": maximum,
                "reward_semantics": definition.get("reward_semantics")})
        self._pending_indicator_results.put((generation, values, source_time,
            source_id, definitions, history))

        failures = parsed.get("gameplay_failures", ())
        normalized_failures = []
        if isinstance(failures, list):
            normalized_failures = [message[:240] for message in failures
                if isinstance(message, str) and message.strip()]
            regions = [{"text": message} for message in normalized_failures
                if isinstance(message, str) and message.strip()]
            GcaStarterGameplayMixin._observe_failure_messages(
                self, regions, source_id, source_time)
            GcaStarterGameplayMixin._resolve_pending_failure_events(
                self, float(getattr(observation, "t", source_time)))
        GcaStarterGameplayMixin._emit_debug_event(self,
            "gcastarter.strategic_measurement", {
                "state": "completed", "source_observation_id": source_id,
                "source_timestamp_s": source_time,
                "score_present": isinstance(score, (int, float)) and
                    not isinstance(score, bool) and math.isfinite(float(score)),
                "indicator_value_count": sum(item.get("value") is not None
                    for item in values),
                "gameplay_failure_count": len(normalized_failures),
                "objective_indicator_count": len(definitions)})



    @staticmethod
    def _indicator_numeric_value(value: Any) -> float | None:
        if isinstance(value, bool) or value is None:
            return None
        raw = str(value).strip().replace(",", "")
        if "/" in raw:
            raw = raw.split("/", 1)[0].strip()
        try:
            parsed = float(raw)
        except (TypeError, ValueError, OverflowError):
            return None
        return parsed if np.isfinite(parsed) else None

    def _emit_debug_event(self, event_type: str, payload: Mapping[str, Any]) -> None:
        source_id = payload.get("source_observation_id")
        timestamp = payload.get("source_timestamp_s")
        writer = getattr(self, "_trace_writer", None)
        if writer is not None:
            writer.emit(event_type, dict(payload), elapsed_s=timestamp,
                correlations={"observation_id": source_id} if source_id else None,
                critical=False)
        debug = getattr(self, "debug_dump_writer", None)
        if debug is not None:
            debug.submit_event(event_type, dict(payload), elapsed_s=timestamp,
                observation_id=source_id)

    def _reset_a05_current_state(self, *, reason: str) -> None:
        self._a05_current_state = {"context_generation": int(
            getattr(self, "_score_context_generation", 0)), "reset_reason": reason,
            "score": None, "indicators": {}, "failure_messages": []}
        failures = getattr(self, "_debug_failure_assessments", None)
        if failures is not None:
            failures.clear()

    def _emit_a05_current_state(self, observation: Any, *, score_readings: Any = (),
            history_record: Mapping[str, Any] | None = None) -> None:
        """Emit a debug-only source-grounded snapshot of currently observed game state."""
        if getattr(self, "debug_dump_writer", None) is None:
            return
        generation = int(getattr(self, "_score_context_generation", 0))
        state = getattr(self, "_a05_current_state", None)
        if not isinstance(state, dict) or state.get("context_generation") != generation:
            self._reset_a05_current_state(reason="context_generation_changed")
            state = self._a05_current_state
        for reading in score_readings or ():
            if not isinstance(reading, Mapping) or reading.get("value") is None:
                continue
            if reading.get("attribution_status") not in {
                    "baseline_initialized", "no_score_change", "credited",
                    "ambiguous_unattributed", "no_verified_execution",
                    "not_reward_eligible", "unknown_arm", "score_baseline_corrected"}:
                continue
            state["score"] = {"value": reading.get("value"),
                "source_observation_id": reading.get("source_observation_id"),
                "source_timestamp_s": reading.get("source_timestamp_s")}
        state["indicators"] = {key: {"name": value.get("name"),
            "kind": value.get("kind"), "value": value.get("value"),
            "max_value": value.get("max_value"),
            "source_observation_id": value.get("source_observation_id"),
            "source_timestamp_s": value.get("source_timestamp_s")}
            for key, value in getattr(self, "_indicator_baselines", {}).items()
            if isinstance(value, Mapping)}
        state["failure_messages"] = [dict(item) for item in getattr(
            self, "_debug_failure_assessments", ())]
        execution = None
        if isinstance(history_record, Mapping):
            execution = {"script_id": history_record.get("script_id"),
                "execution_id": history_record.get("script_execution_id"),
                "request_id": history_record.get("request_id"),
                "status": history_record.get("physical_execution_status"),
                "source_observation_id": history_record.get("before_observation_id"),
                "source_timestamp_s": history_record.get("t"),
                "result_observation_id": history_record.get("after_observation_id") or
                    getattr(observation, "observation_id", None),
                "result_timestamp_s": float(observation.t),
                "requested_inputs": history_record.get("execution_record", {}).get(
                    "requested_inputs") if isinstance(history_record.get(
                        "execution_record"), Mapping) else None}
        observation_id = getattr(observation, "observation_id", None)
        self._emit_debug_event("gcastarter.current_game_state", {
            "source_observation_id": observation_id,
            "source_timestamp_s": float(observation.t),
            "context_generation": generation,
            "lifecycle": {"state": getattr(self, "_lifecycle_state", "unknown"),
                "source_observation_id": observation_id,
                "source_timestamp_s": float(observation.t)},
            "score": dict(state["score"]) if isinstance(state.get("score"), Mapping) else None,
            "health_resources": list(state["indicators"].values()),
            "execution": execution,
            "observed_failure_messages": list(state["failure_messages"])})

    def _collect_indicator_changes(self, now: float) -> list[dict[str, Any]]:
        pending = getattr(self, "_pending_indicator_results", None)
        if pending is None:
            return []
        buffered = self._take_lifecycle_buffered_evidence("indicators", pending, now)
        if buffered is None:
            return []
        current_generation = int(getattr(self, "_score_context_generation", 0))
        rows = []
        for row in buffered:
            generation, indicators, source_time, source_id, *definition_rows = row
            execution_snapshot = (definition_rows[1] if len(definition_rows) > 1 and
                isinstance(definition_rows[1], (tuple, list)) else None)
            if generation == current_generation and (source_time is None or
                    float(source_time) <= float(now)):
                rows.append((source_time, source_id, indicators,
                    definition_rows[0] if definition_rows else [], execution_snapshot))
        rows.sort(key=lambda row: (row[0] is None, row[0] or 0.0))
        reward_changes = []
        for (source_time, source_id, indicators, submitted_definitions,
                execution_snapshot) in rows:
            current_definitions = {str(item.get("name") or "").casefold(): item
                for item in getattr(self, "_objective_indicators", ())
                if isinstance(item, Mapping)}
            definitions = {str(item.get("name") or "").casefold(): item
                for item in (submitted_definitions or list(current_definitions.values()))
                if isinstance(item, Mapping)}
            for indicator in indicators:
                if not isinstance(indicator, Mapping):
                    continue
                name = str(indicator.get("name") or indicator.get("kind") or "").strip()
                value = self._indicator_numeric_value(indicator.get("value"))
                if not name or value is None:
                    continue  # Missing/invalid OCR never replaces a valid baseline.
                maximum = self._indicator_numeric_value(indicator.get("max_value"))
                key = name.casefold()
                definition = definitions.get(key, {})
                current_definition = current_definitions.get(key)
                if ((submitted_definitions and
                        (current_definition is None or current_definition != definition)) or
                        (not submitted_definitions and current_definitions and
                            current_definition is None)):
                    continue
                reward_semantics = (indicator.get("reward_semantics") or
                    definition.get("reward_semantics"))
                previous = self._indicator_baselines.get(key)
                if previous is None:
                    self._indicator_baselines[key] = {"name": name, "value": value,
                        "kind": indicator.get("kind"),
                        "max_value": maximum,
                        "normalization_scale": max(1.0, abs(float(value)),
                            abs(float(maximum)) if maximum is not None else 0.0),
                        "reward_semantics": reward_semantics,
                        "source_observation_id": source_id,
                        "source_timestamp_s": source_time}
                    self._emit_debug_event("gcastarter.objective_indicator_baseline", {
                        "indicator_name": name, "current_value": value,
                        "current_max_value": maximum,
                        "source_observation_id": source_id,
                        "source_timestamp_s": source_time})
                    continue
                if maximum is None:
                    maximum = previous.get("max_value")
                start = previous.get("source_timestamp_s")
                end = source_time
                source_executions = (execution_snapshot if execution_snapshot is not None else
                    getattr(self, "_score_execution_history", ()))
                executions = [dict(item) for item in source_executions
                    if isinstance(start, (int, float)) and isinstance(end, (int, float))
                    and float(item.get("started_at_s", float("inf"))) <= float(end)
                    and float(item.get("completed_at_s", float("-inf"))) >= float(start)]
                if (float(previous["value"]) == value and
                        previous.get("max_value") == maximum):
                    prior_source_id = previous.get("source_observation_id")
                    previous.update(name=name, source_observation_id=source_id,
                        source_timestamp_s=source_time)
                    if isinstance(reward_semantics, Mapping):
                        reward_changes.append({"indicator_name": name,
                            "indicator_kind": indicator.get("kind", previous.get("kind")),
                            "previous_value": value, "current_value": value, "delta": 0.0,
                            "reward_semantics": dict(reward_semantics),
                            "normalization_scale": previous.get("normalization_scale"),
                            "progress_attribution": _indicator_progress_attribution(executions),
                            "source_observation_id": source_id,
                            "previous_source_observation_id": prior_source_id,
                            "measurement_interval": (start, source_time),
                            "executions": [{"script_id": item.get("arm", (None, None))[1],
                                "execution_id": item.get("execution_id"),
                                "started_at_s": item.get("started_at_s"),
                                "completed_at_s": item.get("completed_at_s"),
                                "physical_execution_status": item.get(
                                    "physical_execution_status")} for item in executions]})
                    continue
                progress_attribution = _indicator_progress_attribution(executions)
                delta = value - float(previous["value"])
                previous_maximum = previous.get("max_value")
                maximum_delta = (maximum - float(previous_maximum)
                    if maximum is not None and previous_maximum is not None else None)
                self._emit_debug_event("gcastarter.objective_indicator_change", {
                    "indicator_name": name,
                    "indicator_kind": indicator.get("kind", previous.get("kind")),
                    "previous_value": previous["value"], "current_value": value,
                    "previous_max_value": previous_maximum,
                    "current_max_value": maximum, "maximum_delta": maximum_delta,
                    "delta": delta,
                    "direction": "positive" if delta > 0 else
                        "negative" if delta < 0 else "unchanged",
                    "previous_source_observation_id": previous.get("source_observation_id"),
                    "source_observation_id": source_id,
                    "previous_source_timestamp_s": start,
                    "source_timestamp_s": source_time,
                    "reward_semantics": reward_semantics,
                    "progress_attribution": progress_attribution,
                    "executions": [{"script_id": item.get("arm", [None, None])[1],
                        "execution_id": item.get("execution_id"),
                        "started_at_s": item.get("started_at_s"),
                        "completed_at_s": item.get("completed_at_s"),
                        "input_bearing": item.get("input_bearing"),
                        "physical_execution_status": item.get("physical_execution_status")}
                        for item in executions]})
                changes = getattr(self, "_strategic_objective_changes", None)
                if changes is None:
                    changes = self._strategic_objective_changes = deque(
                        maxlen=MAX_EPISODE_EVIDENCE_RECORDS)
                changes.append({
                    "indicator_name": name, "delta": delta,
                    "source_timestamp_s": source_time,
                    "source_observation_id": source_id,
                    "progress_attribution": progress_attribution,
                    "executions": [{"script_id": item.get("arm", [None, None])[1],
                        "execution_id": item.get("execution_id"),
                        "physical_execution_status": item.get("physical_execution_status")}
                        for item in executions]})
                if isinstance(reward_semantics, Mapping):
                    reward_changes.append({"indicator_name": name,
                        "indicator_kind": indicator.get("kind", previous.get("kind")),
                        "previous_value": previous["value"], "current_value": value,
                        "delta": delta, "reward_semantics": dict(reward_semantics),
                        "normalization_scale": previous.get("normalization_scale"),
                        "progress_attribution": progress_attribution,
                        "source_observation_id": source_id,
                        "previous_source_observation_id": previous.get(
                            "source_observation_id"),
                        "measurement_interval": (start, source_time),
                        "executions": [{"script_id": item.get("arm", (None, None))[1],
                            "execution_id": item.get("execution_id"),
                            "started_at_s": item.get("started_at_s"),
                            "completed_at_s": item.get("completed_at_s"),
                            "physical_execution_status": item.get(
                                "physical_execution_status")} for item in executions]})
                if getattr(self, "debug_dump_writer", None) is not None:
                    self._debug_indicator_changes.append({
                        "indicator_name": name, "previous_value": previous["value"],
                        "indicator_kind": indicator.get("kind", previous.get("kind")),
                        "current_value": value, "delta": delta,
                        "progress_attribution": progress_attribution,
                        "previous_source_observation_id": previous.get("source_observation_id"),
                        "source_observation_id": source_id,
                        "executions": [{"script_id": item.get("arm", [None, None])[1],
                            "execution_id": item.get("execution_id"),
                            "input_bearing": item.get("input_bearing"),
                            "physical_execution_status": item.get("physical_execution_status")}
                            for item in executions if item.get("execution_id")]})
                self._indicator_baselines[key] = {"name": name, "value": value,
                    "kind": indicator.get("kind", previous.get("kind")),
                    "max_value": maximum,
                    "reward_semantics": reward_semantics,
                    "source_observation_id": source_id,
                    "source_timestamp_s": source_time}
        return reward_changes


    def _collect_gameplay_text_observations(self, now: float) -> None:
        pending = getattr(self, "_pending_gameplay_text_results", None)
        if pending is None:
            GcaStarterGameplayMixin._resolve_pending_failure_events(self, float(now))
            return
        buffered = self._take_lifecycle_buffered_evidence("text", pending, now)
        if buffered is None:
            return
        if not buffered:
            GcaStarterGameplayMixin._resolve_pending_failure_events(self, float(now))
            return
        generation = int(getattr(self, "_score_context_generation", 0))
        ready = []
        for item in buffered:
            item_generation, regions, source_time, source_id = item
            if item_generation == generation and (source_time is None or source_time <= now):
                ready.append((source_time, source_id, regions))
        ready.sort(key=lambda row: (row[0] is None, row[0] or 0.0))
        processed_source_ids = set()
        for source_time, source_id, regions in ready:
            processed_source_ids.add(str(source_id))
            instruction_text = " ".join(" ".join(str(region.get("text") or "").split())
                for region in regions)
            if (instruction_text and re.search(
                    r"\b(?:controls?|press|hold|click|mouse|keyboard|to move|to shoot|to attack)\b",
                    instruction_text, re.I)):
                self._register_discovered_control_candidates(instruction_text)
            window_start = (float(source_time) - float(getattr(
                self, "_strategic_interval_s", STRATEGIC_INTERVAL_S))
                if isinstance(source_time, (int, float)) else float("-inf"))
            executions = [dict(row) for row in getattr(self, "_score_execution_history", ())
                if row.get("context_generation") == generation and
                float(row.get("started_at_s", float("inf"))) <= float(
                    source_time if source_time is not None else now) and
                float(row.get("completed_at_s", float("-inf"))) >= window_start]
            failure_regions = [region for region in regions
                if _is_explicit_failure_message(str(region.get("text") or ""))]
            touched_events = GcaStarterGameplayMixin._observe_failure_messages(
                self, failure_regions, source_id, source_time)
            record = {"source_observation_id": source_id,
                "source_timestamp_s": source_time, "regions": regions,
                "failure_feedback": [],
                "executions": [{"script_id": row.get("arm", [None, None])[1],
                    "execution_id": row.get("execution_id"),
                    "started_at_s": row.get("started_at_s"),
                    "completed_at_s": row.get("completed_at_s"),
                    "requested_inputs": row.get("requested_inputs")}
                    for row in executions]}
            self._gameplay_text_observations.append(record)
            record["failure_feedback"] = [dict(row) for row in touched_events]
            if getattr(self, "debug_dump_writer", None) is not None:
                self._emit_debug_event("gcastarter.gameplay_text_observation", record)
        GcaStarterGameplayMixin._resolve_pending_failure_events(self, float(now))
        events_by_id = {row["failure_event_id"]: row for row in
            getattr(self, "_failure_message_events", ())}
        for record in getattr(self, "_gameplay_text_observations", ()):
            if str(record.get("source_observation_id")) not in processed_source_ids:
                continue
            record["failure_feedback"] = [dict(events_by_id[event["failure_event_id"]])
                for event in record.get("failure_feedback", ())
                if event.get("failure_event_id") in events_by_id]

    def _observe_failure_messages(self, failure_regions, source_id, source_time):
        states = getattr(self, "_failure_message_states", None)
        if not isinstance(states, dict):
            states = self._failure_message_states = {}
        events = getattr(self, "_failure_message_events", None)
        if events is None:
            events = self._failure_message_events = deque(maxlen=128)
        current = {}
        for region in failure_regions:
            message = " ".join(str(region.get("text") or "").split())[:240]
            key = message.casefold()
            if key:
                current.setdefault(key, message)
        touched = []
        for key, state in states.items():
            if state.get("active") and key not in current:
                event = GcaStarterGameplayMixin._failure_event_by_id(
                    self, state.get("failure_event_id"))
                if event is not None:
                    event["event_state"] = "disappeared"
                    event["disappeared_observation_id"] = str(source_id)
                    event["disappeared_timestamp_s"] = source_time
                    event["revision"] = int(event.get("revision", 0)) + 1
                    touched.append(event)
                state["active"] = False
        for key, message in current.items():
            state = states.get(key)
            if state is None or not state.get("active"):
                occurrence = int(state.get("occurrence_count", 0) if state else 0) + 1
                self._failure_event_sequence = int(getattr(
                    self, "_failure_event_sequence", 0)) + 1
                event_id = f"failure-{self._failure_event_sequence:04d}"
                event = {"failure_event_id": event_id, "revision": 1,
                    "message": message,
                    "event_state": "recurred" if occurrence > 1 else "appeared",
                    "occurrence": occurrence,
                    "source_observation_id": str(source_id),
                    "source_timestamp_s": source_time,
                    "last_observation_id": str(source_id),
                    "last_source_timestamp_s": source_time,
                    "persistence_count": 1,
                    "associated_execution_ids": [],
                    "associated_script_ids": [], "associated_executions": [],
                    "execution_id": None, "script_id": None,
                    "target_coordinates": None,
                    "association_status": "unresolved_no_execution_evidence",
                    "attribution_certainty": "unavailable"}
                events.append(event)
                states[key] = {"active": True, "occurrence_count": occurrence,
                    "failure_event_id": event_id}
            else:
                event = GcaStarterGameplayMixin._failure_event_by_id(
                    self, state.get("failure_event_id"))
                if event is None:
                    continue
                event["event_state"] = "persistent"
                event["last_observation_id"] = str(source_id)
                event["last_source_timestamp_s"] = source_time
                event["persistence_count"] = int(event.get("persistence_count", 1)) + 1
                event["revision"] = int(event.get("revision", 0)) + 1
            if event not in touched:
                touched.append(event)
        return touched

    def _failure_event_by_id(self, event_id):
        return next((row for row in getattr(self, "_failure_message_events", ())
            if row.get("failure_event_id") == event_id), None)

    def _resolve_pending_failure_events(self, now):
        events = getattr(self, "_failure_message_events", ())
        history = getattr(self, "_cpu_failure_execution_history", None)
        if history is None:
            history = getattr(self, "_score_execution_history", ())
        interval = min(FAILURE_ATTRIBUTION_WINDOW_S, max(0.0, float(getattr(
            self, "_strategic_interval_s", STRATEGIC_INTERVAL_S))))
        pending = getattr(self, "_pending_cpu_failure_feedback", None)
        pending_ids = getattr(self, "_pending_failure_event_ids", None)
        if not isinstance(pending_ids, set):
            pending_ids = self._pending_failure_event_ids = set()
        processed = getattr(self, "_processed_failure_event_ids", None)
        if not isinstance(processed, set):
            processed = self._processed_failure_event_ids = set()
        for event in events:
            source_time = event.get("source_timestamp_s")
            if not isinstance(source_time, (int, float)) or float(source_time) > float(now):
                continue
            start = float(source_time) - interval
            rows = [dict(row) for row in history if
                row.get("physical_execution_status") == "completed" and
                row.get("execution_id") and
                isinstance(row.get("started_at_s"), (int, float)) and
                isinstance(row.get("completed_at_s"), (int, float)) and
                start <= float(row["completed_at_s"]) and
                float(row["started_at_s"]) <= float(source_time) and
                (float(row["completed_at_s"]) <= float(source_time) or
                    float(row["completed_at_s"]) <= float(now))]
            grouped = {}
            for row in rows:
                grouped.setdefault(str(row["execution_id"]), []).append(row)
            def has_action_input(row):
                inputs = row.get("requested_inputs")
                return isinstance(inputs, Mapping) and bool(inputs.get("keys") or
                    inputs.get("mouse_buttons") or inputs.get("wheel") or
                    inputs.get("mouse_position") is not None)
            grouped = {execution_id: execution_rows for execution_id, execution_rows
                in grouped.items() if any(has_action_input(row)
                    for row in execution_rows)}
            execution_ids = list(grouped)
            associated = []
            for execution_id, execution_rows in grouped.items():
                for row in execution_rows:
                    requested = row.get("requested_inputs", {})
                    position = requested.get("mouse_position") if isinstance(
                        requested, Mapping) else None
                    arm = row.get("arm")
                    associated.append({"execution_id": execution_id,
                        "step_index": row.get("step_index"),
                        "script_id": (str(arm[1]) if isinstance(arm, (tuple, list))
                            and len(arm) > 1 and arm[1] else None),
                        "target_coordinates": (list(position) if isinstance(
                            position, (tuple, list)) and len(position) == 2 else None),
                        "requested_inputs": dict(requested)
                            if isinstance(requested, Mapping) else {}})
            script_ids = list(dict.fromkeys(str(row.get("script_id"))
                for row in associated if row.get("script_id")))
            status = ("unresolved_no_execution_evidence" if not execution_ids else
                "unique_verified_execution" if len(execution_ids) == 1 and len(script_ids) == 1 else
                "ambiguous_multiple_executions")
            attribution_basis = ("single_input_bearing_execution_overlapping_failure_time"
                if status == "unique_verified_execution" else
                "multiple_input_bearing_executions_in_temporal_window"
                if execution_ids else "no_input_bearing_execution_in_temporal_window")
            targets = list(dict.fromkeys(tuple(row["target_coordinates"])
                for row in associated if row.get("target_coordinates")))
            execution_id = execution_ids[0] if status == "unique_verified_execution" else None
            script_id = script_ids[0] if status == "unique_verified_execution" else None
            target = list(targets[0]) if len(targets) == 1 else None
            changed = any((event.get("association_status") != status,
                event.get("associated_execution_ids") != execution_ids,
                event.get("associated_script_ids") != script_ids,
                event.get("associated_executions") != associated,
                event.get("attribution_basis") != attribution_basis,
                event.get("execution_id") != execution_id,
                event.get("script_id") != script_id,
                event.get("target_coordinates") != target))
            if changed:
                event.update({"association_status": status,
                    "attribution_certainty": ("high" if status ==
                        "unique_verified_execution" else "uncertain" if execution_ids else
                        "unavailable"),
                    "associated_execution_ids": execution_ids,
                    "associated_script_ids": script_ids,
                    "associated_executions": associated,
                    "attribution_basis": attribution_basis,
                    "execution_id": execution_id, "script_id": script_id,
                    "target_coordinates": target,
                    "revision": int(event.get("revision", 0)) + 1})
            event_id = str(event.get("failure_event_id") or "")
            if (status == "unique_verified_execution" and event_id and
                    event_id not in processed and event_id not in pending_ids and
                    pending is not None):
                pending.append(dict(event))
                pending_ids.add(event_id)

    def _register_discovered_control_candidates(self, instruction_text: str) -> None:
        """Convert fresh OCR-discovered controls into normal CPU script arms."""
        explorer = getattr(self, "explorer", None)
        library = getattr(self, "_script_library", None)
        if explorer is None or library is None:
            return
        discovered = explorer.add_observed_controls(instruction_text,
            viewport=tuple(getattr(self, "_viewport", (1280, 720))),
            allowed_keys=set(getattr(self, "_allowed_keys", ())),
            allow_mouse=bool(getattr(self, "_allow_mouse", True)))
        known = getattr(self, "_discovered_cpu_arms", None)
        if not isinstance(known, set):
            known = self._discovered_cpu_arms = set()
        known.update(discovered)
        converted = []
        for arm in explorer.arms:
            if not (isinstance(arm, tuple) and arm and arm[0] in {
                    "idle", "keys", "click", "fire", "firekey"}):
                converted.append(arm)
                continue
            if arm not in known:
                converted.append(arm)
                continue
            try:
                script = library.register_cpu_script(cpu_arm_to_script(arm))
            except (TypeError, ValueError):
                continue
            provenance = getattr(self, "_script_provenance", None)
            if not isinstance(provenance, dict):
                provenance = self._script_provenance = {}
            provenance[script["script_id"]] = "cpu_generated"
            if not self._script_uses_declared_lifecycle_key(script):
                converted.append(("script", script["script_id"]))
        explorer.arms = self._exploration_arms(list(dict.fromkeys(converted)))

    def _apply_cpu_failure_feedback(self) -> None:
        """Penalize only a uniquely attributed OCR failure execution."""
        pending = getattr(self, "_pending_cpu_failure_feedback", None)
        if pending is None:
            return
        while pending:
            feedback = pending.popleft()
            event_id = str(feedback.get("failure_event_id") or "")
            pending_ids = getattr(self, "_pending_failure_event_ids", set())
            if event_id:
                pending_ids.discard(event_id)
                if event_id in getattr(self, "_processed_failure_event_ids", set()):
                    continue
            if feedback.get("association_status") != "unique_verified_execution":
                continue
            execution_ids = {str(value) for value in
                feedback.get("associated_execution_ids", ()) if value}
            if len(execution_ids) != 1:
                continue
            apply = getattr(self.explorer, "penalize_action", None)
            associated = list(feedback.get("associated_executions", ()) or ())
            if not associated and feedback.get("script_id"):
                associated = [{"script_id": feedback.get("script_id"),
                    "target_coordinates": feedback.get("target_coordinates")}]
            all_step_signatures = {signature for row in associated
                if isinstance(row, Mapping) and isinstance(row.get("requested_inputs"), Mapping)
                if (signature := self._cpu_failure_action_signature(
                    str(row.get("script_id") or ""), row.get("requested_inputs"))) is not None}
            unambiguous_step_signature = (next(iter(all_step_signatures))
                if len(all_step_signatures) == 1 else None)
            by_arm = {}
            for row in associated:
                if isinstance(row, Mapping) and row.get("script_id"):
                    arm = ("script", str(row["script_id"]))
                    by_arm.setdefault(arm, []).append(row)
            penalty_share = -1.0 / len(by_arm) if by_arm else 0.0
            allocations = []
            for arm, rows in by_arm.items():
                row = rows[0]
                coordinates = row.get("target_coordinates")
                target = tuple(float(value) for value in coordinates) if isinstance(
                    coordinates, (list, tuple)) and len(coordinates) == 2 else None
                failed_steps = [self._cpu_failure_action_signature(arm[1],
                    item.get("requested_inputs")) for item in rows]
                action_signature = (unambiguous_step_signature
                    if unambiguous_step_signature in failed_steps else None)
                applied = bool(callable(apply) and apply(arm,
                    message=str(feedback.get("message") or ""),
                    target_coordinates=target, penalty=penalty_share,
                    context_id=getattr(self, "_score_context_generation", None),
                    action_signature=action_signature,
                    execution_id=str(row.get("execution_id") or "") or None))
                if applied:
                    allocations.append({"script_id": arm[1],
                        "execution_id": row.get("execution_id"), "penalty": penalty_share,
                        "step_indices": [item.get("step_index") for item in rows],
                        "target_coordinates": target,
                        "action_signature": action_signature,
                        "context_id": getattr(self, "_score_context_generation", None)})
                    if getattr(self, "_active_script", None) is not None and str(
                            self._active_script.get("script_id") or "") == arm[1]:
                        active_execution_id = str(getattr(self,
                            "_active_script_execution_id", None) or "")
                        associated_execution_ids = {str(item.get("execution_id") or "")
                            for item in rows if isinstance(item, Mapping)}
                        if (not any(associated_execution_ids) or
                                active_execution_id in associated_execution_ids):
                            pending_interrupts = getattr(self,
                                "_failed_active_script_execution_ids", None)
                            if not isinstance(pending_interrupts, set):
                                pending_interrupts = self._failed_active_script_execution_ids = set()
                            pending_interrupts.add(active_execution_id)
            payload = {**feedback, "penalty_applied": bool(allocations),
                "penalty": sum(row["penalty"] for row in allocations),
                "penalty_allocations": allocations}
            if getattr(self, "debug_dump_writer", None) is not None:
                self._emit_debug_event("gcastarter.cpu_failure_feedback", payload)
            if allocations and event_id:
                getattr(self, "_processed_failure_event_ids", set()).add(event_id)
                event = GcaStarterGameplayMixin._failure_event_by_id(self, event_id)
                if event is not None:
                    event["cpu_penalty_status"] = "applied"

    def _stop_failed_active_script_at_boundary(self, *, native_execution_pending: bool) -> bool:
        """Stop a failed active invocation only after its current native action ends."""
        if native_execution_pending or getattr(self, "_active_script", None) is None:
            return False
        active_execution_id = str(getattr(self, "_active_script_execution_id", None) or "")
        pending = getattr(self, "_failed_active_script_execution_ids", set())
        if active_execution_id not in pending:
            return False
        script_id = str(self._active_script.get("script_id") or "")
        self._active_script = None
        self._active_script_step = 0
        self._active_script_execution_id = None
        self._active_step_remaining_frames = 0
        self._active_script_request_id = None
        self._previous_script = None
        self._active_script_selection_details = {}
        if hasattr(self, "explorer"):
            self.explorer.arm = None
        pending.discard(active_execution_id)
        if getattr(self, "_trace_writer", None) is not None:
            self._emit_debug_event("gcastarter.active_script_failure_interrupted", {
                "script_id": script_id, "script_execution_id": active_execution_id,
                "reason": "confirmed gameplay failure at native execution boundary"})
        return True


    def _record_score_execution(self, previous, physical: str,
                                   completed_at_s: float) -> None:
        """Retain verified CPU execution intervals for score-delta attribution."""
        if (not isinstance(previous, Mapping) or physical != "completed" or
                previous.get("source") not in {
                    "gcastarter_cpu", "gcastarter_repetition_cpu_fallback",
                    "gcastarter_cpu_script", "gcastarter_strategic_script"}):
            return
        execution_id = str(previous.get("script_execution_id") or "")
        script_id = str(previous.get("script_id") or "")
        start_time = previous.get("t")
        if (not execution_id or not script_id or
                not isinstance(start_time, (int, float))):
            return
        step = previous.get("step") if isinstance(previous.get("step"), Mapping) else {}
        input_bearing = bool(step.get("keys") or step.get("mouse_buttons") or
            step.get("wheel") or step.get("mouse_position") is not None)
        requested_inputs = {"keys": list(step.get("keys", ()) or ()),
            "mouse_buttons": list(step.get("mouse_buttons", ()) or ()),
            "mouse_position": step.get("mouse_position"), "wheel": step.get("wheel", 0)}
        failure_history = getattr(self, "_cpu_failure_execution_history", None)
        if failure_history is None:
            failure_history = self._cpu_failure_execution_history = deque(maxlen=1024)
        step_index = int(previous.get("step_index", 0) or 0)
        failure_interval = {"execution_id": execution_id, "step_index": step_index,
            "arm": ("script", script_id), "started_at_s": float(start_time),
            "completed_at_s": float(completed_at_s),
            "requested_inputs": requested_inputs,
            "physical_execution_status": physical,
            "context_generation": previous.get("score_context_generation",
                getattr(self, "_score_context_generation", 0))}
        for recorded in failure_history:
            if (recorded.get("execution_id") == execution_id and
                    recorded.get("step_index") == step_index):
                recorded["started_at_s"] = min(recorded["started_at_s"],
                    failure_interval["started_at_s"])
                recorded["completed_at_s"] = max(recorded["completed_at_s"],
                    failure_interval["completed_at_s"])
                recorded["requested_inputs"] = requested_inputs
                break
        else:
            failure_history.append(failure_interval)
        interval = {"execution_id": execution_id,
            "arm": ("script", script_id),
            "started_at_s": float(start_time),
            "completed_at_s": float(completed_at_s),
            "context_generation": previous.get("score_context_generation",
                getattr(self, "_score_context_generation", 0)),
            "input_bearing": input_bearing,
            "requested_inputs": requested_inputs,
            "physical_execution_status": physical}
        history = getattr(self, "_score_execution_history", None)
        if history is None:
            history = self._score_execution_history = deque(maxlen=512)
        for recorded in history:
            if recorded.get("execution_id") == execution_id:
                recorded["started_at_s"] = min(recorded["started_at_s"],
                    interval["started_at_s"])
                recorded["completed_at_s"] = max(recorded["completed_at_s"],
                    interval["completed_at_s"])
                recorded["input_bearing"] = bool(recorded.get("input_bearing") or input_bearing)
                recorded["requested_inputs"] = requested_inputs
                return
        history.append(interval)

    def _recovery_execution_source_is_gameplay(self, source_id: Any,
                                               timestamp_s: Any) -> bool:
        handoff_at = getattr(self, "_gameplay_evidence_eligible_since", None)
        if isinstance(handoff_at, (int, float)):
            return isinstance(timestamp_s, (int, float)) and float(timestamp_s) >= float(handoff_at)
        confirmed_at = getattr(self, "_lifecycle_confirmed_at", None)
        if confirmed_at is None:
            return bool(getattr(self, "_gameplay_confirmed", False))
        source_key = str(source_id or "")
        if source_key and source_key in getattr(self, "_lifecycle_active_observation_ids", set()):
            return True
        record = getattr(self, "_ppocr_lifecycle_results", {}).get(source_key, {})
        lifecycle = record.get("lifecycle", {}) if isinstance(record, Mapping) else {}
        if isinstance(lifecycle, Mapping) and str(lifecycle.get("state") or "").casefold() == "active":
            return True
        return isinstance(timestamp_s, (int, float)) and float(timestamp_s) >= float(confirmed_at)

    def _buffer_or_process_execution_evidence(self, previous, physical: str,
            observation_id: Any, timestamp_s: float) -> None:
        if not isinstance(previous, Mapping) or previous.get("source") not in {
                "gcastarter_cpu", "gcastarter_repetition_cpu_fallback",
                "gcastarter_cpu_script", "gcastarter_strategic_script"}:
            return
        evidence = getattr(self, "_recovery_execution_evidence", None)
        if evidence is None:
            evidence = self._recovery_execution_evidence = deque(maxlen=512)
        handoff_at = getattr(self, "_gameplay_evidence_eligible_since", None)
        gameplay_eligible = (getattr(self, "_gameplay_confirmed", False) or
            isinstance(handoff_at, (int, float)))
        if gameplay_eligible:
            while evidence:
                item = evidence.popleft()
                if self._recovery_execution_source_is_gameplay(
                        item.get("source_observation_id"), item.get("timestamp_s")):
                    self._record_score_execution(item["previous"], item["physical"],
                        item["timestamp_s"])
                    self._mark_explorer_invocation_terminal(item["previous"],
                        item["physical"], item["timestamp_s"])
            if self._recovery_execution_source_is_gameplay(observation_id, timestamp_s):
                self._record_score_execution(previous, physical, timestamp_s)
                self._mark_explorer_invocation_terminal(previous, physical, timestamp_s)
            return
        if physical != "pending":
            evidence.append({"previous": dict(previous), "physical": str(physical),
                "source_observation_id": observation_id, "timestamp_s": float(timestamp_s)})

    def _mark_explorer_invocation_terminal(self, previous, physical: str,
                                           completed_at_s: float) -> None:
        if (physical != "completed" or not isinstance(previous, Mapping) or
                not previous.get("script_final_chunk")):
            return
        execution_id = str(previous.get("script_execution_id") or "")
        script_id = str(previous.get("script_id") or "")
        arm = ("script", script_id)
        mark_terminal = getattr(getattr(self, "explorer", None),
            "mark_execution_terminal", None)
        if execution_id and script_id and callable(mark_terminal):
            mark_terminal(execution_id, arm, completed_at_s=float(completed_at_s))

    def _invalidate_score_context(self, *, reason: str = "context_invalidated",
            source_observation_id: str | None = None,
            source_timestamp_s: float | None = None,
            previous_score: float | None = None) -> None:
        self._score_context_generation += 1
        for buffer in getattr(self, "_recovery_measurement_buffers", {}).values():
            buffer.clear()
        getattr(self, "_recovery_execution_evidence", deque()).clear()
        self._lifecycle_confirmed_at = None
        getattr(self, "_lifecycle_active_observation_ids", set()).clear()
        reset_state = getattr(self, "_reset_a05_current_state", None)
        if callable(reset_state):
            reset_state(reason=str(reason))
        with self._score_source_lock:
            self._score_source_generations.clear()
            getattr(self, "_score_source_execution_snapshots", {}).clear()
            self._indicator_source_generations.clear()
            getattr(self, "_indicator_source_execution_snapshots", {}).clear()
        while True:
            try:
                self._pending_score_results.get_nowait()
            except queue.Empty:
                break
        self.explorer.reset_score_baseline(reason=reason,
            source_observation_id=source_observation_id,
            source_timestamp_s=source_timestamp_s, previous_score=previous_score)
        self._emit_score_debug_events(source_timestamp_s)
        while True:
            try:
                self._pending_indicator_results.get_nowait()
            except queue.Empty:
                break
        self._indicator_baselines.clear()
        self._latest_valid_score_reading = None
        self._score_suspect_value = None
        self._score_suspect_count = 0
        getattr(self, "_debug_score_changes", deque()).clear()
        getattr(self, "_debug_indicator_changes", deque()).clear()
        with self._score_source_lock:
            getattr(self, "_gameplay_text_source_generations", {}).clear()
            getattr(self, "_score_source_execution_snapshots", {}).clear()
            getattr(self, "_indicator_source_execution_snapshots", {}).clear()
        while True:
            try:
                pending_text = getattr(self, "_pending_gameplay_text_results", None)
                if pending_text is None:
                    break
                pending_text.get_nowait()
            except queue.Empty:
                break
        text_observations = getattr(self, "_gameplay_text_observations", None)
        if text_observations is not None:
            text_observations.clear()
        getattr(self, "_failure_message_events", deque()).clear()
        getattr(self, "_failure_message_states", {}).clear()
        self._failure_event_sequence = 0
        getattr(self, "_processed_failure_event_ids", set()).clear()
        getattr(self, "_pending_failure_event_ids", set()).clear()
        getattr(self, "_failure_feedback_delivered_revisions", {}).clear()
        assessment_keys = getattr(self, "_failure_assessment_keys", None)
        if assessment_keys is not None:
            assessment_keys.clear()
        pending_failures = getattr(self, "_pending_cpu_failure_feedback", None)
        if pending_failures is not None:
            pending_failures.clear()
        self._emit_debug_event("gcastarter.objective_indicator_baselines_reset", {
            "reason": str(reason), "source_observation_id": source_observation_id,
            "source_timestamp_s": source_timestamp_s})
        history = getattr(self, "_score_execution_history", None)
        if history is not None:
            history.clear()
        failure_history = getattr(self, "_cpu_failure_execution_history", None)
        if failure_history is not None:
            failure_history.clear()
        getattr(self, "_debug_failure_assessments", deque()).clear()

    def _emit_score_debug_events(self, default_elapsed_s: float | None = None) -> None:
        take_events = getattr(self.explorer, "take_score_debug_events", None)
        if not callable(take_events):
            return
        trace_writer = getattr(self, "_trace_writer", None)
        debug_writer = getattr(self, "debug_dump_writer", None)
        for event in take_events():
            event_type = str(event.get("event_type") or "gcastarter.score_reward_calculated")
            payload = {key: value for key, value in event.items() if key != "event_type"}
            source_id = payload.get("source_observation_id")
            timestamp = payload.get("source_timestamp_s")
            elapsed_s = (float(timestamp) if isinstance(timestamp, (int, float)) else
                default_elapsed_s)
            if trace_writer is not None:
                trace_writer.emit(event_type, payload, elapsed_s=elapsed_s,
                    correlations={"observation_id": source_id} if source_id else None,
                    critical=False)
            if event_type == "gcastarter.score_reward_calculated":
                accepted_status = payload.get("attribution_status") in {
                    "baseline_initialized", "no_score_change", "credited",
                    "ambiguous_unattributed", "no_verified_execution",
                    "not_reward_eligible", "unknown_arm", "score_baseline_corrected"}
                current_score = payload.get("current_score")
                if accepted_status and isinstance(current_score, (int, float)) and \
                        math.isfinite(float(current_score)):
                    previous_latest = getattr(self, "_latest_valid_score_reading", None)
                    previous_time = (previous_latest.get("source_timestamp_s")
                        if isinstance(previous_latest, Mapping) else None)
                    if (not isinstance(previous_time, (int, float)) or
                            not isinstance(timestamp, (int, float)) or
                            float(timestamp) >= float(previous_time)):
                        self._latest_valid_score_reading = {"value": current_score,
                            "source_observation_id": source_id,
                            "source_timestamp_s": timestamp}
                score_delta = (float(payload["current_score"]) - float(payload["previous_score"])
                    if isinstance(payload.get("current_score"), (int, float)) and
                    isinstance(payload.get("previous_score"), (int, float)) else None)
                changes = getattr(self, "_strategic_objective_changes", None)
                valid_transition = payload.get("attribution_status") in {
                    "no_score_change", "credited", "ambiguous_unattributed",
                    "no_verified_execution", "not_reward_eligible", "unknown_arm"}
                if changes is not None and score_delta is not None and valid_transition:
                    changes.append({"indicator_name": "Score", "delta": score_delta,
                        "source_observation_id": source_id,
                        "source_timestamp_s": timestamp,
                        "attribution_status": payload.get("attribution_status"),
                        "execution_ids": payload.get("candidate_execution_ids") or []})
            if debug_writer is not None:
                debug_writer.submit_event(event_type, payload, elapsed_s=elapsed_s,
                    observation_id=source_id)
                if event_type == "gcastarter.score_reward_calculated":
                    score_changes = getattr(self, "_debug_score_changes", None)
                    if score_changes is None:
                        score_changes = self._debug_score_changes = deque(
                            maxlen=MAX_EPISODE_EVIDENCE_RECORDS)
                    score_changes.append({
                        "previous_score": payload.get("previous_score"),
                        "current_score": payload.get("current_score"),
                        "score_delta": (float(payload["current_score"]) -
                            float(payload["previous_score"]) if isinstance(
                                payload.get("current_score"), (int, float)) and isinstance(
                                payload.get("previous_score"), (int, float)) else None),
                        "applied_reward": payload.get("applied_reward"),
                        "source_observation_id": payload.get("source_observation_id"),
                        "candidate_execution_ids": payload.get("candidate_execution_ids"),
                        "attribution_status": payload.get("attribution_status")})

    def _collect_score_readings(self, now: float) -> tuple[float | int | None, ...]:
        """Collect source-valid scalar readings for the reward function to process."""
        readings = []
        pending = getattr(self, "_pending_score_results", None)
        if pending is None:
            return ()
        buffered = self._take_lifecycle_buffered_evidence("score", pending, now)
        if buffered is None:
            return ()
        buffered = sorted(buffered, key=lambda row: (
            len(row) < 3 or row[2] is None,
            row[2] if len(row) >= 3 and isinstance(row[2], (int, float)) else 0.0))
        for result in buffered:
            metadata = ()
            execution_snapshot = ()
            if len(result) == 4:
                generation, score, source_time, source_id = result
            else:
                generation, score, source_time, source_id, *metadata = result
                if len(metadata) > 4 and isinstance(metadata[4], (tuple, list)):
                    execution_snapshot = metadata[4]
            if generation != int(getattr(self, "_score_context_generation", 0)):
                continue
            if source_time is not None and float(source_time) > float(now):
                continue
            if metadata:
                recognition, regions, submitted_definitions, image_size = (
                    list(metadata) + [None] * 4)[:4]
                if isinstance(recognition, Mapping):
                    score, valid_fullscreen = self._validated_score_measurement(
                        recognition, regions, submitted_definitions, image_size)
                    if score is None and not valid_fullscreen:
                        continue
            readings.append({"value": score, "source_observation_id": source_id,
                "source_timestamp_s": source_time,
                "verified_executions": tuple(
                    dict(item) for item in (execution_snapshot or
                        getattr(self, "_score_execution_history", ())))})
        return tuple(readings)

    def _validated_score_measurement(self, recognition, regions,
            submitted_definitions, image_size):
        """Validate every OCR score candidate before applying normal ranking rules."""
        candidates = list(recognition.get("candidates", ()) or ())
        if not candidates and recognition.get("status") == "found":
            candidates = [recognition]
        definitions = [item for item in submitted_definitions
            if isinstance(item, Mapping) and item.get("kind") == "score"]
        current = [item for item in getattr(self, "_objective_indicators", ())
            if isinstance(item, Mapping) and item.get("kind") == "score"]
        def targeted(candidate):
            indices = candidate.get("source_region_indices", ())
            return any(isinstance(index, int) and 0 <= index < len(regions) and
                isinstance(regions[index], Mapping) and regions[index].get("targeted")
                for index in indices)
        def matches_current(candidate):
            indices = candidate.get("source_region_indices", ())
            matched = [regions[index] for index in indices if isinstance(index, int) and
                0 <= index < len(regions) and isinstance(regions[index], Mapping) and
                regions[index].get("targeted")]
            if not matched:
                return True
            for region in matched:
                contributors = region.get("contributing_indicators")
                if not isinstance(contributors, (list, tuple)) or not contributors:
                    contributors = [{"name": region.get("indicator_name"),
                        "kind": region.get("indicator_kind")}]
                for contributor in contributors:
                    if not isinstance(contributor, Mapping):
                        return False
                    name = str(contributor.get("name") or "").casefold()
                    submitted = next((item for item in definitions if
                        str(item.get("name", "")).casefold() == name and
                        item.get("kind") == contributor.get("kind")), None)
                    active = next((item for item in current if submitted is not None and
                        str(item.get("name", "")).casefold() == name), None)
                    if submitted is None or active != submitted:
                        return False
            return True
        valid = []
        for candidate in candidates:
            if not isinstance(candidate, Mapping) or candidate.get("status") != "found":
                continue
            if targeted(candidate) and not matches_current(candidate):
                continue
            value = self._indicator_numeric_value(candidate.get("value"))
            try:
                confidence = float(candidate.get("confidence", 1.0))
            except (TypeError, ValueError):
                continue
            if value is None or not math.isfinite(confidence) or confidence < .70 or confidence > 1:
                continue
            rank = candidate.get("label_rank", 0)
            rank = rank if isinstance(rank, int) and not isinstance(rank, bool) else 0
            valid.append((rank, confidence, value, candidate))
        if not valid:
            return None, False
        distinct = {}
        for item in valid:
            if item[2] not in distinct or (item[0], item[1]) > (
                    distinct[item[2]][0], distinct[item[2]][1]):
                distinct[item[2]] = item
        valid = list(distinct.values())
        valid.sort(key=lambda item: (item[0], item[1]), reverse=True)
        if (len(valid) > 1 and valid[0][0] == valid[1][0] and
                abs(valid[0][1] - valid[1][1]) < .15 and
                valid[0][2] != valid[1][2]):
            return None, False
        value = valid[0][2]
        return (int(value) if value.is_integer() else value), True


    def _verification_accumulator(self, previous: Mapping[str, Any]):
        from agents._gcav4.execution_verification import ScriptStepEvidenceAccumulator
        invocation = str(previous.get("script_execution_id") or "")
        step_index = int(previous.get("step_index", 0))
        key = (invocation, step_index)
        accumulators = getattr(self, "_script_verification_accumulators", None)
        if accumulators is None:
            accumulators = self._script_verification_accumulators = {}
        accumulator = accumulators.get(key)
        if accumulator is None:
            step = previous.get("step") if isinstance(previous.get("step"), Mapping) else {}
            accumulator = ScriptStepEvidenceAccumulator(script_id=previous.get("script_id"),
                script_execution_id=invocation, step_index=step_index,
                requested_inputs={"keys": step.get("keys", ()),
                    "mouse_buttons": step.get("mouse_buttons", ()),
                    "mouse_position": step.get("mouse_position"), "wheel": step.get("wheel", 0)},
                requested_duration_ms=float(step.get("duration_ms",
                    previous.get("step_duration_ms", previous.get("dispatched_ms", 0)))),
                frame_duration_ms=float(previous.get("frame_duration_ms", 50.0)),
                viewport=tuple(previous.get("viewport", (1280.0, 720.0))))
            accumulators[key] = accumulator
        return accumulator

    def _release_terminal_verification_accumulator(self, previous: Mapping[str, Any],
            physical_status: str, *, native_execution_pending: bool,
            feedback_attributed: bool) -> bool:
        """Release a step accumulator only after terminal execution and feedback handling."""
        if (not isinstance(previous, Mapping) or native_execution_pending or
                not feedback_attributed or physical_status == "pending"):
            return False
        invocation = str(previous.get("script_execution_id") or "")
        step = previous.get("step_index")
        if not invocation or not isinstance(step, int) or isinstance(step, bool):
            return False
        accumulators = getattr(self, "_script_verification_accumulators", None)
        if not isinstance(accumulators, dict):
            return False
        return accumulators.pop((invocation, step), None) is not None


    def _verified_record_for_previous(self, observation, previous: Mapping[str, Any]) -> dict[str, Any]:
        record = _verified_script_step_record(observation, previous,
            self._verification_accumulator(previous))
        record["viewport"] = tuple(previous.get("viewport", (1280.0, 720.0)))
        return record

    def _reset_explorer(self, info: Mapping[str, Any], elapsed_s: float) -> None:
        self.explorer.reset_game(info,
            allowed_keys=set(getattr(self, "_allowed_keys",
                getattr(self._script_library, "allowed_keys", ()))),
            allow_mouse=bool(getattr(self, "_allow_mouse",
                getattr(self._script_library, "allow_mouse", True))))
        arms = []
        for cpu_arm in list(self.explorer.arms):
            try:
                candidate = cpu_arm_to_script(cpu_arm)
                if self._script_uses_declared_lifecycle_key(candidate):
                    continue
                script = self._script_library.register_cpu_script(candidate)
            except ValueError:
                continue
            provenance = getattr(self, "_script_provenance", None)
            if not isinstance(provenance, dict):
                provenance = self._script_provenance = {}
            provenance[script["script_id"]] = "cpu_generated"
            arms.append(("script", script["script_id"]))
        queue_ids = set(str(script_id) for script_id in
            getattr(self, "_script_queue", ()) or ())
        script_provenance = getattr(self, "_script_provenance", {}) or {}
        standard_gameplay = [("script", script_id)
            for script_id in (self._script_library.scripts if self._script_library else ())
            if script_id not in getattr(self, "_lifecycle_script_ids", set()) and
            (script_provenance.get(script_id) != "strategic_llm" or
                script_id in queue_ids)]
        self.explorer.arms = self._exploration_arms(list(dict.fromkeys(
            [*arms, *standard_gameplay])))
        # NotebookExplorer normally resets once on its first screenshot.
        # The active policy has already rebuilt script arms from this screenshot's controls.
        self.explorer.last_elapsed = float(elapsed_s) - 0.001

    def _exploration_arms(self, arms: list[tuple[Any, ...]]) -> list[tuple[Any, ...]]:
        """Keep CPU scripts and only currently queued strategic registrations."""
        lifecycle_ids = set(getattr(self, "_lifecycle_script_ids", set()))
        library = getattr(self, "_script_library", None)
        scripts = getattr(library, "scripts", {}) if library is not None else {}
        lifecycle_keys = {normalize_key(str(key)) for key in
                          (getattr(self, "_lifecycle_keys", set()) or set())}
        queued = {str(script_id) for script_id in getattr(self, "_script_queue", ()) or ()}
        provenance = getattr(self, "_script_provenance", {}) or {}
        eligible = []
        for arm in arms:
            if not (isinstance(arm, tuple) and len(arm) > 1 and arm[0] == "script"):
                eligible.append(arm)
                continue
            script_id = str(arm[1])
            script = scripts.get(script_id)
            if provenance.get(script_id) == "strategic_llm" and script_id not in queued:
                continue
            uses_lifecycle_key = bool(lifecycle_keys and isinstance(script, Mapping) and any(
                normalize_key(str(key)) in lifecycle_keys
                for step in script.get("steps", ()) if isinstance(step, Mapping)
                for key in (step.get("keys", ()) or ())))
            if script_id not in lifecycle_ids and not uses_lifecycle_key:
                eligible.append(arm)
        return eligible

    def _script_uses_declared_lifecycle_key(self, script: Mapping[str, Any]) -> bool:
        lifecycle_keys = {normalize_key(str(key)) for key in
                          (getattr(self, "_lifecycle_keys", set()) or set())}
        return bool(lifecycle_keys and any(
            normalize_key(str(key)) in lifecycle_keys
            for step in script.get("steps", ()) if isinstance(step, Mapping)
            for key in (step.get("keys", ()) or ())))


    def _invalidate_stale_gameplay_recommendations(self, *,
            score_context_already_invalidated: bool = False,
            lifecycle_transition: bool = False) -> None:
        self._strategic_context_generation = int(
            getattr(self, "_strategic_context_generation", 0)) + 1
        script_queue = getattr(self, "_script_queue", None)
        if script_queue is not None:
            script_queue.replace([])
        self._strategic_batch_yield_request_id = None
        self._previous_recommended_script_ids = []
        self._newly_registered_script_ids = []
        getattr(self, "_pending_initial_script_ids", set()).clear()
        # Keep the shared screenshot history until the first strategic call has
        # actually been submitted. Start/restart screens and their transition
        # frames are useful context for that first request.
        first_request_pending = (
            hasattr(self, "_strategic_request_started_at") and
            self._strategic_request_started_at is None)
        if not score_context_already_invalidated or not first_request_pending:
            self._strategic_screenshots.clear()
        self._episode_memory = expire_spatial_memory(
            getattr(self, "_episode_memory", []))
        getattr(self, "_spatial_target_evidence", {}).clear()
        # A scene transition invalidates observations and feedback derived from
        # the old pixels. Durable learned scripts and strategic findings stay.
        if not score_context_already_invalidated:
            self._score_context_generation = int(getattr(
                self, "_score_context_generation", 0)) + 1
            reset_score = getattr(getattr(self, "explorer", None),
                "reset_score_baseline", None)
            if callable(reset_score):
                reset_score(reason="scene_invalidated",
                    source_observation_id=None,
                    source_timestamp_s=getattr(self, "_lifecycle_last_elapsed_s", None),
                    previous_score=getattr(getattr(self, "explorer", None),
                        "last_cumulative_score", None))
            for history_name in ("_score_execution_history", "_cpu_failure_execution_history",
                    "_debug_score_changes", "_debug_indicator_changes",
                    "_debug_failure_assessments"):
                history = getattr(self, history_name, None)
                if history is not None:
                    history.clear()
        getattr(self, "_strategic_objective_changes", deque()).clear()
        getattr(self, "_indicator_baselines", {}).clear()
        self._latest_valid_score_reading = None
        with getattr(self, "_score_source_lock", threading.Lock()):
            getattr(self, "_score_source_generations", {}).clear()
            getattr(self, "_indicator_source_generations", {}).clear()
            getattr(self, "_indicator_source_definitions", {}).clear()
            getattr(self, "_gameplay_text_source_generations", {}).clear()
        for pending_name in ("_pending_score_results", "_pending_indicator_results",
                "_pending_gameplay_text_results"):
            pending_results = getattr(self, pending_name, None)
            if pending_results is None:
                continue
            while True:
                try:
                    pending_results.get_nowait()
                except queue.Empty:
                    break
        text_observations = getattr(self, "_gameplay_text_observations", None)
        if text_observations is not None:
            text_observations.clear()
        getattr(self, "_failure_message_events", deque()).clear()
        getattr(self, "_failure_message_states", {}).clear()
        getattr(self, "_processed_failure_event_ids", set()).clear()
        getattr(self, "_pending_failure_event_ids", set()).clear()
        getattr(self, "_failure_feedback_delivered_revisions", {}).clear()
        getattr(self, "_failure_assessment_keys", set()).clear()
        getattr(self, "_pending_cpu_failure_feedback", deque()).clear()
        getattr(self, "_failure_feedback_execution_ids", set()).clear()
        self._failure_event_sequence = 0
        self._last_ocr_failure_messages = set()
        self._objective_indicators = []
        if lifecycle_transition or str(getattr(
                self, "strategic_prompt_variant", "v1")) != "v7":
            self._gameplay_plan = ""
            self._required_capabilities = ()
            self._preferred_target_types = ()
        # A lifecycle screen can arrive after the episode's initial strategic
        # wait has started. Preserve that deadline until the first request is
        # submitted; resetting here would turn --wait-llm-call into
        # lifecycle-start-time + --llm-freq.
        if getattr(self, "_strategic_request_started_at", None) is not None:
            interval = max(0.0, float(getattr(self, "_strategic_interval_s",
                STRATEGIC_INTERVAL_S)))
            self._next_strategic_at = float(getattr(
                self, "_lifecycle_last_elapsed_s", 0.0)) + interval
            self._next_strategic_deadline_monotonic = time.monotonic() + interval
        self._next_recovery_strategic_deadline_monotonic = None

    def _script_is_applicable(self, script_id: str, now: float,
                              request_id: str | None = None,
                              now_monotonic: float | None = None,
                              script_override: Mapping[str, Any] | None = None,
                              source_override: Mapping[str, Any] | None = None,
                              ignore_recommendation_evidence: bool = False) -> bool:
        """Check target applicability for this script, independent of selector."""
        library = getattr(self, "_script_library", None)
        scripts = getattr(library, "scripts", {}) or {}
        origins = getattr(self, "_script_origin_request_ids", {}) or {}
        recommendation_origins = getattr(
            self, "_script_recommendation_request_ids", {}) or {}
        applicability_origins = getattr(
            self, "_script_applicability_request_ids", {}) or {}
        sources = getattr(self, "_strategic_request_sources", {}) or {}
        cpu_sources = getattr(self, "_cpu_spatial_sources", {}) or {}
        expired_cpu_recommendations = getattr(
            self, "_expired_cpu_recommendation_applicability", set())
        interval = max(0.0, float(getattr(self, "_strategic_interval_s",
            STRATEGIC_INTERVAL_S)))
        script = script_override if isinstance(script_override, Mapping) else scripts.get(
            str(script_id))
        if not isinstance(script, Mapping):
            return False
        # Only button actions with a coordinate are spatially dependent. CPU
        # exploration arms may intentionally click arbitrary screen locations;
        # recognized targets are marked by evidence in their source metadata.
        provenance = (getattr(self, "_script_provenance", {}) or {}).get(
            str(script_id))
        queued = str(script_id) in set(getattr(self, "_script_queue", ()))
        if (request_id is None and not ignore_recommendation_evidence and not
                (provenance == "cpu_generated" and
                    str(script_id) in expired_cpu_recommendations)):
            if queued and recommendation_origins.get(str(script_id)):
                request_id = recommendation_origins.get(str(script_id))
            elif (getattr(self, "_script_applicability_request_ids", {}) or {}).get(
                    str(script_id)):
                request_id = (getattr(self, "_script_applicability_request_ids", {}) or {}).get(
                    str(script_id))
            elif provenance == "strategic_llm" or (provenance is None and
                    str(script_id) in origins):
                request_id = origins.get(str(script_id))
        if isinstance(source_override, Mapping):
            source = source_override
        elif request_id:
            source = sources.get(str(request_id), {})
        elif ignore_recommendation_evidence:
            source = cpu_sources.get(str(script_id), {})
        else:
            source = cpu_sources.get(str(script_id), {})
        source_time = source.get("source_timestamp_s") if isinstance(source, Mapping) else None
        source_monotonic = (source.get("source_timestamp_monotonic_s")
            if isinstance(source, Mapping) else None)
        target_steps = []
        inherited_position = None
        for step in script.get("steps", ()) or ():
            if not isinstance(step, Mapping):
                continue
            buttons = step.get("mouse_buttons", ()) or ()
            if step.get("mouse_position") is not None:
                inherited_position = step.get("mouse_position")
            position = inherited_position
            target_action = bool(buttons or step.get("wheel", 0))
            if (target_action and isinstance(position, (tuple, list)) and len(position) == 2 and
                    all(isinstance(value, (int, float)) for value in position)):
                target_steps.append((float(position[0]), float(position[1])))
            elif target_action and position is None:
                target_steps.append(None)
        if not target_steps:
            return True
        if provenance == "cpu_generated" and not request_id:
            return True
        if any(position is None for position in target_steps):
            return False
        if not isinstance(source, Mapping) or not source.get("spatial_findings_present"):
            return provenance == "cpu_generated"
        structured = source.get("spatial_target_evidence")
        if isinstance(structured, (tuple, list)):
            return self._structured_spatial_targets_apply(
                target_steps, structured, source, now, now_monotonic, script=script)
        spatial_text = str(source.get("spatial_findings_text") or "").casefold()
        evidence_positions = [(float(match.group(1)), float(match.group(2)))
            for match in re.finditer(
                r"(?<![\d.])(0(?:\.\d+)?|1(?:\.0+)?)\s*,\s*"
                r"(0(?:\.\d+)?|1(?:\.0+)?)(?![\d])", spatial_text)]
        recognized_targets = source.get("recognized_target_coordinates", ()) or ()
        recognized = {(round(float(item[0]), 4), round(float(item[1]), 4))
            for item in recognized_targets if isinstance(item, (tuple, list)) and len(item) == 2}
        dependent_positions = [position for position in target_steps if
            any(abs(position[0] - ex) <= .005 and abs(position[1] - ey) <= .005
                for ex, ey in evidence_positions) or
            (round(position[0], 4), round(position[1], 4)) in recognized]
        # A strategic action with a coordinate is target-dependent when spatial
        # findings exist; every such action must match its own evidence.
        if request_id and len(dependent_positions) != len(target_steps):
            return False
        if provenance == "cpu_generated" and not dependent_positions:
            return True
        if not dependent_positions:
            return False
        source_generation = source.get("context_generation")
        current_generation = getattr(self, "_strategic_context_generation", None)
        if (not isinstance(source_generation, int) or isinstance(source_generation, bool) or
                source_generation != current_generation):
            return False
        source_screenshots = source.get("screenshot_observation_ids")
        if not isinstance(source_screenshots, (tuple, list)) or not source_screenshots:
            return False
        persistent_evidence = any(word in spatial_text for word in
            ("persistent", "stable", "fixed", "static"))
        if evidence_positions and not all(any(
                abs(x - ex) <= .005 and abs(y - ey) <= .005
                for ex, ey in evidence_positions) for x, y in dependent_positions):
            if not recognized or not all((round(x, 4), round(y, 4)) in recognized
                    for x, y in dependent_positions):
                return False
        # Coordinate actions stay tied to their own target. A persistent
        # interface finding may extend freshness only when it names the same
        # normalized target; unrelated SPATIAL memory cannot keep it alive.
        if persistent_evidence:
            memory_source = (source.get("spatial_memory", ()) if
                isinstance(source_override, Mapping) else getattr(self, "_episode_memory", ()))
            memory = [item for item in memory_source
                if isinstance(item, Mapping) and item.get("category") == "SPATIAL"]
            if not memory:
                return False
            memory_text = " ".join(str(item.get("content") or "").casefold()
                for item in memory)
            memory_positions = [(float(match.group(1)), float(match.group(2)))
                for match in re.finditer(
                    r"(?<![\d.])(0(?:\.\d+)?|1(?:\.0+)?)\s*,\s*"
                    r"(0(?:\.\d+)?|1(?:\.0+)?)(?![\d])", memory_text)]
            if all(any(abs(x - ex) <= .005 and abs(y - ey) <= .005
                    for ex, ey in memory_positions) for x, y in dependent_positions):
                return True
            # Persistence must name this exact target. A general regional
            # description cannot keep an obsolete coordinate applicable.
            return False
        has_monotonic_age = (isinstance(source_monotonic, (int, float)) and
            math.isfinite(float(source_monotonic)) and
            isinstance(now_monotonic, (int, float)) and
            math.isfinite(float(now_monotonic)) and float(now_monotonic) >=
                float(source_monotonic))
        age = (float(now_monotonic) - float(source_monotonic)
            if has_monotonic_age else
            float(now) - float(source_time) if isinstance(source_time, (int, float)) and
                math.isfinite(float(source_time)) and float(now) >= float(source_time) else None)
        return bool(age is not None and age <= interval)

    def _structured_spatial_targets_apply(self, target_steps, evidence_rows,
            source: Mapping[str, Any], now: float,
            now_monotonic: float | None, script: Mapping[str, Any] | None = None) -> bool:
        """Check each script target against its own timestamped visual evidence."""
        generation = getattr(self, "_strategic_context_generation", None)
        interval = max(0.0, float(getattr(self, "_strategic_interval_s",
            STRATEGIC_INTERVAL_S)))
        latest_by_target = getattr(self, "_spatial_target_evidence", {}) or {}
        if not isinstance(latest_by_target, Mapping):
            latest_by_target = {}
        for x, y in target_steps:
            candidate_rows = list(evidence_rows)
            candidate_rows.extend(row for row in latest_by_target.values()
                if isinstance(row, Mapping))
            matches = [row for row in candidate_rows if isinstance(row, Mapping) and
                isinstance(row.get("coordinates"), (tuple, list)) and
                len(row["coordinates"]) == 2 and
                abs(float(row["coordinates"][0]) - x) <= .005 and
                abs(float(row["coordinates"][1]) - y) <= .005]
            applicable = False
            for historical_row in matches:
                target_id = str(historical_row.get("target_id") or "")
                current_row = (latest_by_target.get(target_id)
                    if target_id and isinstance(latest_by_target, Mapping) else None)
                row = current_row
                if isinstance(current_row, Mapping):
                    for key in ("source_timestamp_monotonic_s", "source_timestamp_s"):
                        historical_time, current_time = (historical_row.get(key),
                            current_row.get(key))
                        if (isinstance(historical_time, (int, float)) and
                                math.isfinite(float(historical_time)) and
                                isinstance(current_time, (int, float)) and
                                math.isfinite(float(current_time))):
                            if float(historical_time) > float(current_time):
                                row = historical_row
                            break
                # Keep historical request evidence for correlation, but current
                # applicability follows the latest validated observation for
                # that target identity.
                if not isinstance(row, Mapping):
                    row = historical_row
                coordinates = row.get("coordinates")
                resolved_current_frame = False
                current_frame = getattr(self, "_latest_spatial_frame", None)
                if isinstance(current_frame, Image.Image):
                    screenshot_rows = source.get("source_screenshots", ()) or ()
                    source_ids = set(str(value) for value in
                        row.get("source_observation_ids", ()) or ())
                    source_image = None
                    resolved_frame_path = row.get("resolved_frame_path")
                    if resolved_frame_path:
                        try:
                            source_image = Image.open(str(resolved_frame_path)).convert("RGB")
                        except (OSError, ValueError, TypeError):
                            source_image = None
                    if source_image is None:
                        source_row = next((item for item in reversed(screenshot_rows)
                            if isinstance(item, Mapping) and str(item.get("observation_id"))
                                in source_ids), None)
                        if source_row is not None:
                            try:
                                source_image = Image.open(str(source_row.get("path"))).convert("RGB")
                            except (OSError, ValueError, TypeError):
                                source_image = None
                    if (source_image is not None and isinstance(coordinates, (tuple, list))
                            and len(coordinates) == 2):
                        resolved = _resolve_spatial_template(source_image, current_frame,
                            tuple(map(float, coordinates)))
                        if resolved is not None:
                            resolved_current_frame = True
                            if math.dist(tuple(map(float, coordinates)), resolved) > .015:
                                row["persistence"] = "moving"
                            coordinates = resolved
                            row["coordinates"] = resolved
                            current_observation_id = str(getattr(
                                self, "_latest_spatial_observation_id", "") or "")
                            if current_observation_id:
                                row["source_observation_ids"] = [current_observation_id]
                            row["source_timestamp_s"] = float(now)
                            row["source_timestamp_monotonic_s"] = (
                                float(now_monotonic) if isinstance(now_monotonic, (int, float))
                                else time.monotonic())
                            temporary = getattr(self, "_strategic_temp", None)
                            if temporary is not None and current_observation_id:
                                safe_observation_id = re.sub(r"[^A-Za-z0-9_.-]", "_",
                                    current_observation_id)[:120]
                                frame_path = Path(temporary.name) / (
                                    f"spatial-current-{safe_observation_id}.png")
                                try:
                                    current_frame.save(frame_path)
                                    row["resolved_frame_path"] = str(frame_path)
                                except OSError:
                                    pass
                            if isinstance(script, Mapping):
                                for step in script.get("steps", ()) or ():
                                    if (isinstance(step, dict) and
                                            isinstance(step.get("mouse_position"), (tuple, list)) and
                                            len(step["mouse_position"]) == 2 and
                                            math.dist(tuple(map(float, step["mouse_position"])),
                                                (x, y)) <= .005):
                                        step["mouse_position"] = resolved
                            target_id = str(row.get("target_id") or "")
                            identity = hashlib.sha256(target_id.encode("utf-8")).hexdigest()[:20]
                            for entry in getattr(self, "_episode_memory", ()):
                                if (isinstance(entry, dict) and
                                        entry.get("id") == f"v6-spatial-{identity}"):
                                    entry["content"] = (f"SPATIAL: target={row.get('target', target_id)}; "
                                        f"coordinates=({resolved[0]:g},{resolved[1]:g}); "
                                        f"persistence={row.get('persistence', 'moving')}; "
                                        f"evidence={row.get('visual_evidence', 'current-frame visual match')}")
                                    break
                if (not resolved_current_frame and
                        (not isinstance(coordinates, (tuple, list)) or len(coordinates) != 2 or
                         abs(float(coordinates[0]) - x) > .005 or
                         abs(float(coordinates[1]) - y) > .005)):
                    continue
                if row.get("context_generation") != generation:
                    continue
                supporting = {str(value) for value in
                    row.get("source_observation_ids", ()) or () if value}
                if not supporting:
                    continue
                if row.get("persistence") == "persistent":
                    applicable = True
                    break
                mono = row.get("source_timestamp_monotonic_s")
                age = (float(now_monotonic) - float(mono)
                    if isinstance(mono, (int, float)) and
                    isinstance(now_monotonic, (int, float)) and
                    math.isfinite(float(mono)) and math.isfinite(float(now_monotonic)) and
                    float(now_monotonic) >= float(mono) else None)
                if age is None:
                    timestamp = row.get("source_timestamp_s")
                    age = (float(now) - float(timestamp)
                        if isinstance(timestamp, (int, float)) and
                        math.isfinite(float(timestamp)) and float(now) >= float(timestamp)
                        else None)
                if age is not None and age <= interval:
                    applicable = True
                    break
            if not applicable:
                return False
        return True


    def _stale_spatial_recommendation_arms(self, now: float,
                                           now_monotonic: float | None = None) -> set[tuple[str, str]]:
        """Exclude scripts with target dependencies that lack applicable evidence."""
        stale: set[tuple[str, str]] = set()
        scripts = getattr(getattr(self, "_script_library", None), "scripts", {}) or {}
        origins = getattr(self, "_script_origin_request_ids", {}) or {}
        recommendation_origins = getattr(
            self, "_script_recommendation_request_ids", {}) or {}
        applicability_origins = getattr(
            self, "_script_applicability_request_ids", {}) or {}
        for script_id in scripts:
            sid = str(script_id)
            queued = sid in set(getattr(self, "_script_queue", ()))
            provenance = (getattr(self, "_script_provenance", {}) or {}).get(sid)
            request_id = (recommendation_origins.get(sid) if queued and
                recommendation_origins.get(sid) else
                applicability_origins.get(sid) if applicability_origins.get(sid) else
                origins.get(sid) if provenance == "strategic_llm" or
                (provenance is None and sid in origins) else None)
            if request_id is None:
                continue
            if not self._script_is_applicable(sid, now, request_id=request_id,
                    now_monotonic=now_monotonic):
                if (provenance == "cpu_generated" and request_id and
                        applicability_origins.get(sid) == request_id):
                    applicability_origins.pop(sid, None)
                    expired = getattr(self,
                        "_expired_cpu_recommendation_applicability", None)
                    if not isinstance(expired, set):
                        expired = self._expired_cpu_recommendation_applicability = set()
                    expired.add(sid)
                    if self._script_is_applicable(sid, now, request_id=None,
                            now_monotonic=now_monotonic,
                            ignore_recommendation_evidence=True):
                        continue
                stale.add(("script", sid))
        return stale

    def _reset_short_term_strategic_context(self, now: float) -> None:
        """Discard evidence tied to the prior game-time epoch."""
        self._gameplay_evidence_eligible_since = None
        self._strategic_context_generation = int(getattr(
            self, "_strategic_context_generation", 0)) + 1
        getattr(self, "_strategic_screenshots", deque()).clear()
        getattr(self, "_strategic_observation_capture_monotonic", {}).clear()
        getattr(self, "_strategic_history", deque()).clear()
        getattr(self, "_strategic_objective_changes", deque()).clear()
        self._gameplay_plan = ""
        self._required_capabilities = ()
        self._preferred_target_types = ()
        self._objective_indicators = []
        self._active_script = None
        self._active_script_step = 0
        self._active_script_execution_id = None
        self._active_script_request_id = None
        self._active_script_selection_details = {}
        self._active_step_total_frames = 0
        self._active_step_remaining_frames = 0
        self._previous_script = None
        if getattr(self, "explorer", None) is not None:
            self.explorer.arm = None
        queue = getattr(self, "_script_queue", None)
        if queue is not None:
            queue.replace([])
        self._strategic_batch_yield_request_id = None
        self._previous_recommended_script_ids = []
        self._newly_registered_script_ids = []
        getattr(self, "_pending_initial_script_ids", set()).clear()
        self._next_strategic_at = float(now) + float(
            getattr(self, "_strategic_initial_wait_s", STRATEGIC_INTERVAL_S))
        initial_wait = max(0.0, float(getattr(self, "_strategic_initial_wait_s",
            STRATEGIC_INTERVAL_S)))
        self._next_strategic_deadline_monotonic = time.monotonic() + initial_wait
        self._next_recovery_strategic_deadline_monotonic = None
        self._next_recovery_strategic_at = float(now)
        self._strategic_request_started_at = None
        self._strategic_submission = None
        getattr(self, "_spatial_target_evidence", {}).clear()

    def _lifecycle_decision(self, observation, gray: np.ndarray,
                            previous: Mapping[str, Any] | None,
                            physical_status: str, *,
                            native_execution_pending: bool = False,
                            physical_execution_record: Mapping[str, Any] | None = None
                            ) -> tuple[bool, dict[str, Any] | None]:
        """Delegate lifecycle assessment/recovery to the independent feature."""
        controller = getattr(self, "_start_restart", None)
        if controller is None:
            controller = self._start_restart = StartRestart(asynchronous_ocr=True)
        self._lifecycle_last_elapsed_s = float(observation.t)
        image_bytes = getattr(observation, "image_bytes", None)
        if image_bytes is None and getattr(observation, "screenshot_path", None):
            image_bytes = observation.screenshot_path.read_bytes()
        if image_bytes is None:
            from io import BytesIO
            from PIL import Image
            buffer = BytesIO()
            Image.fromarray(np.asarray(gray).clip(0, 255).astype(np.uint8)).save(buffer, format="PNG")
            image_bytes = buffer.getvalue()
        context = getattr(self, "_context", None)
        game = getattr(context, "game", None)
        controls = getattr(getattr(game, "player", None), "controls", None)
        player = getattr(game, "player", None)
        player_context = getattr(player, "context", None)
        public_info = getattr(observation, "public_info", {})
        public_info = public_info if isinstance(public_info, Mapping) else {}
        instructions = " ".join((str(getattr(player_context, "control_notes", "") or ""),
            str(public_info.get("controls", "") or ""),
            str(getattr(game, "game_rules", None) or getattr(game, "description", "") or "")))
        status = physical_status if previous and previous.get("source") == \
            "gcastarter_lifecycle_script" else None
        prior_lifecycle_state = str(getattr(self, "_lifecycle_state", "unknown"))
        prior_recovery = getattr(self, "_lifecycle_recovery", None)
        yielded_gameplay_reacquired = False
        if (isinstance(prior_recovery, dict) and previous and
                previous.get("start_restart_attempt_id") and physical_status in {
                    "completed", "failed", "partial", "mismatch", "interrupted", "unverified"}):
            attempt_id = str(previous["start_restart_attempt_id"])
            attempts = prior_recovery.setdefault("attempts", [])
            if not any(row.get("attempt_id") == attempt_id for row in attempts):
                step = previous.get("step") if isinstance(previous.get("step"), Mapping) else {}
                attempts.append({"attempt_id": attempt_id, "script_id": previous.get("script_id"),
                    "inputs": {"keys": list(step.get("keys", ()) or ()),
                        "buttons": list(step.get("mouse_buttons", ()) or ()),
                        "mouse_position": step.get("mouse_position")},
                    "status": physical_status})
        source = ScreenshotEvidence(bytes(image_bytes or b""),
            getattr(observation, "observation_id", None),
            str(getattr(observation, "screenshot_path", None) or "") or None,
            float(observation.t))
        ppocr_record = self._fresh_lifecycle_evidence(
            observation, bytes(image_bytes or b""), controller)
        tool_result = StartRestartTool(StartRestartInput(controller=controller,
            source=source, elapsed_s=float(observation.t), instructions=instructions,
            allowed_keys=tuple(dict.fromkeys((
                *(getattr(controls, "allowed_keys", ()) or ()),
                *getattr(self, "_allowed_keys", ()),
                *(getattr(controls, "lifecycle_keys", ()) or ()),
                *(getattr(controls, "start_keys", ()) or ()),
                *(getattr(controls, "restart_keys", ()) or ())))),
            lifecycle_keys=tuple(getattr(controls, "lifecycle_keys", ()) or ()),
            start_keys=tuple(dict.fromkeys((
                *(getattr(controls, "start_keys", ()) or ()),
                *_instruction_recovery_keys(instructions, "start")))),
            restart_keys=tuple(dict.fromkeys((
                *(getattr(controls, "restart_keys", ()) or ()),
                *_instruction_recovery_keys(instructions, "restart")))),
            allow_mouse=bool(getattr(controls, "allow_mouse", getattr(self, "_allow_mouse", True))),
            previous_execution_status=status,
            previous_script_id=(previous.get("script_id") if previous else None),
            previous_execution_attempt_id=(previous.get("start_restart_attempt_id")
                if previous else None),
            previous_execution_pending=native_execution_pending,
            ppocr_lifecycle=(ppocr_record.get("lifecycle") if ppocr_record else None),
            ppocr_source_observation_id=(ppocr_record.get("source_observation_id")
                if ppocr_record else None),
            ppocr_source_image_bytes=(ppocr_record.get("source_image_bytes")
                if ppocr_record else None),
            strategic_recovery_action=(
                {**self._strategic_recovery_recommendation.get("action", {}),
                    **{key: value for key, value in {
                        "source_screenshot_path": self._strategic_recovery_recommendation.get(
                            "source_screenshot_path"),
                        "source_observation_id": self._strategic_recovery_recommendation.get(
                            "source_observation_id")}.items() if value is not None}}
                if isinstance(getattr(self, "_strategic_recovery_recommendation", None), dict) and
                isinstance(prior_recovery, dict) and
                self._strategic_recovery_recommendation.get("recovery_id") ==
                    prior_recovery.get("recovery_id") else None)))
        result = tool_result.value
        prior_gameplay_evidence_eligible = isinstance(
            getattr(self, "_gameplay_evidence_eligible_since", None), (int, float))
        recovery_owns_input = result.state in {"start", "restart"} and result.owns_input
        if recovery_owns_input:
            # Close the source-time gate before any pending-native-action return.
            self._gameplay_evidence_eligible_since = None
        evaluator = getattr(self, "_start_restart_eval", None)
        if evaluator is not None:
            self._start_restart_eval_last_elapsed = float(observation.t)
            raw_recognition = controller.raw_recognition_for(
                getattr(observation, "observation_id", None))
            independent_events = evaluator.observe(bytes(image_bytes or b""),
                elapsed_s=float(observation.t),
                observation_id=getattr(observation, "observation_id", None),
                feature_action=result.action,
                previous_execution_status=status,
                previous_execution_record=physical_execution_record,
                feature_attempt_id=result.attempt_id,
                recognition=raw_recognition,
                previous_execution_attempt_id=(previous.get("start_restart_attempt_id")
                    if previous else None))
            if writer := getattr(self, "_trace_writer", None):
                for payload in independent_events:
                    writer.emit("gcastarter.start_restart_eval", payload,
                        elapsed_s=float(observation.t))
                if evaluator.complete and not self._start_restart_eval_complete_emitted:
                    writer.emit("gcastarter.start_restart_eval", {
                        "phase": "evaluation_complete",
                        "evaluated_opportunities": len(evaluator.opportunities),
                        "max_opportunities": evaluator.max_opportunities,
                        "false_activations": evaluator.false_activations},
                        elapsed_s=float(observation.t))
                    self._start_restart_eval_complete_emitted = True
        was_gameplay_confirmed = bool(getattr(self, "_gameplay_confirmed", False))
        yielded_gameplay_reacquired = (
            prior_gameplay_evidence_eligible and
            result.state in {"start", "restart"} and result.owns_input)
        new_gameplay_attempt = (result.state in {"start", "restart"} and
            result.owns_input and
            not bool(getattr(self, "_lifecycle_attempt_context_open", False)))
        self._lifecycle_state = result.state
        self._gameplay_confirmed = result.state == "active"
        if new_gameplay_attempt:
            self._gameplay_evidence_eligible_since = None
            self._invalidate_score_context(reason=f"lifecycle_{result.state}",
                source_observation_id=getattr(observation, "observation_id", None),
                source_timestamp_s=float(observation.t),
                previous_score=getattr(self.explorer, "last_cumulative_score", None))
            self._lifecycle_confirmed_at = None
            self._lifecycle_attempt_context_open = True
        elif result.state == "active" and not was_gameplay_confirmed:
            self._gameplay_evidence_eligible_since = None
            self._lifecycle_confirmed_at = float(observation.t)
            self._lifecycle_attempt_context_open = False
        elif (result.state in {"start", "restart"} and not result.owns_input and
                status == "completed" and previous and
                previous.get("source") == "gcastarter_lifecycle_script"):
            # The current screenshot follows a physically completed lifecycle
            # action. It is the earliest safe source boundary for gameplay OCR.
            self._gameplay_evidence_eligible_since = float(observation.t)
        elif (result.state == "unknown" and not result.owns_input and
                result.reason == "completed lifecycle input yielded gameplay" and
                status == "completed" and previous and
                previous.get("source") == "gcastarter_lifecycle_script"):
            self._gameplay_evidence_eligible_since = float(observation.t)
        if yielded_gameplay_reacquired:
            if not new_gameplay_attempt:
                self._invalidate_score_context(reason="lifecycle_recovery_reacquired",
                    source_observation_id=getattr(observation, "observation_id", None),
                    source_timestamp_s=float(observation.t),
                    previous_score=getattr(self.explorer, "last_cumulative_score", None))
            self._invalidate_stale_gameplay_recommendations(
                score_context_already_invalidated=True, lifecycle_transition=True)
            if writer := getattr(self, "_trace_writer", None):
                writer.emit("gcastarter.gameplay_context_invalidated", {
                    "reason": "lifecycle_recovery_reacquired",
                    "recovery_id": (prior_recovery.get("recovery_id")
                        if isinstance(prior_recovery, Mapping) else None),
                    "strategic_context_generation": self._strategic_context_generation,
                    "score_context_generation": self._score_context_generation},
                    elapsed_s=float(observation.t), correlations={
                        "observation_id": getattr(observation, "observation_id", None)})
        writer = getattr(self, "_trace_writer", None)
        if (writer is not None and result.state in {"start", "restart"} and
                result.action is None):
            pending_attempt = getattr(controller, "_previous_attempt", None)
            writer.emit("gcastarter.start_restart", {
                "phase": "recovery_wait",
                "kind": result.state,
                "reason": result.reason,
                "native_execution_pending": bool(native_execution_pending),
                "previous_execution_status": status,
                "previous_execution_attempt_id": (previous.get("start_restart_attempt_id")
                    if previous else None),
                "controller_attempt_id": (pending_attempt.get("attempt_id")
                    if isinstance(pending_attempt, Mapping) else None),
                "controller_owns_input": bool(result.owns_input)},
                elapsed_s=float(observation.t),
                correlations={"observation_id": getattr(observation, "observation_id", None)})
        if result.state == "unknown":
            if (isinstance(prior_recovery, dict) and not result.owns_input and
                    result.reason != "completed lifecycle input yielded gameplay"):
                if writer is not None:
                    writer.emit("gcastarter.start_restart", {
                        "phase": "recovery_unconfirmed",
                        "kind": prior_recovery.get("original_kind", prior_recovery.get("kind")),
                        "original_kind": prior_recovery.get("original_kind",
                            prior_recovery.get("kind")),
                        "current_kind": result.state,
                        "recovery_id": prior_recovery.get("recovery_id"),
                        "reason": result.reason}, elapsed_s=float(observation.t))
                self._lifecycle_recovery = None
                self._next_recovery_strategic_at = None
                self._strategic_recovery_recommendation = None
            return result.owns_input, None
        if result.state == "active":
            if isinstance(prior_recovery, dict) and writer is not None:
                phase = "recovery_succeeded" if result.transition_confirmed else "recovery_unconfirmed"
                writer.emit("gcastarter.start_restart", {
                    "phase": phase,
                    "kind": prior_recovery.get("original_kind", prior_recovery.get("kind")),
                    "original_kind": prior_recovery.get("original_kind",
                        prior_recovery.get("kind")),
                    "current_kind": result.state,
                    "recovery_id": prior_recovery.get("recovery_id"),
                    "duration_s": max(0.0, float(observation.t) -
                        float(prior_recovery.get("started_at", observation.t)))},
                    elapsed_s=float(observation.t))
            if (isinstance(prior_recovery, dict) and prior_recovery.get(
                    "original_kind", prior_recovery.get("kind")) == "restart" and
                    result.transition_confirmed and controller.latest_successful_script_id(
                        "restart")):
                self._last_successful_restart_script_id = \
                    controller.latest_successful_script_id("restart")
            self._lifecycle_recovery = None
            self._next_recovery_strategic_at = None
            self._strategic_recovery_recommendation = None
            return result.owns_input, None
        if result.state in {"start", "restart"} and result.owns_input and result.action is not None:
            # Lifecycle recovery is taking input ownership again. New OCR
            # sources must wait for another completed handoff or active proof.
            self._gameplay_evidence_eligible_since = None
        if (result.state in {"start", "restart"} and not result.owns_input and
                result.status in {RecoveryStatus.WAITING_ACTIVE_CONFIRMATION,
                    RecoveryStatus.WAITING_RECOVERY_TRANSITION, RecoveryStatus.OCR_PENDING,
                    RecoveryStatus.OCR_STALE, RecoveryStatus.CANDIDATES_EXHAUSTED,
                    RecoveryStatus.NO_SUPPORTED_CONTROL, RecoveryStatus.RECOVERY_PROGRESS}):
            # A completed lifecycle input has yielded control to CPU gameplay.
            # Keep the recovery context alive while CPU gameplay continues and
            # strategic recovery assistance is prepared or Start_Restart retries.
            if (not isinstance(prior_recovery, dict) and result.status in {
                    RecoveryStatus.CANDIDATES_EXHAUSTED, RecoveryStatus.NO_SUPPORTED_CONTROL}):
                self._lifecycle_recovery = {"kind": result.state,
                    "original_kind": result.state, "started_at": float(observation.t),
                    "recovery_id": uuid.uuid4().hex, "attempts": []}
                self._next_recovery_strategic_at = float(observation.t)
                self._strategic_recovery_recommendation = None
                self._active_script = None
                self._active_script_step = 0
                self._active_script_execution_id = None
                self._active_step_total_frames = self._active_step_remaining_frames = 0
                self._invalidate_stale_gameplay_recommendations(
                    score_context_already_invalidated=True, lifecycle_transition=True)
            return False, None
        if not result.owns_input:
            if isinstance(prior_recovery, dict) and writer is not None:
                writer.emit("gcastarter.start_restart", {
                    "phase": "recovery_unconfirmed",
                    "kind": prior_recovery.get("original_kind", prior_recovery.get("kind")),
                    "original_kind": prior_recovery.get("original_kind",
                        prior_recovery.get("kind")),
                    "current_kind": result.state,
                    "recovery_id": prior_recovery.get("recovery_id"),
                    "reason": result.reason}, elapsed_s=float(observation.t))
            self._lifecycle_recovery = None
            self._next_recovery_strategic_at = None
            self._strategic_recovery_recommendation = None
            return False, None
        recovery = getattr(self, "_lifecycle_recovery", None)
        if not isinstance(recovery, dict):
            recovery = {"kind": result.state, "original_kind": result.state,
                "started_at": float(observation.t),
                "recovery_id": uuid.uuid4().hex, "attempts": []}
            self._lifecycle_recovery = recovery
            self._next_recovery_strategic_at = float(observation.t)
            self._strategic_recovery_recommendation = None
            self._active_script = None
            self._active_script_step = 0
            self._active_script_execution_id = None
            self._active_step_total_frames = self._active_step_remaining_frames = 0
            self._invalidate_stale_gameplay_recommendations(
                score_context_already_invalidated=True, lifecycle_transition=True)
            if writer is not None:
                writer.emit("gcastarter.start_restart", {
                    "phase": "recovery_started", "kind": result.state,
                    "original_kind": recovery["original_kind"],
                    "current_kind": result.state,
                    "recovery_id": recovery["recovery_id"], "owns_input": True,
                    "source": "initial_observation" if prior_lifecycle_state == "start"
                        else "stable_lifecycle_screen"}, elapsed_s=float(observation.t))
        elif recovery.get("kind") != result.state:
            # Lifecycle labels can change while one screen is being recovered
            # (for example, a defeat panel advancing to its menu). Keep one
            # opportunity identity and emit a single terminal outcome later.
            previous_kind = recovery.get("kind")
            recovery["kind"] = result.state
            if writer is not None:
                writer.emit("gcastarter.start_restart", {
                    "phase": "recovery_classification_changed",
                    "recovery_id": recovery.get("recovery_id"),
                    "kind": recovery.get("original_kind", previous_kind),
                    "original_kind": recovery.get("original_kind", previous_kind),
                    "previous_current_kind": previous_kind,
                    "current_kind": result.state}, elapsed_s=float(observation.t))
        self._lifecycle_last_reason = result.reason
        if result.status == RecoveryStatus.STRATEGIC_ACTION_SELECTED:
            self._strategic_recovery_recommendation = None
        self.explorer.arm = None
        if native_execution_pending:
            return result.owns_input, None
        if result.action is None:
            self._active_script = None
            self._active_script_step = 0
            self._active_script_execution_id = None
            return result.owns_input, None

        keys = list(result.action.get("keys", ()) or ())
        buttons = list(result.action.get("buttons", ()) or ())
        position = result.action.get("mouse_position")
        wheel = int(result.action.get("wheel", 0))
        duration_ms = int(result.action.get("duration_ms", 100))
        action_identity = hashlib.sha256(json.dumps({
            "state": result.state, "keys": keys, "buttons": buttons,
            "mouse_position": position, "wheel": wheel, "duration_ms": duration_ms,
        }, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()[:12]
        if keys:
            key = str(keys[0]).casefold()
            token = {"space": "space", "enter": "enter", "r": "r"}.get(key,
                re.sub(r"[^a-z0-9]+", "-", key).strip("-"))
            script_id = f"{result.state}-{token}-{action_identity}"
        else:
            script_id = f"{result.state}-click-play-{action_identity}"
        script = {"script_id": script_id, "steps": [{"keys": keys,
            "mouse_buttons": buttons, "mouse_position": position,
            "wheel": wheel, "duration_ms": duration_ms}]}
        try:
            self._active_script = self._script_library.register_cpu_script(script)
        except (TypeError, ValueError):
            self._active_script = None
            report_failure = getattr(controller, "report_execution_feedback", None)
            if callable(report_failure):
                report_failure(result.attempt_id, "failed", script_id)
            return result.owns_input, None
        if writer is not None:
            writer.emit("gcastarter.start_restart", {
                "phase": "recovery_action_selected", "kind": result.state,
                "reason": result.reason, "candidate_index": controller._candidate_index,
                "recovery_id": recovery.get("recovery_id"), "attempt_id": result.attempt_id,
                "script_id": script_id,
                "recovery_action_source": ("strategic_llm" if result.status ==
                    RecoveryStatus.STRATEGIC_ACTION_SELECTED else "start_restart"),
                "input_kind": "mouse" if result.action.get("buttons") else "keyboard"},
                elapsed_s=float(observation.t))
        self._active_script_step = 0
        self._active_script_execution_id = uuid.uuid4().hex
        fps = float((getattr(observation, "public_info", {}) or {}).get("fps") or 20)
        self._set_active_step_duration(self._active_script["steps"][0]["duration_ms"], fps)
        self._active_script_source = "gcastarter_lifecycle_script"
        self._active_script_request_id = None
        self._lifecycle_script_ids.add(script_id)
        provenance = getattr(self, "_script_provenance", None)
        if isinstance(provenance, dict):
            provenance[script_id] = "lifecycle_recovery"
        action, frames = self._script_action_chunk(self._active_script, 0,
            self._active_step_remaining_frames, fps=fps, final_chunk=True)
        action["steps"] = [{"keys": [], "buttons": [], "wheel": 0,
                            "duration_ms": 0}, *action.get("steps", [])]
        self._previous_script = {"t": float(observation.t), "script_id": script_id,
            "score_context_generation": int(getattr(self, "_score_context_generation", 0)),
            "step_index": 0, "step_count": 1, "dispatched_frames": frames,
            "dispatched_ms": round(frames * 1000.0 / fps),
            "step": dict(self._active_script["steps"][0]),
            "step_duration_ms": self._active_script["steps"][0]["duration_ms"],
            "final_chunk": True, "script_final_chunk": True,
            "viewport": self._viewport, "frame_duration_ms": 1000.0 / fps,
            "source": "gcastarter_lifecycle_script",
            "script_execution_id": self._active_script_execution_id,
            "start_restart_attempt_id": result.attempt_id}
        return result.owns_input, action













    def _cpu_failure_action_signature(self, script_id: str,
            requested_inputs: Mapping[str, Any] | None = None) -> tuple[Any, ...] | None:
        """Return the failed physical input identity, or candidate script steps."""
        if isinstance(requested_inputs, Mapping):
            position = requested_inputs.get("mouse_position")
            if not (requested_inputs.get("keys") or requested_inputs.get("mouse_buttons") or
                    requested_inputs.get("wheel") or position is not None):
                return None
            return ("action", tuple(sorted(str(key) for key in
                    requested_inputs.get("keys", ()) or ())),
                tuple(sorted(str(button) for button in
                    requested_inputs.get("mouse_buttons", ()) or ())),
                tuple(float(value) for value in position) if isinstance(
                    position, (list, tuple)) and len(position) == 2 else None,
                int(requested_inputs.get("wheel", 0) or 0))
        library = getattr(self, "_script_library", None)
        script = getattr(library, "scripts", {}).get(str(script_id)) if library else None
        if not isinstance(script, Mapping):
            return None
        signature = []
        for step in script.get("steps", ()) or ():
            if not isinstance(step, Mapping):
                continue
            position = step.get("mouse_position")
            signature.append((tuple(str(key) for key in step.get("keys", ()) or ()),
                tuple(str(button) for button in step.get("mouse_buttons", ()) or ()),
                tuple(float(value) for value in position) if isinstance(
                    position, (list, tuple)) and len(position) == 2 else None,
                int(step.get("wheel", 0) or 0), int(step.get("duration_ms", 0) or 0)))
        return tuple(signature) or None

    def _preserve_active_script_for_strategic_batch(self, request_id: str | None) -> bool:
        """Preserve productive work; yield a demonstrably ineffective script to new advice."""
        queue = getattr(self, "_script_queue", None)
        if (not request_id or getattr(self, "_queued_batch_request_id", None) != request_id or
                not queue):
            return False
        self._strategic_batch_yield_request_id = None
        script = getattr(self, "_active_script", None)
        if not isinstance(script, Mapping):
            return False
        script_id = str(script.get("script_id") or "")
        arm = ("script", script_id)
        stats = getattr(getattr(self, "explorer", None), "stats", {}).get(arm)
        attempts = float(stats[1]) if isinstance(stats, (list, tuple)) and len(stats) > 1 else 0.0
        reward = float(stats[0]) if isinstance(stats, (list, tuple)) and stats else 0.0
        known_ineffective = attempts > 0 and reward <= 0
        failure_excluded = arm in getattr(getattr(self, "explorer", None),
            "_failure_excluded_arms", set())
        step_index = int(getattr(self, "_active_script_step", 0))
        remaining_steps = max(0, len(script.get("steps", ())) - step_index)
        if known_ineffective or failure_excluded:
            self._active_script = None
            self._active_script_step = 0
            self._active_script_execution_id = None
            self._active_script_request_id = None
            self._active_step_remaining_frames = 0
            self._previous_script = None
            self._active_script_selection_details = {}
            explorer = getattr(self, "explorer", None)
            if explorer is not None:
                explorer.arm = None
            self._strategic_batch_yield_request_id = None
            if getattr(self, "_trace_writer", None) is not None:
                self._emit_debug_event("gcastarter.active_script_yielded_to_strategy", {
                    "script_id": script_id, "request_id": request_id,
                    "reason": "active script has no positive objective reward"})
            return False
        if getattr(self, "_trace_writer", None) is not None:
            self._emit_debug_event("gcastarter.script_continues_after_strategic_batch", {
                "script_id": script_id, "request_id": request_id,
                "active_step_index": step_index,
                "remaining_steps": remaining_steps,
                "queued_script_ids": list(queue),
                "reason": "strategic responses replace pending priorities after the current script"})
        return True








    def _emit_performance_measurement(self, metric_id, value, *, observation_id=None,
                                      request_id=None, elapsed_s=None, extra=None):
        writer = getattr(self, "_trace_writer", None)
        if writer is None or getattr(self, "debug_dump_writer", None) is None:
            return
        writer.emit("gcastarter.performance", {"metric_id": metric_id,
            "value": float(value), **(dict(extra or {}))}, elapsed_s=elapsed_s,
            correlations={key: value for key, value in {
                "observation_id": observation_id, "request_id": request_id}.items()
                if value is not None}, critical=False)


    async def _stop_strategic_background_work(self):
        scheduler = getattr(self, "_strategic_scheduler_task", None)
        self._strategic_scheduler_task = None
        if scheduler is not None and not scheduler.done():
            scheduler.cancel()
            await asyncio.gather(scheduler, return_exceptions=True)
        tasks = list(getattr(self, "_strategic_debug_tasks", ()))
        tasks.extend(getattr(self, "_strategic_worker_tasks", ()))
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)

    def _terminalize_strategic_requests(self, reason: str, *,
            request_task: asyncio.Task | None = None) -> None:
        """Write one terminal trace event for every submitted, unharvested request."""
        submissions = getattr(self, "_strategic_submissions", None)
        if not isinstance(submissions, dict):
            submissions = {}
        current = getattr(self, "_strategic_submission", None)
        if isinstance(current, Mapping) and current.get("request_id"):
            submissions = dict(submissions)
            submissions.setdefault(str(current["request_id"]), current)
        if not submissions:
            return
        task = request_task if request_task is not None else getattr(
            self, "_strategic_task", None)
        completed_by_id = {}
        completed_rows = [getattr(self, "_strategic_completed", None),
            *list(getattr(self, "_strategic_completed_queue", ()) or ())]
        for completed in completed_rows:
            if isinstance(completed, tuple) and len(completed) >= 4:
                completed_by_id[str(completed[0])] = completed
        for request_id, submission in list(submissions.items()):
            if not isinstance(submission, Mapping):
                submission = {}
            status = "cancelled"
            error = str(reason)
            completed = completed_by_id.get(str(request_id))
            if completed is not None:
                completed_error = completed[3]
                status = ("cancelled" if completed_error == "cancelled" else
                    "failed" if completed_error else "completed_unharvested")
                if completed_error:
                    error = str(completed_error)
            elif task is not None and task.done() and not task.cancelled():
                try:
                    task.result()
                except Exception as exc:
                    status = "failed"
                    error = f"{type(exc).__name__}: {exc}"[:240]
                else:
                    status = "completed_unharvested"
                    error = str(reason)
            writer = getattr(self, "_trace_writer", None)
            if writer is not None:
                writer.emit("model.response", {"request_id": str(request_id),
                    "request_type": submission.get("request_type", "strategic_scripts"),
                    "model": getattr(self, "strategic_model_id", None),
                    "status": status, "terminal": True, "error": error,
                    "source_observation_id": submission.get("source_observation_id")},
                    elapsed_s=float(getattr(self, "_lifecycle_last_elapsed_s", 0.0)),
                    correlations={key: value for key, value in {
                        "request_id": str(request_id),
                        "observation_id": submission.get("source_observation_id")}.items()
                        if value is not None}, critical=False)
            if isinstance(getattr(self, "_strategic_submissions", None), dict):
                self._strategic_submissions.pop(request_id, None)
        self._strategic_submission = None
        self._strategic_completed = None
        getattr(self, "_strategic_completed_queue", deque()).clear()









    def _script_action_chunk(self, script: Mapping[str, Any], step_index: int,
                             remaining_frames: int, *, fps: float = 20.0,
                             final_chunk: bool) -> tuple[dict[str, Any], int]:
        step = script["steps"][step_index]
        if int(step["wheel"]):
            action = script_step_to_action(step, viewport=self._viewport)
            return action, quantize_duration_frames(step["duration_ms"], fps)
        if int(remaining_frames) <= 0:
            raise ValueError("cannot dispatch a script continuation with no remaining duration")
        max_chunk_frames = quantize_duration_frames(198, fps)
        chunk_frames = min(int(remaining_frames), max_chunk_frames)
        # Choose a bounded millisecond representation which the official
        # schedule quantizes to exactly this chunk's frame count. Keep the
        # native input program at or below the existing 198 ms chunk limit.
        duration = next((milliseconds for milliseconds in range(198, 0, -1)
            if quantize_duration_frames(milliseconds, fps) == chunk_frames), None)
        if duration is None:
            raise ValueError(f"no <=198 ms duration quantizes to {chunk_frames} frames at {fps} FPS")
        slices, rest = [], duration
        position = step.get("mouse_position")
        point = None if position is None else (
            min(self._viewport[0] - 1, max(0, round(float(position[0]) * self._viewport[0]))),
            min(self._viewport[1] - 1, max(0, round(float(position[1]) * self._viewport[1]))))
        while rest > 0:
            part = min(33, rest)
            item = {"keys": list(step["keys"]), "buttons": list(step["mouse_buttons"]),
                "wheel": 0, "duration_ms": part}
            if point is not None:
                item.update(x=point[0], y=point[1])
            slices.append(item)
            rest -= part
        if final_chunk:
            slices.append({"keys": [], "buttons": [], "wheel": 0, "duration_ms": 0})
        action = {"action": "gamescaling_chunk", "steps": slices,
            "release_at_end": False, "gamescaling_native": True}
        if point is not None:
            action["mouse_endpoint"] = point
        return action, chunk_frames

    def _set_active_step_duration(self, duration_ms: int | float, fps: float) -> None:
        frames = quantize_duration_frames(duration_ms, fps)
        self._active_step_fps = float(fps)
        self._active_step_total_frames = frames
        self._active_step_remaining_frames = frames


    @classmethod
    def _verified_step_progress_frames(cls, record: Mapping[str, Any],
                                       step: Mapping[str, Any], fps: float) -> int:
        """Measure progress from physical hold time only for held-input steps."""
        if not isinstance(record, Mapping) and callable(getattr(record, "to_dict", None)):
            record = record.to_dict()
        if step.get("keys") or step.get("mouse_buttons"):
            return cls._record_duration_frames(record, "actual_hold_duration_frames",
                "actual_hold_duration_ms", fps)
        # Idle and instantaneous mouse/wheel actions use verified elapsed time.
        return cls._record_duration_frames(record, "actual_duration_frames",
            "actual_duration_ms", fps)

    @classmethod
    def _reconcile_exhausted_step(cls, record: dict[str, Any], step: Mapping[str, Any],
                                  total_frames: int) -> bool:
        """Promote partial bookkeeping only when accumulated physical evidence is complete."""
        if not isinstance(record, dict) or record.get("status") not in {"partial", "unverified"}:
            return False
        measured_key = ("actual_hold_duration_frames" if
            step.get("keys") or step.get("mouse_buttons") else "actual_duration_frames")
        measured = record.get(measured_key)
        if not isinstance(measured, (int, float)) or measured < int(total_frames):
            return False
        confirmed = record.get("confirmed_physical_inputs")
        if not isinstance(confirmed, Mapping):
            return False
        requested = record.get("requested_inputs")
        if not isinstance(requested, Mapping):
            return False
        if (list(confirmed.get("keys", ())) != list(requested.get("keys", ())) or
                sorted(confirmed.get("mouse_buttons", ())) !=
                sorted(requested.get("mouse_buttons", ()))):
            return False
        if int(confirmed.get("wheel", 0) or 0) != int(requested.get("wheel", 0) or 0):
            return False
        expected_position = requested.get("mouse_position")
        actual_position = confirmed.get("mouse_position")
        if expected_position is not None:
            if not (isinstance(expected_position, (tuple, list)) and len(expected_position) >= 2
                    and isinstance(actual_position, (tuple, list)) and len(actual_position) >= 2):
                return False
            width, height = record.get("viewport", (1280.0, 720.0))
            if str(confirmed.get("mouse_coordinate_space", "pixels")).casefold() == "normalized":
                actual_position = (float(actual_position[0]) * float(width),
                    float(actual_position[1]) * float(height))
            expected_pixels = (float(expected_position[0]) * float(width),
                float(expected_position[1]) * float(height))
            if any(abs(float(actual_position[index]) - expected_pixels[index]) > 2.0
                    for index in (0, 1)):
                return False
        record["status"] = "completed"
        record["confirmed"] = True
        record["reconciliation"] = "accumulated_step_evidence_complete"
        return True

    @staticmethod
    def _action_succeeded(observation) -> bool:
        result = getattr(observation, "previous_result", None)
        if not isinstance(result, Mapping) or result.get("errors") or result.get("error"):
            return False
        if result.get("actions"):
            return True
        # The official GGA runtime returns its accepted tool result directly
        # (`ok`/`tool`); the internal `actions` list is not present there.
        return bool(result.get("ok") is True and
                    str(result.get("tool") or "").casefold() not in {"", "skip", "wait"} and
                    not result.get("notice"))

    @staticmethod
    def _action_continues_native_sequence(observation) -> bool:
        """True when GGA's skip means a native sequence is still executing."""
        result = getattr(observation, "previous_result", None)
        return (isinstance(result, Mapping) and not result.get("errors") and
                not result.get("error") and result.get("ok") is True and
                str(result.get("tool") or "").casefold() == "skip")

    def _process_execution_feedback(self, observation):
        """Verify the previous dispatch and advance its script before selection."""
        succeeded = self._action_succeeded(observation)
        previous, self._previous_script = self._previous_script, None
        physical = "unverified"
        native_execution_pending = False
        execution_record = None
        record = None
        if previous is not None:
            execution_record = self._verified_record_for_previous(observation, previous)
            physical = str(execution_record["status"])
            native_execution_pending = bool(execution_record.get(
                "native_execution_pending", False))
            reward_eligible = (physical == "completed" and previous.get("source") in {
                "gcastarter_cpu",
                "gcastarter_repetition_cpu_fallback", "gcastarter_cpu_script",
                "gcastarter_strategic_script"})
            record = {"t": previous["t"], "script_id": previous["script_id"],
                "script_execution_id": previous.get("script_execution_id"),
                "before_observation_id": previous.get("before_observation_id"),
                "after_observation_id": getattr(observation, "observation_id", None),
                "step_index": previous["step_index"], "accepted": succeeded,
                "physical_execution_status": physical,
                "physical_execution_verified": physical == "completed",
                "source": previous["source"], "execution_record": execution_record}
            if previous.get("request_id"):
                record["request_id"] = previous["request_id"]
        else:
            reward_eligible = False
        if self._active_script is not None and previous is not None:
            if previous.get("script_execution_id") == getattr(
                    self, "_active_script_execution_id", None):
                step_for_progress = previous.get("step", self._active_script["steps"][
                    self._active_script_step])
                progress_frames = self._verified_step_progress_frames(execution_record,
                    step_for_progress, self._active_step_fps)
                before_frames = int(previous.get("verified_before_frames", 0))
                increase_frames = max(0, progress_frames - before_frames)
                if increase_frames:
                    self._active_step_remaining_frames = max(0,
                        self._active_step_remaining_frames - increase_frames)
                if self._active_step_remaining_frames <= 0 and physical in {
                        "partial", "unverified"}:
                    if self._reconcile_exhausted_step(execution_record, step_for_progress,
                            self._active_step_total_frames):
                        physical = "completed"
                        record["physical_execution_status"] = physical
                        record["physical_execution_verified"] = True
                if physical == "completed":
                    self._active_script_step += 1
                    if self._active_script_step >= len(self._active_script["steps"]):
                        self._active_script = None
                        self._active_script_step = 0
                        self._active_script_execution_id = None
                    else:
                        info_now = getattr(observation, "public_info", {})
                        info_now = info_now if isinstance(info_now, Mapping) else {}
                        fps_now = float(info_now.get("fps") or self._active_step_fps)
                        self._set_active_step_duration(
                            self._active_script["steps"][self._active_script_step]["duration_ms"],
                            fps_now)
                elif physical in {"failed", "mismatch", "interrupted"} or (
                        physical in {"partial", "unverified"} and
                        not execution_record.get("native_execution_pending")):
                    self._active_script = None
                    self._active_script_step = 0
                    self._active_script_execution_id = None
                elif self._active_step_remaining_frames <= 0:
                    self._active_script = None
                    self._active_script_step = 0
                    self._active_script_execution_id = None
            elif not self._action_continues_native_sequence(observation):
                self._active_script = None
                self._active_script_step = 0
                self._active_script_execution_id = None
        if previous is not None:
            # Reconciliation can promote sufficient partial native evidence to
            # a verified completion. Reward eligibility follows that final state.
            reward_eligible = (physical == "completed" and previous.get("source") in {
                "gcastarter_cpu", "gcastarter_repetition_cpu_fallback",
                "gcastarter_cpu_script", "gcastarter_strategic_script"})
            invocation_id = previous.get("script_execution_id")
            still_running = (invocation_id is not None and
                invocation_id == getattr(self, "_active_script_execution_id", None))
            if physical in {"failed", "mismatch", "error", "timeout"}:
                invocation_state = "failed"
            elif physical in {"interrupted", "cancelled", "canceled"}:
                invocation_state = "interrupted"
            elif native_execution_pending or still_running:
                invocation_state = "in_progress"
            elif physical == "completed":
                invocation_state = "completed"
            else:
                invocation_state = "partially_observed"
            if record is not None:
                record["invocation_state"] = invocation_state
        return (previous, physical, native_execution_pending, execution_record,
            reward_eligible, record if previous is not None else None)

    def _observe_explorer(self, cpu_observation, previous, reward_eligible: bool,
                             score_readings: tuple[float | int | None, ...] = (),
                             indicator_changes=()) -> bool:
        """Update visual feedback every observation without choosing a new arm."""
        explorer = self.explorer
        if reward_eligible and previous is not None:
            arm = ("script", str(previous.get("script_id") or ""))
            if arm[1] and arm in getattr(explorer, "arms", ()):
                explorer.arm = arm
        step = previous.get("step") if isinstance(previous, Mapping) else None
        action_had_input = None
        if isinstance(step, Mapping):
            action_had_input = bool(step.get("keys") or step.get("mouse_buttons") or
                step.get("wheel") or step.get("mouse_position") is not None)
        observe = getattr(explorer, "observe", None)
        select_action = getattr(explorer, "select_action", None)
        if callable(observe) and callable(select_action):
            reward_kwargs = {"action_had_input": action_had_input}
            if isinstance(previous, Mapping) and previous.get("script_execution_id"):
                reward_kwargs["execution_id"] = str(previous["script_execution_id"])
                reward_kwargs["execution_arm"] = ("script", str(
                    previous.get("script_id") or ""))
            if indicator_changes:
                reward_kwargs["indicator_changes"] = indicator_changes
            if score_readings:
                observe(cpu_observation, reward_eligible=reward_eligible,
                    score_readings=score_readings, **reward_kwargs)
            else:
                observe(cpu_observation, reward_eligible=reward_eligible,
                    **reward_kwargs)
            self._emit_score_debug_events(float(cpu_observation.elapsed_s))
            return True
        return False

    async def _decide_script(self, observation):
        callback_started = time.monotonic()
        callback_cpu_started = time.process_time()
        if getattr(self, "debug_dump_writer", None) is not None:
            self.debug_dump_writer.capture_observation(observation)
        info = dict(observation.public_info or {})
        self._viewport = (int(info.get("width", 1280)), int(info.get("height", 720)))
        image = observation.image_bytes
        if image is None and observation.screenshot_path:
            image = observation.screenshot_path.read_bytes()
        try:
            self._latest_spatial_frame = Image.open(BytesIO(bytes(image))).convert("RGB")
            self._latest_spatial_observation_id = str(
                getattr(observation, "observation_id", "") or "")
        except (TypeError, ValueError, OSError):
            self._latest_spatial_frame = None
            self._latest_spatial_observation_id = None
        gray = _gray(bytes(image))
        cpu_observation = SimpleNamespace(image=bytes(image), elapsed_s=float(observation.t),
            info=info, last_action=observation.previous_result or {},
            observation_id=getattr(observation, "observation_id", None))
        episode_restarted = (float(observation.t) < float(self.explorer.last_elapsed) or
                float(observation.t) == float(self.explorer.last_elapsed) and
                not observation.previous_result)
        if episode_restarted:
            # Block the old snapshot before yielding to inference cancellation.
            self._gameplay_confirmed = False
            await self._cancel_strategic_inference_for_context_reset()
            previous_score = getattr(self.explorer, "last_cumulative_score", None)
            self._reset_explorer(info, float(observation.t))
            self._invalidate_score_context(reason="episode_restart",
                source_observation_id=getattr(observation, "observation_id", None),
                source_timestamp_s=float(observation.t), previous_score=previous_score)
            if getattr(self, "_start_restart", None) is not None:
                self._start_restart.reset()
            self._gameplay_confirmed = False
            self._lifecycle_recovery = None
            self._lifecycle_state = "unknown"
            self._gameplay_confirmed = False
            self._lifecycle_confirmed_at = None
            self._lifecycle_attempt_context_open = False
            self._script_verification_accumulators = {}
            self._gameplay_title_invalidated = False
            self._strategic_context_generation = int(
                getattr(self, "_strategic_context_generation", 0)) + 1
            self._reset_short_term_strategic_context(float(observation.t))
            self._episode_memory = expire_spatial_memory(
                getattr(self, "_episode_memory", []))
        scene_id = getattr(observation, "scene_id", None)
        previous_scene_id = getattr(self, "_strategic_scene_id", None)
        if (not episode_restarted and previous_scene_id is not None and scene_id is not None and
                str(previous_scene_id) != str(scene_id)):
            self._invalidate_stale_gameplay_recommendations()
            self._gameplay_title_invalidated = True
        self._strategic_scene_id = scene_id
        previous, physical, native_execution_pending, execution_record, reward_eligible, history_record = \
            self._process_execution_feedback(observation)
        # Establish whether this screenshot belongs to a new lifecycle scoring
        # context before a completed OCR result can be applied to an arm.
        lifecycle_lock = getattr(self, "_ppocr_lifecycle_lock", None)
        if lifecycle_lock is not None:
            with lifecycle_lock:
                lifecycle_revision_at_check = int(getattr(
                    self, "_ppocr_lifecycle_revision", 0))
        else:
            lifecycle_revision_at_check = int(getattr(
                self, "_ppocr_lifecycle_revision", 0))
        lifecycle_handled, chosen = self._lifecycle_decision(
            observation, gray, previous, physical,
            native_execution_pending=native_execution_pending,
            physical_execution_record=execution_record)
        self._buffer_or_process_execution_evidence(previous, physical,
            getattr(observation, "observation_id", None), float(observation.t))
        self._submit_ppocr_service(observation, previous=previous,
            reward_eligible=reward_eligible)
        ocr_processing_started = time.monotonic()
        indicator_changes = self._collect_indicator_changes(float(observation.t))
        self._collect_gameplay_text_observations(float(observation.t))
        score_readings = self._collect_score_readings(float(observation.t))
        if getattr(self, "debug_dump_writer", None) is not None:
            self._emit_performance_measurement("P04",
                time.monotonic() - ocr_processing_started,
                observation_id=getattr(observation, "observation_id", None),
                elapsed_s=float(observation.t))
        # PP-OCR runs independently of this decision callback. If a recovery
        # result completes after the first lifecycle check but during evidence
        # collection, recheck before rewarding measurements or selecting
        # gameplay input. Controller state remains owned by the main loop.
        if not lifecycle_handled and not native_execution_pending:
            if lifecycle_lock is not None:
                with lifecycle_lock:
                    lifecycle_revision_after_ocr = int(getattr(
                        self, "_ppocr_lifecycle_revision", 0))
            else:
                lifecycle_revision_after_ocr = int(getattr(
                    self, "_ppocr_lifecycle_revision", 0))
            if lifecycle_revision_after_ocr > lifecycle_revision_at_check:
                late_evidence = self._fresh_lifecycle_evidence(
                    observation, bytes(getattr(observation, "image_bytes", b"") or b""),
                    getattr(self, "_start_restart", None))
                late_lifecycle = (late_evidence.get("lifecycle", {})
                    if isinstance(late_evidence, Mapping) else {})
                if (isinstance(late_lifecycle, Mapping) and
                        str(late_lifecycle.get("state") or "").casefold() in {
                            "start", "restart"}):
                    lifecycle_handled, chosen = self._lifecycle_decision(
                        observation, gray, previous, physical,
                        native_execution_pending=native_execution_pending,
                        physical_execution_record=execution_record)
                    if lifecycle_handled:
                        score_readings = ()
                        indicator_changes = []
                        writer = getattr(self, "_trace_writer", None)
                        if writer is not None:
                            writer.emit("gcastarter.lifecycle_late_result_reassessed", {
                                "source_observation_id": late_evidence.get(
                                    "source_observation_id"),
                                "lifecycle_state": str(late_lifecycle.get("state")),
                                "recovery_action_selected": chosen is not None},
                                elapsed_s=float(observation.t), correlations={
                                    "observation_id": getattr(observation,
                                        "observation_id", None)})
        explorer_observed = self._observe_explorer(cpu_observation, previous,
            reward_eligible, score_readings, indicator_changes)
        self._apply_cpu_failure_feedback()
        GcaStarterGameplayMixin._release_terminal_verification_accumulator(
            self, previous, physical, native_execution_pending=native_execution_pending,
            feedback_attributed=True)
        self._stop_failed_active_script_at_boundary(
            native_execution_pending=native_execution_pending)
        self._emit_a05_current_state(observation, score_readings=score_readings,
            history_record=history_record)
        # Lifecycle transitions invalidate stale context before any asynchronous
        # response is consumed or successor request is submitted.
        active_gameplay = bool(getattr(self, "_gameplay_confirmed", False))
        now = float(observation.t)
        if (history_record is not None and not active_gameplay and
                history_record.get("source") is not None):
            history_record["visual_response"] = round(float(getattr(
                getattr(self, "explorer", None), "diff", 0.0)), 4)
            self._strategic_history.append(history_record)
        if active_gameplay:
            if history_record is not None:
                history_record["visual_response"] = round(float(getattr(
                    getattr(self, "explorer", None), "diff", 0.0)), 4)
                request_source = self._strategic_request_sources.get(
                    str(history_record.get("request_id") or ""), {})
                history_record["recommendation_source_observation_id"] = request_source.get(
                    "source_observation_id")
                history_record["recommendation_source_timestamp_s"] = request_source.get(
                    "source_timestamp_s")
                history_record["recommendation_screenshot_observation_ids"] = list(
                    request_source.get("screenshot_observation_ids", ()))
                history_record["execution_observation_ids"] = list(dict.fromkeys(
                    str(value) for value in (history_record.get("before_observation_id"),
                        history_record.get("after_observation_id")) if value))
                self._strategic_history.append(history_record)
                if getattr(self, "debug_dump_writer", None) is not None:
                        origin_id = str(history_record.get("request_id") or "")
                        origin = self._strategic_request_sources.get(origin_id, {})
                        step = history_record.get("step")
                        spatial = (isinstance(step, Mapping) and
                            (step.get("mouse_position") is not None or
                                origin.get("spatial_findings_present")))
                        if origin_id and spatial:
                            source_time = origin.get("source_timestamp_s")
                            age_s = (now - float(source_time)
                                if isinstance(source_time, (int, float)) else None)
                            source_ids = list(origin.get("screenshot_observation_ids", ()))
                            execution_id = getattr(observation, "observation_id", None)
                            spatial_status = ("uncertain" if age_s is None else
                                "stale" if age_s > float(getattr(
                                    self, "_strategic_interval_s", STRATEGIC_INTERVAL_S)) else
                                "applicable_source_frame" if execution_id in source_ids else
                                "uncertain")
                            self._emit_debug_event(
                                "gcastarter.spatial_recommendation_freshness", {
                                    "request_id": origin_id,
                                    "script_id": history_record.get("script_id"),
                                    "execution_id": history_record.get("script_execution_id"),
                                    "source_observation_id": origin.get("source_observation_id"),
                                    "source_timestamp_s": source_time,
                                    "source_screenshot_observation_ids": source_ids,
                                    "execution_observation_id": execution_id,
                                    "execution_timestamp_s": now,
                                    "recommendation_age_s": age_s,
                                    "spatial_information_status": spatial_status,
                                    "target_coordinates": (step.get("mouse_position")
                                        if isinstance(step, Mapping) else None)})
        if history_record is not None and getattr(self, "_trace_writer", None) is not None:
            script_id = str(history_record.get("script_id") or "")
            script = (getattr(getattr(self, "_script_library", None), "scripts", {}) or
                {}).get(script_id, {})
            required_steps = len(script.get("steps", ())) if isinstance(script, Mapping) else 0
            step_index = history_record.get("step_index")
            physical_status = str(history_record.get(
                "physical_execution_status") or "unverified").casefold()
            invocation_state = str(history_record.get("invocation_state") or
                ("completed" if physical_status == "completed" and required_steps > 0 and
                    isinstance(step_index, int) and step_index >= required_steps - 1 else
                 "in_progress" if physical_status == "completed" else
                 "partially_observed" if physical_status in {"partial", "unverified"} else
                 physical_status)).casefold()
            terminal = invocation_state in {"completed", "failed", "interrupted",
                "partially_observed", "error", "timeout", "cancelled"}
            self._emit_debug_event("gcastarter.gameplay_execution_evidence", {
                "request_id": history_record.get("request_id"),
                "script_origin_request_id": history_record.get("script_origin_request_id"),
                "recommendation_request_id": history_record.get("recommendation_request_id"),
                "applicability_request_id": history_record.get("applicability_request_id"),
                "recommendation_source_observation_id": (
                    self._strategic_request_sources.get(
                        str(history_record.get("request_id") or ""), {}).get(
                            "source_observation_id")),
                "recommendation_source_timestamp_s": (
                    self._strategic_request_sources.get(
                        str(history_record.get("request_id") or ""), {}).get(
                            "source_timestamp_s")),
                "recommendation_screenshot_observation_ids": (
                    self._strategic_request_sources.get(
                        str(history_record.get("request_id") or ""), {}).get(
                            "screenshot_observation_ids", [])),
                "execution_observation_id": getattr(observation,
                    "observation_id", None),
                "context_generation": int(getattr(self, "_score_context_generation", 0)),
                "script_id": script_id,
                "execution_id": history_record.get("script_execution_id"),
                "script_execution_id": history_record.get("script_execution_id"),
                "source": history_record.get("source"),
                "execution_kind": ("lifecycle_recovery" if history_record.get("source") ==
                    "gcastarter_lifecycle_script" else "gameplay"),
                "script_provenance": (getattr(self, "_script_provenance", {}) or {}).get(
                    script_id, "lifecycle_recovery" if history_record.get("source") ==
                        "gcastarter_lifecycle_script" else None),
                "physical_execution_status": physical_status,
                "physical_execution_verified": history_record.get(
                    "physical_execution_verified"),
                "physical_execution_record": history_record.get("execution_record"),
                "visual_pixel_change": history_record.get("visual_response"),
                "before_observation_id": history_record.get("before_observation_id"),
                "after_observation_id": history_record.get("after_observation_id"),
                "step_index": step_index,
                "required_step_count": required_steps,
                "invocation_terminal": terminal,
                "invocation_status": invocation_state if terminal else None,
                "invocation_state": invocation_state,
                "verified": bool(history_record.get("physical_execution_verified")),
                "source_observation_id": history_record.get("after_observation_id"),
                "source_timestamp_s": now})
        if not getattr(self, "cpu_only", False):
            strategic_result_ready = (getattr(self, "_strategic_completed", None) is not None or
                bool(getattr(self, "_strategic_completed_queue", ())))
            self._harvest_strategic_response(observation)
            if strategic_result_ready:
                self._strategic_response_processed.set()
            if not native_execution_pending:
                request_to_yield = getattr(self, "_strategic_batch_yield_request_id", None)
                if request_to_yield is not None:
                    self._preserve_active_script_for_strategic_batch(request_to_yield)
            self._publish_strategic_scheduler_snapshot(observation,
                active_gameplay=bool(active_gameplay or not lifecycle_handled))
        self._observe_behaviour(observation, bytes(image), previous, physical,
                                bool(active_gameplay or not lifecycle_handled))
        action_id = None
        if lifecycle_handled:
            if native_execution_pending and previous is not None:
                self._previous_script = previous
                source = str(previous.get("source") or "gcastarter_lifecycle_wait")
                request_id = previous.get("request_id")
            else:
                source = ("gcastarter_lifecycle_script" if self._previous_script is not None
                          else "gcastarter_lifecycle_wait")
                request_id = None
        elif native_execution_pending:
            source = (str(previous.get("source")) if previous is not None else
                self._active_script_source if self._active_script is not None else
                "gcastarter_cpu_script")
            request_id = (previous.get("request_id") if previous is not None else
                self._active_script_request_id)
            chosen = None
            self._previous_script = previous
        else:
            source = self._active_script_source if self._active_script is not None else "gcastarter_cpu_script"
            request_id = self._active_script_request_id if self._active_script is not None else None
            if (self._active_script is not None and
                    not self._script_is_applicable(
                        str(self._active_script.get("script_id") or ""), now,
                        self._active_script_request_id, now_monotonic=time.monotonic())):
                stale_script_id = str(self._active_script.get("script_id") or "")
                if getattr(self, "_trace_writer", None) is not None:
                    self._trace_writer.emit("gcastarter.spatial_recommendation_expired", {
                        "script_id": stale_script_id,
                        "request_id": self._active_script_request_id,
                        "source_timestamp_s": getattr(self, "_strategic_request_sources", {}).get(
                            str(self._active_script_request_id or ""), {}).get(
                                "source_timestamp_s"),
                        "reason": "script target is no longer applicable before next chunk"},
                        elapsed_s=now, correlations={"observation_id": getattr(
                            observation, "observation_id", None), **({"request_id":
                                self._active_script_request_id} if self._active_script_request_id else {})},
                        critical=False)
                # The previous native chunk has terminated before this branch.
                # Drop only the remaining spatial script, then let ordinary CPU
                # selection choose from the current observation.
                self._active_script = None
                self._active_script_step = 0
                self._active_script_execution_id = None
                self._active_script_request_id = None
                self._previous_script = None
                self.explorer.arm = None
                source = "gcastarter_cpu_script"
                request_id = None
            if self._active_script is None:
                self._active_script_selection_details = {}
                recommended_ids = set(list(self._script_queue))
                stale_spatial_arms = self._stale_spatial_recommendation_arms(
                    now, now_monotonic=time.monotonic())
                applicable_recommendations = [script_id for script_id in recommended_ids
                    if ("script", script_id) not in stale_spatial_arms]
                if len(applicable_recommendations) != len(recommended_ids):
                    self._script_queue.replace(applicable_recommendations)
                    self._previous_recommended_script_ids = list(applicable_recommendations)
                    recommended_ids = set(applicable_recommendations)
                    # Recompute after removing expired recommendation influence:
                    # intrinsic CPU applicability is independent of the queue.
                    stale_spatial_arms = self._stale_spatial_recommendation_arms(
                        now, now_monotonic=time.monotonic())
                if explorer_observed:
                    self._update_cpu_strategic_context()
                    set_context = getattr(self.explorer, "set_context", None)
                    if callable(set_context):
                        set_context(getattr(self, "_score_context_generation", None))
                    set_signatures = getattr(self.explorer, "set_action_signatures", None)
                    library_scripts = getattr(getattr(self, "_script_library", None),
                        "scripts", {})
                    if callable(set_signatures):
                        set_signatures({arm: self._cpu_failure_action_signature(arm[1])
                            for arm in getattr(self.explorer, "arms", ())
                            if isinstance(arm, tuple) and len(arm) > 1 and
                                arm[0] == "script" and arm[1] in library_scripts})
                    selected_details = {}
                    selected_script = None
                    selected_id = ""
                    failed_selection_arms = set(stale_spatial_arms)
                    cpu_action = None
                    settling_behaviour = self.behaviour.settling
                    pending_initial_ids = set(getattr(self,
                        "_pending_initial_script_ids", set()))
                    applicable_initial_arms = []
                    for script_id in pending_initial_ids:
                        arm = ("script", script_id)
                        if (arm in getattr(self.explorer, "arms", ()) and
                                arm not in failed_selection_arms and
                                self._script_is_applicable(script_id, now,
                                    now_monotonic=time.monotonic())):
                            applicable_initial_arms.append(arm)
                    max_selection_attempts = max(1, len(getattr(self.explorer, "arms", ())) + 1)
                    for _attempt in range(0 if settling_behaviour else max_selection_attempts):
                        selection_kwargs = {
                            "recommended_arms": [("script", script_id)
                                for script_id in recommended_ids
                                if ("script", script_id) not in failed_selection_arms],
                            "excluded_arms": failed_selection_arms}
                        try:
                            parameters = inspect.signature(
                                self.explorer.select_action).parameters.values()
                            supports_priority = any(parameter.name == "priority_arms" or
                                parameter.kind == inspect.Parameter.VAR_KEYWORD
                                for parameter in parameters)
                            supports_generation = any(
                                parameter.name == "recommendation_generation" or
                                parameter.kind == inspect.Parameter.VAR_KEYWORD
                                for parameter in parameters)
                        except (TypeError, ValueError):
                            supports_priority = False
                            supports_generation = False
                        if supports_priority:
                            selection_kwargs["priority_arms"] = applicable_initial_arms
                        if supports_generation:
                            selection_kwargs["recommendation_generation"] = getattr(
                                self, "_strategic_recommendation_generation", 0)
                        raw_action = self.explorer.select_action(**selection_kwargs)
                        if self._guided_variant is not None:
                            variant_arm = ("script", self._guided_variant["script_id"])
                            if variant_arm not in failed_selection_arms:
                                selected_script = self._guided_variant
                                selected_id = selected_script["script_id"]
                                selected_details = {"mechanism": "v4_behaviour",
                                    "base_arm": self.explorer.arm}
                                break
                        cpu_action = self._cpu_action(raw_action) if raw_action else None
                        selected_details = dict(getattr(self.explorer,
                            "_last_selection_details", {}) or {})
                        if not cpu_action:
                            break
                        selected_id = (str(cpu_action.get("script_id") or "")
                            if cpu_action.get("action") == "script_ref" else "")
                        if selected_id and self._script_library is not None:
                            selected_script = self._script_library.scripts.get(selected_id)
                            if (selected_script is not None and
                                    selected_id not in self._lifecycle_script_ids and
                                    not self._script_uses_declared_lifecycle_key(selected_script) and
                                    self._script_is_applicable(selected_id, now,
                                        now_monotonic=time.monotonic())):
                                break
                            failed_arm = ("script", selected_id)
                        else:
                            failed_arm = getattr(self.explorer, "arm", None)
                            generated_id = f"cpu-action-{uuid.uuid4().hex[:12]}"
                            try:
                                keys = set(str(key) for key in cpu_action.get("keys", ()) or ())
                                if cpu_action.get("key") is not None:
                                    keys.add(str(cpu_action["key"]))
                                context = getattr(self, "_context", None)
                                game = getattr(context, "game", None)
                                player = getattr(game, "player", None)
                                controls = getattr(player, "controls", None)
                                allowed = set(getattr(controls, "allowed_keys", ()) or ())
                                if not allowed:
                                    allowed = set(getattr(self._script_library,
                                        "allowed_keys", ()) or ())
                                if allowed and any(key not in allowed for key in keys):
                                    raise ValueError("CPU candidate uses unsupported keys")
                                candidate = action_to_script(cpu_action,
                                    script_id=generated_id, viewport=self._viewport)
                                if (not isinstance(candidate, Mapping) or
                                        self._script_library is None or
                                        self._script_uses_declared_lifecycle_key(candidate)):
                                    raise ValueError("CPU candidate is not gameplay-applicable")
                                selected_script = self._script_library.register_cpu_script(candidate)
                                selected_id = selected_script["script_id"]
                                provenance = getattr(self, "_script_provenance", None)
                                if not isinstance(provenance, dict):
                                    provenance = self._script_provenance = {}
                                provenance[selected_id] = "cpu_generated"
                                break
                            except (TypeError, ValueError):
                                selected_script = None
                                selected_id = ""
                        if not isinstance(failed_arm, tuple) or failed_arm in failed_selection_arms:
                            break
                        failed_selection_arms.add(failed_arm)
                        if selected_id in recommended_ids:
                            self._script_queue.replace([item for item in self._script_queue
                                if item != selected_id])
                            recommended_ids.discard(selected_id)
                    if selected_script is not None:
                        if selected_id in pending_initial_ids:
                            pending_initial_ids.discard(selected_id)
                            self._pending_initial_script_ids = pending_initial_ids
                        cpu_action = {"action": "script_ref", "script_id": selected_id}
                    else:
                        cpu_action = None
                else:
                    # Compatibility for small legacy test doubles and custom
                    # explorers that still expose only the combined step API.
                    cpu_action = self._cpu_action(self.explorer.step(cpu_observation,
                        reward_eligible=reward_eligible))
                    selected_details = {}
                    selected_id = (str(cpu_action.get("script_id") or "")
                        if cpu_action and cpu_action.get("action") == "script_ref" else "")
                    selected_script = (self._script_library.scripts.get(selected_id)
                        if selected_id and self._script_library is not None else None)
                    if cpu_action and not selected_id:
                        try:
                            candidate = action_to_script(cpu_action,
                                script_id=f"cpu-action-{uuid.uuid4().hex[:12]}",
                                viewport=self._viewport)
                            if (isinstance(candidate, Mapping) and self._script_library is not None and
                                    not self._script_uses_declared_lifecycle_key(candidate)):
                                selected_script = self._script_library.register_cpu_script(candidate)
                                selected_id = selected_script["script_id"]
                        except (TypeError, ValueError):
                            selected_script = None
                was_recommended = selected_id in recommended_ids
                recommendation_influence = selected_details.get(
                    "strategic_recommendation_influence")
                if recommendation_influence is None:
                    recommendation_influence = was_recommended
                if selected_script is not None:
                    self._active_script = selected_script
                    self._active_script_step = 0
                    self._active_script_execution_id = uuid.uuid4().hex
                    fps_now = float(info.get("fps") or 20)
                    self._set_active_step_duration(self._active_script["steps"][0]["duration_ms"], fps_now)
                    provenance = (getattr(self, "_script_provenance", {}) or {}).get(
                        selected_id, "cpu_generated")
                    origin_request_id = (getattr(self, "_script_origin_request_ids", {}) or {}).get(
                        selected_id)
                    recommendation_request_id = (
                        getattr(self, "_script_recommendation_request_ids", {}) or {}).get(
                            selected_id) if recommendation_influence else None
                    applicability_request_id = (
                        getattr(self, "_script_applicability_request_ids", {}) or {}).get(
                            selected_id)
                    request_id = (recommendation_request_id if recommendation_influence else
                        origin_request_id if provenance == "strategic_llm" else None)
                    source = ("gcastarter_strategic_script" if
                        provenance == "strategic_llm" or recommendation_influence
                        else "gcastarter_cpu_script")
                    self._active_script_source = source
                    self._active_script_request_id = (request_id if source ==
                        "gcastarter_strategic_script" else None)
                    self._active_script_selection_details = {
                        "mechanism": selected_details.get("mechanism", "cpu_selection"),
                        "strategic_recommendation_influence": bool(recommendation_influence),
                        "recommended_candidate_count": selected_details.get(
                            "recommended_candidate_count", len(recommended_ids)),
                        "learned_mean_reward": selected_details.get("learned_mean_reward"),
                        "execution_count": selected_details.get("execution_count"),
                        "reward_update_count": selected_details.get("reward_update_count"),
                        "ucb_exploration_bonus": selected_details.get(
                            "ucb_exploration_bonus"),
                        "visual_exploration_bonus": selected_details.get(
                            "visual_exploration_bonus"),
                        "strategic_recommendation_bonus": selected_details.get(
                            "strategic_recommendation_bonus"),
                        "objective_relevance": selected_details.get(
                            "objective_relevance"),
                        "strategic_objective_bonus": selected_details.get(
                            "strategic_objective_bonus"),
                        "selection_value": selected_details.get("selection_value"),
                        "script_origin_request_id": origin_request_id,
                        "recommendation_request_id": recommendation_request_id,
                        "applicability_request_id": applicability_request_id,
                    }
                    if was_recommended:
                        self._script_queue.replace([item for item in self._script_queue
                            if item != selected_id])
                        self._previous_recommended_script_ids = list(self._script_queue)
            if self._active_script is not None:
                source = self._active_script_source
                request_id = self._active_script_request_id
                script_id = self._active_script["script_id"]
                arm = ("script", script_id)
                strategic_candidate = (getattr(self, "_script_provenance", {}).get(
                    script_id) == "strategic_llm")
                currently_queued = script_id in {str(value) for value in
                    getattr(self, "_script_queue", ()) or ()}
                if (arm not in self.explorer.arms and
                        script_id not in self._lifecycle_script_ids and
                        (not strategic_candidate or currently_queued)):
                    self.explorer.arms.append(arm)
                record_attempt = getattr(self.explorer, "record_execution_attempt", None)
                if callable(record_attempt):
                    record_attempt(self._active_script_execution_id, arm)
                self.explorer.arm = arm
                canonical_step = dict(self._active_script["steps"][self._active_script_step])
                if self._active_step_remaining_frames <= 0 and not canonical_step.get("wheel"):
                    self._active_script = None
                    self._active_script_step = 0
                    self._active_script_execution_id = None
                    self._previous_script = None
                    chosen = None
                    action_id = None
                    self.explorer.arm = None
                else:
                    step_final_chunk = bool(canonical_step.get("wheel")) or \
                        self._active_step_remaining_frames <= quantize_duration_frames(
                            198, self._active_step_fps)
                    script_final_chunk = (step_final_chunk and
                        self._active_script_step == len(self._active_script["steps"]) - 1)
                    verification_previous = {"script_id": script_id,
                        "script_execution_id": self._active_script_execution_id,
                        "step_index": self._active_script_step, "step": canonical_step,
                        "step_duration_ms": canonical_step.get("duration_ms", 0),
                        "frame_duration_ms": 1000.0 / max(1.0, self._active_step_fps),
                        "viewport": self._viewport}
                    accumulator = self._verification_accumulator(verification_previous)
                    existing_record = accumulator.record()
                    verified_before_frames = self._verified_step_progress_frames(
                        existing_record, canonical_step, self._active_step_fps)
                    chosen, dispatched_frames = self._script_action_chunk(self._active_script,
                        self._active_script_step, self._active_step_remaining_frames,
                        fps=self._active_step_fps, final_chunk=script_final_chunk)
                    if self._active_script_step == 0 and verified_before_frames == 0:
                        self._guided_dispatch(chosen, canonical_step)
                    self._previous_script = {"t": now, "script_id": script_id,
                        "score_context_generation": int(getattr(
                            self, "_score_context_generation", 0)),
                        "step_index": self._active_script_step,
                        "dispatched_frames": dispatched_frames,
                        "dispatched_ms": round(dispatched_frames * 1000.0 /
                            self._active_step_fps),
                        "step": canonical_step, "step_duration_ms": canonical_step.get("duration_ms", 0),
                        "final_chunk": step_final_chunk, "script_final_chunk": script_final_chunk,
                        "verified_before_frames": verified_before_frames,
                        "viewport": self._viewport,
                        "frame_duration_ms": 1000.0 / max(1.0, self._active_step_fps),
                        "idle_step": not (self._active_script["steps"][self._active_script_step].get("keys") or
                            self._active_script["steps"][self._active_script_step].get("mouse_buttons") or
                            self._active_script["steps"][self._active_script_step].get("wheel") or
                            self._active_script["steps"][self._active_script_step].get("mouse_position") is not None),
                        "source": source, "request_id": request_id,
                        "script_origin_request_id": getattr(self,
                            "_active_script_selection_details", {}).get(
                                "script_origin_request_id"),
                        "recommendation_request_id": getattr(self,
                            "_active_script_selection_details", {}).get(
                                "recommendation_request_id"),
                        "applicability_request_id": getattr(self,
                            "_active_script_selection_details", {}).get(
                                "applicability_request_id"),
                        "script_execution_id": self._active_script_execution_id,
                        "before_observation_id": getattr(observation, "observation_id", None)}
            else:
                self.explorer.arm = None
                chosen = None
            action_id = self._debug_selected_action(observation, chosen, source,
                "strategic_priority_queue" if source == "gcastarter_strategic_script"
                else "notebook_script_explorer", request_id=request_id)
        if lifecycle_handled:
            action_id = self._debug_selected_action(observation, chosen, source,
                "visual_title_screen_lifecycle_recovery")
        self._last_action_source = (source if chosen is not None else
            previous.get("source") if native_execution_pending and previous is not None else None)
        self._last_trace = {"gcastarter_selected_source": source,
            "gcastarter_script_queue_depth": len(list(self._script_queue)),
            "gcastarter_lifecycle_state": self._lifecycle_state,
            "gcastarter_lifecycle_owner": "cpu"}
        if getattr(self, "_trace_writer", None) is not None:
            script_steps = (self._active_script.get("steps", [])
                            if self._active_script is not None else [])
            identity_steps = [{**step, "keys": sorted(step.get("keys", [])),
                "mouse_buttons": sorted(step.get("mouse_buttons", []))}
                for step in script_steps]
            self._trace_writer.emit("gcastarter.script_arbitration", {
                "selected_source": source if chosen is not None else "none",
                "execution_kind": ("lifecycle_recovery" if source ==
                    "gcastarter_lifecycle_script" else "gameplay"),
                "script_provenance": (getattr(self, "_script_provenance", {}) or {}).get(
                    self._active_script.get("script_id") if self._active_script else "",
                    "cpu_generated"),
                "cpu_selection_mechanism": getattr(self,
                    "_active_script_selection_details", {}).get("mechanism"),
                "strategic_recommendation_influence": bool(getattr(self,
                    "_active_script_selection_details", {}).get(
                        "strategic_recommendation_influence", False)),
                "strategic_recommendation_candidate_count": getattr(self,
                    "_active_script_selection_details", {}).get(
                        "recommended_candidate_count", 0),
                "learned_mean_reward": getattr(self,
                    "_active_script_selection_details", {}).get("learned_mean_reward"),
                "execution_count": getattr(self,
                    "_active_script_selection_details", {}).get("execution_count"),
                "reward_update_count": getattr(self,
                    "_active_script_selection_details", {}).get("reward_update_count"),
                "ucb_exploration_bonus": getattr(self,
                    "_active_script_selection_details", {}).get("ucb_exploration_bonus"),
                "visual_exploration_bonus": getattr(self,
                    "_active_script_selection_details", {}).get("visual_exploration_bonus"),
                "strategic_recommendation_bonus": getattr(self,
                    "_active_script_selection_details", {}).get(
                        "strategic_recommendation_bonus"),
                "selection_value": getattr(self,
                    "_active_script_selection_details", {}).get("selection_value"),
                "selected_script_id": (self._previous_script.get("script_id")
                    if self._previous_script else None),
                "script_origin_request_id": getattr(self,
                    "_active_script_selection_details", {}).get("script_origin_request_id"),
                "recommendation_request_id": getattr(self,
                    "_active_script_selection_details", {}).get("recommendation_request_id"),
                "applicability_request_id": getattr(self,
                    "_active_script_selection_details", {}).get("applicability_request_id"),
                "script_id": self._previous_script.get("script_id") if self._previous_script else None,
                "script_identity": (hashlib.sha256(json.dumps(
                    identity_steps, sort_keys=True,
                    separators=(",", ":")).encode("utf-8")).hexdigest()
                    if self._active_script is not None else None),
                "step_index": (self._previous_script.get("step_index")
                    if self._previous_script else None),
                "dispatched_ms": (self._previous_script.get("dispatched_ms")
                    if self._previous_script else None),
                "step_duration_ms": (self._previous_script.get("step_duration_ms")
                    if self._previous_script else None),
                "requested_inputs": ({"keys": self._previous_script["step"].get("keys", []),
                    "mouse_buttons": self._previous_script["step"].get("mouse_buttons", []),
                    "mouse_position": self._previous_script["step"].get("mouse_position"),
                    "wheel": self._previous_script["step"].get("wheel", 0)}
                    if self._previous_script else None),
                "script_step_final_chunk": (self._previous_script.get("final_chunk")
                    if self._previous_script else None),
                "step_count": len(self._active_script.get("steps", []))
                    if self._active_script is not None else None,
                "frame_duration_ms": (self._previous_script.get("frame_duration_ms")
                    if self._previous_script else None),
                "viewport_width": (self._previous_script.get("viewport", (None, None))[0]
                    if self._previous_script and isinstance(self._previous_script.get("viewport"),
                        (tuple, list)) and len(self._previous_script.get("viewport")) == 2
                    else None),
                "viewport_height": (self._previous_script.get("viewport", (None, None))[1]
                    if self._previous_script and isinstance(self._previous_script.get("viewport"),
                        (tuple, list)) and len(self._previous_script.get("viewport")) == 2
                    else None),
                "request_id": (self._previous_script.get("request_id")
                    if self._previous_script else None),
                "recommendation_source_observation_id": (
                    self._strategic_request_sources.get(str(
                        self._previous_script.get("request_id") or ""), {}).get(
                            "source_observation_id") if self._previous_script else None),
                "recommendation_source_timestamp_s": (
                    self._strategic_request_sources.get(str(
                        self._previous_script.get("request_id") or ""), {}).get(
                            "source_timestamp_s") if self._previous_script else None),
                "recommendation_screenshot_observation_ids": (
                    self._strategic_request_sources.get(str(
                        self._previous_script.get("request_id") or ""), {}).get(
                            "screenshot_observation_ids", []) if self._previous_script else []),
                "execution_observation_id": observation.observation_id,
                "spatial_recommendation": bool(self._previous_script and
                    self._previous_script.get("step", {}).get("mouse_position") is not None),
                "script_execution_id": (self._previous_script.get("script_execution_id")
                    if self._previous_script else None),
                "queue_depth": len(list(self._script_queue)),
                "lifecycle_state": self._lifecycle_state,
                "lifecycle_owner": "cpu",
                "viewport_width": self._viewport[0], "viewport_height": self._viewport[1],
                "observation_id": observation.observation_id}, elapsed_s=now,
                correlations={"observation_id": observation.observation_id,
                    **({"request_id": self._previous_script["request_id"]}
                       if self._previous_script and self._previous_script.get("request_id") else {})},
                critical=False)
        if getattr(self, "debug_dump_writer", None) is not None:
            cpu_pct = max(0.0, (time.process_time() - callback_cpu_started) /
                max(1e-9, time.monotonic() - callback_started) * 100.0)
            self._emit_performance_measurement("P12", cpu_pct,
                observation_id=getattr(observation, "observation_id", None),
                elapsed_s=float(observation.t), extra={"process_role": "agent_process"})
            self._emit_performance_measurement("P06",
                time.monotonic() - callback_started,
                observation_id=getattr(observation, "observation_id", None),
                elapsed_s=float(observation.t))
            dump_writer = self.debug_dump_writer
            stats = dump_writer.performance_stats()
            self._emit_performance_measurement("P08", stats["queue_backlog"],
                observation_id=getattr(observation, "observation_id", None),
                elapsed_s=float(observation.t),
                extra={"processing_duration_s": stats["processing_duration_s"]})
        return SimpleNamespace(controller_id="gcastarter_cpu",
            decision=Decision(plan=ActionPlan(actions=[chosen] if chosen is not None else []),
                note=source, provider_metadata={
                    **({"gcastarter_debug_action_id": action_id} if action_id else {}),
                    **({"script_id": self._previous_script["script_id"],
                        "script_execution_id": self._previous_script["script_execution_id"],
                        "script_step_index": self._previous_script["step_index"],
                        "script_request_id": self._previous_script.get("request_id")}
                       if self._previous_script else {})}))

