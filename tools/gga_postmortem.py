"""Trace-backed, screenshot-reviewed post-mortem reports for GGA evaluations."""

from __future__ import annotations

import json
import math
import re
from pathlib import Path
import statistics
from typing import Any, Iterable, Mapping

from jsonschema import Draft202012Validator


MAX_SCREENSHOTS_PER_EPISODE = 24
STRATEGIC_FRESHNESS_WINDOW_S = 10.0
POSTMORTEM_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "state_assessments": {"type": "array", "items": {
            "type": "object", "properties": {
                "screenshot_id": {"type": "string"},
                "state": {"type": "string", "enum": [
                    "start_screen", "menu", "active_gameplay", "death_or_restart", "unknown"]},
                "visible_progress": {"type": "boolean"},
                "action_correlated_change": {"type": "boolean"},
                "summary": {"type": "string"},
            }, "required": ["screenshot_id", "state", "visible_progress",
                "action_correlated_change", "summary"],
            "additionalProperties": False,
        }},
        "execution_assessments": {"type": "array", "items": {
            "type": "object", "properties": {
                "execution_id": {"type": "string", "minLength": 1},
                "script_id": {"type": "string", "minLength": 1},
                "outcome": {"type": "string", "enum": [
                    "effective", "ineffective", "neutral", "uncertain"]},
                "explanation": {"type": "string", "minLength": 1},
                "supporting_observation_ids": {"type": "array", "items": {
                    "type": "string"}, "uniqueItems": True},
            }, "required": ["execution_id", "script_id", "outcome", "explanation",
                "supporting_observation_ids"], "additionalProperties": False,
        }},
        "problems": {"type": "array", "items": {
            "type": "object", "properties": {
                "category": {"type": "string", "enum": [
                    "start_screen", "death_or_restart", "menus",
                    "repeating_actions_no_visible_result", "no_input_active_gameplay", "other"]},
                "start_s": {"type": "number", "minimum": 0},
                "end_s": {"type": "number", "minimum": 0},
                "duration_s": {"type": "number", "minimum": 0},
                "description": {"type": "string"},
                "screenshot_ids": {"type": "array", "items": {"type": "string"},
                    "uniqueItems": True},
                "execution_ids": {"type": "array", "items": {"type": "string"},
                    "uniqueItems": True},
                "confirmed_cause": {"type": ["string", "null"]},
                "cause_confidence": {"type": "string", "enum": ["confirmed", "likely", "unknown"]},
            }, "required": ["category", "start_s", "end_s", "duration_s", "description",
                "screenshot_ids", "execution_ids", "confirmed_cause", "cause_confidence"],
            "additionalProperties": False,
        }},
        "overall_summary": {"type": "string"},
        "strategic_memory_analysis": {"type": "object", "properties": {
            "useful_discoveries": {"type": "string"},
            "redundant_or_stale_information": {"type": "string"},
            "incorrect_observations": {"type": "string"},
            "useful_knowledge_retained": {"type": "string"},
            "recommended_improvements": {"type": "string"},
        }, "required": ["useful_discoveries", "redundant_or_stale_information",
            "incorrect_observations", "useful_knowledge_retained",
            "recommended_improvements"], "additionalProperties": False},
    }, "required": ["state_assessments", "execution_assessments", "problems", "overall_summary",
        "strategic_memory_analysis"],
    "additionalProperties": False,
}

_SYSTEM_PROMPT = """You are a gameplay post-mortem analyst. Use only the supplied screenshots, public game context, and execution trace excerpts. Analyze visual state changes over time and identify concrete periods of ineffective gameplay. Screenshot-based intervals are approximate and must be bounded by adjacent sample times. Cite only supplied screenshot IDs and execution IDs from the reported interval. Mark a cause confirmed only when visible evidence and executed inputs establish it; otherwise use likely or unknown. Distinguish no input during active gameplay from intentional waiting, menus, pauses, and lifecycle screens. Label a start screen only before the first active gameplay; a title/restart screen after active gameplay is death_or_restart. For each screenshot, mark action_correlated_change true only when the specific inputs executed between this screenshot and its predecessor plausibly caused an objective-relevant change. Score/resource increases, passive accumulation, camera motion, and unrelated animation do not establish that an action was effective. Judge each repeated action against what that action was intended to accomplish. Preserve explicit blocking/failure evidence when unrelated progress occurs; when the causal link or intended outcome is unclear, report uncertainty instead of inferring effectiveness. Assess every verified script execution exactly once using its physical execution evidence and available before/after screenshots. Use uncertain when outcome attribution is not supported; do not treat temporal overlap or pixel change alone as proof of effectiveness. Cite only supporting observation IDs supplied for that execution. Return only the required structured JSON."""


def _payload(event: Mapping[str, Any]) -> Mapping[str, Any]:
    value = event.get("payload")
    payload = value if isinstance(value, Mapping) else {}
    correlations = event.get("correlations")
    return {**(correlations if isinstance(correlations, Mapping) else {}), **payload}


def _correlations(event: Mapping[str, Any]) -> Mapping[str, Any]:
    value = event.get("correlations")
    return value if isinstance(value, Mapping) else {}


def _time(event: Mapping[str, Any]) -> float | None:
    for key in ("elapsed_gameplay_s", "elapsed_s"):
        value = event.get(key)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return max(0.0, float(value))
    return None


def _request_id(event: Mapping[str, Any]) -> str | None:
    value = _payload(event).get("request_id") or _correlations(event).get("request_id")
    return str(value) if value is not None else None


def _is_strategic_request(event: Mapping[str, Any]) -> bool:
    request_type = str(_payload(event).get("request_type") or "").casefold()
    return "strateg" in request_type or request_type in {"agent57_strategy", "gcastarter_coaching"}


def _percentile95(values: list[float]) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return ordered[max(0, math.ceil(len(ordered) * 0.95) - 1)]


def _prompt_block(prompt: str, heading: str, next_heading: str) -> str:
    start = prompt.find(heading)
    if start < 0:
        return ""
    start += len(heading)
    end = prompt.find(next_heading, start)
    return prompt[start:end].strip() if end >= 0 else prompt[start:].strip()


def collect_strategic_memory_evidence(events: Iterable[Mapping[str, Any]],
                                      artifact_root: Path, *,
                                      episode_id: str) -> list[dict[str, Any]]:
    """Pair strategic findings with their exact prompt memory and later execution evidence."""
    rows = [dict(event) for event in events]
    requests: dict[str, Mapping[str, Any]] = {}
    responses: dict[str, Mapping[str, Any]] = {}
    strategic_events: dict[str, Mapping[str, Any]] = {}
    for event in rows:
        event_type = str(event.get("event_type") or "")
        request_id = _request_id(event)
        if not request_id:
            continue
        if event_type in {"model.request.created", "model.request", "vlm.request"} and _is_strategic_request(event):
            requests[request_id] = event
        elif event_type in {"model.response", "vlm.response", "gcastarter.codex.inference"} and _is_strategic_request(event):
            responses[request_id] = event
        elif event_type == "gcastarter.strategic_scripts":
            strategic_events[request_id] = event

    root = Path(artifact_root).resolve()
    debug_references: dict[str, tuple[Path, Mapping[str, Any]]] = {}
    debug_root = root / "gcastarter_debug"
    if debug_root.is_dir():
        for event_path in debug_root.glob("*/events.jsonl"):
            for line in event_path.read_text(encoding="utf-8").splitlines():
                try:
                    sidecar_event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if (not isinstance(sidecar_event, Mapping) or
                        sidecar_event.get("episode_id") != episode_id or
                        sidecar_event.get("event_type") not in {"vlm.request", "vlm.response"}):
                    continue
                sidecar_payload = _payload(sidecar_event)
                request_id = sidecar_event.get("request_id") or sidecar_payload.get("request_id")
                if request_id:
                    previous_ref = debug_references.get(str(request_id), (event_path.parent, {}))
                    debug_references[str(request_id)] = (event_path.parent,
                        {**previous_ref[1], **sidecar_payload})

    execution_feedback: dict[str, list[Mapping[str, Any]]] = {}
    for event in rows:
        if event.get("event_type") != "action.execution_feedback":
            continue
        payload = _payload(event)
        observation_id = (payload.get("pre_action_observation_id") or
            payload.get("source_observation_id") or _correlations(event).get("observation_id"))
        if observation_id:
            execution_feedback.setdefault(str(observation_id), []).append(payload)

    result = []
    prior_findings = ""
    responses_in_order = sorted(responses.items(),
        key=lambda item: _time(item[1]) if _time(item[1]) is not None else math.inf)
    for request_id, response_event in responses_in_order:
        response_payload = _payload(response_event)
        debug_directory, debug_payload = debug_references.get(request_id, (None, {}))
        prompt_data: Mapping[str, Any] = {}
        answer_data: Mapping[str, Any] = {}
        if debug_directory is not None:
            prompt_ref = Path(str(debug_payload.get("prompt_ref") or "")).name
            response_ref = Path(str(debug_payload.get("response_ref") or "")).name
            if prompt_ref:
                candidate = debug_directory / prompt_ref
                if candidate.is_file():
                    try:
                        value = json.loads(candidate.read_text(encoding="utf-8"))
                        prompt_data = value if isinstance(value, Mapping) else {}
                    except (json.JSONDecodeError, OSError):
                        pass
            if response_ref:
                candidate = debug_directory / response_ref
                if candidate.is_file():
                    try:
                        value = json.loads(candidate.read_text(encoding="utf-8"))
                        answer_data = value if isinstance(value, Mapping) else {}
                    except (json.JSONDecodeError, OSError):
                        pass

        findings = response_payload.get("findings")
        parsed_answer = answer_data.get("parsed")
        if not isinstance(findings, str) and isinstance(parsed_answer, Mapping):
            findings = parsed_answer.get("findings")
        if not isinstance(findings, str):
            findings = _payload(strategic_events.get(request_id, {})).get("findings")
        if not isinstance(findings, str) or not findings.strip():
            continue
        request_event = requests.get(request_id, {})
        request_payload = _payload(request_event)
        sidecar_prompt = str(prompt_data.get("prompt") or "")
        previous_start = sidecar_prompt.find("Previous findings (max ")
        previous = ""
        if previous_start >= 0:
            previous_start = sidecar_prompt.find("\n", previous_start)
            if previous_start >= 0:
                previous_end = sidecar_prompt.find("\n\n", previous_start + 1)
                previous = sidecar_prompt[previous_start + 1:previous_end if previous_end >= 0 else None].strip()
        if not previous:
            previous = prior_findings or "None yet"
        history_available = request_payload.get("execution_history_available")
        history_value = request_payload.get("execution_history_submitted")
        if isinstance(history_available, bool):
            history_available = history_available and isinstance(history_value, list)
        else:
            # Older traces did not record the structured request field. Keep
            # their execution history explicitly unavailable; never infer it
            # by scraping prompt prose.
            history_available = False
        execution_history = ([dict(item) for item in history_value
            if isinstance(item, Mapping)] if history_available else None)
        strategic_payload = _payload(strategic_events.get(request_id, {}))
        request_screenshots = request_payload.get("screenshot_observation_ids", [])
        if not request_screenshots:
            request_screenshots = [item.get("observation_id") for item in prompt_data.get("images", [])
                                   if isinstance(item, Mapping) and item.get("observation_id")]
        selected_scripts = []
        for arbitration in rows:
            if arbitration.get("event_type") != "gcastarter.script_arbitration":
                continue
            payload = _payload(arbitration)
            arbitration_request_id = (payload.get("request_id") or
                _correlations(arbitration).get("request_id"))
            if (str(arbitration_request_id or "") != str(request_id) or
                    payload.get("selected_source") not in {
                        "gcastarter_strategic_script", "gcastarter_lifecycle_script"}):
                continue
            arbitration_time = _time(arbitration)
            observation_id = (payload.get("observation_id") or
                              _correlations(arbitration).get("observation_id"))
            feedback = execution_feedback.get(str(observation_id), []) if observation_id else []
            confirmed = any(item.get("state") in {"completed", "complete", "succeeded"} and
                item.get("actual_input") is True for item in feedback)
            selected_scripts.append({"script_id": payload.get("script_id"),
                "request_id": arbitration_request_id,
                "script_execution_id": payload.get("script_execution_id"),
                "observation_id": observation_id, "elapsed_s": arbitration_time,
                "physical_execution_confirmed": confirmed})
        result.append({"response_id": response_payload.get("response_id") or request_id,
            "request_id": request_id,
            "source_observation_id": response_payload.get("source_observation_id") or
                request_payload.get("source_observation_id") or _correlations(request_event).get("observation_id"),
            "source_time_s": _time(request_event), "response_time_s": _time(response_event),
            "status": response_payload.get("status") or _payload(debug_references.get(request_id, (None, {}))[1]).get("status"),
            "request_screenshot_ids": request_screenshots,
            "previous_findings": previous[:4000],
            "execution_history_available": history_available,
            "execution_history_submitted": execution_history,
            "current_findings": findings[:6000],
            "recommended_script_ids": response_payload.get("recommended_script_ids") or
                strategic_payload.get("recommended_script_ids") or [],
            "new_script_ids": [item.get("script_id") for item in
                (parsed_answer.get("new_scripts", []) if isinstance(parsed_answer, Mapping) else [])
                if isinstance(item, Mapping) and item.get("script_id")],
            "registered_script_ids": response_payload.get("registered_script_ids") or
                strategic_payload.get("registered_script_ids") or [],
            "strategic_scripts_executed": selected_scripts})
        prior_findings = findings
    return result


def _input_from_action(action: Mapping[str, Any]) -> tuple[set[str], set[str], int]:
    keys: set[str] = set()
    buttons: set[str] = set()
    wheel = 0
    if isinstance(action.get("keys"), list):
        keys.update(str(value) for value in action["keys"])
    if isinstance(action.get("buttons"), list):
        buttons.update(str(value) for value in action["buttons"])
    if isinstance(action.get("mouse_buttons"), list):
        buttons.update(str(value) for value in action["mouse_buttons"])
    if isinstance(action.get("wheel"), (int, float)):
        wheel += int(action["wheel"])
    steps = action.get("steps")
    if isinstance(steps, list):
        for step in steps:
            if isinstance(step, Mapping):
                child_keys, child_buttons, child_wheel = _input_from_action(step)
                keys.update(child_keys)
                buttons.update(child_buttons)
                wheel += child_wheel
    return keys, buttons, wheel


