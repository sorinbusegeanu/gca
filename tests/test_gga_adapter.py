from __future__ import annotations

import io
from pathlib import Path

from PIL import Image

from harnesses.cpu.adaptive_explorer import AdaptiveExplorer, ExplorerConfig
from tools.gga_runtime import discover_official_gga_runtime
from agents.gga_adapter import (GGAAgentAdapter, canonical_actions_to_gga,
                                observation_to_harness)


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
                                   screenshot_root=tmp_path)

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


def test_adapter_returns_real_official_action_and_supports_multiple_games():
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
