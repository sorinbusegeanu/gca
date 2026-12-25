from __future__ import annotations

import io
import asyncio
from pathlib import Path
from types import SimpleNamespace

import pytest
from PIL import Image

from harnesses.cpu.adaptive_explorer import AdaptiveExplorer, ExplorerConfig
from tools.gga_runtime import discover_official_gga_runtime
from agents.gga_adapter import (GGAAgentAdapter, canonical_actions_to_gga,
                                observation_to_harness, _hybrid_decision_trace,
                                _build_context, _physical_input_events)
from gca.benchmark import parser as benchmark_parser
from gca.gga_benchmark import _version_execution_profile


ROOT = Path(__file__).resolve().parents[1]


def test_confirm_direct_execution_start_frame_without_active_program():
    from agents.gga_adapter import _confirm_execution_start_frame

    execution = {"program_owner": None, "submitted_frame": 12}
    _confirm_execution_start_frame(execution, {"ok": True, "frame": 13}, None)

    assert execution["started_frame"] == 13
    assert execution["start_frame_confirmed"] is True
    assert execution["start_frame_timing_source"] == "runtime_last_action_frame"


def test_replaced_direct_execution_is_not_reported_as_completed():
    from agents.gga_adapter import _action_outcome

    outcome = _action_outcome({"ok": True, "frame": 12, "replaced": True}, {
        "execution_id": "direct-replaced", "tool": "press_key",
        "canonical_action": {"action": "press_key", "key": "w", "duration_ms": 100},
        "started_frame": 12, "started_at_monotonic_s": 10.0,
        "submitted_at_monotonic_s": 10.0,
    }, 10.1, fps=20, frame=14)

    assert outcome.execution_events[0]["state"] == "interrupted"
    assert outcome.execution_events[0]["terminated_at_monotonic_s"] is None


def test_execution_timing_does_not_infer_termination_from_requested_duration():
    from agents.gga_adapter import _confirmed_execution_timing

    timing = _confirmed_execution_timing({
        "submitted_frame": 10, "submitted_at_monotonic_s": 5.0,
    }, ({"action": "press_key", "key": "w", "duration_ms": 100},),
        5.1, fps=20, frame=12)

    assert timing["expected_duration_ms"] == 100
    assert timing["started_frame"] is None
    assert timing["terminated_frame"] is None
    assert timing["started_at_monotonic_s"] is None
    assert timing["terminated_at_monotonic_s"] is None


def test_mouse_only_native_chunk_emits_physical_mousemove_dispatch():
    action = {"action": "gamescaling_chunk", "steps": [{
        "keys": [], "buttons": [], "x": 44, "y": 27, "wheel": 0,
        "duration_ms": 100}]}
    events = _physical_input_events((action,), {"execution_id": "mouse-1",
        "tool": "sequence"}, {"frame": 12}, 1.0, fps=20, frame=20)

    assert [event["event"] for event in events] == ["mousemove"]
    assert events[0]["client_x"] == 44
    assert events[0]["client_y"] == 27


def test_rejected_native_continuation_is_failed_not_completed():
    from agents.gga_adapter import _action_outcome

    outcome = _action_outcome({"ok": False, "error": "continuation rejected"}, {
        "execution_id": "native-continue", "tool": "skip",
        "continued_program": True, "program_owner": "cpu",
    }, 2.0, program_left_s=0.0, fps=20, frame=40)

    assert outcome.execution_events[0]["state"] == "failed"


def _jpeg(color: str = "black", size: tuple[int, int] = (320, 200)) -> bytes:
    buffer = io.BytesIO()
    Image.new("RGB", size, color).save(buffer, format="JPEG")
    return buffer.getvalue()


def test_official_observation_converts_with_history_timestamps_and_no_evaluator_fields(tmp_path):
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    protocol = runtime.protocol
    previous = _jpeg("red")
    current = _jpeg("green")
    obs = protocol.Observation(
        image=current,
        elapsed_s=1.2,
        info={"game_id": "unfamiliar", "description": "Move with WASD.",
              "controls": "Use WASD and the mouse.", "width": 320, "height": 200,
              "remaining_s": 9.0, "score": 999, "evaluator_state": {"secret": True}},
        frames=[(1.0, previous), (1.2, current)],
        held={"keys": ["w"], "buttons": [], "pointer": None},
        program_left_s=0.4,
        last_action={"tool": "sequence", "ok": True, "frame": 24},
        frame=24,
        history=[(0.8, previous)],
    )

    mapped = observation_to_harness(obs, runtime=runtime, episode_id="episode-a",
                                   screenshot_root=tmp_path,
                                   observation_index=3,
                                   execution_history=({"observation_index": 2},),
                                   last_execution={
                                       "tool": "sequence", "execution_id": "exec-7",
                                       "controller_id": "cpu", "candidate_id": "candidate-1",
                                       "observation_id": "episode-a:20",
                                       "submitted_at_monotonic_s": 50.25,
                                       "canonical_actions": [{"action": "set_keys", "keys": ["w"]}],
                                   })

    assert mapped.observation_id == "episode-a:24"
    assert mapped.episode_id == "episode-a"
    assert mapped.frame_number == 24
    assert mapped.observation_index == 3
    assert mapped.execution_history == ({"observation_index": 2},)
    assert mapped.program_left_s == 0.4
    assert mapped.held_state == {"keys": ["w"], "buttons": [], "pointer": None}
    assert mapped.visual_frame.original_size == (320, 200)
    assert mapped.visual_frame.timestamp_uncertain is True
    assert len(mapped.recent_observations) == 3
    assert mapped.screenshot_path.is_file()
    assert "score" not in mapped.public_info
    assert "evaluator_state" not in mapped.public_info
    assert mapped.public_info["description"] == "Move with WASD."
    assert mapped.action_outcome.input_events[0]["input_dispatch_monotonic_s"] >= 50.25
    assert mapped.action_outcome.input_events[0]["input_dispatch_timestamp_uncertain"] is False
    assert mapped.action_outcome.input_events[0]["input_dispatch_game_time_s"] == pytest.approx(1.2)
    assert mapped.action_outcome.actions == ({"action": "set_keys", "keys": ["w"]},)
    assert mapped.action_outcome.input_events[0]["execution_id"] == "exec-7"


@pytest.mark.parametrize("controls,expected_lifecycle,expected_mouse,expected_semantics", [
    ("Press any key to begin; use the arrow keys for one grid step per press; "
     "press R to play again.", {"r"}, False, "discrete"),
    ("Press Space to start; use the arrow keys to steer.", {"Space"}, False, None),
    ("Click PLAY; use WASD to move the mouse and left click to fire.", set(), True, None),
])
def test_official_context_derives_control_permissions_from_public_instructions(
        controls, expected_lifecycle, expected_mouse, expected_semantics):
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    observation = SimpleNamespace(image=_jpeg(), info={
        "game_id": "public-game", "title": "Public Game", "description": "Play the game.",
        "controls": controls, "width": 320, "height": 200,
    })
    context = _build_context(observation, episode_id="episode-controls", runtime=runtime,
        tools=[SimpleNamespace(name=name) for name in ("click", "press_key", "sequence")])
    actual = context.game.player.controls
    assert actual.lifecycle_keys == expected_lifecycle
    assert actual.allow_clicks is expected_mouse
    assert not (actual.allowed_keys & expected_lifecycle)
    if expected_semantics:
        assert set(actual.input_semantics.values()) == {expected_semantics}
        assert actual.allowed_keys == {"ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"}
        action_space = AdaptiveExplorer.build_action_space(actual,
            context.task.task_prompt, max_actions=128)
        assert all(action["action"] == "press_key" for action in action_space)
        assert {action["key"] for action in action_space} == actual.allowed_keys


def test_standard_benchmark_games_declare_detected_lifecycle_keys():
    import json

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    manifest = json.loads((ROOT / "games/benchmark/gga-practice/games.json").read_text())
    expected = {
        "asteroid_capitalist": set(),
        "blarglike": {"r"},
        "cavebots": set(),
        "off_line": {"Space"},
    }
    for game_id, expected_keys in expected.items():
        record = manifest["games"][game_id]
        observation = SimpleNamespace(image=_jpeg(), info={
            "game_id": game_id, "title": record["title"],
            "description": record.get("description", ""),
            "controls": record["controls"], "width": 1600, "height": 1000,
        })
        tools = runtime.protocol.tools(1600, 1000)
        context = _build_context(observation, episode_id=f"controls-{game_id}",
            runtime=runtime, tools=tools)
        controls = context.game.player.controls
        assert controls.lifecycle_keys == expected_keys
        assert not controls.allowed_keys.intersection(expected_keys)


