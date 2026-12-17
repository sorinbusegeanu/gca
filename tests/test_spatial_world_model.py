import json
from pathlib import Path
import threading
import time
from PIL import Image, ImageDraw
from types import SimpleNamespace
import pytest

from harnesses.cpu.spatial import (
    SpatialWorldModel,
    SpatialUpdateWorker,
    capability_evidence,
    estimate_interception,
    estimate_time_to_collision,
    find_grid_path,
)


def test_resource_ledger_tracks_fresh_inventory_costs_and_visible_replenishment():
    from harnesses.cpu.spatial import ResourceLedger
    ledger = ResourceLedger(reserve_fraction=.1)
    def reading(observation_id, value, *, replenishment=False, captured=None):
        return {"resource_id":"energy", "value":value, "capacity":10,
            "confidence":.9, "observation_id":observation_id,
            "captured_at_monotonic_s":captured if captured is not None else float(observation_id[1:]),
            "visual_provenance":"screenshot_indicator_read", "visible":True,
            "replenishment_visible":replenishment}

    first = ledger.observe([reading("o1", 8)], observation_id="o1", timestamp_s=1.0)
    assert first["accepted"] == 1
    assert ledger.available_budgets(1.0) == {"energy":7.0}
    spent = ledger.observe([reading("o2", 6)], observation_id="o2", timestamp_s=2.0,
        confirmed_action_id="execution-1", confirmed_action_time_s=1.5)
    assert spent["changes"] == [{"resource_id":"energy", "delta":-2.0,
        "action_id":"execution-1", "direction":None, "replenished":False,
        "observation_id":"o2"}]
    assert ledger.action_cost("execution-1", "energy") == {"mean":2.0,"samples":1.0}
    replenished = ledger.observe([reading("o3", 8, replenishment=True)],
        observation_id="o3", timestamp_s=3.0)
    assert replenished["changes"][0]["replenished"] is True
    assert ledger.available_budgets(4.1) == {}


def test_resource_ledger_accepts_typed_current_visual_readings():
    from harnesses.cpu.spatial import ResourceLedger, ResourceObservation
    ledger = ResourceLedger()
    result = ledger.observe([ResourceObservation("fuel", 3, 5, .8,
        "obs-1", 10.0, "screenshot_indicator_read")],
        observation_id="obs-1", timestamp_s=10.0)
    assert result["accepted"] == 1
    assert ledger.available_budgets(10.0) == {"fuel":2.5}


def test_resource_ledger_keeps_unknown_or_stale_readings_out_of_route_budgets():
    from harnesses.cpu.spatial import ResourceLedger
    ledger = ResourceLedger()
    invalid = {"resource_id":"fuel", "value":0, "capacity":10, "confidence":.9,
        "observation_id":"old", "captured_at_monotonic_s":1.0,
        "visual_provenance":"screen", "visible":True}
    result = ledger.observe([invalid], observation_id="now", timestamp_s=5.0)
    assert result["accepted"] == 0 and result["rejected"] == 1
    assert ledger.available_budgets(5.0) == {}


def test_resource_ledger_accepts_fresh_async_visual_value_with_source_provenance():
    from harnesses.cpu.spatial import ResourceLedger
    ledger = ResourceLedger(max_age_s=.6)
    async_reading = {"resource_id":"fuel", "value":6, "capacity":10,
        "confidence":.9, "observation_id":"source-frame-4",
        "captured_at_monotonic_s":10.0, "visual_provenance":"async_vllm_current_screenshot",
        "visible":True, "async_visual_semantic":True}
    accepted = ledger.observe([async_reading], observation_id="current-frame-5", timestamp_s=10.4)
    assert accepted["accepted"] == 1
    assert ledger.available_budgets(10.4) == {"fuel":5.0}
    assert ledger.source_observation_ids() == {"fuel":"source-frame-4"}
    expired = ledger.observe([{**async_reading, "value":7}],
        observation_id="current-frame-6", timestamp_s=10.7)
    assert expired["accepted"] == 0


def test_resource_ledger_learns_directional_action_cost_and_path_budget_uses_it():
    from harnesses.cpu.spatial import ResourceLedger
    ledger = ResourceLedger(reserve_fraction=0)
    def row(oid, value, captured):
        return {"resource_id":"energy", "value":value, "capacity":10,
            "confidence":.9, "observation_id":oid,
            "captured_at_monotonic_s":captured,
            "visual_provenance":"screenshot_hud", "visible":True}
    ledger.observe([row("o1", 8, 1.0)], observation_id="o1", timestamp_s=1.0)
    ledger.observe([row("o2", 6, 2.0)], observation_id="o2", timestamp_s=2.0,
        confirmed_action_id="exec-1", confirmed_action_time_s=1.5,
        confirmed_action={"action":"press_key", "key":"ArrowRight"})
    costs = ledger.directional_costs()
    assert costs == {"right":{"energy":2.0}}
    path = find_grid_path((0, 0), (1, 0), width=2, height=1,
        resource_budgets={"energy":1}, directional_resource_use=costs)
    assert path == []


def test_visual_semantics_merge_only_when_current_and_provenance_matched():
    from harnesses.cpu.spatial import merge_current_semantic_entities
    provisional = [{"track_id":"p", "centroid":(10, 10), "velocity":(0, 0),
        "semantic_role":"unknown", "confidence":.8}]
    results = {"semantic_entities":[
        {"track_id":"p", "semantic_role":"player", "centroid":(11, 10),
         "confidence":.9, "observation_id":"o2", "episode_id":"e", "scene_id":"s",
         "semantic_source_observation_id":"o1"},
        {"track_id":"stale", "semantic_role":"threat", "centroid":(40, 40),
         "confidence":.99, "observation_id":"o1"},
        {"track_id":"uncertain", "semantic_role":"resource", "centroid":(50, 50),
         "confidence":.3, "observation_id":"o2"},
        {"track_id":"ammo", "entity_type":"ammunition", "semantic_role":"resource",
         "centroid":(60, 50), "confidence":.9, "observation_id":"o2",
         "resource_value":4, "capacity":8, "visible":True},
    ]}
    rows = merge_current_semantic_entities(provisional, results,
        observation_id="o2", episode_id="e", scene_id="s", timestamp_s=2.0)
    assert len(rows) == 2
    assert rows[0]["semantic_role"] == "player"
    assert rows[0]["centroid"] == (11, 10)
    assert rows[0]["semantic_provenance"] == "current_visual_semantic_observation"
    assert rows[0]["semantic_source_observation_id"] == "o1"
    assert results["resource_indicators"][0]["resource_id"] == "ammunition"
    assert results["resource_indicators"][0]["value"] == 4


