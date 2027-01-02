from __future__ import annotations

import io
import asyncio
import time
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


def test_context_metadata_keeps_controls_used_for_gameplay_and_lifecycle():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    observation = SimpleNamespace(image=_jpeg(), info={
        "game_id": "dual-control", "title": "Dual control",
        "description": "Use R to fire during gameplay.",
        "controls": "Use ArrowRight to move. Press R to restart. Press Space to start.",
        "width": 1600, "height": 1000,
    })
    context = _build_context(observation, episode_id="dual-control",
        runtime=runtime, tools=runtime.protocol.tools(1600, 1000))

    controls = context.game.player.controls
    assert "r" in controls.allowed_keys
    assert controls.lifecycle_keys == {"r", "Space"}
    assert "Space" not in controls.allowed_keys


def test_context_recognizes_lifecycle_controls_originating_in_public_rules():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    observation = SimpleNamespace(image=_jpeg(), info={
        "game_id": "public-rules",
        "description": "Press Space to begin.",
        "controls": "Use ArrowRight to move.",
        "width": 320, "height": 200,
    })
    context = _build_context(observation, episode_id="public-rules",
        runtime=runtime, tools=runtime.protocol.tools(320, 200))

    controls = context.game.player.controls
    assert controls.lifecycle_keys == {"Space"}
    assert controls.allowed_keys == {"ArrowRight"}
    assert not controls.allow_clicks


@pytest.mark.parametrize("controls", [
    "Click PLAY to start. Use ArrowRight to move.",
    "Click the button labelled PLAY. Use ArrowRight to move.",
    "Click OK to continue. Use ArrowRight to move.",
    "Click Restart when you lose. Use ArrowRight to move.",
    "Click Play again after dying. Use ArrowRight to move.",
    "Click the Play button on the title screen. Use ArrowRight to move.",
])
def test_v4_lifecycle_mouse_permission_reaches_dispatch_without_gameplay_mouse(controls):
    from agents._gcav4.agent import GcaV4Policy
    from agents.gga_adapter import _validate_v4_action_permissions
    from harnesses.base import HarnessObservation

    async def exercise():
        runtime = discover_official_gga_runtime(project_root=ROOT).activate()
        image = _jpeg()
        observation = SimpleNamespace(image=image, info={"game_id": "buttons",
            "controls": controls})
        context = _build_context(observation, episode_id="buttons", runtime=runtime,
            tools=runtime.protocol.tools(320, 200), separate_lifecycle_clicks=True)
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        await policy.activate(context)
        try:
            policy._tesseract_executable = None
            def observe(*args, allow_mouse, **kwargs):
                assert allow_mouse
                return SimpleNamespace(action={"buttons": ["left"],
                    "mouse_position": [.5, .5]}, state="start", owns_input=True,
                    attempt_id="play", reason="start")

            policy._start_restart.observe = observe
            decision = (await policy.decide(HarnessObservation(1, 1., image_bytes=image,
                observation_id="start"))).decision
            _validate_v4_action_permissions(decision.plan.actions, decision.provider_metadata)
            assert decision.plan.actions
            assert not policy.strategy_controls()[1]
            with pytest.raises(ValueError, match="mouse input"):
                _validate_v4_action_permissions(decision.plan.actions,
                    policy._decision(None, "ucb_exploration").decision.provider_metadata)
        finally:
            await policy.finish_episode()

    asyncio.run(exercise())


@pytest.mark.parametrize("controls", ["Click play area to move.",
    "Click start tile to select your route.", "Click to play a card."])
def test_v4_click_permission_preserves_gameplay_noun_phrases(controls):
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    observation = SimpleNamespace(image=_jpeg(), info={"game_id": "buttons",
        "controls": controls})
    context = _build_context(observation, episode_id="buttons", runtime=runtime,
        tools=runtime.protocol.tools(320, 200), separate_lifecycle_clicks=True)
    assert context.game.player.controls.allow_clicks
    assert context.game.player.controls.allow_lifecycle_clicks is None