def test_confirmed_official_key_input_is_a_causal_dispatch_and_execution_record():
    from agents.gga_adapter import _action_outcome
    from harnesses.lifecycle import causal_dispatched_actions

    outcome = _action_outcome(
        {"tool": "press_key", "ok": True, "frame": 24},
        {"tool": "press_key", "canonical_action": {"action": "press_key", "key": "ArrowRight"},
         "execution_id": "exec-key", "controller_id": "cpu", "candidate_id": "right",
         "candidate_trial_id": "trial-1", "observation_id": "ep:20",
         "submitted_at_monotonic_s": 50.25, "intended_effect": "move toward target",
         "component_influence": {"cpu_candidate_id": "right", "strategic_request_id": "strat-1"}},
        50.30, program_left_s=0.0)

    assert outcome is not None
    assert len(causal_dispatched_actions(SimpleNamespace(action_outcome=outcome))) == 1
    assert outcome.input_events[0]["key"] == "ArrowRight"
    assert outcome.input_events[0]["physical_dispatch_id"] == "exec-key:0:0"
    assert outcome.execution_events[0]["state"] == "completed"
    assert outcome.execution_events[0]["candidate_trial_id"] == "trial-1"
    assert outcome.execution_events[0]["pre_action_observation_id"] == "ep:20"
    assert outcome.execution_events[0]["intended_effect"] == "move toward target"
    assert outcome.execution_events[0]["component_influence"]["strategic_request_id"] == "strat-1"
    assert outcome.input_events[0]["component_influence"]["cpu_candidate_id"] == "right"


def test_accepted_wait_retains_its_source_observation_without_physical_input():
    from agents.gga_adapter import _action_outcome
    outcome = _action_outcome(
        {"tool":"wait","ok":True,"frame":25},
        {"tool":"wait","canonical_action":{"action":"wait","duration":0.2},
         "execution_id":"exec-wait","controller_id":"lumine2","observation_id":"ep:21"},
        50.4)
    assert outcome.input_events == ()
    assert outcome.execution_events[0]["pre_action_observation_id"] == "ep:21"
    assert outcome.execution_events[0]["actual_input"] is False


def test_standalone_lumine_pending_fallback_preserves_cpu_lifecycle_ownership():
    from agents.gga_adapter import GGAAgentAdapter
    runtime=discover_official_gga_runtime(project_root=ROOT).activate()
    adapter=GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter.runtime=runtime
    adapter.harness=SimpleNamespace(controller_id="lumine2",cpu_lifecycle_enabled=True,
        cpu_owner_active=True)
    adapter.config={"agent_kind":"lumine2"}
    adapter._previous_execution=None
    adapter._active_program=None
    adapter.episode_id="gga-1:asteroid_capitalist"
    obs=SimpleNamespace(info={"width":1600,"height":900},frame=8)
    tools=runtime.protocol.tools(1600,900)
    assert adapter._is_lumine2_controller()
    assert adapter._is_lumine2_cpu_controller()
    fallback=adapter._pending_cpu_fallback(obs,tools)
    assert fallback is not None and fallback.tool == "wait"
    assert fallback.params["release_inputs"] is True
    assert adapter._previous_execution["controller_id"] == "lumine2-cpu-lifecycle"


def test_lumine_history_pairs_prior_screenshot_with_confirmed_action():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime,
        harness=SimpleNamespace(controller_id="lumine2", metrics={}))
    adapter._lumine_history_frame = {"observation_index": 7, "image": _jpeg()}
    adapter._finalize_lumine_history(SimpleNamespace(
        last_action={"ok": True}, held={"keys": ["ArrowLeft"], "buttons": []},
        info={"width": 320, "height": 200}), {
            "canonical_actions": [{"action": "press_key", "key": "ArrowLeft", "duration": .2}],
            "mode": "cpu",
        })

    entry = adapter._lumine_execution_history[0]
    assert entry["observation_index"] == 7
    assert entry["image_bytes"] == _jpeg()
    from agents.lumine2 import parse_lumine_output
    _, slices = parse_lumine_output(entry["executed_action"])
    assert len(slices) == 6
    assert all(keys == ["left"] for _, keys in slices)
    adapter.close()


def test_lumine_history_prunes_acknowledged_entries_and_their_images():
    adapter = GGAAgentAdapter(runtime=discover_official_gga_runtime(project_root=ROOT).activate(),
        harness=SimpleNamespace(controller_id="lumine2", metrics={}, last_trace={
            "lumine_server_episode_id": "episode-1",
            "lumine_server_confirmed_execution_indices": [3],
            "lumine_server_acknowledged_execution_indices": [3, 5]}))
    adapter.episode_id = "episode-1"
    adapter._lumine_execution_history.extend([
        {"observation_index": index, "executed_action": "action", "image_bytes": _jpeg()}
        for index in (3, 4, 5)])

    adapter._prune_lumine_execution_history()

    assert [entry["observation_index"] for entry in adapter._lumine_execution_history] == [4]
    assert len(adapter._lumine_execution_history[0]["image_bytes"]) > 0
    adapter.close()


def test_lumine_history_encoding_failure_retains_confirmed_execution_facts(monkeypatch):
    adapter = GGAAgentAdapter(runtime=discover_official_gga_runtime(project_root=ROOT).activate(),
        harness=SimpleNamespace(controller_id="lumine2", metrics={}))
    adapter._lumine_history_frame = {"observation_index": 7, "image": _jpeg()}
    actions = [{"action": "press_key", "key": "ArrowRight"}]
    monkeypatch.setattr("agents.lumine2.encode_lumine_execution_action",
        lambda *args, **kwargs: (_ for _ in ()).throw(ValueError("bad action encoding")))

    adapter._finalize_lumine_history(SimpleNamespace(last_action={"ok": True},
        held={"keys": ["ArrowRight"], "buttons": []}, info={"width": 320, "height": 200}),
        {"canonical_actions": actions, "mode": "lumine2", "dispatched_canonical_actions": actions})

    entry = adapter._lumine_execution_history[0]
    assert entry["executed_action"] is None
    assert entry["encoding_error"]["type"] == "ValueError"
    assert entry["confirmed_execution"]["accepted"] is True
    assert entry["confirmed_execution"]["actions"] == actions
    adapter.close()


def test_decision_trace_records_lifecycle_owner_and_execution_on_all_dispatch_paths():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    harness = SimpleNamespace(controller_id="lumine2-cpu", metrics={}, last_trace={
        "lifecycle":{"state":"active"}, "execution_lifecycle_owner":"cpu-selection"})
    adapter = GGAAgentAdapter(runtime=runtime, harness=harness)
    recorded = []
    adapter._trace = SimpleNamespace(emit=lambda kind, payload, **kwargs:
        recorded.append((kind, payload, kwargs)))
    observation = SimpleNamespace(observation_id="ep:9", episode_id="ep", t=1.8,
        frame_number=9, held={"keys":["a"], "buttons":[], "pointer":None},
        image_bytes=_jpeg())
    execution = {"execution_id":"x9", "observation_id":"ep:9",
        "controller_id":"lumine2-cpu", "mode":"cpu"}
    action = SimpleNamespace(tool="press_key", params={"key":"a"})

    adapter._emit_agent_decision_event(observation, action, execution, mode="cpu",
        latency_s=.01)

    kind, payload, _kwargs = recorded[0]
    assert kind == "agent.decision"
    assert payload["execution_id"] == "x9"
    assert payload["lifecycle_state"] == "active"
    assert payload["execution_lifecycle_owner"] == "cpu-selection"
    assert payload["held_state_confirmed"] is True

    recorded.clear()
    observation.held = {"pointer": None}
    adapter._emit_agent_decision_event(observation, action, execution, mode="cpu",
        latency_s=.01)
    assert recorded[0][1]["held_state_confirmed"] is False
    adapter._trace = None
    adapter.close()


def test_confirmed_tactical_selection_is_linked_to_physical_execution():
    calls = []
    harness = SimpleNamespace(record_tactical_dispatch=calls.append)
    adapter = GGAAgentAdapter(runtime=discover_official_gga_runtime(project_root=ROOT).activate(),
        harness=harness)
    adapter._previous_execution = {
        "tool": "press_key", "execution_id": "exec-tactical", "candidate_id": "right",
        "candidate_trial_id": "trial-9", "canonical_action": {"action": "press_key", "key": "ArrowRight"},
        "tactical_selection": {"request_id": "req-1", "candidate_id": "right",
            "objective_id": "primary", "scene_id": "scene-a", "selected": True,
            "changed_cpu_decision": True},
    }
    adapter._confirm_previous(SimpleNamespace(last_action={"ok": True}, held={}))
    assert calls == [{"request_id": "req-1", "candidate_id": "right",
        "objective_id": "primary", "scene_id": "scene-a", "selected": True,
        "changed_cpu_decision": True, "execution_id": "exec-tactical",
        "trial_id": "trial-9"}]
    adapter.close()


def test_action_dispatch_handles_absent_previous_execution():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime,
        harness=SimpleNamespace(controller_id="lumine2", metrics={}))
    observation = SimpleNamespace(public_info={"width": 320, "height": 200},
        observation_id="ep:4", scene_id="ep:scene-1")
    proposal = SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace())

    action, execution = adapter._tool_action(
        [{"action": "press_key", "key": "ArrowLeft", "duration": 0.2}],
        observation=observation, proposal=proposal, mode="lumine2",
        macro_proposal=None, tools=runtime.protocol.tools(320, 200))

    assert action.tool in {"press_key", "sequence"}
    assert execution["canonical_actions"][0]["key"] == "ArrowLeft"
    adapter.close()


