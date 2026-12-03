from __future__ import annotations

import asyncio
import time
from dataclasses import replace
from pathlib import Path

from PIL import Image

from catalog.games._base import GameDefinition, PlayerRole, RoleContext, RoleControls
from harnesses.actions import ActionContract
from harnesses.base import HarnessContext, HarnessObservation
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig, VisualFeatureExtractor
from gca.gga_benchmark import _replace_program


def _context(seed: int = 17) -> HarnessContext:
    game = GameDefinition(
        game_name="test",
        game_rules="Survive and collect coins; use arrows and Space.",
        game_roles=[PlayerRole("player", RoleControls(
            allowed_keys={"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"}),
            RoleContext(control_notes="Arrow keys move; Space fires."))],
    )
    return HarnessContext("test", game, None, ActionContract(), seed)


def _observation(path: Path, index: int, *, episode: str = "episode") -> HarnessObservation:
    return HarnessObservation(
        step_index=index,
        t=index * 0.2,
        screenshot_path=path,
        remaining_s=600 - index * 0.2,
        episode_id=episode,
        observation_id=f"{episode}:{index}",
        captured_at_monotonic_s=100.0 + index * 0.2,
    )


def _frame(path: Path, value: int, *, stripe: bool = False) -> None:
    image = Image.new("RGB", (160, 90), (value, value, value))
    if stripe:
        for x in range(10, 40):
            for y in range(20, 70):
                image.putpixel((x, y), (255, 255, 255))
    image.save(path)


def test_visual_features_detect_change_novelty_and_bound_history(tmp_path: Path) -> None:
    extractor = VisualFeatureExtractor(history_size=3)
    paths = [tmp_path / f"{index}.png" for index in range(5)]
    _frame(paths[0], 10)
    _frame(paths[1], 10, stripe=True)
    _frame(paths[2], 10, stripe=True)
    _frame(paths[3], 90)
    _frame(paths[4], 10)
    first = extractor.extract(paths[0])
    changed = extractor.extract(paths[1])
    repeat = extractor.extract(paths[2])
    scene = extractor.extract(paths[3])
    assert first.novelty == 1.0
    assert changed.difference > 0
    assert len(changed.change_distribution) == 4
    assert max(changed.change_distribution) > 0
    assert repeat.repetitive
    assert scene.scene_change
    assert len(extractor._frames) == 3


def test_action_space_parses_allowed_controls_and_combinations() -> None:
    controls = RoleControls(allowed_keys={"ArrowLeft", "ArrowRight", "Space"})
    actions = AdaptiveExplorer.build_action_space(
        controls, "Move with Arrow keys and fire with Space.", max_actions=32,
    )
    assert {tuple(action.get("keys", ())) for action in actions if action["action"] == "set_keys"} >= {
        ("ArrowLeft",), ("ArrowRight",), ("Space",), ("ArrowLeft", "ArrowRight"),
    }
    # Generic prompt prose must not turn allowed-but-undocumented controls into actions.
    prose_only = AdaptiveExplorer.build_action_space(
        controls, "A reply has a 90-second deadline; use the rendered observation.",
        max_actions=12,
    )
    assert not any(action["action"] == "set_keys" for action in prose_only)


def test_documented_discrete_keys_exclude_lifecycle_and_unsupported_mouse() -> None:
    controls = RoleControls(
        allowed_keys={"ArrowLeft", "ArrowRight", "r"},
        input_semantics={"ArrowLeft": "discrete", "ArrowRight": "discrete"},
        lifecycle_keys={"r"}, allow_clicks=False,
    )
    actions = AdaptiveExplorer.build_action_space(
        controls, "Use arrows for one grid step per press. Press R to restart; mouse not used.",
    )
    assert [action for action in actions if action.get("action") == "press_key"] == [
        {"action": "press_key", "key": "ArrowLeft", "duration": 0.05},
        {"action": "press_key", "key": "ArrowRight", "duration": 0.05},
    ]
    assert not any(action["action"] in {"click", "click_hold", "mouse_move"} for action in actions)
    assert all("r" not in action.get("keys", []) and action.get("key") != "r" for action in actions)