def test_resource_directional_cost_ignores_ambiguous_or_nonmovement_action():
    from harnesses.cpu.spatial import ResourceLedger
    ledger = ResourceLedger(reserve_fraction=0)
    def row(oid, value, captured):
        return {"resource_id":"fuel", "value":value, "capacity":10,
            "confidence":.9, "observation_id":oid,
            "captured_at_monotonic_s":captured,
            "visual_provenance":"screenshot_hud", "visible":True}
    ledger.observe([row("o1", 8, 1)], observation_id="o1", timestamp_s=1)
    ledger.observe([row("o2", 7, 2)], observation_id="o2", timestamp_s=2,
        confirmed_action_id="exec", confirmed_action_time_s=1.5,
        confirmed_action={"action":"set_keys", "keys":["ArrowRight", "ArrowUp"]})
    assert ledger.directional_costs() == {}


def test_route_progress_requires_confirmed_dispatch_and_classifies_progress():
    from types import SimpleNamespace
    from harnesses.cpu.spatial import RouteProgressTracker
    tracker = RouteProgressTracker()
    suggestion = {"direction":"right", "path":[(0, 0), (1, 0)],
        "source_observation_id":"o1", "target_track_id":"goal", "target_role":"objective"}
    assert tracker.start(suggestion, {"action":"press_key", "key":"ArrowRight"},
        observation_id="o1", episode_id="e", scene_id="s",
        player_position=(10, 10), timestamp_s=1.0, cell_size_px=32,
        candidate_id="route-candidate", require_execution_correlation=True)
    def snapshot(oid, x):
        player = SimpleNamespace(viewport_position=(x, 10), source_observation_id=oid,
            source_timestamp_s=1.3)
        return SimpleNamespace(episode_id="e", scene_id="s", observation_id=oid,
            player_track_id="p", player_identity_confidence=.9, entities={"p":player})
    wrong = [{"action":{"action":"press_key", "key":"ArrowRight"},
        "source_observation_id":"other", "execution_id":"wrong-execution",
        "candidate_id":"route-candidate", "input_dispatch_monotonic_s":1.05}]
    assert tracker.observe(snapshot("o2", 40), timestamp_s=1.3,
        input_events=wrong) is None
    events = [{"action":{"action":"press_key", "key":"ArrowRight"},
        "source_observation_id":"o1", "execution_id":"route-execution",
        "candidate_id":"route-candidate", "input_dispatch_monotonic_s":1.05}]
    assert tracker.observe(snapshot("o2", 40), timestamp_s=1.3,
        input_events=events)["state"] == "reached"
    assert tracker.outcomes["reached"] == 1


def test_route_progress_classifies_blockage_and_does_not_claim_unconfirmed_action():
    from types import SimpleNamespace
    from harnesses.cpu.spatial import RouteProgressTracker
    tracker = RouteProgressTracker(minimum_response_s=.1, dispatch_timeout_s=.4)
    suggestion = {"direction":"right", "path":[(0, 0), (1, 0)],
        "source_observation_id":"o1"}
    action = {"action":"press_key", "key":"d"}
    assert tracker.start(suggestion, action, observation_id="o1", episode_id="e",
        scene_id="s", player_position=(10, 10), timestamp_s=1.0, cell_size_px=32,
        candidate_id="route-2", require_execution_correlation=True)
    player = SimpleNamespace(viewport_position=(10, 10), source_observation_id="o2",
        source_timestamp_s=1.3)
    snapshot = SimpleNamespace(episode_id="e", scene_id="s", observation_id="o2",
        player_track_id="p", player_identity_confidence=.9, entities={"p":player})
    result = tracker.observe(snapshot, timestamp_s=1.3, input_events=[{
        "action":{"action":"press_key", "key":"d"},
        "source_observation_id":"o1", "execution_id":"execution-2",
        "candidate_id":"route-2",
        "input_dispatch_monotonic_s":1.05}])
    assert result["state"] == "blocked"
    assert tracker.start(suggestion, action, observation_id="o1", episode_id="e",
        scene_id="s", player_position=(10, 10), timestamp_s=1.0, cell_size_px=32)
    assert tracker.observe(snapshot, timestamp_s=1.5, input_events=[]) == {
        "state":"unconfirmed", "reason":"no_matching_confirmed_dispatch",
        "source_observation_id":"o1"}


def shifted_scene(dx: int, dy: int = 0) -> Image.Image:
    image = Image.new("L", (96, 64), 0)
    draw = ImageDraw.Draw(image)
    draw.rectangle((18 + dx, 20 + dy, 29 + dx, 31 + dy), fill=255)
    draw.rectangle((55 + dx, 8 + dy, 61 + dx, 48 + dy), fill=120)
    return image


def test_camera_motion_and_world_motion_are_separated():
    fixture_dir = Path(__file__).parent / "fixtures" / "v10_spatial"
    labels = json.loads((fixture_dir / "annotations.json").read_text())
    previous = Image.open(fixture_dir / "camera_before.png").convert("RGB")
    current = Image.open(fixture_dir / "camera_after.png").convert("RGB")
    model = SpatialWorldModel()
    first = model.update_frame(previous, observation_id="o1", episode_id="e",
        scene_id="s", timestamp_s=1.0,
        entities=[{"track_id": "landmark", "semantic_role": "environment",
            "centroid": labels["static_world_entity"]["before"], "confidence": .9}])
    second = model.update_frame(current, observation_id="o2", episode_id="e",
        scene_id="s", timestamp_s=1.2,
        entities=[{"track_id": "landmark", "semantic_role": "environment",
            "centroid": labels["static_world_entity"]["after"], "confidence": .9}])
    assert abs(second.camera_motion[0] - labels["camera_displacement"][0]) < labels["max_camera_error_px"]
    assert max(abs(a - b) for a, b in zip(second.entities["landmark"].world_position,
                                         first.entities["landmark"].world_position)) < .2
    assert abs(second.entities["landmark"].velocity[0]) < 1.0
    assert second.entities["landmark"].source_observation_id == "o2"


def test_input_correlation_identifies_player_and_retains_identity_through_occlusion():
    model = SpatialWorldModel()
    model.update_frame(shifted_scene(0), observation_id="o1", episode_id="e", scene_id="s",
        timestamp_s=1.0, entities=[
            {"track_id": "avatar", "semantic_role": "unknown", "centroid": (20, 24), "confidence": .9},
            {"track_id": "enemy", "semantic_role": "target", "centroid": (70, 24), "confidence": .9},
        ])
    snapshot = model.update_frame(shifted_scene(0), observation_id="o2", episode_id="e", scene_id="s",
        timestamp_s=1.2, entities=[
            {"track_id": "avatar", "semantic_role": "unknown", "centroid": (26, 24), "confidence": .9},
            {"track_id": "enemy", "semantic_role": "target", "centroid": (70, 30), "confidence": .9},
        ], input_events=[{"input_dispatch_monotonic_s": 1.05, "action": {"keys": ["ArrowRight"]}}])
    assert snapshot.player_track_id == "avatar"
    assert snapshot.player_identity_confidence >= .5
    assert not snapshot.player_claim_valid("avatar")
    missing = model.update_frame(shifted_scene(0), observation_id="o3", episode_id="e", scene_id="s",
        timestamp_s=1.4, entities=[])
    assert missing.player_track_id == "avatar"
    assert not missing.player_claim_valid("avatar")
    recovered = model.update_frame(shifted_scene(0), observation_id="o4", episode_id="e", scene_id="s",
        timestamp_s=1.6, entities=[{"track_id": "avatar", "semantic_role": "unknown",
            "centroid": (32, 24), "confidence": .85}],
        input_events=[{"input_dispatch_monotonic_s": 1.45, "action": {"keys": ["ArrowRight"]}}])
    assert recovered.player_track_id == "avatar"
    assert recovered.entities["avatar"].velocity[0] > 0
    assert recovered.entities["avatar"].previous_position == (26.0, 24.0)
    assert recovered.player_claim_valid("avatar")
    assert model.movement_cost_samples["right"] >= 2