def test_pending_v4_decision_does_not_replay_lifecycle_click():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace())
    try:
        adapter._previous_execution = {"mode": "cpu", "action_purpose": "lifecycle",
            "canonical_action": {"action": "click", "x": 120, "y": 100, "button": "left"},
            "provider_metadata": {"action_purpose": "lifecycle",
                "gcav4_control_permissions": {"allow_mouse": True, "mouse_buttons": ["left"]}}}
        observation = SimpleNamespace(frame=8, info={"width": 320, "height": 200})
        assert adapter._pending_cpu_fallback(observation, runtime.protocol.tools(320, 200)) is None
    finally:
        adapter.close()


def test_v4_final_dispatch_rejects_lifecycle_only_key_for_gameplay():
    from types import SimpleNamespace

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace())
    decision = SimpleNamespace(
        plan=SimpleNamespace(actions=[{"action": "press_key", "key": "Space"}]),
        provider_metadata={"action_purpose": "gameplay",
            "gcav4_control_permissions": {"gameplay_keys": ["ArrowRight"],
                "lifecycle_keys": ["Space"], "allow_mouse": False}})
    proposal = SimpleNamespace(decision=decision, controller_id="gamescaling")
    observation = SimpleNamespace(observation_id="ep:4", scene_id="ep:0",
        public_info={"width": 320, "height": 200})

    with pytest.raises(ValueError, match="not permitted for gameplay"):
        adapter._tool_action([{"action": "press_key", "key": "Space"}],
            observation=observation, proposal=proposal, mode="gamescaling",
            macro_proposal=None, tools=runtime.protocol.tools(320, 200))
    adapter.close()


def test_v4_dispatch_enforces_configured_mouse_buttons():
    from agents._gcav4.agent import GcaV4Policy
    from agents.gga_adapter import _validate_v4_action_permissions

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allow_clicks=True, mouse_buttons={"left"})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(
            player=SimpleNamespace(controls=controls))))
        try:
            metadata = policy._decision(None, "ucb_exploration").decision.provider_metadata
            _validate_v4_action_permissions([{"action": "click", "button": "left"}], metadata)
            with pytest.raises(ValueError, match="mouse controls"):
                _validate_v4_action_permissions([{"action": "click", "button": "right"}], metadata)
        finally:
            await policy.finish_episode()

    asyncio.run(exercise())


def test_v4_final_dispatch_allows_lifecycle_key_and_rejects_unpermitted_mouse():
    from types import SimpleNamespace

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace())
    observation = SimpleNamespace(observation_id="ep:4", scene_id="ep:0",
        public_info={"width": 320, "height": 200})
    permissions = {"gameplay_keys": ["ArrowRight"], "lifecycle_keys": ["Space"],
        "allow_mouse": False}
    decision = SimpleNamespace(plan=SimpleNamespace(actions=[]),
        provider_metadata={"action_purpose": "lifecycle",
            "gcav4_control_permissions": permissions})
    proposal = SimpleNamespace(decision=decision, controller_id="gamescaling")
    action, _execution = adapter._tool_action(
        [{"action": "press_key", "key": "Space", "duration": .1}],
        observation=observation, proposal=proposal, mode="gamescaling",
        macro_proposal=None, tools=runtime.protocol.tools(320, 200))
    assert action.tool == "press_key"

    decision.provider_metadata["action_purpose"] = "gameplay"
    with pytest.raises(ValueError, match="mouse input is not permitted"):
        adapter._tool_action([{"action": "click", "x": 40, "y": 40,
                "button": "left", "duration": .1}],
            observation=observation, proposal=proposal, mode="gamescaling",
            macro_proposal=None, tools=runtime.protocol.tools(320, 200))
    adapter.close()


