from __future__ import annotations

import asyncio
import time
import pytest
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


def _confirmed_outcome(proposal, controller, execution_id="exec"):
    from harnesses.base import ActionOutcome
    return ActionOutcome(
        input_events=({"event_id": f"{execution_id}:input", "execution_id": execution_id,
                       "candidate_id": proposal.candidate_id,
                       "physical_dispatch_id": f"{execution_id}:dispatch",
                       "input_dispatch_monotonic_s": 100.1},),
        execution_events=({"event_id": f"{execution_id}:running", "execution_id": execution_id,
                           "candidate_id": proposal.candidate_id,
                           "trial_id": proposal.candidate_trial_id,
                           "controller_id": controller.controller_id, "state": "running"},))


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


def test_spatial_navigation_suggestion_enters_cpu_candidate_pool() -> None:
    async def run():
        explorer = AdaptiveExplorer(ExplorerConfig(max_actions=32))
        await explorer.activate(_context())
        explorer.update_visual_candidates([], timestamp_s=100.0,
            navigation_direction="right", generate_candidates=True)
        assert any(row.get("_candidate_key") == "navigate:right" and
                   row.get("action") == "press_key" and row.get("key") == "ArrowRight"
                   for row in explorer.candidates)

    asyncio.run(run())


def test_current_spatial_route_remains_selected_after_physical_trial():
    explorer = AdaptiveExplorer(ExplorerConfig(seed=3, max_actions=8))
    explorer._base_candidates = [
        {"_candidate_key": "primitive:left", "action": "press_key", "key": "ArrowLeft"},
        {"_candidate_key": "primitive:right", "action": "press_key", "key": "ArrowRight"},
    ]
    route = {"_candidate_key": "navigate:up", "_navigation_route": True,
        "action": "press_key", "key": "ArrowUp"}
    explorer.candidates = [*explorer._base_candidates, route]
    route_id = explorer._action_id(2, route)
    explorer._physically_dispatched_candidate_ids.add(route_id)

    selected, rationale = explorer._select("ctx|objective=unknown", force_explore=True)

    assert selected == 2
    assert "current spatial route" in rationale


def test_spatial_route_feedback_can_reject_current_route(monkeypatch):
    explorer = AdaptiveExplorer(ExplorerConfig(seed=3, max_actions=8))
    explorer._base_candidates = [
        {"_candidate_key": "primitive:left", "action": "press_key", "key": "ArrowLeft"},
        {"_candidate_key": "primitive:right", "action": "press_key", "key": "ArrowRight"},
    ]
    route = {"_candidate_key": "navigate:up", "_navigation_route": True,
        "action": "press_key", "key": "ArrowUp"}
    explorer.candidates = [*explorer._base_candidates, route]
    route_id = explorer._action_id(2, route)
    monkeypatch.setattr(explorer, "_candidate_rejection_penalty",
        lambda candidate_id, _context: .9 if candidate_id == route_id else 0.0)

    selected, _ = explorer._select("ctx|objective=unknown", force_explore=True)

    assert selected in {0, 1}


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


def test_entity_candidates_get_reserved_slots_without_losing_primitive_controls() -> None:
    async def run() -> None:
        explorer = AdaptiveExplorer(ExplorerConfig(max_actions=32))
        await explorer.activate(_context())
        assert len(explorer._base_candidates) == explorer.config.max_actions

        explorer.update_visual_candidates([{
            "track_id": "resource-track-17",
            "entity_type": "crystal",
            "semantic_role": "resource",
            "centroid": (960.0, 300.0),
            "confidence": .95,
            "missed_observations": 0,
            "captured_at_monotonic_s": 100.0,
            "episode_id": "test",
            "scene_id": "scene-a",
        }], timestamp_s=100.1, scene_id="scene-a", generate_candidates=True)

        candidates = explorer.action_candidates()
        dynamic = [row for row in candidates
                   if row["id"] == "action:semantic:click:resource:crystal:resource-track-17"]
        assert len(explorer.candidates) <= explorer.config.max_actions
        assert len(dynamic) == 1
        assert dynamic[0]["action"] == {
            "action": "click", "x": .75, "y": 300 / 720,
            "coordinate_space": "normalized",
        }
        base_actions = [row["action"] for row in candidates if not row["id"].startswith("action:semantic:")]
        assert all(any(action.get("action") == "set_keys" and action.get("keys") == [key]
                       for action in base_actions)
                   for key in ("ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"))
        assert all(any(action.get("action") == family for action in base_actions)
                   for family in ("click", "click_hold", "mouse_move"))
        selected_index, rationale = explorer._select(
            "ctx|objective=collect|lifecycle=active", force_explore=False)
        selected_id = explorer._action_id(selected_index, explorer.candidates[selected_index])
        assert selected_id == dynamic[0]["id"]
        assert "entity-candidate coverage" in rationale

    asyncio.run(run())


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
        assert max(values[1] for values in controller.stats.values()) == 1
        await controller.decide(replace(_observation(path, 3), action_outcome=ActionOutcome()))
        assert max(values[1] for values in controller.stats.values()) == 1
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
    assert action["coordinate_space"] == "pixels"


def test_tactical_candidate_registration_is_selectable_or_explicitly_rejected():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=2))
    explorer.candidates = [
        {"_candidate_key": "base:ArrowLeft", "action": "set_keys", "keys": ["ArrowLeft"]},
        {"_candidate_key": "approach:gem", "action": "set_keys", "keys": ["ArrowRight"]},
    ]
    candidate_id = explorer.register_tactical_candidate(
        {"action": "press_key", "key": "ArrowRight"}, semantic_key="move-right")
    assert candidate_id is not None
    assert any(row["_candidate_key"] == "tactical:move-right" for row in explorer.candidates)
    assert explorer._action_id(explorer.candidates.index(next(row for row in explorer.candidates
        if row["_candidate_key"] == "tactical:move-right")), next(row for row in explorer.candidates
        if row["_candidate_key"] == "tactical:move-right")) == candidate_id
    explorer._base_candidates = [
        {"_candidate_key": "base:left", "action": "set_keys", "keys": ["ArrowLeft"]},
        {"_candidate_key": "base:right", "action": "set_keys", "keys": ["ArrowRight"]},
    ]
    explorer.update_visual_candidates([], generate_candidates=True)
    assert candidate_id in {explorer._action_id(index, row)
        for index, row in enumerate(explorer.candidates)}

    impossible = AdaptiveExplorer(ExplorerConfig(max_actions=1))
    impossible.candidates = [{"_candidate_key": "base:ArrowLeft", "action": "set_keys", "keys": ["ArrowLeft"]}]
    tactical_id = impossible.register_tactical_candidate({"action": "wait"}, semantic_key="none")
    assert tactical_id is not None
    assert len(impossible.candidates) == 1
    assert impossible.candidates[0]["_candidate_key"] == "tactical:none"