def test_confirmed_player_position_survives_brief_visual_occlusion_with_provenance():
    from harnesses.cpu.spatial import capability_evidence
    model = SpatialWorldModel()
    scene = shifted_scene(0)
    first = model.update_frame(scene, observation_id="player-visible", episode_id="ep",
        scene_id="scene", timestamp_s=10.0, entities=[{
            "track_id": "player-template-1", "semantic_role": "player",
            "centroid": (40.0, 24.0), "confidence": .9,
            "source_observation_id": "player-visible", "captured_at_monotonic_s": 10.0}])
    assert first.player_track_id == "player-template-1"
    missing = model.update_frame(scene, observation_id="player-occluded", episode_id="ep",
        scene_id="scene", timestamp_s=10.25, entities=[])

    assert missing.player_track_id == "player-template-1"
    assert missing.player_claim_valid("player-template-1")
    player = missing.entities["player-template-1"]
    assert player.freshness_s == pytest.approx(.25)
    assert player.source_observation_id == "player-visible"
    assert "occlusion" in player.provenance
    evidence = capability_evidence(missing)
    assert evidence["player_position_available"]
    assert evidence["player_position_source_observation_id"] == "player-visible"
    from harnesses.hybrid import _merge_confirmed_spatial_player
    from harnesses.cpu import AdaptiveExplorer
    merged = _merge_confirmed_spatial_player([], missing, episode_id="ep",
        scene_id="scene", decision_timestamp_s=10.25)
    explorer = AdaptiveExplorer()
    explorer.viewport = (96, 64)
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"}
    target = {"track_id": "resource", "entity_type": "resource",
        "semantic_role": "resource", "centroid": (70.0, 24.0),
        "confidence": .9, "missed_observations": 0,
        "captured_at_monotonic_s": 10.25, "episode_id": "ep", "scene_id": "scene"}
    explorer.update_visual_candidates([*merged, target], timestamp_s=10.25,
        episode_id="ep", scene_id="scene")
    assert any(row.get("_behavior_type") == "follow_target"
        for row in explorer.candidates)


def test_stale_identity_does_not_report_an_absent_players_position_as_current():
    from harnesses.cpu.spatial import capability_evidence
    model = SpatialWorldModel()
    scene = shifted_scene(0)
    confirmed = model.update_frame(scene, observation_id="player-seen", episode_id="ep",
        scene_id="scene", timestamp_s=10.0, entities=[{
            "track_id": "old-player", "semantic_role": "player",
            "centroid": (40.0, 24.0), "confidence": .95,
            "source_observation_id": "player-seen", "captured_at_monotonic_s": 10.0}])
    assert confirmed.player_identity_confidence >= .6

    # The historical identity score remains in the three-second identity
    # reassociation window, but its last position is outside the 600 ms
    # localization/prediction window.
    stale = model.update_frame(scene, observation_id="player-stale", episode_id="ep",
        scene_id="scene", timestamp_s=11.0, entities=[])

    evidence = capability_evidence(stale)
    assert stale.player_track_id is None
    assert stale.player_identity_confidence == 0
    assert stale.identity_diagnostics["confirmed_track_id"] is None
    assert stale.player_identity_provenance == "insufficient_input_motion_evidence"
    assert not evidence["player_position_available"]


def test_input_motion_correlation_never_promotes_a_known_non_player_track():
    model = SpatialWorldModel(minimum_identity_observations=1)
    screen = Image.new("RGB", (96, 64), "black")
    model.update_frame(screen, observation_id="o1", episode_id="e", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id": "flower", "semantic_role": "resource",
            "centroid": (20, 24), "confidence": .95}])
    snapshot = model.update_frame(screen, observation_id="o2", episode_id="e", scene_id="s",
        timestamp_s=1.2, entities=[{"track_id": "flower", "semantic_role": "resource",
            "centroid": (26, 24), "confidence": .95}],
        input_events=[{"input_dispatch_monotonic_s": 1.05,
            "action": {"keys": ["ArrowRight"]}}])

    assert snapshot.player_track_id is None
    assert snapshot.player_identity_confidence == 0
    assert model.navigation_suggestion() is None


def test_entity_motion_uses_actual_frame_interval_and_predicts_position():
    model = SpatialWorldModel()
    model.update_frame(shifted_scene(0), observation_id="o1", episode_id="e", scene_id="s",
        timestamp_s=2.0, entities=[{"track_id": "t", "semantic_role": "target", "centroid": (10, 20), "confidence": .8}])
    snapshot = model.update_frame(shifted_scene(0), observation_id="o2", episode_id="e", scene_id="s",
        timestamp_s=2.5, entities=[{"track_id": "t", "semantic_role": "target", "centroid": (20, 20), "confidence": .8}])
    assert snapshot.entities["t"].velocity == (20.0, 0.0)
    assert snapshot.entities["t"].predicted_position(0.5) == (35.0, 20.0)
    assert snapshot.entities["t"].freshness_s == 0


def test_interception_collision_and_evasion_primitives():
    point = estimate_interception((0, 0), (10, 0), (0, 1), 2)
    assert point is not None and point[0] == 10 and point[1] > 5
    assert estimate_time_to_collision((0, 0), (10, 0), (10, 0), (0, 0), radius=1) == .9
    assert estimate_time_to_collision((0, 0), (1, 0), (10, 10), (0, 1), radius=1) is None


def test_grid_pathfinding_uses_obstacles_and_resource_costs():
    occupancy = {(1, 1): "obstacle"}
    path = find_grid_path((0, 1), (2, 1), width=3, height=3,
        occupancy=occupancy, resource_costs={(0, 2): 10.0})
    assert path[0] == (0, 1) and path[-1] == (2, 1)
    assert (1, 1) not in path
    assert (0, 2) not in path
    weighted = find_grid_path((0, 1), (2, 1), width=3, height=3,
        occupancy=occupancy, direction_costs={"up": 8.0, "down": .5})
    assert weighted[1] == (0, 2)