def test_confirmed_normalized_click_records_browser_pixel_coordinates():
    from agents.gga_adapter import _action_outcome

    outcome = _action_outcome(
        {"tool": "click", "ok": True, "frame": 24},
        {"tool": "click", "canonical_action": {"action": "click", "x": .5, "y": .25,
            "button": "left", "coordinate_space": "normalized"},
         "execution_id": "exec-click", "observation_id": "ep:20",
         "submitted_at_monotonic_s": 50.25, "viewport_width": 1280,
         "viewport_height": 720},
        50.30, frame=24)

    event = outcome.input_events[0]
    assert (event["client_x"], event["client_y"]) == (640, 180)
    assert event["coordinate_space"] == "pixels"
    assert event["action"]["coordinate_space"] == "normalized"


def test_official_dispatches_use_shared_abti_event_name(tmp_path, monkeypatch):
    from agents.gga_adapter import _action_outcome
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "dispatch-event-test")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()

    class Harness:
        metrics = {}

    class Writer:
        def __init__(self):
            self.events = []
        def emit(self, event_type, payload, **kwargs):
            self.events.append((event_type, payload, kwargs))

    adapter = GGAAgentAdapter(runtime=runtime, harness=Harness())
    adapter._trace = Writer()
    outcome = _action_outcome(
        {"tool": "press_key", "ok": True, "frame": 4},
        {"tool": "press_key", "canonical_action": {"action": "press_key", "key": "Space"},
         "execution_id": "exec", "observation_id": "ep:0", "submitted_at_monotonic_s": 2.0},
        2.1, frame=4)
    adapter._trace_observation(SimpleNamespace(action_outcome=outcome, t=.2,
        observation_id="ep:4", frame_number=4, capture_timestamp_uncertain=True), None)
    assert adapter._trace.events[0][0] == "input.dispatched"
    adapter._trace = None
    adapter.close()


def test_pending_decision_reissues_last_cpu_action_until_slow_decision_finishes(monkeypatch):
    from concurrent.futures import Future
    import agents.gga_adapter as adapter_module

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace())
    adapter.episode_id = "episode-pending"
    adapter.current_game_id = "asteroid_capitalist"
    adapter._previous_game_id = adapter.current_game_id
    adapter._previous_observation = SimpleNamespace()
    adapter._pending_future = Future()
    adapter._pending_kind = "decision"
    adapter._confirm_previous = lambda _obs: None
    monkeypatch.setattr(adapter_module, "_episode_is_new", lambda *args: False)
    adapter._previous_execution = {
        "mode": "cpu", "tool": "press_key",
        "canonical_action": {"action": "press_key", "key": "ArrowRight", "duration": .2},
        "canonical_actions": [{"action": "press_key", "key": "ArrowRight", "duration": .2}],
        "execution_id": "prior-exec", "controller_id": "hybrid-cpu-explorer-async-vlm-v3",
        "candidate_id": "cpu-right", "candidate_trial_id": "trial-right",
        "observation_id": "episode-pending:4", "submitted_at_monotonic_s": 1.0,
    }
    obs = runtime.protocol.Observation(image=_jpeg(), elapsed_s=.25,
        info={"game_id": adapter.current_game_id, "width": 320, "height": 200},
        frame=5)

    action = adapter.step(obs, runtime.protocol.tools(320, 200))

    assert action.tool == "press_key"
    assert action.meta["owner"] == "cpu"
    assert action.meta["reason"] == "decision_pending_cpu_fallback"
    assert adapter._previous_execution["mode"] == "cpu"
    assert adapter._previous_execution["candidate_id"] == "cpu-right"
    adapter._pending_future = None
    adapter.close()


def test_ppocr_failure_is_fatal_instead_of_becoming_an_empty_action(monkeypatch):
    from concurrent.futures import Future
    import time
    import agents.gga_adapter as adapter_module
    from agents._gcastarter.ppocr_service import PPOCRServiceError

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    harness = SimpleNamespace(strategic_scripts_enabled=True, last_trace={})
    adapter = GGAAgentAdapter(runtime=runtime, harness=harness)
    adapter.episode_id = "episode-ocr-failed"
    adapter.current_game_id = "asteroid_capitalist"
    adapter._previous_game_id = adapter.current_game_id
    adapter._previous_observation = SimpleNamespace()
    adapter._pending_future = Future()
    adapter._pending_future.set_exception(PPOCRServiceError("CUDA initialization failed"))
    adapter._pending_kind = "decision"
    adapter._pending_started_monotonic_s = time.monotonic()
    adapter._pending_completed_monotonic_s = time.monotonic()
    adapter._pending_observation_id = "episode-ocr-failed:1"
    adapter._confirm_previous = lambda _obs: None
    monkeypatch.setattr(adapter_module, "_episode_is_new", lambda *args: False)
    obs = runtime.protocol.Observation(image=_jpeg(), elapsed_s=.25,
        info={"game_id": adapter.current_game_id, "width": 320, "height": 200},
        frame=5)

    with pytest.raises(RuntimeError, match="GGA gameplay stopped because required PP-OCR failed"):
        adapter.step(obs, runtime.protocol.tools(320, 200))

    assert adapter._pending_future is None
    adapter.close()


def test_adapter_trace_metrics_include_final_harness_and_tactical_counters(tmp_path, monkeypatch):
    import json
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "metrics-test")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()

    class Harness:
        metrics = {"model_calls": 3, "objective_reward_measurements": [{"valid": True}],
                   "tactical": {"requests": 2, "accepted": 1},
                   "context_text_chars": [1200], "context_budget_chars": [900]}

    adapter = GGAAgentAdapter(runtime=runtime, harness=Harness())
    adapter.episode_id = "ep"
    adapter.current_game_id = "game"
    adapter._open_trace("game")
    adapter._trace_observation(SimpleNamespace(observation_id="ep:1", frame_number=1,
        t=1.0, screenshot_path="missing.jpg", capture_timestamp_uncertain=True,
        action_outcome=None), None)
    adapter._close_trace()
    metrics_path = tmp_path / "traces" / "episodes" / "metrics-test_game" / "trace_metrics.json"
    saved = json.loads(metrics_path.read_text())
    assert saved["agent_metrics"]["model_calls"] == 3
    assert saved["agent_metrics"]["tactical"]["requests"] == 2
    assert saved["agent_metrics"]["context_text_chars"] == [1200]
    assert saved["agent_metrics"]["context_budget_chars"] == [900]
    adapter.close()


def test_adapter_periodically_persists_in_progress_trace_metrics(tmp_path, monkeypatch):
    import json
    from agents.gga_adapter import GGAAgentAdapter

    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "periodic-metrics")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace(metrics={}))
    adapter.episode_id = "ep"
    adapter.current_game_id = "game"
    adapter._open_trace("game")

    adapter._trace_observation(SimpleNamespace(
        observation_id="ep:1", frame_number=1, t=5.0, screenshot_path="missing.jpg",
        capture_timestamp_uncertain=True, action_outcome=None), None)

    path = tmp_path / "traces" / "episodes" / "periodic-metrics_game" / "trace_metrics.json"
    snapshot = json.loads(path.read_text())
    assert snapshot["persistence_status"] == "in_progress"
    assert snapshot["agent_metrics"] == {}

    adapter._close_trace()
    final = json.loads(path.read_text())
    assert final["persistence_status"] == "complete"
    adapter.close()


def test_gamescaling_metric_snapshot_includes_request_and_token_counters(tmp_path, monkeypatch):
    import json
    from agents.gga_adapter import GGAAgentAdapter
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "gamescaling-metrics")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    harness = SimpleNamespace(controller_id="gamescaling", metrics={
        "model_calls": 4, "http_requests": 4, "gamescaling_inference_calls": 3,
        "gamescaling_inference_failures": 1, "gamescaling_tokens": 123,
        "gamescaling_prompt_tokens": 100, "gamescaling_completion_tokens": 23})
    adapter = GGAAgentAdapter(runtime=runtime, harness=harness)
    adapter.episode_id = "ep"
    adapter.current_game_id = "game"
    adapter._open_trace("game")
    adapter._trace_observation(SimpleNamespace(observation_id="ep:1", frame_number=1,
        t=1.0, screenshot_path="missing.jpg", capture_timestamp_uncertain=True,
        action_outcome=None), None)
    snapshot = json.loads((tmp_path / "traces" / "episodes" /
        "gamescaling-metrics_game" / "trace_metrics.json").read_text())
    assert snapshot["agent_metrics"]["agent_kind"] == "gamescaling"
    assert snapshot["agent_metrics"]["model_calls"] == 4
    assert snapshot["agent_metrics"]["gamescaling_inference_failures"] == 1
    assert snapshot["agent_metrics"]["gamescaling_tokens"] == 123
    adapter.close()