def test_action_space_reserves_mouse_trials_when_keyboard_combinations_are_large() -> None:
    controls = RoleControls(allowed_keys={"a", "b", "c", "d", "e", "f", "g", "h"})
    actions = AdaptiveExplorer.build_action_space(
        controls, "Use A, B, C, D, E, F, G, H keys and right-click to move.", max_actions=32,
    )
    assert len(actions) <= 32
    assert any(action["action"] == "click" for action in actions)
    assert any(action["action"] == "click_hold" for action in actions)
    assert any(action["action"] == "mouse_move" for action in actions)
    assert any(action["action"] == "click" and action.get("button") == "right" for action in actions)
    assert any(action["action"] == "click" and action.get("x") == 0.5 and action.get("y") == 0.5
               for action in actions)
    assert any(action["action"] == "click" and action.get("x") == 0.5 and action.get("y") == 0.375
               for action in actions)
    assert any(action["action"] == "click" and action.get("x") == 0.5 and action.get("y") == 0.7
               for action in actions)
    assert any(action["action"] == "click" and action.get("x") == 0.5 and action.get("y") == 0.625
               for action in actions)


def test_seeded_ucb_controller_is_reproducible_and_learns(tmp_path: Path) -> None:
    path = tmp_path / "screen.png"
    _frame(path, 32)

    async def decide_pair() -> tuple[dict, dict]:
        controllers = [AdaptiveExplorer(ExplorerConfig(seed=23)), AdaptiveExplorer(ExplorerConfig(seed=23))]
        result = []
        for controller in controllers:
            await controller.activate(_context())
            proposal = await controller.decide(_observation(path, 0))
            result.append(proposal.decision.plan.actions[0])
        return result[0], result[1]

    first, second = asyncio.run(decide_pair())
    assert first == second


def test_deferred_input_rewards_original_candidate_once_after_next_decision(tmp_path):
    from harnesses.base import ActionOutcome
    path = tmp_path / "screen.png"
    _frame(path, 32)

    async def run():
        controller = AdaptiveExplorer(ExplorerConfig(require_verified_execution=True))
        await controller.activate(_context())
        first = await controller.decide(_observation(path, 0))
        original = first.candidate_id
        controller.defer_pending_outcome("old-execution", original)
        await controller.decide(replace(_observation(path, 1), action_outcome=ActionOutcome()))
        outcome = ActionOutcome(input_events=({"execution_id": "old-execution"},),
            execution_events=({"execution_id": "old-execution", "candidate_id": original,
                "controller_id": controller.controller_id, "state": "running"},))
        await controller.decide(replace(_observation(path, 2), action_outcome=outcome))
        assert [item["candidate_id"] for item in controller.last_reward_updates] == [original]
        assert sum(values[1] for values in controller.stats.values()) == 1
        await controller.decide(replace(_observation(path, 3), action_outcome=ActionOutcome()))
        assert sum(values[1] for values in controller.stats.values()) == 1
    asyncio.run(run())


def test_mouse_action_coordinates_scale_to_game_viewport(tmp_path: Path) -> None:
    path = tmp_path / "screen.png"
    _frame(path, 20)

    async def run():
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        index = next(i for i, action in enumerate(controller.candidates)
                     if action["action"] == "click_hold")
        controller._select = lambda context, force_explore: (index, "test mouse")
        return await controller.decide(_observation(path, 0))

    proposal = asyncio.run(run())
    action = proposal.decision.plan.actions[0]
    assert action["action"] == "click_hold"
    assert (action["x"], action["y"]) == (640.0, 360.0)


def test_action_effectiveness_adapts_trial_duration() -> None:
    controller = AdaptiveExplorer(ExplorerConfig(durations_s=(0.2, 0.4, 0.8)))
    controller._update_duration_level("move", 0.7, False)
    assert controller.duration_levels["move"] == 1
    controller._update_duration_level("move", 0.8, False)
    assert controller.duration_levels["move"] == 2
    controller._update_duration_level("move", 0.1, True)
    assert controller.duration_levels["move"] == 1


def test_public_brief_objective_cue_parser() -> None:
    assert AdaptiveExplorer.parse_objectives(
        "Survive, collect keys, reach the exit, defeat enemies, and solve the puzzle."
    ) == ("survival", "collection", "navigation", "combat", "puzzle")


def test_assessment_and_learning_never_read_evaluator_state(tmp_path: Path) -> None:
    path = tmp_path / "screen.png"
    _frame(path, 40)

    async def run() -> tuple[AdaptiveExplorer, object]:
        controller = AdaptiveExplorer(ExplorerConfig(seed=3))
        await controller.activate(_context())
        first = _observation(path, 0)
        await controller.decide(first)
        second = HarnessObservation(
            step_index=1, t=0.2, screenshot_path=path, remaining_s=500,
            episode_id="episode", observation_id="episode:1",
            captured_at_monotonic_s=100.2,
            policy_state={"trusted_evaluator_score": 999999},
        )
        await controller.decide(second)
        return controller, controller._last_signal

    controller, signal = asyncio.run(run())
    assert signal is not None and signal.progress is None
    assert controller.stats
    assert all("score" not in key[0] for key in controller.stats)


