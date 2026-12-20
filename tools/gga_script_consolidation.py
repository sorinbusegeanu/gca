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
        payload = _payload(event)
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
    """Join generated scripts to ordered, physically confirmed execution evidence."""
    collected: dict[str, dict[str, Any]] = {}
    candidates_by_script_id: dict[str, list[str]] = {}
    for candidate_id, value in scripts.items():
        script = dict(value.get("script") if isinstance(value.get("script"), Mapping) else value)
        identity = str(value.get("identity") or _script_identity(script))
        original_id = str(script.get("script_id") or candidate_id)
        collected[str(candidate_id)] = {"script": script, "identity": identity,
            "original_script_id": original_id, "executions": []}
        source_ids = value.get("source_script_ids", (original_id,))
        for source_id in source_ids:
            candidates_by_script_id.setdefault(str(source_id), []).append(str(candidate_id))

    for episode in episodes:
        game_id = str(episode.get("game_id") or "unknown")
        events = list(episode.get("events") or [])
        captures = []
        for event in events:
            if event.get("event_type") != "evidence.screenshot_retained":
                continue
            payload = _payload(event)
            observation_id = _observation_id(event)
            raw_path = payload.get("path") or event.get("screenshot_ref")
            if not observation_id or not raw_path:
                continue
            path = (Path(artifact_root) / str(raw_path)).resolve()
            if path.is_file():
                captures.append({"observation_id": observation_id,
                    "elapsed_s": _event_time(event), "path": str(path)})
        captures.sort(key=lambda row: row["elapsed_s"])

        feedback_by_observation: dict[str, list[tuple[float, Mapping[str, Any]]]] = {}
        for event in events:
            if event.get("event_type") != "action.execution_feedback":
                continue
            payload = _payload(event)
            observation_id = str(payload.get("pre_action_observation_id") or "")
            if observation_id:
                feedback_by_observation.setdefault(observation_id, []).append(
                    (_event_time(event), payload))
        execution_duration_ms: dict[str, float] = {}
        for event in events:
            if event.get("event_type") != "action.execution":
                continue
            payload = _payload(event)
            execution_id = str(payload.get("execution_id") or "")
            started = payload.get("started_at_monotonic_s")
            terminated = payload.get("terminated_at_monotonic_s")
            if (execution_id and isinstance(started, (int, float)) and
                    isinstance(terminated, (int, float)) and terminated >= started):
                execution_duration_ms[execution_id] = (float(terminated) - float(started)) * 1000

        score_rows = []
        for event in events:
            if event.get("event_type") != "evaluator.score":
                continue
            payload = _payload(event)
            score = payload.get("current_score", payload.get("score"))
            if isinstance(score, (int, float)) and not isinstance(score, bool):
                score_rows.append({"elapsed_s": _event_time(event), "score": float(score)})
        score_rows.sort(key=lambda row: row["elapsed_s"])

        selections = []
        for event_index, event in enumerate(events):
            if event.get("event_type") != "gcastarter.script_arbitration":
                continue
            payload = _payload(event)
            script_id = str(payload.get("script_id") or "")
            if payload.get("selected_source") not in {
                    "gcastarter_strategic_script", "gcastarter_cpu_script",
                    "gcastarter_lifecycle_script"}:
                continue
            candidate_ids = candidates_by_script_id.get(script_id, [])
            if not candidate_ids:
                continue
            identity = str(payload.get("script_identity") or "")
            matching = [candidate_id for candidate_id in candidate_ids
                        if collected[candidate_id]["identity"] == identity] if identity else []
            if matching:
                candidate_id = matching[0]
            elif len(candidate_ids) == 1:
                candidate_id = candidate_ids[0]
            else:
                observation_id = _observation_id(event)
                feedback = feedback_by_observation.get(observation_id, [])
                possible = [candidate_id for candidate_id in candidate_ids
                    if any(_inputs_match_step(_native_inputs(row), step)
                        for _, row in feedback
                        for step in collected[candidate_id]["script"].get("steps", []))]
                if len(possible) != 1:
                    continue
                candidate_id = possible[0]
            selections.append({"candidate_id": candidate_id,
                "observation_id": _observation_id(event), "elapsed_s": _event_time(event),
                "step_index": payload.get("step_index"),
                "script_execution_id": str(payload.get("script_execution_id") or
                    f"unidentified:{event_index}"),
                "request_id": payload.get("request_id"),
                "dispatched_ms": payload.get("dispatched_ms")})

        segments_by_invocation: dict[str, list[dict[str, Any]]] = {}
        for selection in selections:
            key = selection["script_execution_id"]
            segments_by_invocation.setdefault(key, []).append(selection)

        for segment in segments_by_invocation.values():
            candidate_id = segment[0]["candidate_id"]
            candidate = collected[candidate_id]
            script = candidate["script"]
            actual_inputs = []
            confirmed_step_indices: list[int] = []
            last_step_index = -1
            step_duration_totals: dict[int, dict[str, float]] = {}
            feedback_seen = False
            failed_feedback_seen = False
            for selection in segment:
                feedback_rows = feedback_by_observation.get(selection["observation_id"], [])
                feedback_seen = feedback_seen or bool(feedback_rows)
                failed_feedback_seen = failed_feedback_seen or any(
                    row.get("state") in {"failed", "interrupted", "cancelled", "rejected"} or
                    bool(row.get("error")) for _, row in feedback_rows)
                requested_index = selection.get("step_index")
                if isinstance(requested_index, int) and not isinstance(requested_index, bool):
                    possible_indices = [requested_index]
                else:
                    possible_indices = list(range(max(0, last_step_index), len(script["steps"])))
                selected_index = None
                selected_row = None
                for step_index in possible_indices:
                    if not 0 <= step_index < len(script["steps"]):
                        continue
                    step = script["steps"][step_index]
                    is_idle = (not step.get("keys") and not step.get("mouse_buttons") and
                        not int(step.get("wheel") or 0) and step.get("mouse_position") is None)
                    for feedback_t, feedback in feedback_rows:
                        physical = _native_inputs(feedback)
                        confirmed_physical = (feedback.get("actual_input") is True and
                            feedback.get("state") not in {"failed", "interrupted"} and
                            not feedback.get("error") and
                            _inputs_match_step(physical, step))
                        confirmed_idle = (is_idle and feedback.get("actual_input") is False and
                            feedback.get("state") == "completed" and
                            str(feedback.get("controller_id") or "").startswith("gcastarter") and
                            not physical["keys"] and not physical["mouse_buttons"] and
                            not physical["wheel"] and not feedback.get("error"))
                        if confirmed_physical or confirmed_idle:
                            selected_index, selected_row = step_index, (feedback_t, feedback)
                            break
                    if selected_row is not None:
                        break
                if selected_row is None:
                    continue
                feedback_t, feedback = selected_row
                physical = _native_inputs(feedback)
                step = script["steps"][selected_index]
                confirmed_physical = (feedback.get("actual_input") is True and
                    feedback.get("state") not in {"failed", "interrupted"} and
                    not feedback.get("error") and _inputs_match_step(physical, step))
                is_idle = (not step.get("keys") and not step.get("mouse_buttons") and
                    not int(step.get("wheel") or 0) and step.get("mouse_position") is None)
                confirmed_idle = (is_idle and feedback.get("actual_input") is False and
                    feedback.get("state") == "completed" and
                    str(feedback.get("controller_id") or "").startswith("gcastarter") and
                    not physical["keys"] and not physical["mouse_buttons"] and
                    not physical["wheel"] and not feedback.get("error"))
                dispatched_ms = selection.get("dispatched_ms")
                execution_id = str(feedback.get("execution_id") or "")
                actual_duration = execution_duration_ms.get(execution_id)
                if isinstance(dispatched_ms, (int, float)) and not isinstance(dispatched_ms, bool):
                    totals = step_duration_totals.setdefault(selected_index,
                        {"dispatched_ms": 0.0, "actual_ms": 0.0, "duration_evidence": 0.0})
                    totals["dispatched_ms"] += max(0.0, float(dispatched_ms))
                    if actual_duration is not None:
                        totals["actual_ms"] += actual_duration
                        totals["duration_evidence"] += 1.0
                actual_inputs.append({"elapsed_s": feedback_t, "step_index": selected_index,
                    "confirmed_physical_input": confirmed_physical,
                    "confirmed_idle_execution": confirmed_idle,
                    "actual_input": feedback.get("actual_input") is True,
                    "dispatched_ms": dispatched_ms,
                    "actual_duration_ms": actual_duration, **physical})
                if selected_index < last_step_index or selected_index > last_step_index + 1:
                    continue
                if not confirmed_step_indices or selected_index != confirmed_step_indices[-1]:
                    confirmed_step_indices.append(selected_index)
                last_step_index = selected_index
            confirmed_physical = any(row["confirmed_physical_input"] for row in actual_inputs)
            confirmed_idle = any(row["confirmed_idle_execution"] for row in actual_inputs)
            ordered_complete = confirmed_step_indices == list(range(len(script["steps"])))
            duration_complete = True
            duration_missing = False
            duration_mismatch = False
            for step_index, step in enumerate(script["steps"]):
                totals = step_duration_totals.get(step_index)
                if not totals or totals["duration_evidence"] <= 0:
                    duration_complete = False
                    duration_missing = True
                    continue
                expected_ms = float(step.get("duration_ms", 0))
                dispatched_ms = totals["dispatched_ms"]
                actual_ms = totals["actual_ms"]
                tolerance_ms = max(25.0, expected_ms * 0.15)
                if (abs(dispatched_ms - expected_ms) > tolerance_ms or
                        abs(actual_ms - dispatched_ms) > max(25.0, dispatched_ms * 0.15)):
                    duration_complete = False
                    duration_mismatch = True
            verified_complete = ordered_complete and duration_complete
            verification_status = ("complete" if verified_complete else
                "unverified" if duration_missing and not duration_mismatch and ordered_complete else
                "partial" if confirmed_step_indices else
                "failed" if failed_feedback_seen or feedback_seen else "unverified")
            started_t = segment[0]["elapsed_s"]
            finished_t = max([segment[-1]["elapsed_s"], *(row["elapsed_s"]
                for row in actual_inputs)])
            before = [row for row in captures if row["elapsed_s"] <= started_t]
            during = [row for row in captures if started_t < row["elapsed_s"] < finished_t]
            after = [row for row in captures if row["elapsed_s"] >= finished_t]
            selected_frames = []
            for role, rows, choose_last in (("before", before, True),
                                              ("during", during, False),
                                              ("after", after, False)):
                if rows:
                    frame = rows[-1] if choose_last else rows[0]
                    selected_frames.append({"role": role,
                        "observation_id": frame["observation_id"],
                        "elapsed_s": frame["elapsed_s"], "path": frame["path"]})
            before_scores = [row for row in score_rows if row["elapsed_s"] <= started_t]
            after_scores = [row for row in score_rows if row["elapsed_s"] >= finished_t]
            outcome = {"score_before": before_scores[-1] if before_scores else None,
                "score_after": after_scores[0] if after_scores else None}
            candidate["executions"].append({"game_id": game_id,
                "script_execution_id": segment[0]["script_execution_id"],
                "request_id": next((item["request_id"] for item in segment
                    if item.get("request_id")), None),
                "start_s": started_t, "end_s": finished_t,
                "verification_status": verification_status,
                "confirmed_execution": verified_complete,
                "confirmed_physical_input": confirmed_physical,
                "confirmed_idle_execution": confirmed_idle,
                "actual_input": actual_inputs, "score": outcome,
                "screenshots": selected_frames,
                "missing_screenshot_roles": [role for role in ("before", "during", "after")
                    if role not in {item["role"] for item in selected_frames}]})

    return {"scripts": [{"script_id": candidate_id, **value,
        "executed": any(row["confirmed_execution"] for row in value["executions"])}
        for candidate_id, value in sorted(collected.items())]}


def _response_schema(candidate_ids: Iterable[str], library_ids: Iterable[str]) -> dict[str, Any]:
    return {"type": "object", "properties": {"assessments": {"type": "array",
        "items": {"type": "object", "properties": {
            "script_id": {"type": "string", "enum": sorted(set(candidate_ids))},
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
    return [dict(row) for row in assessments]


def render_script_consolidation(assessments: Sequence[Mapping[str, Any]],
                                scripts: Mapping[str, Mapping[str, Any]], *,
                                error: str | None = None) -> str:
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
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(render_script_consolidation([], {}), encoding="utf-8")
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