def test_grid_pathfinding_prefers_lower_resource_cost_and_limits_known_cells():
    occupancy = {(1, 1):"obstacle"}
    path = find_grid_path((0, 1), (2, 1), width=3, height=3,
        occupancy=occupancy, resource_budgets={"energy":5},
        directional_resource_use={"up":{"energy":4}})
    assert path[1] == (0, 2)
    known = {(0, 1), (0, 2), (1, 2)}
    assert find_grid_path((0, 1), (2, 1), width=3, height=3,
        occupancy=occupancy, allowed_cells=known) == []


def test_visited_cells_follow_world_position_across_camera_motion(monkeypatch):
    import harnesses.cpu.spatial as spatial
    from harnesses.cpu.spatial import CameraEstimate, SpatialWorldModel
    monkeypatch.setattr(spatial, "estimate_camera_motion",
        lambda *_args, **_kwargs: CameraEstimate((20.0, 0.0), .9, "test"))
    model = SpatialWorldModel()
    screen = Image.new("RGB", (160, 96), "black")
    first = model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id":"p", "semantic_role":"player",
            "centroid":(30.0, 30.0), "confidence":.95}])
    second = model.update_frame(screen, observation_id="o2", episode_id="ep", scene_id="s",
        timestamp_s=1.2, entities=[{"track_id":"p", "semantic_role":"player",
            "centroid":(50.0, 30.0), "confidence":.95}])

    assert first.entities["p"].world_position == pytest.approx((30.0, 30.0))
    assert second.entities["p"].world_position == pytest.approx((30.0, 30.0))
    assert (1, 0) in model.last_grid["traversable_cells"]


def test_visited_world_cells_reproject_when_grid_geometry_changes(monkeypatch):
    import harnesses.cpu.spatial as spatial
    from harnesses.cpu.spatial import SpatialWorldModel
    sizes = iter(((20, .9), (40, .9)))
    monkeypatch.setattr(spatial, "infer_visual_grid_cell_size", lambda _image: next(sizes))
    model = SpatialWorldModel(reconstruct_visual_grid=True)
    screen = Image.new("RGB", (160, 96), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id":"p", "semantic_role":"player",
            "centroid":(50.0, 30.0), "confidence":.95}])
    model.update_frame(screen, observation_id="o2", episode_id="ep", scene_id="s",
        timestamp_s=1.2, entities=[{"track_id":"p", "semantic_role":"player",
            "centroid":(50.0, 30.0), "confidence":.95}])

    assert model.last_grid["cell_size_px"] == 40
    assert (1, 0) in model.last_grid["traversable_cells"]
    assert (2, 1) not in model.last_grid["traversable_cells"]


def test_obstacle_extent_occupies_all_intersecting_grid_cells_and_overrides_visited():
    from harnesses.cpu.spatial import SpatialWorldModel
    model = SpatialWorldModel()
    screen = Image.new("RGB", (96, 96), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id":"p", "semantic_role":"player",
            "centroid":(40.0, 40.0), "confidence":.95}])
    model._visited_world_regions.extend(((0.0, 0.0, 32.0, 32.0),
        (32.0, 32.0, 64.0, 64.0)))
    model._last_frontier_world_target = (48.0, 48.0)
    model._update_grid([{"track_id":"wall", "semantic_role":"obstacle",
        "centroid":(40.0, 40.0), "bbox":(10.0, 10.0, 70.0, 70.0)}], screen)

    assert model.last_grid["occupancy"] == {
        (0, 0):"obstacle", (0, 1):"obstacle", (0, 2):"obstacle",
        (1, 0):"obstacle", (1, 1):"obstacle", (1, 2):"obstacle",
        (2, 0):"obstacle", (2, 1):"obstacle", (2, 2):"obstacle"}
    assert model.last_grid["cell_status"][(1, 1)] == "occupied"
    assert model.frontier_outcomes[(1, 1)]["failures"] == 1


def test_grid_route_movement_cost_scales_with_active_cell_size():
    from harnesses.cpu.spatial import find_grid_path
    arguments = dict(start=(0, 0), goal=(2, 0), width=3, height=2,
        resource_costs={(1, 0):2.5})
    small = find_grid_path(**arguments, cell_size_px=32)
    large = find_grid_path(**arguments, cell_size_px=64)
    assert small[1] == (0, 1)
    assert large[1] == (1, 0)


def test_navigation_confidence_preserves_unknown_camera_uncertainty():
    from harnesses.cpu.spatial import SpatialWorldModel
    model = SpatialWorldModel()
    screen = Image.new("RGB", (128, 64), "black")
    for index, x in enumerate((16, 20), start=1):
        model.update_frame(screen, observation_id=f"o{index}", episode_id="ep", scene_id="s",
            timestamp_s=1.0 + .2 * (index - 1), entities=[
                {"track_id":"p", "semantic_role":"player", "centroid":(x, 16), "confidence":.9},
                {"track_id":"t", "semantic_role":"resource", "centroid":(112, 16), "confidence":.9}],
            input_events=([{"input_dispatch_monotonic_s":1.05,
                "action":{"keys":["ArrowRight"]}}] if index == 2 else []))
    model.last_grid["traversable_cells"] = [(x, 0) for x in range(4)]

    suggestion = model.navigation_suggestion()

    assert suggestion is not None
    assert suggestion["confidence"] == 0.0


def test_navigation_selects_reachable_objective_when_nearest_is_blocked():
    from harnesses.cpu.spatial import SpatialWorldModel
    model = SpatialWorldModel()
    screen = Image.new("RGB", (160, 96), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[
            {"track_id":"p", "semantic_role":"player", "centroid":(16, 16), "confidence":.95},
            {"track_id":"near", "semantic_role":"target", "centroid":(80, 16), "confidence":.95},
            {"track_id":"reachable", "semantic_role":"target", "centroid":(16, 80), "confidence":.95}])
    model.last_grid = {"width":5, "height":3, "cell_size_px":32,
        "occupancy":{(2, 0):"obstacle"}, "resource_costs":{}, "resource_use":{},
        "traversable_cells":[(0, 0), (0, 1), (0, 2)], "geometry_confidence":.8}

    suggestion = model.navigation_suggestion(target_roles=("target",))

    assert suggestion is not None
    assert suggestion["target_track_id"] == "reachable"
    assert suggestion["direction"] == "down"


def test_navigation_rejects_stale_or_nonvisible_targets_before_routing():
    from harnesses.cpu.spatial import SpatialWorldModel
    model = SpatialWorldModel()
    screen = Image.new("RGB", (128, 64), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=2.0, entities=[
            {"track_id":"p", "semantic_role":"player", "centroid":(16, 16), "confidence":.95},
            {"track_id":"stale", "semantic_role":"objective", "centroid":(112, 16),
             "confidence":.95, "captured_at_monotonic_s":1.0, "source_observation_id":"old"}])

    suggestion = model.navigation_suggestion()

    assert suggestion is None