def test_registered_tactical_candidate_survives_rebuild_and_reaches_cpu_selection(tmp_path: Path):
    from harnesses.runtime import AssessmentSignal

    path = tmp_path / "screen.png"
    _frame(path, 40)
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=2))
    explorer._base_candidates = [
        {"_candidate_key": "base:left", "action": "set_keys", "keys": ["ArrowLeft"]},
        {"_candidate_key": "base:right", "action": "set_keys", "keys": ["ArrowRight"]},
    ]
    explorer.candidates = list(explorer._base_candidates)
    candidate_id = explorer.register_tactical_candidate(
        {"action": "press_key", "key": "Space"}, semantic_key="fire")
    explorer.update_visual_candidates([], generate_candidates=True)
    explorer.set_tactical_recommendation(candidate_id, weight=.28, authority="preferred")
    explorer._last_signal = AssessmentSignal(observation_id="episode:1",
        measured_at_monotonic_s=1.0, stagnated=False, new_evidence=True)
    explorer._last_features = None

    proposal = explorer.select_from_assessment(_observation(path, 1))
    assert proposal.candidate_id == candidate_id


def test_tactical_candidate_expires_with_scene_or_objective_and_preserves_base_controls():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=2))
    explorer.viewport = (100, 100)
    explorer._base_candidates = [{"_candidate_key": "base:left", "action": "set_keys", "keys": ["ArrowLeft"]}]
    explorer.candidates = list(explorer._base_candidates)
    candidate_id = explorer.register_tactical_candidate({"action": "press_key", "key": "ArrowRight"},
        semantic_key="right", expires_at_s=20, scene_id="scene-a", objective_id="goal-a")
    assert candidate_id
    assert explorer.candidates[0]["_candidate_key"] == "base:left"
    explorer.update_visual_candidates([], timestamp_s=10, objective_id="goal-a",
        gameplay_context={"scene_id": "scene-b"})
    assert all(row.get("_candidate_key") != "tactical:right" for row in explorer.candidates)
    assert "tactical:right" not in explorer._tactical_candidates


def test_dynamic_candidate_capacity_never_displaces_base_controls_and_context_clears():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=2))
    explorer.viewport = (100, 100)
    explorer._base_candidates = [
        {"_candidate_key": "base:left", "action": "set_keys", "keys": ["ArrowLeft"]},
        {"_candidate_key": "base:right", "action": "set_keys", "keys": ["ArrowRight"]},
    ]
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight"}
    explorer.update_visual_candidates([{"track_id": "gem", "entity_type": "gem",
        "semantic_role": "resource", "centroid": (90, 50)}], player_position=(10, 50),
        objective_id="objective-a", scene_id="scene-a", timestamp_s=10)
    assert [item["_candidate_key"] for item in explorer.candidates] == ["base:left", "base:right"]
    assert explorer._current_scene_id == "scene-a"
    assert explorer._current_objective_id == "objective-a"
    explorer.update_visual_candidates([], objective_id=None, scene_id=None, timestamp_s=11)
    assert explorer._current_scene_id is None
    assert explorer._current_objective_id is None


def test_tactical_entity_refresh_preserves_applicability_metadata():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=8))
    explorer.viewport = (800, 600)
    explorer._base_candidates = [{"_candidate_key": "static", "action": "wait"}]
    explorer.candidates = list(explorer._base_candidates)
    explorer._allowed_keys = {"ArrowRight", "ArrowLeft"}
    now = time.monotonic()
    player = {"track_id": "player", "entity_type": "player", "semantic_role": "player",
        "centroid": (100, 100), "confidence": .9, "missed_observations": 0, "timestamp_s": now}
    target = {"track_id": "gem", "entity_type": "gem", "semantic_role": "resource",
        "centroid": (600, 100), "confidence": .9, "missed_observations": 0, "timestamp_s": now}
    explorer.update_visual_candidates([player, target], player_position=player["centroid"],
        timestamp_s=now, scene_id="scene-a", objective_id="goal-a")
    key = "tactical:approach:gem"
    cid = explorer.register_tactical_candidate({"action": "set_keys", "keys": ["ArrowRight"]},
        semantic_key="approach:gem", target_entity_id="gem", target_entity_mode="approach",
        expires_at_s=now+5, scene_id="scene-a", objective_id="goal-a")
    assert cid
    moved = {**target, "centroid": (120, 100), "timestamp_s": now+.2}
    explorer.update_visual_candidates([player, moved], player_position=player["centroid"],
        timestamp_s=now+.2, scene_id="scene-a", objective_id="goal-a")
    refreshed = explorer._tactical_candidates[key]
    assert refreshed["_tactical_expires_at"] == now+5
    assert refreshed["_tactical_scene_id"] == "scene-a"
    assert refreshed["_tactical_objective_id"] == "goal-a"
    assert refreshed["_tactical_entity_id"] == "gem"


def test_unknown_directional_trial_is_reranked_only_after_evidence_window(tmp_path, monkeypatch):
    import harnesses.cpu.adaptive_explorer as module
    from types import SimpleNamespace
    from harnesses.runtime import AssessmentSignal
    path = tmp_path / "screen.png"; _frame(path, 24)
    now = [90.0]
    monkeypatch.setattr(module.time, "monotonic", lambda: now[0])
    async def run():
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        index = next(i for i, candidate in enumerate(controller.candidates)
                     if candidate.get("action") == "set_keys")
        selected = []
        controller._select = lambda *_a, **_k: (selected.append(now[0]) or index, "rerank")
        async def assess(_prev, observation):
            controller.assessor.last_features = SimpleNamespace(scene_change=False,
                perceptual_hash="same", novelty=0, difference=0, static=True)
            return AssessmentSignal(observation.observation_id, now[0], stagnated=False,
                new_evidence=True)
        controller.assessor.assess = assess
        first = await controller.decide(_observation(path, 0))
        controller.confirm_physical_dispatch(first.candidate_id, first.candidate_trial_id, now[0])
        now[0] += .6
        second = await controller.decide(_observation(path, 1))
        assert not second.release_inputs
        now[0] += .21
        third = await controller.decide(_observation(path, 2))
        return controller, selected, third
    controller, selected, third = asyncio.run(run())
    assert len(selected) == 2
    assert third.candidate_id is not None


def test_indicator_context_buckets_use_declared_ranges_and_boolean_type():
    from harnesses.cpu.adaptive_explorer import AdaptiveExplorer
    assert AdaptiveExplorer._indicator_context_level({"value": 100, "value_type": "numeric",
        "expected_min": 0, "expected_max": 200}) == "mid"
    assert AdaptiveExplorer._indicator_context_level({"value": False,
        "value_type": "boolean", "expected_min": 0, "expected_max": 1}) == "off"
    assert AdaptiveExplorer._indicator_context_level({"value": 50,
        "value_type": "numeric"}) == "unknown_range"


def test_obstacle_semantic_role_populates_obstacle_context_bucket():
    explorer = AdaptiveExplorer()
    explorer.viewport = (100, 100)
    explorer._base_candidates = [{"action": "wait"}]
    explorer.candidates = list(explorer._base_candidates)
    explorer.update_visual_candidates([{"track_id": "player-1", "entity_type": "player",
        "semantic_role": "player", "centroid": (20, 50), "confidence": .9,
        "missed_observations": 0, "timestamp_s": 1}, {"track_id": "wall-1", "entity_type": "wall",
        "semantic_role": "obstacle", "centroid": (80, 50), "confidence": .9,
        "missed_observations": 0, "timestamp_s": 1}], player_position=(20, 50), timestamp_s=1)
    assert "obstacle" in explorer._semantic_context
    assert "obstacle=wall_right_level_near" in explorer._context_key(None)


