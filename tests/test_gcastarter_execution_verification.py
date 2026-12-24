from agents._gcastarter.execution_verification import (
    ScriptStepEvidenceAccumulator, verify_script_step, verify_trace_script_steps)
import pytest


def _record(*, state="completed", dispatch=True, duration_ms=200):
    invocation = "inv-1"
    dispatches = ([{"script_execution_id": invocation, "script_step_index": 0,
        "execution_id": "native-1", "physical_dispatch_id": "native-1:0",
        "event": "input_state", "physical_input_state": {
            "keys": ["d"], "buttons": ["left"], "x": 640, "y": 360, "wheel": 0},
        "input_dispatch_monotonic_s": 10.0}]
        if dispatch else [])
    completions = [{"script_execution_id": invocation, "script_step_index": 0,
        "execution_id": "native-1", "state": state,
        "started_at_monotonic_s": 10.0,
        "terminated_at_monotonic_s": 10.2 if state == "completed" else 10.05,
        "frame_duration_ms": 50.0, "held_keys": [], "held_buttons": []}]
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
    assert record.actual_duration_ms == pytest.approx(200.0)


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
        completion_events=[], frame_duration_ms=50)
    assert record.status == "partial"
    assert record.actual_duration_ms is None


def test_trace_assembler_uses_the_same_record_for_arbitration_dispatch_and_completion():
    events = [
        {"event_type": "gcastarter.script_arbitration", "correlations": {
            "script_execution_id": "inv", "request_id": "req"}, "payload": {
            "script_id": "fire-right", "step_index": 0, "dispatched_ms": 200,
            "requested_inputs": {"keys": ["d"], "mouse_buttons": ["left"],
                "mouse_position": [0.5, 0.5], "wheel": 0},
            "viewport_width": 1280, "viewport_height": 720}},
        {"event_type": "input.dispatched", "correlations": {"script_execution_id": "inv",
            "execution_id": "native", "script_step_index": 0}, "payload": {
            "event": "input_state", "physical_input_state": {"keys": ["d"],
            "buttons": ["left"], "x": 640, "y": 360, "wheel": 0},
            "input_dispatch_monotonic_s": 10}},
        {"event_type": "action.execution", "correlations": {"script_execution_id": "inv",
            "execution_id": "native", "script_step_index": 0}, "payload": {
            "state": "completed", "started_at_monotonic_s": 10,
            "terminated_at_monotonic_s": 10.2, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": [],
            "actions": [{"keys": ["d"], "buttons": ["left"], "steps": [
                {"keys": ["d"], "buttons": ["left"], "mouse_position": [0.5, 0.5],
                 "duration_ms": 200}]}]}}]
    records = verify_trace_script_steps(events)
    assert len(records) == 1
    assert records[0].script_id == "fire-right"
    assert records[0].status == "completed"
    assert records[0].native_execution_ids == ("native",)


def test_press_then_release_and_simultaneous_input_are_verified_across_interval():
    invocation = "inv"
    dispatches = [
        {"script_execution_id": invocation, "script_step_index": 0,
         "execution_id": "native", "physical_dispatch_id": "press",
         "event": "mousemove", "client_x": 640, "client_y": 360,
         "input_dispatch_frame": 10,
         "physical_input_state": {"keys": ["d"], "buttons": ["right"], "wheel": 0}},
        {"script_execution_id": invocation, "script_step_index": 0,
         "execution_id": "native", "physical_dispatch_id": "release",
         "event": "input_state", "physical_input_state": {
             "keys": [], "buttons": [], "client_x": 640,
             "client_y": 360, "wheel": 0}, "input_dispatch_frame": 14},
    ]
    record = verify_script_step(script_id="combo", script_execution_id=invocation,
        step_index=0, requested_inputs={"keys": ["d"], "mouse_buttons": ["right"],
            "mouse_position": [0.5, 0.5], "wheel": 0}, requested_duration_ms=200,
        dispatch_events=dispatches, completion_events=[{
            "script_execution_id": invocation, "script_step_index": 0,
            "execution_id": "native", "state": "completed",
            "started_frame": 10, "terminated_frame": 14, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}],
        frame_duration_ms=50, viewport=(1280, 720))
    assert record.status == "completed"
    assert record.confirmed_physical_inputs["keys"] == ["d"]
    assert record.actual_duration_ms == pytest.approx(200)