def test_sampled_action_retains_exact_post_action_screenshot(tmp_path, monkeypatch):
    from agents.gga_adapter import GGAAgentAdapter
    from harnesses.base import ActionOutcome

    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "paired-screenshots")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace(metrics={}))
    adapter.episode_id = "ep"
    adapter.current_game_id = "game"
    adapter._open_trace("game")
    trace_writer = adapter._trace
    trace_events = []
    adapter._trace = SimpleNamespace(events=trace_events,
        emit=lambda kind, payload, **kwargs: trace_events.append((kind, payload, kwargs)))

    pre = tmp_path / "pre.jpg"; pre.write_bytes(_jpeg())
    pre_obs = SimpleNamespace(screenshot_path=pre, frame_number=4, observation_id="ep:4", t=1.0)
    pre_ref = adapter._retain_pre_action_screenshot(pre_obs)
    assert pre_ref is not None
    pre_event = next(payload for kind, payload, _ in trace_events
        if kind == "evidence.screenshot_retained")
    assert pre_event["observation_id"] == "ep:4"
    assert pre_event["role"] == "pre_action"
    assert Path(adapter._trace_root / pre_ref).read_bytes() == _jpeg()
    execution = {"execution_id": "exec", "observation_id": "ep:4",
        "pre_action_screenshot_ref": pre_ref}
    post = tmp_path / "post.jpg"; post.write_bytes(_jpeg())
    post_obs = SimpleNamespace(screenshot_path=post, frame_number=5, observation_id="ep:5",
        t=1.2, capture_timestamp_uncertain=True,
        action_outcome=ActionOutcome(input_events=({"execution_id": "exec"},)))
    post_ref = adapter._selected_screenshot(post_obs, 1.2, force=True)
    adapter._trace_observation(post_obs, post_ref, paired_execution=execution)
    event = next(payload for kind, payload, _ in trace_events
        if kind == "observation.available")
    assert Path(adapter._trace_root / post_ref).read_bytes() == _jpeg()
    assert event["screenshot_role"] == "post_action"
    assert event["paired_execution_id"] == "exec"
    assert event["paired_pre_action_observation_id"] == "ep:4"
    adapter._trace = trace_writer
    adapter._close_trace(); adapter.close()


def test_adapter_records_screenshot_retention_on_observation_event(tmp_path, monkeypatch):
    from agents.gga_adapter import GGAAgentAdapter
    from tools.trace.writer import read_trace_jsonl

    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "compact-v2")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime,
        harness=SimpleNamespace(strategic_scripts_enabled=True, metrics={}))
    adapter.episode_id = "episode-v2"
    adapter.current_game_id = "game-v2"
    adapter._open_trace("game-v2")
    adapter._trace_observation(SimpleNamespace(observation_id="obs-v2", frame_number=9,
        t=1.8, screenshot_path="unused.jpg", capture_timestamp_uncertain=False,
        action_outcome=None), "screenshots/frame-9.jpg")
    trace_path = adapter._trace.path
    adapter._close_trace()
    header, events = read_trace_jsonl(trace_path)
    assert header["metadata"]["screenshot_capture"]["selection_interval_s"] == 5.0
    observation = next(event for event in events if event["event_type"] == "observation.available")
    assert observation["payload"]["screenshot"] == "screenshots/frame-9.jpg"
    assert observation["payload"]["screenshot_retention_status"] == "retained"
    assert observation["payload"]["screenshot_role"] == "observation"
    assert not any(event["event_type"] == "evidence.screenshot_retained" for event in events)
    assert adapter.close() is None


def test_official_decision_trace_preserves_structured_lifecycle_state():
    harness = SimpleNamespace(last_trace={
        "lifecycle": {"state": "active", "transition": False, "confidence": .9,
            "evidence": ["fresh gameplay HUD"]},
        "execution_lifecycle_owner": None,
        "cpu_suppressed_by_lifecycle": False,
        "selected_execution_mode": "cpu",
        "cpu_action": {"action": "press_key", "key": "ArrowRight"},
        "selected_action": {"action": "press_key", "key": "ArrowRight"},
        "selected_candidate_id": "candidate-1",
        "cpu_candidate_scores": [{"candidate_id": "candidate-1", "score": .7}],
        "current_objective": "reach the exit",
        "current_objective_id": "exit",
        "visual_signatures_recognized": ["active-hud-signature"],
        "entity_tracking": {"tracks": ["large payload omitted"]},
    })

    trace = _hybrid_decision_trace(harness)

    assert trace["lifecycle"]["state"] == "active"
    assert trace["selected_candidate_id"] == "candidate-1"
    assert trace["execution_lifecycle_owner"] is None
    observation = SimpleNamespace(observation_id="ep:4", frame_number=4, screenshot_path="frame.png")
    sourced = _hybrid_decision_trace(harness, observation, "screenshots/frame-4.png")
    assert sourced["decision_source_observation_id"] == "ep:4"
    assert sourced["source_frame_id"] == 4
    assert sourced["source_screenshot_ref"] == "screenshots/frame-4.png"
    assert sourced["lifecycle"]["state"] == "active"
    assert sourced["current_objective"] == "reach the exit"
    assert sourced["cpu_candidate_scores"][0]["candidate_id"] == "candidate-1"
    assert "entity_tracking" not in trace


def test_adapter_waits_for_episode_cleanup_before_closing_trace(tmp_path, monkeypatch):
    import asyncio
    import json

    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "cleanup-order")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()

    class Harness:
        metrics = {}

        async def finish_episode(self):
            await asyncio.sleep(1.1)
            self.trace_writer.emit("harness.cleanup_complete", {"complete": True})

    harness = Harness()
    adapter = GGAAgentAdapter(runtime=runtime, harness=harness)
    adapter.episode_id = "episode-cleanup"
    adapter.current_game_id = "off_line"
    adapter._gca_activated = True
    adapter._open_trace("off_line")
    adapter.close()

    trace_path = (tmp_path / "traces" / "episodes" /
        "cleanup-order_off_line" / "trace.jsonl")
    events = [json.loads(line) for line in trace_path.read_text().splitlines()]
    assert any(row["event_type"] == "harness.cleanup_complete" for row in events)


def test_adapter_trace_metrics_sanitize_non_finite_final_counters(tmp_path, monkeypatch):
    import json
    import math
    import agents.gga_adapter as adapter_module

    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "nonfinite-metrics")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace(metrics={}))
    adapter.episode_id = "ep"
    adapter.current_game_id = "game"
    adapter._open_trace("game")
    monkeypatch.setattr(adapter_module, "_agent_metric_snapshot",
        lambda _harness: {"spatial": {"latency_s": math.nan}})

    adapter._close_trace()

    path = tmp_path / "traces" / "episodes" / "nonfinite-metrics_game" / "trace_metrics.json"
    assert json.loads(path.read_text())["agent_metrics"]["spatial"]["latency_s"] is None
    adapter.close()


def test_adapter_trace_records_official_input_teardown(tmp_path, monkeypatch):
    import json
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "input-teardown")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace(metrics={}))
    adapter.episode_id = "ep"
    adapter.current_game_id = "game"
    adapter._previous_observation = SimpleNamespace(held={"keys": ["ArrowRight"], "buttons": ["left"]})
    adapter._executor_shutdown_verified = True
    adapter._open_trace("game")

    adapter._close_trace()

    trace = [json.loads(line) for line in (tmp_path / "traces" / "episodes" /
        "input-teardown_game" / "trace.jsonl").read_text().splitlines()]
    cleanup = next(event["payload"] for event in trace
        if event["event_type"] == "runtime.input_cleanup")
    assert cleanup["executor_shutdown_verified"] is True
    assert cleanup["held_before_teardown"] == {"keys": ["ArrowRight"], "buttons": ["left"]}
    assert {tuple((item["input_type"], item.get("key", item.get("button")), item["success"]))
        for item in cleanup["released"]} == {
            ("keyboard", "ArrowRight", True), ("mouse", "left", True)}
    adapter.close()


def test_adapter_reports_trace_initialization_failure_without_crashing_agent(tmp_path, monkeypatch, caplog):
    import logging
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace(metrics={}))
    blocker = tmp_path / "not-a-directory"
    blocker.write_text("block trace creation")
    adapter._trace_root = blocker

    with caplog.at_level(logging.ERROR, logger="agents.gga_adapter"):
        adapter._open_trace("game")

    assert adapter._trace is None
    assert adapter._trace_error is not None
    assert "NotADirectoryError" in adapter._trace_error
    assert "trace_initialization:game" in caplog.text
    adapter.close()


def test_adapter_reports_pending_future_failure_during_close(tmp_path, monkeypatch, caplog):
    import logging
    from concurrent.futures import Future

    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace(metrics={}))
    failed = Future()
    failed.set_exception(RuntimeError("pending episode fixture failure"))
    adapter._pending_future = failed
    adapter._pending_kind = "activate"

    with caplog.at_level(logging.ERROR, logger="agents.gga_adapter"):
        adapter.close()

    assert "pending_operation_shutdown" in caplog.text
    assert "pending episode fixture failure" in caplog.text


