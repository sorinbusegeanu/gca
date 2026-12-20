import json

import pytest

from tools.gga_script_consolidation import (
    STARTER_LIBRARY_PATH,
    build_v2_cpu_seed_library,
    collect_script_execution_evidence,
    load_script_library,
    render_script_consolidation,
    validate_consolidation_response,
    _script_identity,
)


def test_persistent_seed_library_matches_the_v2_cpu_seed_behaviours():
    scripts = load_script_library()
    generated = build_v2_cpu_seed_library()

    assert scripts == generated
    assert len({script["script_id"] for script in scripts}) == len(scripts)
    assert any(script["script_id"].startswith("cpu-idle-") for script in scripts)
    assert {"start-space", "start-enter", "restart-r",
            "start-click-center", "start-click-lower-center"} <= {
                script["script_id"] for script in scripts}


def test_library_loader_accepts_and_rederives_description_metadata(tmp_path):
    script = {"script_id": "fire", "description": "old inaccurate text", "steps": [{
        "keys": ["Space"], "mouse_buttons": [], "mouse_position": None,
        "wheel": 0, "duration_ms": 250}]}
    path = tmp_path / "script_library.json"
    path.write_text(json.dumps([script]), encoding="utf-8")

    loaded = load_script_library(path)

    assert loaded == [{"script_id": "fire", "description": "Space 250ms",
        "steps": script["steps"]}]


def test_script_evidence_requires_confirmed_execution_and_selects_neighbor_screenshots(tmp_path):
    from PIL import Image

    image_paths = {}
    for observation_id in ("before", "during", "after"):
        path = tmp_path / f"{observation_id}.jpg"
        Image.new("RGB", (4, 4), "white").save(path)
        image_paths[observation_id] = path
    events = [
        {"event_type": "evidence.screenshot_retained", "elapsed_gameplay_s": 1,
         "payload": {"observation_id": "before", "path": "before.jpg"}},
        {"event_type": "evidence.screenshot_retained", "elapsed_gameplay_s": 2.25,
         "payload": {"observation_id": "during", "path": "during.jpg"}},
        {"event_type": "evidence.screenshot_retained", "elapsed_gameplay_s": 4,
         "payload": {"observation_id": "after", "path": "after.jpg"}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 2,
         "payload": {"selected_source": "gcastarter_strategic_script",
                     "script_id": "exp-move", "observation_id": "during",
                     "script_execution_id": "invocation", "step_index": 0,
                     "dispatched_ms": 300}},
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 2.1,
         "payload": {"event": "keydown", "key": "ArrowRight", "execution_id": "exec-confirmed",
                     "input_dispatch_monotonic_s": 4.0,
                     "physical_input_state": {"keys": ["ArrowRight"], "buttons": [], "wheel": 0},
                     "physical_dispatch_id": "physical-down", "script_execution_id": "invocation",
                     "script_step_index": 0}},
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 2.4,
         "payload": {"event": "keyup", "key": "ArrowRight", "execution_id": "exec-confirmed",
                     "input_dispatch_monotonic_s": 4.3,
                     "physical_dispatch_id": "physical-up", "script_execution_id": "invocation",
                     "script_step_index": 0}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 2.5,
         "payload": {"execution_id": "exec-confirmed", "pre_action_observation_id": "during",
                     "actual_input": True, "held_keys": ["ArrowRight"],
                     "held_buttons": [], "wheel": 0}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 3,
         "payload": {"execution_id": "exec-unconfirmed", "pre_action_observation_id": "other",
                     "actual_input": False, "held_keys": [], "held_buttons": [], "wheel": 0}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 3.5,
         "payload": {"execution_id": "exec-confirmed",
            "script_execution_id": "invocation", "script_step_index": 0, "state": "completed",
            "started_at_monotonic_s": 4.0, "terminated_at_monotonic_s": 4.3}},
    ]
    script = {"script_id": "exp-move", "steps": [{"keys": ["ArrowRight"],
        "mouse_buttons": [], "mouse_position": None, "wheel": 0, "duration_ms": 300}]}

    evidence = collect_script_execution_evidence(
        [{"game_id": "sample", "events": events}], {"exp-move": script}, tmp_path)

    assert len(evidence["scripts"]) == 1
    execution = evidence["scripts"][0]["executions"][0]
    assert execution["confirmed_physical_input"] is True
    assert execution["actual_input"][0]["confirmed_physical_inputs"]["keys"] == ["ArrowRight"]
    assert [item["role"] for item in execution["screenshots"]] == ["before", "during", "after"]
    assert [item["path"] for item in execution["screenshots"]] == [
        str(image_paths[key]) for key in ("before", "during", "after")]