def test_confirmed_official_key_input_is_a_causal_dispatch_and_execution_record():
    from agents.gga_adapter import _action_outcome
    from harnesses.lifecycle import causal_dispatched_actions

    outcome = _action_outcome(
        {"tool": "press_key", "ok": True, "frame": 24},
        {"tool": "press_key", "canonical_action": {"action": "press_key", "key": "ArrowRight"},
         "execution_id": "exec-key", "gca_action_id": "policy-key",
         "controller_id": "cpu", "candidate_id": "right",
         "candidate_trial_id": "trial-1", "observation_id": "ep:20",
         "action_purpose": "lifecycle", "lifecycle_state": "restart",
         "submitted_at_monotonic_s": 50.25, "intended_effect": "move toward target",
         "component_influence": {"cpu_candidate_id": "right", "strategic_request_id": "strat-1"}},
        50.30, program_left_s=0.0)

    assert outcome is not None
    assert len(causal_dispatched_actions(SimpleNamespace(action_outcome=outcome))) == 1
    assert outcome.input_events[0]["key"] == "ArrowRight"
    assert outcome.input_events[0]["physical_dispatch_id"] == "exec-key:0:0"
    assert outcome.input_events[0]["gca_action_id"] == "policy-key"
    assert outcome.input_events[0]["source_observation_id"] == "ep:20"
    assert outcome.execution_events[0]["state"] == "completed"
    assert outcome.execution_events[0]["gca_action_id"] == "policy-key"
    assert outcome.execution_events[0]["candidate_trial_id"] == "trial-1"
    assert outcome.execution_events[0]["pre_action_observation_id"] == "ep:20"
    assert outcome.input_events[0]["action_purpose"] == "lifecycle"
    assert outcome.input_events[0]["lifecycle_state"] == "restart"
    assert outcome.execution_events[0]["action_purpose"] == "lifecycle"
    assert outcome.execution_events[0]["lifecycle_state"] == "restart"
    assert outcome.execution_events[0]["intended_effect"] == "move toward target"
    assert outcome.execution_events[0]["component_influence"]["strategic_request_id"] == "strat-1"
    assert outcome.input_events[0]["component_influence"]["cpu_candidate_id"] == "right"


def test_accepted_wait_retains_its_source_observation_without_physical_input():
    from agents.gga_adapter import _action_outcome
    outcome = _action_outcome(
        {"tool":"wait","ok":True,"frame":25},
        {"tool":"wait","canonical_action":{"action":"wait","duration":0.2},
         "execution_id":"exec-wait","controller_id":"lumine2","observation_id":"ep:21",
         "action_purpose":"lifecycle","lifecycle_state":"restart"},
        50.4)
    assert outcome.input_events == ()
    assert outcome.execution_events[0]["pre_action_observation_id"] == "ep:21"
    assert outcome.execution_events[0]["actual_input"] is False
    assert outcome.execution_events[0]["action_purpose"] == "lifecycle"
    assert outcome.execution_events[0]["lifecycle_state"] == "restart"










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


def test_v4_lifecycle_state_and_action_purpose_are_copied_to_decision_trace():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    harness = SimpleNamespace(controller_id="gamescaling", metrics={},
        last_trace={"gcav4_lifecycle_state": "restart"})
    adapter = GGAAgentAdapter(runtime=runtime, harness=harness)
    recorded = []
    adapter._trace = SimpleNamespace(emit=lambda kind, payload, **kwargs:
        recorded.append((kind, payload, kwargs)))
    observation = SimpleNamespace(observation_id="ep:10", episode_id="ep", t=2.0,
        frame_number=10, held={}, image_bytes=_jpeg())
    execution = {"execution_id": "life-10", "observation_id": "ep:10",
        "controller_id": "gamescaling", "mode": "gamescaling",
        "action_purpose": "lifecycle", "lifecycle_state": "restart"}
    action = SimpleNamespace(tool="press_key", params={"key": "Space"})

    adapter._emit_agent_decision_event(observation, action, execution, mode="gamescaling",
        latency_s=.01, decision=SimpleNamespace(provider_metadata={
            "action_purpose": "lifecycle", "lifecycle_state": "restart"}))

    payload = recorded[0][1]
    assert payload["lifecycle_state"] == "restart"
    assert payload["action_purpose"] == "lifecycle"
    adapter._trace = None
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