def test_async_loop_reports_task_failure_during_shutdown(caplog):
    import logging
    import threading
    from agents.gga_adapter import _AsyncLoop

    loop = _AsyncLoop()
    started = threading.Event()

    async def fails_during_cancel():
        started.set()
        try:
            await asyncio.Event().wait()
        except asyncio.CancelledError:
            raise RuntimeError("background shutdown fixture failure")

    loop.submit(fails_during_cancel())
    assert started.wait(1)
    with caplog.at_level(logging.ERROR, logger="agents.gga_adapter"):
        loop.close()
    assert "Background GCA task failed during loop shutdown" in caplog.text
    assert "background shutdown fixture failure" in caplog.text


def test_official_adapter_has_no_per_game_routing_api():
    import inspect
    from agents.gga_adapter import GGAAgentAdapter

    parameters = inspect.signature(GGAAgentAdapter).parameters
    assert "routing_mode" not in parameters
    assert "specialist_factories" not in parameters


def test_client_serializer_logs_errors_when_falling_back_to_object_dict(caplog):
    import logging
    from agents.client import CUAClient

    class BrokenSerializer:
        def model_dump(self):
            raise RuntimeError("model_dump fixture failure")

        def to_dict(self):
            raise ValueError("to_dict fixture failure")

    with caplog.at_level(logging.WARNING, logger="agents.client"):
        result = CUAClient._plain(BrokenSerializer())
    assert result == {}
    assert "trying the next representation" in caplog.text
    assert "model_dump fixture failure" in caplog.text
    assert "to_dict fixture failure" in caplog.text


def test_agent_sigterm_terminalizes_pending_requests_before_trace_flush():
    import signal
    from agents.gga_adapter import Agent

    events = []

    class Adapter:
        def terminalize_pending_inference(self):
            events.append(("terminal", None))

        def _close_trace(self, *, timeout_s):
            events.append(("flush", timeout_s))

        def close(self):
            events.append(("cleanup", None))

    agent = Agent.__new__(Agent)
    agent.adapter = Adapter()
    agent._signal_handler_installed = False
    with pytest.raises(SystemExit):
        agent._handle_sigterm(signal.SIGTERM, None)
    assert events == [("terminal", None), ("flush", 0.1), ("cleanup", None)]


def test_adapter_terminalizes_only_unfinished_inference_before_exit():
    from agents.gga_adapter import GGAAgentAdapter

    class Loop:
        def is_running(self):
            return True

        def call_soon_threadsafe(self, callback):
            callback()

    class PendingTask:
        cancelled = False
        def done(self):
            return False
        def cancel(self):
            self.cancelled = True

    class Harness:
        metrics = {"inference_events": [
            {"request_id": "done", "state": "completed"},
            {"request_id": "pending", "request_type": "minimal_coaching", "state": "scheduled"},
            {"request_id": "pending", "request_type": "minimal_coaching", "state": "submitted"},
        ]}
        _task = PendingTask()
        def __init__(self):
            self.marked = []
            self.outcomes = []
        def _mark_inference_cancelled(self, request_id, reason):
            self.marked.append((request_id, reason))
        def _record_capability_request_outcome(self, request_id, request_type, outcome, reason):
            self.outcomes.append((request_id, request_type, outcome, reason))

    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter.harness = Harness()
    adapter.loop = SimpleNamespace(loop=Loop())
    adapter.terminalize_pending_inference()

    assert [request_id for request_id, _ in adapter.harness.marked] == ["pending"]
    assert "expected episode end" in adapter.harness.marked[0][1]
    assert adapter.harness.outcomes[0][:3] == ("pending", "minimal_coaching", "cancelled")
    assert adapter.harness._task.cancelled


def test_lifecycle_observes_confirmed_official_key_dispatch(tmp_path):
    from harnesses.lifecycle import causal_dispatched_actions
    from agents.gga_adapter import _action_outcome

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    result = _action_outcome(
        {"tool": "press_key", "ok": True, "frame": 24},
        {"tool": "press_key", "canonical_action": {"action": "press_key", "key": "Space"},
         "execution_id": "exec-start", "observation_id": "ep:20",
         "submitted_at_monotonic_s": 50.25}, 50.30)
    actions = causal_dispatched_actions(SimpleNamespace(action_outcome=result))
    assert actions and actions[0]["key"] == "Space"
    assert actions[0]["dispatches"][0]["source_observation_id"] == "ep:20"


def test_adapter_returns_real_official_action_and_supports_multiple_games(tmp_path, monkeypatch):
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "adapter-test")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    protocol = runtime.protocol
    explorer = AdaptiveExplorer(ExplorerConfig(seed=7))
    adapter = GGAAgentAdapter(runtime=runtime, harness=explorer, decision_timeout_s=0.18)
    tools = protocol.tools(320, 200)

    first = protocol.Observation(_jpeg(), 0.0,
        {"game_id": "first-game", "description": "Move with arrow keys.",
         "controls": "Use arrow keys.", "width": 320, "height": 200,
         "remaining_s": 10.0, "fps": 20, "grid_frames": 4}, frame=0)
    action = adapter.step(first, tools)
    first_episode_id = adapter.episode_id
    assert isinstance(adapter, protocol.Agent)
    assert isinstance(action, protocol.Action)
    protocol.validate(action.tool, action.params, 320, 200)

    second_game = protocol.Observation(_jpeg("white"), 0.0,
        {"game_id": "second-game", "description": "Press Space.",
         "controls": "Use Space.", "width": 320, "height": 200,
         "remaining_s": 10.0, "fps": 20, "grid_frames": 4}, frame=0)
    adapter.step(second_game, tools)
    assert adapter.episode_id != first_episode_id
    assert adapter.current_game_id == "second-game"
    adapter.close()
    assert (tmp_path / "traces" / "episodes" / "adapter-test_first-game" /
            "trace_metrics.json").is_file()
    assert (tmp_path / "traces" / "episodes" / "adapter-test_second-game" /
            "trace_metrics.json").is_file()


def test_official_protocol_rejects_invalid_adapter_action():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()

    try:
        runtime.protocol.validate("click", {"x": 320, "y": 0}, 320, 200)
    except ValueError as exc:
        assert "x" in str(exc)
    else:
        raise AssertionError("official runtime accepted an out-of-viewport click")


def test_canonical_action_sequences_are_validated_by_official_runtime():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    protocol = runtime.protocol

    click = canonical_actions_to_gga(
        [{"action": "click", "x": 1.0, "y": 0.5, "coordinate_space": "normalized"}],
        runtime=runtime, width=320, height=200)
    assert click.tool == "click"
    assert click.params == {"x": 319, "y": 100}

    held = canonical_actions_to_gga(
        [{"action": "key_chunk", "steps": [
            {"keys": ["ArrowRight", "Space"], "duration": 0.4},
        ]}], runtime=runtime, width=320, height=200)
    assert held.tool == "sequence"
    assert held.params["steps"] == [
        {"keys": ["ArrowRight", "Space"], "buttons": [], "duration_ms": 400},
        {"keys": [], "buttons": [], "duration_ms": 0},
    ]
    protocol.validate(held.tool, held.params, 320, 200)


def test_gamescaling_native_six_slice_action_dispatches_without_lumine_action_type():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    action = canonical_actions_to_gga([{"action": "gamescaling_chunk", "steps": [
        {"keys": ["ArrowRight"], "buttons": [], "wheel": 0,
         "x": 160, "y": 100, "duration_ms": 200}
        for _ in range(6)]}], runtime=runtime, width=320, height=200)
    assert action.tool == "sequence"
    assert action.params["steps"][0]["keys"] == ["ArrowRight"]
    runtime.protocol.validate(action.tool, action.params, 320, 200)


def test_gcastarter_repeated_scroll_slice_is_collapsed_to_native_action_amount():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    action = canonical_actions_to_gga([{"action": "gamescaling_chunk", "steps": [
        {"keys": [], "buttons": [], "wheel": 2, "x": 160, "y": 100,
         "duration_ms": 33} for _ in range(6)], "mouse_endpoint": (160, 100)}],
        runtime=runtime, width=320, height=200)
    assert action.tool == "scroll"
    assert action.params["dy"] == -2


def test_gcastarter_history_records_confirmed_action_in_gamescaling_format():
    import io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import encode_gamescaling_execution_windows

    stream = io.BytesIO()
    Image.new("RGB", (32, 24), "black").save(stream, format="JPEG")
    action = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["ArrowRight"], "buttons": [], "duration_ms": 33, "wheel": 0}
        for _ in range(6)]}
    expected = encode_gamescaling_execution_windows([action], held_state={
        "keys": ["ArrowRight"], "buttons": [], "pointer": (13, 23)},
        accepted=True, continued=False, viewport=(32, 24))
    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter.config = {"agent_kind": "gcastarter"}
    adapter.harness = SimpleNamespace(client=SimpleNamespace())
    adapter._gamescaling_history_frame = {"observation_index": 4,
        "image_bytes": stream.getvalue()}
    adapter._gamescaling_execution_history = []
    adapter._report_runtime_failure = lambda *_args, **_kwargs: None
    obs = SimpleNamespace(last_action={"ok": True}, held={"keys": ["ArrowRight"],
        "buttons": [], "pointer": (13, 23)}, info={"width": 32, "height": 24})
    execution = {"canonical_actions": [action]}

    adapter._finalize_gamescaling_history(obs, execution)

    row = adapter._gamescaling_execution_history[-1]
    assert row["confirmed"] is True
    assert row["executed_action"] == expected[-1]


