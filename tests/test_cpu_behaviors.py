from PIL import Image, ImageDraw

from harnesses.cpu.behaviors import (FollowPathConfig, extract_path_centerline,
    follow_path_step, reusable_behavior_step, validate_reusable_behavior)


def test_follow_path_is_closed_loop_and_completes_at_endpoint():
    config = FollowPathConfig({"right": "ArrowRight", "left": "ArrowLeft",
                              "up": "ArrowUp", "down": "ArrowDown"})
    step = follow_path_step((10, 10), [(100, 10), (100, 100)], config)
    assert step.action == {"action": "press_keys", "keys": ["ArrowRight", "ArrowDown"], "duration": .2}
    turn = follow_path_step((100, 10), [(100, 10), (100, 100)], config)
    assert turn.action == {"action": "press_key", "key": "ArrowDown", "duration": .2}
    assert follow_path_step((98, 98), [(100, 100)], config).complete


def test_follow_path_has_no_action_without_recognized_control():
    step = follow_path_step((0, 0), [(100, 0)], FollowPathConfig({}))
    assert step.action is None
    assert "control" in step.reason


def test_follow_path_uses_nearest_forward_segment_and_progress():
    config = FollowPathConfig({"right": "d", "left": "a", "up": "w", "down": "s"}, lookahead_px=20)
    path = [(0, 0), (50, 0), (50, 50)]
    step = follow_path_step((50, 15), path, config, previous_progress_px=55)
    assert step.progress_px >= 55
    assert step.target[1] > 15
    assert step.action["key"] == "s"


def test_path_centerline_extraction_from_screenshot():
    image = Image.new("RGB", (80, 30), "black")
    ImageDraw.Draw(image).line((2, 15, 77, 15), fill=(255, 0, 0), width=5)
    points = extract_path_centerline(image,
        [{"lower": [230, 0, 0], "upper": [255, 30, 30]}], samples=16)
    assert len(points) >= 14
    assert all(abs(y - 15) <= 1 for _, y in points)


def test_path_centerline_uses_connected_path_near_player_not_parallel_component():
    image = Image.new("RGB", (100, 100), "black")
    draw = ImageDraw.Draw(image)
    draw.line((5, 20, 95, 20), fill=(255, 0, 0), width=5)
    draw.line((5, 75, 95, 75), fill=(255, 0, 0), width=5)
    points = extract_path_centerline(image,
        [{"lower": [230, 0, 0], "upper": [255, 30, 30]}],
        player_xy=(10, 20), samples=20)
    assert points
    assert all(abs(y-20) <= 1 for _, y in points)


def test_path_completion_requires_forward_progress_when_endpoint_near_start():
    config = FollowPathConfig({"right": "ArrowRight", "left": "ArrowLeft"},
        lookahead_px=20, completion_radius_px=10)
    result = follow_path_step((2, 0), [(0, 0), (100, 0), (0, 1)], config)
    assert not result.complete


def test_reusable_target_behavior_resolves_fresh_track_each_step():
    definition = validate_reusable_behavior({
        "behavior_type": "follow_target", "objective": "collect the resource",
        "target_entity_type": "resource", "target_region": None,
        "controls": {"left": "ArrowLeft", "right": "ArrowRight"},
        "parameters": {"duration_s": .2},
        "completion_condition": {}, "failure_condition": {},
    }, allowed_keys={"ArrowLeft", "ArrowRight"})
    first = reusable_behavior_step(definition, player=(100, 100),
        entities=[{"entity_type": "resource", "centroid": (200, 100),
                   "confidence": .9, "missed_observations": 0, "freshness_s": .1}],
        controls={"left": "ArrowLeft", "right": "ArrowRight"},
        allowed_keys={"ArrowLeft", "ArrowRight"})
    moved = reusable_behavior_step(definition, player=(100, 100),
        entities=[{"entity_type": "resource", "centroid": (20, 100),
                   "confidence": .9, "missed_observations": 0, "freshness_s": .1}],
        controls={"left": "ArrowLeft", "right": "ArrowRight"},
        allowed_keys={"ArrowLeft", "ArrowRight"})
    assert first == {"action": "press_key", "key": "ArrowRight", "duration": .2}
    assert moved == {"action": "press_key", "key": "ArrowLeft", "duration": .2}


def test_reusable_behavior_ignores_stale_or_missing_tracks():
    definition = {"behavior_type": "avoid_threat", "objective": "survive",
        "target_entity_type": "threat", "target_region": None,
        "controls": {}, "parameters": {}, "completion_condition": {},
        "failure_condition": {}}
    assert reusable_behavior_step(definition, player=(20, 20),
        entities=[{"entity_type": "threat", "centroid": (30, 30),
                   "confidence": .8, "missed_observations": 1, "freshness_s": .1}],
        controls={}, allowed_keys=set()) is None
