import json

import pytest

from agents._gcastarter.strategic_scripts import ScriptLibrary, validate_response
from agents._gcastarter.execution_verification import (
    ScriptStepEvidenceAccumulator, verify_script_step, verify_trace_script_steps,
)
from tools._gcastarter_eval.score_evaluation import assess_score_response, summarize_score_results


def _base_response(**extra):
    return {"recommended_script_ids": [], "new_scripts": [], "findings": "",
            "objective_indicators": [], **extra}


def test_response_validator_isolates_malformed_memory_operations():
    library = ScriptLibrary(allowed_keys=set(), allow_mouse=False)
    response = _base_response(memory_updates=[{"op": "ADD", "id": "rule",
        "category": "MECHANICS", "content": "A target grants points."}])
    assert validate_response(response, library).memory_updates == response["memory_updates"]
    response["memory_updates"] = [{"op": "ADD", "id": "rule", "content": "Missing category."}]
    validated = validate_response(response, library)
    assert validated.memory_updates == []
    assert validated.rejected_memory_updates


def test_v5_response_schema_requires_fields_selected_by_runtime_profile():
    from jsonschema import Draft202012Validator
    from agents._gcastarter.strategic_scripts import strategic_response_schema

    schema = strategic_response_schema(require_episode_memory=True, require_gameplay_plan=True)
    response = _base_response()
    errors = list(Draft202012Validator(schema).iter_errors(response))
    assert {error.message for error in errors} == {
        "'memory_updates' is a required property", "'gameplay_plan' is a required property"}

    response.update(memory_updates=[], gameplay_plan="")
    assert list(Draft202012Validator(schema).iter_errors(response)) == []


def test_response_validator_preserves_presence_checks_and_isolates_malformed_memory():
    library = ScriptLibrary(allowed_keys=set(), allow_mouse=False)
    response = _base_response()
    with pytest.raises(ValueError, match="memory_updates"):
        validate_response(response, library, require_episode_memory=True,
                          require_gameplay_plan=True)

    response.update(memory_updates=[{"op": "ADD", "id": "rule", "content": "bad shape"}],
        gameplay_plan="")
    validated = validate_response(response, library, require_episode_memory=True,
        require_gameplay_plan=True)
    assert validated.memory_updates == []
    assert validated.rejected_memory_updates


def test_ignored_response_diagnostics_cap_field_names_and_report_total_count():
    library = ScriptLibrary(allowed_keys=set(), allow_mouse=False)
    response = _base_response()
    response["x" * 200] = "long name"
    for index in range(25):
        response[f"extra-{index}"] = "metadata"

    validated = validate_response(response, library)

    assert len(validated.ignored_response_fields) == 20
    assert validated.ignored_response_field_count == 26
    assert all(len(name) <= 128 for name in validated.ignored_response_fields)
    assert validated.ignored_response_fields[0].endswith("...")
    assert validated.ignored_response_fields[1:] == [f"extra-{index}" for index in range(19)]


def test_v6_measurements_are_validated_and_retained_as_supported_response_fields():
    library = ScriptLibrary(allowed_keys=set(), allow_mouse=False)
    response = _base_response(score=12.5,
        indicator_values=[{"name": "Battery", "value": 4, "max_value": 8}],
        gameplay_failures=["Battery empty"])

    validated = validate_response(response, library)

    assert validated.score == 12.5
    assert validated.indicator_values == response["indicator_values"]
    assert validated.gameplay_failures == response["gameplay_failures"]
    assert validated.ignored_response_fields == []


def test_malformed_measurements_are_isolated_without_rejecting_gameplay_response():
    library = ScriptLibrary(allowed_keys=set(), allow_mouse=False)
    response = _base_response(score=float("nan"), indicator_values=[
        {"name": "Battery", "value": 4, "max_value": 8},
        {"name": "Broken", "value": "4", "max_value": 8}],
        gameplay_failures=["Battery empty", ""])

    validated = validate_response(response, library)

    assert validated.score is None
    assert validated.indicator_values == [
        {"name": "Battery", "value": 4, "max_value": 8}]
    assert validated.gameplay_failures == ["Battery empty"]
    assert validated.ignored_response_fields == []
    assert {item["field"] for item in validated.rejected_measurement_fields} == {
        "score", "indicator_values", "gameplay_failures"}


def test_keyboard_aliases_cannot_repeat_one_physical_key():
    library = ScriptLibrary(allowed_keys={"ArrowLeft"}, allow_mouse=False)
    script = {"script_id": "duplicate", "steps": [{"keys": ["left", "ArrowLeft"],
        "mouse_buttons": [], "mouse_position": None, "wheel": 0, "duration_ms": 100}]}
    result = validate_response(_base_response(new_scripts=[script]), library)
    assert "duplicate" in result.rejected_scripts


def test_accumulator_ignores_events_without_exact_execution_and_step_correlation():
    accumulator = ScriptStepEvidenceAccumulator(script_id="move", script_execution_id="wanted",
        step_index=2, requested_inputs={"keys": ["d"], "mouse_buttons": [],
        "mouse_position": None, "wheel": 0}, requested_duration_ms=100)
    accumulator.add(dispatch_events=[{"execution_id": "wrong-native", "event": "keydown",
        "key": "d"}, {"script_execution_id": "wanted", "event": "keydown", "key": "d"},
        {"script_execution_id": "other", "script_step_index": 2, "event": "keydown", "key": "d"}])
    assert accumulator.dispatch_events == {}
    assert accumulator.record().status == "unverified"