def test_sequential_nonconcurrent_inputs_do_not_confirm_a_simultaneous_request():
    record = verify_script_step(script_id="combo", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["d"], "mouse_buttons": ["left"],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=200,
        dispatch_events=[
            {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
             "physical_dispatch_id": "key", "physical_input_state": {
                 "keys": ["d"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
             "physical_dispatch_id": "button", "physical_input_state": {
                 "keys": [], "buttons": ["left"], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 4, "frame_duration_ms": 50}], frame_duration_ms=50)
    assert record.status == "mismatch"


def test_native_chunks_accumulate_across_observations_and_use_runtime_frames():
    accumulator = ScriptStepEvidenceAccumulator(script_id="move", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["d"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=396,
        frame_duration_ms=1000 / 30, viewport=(1280, 720))
    for native_id, start_frame, end_frame in (("n1", 0, 6), ("n2", 6, 12)):
        accumulator.add(dispatch_events=[{"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": native_id,
            "physical_dispatch_id": f"{native_id}:key", "event": "input_state",
            "input_dispatch_frame": start_frame,
            "physical_input_state": {"keys": ["d"], "buttons": [], "wheel": 0}}],
            completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
                "execution_id": native_id, "state": "completed",
                "started_frame": start_frame, "terminated_frame": end_frame,
                "frame_duration_ms": 1000 / 30, "held_keys": ["d"], "held_buttons": []}],
                final_chunk=(native_id == "n2"))
    record = accumulator.record()
    assert record.status == "completed"
    assert record.actual_duration_ms == pytest.approx(400)
    assert record.native_execution_ids == ("n1", "n2")


def test_unexpected_additional_key_during_execution_is_mismatch():
    dispatches = [
        {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
         "physical_dispatch_id": "w", "event": "input_state",
         "input_dispatch_frame": 0,
         "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
        {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
         "physical_dispatch_id": "w-x", "event": "keydown", "key": "x",
         "input_dispatch_frame": 1,
         "physical_input_state": {"keys": ["w", "x"], "buttons": [], "wheel": 0}},
        {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
         "physical_dispatch_id": "release", "event": "input_state",
         "input_dispatch_frame": 2,
         "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
    ]
    record = verify_script_step(script_id="w-only", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=dispatches, completion_events=[{
            "script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 2, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50)

    assert record.status == "mismatch"


def test_dispatch_without_matching_native_completion_keeps_step_unverified():
    dispatches = [
        {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n1",
         "physical_dispatch_id": "n1-w", "event": "input_state",
         "input_dispatch_frame": 0,
         "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
        {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n2",
         "physical_dispatch_id": "n2-w", "event": "input_state",
         "input_dispatch_frame": 2,
         "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
    ]
    completions = [{"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "n1", "state": "completed", "started_frame": 0,
        "terminated_frame": 2, "frame_duration_ms": 50,
        "held_keys": [], "held_buttons": []}]
    record = verify_script_step(script_id="w-hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=dispatches, completion_events=completions, frame_duration_ms=50)

    assert record.status == "unverified"


@pytest.mark.parametrize(("requested_ms", "held_ms"), [(60, 50), (120, 100)])
def test_hold_duration_accepts_one_frame_quantization(requested_ms, held_ms):
    held_frames = held_ms // 50
    record = verify_script_step(script_id="quantized", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=requested_ms,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "press", "event": "keydown",
            "key": "w", "input_dispatch_frame": 10,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "n", "physical_dispatch_id": "release", "event": "keyup",
             "key": "w", "input_dispatch_frame": 10 + held_frames,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 10,
            "terminated_frame": 10 + held_frames, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50)
    assert record.status == "completed"
    assert record.actual_hold_duration_ms == pytest.approx(held_ms)


def test_hold_duration_still_rejects_more_than_one_frame_short():
    record = verify_script_step(script_id="short", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=200,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "press", "event": "keydown",
            "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "n", "physical_dispatch_id": "release", "event": "keyup",
             "key": "w", "input_dispatch_frame": 2,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 2, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50)
    assert record.status == "partial"


def test_hold_duration_uses_nearest_frame_quantization_not_one_frame_tolerance():
    record = verify_script_step(script_id="rounded-up", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=75,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "press", "event": "keydown",
            "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "n", "physical_dispatch_id": "release", "event": "keyup",
             "key": "w", "input_dispatch_frame": 1,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 1, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50)
    assert record.actual_hold_duration_ms == pytest.approx(50)
    assert record.status == "partial"


def test_225_ms_multi_chunk_hold_uses_cumulative_runtime_rounding():
    chunks = [("n1", 0, 2), ("n2", 2, 3), ("n3", 3, 4)]
    dispatches = [{"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": native_id, "physical_dispatch_id": f"{native_id}:w",
        "event": "input_state", "input_dispatch_frame": start,
        "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}}
        for native_id, start, _ in chunks]
    completions = [{"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": native_id, "state": "completed", "started_frame": start,
        "terminated_frame": end, "frame_duration_ms": 50,
        "held_keys": ["w"] if index < 2 else [], "held_buttons": []}
        for index, (native_id, start, end) in enumerate(chunks)]
    record = verify_script_step(script_id="quarter-second", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=225,
        dispatch_events=dispatches, completion_events=completions,
        frame_duration_ms=50, final_chunk=True)
    assert record.actual_duration_ms == pytest.approx(200)
    assert record.actual_hold_duration_ms == pytest.approx(200)
    assert record.status == "completed"


def test_empty_runtime_feedback_held_state_during_requested_hold_is_mismatch():
    dispatches = [{"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "n", "physical_dispatch_id": "press", "event": "keydown",
        "key": "w", "input_dispatch_frame": 0,
        "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}}]
    completions = [
        {"script_execution_id": "inv", "script_step_index": 0,
         "execution_id": "n", "state": "running", "observed_frame": 1,
         "frame_duration_ms": 50, "held_keys": [], "held_buttons": []},
        {"script_execution_id": "inv", "script_step_index": 0,
         "execution_id": "n", "state": "completed", "started_frame": 0,
         "terminated_frame": 4, "observed_frame": 4, "frame_duration_ms": 50,
         "held_keys": [], "held_buttons": []}]
    record = verify_script_step(script_id="hold-w", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=200,
        dispatch_events=dispatches, completion_events=completions,
        frame_duration_ms=50, final_chunk=True)
    assert record.status == "mismatch"


def test_requested_hold_requires_positive_physical_hold_time():
    record = verify_script_step(script_id="no-hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=0,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "press", "event": "keydown",
            "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 0, "frame_duration_ms": 50,
            "held_keys": ["w"], "held_buttons": []}], frame_duration_ms=50)
    assert record.actual_hold_duration_ms == pytest.approx(0)
    assert record.status == "partial"


def test_runtime_held_state_contradiction_is_mismatch():
    record = verify_script_step(script_id="hold-w", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "press", "event": "keydown",
            "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "n", "physical_dispatch_id": "release", "event": "keyup",
             "key": "w", "input_dispatch_frame": 2,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 2, "frame_duration_ms": 50,
            "held_keys": ["x"], "held_buttons": []}], frame_duration_ms=50)
    assert record.status == "mismatch"


def test_missing_requested_input_during_hold_interval_is_mismatch():
    record = verify_script_step(script_id="hold-w", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "press", "event": "keydown",
            "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "n", "physical_dispatch_id": "missing", "event": "input_state",
             "input_dispatch_frame": 1,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "n", "physical_dispatch_id": "release", "event": "keyup",
             "key": "w", "input_dispatch_frame": 2,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 2, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50)
    assert record.status == "mismatch"


@pytest.mark.parametrize(("actual_position", "coordinate_space"), [
    ([1, 1], "pixels"), ([0, 0], "normalized")])
def test_mouse_coordinate_space_is_explicit(actual_position, coordinate_space):
    record = verify_script_step(script_id="click", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": ["left"],
            "mouse_position": [0, 0], "mouse_coordinate_space": "normalized", "wheel": 0},
        requested_duration_ms=50, dispatch_events=[{"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": "n", "physical_dispatch_id": "click",
            "event": "input_state", "coordinate_space": coordinate_space,
            "input_dispatch_frame": 0, "physical_input_state": {
                "keys": [], "buttons": ["left"], "x": actual_position[0],
                "y": actual_position[1], "coordinate_space": coordinate_space, "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
             "physical_dispatch_id": "release", "event": "input_state",
             "coordinate_space": coordinate_space, "input_dispatch_frame": 1,
             "physical_input_state": {"keys": [], "buttons": [], "x": actual_position[0],
                 "y": actual_position[1], "coordinate_space": coordinate_space, "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 1, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50,
        viewport=(1280, 720))
    assert record.status == "completed"


def test_press_release_interval_is_sufficient_without_redundant_terminal_timestamp():
    dispatches = [
        {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
         "physical_dispatch_id": "press", "event": "keydown", "key": "w",
         "input_dispatch_frame": 10,
         "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
        {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
         "physical_dispatch_id": "release", "event": "keyup", "key": "w",
         "input_dispatch_frame": 12,
         "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
    ]
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=dispatches, completion_events=[{"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": "n", "state": "completed",
            "started_frame": 10, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50)
    assert record.status == "completed"
    assert record.actual_duration_ms == pytest.approx(100)


def test_explicit_termination_frame_equal_to_observation_frame_is_accepted():
    record = verify_script_step(script_id="idle", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "idle", "event": "input_state",
            "input_dispatch_frame": 10,
            "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 8,
            "terminated_frame": 10, "observed_frame": 10,
            "termination_timing_source": "runtime_confirmed",
            "frame_duration_ms": 50, "held_keys": [], "held_buttons": []}],
        frame_duration_ms=50)
    assert record.status == "completed"


@pytest.mark.parametrize("requested", [
    {"keys": ["w"], "mouse_buttons": [], "mouse_position": None, "wheel": 0},
    {"keys": [], "mouse_buttons": ["left"], "mouse_position": None, "wheel": 0},
])
def test_unexpected_scroll_during_hold_is_mismatch(requested):
    dispatches = [{"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "n", "physical_dispatch_id": "hold", "event": "input_state",
        "input_dispatch_frame": 0, "physical_input_state": {
            "keys": requested["keys"], "buttons": requested["mouse_buttons"], "wheel": 0}},
        {"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "n", "physical_dispatch_id": "scroll", "event": "wheel",
        "input_dispatch_frame": 1, "delta_y": -1,
        "physical_input_state": {"keys": requested["keys"],
            "buttons": requested["mouse_buttons"], "wheel": 1}},
        {"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "n", "physical_dispatch_id": "release", "event": "input_state",
        "input_dispatch_frame": 2, "physical_input_state": {
            "keys": [], "buttons": [], "wheel": 0}}]
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs=requested, requested_duration_ms=100,
        dispatch_events=dispatches, completion_events=[{"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": "n", "state": "completed",
            "started_frame": 0, "terminated_frame": 2, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50)
    assert record.status == "mismatch"


def test_unexpected_dispatch_still_requires_its_native_completion():
    record = verify_script_step(script_id="w-only", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "extra", "event": "wheel",
            "input_dispatch_frame": 0, "delta_y": -1,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 1}}],
        completion_events=[], frame_duration_ms=50)
    assert record.status == "unverified"


def test_trace_verification_does_not_replace_missing_dispatch_time_with_observation_time():
    record = verify_trace_script_steps([
        {"event_type": "gcastarter.script_arbitration", "payload": {
            "script_execution_id": "inv", "step_index": 0, "script_id": "w",
            "requested_duration_ms": 100, "requested_inputs": {"keys": ["w"],
                "mouse_buttons": [], "mouse_position": None, "wheel": 0}}},
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 1.0, "payload": {
            "script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
            "physical_dispatch_id": "w", "physical_input_state": {
                "keys": ["w"], "buttons": [], "wheel": 0}}},
        {"event_type": "action.execution", "payload": {
            "script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
            "state": "completed", "started_frame": 0, "terminated_frame": 2,
            "observed_frame": 2, "termination_timing_source": "runtime_confirmed",
            "frame_duration_ms": 50}}])
    assert record[0].status == "unverified"


def test_delayed_observation_does_not_extend_confirmed_press_release_duration():
    dispatches = [
        {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
         "physical_dispatch_id": "press", "event": "keydown", "key": "w",
         "input_dispatch_frame": 10,
         "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
        {"script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
         "physical_dispatch_id": "release", "event": "keyup", "key": "w",
         "input_dispatch_frame": 12,
         "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
    ]
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=dispatches, completion_events=[{"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": "n", "state": "completed",
            "started_frame": 10, "observed_frame": 16,
            "frame_duration_ms": 50, "held_keys": [], "held_buttons": []}],
        frame_duration_ms=50)
    assert record.status == "completed"
    assert record.actual_duration_ms == pytest.approx(100)


def test_intermediate_script_chunk_is_pending_until_canonical_step_finishes():
    record = verify_script_step(script_id="long", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=500,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "press", "event": "keydown",
            "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 4, "observed_frame": 4,
            "termination_timing_source": "runtime_program_horizon_confirmed",
            "frame_duration_ms": 50, "held_keys": ["w"], "held_buttons": []}],
        frame_duration_ms=50, final_chunk=False)
    assert record.status == "pending"
    assert record.actual_duration_ms == pytest.approx(200)


def test_quantized_full_short_step_completes_without_release_only_followup():
    record = verify_script_step(script_id="short", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=200,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "press", "event": "keydown",
            "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "release", "event": "keyup",
            "key": "w", "input_dispatch_frame": 4,
            "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 0,
            "terminated_frame": 4, "observed_frame": 4,
            "termination_timing_source": "runtime_program_horizon_confirmed",
            "frame_duration_ms": 50, "held_keys": [], "held_buttons": []}],
        frame_duration_ms=50, final_chunk=False)
    assert record.status == "completed"
    assert record.actual_duration_ms == pytest.approx(200)


def test_native_scroll_impulse_completes_without_inventing_a_duration():
    record = verify_script_step(script_id="scroll", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": [],
            "mouse_position": None, "wheel": 1}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "physical_dispatch_id": "wheel", "event": "wheel",
            "delta_y": -1, "input_dispatch_frame": 10,
            "physical_input_state": {"keys": [], "buttons": [], "wheel": 1}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "n", "state": "completed", "started_frame": 10,
            "terminated_frame": 10, "observed_frame": 14,
            "termination_timing_source": "official_scroll_action",
            "frame_duration_ms": 50, "held_keys": [], "held_buttons": []}],
        frame_duration_ms=50, final_chunk=True)
    assert record.status == "completed"
    assert record.actual_duration_ms == pytest.approx(0)


def test_scroll_with_target_position_is_still_a_discrete_impulse():
    dispatch_events = [{"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "native", "physical_dispatch_id": "wheel",
        "event": "wheel", "delta_y": -2, "client_x": 640, "client_y": 360,
        "input_dispatch_frame": 10,
        "physical_input_state": {"keys": [], "buttons": [],
            "client_x": 640, "client_y": 360, "wheel": 2}}]
    completion_events = [{"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "native", "state": "completed", "started_frame": 10,
        "terminated_frame": 10, "observed_frame": 14,
        "termination_timing_source": "official_scroll_action",
        "frame_duration_ms": 50, "held_keys": [], "held_buttons": [], "wheel": 2}]
    record = verify_script_step(script_id="scroll-target", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": [],
            "mouse_position": [0.5, 0.5], "wheel": 2}, requested_duration_ms=200,
        dispatch_events=dispatch_events, completion_events=completion_events,
        frame_duration_ms=50, viewport=(1280, 720), final_chunk=True)
    assert record.status == "completed"
    assert record.actual_duration_ms == pytest.approx(0)
    wrong_target = {**dispatch_events[0], "client_x": 500,
        "physical_input_state": {"keys": [], "buttons": [], "client_x": 500,
            "client_y": 360, "wheel": 2}}
    mismatched = verify_script_step(script_id="scroll-target", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": [],
            "mouse_position": [0.5, 0.5], "wheel": 2}, requested_duration_ms=200,
        dispatch_events=[wrong_target], completion_events=completion_events,
        frame_duration_ms=50, viewport=(1280, 720), final_chunk=True)
    assert mismatched.status == "mismatch"


def test_nonfinal_chunk_does_not_use_frame_tolerance_to_finish_remaining_step():
    record = verify_script_step(script_id="long", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=500,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "physical_dispatch_id": "down",
            "event": "keydown", "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "physical_dispatch_id": "up",
            "event": "keyup", "key": "w", "input_dispatch_frame": 9,
            "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 0,
            "terminated_frame": 9, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}],
        frame_duration_ms=50, final_chunk=False)
    assert record.status == "pending"


