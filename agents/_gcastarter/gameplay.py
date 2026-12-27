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
from agents._gcastarter.strategic_scripts import (
    MAX_GAMEPLAY_PLAN_WORDS, STRATEGIC_RESPONSE_SCHEMA, ScriptLibrary, ScriptPriorityQueue,
    action_to_script, cpu_arm_to_script, is_complete_gameplay_plan,
    format_execution_history, extract_execution_history_text, limit_findings_words,
    _limit_findings_preserving_spatial_records, merge_objective_indicators,
    script_step_to_action, select_strategic_script_catalogue, strategic_response_schema,
    retain_gameplay_plan, script_has_spatial_target, validate_recovery_action,
    format_strategic_prompt_evidence,
)
from agents._gcastarter.episode_memory import (
    apply_memory_updates, apply_memory_updates_compacted,
    expire_spatial_memory, format_episode_memory, validate_spatial_identity_updates,
    format_episode_memory_budget,
    legacy_findings_updates,
)
from agents._gcastarter.strategic_memory import (
    DEFAULT_MEMORY_PATH, load_memory)
from agents._gcastarter.strategic_images import prepare_strategic_screenshot
from agents._gcastarter.visuals import grayscale_thumbnail as _gray
from agents.runtime_quantization import quantize_duration_frames
from agents._gcastarter.start_restart import (StartRestart, StartRestartEvaluationMonitor,
    LifecycleRecognition, RecoveryStatus, _recovery_target_matches)