def test_qwen_mouse_button_executor_positions_cursor_before_press_slices():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    action = canonical_actions_to_gga([{"action": "gamescaling_chunk", "steps": [
        {"keys": [], "buttons": [], "x": 80, "y": 40, "wheel": 0,
         "duration_ms": 0}, *[
        {"keys": [], "buttons": ["left"], "x": 80, "y": 40, "wheel": 0,
         "duration_ms": 33} for _ in range(6)]]}],
        runtime=runtime, width=320, height=160)
    assert action.tool == "sequence"
    assert action.params["steps"][0] == {
        "keys": [], "buttons": [], "duration_ms": 0, "x": 80, "y": 40}
    assert all(step["buttons"] == ["left"] and step["duration_ms"] == 33
               for step in action.params["steps"][1:])


def test_simultaneous_behavior_keys_use_official_sequence_tool():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()

    action = canonical_actions_to_gga(
        [{"action": "press_keys", "keys": ["ArrowLeft", "ArrowUp"], "duration": .2}],
        runtime=runtime, width=320, height=200)

    assert action.tool == "sequence"
    assert action.params["steps"] == [
        {"keys": ["ArrowLeft", "ArrowUp"], "buttons": [], "duration_ms": 200},
        {"keys": [], "buttons": [], "duration_ms": 0},
    ]
    runtime.protocol.validate(action.tool, action.params, 320, 200)


def test_typed_text_is_compiled_to_official_key_sequence():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()

    typed = canonical_actions_to_gga(
        [{"action": "type", "text": "A! 2\n"}],
        runtime=runtime, width=320, height=200)

    assert typed.tool == "sequence"
    runtime.protocol.validate(typed.tool, typed.params, 320, 200)
    steps = typed.params["steps"]
    assert steps[:4] == [
        {"keys": ["a", "Shift"], "buttons": [], "duration_ms": 50},
        {"keys": ["1", "Shift"], "buttons": [], "duration_ms": 50},
        {"keys": ["Space"], "buttons": [], "duration_ms": 50},
        {"keys": ["2"], "buttons": [], "duration_ms": 50},
    ]
    assert steps[4]["keys"] == ["Enter"]
    assert steps[-1]["keys"] == []


def test_scroll_inside_program_is_rejected_instead_of_silently_dropped():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()

    with pytest.raises(ValueError, match="scroll.*cannot be represented"):
        canonical_actions_to_gga(
            [{"action": "press_key", "key": "ArrowDown", "duration": 0.1},
             {"action": "scroll", "x": 100, "y": 80, "delta_y": 100}],
            runtime=runtime, width=320, height=200)


@pytest.mark.parametrize("game_id", ("asteroid_capitalist", "blarglike", "cavebots", "off_line"))
def test_known_practice_games_initialize_the_gca_harness(game_id, tmp_path, monkeypatch):
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    activated = []

    class Harness:
        async def activate(self, context):
            activated.append(context.game_id)

    adapter = GGAAgentAdapter(runtime=runtime, harness=Harness())
    obs = runtime.protocol.Observation(
        image=_jpeg(), elapsed_s=0.0,
        info={"game_id": game_id, "description": "Play the game.", "controls": "Use arrows.",
              "width": 320, "height": 200}, frame=0)
    try:
        adapter._new_episode(obs, game_id)
        assert adapter._pending_future is not None
        adapter._pending_future.result(timeout=2)
        assert activated == [game_id]
    finally:
        adapter.close()


def test_official_agent_loader_imports_and_invokes_shared_adapter(tmp_path, monkeypatch):
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    config_path = tmp_path / "agent.json"
    config_path.write_text('{"agent_kind":"cpu-explorer","seed":67}', encoding="utf-8")
    monkeypatch.setenv("GCA_GGA_AGENT_CONFIG", str(config_path))
    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))

    worker = runtime.import_module("gga.agent_worker")
    agent = worker.load_agent(str(ROOT / "agents" / "gga_adapter.py"))
    try:
        observation = runtime.protocol.Observation(
            image=_jpeg(), elapsed_s=0.0,
            info={"game_id": "unfamiliar", "description": "Move with arrow keys.",
                  "controls": "Use arrow keys.", "width": 320, "height": 200,
                  "remaining_s": 10.0, "fps": 20, "grid_frames": 4}, frame=0)
        action = agent.step(observation, runtime.protocol.tools(320, 200))
        assert isinstance(action, runtime.protocol.Action)
        runtime.protocol.validate(action.tool, action.params, 320, 200)
    finally:
        agent.close()


def test_v9_profile_and_benchmark_default_select_the_pinned_official_runtime():
    profile = _version_execution_profile("V9")
    args = benchmark_parser().parse_args([
        "--suite", "gga-practice", "--benchmark-version", "V9", "--dry-run",
    ])

    assert profile["runtime"] == "official-kaggle-gga"
    assert profile["model"] == "gpt-6-luna"
    assert args.runtime == "official"


def test_benchmark_does_not_expose_a_game_routing_option():
    with pytest.raises(SystemExit) as error:
        benchmark_parser().parse_args(["--suite", "gga-practice", "--routing-mode", "submission"])
    assert error.value.code == 2


def test_v10_profile_enables_spatial_model_without_mutating_v9():
    v9 = _version_execution_profile("V9")
    v10 = _version_execution_profile("V10")
    assert v9["capabilities"].get("spatial_world_model") is None
    assert v10["runtime"] == v9["runtime"]
    assert v10["capabilities"]["spatial_world_model"] is True
    assert v10["hybrid_config"] == v9["hybrid_config"]


def test_v10_ab_profiles_differ_only_by_spatial_world_model():
    v10_a = _version_execution_profile("V10-A")
    v10_b = _version_execution_profile("V10-B")
    assert v10_a["capabilities"]["spatial_world_model"] is False
    assert v10_b["capabilities"]["spatial_world_model"] is True
    assert {key: value for key, value in v10_a.items()
            if key not in {"capabilities", "profile_description"}} == {
        key: value for key, value in v10_b.items()
        if key not in {"capabilities", "profile_description"}}
    assert {key: value for key, value in v10_a["capabilities"].items()
            if key != "spatial_world_model"} == {
        key: value for key, value in v10_b["capabilities"].items()
        if key != "spatial_world_model"}


def test_v10x_profiles_add_each_spatial_capability_incrementally():
    v10 = _version_execution_profile("V10")
    v101 = _version_execution_profile("V10.1")
    v102 = _version_execution_profile("V10.2")
    v103 = _version_execution_profile("V10.3")
    assert v101["capabilities"]["autonomous_object_discovery"] is True
    assert v102["capabilities"]["robust_spatial_correlation"] is True
    assert v102["capabilities"]["visual_navigation_reconstruction"] is True
    assert v102["capabilities"]["spatial_control_primitives"] is True
    # Historical V10.2 profile remains readable for prior benchmark records.
    assert v102["capabilities"]["controller_replay_validation"] is True
    assert v102["capabilities"]["controller_effectiveness_monitoring"] is True
    assert v103["capabilities"] == v102["capabilities"]
    for key in ("model", "reasoning_effort", "response_mode", "hybrid_config"):
        assert v10[key] == v101[key] == v102[key] == v103[key]
    assert v101["capabilities"].get("robust_spatial_correlation", False) is False
    assert v101["capabilities"].get("visual_navigation_reconstruction", False) is False


def test_v102_resolved_capabilities_reach_the_instantiated_hybrid_harness(monkeypatch):
    from dataclasses import fields
    import harnesses.hybrid as hybrid_module
    from agents.gga_adapter import _default_harness_factory
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _capability_mapping, _resolve_version_execution_profile
    from harnesses.capabilities import CapabilityConfig

    args = parser().parse_args(["--suite", "gga-practice", "--benchmark-version", "V10.2"])
    _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67)
    resolved = _capability_mapping(args)
    assert set(resolved) == {item.name for item in fields(CapabilityConfig)}

    class HarnessCapture:
        def __init__(self, **kwargs):
            self.kwargs = kwargs

    monkeypatch.setattr(hybrid_module, "HybridHarness", HarnessCapture)
    harness = _default_harness_factory({"agent_kind": "hybrid", "capabilities": resolved})
    assert harness.kwargs["capabilities"] == resolved
    assert all(resolved[name] for name in (
        "spatial_world_model", "autonomous_object_discovery",
        "robust_spatial_correlation", "visual_navigation_reconstruction",
        "spatial_control_primitives"))