@pytest.mark.parametrize("final_chunk,expected", [(False, "pending"), (True, "partial")])
def test_completion_requires_requested_key_hold_duration_for_all_chunks(final_chunk, expected):
    record = verify_script_step(script_id="long-hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=500,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "physical_dispatch_id": "down",
            "event": "keydown", "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "physical_dispatch_id": "up",
            "event": "keyup", "key": "w", "input_dispatch_frame": 9,
            "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 0,
            "terminated_frame": 10, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}],
        frame_duration_ms=50, final_chunk=final_chunk)
    assert record.actual_duration_ms == pytest.approx(500)
    assert record.status == expected


def test_runtime_confirmed_start_frame_overrides_submission_frame_online_and_offline():
    from agents._gcastarter.execution_verification import verify_trace_script_steps

    request = {"keys": ["w"], "mouse_buttons": [], "mouse_position": None, "wheel": 0}
    dispatches = [
        {"script_execution_id": "inv", "script_step_index": 0,
         "execution_id": "native", "physical_dispatch_id": "down", "event": "keydown",
         "key": "w", "input_dispatch_frame": 14,
         "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
        {"script_execution_id": "inv", "script_step_index": 0,
         "execution_id": "native", "physical_dispatch_id": "up", "event": "keyup",
         "key": "w", "input_dispatch_frame": 18,
         "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
    ]
    completions = [
        {"script_execution_id": "inv", "script_step_index": 0,
         "execution_id": "native", "state": "started", "started_frame": 10,
         "start_frame_timing_source": "submission_observation",
         "started_at_monotonic_s": 9.0},
        {"script_execution_id": "inv", "script_step_index": 0,
         "execution_id": "native", "state": "completed", "started_frame": 14,
         "start_frame_confirmed": True, "start_frame_timing_source": "runtime_last_action_frame",
         "started_at_monotonic_s": 9.0, "terminated_at_monotonic_s": 10.0,
         "observed_at_monotonic_s": 10.1,
         "terminated_frame": 18, "frame_duration_ms": 50,
         "held_keys": [], "held_buttons": []},
    ]
    online = verify_script_step(script_id="timed", script_execution_id="inv",
        step_index=0, requested_inputs=request, requested_duration_ms=200,
        dispatch_events=dispatches, completion_events=completions,
        frame_duration_ms=50, final_chunk=True)
    events = [{"event_type": "gcastarter.script_arbitration", "payload": {
        "script_id": "timed", "script_execution_id": "inv", "step_index": 0,
        "step_duration_ms": 200, "requested_inputs": request,
        "script_step_final_chunk": True}}]
    events.extend({"event_type": "input.dispatched", "payload": item} for item in dispatches)
    events.extend({"event_type": "action.execution_feedback", "payload": item}
        for item in completions)
    offline = verify_trace_script_steps(events)[0].to_dict()
    assert online.status == "completed"
    assert online.actual_duration_ms == pytest.approx(200)
    assert offline["status"] == online.status
    assert offline["actual_duration_ms"] == online.actual_duration_ms


def test_adapter_evidence_has_identical_online_and_offline_verification():
    from types import SimpleNamespace
    from agents.gga_adapter import GGAAgentAdapter, _action_outcome

    invocation = "adapter-inv"
    execution = {"execution_id": "native-adapter", "tool": "sequence",
        "program_owner": "gcastarter:test", "script_execution_id": invocation,
        "script_step_index": 0, "script_id": "press-release", "started_frame": 20,
        "canonical_actions": ({"action": "gamescaling_chunk", "steps": [
            {"keys": ["w"], "buttons": [], "wheel": 0, "duration_ms": 100},
            {"keys": [], "buttons": [], "wheel": 0, "duration_ms": 0}]} ,)}
    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter._previous_execution = execution
    adapter._active_program = execution
    adapter._last_lumine_action = None
    adapter._trace = None
    adapter.harness = SimpleNamespace()
    adapter._confirm_previous(SimpleNamespace(last_action={"ok": True, "frame": 20},
        frame=22, program_left_s=0, held={"keys": [], "buttons": []}))
    outcome = _action_outcome({"ok": True, "tool": "sequence", "frame": 20}, execution,
        2.0, fps=20, frame=22, held_state={"keys": [], "buttons": []})
    requested = {"keys": ["w"], "mouse_buttons": [], "mouse_position": None, "wheel": 0}
    online = verify_script_step(script_id="press-release", script_execution_id=invocation,
        step_index=0, requested_inputs=requested, requested_duration_ms=100,
        dispatch_events=list(outcome.input_events), completion_events=list(outcome.execution_events),
        frame_duration_ms=50)
    offline_events = [{"event_type": "gcastarter.script_arbitration", "payload": {
        "script_execution_id": invocation, "step_index": 0, "script_id": "press-release",
        "step_duration_ms": 100, "requested_inputs": requested}}]
    offline_events.extend({"event_type": "input.dispatched", "payload": dict(item)}
        for item in outcome.input_events)
    offline_events.extend({"event_type": "action.execution", "payload": dict(item)}
        for item in outcome.execution_events)
    offline = verify_trace_script_steps(offline_events)[0]

    assert online.to_dict() == offline.to_dict()
    assert online.status == "completed"


def test_running_native_evidence_remains_pending_until_later_terminal_observation():
    accumulator = ScriptStepEvidenceAccumulator(script_id="move", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["d"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=198,
        frame_duration_ms=1000 / 30)
    dispatch = {"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "native", "physical_dispatch_id": "native:key",
        "input_dispatch_frame": 0,
        "physical_input_state": {"keys": ["d"], "buttons": [], "wheel": 0}}
    accumulator.add(dispatch_events=[dispatch], completion_events=[{
        "script_execution_id": "inv", "script_step_index": 0, "execution_id": "native",
        "state": "running", "started_frame": 0, "observed_frame": 3,
        "frame_duration_ms": 1000 / 30}], final_chunk=True)
    assert accumulator.record().status == "pending"
    assert accumulator.record().native_execution_pending is True
    accumulator.add(completion_events=[{"script_execution_id": "inv",
        "script_step_index": 0, "execution_id": "native", "state": "completed",
        "started_frame": 0, "terminated_frame": 6, "frame_duration_ms": 1000 / 30,
        "held_keys": ["d"], "held_buttons": []}])
    assert accumulator.record().status == "completed"
    assert accumulator.record().native_execution_pending is False


def test_trace_assembler_requires_canonical_full_script_step_durations():
    events = [{"event_type": "gcastarter.script_arbitration", "payload": {
        "script_id": "multi", "script_execution_id": "inv", "step_index": 0,
        "step_count": 2, "step_duration_ms": 200,
        "requested_inputs": {"keys": ["d"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, "script_step_final_chunk": True}},
        {"event_type": "input.dispatched", "payload": {
            "script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
            "physical_dispatch_id": "n:key", "physical_input_state": {
                "keys": ["d"], "buttons": [], "wheel": 0}}},
        {"event_type": "action.execution_feedback", "payload": {
            "script_execution_id": "inv", "script_step_index": 0, "execution_id": "n",
            "state": "completed", "started_frame": 0, "terminated_frame": 2,
            "frame_duration_ms": 50}}]
    records = verify_trace_script_steps(events)
    assert len(records) == 1
    assert records[0].requested_duration_ms == 200
    assert records[0].status == "partial"


def test_runtime_game_clock_dispatch_interval_beats_slow_completion_polling():
    invocation = "inv-click"
    dispatches = [
        {"script_execution_id": invocation, "script_step_index": 0,
         "execution_id": "native-click", "physical_dispatch_id": "press",
         "event": "mousedown", "button": "left", "client_x": 800, "client_y": 500,
         "input_dispatch_game_time_s": 0.483,
         "physical_input_state": {"keys": [], "buttons": ["left"], "x": 800,
             "y": 500, "wheel": 0}},
        {"script_execution_id": invocation, "script_step_index": 0,
         "execution_id": "native-click", "physical_dispatch_id": "release",
         "event": "mouseup", "button": "left", "input_dispatch_game_time_s": 0.533,
         "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
    ]
    record = verify_script_step(script_id="start-click", script_execution_id=invocation,
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": ["left"],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=50,
        dispatch_events=dispatches, completion_events=[{
            "script_execution_id": invocation, "script_step_index": 0,
            "execution_id": "native-click", "state": "completed",
            "terminated_game_time_s": 0.533,
            "started_at_monotonic_s": 10.0, "terminated_at_monotonic_s": 10.376,
            "observed_at_monotonic_s": 10.376, "observed_frame": 14,
                "held_keys": [], "held_buttons": [],
            "frame_duration_ms": 50}], frame_duration_ms=50, viewport=(1600, 1000))

    assert record.status == "completed"
    assert record.actual_duration_ms == pytest.approx(50)




def test_idle_action_with_unexpected_keypress_is_a_physical_mismatch():
    record = verify_script_step(script_id="wait", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "physical_dispatch_id": "w-down",
            "event": "keydown", "key": "w",
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 1,
            "terminated_frame": 3, "frame_duration_ms": 50,
            "held_keys": ["w"], "held_buttons": [], "wheel": 0}])

    assert record.status == "mismatch"


@pytest.mark.parametrize(("terminal_keys", "terminal_buttons"), [
    (["w"], []), ([], ["left"]),
])
def test_release_checks_terminal_held_state_but_ignores_intermediate_held_feedback(
        terminal_keys, terminal_buttons):
    dispatch = [{"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": native, "physical_dispatch_id": f"{native}:release",
        "event": "input_state", "input_dispatch_frame": frame,
        "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}}
        for native, frame in (("chunk-1", 0), ("chunk-2", 1))]
    common = {"script_execution_id": "inv", "script_step_index": 0,
        "started_frame": 0, "frame_duration_ms": 50}
    intermediate = {**common, "execution_id": "chunk-1", "state": "completed",
        "terminated_frame": 1,
        "held_keys": ["w"], "held_buttons": []}
    terminal_empty = {**common, "execution_id": "chunk-2", "state": "completed",
        "started_frame": 1, "terminated_frame": 2,
        "held_keys": [], "held_buttons": []}
    terminal_held = {**terminal_empty, "held_keys": terminal_keys,
        "held_buttons": terminal_buttons}

    released = verify_script_step(script_id="release", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=dispatch, completion_events=[intermediate, terminal_empty],
        frame_duration_ms=50)
    still_held = verify_script_step(script_id="release", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=dispatch, completion_events=[intermediate, terminal_held],
        frame_duration_ms=50)

    assert released.status == "completed"
    assert still_held.status == "mismatch"


def test_one_millisecond_hold_is_partial_for_a_hundred_millisecond_request():
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "physical_dispatch_id": "w-down",
            "event": "keydown", "key": "w",
            "input_dispatch_monotonic_s": 5.0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 10,
            "terminated_frame": 10, "started_at_monotonic_s": 5.0,
            "terminated_at_monotonic_s": 5.001, "frame_duration_ms": 50}])

    assert record.status == "partial"
    assert record.actual_duration_ms == pytest.approx(1)


def test_completed_action_without_execution_timing_is_unverified():
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "physical_dispatch_id": "w-down",
            "event": "keydown", "key": "w",
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed"}])

    assert record.status == "unverified"
    assert record.actual_duration_ms is None


def test_short_input_hold_inside_long_native_execution_is_partial():
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "down",
             "event": "keydown", "key": "w", "input_dispatch_game_time_s": 0.0,
             "input_dispatch_monotonic_s": 5.0,
             "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "up",
             "event": "keyup", "key": "w", "input_dispatch_game_time_s": 0.001,
             "input_dispatch_monotonic_s": 5.001,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
        ], completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 0,
            "terminated_frame": 2, "terminated_at_monotonic_s": 5.002,
            "terminated_game_time_s": 0.002, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}])

    assert record.status == "partial"