def _step(keys, duration=100):
    return {"keys": keys, "mouse_buttons": [], "mouse_position": None,
        "wheel": 0, "duration_ms": duration}


def _generated_execution_events(script, source, observations):
    events = [{"event_type": "gcastarter.strategic_scripts", "payload": {
        "request_id": "generated-request", "registered_script_ids": [script["script_id"]],
        "registered_scripts": [script]}}]
    for observation_number, (observation, step_index, actual_keys) in enumerate(observations):
        execution_id = f"exec-{observation_number}"
        step = script["steps"][step_index]
        duration_ms = step["duration_ms"]
        identity_script = {"script_id": script["script_id"], "steps": script["steps"]}
        events.append({"event_type": "gcastarter.script_arbitration",
            "elapsed_gameplay_s": 0.2 * (observation_number + 1),
            "payload": {"selected_source": source, "script_id": script["script_id"],
                "script_identity": _script_identity(identity_script),
                "script_execution_id": f"invocation-{observations[0][0]}",
                "dispatched_ms": duration_ms,
                "step_index": step_index, "observation_id": observation}})
        events.append({"event_type": "action.execution_feedback",
            "elapsed_gameplay_s": 0.2 * (observation_number + 1) + 0.1,
            "payload": {"execution_id": execution_id,
                "pre_action_observation_id": observation, "actual_input": True,
                "state": "completed", "controller_id": "gcastarter_cpu",
                "held_keys": actual_keys, "held_buttons": step.get("mouse_buttons", []),
                "mouse_position": step.get("mouse_position"),
                "wheel": step.get("wheel", 0)}})
        physical_inputs = ([(name, {"key": key}) for key in actual_keys
            for name in ("keydown", "keyup")] +
            [(name, {"button": button}) for button in step.get("mouse_buttons", [])
             for name in ("mousedown", "mouseup")])
        if step.get("mouse_position") is not None:
            physical_inputs.append(("mousemove", {"client_x": 640, "client_y": 360}))
        for input_index, (event_name, fields) in enumerate(physical_inputs):
            event_keys = (list(actual_keys) if event_name == "keydown" else
                [key for key in actual_keys if key != fields.get("key")])
            event_buttons = (list(step.get("mouse_buttons", [])) if event_name == "mousedown" else
                [button for button in step.get("mouse_buttons", []) if button != fields.get("button")])
            events.append({"event_type": "input.dispatched",
                "elapsed_gameplay_s": float(observation_number) + input_index *
                    float(step.get("duration_ms", 0)) / 1000,
                "payload": {"event": event_name, **fields, "execution_id": execution_id,
                    "input_dispatch_monotonic_s": float(observation_number) + (
                        float(step.get("duration_ms", 0)) / 1000
                        if event_name in {"keyup", "mouseup"} else 0.0),
                    "physical_input_state": {"keys": event_keys,
                        "buttons": event_buttons,
                        "wheel": int(step.get("wheel", 0) or 0),
                        **({"x": 640, "y": 360} if step.get("mouse_position") is not None else {})},
                    "script_execution_id": f"invocation-{observations[0][0]}",
                    "script_step_index": step_index,
                    "physical_dispatch_id": f"{execution_id}:{input_index}"}})
        if step.get("wheel"):
            events.append({"event_type": "input.dispatched", "payload": {
                "event": "wheel", "delta_y": -step["wheel"], "execution_id": execution_id,
                "physical_input_state": {"keys": list(actual_keys), "buttons": list(
                    step.get("mouse_buttons", [])), "wheel": step["wheel"]},
                "script_execution_id": f"invocation-{observations[0][0]}",
                "script_step_index": step_index, "physical_dispatch_id": f"{execution_id}:wheel"}})
        events.append({"event_type": "action.execution",
            "payload": {"execution_id": execution_id, "state": "completed",
                "script_execution_id": f"invocation-{observations[0][0]}",
                "script_step_index": step_index,
                "started_at_monotonic_s": float(observation_number),
                "terminated_at_monotonic_s": float(observation_number) + duration_ms / 1000,
                "held_keys": [], "held_buttons": []}})
    return events


@pytest.mark.parametrize("source", ["gcastarter_strategic_script", "gcastarter_cpu_script",
                                     "gcastarter_lifecycle_script"])