def test_unreliable_player_track_removes_position_actions_but_keeps_mouse_target():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=12))
    explorer.viewport = (200, 100)
    explorer._base_candidates = [{"_candidate_key": "base:left", "action": "set_keys",
        "keys": ["ArrowLeft"]}]
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight"}
    explorer._allow_mouse = True
    now = 10.0
    bad_player = {"track_id": "bad-player", "entity_type": "player", "semantic_role": "player",
        "centroid": (20, 50), "confidence": .9, "missed_observations": 1,
        "captured_at_monotonic_s": now, "timestamp_s": now}
    target = {"track_id": "gem", "entity_type": "gem", "semantic_role": "resource",
        "centroid": (150, 50), "confidence": .9, "missed_observations": 0,
        "captured_at_monotonic_s": now, "timestamp_s": now}
    explorer.update_visual_candidates([bad_player, target], player_position=(20, 50),
        timestamp_s=now, scene_id="scene")
    keys = [row.get("_candidate_key", "") for row in explorer.candidates]
    assert not any(key.startswith(("approach:", "avoid:")) for key in keys)
    assert "click:resource:gem:gem" in keys
    assert keys[0] == "base:left"


def test_best_valid_player_track_supplies_relative_position_and_losing_track_clears_it():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=12))
    explorer.viewport = (200, 100)
    explorer._base_candidates = []
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight"}
    now = 20.0
    players = [
        {"track_id": "weak", "entity_type": "player", "semantic_role": "player",
         "centroid": (20, 50), "confidence": .6, "missed_observations": 0,
         "captured_at_monotonic_s": now},
        {"track_id": "strong", "entity_type": "player", "semantic_role": "player",
         "centroid": (80, 50), "confidence": .95, "missed_observations": 0,
         "captured_at_monotonic_s": now},
    ]
    target = {"track_id": "gem", "entity_type": "gem", "semantic_role": "resource",
        "centroid": (150, 50), "confidence": .9, "missed_observations": 0,
        "captured_at_monotonic_s": now}
    explorer.update_visual_candidates([*players, target], player_position=(5, 5),
        timestamp_s=now)
    assert explorer._context_dimensions["player"] == "cell_1_1"
    stale = [{**players[1], "missed_observations": 1}]
    explorer.update_visual_candidates([*stale, target], player_position=(80, 50),
        timestamp_s=now + .1)
    assert explorer._context_dimensions["player"] == "unknown"
    assert not any(row.get("_candidate_key", "").startswith("approach:")
        for row in explorer.candidates)


def test_action_effectiveness_adapts_trial_duration() -> None:
    controller = AdaptiveExplorer(ExplorerConfig(durations_s=(0.2, 0.4, 0.8)))
    controller._update_duration_level("move", 0.7, False)
    assert controller.duration_levels["move"] == 1
    controller._update_duration_level("move", 0.8, False)
    assert controller.duration_levels["move"] == 2
    controller._update_duration_level("move", 0.1, True)
    assert controller.duration_levels["move"] == 1


def test_directional_trial_survives_frame_boundaries_before_stagnation_recovery(tmp_path: Path, monkeypatch):
    import harnesses.cpu.adaptive_explorer as module
    from types import SimpleNamespace
    from harnesses.runtime import AssessmentSignal

    path = tmp_path / "screen.png"
    _frame(path, 24)
    now = [50.0]
    monkeypatch.setattr(module.time, "monotonic", lambda: now[0])

    async def run():
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        index = next(i for i, candidate in enumerate(controller.candidates)
                     if candidate.get("action") == "set_keys")
        controller._select = lambda *_args, **_kwargs: (index, "test directional input")
        features = SimpleNamespace(scene_change=False, perceptual_hash="same", novelty=0,
                                    difference=0, static=True)
        async def assess(_previous, observation):
            controller.assessor.last_features = features
            return AssessmentSignal(observation.observation_id, now[0], stagnated=True,
                                    new_evidence=True)
        controller.assessor.assess = assess
        first = await controller.decide(_observation(path, 0))
        controller.confirm_physical_dispatch(first.candidate_id, first.candidate_trial_id, now[0])
        now[0] += .2
        second = await controller.decide(_observation(path, 1))
        return controller, first, second

    controller, first, second = asyncio.run(run())
    assert first.candidate_id == second.candidate_id
    assert controller.last_trial_horizon_s >= .8
    assert not second.release_inputs
    assert controller.recovery_count == 0


def test_directional_evidence_clock_starts_at_confirmed_dispatch(tmp_path: Path, monkeypatch):
    import harnesses.cpu.adaptive_explorer as module
    path = tmp_path / "screen.png"
    _frame(path, 26)
    now = [90.0]
    monkeypatch.setattr(module.time, "monotonic", lambda: now[0])

    async def run():
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        index = next(i for i, candidate in enumerate(controller.candidates)
                     if candidate.get("action") == "set_keys")
        controller._select = lambda *_args, **_kwargs: (index, "direction under test")
        first = await controller.decide(_observation(path, 0))
        selection_time = controller._active_trial_started_at_s
        now[0] += .6  # The next physical execution boundary is delayed.
        assert controller.confirm_physical_dispatch(first.candidate_id,
            first.candidate_trial_id, now[0])
        dispatch_time = controller._active_trial_execution_started_at_s
        now[0] += .6
        second = await controller.decide(_observation(path, 1))
        return controller, first, second, selection_time, dispatch_time

    controller, first, second, selection_time, dispatch_time = asyncio.run(run())
    assert dispatch_time == selection_time + .6
    assert second.candidate_trial_id == first.candidate_trial_id
    assert not second.release_inputs
    assert controller._active_trial_window_started_at_s == dispatch_time


def test_continuing_held_input_renews_only_for_a_new_logical_trial():
    controller = AdaptiveExplorer()
    controller._active_trial_candidate_id = "move-right"
    controller._active_trial_id = "trial-1"
    assert controller.confirm_physical_dispatch("move-right", "trial-1", 100.0)
    assert controller.confirm_physical_dispatch("move-right", "trial-1", 100.2,
        continuing_held_input=True)
    assert controller._active_trial_window_started_at_s == 100.0
    controller._active_trial_id = "trial-2"
    assert controller.confirm_physical_dispatch("move-right", "trial-2", 100.4,
        continuing_held_input=True)
    assert controller._active_trial_window_started_at_s == 100.4


