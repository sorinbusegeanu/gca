from __future__ import annotations

from types import SimpleNamespace

import pytest

def test_notebook_explorer_returns_only_generic_cpu_actions():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=67)
    info = {"width": 320, "height": 200, "controls": "Use WASD and click to play.",
            "description": "Move through the game."}
    image = _jpeg()
    first = explorer.step(SimpleNamespace(image=image, elapsed_s=0.0, info=info,
                                          last_action={}))

    assert first["action"] == "click"
    assert 0 <= first["x"] < 320
    assert 0 <= first["y"] < 200
    assert explorer.brief["keys"]


def test_notebook_arm_set_includes_space_combinations_and_aim_fire_arms():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    explorer.reset_game({"controls": "Use WASD and Space. Hold the left mouse button to fire."})

    assert ("keys", ("a", "Space")) in explorer.arms
    assert ("fire", (0.2, 0.25)) in explorer.arms
    assert ("firekey", (0.2, 0.25, "a")) in explorer.arms
    assert explorer.arms[0] == ("idle",)


def test_notebook_control_discovery_and_button_blob_detection():
    import numpy as np
    from agents.gcastarter import _parse_brief, blobs

    controls = _parse_brief("Use arrows, Space, 1-3, and hold the left mouse button to fire.")
    assert controls["keys"] == ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown",
                                 "Space", "1", "3", "2"]
    assert controls["mouse"] and controls["fire"]
    gray = np.full((60, 96), 20, dtype=np.float32)
    gray[25:34, 35:61] = 220
    points = blobs(gray)
    assert points
    assert points[0] == (48 / 96, 29.5 / 60)


def test_notebook_freeze_opener_sequence_matches_original():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use WASD.",
            "description": "Play."}
    image = _jpeg()
    actions = [explorer.step(SimpleNamespace(image=image, elapsed_s=index * .2,
        info=info, last_action={"dropped": []})) for index in range(1, 13)]

    assert [action.get("key") for action in actions if action.get("action") == "press_key"] == [
        "Space", "Enter"]
    assert sum(action.get("action") == "click" for action in actions) == 2
    assert actions[11]["action"] == "gamescaling_chunk"  # Space+click opener


def test_notebook_freeze_credits_penalty_once_and_forgets_frozen_arm():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use arrows."}
    image = _jpeg()
    obs = lambda t: SimpleNamespace(image=image, elapsed_s=t, info=info,
                                    last_action={"dropped": []})
    explorer.step(obs(0))
    explorer.step(obs(.2))
    explorer.arm = ("keys", ("ArrowRight",))
    explorer.stats[explorer.arm] = [0.0, 0.0]
    explorer.static_run = 2

    explorer.step(obs(.4))

    assert explorer.arm is None
    assert explorer.stats[("keys", ("ArrowRight",))] == [-.3, 1.0]


def test_notebook_reward_combines_visual_responsiveness_novelty_and_discounting():
    import io
    from PIL import Image
    from agents.gcastarter import NotebookExplorer, _gray

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use arrows."}
    previous, current = _jpeg(), io.BytesIO()
    Image.new("RGB", (320, 200), "white").save(current, format="JPEG")
    previous_gray = _gray(previous)
    explorer.t = 3
    explorer.last_elapsed = .4
    explorer.previous = previous_gray
    explorer.seen.add((previous_gray[::10, ::10] // 32).astype("uint8").tobytes())
    explorer.arm = ("keys", ("ArrowRight",))
    explorer.stats[explorer.arm] = [2.0, 3.0]

    explorer.step(SimpleNamespace(image=current.getvalue(), elapsed_s=.6, info=info,
                                  last_action={"dropped": []}))

    assert explorer.diff >= 6.0
    assert explorer.stats[explorer.arm] == [pytest.approx(3.19), pytest.approx(3.76)]


def test_restart_input_restarts_notebook_openers_without_resetting_episode():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    info = {"width": 320, "height": 200, "controls": "Use arrows."}
    image = _jpeg()
    explorer.step(SimpleNamespace(image=image, elapsed_s=0, info=info, last_action={}))
    explorer.opener_index = 5

    action = explorer.step(SimpleNamespace(image=image, elapsed_s=.2, info=info,
        last_action={"dropped": [{"code": "reload"}]}))

    assert explorer.opener_index == 0
    assert explorer.restarts == 1
    assert action["action"] in {"skip", "gamescaling_chunk"}


def test_proposal_freshness_uses_notebook_four_game_second_age_and_episode():
    from agents.gcastarter import GcaStarterPolicy

    observation = SimpleNamespace(t=14.0, episode_id="ep1")
    proposal = (object(), 10.0, "ep1")

    assert GcaStarterPolicy._proposal_fresh(proposal, observation)
    assert not GcaStarterPolicy._proposal_fresh((object(), 9.9, "ep1"), observation)
    assert not GcaStarterPolicy._proposal_fresh((object(), 10.0, "ep2"), observation)


def test_cpu_skip_is_an_empty_plan_and_keeps_inputs_held():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy.explorer = SimpleNamespace(step=lambda _obs: {"action": "skip"})
    policy._submit = lambda _obs: None
    policy._proposal = None
    policy._last_trace = {}
    policy._trace_writer = None
    policy._mute_until = -1.0
    policy._request_generation = 0

    import asyncio
    result = asyncio.run(policy.decide(SimpleNamespace(image_bytes=_jpeg(), t=0,
        public_info={}, previous_result={}, screenshot_path=None,
        observation_id="o1", episode_id="ep1", scene_id=None)))

    assert result.decision.plan.actions == []


def test_accepted_model_action_mutes_cpu_but_never_suppresses_an_opener():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._allowed_keys = {"ArrowLeft"}
    policy._allow_mouse = True
    policy._proposal = (SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(
        actions=[{"action": "gamescaling_chunk", "steps":[
            {"keys":["ArrowLeft"], "buttons":[], "wheel":0, "x":20, "y":20,
             "duration_ms":33} for _ in range(6)]}]))), 10.0, "ep1")
    policy._proposal_fresh = lambda _meta, _obs: True
    policy._submit = lambda _obs: None
    policy.explorer = SimpleNamespace(step=lambda _obs: {"action":"skip", "kind":"opener"},
                                      last_kind="opener")
    policy._last_trace = {}
    policy._trace_writer = None
    import asyncio
    obs = SimpleNamespace(image_bytes=_jpeg(), t=10.0, public_info={}, previous_result={},
        screenshot_path=None, observation_id="o1", episode_id="ep1", scene_id=None)
    accepted = asyncio.run(policy.decide(obs))

    assert accepted.decision.plan.actions[0]["action"] == "gamescaling_chunk"
    assert policy._mute_until == 11.2

    policy._proposal = None
    opener = {"action":"press_key", "key":"Space", "duration":.12}
    policy.explorer = SimpleNamespace(step=lambda _obs: opener, last_kind="opener")
    continued = asyncio.run(policy.decide(obs))
    assert continued.decision.plan.actions == [opener]

    policy.explorer = SimpleNamespace(step=lambda _obs: {
        "action": "gamescaling_chunk", "steps": [{"keys": ["ArrowLeft"]}] * 6},
        last_kind="arm")
    obs.t = 10.4
    suppressed = asyncio.run(policy.decide(obs))
    assert suppressed.decision.plan.actions == []


