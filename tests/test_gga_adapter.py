from __future__ import annotations

import io
from pathlib import Path

import pytest
from PIL import Image

from harnesses.cpu.adaptive_explorer import AdaptiveExplorer, ExplorerConfig
from tools.gga_runtime import discover_official_gga_runtime
from agents.gga_adapter import (GGAAgentAdapter, canonical_actions_to_gga,
                                observation_to_harness)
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
    assert mapped.program_left_s == 0.4
    assert mapped.held_state == {"keys": ["w"], "buttons": [], "pointer": None}
    assert mapped.visual_frame.original_size == (320, 200)
    assert mapped.visual_frame.timestamp_uncertain is True
    assert len(mapped.recent_observations) == 3
    assert mapped.screenshot_path.is_file()
    assert "score" not in mapped.public_info
    assert "evaluator_state" not in mapped.public_info
    assert mapped.public_info["description"] == "Move with WASD."
    assert mapped.action_outcome.input_events[0]["input_dispatch_monotonic_s"] == 50.25
    assert mapped.action_outcome.input_events[0]["input_dispatch_timestamp_uncertain"] is True
    assert mapped.action_outcome.actions == ({"action": "set_keys", "keys": ["w"]},)
    assert mapped.action_outcome.input_events[0]["execution_id"] == "exec-7"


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


def test_submission_routing_uses_official_starter_solver_source():
    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    from agents.gga_starter_specialists import factory

    # This imports the actual public starter solver and verifies it returns the
    # official runtime's Action type without launching a game.
    solver = factory("OffLineController")()
    image = _jpeg(size=(512, 512))
    obs = runtime.protocol.Observation(
        image=image, elapsed_s=0.0,
        info={"game_id": "off_line", "description": "", "controls": "",
              "width": 512, "height": 512}, frame=0)
    action = solver.step(obs, runtime.protocol.tools(512, 512))
    assert isinstance(action, runtime.protocol.Action)
    runtime.protocol.validate(action.tool, action.params, 512, 512)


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


def test_v10_profile_enables_spatial_model_without_mutating_v9():
    v9 = _version_execution_profile("V9")
    v10 = _version_execution_profile("V10")
    assert v9["capabilities"].get("spatial_world_model") is None
    assert v10["runtime"] == v9["runtime"]
    assert v10["capabilities"]["spatial_world_model"] is True
    assert v10["hybrid_config"] == v9["hybrid_config"]