def test_unreachable_objective_falls_back_to_grounded_frontier():
    from harnesses.cpu.spatial import SpatialWorldModel
    model = SpatialWorldModel()
    screen = Image.new("RGB", (160, 96), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[
            {"track_id":"p", "semantic_role":"player", "centroid":(16, 16), "confidence":.95},
            {"track_id":"goal", "semantic_role":"objective", "centroid":(112, 16), "confidence":.95}])
    model.last_grid = {"width":5, "height":3, "cell_size_px":32,
        "occupancy":{(1, 0):"obstacle", (1, 1):"obstacle", (1, 2):"obstacle"},
        "resource_costs":{}, "resource_use":{}, "traversable_cells":[(0, 0)],
        "geometry_confidence":.8}

    suggestion = model.navigation_suggestion()

    assert suggestion is not None
    assert suggestion["target_role"] == "frontier"
    assert suggestion["path"] == [(0, 0), (0, 1)]


def test_frontier_ranking_uses_movement_effectiveness_and_prior_outcomes():
    from harnesses.cpu.spatial import SpatialWorldModel
    model = SpatialWorldModel()
    screen = Image.new("RGB", (128, 96), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id":"p", "semantic_role":"player",
            "centroid":(16, 16), "confidence":.95}])
    model.last_grid = {"width":4, "height":3, "cell_size_px":32,
        "occupancy":{}, "resource_costs":{}, "resource_use":{},
        "traversable_cells":[(0, 0)], "geometry_confidence":.8}
    model.movement_costs.update({"right":8.0, "down":1.0})

    suggestion = model._frontier_navigation_suggestion(model._latest_snapshot,
        model._latest_snapshot.entities["p"], model.last_grid)

    assert suggestion is not None
    assert suggestion["direction"] == "down"
    model.record_frontier_outcome((0, 1), success=False)
    model.record_frontier_outcome((1, 0), success=True)
    reconsidered = model._frontier_navigation_suggestion(model._latest_snapshot,
        model._latest_snapshot.entities["p"], model.last_grid)
    assert reconsidered["direction"] == "right"


def test_scene_transition_resets_spatial_relationships():
    model = SpatialWorldModel()
    model.update_frame(shifted_scene(0), observation_id="o1", episode_id="e", scene_id="s1",
        timestamp_s=1, entities=[{"track_id": "t", "semantic_role": "player", "centroid": (10, 10), "confidence": .9}])
    snapshot = model.update_frame(shifted_scene(0), observation_id="o2", episode_id="e", scene_id="s2",
        timestamp_s=1.2, entities=[{"track_id": "t", "semantic_role": "player", "centroid": (20, 10), "confidence": .9}])
    assert snapshot.scene_changed
    assert snapshot.entities["t"].velocity == (0.0, 0.0)


def test_navigation_suggestion_uses_learned_player_identity_and_resource_target():
    model = SpatialWorldModel()
    scene = Image.new("RGB", (128, 64), "black")
    model.update_frame(scene, observation_id="o1", episode_id="e", scene_id="s",
        timestamp_s=1.0, entities=[
            {"track_id": "p", "semantic_role": "unknown", "centroid": (16, 16), "confidence": .9},
            {"track_id": "r", "semantic_role": "resource", "centroid": (112, 16), "confidence": .9},
        ])
    model.update_frame(scene, observation_id="o2", episode_id="e", scene_id="s",
        timestamp_s=1.2, entities=[
            {"track_id": "p", "semantic_role": "unknown", "centroid": (20, 16), "confidence": .9},
            {"track_id": "r", "semantic_role": "resource", "centroid": (112, 16), "confidence": .9},
        ], input_events=[{"input_dispatch_monotonic_s": 1.05,
            "action": {"keys": ["ArrowRight"]}}])
    model.update_frame(scene, observation_id="o3", episode_id="e", scene_id="s",
        timestamp_s=1.4, entities=[
            {"track_id": "p", "semantic_role": "unknown", "centroid": (24, 16), "confidence": .9},
            {"track_id": "r", "semantic_role": "resource", "centroid": (112, 16), "confidence": .9},
        ], input_events=[{"input_dispatch_monotonic_s": 1.25,
            "action": {"keys": ["ArrowRight"]}}])
    model.last_grid["traversable_cells"] = [(x, 0) for x in range(4)]
    suggestion = model.navigation_suggestion()
    assert suggestion and suggestion["direction"] == "right"
    assert suggestion["target_track_id"] == "r"


def test_navigation_suggestion_explores_one_unknown_cell_from_confirmed_frontier():
    model = SpatialWorldModel()
    scene = Image.new("RGB", (160, 96), "black")
    for index, x in enumerate((16, 20, 24), start=1):
        model.update_frame(scene, observation_id=f"o{index}", episode_id="e", scene_id="s",
            timestamp_s=1.0 + .2 * (index - 1), entities=[
                {"track_id": "p", "semantic_role": "unknown", "centroid": (x, 16), "confidence": .9},
            ], input_events=([{"input_dispatch_monotonic_s": .85,
                "action": {"keys": ["ArrowRight"]}}] if index == 2 else
                ([{"input_dispatch_monotonic_s": 1.05,
                    "action": {"keys": ["ArrowRight"]}}] if index == 3 else [])))
    model.last_grid = {
        "width": 5, "height": 3, "cell_size_px": 32,
        "occupancy": {(0, 1): "obstacle", (1, 1): "obstacle"},
        "resource_costs": {}, "resource_use": {},
        "traversable_cells": [(0, 0), (1, 0)],
        "unknown_cell_count": 13, "geometry_confidence": .8,
        "geometry_provenance": "visual_periodicity",
    }

    suggestion = model.navigation_suggestion()

    assert suggestion is not None
    assert suggestion["direction"] == "right"
    assert suggestion["target_role"] == "frontier"
    assert suggestion["target_track_id"] is None
    assert suggestion["path"] == [(0, 0), (1, 0), (2, 0)]
    assert suggestion["exploration_step"] is True
    assert suggestion["source_observation_id"] == "o3"


def test_navigation_frontier_does_not_route_through_unvisited_cells():
    model = SpatialWorldModel()
    scene = Image.new("RGB", (160, 96), "black")
    for index, x in enumerate((16, 20, 24), start=1):
        events = [] if index == 1 else [{"input_dispatch_monotonic_s": .8 + .2 * (index - 2),
            "action": {"keys": ["ArrowRight"]}}]
        model.update_frame(scene, observation_id=f"o{index}", episode_id="e", scene_id="s",
            timestamp_s=1.0 + .2 * (index - 1), entities=[
                {"track_id": "p", "semantic_role": "unknown", "centroid": (x, 16), "confidence": .9},
            ], input_events=events)
    model.last_grid = {
        "width": 5, "height": 3, "cell_size_px": 32,
        "occupancy": {(0, 1): "obstacle", (1, 1): "obstacle", (2, 1): "obstacle"},
        "resource_costs": {}, "resource_use": {},
        "traversable_cells": [(0, 0), (1, 0), (2, 0)],
        "unknown_cell_count": 13, "geometry_confidence": .8,
        "geometry_provenance": "visual_periodicity",
    }

    suggestion = model.navigation_suggestion()
    assert suggestion is not None
    assert suggestion["path"] == [(0, 0), (1, 0), (2, 0), (3, 0)]
    assert set(suggestion["path"][:-1]) <= {(0, 0), (1, 0), (2, 0)}