def test_late_request_from_previous_episode_cannot_publish_a_proposal():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    task = SimpleNamespace(result=lambda: "old result")
    policy._task = task
    policy._request_generation = 2
    policy._proposal = None

    policy._request_finished(task, SimpleNamespace(t=20.0, episode_id="new-episode"), 1)

    assert policy._task is task
    assert policy._proposal is None


def test_notebook_held_chunk_preserves_six_slices_and_stationary_keyboard_input():
    from agents.gcastarter import NotebookExplorer

    action = NotebookExplorer._held_chunk(["ArrowRight"])

    assert len(action["steps"]) == 6
    assert all(step["keys"] == ["ArrowRight"] and step["duration_ms"] == 33
               for step in action["steps"])
    assert all("x" not in step and "y" not in step for step in action["steps"])
    assert action["release_at_end"] is False


def test_notebook_firekey_arm_translates_combined_keyboard_and_mouse_hold():
    from agents.gcastarter import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    action = explorer._action({"width": 320, "height": 200},
                              ("firekey", (0.5, 0.25, "a")))

    assert action["action"] == "gamescaling_chunk"
    assert all(step["keys"] == ["a"] and step["buttons"] == ["left"]
               for step in action["steps"])
    assert action["mouse_endpoint"] == (160, 50)


def test_gcastarter_model_reply_must_be_fresh_and_grounded():
    from agents.gcastarter import GcaStarterPolicy

    policy = GcaStarterPolicy.__new__(GcaStarterPolicy)
    policy._allowed_keys = {"ArrowLeft", "ArrowRight"}
    policy._allow_mouse = False
    action = {"action": "gamescaling_chunk", "steps": [
        {"keys": ["ArrowLeft"], "buttons": [], "wheel": 0, "x": 20, "y": 20,
         "duration_ms": 33} for _ in range(6)], "release_at_end": False}

    assert policy._ground_model_action(action)
    action["steps"][0]["keys"] = ["Space"]
    assert not policy._ground_model_action(action)


def test_gcastarter_rejects_a_completed_reply_from_an_old_screenshot():
    from agents.gcastarter import GcaStarterPolicy

    observation = SimpleNamespace(t=12.01, episode_id="ep1")
    proposal = (object(), 8.0, "ep1")

    assert not GcaStarterPolicy._proposal_fresh(proposal, observation)


def test_score_line_has_only_game_and_scores():
    from tools.gcastarter import score_line

    assert score_line({"game_id": "blarglike", "raw_score": 12,
                       "normalized_score": 0.25}) == (
        "blarglike raw=12 normalized=0.250000")


@pytest.mark.parametrize(("argv", "expected_model"), [
    ([], "gamescaling"),
    (["--model", "gamescaling"], "gamescaling"),
    (["--model", "qwen3.5-0.8B"], "Qwen/Qwen3.5-0.8B"),
])
def test_runner_model_option_selects_served_model_without_changing_score_output(
        argv, expected_model, monkeypatch, tmp_path, capsys):
    import json
    from pathlib import Path
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args):
        observed["model"] = args.gamescaling_model
        output = Path(args.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"runs": [{"games": [
            {"game_id": game, "raw_score": i, "normalized_score": i / 10,
             "status": "complete"} for i, game in enumerate(OFFICIAL_GAME_ORDER)
        ]}]}), encoding="utf-8")
        return 0

    monkeypatch.setattr(runner, "run_gga_benchmark", fake_benchmark)

    assert runner.main(argv) == 0
    assert observed["model"] == expected_model
    output = capsys.readouterr()
    assert len(output.out.splitlines()) == 4
    assert output.err == ""


def test_gcastarter_benchmark_profile_is_registered_for_this_agent():
    from gca.gga_benchmark import latest_registered_version
    from tools.gcastarter import VERSION

    assert latest_registered_version("gcastarter") == VERSION


def _jpeg() -> bytes:
    from PIL import Image
    import io

    stream = io.BytesIO()
    Image.new("RGB", (320, 200), "#234567").save(stream, format="JPEG")
    return stream.getvalue()
