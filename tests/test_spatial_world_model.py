import json
from pathlib import Path
from PIL import Image, ImageDraw
from types import SimpleNamespace

from harnesses.cpu.spatial import (
    SpatialWorldModel,
    estimate_interception,
    estimate_time_to_collision,
    find_grid_path,
)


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
    suggestion = model.navigation_suggestion()
    assert suggestion and suggestion["direction"] == "right"
    assert suggestion["target_track_id"] == "r"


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