def test_context_reset_clears_episode_local_learning(tmp_path: Path) -> None:
    path = tmp_path / "screen.png"
    _frame(path, 20)

    async def run() -> AdaptiveExplorer:
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        await controller.decide(_observation(path, 0))
        await controller.decide(_observation(path, 1))
        assert controller.stats
        await controller.activate(_context(18))
        return controller

    controller = asyncio.run(run())
    assert controller.stats == {}
    assert controller._decision_index == 0


def test_proposal_is_episode_and_time_bound(tmp_path: Path) -> None:
    path = tmp_path / "screen.png"
    _frame(path, 15)

    async def make_proposal():
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        observation = replace(
            _observation(path, 0), captured_at_monotonic_s=time.monotonic()
        )
        return await controller.decide(observation), observation

    proposal, observation = asyncio.run(make_proposal())
    assert proposal.is_valid_for(observation, proposal.created_at_monotonic_s)
    assert not proposal.is_valid_for(
        replace(observation, episode_id="other"), proposal.created_at_monotonic_s
    )
    assert not proposal.is_valid_for(
        observation, proposal.valid_until_monotonic_s + 0.01
    )


def test_repeated_visual_state_triggers_recovery_and_alternative(tmp_path: Path) -> None:
    path = tmp_path / "screen.png"
    _frame(path, 55)

    async def run():
        controller = AdaptiveExplorer(ExplorerConfig(seed=11, stagnation_window=3))
        await controller.activate(_context())
        proposals = []
        for index in range(5):
            proposals.append(await controller.decide(_observation(path, index)))
        return controller, proposals

    controller, proposals = asyncio.run(run())
    assert controller.recovery_count > 0
    assert proposals[-1].decision.thinking.startswith("stagnation recovery")


def test_cancelled_action_program_releases_input_authority(tmp_path: Path) -> None:
    class FakeExecutor:
        def __init__(self):
            self.releases = 0

        async def release_all_inputs(self):
            self.releases += 1

        async def execute(self, action):
            await asyncio.sleep(1)

    class FakeManager:
        pass

    async def run():
        executor = FakeExecutor()
        program = asyncio.create_task(asyncio.sleep(1))
        events_path = tmp_path / "actions.jsonl"
        replacement = await _replace_program(
            executor, FakeManager(), program,
            [{"action": "wait", "duration": 0.2}],
            {"effective_actions": 0, "observation_to_action_s": []},
            0.0, events_path, 7,
        )
        await asyncio.sleep(0)
        replacement.cancel()
        try:
            await replacement
        except asyncio.CancelledError:
            pass
        await executor.release_all_inputs()
        return executor, events_path

    executor, events_path = asyncio.run(run())
    assert executor.releases == 2
    event = __import__("json").loads(events_path.read_text().strip())
    assert event["status"] == "cancelled"
    assert event["decision_index"] == 7



def test_visual_entity_candidates_have_stable_semantic_ids_and_hierarchical_context():
    explorer = AdaptiveExplorer(ExplorerConfig())
    explorer.viewport = (800, 600)
    explorer._base_candidates = [{"action": "wait", "duration": .2}]
    explorer.candidates = list(explorer._base_candidates)
    explorer._allowed_keys = {"ArrowRight", "ArrowLeft"}
    explorer._allow_mouse = True
    explorer.update_visual_candidates([
        {"track_id": "entity:7", "entity_type": "coin", "semantic_role": "resource",
         "centroid": (600, 300)}], player_position=(200, 300), health_value=1.0,
        timestamp_s=1.0)
    first = {item["id"]: item["action"] for item in explorer.action_candidates()}
    assert any(action["action"] == "click" for action in first.values())
    click_id = next(key for key, action in first.items() if action["action"] == "click")
    approach_id = next(key for key, action in first.items() if action.get("key") == "ArrowRight")
    explorer.stats[("moving:novel", approach_id)] = [1.0, 2.0]
    explorer.update_visual_candidates([
        {"track_id": "entity:7", "entity_type": "coin", "semantic_role": "resource",
         "centroid": (640, 300)}], player_position=(200, 300), health_value=.8,
        timestamp_s=2.0)
    second = {item["id"]: item["action"] for item in explorer.action_candidates()}
    assert click_id in second
    assert approach_id in second
    assert second[click_id]["x"] != first[click_id]["x"]
    assert explorer._trial_stat("moving:novel:right:stilly:roles=resource", approach_id)[1] == 2
    assert explorer.last_survival_signal.health_loss
    assert "health-loss" in explorer._semantic_context