def test_generated_scripts_are_collected_when_executed_by_each_v2_source(tmp_path, source):
    script = {"script_id": "exp-shift", "steps": [_step(["ArrowLeft"])]}
    events = _generated_execution_events(script, source,
        [("obs-1", 0, ["ArrowLeft"])])

    result = collect_script_execution_evidence(
        [{"game_id": "sample", "events": events}], {"exp-shift": script}, tmp_path)

    assert result["scripts"][0]["executed"] is True
    assert result["scripts"][0]["executions"][0]["verification_status"] == "completed"


def test_script_execution_requires_all_steps_confirmed_in_order(tmp_path):
    script = {"script_id": "exp-two-step", "steps": [
        _step(["ArrowLeft"]), _step(["ArrowRight"])]}
    complete_events = _generated_execution_events(script, "gcastarter_cpu_script", [
        ("obs-left", 0, ["ArrowLeft"]), ("obs-right", 1, ["ArrowRight"])])
    partial_events = _generated_execution_events(script, "gcastarter_cpu_script", [
        ("obs-left", 0, ["ArrowLeft"])])

    complete = collect_script_execution_evidence(
        [{"game_id": "complete", "events": complete_events}], {"exp-two-step": script}, tmp_path)
    partial = collect_script_execution_evidence(
        [{"game_id": "partial", "events": partial_events}], {"exp-two-step": script}, tmp_path)
    failed = collect_script_execution_evidence(
        [{"game_id": "failed", "events": _generated_execution_events(
            script, "gcastarter_cpu_script", [("obs-empty", 0, ["ArrowUp"])])}],
        {"exp-two-step": script}, tmp_path)
    reversed_events = _generated_execution_events(script, "gcastarter_cpu_script", [
        ("obs-right-first", 1, ["ArrowRight"]), ("obs-left-last", 0, ["ArrowLeft"])])
    reversed_steps = collect_script_execution_evidence(
        [{"game_id": "reversed", "events": reversed_events}], {"exp-two-step": script}, tmp_path)

    assert complete["scripts"][0]["executions"][0]["verification_status"] == "completed"
    assert complete["scripts"][0]["executed"] is True
    assert partial["scripts"][0]["executions"][0]["verification_status"] == "partial"
    assert partial["scripts"][0]["executed"] is False
    assert failed["scripts"][0]["executions"][0]["verification_status"] == "failed"
    assert failed["scripts"][0]["executed"] is False
    assert reversed_steps["scripts"][0]["executed"] is False


def test_feedback_marked_failed_cannot_confirm_a_script_step(tmp_path):
    script = {"script_id": "exp-failed-step", "steps": [_step(["ArrowLeft"])]}
    events = _generated_execution_events(script, "gcastarter_cpu_script",
        [("obs-failed", 0, ["ArrowLeft"])])
    native = next(event for event in events if event["event_type"] == "action.execution")
    native["payload"].update(state="failed", error="dispatch failed")

    result = collect_script_execution_evidence(
        [{"game_id": "sample", "events": events}], {"exp-failed-step": script}, tmp_path)

    assert result["scripts"][0]["executions"][0]["verification_status"] == "failed"
    assert result["scripts"][0]["executed"] is False


def test_consolidation_does_not_use_observation_arrival_as_execution_termination(tmp_path):
    script = {"script_id": "exp-unverified", "steps": [_step(["ArrowLeft"])]}
    events = [
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 0.5,
         "payload": {"script_id": "exp-unverified", "script_execution_id": "inv",
             "script_identity": _script_identity(script),
             "selected_source": "gcastarter_cpu_script",
             "step_index": 0, "step_duration_ms": 200,
             "requested_inputs": {"keys": ["ArrowLeft"], "mouse_buttons": [],
                 "mouse_position": None, "wheel": 0}}},
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 1.0,
         "correlations": {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native"}, "payload": {"event": "keydown",
             "key": "ArrowLeft", "physical_dispatch_id": "native-down",
             "physical_input_state": {"keys": ["ArrowLeft"], "buttons": [], "wheel": 0}}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 2.0,
         "correlations": {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native"}, "payload": {"state": "completed"}},
    ]

    result = collect_script_execution_evidence(
        [{"game_id": "sample", "events": events}], {"exp-unverified": script}, tmp_path)

    assert result["scripts"][0]["executions"][0]["verification_status"] == "unverified"
    assert result["scripts"][0]["executed"] is False