def test_key_without_release_or_terminal_held_state_is_unverified():
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "down-1",
             "event": "keydown", "key": "w", "input_dispatch_game_time_s": 0.0,
             "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "down-2",
             "event": "keydown", "key": "w", "input_dispatch_game_time_s": 0.002,
             "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
        ], completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 0,
            "terminated_frame": 2, "frame_duration_ms": 50}])

    assert record.status == "unverified"


def test_one_completed_native_chunk_without_timing_makes_whole_step_unverified():
    dispatches = []
    completions = []
    for native_id, timed in (("n1", True), ("n2", False)):
        dispatches.append({"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": native_id, "physical_dispatch_id": f"{native_id}:input",
            "event": "input_state", "physical_input_state": {
                "keys": ["w"], "buttons": [], "wheel": 0}})
        completion = {"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": native_id, "state": "completed"}
        if timed:
            completion.update(started_frame=0, terminated_frame=2,
                frame_duration_ms=50)
        completions.append(completion)
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=dispatches, completion_events=completions)

    assert record.status == "unverified"


def test_idle_with_pointer_only_completion_evidence_is_unverified():
    record = verify_script_step(script_id="idle", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[], completion_events=[{"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": "native", "state": "completed",
            "started_frame": 0, "terminated_frame": 2, "frame_duration_ms": 50,
            "pointer": {"x": 10, "y": 20}}])

    assert record.status == "unverified"


