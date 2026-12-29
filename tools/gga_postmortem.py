"""Deterministic trace-backed postmortem reports for GGA evaluations."""
from __future__ import annotations

import hashlib
import json
import math
import re
from difflib import SequenceMatcher
from pathlib import Path
import statistics
from urllib.parse import parse_qsl, urlencode, urlsplit
import warnings
from typing import Any, Iterable, Mapping


STRATEGIC_FRESHNESS_WINDOW_S = 10.0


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

def _percentile95(values: list[float]) -> float | None:
    if not values:
        return None
    ordered = sorted(float(value) for value in values)
    return ordered[max(0, math.ceil(0.95 * len(ordered)) - 1)]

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

def calculate_recommendation_freshness_metrics(
        events: Iterable[Mapping[str, Any]], *,
        freshness_window_s: float = STRATEGIC_FRESHNESS_WINDOW_S) -> dict[str, Any]:
    """Correlate strategic request, response, recommendation and execution times."""
    freshness_window = _finite_number(freshness_window_s)
    if freshness_window is None or freshness_window <= 0:
        freshness_window = STRATEGIC_FRESHNESS_WINDOW_S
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
        elif recommendation_age > freshness_window:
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
            reading = payload.get("reading")
            reading = reading if isinstance(reading, Mapping) else {}
            raw = _finite_number(payload.get("raw_score"))
            if raw is None:
                raw = _finite_number(payload.get("best", reading.get("best_value")))
            if raw is None:
                raw = _finite_number(reading.get("value", payload.get("current_score",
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


def _individual_game_scores(report: Mapping[str, Any]) -> dict[str, list[float]]:
    scores: dict[str, list[float]] = {}
    for episode in report.get("episodes", ()) or ():
        if not isinstance(episode, Mapping):
            continue
        game_id = str(episode.get("game_id") or "")
        score = _finite_number((episode.get("benchmark_score") or {}).get("normalized_score"))
        if game_id and score is not None:
            scores.setdefault(game_id, []).append(score)
    if scores:
        return scores
    for game in report.get("games", ()) or ():
        if not isinstance(game, Mapping):
            continue
        values = (game.get("benchmark_score") or {}).get("normalized_score", {}).get(
            "repetition_values", ())
        scores[str(game.get("game_id") or "")] = [number for value in values
            if (number := _finite_number(value)) is not None]
    return {game_id: values for game_id, values in scores.items() if game_id}


def _benchmark_identity(payload: Mapping[str, Any]) -> dict[str, Any] | None:
    """Project score-relevant settings while excluding run-specific metadata."""
    config = payload.get("config", payload)
    if not isinstance(config, Mapping):
        return None
    model = config.get("strategic_model")
    prompt = config.get("strategic_prompt")
    if model is None:
        model = {}
    if prompt is None:
        prompt = {}
    if not isinstance(model, Mapping) or not isinstance(prompt, Mapping):
        return None
    model_id = model.get("model_id")
    endpoint = model.get("endpoint")
    endpoint_fingerprint = None
    if isinstance(endpoint, str) and endpoint:
        try:
            parsed = urlsplit(endpoint)
            if parsed.scheme and parsed.hostname:
                address = f"{parsed.scheme.casefold()}://{parsed.hostname.casefold()}"
                if parsed.port is not None:
                    address += f":{parsed.port}"
                address += parsed.path.rstrip("/")
                safe_query = [(key, value) for key, value in parse_qsl(
                    parsed.query, keep_blank_values=True)
                    if not re.search(r"(?:key|token|auth|secret|password|credential)",
                        key, re.I)]
                address += "?" + urlencode(sorted(safe_query)) if safe_query else ""
                endpoint_fingerprint = hashlib.sha256(address.encode("utf-8")).hexdigest()
        except ValueError:
            endpoint_fingerprint = None
    execution = config.get("script_execution", {})
    debug = config.get("debug", {})
    if not isinstance(execution, Mapping):
        execution = {}
    if not isinstance(debug, Mapping):
        debug = {}
    keys = {
        "games": sorted(str(game) for game in config.get("games", ()) or ()),
        "duration_s_per_game": config.get("duration_s_per_game"),
        "runs": config.get("runs"), "seed": config.get("seed"),
        "evaluation_mode": config.get("evaluation_mode"),
        "artifact_profile": config.get("artifact_profile"),
        "ppocr_enabled": config.get("ppocr_enabled", True),
        "debug_enabled": debug.get("enabled", False),
        "eval_start_restart": config.get("eval_start_restart", False),
        "start_restart_opportunity_limit": config.get(
            "start_restart_opportunity_limit", 5),
        "script_execution": {"explorer_seed": execution.get("explorer_seed")},
        "strategic_model": {"cpu_only": model_id is None,
            **{key: model.get(key) for key in (
                "backend", "model_id", "reasoning_effort", "max_tokens",
                "timeout_s")}, "endpoint_fingerprint": endpoint_fingerprint},
        "strategic_prompt": {key: prompt.get(key) for key in (
            "call_interval_s", "initial_wait_s", "screenshot_interval_s",
            "max_screenshots", "max_images", "max_scripts", "max_words",
            "variant")},
    }
    if (not keys["games"] or keys["duration_s_per_game"] is None or
            keys["seed"] is None or (model_id is not None and
                (keys["strategic_prompt"]["call_interval_s"] is None or
                 (model.get("backend") in {"gamescaling", "openai_compatible"} and
                    endpoint_fingerprint is None)))):
        return None
    return keys


def _artifact_benchmark_identity(root: Path) -> dict[str, Any] | None:
    if root.name == "postmortem":
        root = root.parent
    for filename in ("config.json", "results.json"):
        path = root / filename
        if path.is_file():
            try:
                payload = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if isinstance(payload, Mapping):
                identity = _benchmark_identity(payload)
                if identity is not None:
                    return identity
    return None


def compare_score_repetitions(candidate: Mapping[str, Any],
        references: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    """Compare normalized per-game repetitions using a one-sided Welch test."""
    from scipy.stats import ttest_ind

    candidate_version = candidate.get("benchmark_version")
    candidate_version = (_normalize_benchmark_version(candidate_version)
        if candidate_version else None)
    candidate_scores = _individual_game_scores(candidate)
    comparisons = []
    role_order = {"current_working": 0, "best_performing": 1}
    for role, reference in sorted(references.items(),
            key=lambda row: (role_order.get(row[0], 2), row[0])):
        reference_report = reference.get("report", {})
        reference_version = reference.get("version") or reference_report.get("benchmark_version")
        reference_version = (_normalize_benchmark_version(reference_version)
            if reference_version else None)
        reference_scores = _individual_game_scores(reference_report)
        candidate_identity = candidate.get("benchmark_identity")
        reference_identity = reference_report.get("benchmark_identity")
        identity_matches = (isinstance(candidate_identity, Mapping) and
            isinstance(reference_identity, Mapping) and
            dict(candidate_identity) == dict(reference_identity) and
            not candidate.get("benchmark_identity_mismatch"))
        comparable_games = sorted(set(candidate_scores) | set(reference_scores))
        if not comparable_games:
            comparisons.append({"reference_role": role, "reference_version": reference_version,
                "reference_postmortem_paths": reference.get("path"),
                "candidate_version": candidate_version, "game_id": None,
                "metric": "normalized_score", "reference_repetition_count": 0,
                "candidate_repetition_count": 0, "reference_mean": None,
                "candidate_mean": None, "reference_standard_deviation": None,
                "candidate_standard_deviation": None, "score_difference": None,
                "p_value": None, "decision": "inconclusive",
                "reason": "no_comparable_game_repetitions"})
            continue
        for game_id in comparable_games:
            reference_values = reference_scores.get(game_id, [])
            candidate_values = candidate_scores.get(game_id, [])
            reference_count, candidate_count = len(reference_values), len(candidate_values)
            enough = reference_count >= 2 and candidate_count >= 2
            reference_mean = statistics.mean(reference_values) if reference_values else None
            candidate_mean = statistics.mean(candidate_values) if candidate_values else None
            reference_sd = statistics.stdev(reference_values) if reference_count >= 2 else None
            candidate_sd = statistics.stdev(candidate_values) if candidate_count >= 2 else None
            p_value = None
            if enough:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore", RuntimeWarning)
                    result = ttest_ind(candidate_values, reference_values, equal_var=False,
                        alternative="less")
                if math.isfinite(float(result.pvalue)):
                    p_value = float(result.pvalue)
            decision = ("inconclusive" if not enough or not identity_matches or
                    p_value is None else
                "revert" if p_value < 0.05 else "retain")
            comparisons.append({"reference_role": role, "reference_version": reference_version,
                "reference_postmortem_paths": reference.get("path"),
                "candidate_version": candidate_version, "game_id": game_id,
                "metric": "normalized_score", "reference_repetition_count": reference_count,
                "candidate_repetition_count": candidate_count, "reference_mean": reference_mean,
                "candidate_mean": candidate_mean, "reference_standard_deviation": reference_sd,
                "candidate_standard_deviation": candidate_sd,
                "score_difference": (candidate_mean - reference_mean
                    if candidate_mean is not None and reference_mean is not None else None),
                "p_value": p_value, "decision": decision,
                "reason": ("benchmark_configuration_mismatch_or_unavailable" if
                        not identity_matches else
                    "undefined_welch_result" if p_value is None and enough and identity_matches else
                    "fewer_than_two_comparable_repetitions_per_version" if not enough else
                    "statistically_significant_deterioration" if decision == "revert" else
                    "no_statistically_significant_deterioration")})
    if any(row["decision"] == "revert" for row in comparisons):
        decision = "revert"
        reason = "at_least_one_reference_comparison_shows_significant_deterioration"
    elif any(row["decision"] == "inconclusive" for row in comparisons):
        decision = "inconclusive"
        reason = "collect_more_comparable_repetitions_before_deciding"
    elif any(row["decision"] == "retain" for row in comparisons):
        decision = "retain"
        reason = "no_reference_comparison_shows_significant_deterioration"
    else:
        decision = "inconclusive"
        reason = "insufficient_comparable_measurements"
    return {"metric": "normalized_score", "test": "one-sided Welch t-test",
        "alternative": "candidate < reference", "significance_threshold": 0.05,
        "candidate_version": candidate_version,
        "reference_versions": [{"role": role, "version": reference.get("version")}
            for role, reference in sorted(references.items())],
        "decision": decision, "reason": reason, "comparisons": comparisons}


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
    rows = list(events)
    lifecycle_starts = {}
    for event in rows:
        if event.get("event_type") != "gcav4.lifecycle_ocr":
            continue
        payload = _payload(event)
        observation_id = str(payload.get("source_observation_id") or "")
        if payload.get("state") == "started" and observation_id:
            lifecycle_starts[observation_id] = event
    for event in rows:
        event_type = event.get("event_type")
        if event_type == "gcav4.lifecycle_ocr":
            payload = _payload(event)
            if payload.get("state") != "completed":
                continue
            lifecycle = payload.get("lifecycle")
            text = (lifecycle.get("text") if isinstance(lifecycle, Mapping) else None)
            if not isinstance(text, str) or not text.strip():
                continue
            observation_id = payload.get("source_observation_id")
            start_event = lifecycle_starts.get(str(observation_id or ""))
            timestamp = _time(start_event) if start_event is not None else _time(event)
            key = (str(observation_id or ""), text.casefold(), "lifecycle")
            if key in seen:
                continue
            seen.add(key)
            result.append({"source_observation_id": str(observation_id or ""),
                "source_timestamp_s": timestamp,
                "regions": [{"text": " ".join(text.split()), "bbox": None,
                    "confidence": None}]})
            continue
        if event_type not in {"gcastarter.ppocrv5", "gcastarter.gameplay_text_observation"}:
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
    lifecycle_starts = {}
    lifecycle_states = {}
    lifecycle_latencies_ms = []
    for event in rows:
        if event.get("event_type") != "gcav4.lifecycle_ocr":
            continue
        payload = _payload(event)
        state = str(payload.get("state") or "unknown").casefold()
        observation_id = str(payload.get("source_observation_id") or "")
        lifecycle_states[state] = lifecycle_states.get(state, 0) + 1
        if state == "started" and observation_id:
            lifecycle_starts[observation_id] = event
        elif state == "completed" and observation_id:
            start = lifecycle_starts.get(observation_id)
            start_time = _finite_number(start.get("timestamp_monotonic")) if start else None
            end_time = _finite_number(event.get("timestamp_monotonic"))
            if start_time is not None and end_time is not None and end_time >= start_time:
                lifecycle_latencies_ms.append((end_time - start_time) * 1000.0)
    ordered_latencies = sorted(lifecycle_latencies_ms)
    lifecycle_ocr = {"started_count": lifecycle_states.get("started", 0),
        "completed_count": lifecycle_states.get("completed", 0),
        "failed_count": sum(count for state, count in lifecycle_states.items()
            if state in {"failed", "error"}),
        "cancelled_count": lifecycle_states.get("cancelled", 0),
        "pending_count": max(0, lifecycle_states.get("started", 0) -
            lifecycle_states.get("completed", 0) - lifecycle_states.get("failed", 0) -
            lifecycle_states.get("error", 0) - lifecycle_states.get("cancelled", 0)),
        "recognized_state_counts": {}, "latency_ms": {"count": len(ordered_latencies),
            "mean": (sum(ordered_latencies) / len(ordered_latencies)
                if ordered_latencies else None),
            "p95": (ordered_latencies[min(len(ordered_latencies) - 1,
                math.ceil(len(ordered_latencies) * .95) - 1)] if ordered_latencies else None),
            "max": ordered_latencies[-1] if ordered_latencies else None}}
    for event in rows:
        if event.get("event_type") == "gcav4.lifecycle_ocr":
            state = _payload(event).get("recognized_state")
            if state:
                key = str(state).casefold()
                lifecycle_ocr["recognized_state_counts"][key] = (
                    lifecycle_ocr["recognized_state_counts"].get(key, 0) + 1)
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
    return {"lifecycle_ocr": lifecycle_ocr,
        "ocr_region_count": sum(int(row.get("occurrence_count") or 0) for row in messages),
        "message_count": len(messages), "failure_message_count": len(failure_counts),
        "failure_counts_by_message": dict(sorted(failure_counts.items())),
        "failure_counts_by_script": dict(sorted(script_counts.items())),
        "messages": result}


def _script_execution_metrics(events: list[Mapping[str, Any]],
                              records: list[Mapping[str, Any]],
                              indicators: Mapping[str, Any]) -> dict[str, Any]:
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
    invocation_expected_steps: dict[str, int] = {}
    terminal_states: dict[str, str] = {}
    terminal_verified: set[str] = set()
    script_step_counts: dict[str, int] = {}
    for event in events:
        payload = _payload(event)
        invocation = str(payload.get("script_execution_id") or
            _correlations(event).get("script_execution_id") or "")
        if invocation and _finite_number(event.get("timestamp_monotonic")) is not None:
            event_times.setdefault(invocation, []).append(float(event["timestamp_monotonic"]))
        if invocation:
            state = str(payload.get("physical_execution_status") or payload.get("state") or "").casefold()
            if state in {"failed", "interrupted", "cancelled", "error", "timeout"}:
                invocation_states.setdefault(invocation, set()).add(state)
            terminal_event = (payload.get("invocation_terminal") is True or
                event.get("event_type") in {"gcastarter.script_invocation",
                    "gcastarter.script_execution_terminal"})
            if terminal_event:
                if any(payload.get(key) is True for key in (
                        "verified", "terminal_verified", "physical_execution_verified")):
                    terminal_verified.add(invocation)
                terminal_states[invocation] = str(payload.get("invocation_status") or
                    payload.get("physical_execution_status") or payload.get("state") or "").casefold()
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
            for key in ("required_step_count", "requested_step_count", "step_count"):
                value = payload.get(key)
                if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
                    invocation_expected_steps[invocation] = max(
                        invocation_expected_steps.get(invocation, 0), value)
        script_id = payload.get("script_id")
        if script_id:
            for key in ("required_step_count", "requested_step_count", "step_count"):
                value = payload.get(key)
                if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
                    script_step_counts[str(script_id)] = max(
                        script_step_counts.get(str(script_id), 0), value)
            for key in ("script", "registered_script", "definition"):
                definition = payload.get(key)
                if isinstance(definition, Mapping) and isinstance(definition.get("steps"), list):
                    script_step_counts[str(script_id)] = len(definition["steps"])
        parsed = payload.get("parsed") if isinstance(payload.get("parsed"), Mapping) else {}
        for script in parsed.get("new_scripts", ()) or ():
            if isinstance(script, Mapping) and script.get("script_id") and isinstance(script.get("steps"), list):
                script_step_counts[str(script["script_id"])] = len(script["steps"])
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
        script_id = row.get("script_id")
        expected = max(invocation_expected_steps.get(invocation, 0),
            script_step_counts.get(str(script_id), 0))
        completed_indexes = {item.get("step_index") for item in confirmed
            if item.get("step_index") is not None}
        if terminal_states.get(invocation) in {"failed", "error", "timeout"} or \
                states & {"failed", "error", "timeout"} or any(
                    status in {"failed", "error", "timeout", "mismatch"} for status in statuses):
            outcome = "failed"
        elif terminal_states.get(invocation) in {"interrupted", "cancelled"} or \
                states & {"interrupted", "cancelled"} or any(
                    status in {"interrupted", "cancelled"} for status in statuses):
            outcome = "interrupted"
        elif terminal_states.get(invocation) == "completed" and invocation in terminal_verified:
            outcome = "completed"
        elif expected > 0 and set(range(expected)).issubset(completed_indexes):
            outcome = "completed"
        elif completed_indexes:
            outcome = "partial"
        else:
            outcome = "incomplete"
        start = min(event_times.get(invocation, ()), default=None)
        end = max(event_times.get(invocation, ()), default=None)
        timing = None if start is None or end is None else max(0.0, end - start)
        row.update({"status": outcome, "required_step_count": expected,
            "requested_step_count": max(len(step_indexes), len(invocation_requested_steps.get(invocation, ())), expected),
            "confirmed_step_count": len(completed_indexes),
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
    by_script: dict[str, dict[str, Any]] = {}
    for invocation in result:
        script_id = str(invocation.get("script_id") or "unknown")
        aggregate = by_script.setdefault(script_id, {"script_id": script_id,
            "invocation_count": 0, "completed_count": 0, "failed_count": 0,
            "interrupted_count": 0, "partial_count": 0, "incomplete_count": 0,
            "requested_step_count": 0,
            "confirmed_step_count": 0, "requested_inputs": [], "physically_executed_inputs": [],
            "execution_durations_s": []})
        aggregate["invocation_count"] += 1
        aggregate[f"{invocation['status']}_count"] += 1
        aggregate["requested_step_count"] += invocation["requested_step_count"]
        aggregate["confirmed_step_count"] += invocation["confirmed_step_count"]
        aggregate["requested_inputs"].extend(invocation["requested_inputs"])
        aggregate["physically_executed_inputs"].extend(invocation["physically_executed_inputs"])
        if invocation["execution_duration_s"] is not None:
            aggregate["execution_durations_s"].append(invocation["execution_duration_s"])
    for aggregate in by_script.values():
        durations = aggregate["execution_durations_s"]
        aggregate["execution_duration_s"] = {"total": sum(durations),
            "mean": statistics.fmean(durations) if durations else None,
            "minimum": min(durations) if durations else None,
            "maximum": max(durations) if durations else None}
    return {"scripts": list(by_script.values()), "invocations": result}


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
        for sequence in sequences if len(sequence["actions"]) >= 2]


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
    episode_request_ids = {request_id for event in events
        if (request_id := _request_id(event)) and _is_strategic_request(event)}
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
    request_artifacts: dict[str, dict[str, Any]] = {}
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
            debug_episode_id = event.get("episode_id")
            request_id = event.get("request_id")
            if debug_episode_id is not None and str(debug_episode_id) != episode_id:
                continue
            if request_id is None or str(request_id) not in episode_request_ids:
                continue
            payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
            item = request_artifacts.setdefault(str(request_id), {"request_id": str(request_id),
                "source_observation_id": event.get("observation_id"),
                "prompt": None, "response": None, "screenshots": []})
            def debug_artifact(value: Any) -> dict[str, Any] | None:
                path = Path(str(value))
                return _artifact_path(root, path if path.is_absolute() else debug_dir / path)
            if payload.get("prompt_ref"):
                item["prompt"] = debug_artifact(payload.get("prompt_ref"))
            if payload.get("response_ref"):
                item["response"] = debug_artifact(payload.get("response_ref"))
            for screenshot in payload.get("screenshot_refs", ()) or ():
                reference = debug_artifact(screenshot)
                if reference:
                    item["screenshots"].append(reference)
    return {"screenshots": sorted(screenshots, key=lambda row: (
            row.get("timestamp_s") is None, row.get("timestamp_s") or 0.0)),
        "strategic_prompt_responses": [request_artifacts[key] for key in sorted(request_artifacts)],
        "script_definitions": scripts}


def _strategic_metrics(events: list[Mapping[str, Any]], evidence: Mapping[str, Any], *,
        freshness_window_s: float = STRATEGIC_FRESHNESS_WINDOW_S) -> dict[str, Any]:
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
    freshness = calculate_recommendation_freshness_metrics(events,
        freshness_window_s=freshness_window_s)
    freshness_measurements = freshness.get("measurements", [])
    recommended: set[tuple[str, str]] = set()
    registered: set[tuple[str, str]] = set()
    proposed: set[tuple[str, str]] = set()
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
                proposed.add((request_id, str(script["script_id"])))
    for event in events:
        if event.get("event_type") != "gcastarter.strategic_scripts":
            continue
        request_id = _request_id(event)
        if request_id:
            payload = _payload(event)
            registered.update((request_id, str(script_id)) for script_id in
                payload.get("registered_script_ids", ()) or () if script_id)
            registered.update((request_id, str(script.get("script_id"))) for script in
                payload.get("registered_scripts", ()) or () if isinstance(script, Mapping)
                and script.get("script_id"))
    arbitration = {}
    for event in events:
        if event.get("event_type") != "gcastarter.script_arbitration":
            continue
        payload = _payload(event)
        execution_id = str(payload.get("script_execution_id") or "")
        script_id = str(payload.get("script_id") or "")
        if not execution_id or not script_id or not payload.get("selected_source"):
            continue
        arbitration[execution_id] = {"request_id": str(_request_id(event) or ""),
            "script_origin_request_id": str(payload.get("script_origin_request_id") or ""),
            "recommendation_request_id": str(payload.get("recommendation_request_id") or
                _request_id(event) or ""),
            "applicability_request_id": str(payload.get("applicability_request_id") or ""),
            "script_id": script_id, "script_provenance": payload.get("script_provenance"),
            "execution_kind": payload.get("execution_kind"),
            "selected_source": payload.get("selected_source"),
            "influenced": bool(payload.get("strategic_recommendation_influence")),
            "dispatched": _finite_number(payload.get("dispatched_ms")) is not None and
                float(payload.get("dispatched_ms") or 0) > 0}
    physical_status = {}
    invocation_evidence: dict[str, dict[str, Any]] = {}
    for event in events:
        if event.get("event_type") != "gcastarter.gameplay_execution_evidence":
            continue
        payload = _payload(event)
        execution_id = str(payload.get("script_execution_id") or
            payload.get("execution_id") or "")
        status = str(payload.get("physical_execution_status") or "").casefold()
        if execution_id and status:
            row = invocation_evidence.setdefault(execution_id, {"statuses": [],
                "verified_steps": set(), "required": 0, "terminal": None,
                "invocation_state": None, "execution_kind": None,
                "script_provenance": None})
            if payload.get("execution_kind"):
                row["execution_kind"] = payload.get("execution_kind")
            if payload.get("script_provenance"):
                row["script_provenance"] = payload.get("script_provenance")
            row["statuses"].append(status)
            step_index = payload.get("step_index")
            physically_verified = (payload.get("physical_execution_verified") is True or
                payload.get("verified") is True)
            if status == "completed" and physically_verified:
                row["verified_steps"].add(step_index if isinstance(step_index, int) and
                    not isinstance(step_index, bool) else 0)
            if isinstance(payload.get("required_step_count"), int):
                row["required"] = max(row["required"], payload["required_step_count"])
            if physically_verified and row["required"] == 0:
                row["required"] = 1
            if payload.get("invocation_terminal") is True:
                row["terminal"] = str(payload.get("invocation_status") or status).casefold()
            invocation_state = str(payload.get("invocation_state") or "").casefold()
            if invocation_state:
                row["invocation_state"] = invocation_state
            physical_status[execution_id] = status
    completed_ids = set()
    partial_ids = set()
    in_progress_ids = set()
    failed_ids = set()
    interrupted_ids = set()
    for execution_id, row in invocation_evidence.items():
        required = int(row["required"] or 0)
        authoritative = row["terminal"] or row["invocation_state"]
        if authoritative in {"failed", "error", "timeout", "interrupted", "cancelled"}:
            if authoritative == "interrupted":
                interrupted_ids.add(execution_id)
            else:
                failed_ids.add(execution_id)
            continue
        if authoritative in {"in_progress", "running", "started"}:
            in_progress_ids.add(execution_id)
            continue
        if authoritative in {"partially_observed", "partial", "unverified"}:
            partial_ids.add(execution_id)
            continue
        if authoritative in {"completed", "complete", "succeeded"}:
            completed_ids.add(execution_id)
            continue
        if required > 0 and set(range(required)).issubset(row["verified_steps"]):
            completed_ids.add(execution_id)
        elif (row["verified_steps"] or row["terminal"] == "partially_observed" or
                row["invocation_state"] == "partially_observed"):
            partial_ids.add(execution_id)
        elif row["invocation_state"] == "in_progress":
            in_progress_ids.add(execution_id)
    all_completed_ids = set(completed_ids)
    selected_ids = set(arbitration)
    dispatched_ids = {key for key, row in arbitration.items() if row["dispatched"]}
    partial_ids &= selected_ids
    in_progress_ids &= selected_ids
    failed_ids &= selected_ids
    interrupted_ids &= selected_ids
    lifecycle_recovery = {key for key in all_completed_ids
        if invocation_evidence.get(key, {}).get("execution_kind") == "lifecycle_recovery" or
        invocation_evidence.get(key, {}).get("script_provenance") == "lifecycle_recovery" or
        (key in arbitration and (
            arbitration[key].get("execution_kind") == "lifecycle_recovery" or
            arbitration[key].get("script_provenance") == "lifecycle_recovery" or
            str(arbitration[key].get("selected_source") or "").startswith(
                "gcastarter_lifecycle_")))}
    gameplay_completed_ids = all_completed_ids - lifecycle_recovery
    executed = {((arbitration[key]["recommendation_request_id"]
            if arbitration[key]["influenced"] else arbitration[key]["request_id"]),
            arbitration[key]["script_id"])
        for key in gameplay_completed_ids if key in arbitration}
    recommendation_influenced = {key for key in gameplay_completed_ids
        if key in arbitration and arbitration[key]["influenced"] and
        (arbitration[key]["recommendation_request_id"],
            arbitration[key]["script_id"]) in recommended}
    strategic_provenance_executions = {key for key in gameplay_completed_ids
        if key in arbitration and arbitration[key]["script_provenance"] == "strategic_llm"}
    cpu_provenance_executions = {key for key in gameplay_completed_ids
        if key in arbitration and arbitration[key]["script_provenance"] == "cpu_generated"}
    delays = {field: [row.get(field) for row in freshness_measurements]
        for field in ("source_to_response_s", "response_to_execution_s", "source_to_execution_s")}
    response_statuses = {request_id: str(_payload(responses[request_id]).get(
        "status") or "").casefold() for request_id in requests if request_id in responses}
    completed_requests = {request_id for request_id, status in response_statuses.items()
        if status in {"valid", "complete", "completed", "empty"}}
    invalidated_requests = {request_id for request_id, status in response_statuses.items()
        if status == "invalidated"}
    failed_requests = {request_id for request_id, status in response_statuses.items()
        if status not in {"valid", "complete", "completed", "empty",
            "invalidated"}}
    pending_requests = set(requests) - set(responses)
    completed_cpu = {key for key in gameplay_completed_ids if
        invocation_evidence.get(key, {}).get("script_provenance") == "cpu_generated" or
        (key in arbitration and arbitration[key]["script_provenance"] == "cpu_generated")}
    completed_strategic = {key for key in gameplay_completed_ids if
        invocation_evidence.get(key, {}).get("script_provenance") == "strategic_llm" or
        (key in arbitration and arbitration[key]["script_provenance"] == "strategic_llm")}
    return {"submitted_count": len(requests),
        "completed_count": len(completed_requests),
        "failed_count": len(failed_requests),
        "invalidated_count": len(invalidated_requests),
        "pending_count": len(pending_requests),
        "selected_script_count": len(selected_ids),
        "dispatched_script_count": len(dispatched_ids),
        "completed_script_count": len(all_completed_ids),
        "completed_gameplay_script_count": len(gameplay_completed_ids),
        "completed_lifecycle_recovery_script_count": len(lifecycle_recovery),
        "partial_script_count": len(partial_ids),
        "in_progress_script_count": len(in_progress_ids),
        "failed_script_count": len(failed_ids),
        "interrupted_script_count": len(interrupted_ids),
        "completed_cpu_generated_script_count": len(completed_cpu),
        "completed_strategic_generated_script_count": len(completed_strategic),
        "completed_recommendation_influenced_script_count": len(recommendation_influenced),
        "legacy_completed_count": sum(1 for request_id in requests if request_id in responses and
            str(_payload(responses[request_id]).get("status") or "").casefold() in
            {"valid", "complete", "completed", "empty", "invalid"}),
        "recommended_script_count": len(recommended), "registered_script_count": len(registered),
        "proposed_new_script_count": len(proposed),
        "executed_script_count": len(executed),
        "selected_action_count": len(selected_ids),
        "dispatched_action_count": len(dispatched_ids),
        "completed_action_count": len(all_completed_ids),
        "strategic_llm_script_execution_count": len(strategic_provenance_executions),
        "cpu_generated_script_execution_count": len(cpu_provenance_executions),
        "direct_recommendation_influence_count": len(recommendation_influenced),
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
            "proposed_script_ids": sorted(script_id for request, script_id in proposed
                if request == request_id),
            "execution_ids": sorted({row.get("execution_id") for row in linked_executions
                if row.get("request_id") == request_id} |
                {row.get("execution_id") for row in freshness_measurements
                    if row.get("request_id") == request_id})}
            for request_id, event in sorted(requests.items())],
        "recommendation_execution_links": linked_executions,
        "recommendation_freshness": freshness}


def _episode_report(root: Path, run_id: str, game_id: str, episode_id: str,
                    events: list[Mapping[str, Any]], *,
                    strategic_freshness_window_s: float = STRATEGIC_FRESHNESS_WINDOW_S
                    ) -> dict[str, Any]:
    duration_s = episode_gameplay_duration(events)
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
    from agents._gcastarter.execution_verification import verify_trace_script_steps
    verified_steps = [record.to_dict() for record in verify_trace_script_steps(events)]
    script_metrics = _script_execution_metrics(list(events), verified_steps, indicators)
    return {"run_id": run_id, "game_id": game_id, "episode_id": episode_id,
        "duration_s": duration_s, "benchmark_score": score,
        "start_restart_metrics": recovery,
        "lifecycle_transitions": _lifecycle_progression(events),
        "indicator_progression": indicators,
        "script_execution_metrics": script_metrics,
        "repeated_actions": _repeated_actions(events),
        "ocr_messages": calculate_gameplay_failure_metrics(events),
        "strategic_metrics": _strategic_metrics(list(events), strategic_evidence,
            freshness_window_s=strategic_freshness_window_s),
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
    comparison = report.get("score_comparison")
    if isinstance(comparison, Mapping):
        lines += ["", "## Reference comparison", "",
            f"Decision: **{comparison.get('decision')}** — {comparison.get('reason')}",
            f"Test: {comparison.get('test')}; alternative: `{comparison.get('alternative')}`; "
            f"significance threshold: {comparison.get('significance_threshold')}", "",
            "| Reference | Reference version | Candidate version | Game | Repetitions (reference / candidate) | Means (reference / candidate) | SD (reference / candidate) | Difference | p-value | Decision |",
            "|---|---|---|---|---:|---:|---:|---:|---:|---|"]
        for item in comparison.get("comparisons", ()):
            def fmt(value):
                return "N/A" if value is None else f"{value:.6g}"
            lines.append(f"| {item.get('reference_role')} | {item.get('reference_version') or 'N/A'} | "
                f"{item.get('candidate_version') or 'N/A'} | {item.get('game_id') or 'N/A'} | "
                f"{item.get('reference_repetition_count', 0)} / {item.get('candidate_repetition_count', 0)} | "
                f"{fmt(item.get('reference_mean'))} / {fmt(item.get('candidate_mean'))} | "
                f"{fmt(item.get('reference_standard_deviation'))} / "
                f"{fmt(item.get('candidate_standard_deviation'))} | "
                f"{fmt(item.get('score_difference'))} | {fmt(item.get('p_value'))} | "
                f"{item.get('decision')} |")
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
        lines += ["", "### Script execution", "", "| Script | Invocations | Completed | Failed | Interrupted | Partial | Incomplete | Requested / confirmed steps |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
        if scripts:
            for item in scripts:
                lines.append(f"| {item.get('script_id')} | {item.get('invocation_count', 0)} | "
                    f"{item.get('completed_count', 0)} | {item.get('failed_count', 0)} | "
                    f"{item.get('interrupted_count', 0)} | {item.get('partial_count', 0)} | "
                    f"{item.get('incomplete_count', 0)} | "
                    f"{item.get('requested_step_count', 0)} / "
                    f"{item.get('confirmed_step_count', 0)} |")
        else:
            lines.append("| N/A | 0 | 0 | 0 | 0 | 0 | 0 | 0 / 0 |")
        repeated = episode.get("repeated_actions", ())
        lines += ["", "### Repeated physical actions", ""]
        if repeated:
            for item in repeated:
                lines.append(f"- `{item.get('script_id')}` keys={item.get('input_controls', {}).get('keys')} "
                    f"buttons={item.get('input_controls', {}).get('mouse_buttons')} "
                    f"target={item.get('target_coordinates')} count={item.get('execution_count')} "
                    f"consecutive={item.get('consecutive_repetitions')} elapsed_s={item.get('elapsed_s')}")
        else:
            lines.append("No repeated physical action sequence was measured.")
        messages = episode.get("ocr_messages", {}).get("messages", ())
        lifecycle_ocr = episode.get("ocr_messages", {}).get("lifecycle_ocr", {})
        latency = lifecycle_ocr.get("latency_ms", {})
        lines += ["", "### OCR messages", "",
            f"Lifecycle OCR started / completed / failed / pending: "
            f"{lifecycle_ocr.get('started_count', 0)} / {lifecycle_ocr.get('completed_count', 0)} / "
            f"{lifecycle_ocr.get('failed_count', 0)} / {lifecycle_ocr.get('pending_count', 0)} "
            f"(cancelled: {lifecycle_ocr.get('cancelled_count', 0)}); "
            f"latency ms mean / p95 / max: {latency.get('mean')} / {latency.get('p95')} / {latency.get('max')}", ""]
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
            f"Submitted / completed / failed / invalidated / pending: {strategic.get('submitted_count', 0)} / "
            f"{strategic.get('completed_count', 0)} / {strategic.get('failed_count', 0)} / "
            f"{strategic.get('invalidated_count', 0)} / "
            f"{strategic.get('pending_count', 0)}",
            f"Scripts selected / dispatched / completed: {strategic.get('selected_script_count', 0)} / "
            f"{strategic.get('dispatched_script_count', 0)} / "
            f"{strategic.get('completed_script_count', 0)}; partial / in-progress / failed / "
            f"interrupted: {strategic.get('partial_script_count', 0)} / "
            f"{strategic.get('in_progress_script_count', 0)} / "
            f"{strategic.get('failed_script_count', 0)} / "
            f"{strategic.get('interrupted_script_count', 0)}; completed CPU / strategic / "
            f"recommendation-influenced: {strategic.get('completed_cpu_generated_script_count', 0)} / "
            f"{strategic.get('completed_strategic_generated_script_count', 0)} / "
            f"{strategic.get('completed_recommendation_influenced_script_count', 0)}",
            f"Latency P50 / P95: {strategic.get('latency_s', {}).get('p50')} / "
            f"{strategic.get('latency_s', {}).get('p95')} s; request interval P50 / P95: "
            f"{strategic.get('request_interval_s', {}).get('p50')} / "
            f"{strategic.get('request_interval_s', {}).get('p95')} s",
            f"Recommended / registered / executed scripts: {strategic.get('recommended_script_count', 0)} / "
            f"{strategic.get('registered_script_count', 0)} / {strategic.get('executed_script_count', 0)}"]
    return "\n".join(lines) + "\n"


def _normalize_benchmark_version(value: Any) -> str:
    return str(value).removesuffix("-GCA-Starter")


def _benchmark_version(artifact_root: Path) -> str | None:
    root = artifact_root
    if root.name == "postmortem":
        root = root.parent
    for filename in ("config.json", "results.json"):
        path = root / filename
        if not path.is_file():
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        value = payload.get("benchmark_version") if isinstance(payload, Mapping) else None
        if value:
            return _normalize_benchmark_version(value)
    return None


def _strategic_freshness_window_s(artifact_root: Path) -> float:
    """Read the configured strategic interval, falling back for older artifacts."""
    root = artifact_root.parent if artifact_root.name == "postmortem" else artifact_root
    for filename in ("config.json", "results.json"):
        path = root / filename
        if not path.is_file():
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(payload, Mapping):
            continue
        config = payload.get("config", payload)
        prompt = config.get("strategic_prompt", {}) if isinstance(config, Mapping) else {}
        value = _finite_number(prompt.get("call_interval_s")) if isinstance(prompt, Mapping) else None
        if value is not None and value > 0:
            return value
    return STRATEGIC_FRESHNESS_WINDOW_S


def _read_postmortem(path: Path) -> tuple[dict[str, Any], Path]:
    path = Path(path).resolve()
    report_path = path
    if path.is_dir():
        report_path = path / "postmortem" / "postmortem.json"
        if not report_path.is_file():
            report_path = path / "postmortem.json"
    if not report_path.is_file():
        raise FileNotFoundError(f"postmortem JSON not found: {report_path}")
    payload = json.loads(report_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"postmortem JSON must be an object: {report_path}")
    artifact_root = report_path.parent.parent if report_path.parent.name == "postmortem" else report_path.parent
    return payload, artifact_root


def run_postmortem(output_root: Path, *, candidate_version: str | None = None,
        reference_postmortems: Mapping[str, Any] | None = None,
        candidate_repetition_postmortems: Iterable[Path] = ()) -> dict[str, Any]:
    """Write deterministic reports and optionally compare normalized score repetitions.

    References may be artifact paths, JSON paths, or mappings with `path`/`paths`,
    `report`/`reports`, and optional `version` keys. Use the roles `current_working`
    and `best_performing` to keep optimization references independent. Additional
    candidate postmortems pool comparable repetitions for the same candidate version.
    """
    root = Path(output_root).resolve()
    from tools.trace.writer import read_trace_jsonl
    strategic_freshness_window_s = _strategic_freshness_window_s(root)
    episodes = []
    for trace_path in sorted((root / "episodes").glob("*/trace.jsonl")):
        header, events = read_trace_jsonl(trace_path)
        if not events:
            continue
        first = events[0]
        run_id = str(first.get("run_id") or header.get("run_id") or trace_path.parent.name)
        game_id = str(first.get("game_id") or header.get("game_id") or "unknown")
        episode_id = str(first.get("episode_id") or header.get("episode_id") or trace_path.parent.name)
        episode = _episode_report(root, run_id, game_id, episode_id, events,
            strategic_freshness_window_s=strategic_freshness_window_s)
        episode["evidence_references"]["trace"] = _artifact_path(root, trace_path)
        episodes.append(episode)
    by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in episodes:
        by_game.setdefault(str(episode["game_id"]), []).append(episode)
    games = [{"game_id": game_id, "repetition_count": len(repetitions),
        "benchmark_score": _score_summary(repetitions)}
        for game_id, repetitions in sorted(by_game.items())]
    detected_version = _benchmark_version(root)
    candidate_version = (_normalize_benchmark_version(candidate_version)
        if candidate_version else None)
    if candidate_version and detected_version and candidate_version != detected_version:
        raise ValueError(f"candidate version mismatch: {candidate_version} != {detected_version}")
    version = candidate_version or detected_version
    identity = _artifact_benchmark_identity(root)
    result = {"schema_version": 5, "status": "complete" if episodes else "unavailable",
        "benchmark_version": version, "benchmark_identity": identity,
        "episodes": episodes, "games": games}
    candidate_comparison_report = {**result, "episodes": list(episodes)}
    for extra_path in candidate_repetition_postmortems:
        extra_report, extra_root = _read_postmortem(Path(extra_path))
        extra_version = extra_report.get("benchmark_version") or _benchmark_version(extra_root)
        if version and extra_version and str(version) != str(extra_version):
            raise ValueError(f"candidate repetition version mismatch: {extra_version} != {version}")
        extra_identity = extra_report.get("benchmark_identity")
        if extra_identity is None:
            extra_identity = _artifact_benchmark_identity(extra_root)
        if extra_identity != candidate_comparison_report.get("benchmark_identity"):
            candidate_comparison_report["benchmark_identity_mismatch"] = True
        candidate_comparison_report["episodes"].extend(extra_report.get("episodes", ()))
    references: dict[str, dict[str, Any]] = {}
    for role, value in (reference_postmortems or {}).items():
        explicit_version = None
        reports = []
        reference_roots = []
        if isinstance(value, Mapping):
            explicit_version = value.get("version")
            for reference_report in value.get("reports", ()) or ():
                if isinstance(reference_report, Mapping):
                    reports.append(dict(reference_report))
            if isinstance(value.get("report"), Mapping):
                reports.append(dict(value["report"]))
            if (not reports and "episodes" in value and
                    ("benchmark_version" in value or "games" in value)):
                reports.append(dict(value))
            paths = list(value.get("paths", ()) or ())
            if value.get("path") or value.get("artifact_directory"):
                paths.append(value.get("path") or value.get("artifact_directory"))
        else:
            paths = [value] if isinstance(value, (str, Path)) else list(value)
        for reference_path in paths:
            reference_report, reference_root = _read_postmortem(Path(reference_path))
            if reference_report.get("benchmark_identity") is None:
                reference_report["benchmark_identity"] = _artifact_benchmark_identity(
                    reference_root)
            reports.append(reference_report)
            reference_roots.append(reference_root)
        identities = [report.get("benchmark_identity") for report in reports]
        identity = (identities[0] if identities and all(item == identities[0]
            for item in identities) else None)
        reference_report = {"episodes": [episode for report in reports
            for episode in report.get("episodes", ())],
            "benchmark_identity": identity}
        reference_version = explicit_version or next((report.get("benchmark_version")
            for report in reports if report.get("benchmark_version")), None)
        if reference_version is None and reference_roots:
            reference_version = _benchmark_version(reference_roots[0])
        if reference_version is not None:
            reference_version = _normalize_benchmark_version(reference_version)
        known_versions = {str(report["benchmark_version"]) for report in reports
            if report.get("benchmark_version")}
        known_versions = {_normalize_benchmark_version(value) for value in known_versions}
        known_versions.update(str(value) for reference_root in reference_roots
            if (value := _benchmark_version(reference_root)))
        if explicit_version:
            known_versions.add(_normalize_benchmark_version(explicit_version))
        if len(known_versions) > 1:
            raise ValueError(f"reference repetition versions do not match for {role}: "
                f"{sorted(known_versions)}")
        references[str(role)] = {"version": reference_version, "report": reference_report,
            "path": [str(reference_root) for reference_root in reference_roots]}
    result["score_comparison"] = compare_score_repetitions(candidate_comparison_report,
        references)
    report_root = root / "postmortem"
    report_root.mkdir(parents=True, exist_ok=True)
    (report_root / "postmortem.json").write_text(json.dumps(result,
        ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    (report_root / "postmortem.md").write_text(render_postmortem(result), encoding="utf-8")
    return {"status": result["status"], "report": "postmortem/postmortem.md",
        "episodes": len(episodes), "games": len(games),
        "score_comparison_decision": result["score_comparison"]["decision"]}


def _main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Generate deterministic GGA postmortem reports")
    parser.add_argument("artifact_directory", type=Path)
    parser.add_argument("--candidate-version")
    parser.add_argument("--reference-current", type=Path, action="append",
        help="reference artifact directory or postmortem.json for the current working version")
    parser.add_argument("--reference-current-version")
    parser.add_argument("--reference-best", type=Path, action="append",
        help="reference artifact directory or postmortem.json for the best-performing version")
    parser.add_argument("--reference-best-version")
    parser.add_argument("--candidate-repetition", type=Path, action="append", default=[],
        help="additional postmortem JSON/artifact directory for repetitions of this candidate version")
    args = parser.parse_args()
    references = {}
    if args.reference_current:
        references["current_working"] = {"paths": args.reference_current,
            "version": args.reference_current_version}
    if args.reference_best:
        references["best_performing"] = {"paths": args.reference_best,
            "version": args.reference_best_version}
    result = run_postmortem(args.artifact_directory,
        candidate_version=args.candidate_version, reference_postmortems=references,
        candidate_repetition_postmortems=args.candidate_repetition)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "complete" else 1


if __name__ == "__main__":
    raise SystemExit(_main())