def test_trace_verifier_requires_canonical_requested_inputs():
    events = [{"event_type": "action.execution_feedback", "payload": {
        "script_id": "move", "script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "native", "state": "completed", "started_frame": 1,
        "terminated_frame": 3, "frame_duration_ms": 50,
        "actions": [{"keys": ["d"], "duration_ms": 100}]}}]
    records = verify_trace_script_steps(events)
    assert len(records) == 1
    assert records[0].status == "unverified"
    assert records[0].requested_inputs == {}


def test_nonfinal_hold_chunk_cannot_complete_without_verified_matching_hold():
    record = verify_script_step(script_id="hold", script_execution_id="inv", step_index=0,
        requested_inputs={"keys": ["d"], "mouse_buttons": [], "mouse_position": None,
            "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "input_dispatch_frame": 1, "event": "keydown",
            "key": "a", "physical_input_state": {"keys": ["a"], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 1,
            "terminated_frame": 3, "observed_frame": 3, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50,
        final_chunk=False)
    assert record.status != "completed"


def test_offline_verification_uses_recorded_viewport_and_frame_duration_or_fails_closed():
    events = [
        {"event_type": "gcastarter.script_arbitration", "payload": {
            "script_id": "click", "script_execution_id": "inv", "step_index": 0,
            "requested_inputs": {"keys": [], "mouse_buttons": ["left"],
                "mouse_position": [0.5, 0.5], "wheel": 0}, "step_duration_ms": 100}},
        {"event_type": "input.dispatched", "payload": {"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": "native", "event": "input_state",
            "physical_input_state": {"keys": [], "buttons": ["left"], "x": 500,
                "y": 300, "wheel": 0}, "input_dispatch_frame": 1}},
        {"event_type": "action.execution_feedback", "payload": {"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": "native", "state": "completed",
            "started_frame": 1, "terminated_frame": 3, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}},
    ]
    assert verify_trace_script_steps(events)[0].status == "unverified"
    events[0]["payload"].update(viewport_width=1000, viewport_height=600,
        frame_duration_ms=50)
    assert verify_trace_script_steps(events)[0].status == "completed"


def test_failed_and_invalid_score_responses_count_as_incorrect_scenario_outcomes():
    summary = summarize_score_results([
        {"variant": "x", "status": "complete", "schema_valid": True,
         "score_correct": True, "expected_visible_score": 10},
        {"variant": "x", "status": "failed", "schema_valid": False,
         "expected_visible_score": 10},
        {"variant": "x", "status": "invalid", "schema_valid": False,
         "expected_visible_score": None},
        {"variant": "x", "status": "complete", "schema_valid": True,
         "correct_abstention": True, "expected_visible_score": None},
    ])["overall"]["x"]
    assert summary["score_correct_rate"] == 0.5
    assert summary["correct_abstention_rate"] == 0.5


@pytest.mark.parametrize("score,confidence", [(float("nan"), 0.9), (float("inf"), 0.9),
                                                (10, float("nan")), (10, float("inf"))])
def test_score_and_confidence_must_be_finite_numbers(score, confidence):
    text = json.dumps({"score": score, "confidence": confidence, "visible_text": "Score"})
    result = assess_score_response(text, {"expected_visible_score": 10,
        "expected_score_label": "Score"})
    assert not result["schema_valid"]



def test_unknown_top_level_metadata_does_not_discard_valid_actions_or_memory():
    library = ScriptLibrary(allowed_keys={"ArrowRight"}, allow_mouse=False)
    script = {"script_id": "step-right", "steps": [{"keys": ["ArrowRight"],
        "mouse_buttons": [], "mouse_position": None, "wheel": 0, "duration_ms": 200}]}
    response = _base_response(recommended_script_ids=["step-right"],
        new_scripts=[script], memory_updates=[{"op": "ADD", "id": "rule",
            "category": "MECHANICS", "content": "Every move costs battery."}],
        analysis="Use the visible route.", plan="OBJECTIVE: Move. PLAN: Right.",
        spatial_updates=[{"id": "player", "content": "uncertain"}])

    validated = validate_response(response, library)

    assert validated.recommended_script_ids == ["step-right"]
    assert [item["script_id"] for item in validated.registered_scripts] == ["step-right"]
    assert validated.memory_updates == response["memory_updates"]
    assert validated.ignored_response_fields == ["analysis", "plan", "spatial_updates"]
    assert validated.ignored_response_field_count == 3


def test_ignoring_unknown_fields_does_not_relax_required_or_action_validation():
    library = ScriptLibrary(allowed_keys={"ArrowRight"}, allow_mouse=False)
    with pytest.raises(ValueError, match="script fields"):
        validate_response({"analysis": "metadata"}, library)

    response = _base_response(recommended_script_ids=["missing-script"], analysis="metadata")
    validated = validate_response(response, library)
    assert validated.recommended_script_ids == []
    assert validated.rejected_recommendations == ["missing-script"]
    assert validated.ignored_response_fields == ["analysis"]