def test_productive_directional_input_keeps_trial_identity_across_evidence_windows(tmp_path: Path, monkeypatch):
    import harnesses.cpu.adaptive_explorer as module
    from types import SimpleNamespace
    from harnesses.runtime import AssessmentSignal

    path = tmp_path / "screen.png"
    _frame(path, 30)
    now = [70.0]
    monkeypatch.setattr(module.time, "monotonic", lambda: now[0])

    async def run():
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        index = next(i for i, candidate in enumerate(controller.candidates)
                     if candidate.get("action") == "set_keys")
        controller._select = lambda *_args, **_kwargs: (index, "productive movement")
        features = SimpleNamespace(scene_change=False, perceptual_hash="moving", novelty=.1,
                                    difference=.1, static=False)
        async def assess(_previous, observation):
            controller.assessor.last_features = features
            return AssessmentSignal(observation.observation_id, now[0], stagnated=False,
                                    progress=.2, new_evidence=True)
        controller.assessor.assess = assess
        first = await controller.decide(_observation(path, 0))
        controller.confirm_physical_dispatch(first.candidate_id, first.candidate_trial_id, now[0])
        original_trial = first.candidate_trial_id
        controller.record_objective_outcome("verified-progress", "beneficial",
            context_key=controller._active_trial_context_key or "unknown",
            candidate_id=first.candidate_id,
            trial_ids=(controller._active_trial_id,), learning_eligible=True,
            attribution_confidence=.95)
        original_start = controller._active_trial_started_at_s
        now[0] += .9
        second = await controller.decide(_observation(path, 1))
        renewed_window = controller._active_trial_window_started_at_s
        controller._end_active_trial("test_complete")
        return controller, first, second, original_trial, original_start, renewed_window

    controller, first, second, trial_id, original_start, renewed_window = asyncio.run(run())
    assert second.candidate_id == first.candidate_id
    assert second.candidate_trial_id == trial_id
    assert not second.release_inputs
    assert original_start == 70.0
    assert renewed_window == 70.9
    assert abs(controller.last_trial_event["actual_duration_s"] - 0.9) < 1e-9
    assert controller.last_trial_event["last_evidence_window_duration_s"] < .01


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
        proposal = await controller.decide(first)
        second = HarnessObservation(
            step_index=1, t=0.2, screenshot_path=path, remaining_s=500,
            episode_id="episode", observation_id="episode:1",
            captured_at_monotonic_s=100.2,
            policy_state={"trusted_evaluator_score": 999999},
            action_outcome=_confirmed_outcome(proposal, controller),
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
        first = await controller.decide(_observation(path, 0))
        await controller.decide(replace(_observation(path, 1),
            action_outcome=_confirmed_outcome(first, controller)))
        assert controller.stats
        await controller.activate(_context(18))
        return controller

    controller = asyncio.run(run())
    assert controller.stats == {}


def test_meaningful_scene_transition_preserves_learned_statistics(tmp_path: Path) -> None:
    dark, light = tmp_path / "dark.png", tmp_path / "light.png"
    _frame(dark, 0)
    _frame(light, 250)

    async def run() -> AdaptiveExplorer:
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        await controller.decide(_observation(dark, 0))
        controller.stats[("ctx|objective=collection", "learned-action")] = [1.5, 3.0]
        controller.objective_reward_stats[("ctx|objective=collection", "learned-action")] = [.8, 1.0, 1.0]
        controller.context_duration_levels[("ctx|objective=collection", "learned-action")] = 2
        controller.set_mechanics_preferences({"learned-action": .4})
        controller.set_effect_preferences({"learned-action": .2})
        controller._active_trial_candidate_id = "old-scene-action"
        controller._active_trial_id = "trial-old-scene"
        controller._active_trial_context_key = "ctx|objective=collection"
        controller._active_trial_started_at_s = time.monotonic() - .1
        controller._active_trial_max_duration_s = .8
        await controller.decide(_observation(light, 1))
        await controller.decide(_observation(light, 2))
        return controller

    controller = asyncio.run(run())
    assert controller.stats[("ctx|objective=collection", "learned-action")] == [1.5, 3.0]
    assert controller.objective_reward_stats[("ctx|objective=collection", "learned-action")] == [.8, 1.0, 1.0]
    assert controller.context_duration_levels[("ctx|objective=collection", "learned-action")] == 2
    assert controller._mechanics_preferences["learned-action"] == .4
    assert controller._effect_preferences["learned-action"] == .2
    assert any(event["kind"] == "scene_transition" and event["learning_preserved"]
               for event in controller._knowledge_events)
    assert any(event.get("interruption_reason") == "confirmed_scene_transition"
               for event in controller._knowledge_events)


def test_context_keys_are_stable_for_visual_animation_and_distinguish_gameplay_state():
    from types import SimpleNamespace
    explorer = AdaptiveExplorer()
    explorer._context_dimensions.update({"objective": "collect_crystals", "lifecycle": "active",
        "player": "cell_1_1", "target": "crystal_right_up_near", "threat": "unknown"})
    first = explorer._context_key(SimpleNamespace(difference=.2, novelty=.8, motion_x=2, motion_y=1))
    # Pixel motion, animation and novelty do not fragment the semantic context.
    second = explorer._context_key(SimpleNamespace(difference=.0, novelty=.1, motion_x=-1, motion_y=0))
    assert first == second
    explorer._context_dimensions["threat"] = "enemy_left_up_near"
    threatened = explorer._context_key(None)
    assert threatened != first
    assert "threat=enemy_left_up_near" in threatened


def test_visual_candidates_populate_structured_gameplay_context():
    explorer = AdaptiveExplorer()
    explorer.viewport = (800, 600)
    entity = {"track_id": "coin-4", "entity_type": "coin", "semantic_role": "resource",
        "centroid": (600, 300), "confidence": .95, "missed_observations": 0, "timestamp_s": 1}
    player = {"track_id": "player-1", "entity_type": "player", "semantic_role": "player",
        "centroid": (200, 300), "confidence": .9, "missed_observations": 0, "timestamp_s": 1}
    explorer.update_visual_candidates([entity, player], player_position=(200, 300),
        lifecycle_state="active", objective_id="collect", health_value=.8,
        indicator_states={"crystals": 3}, timestamp_s=1,
        gameplay_context={"strategy": "approach resource", "execution": "cpu",
            "mechanics": ["arrows move"], "controls": ["ArrowLeft", "ArrowRight"]})
    first = explorer._context_key(None)
    assert "objective=collect" in first and "lifecycle=active" in first
    assert "target=coin_right_level_far" in first and "health=high" in first
    assert "strategy=approach_resource" in first and "mechanics=arrows_move" in first
    player = {**player, "centroid": (205, 305), "timestamp_s": 1.2}
    explorer.update_visual_candidates([entity, player], player_position=(205, 305),
        lifecycle_state="active", objective_id="collect", health_value=.8,
        indicator_states={"crystals": 3}, timestamp_s=1.2,
        gameplay_context={"strategy": "approach resource", "execution": "cpu",
            "mechanics": ["arrows move"], "controls": ["ArrowLeft", "ArrowRight"]})
    assert explorer._context_key(None) == first
    explorer.update_visual_candidates([entity, player], player_position=(205, 305),
        lifecycle_state="active", objective_id="survive", health_value=.8,
        timestamp_s=1.4)
    assert explorer._context_key(None) != first


def test_positive_objective_progress_keeps_productive_trial_despite_visual_stagnation(tmp_path: Path):
    from types import SimpleNamespace
    from harnesses.runtime import AssessmentSignal
    path = tmp_path / "screen.png"
    _frame(path, 10)

    async def run():
        controller = AdaptiveExplorer(ExplorerConfig(objective_reward_enabled=True))
        await controller.activate(_context())
        features = SimpleNamespace(scene_change=False, perceptual_hash="0000000000000000",
            novelty=0.0, difference=0.0)
        controller.assessor.last_features = features
        async def assess(_previous, observation):
            controller.assessor.last_features = features
            return AssessmentSignal(observation.observation_id,
                observation.captured_at_monotonic_s or observation.t,
                stagnated=True, new_evidence=True)
        controller.assessor.assess = assess
        first = await controller.decide(_observation(path, 0))
        original = first.candidate_id
        accepted = controller.apply_objective_reward(event_id="progress-1", candidate_id=original,
            context_key=first.candidate_context_key, reward=.7, confidence=.9,
            source_observation_id="obs-1", trial_ids=(first.candidate_trial_id,),
            physical_dispatch_ids=("dispatch-1",))
        assert accepted
        second = await controller.decide(_observation(path, 1))
        return controller, original, second

    controller, original, second = asyncio.run(run())
    assert second.candidate_id == original
    assert controller.last_trial_event["event"] == "started"


def test_small_animation_does_not_create_scene_transition_or_clear_context_learning(tmp_path: Path):
    plain, animated = tmp_path / "plain.png", tmp_path / "animated.png"
    _frame(plain, 12)
    _frame(animated, 12, stripe=True)

    async def run():
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        await controller.decide(_observation(plain, 0))
        controller.stats[("ctx|objective=collection", "move")] = [.5, 1.0]
        await controller.decide(_observation(animated, 1))
        await controller.decide(_observation(animated, 2))
        return controller

    controller = asyncio.run(run())
    assert controller._scene_generation == 0
    assert controller.stats[("ctx|objective=collection", "move")] == [.5, 1.0]


def test_contradictory_objective_evidence_records_context_revalidation():
    explorer = AdaptiveExplorer(ExplorerConfig(objective_reward_enabled=True))
    candidate = "move-right"
    assert explorer.apply_objective_reward(event_id="positive", candidate_id=candidate,
        context_key="ctx|objective=reach_exit", reward=.6, confidence=.9,
        source_observation_id="o1", trial_ids=("t1",), physical_dispatch_ids=("d1",))
    assert explorer.apply_objective_reward(event_id="negative", candidate_id=candidate,
        context_key="ctx|objective=reach_exit", reward=-.6, confidence=.9,
        source_observation_id="o2", trial_ids=("t2",), physical_dispatch_ids=("d2",))
    event = next(item for item in explorer._knowledge_events
        if item["kind"] == "context_knowledge_invalidated")
    assert event["reward_event_id"] == "negative"
    assert event["reason"] == "contradictory attributed objective evidence"


def test_hierarchical_context_reuses_compatible_learning_and_duration():
    explorer = AdaptiveExplorer()
    action_id = "action:approach-crystal"
    context = "ctx|objective=collect|lifecycle=active|target=crystal_right_near|threat=unknown|player=cell_2_1|strategy=unknown|execution=cpu|health=unknown|indicators=unknown|mechanics=unknown|controls=arrows"
    generalization = "ctx|objective=collect|lifecycle=active|target=crystal_right_near|threat=unknown"
    explorer.stats[(generalization, action_id)] = [.9, 2.0]
    explorer.context_duration_levels[(generalization, action_id)] = 1
    learned = explorer._trial_stat(context, action_id)
    assert learned == [.63, 1.4]  # 70% context transfer confidence.
    assert explorer._duration_level(context, action_id) == 1
    chain = explorer._context_chain(context)
    assert chain.index(generalization) < chain.index("ctx|objective=collect")


def test_fresh_tactical_recommendation_interrupts_active_trial(tmp_path: Path):
    path = tmp_path / "screen.png"
    _frame(path, 40)

    async def run():
        controller = AdaptiveExplorer()
        await controller.activate(_context())
        controller._select = lambda context, force_explore: (0, "test baseline")
        first = await controller.decide(_observation(path, 0))
        active = first.candidate_id
        tactical_index = next(index for index, candidate in enumerate(controller.candidates)
            if controller._action_id(index, candidate) != active)
        tactical_id = controller._action_id(tactical_index, controller.candidates[tactical_index])
        # Even with equal CPU scores, a fresh, explicitly preferred tactical
        # action must be allowed to reach execution for bounded outcome learning.
        controller._score_candidate = lambda *_args, **_kwargs: {"final_score": 0.0}
        controller.set_tactical_recommendation(tactical_id, weight=.28,
            authority="preferred")
        second = await controller.decide(_observation(path, 1))
        return controller, active, tactical_id, second

    controller, active, tactical_id, proposal = asyncio.run(run())
    assert active != tactical_id
    assert proposal.candidate_id == tactical_id
    assert proposal.release_inputs
    interrupted = next(event for event in reversed(controller._knowledge_events)
        if event.get("kind") == "trial_interrupted")
    assert interrupted["interruption_reason"] == "fresh_tactical_recommendation"
    assert interrupted["replacement_candidate_id"] == tactical_id
    assert controller._decision_index == 2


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


def test_repeated_visual_state_triggers_recovery_and_alternative(tmp_path: Path, monkeypatch) -> None:
    import harnesses.cpu.adaptive_explorer as module
    path = tmp_path / "screen.png"
    _frame(path, 55)
    now = [80.0]
    monkeypatch.setattr(module.time, "monotonic", lambda: now[0])

    async def run():
        controller = AdaptiveExplorer(ExplorerConfig(seed=11, stagnation_window=3))
        await controller.activate(_context())
        controller.candidates = [
            {"_candidate_key": "test-left", "action": "set_keys", "keys": ["ArrowLeft"]},
            {"_candidate_key": "test-right", "action": "set_keys", "keys": ["ArrowRight"]},
        ]
        first_id = controller._action_id(0, controller.candidates[0])
        controller._select = lambda _context, force_explore: (
            (1 if controller._avoid_candidate_once == first_id else 0),
            "stagnation recovery alternative" if force_explore else "initial direction")
        proposals = []
        for index in range(5):
            proposal = await controller.decide(_observation(path, index))
            proposals.append(proposal)
            if proposal.candidate_id and proposal.candidate_trial_id:
                controller.confirm_physical_dispatch(proposal.candidate_id,
                    proposal.candidate_trial_id, now[0])
            now[0] += .2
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
         "centroid": (600, 300)},
        {"track_id": "player:1", "entity_type": "player", "semantic_role": "player",
         "centroid": (200, 300), "confidence": .9, "missed_observations": 0,
         "timestamp_s": 1.0}], player_position=(200, 300), health_value=1.0,
        timestamp_s=1.0)
    first = {item["id"]: item["action"] for item in explorer.action_candidates()}
    assert any(action["action"] == "click" for action in first.values())
    click_id = next(key for key, action in first.items() if action["action"] == "click")
    approach_id = next(key for key, action in first.items() if action.get("key") == "ArrowRight")
    explorer.stats[("moving:novel", approach_id)] = [1.0, 2.0]
    explorer.update_visual_candidates([
        {"track_id": "entity:7", "entity_type": "coin", "semantic_role": "resource",
         "centroid": (640, 300)},
        {"track_id": "player:1", "entity_type": "player", "semantic_role": "player",
         "centroid": (200, 300), "confidence": .9, "missed_observations": 0,
         "timestamp_s": 2.0}], player_position=(200, 300), health_value=.8,
        timestamp_s=2.0)
    second = {item["id"]: item["action"] for item in explorer.action_candidates()}
    assert click_id in second
    assert approach_id in second
    assert second[click_id]["x"] != first[click_id]["x"]
    assert explorer._trial_stat("moving:novel:right:stilly:roles=resource", approach_id)[1] == 1.1
    assert explorer.last_survival_signal.health_loss
    assert "health-loss" in explorer._semantic_context