def test_same_script_invocations_are_separate_and_duration_must_be_confirmed(tmp_path):
    script = {"script_id": "exp-repeat", "steps": [_step(["ArrowRight"], 100)]}
    events = []
    for index, duration_ms in enumerate((100, 40)):
        observation = f"obs-{index}"
        execution_id = f"execution-{index}"
        start = float(index)
        events.extend([
            {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": start,
             "payload": {"selected_source": "gcastarter_strategic_script",
                 "script_id": "exp-repeat", "script_identity": _script_identity(script),
                     "request_id": "request-origin",
                 "script_execution_id": f"invocation-{index}", "step_index": 0,
                 "dispatched_ms": 100, "observation_id": observation}},
            {"event_type": "action.execution_feedback", "elapsed_gameplay_s": start + 0.2,
             "payload": {"execution_id": execution_id,
                 "pre_action_observation_id": observation, "actual_input": True,
                 "state": "completed", "controller_id": "gcastarter_cpu",
                 "held_keys": ["ArrowRight"], "held_buttons": [], "wheel": 0}},
            {"event_type": "input.dispatched", "payload": {"event": "keydown",
                "key": "ArrowRight", "physical_input_state": {"keys": ["ArrowRight"],
                    "buttons": [], "wheel": 0}, "execution_id": execution_id,
                    "input_dispatch_monotonic_s": 10.0 + index,
                "script_execution_id": f"invocation-{index}", "script_step_index": 0}},
            {"event_type": "input.dispatched", "payload": {"event": "keyup",
                "key": "ArrowRight", "execution_id": execution_id,
                    "input_dispatch_monotonic_s": 10.0 + index + duration_ms / 1000,
                "script_execution_id": f"invocation-{index}", "script_step_index": 0}},
            {"event_type": "action.execution", "elapsed_gameplay_s": start + 0.2,
             "payload": {"execution_id": execution_id, "script_execution_id": f"invocation-{index}",
                 "script_step_index": 0, "state": "completed",
                 "started_at_monotonic_s": 10.0 + index,
                 "terminated_at_monotonic_s": 10.0 + index + duration_ms / 1000}},
        ])

    result = collect_script_execution_evidence(
        [{"game_id": "sample", "events": events}], {"exp-repeat": script}, tmp_path)

    executions = result["scripts"][0]["executions"]
    assert len(executions) == 2
    assert [execution["script_execution_id"] for execution in executions] == [
        "invocation-0", "invocation-1"]
    assert all(execution["request_id"] == "request-origin" for execution in executions)
    assert executions[0]["verification_status"] == "completed"
    assert executions[0]["confirmed_execution"] is True
    assert executions[1]["verification_status"] in {"partial", "unverified"}
    assert executions[1]["confirmed_execution"] is False


def test_invocation_without_execution_feedback_is_unverified(tmp_path):
    script = {"script_id": "exp-no-feedback", "steps": [_step(["ArrowRight"], 100)]}
    events = [{"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 0.1,
        "payload": {"selected_source": "gcastarter_strategic_script",
            "script_id": script["script_id"], "script_identity": _script_identity(script),
            "script_execution_id": "invocation-unconfirmed", "step_index": 0,
            "dispatched_ms": 100, "observation_id": "obs-missing-feedback"}}]

    result = collect_script_execution_evidence(
        [{"game_id": "sample", "events": events}], {script["script_id"]: script}, tmp_path)

    execution = result["scripts"][0]["executions"][0]
    assert execution["verification_status"] == "unverified"
    assert result["scripts"][0]["executed"] is False


def test_same_script_id_with_different_steps_keeps_definitions_separate(tmp_path):
    left = {"script_id": "exp-duplicate", "steps": [_step(["ArrowLeft"])]}
    right = {"script_id": "exp-duplicate", "steps": [_step(["ArrowRight"])]}
    events = [{"event_type": "gcastarter.strategic_scripts", "payload": {
        "request_id": "request-left", "registered_script_ids": ["exp-duplicate"],
        "registered_scripts": [left]}},
        {"event_type": "gcastarter.strategic_scripts", "payload": {
        "request_id": "request-right", "registered_script_ids": ["exp-duplicate"],
        "registered_scripts": [right]}}]

    from tools.gga_script_consolidation import _scripts_from_events
    definitions = _scripts_from_events(events, tmp_path, "sample")

    assert len(definitions) == 2
    assert {definition["steps"][0]["keys"][0] for definition in definitions.values()} == {
        "ArrowLeft", "ArrowRight"}
    candidates = {f"exp-duplicate~{identity[:8]}": {"script": definition,
        "identity": identity} for identity, definition in definitions.items()}
    execution_events = []
    for index, (identity, definition) in enumerate(definitions.items()):
        observation = f"obs-{index}"
        key = definition["steps"][0]["keys"][0]
        execution_events.extend(_generated_execution_events(definition,
            "gcastarter_strategic_script", [(observation, 0, [key])]))
    evidence = collect_script_execution_evidence(
        [{"game_id": "sample", "events": execution_events}], candidates, tmp_path)
    assert len(evidence["scripts"]) == 2
    assert all(row["executed"] for row in evidence["scripts"])