def test_noop_while_single_action_is_running_preserves_execution_identity():
    from agents.gga_adapter import _action_outcome

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime,
        harness=SimpleNamespace(controller_id="gamescaling", metrics={}))
    adapter._previous_execution = {
        "tool": "drag", "canonical_action": {"action": "click", "x": 40,
            "y": 40, "button": "left", "duration": .2},
        "canonical_actions": [{"action": "click", "x": 40, "y": 40,
            "button": "left", "duration": .2}],
        "execution_id": "adapter-click", "gca_action_id": "gca-click",
        "controller_id": "gamescaling", "observation_id": "episode:10",
    }
    observation = SimpleNamespace(public_info={"width": 320, "height": 200},
        observation_id="episode:14", scene_id="episode:0",
        last_action={"ok": True}, frame=14,
        action_outcome=SimpleNamespace(execution_events=({
            "execution_id": "adapter-click", "gca_action_id": "gca-click",
            "pre_action_observation_id": "episode:10", "state": "running",
            "actual_input": True,
        },)))
    proposal = SimpleNamespace(controller_id="gamescaling", decision=SimpleNamespace())
    adapter._confirm_previous(SimpleNamespace(last_action={"ok": True}, frame=14),
        action_outcome=observation.action_outcome)

    action, execution = adapter._tool_action([], observation=observation,
        proposal=proposal, mode="gamescaling", macro_proposal=None,
        tools=runtime.protocol.tools(320, 200))

    assert action.tool == "skip"
    assert execution["execution_id"] == "adapter-click"
    assert execution["gca_action_id"] == "gca-click"
    assert execution["observation_id"] == "episode:10"
    assert execution["continued_program"] is True
    adapter._previous_execution = execution
    terminal = _action_outcome({"ok": True, "frame": 20}, execution, 1.5,
        program_left_s=0, fps=20, frame=20)
    assert terminal.program_status == "completed"
    assert terminal.execution_events[0]["gca_action_id"] == "gca-click"
    assert terminal.execution_events[0]["pre_action_observation_id"] == "episode:10"
    adapter._confirm_previous(SimpleNamespace(last_action={"ok": True}, frame=20),
        action_outcome=terminal)
    assert adapter._previous_execution["gca_action_id"] == "gca-click"
    adapter.close()