def test_semantic_action_id_handles_missing_public_info():
    explorer = AdaptiveExplorer(ExplorerConfig())
    explorer._last_observation = _observation(Path("unused"), 0)
    explorer._last_observation = replace(explorer._last_observation, public_info=None)

    identity = explorer._semantic_action_id({"action": "mouse_move", "x": .5,
        "y": .5, "coordinate_space": "normalized"})

    assert identity.startswith("effect:")


def test_tactical_entity_candidate_refreshes_coordinates_and_expires_when_track_stales():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=8))
    explorer.viewport = (800, 600)
    explorer._base_candidates = [{"_candidate_key": "static", "action": "wait"}]
    explorer.candidates = list(explorer._base_candidates)
    explorer._allow_mouse = True
    now = time.monotonic()
    entity = {"track_id": "gem-1", "entity_type": "gem", "semantic_role": "resource",
        "centroid": (200, 100), "confidence": .9, "missed_observations": 0, "timestamp_s": now}
    player = {"track_id": "player-1", "entity_type": "player", "semantic_role": "player",
        "centroid": (400, 300), "confidence": .9, "missed_observations": 0, "timestamp_s": now}
    explorer.update_visual_candidates([entity, player], timestamp_s=now)
    candidate_id = explorer.register_tactical_candidate({"action": "click", "x": .25,
        "y": .16, "coordinate_space": "normalized"}, semantic_key="entity:interact:gem-1",
        target_entity_id="gem-1", target_entity_mode="interact")
    assert candidate_id is not None
    moved = {**entity, "centroid": (600, 500), "timestamp_s": now + .2}
    explorer.update_visual_candidates([moved, {**player, "timestamp_s": now + .2}], timestamp_s=now + .2)
    tactical = next(row for row in explorer.candidates
        if row.get("_candidate_key") == "tactical:entity:interact:gem-1")
    assert tactical["x"] == .75 and tactical["y"] == 500 / 600
    explorer.update_visual_candidates([], timestamp_s=now + .9)
    assert "tactical:entity:interact:gem-1" not in explorer._tactical_candidates