def test_equivalent_normalized_steps_merge_evidence_across_script_ids(tmp_path):
    first = {"script_id": "exp-first", "steps": [{**_step(["d", "a"]),
        "mouse_buttons": ["left", "right"]}]}
    equivalent = {"script_id": "exp-alias", "steps": [{**_step(["a", "d"]),
        "mouse_buttons": ["right", "left"]}]}
    identity = _script_identity(first)
    assert identity == _script_identity(equivalent)
    events = []
    for script in (first, equivalent):
        events.extend(_generated_execution_events(script, "gcastarter_cpu_script",
            [(script["script_id"], 0, ["a", "d"])]))
    candidates = {"exp-first": {"script": first, "identity": identity,
        "source_script_ids": ["exp-first", "exp-alias"]}}

    result = collect_script_execution_evidence(
        [{"game_id": "sample", "events": events}], candidates, tmp_path)

    assert len(result["scripts"]) == 1
    assert len(result["scripts"][0]["executions"]) == 2
    assert all(execution["verification_status"] == "completed"
        for execution in result["scripts"][0]["executions"])


def test_consolidation_response_rejects_unknown_duplicate_and_unexecuted_ids():
    candidate = {"script_id": "exp-good", "steps": [{"keys": ["Space"],
        "mouse_buttons": [], "mouse_position": None, "wheel": 0, "duration_ms": 100}]}
    candidates = {"exp-good": {"script": candidate, "executed": True},
                  "exp-no-input": {"script": {**candidate, "script_id": "exp-no-input"},
                                   "executed": False}}
    valid = {"assessments": [{"script_id": "exp-good", "decision": "retain",
        "observed_outcome": "Score rose.",
        "retention_reason": "Reusable timing test.", "transferability": "Broad.",
        "dependencies": "Requires a start key.", "equivalent_library_script_ids": [],
        "confidence": "Medium"}]}

    assert validate_consolidation_response(valid, candidates, []) == valid["assessments"]
    for script_id in ("unknown", "exp-no-input"):
        invalid = json.loads(json.dumps(valid))
        invalid["assessments"][0]["script_id"] = script_id
        with pytest.raises(ValueError):
            validate_consolidation_response(invalid, candidates, [])
    duplicate = json.loads(json.dumps(valid))
    duplicate["assessments"].append(dict(duplicate["assessments"][0]))
    with pytest.raises(ValueError, match="duplicate"):
        validate_consolidation_response(duplicate, candidates, [])


def test_report_includes_transferability_confidence_and_complete_script_definitions():
    script = {"script_id": "exp-fire-move", "steps": [{"keys": ["a"],
        "mouse_buttons": ["left"], "mouse_position": [0.5, 0.75], "wheel": 0,
        "duration_ms": 500}]}
    recommendations = [{"script_id": "exp-fire-move", "decision": "retain",
        "observed_outcome": "Score increased.",
        "retention_reason": "Combines movement and firing.", "transferability": "May transfer to shooters.",
        "dependencies": "Depends on left mouse being fire.",
        "equivalent_library_script_ids": [], "confidence": "High"}]

    markdown = render_script_consolidation(recommendations, {"exp-fire-move": script})

    assert "| exp-fire-move | Retain | Score increased. |" in markdown
    assert "May transfer to shooters" in markdown
    assert "Confidence |" in markdown
    assert json.dumps([script], indent=2) in markdown


def test_rejected_assessments_never_appear_as_recommended_scripts():
    script = {"script_id": "exp-no-benefit", "steps": [{"keys": ["d"],
        "mouse_buttons": ["left"], "mouse_position": [0.75, 0.45], "wheel": 0,
        "duration_ms": 400}]}
    candidates = {"exp-no-benefit": {"script": script, "executed": True}}
    rejected = {"assessments": [{"script_id": "exp-no-benefit", "decision": "do_not_retain",
        "observed_outcome": "No score gain or useful change was observed.",
        "retention_reason": "No useful result; equivalent CPU script exists.",
        "transferability": "Not established.", "dependencies": "Aim point is screen-relative.",
        "equivalent_library_script_ids": ["cpu-firekey-example"], "confidence": "Low"}]}

    assessments = validate_consolidation_response(rejected, candidates,
        [{"script_id": "cpu-firekey-example", "steps": script["steps"]}])
    markdown = render_script_consolidation(assessments, {"exp-no-benefit": script})

    assert "| exp-no-benefit | Do not retain |" in markdown
    assert "No scripts recommended for retention." in markdown
    assert "```json\n[]\n```" in markdown
    assert script["script_id"] not in markdown.split("## Recommended scripts", 1)[1]