def test_temporal_context_selects_distinct_recent_frames_with_provenance():
    frames = [SimpleNamespace(observation_id=f"o{index}",
        captured_at_monotonic_s=float(index), screenshot_path=f"frame-{index}.png",
        input_events=()) for index in range(4)]
    selected = SpatialWorldModel.select_temporal_context(frames,
        current_observation_id="o3", max_history=2, purpose="strategy")
    assert [item["observation_id"] for item in selected] == ["o1", "o2"]
    assert all(item["provenance"] == "agent_observation" for item in selected)
    assert selected[-1]["difference_from_current"] is True


def test_spatial_processing_stays_inside_200ms_decision_budget():
    model = SpatialWorldModel()
    image = Image.new("RGB", (1280, 720), "black")
    ImageDraw.Draw(image).rectangle((300, 200, 380, 280), fill="white")
    model.update_frame(image, observation_id="o1", episode_id="e", scene_id="s",
        timestamp_s=1.0, entities=[])
    result = model.update_frame(image, observation_id="o2", episode_id="e", scene_id="s",
        timestamp_s=1.2, entities=[])
    assert result.processing_ms < 200


def test_robust_player_identity_requires_repeated_input_responses():
    model = SpatialWorldModel(minimum_identity_observations=3)
    screen = Image.new("RGB", (160, 80), "black")
    player_x = 20
    enemy_x = 100
    model.update_frame(screen, observation_id="o0", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[
            {"track_id": "player-candidate", "semantic_role": "unknown",
             "centroid": (player_x, 35), "confidence": .9},
            {"track_id": "autonomous", "semantic_role": "unknown",
             "centroid": (enemy_x, 35), "confidence": .9}], held_state={"keys": []})
    for index, (key, delta) in enumerate((("ArrowRight", 5), ("ArrowLeft", -5),
                                           ("ArrowRight", 5)), start=1):
        player_x += delta
        enemy_x += 4  # autonomous motion must not follow the changing input.
        keys = [key]
        snapshot = model.update_frame(screen, observation_id=f"o{index}", episode_id="ep",
            scene_id="s", timestamp_s=1.0 + index * .2, entities=[
                {"track_id": "player-candidate", "semantic_role": "unknown",
                 "centroid": (player_x, 35), "confidence": .9},
                {"track_id": "autonomous", "semantic_role": "unknown",
                 "centroid": (enemy_x, 35), "confidence": .9}],
            input_events=[{"input_dispatch_monotonic_s": .95 + index * .2,
                "action": {"keys": keys}}], held_state={"keys": keys})
        if index < 3:
            assert snapshot.player_identity_confidence < .6
    assert snapshot.player_track_id == "player-candidate"
    assert snapshot.player_identity_confidence >= .6


def test_input_response_can_arrive_after_the_immediate_observation_interval():
    model = SpatialWorldModel()
    screen = Image.new("RGB", (96, 64), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id": "avatar", "centroid": (20, 24),
            "confidence": .9}])
    model.update_frame(screen, observation_id="o2", episode_id="ep", scene_id="s",
        timestamp_s=1.2, entities=[{"track_id": "avatar", "centroid": (20, 24),
            "confidence": .9}], input_events=[{"event_id": "dispatch-1",
            "input_dispatch_monotonic_s": 1.05, "action": {"keys": ["ArrowRight"]}}])
    model.update_frame(screen, observation_id="o3", episode_id="ep", scene_id="s",
        timestamp_s=1.4, entities=[{"track_id": "avatar", "centroid": (26, 24),
            "confidence": .9}])
    assert model._identity_scores["avatar"] > 0
    assert model._identity_delays["avatar"][-1] == pytest.approx(.35)


def test_validated_semantic_player_claim_bootstraps_identity_without_motion():
    model = SpatialWorldModel()
    screen = Image.new("RGB", (96, 64), "black")
    snapshot = model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id": "avatar", "semantic_role": "player",
            "centroid": (20, 24), "confidence": .9,
            "source_observation_id": "o1"}])

    assert snapshot.player_track_id == "avatar"
    assert snapshot.player_identity_confidence >= .6
    assert "semantic" in snapshot.player_identity_provenance
    assert snapshot.identity_diagnostics["semantic_claims"]["accepted_count"] == 1
    assert snapshot.identity_diagnostics["confirmation_reason"] == "validated_semantic_evidence"


def test_conflicting_semantic_player_claims_remain_unresolved():
    model = SpatialWorldModel()
    screen = Image.new("RGB", (96, 64), "black")
    snapshot = model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[
            {"track_id": "avatar-a", "semantic_role": "player", "centroid": (20, 24), "confidence": .9},
            {"track_id": "avatar-b", "semantic_role": "player", "centroid": (70, 24), "confidence": .9},
        ])
    assert snapshot.player_track_id is None


def test_semantic_player_api_requires_fresh_matching_episode_scene_and_source():
    model = SpatialWorldModel()
    screen = Image.new("RGB", (96, 64), "black")
    model.observe_semantic_player("avatar", .9, 1.0, episode_id="ep",
        scene_id="s", observation_id="o1")
    valid = model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id": "avatar", "semantic_role": "unknown",
            "centroid": (20, 24), "confidence": .9, "source_observation_id": "o1"}])
    assert valid.player_track_id == "avatar"

    model.reset(episode_id="ep")
    model.observe_semantic_player("avatar", .9, 1.0, episode_id="ep",
        scene_id="old-scene", observation_id="old-observation")
    stale = model.update_frame(screen, observation_id="new-observation", episode_id="ep",
        scene_id="new-scene", timestamp_s=2.0, entities=[{"track_id": "avatar",
            "semantic_role": "unknown", "centroid": (20, 24), "confidence": .9}])
    assert stale.player_track_id is None

    future = model.update_frame(screen, observation_id="future", episode_id="ep", scene_id="new-scene",
        timestamp_s=2.2, entities=[{"track_id": "avatar", "semantic_role": "player",
            "centroid": (20, 24), "confidence": .9, "captured_at_monotonic_s": 2.3}])
    assert future.player_track_id is None


def test_spatial_worker_applies_semantic_claim_on_its_serialized_model_thread():
    model = SpatialWorldModel()
    worker = SpatialUpdateWorker(model)
    screen = Image.new("RGB", (96, 64), "black")
    try:
        worker.submit(screen, observation_id="o1", episode_id="ep", scene_id="s",
            timestamp_s=1.0, entities=[{"track_id": "avatar", "semantic_role": "unknown",
                "centroid": (20, 24), "confidence": .9, "source_observation_id": "o1"}],
            semantic_player_claims=[{"track_id": "avatar", "confidence": .9,
                "timestamp_s": 1.0, "episode_id": "ep", "scene_id": "s",
                "observation_id": "o1"}])
        result = worker.flush()
        assert result is not None
        assert result.snapshot.player_track_id == "avatar"
    finally:
        worker.close()