from agents._gcastarter.observation_tools import (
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
    from agents._gcastarter.execution_verification import verify_script_step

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

    def _strategic_text_context_for_request(self, observation) -> list[dict[str, str]]:
        """Return text-only episode context for the Strata Chat Completions request."""
        client = getattr(self, "client", None)
        if not getattr(client, "supports_episode_text_context", False):
            return []
        context = getattr(self, "_context", None)
        game = getattr(context, "game", None)
        episode_id = str(getattr(observation, "episode_id", None) or
            getattr(context, "episode_id", None) or
            f"{getattr(game, 'game_id', 'game')}:{getattr(self, '_strategic_context_generation', 0)}")
        if getattr(self, "_strategic_text_context_episode_id", None) != episode_id:
            self._strategic_text_context_episode_id = episode_id
            self._strategic_text_context_messages = []
        messages = [dict(row) for row in getattr(
            self, "_strategic_text_context_messages", ()) if isinstance(row, Mapping)]
        if messages:
            return messages

        player = getattr(game, "player", None)
        player_context = getattr(player, "context", None)
        controls = getattr(player, "controls", None)
        game_name = str(getattr(game, "game_name", None) or
            getattr(game, "game_id", None) or getattr(game, "title", None) or "the game")
        rules = str(getattr(game, "game_rules", None) or
            getattr(game, "description", None) or "")
        control_text = str(getattr(player_context, "control_notes", "") or "")
        control_spec = {"allowed_keys": list(getattr(controls, "allowed_keys", ()) or
                getattr(self, "_allowed_keys", ())),
            "lifecycle_keys": list(getattr(controls, "lifecycle_keys", ()) or ()),
            "start_keys": list(getattr(controls, "start_keys", ()) or ()),
            "restart_keys": list(getattr(controls, "restart_keys", ()) or ()),
            "allow_clicks": bool(getattr(controls, "allow_clicks",
                getattr(self, "_allow_mouse", True)))}
        local_memory = format_episode_memory(getattr(self, "_episode_memory", ()),
            include_metadata=False)
        transferable = load_memory(getattr(self, "_strategic_memory_path", DEFAULT_MEMORY_PATH))
        bootstrap = ("Episode setup and existing strategic memory.\n"
            f"Game: {game_name}\nRules: {rules}\nControls: {control_text}\n"
            f"Control specification: {json.dumps(control_spec, ensure_ascii=False, separators=(',', ':'))}\n"
            f"Episode memory: {local_memory}\n"
            f"Transferable strategic memory: {transferable or 'None recorded.'}")
        messages = [{"role": "user", "content": bootstrap}]
        self._strategic_text_context_messages = [dict(row) for row in messages]
        return messages

    def _commit_strategic_text_context(self, submission, parsed_response) -> None:
        """Append one accepted text-only turn; screenshot bytes never enter history."""
        if not getattr(getattr(self, "client", None), "supports_episode_text_context", False):
            return
        prior = submission.get("text_context_messages", ())
        messages = [{"role": row["role"], "content": row["content"]}
            for row in prior if isinstance(row, Mapping) and
            row.get("role") in {"user", "assistant"} and isinstance(row.get("content"), str)]
        prompt = submission.get("prompt")
        if not isinstance(prompt, str):
            return
        try:
            response_text = json.dumps(parsed_response, ensure_ascii=False,
                separators=(",", ":"), default=str)
        except (TypeError, ValueError):
            return
        messages.extend(({"role": "user", "content": prompt},
            {"role": "assistant", "content": response_text}))
        self._strategic_text_context_messages = messages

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
        from agents._gcastarter.start_restart import _ocr_cache_matches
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

    def _receive_score_result(self, score: float | int | None,
                                 source: Any) -> None:
        source_id = getattr(source, "observation_id", None)
        if not source_id:
            return
        with self._score_source_lock:
            source_context = self._score_source_generations.pop(str(source_id), None)
            execution_snapshot = getattr(self,
                "_score_source_execution_snapshots", {}).pop(str(source_id), ())
        if source_context is not None:
            provenance = (getattr(source, "recognition", None),
                tuple(getattr(source, "regions", ()) or ()),
                tuple(getattr(source, "objective_indicators", ()) or ()),
                getattr(source, "image_size", None))
            row = (int(source_context), score, getattr(source, "timestamp_s", None),
                str(source_id))
            self._pending_score_results.put(row + provenance + (execution_snapshot,))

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

    def _process_accepted_strategic_measurements(self, observation: Any) -> None:
        """Apply accepted V6 readings at response harvest, not a later tick."""
        now = float(getattr(observation, "t", 0.0))
        readings = GcaStarterGameplayMixin._collect_score_readings(self, now)
        changes = GcaStarterGameplayMixin._collect_indicator_changes(self, now)
        if not readings and not changes:
            return
        image = getattr(observation, "image_bytes", None)
        if image is None and getattr(observation, "screenshot_path", None):
            try:
                image = Path(observation.screenshot_path).read_bytes()
            except OSError:
                image = b""
        cpu_observation = SimpleNamespace(image=image or b"", elapsed_s=now,
            info=dict(getattr(observation, "public_info", {}) or {}),
            last_action=getattr(observation, "previous_result", {}) or {},
            observation_id=getattr(observation, "observation_id", None))
        GcaStarterGameplayMixin._observe_explorer(self, cpu_observation, None,
            False, readings, changes)

    def _receive_indicator_result(self, health: Any, source: Any) -> None:
        source_id = getattr(source, "observation_id", None)
        measurements = getattr(health, "measurements", None)
        if not source_id or not isinstance(measurements, Mapping):
            return
        with self._score_source_lock:
            generation = self._indicator_source_generations.pop(str(source_id), None)
            execution_snapshot = getattr(self,
                "_indicator_source_execution_snapshots", {}).pop(str(source_id), ())
            definitions = getattr(self, "_indicator_source_definitions", {}).pop(
                str(source_id), None)
        if generation is not None:
            self._pending_indicator_results.put((int(generation),
                list(measurements.get("indicators", ()) or ()),
                getattr(source, "timestamp_s", None), str(source_id),
                list(definitions or ()), execution_snapshot))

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

    def _receive_gameplay_text_result(self, text_regions: Any, source: Any) -> None:
        source_id = getattr(source, "observation_id", None)
        measurements = getattr(text_regions, "measurements", None)
        if not source_id or not isinstance(measurements, Mapping):
            return
        with self._score_source_lock:
            generation = self._gameplay_text_source_generations.pop(str(source_id), None)
        if generation is not None:
            regions = [dict(row) for row in measurements.get("regions", ()) or ()
                if isinstance(row, Mapping) and str(row.get("text") or "").strip()]
            pending = getattr(self, "_pending_gameplay_text_results", None)
            if pending is None:
                pending = self._pending_gameplay_text_results = queue.SimpleQueue()
            pending.put((int(generation), regions,
                getattr(source, "timestamp_s", None), str(source_id)))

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

    def _record_failure_assessments(self, assessments: Any, *, request_id: str,
            request_source_observation_id: str | None, response_timestamp_s: float) -> list[dict[str, Any]]:
        """Accept only LLM failure quotes and executions grounded in supplied OCR records."""
        if getattr(self, "debug_dump_writer", None) is None or not isinstance(assessments, list):
            return []
        records = {str(row.get("source_observation_id")): row
            for row in getattr(self, "_gameplay_text_observations", ())}
        accepted = []
        for item in assessments:
            if not isinstance(item, Mapping):
                continue
            source_id = str(item.get("source_observation_id") or "")
            record = records.get(source_id)
            quoted = " ".join(str(item.get("failure_message") or "").split())
            if not record or not quoted:
                continue
            matched_region = next((region for region in record.get("regions", ())
                if quoted.casefold() in " ".join(
                    str(region.get("text") or "").split()).casefold()), None)
            original = str(matched_region.get("text") or "") if matched_region else None
            relevance = str(item.get("script_relevance") or "uncertain")
            if original is None or relevance not in {"relevant", "unrelated", "uncertain"}:
                continue
            candidate_executions = {str(row.get("execution_id")): row for row in
                record.get("executions", ()) if row.get("execution_id")}
            requested_ids = item.get("associated_execution_ids", [])
            if not isinstance(requested_ids, list):
                requested_ids = []
            associated = [dict(candidate_executions[value]) for value in requested_ids
                if isinstance(value, str) and value in candidate_executions]
            target_coordinates = []
            for execution in associated:
                inputs = execution.get("requested_inputs")
                position = inputs.get("mouse_position") if isinstance(inputs, Mapping) else None
                if isinstance(position, (list, tuple)) and len(position) == 2:
                    target_coordinates.append({"execution_id": execution.get("execution_id"),
                        "coordinates": list(position), "coordinate_space": "normalized"})
            key = (source_id, quoted.casefold(), tuple(sorted(
                str(row.get("execution_id")) for row in associated)))
            if key in self._failure_assessment_keys:
                continue
            self._failure_assessment_keys.add(key)
            payload = {"request_id": request_id,
                "request_source_observation_id": request_source_observation_id,
                "source_observation_id": source_id,
                "source_timestamp_s": record.get("source_timestamp_s"),
                "response_timestamp_s": float(response_timestamp_s),
                "original_ocr_text": original, "identified_failure_message": quoted,
                "script_relevance": relevance,
                "relevance_assessment": str(item.get("relevance_assessment") or "")[:500],
                "associated_executions": associated,
                "target_coordinates": target_coordinates}
            self._emit_debug_event("gcastarter.gameplay_failure_assessment", payload)
            getattr(self, "_debug_failure_assessments", deque(maxlen=128)).append(payload)
            accepted.append(payload)
        return accepted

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

    def _previous_cpu_action_confirmed(self, observation) -> bool:
        """Whether the preceding visual interval followed an executed explorer action."""
        if getattr(self, "_last_action_source", None) not in {
                "gcastarter_cpu",
                "gcastarter_repetition_cpu_fallback", "gcastarter_cpu_script",
                "gcastarter_strategic_script"}:
            return False
        previous = getattr(self, "_previous_script", None)
        if not isinstance(previous, Mapping):
            return False
        return self._verified_record_for_previous(observation, previous)["status"] == "completed"

    def _verification_accumulator(self, previous: Mapping[str, Any]):
        from agents._gcastarter.execution_verification import ScriptStepEvidenceAccumulator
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

    def _prune_strategic_request_metadata(self) -> int:
        """Drop request provenance that no script, response, or retained evidence uses."""
        sources = getattr(self, "_strategic_request_sources", None)
        origins = getattr(self, "_script_origin_request_ids", None)
        recommendation_origins = getattr(
            self, "_script_recommendation_request_ids", None)
        applicability_origins = getattr(
            self, "_script_applicability_request_ids", None)
        if not isinstance(sources, dict) or not isinstance(origins, dict):
            return 0
        scripts = getattr(getattr(self, "_script_library", None), "scripts", {}) or {}
        queued = set(str(value) for value in getattr(self, "_script_queue", ()))
        for script_id in tuple(origins):
            if script_id not in scripts:
                origins.pop(script_id, None)
        referenced = {str(value) for value in origins.values() if value}
        if isinstance(recommendation_origins, dict):
            for script_id in tuple(recommendation_origins):
                if script_id not in scripts or script_id not in queued:
                    recommendation_origins.pop(script_id, None)
            referenced.update(str(value) for value in recommendation_origins.values() if value)
        if isinstance(applicability_origins, dict):
            for script_id in tuple(applicability_origins):
                if script_id not in scripts:
                    applicability_origins.pop(script_id, None)
            referenced.update(str(value) for value in applicability_origins.values() if value)
        submissions = getattr(self, "_strategic_submissions", {})
        if isinstance(submissions, Mapping):
            referenced.update(str(value) for value in submissions if value)
        current = getattr(self, "_strategic_submission", None)
        if isinstance(current, Mapping) and current.get("request_id"):
            referenced.add(str(current["request_id"]))
        for completed in (getattr(self, "_strategic_completed", None),
                *tuple(getattr(self, "_strategic_completed_queue", ()) or ())):
            if isinstance(completed, tuple) and completed and completed[0]:
                referenced.add(str(completed[0]))
        previous = getattr(self, "_previous_script", None)
        if isinstance(previous, Mapping) and previous.get("request_id"):
            referenced.add(str(previous["request_id"]))
        active_request = getattr(self, "_active_script_request_id", None)
        if active_request:
            referenced.add(str(active_request))
        batch_request = getattr(self, "_strategic_batch_yield_request_id", None)
        if batch_request:
            referenced.add(str(batch_request))
        referenced.update(str(row.get("request_id")) for row in
            getattr(self, "_strategic_history", ()) if isinstance(row, Mapping) and
            row.get("request_id"))
        removed = 0
        for request_id in tuple(sources):
            if str(request_id) not in referenced:
                sources.pop(request_id, None)
                removed += 1
        return removed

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

    @staticmethod
    def _lifecycle_release_chunk() -> dict[str, Any]:
        return {"action": "gamescaling_chunk", "steps": [
            {"keys": [], "buttons": [], "wheel": 0, "duration_ms": 33}
            for _ in range(6)], "release_at_end": False, "gamescaling_native": True}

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

    def _spatial_recommendation_is_stale(self, script_id: str, now: float,
                                         request_id: str | None = None,
                                         now_monotonic: float | None = None) -> bool:
        """Compatibility wrapper for target-specific script applicability."""
        return not self._script_is_applicable(script_id, now, request_id,
            now_monotonic)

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

    def _strategic_system_prompt(self) -> str:
        profile = self._strategic_prompt_profile()
        prompt = str(profile["system_prompt"]).format(
            max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
            max_words=int(getattr(self, "_strategic_max_words", 300)))
        return prompt

    def _strategic_prompt_profile(self) -> dict[str, Any]:
        path = (Path(__file__).parent / "prompt_profiles" /
            f"strategic_scripts_v2_{self.strategic_prompt_variant}.json")
        return json.loads(path.read_text(encoding="utf-8"))

    def _record_strategic_screenshot(self, observation) -> None:
        elapsed = float(observation.t)
        observation_id = str(getattr(observation, "observation_id", ""))
        capture_times = getattr(self, "_strategic_observation_capture_monotonic", None)
        if not isinstance(capture_times, dict):
            capture_times = self._strategic_observation_capture_monotonic = {}
        if observation_id:
            capture_times[observation_id] = time.monotonic()
            if len(capture_times) > 4096:
                for stale_id in list(capture_times)[:len(capture_times) - 4096]:
                    capture_times.pop(stale_id, None)
        screenshot_frequency = float(getattr(self, "_strategic_screenshot_frequency_s",
            STRATEGIC_SCREENSHOT_INTERVAL_S))
        if (self._strategic_screenshots and
                elapsed - self._strategic_screenshots[-1][0] + 1e-9 < screenshot_frequency):
            return
        path = getattr(observation, "screenshot_path", None)
        if path is not None and Path(path).is_file():
            screenshot = Path(path)
        else:
            image = getattr(observation, "image_bytes", None)
            if not isinstance(image, (bytes, bytearray)):
                return
            screenshot = bytes(image)
        self._strategic_screenshots.append((elapsed,
            str(getattr(observation, "observation_id", "")), screenshot))

    def _strategic_prompt(self, now: float, *, snapshot=None, return_request_evidence=False
                          ) -> tuple[str, list[Path], list[dict[str, Any]]]:
        snapshot = snapshot if isinstance(snapshot, Mapping) else {}
        context = self._context
        game = getattr(context, "game", None)
        player = getattr(game, "player", None)
        controls_obj = getattr(player, "controls", None)
        game_name = str(getattr(game, "game_name", None) or getattr(game, "game_id", None) or
                        getattr(game, "title", None) or "the game")
        game_rules = str(getattr(game, "game_rules", None) or getattr(game, "description", "") or "")
        controls = str(getattr(getattr(player, "context", None), "control_notes", "") or "")
        lifecycle_keys = snapshot.get("lifecycle_keys", getattr(self, "_lifecycle_keys", set()))
        if lifecycle_keys:
            lifecycle_text = ", ".join(sorted(str(key) for key in lifecycle_keys))
            controls += (f"\nEngine-declared lifecycle keys: {lifecycle_text}. "
                "The lifecycle controller handles start and restart with these keys. "
                "Do not create scripts that use these keys; lifecycle handling is separate from gameplay.")
        context_window_s = float(getattr(self, "_strategic_interval_s", STRATEGIC_INTERVAL_S))
        window_start = now - context_window_s
        screenshots = sorted(
            ((t, oid, path) for t, oid, path in snapshot.get(
                "screenshots", tuple(self._strategic_screenshots))
             if window_start <= t <= now),
            key=lambda item: item[0])[-max(1, int(getattr(
                self, "_strategic_max_images", 10))):]
        prepared_screenshots = []
        for index, (timestamp, observation_id, source) in enumerate(screenshots):
            if isinstance(source, (bytes, bytearray)):
                path = Path(self._strategic_temp.name) / (
                    f"strategic-{observation_id or index}.jpg")
                path.write_bytes(bytes(source))
                source = path
            prepared_screenshots.append((timestamp, observation_id, Path(source)))
        screenshots = prepared_screenshots
        all_history = [dict(row) for row in snapshot.get(
            "history", tuple(self._strategic_history))]
        history = [row for row in all_history if
            (isinstance(row.get("t"), (int, float)) and float(row["t"]) <= now)
            or (isinstance(row.get("started_at_s"), (int, float)) and
                float(row["started_at_s"]) <= now)]
        objective_changes = [dict(row) for row in snapshot.get("indicator_changes", ())
            if isinstance(row, Mapping) and isinstance(row.get("source_timestamp_s"),
                (int, float)) and float(row["source_timestamp_s"]) <= now]
        objective_changes.extend(dict(row) for row in snapshot.get("score_changes", ())
            if isinstance(row, Mapping) and isinstance(row.get("source_timestamp_s"),
            (int, float)) and float(row["source_timestamp_s"]) <= now)
        # Keep the exact structured history used both in the prompt and in the
        # request trace. Recovery requests intentionally have no gameplay history.
        self._last_strategic_execution_history = [dict(row) for row in history]
        script_library = getattr(self, "_script_library", None)
        library = snapshot.get("script_library",
            script_library.scripts if script_library is not None else {})
        action_history_text = format_execution_history(history,
            script_library=library)
        recently_executed = []
        recent_seen = set()
        for row in reversed(history):
            script_id = str(row.get("script_id") or "")
            if script_id and script_id not in recent_seen:
                recently_executed.append(script_id)
                recent_seen.add(script_id)
        catalogue_library = {script_id: script for script_id, script in library.items()
            if script_id not in snapshot.get("lifecycle_script_ids",
                    getattr(self, "_lifecycle_script_ids", set())) and
            not self._script_uses_declared_lifecycle_key(script)}
        catalogue = select_strategic_script_catalogue(catalogue_library,
            recently_executed_ids=recently_executed,
            recommended_ids=snapshot.get("recommended_script_ids",
                getattr(self, "_previous_recommended_script_ids", ())),
            newly_registered_ids=snapshot.get("newly_registered_script_ids",
                getattr(self, "_newly_registered_script_ids", ())),
            limit=int(getattr(self, "_strategic_max_scripts", 30)))
        objective_indicators = snapshot.get("objective_indicators",
            getattr(self, "_objective_indicators", []))
        objective_indicator_text = "\n".join(json.dumps(row, ensure_ascii=False,
            separators=(",", ":")) for row in objective_indicators)
        episode_memory = format_episode_memory(snapshot.get(
            "episode_memory", getattr(self, "_episode_memory", [])),
            include_metadata=str(getattr(self, "strategic_prompt_variant", "v6"))
                not in {"v6", "v7"})
        episode_memory_budget = format_episode_memory_budget(snapshot.get(
            "episode_memory", getattr(self, "_episode_memory", [])))
        cross_game_memory = load_memory(getattr(self, "_strategic_memory_path", DEFAULT_MEMORY_PATH))
        profile = self._strategic_prompt_profile()
        prompt = str(profile["user_prompt"]).format(
            game_name=game_name, game_rules=game_rules, controls=controls,
            screenshot_index=_format_prompt_screenshot_index(screenshots),
            execution_history="",
            script_library="\n".join(
                f"{script['script_id']}: {script['description']}" +
                (f" [capabilities={','.join(script['capabilities'])}; "
                 f"targets={','.join(script['target_types'])}; risk={script['risk_level']}]"
                 if {"capabilities", "target_types", "risk_level"} <= set(script) else "")
                for script in catalogue),
            previous_findings=episode_memory,
            episode_memory=episode_memory,
            memory_budget=episode_memory_budget,
            cross_game_memory=cross_game_memory or "No transferable advice has been recorded yet.",
            objective_indicators=objective_indicator_text or "None",
            llm_frequency_s=float(getattr(self, "_strategic_interval_s", STRATEGIC_INTERVAL_S)),
            screenshot_frequency_s=float(getattr(self, "_strategic_screenshot_frequency_s",
                STRATEGIC_SCREENSHOT_INTERVAL_S)),
            gameplay_feedback="__GAMEPLAY_FEEDBACK__",
            gameplay_plan=str(snapshot.get("gameplay_plan",
                getattr(self, "_gameplay_plan", "")) or "None yet"),
            active_target=json.dumps(getattr(self, "_active_target", None),
                ensure_ascii=False) if getattr(self, "_active_target", None) else "None",
            max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
            max_words=int(getattr(self, "_strategic_max_words", 300)),
            max_plan_words=50)
        if "{objective_indicators}" not in str(profile["user_prompt"]):
            prompt += ("\n\n## Known objective indicator regions\n"
                "Normalized boxes are x0,y0,x1,y1 in [0,1]. Check visible score and "
                "resource fields, preserve known names, update boxes when HUD layout "
                "changes, and return the complete known set in objective_indicators. "
                "Use kind score for the current score and resource for gameplay counters.\n"
                f"{objective_indicator_text or 'None'}")
        feedback_events = snapshot.get("failure_events",
            tuple(getattr(self, "_failure_message_events", ())))
        delivered_revisions = getattr(self, "_failure_feedback_delivered_revisions", {})
        feedback = []
        for event in feedback_events:
            if not isinstance(event, Mapping):
                continue
            event_id = str(event.get("failure_event_id") or "")
            revision = int(event.get("revision", 0) or 0)
            if not event_id or revision <= int(delivered_revisions.get(event_id, 0)):
                continue
            associated_executions = []
            for row in (event.get("associated_executions") or ())[:8]:
                if not isinstance(row, Mapping):
                    continue
                associated_executions.append({key: row.get(key) for key in (
                    "execution_id", "script_id", "step_index", "target_coordinates")})
            feedback.append({"failure_event_id": event_id, "revision": revision,
                "message": str(event.get("message") or "")[:160],
                "event_state": event.get("event_state"),
                "occurrence": event.get("occurrence"),
                "source_observation_id": event.get("source_observation_id"),
                "source_timestamp_s": event.get("source_timestamp_s"),
                "last_observation_id": event.get("last_observation_id"),
                "last_source_timestamp_s": event.get("last_source_timestamp_s"),
                "associated_script_ids": list(event.get("associated_script_ids", ()))[:8],
                "associated_execution_ids": list(event.get("associated_execution_ids", ()))[:8],
                "associated_executions": associated_executions,
                "target_coordinates": event.get("target_coordinates"),
                "association_status": event.get("association_status"),
                "attribution_certainty": event.get("attribution_certainty"),
                "attribution_basis": event.get("attribution_basis")})
            if len(feedback) >= 4:
                break
        feedback_text = "\n".join(json.dumps(row, ensure_ascii=False,
            separators=(",", ":")) for row in feedback)
        prompt_variant = str(getattr(self, "strategic_prompt_variant", "v1"))
        if prompt_variant == "v7":
            from agents._gcastarter.strategic_scripts import format_compact_progress_feedback
            progress_feedback = format_compact_progress_feedback(
                history, objective_changes, feedback)
            prompt = prompt.replace("__GAMEPLAY_FEEDBACK__", progress_feedback or "No new measured progress.")
        else:
            prompt = prompt.replace("__GAMEPLAY_FEEDBACK__", feedback_text)
            evidence_text = format_strategic_prompt_evidence(history, objective_changes, feedback)
            objective_changes_text = "\n".join(line for line in evidence_text.splitlines()
                if line.startswith("Objective change:"))
            execution_history_text = "\n".join(text for text in (
                action_history_text, objective_changes_text) if text)
            prompt = re.sub(r"(?im)(^## Execution history\s*$).*?(?=^## |\Z)",
                lambda match: match.group(1) + "\n" + execution_history_text + "\n",
                prompt, count=1, flags=re.S)
        objective_values = snapshot.get("objective_values")
        if objective_values is None:
            objective_values = self._current_strategic_objective_values()
        if objective_values and prompt_variant != "v7":
            prompt += ("\n\n## Current objective values\n"
                "OCR values include their source observation and game timestamp; one JSON value per line.\n"
                + "\n".join(json.dumps(row, ensure_ascii=False,
                    separators=(",", ":")) for row in objective_values))
        prompt = _omit_empty_prompt_sections(prompt)
        result = (prompt, [path for _, _, path in screenshots], [
            {"t": t, "observation_id": oid} for t, oid, _ in screenshots])
        if return_request_evidence:
            return (*result, [], [dict(row) for row in history])
        return result

    def _update_cpu_strategic_context(self) -> None:
        """Publish the current objective context to the CPU selector."""
        setter = getattr(getattr(self, "explorer", None),
            "set_strategic_context", None)
        if not callable(setter):
            return
        from agents._gcastarter.strategic_scripts import gameplay_plan_focus
        if str(getattr(self, "strategic_prompt_variant", "v1")) == "v7":
            objective, strategy = gameplay_plan_focus(
                getattr(self, "_gameplay_plan", ""))
        else:
            objective, strategy = "", ""
        scripts = getattr(getattr(self, "_script_library", None), "scripts", {}) or {}
        setter(objective, strategy, {
            str(script_id): str(script.get("description") or script_id)
            for script_id, script in scripts.items() if isinstance(script, Mapping)},
            required_capabilities=(() if str(getattr(self, "strategic_prompt_variant", "v1")) == "v7"
                else getattr(self, "_required_capabilities", ())),
            preferred_target_types=(() if str(getattr(self, "strategic_prompt_variant", "v1")) == "v7"
                else getattr(self, "_preferred_target_types", ())),
            script_metadata=scripts)

    def _update_target_visual_entities(self, observation, image: bytes) -> list[dict[str, Any]]:
        """Refresh current screenshot tracks and merge fresh semantic labels."""
        visual_results = getattr(observation, "visual_results", None)
        if not isinstance(visual_results, Mapping):
            visual_results = {}
        entities = [dict(row) for row in visual_results.get("semantic_entities", ()) or ()
            if isinstance(row, Mapping)]
        tracker = getattr(self, "_target_visual_tracker", None)
        observer = getattr(self, "_target_semantic_observer", None)
        try:
            frame = Image.open(BytesIO(bytes(image))).convert("RGB")
        except (TypeError, ValueError, OSError):
            return entities
        context = getattr(self, "_context", None)
        episode_id = str(getattr(context, "episode_id", None) or
            getattr(observation, "episode_id", None) or "episode")
        observation_id = str(getattr(observation, "observation_id", None) or "")
        scene_id = getattr(observation, "scene_id", None)
        timestamp = time.monotonic()
        tracks = tracker.update(frame, observation_id=observation_id,
            episode_id=episode_id, scene_id=str(scene_id) if scene_id is not None else None,
            timestamp_s=timestamp) if tracker is not None and observation_id else []
        raw_tracks = [{"track_id": row.track_id, "centroid": row.centroid,
            "bbox": row.bbox, "confidence": row.confidence} for row in tracks]
        if observer is not None and observation_id:
            result = observer.poll(observation_id=observation_id, episode_id=episode_id,
                scene_id=str(scene_id) if scene_id is not None else None,
                timestamp_s=timestamp, entities=raw_tracks,
                width=frame.width, height=frame.height)
            if result.get("state") == "completed":
                for row in result.get("semantic_entities", ()):
                    if isinstance(row, Mapping) and row.get("track_id"):
                        getattr(self, "_target_semantic_labels", {})[
                            str(row["track_id"])] = dict(row)
            labels = getattr(self, "_target_semantic_labels", {})
            current_ids = {str(row["track_id"]) for row in raw_tracks}
            for track_id in list(labels):
                if track_id not in current_ids:
                    labels.pop(track_id, None)
            by_id = {str(row["track_id"]): row for row in raw_tracks}
            entities.extend({**labels[track_id], **by_id[track_id]}
                for track_id in labels if track_id in by_id)
            infer = getattr(getattr(self, "client", None), "analyze_visual_scene", None)
            if callable(infer):
                target = getattr(self, "_active_target", None)
                guidance = str(getattr(getattr(context, "game", None),
                    "game_rules", "") or "")
                if isinstance(target, Mapping):
                    guidance += " Current target: " + json.dumps(target, ensure_ascii=False)
                observer.submit(infer, image_bytes=bytes(image), instructions=guidance,
                    observation_id=observation_id, episode_id=episode_id,
                    scene_id=str(scene_id) if scene_id is not None else None,
                    timestamp_s=timestamp, game_time_s=float(getattr(observation, "t", 0.0)),
                    entities=raw_tracks, width=frame.width, height=frame.height)
        return entities

    def _submit_strategic_request(self, observation, *, recovery_id=None) -> bool:
        return self._submit_strategic_request_internal(observation, recovery_id=recovery_id)

    def _strategic_recovery_prompt(self, observation, *, snapshot=None):
        """Build a recovery request from the latest screen and recovery history."""
        snapshot = snapshot if isinstance(snapshot, Mapping) else {}
        recovery = snapshot.get("recovery", getattr(self, "_lifecycle_recovery", None))
        if not isinstance(recovery, Mapping):
            raise ValueError("recovery context is unavailable")
        image_path = snapshot.get("recovery_screenshot_path") or getattr(
            observation, "screenshot_path", None)
        if image_path is None or not Path(image_path).is_file():
            image = getattr(observation, "image_bytes", None)
            if not isinstance(image, (bytes, bytearray)):
                raise ValueError("current recovery screenshot is unavailable")
            image_path = Path(self._strategic_temp.name) / (
                f"recovery-{getattr(observation, 'observation_id', 'latest')}.jpg")
            image_path.write_bytes(bytes(image))
        context = getattr(self, "_context", None)
        game = getattr(context, "game", None)
        player = getattr(game, "player", None)
        controls = getattr(player, "controls", None)
        player_context = getattr(player, "context", None)
        public_info = getattr(observation, "public_info", {})
        public_info = public_info if isinstance(public_info, Mapping) else {}
        available_controls = {"instructions": str(getattr(player_context,
                "control_notes", "") or ""),
            "public_control_notes": str(public_info.get("controls", "") or ""),
            "allowed_keys": list(getattr(controls, "allowed_keys", ()) or
                getattr(self._script_library, "allowed_keys", ())),
            "lifecycle_keys": list(getattr(controls, "lifecycle_keys", ()) or ()),
            "start_keys": list(getattr(controls, "start_keys", ()) or ()),
            "restart_keys": list(getattr(controls, "restart_keys", ()) or ()),
            "allow_mouse": bool(getattr(controls, "allow_mouse",
                getattr(self, "_allow_mouse", True)))}
        recognition = getattr(getattr(self, "_start_restart", None),
            "_last_recognition", None)
        lifecycle = {"state": getattr(self, "_lifecycle_state", "unknown"),
            "assessment": getattr(self, "_lifecycle_last_reason", "unresolved"),
            "recognized_text": str(getattr(recognition, "text", "") or ""),
            "attempts": list(recovery.get("attempts", ()))[-8:]}
        prompt = ("Lifecycle recovery remains unresolved. Use the latest screenshot, public "
            "controls, lifecycle assessment and previous attempts below. Recommend a "
            "recovery_action only when grounded in the visible current screen. Use a "
            "supported key or normalized coordinates for a visible recovery button. Do not "
            "recommend gameplay scripts or infer success from pixel change alone. Return null "
            "when no grounded recovery action is justified.\n\n"
            f"Game: {getattr(game, 'game_name', None) or getattr(game, 'game_id', 'game')}\n"
            f"Available controls: {json.dumps(available_controls, ensure_ascii=False, separators=(',', ':'))}\n"
            f"Lifecycle assessment and recent attempts: {json.dumps(lifecycle, ensure_ascii=False, separators=(',', ':'))}\n"
            f"Latest screenshot: {getattr(observation, 'observation_id', '')} at {float(observation.t):g}s\n\n"
            "Return JSON with recovery_action set to {\"key\": \"...\"}, "
            "{\"click_coordinates\": [x, y]}, or null.")
        return prompt, [Path(image_path)], [{"t": float(observation.t),
            "observation_id": getattr(observation, "observation_id", None)}]

    def _prepare_strategic_request(self, observation, recovery_id=None, snapshot=None):
        """Build prompt and prepare images away from the gameplay callback."""
        preparation_started = time.monotonic()
        file_started = time.monotonic()
        if recovery_id is None:
            snapshot = dict(snapshot or {})
            current_id = str(getattr(observation, "observation_id", "") or "")
            current_source = getattr(observation, "screenshot_path", None)
            if current_source is None or not Path(current_source).is_file():
                current_source = getattr(observation, "image_bytes", None)
            rows = list(snapshot.get("screenshots",
                tuple(getattr(self, "_strategic_screenshots", ())) or ()))
            rows = [row for row in rows if str(row[1]) != current_id]
            if current_source is not None:
                rows.append((float(observation.t), current_id, current_source))
            snapshot["screenshots"] = tuple(rows)
            snapshot = self._materialize_strategic_snapshot_screenshots(snapshot,
                now=float(observation.t))
        else:
            current_path = getattr(observation, "screenshot_path", None)
            if current_path is None or not Path(current_path).is_file():
                image = getattr(observation, "image_bytes", None)
                if not isinstance(image, (bytes, bytearray)):
                    raise ValueError("current recovery screenshot is unavailable")
                current_path = Path(self._strategic_temp.name) / (
                    f"recovery-{getattr(observation, 'observation_id', 'latest')}.jpg")
                Path(current_path).write_bytes(bytes(image))
            snapshot = dict(snapshot or {}, recovery_screenshot_path=Path(current_path))
        file_preparation_duration = time.monotonic() - file_started
        prompt_started = time.monotonic()
        if recovery_id is not None:
            prompt, images, image_index = self._strategic_recovery_prompt(observation,
                snapshot=snapshot)
            execution_evidence, execution_history = [], []
        else:
            prompt, images, image_index, execution_evidence, execution_history = \
                self._strategic_prompt(float(observation.t), snapshot=snapshot,
                    return_request_evidence=True)
        if recovery_id is not None:
            # Recovery responses do not need the large gameplay-script schema.
            # Keeping this request-specific contract small prevents valid
            # lifecycle assistance from being rejected by the shared token cap.
            recovery_action_schema = {"anyOf": [
                {"type": "object", "properties": {"key": {"type": "string",
                    "minLength": 1}}, "required": ["key"],
                    "additionalProperties": False},
                {"type": "object", "properties": {"click_coordinates": {
                    "type": "array", "items": {"type": "number", "minimum": 0,
                        "maximum": 1}, "minItems": 2, "maxItems": 2}},
                    "required": ["click_coordinates"], "additionalProperties": False},
                {"type": "null"}]}
            schema = {"type": "object", "properties": {
                "recovery_action": recovery_action_schema},
                "required": ["recovery_action"], "additionalProperties": False}
            system_prompt = ("Assess only the current lifecycle recovery screen. Ground a "
                "supported key or normalized click in the screenshot and controls. Return "
                "null when no recovery action is justified. Do not propose gameplay actions.")
        else:
            schema = strategic_response_schema(
                max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
                max_words=int(getattr(self, "_strategic_max_words", 300)),
                prompt_variant=getattr(self, "strategic_prompt_variant", "v1"))
            system_prompt = self._strategic_system_prompt()
        text_context_messages = []
        if (recovery_id is None and getattr(getattr(self, "client", None),
                "supports_episode_text_context", False)):
            text_context_messages = self._strategic_text_context_for_request(observation)
            prompt, images, image_index, input_tokens, text_context_messages = \
                self._fit_strategic_input_budget(system_prompt, prompt, images,
                    image_index, schema, conversation_messages=text_context_messages,
                    return_conversation_messages=True)
        else:
            prompt, images, image_index, input_tokens = self._fit_strategic_input_budget(
                system_prompt, prompt, images, image_index, schema)
        if recovery_id is None:
            execution_history = _execution_history_rows_in_prompt(execution_history, prompt)
        feedback_event_revisions = []
        for line in prompt.splitlines():
            try:
                record = json.loads(line)
            except (TypeError, ValueError):
                continue
            if (isinstance(record, Mapping) and record.get("failure_event_id") and
                    isinstance(record.get("revision"), int)):
                feedback_event_revisions.append((str(record["failure_event_id"]),
                    int(record["revision"])))
        prompt_duration = time.monotonic() - prompt_started
        screenshot_started = time.monotonic()
        llm_images = [prepare_strategic_screenshot(path, self._strategic_temp.name)
                      for path in images]
        screenshot_duration = time.monotonic() - screenshot_started
        return prompt, images, image_index, llm_images, {
            "prompt_construction_s": prompt_duration,
            "screenshot_preparation_s": file_preparation_duration + screenshot_duration,
            "preparation_started_monotonic": preparation_started,
            "preparation_duration_s": time.monotonic() - preparation_started,
            "execution_history": execution_history,
            "execution_history_prompt_text": extract_execution_history_text(prompt),
            "feedback_event_revisions": feedback_event_revisions,
            "context_generation": int(snapshot.get("context_generation",
                getattr(self, "_strategic_context_generation", 0))),
            "system_prompt": system_prompt,
            "text_context_messages": text_context_messages,
            "schema": schema,
            "prompt_text_tokens": input_tokens}

    def _fit_strategic_input_budget(self, system_prompt, prompt, images, image_index,
            schema, *, conversation_messages=(), return_conversation_messages=False):
        """Fit system and user prompt text to the text-only token budget.

        Screenshots and the structured response schema are not prompt text and do
        not consume this budget. The returned count excludes both.
        """
        from agents.context_management import ContextManager
        model = str(getattr(self.client, "model", None) or
            getattr(self.client, "model_id", None) or "gcastarter-strategic")
        tokenizer = (getattr(self.client, "input_tokenizer", None) or
            getattr(self.client, "tokenizer", None))
        if tokenizer is None and model.casefold().startswith("gpt-"):
            try:
                import tiktoken
                try:
                    tokenizer = tiktoken.encoding_for_model(model)
                except KeyError:
                    tokenizer = tiktoken.get_encoding("o200k_base")
            except (ImportError, ValueError):
                tokenizer = None
        if tokenizer is None and not model.casefold().startswith("gpt-"):
            # ContextManager loads this model's tokenizer from the local HF cache
            # only; unavailable model files fall back to a conservative estimate.
            tokenizer = model
        manager = ContextManager(model=model,
            context_capacity=STRATEGIC_TEXT_INPUT_TOKEN_LIMIT,
            fallback_capacity=STRATEGIC_TEXT_INPUT_TOKEN_LIMIT,
            tokenizer=tokenizer)
        kept_images = list(images)
        kept_index = list(image_index)
        kept_context = [{"role": row["role"], "content": row["content"]}
            for row in conversation_messages if isinstance(row, Mapping) and
            row.get("role") in {"user", "assistant"} and isinstance(row.get("content"), str)]

        def estimate(user_prompt):
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": str(system_prompt)})
            messages.extend(kept_context)
            messages.append({"role": "user", "content": str(user_prompt)})
            return manager.estimate({"messages": messages})

        initial_estimate = estimate(prompt)
        while (initial_estimate.total_input_tokens > STRATEGIC_TEXT_INPUT_TOKEN_LIMIT and
                len(kept_context) >= 3 and kept_context[1].get("role") == "user" and
                kept_context[2].get("role") == "assistant"):
            # Keep the episode bootstrap and newest completed turns. Durable
            # findings remain in bounded episode memory and the current prompt.
            del kept_context[1:3]
            initial_estimate = estimate(prompt)
        if initial_estimate.total_input_tokens <= STRATEGIC_TEXT_INPUT_TOKEN_LIMIT:
            result = (prompt, kept_images, kept_index, initial_estimate.total_input_tokens)
            return (*result, kept_context) if return_conversation_messages else result

        fallback_source_prompt = prompt
        catalogue_source_prompt = prompt
        def shrink_section(source, heading, keep_fraction, marker, *, from_end=False):
            start = source.find(heading)
            if start < 0:
                return source
            body_start = source.find("\n", start)
            if body_start < 0:
                return source
            body_start += 1
            ends = [position for position in (
                source.find("\n## ", body_start),
                source.find("\nReturn findings as ", body_start),
                source.find("\nResponse limits:", body_start)) if position >= 0]
            end = min(ends) if ends else len(source)
            body = source[body_start:end].strip()
            if not body:
                return source
            lines = body.splitlines()
            # Keep the newest objective reading even when every optional
            # evidence section must be reduced to its minimum representation.
            preserve_latest_objective = heading == "## Current objective values"
            if preserve_latest_objective and len(lines) == 1 and keep_fraction > 0:
                return source
            if len(lines) > 1:
                count = max(1, math.ceil(len(lines) * keep_fraction)) if keep_fraction else 0
                if preserve_latest_objective:
                    parsed_rows = []
                    for line in lines:
                        try:
                            value = json.loads(line)
                        except (TypeError, ValueError):
                            continue
                        if isinstance(value, Mapping):
                            parsed_rows.append((line, str(value.get("kind") or "").casefold(),
                                value.get("source_timestamp_s")))
                    scores = [row for row in parsed_rows if row[1] == "score"]
                    resources = [row for row in parsed_rows if row[1] == "resource"]
                    scores.sort(key=lambda row: row[2] if isinstance(row[2], (int, float))
                        else -1.0)
                    resource_count = max(0, count - (1 if scores else 0))
                    recent_resources = resources[-resource_count:] if resource_count else []
                    retained = list(dict.fromkeys([*([scores[-1][0]] if scores else []),
                        *[row[0] for row in recent_resources]]))
                    if not retained:
                        retained = lines[-count:] if count else []
                else:
                    retained = lines[-count:] if from_end and count else lines[:count]
                shortened = "\n".join(retained)
            else:
                # A one-line record or lesson is indivisible. Keep it or drop
                # it; never manufacture malformed JSON or partial memory.
                shortened = body if preserve_latest_objective or keep_fraction >= .5 else ""
            replacement = marker if not shortened else shortened + (
                "\n" + marker if marker else "")
            return source[:body_start] + replacement + source[end:]

        # Retain the current screenshot and core game/rules/controls/objective
        # values. Compact older, lower-priority context in explicit sections.
        reductions = (
            ("## Current objective values", .75,
                "[older objective measurements omitted]", True),
            ("## Transferable knowledge", .5,
                "[transferable memory compacted]", False),
            ("## Objective indicators", .5,
                "", True),
            ("## Gameplay feedback", .5,
                "[older gameplay feedback omitted]", True),
            ("## Episode memory", .75,
                "[episode memory compacted]", False),
            ("## Execution history", .5,
                "[older execution history omitted]", True),
            ("## Available scripts", .5,
                "[lower-priority script definitions omitted]", False),
        )
        for fraction in (.75, .5, .25):
            for heading, base_fraction, marker, from_end in reductions:
                actual_fraction = fraction * base_fraction
                prompt = shrink_section(prompt, heading, actual_fraction, marker,
                    from_end=from_end)
                if estimate(prompt).total_input_tokens <= STRATEGIC_TEXT_INPUT_TOKEN_LIMIT:
                    break
            if estimate(prompt).total_input_tokens <= STRATEGIC_TEXT_INPUT_TOKEN_LIMIT:
                break
        final_estimate = estimate(prompt)
        if final_estimate.total_input_tokens > STRATEGIC_TEXT_INPUT_TOKEN_LIMIT:
            # Some games accumulate large tool feedback or add long metadata
            # outside the standard sections. Keep the rules, controls, latest
            # screenshot identity and newest objective evidence, and drop the
            # optional prose/catalogue context as one final bounded fallback.
            # Build from the already compacted prompt: rebuilding from the
            # original prompt here reintroduced large histories and episode
            # memory that the preceding section-aware pass had just removed.
            fallback_source_prompt = prompt
            plain_section_names = {
                "Game", "Observations", "Temporal context", "Visual observations",
                "Objective indicators", "Gameplay feedback", "Execution history",
                "Available scripts", "Transferable knowledge", "Game knowledge",
                "Previous gameplay knowledge", "Episode memory",
                "Memory budget",
                "Gameplay plan", "Current gameplay plan", "Decision",
                "Memory updates", "Script recommendations",
                "Current objective values",
                "Known objective indicator regions",
                "Current gameplay feedback from harness tools",
                "Current objective indicators (normalized x0,y0,x1,y1)",
            }

            section_aliases = {
                "Objective indicators": {
                    "Current objective indicators (normalized x0,y0,x1,y1)",
                    "Known objective indicator regions",
                },
                "Gameplay feedback": {
                    "Current gameplay feedback from harness tools",
                },
                "Current gameplay plan": {"Gameplay plan"},
            }

            def section_body(source, heading):
                wanted = str(heading).lstrip("# ").strip()
                lines = source.splitlines()
                aliases = {wanted, *section_aliases.get(wanted, set())}
                start = next((index for index, line in enumerate(lines)
                    if line.strip().lstrip("# ").strip().rstrip(":") in aliases or
                    (wanted == "Execution history" and line.strip().startswith(
                        "Execution history (")) or
                    (wanted == "Game" and line.strip().startswith("## Game "))), None)
                if start is None and wanted == "Game":
                    # V1/V2 profiles use unheaded key-value lines rather than
                    # a section heading. Preserve the game description and
                    # controls in the final emergency compaction as well.
                    game_lines = [line.strip() for line in lines
                        if re.match(r"^(?:Game|Rules|Controls):\s*", line.strip())]
                    return "\n".join(game_lines)
                if start is None:
                    return ""
                end = len(lines)
                for index in range(start + 1, len(lines)):
                    line = lines[index].strip()
                    normalized = line.lstrip("# ").strip().rstrip(":")
                    if (line.startswith("## ") or normalized in plain_section_names or
                            (wanted == "Execution history" and line.startswith(
                                "Compatible script catalogue")) or
                            normalized in section_aliases.get(wanted, set())):
                        end = index
                        break
                return "\n".join(lines[start + 1:end]).strip()

            def newest_records(source, heading, count):
                body = section_body(source, heading)
                records = [line.strip() for line in body.splitlines()
                    if line.strip().startswith(("{", "["))]
                if records:
                    chosen = records[-count:]
                    if heading == "Current objective values":
                        parsed = []
                        for record in records:
                            try:
                                value = json.loads(record)
                            except (ValueError, TypeError):
                                continue
                            if isinstance(value, Mapping):
                                parsed.append((record, str(value.get("kind") or "").casefold()))
                        score_rows = [record for record, kind in parsed if kind == "score"]
                        if score_rows:
                            def score_time(record):
                                try:
                                    value = json.loads(record).get("source_timestamp_s")
                                    return float(value) if isinstance(value, (int, float)) else -1.0
                                except (ValueError, TypeError, AttributeError):
                                    return -1.0
                            score_rows.sort(key=score_time)
                        resource_rows = [record for record, kind in parsed if kind == "resource"]
                        resource_count = max(0, count - (1 if score_rows else 0))
                        recent_resources = resource_rows[-resource_count:] if resource_count else []
                        chosen = list(dict.fromkeys([*score_rows[-1:], *recent_resources]))
                        if not chosen:
                            chosen = records[-count:] if count else []
                    return "\n".join(record for record in chosen if len(record) <= 3000)
                lines = [line.strip() for line in body.splitlines() if line.strip()]
                return "\n".join(lines[-count:]) if lines else ""

            def compact_catalogue(source, count):
                body = section_body(source, "Available scripts")
                lines = [line.strip() for line in body.splitlines()]
                if not lines:
                    return ""
                instruction_start = next((index for index, line in enumerate(lines)
                    if line.casefold().startswith(("recommend ", "use an existing ",
                        "response limits:"))), len(lines))
                catalogue_lines = lines[:instruction_start]
                instructions = lines[instruction_start:]
                labels = [line for line in catalogue_lines
                    if line.casefold().startswith("compatible script catalogue")]
                entries = [line for line in catalogue_lines
                    if line and not line.casefold().startswith(
                        "compatible script catalogue")]
                bounded_entries = []
                remaining_chars = 1200
                # Catalogue order is already priority order (recently used,
                # recommended, newly registered, then exploratory). Always
                # retain its head when the emergency budget truncates it.
                for entry in entries[:count]:
                    if remaining_chars < len(entry):
                        break
                    bounded_entries.append(entry)
                    remaining_chars -= len(entry)
                bounded_instructions = instructions[:4]
                return "\n".join([*labels, *bounded_entries, *bounded_instructions])

            game_context = section_body(fallback_source_prompt, "Game")
            screenshot_match = re.search(
                r"(?m)^(?:Screenshot index|Screenshots in chronological order)\s*"
                r"(?:\(timestamp:observation_id\))?:\s*\n([^\n]*)|"
                r"Screenshots:.*?index t:observation_id:\s*([^\n]*)",
                fallback_source_prompt)
            screenshot_index_text = (next((group.strip()
                for group in screenshot_match.groups() if group is not None), "")
                if screenshot_match else "")
            response_contract = section_body(fallback_source_prompt,
                "## Response contract")
            compact_parts = []
            if game_context:
                compact_parts.append("## Game\n" + game_context)
            if screenshot_index_text:
                compact_parts.append("## Current screenshots\n" + screenshot_index_text)
            if response_contract:
                compact_parts.append("## Response contract\n" + response_contract)
            decision_body = section_body(fallback_source_prompt, "Decision")
            if decision_body:
                compact_parts.append("## Decision\n" + decision_body)
            # Preserve the catalogue's original ranking when taking its
            # bounded tail; recommendation and recent-use priorities are
            # represented in that ordering before the prompt is compacted.
            catalogue = compact_catalogue(catalogue_source_prompt, 10)
            if catalogue:
                compact_parts.append("## Available scripts\n" + catalogue)
            plan_body = section_body(fallback_source_prompt, "Current gameplay plan")
            if plan_body:
                compact_parts.append("## Current gameplay plan\n" + plan_body)
            history_body = section_body(fallback_source_prompt, "Execution history")
            if history_body:
                compact_history = newest_records(catalogue_source_prompt,
                    "Execution history", 4)
                if compact_history:
                    compact_parts.append("## Execution history\n" + compact_history)
            memory_body = section_body(fallback_source_prompt, "Episode memory")
            if memory_body:
                compact_parts.append("## Episode memory\n" + memory_body)
            transferable = section_body(fallback_source_prompt, "Transferable knowledge")
            if not transferable:
                transferable = section_body(fallback_source_prompt, "Previous gameplay knowledge")
            if transferable:
                complete_lines = [line.strip() for line in transferable.splitlines()
                    if line.strip() and len(line.strip()) <= 3000]
                if complete_lines:
                    compact_parts.append("## Transferable knowledge\n" +
                        "\n".join(complete_lines[:4]))
            memory_budget_body = section_body(fallback_source_prompt, "Memory budget")
            if memory_budget_body:
                compact_parts.append("## Memory budget\n" + memory_budget_body)
            memory_contract = section_body(fallback_source_prompt, "Memory updates")
            if memory_contract:
                compact_parts.append("## Memory updates\n" + memory_contract[:1000])
            for heading, title in (
                    ("Objective indicators", "## Known indicators"),
                    ("Gameplay feedback", "## Recent failure feedback"),
                    ("Current objective values", "## Current objective values")):
                # Latest measurement records come from the untrimmed source;
                # the regular compaction pass may already have replaced them
                # with an omission marker.
                records = newest_records(catalogue_source_prompt, heading,
                    5 if heading == "Current objective values" else 1)
                if records:
                    compact_parts.append(title + "\n" + records)
            if compact_parts:
                prompt = "\n\n".join(compact_parts)
                final_estimate = estimate(prompt)
                # Section compaction above is proportional. V5 can still have
                # unbounded episode memory or several individually modest
                # sections whose sum exceeds the hard limit. Refit the complete
                # fallback prompt, shrinking lower-priority context until the
                # measured system+user text fits. Game rules, controls, the
                # newest screenshot index and objective values are retained.
                optional_sections = (
                    "Memory updates", "Episode memory", "Execution history",
                    "Transferable knowledge", "Available scripts", "Recent failure feedback",
                    "Known indicators")
                for _ in range(80):
                    if final_estimate.total_input_tokens <= STRATEGIC_TEXT_INPUT_TOKEN_LIMIT:
                        break
                    reduced = False
                    for heading in optional_sections:
                        match = re.search(
                            rf"(?ms)^## {re.escape(heading)}\n(.*?)(?=\n\n## |\Z)",
                            prompt)
                        if not match:
                            continue
                        body = match.group(1).strip()
                        if not body:
                            continue
                        lines = [line for line in body.splitlines() if line.strip()]
                        if len(lines) > 1:
                            keep = max(1, len(lines) // 2)
                            # Histories and memory are ordered; keep their newest
                            # evidence. Catalogues/plans retain their first, ranked
                            # entries/steps.
                            selected = (lines[-keep:] if heading in {
                                "Episode memory", "Execution history",
                                "Recent failure feedback", "Known indicators"}
                                else lines[:keep])
                            shorter = "\n".join(selected)
                        else:
                            shorter = ""
                        if len(shorter) >= len(body):
                            continue
                        if len(shorter) < 24:
                            shorter = ""
                        replacement = (f"## {heading}\n{shorter}" if shorter else "")
                        prompt = prompt[:match.start()] + replacement + prompt[match.end():]
                        final_estimate = estimate(prompt)
                        reduced = True
                        break
                    if not reduced:
                        break
        if final_estimate.total_input_tokens > STRATEGIC_TEXT_INPUT_TOKEN_LIMIT:
            raise ValueError("strategic system prompt, response schema and minimum request "
                f"context exceed the {STRATEGIC_TEXT_INPUT_TOKEN_LIMIT}-token non-image "
                f"input limit (estimated {final_estimate.total_input_tokens} tokens)")
        result = (prompt, kept_images, kept_index, final_estimate.total_input_tokens)
        return (*result, kept_context) if return_conversation_messages else result

    def _materialize_strategic_snapshot_screenshots(self, snapshot, *, now=None):
        """Write in-memory observation frames from the shallow snapshot off-loop."""
        snapshot = dict(snapshot or {})
        materialized = []
        entries = list(snapshot.get("screenshots", ()))
        if now is not None:
            window_start = float(now) - float(getattr(
                self, "_strategic_interval_s", STRATEGIC_INTERVAL_S))
            entries = sorted((row for row in entries
                if window_start <= float(row[0]) <= float(now)),
                key=lambda row: row[0])[-max(1, int(getattr(
                    self, "_strategic_max_images", 10))):]
        for index, (timestamp, observation_id, source) in enumerate(entries):
            if isinstance(source, (bytes, bytearray)):
                path = Path(self._strategic_temp.name) / (
                    f"strategic-{observation_id or index}.jpg")
                path.write_bytes(bytes(source))
                source = path
            materialized.append((timestamp, observation_id, Path(source)))
        if "screenshots" in snapshot:
            snapshot["screenshots"] = tuple(materialized)
        return snapshot

    def _submit_strategic_request_internal(self, observation, *, recovery_id=None,
                                           prepared=None, scheduled_monotonic=None) -> bool:
        if (self._strategic_task is not None or self._script_library is None or
                getattr(self, "_strategic_completed", None) is not None or
                bool(getattr(self, "_strategic_completed_queue", ()))):
            return False
        request_type = "strategic_recovery" if recovery_id is not None else "strategic_scripts"
        if prepared is not None:
            prompt, images, image_index, llm_images, prep_metrics = prepared
        else:
            prompt, images, image_index, llm_images, prep_metrics = \
                self._prepare_strategic_request(observation, recovery_id)
        prepared_generation = prep_metrics.get("context_generation")
        if (isinstance(prepared_generation, int) and not isinstance(prepared_generation, bool) and
                prepared_generation != int(getattr(self, "_strategic_context_generation", 0))):
            return False
        if not images:
            self._metrics["gcastarter_strategic_skipped_no_screenshots"] = int(
                self._metrics.get("gcastarter_strategic_skipped_no_screenshots", 0)) + 1
            return False
        schema = prep_metrics.pop("schema", None) or strategic_response_schema(
            max_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
            max_words=int(getattr(self, "_strategic_max_words", 300)),
            prompt_variant=getattr(self, "strategic_prompt_variant", "v1"))
        system_prompt = prep_metrics.pop("system_prompt", None) or self._strategic_system_prompt()
        input_tokens = prep_metrics.pop("prompt_text_tokens", None)
        if input_tokens is None:
            # Compatibility for callers with prepared request tuples created
            # before the text-only budget change.
            input_tokens = prep_metrics.pop("estimated_input_tokens", None)
        if input_tokens is None:
            prompt, images, image_index, input_tokens = self._fit_strategic_input_budget(
                system_prompt, prompt, images, image_index, schema)
            if request_type == "strategic_scripts":
                prep_metrics["execution_history_prompt_text"] = \
                    extract_execution_history_text(prompt)
            llm_images = [prepare_strategic_screenshot(path, self._strategic_temp.name)
                          for path in images]
        request_id = uuid.uuid4().hex
        attached_image_count = len(llm_images)
        self._strategic_request_id = request_id
        self._strategic_request_started_at = time.monotonic()
        if request_type == "strategic_scripts":
            self._strategic_previous_observation_timestamp_s = float(observation.t)
        self._strategic_submission = {"request_id": request_id, "prompt": prompt,
            "system_prompt": system_prompt,
            "strategic_prompt_variant": self.strategic_prompt_variant,
            "reasoning_effort": (getattr(self.client, "effort", "medium")
                if getattr(self, "backend", None) == "codex_app_server" else
                getattr(self.client, "reasoning_effort", None)),
            "images": images, "image_index": image_index, "observation": observation,
            "source_observation_id": getattr(observation, "observation_id", None),
            "execution_history_available": request_type == "strategic_scripts",
            "execution_history_submitted": (str(prep_metrics.get(
                "execution_history_prompt_text") or "")
                if request_type == "strategic_scripts" else None),
            "execution_history_evidence": ([dict(row) for row in
                prep_metrics.get("execution_history", ())]
                if request_type == "strategic_scripts" else None),
            "failure_feedback_event_revisions": list(prep_metrics.get(
                "feedback_event_revisions", ())) if request_type ==
                    "strategic_scripts" else [],
            "submitted_screenshot_observation_ids": [str(item["observation_id"])
                for item in image_index if item.get("observation_id")],
            "source_screenshots": [{"observation_id": str(item.get("observation_id")),
                "path": str(path)} for item, path in zip(image_index, images)
                if item.get("observation_id")],
            "attached_image_count": attached_image_count,
            "prompt_text_tokens": input_tokens,
            "request_summary": (f"Prompt {input_tokens}tok + {attached_image_count} "
                f"img{'s' if attached_image_count != 1 else ''}"),
            "request_type": request_type, "recovery_id": recovery_id,
            "context_generation": int(getattr(self, "_strategic_context_generation", 0)),
            "request_started_monotonic": self._strategic_request_started_at,
            "scheduled_monotonic": scheduled_monotonic,
            **prep_metrics}
        self._strategic_submissions = getattr(self, "_strategic_submissions", {})
        self._strategic_submissions[request_id] = self._strategic_submission
        request_sources = getattr(self, "_strategic_request_sources", None)
        if not isinstance(request_sources, dict):
            request_sources = self._strategic_request_sources = {}
        request_sources[request_id] = {
            "context_generation": int(getattr(self, "_strategic_context_generation", 0)),
            "source_observation_id": getattr(observation, "observation_id", None),
            "source_timestamp_s": float(observation.t),
            "source_timestamp_monotonic_s": getattr(self,
                "_strategic_observation_capture_monotonic", {}).get(
                    str(getattr(observation, "observation_id", "")), time.monotonic()),
            "screenshot_observation_ids": list(
                self._strategic_submission["submitted_screenshot_observation_ids"]),
            "spatial_findings_present": bool(getattr(
                self, "_spatial_target_evidence", {})) or any(
                    item.get("category") == "SPATIAL"
                    for item in getattr(self, "_episode_memory", ())),
            "spatial_findings_text": " ".join(str(item.get("content") or "")
                for item in getattr(self, "_episode_memory", ())
                if item.get("category") == "SPATIAL"),
            # Copy evidence records without changing their own observation time.
            "spatial_target_evidence": [dict(row) for row in
                (getattr(self, "_spatial_target_evidence", {}) or {}).values()]}
        GcaStarterGameplayMixin._prune_strategic_request_metadata(self)
        writer = getattr(self, "_trace_writer", None)
        request_event_payload = {"request_id": request_id,
            "request_type": request_type, "model": self.strategic_model_id,
            "system_prompt": system_prompt, "prompt": prompt,
            "strategic_prompt_variant": self.strategic_prompt_variant,
            "reasoning_effort": self._strategic_submission["reasoning_effort"],
            "source_observation_id": getattr(observation, "observation_id", None),
            "persistent_text_context_enabled": bool(
                request_type == "strategic_scripts" and getattr(
                    getattr(self, "client", None), "supports_episode_text_context", False)),
            "text_context_message_count": len(self._strategic_submission.get(
                "text_context_messages", ())),
            "attached_image_count": attached_image_count,
            "prompt_text_tokens": input_tokens,
            "request_summary": self._strategic_submission["request_summary"],
            "screenshot_observation_ids": [item["observation_id"] for item in image_index],
            "execution_history_available": self._strategic_submission[
                "execution_history_available"],
            "execution_history_submitted": self._strategic_submission[
                "execution_history_submitted"],
            "execution_history_evidence": self._strategic_submission[
                "execution_history_evidence"],
            "failure_feedback_event_revisions": self._strategic_submission[
                "failure_feedback_event_revisions"]}
        if writer is not None:
            writer.emit("model.request.created", request_event_payload,
                elapsed_s=observation.t, correlations={"request_id": request_id,
                    "observation_id": getattr(observation, "observation_id", None)},
                critical=False)
        debug_writer = getattr(self, "debug_dump_writer", None)
        submit_debug_event = getattr(debug_writer, "submit_event", None)
        if callable(submit_debug_event):
            submit_debug_event("model.request.created", request_event_payload,
                elapsed_s=observation.t,
                observation_id=getattr(observation, "observation_id", None),
                request_id=request_id)

        self._metrics["gcastarter_strategic_requests"] = int(
            self._metrics.get("gcastarter_strategic_requests", 0)) + 1
        if getattr(self, "debug_dump_writer", None) is not None:
            elapsed = float(observation.t)
            metric_rows = [
                    ("P01", prep_metrics.get("screenshot_preparation_s", 0.0)),
                    ("P02", prep_metrics.get("prompt_construction_s", 0.0)),
                    ("P03", max(0.0, self._strategic_request_started_at -
                        float(scheduled_monotonic or self._strategic_request_started_at)))]
            if getattr(self, "_strategic_previous_submit_monotonic", None) is not None:
                metric_rows.append(("P09", max(0.0, self._strategic_request_started_at -
                    float(self._strategic_previous_submit_monotonic))))
            for metric, value in metric_rows:
                extra = ({"expected_interval_s": self._strategic_interval_s}
                    if metric == "P09" else None)
                if metric == "P03":
                    extra = {"scheduled_monotonic": float(scheduled_monotonic or
                        self._strategic_request_started_at),
                        "actual_inference_submission_monotonic":
                            self._strategic_request_started_at}
                self._emit_performance_measurement(metric, float(value),
                    observation_id=getattr(observation, "observation_id", None),
                    request_id=request_id, elapsed_s=elapsed, extra=extra)
        self._strategic_previous_submit_monotonic = self._strategic_request_started_at
        request_kwargs = {"prompt": prompt, "image_paths": llm_images,
            "schema": schema, "system_prompt": system_prompt}
        if (request_type == "strategic_scripts" and getattr(
                getattr(self, "client", None), "supports_episode_text_context", False)):
            request_kwargs["text_context_messages"] = list(prep_metrics.get(
                "text_context_messages", ()))
        self._strategic_task = asyncio.create_task(
            self.client.run_structured(**request_kwargs))
        if request_type == "strategic_scripts":
            consumed_keys = {_execution_history_key(row) for row in
                prep_metrics.get("execution_history", ()) if isinstance(row, Mapping)}
            if consumed_keys:
                self._strategic_history = deque((row for row in
                    getattr(self, "_strategic_history", ())
                    if _execution_history_key(row) not in consumed_keys),
                    maxlen=MAX_EPISODE_EVIDENCE_RECORDS)
        task = self._strategic_task
        task.add_done_callback(lambda completed: self._strategic_request_finished(
            completed, request_id, float(observation.t)))
        return True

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

    def _publish_strategic_scheduler_snapshot(self, observation, *, active_gameplay):
        """Publish only references and scalar eligibility from the latest callback."""
        recovery = getattr(self, "_lifecycle_recovery", None)
        lifecycle_state = str(getattr(self, "_lifecycle_state", "unknown"))
        if not getattr(self, "cpu_only", False):
            # Use the one shared screenshot buffer across lifecycle handoff so
            # the first ordinary request can include the start transition.
            self._record_strategic_screenshot(observation)
        self._strategic_latest_snapshot = (observation, bool(active_gameplay),
            str(recovery.get("recovery_id") or "") if isinstance(recovery, Mapping) else None,
            bool(isinstance(recovery, Mapping) and lifecycle_state in {"start", "restart"}
                and getattr(getattr(self, "_start_restart", None),
                    "needs_strategic_assistance", False)), {
                "screenshots": tuple(getattr(self, "_strategic_screenshots", ())),
                "history": tuple(dict(row) for row in getattr(self, "_strategic_history", ())),
                "script_library": dict(getattr(getattr(self, "_script_library", None),
                    "scripts", {}) or {}),
                "lifecycle_script_ids": frozenset(getattr(self, "_lifecycle_script_ids", ())),
                "recommended_script_ids": tuple(getattr(self,
                    "_previous_recommended_script_ids", ())),
                "newly_registered_script_ids": tuple(getattr(self,
                    "_newly_registered_script_ids", ())),
                "episode_memory": tuple(dict(row) for row in getattr(
                    self, "_episode_memory", ())),
                "gameplay_plan": str(getattr(self, "_gameplay_plan", "") or ""),
                "lifecycle_keys": frozenset(getattr(self, "_lifecycle_keys", ())),
                "recovery": (dict(recovery, attempts=list(recovery.get("attempts", ())))
                    if isinstance(recovery, Mapping) else None),
                "objective_indicators": tuple(dict(row) for row in getattr(
                    self, "_objective_indicators", ())),
                "objective_values": self._current_strategic_objective_values(),
                "gameplay_text": tuple(dict(row) for row in getattr(
                    self, "_gameplay_text_observations", ())),
                "failure_events": tuple(dict(row) for row in getattr(
                    self, "_failure_message_events", ())),
                "indicator_changes": tuple(dict(row) for row in getattr(
                    self, "_strategic_objective_changes", ())),
                "score_changes": (),
                "previous_strategic_observation_timestamp_s": getattr(
                    self, "_strategic_previous_observation_timestamp_s", None),
                "context_generation": int(getattr(self, "_strategic_context_generation", 0)),
                "episode_id": getattr(observation, "episode_id", None),
                "lifecycle_state": str(getattr(self, "_lifecycle_state", "unknown")),
                "recovery_id": (str(recovery.get("recovery_id") or "")
                    if isinstance(recovery, Mapping) else None)})
        self._strategic_scheduler_wake_monotonic = time.monotonic()
        GcaStarterGameplayMixin._prune_strategic_request_metadata(self)
        self._strategic_scheduler_wake.set()

    def _trace_strategic_scheduler_state(self, reason: str, observation=None, **details) -> None:
        """Keep a compact trace of why the independent scheduler did or did not submit."""
        episode_id = str(getattr(observation, "episode_id", "") or "")
        lifecycle = str(getattr(self, "_lifecycle_state", "unknown"))
        if reason in {"cpu_only", "client_unavailable", "script_library_unavailable",
                "lifecycle_not_eligible"}:
            # These states repeat at each observation; one event per episode and
            # lifecycle state is enough to explain why requests are suppressed.
            key = (str(reason), episode_id, lifecycle)
        else:
            # Submission outcomes are per attempt. Include request/recovery IDs
            # so repeated cadence events are never collapsed into one sample.
            key = (str(reason), episode_id, lifecycle,
                str(details.get("request_id") or ""),
                str(details.get("recovery_id") or ""),
                str(getattr(observation, "observation_id", "") or ""))
        if key == getattr(self, "_strategic_last_scheduler_trace_key", None):
            return
        self._strategic_last_scheduler_trace_key = key
        writer = getattr(self, "_trace_writer", None)
        if writer is not None:
            try:
                writer.emit("gcastarter.strategic_scheduler", {"status": str(reason),
                    "lifecycle_state": str(getattr(self, "_lifecycle_state", "unknown")),
                    "active_gameplay": bool(getattr(self, "_gameplay_confirmed", False)),
                    "cpu_only": bool(getattr(self, "cpu_only", False)),
                    "client_available": getattr(self, "client", None) is not None,
                    "script_library_available": getattr(self, "_script_library", None) is not None,
                    **details}, elapsed_s=float(getattr(observation, "t", 0.0)),
                    correlations={key: value for key, value in {
                        "observation_id": getattr(observation, "observation_id", None),
                        "episode_id": getattr(observation, "episode_id", None)}.items()
                        if value is not None}, critical=False)
            except Exception:
                # Diagnostic trace failure must not block the scheduler itself.
                return

    def _strategic_scheduler_finished(self, task: asyncio.Task) -> None:
        """Report unexpected scheduler exit so failures cannot look like ineligibility."""
        if task.cancelled():
            return
        try:
            error = task.exception()
        except asyncio.CancelledError:
            return
        if error is not None:
            GcaStarterGameplayMixin._trace_strategic_scheduler_state(
                self, "scheduler_failed", details_error=f"{type(error).__name__}: {error}"[:400])

    def _current_strategic_objective_values(self) -> list[dict[str, Any]]:
        values = []
        score = getattr(self, "_latest_valid_score_reading", None)
        if isinstance(score, Mapping):
            values.append({"name": "score", "kind": "score", **dict(score)})
        for indicator in getattr(self, "_indicator_baselines", {}).values():
            if isinstance(indicator, Mapping):
                values.append({"name": indicator.get("name"),
                    "kind": indicator.get("kind"), "value": indicator.get("value"),
                    "max_value": indicator.get("max_value"),
                    "source_observation_id": indicator.get("source_observation_id"),
                    "source_timestamp_s": indicator.get("source_timestamp_s")})
        return values

    def _ensure_strategic_scheduler_state(self):
        if not hasattr(self, "_strategic_scheduler_wake"):
            self._strategic_scheduler_wake = asyncio.Event()
        if not hasattr(self, "_strategic_response_processed"):
            self._strategic_response_processed = asyncio.Event()
        if not hasattr(self, "_strategic_latest_snapshot"):
            self._strategic_latest_snapshot = None
        if not hasattr(self, "_strategic_debug_tasks"):
            self._strategic_debug_tasks = set()
        if not hasattr(self, "_strategic_worker_tasks"):
            self._strategic_worker_tasks = set()

    def _defer_strategic_retry(self, recovery_id=None) -> None:
        """Set the independent retry deadline after a failed preparation/submission."""
        interval = max(0.0, float(getattr(self, "_strategic_interval_s",
            STRATEGIC_INTERVAL_S)))
        deadline = time.monotonic() + interval
        if recovery_id is None:
            self._next_strategic_deadline_monotonic = deadline
        else:
            self._next_recovery_strategic_deadline_monotonic = deadline
        wake = getattr(self, "_strategic_scheduler_wake", None)
        if wake is not None:
            wake.set()

    async def _run_strategic_scheduler(self):
        """Schedule eligible model calls independently of CPU decisions."""
        GcaStarterGameplayMixin._ensure_strategic_scheduler_state(self)
        while True:
            await self._strategic_scheduler_wake.wait()
            self._strategic_scheduler_wake.clear()
            snapshot = self._strategic_latest_snapshot
            if snapshot is None:
                continue
            observation, active_gameplay, recovery_id, recovery_ready, request_snapshot = snapshot
            if (getattr(self, "cpu_only", False) or
                    (hasattr(self, "client") and self.client is None) or
                    not getattr(self, "_script_library", None)):
                reason = ("cpu_only" if getattr(self, "cpu_only", False) else
                    "client_unavailable" if hasattr(self, "client") and self.client is None else
                    "script_library_unavailable")
                GcaStarterGameplayMixin._trace_strategic_scheduler_state(
                    self, reason, observation)
                continue
            lifecycle_state = str(request_snapshot.get("lifecycle_state",
                getattr(self, "_lifecycle_state", "unknown")))
            # Once lifecycle has yielded input, CPU gameplay and ordinary
            # strategic scheduling are eligible even if the recovery context
            # remains open. Recovery advice takes priority only while lifecycle
            # still blocks gameplay.
            if active_gameplay:
                due_game_time = float(getattr(self, "_next_strategic_at", 0.0))
                deadline = getattr(self, "_next_strategic_deadline_monotonic", None)
                if deadline is None:
                    remaining = max(0.0, due_game_time - float(observation.t))
                    deadline = time.monotonic() + remaining
                    self._next_strategic_deadline_monotonic = deadline
                due = time.monotonic() >= deadline
                request_recovery_id = None
            elif (recovery_id and lifecycle_state in {"start", "restart"} and recovery_ready and
                    bool(getattr(getattr(self, "_start_restart", None),
                        "needs_strategic_assistance", False))):
                deadline = getattr(self, "_next_recovery_strategic_deadline_monotonic", None)
                due = deadline is None or time.monotonic() >= float(deadline)
                request_recovery_id = recovery_id
            elif (not active_gameplay and lifecycle_state == "unknown" and
                    recovery_id is None):
                # Lifecycle recognition can remain unknown while CPU gameplay
                # is already running. Keep strategic gameplay advice available
                # in that state instead of waiting for a confirmation the OCR
                # controller may never establish.
                due_game_time = float(getattr(self, "_next_strategic_at", 0.0))
                deadline = getattr(self, "_next_strategic_deadline_monotonic", None)
                if deadline is None:
                    remaining = max(0.0, due_game_time - float(observation.t))
                    deadline = time.monotonic() + remaining
                    self._next_strategic_deadline_monotonic = deadline
                due = time.monotonic() >= deadline
                request_recovery_id = None
            else:
                GcaStarterGameplayMixin._trace_strategic_scheduler_state(
                    self, "lifecycle_not_eligible", observation,
                    recovery_id=recovery_id, recovery_ready=recovery_ready)
                continue
            if not due:
                try:
                    await asyncio.wait_for(self._strategic_scheduler_wake.wait(),
                        timeout=max(0.0, float(deadline) - time.monotonic()))
                except asyncio.TimeoutError:
                    self._strategic_scheduler_wake.set()
                continue
            max_images = getattr(self, "_strategic_max_images", None)
            if (getattr(self, "_strategic_request_started_at", None) is None and
                    max_images is not None):
                configured_images = max(1, int(max_images))
                required_images = min(configured_images, 32)
                if len(request_snapshot.get("screenshots", ())) < required_images:
                    # The initial delay is a lower bound. Keep waiting for the
                    # configured screenshot sample batch instead of sending a
                    # thin first prompt and advancing the recurring cadence.
                    continue
            if (getattr(self, "_strategic_completed", None) is not None or
                    bool(getattr(self, "_strategic_completed_queue", ()))):
                processed = getattr(self, "_strategic_response_processed", None)
                if processed is None:
                    processed = self._strategic_response_processed = asyncio.Event()
                processed.clear()
                # Harvest owns committing model findings and scripts. Wait for
                # that boundary, then re-evaluate the already-due monotonic
                # deadline without moving it or scheduling a retry interval.
                if (getattr(self, "_strategic_completed", None) is not None or
                        bool(getattr(self, "_strategic_completed_queue", ()))):
                    await processed.wait()
                continue
            if self._strategic_task is not None:
                existing_task = self._strategic_task
                try:
                    await existing_task
                except (asyncio.CancelledError, Exception):
                    if asyncio.current_task().cancelling():
                        raise
                finally:
                    if (getattr(self, "_strategic_task", None) is existing_task and
                            existing_task.done()):
                        self._strategic_task = None
                    if not asyncio.current_task().cancelling():
                        self._strategic_scheduler_wake.set()
                continue
            scheduled = time.monotonic()
            self._strategic_schedule_due_monotonic = scheduled
            intended_deadline = (float(deadline) if deadline is not None else scheduled)
            loop_delay = max(0.0, scheduled - intended_deadline)
            if request_recovery_id is not None and not bool(recovery_ready and
                    getattr(getattr(self, "_start_restart", None),
                        "needs_strategic_assistance", False)):
                continue
            try:
                preparation_task = asyncio.create_task(asyncio.to_thread(
                    self._prepare_strategic_request, observation,
                    request_recovery_id, request_snapshot))
                self._strategic_worker_tasks.add(preparation_task)
                preparation_task.add_done_callback(self._strategic_worker_tasks.discard)
                prepared = await asyncio.shield(preparation_task)
            except Exception as exc:
                self._strategic_last_prepare_error = f"{type(exc).__name__}: {exc}"
                GcaStarterGameplayMixin._trace_strategic_scheduler_state(
                    self, "request_preparation_failed", observation,
                    recovery_id=request_recovery_id,
                    error=self._strategic_last_prepare_error[:400])
                self._defer_strategic_retry(request_recovery_id)
                continue
            # Preparation may have outlived the recovery opportunity or gameplay context.
            latest = self._strategic_latest_snapshot
            same_lifecycle_context = (
                latest is not None and
                latest[4].get("lifecycle_state", request_snapshot.get("lifecycle_state")) ==
                    request_snapshot.get("lifecycle_state") and
                latest[4].get("recovery_id", request_snapshot.get("recovery_id")) ==
                    request_snapshot.get("recovery_id"))
            if (latest is None or latest[4].get("context_generation") !=
                    request_snapshot.get("context_generation") or
                    latest[4].get("episode_id") != request_snapshot.get("episode_id") or
                    not same_lifecycle_context or
                    (request_recovery_id is None and not (latest[1] or
                        (latest[2] is None and str(latest[4].get(
                            "lifecycle_state", "unknown")) == "unknown"))) or
                    (request_recovery_id is not None and
                        (latest[2] != request_recovery_id or
                         not latest[3] or not recovery_ready or
                         not bool(getattr(getattr(self, "_start_restart", None),
                            "needs_strategic_assistance", False)) or
                         getattr(self, "_lifecycle_state", "unknown") not in
                            {"start", "restart"}))):
                self._strategic_scheduler_wake.set()
                continue
            try:
                submitted = self._submit_strategic_request_internal(observation,
                    recovery_id=request_recovery_id, prepared=prepared,
                    scheduled_monotonic=scheduled)
            except Exception as exc:
                self._strategic_last_submit_error = f"{type(exc).__name__}: {exc}"
                GcaStarterGameplayMixin._trace_strategic_scheduler_state(
                    self, "request_submission_failed", observation,
                    recovery_id=request_recovery_id,
                    error=self._strategic_last_submit_error[:400])
                self._defer_strategic_retry(request_recovery_id)
                continue
            if not submitted:
                GcaStarterGameplayMixin._trace_strategic_scheduler_state(
                    self, "submission_rejected", observation,
                    recovery_id=request_recovery_id)
                self._defer_strategic_retry(request_recovery_id)
                continue
            submission = self._strategic_submission or {}
            request_id = submission.get("request_id")
            if getattr(self, "debug_dump_writer", None) is not None:
                self._emit_performance_measurement("P07", loop_delay,
                    observation_id=getattr(observation, "observation_id", None),
                    request_id=request_id, elapsed_s=float(observation.t),
                    extra={"intended_deadline_monotonic": intended_deadline,
                        "scheduler_activation_monotonic": scheduled,
                        "delay_s": loop_delay})
            GcaStarterGameplayMixin._trace_strategic_scheduler_state(
                self, "request_submitted", observation, request_id=request_id,
                recovery_id=request_recovery_id)
            if request_recovery_id is None:
                while self._next_strategic_at <= float(observation.t):
                    self._next_strategic_at += self._strategic_interval_s
                next_deadline = intended_deadline + self._strategic_interval_s
                now_monotonic = time.monotonic()
                while next_deadline <= now_monotonic:
                    next_deadline += self._strategic_interval_s
                self._next_strategic_deadline_monotonic = next_deadline
            else:
                self._next_recovery_strategic_at = float(observation.t) + \
                    self._strategic_interval_s
                next_deadline = intended_deadline + self._strategic_interval_s
                now_monotonic = time.monotonic()
                while next_deadline <= now_monotonic:
                    next_deadline += self._strategic_interval_s
                self._next_recovery_strategic_deadline_monotonic = next_deadline
            request_task = self._strategic_task
            try:
                await request_task
            except asyncio.CancelledError:
                if asyncio.current_task().cancelling():
                    raise
            except Exception:
                pass
            self._strategic_scheduler_wake.set()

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

    def _schedule_strategic_debug_dump(self, submission, answer, metadata):
        writer = getattr(self, "debug_dump_writer", None)
        if writer is None:
            return
        metadata = {**metadata, "attached_image_count": submission.get(
            "attached_image_count"), "prompt_text_tokens": submission.get(
                "prompt_text_tokens"), "request_summary": submission.get("request_summary")}
        if metadata.get("request_started_monotonic") is None:
            metadata["request_started_monotonic"] = submission.get(
                "request_started_monotonic")
        if metadata.get("response_arrived_monotonic") is None:
            metadata["response_arrived_monotonic"] = submission.get(
                "response_arrived_monotonic")
        def submit_on_worker():
            started = time.monotonic()
            body = {"system_prompt": submission.get("system_prompt"),
                "prompt": submission.get("prompt"),
                "text_context_messages": [dict(row) for row in submission.get(
                    "text_context_messages", ()) if isinstance(row, Mapping)],
                "images": [{"type": "localImage", "path": str(path)}
                    for path in submission.get("images", [])]}
            writer.submit(body, answer, metadata=metadata)
            self._emit_performance_measurement("P05", time.monotonic() - started,
                observation_id=metadata.get("observation_id"),
                request_id=metadata.get("request_id"),
                elapsed_s=metadata.get("response_elapsed_s", metadata.get("elapsed_s")))
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            # A few offline callers harvest synchronously outside the runtime loop.
            submit_on_worker()
            return
        task = loop.create_task(asyncio.to_thread(submit_on_worker))
        self._strategic_debug_tasks.add(task)
        task.add_done_callback(self._strategic_debug_tasks.discard)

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

    async def _cancel_strategic_inference_for_context_reset(self) -> None:
        """Finish cancellation bookkeeping before clearing prior-context metadata."""
        task = getattr(self, "_strategic_task", None)
        # Block the done callback from publishing an obsolete completion, then
        # settle the request before emitting its terminal event and clearing IDs.
        self._strategic_task = None
        self._strategic_latest_snapshot = None
        if task is not None and not task.done():
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)
        terminalize = getattr(self, "_terminalize_strategic_requests", None)
        if callable(terminalize):
            terminalize("game time or episode context reset", request_task=task)
        else:
            GcaStarterGameplayMixin._terminalize_strategic_requests(
                self, "game time or episode context reset", request_task=task)
        self._strategic_completed = None
        getattr(self, "_strategic_completed_queue", deque()).clear()
        self._strategic_submission = None
        self._strategic_submissions = {}
        processed = getattr(self, "_strategic_response_processed", None)
        if processed is not None:
            processed.set()
        wake = getattr(self, "_strategic_scheduler_wake", None)
        if wake is not None:
            wake.set()

    def _schedule_strategic_request(self, observation) -> None:
        """Submit an overdue request and advance only after a real submission.

        If inference crosses one or more cadence boundaries, the next request
        starts as soon as the prior response is harvested. The next deadline is
        then placed on the first future cadence boundary to avoid request gaps
        and catch-up bursts.
        """
        if (getattr(self, "cpu_only", False) or
                not bool(getattr(self, "_gameplay_confirmed", False)) or
                hasattr(self, "client") and self.client is None):
            return
        now = float(observation.t)
        if now < self._next_strategic_at:
            return
        if not self._submit_strategic_request(observation):
            return
        while self._next_strategic_at <= now:
            self._next_strategic_at += self._strategic_interval_s

    def _schedule_recovery_strategic_request(self, observation) -> None:
        """Submit asynchronous recovery reasoning after StartRestart exhaustion."""
        if (getattr(self, "cpu_only", False) or
                (hasattr(self, "client") and self.client is None) or
                getattr(self, "_lifecycle_state", "unknown") not in {"start", "restart"}):
            return
        recovery = getattr(self, "_lifecycle_recovery", None)
        controller = getattr(self, "_start_restart", None)
        if (not isinstance(recovery, Mapping) or controller is None or
                not bool(getattr(controller, "needs_strategic_assistance", False))):
            return
        now = float(observation.t)
        due = getattr(self, "_next_recovery_strategic_at", None)
        if due is not None and now < float(due):
            return
        if not self._submit_strategic_request(observation,
                recovery_id=str(recovery.get("recovery_id") or "")):
            return
        self._next_recovery_strategic_at = now + float(getattr(
            self, "_strategic_interval_s", STRATEGIC_INTERVAL_S))

    def _strategic_request_finished(self, task: asyncio.Task, request_id: str,
                                    source_elapsed: float) -> None:
        if self._strategic_task is not task or request_id != self._strategic_request_id:
            return
        self._strategic_task = None
        try:
            payload, latency = task.result()
            completed = (request_id, payload, float(latency), None,
                         source_elapsed, time.monotonic())
        except asyncio.CancelledError:
            completed = (request_id, None, 0.0, "cancelled", source_elapsed,
                         time.monotonic())
        except Exception as exc:
            completed = (request_id, None, 0.0,
                f"{type(exc).__name__}: {exc}"[:240], source_elapsed, time.monotonic())
        if getattr(self, "_strategic_completed", None) is None:
            self._strategic_completed = completed
        else:
            queue = getattr(self, "_strategic_completed_queue", None)
            if queue is None:
                queue = self._strategic_completed_queue = deque()
            queue.append(completed)
        wake = getattr(self, "_strategic_scheduler_wake", None)
        if wake is not None:
            wake.set()

    @staticmethod
    def _plan_objective(plan: str) -> str:
        match = re.search(r"(?im)^\s*OBJECTIVE:\s*(.*?)\s*$", str(plan or ""))
        text = (match.group(1) if match else str(plan or "")).casefold()
        text = re.split(r"\s*(?:;|\b(?:plan|progress|execution|next step|status|current step|result):)",
            " ".join(text.split()), maxsplit=1)[0]
        # Ignore progress/execution clauses and superficial reformulations.
        text = re.sub(r"\b(?:currently|continue|keep|still|now)\b", " ", text)
        text = re.sub(r"\b(?:don't|doesn't|didn't|can't|cannot|won't|shouldn't|mustn't)\b",
            " not ", text)
        text = re.sub(r"[^a-z0-9]+", " ", text)
        text = " ".join(text.split())
        return text.rstrip(" .")

    @classmethod
    def _objectives_materially_changed(cls, current_plan: str, staged_plan: str) -> bool:
        current = cls._plan_objective(current_plan)
        staged = cls._plan_objective(staged_plan)
        if not current or not staged:
            return False
        polarity = {"not", "never", "no", "avoid", "without", "stop"}
        if bool(set(current.split()) & polarity) != bool(set(staged.split()) & polarity):
            return True
        aliases = {"gather": "collect", "get": "collect", "obtain": "collect",
            "acquire": "collect", "find": "collect", "move": "reach", "go": "reach",
            "travel": "reach", "arrive": "reach", "obtain": "collect",
            "earn": "collect", "pick": "collect", "grab": "collect",
            "destroy": "defeat", "kill": "defeat", "eliminate": "defeat",
            "finish": "complete", "complete": "complete", "exit": "leave",
            "escape": "leave", "proceed": "reach", "unlock": "open"}
        number_words = {word: f"number_{index}" for index, word in enumerate((
            "zero", "one", "two", "three", "four", "five", "six", "seven",
            "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
            "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"))}
        number_words.update({str(index): f"number_{index}" for index in range(21)})
        ignored = {"a", "an", "the", "please", "you", "your", "to"}
        def ordered_terms(value):
            terms = []
            for token in re.findall(r"\d+|[a-z]+", value):
                token = number_words.get(token, aliases.get(token, token))
                if token not in ignored:
                    terms.append(token)
            return terms
        current_terms = ordered_terms(current)
        staged_terms = ordered_terms(staged)
        # Canonical ordered terms retain target attributes, relationships,
        # quantities, conditions and action order while collapsing aliases.
        if current_terms == staged_terms:
            return False
        return True

    def _pending_recommendation_ids(self, new_ids, staged_plan: str, *,
                                    now: float, now_monotonic: float,
                                    new_request_id: str | None = None,
                                    staged_scripts: Mapping[str, Any] | None = None,
                                    staged_source: Mapping[str, Any] | None = None) -> list[str]:
        """Accept only recommendations from this response as pending priorities."""
        pending = []
        pending.extend(str(script_id) for script_id in new_ids
            if str(script_id) in (staged_scripts or getattr(
                self._script_library, "scripts", {})) and
            self._script_is_applicable(str(script_id), now, request_id=new_request_id,
                now_monotonic=now_monotonic, script_override=(staged_scripts or {}).get(
                    str(script_id)), source_override=staged_source))
        return list(dict.fromkeys(pending))

    def _harvest_strategic_response(self, observation) -> None:
        completed, self._strategic_completed = self._strategic_completed, None
        if completed is None:
            queue = getattr(self, "_strategic_completed_queue", None)
            if queue:
                completed = queue.popleft()
        if completed is None:
            return
        request_id, result, latency, error, source_elapsed, response_arrived = completed
        submissions = getattr(self, "_strategic_submissions", {})
        request_key = str(request_id or "")
        submission = submissions.get(request_key) if isinstance(submissions, Mapping) else None
        current_submission = getattr(self, "_strategic_submission", None)
        if (submission is None and isinstance(current_submission, Mapping) and
                str(current_submission.get("request_id") or "") == request_key):
            submission = current_submission
        if (not request_key or not isinstance(submission, Mapping) or
                str(submission.get("request_id") or "") != request_key):
            self._metrics["gcastarter_strategic_invalidated_responses"] = int(
                self._metrics.get("gcastarter_strategic_invalidated_responses", 0)) + 1
            if writer := getattr(self, "_trace_writer", None):
                writer.emit("model.response", {"request_id": request_key or None,
                    "request_type": "strategic_scripts", "model": getattr(
                        self, "strategic_model_id", None), "status": "invalidated",
                    "reason": "missing or mismatched submission metadata",
                    "latency_s": latency}, elapsed_s=observation.t,
                    correlations={"request_id": request_key or None}, critical=False)
            return
        if isinstance(submission, dict):
            submission["response_arrived_monotonic"] = response_arrived
        if isinstance(submissions, dict):
            submissions.pop(request_key, None)
        if (isinstance(current_submission, Mapping) and
                str(current_submission.get("request_id") or "") == request_key):
            self._strategic_submission = None
        request_type = str(submission.get("request_type") or "strategic_scripts")
        writer = getattr(self, "_trace_writer", None)
        if getattr(self, "debug_dump_writer", None) is not None:
            inference_duration = max(0.0, float(response_arrived) - float(
                submission.get("request_started_monotonic") or response_arrived))
            total_duration = max(0.0, float(response_arrived) - float(
                submission.get("scheduled_monotonic") or
                submission.get("request_started_monotonic") or response_arrived))
            self._emit_performance_measurement("P10", inference_duration,
                observation_id=submission.get("source_observation_id"),
                request_id=request_id, elapsed_s=float(observation.t))
            self._emit_performance_measurement("P11", total_duration,
                observation_id=submission.get("source_observation_id"),
                request_id=request_id, elapsed_s=float(observation.t))
        if error:
            self._metrics["gcastarter_strategic_errors"] = int(
                self._metrics.get("gcastarter_strategic_errors", 0)) + 1
            if writer is not None:
                writer.emit("model.response", {"request_id": request_id,
                    "request_type": request_type, "model": self.strategic_model_id,
                    "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                    "reasoning_effort": submission.get("reasoning_effort"),
                    "status": "failed",
                    "error": error, "latency_s": latency}, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self._schedule_strategic_debug_dump(submission, None,
                    {"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": request_type,
                        "model": self.strategic_model_id,
                        "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                        "reasoning_effort": submission.get("reasoning_effort"),
                        "status": "failed", "error": error,
                        "request_elapsed_s": latency,
                        "request_started_monotonic": submission.get("request_started_monotonic"),
                        "response_arrived_monotonic": response_arrived,
                        "response_elapsed_s": observation.t,
                        "screenshot_observation_ids": [item["observation_id"]
                            for item in submission.get("image_index", [])]})
            return
        if submission.get("context_generation", 0) != int(
                getattr(self, "_strategic_context_generation", 0)):
            self._metrics["gcastarter_strategic_invalidated_responses"] = int(
                self._metrics.get("gcastarter_strategic_invalidated_responses", 0)) + 1
            if writer is not None:
                writer.emit("model.response", {"request_id": request_id,
                    "request_type": request_type, "model": self.strategic_model_id,
                    "status": "invalidated", "reason": "gameplay lifecycle context changed",
                    "latency_s": latency}, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            return
        recovery_id = submission.get("recovery_id")
        if request_type == "strategic_recovery":
            current_recovery = getattr(self, "_lifecycle_recovery", None)
            if (not isinstance(current_recovery, Mapping) or
                    current_recovery.get("recovery_id") != recovery_id or
                    getattr(self, "_lifecycle_state", "unknown") not in {"start", "restart"}):
                self._metrics["gcastarter_strategic_invalidated_responses"] = int(
                    self._metrics.get("gcastarter_strategic_invalidated_responses", 0)) + 1
                if writer is not None:
                    writer.emit("model.response", {"request_id": request_id,
                        "request_type": request_type, "model": self.strategic_model_id,
                        "status": "invalidated", "reason": "recovery context changed",
                        "latency_s": latency}, elapsed_s=observation.t,
                        correlations={"request_id": request_id,
                            "observation_id": submission.get("source_observation_id")},
                        critical=False)
                return
            try:
                parsed = result.get("parsed") if isinstance(result, Mapping) else result
                if not isinstance(parsed, Mapping):
                    raise ValueError("strategic recovery response is not an object")
                action = validate_recovery_action(parsed.get("recovery_action"))
            except (TypeError, ValueError) as exc:
                self._metrics["gcastarter_strategic_invalid_responses"] = int(
                    self._metrics.get("gcastarter_strategic_invalid_responses", 0)) + 1
                event = {"request_id": request_id, "request_type": request_type,
                    "model": self.strategic_model_id, "status": "invalid",
                    "error": str(exc), "latency_s": latency,
                    "recovery_id": recovery_id,
                    "usage": result.get("usage", {}) if isinstance(result, Mapping) else {}}
            else:
                if action is not None:
                    self._strategic_recovery_recommendation = {
                        "recovery_id": recovery_id, "action": action,
                        "request_id": request_id,
                        "source_observation_id": submission.get("source_observation_id")}
                    if submission.get("images"):
                        self._strategic_recovery_recommendation[
                            "source_screenshot_path"] = str(submission["images"][0])
                event = {"request_id": request_id, "request_type": request_type,
                    "model": self.strategic_model_id, "status": "valid",
                    "latency_s": latency, "recovery_id": recovery_id,
                    "usage": result.get("usage", {}) if isinstance(result, Mapping) else {},
                    "recovery_action": action}
            if writer is not None:
                writer.emit("model.response", event, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")},
                    critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self._schedule_strategic_debug_dump(submission,
                    {"raw_text": result.get("text") if isinstance(result, Mapping) else None,
                     "parsed": result.get("parsed") if isinstance(result, Mapping) else result,
                     "validation": event}, {"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": request_type,
                        "model": self.strategic_model_id,
                        "response_elapsed_s": observation.t})
            return
        application_committed = False
        try:
            parsed = dict(result["parsed"]) if isinstance(result, Mapping) and isinstance(
                result.get("parsed"), Mapping) else result["parsed"]
            rejected_auxiliary_fields: list[dict[str, str]] = []
            prompt_variant = str(getattr(self, "strategic_prompt_variant", "v1"))
            if prompt_variant in {"v6", "v7"}:
                allowed_fields = ({"recommended_script_ids", "new_scripts",
                    "gameplay_plan", "findings", "objective_indicators", "score",
                    "indicator_values", "gameplay_failures"} if prompt_variant == "v6" else
                    {"target", "gameplay_plan", "findings",
                    "objective_indicators", "score", "indicator_values", "gameplay_failures"})
                extras = sorted(str(key) for key in parsed if key not in allowed_fields)
                for key in extras:
                    rejected_auxiliary_fields.append({"field": key[:128],
                        "item": "all", "reason": f"field is outside the {prompt_variant.upper()} response contract"})
                parsed = {key: value for key, value in parsed.items() if key in allowed_fields}
            raw_plan = parsed.get("gameplay_plan")
            if ((prompt_variant in {"v5", "v6"} and
                    "gameplay_plan" not in parsed) or
                    ("gameplay_plan" in parsed and (not isinstance(raw_plan, str) or
                    len(raw_plan) > 700 or
                    len(raw_plan.split()) > MAX_GAMEPLAY_PLAN_WORDS or
                    (prompt_variant == "v5" and
                        not is_complete_gameplay_plan(raw_plan))))):
                rejected_auxiliary_fields.append({"field": "gameplay_plan",
                    "item": "value", "reason": ("required plan was missing" if
                        "gameplay_plan" not in parsed else
                        ("plan failed the V5 format or exceeded its 50-word or "
                         "700-character limit" if prompt_variant == "v5" else
                         "plan exceeded its 50-word or 700-character limit"))})
                parsed["gameplay_plan"] = ""
            from jsonschema import Draft202012Validator
            raw_memory_updates = parsed.get("memory_updates", [])
            memory_schema = STRATEGIC_RESPONSE_SCHEMA["properties"]["memory_updates"]
            item_validator = Draft202012Validator({"oneOf": memory_schema["items"]["oneOf"]})
            memory_rejected = []
            if not isinstance(raw_memory_updates, list):
                memory_rejected.append({"index": 0, "reason": "expected an array"})
                parsed["memory_updates"] = []
            else:
                accepted_memory = []
                for index, operation in enumerate(raw_memory_updates[:32]):
                    errors = list(item_validator.iter_errors(operation))
                    if errors:
                        memory_rejected.append({"index": index,
                            "reason": errors[0].message[:160]})
                    else:
                        accepted_memory.append(operation)
                if len(raw_memory_updates) > 32:
                    memory_rejected.extend({"index": index,
                        "reason": "memory_updates may contain at most 32 operations"}
                        for index in range(32, len(raw_memory_updates)))
                parsed["memory_updates"] = accepted_memory
            memory_validation_error = None
            if memory_rejected:
                rejected_auxiliary_fields.append({"field": "memory_updates",
                    "item": "invalid_entries", "reason": json.dumps(memory_rejected[:8],
                        ensure_ascii=False)[:500]})
            raw_recommendations = parsed.get("recommended_script_ids", [])
            if not isinstance(raw_recommendations, list):
                rejected_auxiliary_fields.append({"field": "recommended_script_ids",
                    "item": "all", "reason": "expected an array"})
                parsed["recommended_script_ids"] = []
            else:
                normalized_recommendations = []
                for index, candidate_id in enumerate(raw_recommendations):
                    if (not isinstance(candidate_id, str) or not candidate_id or
                            candidate_id in normalized_recommendations):
                        rejected_auxiliary_fields.append({"field": "recommended_script_ids",
                            "item": str(index), "reason": "expected a unique non-empty script ID"})
                        continue
                    if len(normalized_recommendations) < 5:
                        normalized_recommendations.append(candidate_id)
                    else:
                        rejected_auxiliary_fields.append({"field": "recommended_script_ids",
                            "item": str(index), "reason": "maximum of five recommendations"})
                parsed["recommended_script_ids"] = normalized_recommendations
            raw_scripts = parsed.get("new_scripts", [])
            if not isinstance(raw_scripts, list):
                rejected_auxiliary_fields.append({"field": "new_scripts", "item": "all",
                    "reason": "expected an array"})
                parsed["new_scripts"] = []
            else:
                max_new_scripts = max(0, int(getattr(self, "_strategic_max_scripts", 30)))
                if len(raw_scripts) > max_new_scripts:
                    rejected_auxiliary_fields.append({"field": "new_scripts",
                        "item": str(len(raw_scripts) - max_new_scripts),
                        "reason": "new script limit exceeded"})
                    parsed["new_scripts"] = raw_scripts[:max_new_scripts]
            if not isinstance(parsed.get("findings", ""), str):
                rejected_auxiliary_fields.append({"field": "findings", "item": "all",
                    "reason": "expected a string"})
                parsed["findings"] = ""
            elif prompt_variant in {"v5", "v6", "v7"}:
                bounded_findings = _limit_findings_preserving_spatial_records(
                    parsed.get("findings", ""),
                    int(getattr(self, "_strategic_max_words", 300)))
                if bounded_findings != parsed.get("findings", ""):
                    rejected_auxiliary_fields.append({"field": "findings", "item": "tail",
                        "reason": "findings truncated to configured word limit"})
                parsed["findings"] = bounded_findings
            indicator_field_present = "objective_indicators" in parsed
            raw_indicators = parsed.get("objective_indicators")
            if indicator_field_present and isinstance(raw_indicators, list):
                from agents._gcastarter.strategic_scripts import validate_objective_indicators
                accepted_indicators = []
                indicator_validation_failed = False
                for index, item in enumerate(raw_indicators):
                    try:
                        validated_item = validate_objective_indicators([item])
                        if not any(str(existing.get("name", "")).casefold() ==
                                str(validated_item[0].get("name", "")).casefold()
                                for existing in accepted_indicators):
                            if len(accepted_indicators) >= 24:
                                raise ValueError("objective indicator catalogue limit exceeded")
                            accepted_indicators.extend(validated_item)
                    except (TypeError, ValueError) as exc:
                        indicator_validation_failed = True
                        rejected_auxiliary_fields.append({"field": "objective_indicators",
                            "item": str(index), "reason": str(exc)[:160]})
                if prompt_variant in {"v6", "v7"} and not indicator_validation_failed:
                    parsed["objective_indicators"] = validate_objective_indicators(
                        accepted_indicators)
                else:
                    parsed["objective_indicators"] = merge_objective_indicators(
                        getattr(self, "_objective_indicators", []), accepted_indicators)
            elif indicator_field_present:
                rejected_auxiliary_fields.append({"field": "objective_indicators",
                    "item": "all", "reason": "expected an array"})
                parsed["objective_indicators"] = list(getattr(
                    self, "_objective_indicators", ()))
            else:
                # Omission means no proposed replacement. Explicit [] is a
                # validated request to clear the V6 catalogue.
                parsed["objective_indicators"] = list(getattr(
                    self, "_objective_indicators", ()))
            try:
                validate_recovery_action(parsed.get("recovery_action"))
            except (TypeError, ValueError) as exc:
                rejected_auxiliary_fields.append({"field": "recovery_action",
                    "item": "all", "reason": str(exc)[:160]})
                parsed["recovery_action"] = None
            if (getattr(self, "strategic_prompt_variant", "v1") not in {"v5", "v6", "v7"} and
                    isinstance(parsed, dict) and isinstance(parsed.get("findings"), str)):
                parsed["findings"] = limit_findings_words(parsed["findings"],
                    int(getattr(self, "_strategic_max_words", 300)))
            from copy import deepcopy
            staged_library = deepcopy(self._script_library)
            validation = staged_library.validate_response(parsed,
                max_new_scripts=int(getattr(self, "_strategic_max_scripts", 30)),
                max_findings_words=int(getattr(self, "_strategic_max_words", 300)),
                forbidden_keys=getattr(self, "_lifecycle_keys", set()))
            rejected_auxiliary_fields.extend(validation.rejected_measurement_fields)
            prior_plan = str(getattr(self, "_gameplay_plan", "") or "")
            staged_plan = retain_gameplay_plan(prior_plan, validation.gameplay_plan)
            validated_queue_ids = [script_id for script_id in validation.recommended_script_ids
                         if script_id not in getattr(self, "_lifecycle_script_ids", set()) and not
                         self._script_uses_declared_lifecycle_key(
                             staged_library.scripts[script_id])]
            strategic_supersession = self._objectives_materially_changed(
                prior_plan, staged_plan)
            registered_script_ids = [item["script_id"] for item in validation.registered_scripts]
            origin_request_ids = dict(getattr(self, "_script_origin_request_ids", {}) or {})
            recommendation_request_ids = dict(getattr(
                self, "_script_recommendation_request_ids", {}) or {})
            script_provenance = dict(getattr(self, "_script_provenance", {}) or {})
            for script in validation.registered_scripts:
                origin_request_ids[script["script_id"]] = request_key
                script_provenance[script["script_id"]] = "strategic_llm"
            for script_id in dict.fromkeys(validation.recommended_script_ids):
                recommendation_request_ids[script_id] = request_key
            staged_arms = list(getattr(self.explorer, "arms", ()))
            if prompt_variant in {"v6", "v7"}:
                staged_objectives = list(parsed.get("objective_indicators", ()))
            else:
                staged_objectives = merge_objective_indicators(
                    getattr(self, "_objective_indicators", []), validation.objective_indicators)
            memory_updates = validation.memory_updates
            if (getattr(self, "strategic_prompt_variant", "v1") != "v5" and
                    validation.findings.strip() and
                    not memory_updates):
                memory_updates = legacy_findings_updates(
                    getattr(self, "_episode_memory", []), validation.findings,
                    max_words=getattr(self, "_strategic_max_words", None))
            memory_update_status = "applied" if memory_validation_error is None else "rejected_preserved"
            memory_update_compaction = None
            memory_update_error = memory_validation_error
            staged_memory = list(getattr(self, "_episode_memory", []))
            if memory_validation_error is None:
                try:
                    if getattr(self, "strategic_prompt_variant", "v1") == "v5":
                        observation_ids = set()
                        for item in getattr(self, "_strategic_screenshots", ()):
                            value = (item.get("observation_id") if isinstance(item, Mapping)
                                else item[1] if isinstance(item, (tuple, list)) and len(item) > 1
                                else getattr(item, "observation_id", None))
                            if value:
                                observation_ids.add(str(value))
                        interaction_outcome_ids = set()
                        for change in getattr(self, "_strategic_objective_changes", ()):
                            if (not isinstance(change, Mapping) or
                                    change.get("progress_attribution") != "action-associated" or
                                    not isinstance(change.get("delta"), (int, float)) or
                                    abs(float(change["delta"])) <= 1e-12):
                                continue
                            for execution in change.get("executions", ()) or ():
                                if (isinstance(execution, Mapping) and
                                        execution.get("physical_execution_status") == "completed" and
                                        execution.get("execution_id")):
                                    interaction_outcome_ids.add(str(execution["execution_id"]))
                        context = getattr(self, "_context", None)
                        game_rules = str(getattr(getattr(context, "game", None),
                            "game_rules", "") or "")
                        validate_spatial_identity_updates(memory_updates,
                            getattr(self, "_episode_memory", []),
                            known_observation_ids=observation_ids,
                            interaction_outcome_ids=interaction_outcome_ids,
                            game_rules=game_rules)
                    staged_memory = apply_memory_updates(staged_memory, memory_updates)
                except ValueError as exc:
                    if "memory exceeds its" in str(exc):
                        try:
                            staged_memory, memory_update_compaction = apply_memory_updates_compacted(
                                staged_memory, memory_updates,
                                max_words=getattr(self, "_strategic_max_words", None),
                                strategic_objective=staged_plan)
                            memory_update_status = "applied_compacted"
                        except (TypeError, ValueError) as compact_exc:
                            memory_update_status = "rejected_preserved"
                            memory_update_error = str(compact_exc)
                            staged_memory = list(getattr(self, "_episode_memory", []))
                    else:
                        memory_update_status = "rejected_preserved"
                        memory_update_error = str(exc)
                        staged_memory = list(getattr(self, "_episode_memory", []))
            if memory_validation_error is None and memory_update_status == "applied":
                total_memory_words = sum(len(str(item.get("content", "")).split())
                    for item in staged_memory if isinstance(item, Mapping))
                memory_limit = getattr(self, "_strategic_max_words", None)
                if isinstance(memory_limit, int) and total_memory_words > memory_limit:
                    staged_memory, memory_update_compaction = apply_memory_updates_compacted(
                        getattr(self, "_episode_memory", []), memory_updates,
                        max_words=memory_limit, strategic_objective=staged_plan)
                    memory_update_status = "applied_compacted"
            staged_spatial = [item for item in staged_memory
                if isinstance(item, Mapping) and item.get("category") == "SPATIAL"]
            source_meta = getattr(self, "_strategic_request_sources", {}).get(request_key, {})
            staged_source = dict(source_meta) if isinstance(source_meta, Mapping) else {}
            accepted_target_records = {}
            for spatial_entry in staged_spatial:
                spatial_text = str(spatial_entry.get("content") or "")
                if not re.match(r"^\s*SPATIAL:", spatial_text, re.I):
                    spatial_text = "SPATIAL: " + spatial_text
                for row in _parse_spatial_target_findings(spatial_text, source_meta):
                    accepted_target_records[row["target_id"]] = row
            old_target_evidence = getattr(self, "_spatial_target_evidence", {}) or {}
            staged_target_evidence = {target_id: row for target_id, row in
                old_target_evidence.items() if target_id in accepted_target_records and
                isinstance(row, Mapping) and row.get("context_generation") ==
                    getattr(self, "_strategic_context_generation", None) and
                all(row.get(field) == accepted_target_records[target_id].get(field)
                    for field in ("coordinates", "persistence", "visual_evidence"))}
            current_target_evidence = _parse_spatial_target_findings(
                validation.findings, source_meta)
            for row in current_target_evidence:
                accepted = accepted_target_records.get(row["target_id"])
                if accepted and all(row.get(field) == accepted.get(field)
                        for field in ("coordinates", "persistence", "visual_evidence")):
                    previous = old_target_evidence.get(row["target_id"])
                    if (isinstance(previous, Mapping) and
                            previous.get("persistence") == "persistent" and
                            _classify_spatial_target_motion(previous, row)):
                        entry_id = "v6-spatial-" + hashlib.sha256(
                            row["target_id"].encode("utf-8")).hexdigest()[:20]
                        for entry in staged_memory:
                            if isinstance(entry, dict) and entry.get("id") == entry_id:
                                entry["content"] = (f"SPATIAL: target={row['target']}; "
                                    f"coordinates=({row['coordinates'][0]:g},{row['coordinates'][1]:g}); "
                                    f"persistence=moving; evidence={row['visual_evidence']}")
                                break
                    staged_target_evidence[row["target_id"]] = row
            staged_spatial_target_evidence = list(staged_target_evidence.values())
            staged_source.update({
                "spatial_findings_present": bool(staged_spatial or
                    staged_target_evidence),
                "spatial_findings_text": " ".join(str(item.get("content") or "")
                    for item in staged_spatial),
                "spatial_memory": list(staged_spatial),
                "spatial_target_evidence": staged_spatial_target_evidence})
            staged_request_sources = dict(getattr(
                self, "_strategic_request_sources", {}) or {})
            staged_request_sources[request_key] = staged_source
            staged_baselines = dict(getattr(self, "_indicator_baselines", {}) or {})
            old_definitions = {str(item.get("name") or "").casefold(): item
                for item in getattr(self, "_objective_indicators", ())
                if isinstance(item, Mapping)}
            new_definitions = {str(item.get("name") or "").casefold(): item
                for item in staged_objectives if isinstance(item, Mapping)}
            for key in list(staged_baselines):
                if old_definitions.get(key) != new_definitions.get(key):
                    staged_baselines.pop(key, None)
            queue_ids = self._pending_recommendation_ids(validated_queue_ids,
                staged_plan,
                now=float(observation.t), now_monotonic=time.monotonic(),
                new_request_id=request_key, staged_scripts=staged_library.scripts,
                staged_source=staged_source)
            queue_id_set = set(queue_ids)
            staged_arms = [arm for arm in staged_arms
                if not (isinstance(arm, tuple) and len(arm) > 1 and arm[0] == "script" and
                    script_provenance.get(str(arm[1])) == "strategic_llm" and
                    str(arm[1]) not in queue_id_set)]
            for script_id in queue_ids:
                arm = ("script", script_id)
                if arm not in staged_arms:
                    staged_arms.append(arm)
            previous_state = {
                "library": self._script_library.scripts,
                "queue": list(self._script_queue),
                "arms": list(getattr(self.explorer, "arms", ())),
                "origins": getattr(self, "_script_origin_request_ids", None),
                "recommendation_origins": getattr(
                    self, "_script_recommendation_request_ids", None),
                "applicability_origins": getattr(
                    self, "_script_applicability_request_ids", None),
                "spatial_target_evidence": getattr(
                    self, "_spatial_target_evidence", None),
                "provenance": getattr(self, "_script_provenance", None),
                "sources": getattr(self, "_strategic_request_sources", None),
                "objectives": getattr(self, "_objective_indicators", []),
                "indicator_baselines": getattr(self, "_indicator_baselines", {}),
                "memory": getattr(self, "_episode_memory", []),
                "plan": getattr(self, "_gameplay_plan", ""),
                "active_target": getattr(self, "_active_target", None),
                "required_capabilities": getattr(self, "_required_capabilities", ()),
                "preferred_target_types": getattr(self, "_preferred_target_types", ()),
                "recommended": getattr(self, "_previous_recommended_script_ids", []),
                "recommendation_generation": getattr(
                    self, "_strategic_recommendation_generation", 0),
                "registered": getattr(self, "_newly_registered_script_ids", []),
                "pending_initial": set(getattr(self, "_pending_initial_script_ids", set())),
                "queued_request": getattr(self, "_queued_batch_request_id", None),
                "yield_request": getattr(self, "_strategic_batch_yield_request_id", None),
                "recommendation_attempted": set(getattr(self.explorer,
                    "_strategic_recommendation_attempted", set())),
            }
            try:
                self._script_library.scripts = staged_library.scripts
                self._script_queue.replace(queue_ids)
                self.explorer.arms = staged_arms
                self._script_origin_request_ids = origin_request_ids
                self._script_recommendation_request_ids = recommendation_request_ids
                applicability_request_ids = dict(getattr(
                    self, "_script_applicability_request_ids", {}) or {})
                for script_id in queue_ids:
                    applicability_request_ids[script_id] = request_key
                self._script_applicability_request_ids = applicability_request_ids
                self._spatial_target_evidence = staged_target_evidence
                self._script_provenance = script_provenance
                self._strategic_request_sources = staged_request_sources
                self._objective_indicators = staged_objectives
                self._indicator_baselines = staged_baselines
                self._episode_memory = staged_memory
                self._gameplay_plan = staged_plan
                if prompt_variant == "v7":
                    self._active_target = validation.target
                    navigator = getattr(self, "target_navigator", None)
                    if navigator is not None:
                        navigator.set_target(validation.target)
                else:
                    self._required_capabilities = tuple(validation.required_capabilities)
                    self._preferred_target_types = tuple(validation.preferred_target_types)
                self._strategic_recommendation_generation = (
                    previous_state["recommendation_generation"] + 1)
                self._queued_batch_request_id = request_key
                self._strategic_batch_yield_request_id = request_key
                self._previous_recommended_script_ids = list(queue_ids)
                self._newly_registered_script_ids = registered_script_ids
                pending_initial = set(getattr(self, "_pending_initial_script_ids", set()))
                pending_initial.update(script_id for script_id in registered_script_ids
                    if script_id in queue_id_set)
                self._pending_initial_script_ids = pending_initial
                reset_attempts = getattr(self.explorer, "reset_recommendation_attempts", None)
                if callable(reset_attempts):
                    try:
                        reset_attempts(self._strategic_recommendation_generation)
                    except TypeError:
                        reset_attempts()
            except Exception:
                self._script_library.scripts = previous_state["library"]
                self._script_queue.replace(previous_state["queue"])
                self.explorer.arms = previous_state["arms"]
                self._script_origin_request_ids = previous_state["origins"]
                self._script_recommendation_request_ids = previous_state[
                    "recommendation_origins"]
                self._script_applicability_request_ids = previous_state[
                    "applicability_origins"]
                self._spatial_target_evidence = previous_state[
                    "spatial_target_evidence"]
                self._script_provenance = previous_state["provenance"]
                self._strategic_request_sources = previous_state["sources"]
                self._objective_indicators = previous_state["objectives"]
                self._indicator_baselines = previous_state["indicator_baselines"]
                self._episode_memory = previous_state["memory"]
                self._gameplay_plan = previous_state["plan"]
                self._active_target = previous_state["active_target"]
                navigator = getattr(self, "target_navigator", None)
                if navigator is not None:
                    navigator.set_target(previous_state["active_target"])
                self._required_capabilities = previous_state["required_capabilities"]
                self._preferred_target_types = previous_state["preferred_target_types"]
                self._strategic_recommendation_generation = previous_state[
                    "recommendation_generation"]
                self._previous_recommended_script_ids = previous_state["recommended"]
                self._newly_registered_script_ids = previous_state["registered"]
                self._pending_initial_script_ids = previous_state["pending_initial"]
                self._queued_batch_request_id = previous_state["queued_request"]
                self._strategic_batch_yield_request_id = previous_state["yield_request"]
                attempts = getattr(self.explorer, "_strategic_recommendation_attempted", None)
                if isinstance(attempts, set):
                    attempts.clear()
                    attempts.update(previous_state["recommendation_attempted"])
                if hasattr(self.explorer, "_strategic_recommendation_generation"):
                    self.explorer._strategic_recommendation_generation = previous_state[
                        "recommendation_generation"]
                raise
            application_committed = True
            if prompt_variant in {"v6", "v7"}:
                GcaStarterGameplayMixin._apply_strategic_measurements(
                    self, {"score": validation.score,
                        "indicator_values": validation.indicator_values,
                        "gameplay_failures": validation.gameplay_failures},
                    submission, observation)
                GcaStarterGameplayMixin._process_accepted_strategic_measurements(
                    self, observation)
            GcaStarterGameplayMixin._commit_strategic_text_context(
                self, submission, parsed)
            expired_applicability = getattr(self,
                "_expired_cpu_recommendation_applicability", None)
            if isinstance(expired_applicability, set):
                expired_applicability.difference_update(queue_ids)
            delivered_revisions = getattr(self,
                "_failure_feedback_delivered_revisions", None)
            if not isinstance(delivered_revisions, dict):
                delivered_revisions = self._failure_feedback_delivered_revisions = {}
            for event_id, revision in submission.get("failure_feedback_event_revisions", ()):
                delivered_revisions[event_id] = max(
                    int(delivered_revisions.get(event_id, 0)), int(revision))
            self._metrics["gcastarter_strategic_registered_scripts"] = int(
                self._metrics.get("gcastarter_strategic_registered_scripts", 0)) + len(
                    validation.registered_scripts)
            event = {"request_id": request_id, "request_type": "strategic_scripts",
                "model": self.strategic_model_id,
                "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                "reasoning_effort": submission.get("reasoning_effort"),
                "status": "valid", "latency_s": latency,
                "usage": result.get("usage", {}) if isinstance(result, Mapping) else {},
                "source_observation_id": submission.get("source_observation_id"),
                "proposed_script_count": len(result.get("parsed", {}).get("new_scripts", [])),
                "recommended_script_ids": validation.recommended_script_ids,
                "registered_script_ids": registered_script_ids,
                "registered_scripts": validation.registered_scripts,
                "renamed_script_ids": validation.renamed_script_ids,
                "deduplicated_script_ids": validation.deduplicated_script_ids,
                "rejected_scripts": validation.rejected_scripts,
                "rejected_recommendations": validation.rejected_recommendations,
                "replaced_queue": strategic_supersession,
                "retained_recommendation_ids": [script_id for script_id in queue_ids
                    if script_id not in validation.recommended_script_ids],
                "queue": list(self._script_queue),
                "findings": validation.findings,
                "gameplay_plan": staged_plan,
                "memory_updates": memory_updates,
                "memory_update_status": memory_update_status,
                "memory_update_error": memory_update_error,
                "memory_update_compaction": memory_update_compaction,
                "rejected_auxiliary_fields": rejected_auxiliary_fields,
                "strategic_measurements": {"score": validation.score,
                    "indicator_values": validation.indicator_values,
                    "gameplay_failures": validation.gameplay_failures},
                "ignored_response_fields": validation.ignored_response_fields,
                "ignored_response_field_count": validation.ignored_response_field_count,
                "episode_memory": list(self._episode_memory),
                "objective_indicators": list(self._objective_indicators)}
            if writer is not None:
                writer.emit("model.response", event, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
                writer.emit("gcastarter.strategic_scripts", event, elapsed_s=observation.t,
                    correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self._schedule_strategic_debug_dump(submission,
                    {"raw_text": result.get("text"), "parsed": result.get("parsed"),
                     "validation": event}, {"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": "strategic_scripts",
                        "model": self.strategic_model_id,
                        "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                        "reasoning_effort": submission.get("reasoning_effort"),
                        "status": "valid",
                        "response_elapsed_s": observation.t, "request_elapsed_s": latency,
                        "request_started_monotonic": submission.get("request_started_monotonic"),
                        "response_arrived_monotonic": response_arrived,
                        "screenshot_observation_ids": [item["observation_id"]
                            for item in submission.get("image_index", [])]})
        except Exception as exc:
            if application_committed:
                # Trace/debug publication is not part of the gameplay state
                # transaction. A diagnostic sink failure cannot misclassify
                # an already committed response.
                return
            self._strategic_last_validation_error = f"{type(exc).__name__}: {exc}"[:240]
            self._metrics["gcastarter_strategic_validation_errors"] = int(
                self._metrics.get("gcastarter_strategic_validation_errors", 0)) + 1
            if writer is not None:
                writer.emit("model.response", {"request_id": request_id,
                    "request_type": "strategic_scripts", "model": self.strategic_model_id,
                    "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                    "reasoning_effort": submission.get("reasoning_effort"),
                    "status": "invalid",
                    "error": f"{type(exc).__name__}: {exc}"[:240], "latency_s": latency},
                    elapsed_s=observation.t, correlations={"request_id": request_id,
                        "observation_id": submission.get("source_observation_id")}, critical=False)
            if getattr(self, "debug_dump_writer", None) is not None:
                self._schedule_strategic_debug_dump(submission,
                    {"raw_text": result.get("text"), "parsed": result.get("parsed"),
                     "validation_error": f"{type(exc).__name__}: {exc}"[:240]},
                    {"episode_id": observation.episode_id,
                        "observation_id": submission.get("source_observation_id"),
                        "request_id": request_id, "request_type": "strategic_scripts",
                        "model": self.strategic_model_id,
                        "strategic_prompt_variant": submission.get("strategic_prompt_variant"),
                        "status": "invalid",
                        "response_elapsed_s": observation.t, "request_elapsed_s": latency,
                        "request_started_monotonic": submission.get("request_started_monotonic"),
                        "response_arrived_monotonic": response_arrived,
                        "screenshot_observation_ids": [item["observation_id"]
                            for item in submission.get("image_index", [])]})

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

    @staticmethod
    def _record_duration_frames(record: Mapping[str, Any], key: str,
                                duration_key: str, fps: float) -> int:
        if not isinstance(record, Mapping) and callable(getattr(record, "to_dict", None)):
            record = record.to_dict()
        value = record.get(key)
        if isinstance(value, (int, float)):
            return int(value)
        duration_ms = record.get(duration_key)
        return (quantize_duration_frames(float(duration_ms), fps)
            if isinstance(duration_ms, (int, float)) else 0)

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
        scheduler = getattr(self, "_strategic_scheduler_task", None)
        if (scheduler is None or scheduler.done()) and not getattr(self, "cpu_only", False):
            self._ensure_strategic_scheduler_state()
            self._strategic_scheduler_task = asyncio.create_task(
                self._run_strategic_scheduler(), name="gcastarter-strategic-scheduler")
            self._strategic_scheduler_task.add_done_callback(
                self._strategic_scheduler_finished)
            self._trace_strategic_scheduler_state("scheduler_started", observation)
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
        target_entities = (self._update_target_visual_entities(observation, bytes(image))
            if str(getattr(self, "strategic_prompt_variant", "v1")) == "v7" else [])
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
                    target_navigation = None
                    if str(getattr(self, "strategic_prompt_variant", "v1")) == "v7":
                        navigator = getattr(self, "target_navigator", None)
                        if navigator is not None:
                            resource_progress = any(isinstance(row, Mapping) and
                                isinstance(row.get("delta"), (int, float)) and
                                float(row["delta"]) > 0 for row in indicator_changes)
                            target_navigation = navigator.observe(target_entities,
                                now_s=float(observation.t),
                                collected=resource_progress and isinstance(
                                    getattr(self, "_active_target", None), Mapping) and
                                    str(self._active_target.get("target_type", "")).casefold() == "resource")
                            if target_navigation.get("state") != "idle":
                                self._emit_debug_event("gcastarter.target_navigation", {
                                    "state": target_navigation.get("state"),
                                    "target_id": (self._active_target or {}).get("target_id")
                                        if isinstance(self._active_target, Mapping) else None,
                                    "player_located": target_navigation.get("player") is not None,
                                    "target_located": target_navigation.get("target") is not None,
                                    "movement_selected": bool(target_navigation.get("action")),
                                    "source_observation_id": getattr(observation,
                                        "observation_id", None),
                                    "source_timestamp_s": float(observation.t)})
                    target_navigation_active = bool(target_navigation and
                        target_navigation.get("state") not in {"idle", "player_unlocated",
                            "target_unlocated", "movement_timeout"})
                    if target_navigation and target_navigation.get("action"):
                        direction_key = str(target_navigation["action"].get("keys", [""])[0])
                        generated_id = "target-nav-" + re.sub(
                            r"[^a-z0-9_.:-]+", "-", direction_key.casefold())
                        try:
                            candidate = action_to_script(target_navigation["action"],
                                script_id=generated_id, viewport=self._viewport)
                            selected_script = self._script_library.register_cpu_script(candidate)
                            selected_id = selected_script["script_id"]
                            selected_details = {"mechanism": "target_navigation",
                                "target_id": (getattr(self, "_active_target", {}) or {}).get("target_id"),
                                "target_state": target_navigation.get("state")}
                        except (TypeError, ValueError, AttributeError):
                            selected_script = None
                            selected_id = ""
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
                    for _attempt in range(0 if target_navigation_active else max_selection_attempts):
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