def test_mouse_click_does_not_reuse_prior_pointer_position():
    record = verify_script_step(script_id="click", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": ["left"],
            "mouse_position": [0.5, 0.5], "wheel": 0}, requested_duration_ms=50,
        dispatch_events=[
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "prior-position",
             "event": "mousemove", "client_x": 640, "client_y": 360,
             "input_dispatch_frame": 10,
             "physical_input_state": {"keys": [], "buttons": [],
                 "x": 640, "y": 360, "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "click-without-position",
             "event": "mousedown", "button": "left", "input_dispatch_frame": 11,
             "physical_input_state": {"keys": [], "buttons": ["left"], "wheel": 0}},
        ], completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 10,
            "terminated_frame": 11, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}], frame_duration_ms=50,
        viewport=(1280, 720))

    assert record.status == "mismatch"


def test_input_interval_with_mixed_clock_domain_is_unverified():
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "down",
             "event": "keydown", "key": "w", "input_dispatch_frame": 10,
             "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "up",
             "event": "keyup", "key": "w", "input_dispatch_monotonic_s": 8.1,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
        ], completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 10,
            "terminated_frame": 12, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}])

    assert record.status == "unverified"


@pytest.mark.parametrize("requested", [
    {"keys": [], "mouse_buttons": [], "mouse_position": None, "wheel": 0},
    {"keys": [], "mouse_buttons": [], "mouse_position": [0.5, 0.5], "wheel": 0},
    {"keys": [], "mouse_buttons": [], "mouse_position": None, "wheel": 1},
])
def test_non_hold_idle_pointer_and_scroll_actions_do_not_require_hold_evidence(requested):
    position = requested["mouse_position"]
    dispatch = {"script_execution_id": "inv", "script_step_index": 0,
        "execution_id": "native", "physical_dispatch_id": "input",
        "event": "wheel" if requested["wheel"] else "mousemove" if position else "input_state",
        "input_dispatch_frame": 0,
        "physical_input_state": {"keys": [], "buttons": [],
            "client_x": 640 if position else None,
            "client_y": 360 if position else None,
            "wheel": requested["wheel"]}}
    record = verify_script_step(script_id="non-hold", script_execution_id="inv",
        step_index=0, requested_inputs=requested, requested_duration_ms=100,
        dispatch_events=[dispatch], completion_events=[{
            "script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed",
            "started_frame": 0, "terminated_frame": 2, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": [], "wheel": requested["wheel"]}],
        frame_duration_ms=50, viewport=(1280, 720) if position else None)

    assert record.status == "completed"
    assert record.actual_duration_ms == pytest.approx(100)


def test_scheduled_duration_is_not_accepted_as_measured_execution_duration():
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "physical_dispatch_id": "down",
            "event": "keydown", "key": "w", "input_dispatch_frame": 0,
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed",
            "started_frame": 0, "terminated_frame": 2,
            "started_at_monotonic_s": 10.0, "terminated_at_monotonic_s": 10.1,
            "termination_timing_source": "action_start_plus_scheduled_duration",
            "frame_duration_ms": 50, "held_keys": [], "held_buttons": []}])

    assert record.status == "unverified"
    assert record.actual_duration_ms is None


