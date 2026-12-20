"""Advisory post-run consolidation of LLM-generated GCA V2 scripts."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from jsonschema import Draft202012Validator

from agents._gcastarter.strategic_scripts import SCRIPT_LIBRARY_SCHEMA, validate_script
from harnesses.actions import PLAYWRIGHT_KEYS


ROOT = Path(__file__).resolve().parents[1]
STARTER_LIBRARY_PATH = ROOT / "agents" / "_gcastarter" / "script_library.json"
CONFIDENCE_LEVELS = ("High", "Medium", "Low")


def build_v2_cpu_seed_library() -> list[dict[str, Any]]:
    """Return the union of canonical CPU arms and lifecycle recovery seeds."""
    from agents.gcastarter import NotebookExplorer
    from agents._gcastarter.strategic_scripts import cpu_arm_to_script
    from gca.gga import load_practice_games

    scripts: dict[str, dict[str, Any]] = {}
    for game in load_practice_games().values():
        explorer = NotebookExplorer()
        explorer.reset_game({"controls": game.controls, "description": game.description})
        for arm in explorer.arms:
            script = cpu_arm_to_script(arm)
            scripts.setdefault(script["script_id"], script)
        for script_id, key in (("start-space", "Space"), ("start-enter", "Enter"),
                               ("restart-r", "r")):
            scripts.setdefault(script_id, {"script_id": script_id, "steps": [{
                "keys": [key], "mouse_buttons": [], "mouse_position": None,
                "wheel": 0, "duration_ms": 100}]})
        if explorer.brief["mouse"]:
            for script_id, point in (("start-click-center", [0.5, 0.5]),
                                     ("start-click-lower-center", [0.5, 0.625])):
                scripts.setdefault(script_id, {"script_id": script_id, "steps": [{
                    "keys": [], "mouse_buttons": ["left"], "mouse_position": point,
                    "wheel": 0, "duration_ms": 50}]})
    # The persistent library carries the full shared lifecycle seed set, including
    # hold/release and additional standard control candidates. Include those same
    # definitions in the comparison baseline while keeping gameplay seeds derived
    # from NotebookExplorer above.
    for script in load_script_library():
        if script["script_id"].startswith(("start-", "restart-")):
            scripts.setdefault(script["script_id"], script)
    return [validate_script(scripts[script_id], allowed_keys=set(PLAYWRIGHT_KEYS),
                            allow_mouse=True) for script_id in sorted(scripts)]


def load_script_library(path: Path = STARTER_LIBRARY_PATH) -> list[dict[str, Any]]:
    """Load and validate the persistent array of canonical V2 script definitions."""
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("script_library.json must contain an array of canonical scripts")
    result = []
    seen = set()
    for script in raw:
        Draft202012Validator(SCRIPT_LIBRARY_SCHEMA).validate(script)
        clean = validate_script(script, allowed_keys=set(PLAYWRIGHT_KEYS), allow_mouse=True)
        if clean["script_id"] in seen:
            raise ValueError(f"duplicate script_id in script_library.json: {clean['script_id']}")
        seen.add(clean["script_id"])
        result.append(clean)
    return sorted(result, key=lambda item: item["script_id"])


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
            elif kind == "action.execution":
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
                native_rows = [(t, payload) for execution_id in execution_ids
                    for t, payload in native_by_id.get(execution_id, [])
                    if str(payload.get("script_execution_id") or "") == invocation_id and
                    payload.get("script_step_index") == step_index]
                if not native_rows and not dispatch_rows:
                    # Idle steps have no physical input event to carry the native ID.
                    native_rows = list(native_by_script_step.get((invocation_id, step_index), []))
                terminal = next((payload for _, payload in reversed(native_rows)
                    if str(payload.get("state") or "").casefold() in {
                        "completed", "failed", "error", "interrupted", "cancelled"}), None)
                state = str(terminal.get("state") or "").casefold() if terminal else ""
                keys = {str(value) for value in step.get("keys", [])}
                buttons = {str(value) for value in step.get("mouse_buttons", [])}
                expected_wheel = int(step.get("wheel") or 0)
                state_rows = [payload["physical_input_state"] for _, payload in dispatch_rows
                    if isinstance(payload.get("physical_input_state"), Mapping)]
                down = {str(payload.get("key")) for _, payload in dispatch_rows if payload.get("event") == "keydown"}
                up = {str(payload.get("key")) for _, payload in dispatch_rows if payload.get("event") == "keyup"}
                pressed = {str(payload.get("button")) for _, payload in dispatch_rows if payload.get("event") == "mousedown"}
                released = {str(payload.get("button")) for _, payload in dispatch_rows if payload.get("event") == "mouseup"}
                wheel = sum(int(payload.get("delta_y", 0) or 0) for _, payload in dispatch_rows
                    if payload.get("event") == "wheel")
                idle = not (keys or buttons or expected_wheel or step.get("mouse_position") is not None)
                physical_ok = (any(set(payload.get("keys", ())) == keys and
                    set(payload.get("buttons", ())) == buttons and
                    int(payload.get("wheel", 0) or 0) == expected_wheel for payload in state_rows)
                    if state_rows else False)
                position = step.get("mouse_position")
                if position is not None and physical_ok:
                    chosen = next(payload for payload in state_rows if
                        set(payload.get("keys", ())) == keys and
                        set(payload.get("buttons", ())) == buttons and
                        int(payload.get("wheel", 0) or 0) == expected_wheel)
                    width = next((row.get("viewport_width") for row in selected
                        if row.get("viewport_width")), 1280)
                    height = next((row.get("viewport_height") for row in selected
                        if row.get("viewport_height")), 720)
                    physical_ok = (abs(float(chosen.get("x", -10000)) -
                        float(position[0]) * float(width)) <= 2 and
                        abs(float(chosen.get("y", -10000)) -
                        float(position[1]) * float(height)) <= 2)
                if state in {"failed", "error"}:
                    status = "failed"
                elif state in {"interrupted", "cancelled"}:
                    status = "interrupted"
                elif not selected or not terminal:
                    status = "partial" if dispatch_rows else "unverified"
                elif state != "completed":
                    status = "unverified"
                elif not dispatch_rows and not idle:
                    status = "unverified"
                elif not physical_ok:
                    wrong_key = bool(down and keys and not keys.intersection(down))
                    wrong_button = bool(pressed and buttons and not buttons.intersection(pressed))
                    status = ("failed" if wrong_key or wrong_button else
                        "partial" if dispatch_rows else "unverified")
                else:
                    requested_ms = sum(float(row.get("dispatched_ms") or 0) for row in selected)
                    starts = [float(payload["started_at_monotonic_s"]) for _, payload in native_rows
                        if isinstance(payload.get("started_at_monotonic_s"), (int, float))]
                    ends = [float(payload.get("terminated_at_monotonic_s",
                        payload.get("completed_at_monotonic_s"))) for _, payload in native_rows
                        if isinstance(payload.get("terminated_at_monotonic_s",
                            payload.get("completed_at_monotonic_s")), (int, float))]
                    frame_ms = max([float(payload.get("frame_duration_ms", 50.0))
                        for _, payload in native_rows] or [50.0])
                    duration_ok = (starts and ends and requested_ms > 0 and
                        abs((max(ends) - min(starts)) * 1000 - requested_ms) <=
                        max(frame_ms, requested_ms * .1) + 1.0)
                    status = "complete" if duration_ok else "partial"
                step_statuses.append(status)
                steps_result.append({"step_index": step_index, "verification_status": status,
                    "confirmed_physical_input": status == "complete" and not idle,
                    "keys": sorted(down), "mouse_buttons": sorted(pressed), "wheel": wheel,
                    "dispatch_events": [payload.get("event") for _, payload in dispatch_rows],
                    "physical_dispatch_ids": [payload.get("physical_dispatch_id") for _, payload in dispatch_rows
                        if payload.get("physical_dispatch_id")],
                    "native_execution_ids": sorted(execution_ids),
                    "dispatched_ms": sum(float(row.get("dispatched_ms") or 0) for row in selected)})
            selected_order = [row["step_index"] for row in segment]
            unique_order = list(dict.fromkeys(selected_order))
            ordered = unique_order == list(range(len(candidate["script"].get("steps", []))))
            if not ordered and not any(value in {"failed", "interrupted"} for value in step_statuses):
                status = "partial"
            elif "interrupted" in step_statuses:
                status = "interrupted"
            elif "failed" in step_statuses:
                status = "failed"
            elif step_statuses and all(value == "complete" for value in step_statuses):
                status = "complete"
            elif any(value in {"complete", "partial"} for value in step_statuses):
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
                "confirmed_execution": status == "complete",
                "confirmed_physical_input": any(row["confirmed_physical_input"] for row in steps_result),
                "confirmed_idle_execution": bool(steps_result) and all(
                    row["verification_status"] == "complete" and not row["confirmed_physical_input"]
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
    prompt = ("Identify executed scripts with observable useful outcomes and potential applicability across "
        "different games. Assess dependence on specific game mechanics, screen coordinates and game states. "
        "Check for equivalent scripts in the existing persistent library. Assess each executed candidate and "
        "set decision to retain only when evidence supports a useful outcome and cross-game applicability. "
        "Use do_not_retain when outcome is absent, mixed, causally unclear, or duplicates a seed without "
        "distinct demonstrated value. Never write a rejection in the reason for a retained script. If none "
        "qualify, mark every candidate do_not_retain; the recommended script list will then be empty. "
        "Explain observed outcomes, transferability, dependencies, equivalents and confidence. Return only the "
        "required JSON schema. Each assessment must reference an eligible script ID.\n\n"
        f"Persistent starter script library:\n{json.dumps(library, ensure_ascii=False, separators=(',', ':'))}\n\n"
        f"Per-game rules, controls, script executions and screenshot index (images are attached in index order):\n"
        f"{json.dumps(evidence['games'], ensure_ascii=False, separators=(',', ':'))}\n\n"
        f"Consolidation candidates and actual execution history:\n"
        f"{json.dumps(scripts_payload, ensure_ascii=False, separators=(',', ':'))}\n\n"
        f"Existing post-mortem findings:\n{json.dumps(concise_postmortems, ensure_ascii=False, separators=(',', ':'))}")
    return prompt, image_paths


def run_script_consolidation(episodes: Sequence[Mapping[str, Any]], artifact_root: Path,
                             client: Any, postmortems: Sequence[Mapping[str, Any]] = ()) -> dict[str, Any]:
    """Run the advisory structured LLM review and write its run-level Markdown report."""
    root = Path(artifact_root).resolve()
    report_path = root / "postmortem" / "script_consolidation.md"
    library = load_script_library()
    episode_context = []
    episode_script_inputs = []
    for episode in episodes:
        game_id = str(episode.get("game_id") or "unknown")
        events = list(episode.get("events") or [])
        try:
            from gca.gga import load_practice_games
            game = load_practice_games().get(game_id)
        except Exception:
            game = None
        episode_context.append({"game_id": game_id,
            "game_rules": game.description if game else "Unavailable in bundled practice metadata.",
            "controls": game.controls if game else "Unavailable in bundled practice metadata."})
        episode_script_inputs.append({"game_id": game_id, "events": events})
    by_identity: dict[str, dict[str, Any]] = {}
    for episode in episode_script_inputs:
        definitions = _scripts_from_events(episode["events"], root, episode["game_id"])
        for identity, definition in definitions.items():
            script = {key: value for key, value in definition.items()
                      if key != "_source_script_ids"}
            item = by_identity.setdefault(identity, {"script": script, "identity": identity,
                "source_script_ids": set(), "executed": False})
            item["source_script_ids"].update(definition.get("_source_script_ids", {
                str(script["script_id"])}))
    ids_by_name: dict[str, list[str]] = {}
    for identity, item in by_identity.items():
        ids_by_name.setdefault(str(item["script"]["script_id"]), []).append(identity)
    by_id = {}
    for identity, item in by_identity.items():
        script_id = str(item["script"]["script_id"])
        candidate_id = (script_id if len(ids_by_name[script_id]) == 1 else
                        f"{script_id}~{identity[:8]}")
        by_id[candidate_id] = item
    evidence = collect_script_execution_evidence(episode_script_inputs, by_id, root)
    evidence["games"] = episode_context
    evidence["scripts"] = [{**item, "executed": item["executed"]} for item in evidence["scripts"]]
    if not any(item["executed"] for item in evidence["scripts"]):
        if not evidence["scripts"]:
            reason = "no generated scripts"
        elif any(execution["verification_status"] in {"partial", "unverified"}
                 for item in evidence["scripts"] for execution in item["executions"]):
            reason = "insufficient verification evidence"
        else:
            reason = "incomplete execution"
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(render_script_consolidation([], {}, no_candidate_reason=reason),
                               encoding="utf-8")
        return {"status": "no_executed_scripts", "report": "postmortem/script_consolidation.md",
                "recommendation_count": 0, "assessment_count": 0, "latency_s": None}

    image_paths: list[str] = []
    try:
        from agents.codex_app_server import CodexAppServerBackend
        model_client = client or CodexAppServerBackend(model="gpt-6-luna", effort="medium",
                                                        timeout_s=180.0)
        prompt, image_paths = _build_prompt(evidence, library, postmortems)
        schema = _response_schema((item["script_id"] for item in evidence["scripts"]
                                   if item["executed"]),
                                  (item["script_id"] for item in library))
        model_client.start_episode(system_prompt=(
            "You are a cautious cross-game script consolidation analyst. Use only supplied game rules, "
            "controls, persistent library, actual input feedback and attached screenshots. Never infer "
            "successful execution from selection alone. Recommend only scripts with confirmed physical "
            "input and observable useful gameplay outcomes. Acknowledge weak evidence with Low confidence. "
            "Return only schema-compliant JSON. This report is advisory; do not modify any library."))
        result, latency = model_client.run_structured(prompt=prompt,
            image_paths=image_paths, schema=schema)
        parsed = result.get("parsed") if isinstance(result, Mapping) else result
        candidate_map = {item["script_id"]: item for item in evidence["scripts"]}
        assessments = validate_consolidation_response(parsed, candidate_map, library)
        definitions = {script_id: item["script"] for script_id, item in candidate_map.items()}
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(render_script_consolidation(assessments, definitions),
                               encoding="utf-8")
        recommendation_count = sum(row["decision"] == "retain" for row in assessments)
        return {"status": "complete", "report": "postmortem/script_consolidation.md",
            "recommendation_count": recommendation_count,
            "assessment_count": len(assessments), "latency_s": float(latency),
            "candidate_count": sum(bool(item["executed"]) for item in evidence["scripts"]),
            "image_count": len(image_paths)}
    except Exception as exc:
        message = f"{type(exc).__name__}: {exc}"[:300]
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(render_script_consolidation([], {}, error=message),
                               encoding="utf-8")
        return {"status": "failed", "report": "postmortem/script_consolidation.md",
            "recommendation_count": 0, "latency_s": None, "error": message,
            "candidate_count": sum(bool(item["executed"]) for item in evidence["scripts"]),
            "image_count": len(image_paths)}