def test_semantic_identity_evidence_survives_unambiguous_track_id_reassociation():
    model = SpatialWorldModel()
    screen = Image.new("RGB", (96, 64), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id": "cpu:old", "semantic_role": "player",
            "centroid": (20, 24), "confidence": .9, "appearance_signature": "yellow-avatar"}])

    snapshot = model.update_frame(screen, observation_id="o2", episode_id="ep", scene_id="s",
        timestamp_s=1.2, entities=[{"track_id": "cpu:new", "semantic_role": "unknown",
            "centroid": (22, 24), "confidence": .9, "appearance_signature": "yellow-avatar"}])

    assert snapshot.player_track_id == "cpu:new"
    assert snapshot.player_identity_confidence >= .6
    assert snapshot.entities["cpu:new"].previous_position == (20.0, 24.0)
    assert snapshot.entities["cpu:new"].velocity[0] > 0
    assert snapshot.identity_diagnostics["reassociation"]["accepted"] == [
        {"from_track_id": "cpu:old", "to_track_id": "cpu:new"}]


def test_recent_confirmed_player_identity_is_not_replaced_by_weak_motion_candidate():
    model = SpatialWorldModel(minimum_identity_observations=3)
    screen = Image.new("RGB", (96, 64), "black")
    first = model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id": "semantic-player", "semantic_role": "player",
            "centroid": (20, 24), "confidence": .95,
            "appearance_signature": "yellow-avatar", "source_observation_id": "o1"}])
    assert first.player_track_id == "semantic-player"
    model._identity_scores["weak-motion-track"] = .5
    model._identity_observations["weak-motion-track"] = 2

    next_snapshot = model.update_frame(screen, observation_id="o2", episode_id="ep", scene_id="s",
        timestamp_s=2.0, entities=[{"track_id": "weak-motion-track", "semantic_role": "unknown",
            "centroid": (40, 24), "confidence": .8, "source_observation_id": "o2"}])

    assert model._player_track_id == "semantic-player"
    assert capability_evidence(next_snapshot)["player_position_available"] is False
    assert next_snapshot.identity_diagnostics["identity_retention"]["reason"] == \
        "weaker_candidate_than_recent_confirmed_identity"


def test_confirmed_motion_identity_reassociates_ambiguous_tracks_using_input_response():
    model = SpatialWorldModel(minimum_identity_observations=3)
    screen = Image.new("RGB", (96, 64), "black")
    dispatches = []
    for index, x in enumerate((20, 26, 32, 38)):
        timestamp = 1.0 + index * .2
        if index:
            dispatches = [{"event_id": f"right-{index}",
                "input_dispatch_monotonic_s": timestamp - .15,
                "action": {"keys": ["ArrowRight"]}}]
        snapshot = model.update_frame(screen, observation_id=f"o{index}", episode_id="ep",
            scene_id="scene", timestamp_s=timestamp,
            entities=[{"track_id": "player-old", "semantic_role": "unknown",
                "centroid": (x, 24), "confidence": .9,
                "appearance_signature": "consistent-avatar"}], input_events=dispatches)
    assert snapshot.player_track_id == "player-old"
    assert snapshot.player_identity_confidence >= .6

    reassociated = model.update_frame(screen, observation_id="o4", episode_id="ep",
        scene_id="scene", timestamp_s=1.8, entities=[
            {"track_id": "player-new", "semantic_role": "unknown",
                "centroid": (44, 24), "confidence": .9,
                "appearance_signature": "consistent-avatar"},
            {"track_id": "lookalike", "semantic_role": "unknown",
                "centroid": (40, 30), "confidence": .9,
                "appearance_signature": "consistent-avatar"},
        ], input_events=[{"event_id": "right-reacquire",
            "input_dispatch_monotonic_s": 1.65,
            "action": {"keys": ["ArrowRight"]}}])

    assert reassociated.player_track_id == "player-new"
    assert reassociated.player_identity_confidence >= .6
    assert reassociated.entities["player-new"].previous_position == (38.0, 24.0)
    assert reassociated.identity_diagnostics["reassociation"]["accepted"] == [
        {"from_track_id": "player-old", "to_track_id": "player-new"}]


def test_identity_diagnostics_explain_motion_candidate_without_false_confirmation():
    model = SpatialWorldModel(minimum_identity_observations=2)
    screen = Image.new("RGB", (96, 64), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id": "candidate-a", "centroid": (20, 24),
            "confidence": .9, "semantic_role": "unknown"}])

    snapshot = model.update_frame(screen, observation_id="o2", episode_id="ep", scene_id="s",
        timestamp_s=1.2, entities=[{"track_id": "candidate-a", "centroid": (26, 24),
            "confidence": .9, "semantic_role": "unknown"}], input_events=[{
                "event_id": "dispatch-right", "input_dispatch_monotonic_s": 1.05,
                "action": {"keys": ["ArrowRight"]}}])

    diagnostics = snapshot.identity_diagnostics
    assert diagnostics["confirmed_track_id"] is None
    assert diagnostics["confirmation_reason"] == "insufficient_repeated_motion_responses"
    sample = next(row for row in diagnostics["candidate_samples"]
        if row["track_id"] == "candidate-a")
    assert sample["semantic_role"] == "unknown"
    assert sample["prior_position_available"] is True
    assert sample["input_dispatch_ids"] == ["dispatch-right"]
    assert sample["displacement_px"] == pytest.approx(6.0)
    assert sample["input_motion_correlation"] == pytest.approx(1.0)
    assert sample["identity_observations"] == 1


def test_identity_correlation_considers_delayed_dispatch_before_later_direction_change():
    model = SpatialWorldModel()
    screen = Image.new("RGB", (96, 64), "black")
    model.update_frame(screen, observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id": "avatar", "centroid": (20, 24),
            "confidence": .9}])

    model.update_frame(screen, observation_id="o2", episode_id="ep", scene_id="s",
        timestamp_s=1.2, entities=[{"track_id": "avatar", "centroid": (26, 24),
            "confidence": .9}], input_events=[
                {"event_id": "right", "input_dispatch_monotonic_s": 1.05,
                 "action": {"keys": ["ArrowRight"]}},
                {"event_id": "up", "input_dispatch_monotonic_s": 1.18,
                 "action": {"keys": ["ArrowUp"]}},
            ])

    assert model._identity_scores["avatar"] > 0
    assert model._identity_delays["avatar"] == pytest.approx([.15, .02])