def test_terminal_execution_identity_survives_while_strategic_decision_is_pending():
    from concurrent.futures import Future
    from agents.gga_adapter import _action_outcome

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime,
        harness=SimpleNamespace(controller_id="gamescaling", metrics={}))
    execution = {
        "tool": "drag", "canonical_action": {"action": "click", "x": 80,
            "y": 60, "button": "left", "duration": .2},
        "canonical_actions": [{"action": "click", "x": 80, "y": 60,
            "button": "left", "duration": .2}],
        "execution_id": "adapter-late-click", "gca_action_id": "gca-late-click",
        "controller_id": "gamescaling", "observation_id": "episode:20",
    }
    adapter._previous_execution = execution
    pending = Future()
    adapter._pending_future = pending
    terminal = _action_outcome({"ok": True, "frame": 30}, execution, 1.5,
        program_left_s=0, fps=20, frame=30)

    adapter._confirm_previous(SimpleNamespace(last_action={"ok": True}, frame=30),
        action_outcome=terminal)
    assert adapter._previous_execution is execution
    assert terminal.execution_events[0]["gca_action_id"] == "gca-late-click"

    pending.set_result(None)
    adapter._confirm_previous(SimpleNamespace(last_action={"ok": True}, frame=31),
        action_outcome=terminal)
    assert adapter._previous_execution["gca_action_id"] == "gca-late-click"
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
         "execution_id": "exec", "gca_action_id": "gca-1",
         "observation_id": "ep:0", "submitted_at_monotonic_s": 2.0},
        2.1, frame=4)
    adapter._trace_observation(SimpleNamespace(action_outcome=outcome, t=.2,
        observation_id="ep:4", frame_number=4, capture_timestamp_uncertain=True), None)
    assert adapter._trace.events[0][0] == "input.dispatched"
    assert adapter._trace.events[0][2]["correlations"]["gca_action_id"] == "gca-1"
    assert adapter._trace.events[0][2]["correlations"]["source_observation_id"] == "ep:0"
    adapter._trace = None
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
    adapter._active_program = {
        "execution_id": "episode-end-execution", "gca_action_id": "episode-end-action",
        "source_observation_id": "episode-cleanup:20", "actions": [
            {"action": "press_keys", "keys": ["Space"], "duration": .1}],
        "action_purpose": "lifecycle", "lifecycle_state": "restart",
        "confirmed_action_indexes": set(), "input_event_state": {
            "confirmed": {"episode-end-execution:0:0"}, "pending": {}}}
    adapter.close()

    trace_path = (tmp_path / "traces" / "episodes" /
        "cleanup-order_off_line" / "trace.jsonl")
    events = [json.loads(line) for line in trace_path.read_text().splitlines()]
    assert any(row["event_type"] == "harness.cleanup_complete" for row in events)
    terminal = [row for row in events if row["event_type"] == "action.execution" and
        row["payload"].get("execution_id") == "episode-end-execution"]
    assert len(terminal) == 1
    assert terminal[0]["payload"]["state"] == "interrupted"
    feedback = [row for row in events if row["event_type"] ==
        "action.execution_feedback" and row["payload"].get("execution_id") ==
            "episode-end-execution"]
    assert len(feedback) == 1
    assert feedback[0]["payload"]["state"] == "interrupted"
    assert feedback[0]["payload"]["gca_action_id"] == "episode-end-action"
    assert feedback[0]["payload"]["actual_input"] is True
    assert adapter._active_program is None


def test_action_outcome_reconstructs_completion_monotonic_time_from_confirmed_frame():
    from agents.gga_adapter import _action_outcome

    outcome = _action_outcome({"tool": "sequence", "ok": True, "frame": 20}, {
        "tool": "sequence", "program_owner": "gamescaling:execution",
        "execution_id": "execution", "gca_action_id": "action",
        "pre_action_observation_id": "episode:10", "observation_id": "episode:10",
        "started_frame": 10, "terminated_frame": 18,
        "termination_timing_source": "runtime_program_horizon_confirmed",
        "fps": 20.0, "canonical_actions": [{"action": "press_keys",
            "keys": ["ArrowRight"], "duration": .4}],
    }, 100.0, program_left_s=0.0, fps=20.0, frame=20)

    event = outcome.execution_events[0]
    assert event["terminated_at_monotonic_s"] == pytest.approx(99.9)
    assert event["completed_at_monotonic_s"] == pytest.approx(99.9)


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


def test_adapter_cleans_harness_after_partial_activation_failure():
    import asyncio

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    calls = []

    class Harness:
        async def prepare_runtime(self):
            calls.append("prepared")

        async def activate(self, _context):
            calls.append("activation_started")
            raise RuntimeError("activation failed after allocation")

        async def finish_episode(self):
            calls.append("cleaned")

    adapter = GGAAgentAdapter(runtime=runtime, harness=Harness())
    with pytest.raises(RuntimeError, match="activation failed"):
        asyncio.run(adapter._activate_episode(object()))
    assert calls == ["prepared", "activation_started", "cleaned"]
    assert not adapter._gca_activation_started
    adapter.close()


