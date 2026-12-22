"""Legacy script evidence helpers; current runs keep executable scripts game-local."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from agents._gcastarter.execution_verification import verify_script_step

from jsonschema import Draft202012Validator

from agents._gcastarter.strategic_scripts import validate_script
from harnesses.actions import PLAYWRIGHT_KEYS


ROOT = Path(__file__).resolve().parents[1]
CONFIDENCE_LEVELS = ("High", "Medium", "Low")


def _payload(event: Mapping[str, Any]) -> Mapping[str, Any]:
    value = event.get("payload")
    return value if isinstance(value, Mapping) else {}


def _correlations(event: Mapping[str, Any]) -> Mapping[str, Any]:
    value = event.get("correlations")
    return value if isinstance(value, Mapping) else {}


def _event_time(event: Mapping[str, Any]) -> float:
    value = event.get("elapsed_gameplay_s", event.get("elapsed_s", 0.0))
    try:
        return float(value or 0.0)
    except (TypeError, ValueError):
        return 0.0


def _observation_id(event: Mapping[str, Any], payload_key: str = "observation_id") -> str:
    payload = _payload(event)
    correlations = event.get("correlations")
    correlations = correlations if isinstance(correlations, Mapping) else {}
    return str(payload.get(payload_key) or correlations.get("observation_id") or "")


def _scripts_from_events(events: Sequence[Mapping[str, Any]], artifact_root: Path,
                         game_id: str) -> dict[str, dict[str, Any]]:
    """Return registered generated definitions keyed by normalized executable steps."""
    definitions: dict[str, dict[str, Any]] = {}
    registered_by_request: dict[str, set[str]] = {}
    for event in events:
        if event.get("event_type") != "gcastarter.strategic_scripts":
            continue
        payload = {**_correlations(event), **_payload(event)}
        request_id = str(payload.get("request_id") or "")
        registered_ids = {str(value) for value in payload.get("registered_script_ids") or []}
        registered_by_request.setdefault(request_id, set()).update(registered_ids)
        registered = payload.get("registered_scripts") or []
        for script in registered:
            if isinstance(script, Mapping) and script.get("script_id"):
                try:
                    clean = validate_script(script, allowed_keys=set(PLAYWRIGHT_KEYS), allow_mouse=True)
                except (TypeError, ValueError):
                    continue
                identity = _script_identity(clean)
                current = definitions.setdefault(identity, clean)
                current.setdefault("_source_script_ids", set()).add(str(clean["script_id"]))

    debug_root = Path(artifact_root) / "gcastarter_debug"
    for path in debug_root.glob("**/answer_*.json"):
        try:
            answer = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        validation = answer.get("validation") or {}
        request_id = str(validation.get("request_id") or "")
        if validation.get("status") not in {None, "valid"}:
            continue
        for script in (answer.get("parsed") or {}).get("new_scripts", []):
            if isinstance(script, Mapping) and script.get("script_id"):
                script_id = str(script["script_id"])
                if script_id not in registered_by_request.get(request_id, set()):
                    continue
                try:
                    clean = validate_script(script, allowed_keys=set(PLAYWRIGHT_KEYS), allow_mouse=True)
                except (TypeError, ValueError):
                    continue
                identity = _script_identity(clean)
                current = definitions.setdefault(identity, clean)
                current.setdefault("_source_script_ids", set()).add(str(clean["script_id"]))
    return definitions


def _script_identity(script: Mapping[str, Any]) -> str:
    """Identify scripts by canonical executable steps, independent of their IDs."""
    clean = validate_script(script, allowed_keys=set(PLAYWRIGHT_KEYS), allow_mouse=True)
    steps = [{**step, "keys": sorted(step["keys"]),
              "mouse_buttons": sorted(step["mouse_buttons"])} for step in clean["steps"]]
    value = json.dumps(steps, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":"))
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _native_inputs(feedback: Mapping[str, Any]) -> dict[str, Any]:
    pointer = feedback.get("mouse_position", feedback.get("pointer_position"))
    if pointer is None and isinstance(feedback.get("pointer"), Mapping):
        pointer = feedback["pointer"]
    if isinstance(pointer, Mapping):
        pointer = [pointer.get("x"), pointer.get("y")]
    return {"keys": sorted(str(key) for key in feedback.get("held_keys") or []),
        "mouse_buttons": sorted(str(button) for button in feedback.get("held_buttons") or []),
        "wheel": int(feedback.get("wheel", feedback.get("scroll_delta", 0)) or 0),
        "mouse_position": pointer if isinstance(pointer, (list, tuple)) and len(pointer) == 2 else None}


def _inputs_match_step(actual: Mapping[str, Any], step: Mapping[str, Any]) -> bool:
    actual_keys = set(actual.get("keys") or [])
    actual_buttons = set(actual.get("mouse_buttons") or [])
    actual_wheel = int(actual.get("wheel") or 0)
    expected_position = step.get("mouse_position")
    actual_position = actual.get("mouse_position")
    position_matches = expected_position is None
    if expected_position is not None and actual_position is not None:
        try:
            position_matches = all(abs(float(a) - float(b)) <= 0.02
                                   for a, b in zip(expected_position, actual_position))
        except (TypeError, ValueError):
            position_matches = False
    return (set(step.get("keys") or []).issubset(actual_keys) and
        set(step.get("mouse_buttons") or []).issubset(actual_buttons) and
        int(step.get("wheel") or 0) == actual_wheel and position_matches)


def collect_script_execution_evidence(
        episodes: Sequence[Mapping[str, Any]], scripts: Mapping[str, Mapping[str, Any]],
        artifact_root: Path) -> dict[str, Any]:
    """Verify ordered script steps from correlated dispatch edges and native completions."""
    collected: dict[str, dict[str, Any]] = {}
    by_script_id: dict[str, list[str]] = {}
    for candidate_id, value in scripts.items():
        script = dict(value.get("script") if isinstance(value.get("script"), Mapping) else value)
        identity = str(value.get("identity") or _script_identity(script))
        collected[str(candidate_id)] = {"script": script, "identity": identity,
            "original_script_id": str(script.get("script_id") or candidate_id), "executions": []}
        for source_id in value.get("source_script_ids", (script.get("script_id", candidate_id),)):
            by_script_id.setdefault(str(source_id), []).append(str(candidate_id))

    for episode in episodes:
        game_id = str(episode.get("game_id") or "unknown")
        events = list(episode.get("events") or [])
        captures = []
        dispatches = []
        native_by_id: dict[str, list[tuple[float, Mapping[str, Any]]]] = {}
        native_by_script_step: dict[tuple[str, int], list[tuple[float, Mapping[str, Any]]]] = {}
        scores = []
        for event in events:
            payload = {**_correlations(event), **_payload(event)}
            kind = event.get("event_type")
            if kind in {"evidence.screenshot_retained", "observation.available"}:
                observation_id = _observation_id(event)
                raw_path = payload.get("path") or payload.get("screenshot") or event.get("screenshot_ref")
                if observation_id and raw_path:
                    path = (Path(artifact_root) / str(raw_path)).resolve()
                    if path.is_file():
                        captures.append({"observation_id": observation_id,
                            "elapsed_s": _event_time(event), "path": str(path)})
            elif kind == "input.dispatched":
                dispatches.append((_event_time(event), payload))
            elif kind in {"action.execution", "action.execution_feedback"}:
                execution_id = str(payload.get("execution_id") or "")
                if execution_id:
                    native_by_id.setdefault(execution_id, []).append((_event_time(event), payload))
                invocation = str(payload.get("script_execution_id") or "")
                step_index = payload.get("script_step_index")
                if invocation and isinstance(step_index, int) and not isinstance(step_index, bool):
                    native_by_script_step.setdefault((invocation, step_index), []).append(
                        (_event_time(event), payload))
            elif kind == "evaluator.score":
                score = payload.get("current_score", payload.get("score"))
                if isinstance(score, (int, float)) and not isinstance(score, bool):
                    scores.append({"elapsed_s": _event_time(event), "score": float(score)})
        captures.sort(key=lambda row: row["elapsed_s"])
        scores.sort(key=lambda row: row["elapsed_s"])

        selections = []
        for index, event in enumerate(events):
            if event.get("event_type") != "gcastarter.script_arbitration":
                continue
            payload = {**_correlations(event), **_payload(event)}
            script_id = str(payload.get("script_id") or "")
            if payload.get("selected_source") not in {
                    "gcastarter_strategic_script", "gcastarter_cpu_script",
                    "gcastarter_lifecycle_script"}:
                continue
            candidate_ids = by_script_id.get(script_id, [])
            identity = str(payload.get("script_identity") or "")
            matching = [key for key in candidate_ids if collected[key]["identity"] == identity]
            if not matching and len(candidate_ids) == 1:
                matching = candidate_ids
            if len(matching) != 1:
                continue
            step_index = payload.get("step_index")
            if not isinstance(step_index, int) or isinstance(step_index, bool):
                continue
            selections.append({"candidate_id": matching[0], "script_id": script_id,
                "elapsed_s": _event_time(event), "step_index": step_index,
                "script_execution_id": str(payload.get("script_execution_id") or f"unidentified:{index}"),
                "request_id": payload.get("request_id"), "dispatched_ms": payload.get("dispatched_ms"),
                "step_duration_ms": payload.get("step_duration_ms"),
                "requested_inputs": payload.get("requested_inputs"),
                "script_step_final_chunk": payload.get("script_step_final_chunk"),
                "viewport_width": payload.get("viewport_width"),
                "viewport_height": payload.get("viewport_height")})
        invocations: dict[str, list[dict[str, Any]]] = {}
        for selection in selections:
            invocations.setdefault(selection["script_execution_id"], []).append(selection)
        for invocation_id, segment in invocations.items():
            candidate = collected[segment[0]["candidate_id"]]
            steps_result = []
            step_statuses = []
            for step_index, step in enumerate(candidate["script"].get("steps", [])):
                selected = [row for row in segment if row["step_index"] == step_index]
                dispatch_rows = [(t, payload) for t, payload in dispatches
                    if str(payload.get("script_execution_id") or "") == invocation_id and
                    payload.get("script_step_index") == step_index]
                execution_ids = {str(payload.get("execution_id") or "")
                    for _, payload in dispatch_rows if payload.get("execution_id")}
                native_rows = list(native_by_script_step.get((invocation_id, step_index), []))
                if not native_rows and execution_ids:
                    native_rows = [(t, payload) for execution_id in execution_ids
                        for t, payload in native_by_id.get(execution_id, [])]
                width = next((row.get("viewport_width") for row in selected
                    if row.get("viewport_width")), 1280)
                height = next((row.get("viewport_height") for row in selected
                    if row.get("viewport_height")), 720)
                # Verification is against the canonical library definition, not the
                # amount dispatched in a possibly truncated invocation.
                requested_ms = float(step.get("duration_ms", 0) or 0)
                selected_ms = sum(float(row.get("dispatched_ms") or 0) for row in selected)
                chunk_flags = [row.get("script_step_final_chunk") for row in selected
                    if isinstance(row.get("script_step_final_chunk"), bool)]
                final_chunk = any(chunk_flags) if chunk_flags else None
                record = verify_script_step(script_id=candidate["script"].get("script_id"),
                    script_execution_id=invocation_id, step_index=step_index,
                    requested_inputs={"keys": step.get("keys", ()),
                        "mouse_buttons": step.get("mouse_buttons", ()),
                        "mouse_position": step.get("mouse_position"),
                        "wheel": step.get("wheel", 0)}, requested_duration_ms=requested_ms,
                    dispatch_events=[payload for _, payload in dispatch_rows],
                    completion_events=[payload for _, payload in native_rows],
                    frame_duration_ms=max([float(payload.get("frame_duration_ms", 50.0))
                        for _, payload in native_rows] or [50.0]),
                    viewport=(float(width), float(height)), final_chunk=final_chunk)
                status = record.status
                step_statuses.append(status)
                steps_result.append({**record.to_dict(), "verification_status": status,
                    "confirmed_physical_input": bool(record.confirmed_physical_inputs) and
                        status == "completed",
                    "dispatch_events": [payload.get("event") for _, payload in dispatch_rows],
                    "physical_dispatch_ids": [payload.get("physical_dispatch_id") for _, payload in dispatch_rows
                        if payload.get("physical_dispatch_id")],
                    "dispatched_ms": selected_ms,
                    "canonical_duration_ms": requested_ms})
            selected_order = [row["step_index"] for row in segment]
            unique_order = list(dict.fromkeys(selected_order))
            ordered = unique_order == list(range(len(candidate["script"].get("steps", []))))
            if not ordered and not any(value in {"mismatch", "failed", "interrupted"}
                                       for value in step_statuses):
                status = "partial"
            elif "interrupted" in step_statuses:
                status = "interrupted"
            elif any(value in {"mismatch", "failed"} for value in step_statuses):
                status = "failed"
            elif step_statuses and all(value == "completed" for value in step_statuses):
                status = "completed"
            elif any(value in {"completed", "partial"} for value in step_statuses):
                status = "partial"
            else:
                status = "unverified"
            start_s = min(row["elapsed_s"] for row in segment)
            completion_times = [t for (native_invocation, step_index) in native_by_script_step
                if native_invocation == invocation_id
                for t, payload in native_by_script_step[(native_invocation, step_index)]
                if str(payload.get("state") or "").casefold() in {
                    "completed", "failed", "error", "interrupted", "cancelled"}]
            end_s = max([*(row["elapsed_s"] for row in segment), *completion_times])
            before = [row for row in captures if row["elapsed_s"] <= start_s]
            during = [row for row in captures if start_s < row["elapsed_s"] < end_s]
            after = [row for row in captures if row["elapsed_s"] >= end_s]
            screenshots = []
            if before: screenshots.append({"role": "before", **before[-1]})
            if during: screenshots.append({"role": "during", **during[0]})
            if after: screenshots.append({"role": "after", **after[0]})
            prior_scores = [row for row in scores if row["elapsed_s"] <= start_s]
            later_scores = [row for row in scores if row["elapsed_s"] >= end_s]
            candidate["executions"].append({"game_id": game_id, "script_execution_id": invocation_id,
                "request_id": next((row.get("request_id") for row in segment if row.get("request_id")), None),
                "start_s": start_s, "end_s": end_s, "verification_status": status,
                "confirmed_execution": status == "completed",
                "confirmed_physical_input": any(row["confirmed_physical_input"] for row in steps_result),
                "confirmed_idle_execution": bool(steps_result) and all(
                    row["verification_status"] == "completed" and not row["confirmed_physical_input"]
                    for row in steps_result), "steps": steps_result,
                "actual_input": steps_result,
                "score": {"score_before": prior_scores[-1] if prior_scores else None,
                    "score_after": later_scores[0] if later_scores else None},
                "screenshots": screenshots, "missing_screenshot_roles": [role for role in
                    ("before", "during", "after") if role not in {row["role"] for row in screenshots}]})
    return {"scripts": [{"script_id": candidate_id, **value,
        "executed": any(row["confirmed_execution"] for row in value["executions"])}
        for candidate_id, value in sorted(collected.items())]}

def _response_schema(candidate_ids: Iterable[str], library_ids: Iterable[str]) -> dict[str, Any]:
    candidate_ids = sorted(set(candidate_ids))
    return {"type": "object", "properties": {"assessments": {"type": "array",
        "minItems": len(candidate_ids), "maxItems": len(candidate_ids),
        "items": {"type": "object", "properties": {
            "script_id": {"type": "string", "enum": candidate_ids},
            "decision": {"type": "string", "enum": ["retain", "do_not_retain"]},
            "observed_outcome": {"type": "string"},
            "retention_reason": {"type": "string"},
            "transferability": {"type": "string"},
            "dependencies": {"type": "string"},
            "equivalent_library_script_ids": {"type": "array", "items": {
                "type": "string", "enum": sorted(set(library_ids))}, "uniqueItems": True},
            "confidence": {"type": "string", "enum": list(CONFIDENCE_LEVELS)},
        }, "required": ["script_id", "decision", "observed_outcome", "retention_reason",
            "transferability", "dependencies", "equivalent_library_script_ids", "confidence"],
            "additionalProperties": False}},
        }, "required": ["assessments"], "additionalProperties": False}


def validate_consolidation_response(response: Any, candidates: Mapping[str, Any],
                                    library: Sequence[Mapping[str, Any]]) -> list[dict[str, Any]]:
    eligible = {str(script_id) for script_id, item in candidates.items()
                if bool(item.get("executed"))}
    library_ids = {str(script["script_id"]) for script in library}
    if isinstance(response, Mapping) and isinstance(response.get("assessments"), list):
        assessment_ids = [str(row.get("script_id")) for row in response["assessments"]
            if isinstance(row, Mapping)]
        if len(assessment_ids) != len(set(assessment_ids)):
            raise ValueError("duplicate script_id in consolidation assessments")
        if len(assessment_ids) != len(eligible) or set(assessment_ids) != eligible:
            raise ValueError("consolidation must assess every eligible script exactly once")
    schema = _response_schema(eligible, library_ids)
    try:
        Draft202012Validator(schema).validate(response)
    except Exception as exc:
        raise ValueError(f"invalid script consolidation response: {exc.message if hasattr(exc, 'message') else exc}") from exc
    assessments = response["assessments"]
    ids = [str(row["script_id"]) for row in assessments]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate script_id in consolidation assessments")
    if any(script_id not in eligible for script_id in ids):
        raise ValueError("assessment references a script without confirmed execution")
    if set(ids) != eligible:
        raise ValueError("consolidation must assess every eligible script exactly once")
    return [dict(row) for row in assessments]


def render_script_consolidation(assessments: Sequence[Mapping[str, Any]],
                                scripts: Mapping[str, Mapping[str, Any]], *,
                                error: str | None = None,
                                no_candidate_reason: str | None = None) -> str:
    lines = ["# Script Consolidation", "", "## Candidate assessments", "",
        "| Script ID | Decision | Observed outcome | Assessment | Confidence |",
        "|-----------|----------|------------------|------------|------------|"]
    for row in assessments:
        equivalents = ", ".join(row.get("equivalent_library_script_ids", [])) or "none identified"
        reason = (f"{row['retention_reason']} Transferability: {row['transferability']} "
            f"Dependencies: {row['dependencies']} Existing equivalents: {equivalents}.")
        decision = "Retain" if row["decision"] == "retain" else "Do not retain"
        cells = (row["script_id"], decision, row["observed_outcome"], reason,
                 row["confidence"])
        lines.append("| " + " | ".join(str(value).replace("|", "\\|").replace("\n", " ")
            for value in cells) + " |")
    retained = [row for row in assessments if row["decision"] == "retain"]
    lines += ["", "## Recommended scripts", "", "```json",
        json.dumps([dict(scripts[row["script_id"]]) for row in retained],
                   ensure_ascii=False, indent=2), "```", ""]
    if not retained:
        lines.insert(lines.index("```json"), "No scripts recommended for retention.")
        lines.insert(lines.index("```json"), "")
    if no_candidate_reason:
        lines.insert(2, f"No eligible scripts: {no_candidate_reason}.")
    if error:
        lines += [f"Analysis status: unavailable ({error}).", ""]
    return "\n".join(lines)


def _build_prompt(evidence: Mapping[str, Any], library: Sequence[Mapping[str, Any]],
                  postmortems: Sequence[Mapping[str, Any]]) -> tuple[str, list[str]]:
    image_paths: list[str] = []
    image_index: dict[str, int] = {}
    scripts_payload = []
    for candidate in evidence["scripts"]:
        executions = []
        for execution in candidate["executions"]:
            shots = []
            for screenshot in execution["screenshots"]:
                path = str(screenshot["path"])
                if path not in image_index:
                    image_index[path] = len(image_paths) + 1
                    image_paths.append(path)
                shots.append({"role": screenshot["role"], "elapsed_s": screenshot["elapsed_s"],
                    "image_index": image_index[path]})
            executions.append({key: value for key, value in execution.items()
                if key != "screenshots"} | {"screenshots": shots})
        scripts_payload.append({"script_id": candidate["script_id"],
            "script": candidate["script"], "eligible_for_recommendation": candidate["executed"],
            "executions": executions})
    concise_postmortems = []
    for episode in postmortems:
        visual = episode.get("visual_analysis") or {}
        concise_postmortems.append({"game_id": episode.get("game_id"),
            "summary": visual.get("overall_summary"),
            "state_durations_approx_s": visual.get("state_durations_approx_s", {}),
            "problems": [{key: row.get(key) for key in
                ("category", "start_s", "end_s", "duration_s", "description", "confirmed_cause")}
                for row in visual.get("problems", [])]})
    prompt = ("Identify executed scripts with observable useful outcomes within their source game. Assess "
        "dependence on specific game mechanics, screen coordinates and game states. Do not recommend "
        "transferring executable scripts across games. Assess each executed candidate and "
        "set decision to retain only when evidence supports a useful outcome and cross-game applicability. "
        "Use do_not_retain when outcome is absent, mixed, causally unclear, or duplicates a seed without "
        "distinct demonstrated value. Never write a rejection in the reason for a retained script. If none "
        "qualify, mark every candidate do_not_retain; the recommended script list will then be empty. "
        "Explain observed outcomes, transferability, dependencies, equivalents and confidence. Return only the "
        "required JSON schema. Each assessment must reference an eligible script ID.\n\n"
        f"No persistent executable script library is used. Candidate scripts remain episode-local.\n\n"
        f"Per-game rules, controls, script executions and screenshot index (images are attached in index order):\n"
        f"{json.dumps(evidence['games'], ensure_ascii=False, separators=(',', ':'))}\n\n"
        f"Consolidation candidates and actual execution history:\n"
        f"{json.dumps(scripts_payload, ensure_ascii=False, separators=(',', ':'))}\n\n"
        f"Existing post-mortem findings:\n{json.dumps(concise_postmortems, ensure_ascii=False, separators=(',', ':'))}")
    return prompt, image_paths


def run_script_consolidation(episodes: Sequence[Mapping[str, Any]], artifact_root: Path,
                             client: Any, postmortems: Sequence[Mapping[str, Any]] = ()) -> dict[str, Any]:
    """Record that executable scripts are episode-local and are not cross-game consolidated."""
    root = Path(artifact_root).resolve()
    report_path = root / "postmortem" / "script_consolidation.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(
        "# Script Consolidation\n\n"
        "Executable scripts remain local to their game episode. Cross-game learning is "
        "recorded separately as transferable strategic advice in `memory.md`.\n",
        encoding="utf-8")
    return {"status": "game_local_scripts", "report": "postmortem/script_consolidation.md",
        "recommendation_count": 0, "assessment_count": 0, "latency_s": None}