def test_noncontinuous_threat_action_uses_avoid_candidate_identity():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=12))
    explorer.viewport = (800, 600)
    explorer._base_candidates = [{"action": "wait", "duration": .2}]
    explorer.candidates = list(explorer._base_candidates)
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight"}
    explorer._continuous_keys = set()
    now = time.monotonic()
    explorer.update_visual_candidates([
        {"track_id": "enemy:tracked:17", "entity_type": "moving_entity",
         "semantic_role": "threat", "centroid": (700, 300), "confidence": .9,
         "missed_observations": 0, "captured_at_monotonic_s": now},
        {"track_id": "player:tracked:2", "entity_type": "player",
         "semantic_role": "player", "centroid": (200, 300), "confidence": .9,
         "missed_observations": 0, "captured_at_monotonic_s": now},
    ], timestamp_s=now, generate_candidates=True)
    avoid = next(row for row in explorer.candidates
        if str(row.get("_candidate_key", "")).startswith("avoid:threat:moving_entity:"))
    assert avoid["action"] == "press_key"
    assert avoid["_candidate_key"].endswith("enemy:tracked:17")
    assert avoid["_entity_track_id"] == "enemy:tracked:17"
    assert not any(str(row.get("_candidate_key", "")).startswith("approach:threat:")
        for row in explorer.candidates)


def test_v102_cpu_adds_short_horizon_multi_threat_spatial_candidate():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=12))
    explorer.viewport = (800, 600)
    explorer._base_candidates = [{"_candidate_key": "wait", "action": "wait", "duration": .2}]
    explorer.candidates = list(explorer._base_candidates)
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"}
    now = time.monotonic()
    player = {"track_id": "player", "entity_type": "player", "semantic_role": "player",
        "centroid": (200.0, 300.0), "velocity": (0.0, 0.0), "confidence": .95,
        "missed_observations": 0, "captured_at_monotonic_s": now}
    threats = [
        {"track_id": "threat-a", "entity_type": "enemy", "semantic_role": "threat",
         "centroid": (240.0, 300.0), "velocity": (-10.0, 0.0), "confidence": .9,
         "missed_observations": 0, "captured_at_monotonic_s": now},
        {"track_id": "threat-b", "entity_type": "hazard", "semantic_role": "threat",
         "centroid": (200.0, 340.0), "velocity": (0.0, -8.0), "confidence": .9,
         "missed_observations": 0, "captured_at_monotonic_s": now},
    ]
    explorer.update_visual_candidates([player, *threats], timestamp_s=now,
        generate_candidates=True, spatial_control=True)
    plan = next(row for row in explorer.candidates
        if str(row.get("_candidate_key", "")).startswith("spatial-plan:"))
    assert plan["_evaluated_sequences"] > 1
    assert plan["_minimum_threat_distance_px"] >= 0
    assert plan["_entity_semantic_role"] == "spatial_control"
    assert any(str(row.get("candidate_key", "")).startswith("spatial-plan:")
        for row in explorer.last_visual_candidate_diagnostics["generated"])
    explorer.candidates = [explorer._base_candidates[0], plan]
    selected, rationale = explorer._select(
        "ctx|objective=survive|lifecycle=active", force_explore=False)
    assert str(explorer.candidates[selected].get("_candidate_key", "")).startswith("spatial-plan:")
    assert "entity-candidate coverage" in rationale


def test_late_candidate_boundary_hook_runs_after_context_and_can_affect_selection(tmp_path: Path):
    path = tmp_path / "boundary.png"
    _frame(path, 33)

    async def run():
        explorer = AdaptiveExplorer(ExplorerConfig(seed=2, max_actions=8))
        await explorer.activate(_context())
        explorer.viewport = (800, 600)
        explorer._base_candidates = [{"_candidate_key": "wait", "action": "wait", "duration": .2}]
        explorer.candidates = list(explorer._base_candidates)
        explorer._allow_mouse = True
        order = []
        def prepare(_signal, _scene):
            order.append("context")
        def refresh(_signal, scene):
            order.append("candidate_boundary")
            stamp = time.monotonic()
            explorer.update_visual_candidates([{"track_id": "entity:late:target:1",
                "entity_type": "target", "semantic_role": "resource", "centroid": (600, 300),
                "confidence": .9, "missed_observations": 0,
                "captured_at_monotonic_s": stamp, "episode_id": "test",
                "scene_id": scene}], timestamp_s=stamp, scene_id=scene, generate_candidates=True)
        proposal = await explorer.decide(_observation(path, 0), before_select=prepare,
            before_action_selection=refresh)
        return order, proposal, explorer.last_decision_stages_s
    order, proposal, stages = asyncio.run(run())
    assert order == ["context", "candidate_boundary"]
    assert proposal.candidate_id == "action:semantic:click:resource:target:entity:late:target:1"
    assert {"visual_assessment", "context_and_guidance", "candidate_refresh",
            "action_selection", "total"} <= stages.keys()