def test_official_hybrid_factory_applies_low_effort_only_to_objective_initialization():
    from agents.gga_adapter import _default_harness_factory

    harness = _default_harness_factory({
        "agent_kind": "hybrid",
        "model_id": ".cache/model_profiles/gpt-6-luna-medium-hybrid.yaml",
        "thinking": "medium",
        "hybrid_options": {"objective_initialization_reasoning_effort": "low"},
    })

    assert harness.vlm.request_reasoning_effort("objective_understanding") == "low"
    assert harness.vlm._request_profile(None, thinking="low").request_options["effort"] == "low"
    assert harness.vlm.request_reasoning_effort("minimal_coaching") == "medium"
    assert harness.vlm._request_profile(None, thinking="medium").request_options["effort"] == "medium"


def test_adapter_does_not_route_legacy_generated_owner_to_executable_mode():
    from harnesses.actions import ActionPlan
    from harnesses.base import Decision

    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    proposal = SimpleNamespace(controller_id="generated:historical",
        decision=Decision(plan=ActionPlan([{"action": "press_key", "key": "ArrowRight"}])),
        macro_proposal=None)
    actions, mode, macro = adapter._program_for(proposal, observation=None)
    assert actions == [{"action": "press_key", "key": "ArrowRight"}]
    assert mode == "cpu"
    assert macro is None


def test_adapter_treats_codex_app_server_as_a_model_controller():
    from harnesses.actions import ActionPlan
    from harnesses.base import Decision

    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    proposal = SimpleNamespace(controller_id="codex_app_server",
        decision=Decision(plan=ActionPlan([{"action": "press_key", "key": "ArrowRight"}])),
        macro_proposal=None)
    actions, mode, macro = adapter._program_for(proposal, observation=None)
    assert actions == [{"action": "press_key", "key": "ArrowRight"}]
    assert mode == "codex_app_server"
    assert macro is None


def test_lumine_scroll_dispatch_does_not_claim_unexecuted_keyboard_or_mouse_input():
    chunk = {"action": "lumine_chunk", "steps": [
        {"keys": ["Space"], "buttons": ["left"], "x": 120, "y": 80,
         "dx": 5, "dy": 0, "wheel": 2, "duration_ms": 33},
        *[{"keys": [], "buttons": [], "x": 120, "y": 80,
           "dx": 0, "dy": 0, "wheel": 0, "duration_ms": 33} for _ in range(5)]],
        "mouse_endpoint": (120, 80)}

    events = _physical_input_events((chunk,), {"execution_id": "scroll-exec",
        "tool": "scroll", "observation_id": "ep:1"}, {"frame": 10}, 1.0,
        fps=20, frame=10)

    assert [event["event"] for event in events] == ["wheel"]
    assert events[0]["delta_y"] == -2


def test_lumine_sequence_dispatch_attributes_each_native_input_slice():
    chunk = {"action": "lumine_chunk", "steps": [
        {"keys": ["Space"], "buttons": ["left"], "x": 100, "y": 50,
         "dx": 2, "dy": 0, "wheel": 0, "duration_ms": 33},
        {"keys": ["ArrowLeft"], "buttons": [], "x": 90, "y": 50,
         "dx": -10, "dy": 0, "wheel": 0, "duration_ms": 66},
        *[{"keys": [], "buttons": [], "x": 90, "y": 50,
           "dx": 0, "dy": 0, "wheel": 0, "duration_ms": 33} for _ in range(4)]],
        "mouse_endpoint": (90, 50)}

    events = _physical_input_events((chunk,), {"execution_id": "sequence-exec",
        "tool": "sequence", "observation_id": "ep:1"}, {"frame": 10}, 1.0,
        fps=20, frame=16)

    assert [event["event"] for event in events] == [
        "keydown", "mousedown", "mousemove", "keyup", "mouseup", "keydown",
        "mousemove", "keyup"]
    assert [event.get("key") for event in events if event["event"] == "keydown"] == [
        "Space", "ArrowLeft"]


def test_physical_input_events_include_release_edges_and_script_correlation():
    chunk = {"action": "lumine_chunk", "steps": [
        {"keys": ["Space"], "buttons": [], "x": None, "y": None, "duration_ms": 100},
        {"keys": [], "buttons": [], "x": None, "y": None, "duration_ms": 0}],
        "release_at_end": False}
    execution = {"execution_id": "native-1", "tool": "sequence", "script_execution_id": "script-1",
        "script_step_index": 2}
    events = _physical_input_events((chunk,), execution, {"frame": 10}, 1.0,
        fps=20, frame=12)
    assert [event["event"] for event in events] == ["keydown", "keyup"]
    assert all(event["script_execution_id"] == "script-1" for event in events)
    assert all(event["script_step_index"] == 2 for event in events)


def test_action_outcome_keeps_native_frame_progress_across_continuation():
    from agents.gga_adapter import _action_outcome

    base = {"execution_id": "native-step", "tool": "sequence",
        "program_owner": "gcastarter:test", "script_execution_id": "script-run",
        "script_step_index": 0, "script_id": "move", "started_frame": 10,
        "submitted_at_monotonic_s": 1.0, "canonical_actions": [
            {"action": "lumine_chunk", "steps": [{"keys": ["d"], "buttons": [],
                "x": None, "y": None, "duration_ms": 198}]}]}
    active = _action_outcome({"ok": True}, base, 1.1, program_left_s=0.1,
        fps=30, frame=13, program=[{"keys": ["d"], "buttons": [], "start_frame": 10}])
    assert active.execution_events[0]["state"] == "running"
    assert active.execution_events[0]["started_frame"] == 10
    assert active.execution_events[0]["observed_frame"] == 13

    continuation = {**base, "tool": "skip", "continued_program": True}
    completed = _action_outcome({"ok": True}, continuation, 1.2,
        program_left_s=0.0, fps=30, frame=16,
        program=[{"keys": ["d"], "buttons": [], "start_frame": 10}])
    assert completed.execution_events[0]["state"] == "completed"
    assert completed.execution_events[0]["terminated_frame"] is None
    assert completed.execution_events[0]["execution_id"] == "native-step"


def test_click_termination_is_not_inferred_from_scheduled_duration():
    from agents.gga_adapter import _action_outcome

    outcome = _action_outcome({"ok": True, "frame": 10}, {
        "execution_id": "click-1", "tool": "click", "canonical_action": {
            "action": "click", "x": 20, "y": 30, "duration_ms": 50},
        "started_frame": 10, "submitted_frame": 10,
        "submitted_at_monotonic_s": 100.0,
    }, 100.2, fps=20, frame=14)

    event = outcome.execution_events[0]
    assert event["started_frame"] == 10
    assert event["terminated_frame"] is None
    assert event["observed_frame"] == 14
    assert event["terminated_at_monotonic_s"] is None
    from agents._gcastarter.execution_verification import verify_script_step
    record = verify_script_step(script_id="start-click", script_execution_id="",
        step_index=0, requested_inputs={"keys": [], "mouse_buttons": ["left"],
            "mouse_position": None, "wheel": 0}, requested_duration_ms=50,
        dispatch_events=outcome.input_events, completion_events=outcome.execution_events,
        frame_duration_ms=50, viewport=(1280, 720))
    assert record.status == "unverified"
    assert record.actual_duration_ms is None


def test_dispatched_play_click_is_completed_despite_empty_same_frame_runtime_hold_snapshot():
    from agents._gcastarter.execution_verification import verify_script_step

    invocation = "restart-click-run"
    native = "click-native"
    dispatches = [
        {"script_execution_id": invocation, "script_step_index": 0,
         "execution_id": native, "event": "mousedown", "button": "left",
         "client_x": 820, "client_y": 616, "coordinate_space": "pixels",
         "input_dispatch_frame": 2952,
         "physical_input_state": {"keys": [], "buttons": ["left"],
             "x": 820, "y": 616, "wheel": 0}},
        {"script_execution_id": invocation, "script_step_index": 0,
         "execution_id": native, "event": "mousemove", "client_x": 820,
         "client_y": 616, "coordinate_space": "pixels",
         "input_dispatch_frame": 2952,
         "physical_input_state": {"keys": [], "buttons": ["left"],
             "x": 820, "y": 616, "wheel": 0}},
        {"script_execution_id": invocation, "script_step_index": 0,
         "execution_id": native, "event": "mouseup", "button": "left",
         "input_dispatch_frame": 2953,
         "physical_input_state": {"keys": [], "buttons": [], "wheel": 0}},
    ]
    completions = [
        {"script_execution_id": invocation, "script_step_index": 0,
         "execution_id": native, "state": "running", "started_frame": 2952,
         "observed_frame": 2952, "frame_duration_ms": 50.0,
         "actual_input": True, "held_keys": [], "held_buttons": []},
        {"script_execution_id": invocation, "script_step_index": 0,
         "execution_id": native, "state": "completed", "started_frame": 2952,
         "terminated_frame": 2953, "observed_frame": 2956,
         "termination_timing_source": "runtime_program_horizon_confirmed",
         "frame_duration_ms": 50.0, "actual_input": True,
         "held_keys": [], "held_buttons": []},
    ]

    record = verify_script_step(script_id="restart-click-play",
        script_execution_id=invocation, step_index=0,
        requested_inputs={"keys": [], "mouse_buttons": ["left"],
            "mouse_position": [.5125, .616], "mouse_coordinate_space": "normalized",
            "wheel": 0}, requested_duration_ms=50,
        dispatch_events=dispatches, completion_events=completions,
        frame_duration_ms=50, viewport=(1600, 1000), final_chunk=True)

    assert record.status == "completed"
    assert record.actual_hold_duration_ms == 50