def _execution_inputs(event: Mapping[str, Any]) -> tuple[set[str], set[str], int]:
    keys: set[str] = set()
    buttons: set[str] = set()
    wheel = 0
    for action in _payload(event).get("actions", []):
        if isinstance(action, Mapping):
            action_keys, action_buttons, action_wheel = _input_from_action(action)
            keys.update(action_keys)
            buttons.update(action_buttons)
            wheel += action_wheel
    return keys, buttons, wheel


def _action_description(action: Mapping[str, Any]) -> dict[str, Any]:
    keys, buttons, wheel = _input_from_action(action)
    steps = []
    for step in action.get("steps", []):
        if not isinstance(step, Mapping):
            continue
        step_keys, step_buttons, step_wheel = _input_from_action(step)
        state = {"keys": sorted(step_keys), "buttons": sorted(step_buttons),
            "wheel": step_wheel,
            "mouse_position": step.get("mouse_position", step.get("position")),
            "mouse_delta": step.get("mouse_delta", step.get("mouse_move"))}
        duration_ms = int(step.get("duration_ms") or 0)
        if steps and {key: value for key, value in steps[-1].items() if key != "duration_ms"} == state:
            steps[-1]["repeat_count"] += 1
            steps[-1]["duration_ms"] += duration_ms
        else:
            steps.append({**state, "duration_ms": duration_ms, "repeat_count": 1})
    return {"action": action.get("action"), "keys": sorted(keys),
        "buttons": sorted(buttons), "wheel": wheel,
        "mouse_position": action.get("mouse_position", action.get("position")),
        "mouse_delta": action.get("mouse_delta", action.get("mouse_move")),
        "steps": steps}