def test_primitive_candidates_receive_physical_execution_coverage_before_reuse():
    explorer = AdaptiveExplorer(ExplorerConfig(seed=3, max_actions=24))
    asyncio.run(explorer.activate(_context()))
    assert len(explorer._base_candidates) > 2
    selected_indices = []
    for trial_number in range(len(explorer._base_candidates)):
        index, rationale = explorer._select("ctx|objective=unknown", force_explore=False)
        assert "primitive coverage" in rationale
        selected_indices.append(index)
        candidate_id = explorer._action_id(index, explorer.candidates[index])
        trial_id = f"trial-{trial_number}"
        explorer._active_trial_action = index
        explorer._active_trial_candidate_id = candidate_id
        explorer._active_trial_id = trial_id
        assert explorer.confirm_physical_dispatch(candidate_id, trial_id, 100 + trial_number)
        assert candidate_id in explorer._physically_dispatched_candidate_ids
    assert selected_indices == list(range(len(explorer._base_candidates)))
    assert len(set(selected_indices)) == len(explorer._base_candidates)


def test_visual_opportunities_instantiate_all_applicable_reusable_behaviors():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=32))
    explorer.viewport = (400, 200)
    now = time.monotonic()
    player = {"track_id": "p1", "entity_type": "avatar", "semantic_role": "player",
        "centroid": (40, 40), "confidence": .95, "missed_observations": 0,
        "captured_at_monotonic_s": now, "velocity": (0.0, 0.0)}
    target = {"track_id": "coin-1", "entity_type": "coin", "semantic_role": "resource",
        "centroid": (180, 40), "confidence": .9, "missed_observations": 0,
        "captured_at_monotonic_s": now, "velocity": (10.0, 0.0)}
    threat = {"track_id": "hazard-1", "entity_type": "hazard", "semantic_role": "threat",
        "centroid": (40, 100), "confidence": .9, "missed_observations": 0,
        "captured_at_monotonic_s": now, "velocity": (0.0, -10.0)}
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"}
    explorer._base_candidates = [{"_candidate_key": "primitive:left", "action": "press_key", "key": "ArrowLeft"}]
    explorer.candidates = list(explorer._base_candidates)
    context = {"objective": "collect coins", "scene_id": "scene-1",
        "navigation_path": [(1, 1), (3, 1)], "navigation_cell_size_px": 40,
        "productive_interactions": [{"action": "press_key", "key": "Space"}]}
    explorer.update_visual_candidates([player, target, threat], player_position=player["centroid"],
        player_velocity=player["velocity"], timestamp_s=now, objective_id="objective-1",
        objective_region=(.3, .3, .2, .2), scene_id="scene-1", episode_id="episode-1",
        gameplay_context=context)
    keys = {row.get("_candidate_key") for row in explorer.candidates}
    behavior_keys = {key for key in keys if key.startswith("behavior:")}
    for kind in ("follow_target", "avoid_threat", "intercept_target",
                 "maintain_position", "repeat_interaction", "follow_path"):
        assert any(key.startswith(f"behavior:{kind}:") for key in behavior_keys), kind


def test_new_applicable_behavior_interrupts_unproductive_primitive_after_minimum_trial(
        tmp_path: Path, monkeypatch):
    from harnesses.runtime import AssessmentSignal
    import harnesses.cpu.adaptive_explorer as module

    path = tmp_path / "screen.png"
    _frame(path, 51)
    monkeypatch.setattr(module.time, "monotonic", lambda: 10.0)
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=8))
    primitive = {"_candidate_key": "primitive:left", "action": "press_key", "key": "ArrowLeft"}
    behavior = {"_candidate_key": "behavior:follow_target:coin:goal:coin-1",
        "_behavior_type": "follow_target", "action": "press_key", "key": "ArrowRight"}
    explorer._base_candidates = [primitive]
    explorer.candidates = [primitive, behavior]
    primitive_id = explorer._action_id(0, primitive)
    explorer._active_trial_action = 0
    explorer._active_trial_candidate_id = primitive_id
    explorer._active_trial_id = "primitive-trial"
    explorer._active_trial_context_key = "ctx|objective=goal"
    explorer._active_trial_started_at_s = 9.0
    explorer._active_trial_execution_started_at_s = 9.0
    explorer._active_trial_window_started_at_s = 9.0
    explorer._active_trial_max_duration_s = 5.0
    explorer._active_trial_remaining = 10
    explorer._active_trial_last_rerank_at_s = 9.0
    explorer._last_signal = AssessmentSignal("episode:2", 10.0, stagnated=False,
        new_evidence=True)
    explorer._last_features = None
    observation = _observation(path, 2)

    proposal = explorer.select_from_assessment(observation)

    assert proposal.candidate_id == explorer._action_id(1, behavior)
    assert "entity-candidate coverage" in proposal.decision.note


def test_behavior_identity_is_stable_across_action_changes_and_beats_primitive_coverage():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=8))
    explorer._base_candidates = [
        {"_candidate_key": "primitive:left", "action": "press_key", "key": "ArrowLeft"},
        {"_candidate_key": "primitive:right", "action": "press_key", "key": "ArrowRight"}]
    candidate = {"_candidate_key": "behavior:follow_target:coin:goal:coin-1",
        "action": "press_key", "key": "ArrowRight", "_behavior_objective_id": "goal"}
    explorer.candidates = [*explorer._base_candidates, candidate]
    behavior_id = explorer._action_id(2, candidate)
    context = "ctx|objective=goal"
    explorer.objective_reward_stats[(context, behavior_id)] = [2.0, 2.0, 2.0]
    index, reason = explorer._select(context, force_explore=False)
    assert index == 2
    assert "productive behavior" in reason
    changed = {**candidate, "key": "ArrowUp"}
    assert explorer._action_id(2, changed) == behavior_id


def test_strategic_behavior_selection_survives_coverage_and_primitive_exploration():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=8))
    explorer._base_candidates = [
        {"_candidate_key": "primitive:left", "action": "press_key", "key": "ArrowLeft"},
        {"_candidate_key": "primitive:right", "action": "press_key", "key": "ArrowRight"}]
    player = {"track_id": "player-1", "entity_type": "player", "semantic_role": "player",
        "centroid": (40.0, 40.0), "velocity": (0.0, 0.0), "confidence": .95,
        "missed_observations": 0, "captured_at_monotonic_s": time.monotonic()}
    target = {"track_id": "coin-1", "entity_type": "coin", "semantic_role": "resource",
        "centroid": (180.0, 40.0), "velocity": (0.0, 0.0), "confidence": .9,
        "missed_observations": 0, "captured_at_monotonic_s": time.monotonic()}
    proposal = {"behavior_type": "follow_target", "objective": "collect coin",
        "target_entity_type": "coin", "controls": {"right": "ArrowRight"},
        "parameters": {"duration_s": .2}, "completion_condition": {}, "failure_condition": {},
        "_target_track_id": "coin-1"}
    explorer.update_visual_candidates([player, target], player_position=player["centroid"],
        timestamp_s=time.monotonic(), objective_id="collect", scene_id="scene-1",
        gameplay_context={"execution_mechanism": "behavior"}, reusable_behavior=proposal)
    behavior_index = next(index for index, candidate in enumerate(explorer.candidates)
        if candidate.get("_behavior_source") == "strategic_proposal")
    behavior_id = explorer._action_id(behavior_index, explorer.candidates[behavior_index])
    assert explorer._strategic_behavior_candidate_id == behavior_id
    explorer._physically_dispatched_candidate_ids.add(behavior_id)

    # With strategic behavior ownership, the next proposal must continue to
    # select that behavior even after coverage no longer applies.
    selected, rationale = explorer._select("ctx|objective=collect", force_explore=True)
    assert explorer._action_id(selected, explorer.candidates[selected]) == behavior_id
    assert "strategic behavior" in rationale


