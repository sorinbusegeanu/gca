"""Advisory post-run consolidation of LLM-generated GCA V2 scripts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

from jsonschema import Draft202012Validator

from agents._gcastarter.strategic_scripts import GAMEPLAY_SCRIPT_SCHEMA, validate_script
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
        Draft202012Validator(GAMEPLAY_SCRIPT_SCHEMA).validate(script)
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
    definitions: dict[str, dict[str, Any]] = {}
    request_ids: dict[str, str] = {}
    for event in events:
        if event.get("event_type") != "gcastarter.strategic_scripts":
            continue
        payload = _payload(event)
        request_id = str(payload.get("request_id") or "")
        registered = payload.get("registered_scripts") or []
        for script in registered:
            if isinstance(script, Mapping) and script.get("script_id"):
                script_id = str(script["script_id"])
                definitions[script_id] = dict(script)
                request_ids[script_id] = request_id
        for script_id in payload.get("registered_script_ids") or []:
            request_ids.setdefault(str(script_id), request_id)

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
                if request_ids.get(script_id, request_id) == request_id:
                    definitions.setdefault(script_id, dict(script))
                    request_ids.setdefault(script_id, request_id)

    registered_ids = {str(script_id) for event in events
        if event.get("event_type") == "gcastarter.strategic_scripts"
        for script_id in (_payload(event).get("registered_script_ids") or [])}
    return {script_id: definition for script_id, definition in definitions.items()
            if script_id in registered_ids}


def _native_inputs(feedback: Mapping[str, Any]) -> dict[str, Any]:
    return {"keys": sorted(str(key) for key in feedback.get("held_keys") or []),
        "mouse_buttons": sorted(str(button) for button in feedback.get("held_buttons") or []),
        "wheel": int(feedback.get("wheel", feedback.get("scroll_delta", 0)) or 0)}


def _inputs_match_script(actual: Mapping[str, Any], script: Mapping[str, Any]) -> bool:
    actual_keys = set(actual.get("keys") or [])
    actual_buttons = set(actual.get("mouse_buttons") or [])
    actual_wheel = int(actual.get("wheel") or 0)
    for step in script.get("steps", []):
        if (set(step.get("keys") or []).issubset(actual_keys) and
                set(step.get("mouse_buttons") or []).issubset(actual_buttons) and
                int(step.get("wheel") or 0) == actual_wheel):
            return True
    return False


def collect_script_execution_evidence(
        episodes: Sequence[Mapping[str, Any]], scripts: Mapping[str, Mapping[str, Any]],
        artifact_root: Path) -> dict[str, Any]:
    """Join generated scripts to selection, actual input feedback, scores and nearby frames."""
    collected: dict[str, dict[str, Any]] = {str(script_id): {
        "script": dict(value.get("script") if isinstance(value.get("script"), Mapping) else value),
        "executions": []} for script_id, value in scripts.items()}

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
        screenshot_by_observation = {row["observation_id"]: row for row in captures}

        feedback_by_observation: dict[str, list[tuple[float, Mapping[str, Any]]]] = {}
        for event in events:
            if event.get("event_type") != "action.execution_feedback":
                continue
            payload = _payload(event)
            observation_id = str(payload.get("pre_action_observation_id") or "")
            if observation_id:
                feedback_by_observation.setdefault(observation_id, []).append(
                    (_event_time(event), payload))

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
        for event in events:
            if event.get("event_type") != "gcastarter.script_arbitration":
                continue
            payload = _payload(event)
            script_id = str(payload.get("script_id") or "")
            if (script_id not in collected or
                    payload.get("selected_source") != "gcastarter_strategic_script"):
                continue
            selections.append({"script_id": script_id,
                "observation_id": _observation_id(event), "elapsed_s": _event_time(event)})

        segments: list[list[dict[str, Any]]] = []
        for selection in selections:
            if (segments and segments[-1][-1]["script_id"] == selection["script_id"] and
                    0 <= selection["elapsed_s"] - segments[-1][-1]["elapsed_s"] <= 0.5):
                segments[-1].append(selection)
            else:
                segments.append([selection])

        for segment in segments:
            script_id = segment[0]["script_id"]
            observations = [(feedback_t, feedback) for selection in segment
                for feedback_t, feedback in feedback_by_observation.get(
                    selection["observation_id"], [])]
            actual_inputs = []
            for feedback_t, feedback in observations:
                physical = _native_inputs(feedback)
                matches = _inputs_match_script(physical, collected[script_id]["script"])
                confirmed_physical = feedback.get("actual_input") is True and matches
                is_idle = all(not step.get("keys") and not step.get("mouse_buttons") and
                              not int(step.get("wheel") or 0)
                              for step in collected[script_id]["script"].get("steps", []))
                confirmed_idle = (is_idle and feedback.get("actual_input") is False and
                    feedback.get("state") == "completed" and
                    feedback.get("controller_id") == "gcastarter_cpu" and
                    not physical["keys"] and not physical["mouse_buttons"] and not physical["wheel"] and
                    not feedback.get("error"))
                actual_inputs.append({"elapsed_s": feedback_t,
                    "confirmed_physical_input": confirmed_physical,
                    "confirmed_idle_execution": confirmed_idle,
                    "actual_input": feedback.get("actual_input") is True,
                    **physical})
            confirmed_physical = any(row["confirmed_physical_input"] for row in actual_inputs)
            confirmed_idle = any(row["confirmed_idle_execution"] for row in actual_inputs)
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
            collected[script_id]["executions"].append({"game_id": game_id,
                "start_s": started_t, "end_s": finished_t,
                "confirmed_execution": confirmed_physical or confirmed_idle,
                "confirmed_physical_input": confirmed_physical,
                "confirmed_idle_execution": confirmed_idle,
                "actual_input": actual_inputs, "score": outcome,
                "screenshots": selected_frames,
                "missing_screenshot_roles": [role for role in ("before", "during", "after")
                    if role not in {item["role"] for item in selected_frames}]})

    return {"scripts": [{"script_id": script_id, **value,
        "executed": any(row["confirmed_execution"] for row in value["executions"])}
        for script_id, value in sorted(collected.items())]}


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
    by_id: dict[str, dict[str, Any]] = {}
    for episode in episode_script_inputs:
        definitions = _scripts_from_events(episode["events"], root, episode["game_id"])
        for script_id, definition in definitions.items():
            by_id.setdefault(script_id, {"script": definition, "executed": False})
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