def _without_timing(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {key: _without_timing(item) for key, item in value.items()
                if key not in {"duration_ms", "repeat_count"}}
    if isinstance(value, list):
        return [_without_timing(item) for item in value]
    return value


def calculate_trace_metrics(events: Iterable[Mapping[str, Any]], *,
                            duration_s: float | None = None) -> dict[str, Any]:
    """Calculate model and execution metrics without visual/model inference."""
    from agents._gcastarter.execution_verification import verify_trace_script_steps

    rows = [dict(event) for event in events]
    requests: dict[str, Mapping[str, Any]] = {}
    responses: dict[str, Mapping[str, Any]] = {}
    for event in rows:
        event_type = event.get("event_type")
        request_id = _request_id(event)
        if not request_id or not _is_strategic_request(event):
            continue
        if event_type in {"model.request.created", "model.request", "vlm.request"}:
            requests[request_id] = event
        elif event_type in {"model.response", "vlm.response", "gcastarter.codex.inference"}:
            responses[request_id] = event

    findings_by_request: dict[str, str] = {}
    for event in rows:
        if event.get("event_type") not in {
                "model.response", "vlm.response", "gcastarter.codex.inference",
                "gcastarter.strategic_scripts"}:
            continue
        request_id = _request_id(event)
        findings = _payload(event).get("findings")
        if request_id and isinstance(findings, str):
            findings_by_request[str(request_id)] = findings
    findings_word_counts = [len(value.split()) for value in findings_by_request.values()]

    latencies: list[float] = []
    failed: list[dict[str, Any]] = []
    timeouts = invalid = response_count = 0
    cancelled = completed_unharvested = 0
    for request_id, event in responses.items():
        payload = _payload(event)
        status = str(payload.get("status") or payload.get("state") or "").casefold()
        if status == "cancelled":
            cancelled += 1
        elif status == "completed_unharvested":
            completed_unharvested += 1
        if payload.get("model_response_received") is True or status in {
                "valid", "empty", "completed", "completed_empty", "invalid"}:
            response_count += 1
            latency = payload.get("latency_s", payload.get("response_latency_s"))
            if isinstance(latency, (int, float)) and not isinstance(latency, bool) and latency >= 0:
                latencies.append(float(latency))
        if status in {"timeout", "timed_out"}:
            timeouts += 1
            failed.append({"request_id": request_id, "status": status,
                "error": payload.get("error")})
        elif status in {"failed", "error"}:
            failed.append({"request_id": request_id, "status": status,
                "error": payload.get("error")})
        elif status in {"invalid", "rejected"}:
            invalid += 1
            failed.append({"request_id": request_id, "status": status,
                "error": payload.get("error")})
    for request_id in requests.keys() - responses.keys():
        failed.append({"request_id": request_id, "status": "unanswered", "error": None})

    episode_end = (max((_time(event) or 0.0 for event in rows), default=0.0)
                   if duration_s is None else max(0.0, float(duration_s)))
    def _physical_dispatch_time(event: Mapping[str, Any]) -> float | None:
        payload = _payload(event)
        game_time = payload.get("input_dispatch_game_time_s")
        if isinstance(game_time, (int, float)) and not isinstance(game_time, bool):
            return float(game_time)
        frame = payload.get("input_dispatch_frame")
        frame_ms = payload.get("frame_duration_ms")
        if (isinstance(frame, (int, float)) and isinstance(frame_ms, (int, float)) and
                not isinstance(frame, bool) and not isinstance(frame_ms, bool)):
            return float(frame) * float(frame_ms) / 1000.0
        return None

    activity_events = []
    for event in rows:
        kind = event.get("event_type")
        if kind == "input.dispatched":
            physical_time = _physical_dispatch_time(event)
            if physical_time is not None:
                activity_events.append((physical_time, event))
        elif kind == "action.execution_feedback":
            payload = _payload(event)
            has_held_state = "held_keys" in payload or "held_buttons" in payload
            if payload.get("actual_input") is True or has_held_state:
                # Held-state snapshots include authoritative release states even
                # when the release command itself carries no new input event.
                observed_time = _time(event)
                if observed_time is not None:
                    activity_events.append((float(observed_time), event))
    activity_events.sort(key=lambda pair: pair[0])
    held_keys: set[str] = set()
    held_buttons: set[str] = set()
    hold_start: float | None = None
    active_ranges: list[tuple[float, float]] = []
    activity_points: list[float] = []
    for at, event in activity_events:
        at = float(at)
        payload = _payload(event)
        event_type = str(event.get("event_type") or "")
        if event_type == "action.execution_feedback":
            prior_active = bool(held_keys or held_buttons)
            if "held_keys" in payload:
                held_keys = {str(value) for value in payload.get("held_keys", ()) or ()}
            if "held_buttons" in payload:
                held_buttons = {str(value) for value in payload.get("held_buttons", ()) or ()}
            current_active = bool(held_keys or held_buttons)
            if not prior_active and current_active:
                hold_start = at
            elif prior_active and not current_active and hold_start is not None:
                active_ranges.append((hold_start, at))
                hold_start = None
            if not current_active and payload.get("actual_input") is True:
                activity_points.append(at)
            continue
        name = str(payload.get("event") or "").casefold()
        prior_active = bool(held_keys or held_buttons)
        state = payload.get("physical_input_state")
        if isinstance(state, Mapping):
            held_keys = {str(value) for value in state.get("keys", ()) or ()}
            held_buttons = {str(value) for value in state.get(
                "buttons", state.get("mouse_buttons", ())) or ()}
        else:
            if event_type == "action.execution_feedback":
                if "held_keys" in payload:
                    held_keys = {str(value) for value in payload.get("held_keys", ()) or ()}
                if "held_buttons" in payload:
                    held_buttons = {str(value) for value in payload.get("held_buttons", ()) or ()}
            elif name == "keydown" and payload.get("key"):
                held_keys.add(str(payload["key"]))
            elif name == "keyup" and payload.get("key"):
                held_keys.discard(str(payload["key"]))
            elif name == "mousedown":
                held_buttons.add(str(payload.get("button") or "left"))
            elif name == "mouseup":
                held_buttons.discard(str(payload.get("button") or "left"))
        current_active = bool(held_keys or held_buttons)
        if not prior_active and current_active:
            hold_start = at
        elif prior_active and not current_active and hold_start is not None:
            active_ranges.append((hold_start, at))
            hold_start = None
        if event_type == "input.dispatched" and name in {"mousemove", "wheel"}:
            activity_points.append(at)
    if bool(held_keys or held_buttons) and hold_start is not None:
        active_ranges.append((hold_start, episode_end))
    input_times = sorted(set(at for at, event in activity_events
        if event.get("event_type") == "input.dispatched" or
        _payload(event).get("actual_input") is True))
    activity = sorted([*active_ranges, *((point, point) for point in activity_points)])
    merged_activity: list[list[float]] = []
    for start, end in activity:
        if merged_activity and start <= merged_activity[-1][1]:
            merged_activity[-1][1] = max(merged_activity[-1][1], end)
        else:
            merged_activity.append([start, end])
    no_input_intervals = []
    previous_input = 0.0
    for start, end in [*merged_activity, [episode_end, episode_end]]:
        if start - previous_input >= 1.0:
            no_input_intervals.append({"start_s": previous_input, "end_s": start,
                "duration_s": start - previous_input,
                "classification": "visual_review_required_active_state"})
        previous_input = max(previous_input, end)

    repeated_groups: dict[str, list[Mapping[str, Any]]] = {}
    for event in rows:
        if event.get("event_type") != "action.execution" or _payload(event).get("state") != "started":
            continue
        execution_id = _payload(event).get("execution_id") or _correlations(event).get("execution_id")
        signature = [_action_description(action) for action in _payload(event).get("actions", [])
                     if isinstance(action, Mapping)]
        if signature:
            key = json.dumps(_without_timing(signature), sort_keys=True, separators=(",", ":"))
            repeated_groups.setdefault(key, []).append({"execution_id": str(execution_id or ""),
                "elapsed_s": _time(event) or 0.0})
    repeated_action_candidates = []
    for signature, items in repeated_groups.items():
        clusters = []
        current = []
        for item in items:
            if current and item["elapsed_s"] - current[-1]["elapsed_s"] > 5.0:
                clusters.append(current)
                current = []
            current.append(item)
        if current:
            clusters.append(current)
        for cluster in clusters:
            start, end = cluster[0]["elapsed_s"], cluster[-1]["elapsed_s"]
            if len(cluster) < 5 or end - start < 1.0:
                continue
            repeated_action_candidates.append({"start_s": start, "end_s": end,
                "duration_s": end - start, "count": len(cluster),
                "execution_ids": [item["execution_id"] for item in cluster if item["execution_id"]],
                "action_signature": json.loads(signature),
                "visual_result_check_required": True})

    execution_events: dict[str, Mapping[str, Any]] = {}
    native_execution_status: dict[str, str] = {}
    feedback: dict[str, list[Mapping[str, Any]]] = {}
    physical_dispatches: dict[str, list[Mapping[str, Any]]] = {}
    execution_failures: set[str] = set()
    for event in rows:
        event_type = str(event.get("event_type") or "")
        payload = _payload(event)
        execution_id = payload.get("execution_id") or _correlations(event).get("execution_id")
        state = str(payload.get("state") or "").casefold()
        if event_type == "action.execution" and execution_id:
            if state in {"completed", "failed", "interrupted", "cancelled", "error", "timeout"}:
                native_execution_status[str(execution_id)] = state
            if state == "started" or str(execution_id) not in execution_events:
                execution_events[str(execution_id)] = event
            if state in {"failed", "error", "timeout"}:
                execution_failures.add(str(execution_id))
        elif event_type == "action.execution_feedback" and execution_id:
            feedback.setdefault(str(execution_id), []).append(event)
            if state in {"failed", "error", "timeout"}:
                execution_failures.add(str(execution_id))
        elif event_type == "input.dispatched" and execution_id:
            physical_dispatches.setdefault(str(execution_id), []).append(payload)
        elif event_type in {"runtime.action_error", "action.execution_error"}:
            execution_failures.add(str(execution_id or event.get("event_id") or len(execution_failures)))

    discrepancies = []
    for execution_id, event in execution_events.items():
        if _payload(event).get("script_execution_id"):
            continue
        sent_keys, sent_buttons, sent_wheel = _execution_inputs(event)
        physical = physical_dispatches.get(execution_id, [])
        if not physical and not (sent_keys or sent_buttons or sent_wheel):
            continue
        actual_keys = {str(item.get("key")) for item in physical if item.get("event") == "keydown"}
        actual_buttons = {str(item.get("button")) for item in physical if item.get("event") == "mousedown"}
        actual_wheel = sum(int(item.get("delta_y", 0) or 0) for item in physical
                           if item.get("event") == "wheel")
        missing_keys = sorted(sent_keys - actual_keys)
        missing_buttons = sorted(sent_buttons - actual_buttons)
        wheel_mismatch = bool(sent_wheel and sent_wheel != actual_wheel)
        if missing_keys or missing_buttons or wheel_mismatch:
            discrepancies.append({"execution_id": execution_id,
                "elapsed_s": _time(event), "missing_keys": missing_keys,
                "missing_buttons": missing_buttons, "wheel_mismatch": wheel_mismatch,
                "requested_wheel": sent_wheel, "observed_wheel": actual_wheel,
                "actual_input_confirmed": bool(physical),
                "native_execution_status": native_execution_status.get(execution_id, "unverified"),
                "physical_dispatch_ids": [item.get("physical_dispatch_id") for item in physical
                    if item.get("physical_dispatch_id")]})

    rejected_script_ids: set[str] = set()
    for event in responses.values():
        rejected = _payload(event).get("rejected_scripts")
        if isinstance(rejected, Mapping):
            rejected_script_ids.update(str(key) for key in rejected)
    durations = [float(value) for value in latencies]
    verified_script_steps = [record.to_dict() for record in verify_trace_script_steps(rows)]
    return {
        "strategic_llm": {
            "request_count": len(requests), "response_count": response_count,
            "failed_count": sum(item["status"] in {"failed", "error"} for item in failed),
            "timeout_count": timeouts, "invalid_response_count": invalid,
            "cancelled_count": cancelled,
            "completed_unharvested_count": completed_unharvested,
            "terminal_count": len(responses),
            "unanswered_count": sum(item["status"] == "unanswered" for item in failed),
            "findings_count": len(findings_word_counts),
            "average_findings_words": (statistics.fmean(findings_word_counts)
                if findings_word_counts else None),
            "latency_s": {"count": len(durations),
                "mean": statistics.fmean(durations) if durations else None,
                "p95": _percentile95(durations), "max": max(durations) if durations else None},
            "errors": failed,
        },
        "script_execution": {
            "validation_failure_count": len(rejected_script_ids) + invalid,
            "rejected_script_ids": sorted(rejected_script_ids),
            "invalid_response_request_ids": sorted(request_id for request_id, event in responses.items()
                if str(_payload(event).get("status") or _payload(event).get("state") or "").casefold()
                in {"invalid", "rejected"}),
            "execution_failure_count": len(execution_failures),
            "execution_failure_ids": sorted(execution_failures),
            "verified_steps": verified_script_steps,
            "step_status_counts": {status: sum(row["status"] == status
                for row in verified_script_steps)
                for status in ("completed", "partial", "mismatch", "failed", "interrupted", "unverified")},
            "requested_executed_discrepancies": discrepancies,
        },
        "input_activity": {"confirmed_input_observation_count": len(input_times),
            "no_input_intervals_requiring_visual_state_check": no_input_intervals,
            "repeated_action_candidates_requiring_visual_result_check": repeated_action_candidates},
    }


def prepare_visual_evidence(events: Iterable[Mapping[str, Any]], artifact_root: Path, *,
                            game_id: str, duration_s: float,
                            max_screenshots: int = MAX_SCREENSHOTS_PER_EPISODE) -> dict[str, Any]:
    """Pair retained images with nearby dispatched actions for the vision review."""
    rows = [dict(event) for event in events]
    root = Path(artifact_root).resolve()
    captures = []
    for event in rows:
        if event.get("event_type") not in {"evidence.screenshot_retained", "observation.captured",
                                            "observation.available"}:
            continue
        payload = _payload(event)
        screenshot_id = str(payload.get("observation_id") or _correlations(event).get("observation_id") or "")
        raw_path = payload.get("path") or payload.get("screenshot") or event.get("screenshot_ref")
        if not screenshot_id or not raw_path:
            continue
        path = (root / str(raw_path)).resolve()
        if not path.is_file():
            continue
        captures.append({"screenshot_id": screenshot_id, "elapsed_s": _time(event) or 0.0,
                         "image_path": str(path)})
    captures.sort(key=lambda row: row["elapsed_s"])
    screenshot_limit = max(1, int(max_screenshots))
    if len(captures) > screenshot_limit:
        if screenshot_limit == 1:
            captures = [captures[0]]
        else:
            indices = sorted({round(index * (len(captures) - 1) /
                                (screenshot_limit - 1)) for index in range(screenshot_limit)})
            captures = [captures[index] for index in indices]

    actual_inputs: dict[str, dict[str, Any]] = {}
    for event in rows:
        if event.get("event_type") != "action.execution_feedback":
            continue
        payload = _payload(event)
        if payload.get("actual_input") is not True:
            continue
        execution_id = str(payload.get("execution_id") or _correlations(event).get("execution_id") or "")
        if not execution_id:
            continue
        actual = actual_inputs.setdefault(execution_id, {"confirmed": True,
            "keys": set(), "buttons": set(), "wheel": 0})
        actual["keys"].update(str(value) for value in payload.get("held_keys") or [])
        actual["buttons"].update(str(value) for value in payload.get("held_buttons") or [])
        actual["wheel"] += int(payload.get("wheel", payload.get("scroll_delta", 0)) or 0)

    action_events = []
    for event in rows:
        if event.get("event_type") != "action.execution":
            continue
        payload = _payload(event)
        if payload.get("state") != "started":
            continue
        execution_id = str(payload.get("execution_id") or _correlations(event).get("execution_id") or "")
        if not execution_id:
            continue
        keys, buttons, wheel = _execution_inputs(event)
        observed = actual_inputs.get(execution_id, {"confirmed": False,
            "keys": set(), "buttons": set(), "wheel": 0})
        action_events.append({"execution_id": execution_id, "elapsed_s": _time(event) or 0.0,
            "keys": sorted(keys), "mouse_buttons": sorted(buttons), "wheel": wheel,
            "actions": [_action_description(action) for action in payload.get("actions", [])
                        if isinstance(action, Mapping)],
            "confirmed_actual_input": observed["confirmed"],
            "actual_held_keys": sorted(observed["keys"]),
            "actual_held_buttons": sorted(observed["buttons"]),
            "actual_wheel": observed["wheel"],
            "controller": payload.get("controller_id")})
    action_events.sort(key=lambda row: row["elapsed_s"])
    score_progression = []
    for event in rows:
        if event.get("event_type") != "evaluator.score":
            continue
        payload = _payload(event)
        score = payload.get("current_score", payload.get("score"))
        if isinstance(score, (int, float)) and not isinstance(score, bool) and _time(event) is not None:
            score_progression.append({"elapsed_s": _time(event), "score": float(score),
                "sample_id": _correlations(event).get("evaluator_sample_id")})
    score_progression.sort(key=lambda row: row["elapsed_s"])
    recognized_gameplay_text = []
    gameplay_failure_assessments = []
    for event in rows:
        payload = _payload(event)
        if event.get("event_type") == "gcastarter.gameplay_text_observation":
            recognized_gameplay_text.append({"source_observation_id": payload.get(
                "source_observation_id"), "source_timestamp_s": payload.get(
                "source_timestamp_s"), "regions": payload.get("regions", []),
                "executions": payload.get("executions", [])})
        elif event.get("event_type") == "gcastarter.gameplay_failure_assessment":
            gameplay_failure_assessments.append(payload)

    timeline = []
    previous_t = 0.0
    for screenshot in captures:
        current_t = screenshot["elapsed_s"]
        window_actions = [row for row in action_events
                          if previous_t < row["elapsed_s"] <= current_t]
        if not timeline and previous_t == 0:
            window_actions = [row for row in action_events if row["elapsed_s"] <= current_t]
        grouped_actions: dict[str, list[dict[str, Any]]] = {}
        for row in window_actions:
            signature = json.dumps(row["actions"], sort_keys=True, separators=(",", ":"))
            grouped_actions.setdefault(signature, []).append(row)
        action_summaries = []
        for signature, group in grouped_actions.items():
            ids = [row["execution_id"] for row in group]
            representative_ids = ids if len(ids) <= 3 else ids[:2] + ids[-1:]
            action_summaries.append({"start_s": group[0]["elapsed_s"],
                "end_s": group[-1]["elapsed_s"], "count": len(group),
                "execution_ids": representative_ids,
                "requested_action_signature": json.loads(signature),
                "confirmed_physical_input": any(row["confirmed_actual_input"] for row in group),
                "observed_held_keys": sorted({key for row in group for key in row["actual_held_keys"]}),
                "observed_held_buttons": sorted({button for row in group
                    for button in row["actual_held_buttons"]}),
                "observed_wheel": sum(row["actual_wheel"] for row in group)})
        action_summaries.sort(key=lambda row: (-row["count"], row["start_s"]))
        omitted_action_group_count = max(0, len(action_summaries) - 2)
        timeline.append({"screenshot_id": screenshot["screenshot_id"],
            "elapsed_s": current_t, "actions_since_previous_screenshot": action_summaries[:2],
            "omitted_action_group_count": omitted_action_group_count})
        previous_t = current_t
    screenshot_id_set = {str(row["screenshot_id"]) for row in captures}
    verified_executions = []
    score_changes_by_execution: dict[str, list[dict[str, Any]]] = {}
    indicator_changes_by_execution: dict[str, list[dict[str, Any]]] = {}
    for event in rows:
        payload = _payload(event)
        if event.get("event_type") == "gcastarter.score_reward_calculated":
            for execution_id in payload.get("candidate_execution_ids", ()) or ():
                score_changes_by_execution.setdefault(str(execution_id), []).append({
                    "previous_score": payload.get("previous_score"),
                    "current_score": payload.get("current_score"),
                    "score_delta": payload.get("score_delta"),
                    "attribution_status": payload.get("attribution_status"),
                    "observation_id": payload.get("source_observation_id")})
        elif event.get("event_type") == "gcastarter.objective_indicator_change":
            for execution in payload.get("executions", ()) or ():
                if isinstance(execution, Mapping) and execution.get("execution_id"):
                    indicator_changes_by_execution.setdefault(
                        str(execution["execution_id"]), []).append({
                            "indicator_name": payload.get("indicator_name"),
                            "indicator_kind": payload.get("indicator_kind"),
                            "delta": payload.get("delta"),
                            "progress_attribution": payload.get("progress_attribution"),
                            "source_observation_id": payload.get("source_observation_id")})
    for event in rows:
        payload = _payload(event)
        if event.get("event_type") != "gcastarter.gameplay_execution_evidence":
            continue
        execution_id = str(payload.get("execution_id") or payload.get("script_execution_id") or "")
        script_id = str(payload.get("script_id") or "")
        physical_record = payload.get("physical_execution_record")
        physical_record = physical_record if isinstance(physical_record, Mapping) else {}
        if (not execution_id or not script_id or
                payload.get("physical_execution_status") != "completed" or
                payload.get("physical_execution_verified") is False or
                (physical_record and physical_record.get("status") not in {None, "completed"})):
            continue
        support_ids = list(dict.fromkeys(str(value) for value in (
            payload.get("before_observation_id"), payload.get("after_observation_id"),
            payload.get("execution_observation_id"), payload.get("source_observation_id"))
            if value and str(value) in screenshot_id_set))
        pair = ([(str(payload.get("before_observation_id")),
                  str(payload.get("after_observation_id")))]
            if (str(payload.get("before_observation_id") or "") in screenshot_id_set and
                str(payload.get("after_observation_id") or "") in screenshot_id_set) else [])
        visual_change = payload.get("visual_pixel_change")
        verified_executions.append({"execution_id": execution_id, "script_id": script_id,
            "request_id": payload.get("request_id"),
            "physical_execution_status": "completed",
            "physical_execution_record": dict(physical_record),
            "requested_inputs": (physical_record.get("requested_inputs") or
                payload.get("requested_inputs")),
            "actual_duration_ms": physical_record.get("actual_duration_ms"),
            "start_s": _time(event),
            "before_observation_id": payload.get("before_observation_id"),
            "after_observation_id": payload.get("after_observation_id"),
            "supporting_observation_ids": support_ids,
            "screenshot_pairs": [{"before_observation_id": before,
                "after_observation_id": after} for before, after in pair],
            "visual_pixel_changes": ([{"observation_id": payload.get("after_observation_id"),
                "pixel_change": visual_change}] if isinstance(visual_change, (int, float)) else []),
            "score_changes": score_changes_by_execution.get(execution_id, []),
            "indicator_changes": indicator_changes_by_execution.get(execution_id, [])})
    verified_executions.sort(key=lambda row: (row.get("start_s") is None,
        float(row.get("start_s") or 0.0), row["execution_id"]))
    return {"game_id": str(game_id), "duration_s": max(0.0, float(duration_s)),
        "screenshots": captures, "timeline": timeline,
        "score_progression": score_progression,
        "recognized_gameplay_text": recognized_gameplay_text,
        "gameplay_failure_assessments": gameplay_failure_assessments,
        "verified_executions": verified_executions,
        "action_ids": [row["execution_id"] for row in action_events],
        "action_events": action_events}


def analyze_visual_response(value: Any, evidence: Mapping[str, Any]) -> dict[str, Any]:
    Draft202012Validator(POSTMORTEM_SCHEMA).validate(value)
    screenshot_ids = {str(row["screenshot_id"]) for row in evidence.get("screenshots", [])}
    action_ids = {str(value) for value in evidence.get("action_ids", [])}
    eligible_execution_by_id = {str(row.get("execution_id")): row
        for row in evidence.get("verified_executions", ())
        if isinstance(row, Mapping) and row.get("execution_id") and row.get("script_id")}
    duration = float(evidence.get("duration_s") or 0.0)
    assessments = []
    states: dict[str, str] = {}
    screenshot_times = {str(row["screenshot_id"]): float(row["elapsed_s"])
                        for row in evidence.get("screenshots", [])}
    for row in value["state_assessments"]:
        screenshot_id = str(row["screenshot_id"])
        if screenshot_id not in screenshot_ids:
            raise ValueError(f"visual response cites unknown screenshot {screenshot_id!r}")
        if screenshot_id in states:
            raise ValueError(f"visual response repeats screenshot {screenshot_id!r}")
        states[screenshot_id] = row["state"]
        assessments.append({**row, "elapsed_s": screenshot_times[screenshot_id]})
    if set(states) != screenshot_ids:
        missing = sorted(screenshot_ids - set(states))
        raise ValueError(f"visual response omitted screenshot assessment {missing[0]!r}")
    execution_assessments = []
    rejected_execution_assessments = []
    seen_execution_ids = set()
    for item in value.get("execution_assessments", ()):
        execution_id = str(item.get("execution_id") or "")
        source = eligible_execution_by_id.get(execution_id)
        observation_ids = [str(value) for value in item.get(
            "supporting_observation_ids", ())]
        reason = None
        if source is None:
            reason = "execution is not in the verified execution evidence"
        elif execution_id in seen_execution_ids:
            reason = "execution was assessed more than once"
        elif str(item.get("script_id") or "") != str(source.get("script_id")):
            reason = "script ID does not match verified execution"
        elif any(value not in screenshot_ids or value not in set(
                source.get("supporting_observation_ids", ())) for value in observation_ids):
            reason = "supporting observation is unavailable or not linked to execution"
        elif item.get("outcome") != "uncertain" and not observation_ids:
            reason = "non-uncertain outcome lacks supporting screenshots"
        if reason:
            rejected_execution_assessments.append({"execution_id": execution_id,
                "reason": reason})
            continue
        seen_execution_ids.add(execution_id)
        execution_assessments.append({**dict(item),
            "supporting_observation_ids": observation_ids})
    proposed_problems = []
    action_times = {str(row["execution_id"]): float(row["elapsed_s"])
                    for row in evidence.get("action_events", [])}
    ordered_screenshots = sorted(screenshot_times.items(), key=lambda item: item[1])
    previous_screenshot_time = {}
    prior_time = float("-inf")
    for screenshot_id, screenshot_time in ordered_screenshots:
        previous_screenshot_time[screenshot_id] = prior_time
        prior_time = screenshot_time
    sample_tolerance = (duration / max(1, len(ordered_screenshots) - 1) + 1.0
                        if ordered_screenshots else 0.0)
    rejected_problems = []
    for problem in value["problems"]:
        start, end, reported_duration = (float(problem[key]) for key in
                                         ("start_s", "end_s", "duration_s"))
        if end < start or end > duration + 1.0:
            rejected_problems.append({"category": problem["category"],
                "reason": "problem timestamps are outside the episode"})
            continue
        if abs((end - start) - reported_duration) > 0.5:
            rejected_problems.append({"category": problem["category"],
                "reason": "duration does not match start/end"})
            continue
        unknown_screens = set(problem["screenshot_ids"]) - screenshot_ids
        unknown_actions = set(problem["execution_ids"]) - action_ids
        if not problem["screenshot_ids"]:
            rejected_problems.append({"category": problem["category"],
                "reason": "no screenshot evidence cited"})
            continue
        if unknown_screens:
            rejected_problems.append({"category": problem["category"],
                "reason": f"unknown screenshot {sorted(unknown_screens)[0]} cited"})
            continue
        if unknown_actions:
            rejected_problems.append({"category": problem["category"],
                "reason": f"unknown execution {sorted(unknown_actions)[0]} cited"})
            continue
        cited_times = [screenshot_times[screenshot_id] for screenshot_id in problem["screenshot_ids"]]
        if not any(start - sample_tolerance <= time_s <= end + sample_tolerance
                   for time_s in cited_times):
            rejected_problems.append({"category": problem["category"],
                "start_s": start, "end_s": end,
                "reason": "cited screenshots do not overlap the problem interval"})
            continue
        bad_execution = None
        for execution_id in problem["execution_ids"]:
            execution_t = action_times.get(execution_id)
            if execution_t is not None and not start - 5.0 <= execution_t <= end + 5.0:
                bad_execution = execution_id
                break
        if bad_execution is not None:
            rejected_problems.append({"category": problem["category"],
                "start_s": start, "end_s": end,
                "reason": f"execution {bad_execution} falls outside the problem interval"})
            continue
        proposed_problems.append(dict(problem))
    state_durations: dict[str, float] = {}
    assessments.sort(key=lambda row: row["elapsed_s"])
    state_intervals = []
    for index, current in enumerate(assessments):
        next_t = (assessments[index + 1]["elapsed_s"] if index + 1 < len(assessments)
                  else duration)
        if next_t <= current["elapsed_s"]:
            continue
        segment = {"state": current["state"], "start_s": current["elapsed_s"],
            "end_s": min(duration, next_t), "screenshot_ids": [current["screenshot_id"]]}
        if state_intervals and state_intervals[-1]["state"] == segment["state"] and \
                abs(state_intervals[-1]["end_s"] - segment["start_s"]) < 1e-6:
            state_intervals[-1]["end_s"] = segment["end_s"]
            state_intervals[-1]["screenshot_ids"].append(current["screenshot_id"])
        else:
            state_intervals.append(segment)
    state_categories = {"start_screen": "start_screen", "menu": "menus",
                        "death_or_restart": "death_or_restart"}
    problems = []
    for interval in state_intervals:
        state = interval["state"]
        elapsed = interval["end_s"] - interval["start_s"]
        if state != "unknown":
            state_durations[state] = state_durations.get(state, 0.0) + elapsed
        category = state_categories.get(state)
        if category is None or elapsed <= 0:
            continue
        match = next((problem for problem in proposed_problems
            if problem["category"] == category and
            problem["start_s"] <= interval["end_s"] and problem["end_s"] >= interval["start_s"]), None)
        cited_screenshots = list(interval["screenshot_ids"])
        following = next((row for row in assessments
            if abs(row["elapsed_s"] - interval["end_s"]) < 1e-6), None)
        if following is not None:
            cited_screenshots.append(following["screenshot_id"])
        cited_actions = [str(row["execution_id"]) for row in evidence.get("action_events", [])
            if interval["start_s"] <= float(row["elapsed_s"]) <= interval["end_s"]]
        problems.append({"category": category, "start_s": interval["start_s"],
            "end_s": interval["end_s"], "duration_s": elapsed,
            "description": (match["description"] if match else
                f"Sampled screenshots remained in the {state.replace('_', ' ')} state."),
            "screenshot_ids": list(dict.fromkeys(cited_screenshots)),
            "execution_ids": cited_actions[:3] + cited_actions[-2:] if len(cited_actions) > 5
                else cited_actions,
            "confirmed_cause": match["confirmed_cause"] if match else None,
            "cause_confidence": match["cause_confidence"] if match else "unknown"})
    active_intervals = [interval for interval in state_intervals
                        if interval["state"] == "active_gameplay"]
    score_progression = evidence.get("score_progression", [])
    input_activity = evidence.get("input_activity", {})
    repeated_candidates = input_activity.get(
        "repeated_action_candidates_requiring_visual_result_check", [])
    no_input_candidates = input_activity.get(
        "no_input_intervals_requiring_visual_state_check", [])
    for problem in proposed_problems:
        category = problem["category"]
        if category in state_categories.values():
            continue
        if category == "no_input_active_gameplay":
            intersections = [(max(problem["start_s"], gap["start_s"], active["start_s"]),
                              min(problem["end_s"], gap["end_s"], active["end_s"]))
                for gap in no_input_candidates for active in active_intervals]
            intersections = [(start, end) for start, end in intersections if end > start]
            if not intersections:
                continue
            start, end = max(intersections, key=lambda pair: pair[1] - pair[0])
            problem["start_s"], problem["end_s"] = start, end
            problem["duration_s"] = end - start
            nearby_screens = sorted((row for row in evidence.get("screenshots", [])
                if start - sample_tolerance <= float(row["elapsed_s"]) <= end + sample_tolerance),
                key=lambda row: min(abs(float(row["elapsed_s"]) - start),
                                    abs(float(row["elapsed_s"]) - end)))
            if not nearby_screens:
                continue
            problem["screenshot_ids"] = [str(row["screenshot_id"]) for row in nearby_screens[:4]]
            problem["execution_ids"] = [str(row["execution_id"]) for row in
                evidence.get("action_events", []) if start - 5.0 <= float(row["elapsed_s"]) <= end + 5.0]
        elif category == "repeating_actions_no_visible_result":
            relevant_ids = set(problem["execution_ids"])
            correlated_change = any(
                row["action_correlated_change"] and any(
                    execution_id in relevant_ids and
                    previous_screenshot_time.get(str(row["screenshot_id"]), float("inf")) < at <=
                    float(row["elapsed_s"])
                    for execution_id, at in action_times.items())
                for row in assessments
                if problem["start_s"] - sample_tolerance <= row["elapsed_s"] <=
                   problem["end_s"] + sample_tolerance)
            if correlated_change:
                rejected_problems.append({"category": category,
                    "start_s": problem["start_s"], "end_s": problem["end_s"],
                    "reason": "a change plausibly caused by a cited execution is visible"})
                continue
            relevant_candidates = [candidate for candidate in repeated_candidates
                if candidate["start_s"] <= problem["end_s"] and
                candidate["end_s"] >= problem["start_s"] and
                relevant_ids.intersection(candidate["execution_ids"])]
            if not relevant_candidates:
                continue
        problems.append(problem)
    return {"state_assessments": assessments,
        "execution_assessments": execution_assessments,
        "rejected_execution_assessments": rejected_execution_assessments,
        "gameplay_outcome_metrics": _postmortem_outcome_metrics(
            list(eligible_execution_by_id.values()), execution_assessments),
        "state_intervals_approx": state_intervals,
        "state_durations_approx_s": state_durations,
        "problems": problems, "rejected_visual_problems": rejected_problems,
        "overall_summary": value["overall_summary"]}


def summarize_llm_scripts(events: Iterable[Mapping[str, Any]], artifact_root: Path) -> dict[str, Any]:
    """Summarize registered LLM scripts and their later execution from trace/debug evidence."""
    rows = [dict(event) for event in events]
    definitions: dict[tuple[str, str], Mapping[str, Any]] = {}
    for path in Path(artifact_root).glob("gcastarter_debug/**/answer_*.json"):
        try:
            answer = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        request_id = str((answer.get("validation") or {}).get("request_id") or "")
        parsed = answer.get("parsed") or {}
        for script in parsed.get("new_scripts", []):
            if isinstance(script, Mapping) and script.get("script_id"):
                definitions[(request_id, str(script["script_id"]))] = script

    registered: dict[str, dict[str, Any]] = {}
    proposed_count = rejected_count = 0
    for event in rows:
        if event.get("event_type") != "gcastarter.strategic_scripts":
            continue
        payload = _payload(event)
        rejected_count += len(payload.get("rejected_scripts") or {})
        request_id = str(payload.get("request_id") or _correlations(event).get("request_id") or "")
        proposed_count += max(int(payload.get("proposed_script_count", 0) or 0),
            sum(1 for source_request, _script_id in definitions if source_request == request_id))
        event_definitions = {str(item.get("script_id")): item
            for item in payload.get("registered_scripts", []) if isinstance(item, Mapping)}
        for script_id in payload.get("registered_script_ids") or []:
            key = str(script_id)
            script = event_definitions.get(key) or definitions.get((request_id, key), {})
            registered.setdefault(key, {"script_id": key, "steps": list(script.get("steps") or []),
                "selected_count": 0})

    for event in rows:
        payload = _payload(event)
        if event.get("event_type") == "gcastarter.script_arbitration":
            script_id = str(payload.get("script_id") or "")
            if script_id in registered and payload.get("selected_source") == "gcastarter_strategic_script":
                registered[script_id]["selected_count"] += 1
    return {"proposed_count": proposed_count, "registered_count": len(registered),
        "rejected_count": rejected_count, "scripts": list(registered.values())}


def _action_label(row: Mapping[str, Any]) -> str:
    keys = row.get("actual_held_keys") or row.get("keys") or []
    buttons = row.get("actual_held_buttons") or row.get("mouse_buttons") or []
    parts = ["+".join(str(key) for key in keys)] if keys else []
    parts.extend(f"{button} mouse" for button in buttons)
    wheel = row.get("actual_wheel", row.get("wheel", 0))
    if wheel:
        parts.append(f"scroll {wheel:+g}")
    return " + ".join(parts) if parts else "idle"


def _build_prompt(evidence: Mapping[str, Any], metrics: Mapping[str, Any], *,
                  strategic_memory: list[Mapping[str, Any]] | None = None) -> str:
    prompt_metrics = dict(metrics)
    input_activity = dict(metrics.get("input_activity", {}))
    input_activity["repeated_action_candidates_requiring_visual_result_check"] = [
        {**row, "execution_count": len(row.get("execution_ids", [])),
         "execution_ids": row.get("execution_ids", []) if len(row.get("execution_ids", [])) <= 6
            else row.get("execution_ids", [])[:3] + row.get("execution_ids", [])[-2:]}
        for row in input_activity.get("repeated_action_candidates_requiring_visual_result_check", [])]
    prompt_metrics["input_activity"] = input_activity
    return ("Review this completed gameplay evaluation. Screenshot-based durations are approximate.\n"
        "For every problem, give start/end/duration, cite the screenshot IDs and executed action IDs, "
        "and state a confirmed cause only when directly established by those sources. Include observed "
        "start/title screens, death/restart screens, menus, repetitive actions without visible results, "
        "and input-free intervals only when the screenshots show active gameplay. For each screenshot, "
        "set action_correlated_change true when score, objective, player position, or lifecycle changes "
        "relative to the prior sample in a way plausibly affected by input; ignore ambient animation. "
        "A no-input interval "
        "may be intentional; explain the evidence. Do not classify repeated actions as having no result "
        "when an action-correlated change plausibly caused by those exact executions is visible. Passive score/resource "
        "changes, unrelated camera movement and ambient animation do not invalidate an ineffective-action finding. "
        "When cause or intended outcome is unclear, preserve uncertainty. Use the deterministic "
        "metrics for model latency and execution discrepancies; do not estimate or replace them. Compare requested action signatures "
        "with confirmed physical-input feedback when supplied.\n\n"
        f"Game: {evidence['game_id']}\nEpisode duration: {evidence['duration_s']:.2f} seconds\n"
        "Deterministic trace metrics:\n" + json.dumps(prompt_metrics, ensure_ascii=False) +
        "\nTimestamped evaluator score samples:\n" +
        json.dumps(evidence.get("score_progression", []), ensure_ascii=False,
                   separators=(",", ":")) +
        "\nTimestamped screenshots and actions between adjacent samples:\n" +
        json.dumps(evidence["timeline"], ensure_ascii=False, separators=(",", ":")) +
        "\nVerified script executions to assess once each, with physical status, inputs, "
        "timestamps, score/resource changes and linked screenshots:\n" +
        json.dumps(evidence.get("verified_executions", []), ensure_ascii=False,
                   separators=(",", ":")) +
        "\nTrace-derived input gaps and repeated-action candidates that need visual confirmation:\n" +
        json.dumps(input_activity, ensure_ascii=False,
                   separators=(",", ":")) +
        "\nPP-OCR recognized gameplay text and explicit failure-message assessments, including "
        "source observations and associated script executions:\n" +
        json.dumps({"recognized_text": evidence.get("recognized_gameplay_text", []),
            "failure_assessments": evidence.get("gameplay_failure_assessments", [])},
            ensure_ascii=False, separators=(",", ":")) +
        "\nStrategic LLM findings, exact preceding memory and subsequent responses (chronological):\n" +
        json.dumps({"reviewed_screenshot_ids": [row["screenshot_id"]
            for row in evidence.get("screenshots", [])],
            "responses": strategic_memory or []}, ensure_ascii=False, separators=(",", ":")) +
        "\nAnalyze actual findings against their previous findings, request screenshot IDs, submitted execution "
        "history, available screenshots and later findings. Distinguish supported observations from assumptions. "
        "Identify useful discoveries, redundant or stale memory, incorrect interpretations, and whether useful "
        "knowledge was retained into subsequent responses. Recommend prompt or memory improvements grounded in "
        "these examples. Cite response_id values for concrete claims. Use only available screenshots; if a request "
        "screenshot ID was not among reviewed_screenshot_ids, do not claim to have visually verified it. Use the "
        "deterministic findings count and average above, not an estimate. If no findings were returned, state that.\n\n"
        "Return one execution_assessments item per supplied verified execution. Use uncertain when evidence does not "
        "support a concrete classification. Return the required states, concrete gameplay problems, execution "
        "assessments and strategic_memory_analysis. Every problem must "
        "cite at least one supplied screenshot ID; cite action IDs when action evidence is relevant.")


def _render_episode(report: Mapping[str, Any]) -> str:
    llm = report["trace_metrics"]["strategic_llm"]
    visual = report.get("visual_analysis") or {}
    lines = [f"## {report['game_id']} — {report.get('run_id', '')}", "",
        f"Duration: {report['duration_s']:.2f}s; visual review: `{report.get('visual_status', 'unavailable')}`.", "",
        "### Post-mortem analysis checklist", ""]
    indicator_metrics = report.get("objective_indicator_metrics")
    lines += ["### Resource indicator changes", ""]
    if isinstance(indicator_metrics, Mapping):
        names = indicator_metrics.get("indicator_names", [])
        count = int(indicator_metrics.get("change_count", 0))
        if count:
            lines.append(f"OCR logged {count} change(s) across "
                f"{', '.join(names) or 'unnamed indicators'}: "
                f"{indicator_metrics.get('positive_change_count', 0)} increased and "
                f"{indicator_metrics.get('negative_change_count', 0)} decreased; "
                f"maximum values changed in {indicator_metrics.get('maximum_changed_count', 0)} "
                f"reading(s); "
                f"{indicator_metrics.get('execution_correlated_change_count', 0)} change(s) "
                "overlap verified script executions. Progress attribution: "
                f"{(indicator_metrics.get('progress_attribution_counts') or {}).get('passive', 0)} passive, "
                f"{(indicator_metrics.get('progress_attribution_counts') or {}).get('action-associated', 0)} "
                f"action-associated, and "
                f"{(indicator_metrics.get('progress_attribution_counts') or {}).get('uncertain', 0)} uncertain. "
                "Positive and negative describe numeric "
                "direction only; resource-specific gameplay benefit is not inferred.")
        else:
            lines.append("No valid resource indicator changes were logged.")
    else:
        lines.append("Resource indicator change logging was unavailable in this trace.")
    lines.append("")
    failure_metrics = report.get("gameplay_failure_metrics")
    lines += ["### Gameplay failure messages", ""]
    if isinstance(failure_metrics, Mapping):
        lines.append(f"Detected {failure_metrics.get('detected_failure_message_count', 0)} "
            "explicit OCR failure-message assessment(s).")
        for label, counts in (("By message", failure_metrics.get(
                "failure_counts_by_message", {})), ("By script", failure_metrics.get(
                "failure_counts_by_script", {}))):
            if counts:
                rendered = "; ".join(f"{name}: {count}" for name, count in counts.items())
                lines.append(f"- **{label}:** {rendered}.")
            else:
                lines.append(f"- **{label}:** none recorded.")
        repeats = failure_metrics.get("repeated_execution_associations", [])
        if repeats:
            lines.append(f"- **Repeated executions on the same message:** " + "; ".join(
                f"{row['message']} / {row['script_id']}: {row['execution_count']} distinct "
                "executions" for row in repeats) + ".")
        else:
            lines.append("- **Repeated executions on the same message:** none recorded.")
    else:
        lines.append("Gameplay failure-message assessment was unavailable in this trace.")
    lines.append("")
    issue_by_category: dict[str, list[Mapping[str, Any]]] = {}
    for issue in visual.get("problems", []):
        issue_by_category.setdefault(issue["category"], []).append(issue)
    categories = [
        ("start_screen", "Time stuck on start screen"),
        ("death_or_restart", "Time stuck on death or restart screen"),
        ("menus", "Time stuck in menus"),
        ("repeating_actions_no_visible_result", "Time repeating actions without visible results"),
        ("no_input_active_gameplay", "Time without input during active gameplay"),
    ]
    for key, label in categories:
        issues = issue_by_category.get(key, [])
        total = sum(float(item["duration_s"]) for item in issues)
        lines.append(f"- **{label}:** ~{total:.1f}s across {len(issues)} interval(s)." if issues
                     else f"- **{label}:** no interval identified." if visual else
                     f"- **{label}:** unavailable (visual review did not complete).")
    state_durations = visual.get("state_durations_approx_s", {})
    if state_durations:
        summary = ", ".join(f"{state} ~{seconds:.1f}s" for state, seconds in
                            sorted(state_durations.items()))
        lines.append(f"- **Approximate state time:** {summary}.")
    lines.append("")
    if visual:
        lines += ["### Detected problems", ""]
        if not visual.get("problems"):
            lines.append("No concrete gameplay problem was identified from the sampled screenshots.")
        for issue in visual.get("problems", []):
            evidence = visual.get("report_evidence", {})
            screenshot_map = evidence.get("screenshots", {})
            action_map = evidence.get("actions", {})
            screenshots = []
            for screenshot_id in issue.get("screenshot_ids", [])[:3]:
                ref = screenshot_map.get(screenshot_id)
                if ref:
                    screenshots.append(f"[{ref['elapsed_s']:.1f}s]({ref['path']})")
            action_counts: dict[str, int] = {}
            for execution_id in issue.get("execution_ids", []):
                ref = action_map.get(execution_id)
                if ref:
                    action_counts[ref["label"]] = action_counts.get(ref["label"], 0) + 1
            action_summary = ", ".join(
                f"{label} ×{count}" if count > 1 else label
                for label, count in action_counts.items()) or "none recorded"
            lines += [f"- **{issue['category']} {issue['start_s']:.1f}–{issue['end_s']:.1f}s "
                f"({issue['duration_s']:.1f}s):** {issue['description']}",
                f"  - Screenshots: {', '.join(screenshots) or 'none'}; actions: {action_summary}.",
                f"  - Cause ({issue['cause_confidence']}): {issue['confirmed_cause'] or 'not established'}."]
        lines += ["", "### Visual summary", "", visual.get("overall_summary", "Unavailable."), ""]
        rejected = visual.get("rejected_visual_problems", [])
        if rejected:
            lines += ["### Visual claims excluded by evidence checks", "",
                "These model claims were omitted because their source references or timestamps did not match the supplied trace:", ""]
            lines.extend(f"- {row['category']}: {row['reason']}" for row in rejected)
            lines.append("")
    else:
        lines += ["", "### Visual summary", "", report.get("visual_error", "Visual review unavailable."), ""]
    memory = (visual.get("strategic_memory_analysis") if isinstance(visual, Mapping) else None) or {}
    memory_words = llm.get("average_findings_words")
    memory_word_label = "unavailable" if memory_words is None else f"{memory_words:.1f} words"
    lines += ["### Strategic LLM Memory", "",
        f"- **Average findings length:** {memory_word_label} across {llm.get('findings_count', 0)} response(s)."]
    for key, label in (
        ("useful_discoveries", "Useful discoveries"),
        ("redundant_or_stale_information", "Redundant or stale information"),
        ("incorrect_observations", "Incorrect observations"),
        ("useful_knowledge_retained", "Useful knowledge retained across calls"),
        ("recommended_improvements", "Recommended improvements")):
        lines.append(f"- **{label}:** {memory.get(key, 'Unavailable.')}")
    lines.append("")
    return "\n".join(lines)


def calculate_start_restart_metrics(events: list[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize verified lifecycle recovery durations emitted by GCA Starter."""
    durations: dict[str, list[float]] = {"start": [], "restart": []}
    opportunities: dict[str, dict[str, Any]] = {}
    legacy_pending: dict[str, str | None] = {"start": None, "restart": None}
    legacy_counter = 0
    for event in events:
        if str(event.get("event_type") or "") != "gcastarter.start_restart":
            continue
        payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
        kind = str(payload.get("original_kind") or payload.get("kind") or "")
        if kind not in durations:
            continue
        if payload.get("phase") == "recovery_started":
            if payload.get("owns_input") is False:
                continue
            recovery_id = payload.get("recovery_id")
            if recovery_id is None:
                # Older traces lack a stable opportunity ID. Keep repeated
                # start markers for the same unresolved lifecycle state in one
                # opportunity until a terminal event closes it.
                if legacy_pending[kind] is not None:
                    continue
                legacy_counter += 1
                recovery_id = f"legacy-{legacy_counter}"
                legacy_pending[kind] = str(recovery_id)
            recovery_id = str(recovery_id)
            opportunities.setdefault(recovery_id, {"kind": kind, "status": "started"})
        elif payload.get("phase") == "recovery_succeeded":
            value = payload.get("duration_s")
            recovery_id = payload.get("recovery_id")
            if recovery_id is None:
                recovery_id = legacy_pending[kind]
            opportunity = opportunities.get(str(recovery_id)) if recovery_id is not None else None
            if (opportunity is not None and opportunity["status"] == "started" and
                    opportunity["kind"] in durations and isinstance(value, (int, float)) and
                    math.isfinite(float(value)) and value >= 0):
                opportunity["status"] = "confirmed"
                durations[opportunity["kind"]].append(float(value))
                if str(recovery_id).startswith("legacy-"):
                    legacy_pending[kind] = None
        elif payload.get("phase") == "recovery_unconfirmed":
            recovery_id = payload.get("recovery_id")
            if recovery_id is None:
                recovery_id = legacy_pending[kind]
            opportunity = opportunities.get(str(recovery_id)) if recovery_id is not None else None
            if opportunity is not None and opportunity["status"] == "started":
                opportunity["status"] = "unconfirmed"
                if str(recovery_id).startswith("legacy-"):
                    legacy_pending[kind] = None
    started = {kind: [opportunity for opportunity in opportunities.values()
        if opportunity["kind"] == kind] for kind in durations}
    all_durations = durations["start"] + durations["restart"]
    confirmed_count = sum(1 for opportunity in opportunities.values()
        if opportunity["status"] == "confirmed")
    return {"start_count": len(durations["start"]),
        "restart_count": len(durations["restart"]),
        "start_average_s": (statistics.mean(durations["start"]) if durations["start"] else None),
        "restart_average_s": (statistics.mean(durations["restart"]) if durations["restart"] else None),
        "average_s": statistics.mean(all_durations) if all_durations else None,
        "start_durations_s": list(durations["start"]),
        "restart_durations_s": list(durations["restart"]),
        "durations_s": list(all_durations),
        "started_count": sum(len(values) for values in started.values()),
        "confirmed_count": confirmed_count,
        "unconfirmed_count": sum(len(values) for values in started.values()) - confirmed_count}


def episode_gameplay_duration(events: Iterable[Mapping[str, Any]]) -> float:
    """Return evaluated gameplay time without including runtime teardown.

    Evaluator samples mark the configured gameplay clock; observations are a
    useful fallback for traces without score events. Cleanup and late runtime
    bookkeeping can occur after the evaluation window and are not gameplay.
    """
    rows = list(events)
    for event_type in ("evaluator.score", "observation.available"):
        times = [_time(event) for event in rows
            if event.get("event_type") == event_type]
        valid = [value for value in times if value is not None]
        if valid:
            return max(valid)
    return max((_time(event) or 0.0 for event in rows), default=0.0)


def calculate_objective_indicator_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize logged OCR resource changes without assigning gameplay value."""
    changes = [_payload(event) for event in events
        if event.get("event_type") == "gcastarter.objective_indicator_change"]
    names = sorted({str(row.get("indicator_name")) for row in changes
        if row.get("indicator_name")})
    attribution_counts = {name: sum(row.get("progress_attribution") == name for row in changes)
        for name in ("passive", "action-associated", "uncertain")}
    return {"change_count": len(changes), "indicator_names": names,
        "positive_change_count": sum(1 for row in changes
            if row.get("direction") == "positive"),
        "negative_change_count": sum(1 for row in changes
            if row.get("direction") == "negative"),
        "maximum_changed_count": sum(1 for row in changes
            if row.get("maximum_delta") is not None and row.get("maximum_delta") != 0),
        "execution_correlated_change_count": sum(1 for row in changes
            if row.get("executions")),
        "progress_attribution_counts": attribution_counts}


def calculate_current_state_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    states = [_payload(event) for event in events
        if event.get("event_type") == "gcastarter.current_game_state"]
    latest = states[-1] if states else {}
    indicators = [item for state in states for item in state.get("health_resources", ())
        if isinstance(item, Mapping)]
    failures = [item for state in states for item in state.get(
        "observed_failure_messages", ()) if isinstance(item, Mapping)]
    return {"record_count": len(states),
        "score_value_count": sum(isinstance(state.get("score"), Mapping) and
            state["score"].get("value") is not None for state in states),
        "indicator_value_count": sum(item.get("value") is not None for item in indicators),
        "failure_message_count": len(failures),
        "failure_messages_with_target_coordinates": sum(bool(item.get("target_coordinates"))
            for item in failures),
        "latest_state": latest}


def calculate_strategic_performance_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize correlated debug performance measurements and delayed requests."""
    rows = [_payload(event) for event in events
        if event.get("event_type") == "gcastarter.performance"]
    by_metric: dict[str, list[float]] = {}
    by_observation: dict[str, dict[str, float]] = {}
    by_request: dict[str, dict[str, float]] = {}
    request_observations: dict[str, str] = {}
    for event in events:
        if event.get("event_type") != "model.request.created":
            continue
        request_id = _request_id(event)
        source = _payload(event).get("source_observation_id") or \
            _correlations(event).get("observation_id")
        if request_id and source:
            request_observations[request_id] = str(source)
    for event in events:
        if event.get("event_type") != "gcastarter.performance":
            continue
        payload = _payload(event)
        metric = str(payload.get("metric_id") or "")
        value = payload.get("value")
        if not metric or not isinstance(value, (int, float)) or isinstance(value, bool):
            continue
        value = float(value)
        by_metric.setdefault(metric, []).append(value)
        process_metric = None
        if metric == "P12" and payload.get("process_role"):
            process_metric = "P12_" + re.sub(r"[^a-z0-9_]+", "_",
                str(payload["process_role"]).casefold())
            by_metric.setdefault(process_metric, []).append(value)
        processing_duration = payload.get("processing_duration_s")
        if metric == "P08" and isinstance(processing_duration, (int, float)):
            by_metric.setdefault("P08_processing_duration", []).append(
                float(processing_duration))
        correlations = _correlations(event)
        observation_id = correlations.get("observation_id")
        request_id = correlations.get("request_id")
        if observation_id:
            by_observation.setdefault(str(observation_id), {})[metric] = value
            if process_metric:
                by_observation[str(observation_id)][process_metric] = value
            if metric == "P08" and isinstance(processing_duration, (int, float)):
                by_observation[str(observation_id)]["P08_processing_duration"] = float(
                    processing_duration)
        if request_id:
            by_request.setdefault(str(request_id), {})[metric] = value
            if process_metric:
                by_request[str(request_id)][process_metric] = value
            if metric == "P08" and isinstance(processing_duration, (int, float)):
                by_request[str(request_id)]["P08_processing_duration"] = float(
                    processing_duration)
    summaries = {}
    for metric, values in sorted(by_metric.items()):
        ordered = sorted(values)
        summaries[metric] = {"count": len(values),
            "median": statistics.median(ordered),
            "p95": ordered[max(0, math.ceil(.95 * len(ordered)) - 1)],
            "maximum": max(ordered), "samples": ordered}
    delayed = []
    for request_id, measurements in by_request.items():
        actual_interval = measurements.get("P09")
        expected_interval = next((float(_payload(event).get("expected_interval_s"))
            for event in events if event.get("event_type") == "gcastarter.performance" and
            _request_id(event) == request_id and isinstance(_payload(event).get(
                "expected_interval_s"), (int, float))), None)
        if actual_interval is None or expected_interval is None or actual_interval <= expected_interval:
            continue
        source_observation = request_observations.get(request_id)
        correlated = dict(measurements)
        if source_observation:
            correlated.update(by_observation.get(source_observation, {}))
        delayed.append({"request_id": request_id,
            "actual_interval_s": actual_interval,
            "expected_interval_s": expected_interval,
            "source_observation_id": source_observation,
            "correlated_measurements": correlated})
    return {"measurements": summaries,
        "delayed_request_count": len(delayed),
        "delayed_requests": sorted(delayed, key=lambda row: row["actual_interval_s"],
            reverse=True)}


def calculate_gameplay_failure_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Separate OCR-recognized messages from strategic classification status."""
    event_rows = list(events)
    assessments = [_payload(event) for event in event_rows
        if event.get("event_type") == "gcastarter.gameplay_failure_assessment"]
    message_pattern = re.compile(
        r"\b(?:error|failed|failure|can't|cannot|unreachable|blocked|invalid|"
        r"not possible|unable to|out of)\b", re.IGNORECASE)
    recognized_messages: list[dict[str, Any]] = []
    for event in event_rows:
        if event.get("event_type") != "gcastarter.gameplay_text_observation":
            continue
        payload = _payload(event)
        source_id = str(payload.get("source_observation_id") or
            _correlations(event).get("observation_id") or "")
        for region in payload.get("regions", ()):
            if not isinstance(region, Mapping):
                continue
            text = " ".join(str(region.get("text") or "").split())
            if text and message_pattern.search(text):
                recognized_messages.append({"text": text,
                    "observation_id": source_id or None,
                    "source_timestamp_s": payload.get("source_timestamp_s"),
                    "confidence": region.get("confidence")})
    by_message: dict[str, int] = {}
    by_script: dict[str, int] = {}
    executions_by_message_script: dict[tuple[str, str], set[str]] = {}
    for row in assessments:
        message = str(row.get("identified_failure_message") or "Unspecified message")
        by_message[message] = by_message.get(message, 0) + 1
        executions = row.get("associated_executions", ())
        scripts = set()
        for execution in executions if isinstance(executions, (list, tuple)) else ():
            if not isinstance(execution, Mapping):
                continue
            script_id = str(execution.get("script_id") or "unassociated")
            execution_id = str(execution.get("execution_id") or "")
            scripts.add(script_id)
            if execution_id:
                executions_by_message_script.setdefault((message, script_id), set()).add(
                    execution_id)
        for script_id in scripts or {"unassociated"}:
            by_script[script_id] = by_script.get(script_id, 0) + 1
    repeats = [{"message": message, "script_id": script_id,
        "execution_count": len(execution_ids),
        "repeated_execution_count": max(0, len(execution_ids) - 1)}
        for (message, script_id), execution_ids in sorted(executions_by_message_script.items())
        if len(execution_ids) > 1]
    classified_keys = set()
    for assessment in assessments:
        text = " ".join(str(assessment.get("identified_failure_message") or "").split())
        source_id = str(assessment.get("source_observation_id") or "")
        if text:
            classified_keys.add((source_id, text.casefold()))
    awaiting_messages = [row for row in recognized_messages if not any(
        (not source_id or row.get("observation_id") == source_id) and
        (text in str(row["text"]).casefold() or str(row["text"]).casefold() in text)
        for source_id, text in classified_keys)]
    return {"detected_failure_message_count": len(assessments),
        "ocr_recognized_message_count": len(recognized_messages),
        "strategically_classified_message_count": len(assessments),
        "awaiting_strategic_assessment_count": len(awaiting_messages),
        "ocr_recognized_messages": recognized_messages,
        "awaiting_strategic_assessment_messages": awaiting_messages,
        "failure_counts_by_message": dict(sorted(by_message.items())),
        "failure_counts_by_script": dict(sorted(by_script.items())),
        "repeated_execution_associations": repeats,
        "repeated_execution_association_count": sum(
            row["repeated_execution_count"] for row in repeats)}


def _repeated_ineffective_failure_patterns(events: Iterable[Mapping[str, Any]],
        assessed: Mapping[str, Mapping[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str, str], set[str]] = {}
    for event in events:
        if event.get("event_type") != "gcastarter.gameplay_failure_assessment":
            continue
        payload = _payload(event)
        if payload.get("script_relevance") != "relevant":
            continue
        message = " ".join(str(payload.get("identified_failure_message") or "").split())
        if not message:
            continue
        coordinates_by_execution = {}
        invalid_coordinate_execution_ids = set()
        for target in payload.get("target_coordinates", ()):
            if not isinstance(target, Mapping):
                continue
            coords = target.get("coordinates")
            execution_id = str(target.get("execution_id") or "")
            if isinstance(coords, (list, tuple)) and len(coords) == 2:
                valid_coords = all(isinstance(value, (int, float)) and
                    not isinstance(value, bool) and math.isfinite(float(value))
                    for value in coords)
                if valid_coords:
                    coordinates_by_execution[execution_id] = tuple(
                        round(float(value), 4) for value in coords)
                else:
                    invalid_coordinate_execution_ids.add(execution_id)
        for execution in payload.get("associated_executions", ()):
            if not isinstance(execution, Mapping):
                continue
            execution_id = str(execution.get("execution_id") or "")
            script_id = str(execution.get("script_id") or "")
            assessment = assessed.get(execution_id)
            if (not execution_id or not script_id or not isinstance(assessment, Mapping) or
                    assessment.get("outcome") != "ineffective" or
                    assessment.get("script_id") != script_id):
                continue
            if execution_id in invalid_coordinate_execution_ids:
                continue
            coordinates = coordinates_by_execution.get(execution_id, ())
            coordinate_key = (f"{coordinates[0]:g},{coordinates[1]:g}"
                if len(coordinates) == 2 else "unknown")
            grouped.setdefault((script_id, coordinate_key, message), set()).add(execution_id)
    return [{"script_id": script_id, "target_coordinates": coordinate_key,
        "failure_message": message, "ineffective_execution_count": len(execution_ids),
        "execution_ids": sorted(execution_ids)}
        for (script_id, coordinate_key, message), execution_ids in sorted(grouped.items())
        if len(execution_ids) >= 2]


def calculate_gameplay_outcome_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize debug-only assessments once per high-level script invocation."""
    rows = list(events)
    eligible: dict[str, str] = {}
    for event in rows:
        if event.get("event_type") != "gcastarter.gameplay_execution_evidence":
            continue
        payload = _payload(event)
        execution_id = str(payload.get("execution_id") or "")
        script_id = str(payload.get("script_id") or "")
        record = payload.get("physical_execution_record")
        record = record if isinstance(record, Mapping) else {}
        has_physical_evidence = (
            payload.get("physical_execution_status") == "completed" or
            isinstance(record.get("confirmed_physical_inputs"), Mapping))
        if execution_id and script_id and has_physical_evidence:
            eligible.setdefault(execution_id, script_id)
    assessed: dict[str, dict[str, str]] = {}
    for event in rows:
        if event.get("event_type") != "gcastarter.gameplay_outcome_assessment":
            continue
        payload = _payload(event)
        execution_id = str(payload.get("execution_id") or "")
        script_id = str(payload.get("script_id") or "")
        outcome = str(payload.get("outcome") or "")
        if (execution_id in eligible and eligible[execution_id] == script_id and
                outcome in {"effective", "ineffective", "neutral", "uncertain"}):
            snapshot = payload.get("evidence_snapshot")
            assessed.setdefault(execution_id, {"script_id": script_id, "outcome": outcome,
                "evidence_snapshot": snapshot if isinstance(snapshot, Mapping) else {}})
    classifications = ("effective", "ineffective", "neutral", "uncertain")
    counts = {name: sum(row["outcome"] == name for row in assessed.values())
        for name in classifications}
    assessed_count = len(assessed)
    denominator = len(eligible)
    percentages = {name: (100.0 * count / assessed_count if assessed_count else 0.0)
        for name, count in counts.items()}
    by_script: dict[str, dict[str, int]] = {}
    for row in assessed.values():
        script = by_script.setdefault(row["script_id"], {
            "effective": 0, "ineffective": 0, "neutral": 0, "uncertain": 0})
        script[row["outcome"]] += 1
    evidence_categories = {name: 0 for name in ("physical_execution", "pixel_change",
        "score_change", "health_change", "resource_change", "before_after_screenshots")}
    for row in assessed.values():
        evidence = row.get("evidence_snapshot") or {}
        physical = evidence.get("physical_execution_records", ())
        if any(isinstance(item, Mapping) and (
                isinstance(item.get("confirmed_physical_inputs"), Mapping) or
                item.get("status") == "completed") for item in physical):
            evidence_categories["physical_execution"] += 1
        if evidence.get("visual_pixel_changes"):
            evidence_categories["pixel_change"] += 1
        if evidence.get("score_changes"):
            evidence_categories["score_change"] += 1
        indicators = [item for item in evidence.get("indicator_changes", ())
            if isinstance(item, Mapping)]
        health_names = ("health", "hp", "life", "lives", "energy", "shield")
        if any(str(item.get("indicator_name") or "").casefold() in health_names or
                str(item.get("indicator_kind") or "").casefold() == "health"
                for item in indicators):
            evidence_categories["health_change"] += 1
        if any(str(item.get("indicator_kind") or "").casefold() == "resource" and
                str(item.get("indicator_name") or "").casefold() not in health_names
                for item in indicators):
            evidence_categories["resource_change"] += 1
        if evidence.get("screenshot_pairs"):
            evidence_categories["before_after_screenshots"] += 1
    evidence_coverage = {name: {"count": count,
        "percentage": (100.0 * count / assessed_count if assessed_count else 0.0)}
        for name, count in evidence_categories.items()}
    repeated_patterns = _repeated_ineffective_failure_patterns(rows, assessed)
    reference_status_counts = {"directly_reviewed": sum(
            _payload(event).get("evidence_reference_status") == "directly_reviewed"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_assessment"),
        "inferred_outcome": assessed_count,
        "inferred_without_visual_evidence": sum(
            _payload(event).get("evidence_reference_status") ==
                "inferred_without_visual_evidence"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_assessment"),
        "unreviewed": sum(_payload(event).get("evidence_status") == "unreviewed"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_evidence_status"),
        "invalid": sum(_payload(event).get("reference_status") == "invalid"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_reference_issue"),
        "ambiguous": sum(_payload(event).get("reference_status") == "ambiguous"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_reference_issue")}
    return {"eligible_execution_count": denominator,
        "assessed_execution_count": assessed_count,
        "assessed_percentage": (100.0 * assessed_count / denominator if denominator else 0.0),
        "outcome_counts": counts, "outcome_percentages": percentages,
        "evidence_coverage": evidence_coverage,
        "eligible_execution_ids": sorted(eligible),
        "assessed_outcomes": {execution_id: {"script_id": row["script_id"],
            "outcome": row["outcome"],
            "evidence_snapshot": row["evidence_snapshot"]}
            for execution_id, row in sorted(assessed.items())},
        "by_script": dict(sorted(by_script.items())),
        "repeated_ineffective_failure_patterns": repeated_patterns,
        "evidence_reference_status_counts": reference_status_counts}


def _postmortem_outcome_metrics(eligible_executions: list[Mapping[str, Any]],
                                assessments: list[Mapping[str, Any]]) -> dict[str, Any]:
    """Use only validated post-game GPT assessments for V2 outcome metrics."""
    synthetic = []
    for execution in eligible_executions:
        synthetic.append({"event_type": "gcastarter.gameplay_execution_evidence",
            "payload": {"execution_id": execution.get("execution_id"),
                "script_id": execution.get("script_id"),
                "physical_execution_status": "completed",
                "physical_execution_record": execution.get(
                    "physical_execution_record", {})}})
    by_id = {str(row.get("execution_id")): row for row in eligible_executions}
    for assessment in assessments:
        execution = by_id.get(str(assessment.get("execution_id")))
        if execution is None:
            continue
        synthetic.append({"event_type": "gcastarter.gameplay_outcome_assessment",
            "payload": {"execution_id": assessment.get("execution_id"),
                "script_id": assessment.get("script_id"),
                "outcome": assessment.get("outcome"),
                "evidence_snapshot": {
                    "physical_execution_records": [execution.get(
                        "physical_execution_record", {})],
                    "visual_pixel_changes": list(execution.get("visual_pixel_changes", ())),
                    "score_changes": list(execution.get("score_changes", ())),
                    "indicator_changes": list(execution.get("indicator_changes", ())),
                    "screenshot_pairs": list(execution.get("screenshot_pairs", ())),
                    "supporting_observation_ids": list(assessment.get(
                        "supporting_observation_ids", ()))}}})
    return calculate_gameplay_outcome_metrics(synthetic)


def calculate_recommendation_freshness_metrics(
        events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Correlate strategic recommendation age with verified execution and A03 outcome."""
    rows = list(events)
    requests: dict[str, tuple[float, str | None]] = {}
    responses: dict[str, float] = {}
    selections: dict[tuple[str, str, str], dict[str, Any]] = {}
    physical: set[tuple[str, str, str]] = set()
    outcomes: dict[tuple[str, str, str], str] = {}

    for event in rows:
        kind = event.get("event_type")
        payload = _payload(event)
        timestamp = _time(event)
        request_id = str(payload.get("request_id") or "")
        if kind == "model.request.created" and request_id:
            if str(payload.get("request_type") or "").casefold() == "strategic_scripts" and timestamp is not None:
                source_id = payload.get("source_observation_id")
                requests[request_id] = (timestamp,
                    str(source_id) if source_id is not None else None)
        elif kind == "model.response" and request_id:
            if (str(payload.get("request_type") or "").casefold() == "strategic_scripts" and
                    payload.get("status") == "valid" and timestamp is not None):
                responses[request_id] = timestamp
        elif kind == "gcastarter.script_arbitration":
            if payload.get("selected_source") != "gcastarter_strategic_script":
                continue
            script_id = str(payload.get("script_id") or "")
            execution_id = str(payload.get("script_execution_id") or "")
            if request_id and script_id and execution_id and timestamp is not None:
                # Arbitration is emitted again while a multi-step script continues;
                # recommendation-to-execution age starts at its first dispatch.
                selections.setdefault((request_id, script_id, execution_id), {
                    "elapsed_s": timestamp,
                    "spatial_recommendation": bool(payload.get("spatial_recommendation")),
                    "source_observation_id": payload.get(
                        "recommendation_source_observation_id"),
                    "source_timestamp_s": payload.get(
                        "recommendation_source_timestamp_s"),
                    "source_screenshot_observation_ids": list(payload.get(
                        "recommendation_screenshot_observation_ids", ()) or ()),
                    "execution_observation_id": payload.get("execution_observation_id")})
        elif kind == "gcastarter.gameplay_execution_evidence":
            identity = (str(payload.get("request_id") or ""),
                str(payload.get("script_id") or ""), str(payload.get("execution_id") or ""))
            record = payload.get("physical_execution_record")
            if (all(identity) and isinstance(record, Mapping) and (
                    payload.get("physical_execution_status") == "completed" or
                    isinstance(record.get("confirmed_physical_inputs"), Mapping))):
                physical.add(identity)
        elif kind == "gcastarter.gameplay_outcome_assessment":
            script_id = str(payload.get("script_id") or "")
            execution_id = str(payload.get("execution_id") or "")
            snapshot = payload.get("evidence_snapshot")
            snapshot = snapshot if isinstance(snapshot, Mapping) else {}
            # request_id is the assessment call; use the execution's original request.
            origin_id = str(payload.get("execution_request_id") or
                snapshot.get("request_id") or payload.get("request_id") or "")
            outcome = str(payload.get("outcome") or "")
            if origin_id and script_id and execution_id and outcome in {
                    "effective", "ineffective", "neutral", "uncertain"}:
                outcomes[(origin_id, script_id, execution_id)] = outcome

    measurements = []
    for identity, selection in selections.items():
        request_id, script_id, execution_id = identity
        if request_id not in requests or request_id not in responses or identity not in physical or identity not in outcomes:
            continue
        source_time, source_observation_id = requests[request_id]
        response_time = responses[request_id]
        execution_time = float(selection["elapsed_s"])
        if source_time > response_time or response_time > execution_time:
            continue
        recommendation_age = execution_time - source_time
        source_screenshots = selection.get("source_screenshot_observation_ids", ())
        execution_observation_id = selection.get("execution_observation_id")
        if not selection.get("spatial_recommendation"):
            spatial_status = "not_spatial"
        elif recommendation_age > STRATEGIC_FRESHNESS_WINDOW_S:
            spatial_status = "stale"
        elif (execution_observation_id and execution_observation_id in source_screenshots):
            spatial_status = "applicable_source_frame"
        else:
            spatial_status = "uncertain"
        measurements.append({"request_id": request_id, "script_id": script_id,
            "execution_id": execution_id, "source_observation_id": source_observation_id,
            "outcome": outcomes[identity],
            "source_to_response_s": response_time - source_time,
            "response_to_execution_s": execution_time - response_time,
            "source_to_execution_s": recommendation_age,
            "spatial_recommendation": bool(selection.get("spatial_recommendation")),
            "spatial_information_status": spatial_status,
            "execution_observation_id": execution_observation_id,
            "source_screenshot_observation_ids": source_screenshots})

    delay_metrics = {}
    for field in ("source_to_response_s", "response_to_execution_s", "source_to_execution_s"):
        values = [float(row[field]) for row in measurements]
        delay_metrics[field.removesuffix("_s")] = {
            "median": statistics.median(values) if values else None,
            "p95": _percentile95(values)}
    by_outcome = {}
    for outcome in ("effective", "ineffective", "neutral", "uncertain"):
        values = [float(row["source_to_execution_s"]) for row in measurements
            if row["outcome"] == outcome]
        if values:
            by_outcome[outcome] = {"median": statistics.median(values), "count": len(values)}
    spatial_counts = {status: sum(row.get("spatial_information_status") == status
        for row in measurements) for status in (
            "applicable_source_frame", "stale", "uncertain", "not_spatial")}
    return {"correlated_execution_count": len(measurements), "delay_s": delay_metrics,
        "recommendation_age_by_outcome": by_outcome,
        "spatial_information_status_counts": spatial_counts,
        "measurements": measurements}


def render_postmortem(report: Mapping[str, Any]) -> str:
    lines = ["# Gameplay post-mortem analysis", ""]
    for episode in report.get("episodes", []):
        lines.append(_render_episode(episode))
    by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("start_restart_metrics") or {})
    lines += ["## Start_Restart timing", "",
        "Average time from recognized lifecycle recovery to visually confirmed active gameplay.", "",
        "| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |",
        "|---|---:|---:|---:|---:|---:|"]
    for game_id, metrics in sorted(by_game.items()):
        def average(field):
            values = [float(value) for row in metrics if isinstance(row, Mapping)
                for value in (row.get(field) or ())
                if isinstance(value, (int, float))]
            return f"{statistics.mean(values):.2f}s" if values else "N/A"
        starts = sum(len(row.get("start_durations_s", ())) for row in metrics if isinstance(row, Mapping))
        restarts = sum(len(row.get("restart_durations_s", ())) for row in metrics if isinstance(row, Mapping))
        confirmed = unconfirmed = 0
        for row in metrics:
            if not isinstance(row, Mapping):
                continue
            row_confirmed = int(row.get("confirmed_count",
                len(row.get("start_durations_s", ())) +
                len(row.get("restart_durations_s", ()))))
            confirmed += row_confirmed
            unconfirmed += int(row.get("unconfirmed_count",
                max(0, int(row.get("started_count", 0)) - row_confirmed)))
        lines.append(f"| {game_id} | {average('start_durations_s')} | "
            f"{average('restart_durations_s')} | {average('durations_s')} | "
            f"{confirmed} | {unconfirmed} |")
    if not by_game:
        lines.append("| No lifecycle timing events | N/A | N/A | N/A | 0 | 0 |")
    lines.append("")
    current_state_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        current_state_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("current_state_metrics") or {})
    lines += ["## Current game state evidence", "",
        "| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |",
        "|---|---:|---:|---:|---:|---:|"]
    for game_id, metrics in sorted(current_state_by_game.items()):
        totals = {key: sum(int(row.get(key, 0)) for row in metrics if isinstance(row, Mapping))
            for key in ("record_count", "score_value_count", "indicator_value_count",
                "failure_message_count", "failure_messages_with_target_coordinates")}
        lines.append(f"| {game_id} | {totals['record_count']} | {totals['score_value_count']} | "
            f"{totals['indicator_value_count']} | {totals['failure_message_count']} | "
            f"{totals['failure_messages_with_target_coordinates']} |")
    if not current_state_by_game:
        lines.append("| No game episodes | 0 | 0 | 0 | 0 | 0 |")
    lines.append("")
    outcome_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        outcome_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("gameplay_outcome_metrics") or {})
    lines += ["## Gameplay outcome assessments and measurement effectiveness", "",
        "Percentages by outcome use assessed executions; coverage uses eligible execution IDs.", "",
        "| Game | Assessed / executed | Effective | Ineffective | Neutral | Uncertain | Effective / ineffective by script |",
        "|---|---:|---:|---:|---:|---:|---|"]
    episodes_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        episodes_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(episode)
    coverage_by_game: dict[str, tuple[int, dict[str, int]]] = {}
    for game_id, game_episodes in sorted(episodes_by_game.items()):
        eligible_keys: set[tuple[str, str]] = set()
        assessed_by_key: dict[tuple[str, str], dict[str, str]] = {}
        for episode in game_episodes:
            episode_key = str(episode.get("episode_id") or episode.get("run_id") or "unknown")
            metrics = episode.get("gameplay_outcome_metrics") or {}
            if not isinstance(metrics, Mapping):
                continue
            eligible_keys.update((episode_key, str(value)) for value in
                metrics.get("eligible_execution_ids", ()) if value)
            for execution_id, detail in (metrics.get("assessed_outcomes") or {}).items():
                if isinstance(detail, Mapping):
                    assessed_by_key[(episode_key, str(execution_id))] = {
                        "script_id": str(detail.get("script_id") or ""),
                        "outcome": str(detail.get("outcome") or ""),
                        "evidence_snapshot": detail.get("evidence_snapshot") or {}}
        eligible = len(eligible_keys)
        assessed = len(assessed_by_key)
        counts = {name: sum(row["outcome"] == name for row in assessed_by_key.values())
            for name in ("effective", "ineffective", "neutral", "uncertain")}
        def outcome_cell(name: str) -> str:
            percent = 100.0 * counts[name] / assessed if assessed else 0.0
            return f"{counts[name]} ({percent:.1f}%)"
        per_script: dict[str, dict[str, int]] = {}
        for row in assessed_by_key.values():
            script_id, outcome = row["script_id"], row["outcome"]
            target = per_script.setdefault(script_id, {"effective": 0, "ineffective": 0})
            if outcome in target:
                target[outcome] += 1
        script_text = "; ".join(f"{script}: {value['effective']}/{value['ineffective']}"
            for script, value in sorted(per_script.items())) or "none"
        coverage = 100.0 * assessed / eligible if eligible else 0.0
        lines.append(f"| {game_id} | {assessed}/{eligible} ({coverage:.1f}%)")
        lines[-1] += " | " + " | ".join(outcome_cell(name) for name in
            ("effective", "ineffective", "neutral", "uncertain")) + f" | {script_text} |"
        evidence_names = ("physical_execution", "pixel_change", "score_change",
            "health_change", "resource_change", "before_after_screenshots")
        evidence_counts = {name: sum(int(((episode.get("gameplay_outcome_metrics") or {}).get(
            "evidence_coverage") or {}).get(name, {}).get("count", 0))
            for episode in game_episodes) for name in evidence_names}
        coverage_by_game[game_id] = (assessed, evidence_counts)
    lines += ["", "### Measurement coverage", "",
        "| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |",
        "|---|---:|---:|---:|---:|---:|---:|"]
    for game_id, (assessed, evidence_counts) in sorted(coverage_by_game.items()):
        cells = [f"{evidence_counts[name]}/{assessed} ({100.0 * evidence_counts[name] / assessed:.1f}%)"
            if assessed else "0/0 (0.0%)" for name in (
                "physical_execution", "pixel_change", "score_change", "health_change",
                "resource_change", "before_after_screenshots")]
        lines.append(f"| {game_id} | " + " | ".join(cells) + " |")
    lines += ["", "Physical execution confirms whether inputs ran; score changes are the "
        "closest available performance signal when attribution is specific; health/resource "
        "changes show tradeoffs; pixel change only shows visual activity; paired screenshots "
        "provide context. Outcome classifications are model assessments, not causal validation. "
        "Coverage shows whether a measurement was available, not whether it predicts success or "
        "whether one script caused an overlapping score/resource change.", ""]
    if not outcome_by_game:
        lines.append("| No game episodes | 0/0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |")
    lines.append("")
    lines += ["### Evidence reference status", "",
        "A03 outcome labels are inferences; directly reviewed means exact execution and "
        "observation references passed validation.", "",
        "| Game | Directly reviewed | Inferred outcomes | No visual evidence | Unreviewed | Invalid references | Ambiguous references |",
        "|---|---:|---:|---:|---:|---:|---:|"]
    for game_id, game_episodes in sorted(episodes_by_game.items()):
        values = {name: sum(int(((episode.get("gameplay_outcome_metrics") or {}).get(
            "evidence_reference_status_counts") or {}).get(name, 0))
            for episode in game_episodes) for name in (
                "directly_reviewed", "inferred_outcome", "inferred_without_visual_evidence",
                "unreviewed", "invalid", "ambiguous")}
        lines.append(f"| {game_id} | {values['directly_reviewed']} | "
            f"{values['inferred_outcome']} | {values['inferred_without_visual_evidence']} | "
            f"{values['unreviewed']} | "
            f"{values['invalid']} | {values['ambiguous']} |")
    if not episodes_by_game:
        lines.append("| No game episodes | 0 | 0 | 0 | 0 | 0 | 0 |")
    lines.append("")
    freshness_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        freshness_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("recommendation_freshness_metrics") or {})
    lines += ["## Strategic recommendation freshness", "",
        "Trace-time delays include evidence/inference, CPU selection and total recommendation age. "
        "Rows require matching request, script, execution, physical evidence and A03 outcome.", "",
        "| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |",
        "|---|---:|---:|---:|---:|---|"]
    for game_id, episode_metrics in sorted(freshness_by_game.items()):
        measurements = [row for metric in episode_metrics if isinstance(metric, Mapping)
            for row in metric.get("measurements", ()) if isinstance(row, Mapping)]
        def delay_cell(field: str) -> str:
            values = [float(row[field]) for row in measurements if isinstance(row.get(field), (int, float))]
            if not values:
                return "N/A"
            return f"{statistics.median(values):.2f}s / {_percentile95(values):.2f}s"
        by_outcome = []
        for outcome in ("effective", "ineffective", "neutral", "uncertain"):
            values = [float(row["source_to_execution_s"]) for row in measurements
                if row.get("outcome") == outcome and isinstance(row.get("source_to_execution_s"), (int, float))]
            if values:
                by_outcome.append(f"{outcome}: {statistics.median(values):.2f}s")
        lines.append(f"| {game_id} | {len(measurements)} | "
            f"{delay_cell('source_to_response_s')} | {delay_cell('response_to_execution_s')} | "
            f"{delay_cell('source_to_execution_s')} | {'; '.join(by_outcome) or 'N/A'} |")
    if not freshness_by_game:
        lines.append("| No game episodes | 0 | N/A | N/A | N/A | N/A |")
    lines += ["", "Spatial recommendation checks", "",
        "| Game | Applicable at source frame | Stale at execution | Uncertain applicability |",
        "|---|---:|---:|---:|"]
    for game_id, episode_metrics in sorted(freshness_by_game.items()):
        measurements = [row for metric in episode_metrics if isinstance(metric, Mapping)
            for row in metric.get("measurements", ()) if isinstance(row, Mapping)]
        spatial_rows = [row for row in measurements if row.get("spatial_recommendation")]
        applicable = sum(row.get("spatial_information_status") == "applicable_source_frame"
            for row in spatial_rows)
        stale = sum(row.get("spatial_information_status") == "stale" for row in spatial_rows)
        uncertain = sum(row.get("spatial_information_status") == "uncertain" for row in spatial_rows)
        lines.append(f"| {game_id} | {applicable} | {stale} | {uncertain} |")
    if not freshness_by_game:
        lines.append("| No game episodes | 0 | 0 | 0 |")
    lines.append("")
    repeated_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        game_id = str(episode.get("game_id") or "unknown")
        metrics = episode.get("gameplay_outcome_metrics") or {}
        repeated_by_game.setdefault(game_id, []).extend(
            row for row in metrics.get("repeated_ineffective_failure_patterns", ())
            if isinstance(row, Mapping))
    lines += ["## Repeated ineffective executions", "",
        "Patterns require an R02 relevant failure message and at least two distinct executions "
        "classified ineffective by A03.", "",
        "| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |",
        "|---|---|---|---|---:|---|"]
    for game_id, patterns in sorted(repeated_by_game.items()):
        for pattern in patterns:
            ids = ", ".join(str(value) for value in pattern.get("execution_ids", ()))
            lines.append(f"| {game_id} | {pattern.get('script_id', '')} | "
                f"{pattern.get('target_coordinates', 'unknown')} | "
                f"{pattern.get('failure_message', '')} | "
                f"{pattern.get('ineffective_execution_count', 0)} | {ids} |")
    if not any(repeated_by_game.values()):
        lines.append("| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |")
    lines.append("")
    performance_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        performance_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("strategic_performance_metrics") or {})
    lines += ["## Strategic and debug performance", "",
        "Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.", "",
        "| Game | Metric | Median | P95 | Maximum | Samples |",
        "|---|---|---:|---:|---:|---:|"]
    metric_descriptions = {"P01": "Strategic screenshot preparation",
        "P02": "Strategic prompt construction", "P03": "Scheduled to inference submission",
        "P04": "OCR result processing in gameplay callback",
        "P05": "Debug evidence preparation and enqueue",
        "P06": "Gameplay callback duration", "P07": "Event loop scheduling delay",
        "P08": "Debug writer queue backlog", "P08_processing_duration":
            "Debug writer processing duration", "P09": "Strategic request interval",
        "P10": "Strategic inference duration", "P11": "Total strategic request duration",
        "P12": "Agent/OCR worker CPU utilization",
        "P12_agent_process": "Agent process CPU utilization",
        "P12_ppocr_worker_process": "PP-OCR worker process CPU utilization",
        "P12_ppocr_worker_thread": "PP-OCR worker thread CPU utilization"}
    for game_id, episode_metrics in sorted(performance_by_game.items()):
        pooled: dict[str, list[float]] = {}
        delayed: list[Mapping[str, Any]] = []
        for episode_metric in episode_metrics:
            if not isinstance(episode_metric, Mapping):
                continue
            for metric, summary in (episode_metric.get("measurements") or {}).items():
                if isinstance(summary, Mapping):
                    pooled.setdefault(str(metric), []).extend(float(value)
                        for value in summary.get("samples", ()))
            delayed.extend(row for row in episode_metric.get("delayed_requests", ())
                if isinstance(row, Mapping))
        for metric, values in sorted(pooled.items()):
            ordered = sorted(values)
            p95 = ordered[max(0, math.ceil(.95 * len(ordered)) - 1)]
            lines.append(f"| {game_id} | {metric_descriptions.get(metric, metric)} ({metric}) | "
                f"{statistics.median(ordered):.4f} | {p95:.4f} | {max(ordered):.4f} | "
                f"{len(ordered)} |")
        lines.append(f"| {game_id} | Delayed strategic requests | N/A | N/A | "
            f"{len(delayed)} | {len(delayed)} |")
        for delayed_row in delayed:
            correlated = delayed_row.get("correlated_measurements", {})
            evidence = ", ".join(f"{metric}={value:.4f}" for metric, value in sorted(
                correlated.items()) if isinstance(value, (int, float))) or "no correlated measurements"
            lines.append(f"| {game_id} | Delayed `{delayed_row.get('request_id')}`: "
                f"{delayed_row.get('actual_interval_s', 0):.3f}s vs "
                f"{delayed_row.get('expected_interval_s', 0):.3f}s | N/A | N/A | "
                f"{evidence} | 1 |")
    if not performance_by_game:
        lines.append("| No game episodes | N/A | N/A | N/A | 0 | 0 |")
    lines.append("")
    failure_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        failure_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("gameplay_failure_metrics") or {})
    lines += ["## Gameplay failure feedback by game", "",
        "| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |",
        "|---|---:|---:|---:|---:|"]
    for game_id, metrics in sorted(failure_by_game.items()):
        recognized = sum(int(row.get("ocr_recognized_message_count", 0))
            for row in metrics if isinstance(row, Mapping))
        classified = sum(int(row.get("strategically_classified_message_count", 0))
            for row in metrics if isinstance(row, Mapping))
        awaiting = sum(int(row.get("awaiting_strategic_assessment_count", 0))
            for row in metrics if isinstance(row, Mapping))
        repeated = sum(int(row.get("repeated_execution_association_count", 0))
            for row in metrics if isinstance(row, Mapping))
        lines.append(f"| {game_id} | {recognized} | {classified} | {awaiting} | {repeated} |")
    if not failure_by_game:
        lines.append("| No game episodes | 0 | 0 | 0 | 0 |")
    lines.append("")
    return "\n".join(lines)