def test_strategic_behavior_uses_target_region_to_resolve_same_type_entities():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=12))
    explorer.viewport = (400, 200)
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"}
    now = time.monotonic()
    player = {"track_id": "player", "entity_type": "player", "semantic_role": "player",
        "centroid": (30.0, 100.0), "velocity": (0.0, 0.0), "confidence": .95,
        "missed_observations": 0, "captured_at_monotonic_s": now}
    left = {"track_id": "coin-left", "entity_type": "coin", "semantic_role": "resource",
        "centroid": (100.0, 100.0), "velocity": (0.0, 0.0), "confidence": .9,
        "missed_observations": 0, "captured_at_monotonic_s": now}
    right = {**left, "track_id": "coin-right", "centroid": (330.0, 100.0)}
    proposal = {"behavior_type": "follow_target", "objective": "collect right coin",
        "target_entity_type": "coin", "target_region": [.75, .35, .2, .3],
        "controls": {"right": "ArrowRight"}, "parameters": {"duration_s": .2},
        "completion_condition": {}, "failure_condition": {}}
    explorer._base_candidates = [{"_candidate_key": "primitive:left",
        "action": "press_key", "key": "ArrowLeft"}]
    explorer.update_visual_candidates([player, left, right], player_position=player["centroid"],
        timestamp_s=now, objective_id="collect", gameplay_context={
            "execution_mechanism": "behavior"}, reusable_behavior=proposal)
    candidate = next(row for row in explorer.candidates
        if row.get("_behavior_source") == "strategic_proposal")
    assert candidate["_behavior_target_track_id"] == "coin-right"


def test_strategic_behavior_is_rejected_when_objective_is_stale_but_cpu_behavior_is_current():
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=12))
    explorer.viewport = (400, 200)
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight"}
    now = time.monotonic()
    player = {"track_id": "player", "entity_type": "player", "semantic_role": "player",
        "centroid": (30.0, 100.0), "velocity": (0.0, 0.0), "confidence": .95,
        "missed_observations": 0, "captured_at_monotonic_s": now}
    target = {"track_id": "coin", "entity_type": "coin", "semantic_role": "resource",
        "centroid": (300.0, 100.0), "velocity": (0.0, 0.0), "confidence": .9,
        "missed_observations": 0, "captured_at_monotonic_s": now}
    stale = {"behavior_type": "follow_target", "objective": "begin the run",
        "objective_id": "begin", "target_entity_type": "coin",
        "controls": {"right": "ArrowRight"}, "parameters": {"duration_s": .2},
        "completion_condition": {}, "failure_condition": {}, "_target_track_id": "coin"}
    explorer.update_visual_candidates([player, target], timestamp_s=now,
        objective_id="collect", scene_id="scene", episode_id="episode",
        gameplay_context={"objective": "collect the coin", "scene_id": "scene"},
        reusable_behavior=stale)
    assert not any(row.get("_behavior_source") == "strategic_proposal"
        for row in explorer.candidates)
    current = next(row for row in explorer.candidates
        if row.get("_behavior_type") == "follow_target")
    assert current["_behavior_objective_id"] == "collect"
    assert current["_behavior_objective"] == "collect the coin"


@pytest.mark.parametrize(("kind", "role", "target_velocity", "expected_key"), [
    ("follow_target", "resource", (0.0, 0.0), "ArrowRight"),
    ("avoid_threat", "threat", (0.0, 0.0), "ArrowLeft"),
    ("intercept_target", "resource", (30.0, 0.0), "ArrowRight"),
    ("maintain_position", "objective", (0.0, 0.0), "ArrowRight"),
    ("repeat_interaction", "none", (0.0, 0.0), "Space"),
    ("follow_path", "none", (0.0, 0.0), "ArrowRight"),
])
def test_each_reusable_behavior_is_instantiated_selected_and_dispatch_confirmed(
        kind, role, target_velocity, expected_key):
    explorer = AdaptiveExplorer(ExplorerConfig(max_actions=16))
    explorer.viewport = (400, 200)
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"}
    now = time.monotonic()
    player = {"track_id": "p1", "entity_type": "player", "semantic_role": "player",
        "centroid": (40.0, 40.0), "velocity": (0.0, 0.0), "confidence": .95,
        "missed_observations": 0, "captured_at_monotonic_s": now}
    entities = [player]
    if role != "none":
        track = {"track_id": "target-1", "entity_type": "coin" if role != "threat" else "hazard",
            "semantic_role": role, "centroid": ((60.0, 40.0) if role == "threat" else
                (180.0, 40.0) if role != "objective" else (300.0, 40.0)),
            "velocity": target_velocity, "confidence": .9, "missed_observations": 0,
            "captured_at_monotonic_s": now}
        entities.append(track)
    explorer._base_candidates = [{"_candidate_key": "primitive:left",
        "action": "press_key", "key": "ArrowLeft"}]
    explorer.candidates = list(explorer._base_candidates)
    context = {"objective": "advance to the visible destination", "scene_id": "scene-1"}
    if kind == "repeat_interaction":
        context["productive_interactions"] = [{"action": "press_key", "key": "Space"}]
    if kind == "follow_path":
        context.update({"navigation_path": [(1, 1), (4, 1)],
            "navigation_cell_size_px": 40})
    explorer.update_visual_candidates(entities,
        player_position=player["centroid"] if kind != "repeat_interaction" else None,
        objective_region=(.65, .15, .2, .2) if kind == "maintain_position" else None,
        timestamp_s=now, objective_id="objective-1", scene_id="scene-1",
        episode_id="episode-1", gameplay_context=context)
    behavior = next(row for row in explorer.candidates
        if row.get("_behavior_type") == kind)
    explorer._base_candidates = [explorer._base_candidates[0]]
    explorer.candidates = [explorer._base_candidates[0], behavior]
    index, rationale = explorer._select("ctx|objective=objective-1", force_explore=False)
    assert index == 1 and "entity-candidate coverage" in rationale
    selected = explorer.candidates[index]
    action_keys = ([selected["key"]] if selected.get("key") else selected.get("keys", []))
    assert expected_key in action_keys
    from agents.gga_adapter import canonical_actions_to_gga
    from tools.gga_runtime import discover_official_gga_runtime
    runtime = discover_official_gga_runtime().activate()
    gga_action = canonical_actions_to_gga([selected], runtime=runtime,
        width=explorer.viewport[0], height=explorer.viewport[1])
    assert gga_action.tool != "skip"
    runtime.protocol.validate(gga_action.tool, gga_action.params,
        explorer.viewport[0], explorer.viewport[1])
    candidate_id = explorer._action_id(index, selected)
    explorer._active_trial_action = index
    explorer._active_trial_candidate_id = candidate_id
    explorer._active_trial_id = f"trial-{kind}"
    assert explorer.confirm_physical_dispatch(candidate_id, f"trial-{kind}", now + .1)