def test_observation_arrival_is_not_native_termination_timing():
    records = verify_trace_script_steps([
        {"event_type": "gcastarter.script_arbitration", "payload": {
            "script_id": "idle", "script_execution_id": "inv", "step_index": 0,
            "requested_inputs": {"keys": [], "mouse_buttons": [],
                "mouse_position": None, "wheel": 0}, "step_duration_ms": 100}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 4.0,
            "payload": {"execution_id": "native", "script_execution_id": "inv",
                "script_step_index": 0, "state": "completed",
                "observed_at_monotonic_s": 20.0}},
    ])

    assert len(records) == 1
    assert records[0].status == "unverified"
    assert records[0].actual_duration_ms is None


def test_native_execution_duration_does_not_mix_monotonic_start_and_game_end():
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "physical_dispatch_id": "down",
            "event": "keydown", "key": "w",
            "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}}],
        completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed",
            "started_at_monotonic_s": 10.0, "terminated_game_time_s": 1.1,
            "held_keys": [], "held_buttons": []}])

    assert record.status == "unverified"
    assert record.actual_duration_ms is None


def test_zero_duration_hold_is_rejected_even_with_frame_tolerance():
    record = verify_script_step(script_id="hold", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": [],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=100,
        dispatch_events=[
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "down",
             "event": "keydown", "key": "w", "input_dispatch_frame": 0,
             "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "up",
             "event": "keyup", "key": "w", "input_dispatch_frame": 0,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
        ], completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed", "started_frame": 0,
            "terminated_frame": 2, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}])

    assert record.status == "partial"


def test_simultaneous_key_and_button_use_overlapping_hold_duration():
    record = verify_script_step(script_id="combo", script_execution_id="inv",
        step_index=0, requested_inputs={"keys": ["w"], "mouse_buttons": ["left"],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=130,
        dispatch_events=[
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "key-down",
             "event": "keydown", "key": "w", "input_dispatch_game_time_s": 0.0,
             "physical_input_state": {"keys": ["w"], "buttons": [], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "button-down",
             "event": "mousedown", "button": "left", "input_dispatch_game_time_s": 0.08,
             "physical_input_state": {"keys": ["w"], "buttons": ["left"], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "key-up",
             "event": "keyup", "key": "w", "input_dispatch_game_time_s": 0.1,
             "physical_input_state": {"keys": [], "buttons": ["left"], "wheel": 0}},
            {"script_execution_id": "inv", "script_step_index": 0,
             "execution_id": "native", "physical_dispatch_id": "button-up",
             "event": "mouseup", "button": "left", "input_dispatch_game_time_s": 0.18,
             "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
        ], completion_events=[{"script_execution_id": "inv", "script_step_index": 0,
            "execution_id": "native", "state": "completed",
            "terminated_game_time_s": 0.2, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": []}])

    assert record.status == "partial"