def run_postmortem(output_root: Path, *, client_factory=None) -> dict[str, Any]:
    """Review every evaluated episode and write a separate post-mortem artifact."""
    root = Path(output_root).resolve()
    trace_paths = sorted((root / "episodes").glob("*/trace.jsonl"))
    grouped: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
    for trace_path in trace_paths:
        from tools.trace.writer import read_trace_jsonl
        _header, events = read_trace_jsonl(trace_path)
        if not events:
            continue
        first = events[0]
        run_id = str(first.get("run_id") or trace_path.parent.name)
        game_id = str(first.get("game_id") or "unknown")
        episode_id = str(first.get("episode_id") or trace_path.parent.name)
        grouped[(run_id, game_id, episode_id)] = events

    reports = []
    client = None
    client_error = None
    for (run_id, game_id, episode_id), events in grouped.items():
        duration_s = episode_gameplay_duration(events)
        metrics = calculate_trace_metrics(events, duration_s=duration_s)
        start_restart_metrics = calculate_start_restart_metrics(events)
        evidence = prepare_visual_evidence(events, root, game_id=game_id, duration_s=duration_s)
        evidence["input_activity"] = metrics["input_activity"]
        evidence["verified_script_steps"] = metrics["script_execution"]["verified_steps"]
        strategic_memory = collect_strategic_memory_evidence(events, root,
            episode_id=episode_id)
        report: dict[str, Any] = {"run_id": run_id, "game_id": game_id,
            "episode_id": episode_id,
            "duration_s": duration_s, "trace_metrics": metrics,
            "start_restart_metrics": start_restart_metrics,
            "objective_indicator_metrics": calculate_objective_indicator_metrics(events),
            "strategic_performance_metrics": calculate_strategic_performance_metrics(events),
            "current_state_metrics": calculate_current_state_metrics(events),
            "gameplay_failure_metrics": calculate_gameplay_failure_metrics(events),
            "gameplay_outcome_metrics": calculate_gameplay_outcome_metrics(events),
            "recommendation_freshness_metrics": calculate_recommendation_freshness_metrics(events),
            "strategic_memory_evidence": strategic_memory,
            "visual_status": "unavailable", "visual_analysis": None,
            "visual_latency_s": None, "llm_scripts": summarize_llm_scripts(events, root)}
        if evidence["screenshots"]:
            try:
                if client_factory is None:
                    if client is None:
                        from agents.codex_app_server import CodexAppServerBackend
                        client = CodexAppServerBackend(model="gpt-6-luna", effort="medium",
                                                       timeout_s=180.0)
                else:
                    client = client or client_factory()
                client.start_episode(system_prompt=_SYSTEM_PROMPT)
                prompt = _build_prompt(evidence, metrics, strategic_memory=strategic_memory)
                result, latency = client.run_structured(prompt=prompt,
                    image_paths=[row["image_path"] for row in evidence["screenshots"]],
                    schema=POSTMORTEM_SCHEMA)
                parsed = result.get("parsed") if isinstance(result, Mapping) else result
                report["visual_analysis"] = analyze_visual_response(parsed, evidence)
                report["gameplay_outcome_metrics"] = report["visual_analysis"][
                    "gameplay_outcome_metrics"]
                if isinstance(parsed, Mapping):
                    report["visual_analysis"]["strategic_memory_analysis"] = dict(
                        parsed.get("strategic_memory_analysis") or {})
                screenshot_evidence = {}
                for row in evidence["screenshots"]:
                    try:
                        relative = Path(row["image_path"]).resolve().relative_to(root)
                    except ValueError:
                        continue
                    screenshot_evidence[row["screenshot_id"]] = {
                        "elapsed_s": row["elapsed_s"], "path": "../" + relative.as_posix()}
                actions_by_id = {row["execution_id"]: row for row in evidence["action_events"]}
                cited_ids = {value for issue in report["visual_analysis"].get("problems", [])
                             for value in issue.get("execution_ids", [])}
                report["visual_analysis"]["report_evidence"] = {
                    "screenshots": screenshot_evidence,
                    "actions": {key: {"elapsed_s": actions_by_id[key]["elapsed_s"],
                        "label": _action_label(actions_by_id[key])}
                        for key in cited_ids if key in actions_by_id}}
                report["visual_status"] = "complete"
                report["visual_latency_s"] = float(latency)
            except Exception as exc:
                client_error = f"{type(exc).__name__}: {exc}"
                report["visual_error"] = client_error
                report["visual_status"] = "failed"
        else:
            report["visual_error"] = "No retained screenshots were available for visual review."
            report["visual_status"] = "no_screenshots"
        reports.append(report)
    from tools.gga_script_consolidation import run_script_consolidation
    consolidation_episodes = [{"game_id": game_id, "events": events}
        for (_run_id, game_id, _episode_id), events in grouped.items()]
    try:
        consolidation = run_script_consolidation(consolidation_episodes, root, client,
            postmortems=reports)
    except Exception as exc:
        message = f"{type(exc).__name__}: {exc}"[:300]
        consolidation_path = root / "postmortem" / "script_consolidation.md"
        consolidation_path.parent.mkdir(parents=True, exist_ok=True)
        consolidation_path.write_text(
            "# Script Consolidation\n\nAnalysis unavailable: " + message + "\n",
            encoding="utf-8")
        consolidation = {"status": "failed", "report": "postmortem/script_consolidation.md",
            "error": message, "recommendation_count": 0, "latency_s": None}

    if client is not None:
        try:
            client.close()
        except Exception:
            pass

    report_root = root / "postmortem"
    report_root.mkdir(parents=True, exist_ok=True)
    result = {"schema_version": 1, "provider": "codex_app_server", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "episodes": reports,
        "visual_review_failures": sum(row["visual_status"] != "complete" for row in reports),
        "script_consolidation": consolidation}
    (report_root / "postmortem.json").write_text(json.dumps(result, ensure_ascii=False,
        indent=2, allow_nan=False) + "\n", encoding="utf-8")
    (report_root / "postmortem.md").write_text(render_postmortem(result), encoding="utf-8")
    return {"status": "complete" if result["visual_review_failures"] == 0 else "partial",
        "report": "postmortem/postmortem.md", "episodes": len(reports),
        "visual_review_failures": result["visual_review_failures"],
        "script_consolidation": consolidation,
        "last_error": client_error}