def test_run_postmortem_calls_consolidation_after_visual_review_and_writes_report(tmp_path):
    from PIL import Image

    from tools.gga_postmortem import POSTMORTEM_SCHEMA, run_postmortem

    episode = tmp_path / "episodes" / "episode-1"
    episode.mkdir(parents=True)
    events = []
    for index, (observation_id, elapsed) in enumerate((("obs-before", 0.5),
            ("obs-during", 1.5), ("obs-after", 2.5))):
        frame = episode / f"frame-{index}.jpg"
        Image.new("RGB", (8, 8), "white").save(frame)
        events.append({"event_type": "evidence.screenshot_retained", "game_id": "asteroid_capitalist",
            "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": elapsed,
            "correlations": {"observation_id": observation_id},
            "payload": {"observation_id": observation_id, "path": str(frame.relative_to(tmp_path))}})
    script = {"script_id": "exp-fire-move", "steps": [{"keys": ["d"],
        "mouse_buttons": ["left"], "mouse_position": [0.5, 0.5], "wheel": 0,
        "duration_ms": 500}]}
    events.extend([
        {"event_type": "gcastarter.strategic_scripts", "game_id": "asteroid_capitalist",
         "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": 0.9,
         "payload": {"request_id": "req-1", "status": "valid",
             "registered_script_ids": ["exp-fire-move"], "registered_scripts": [script]}},
        {"event_type": "gcastarter.script_arbitration", "game_id": "asteroid_capitalist",
         "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": 1.0,
         "payload": {"selected_source": "gcastarter_strategic_script",
                 "script_id": "exp-fire-move", "request_id": "req-1",
                 "script_execution_id": "script-run-1", "step_index": 0,
                 "dispatched_ms": 500, "observation_id": "obs-during"}},
        *[{"event_type": "input.dispatched", "game_id": "asteroid_capitalist",
             "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": 1.2,
             "payload": {"event": event_name, **fields, "execution_id": "exec-1",
                 "input_dispatch_monotonic_s": (10.5 if event_name in {"keyup", "mouseup"} else 10.0),
                 "physical_dispatch_id": f"exec-1:{event_name}",
                 "script_execution_id": "script-run-1", "script_step_index": 0}}
              for event_name, fields in (("keydown", {"key": "d", "physical_input_state": {
                  "keys": ["d"], "buttons": ["left"], "wheel": 0, "x": 640, "y": 360}}),
                  ("mousedown", {"button": "left"}),
                  ("mousemove", {"client_x": 640, "client_y": 360}),
                  ("keyup", {"key": "d"}), ("mouseup", {"button": "left"}))],
        {"event_type": "action.execution_feedback", "game_id": "asteroid_capitalist",
         "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": 2.0,
         "payload": {"execution_id": "exec-1", "pre_action_observation_id": "obs-during",
                 "actual_input": True, "held_keys": ["d"], "held_buttons": ["left"],
                 "mouse_position": [0.5, 0.5], "wheel": 0}},
        {"event_type": "action.execution", "game_id": "asteroid_capitalist",
             "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": 2.0,
             "payload": {"execution_id": "exec-1", "script_execution_id": "script-run-1",
                 "script_step_index": 0, "state": "completed",
                 "started_at_monotonic_s": 10.0, "terminated_at_monotonic_s": 10.5}},
        {"event_type": "evaluator.score", "game_id": "asteroid_capitalist",
         "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": 0.8,
         "payload": {"score": 0}},
        {"event_type": "evaluator.score", "game_id": "asteroid_capitalist",
         "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": 2.4,
         "payload": {"score": 10}},
    ])
    (episode / "trace.jsonl").write_text("\n".join(json.dumps(event) for event in events),
                                           encoding="utf-8")

    class FakeClient:
        def __init__(self):
            self.calls = []
            self.system_prompts = []

        def start_episode(self, *, system_prompt):
            self.system_prompts.append(system_prompt)

        def run_structured(self, *, prompt, image_paths, schema):
            self.calls.append((prompt, image_paths, schema))
            if schema == POSTMORTEM_SCHEMA:
                return ({"parsed": {"state_assessments": [
                    {"screenshot_id": key, "state": "active_gameplay",
                     "visible_progress": key == "obs-after", "action_correlated_change": key == "obs-after",
                     "summary": "Active gameplay"} for key in ("obs-before", "obs-during", "obs-after")],
                    "problems": [], "overall_summary": "Score rises after the generated script.",
                    "strategic_memory_analysis": {"useful_discoveries": "The later screenshot and score support a gain.",
                        "redundant_or_stale_information": "No findings were included.",
                        "incorrect_observations": "None established.",
                        "useful_knowledge_retained": "Not assessable without findings.",
                        "recommended_improvements": "Include findings evidence in the request."}}}, 0.2)
            return ({"parsed": {"assessments": [{"script_id": "exp-fire-move",
                "decision": "retain",
                "observed_outcome": "Score rose from 0 to 10.",
                "retention_reason": "Combines motion and firing.",
                "transferability": "May transfer to shooters.",
                "dependencies": "Left mouse must fire.",
                "equivalent_library_script_ids": [], "confidence": "Medium"}]}}, 0.3)

        def close(self):
            pass

    client = FakeClient()
    library_before = STARTER_LIBRARY_PATH.read_bytes()
    result = run_postmortem(tmp_path, client_factory=lambda: client)

    assert result["script_consolidation"]["status"] == "complete"
    assert result["script_consolidation"]["recommendation_count"] == 1
    assert result["script_consolidation"]["assessment_count"] == 1
    assert len(client.calls) == 2
    assert client.calls[1][2]["properties"]["assessments"]
    assert len(client.calls[1][1]) == 3
    assert "Fly home" in client.calls[1][0]
    report = (tmp_path / "postmortem" / "script_consolidation.md").read_text()
    assert "exp-fire-move" in report
    assert "500" in report
    assert STARTER_LIBRARY_PATH.read_bytes() == library_before


