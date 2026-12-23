"""Deterministic trace-backed postmortem reports for GGA evaluations."""
from __future__ import annotations

import hashlib
import json
import math
import re
from difflib import SequenceMatcher
from pathlib import Path
import statistics
from typing import Any, Iterable, Mapping


def calculate_runtime_score_reward_metrics(
        events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize runtime score attribution records without classifying outcomes."""
    rows = [_payload(event) for event in events
        if event.get("event_type") == "gcastarter.score_reward_calculated"]
    applied = [_finite_number(row.get("applied_reward")) for row in rows]
    return {"calculation_count": len(rows),
        "positive_score_delta_count": sum(1 for row in rows
            if (_finite_number(row.get("previous_score")) is not None and
                _finite_number(row.get("current_score")) is not None and
                float(row["current_score"]) > float(row["previous_score"]))),
        "credited_reward_count": sum(1 for value in applied if value is not None and value > 0),
        "applied_reward_total": sum(value for value in applied if value is not None),
        "attribution_status_counts": {str(status): sum(
            row.get("attribution_status") == status for row in rows)
            for status in sorted({str(row.get("attribution_status") or "unspecified")
                for row in rows})}}


def _finite_number(value: Any) -> float | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value)):
        return float(value)
    return None

def _ocr_region_id(text: str, bbox: Any, region_index: int) -> str:
    normalized = re.sub(r"[^a-z0-9]+", " ", " ".join(str(text).split()).casefold()).strip()
    center = None
    if isinstance(bbox, (list, tuple)) and len(bbox) == 4:
        try:
            x0, y0, x1, y1 = (float(value) for value in bbox)
            center = ((x0 + x1) / 2, (y0 + y1) / 2)
        except (TypeError, ValueError):
            center = None
    region_identity = (f"{round(center[0], 1)},{round(center[1], 1)}"
        if center is not None else f"index:{region_index}")
    return hashlib.sha256((normalized + "|" + region_identity).encode("utf-8")).hexdigest()[:20]

def consolidate_ocr_evidence(observations: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Merge OCR variants repeated in the same screen area into message intervals."""
    failure = re.compile(r"\b(error|failed|failure|can't|cannot|unreachable|blocked|invalid|"
        r"not possible|unable to|game over|died)\b", re.I)
    instruction = re.compile(r"\b(press|use|move|controls?|to start|to begin|wasd|arrow keys)\b", re.I)
    interface = re.compile(r"\b(play|continue|start|restart|settings|menu|resume|exit|ok)\b", re.I)
    credits = re.compile(r"\b(created by|credits?|copyright|thanks to|assets by)\b", re.I)
    groups: list[dict[str, Any]] = []
    active_groups: list[dict[str, Any]] = []
    ordered = sorted((row for row in observations if isinstance(row, Mapping)),
        key=lambda row: (_finite_number(row.get("source_timestamp_s"))
            if _finite_number(row.get("source_timestamp_s")) is not None else float("inf"),
            str(row.get("source_observation_id") or "")))
    for observation in ordered:
        observation_id = str(observation.get("source_observation_id") or "")
        timestamp = _finite_number(observation.get("source_timestamp_s"))
        current_groups: list[dict[str, Any]] = []
        used_groups: set[int] = set()
        for region_index, region in enumerate(observation.get("regions", ()) or ()):
            if not isinstance(region, Mapping):
                continue
            text = " ".join(str(region.get("text") or "").split())
            if not text:
                continue
            normalized = re.sub(r"[^a-z0-9]+", " ", text.casefold()).strip()
            bbox = region.get("bbox")
            center = None
            if isinstance(bbox, (list, tuple)) and len(bbox) == 4:
                try:
                    x0, y0, x1, y1 = (float(value) for value in bbox)
                    center = ((x0 + x1) / 2, (y0 + y1) / 2)
                except (TypeError, ValueError):
                    center = None
            match = next((item for item in active_groups
                if id(item) not in used_groups
                if SequenceMatcher(None, item["normalized_text"], normalized).ratio() >= .90
                and ((center is None and item.get("center") is None and
                        item.get("region_index") == region_index) or
                    (center is not None and item.get("center") is not None and
                        max(abs(center[i] - item["center"][i]) for i in (0, 1)) <= 8.0))), None)
            if match is None:
                kind = ("gameplay_failure" if failure.search(text) else
                    "gameplay_instruction" if instruction.search(text) else
                    "credits" if credits.search(text) else
                    "interface_label" if interface.search(text) else "other")
                region_id = _ocr_region_id(text, bbox, region_index)
                match = {"normalized_text": normalized, "region_id": region_id,
                    "region_index": region_index, "message": text,
                    "kind": kind, "first_observation_id": observation_id,
                    "last_observation_id": observation_id,
                    "first_timestamp_s": timestamp, "last_timestamp_s": timestamp,
                    "bbox": list(bbox) if isinstance(bbox, (list, tuple)) else None,
                    "occurrence_count": 0, "observation_ids": [], "center": center}
                groups.append(match)
            used_groups.add(id(match))
            current_groups.append(match)
            match["occurrence_count"] += 1
            match["last_observation_id"] = observation_id
            match["last_timestamp_s"] = timestamp
            if observation_id and (not match["observation_ids"] or
                    match["observation_ids"][-1] != observation_id):
                match["observation_ids"].append(observation_id)
            if center is not None and match.get("center") is None:
                match["center"] = center
        active_groups = current_groups
    return [{key: value for key, value in item.items() if key != "center"}
        for item in groups]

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
    value = (event.get("request_id") or _payload(event).get("request_id") or
        _correlations(event).get("request_id"))
    return str(value) if value is not None else None

def _is_strategic_request(event: Mapping[str, Any]) -> bool:
    request_type = str(_payload(event).get("request_type") or "").casefold()
    return "strateg" in request_type or request_type in {"agent57_strategy", "gcastarter_coaching"}

def collect_strategic_request_evidence(events: Iterable[Mapping[str, Any]],
        evidence: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Build request→response→recommendation→execution links from canonical IDs."""
    rows = list(events)
    requests: dict[str, dict[str, Any]] = {}
    responses: dict[str, Mapping[str, Any]] = {}
    pending_source_evidence: list[Mapping[str, Any]] = []
    sources = {str(row.get("screenshot_id")): row for row in
        evidence.get("all_screenshots", ()) if isinstance(row, Mapping)}
    sources_by_path = {str(Path(str(row.get("image_path"))).resolve()): row for row in
        sources.values() if row.get("image_path")}
    request_types = {"model.request.created", "model.request", "vlm.request"}
    response_types = {"model.response", "vlm.response", "gcastarter.codex.inference"}
    for event in rows:
        kind = str(event.get("event_type") or "")
        if kind == "gcastarter.strategic_request_evidence":
            pending_source_evidence.append(event)
            continue
        request_id = _request_id(event)
        if not request_id:
            continue
        payload = _payload(event)
        if kind in request_types and _is_strategic_request(event):
            request = requests.setdefault(request_id, {"request_id": request_id,
                "request_type": payload.get("request_type"), "request_elapsed_s": _time(event),
                "request_monotonic": _finite_number(event.get("timestamp_monotonic")),
                "source_observation_ids": [], "source_screenshot_paths": [],
                "execution_history": payload.get("execution_history_submitted"),
                "response_elapsed_s": None, "recommended_script_ids": []})
            source_ids = list(payload.get("screenshot_observation_ids") or [])
            if payload.get("source_observation_id"):
                source_ids = [payload["source_observation_id"], *source_ids]
            screenshot_refs = payload.get("screenshot_refs") or payload.get("screenshots") or []
            for ref in screenshot_refs:
                if isinstance(ref, Mapping):
                    observation_id = ref.get("observation_id") or ref.get("screenshot_id")
                    if observation_id:
                        source_ids.append(observation_id)
                    ref = ref.get("path") or ref.get("screenshot_ref") or ref.get("image_path")
                if ref:
                    source = sources_by_path.get(str(Path(str(ref)).resolve()))
                    if source:
                        source_ids.append(source["screenshot_id"])
            request["source_observation_ids"] = list(dict.fromkeys(
                str(value) for value in source_ids if value))
            for source_id in request["source_observation_ids"]:
                image = sources.get(source_id)
                if image and image.get("image_path"):
                    request["source_screenshot_paths"].append(str(image["image_path"]))
            request["source_screenshot_paths"] = list(dict.fromkeys(
                request["source_screenshot_paths"]))
            if not request["source_observation_ids"] and pending_source_evidence:
                source = pending_source_evidence.pop(0)
                source_payload = _payload(source)
                source_id = source_payload.get("source_observation_id")
                if source_id:
                    request["source_observation_ids"] = [str(source_id)]
                    image = sources.get(str(source_id))
                    if image and image.get("image_path"):
                        request["source_screenshot_paths"] = [str(image["image_path"])]
                request["execution_history"] = source_payload.get("execution_evidence")
            request["unavailable_source_screenshot_ids"] = [source_id for source_id in
                request["source_observation_ids"] if source_id not in sources or
                not sources[source_id].get("image_path")]
        elif kind in response_types and _is_strategic_request(event):
            responses[request_id] = event
        elif kind == "gcastarter.strategic_scripts" and request_id in requests:
            registered = payload.get("registered_script_ids") or []
            generated = [str(value) for value in registered if value]
            requests[request_id]["generated_script_ids"] = list(dict.fromkeys([
                *requests[request_id].get("generated_script_ids", ()), *generated]))

    selected: dict[tuple[str, str, str], dict[str, Any]] = {}
    request_by_invocation: dict[str, tuple[str, str]] = {}
    for event in rows:
        kind = str(event.get("event_type") or "")
        payload = _payload(event)
        request_id = str(payload.get("request_id") or _correlations(event).get("request_id") or "")
        if kind in response_types and request_id in requests:
            request = requests[request_id]
            request["response_elapsed_s"] = _time(event)
            parsed = payload.get("parsed")
            recs = (parsed.get("recommended_script_ids") or
                parsed.get("recommended_existing_script_ids") or []) if isinstance(parsed, Mapping) else []
            recs = [*recs, *(payload.get("recommended_script_ids") or ())]
            generated = (parsed.get("new_scripts") or []) if isinstance(parsed, Mapping) else []
            registered = payload.get("registered_script_ids") or []
            request["recommended_script_ids"] = list(dict.fromkeys(
                str(value) for value in recs if value))
            request["generated_script_ids"] = list(dict.fromkeys([
                *(str(item.get("script_id")) for item in generated
                    if isinstance(item, Mapping) and item.get("script_id")),
                *(str(value) for value in registered if value)]))
        elif kind == "gcastarter.script_arbitration":
            if payload.get("selected_source") != "gcastarter_strategic_script":
                continue
            script_id = str(payload.get("script_id") or "")
            execution_id = str(payload.get("script_execution_id") or "")
            if request_id and script_id and execution_id:
                selected.setdefault((request_id, script_id, execution_id), {
                    "request_id": request_id, "script_id": script_id,
                    "execution_id": execution_id, "selection_elapsed_s": _time(event)})
                request_by_invocation[execution_id] = (request_id, script_id)
        elif kind == "gcastarter.gameplay_execution_evidence":
            execution_id = str(payload.get("execution_id") or payload.get("script_execution_id") or "")
            invocation_id = str(_correlations(event).get("script_execution_id") or
                payload.get("script_execution_id") or execution_id)
            linked = request_by_invocation.get(invocation_id)
            request_id = str(payload.get("request_id") or (linked[0] if linked else ""))
            script_id = str(payload.get("script_id") or "")
            if linked and not script_id:
                script_id = linked[1]
            if request_id and script_id and execution_id:
                identity = (request_id, script_id, execution_id)
                row = selected.setdefault(identity, {"request_id": request_id,
                    "script_id": script_id, "execution_id": execution_id})
                row["physical_status"] = payload.get("physical_execution_status")
                row["execution_elapsed_s"] = _time(event)
                row["execution_observation_id"] = payload.get("execution_observation_id")
    result = []
    for identity, execution in sorted(selected.items()):
        request_id, script_id, execution_id = identity
        request = requests.get(request_id)
        if request is None:
            continue
        response = responses.get(request_id)
        if response is not None:
            request["response_elapsed_s"] = _time(response)
            parsed = _payload(response).get("parsed")
            response_payload = _payload(response)
            recs = (parsed.get("recommended_script_ids") or
                parsed.get("recommended_existing_script_ids") or []) if isinstance(parsed, Mapping) else []
            recs = [*recs, *(response_payload.get("recommended_script_ids") or ())]
            generated = (parsed.get("new_scripts") or []) if isinstance(parsed, Mapping) else []
            registered = response_payload.get("registered_script_ids") or []
            request["recommended_script_ids"] = list(dict.fromkeys(
                str(value) for value in recs if value))
            request["generated_script_ids"] = list(dict.fromkeys([
                *(str(item.get("script_id")) for item in generated
                    if isinstance(item, Mapping) and item.get("script_id")),
                *(str(value) for value in registered if value)]))
        execution["source_observation_ids"] = request["source_observation_ids"]
        execution["source_screenshot_paths"] = request["source_screenshot_paths"]
        execution["request_elapsed_s"] = request["request_elapsed_s"]
        execution["response_elapsed_s"] = request["response_elapsed_s"]
        execution["recommended_script_ids"] = request["recommended_script_ids"]
        execution["generated_script_ids"] = request.get("generated_script_ids", [])
        execution["response_chain_status"] = (
            "recommended" if script_id in request["recommended_script_ids"] else
            "generated" if script_id in request.get("generated_script_ids", []) else
            "not_found_in_response")
        execution["unavailable_source_screenshot_ids"] = request.get(
            "unavailable_source_screenshot_ids", [])
        request.setdefault("execution_ids", []).append(execution_id)
        result.append(execution)
    return result

def _percentile95(values: list[float]) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return ordered[max(0, math.ceil(len(ordered) * 0.95) - 1)]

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
        if payload.get("phase") == "recovery_started":
            if kind not in durations:
                continue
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
            if recovery_id not in opportunities:
                monotonic = _finite_number(event.get("timestamp_monotonic"))
                opportunities[recovery_id] = {"kind": kind, "status": "started",
                    "started_monotonic": monotonic,
                    "started_elapsed_s": _time(event)}
        elif payload.get("phase") == "recovery_succeeded":
            recovery_id = payload.get("recovery_id")
            if recovery_id is None:
                recovery_id = legacy_pending[kind]
            opportunity = opportunities.get(str(recovery_id)) if recovery_id is not None else None
            ended_monotonic = _finite_number(event.get("timestamp_monotonic"))
            ended_elapsed = _time(event)
            if opportunity is not None and opportunity["status"] == "started":
                started_monotonic = opportunity.get("started_monotonic")
                started_elapsed = opportunity.get("started_elapsed_s")
                if started_monotonic is not None and ended_monotonic is not None:
                    value = ended_monotonic - started_monotonic
                elif started_elapsed is not None and ended_elapsed is not None:
                    value = ended_elapsed - started_elapsed
                else:
                    value = None
            else:
                value = None
            if (opportunity is not None and opportunity["status"] == "started" and
                    opportunity["kind"] in durations and isinstance(value, (int, float)) and
                    math.isfinite(float(value)) and value >= 0):
                opportunity["status"] = "confirmed"
                opportunity["duration_s"] = float(value)
                opportunity["ended_monotonic"] = ended_monotonic
                opportunity["ended_elapsed_s"] = ended_elapsed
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
        "unconfirmed_count": sum(len(values) for values in started.values()) - confirmed_count,
        "opportunities": [{"recovery_id": key, **value}
            for key, value in sorted(opportunities.items())]}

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

def calculate_recommendation_freshness_metrics(
        events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Correlate strategic request, response, recommendation and execution times."""
    rows = list(events)
    observations: dict[str, tuple[float | None, float | None]] = {}
    for event in rows:
        if event.get("event_type") != "observation.available":
            continue
        observation_id = _correlations(event).get("observation_id")
        monotonic = event.get("timestamp_monotonic")
        if observation_id:
            observations[str(observation_id)] = (_time(event),
                float(monotonic) if isinstance(monotonic, (int, float)) and
                    math.isfinite(float(monotonic)) else None)

    requests: dict[str, tuple[float | None, str | None, float | None]] = {}
    responses: dict[str, tuple[float | None, float | None]] = {}
    response_scripts: dict[str, set[str]] = {}
    selections: dict[tuple[str, str, str], dict[str, Any]] = {}
    physical: set[tuple[str, str, str]] = set()
    native_start_times: dict[tuple[str, str, str], tuple[float | None, float | None]] = {}

    for event in rows:
        kind = event.get("event_type")
        payload = _payload(event)
        timestamp = _time(event)
        monotonic = event.get("timestamp_monotonic")
        monotonic = (float(monotonic) if isinstance(monotonic, (int, float)) and
            math.isfinite(float(monotonic)) else None)
        request_id = str(payload.get("request_id") or "")
        if kind in {"model.request.created", "model.request", "vlm.request"} and request_id:
            if str(payload.get("request_type") or "").casefold() == "strategic_scripts":
                source_id = (payload.get("source_observation_id") or
                    _correlations(event).get("observation_id"))
                source_id = str(source_id) if source_id is not None else None
                source_elapsed, source_monotonic = observations.get(source_id, (None, None))
                requests[request_id] = (source_elapsed if source_elapsed is not None else timestamp,
                    source_id, source_monotonic if source_monotonic is not None else monotonic)
        elif kind in {"model.response", "vlm.response", "gcastarter.codex.inference"} and request_id:
            if (str(payload.get("request_type") or "").casefold() == "strategic_scripts" and
                    payload.get("status") == "valid"):
                responses[request_id] = (timestamp, monotonic)
                parsed = payload.get("parsed") if isinstance(payload.get("parsed"), Mapping) else {}
                script_ids = [*(payload.get("recommended_script_ids") or ()),
                    *(payload.get("registered_script_ids") or ())]
                script_ids.extend(parsed.get("recommended_script_ids") or
                    parsed.get("recommended_existing_script_ids") or ())
                for script in [*(parsed.get("new_scripts") or ()),
                               *(payload.get("registered_scripts") or ())]:
                    if isinstance(script, Mapping) and script.get("script_id"):
                        script_ids.append(script["script_id"])
                response_scripts[request_id] = {str(value) for value in script_ids if value}
        elif kind == "gcastarter.strategic_scripts" and request_id:
            response_scripts.setdefault(request_id, set()).update(
                str(value) for value in payload.get("registered_script_ids", ()) or () if value)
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
                    "monotonic_s": monotonic,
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
            confirmed_inputs = record.get("confirmed_physical_inputs") if isinstance(
                record, Mapping) else None
            verified = (payload.get("physical_execution_verified") is not False and
                (not isinstance(record, Mapping) or record.get("confirmed") is not False))
            if (all(identity) and verified and isinstance(record, Mapping) and (
                    payload.get("physical_execution_status") == "completed" or
                    isinstance(confirmed_inputs, Mapping) and bool(confirmed_inputs))):
                physical.add(identity)
            if all(identity) and (timestamp is not None or monotonic is not None):
                native_start_times.setdefault(identity, (timestamp, monotonic))
        elif kind == "action.execution" and str(payload.get("state") or "").casefold() == "started":
            invocation_id = str(_correlations(event).get("script_execution_id") or
                payload.get("script_execution_id") or "")
            if invocation_id and (timestamp is not None or monotonic is not None):
                for identity in selections:
                    if identity[2] == invocation_id:
                        native_start_times[identity] = (timestamp, monotonic)

    measurements = []
    for identity, selection in selections.items():
        request_id, script_id, execution_id = identity
        if (request_id not in requests or request_id not in responses or identity not in physical or
                script_id not in response_scripts.get(request_id, set())):
            continue
        source_elapsed, source_observation_id, source_monotonic = requests[request_id]
        response_elapsed, response_monotonic = responses[request_id]
        execution_elapsed, execution_monotonic = native_start_times.get(identity,
            (selection.get("elapsed_s"), selection.get("monotonic_s")))
        # Observation/gameplay elapsed values and runtime action event elapsed
        # values can have different origins. Prefer a complete monotonic chain.
        monotonic_values = (source_monotonic, response_monotonic, execution_monotonic)
        if all(isinstance(value, (int, float)) and math.isfinite(float(value))
                for value in monotonic_values):
            source_time, response_time, execution_time = (
                float(source_monotonic), float(response_monotonic), float(execution_monotonic))
        else:
            elapsed_values = (source_elapsed, response_elapsed, execution_elapsed)
            if not all(isinstance(value, (int, float)) and math.isfinite(float(value))
                    for value in elapsed_values):
                continue
            source_time, response_time, execution_time = (
                float(source_elapsed), float(response_elapsed), float(execution_elapsed))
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
    spatial_counts = {status: sum(row.get("spatial_information_status") == status
        for row in measurements) for status in (
            "applicable_source_frame", "stale", "uncertain", "not_spatial")}
    return {"correlated_execution_count": len(measurements), "delay_s": delay_metrics,
        "spatial_information_status_counts": spatial_counts,
        "measurements": measurements}


def _distribution(values: Iterable[Any]) -> dict[str, Any]:
    clean = [float(value) for value in values if _finite_number(value) is not None]
    ordered = sorted(clean)
    return {"count": len(clean), "mean": statistics.mean(clean) if clean else None,
        "median": statistics.median(clean) if clean else None,
        "p50": statistics.median(clean) if clean else None,
        "p95": _percentile95(clean), "minimum": min(clean) if clean else None,
        "maximum": max(clean) if clean else None}


def _score_progression(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    evaluator = []
    gameplay = []
    for event in events:
        payload = _payload(event)
        event_type = str(event.get("event_type") or "")
        observation_id = _correlations(event).get("observation_id") or payload.get(
            "source_observation_id")
        if event_type == "evaluator.score":
            raw = _finite_number(payload.get("raw_score", payload.get("current_score",
                payload.get("score"))))
            normalized = _finite_number(payload.get("normalized_score"))
            evaluator.append({"elapsed_s": _time(event), "timestamp_monotonic":
                _finite_number(event.get("timestamp_monotonic")), "raw_score": raw,
                "normalized_score": normalized, "observation_id": observation_id})
        score = payload.get("score")
        if isinstance(score, Mapping):
            score = score.get("value")
        if event_type in {"gcastarter.current_game_state", "gcastarter.score_observation"}:
            value = _finite_number(score if score is not None else payload.get("score_value"))
            if value is not None:
                gameplay.append({"elapsed_s": _time(event), "value": value,
                    "observation_id": observation_id})
    evaluator.sort(key=lambda row: (row["elapsed_s"] is None,
        row["elapsed_s"] if row["elapsed_s"] is not None else float("inf")))
    gameplay.sort(key=lambda row: (row["elapsed_s"] is None,
        row["elapsed_s"] if row["elapsed_s"] is not None else float("inf")))
    raw_scores = [row["raw_score"] for row in evaluator if row["raw_score"] is not None]
    normalized_scores = [row["normalized_score"] for row in evaluator
        if row["normalized_score"] is not None]
    gameplay_scores = [row["value"] for row in gameplay]
    return {"raw_score": raw_scores[-1] if raw_scores else None,
        "normalized_score": normalized_scores[-1] if normalized_scores else None,
        "progression": evaluator,
        "peak_gameplay_score": max(gameplay_scores) if gameplay_scores else None,
        "final_gameplay_score": gameplay_scores[-1] if gameplay_scores else None,
        "gameplay_progression": gameplay}


def _score_summary(episodes: list[Mapping[str, Any]]) -> dict[str, Any]:
    output = {}
    for field in ("raw_score", "normalized_score"):
        values = [_finite_number((episode.get("benchmark_score") or {}).get(field))
            for episode in episodes]
        scores = [value for value in values if value is not None]
        output[field] = {"count": len(scores), "minimum": min(scores) if scores else None,
            "maximum": max(scores) if scores else None,
            "mean": statistics.mean(scores) if scores else None,
            "standard_deviation": statistics.pstdev(scores) if scores else None,
            "repetition_values": scores}
    return output


def _indicator_progression(events: Iterable[Mapping[str, Any]]) -> dict[str, dict[str, Any]]:
    observations: dict[str, list[dict[str, Any]]] = {}
    for event in events:
        if event.get("event_type") != "gcastarter.current_game_state":
            continue
        payload = _payload(event)
        default_observation = (payload.get("source_observation_id") or
            _correlations(event).get("observation_id"))
        score = payload.get("score")
        if isinstance(score, Mapping):
            score = score.get("value")
        score_value = _finite_number(score if score is not None else payload.get("score_value"))
        if score_value is not None:
            observations.setdefault("Score", []).append({"value": score_value,
                "maximum": None, "timestamp_s": _finite_number(payload.get(
                    "source_timestamp_s")) or _time(event),
                "observation_id": default_observation,
                "execution_id": ((payload.get("execution") or {}).get("execution_id")
                    if isinstance(payload.get("execution"), Mapping) else None)})
        for item in payload.get("health_resources", ()) or ():
            if not isinstance(item, Mapping):
                continue
            name = str(item.get("name") or item.get("kind") or "").strip()
            value = _finite_number(item.get("value"))
            if not name or value is None:
                continue
            timestamp = _finite_number(item.get("source_timestamp_s"))
            if timestamp is None:
                timestamp = _time(event)
            observations.setdefault(name, []).append({"value": value,
                "maximum": _finite_number(item.get("maximum", item.get("max_value"))),
                "timestamp_s": timestamp,
                "observation_id": item.get("source_observation_id") or default_observation,
                "execution_id": ((payload.get("execution") or {}).get("execution_id")
                    if isinstance(payload.get("execution"), Mapping) else None)})
    result = {}
    for name, rows in observations.items():
        rows.sort(key=lambda item: (item["timestamp_s"] is None,
            item["timestamp_s"] if item["timestamp_s"] is not None else float("inf")))
        changes = []
        previous = None
        for row in rows:
            if previous is not None and row["value"] != previous["value"]:
                changes.append({"previous_value": previous["value"],
                    "current_value": row["value"],
                    "delta": row["value"] - previous["value"],
                    "timestamp_s": row["timestamp_s"],
                    "observation_id": row["observation_id"],
                    "execution_id": row.get("execution_id")})
            previous = row
        values = [row["value"] for row in rows]
        result[name] = {"initial_value": values[0], "final_value": values[-1],
            "minimum": min(values), "maximum": max(values), "sample_count": len(values),
            "changes": changes, "samples": rows}
    return result


def _lifecycle_progression(events: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    transitions = []
    previous_state = None
    for event in events:
        payload = _payload(event)
        state = None
        if event.get("event_type") == "gcastarter.current_game_state":
            lifecycle = payload.get("lifecycle")
            if isinstance(lifecycle, Mapping):
                state = lifecycle.get("state")
        elif event.get("event_type") in {"gcastarter.lifecycle", "gcastarter.lifecycle_state"}:
            state = payload.get("state", payload.get("lifecycle_state"))
        if state is not None and str(state) != previous_state:
            transitions.append({"state": str(state), "timestamp_s": _time(event),
                "timestamp_monotonic": _finite_number(event.get("timestamp_monotonic")),
                "observation_id": (payload.get("source_observation_id") or
                    _correlations(event).get("observation_id")), "event_id": event.get("event_id")})
            previous_state = str(state)
        if event.get("event_type") == "gcastarter.start_restart":
            transitions.append({"phase": payload.get("phase"),
                "recovery_kind": payload.get("original_kind", payload.get("kind")),
                "recovery_id": payload.get("recovery_id"), "timestamp_s": _time(event),
                "timestamp_monotonic": _finite_number(event.get("timestamp_monotonic")),
                "observation_id": _correlations(event).get("observation_id"),
                "event_id": event.get("event_id")})
    return transitions


def _ocr_observation_rows(events: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    result = []
    seen = set()
    for event in events:
        if event.get("event_type") not in {"gcastarter.ppocrv5", "gcastarter.gameplay_text_observation"}:
            continue
        payload = _payload(event)
        observation_id = (payload.get("source_observation_id") or
            _correlations(event).get("observation_id"))
        timestamp = _finite_number(payload.get("source_timestamp_s"))
        if timestamp is None:
            timestamp = _finite_number(payload.get("game_timestamp_s"))
        if timestamp is None:
            timestamp = _time(event)
        regions = []
        for region in payload.get("regions", ()) or ():
            if not isinstance(region, Mapping):
                continue
            text = " ".join(str(region.get("text") or "").split())
            if not text:
                continue
            key = (str(observation_id), text.casefold(), json.dumps(region.get("bbox"), sort_keys=True))
            if key in seen:
                continue
            seen.add(key)
            regions.append({"text": text, "bbox": region.get("bbox"),
                "confidence": _finite_number(region.get("confidence"))})
        if regions:
            result.append({"source_observation_id": str(observation_id or ""),
                "source_timestamp_s": timestamp, "regions": regions})
    return result


def calculate_gameplay_failure_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Consolidate OCR messages and attach only trace-supported execution links."""
    rows = list(events)
    messages = consolidate_ocr_evidence(_ocr_observation_rows(rows))
    executions_by_observation: dict[str, dict[str, dict[str, Any]]] = {}
    all_executions: dict[str, dict[str, Any]] = {}
    for event in rows:
        if event.get("event_type") not in {"action.execution", "action.execution_feedback",
                "gcastarter.gameplay_execution_evidence"}:
            continue
        payload = _payload(event)
        invocation_id = str(payload.get("execution_id") or payload.get("script_execution_id") or
            _correlations(event).get("script_execution_id") or _correlations(event).get("execution_id") or "")
        if not invocation_id:
            continue
        script_id = payload.get("script_id")
        identity = {"execution_id": invocation_id, "script_id": script_id}
        all_executions[invocation_id] = identity
        observation_ids = {str(value) for value in (
            payload.get("source_observation_id"), payload.get("pre_action_observation_id"),
            payload.get("result_observation_id"), payload.get("execution_observation_id"),
            payload.get("before_observation_id"), payload.get("after_observation_id"),
            _correlations(event).get("observation_id")) if value}
        for observation_id in observation_ids:
            executions_by_observation.setdefault(observation_id, {})[invocation_id] = identity
    result = []
    failure_counts = {}
    script_counts = {}
    for message in messages:
        candidates = {}
        for observation_id in message.get("observation_ids", ()):
            candidates.update(executions_by_observation.get(str(observation_id), {}))
        normalized = str(message.get("normalized_text") or "")
        runtime_links = []
        for event in rows:
            if event.get("event_type") != "gcastarter.gameplay_failure_assessment":
                continue
            payload = _payload(event)
            text = " ".join(str(payload.get("identified_failure_message") or "").casefold().split())
            if text and text in normalized or normalized and normalized in text:
                for execution in payload.get("associated_executions", ()) or ():
                    if isinstance(execution, Mapping) and execution.get("execution_id"):
                        identity = {"execution_id": str(execution["execution_id"]),
                            "script_id": execution.get("script_id")}
                        candidates[identity["execution_id"]] = identity
                        runtime_links.append(identity)
        associations = sorted(candidates.values(), key=lambda item: item["execution_id"])
        message["associated_executions"] = associations
        message["association_status"] = ("trace_correlated" if len(associations) == 1 else
            "ambiguous" if len(associations) > 1 else "unassociated")
        message["association_source"] = "trace_observation_links" if associations else None
        if runtime_links:
            message["association_source"] = "runtime_failure_feedback_trace"
        if message.get("kind") == "gameplay_failure":
            failure_counts[message["message"]] = int(message.get("occurrence_count") or 0)
            for execution in associations:
                script = str(execution.get("script_id") or "unknown")
                script_counts[script] = script_counts.get(script, 0) + int(
                    message.get("occurrence_count") or 0)
        result.append(message)
    return {"ocr_region_count": sum(int(row.get("occurrence_count") or 0) for row in messages),
        "message_count": len(messages), "failure_message_count": len(failure_counts),
        "failure_counts_by_message": dict(sorted(failure_counts.items())),
        "failure_counts_by_script": dict(sorted(script_counts.items())),
        "messages": result}


def _script_execution_metrics(events: list[Mapping[str, Any]], trace_metrics: Mapping[str, Any],
                              indicators: Mapping[str, Any]) -> dict[str, Any]:
    records = ((trace_metrics.get("script_execution") or {}).get("verified_steps") or [])
    grouped: dict[str, dict[str, Any]] = {}
    for record in records:
        if not isinstance(record, Mapping):
            continue
        invocation = str(record.get("script_execution_id") or "")
        if not invocation:
            continue
        row = grouped.setdefault(invocation, {"execution_id": invocation,
            "script_id": record.get("script_id"), "steps": [], "native_execution_ids": []})
        row["steps"].append(dict(record))
        row["native_execution_ids"].extend(str(value) for value in
            record.get("native_execution_ids", ()) if value)
    event_times: dict[str, list[float]] = {}
    invocation_states: dict[str, set[str]] = {}
    invocation_before: dict[str, set[str]] = {}
    invocation_after: dict[str, set[str]] = {}
    invocation_requested_steps: dict[str, set[Any]] = {}
    for event in events:
        payload = _payload(event)
        invocation = str(payload.get("script_execution_id") or
            _correlations(event).get("script_execution_id") or "")
        if invocation and _finite_number(event.get("timestamp_monotonic")) is not None:
            event_times.setdefault(invocation, []).append(float(event["timestamp_monotonic"]))
        if invocation:
            state = str(payload.get("physical_execution_status") or payload.get("state") or "").casefold()
            if state in {"completed", "failed", "interrupted", "cancelled", "error", "timeout"}:
                invocation_states.setdefault(invocation, set()).add(state)
            for value in (payload.get("source_observation_id"),
                    payload.get("pre_action_observation_id"),
                    _correlations(event).get("observation_id")):
                if value:
                    invocation_before.setdefault(invocation, set()).add(str(value))
            for value in (payload.get("result_observation_id"), payload.get("after_observation_id"),
                    payload.get("execution_observation_id")):
                if value:
                    invocation_after.setdefault(invocation, set()).add(str(value))
            if payload.get("step_index") is not None:
                invocation_requested_steps.setdefault(invocation, set()).add(payload["step_index"])
        if invocation and payload.get("script_id") and invocation not in grouped:
            grouped[invocation] = {"execution_id": invocation, "script_id": payload.get("script_id"),
                "steps": [], "native_execution_ids": []}
    result = []
    for invocation, row in grouped.items():
        steps = row["steps"]
        step_indexes = {item.get("step_index") for item in steps}
        confirmed = [item for item in steps if item.get("status") == "completed"]
        requested = [item.get("requested_inputs") for item in steps]
        physical = [item.get("confirmed_physical_inputs") for item in confirmed
            if isinstance(item.get("confirmed_physical_inputs"), Mapping)]
        statuses = [str(item.get("status") or "unverified") for item in steps]
        states = invocation_states.get(invocation, set())
        start = min(event_times.get(invocation, ()), default=None)
        end = max(event_times.get(invocation, ()), default=None)
        timing = None if start is None or end is None else max(0.0, end - start)
        row.update({"invocation_count": 1,
            "completed_count": int(any(status == "completed" for status in statuses) or
                "completed" in states),
            "failed_count": int(any(status in {"failed", "error", "timeout"}
                for status in statuses) or bool(states & {"failed", "error", "timeout"})),
            "interrupted_count": int(any(status in {"interrupted", "cancelled"}
                for status in statuses) or bool(states & {"interrupted", "cancelled"})),
            "requested_step_count": max(len(step_indexes), len(invocation_requested_steps.get(invocation, ()))),
            "confirmed_step_count": len(confirmed),
            "requested_inputs": requested, "physically_executed_inputs": physical,
            "execution_duration_s": timing, "started_at_monotonic_s": start,
            "ended_at_monotonic_s": end,
            "before_observation_ids": sorted(invocation_before.get(invocation, set()) |
                {str(item.get("source_observation_id")) for item in steps
                    if item.get("source_observation_id")}),
            "after_observation_ids": sorted(invocation_after.get(invocation, set()) |
                {str(item.get("result_observation_id")) for item in steps
                    if item.get("result_observation_id")}),
            "associated_indicator_changes": [change for name, indicator in indicators.items()
                for change in indicator.get("changes", ())
                if change.get("execution_id") == invocation]})
        result.append(row)
    return {"invocation_count": len(result),
        "completed_count": sum(row["completed_count"] for row in result),
        "failed_count": sum(row["failed_count"] for row in result),
        "interrupted_count": sum(row["interrupted_count"] for row in result),
        "requested_step_count": sum(row["requested_step_count"] for row in result),
        "confirmed_step_count": sum(row["confirmed_step_count"] for row in result),
        "scripts": result}


def _repeated_actions(events: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    physical = []
    for event in events:
        if event.get("event_type") != "action.execution_feedback":
            continue
        payload = _payload(event)
        if payload.get("actual_input") is not True:
            continue
        script_id = payload.get("script_id")
        keys = sorted(str(value) for value in payload.get("held_keys", ()) or ())
        buttons = sorted(str(value) for value in payload.get("held_buttons", ()) or ())
        pointer = payload.get("pointer")
        signature = {"script_id": script_id, "keys": keys, "mouse_buttons": buttons,
            "target_coordinates": pointer if isinstance(pointer, (list, tuple)) else None}
        physical.append({"signature": signature, "execution_id": payload.get("execution_id") or
            _correlations(event).get("execution_id"), "timestamp_s": _time(event),
            "observation_id": payload.get("pre_action_observation_id") or
                _correlations(event).get("observation_id")})
    physical.sort(key=lambda row: (row["timestamp_s"] is None,
        row["timestamp_s"] if row["timestamp_s"] is not None else float("inf")))
    sequences = []
    for action in physical:
        key = json.dumps(action["signature"], sort_keys=True)
        if not sequences or sequences[-1]["signature_key"] != key:
            sequences.append({"signature_key": key, "signature": action["signature"], "actions": []})
        sequences[-1]["actions"].append(action)
    return [{"script_id": sequence["signature"].get("script_id"),
        "input_controls": {"keys": sequence["signature"]["keys"],
            "mouse_buttons": sequence["signature"]["mouse_buttons"]},
        "target_coordinates": sequence["signature"].get("target_coordinates"),
        "execution_count": len(sequence["actions"]),
        "consecutive_repetitions": max(0, len(sequence["actions"]) - 1),
        "start_timestamp_s": sequence["actions"][0]["timestamp_s"],
        "end_timestamp_s": sequence["actions"][-1]["timestamp_s"],
        "elapsed_s": (sequence["actions"][-1]["timestamp_s"] -
            sequence["actions"][0]["timestamp_s"] if len(sequence["actions"]) > 1 and
            sequence["actions"][-1]["timestamp_s"] is not None and
            sequence["actions"][0]["timestamp_s"] is not None else None),
        "execution_ids": list(dict.fromkeys(str(action["execution_id"])
            for action in sequence["actions"] if action.get("execution_id"))),
        "observation_ids": list(dict.fromkeys(str(action["observation_id"])
            for action in sequence["actions"] if action.get("observation_id")))}
        for sequence in sequences]


def _artifact_path(root: Path, value: Any) -> dict[str, Any] | None:
    if not value:
        return None
    path = Path(str(value))
    resolved = path if path.is_absolute() else root / path
    try:
        display = str(resolved.resolve().relative_to(root.resolve()))
    except (OSError, ValueError):
        display = str(path)
    return {"path": display, "available": resolved.is_file()}


def _evidence_references(root: Path, events: list[Mapping[str, Any]],
                         run_id: str, episode_id: str, game_id: str) -> dict[str, Any]:
    screenshots = []
    scripts: dict[str, Any] = {}
    for event in events:
        payload = _payload(event)
        event_type = event.get("event_type")
        if event_type in {"observation.available", "evidence.screenshot_retained"}:
            observation_id = (_correlations(event).get("observation_id") or
                payload.get("observation_id"))
            reference = _artifact_path(root, payload.get("screenshot") or payload.get("path"))
            if observation_id and reference:
                screenshots.append({"observation_id": str(observation_id),
                    "timestamp_s": _time(event), **reference})
        if event_type in {"gcastarter.strategic_scripts", "gcastarter.script_arbitration"}:
            for script in payload.get("registered_scripts", ()) or ():
                if isinstance(script, Mapping) and script.get("script_id"):
                    scripts[str(script["script_id"])] = dict(script)
        parsed = payload.get("parsed")
        if isinstance(parsed, Mapping):
            for script in parsed.get("new_scripts", ()) or ():
                if isinstance(script, Mapping) and script.get("script_id"):
                    scripts[str(script["script_id"])] = dict(script)
    screenshots = list({(item["observation_id"], item["path"]): item
        for item in screenshots}.values())
    debug_dirs = [path for path in (root / "gcastarter_debug").glob("*")
        if path.is_dir() and run_id in path.name and game_id in path.name]
    request_artifacts = []
    for debug_dir in debug_dirs:
        event_file = debug_dir / "events.jsonl"
        if not event_file.is_file():
            continue
        for line in event_file.read_text(encoding="utf-8").splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("event_type") not in {"vlm.request", "vlm.response", "model.request",
                    "model.response"}:
                continue
            payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
            request_artifacts.append({"request_id": event.get("request_id") or
                payload.get("request_id"), "prompt": _artifact_path(debug_dir,
                    payload.get("prompt_ref")), "response": _artifact_path(debug_dir,
                    payload.get("response_ref"))})
    return {"screenshots": sorted(screenshots, key=lambda row: (
            row.get("timestamp_s") is None, row.get("timestamp_s") or 0.0)),
        "strategic_prompt_responses": request_artifacts,
        "script_definitions": scripts}


def _strategic_metrics(events: list[Mapping[str, Any]], evidence: Mapping[str, Any]) -> dict[str, Any]:
    request_types = {"model.request.created", "model.request", "vlm.request"}
    response_types = {"model.response", "vlm.response", "gcastarter.codex.inference"}
    requests: dict[str, Mapping[str, Any]] = {}
    responses: dict[str, Mapping[str, Any]] = {}
    for event in events:
        request_id = _request_id(event)
        if not request_id or not _is_strategic_request(event):
            continue
        if event.get("event_type") in request_types:
            requests[request_id] = event
        elif event.get("event_type") in response_types:
            responses[request_id] = event
    intervals = []
    request_times = []
    for request_id, event in requests.items():
        value = _finite_number(event.get("timestamp_monotonic"))
        if value is None:
            value = _time(event)
        if value is not None:
            request_times.append((value, request_id))
    request_times.sort()
    intervals = [right[0] - left[0] for left, right in zip(request_times, request_times[1:])
        if right[0] >= left[0]]
    response_latencies = [_finite_number(_payload(event).get("latency_s"))
        for event in responses.values()]
    response_latencies = [value for value in response_latencies if value is not None]
    linked_executions = collect_strategic_request_evidence(events, evidence)
    freshness = calculate_recommendation_freshness_metrics(events)
    freshness_measurements = freshness.get("measurements", [])
    recommended: set[tuple[str, str]] = set()
    registered: set[tuple[str, str]] = set()
    for request_id, event in requests.items():
        response = responses.get(request_id)
        if response is None:
            continue
        payload = _payload(response)
        parsed = payload.get("parsed") if isinstance(payload.get("parsed"), Mapping) else {}
        for script_id in [*(parsed.get("recommended_script_ids") or ()),
                *(parsed.get("recommended_existing_script_ids") or ()),
                *(payload.get("recommended_script_ids") or ())]:
            if script_id:
                recommended.add((request_id, str(script_id)))
        for script in parsed.get("new_scripts", ()) or ():
            if isinstance(script, Mapping) and script.get("script_id"):
                registered.add((request_id, str(script["script_id"])))
    for event in events:
        if event.get("event_type") != "gcastarter.strategic_scripts":
            continue
        request_id = _request_id(event)
        if request_id:
            registered.update((request_id, str(script_id)) for script_id in
                _payload(event).get("registered_script_ids", ()) or () if script_id)
    executed = {(row.get("request_id"), row.get("script_id")) for row in freshness_measurements}
    delays = {field: [row.get(field) for row in freshness_measurements]
        for field in ("source_to_response_s", "response_to_execution_s", "source_to_execution_s")}
    return {"submitted_count": len(requests),
        "completed_count": sum(1 for request_id in requests if request_id in responses and
            str(_payload(responses[request_id]).get("status") or "").casefold() in
            {"valid", "complete", "completed", "empty", "invalid"}),
        "failed_count": sum(1 for request_id in requests if request_id in responses and
            str(_payload(responses[request_id]).get("status") or "").casefold() in
            {"failed", "error", "timeout", "timed_out", "cancelled"}),
        "pending_count": sum(1 for request_id in requests if request_id not in responses),
        "recommended_script_count": len(recommended), "registered_script_count": len(registered),
        "executed_script_count": len(executed),
        "recommended_scripts_executed_percent": (100.0 * len(recommended & executed) /
            len(recommended) if recommended else None),
        "latency_s": _distribution(response_latencies),
        "request_interval_s": _distribution(intervals),
        "source_observation_to_response_s": _distribution(delays["source_to_response_s"]),
        "response_to_execution_s": _distribution(delays["response_to_execution_s"]),
        "source_observation_to_execution_s": _distribution(delays["source_to_execution_s"]),
        "requests": [{"request_id": request_id,
            "source_observation_id": (_payload(event).get("source_observation_id") or
                _correlations(event).get("observation_id")),
            "request_timestamp_s": _time(event),
            "response_id": responses.get(request_id, {}).get("event_id") if isinstance(
                responses.get(request_id), Mapping) else None,
            "response_timestamp_s": _time(responses[request_id]) if request_id in responses else None,
            "status": (_payload(responses[request_id]).get("status") if request_id in responses
                else "pending"),
            "recommended_script_ids": sorted(script_id for request, script_id in recommended
                if request == request_id),
            "registered_script_ids": sorted(script_id for request, script_id in registered
                if request == request_id),
            "execution_ids": sorted({row.get("execution_id") for row in linked_executions
                if row.get("request_id") == request_id} |
                {row.get("execution_id") for row in freshness_measurements
                    if row.get("request_id") == request_id})}
            for request_id, event in sorted(requests.items())],
        "recommendation_execution_links": linked_executions,
        "recommendation_freshness": freshness}


def _episode_report(root: Path, run_id: str, game_id: str, episode_id: str,
                    events: list[Mapping[str, Any]]) -> dict[str, Any]:
    duration_s = episode_gameplay_duration(events)
    trace_metrics = calculate_trace_metrics(events, duration_s=duration_s)
    indicators = _indicator_progression(events)
    evidence_refs = _evidence_references(root, events, run_id, episode_id, game_id)
    strategic_evidence = {"all_screenshots": [{"screenshot_id": item["observation_id"],
        "image_path": str((root / item["path"]).resolve())} for item in
        evidence_refs.get("screenshots", ()) if item.get("observation_id") and item.get("path")]}
    score = _score_progression(events)
    recovery = calculate_start_restart_metrics(list(events))
    recovery["failed_recovery_count"] = recovery.get("unconfirmed_count", 0)
    recovery["successful_recovery_count"] = recovery.get("confirmed_count", 0)
    recovery["attempt_count"] = recovery.get("started_count", 0)
    script_metrics = _script_execution_metrics(list(events), trace_metrics, indicators)
    return {"run_id": run_id, "game_id": game_id, "episode_id": episode_id,
        "duration_s": duration_s, "benchmark_score": score,
        "trace_metrics": trace_metrics,
        "start_restart_metrics": recovery,
        "lifecycle_transitions": _lifecycle_progression(events),
        "indicator_progression": indicators,
        "current_state_metrics": calculate_current_state_metrics(events),
        "objective_indicator_metrics": calculate_objective_indicator_metrics(events),
        "runtime_score_reward_metrics": calculate_runtime_score_reward_metrics(events),
        "script_execution_metrics": script_metrics,
        "repeated_actions": _repeated_actions(events),
        "ocr_messages": calculate_gameplay_failure_metrics(events),
        "strategic_metrics": _strategic_metrics(list(events), strategic_evidence),
        "evidence_references": evidence_refs}


def render_postmortem(report: Mapping[str, Any]) -> str:
    lines = ["# Deterministic gameplay postmortem", "",
        f"Episodes: {len(report.get('episodes', ())) }", "",
        "## Benchmark scores", "",
        "Benchmark scores come only from `evaluator.score` trace events. Gameplay score peaks and final readings are separate.", "",
        "| Game | Repetitions with scores | Raw min / mean / max / SD | Normalized min / mean / max / SD |",
        "|---|---:|---:|---:|"]
    for game in report.get("games", ()):
        score = game.get("benchmark_score", {})
        def cell(name):
            value = score.get(name, {})
            return " / ".join("N/A" if value.get(key) is None else f"{value[key]:.4f}"
                for key in ("minimum", "mean", "maximum", "standard_deviation"))
        lines.append(f"| {game.get('game_id')} | {score.get('raw_score', {}).get('count', 0)} | "
            f"{cell('raw_score')} | {cell('normalized_score')} |")
    for episode in report.get("episodes", ()):
        lines += ["", f"## {episode.get('game_id')} — {episode.get('episode_id')}", "",
            f"- Benchmark raw / normalized: {episode['benchmark_score'].get('raw_score')} / "
            f"{episode['benchmark_score'].get('normalized_score')}",
            f"- Peak / final gameplay score: {episode['benchmark_score'].get('peak_gameplay_score')} / "
            f"{episode['benchmark_score'].get('final_gameplay_score')}"]
        recovery = episode.get("start_restart_metrics", {})
        lines += [f"- Recovery attempts / confirmed / unconfirmed: {recovery.get('attempt_count', 0)} / "
            f"{recovery.get('successful_recovery_count', 0)} / {recovery.get('failed_recovery_count', 0)}"]
        lines += ["", "### Indicators", "", "| Indicator | Initial | Final | Minimum | Maximum | Changes |", "|---|---:|---:|---:|---:|---:|"]
        for name, item in sorted((episode.get("indicator_progression") or {}).items()):
            lines.append(f"| {name} | {item.get('initial_value')} | {item.get('final_value')} | "
                f"{item.get('minimum')} | {item.get('maximum')} | {len(item.get('changes', []))} |")
        scripts = episode.get("script_execution_metrics", {}).get("scripts", ())
        lines += ["", "### Script execution", "", "| Script | Invocations | Completed | Failed | Interrupted | Requested / confirmed steps |", "|---|---:|---:|---:|---:|---:|"]
        if scripts:
            for item in scripts:
                lines.append(f"| {item.get('script_id')} | {item.get('invocation_count', 0)} | "
                    f"{item.get('completed_count', 0)} | {item.get('failed_count', 0)} | "
                    f"{item.get('interrupted_count', 0)} | {item.get('requested_step_count', 0)} / "
                    f"{item.get('physically_confirmed_step_count', 0)} |")
        else:
            lines.append("| N/A | 0 | 0 | 0 | 0 | 0 / 0 |")
        repeated = episode.get("repeated_actions", ())
        lines += ["", "### Repeated physical actions", ""]
        if repeated:
            for item in repeated:
                lines.append(f"- `{item.get('script_id')}` controls={item.get('controls')} "
                    f"target={item.get('target')} count={item.get('execution_count')} "
                    f"consecutive={item.get('consecutive_repetitions')} elapsed_s={item.get('elapsed_s')}")
        else:
            lines.append("No repeated physical action sequence was measured.")
        messages = episode.get("ocr_messages", {}).get("messages", ())
        lines += ["", "### OCR messages", ""]
        if messages:
            for item in messages:
                associations = item.get("associated_executions", ())
                ambiguity = " (ambiguous association)" if item.get("ambiguous") else ""
                lines.append(f"- `{item.get('message')}` ×{item.get('occurrence_count', 0)}; "
                    f"observations={item.get('observation_ids', [])}; "
                    f"executions={associations}{ambiguity}")
        else:
            lines.append("No OCR messages were measured.")
        strategic = episode.get("strategic_metrics", {})
        lines += ["", "### Strategic requests", "",
            f"Submitted / completed / failed / pending: {strategic.get('submitted_count', 0)} / "
            f"{strategic.get('completed_count', 0)} / {strategic.get('failed_count', 0)} / "
            f"{strategic.get('pending_count', 0)}",
            f"Latency P50 / P95: {strategic.get('latency_s', {}).get('p50')} / "
            f"{strategic.get('latency_s', {}).get('p95')} s; request interval P50 / P95: "
            f"{strategic.get('request_interval_s', {}).get('p50')} / "
            f"{strategic.get('request_interval_s', {}).get('p95')} s",
            f"Recommended / registered / executed scripts: {strategic.get('recommended_script_count', 0)} / "
            f"{strategic.get('registered_script_count', 0)} / {strategic.get('executed_script_count', 0)}"]
        lines += ["", "### Evidence references", ""]
        for item in episode.get("evidence_references", {}).get("screenshots", ()):
            lines.append(f"- Screenshot `{item.get('observation_id')}`: `{item.get('path')}` "
                f"(available={str(bool(item.get('available'))).lower()})")
        refs = episode.get("evidence_references", {})
        for item in refs.get("strategic_prompt_responses", ()):
            for kind in ("prompt", "response"):
                artifact = item.get(kind)
                if isinstance(artifact, Mapping):
                    lines.append(f"- Strategic {kind} `{item.get('request_id')}`: `{artifact.get('path')}`")
        for script_id in sorted(refs.get("script_definitions", {})):
            lines.append(f"- Script definition `{script_id}` (definition retained in postmortem JSON)")
        trace = refs.get("trace")
        if isinstance(trace, Mapping):
            lines.append(f"- Raw trace: `{trace.get('path')}`")
    return "\n".join(lines) + "\n"


def run_postmortem(output_root: Path) -> dict[str, Any]:
    """Write deterministic JSON and Markdown reports from retained episode traces."""
    root = Path(output_root).resolve()
    from tools.trace.writer import read_trace_jsonl
    episodes = []
    for trace_path in sorted((root / "episodes").glob("*/trace.jsonl")):
        header, events = read_trace_jsonl(trace_path)
        if not events:
            continue
        first = events[0]
        run_id = str(first.get("run_id") or header.get("run_id") or trace_path.parent.name)
        game_id = str(first.get("game_id") or header.get("game_id") or "unknown")
        episode_id = str(first.get("episode_id") or header.get("episode_id") or trace_path.parent.name)
        episode = _episode_report(root, run_id, game_id, episode_id, events)
        episode["evidence_references"]["trace"] = _artifact_path(root, trace_path)
        episodes.append(episode)
    by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in episodes:
        by_game.setdefault(str(episode["game_id"]), []).append(episode)
    games = [{"game_id": game_id, "repetition_count": len(repetitions),
        "benchmark_score": _score_summary(repetitions)}
        for game_id, repetitions in sorted(by_game.items())]
    result = {"schema_version": 3, "status": "complete" if episodes else "unavailable",
        "episodes": episodes, "games": games}
    report_root = root / "postmortem"
    report_root.mkdir(parents=True, exist_ok=True)
    (report_root / "postmortem.json").write_text(json.dumps(result,
        ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    (report_root / "postmortem.md").write_text(render_postmortem(result), encoding="utf-8")
    return {"status": result["status"], "report": "postmortem/postmortem.md",
        "episodes": len(episodes), "games": len(games)}