def test_running_program_does_not_use_delayed_observation_frame_as_termination():
    from types import SimpleNamespace
    from agents.gga_adapter import GGAAgentAdapter

    execution = {"execution_id": "native-running", "tool": "sequence",
        "program_owner": "gcastarter:native-running", "started_frame": 10,
        "expected_duration_s": .2, "fps": 20}
    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter._previous_execution = execution
    adapter._active_program = execution
    adapter._last_lumine_action = None
    adapter._trace = None
    adapter.harness = SimpleNamespace()

    adapter._confirm_previous(SimpleNamespace(last_action={"ok": True, "frame": 10},
        frame=16, program_left_s=.1, held={"keys": ["w"], "buttons": []}))

    assert "terminated_frame" not in execution
    assert adapter._active_program is execution


@pytest.mark.parametrize(("start_frame", "expected_end"), [(10, 12), (11, 13)])
def test_program_termination_quantizes_duration_relative_to_start_frame(start_frame, expected_end):
    from types import SimpleNamespace
    from agents.gga_adapter import GGAAgentAdapter

    execution = {"execution_id": f"native-{start_frame}", "tool": "sequence",
        "program_owner": f"cpu:native-{start_frame}", "started_frame": start_frame,
        "expected_duration_s": .075, "fps": 20, "actions": [],
        "input_event_state": {"confirmed": set(), "pending": {}}}
    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter._previous_execution = execution
    adapter._active_program = execution
    adapter._last_lumine_action = None
    adapter._trace = None
    adapter.harness = SimpleNamespace()

    adapter._confirm_previous(SimpleNamespace(last_action={"ok": True, "frame": start_frame},
        frame=expected_end + 1, program_left_s=0.0, held={"keys": [], "buttons": []}))

    assert execution["terminated_frame"] == expected_end


@pytest.mark.parametrize("start_frame", [10, 11])
def test_sequence_dispatch_offsets_quantize_relative_to_program_start(start_frame):
    from agents.gga_adapter import _physical_input_events

    action = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["w"], "buttons": [], "duration_ms": 75},
        {"keys": ["d"], "buttons": [], "duration_ms": 75},
        {"keys": [], "buttons": [], "duration_ms": 0}]}
    execution = {"execution_id": f"seq-{start_frame}", "tool": "sequence",
        "program_owner": f"cpu:seq-{start_frame}", "started_frame": start_frame,
        "fps": 20, "input_confirmation_frame": start_frame,
        "input_event_state": {"confirmed": set(), "pending": {}}}

    _physical_input_events((action,), execution, {"frame": start_frame}, 1.0,
        fps=20, frame=start_frame, program=[])

    future = list(execution["input_event_state"]["pending"].values())
    second_key_down = next(event for event in future
        if event.get("event") == "keydown" and event.get("key") == "d")
    assert second_key_down["input_dispatch_frame"] == start_frame + 2


def test_runtime_program_initialization_preserves_fps_for_terminal_timing():
    from types import SimpleNamespace
    from agents.gga_adapter import GGAAgentAdapter

    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter.runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter._active_program = None
    adapter._trace = None
    adapter.harness = SimpleNamespace(controller_id="cpu")
    observation = SimpleNamespace(public_info={"width": 96, "height": 60, "fps": 20},
        observation_id="obs-1", step_index=10, scene_id="scene")
    proposal = SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[])),
        controller_id="cpu", request_id=None, proposal_id=None, candidate_id=None,
        candidate_trial_id=None, candidate_context_key=None, release_inputs=False)
    actions = [{"action": "gamescaling_chunk", "steps": [
        {"keys": ["w"], "buttons": [], "wheel": 0, "duration_ms": 198}]}]
    _, execution = adapter._tool_action(actions, observation=observation,
        proposal=proposal, mode="cpu", macro_proposal=None,
        tools=[SimpleNamespace(name="sequence")])
    assert execution["fps"] == 20
    assert adapter._active_program["fps"] == 20
    shared_state = execution["input_event_state"]
    continuation_action, continuation = adapter._tool_action([], observation=observation,
        proposal=proposal, mode="cpu", macro_proposal=None,
        tools=[SimpleNamespace(name="sequence")])
    assert continuation["tool"] == "skip"
    assert continuation["fps"] == 20
    assert continuation["input_event_state"] is shared_state


def test_sequence_input_edges_are_emitted_only_after_their_runtime_frame():
    from agents.gga_adapter import _physical_input_events

    action = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["w"], "buttons": [], "duration_ms": 100},
        {"keys": [], "buttons": [], "duration_ms": 0}]}
    execution = {"execution_id": "native-pending", "tool": "sequence",
        "program_owner": "cpu:native-pending", "fps": 20, "started_frame": 10,
        "input_confirmation_frame": 11, "input_event_state": {"confirmed": set(),
            "pending": {}}}
    program = [{"keys": ["w"], "buttons": [], "start_frame": 10,
        "x": None, "y": None, "duration_ms": 100}]
    first = _physical_input_events((action,), execution, {"frame": 10}, 1.0,
        fps=20, frame=11, program=program)
    assert [event["event"] for event in first] == ["keydown"]
    assert execution["input_event_state"]["pending"]

    execution["input_confirmation_frame"] = 12
    second = _physical_input_events((action,), execution, {"frame": 10}, 1.1,
        fps=20, frame=12, program=program)
    assert [event["event"] for event in second] == ["keyup"]
    assert not _physical_input_events((action,), execution, {"frame": 10}, 1.2,
        fps=20, frame=12, program=program)


def test_interrupted_program_discards_unexecuted_input_edges():
    from agents.gga_adapter import GGAAgentAdapter, _physical_input_events

    future = {"event": "keyup", "physical_dispatch_id": "native:0:1",
        "input_dispatch_frame": 12, "execution_id": "native"}
    execution = {"execution_id": "native", "tool": "sequence",
        "program_owner": "cpu:native", "fps": 20, "started_frame": 10,
        "input_event_state": {"confirmed": {"native:0:0"},
            "pending": {"native:0:1": future}}}
    adapter = GGAAgentAdapter.__new__(GGAAgentAdapter)
    adapter._previous_execution = execution
    adapter._active_program = execution
    adapter._last_lumine_action = None
    adapter._trace = None
    adapter.harness = SimpleNamespace()
    adapter._confirm_previous(SimpleNamespace(last_action={"ok": True,
        "frame": 10, "replaced": True}, frame=11, program_left_s=.1,
        held={"keys": ["w"], "buttons": []}))

    emitted = _physical_input_events((), execution, {"frame": 10}, 1.0,
        fps=20, frame=11)
    assert emitted == []
    assert execution["discard_unexecuted_input_events"] is True
    assert execution["input_event_state"]["pending"] == {}


def test_canonical_sequence_is_built_once_and_runtime_slices_keep_canonical_times():
    from agents.gga_adapter import _physical_input_events

    action = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["w"], "buttons": [], "duration_ms": 100},
        {"keys": ["d"], "buttons": [], "duration_ms": 100},
        {"keys": [], "buttons": [], "duration_ms": 0}]}
    execution = {"execution_id": "seq-once", "tool": "sequence",
        "program_owner": "cpu:seq-once", "started_frame": 10, "fps": 20,
        "input_confirmation_frame": 11,
        "input_event_state": {"confirmed": set(), "pending": {}}}
    runtime_slices = [{"keys": ["w"], "buttons": [], "start_frame": 10}]
    first = _physical_input_events((action,), execution, {"frame": 10}, 1.0,
        fps=20, frame=11, program=runtime_slices)
    assert [(event["event"], event.get("key"), event["input_dispatch_frame"])
        for event in first] == [("keydown", "w", 10)]

    execution["input_confirmation_frame"] = 12
    continued = _physical_input_events((action,), execution, {"frame": 10}, 1.1,
        fps=20, frame=12, program=[{"keys": ["d"], "buttons": [], "start_frame": 12}])
    assert [(event["event"], event.get("key"), event["input_dispatch_frame"])
        for event in continued] == [("keyup", "w", 12), ("keydown", "d", 12)]
    assert not _physical_input_events((action,), execution, {"frame": 10}, 1.2,
        fps=20, frame=12, program=runtime_slices)
    assert execution["input_event_state"]["canonical_sequence_execution_id"] == "seq-once"
    assert execution["input_event_state"]["runtime_slice_correlations"]["12:0"][
        "canonical_slice_index"] == 1