def _verified_dispatch_events(script, *, actual_ms=100, status="completed", include_release=True):
    script_id = script["script_id"]
    invocation_id = "script-invocation-1"
    execution_id = "native-execution-1"
    step = script["steps"][0]
    events = [{"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 1.0,
        "payload": {"selected_source": "gcastarter_strategic_script", "script_id": script_id,
            "script_identity": _script_identity(script), "script_execution_id": invocation_id,
            "step_index": 0, "dispatched_ms": step["duration_ms"], "observation_id": "obs-1"}}]
    for index, event_name in enumerate(["keydown", "keyup"] if include_release else ["keydown"]):
        event_keys = list(step.get("keys", [])) if event_name == "keydown" else []
        events.append({"event_type": "input.dispatched", "elapsed_gameplay_s": 1.0 + index * .05,
            "payload": {"event": event_name, "key": step["keys"][0],
                "input_dispatch_monotonic_s": 5.0 + index * actual_ms / 1000,
                "physical_input_state": {"keys": event_keys,
                    "buttons": list(step.get("mouse_buttons", [])), "wheel": step.get("wheel", 0)},
                "script_execution_id": invocation_id, "script_step_index": 0,
                "execution_id": execution_id, "physical_dispatch_id": f"{execution_id}:{index}"}})
    events.append({"event_type": "action.execution", "elapsed_gameplay_s": 1.0 + actual_ms / 1000,
        "payload": {"execution_id": execution_id, "script_execution_id": invocation_id,
            "script_step_index": 0, "state": status, "started_at_monotonic_s": 5.0,
            "terminated_at_monotonic_s": 5.0 + actual_ms / 1000,
            "held_keys": [], "held_buttons": []}})
    return events


def test_execution_verification_uses_dispatch_edges_after_input_release(tmp_path):
    script = {"script_id": "press-release", "steps": [_step(["Space"], 100)]}
    result = collect_script_execution_evidence([{"game_id": "sample",
        "events": _verified_dispatch_events(script)}], {script["script_id"]: script}, tmp_path)
    execution = result["scripts"][0]["executions"][0]
    assert execution["verification_status"] == "completed"
    assert execution["actual_input"][0]["confirmed_physical_inputs"]["keys"] == ["Space"]
    assert {"keydown", "keyup"} <= set(execution["actual_input"][0]["dispatch_events"])


def test_consolidation_does_not_use_observation_arrival_as_dispatch_time(tmp_path):
    script = {"script_id": "missing-time", "steps": [_step(["Space"], 100)]}
    events = _verified_dispatch_events(script)
    for event in events:
        if event["event_type"] == "input.dispatched":
            event["payload"].pop("input_dispatch_monotonic_s", None)
    result = collect_script_execution_evidence([{"game_id": "sample", "events": events}],
        {script["script_id"]: script}, tmp_path)
    assert result["scripts"][0]["executions"][0]["verification_status"] == "unverified"


