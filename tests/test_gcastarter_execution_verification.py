from agents._gcastarter.execution_verification import verify_script_step, verify_trace_script_steps
import pytest


def _record(*, state="completed", dispatch=True, duration_ms=200):
    invocation = "inv-1"
    dispatches = ([{"script_execution_id": invocation, "script_step_index": 0,
        "execution_id": "native-1", "physical_dispatch_id": "native-1:0",
        "event": "input_state", "physical_input_state": {
            "keys": ["d"], "buttons": ["left"], "x": 640, "y": 360, "wheel": 0}}]
        if dispatch else [])
    completions = [{"script_execution_id": invocation, "script_step_index": 0,
        "execution_id": "native-1", "state": state,
        "started_at_monotonic_s": 10.0,
        "terminated_at_monotonic_s": 10.199 if state == "completed" else 10.05,
        "frame_duration_ms": 50.0}]
    return verify_script_step(script_id="fire-right", script_execution_id=invocation,
        step_index=0, requested_inputs={"keys": ["d"], "mouse_buttons": ["left"],
            "mouse_position": [0.5, 0.5], "wheel": 0},
        requested_duration_ms=duration_ms, dispatch_events=dispatches,
        completion_events=completions, viewport=(1280, 720))


def test_verifier_retains_ids_inputs_and_frame_quantized_completed_duration():
    record = _record()
    assert record.status == "completed"
    assert record.confirmed
    assert record.script_id == "fire-right"
    assert record.script_execution_id == "inv-1"
    assert record.step_index == 0
    assert record.native_execution_ids == ("native-1",)
    assert record.requested_inputs["keys"] == ["d"]
    assert record.confirmed_physical_inputs["mouse_buttons"] == ["left"]
    assert record.actual_duration_ms == pytest.approx(199.0)


def test_verifier_distinguishes_failed_interrupted_partial_and_unverified():
    assert _record(state="failed").status == "failed"
    assert _record(state="interrupted").status == "interrupted"
    assert _record(duration_ms=800).status == "partial"
    assert _record(state="completed", dispatch=False).status == "unverified"


def test_verifier_marks_dispatched_step_without_native_completion_partial():
    record = verify_script_step(script_id="s", script_execution_id="inv", step_index=2,
        requested_inputs={"keys": ["a"], "mouse_buttons": [], "wheel": 0},
        requested_duration_ms=100, dispatch_events=[{"script_execution_id": "inv",
            "script_step_index": 2, "event": "keydown", "key": "a"}],
        completion_events=[])
    assert record.status == "partial"
    assert record.actual_duration_ms is None


def test_trace_assembler_uses_the_same_record_for_arbitration_dispatch_and_completion():
    events = [
        {"event_type": "gcastarter.script_arbitration", "correlations": {
            "script_execution_id": "inv", "request_id": "req"}, "payload": {
            "script_id": "fire-right", "step_index": 0, "dispatched_ms": 200}},
        {"event_type": "input.dispatched", "correlations": {"script_execution_id": "inv",
            "execution_id": "native", "script_step_index": 0}, "payload": {
            "event": "input_state", "physical_input_state": {"keys": ["d"],
            "buttons": ["left"], "x": 640, "y": 360, "wheel": 0}}},
        {"event_type": "action.execution", "correlations": {"script_execution_id": "inv",
            "execution_id": "native", "script_step_index": 0}, "payload": {
            "state": "completed", "started_at_monotonic_s": 10,
            "terminated_at_monotonic_s": 10.2, "frame_duration_ms": 50,
            "actions": [{"keys": ["d"], "buttons": ["left"], "steps": [
                {"keys": ["d"], "buttons": ["left"], "mouse_position": [0.5, 0.5],
                 "duration_ms": 200}]}]}}]
    records = verify_trace_script_steps(events)
    assert len(records) == 1
    assert records[0].script_id == "fire-right"
    assert records[0].status == "completed"
    assert records[0].native_execution_ids == ("native",)