def test_adapter_cleans_harness_after_cancelled_partial_activation():
    import asyncio

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    calls = []

    class Harness:
        async def activate(self, _context):
            calls.append("activation_started")
            await asyncio.Event().wait()

        async def finish_episode(self):
            calls.append("cleaned")

    adapter = GGAAgentAdapter(runtime=runtime, harness=Harness())

    async def exercise():
        task = asyncio.create_task(adapter._activate_episode(object()))
        while not calls:
            await asyncio.sleep(0)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task

    asyncio.run(exercise())
    assert calls == ["activation_started", "cleaned"]
    assert not adapter._gca_activation_started
    adapter.close()


def test_adapter_close_awaits_cancelled_activation_cleanup_before_harness_release():
    import asyncio
    import threading

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    started = threading.Event()
    cleanup_order = []

    class Harness:
        async def activate(self, _context):
            cleanup_order.append("activate")
            started.set()
            await asyncio.Event().wait()

        async def finish_episode(self):
            cleanup_order.append("finish")

        async def close(self):
            cleanup_order.append("close")

    adapter = GGAAgentAdapter(runtime=runtime, harness=Harness())
    adapter._pending_future = adapter.loop.submit(adapter._activate_episode(object()))
    adapter._pending_kind = "activate"
    assert started.wait(.5)

    adapter.close()

    assert cleanup_order[0:2] == ["activate", "finish"]
    assert cleanup_order[-2:] == ["finish", "close"]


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


def test_native_agent_default_decision_budget_matches_official_interval():
    from agents.gga_adapter import _default_decision_timeout

    assert _default_decision_timeout({"agent_kind": "gcastarter"}) == .2
    assert _default_decision_timeout({"agent_kind": "lumine2"}) == .2
    assert _default_decision_timeout({"agent_kind": "hybrid"}) == .15


def test_expired_completed_decision_is_discarded_and_feedback_reaches_fresh_decision(
        tmp_path, monkeypatch):
    from harnesses.actions import ActionPlan
    from harnesses.base import Decision

    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "expired-decision-test")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    protocol = runtime.protocol

    class SlowThenFreshHarness:
        def __init__(self):
            self.calls = 0
            self.fresh_outcome = None

        async def activate(self, _context):
            return None

        async def decide(self, observation):
            self.calls += 1
            if self.calls == 1:
                await asyncio.sleep(.06)
                return Decision(plan=ActionPlan([{"action": "press_key",
                    "key": "ArrowLeft"}]),
                    provider_metadata={"gca_action_id": "expired-action"})
            self.fresh_outcome = observation.action_outcome
            return Decision(plan=ActionPlan([{"action": "press_key",
                "key": "ArrowRight"}]))

    harness = SlowThenFreshHarness()
    adapter = GGAAgentAdapter(runtime=runtime, harness=harness, decision_timeout_s=.015)
    tools = protocol.tools(320, 200)
    info = {"game_id": "deadline-test", "description": "Use arrow keys.",
        "controls": "Use arrow keys.", "width": 320, "height": 200,
        "remaining_s": 10.0, "fps": 20, "grid_frames": 4}
    adapter.step(protocol.Observation(_jpeg(), 0.0, info, frame=0), tools)
    time.sleep(.02)
    pending_action = adapter.step(protocol.Observation(_jpeg(), .2, info, frame=4), tools)
    assert pending_action.tool == "skip"
    time.sleep(.07)
    fresh_action = adapter.step(protocol.Observation(_jpeg(), .4, info, frame=8), tools)

    assert harness.calls == 2
    assert harness.fresh_outcome is not None
    assert any(event.get("gca_action_id") == "expired-action" and
        event.get("state") == "cancelled" and not event.get("actual_input")
        for event in harness.fresh_outcome.execution_events)
    assert fresh_action.tool != "skip"
    assert adapter._previous_execution["canonical_action"]["key"] == "ArrowRight"
    adapter.close()