def test_execution_verification_rejects_duration_one_frame_over_canonical(tmp_path):
    script = {"script_id": "quantized", "steps": [_step(["Space"], 100)]}
    events = _verified_dispatch_events(script, actual_ms=150)
    result = collect_script_execution_evidence([{"game_id": "sample", "events": events}],
        {script["script_id"]: script}, tmp_path)
    assert result["scripts"][0]["executions"][0]["verification_status"] == "unverified"


def test_consolidation_sums_native_chunks_against_canonical_step_duration(tmp_path):
    script = {"script_id": "split-step", "steps": [_step(["Space"], 396)]}
    invocation = "split-invocation"
    events = []
    for index, (start_frame, end_frame) in enumerate(((0, 6), (6, 12))):
        native_id = f"native-{index}"
        events.extend([
            {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": index * .2,
             "payload": {"selected_source": "gcastarter_strategic_script",
                 "script_id": script["script_id"], "script_identity": _script_identity(script),
                 "script_execution_id": invocation, "step_index": 0, "dispatched_ms": 198,
                 "step_duration_ms": 396, "requested_inputs": {
                     "keys": ["Space"], "mouse_buttons": [], "mouse_position": None, "wheel": 0},
                 "script_step_final_chunk": index == 1}},
            {"event_type": "input.dispatched", "payload": {
                "event": "keydown", "key": "Space", "execution_id": native_id,
                "script_execution_id": invocation, "script_step_index": 0,
                "physical_dispatch_id": f"{native_id}:down",
                "input_dispatch_frame": start_frame,
                "physical_input_state": {"keys": ["Space"], "buttons": [], "wheel": 0}}},
            {"event_type": "action.execution_feedback", "payload": {
                "execution_id": native_id, "script_execution_id": invocation,
                "script_step_index": 0, "state": "completed",
                "started_frame": start_frame, "terminated_frame": end_frame,
                "frame_duration_ms": 33, "held_keys": ["Space"], "held_buttons": []}},
        ])
    result = collect_script_execution_evidence([{"game_id": "split", "events": events}],
        {script["script_id"]: script}, tmp_path)
    execution = result["scripts"][0]["executions"][0]
    assert execution["verification_status"] == "completed"
    assert execution["actual_input"][0]["actual_duration_ms"] == pytest.approx(396)


def test_consolidation_rejects_truncated_canonical_multistep_invocation(tmp_path):
    script = {"script_id": "truncated", "steps": [
        _step(["ArrowLeft"], 100), _step(["ArrowRight"], 200)]}
    events = _generated_execution_events(script, "gcastarter_cpu_script",
        [("obs-left", 0, ["ArrowLeft"])])
    result = collect_script_execution_evidence([{"game_id": "truncated", "events": events}],
        {script["script_id"]: script}, tmp_path)
    execution = result["scripts"][0]["executions"][0]
    assert execution["verification_status"] == "partial"
    assert result["scripts"][0]["executed"] is False


def test_native_failure_and_interruption_are_distinguished_from_partial_and_unverified(tmp_path):
    script = {"script_id": "states", "steps": [_step(["Space"], 100)]}
    statuses = {}
    for state in ("failed", "interrupted", "completed"):
        events = _verified_dispatch_events(script, status=state, include_release=False)
        result = collect_script_execution_evidence([{"game_id": state, "events": events}],
            {script["script_id"]: script}, tmp_path)
        statuses[state] = result["scripts"][0]["executions"][0]["verification_status"]
    assert statuses == {"failed": "failed", "interrupted": "interrupted", "completed": "completed"}


def test_consolidation_requires_exactly_one_assessment_for_every_eligible_script():
    one = {"script_id": "one", "steps": [_step(["Space"])]}
    two = {"script_id": "two", "steps": [_step(["Enter"])]}
    candidates = {"one": {"script": one, "executed": True},
                  "two": {"script": two, "executed": True}}
    assessment = {"script_id": "one", "decision": "do_not_retain", "observed_outcome": "none",
        "retention_reason": "none", "transferability": "unknown", "dependencies": "none",
        "equivalent_library_script_ids": [], "confidence": "Low"}
    with pytest.raises(ValueError, match="every eligible"):
        validate_consolidation_response({"assessments": [assessment]}, candidates, [])
    with pytest.raises(ValueError, match="every eligible"):
        validate_consolidation_response({"assessments": []}, {"one": candidates["one"]}, [])


def test_no_candidate_report_explains_missing_verification_reason():
    report = render_script_consolidation([], {}, no_candidate_reason="insufficient verification evidence")
    assert "No eligible scripts: insufficient verification evidence." in report