def test_configured_identity_observation_count_is_sufficient_for_full_count_confidence():
    model = SpatialWorldModel(minimum_identity_observations=3)
    screen = Image.new("RGB", (96, 64), "black")
    for index in range(4):
        timestamp = 1.0 + index * .2
        snapshot = model.update_frame(screen, observation_id=f"o{index}", episode_id="ep",
            scene_id="s", timestamp_s=timestamp,
            entities=[{"track_id": "avatar", "centroid": (20 + index * 4, 24),
                "confidence": .9}],
            input_events=([{"event_id": f"right-{index}",
                "input_dispatch_monotonic_s": timestamp - .05,
                "action": {"keys": ["ArrowRight"]}}] if index else []))

    assert snapshot.player_track_id == "avatar"
    assert snapshot.player_identity_confidence == pytest.approx(1.0)


def test_camera_estimate_masks_static_screen_regions_and_checks_alignment():
    from harnesses.cpu.spatial import estimate_camera_motion
    before = shifted_scene(0).convert("RGB")
    after = shifted_scene(7).convert("RGB")
    mask = Image.new("L", before.size, 255)
    ImageDraw.Draw(mask).rectangle((0, 0, 95, 5), fill=0)  # static HUD band
    estimate = estimate_camera_motion(before, after, static_mask=mask)
    assert estimate.confidence >= .15
    assert abs(abs(estimate.displacement[0]) - 7) <= 1.5


def test_camera_estimator_accepts_verified_zero_displacement_with_local_motion():
    import random
    from harnesses.cpu.spatial import estimate_camera_motion
    rng = random.Random(41)
    base = Image.new("RGB", (160, 90))
    base.putdata([(value := rng.randrange(256), value, value) for _ in range(160 * 90)])
    before, after = base.copy(), base.copy()
    ImageDraw.Draw(before).rectangle((44, 35, 51, 42), fill=(255, 0, 0))
    ImageDraw.Draw(after).rectangle((47, 35, 54, 42), fill=(255, 0, 0))

    estimate = estimate_camera_motion(before, after)
    assert estimate.displacement == pytest.approx((0.0, 0.0), abs=.75)
    assert estimate.confidence >= .15


def test_grid_reconstruction_adapts_cell_size_and_keeps_unverified_cells_unknown():
    image = Image.new("RGB", (128, 96), (18, 24, 31))
    draw = ImageDraw.Draw(image)
    for x in range(0, 129, 16):
        draw.line((x, 0, x, 95), fill=(96, 106, 116))
    for y in range(0, 97, 16):
        draw.line((0, y, 127, y), fill=(96, 106, 116))
    model = SpatialWorldModel(reconstruct_visual_grid=True)
    model.update_frame(image, observation_id="grid", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[])
    grid = model.last_grid
    assert abs(grid["cell_size_px"] - 16) <= 2
    assert grid["geometry_confidence"] >= .5
    assert grid["unknown_cell_count"] > 0
    assert grid["geometry_provenance"] == "visual_periodicity"


def test_v102_smooth_motion_model_estimates_speed_acceleration_and_inertia():
    model = SpatialWorldModel(smooth_motion=True)
    screen = Image.new("RGB", (96, 64), "black")
    model.update_frame(screen, observation_id="m0", episode_id="ep", scene_id="s",
        timestamp_s=1.0, entities=[{"track_id": "p", "centroid": (10, 20)}],
        held_state={"keys": []})
    model.update_frame(screen, observation_id="m1", episode_id="ep", scene_id="s",
        timestamp_s=1.2, entities=[{"track_id": "p", "centroid": (30, 20)}],
        input_events=[{"input_dispatch_monotonic_s": 1.05,
            "action": {"keys": ["ArrowRight"]}}], held_state={"keys": ["ArrowRight"]})
    snapshot = model.update_frame(screen, observation_id="m2", episode_id="ep", scene_id="s",
        timestamp_s=1.4, entities=[{"track_id": "p", "centroid": (35, 20)}],
        held_state={"keys": []})
    entity = snapshot.entities["p"]
    assert entity.estimated_speed_px_s > 0
    assert entity.estimated_acceleration_px_s2 >= 0
    assert entity.estimated_inertia_s is not None


def test_camera_follow_detection_requires_repeated_input_opposed_camera_motion(monkeypatch):
    import harnesses.cpu.spatial as spatial
    monkeypatch.setattr(spatial, "estimate_camera_motion",
        lambda *_a, **_k: spatial.CameraEstimate((-8.0, 0.0), .9, "fixture"))
    model = SpatialWorldModel()
    screen = Image.new("RGB", (96, 64), "black")
    for index in range(4):
        snapshot = model.update_frame(screen, observation_id=f"c{index}", episode_id="ep",
            scene_id="s", timestamp_s=1 + index * .2,
            entities=[{"track_id": "p", "centroid": (48, 32)}],
            input_events=[{"input_dispatch_monotonic_s": .95 + index * .2,
                "action": {"keys": ["ArrowRight"]}}],
            held_state={"keys": ["ArrowRight"]})
    assert snapshot.camera_following is True
    assert snapshot.camera_follow_confidence >= .65


def test_spatial_updates_run_off_decision_thread_and_coalesce_to_latest_frame(monkeypatch):
    model = SpatialWorldModel()
    worker = SpatialUpdateWorker(model)
    screen = Image.new("RGB", (96, 64), "black")
    entered = threading.Event()
    release = threading.Event()
    processed = []
    update = model.update_frame

    def delayed(image, **kwargs):
        processed.append(kwargs["observation_id"])
        if kwargs["observation_id"] == "o1":
            entered.set()
            assert release.wait(2)
        return update(image, **kwargs)

    monkeypatch.setattr(model, "update_frame", delayed)
    try:
        result, _ = worker.submit(screen, observation_id="o1", episode_id="ep",
            scene_id="scene", timestamp_s=1.0)
        assert result is None
        assert entered.wait(1)
        worker.submit(screen, observation_id="o2", episode_id="ep",
            scene_id="scene", timestamp_s=1.2)
        worker.submit(screen, observation_id="o3", episode_id="ep",
            scene_id="scene", timestamp_s=1.4)
        release.set()
        deadline = time.monotonic() + 3
        latest = None
        while time.monotonic() < deadline:
            latest, _ = worker.poll()
            if latest is not None and latest.snapshot.observation_id == "o3":
                break
            time.sleep(.01)
        assert latest is not None and latest.snapshot.observation_id == "o3"
        assert processed == ["o1", "o3"]
    finally:
        release.set()
        worker.close()


def test_spatial_worker_surfaces_pending_update_failure_during_reset(monkeypatch, caplog):
    model = SpatialWorldModel()
    worker = SpatialUpdateWorker(model)
    failed = threading.Event()

    def broken_update(*_args, **_kwargs):
        failed.set()
        raise RuntimeError("spatial fixture failure")

    monkeypatch.setattr(model, "update_frame", broken_update)
    try:
        worker.submit(Image.new("RGB", (16, 16)), observation_id="bad",
            episode_id="ep", scene_id="scene", timestamp_s=1.0)
        assert failed.wait(1)
        worker.reset(episode_id="next")
        assert worker.errors == 1
        assert worker.last_error == "RuntimeError: spatial fixture failure"
        assert "spatial fixture failure" in caplog.text
    finally:
        worker.close()