def test_direct_decision_return_over_deadline_is_discarded_and_restarted(
        tmp_path, monkeypatch):
    import asyncio
    import json
    import time
    from harnesses.actions import ActionPlan
    from harnesses.base import Decision

    monkeypatch.setenv("GCA_GGA_TRACE_ROOT", str(tmp_path / "traces"))
    monkeypatch.setenv("GCA_GGA_RUN_ID", "direct-late-decision")
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    protocol = runtime.protocol

    class Harness:
        controller_id = "gamescaling"
        metrics = {}

        def __init__(self):
            self.calls = 0
            self.fresh_outcome = None

        async def activate(self, _context):
            return None

        async def decide(self, observation):
            self.calls += 1
            if self.calls == 1:
                return Decision(plan=ActionPlan([{"action": "press_key",
                    "key": "ArrowLeft"}]), provider_metadata={
                        "gca_action_id": "direct-expired-action"})
            self.fresh_outcome = observation.action_outcome
            return Decision(plan=ActionPlan([{"action": "press_key",
                "key": "ArrowRight"}]))

    harness = Harness()
    adapter = GGAAgentAdapter(runtime=runtime, harness=harness, decision_timeout_s=.015)
    tools = protocol.tools(320, 200)
    info = {"game_id": "direct-late", "description": "Use arrow keys.",
        "controls": "Use arrow keys.", "width": 320, "height": 200,
        "remaining_s": 10.0, "fps": 20, "grid_frames": 4}
    original_submit = adapter.loop.submit
    delay_next_result = True

    class DelayedResult:
        def __init__(self, future):
            self.future = future

        def result(self, timeout=None):
            nonlocal delay_next_result
            value = self.future.result(timeout=timeout)
            if delay_next_result:
                delay_next_result = False
                time.sleep(.02)
            return value

    def submit(coroutine):
        future = original_submit(coroutine)
        code = getattr(coroutine, "cr_code", None)
        if delay_next_result and code is not None and code.co_name == "_decide":
            return DelayedResult(future)
        return future

    adapter.loop.submit = submit
    initial = adapter.step(protocol.Observation(_jpeg(), 0.0, info, frame=0), tools)
    time.sleep(.02)
    fresh = adapter.step(protocol.Observation(_jpeg(), .2, info, frame=4), tools)
    assert initial.tool == "skip"
    assert fresh.tool != "skip"
    assert harness.calls == 2
    assert harness.fresh_outcome is not None
    assert any(event.get("gca_action_id") == "direct-expired-action" and
        event.get("state") == "cancelled" and not event.get("actual_input")
        for event in harness.fresh_outcome.execution_events)
    adapter.close()

    trace = next((tmp_path / "traces" / "episodes").glob("direct-late-decision_*/trace.jsonl"))
    events = [json.loads(line) for line in trace.read_text().splitlines()]
    expired = [event for event in events if event["event_type"] == "runtime.decision_timing"
        and event["payload"].get("status") == "expired"]
    discarded = [event for event in events if event["event_type"] == "runtime.decision_discarded"]
    cancelled = [event for event in events if event["event_type"] == "action.execution_feedback"
        and event["payload"].get("gca_action_id") == "direct-expired-action"]
    assert expired and expired[0]["payload"]["decision_latency_s"] > .015
    assert discarded and discarded[0]["payload"]["gca_action_id"] == "direct-expired-action"
    assert len(cancelled) == 1 and cancelled[0]["payload"]["state"] == "cancelled"


def test_official_protocol_rejects_invalid_adapter_action():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()

    try:
        runtime.protocol.validate("click", {"x": 320, "y": 0}, 320, 200)
    except ValueError as exc:
        assert "x" in str(exc)
    else:
        raise AssertionError("official runtime accepted an out-of-viewport click")


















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




def test_benchmark_does_not_expose_a_game_routing_option():
    with pytest.raises(SystemExit) as error:
        benchmark_parser().parse_args(["--suite", "gga-practice", "--routing-mode", "submission"])
    assert error.value.code == 2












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
