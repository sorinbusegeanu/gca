from PIL import Image, ImageDraw

from harnesses.cpu.behaviors import (FollowPathConfig, extract_path_centerline,
    avoid_threat, follow_path_step, reusable_behavior_step, validate_reusable_behavior)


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


def test_avoid_threat_routes_around_blocking_obstacle():
    action = avoid_threat((50, 50), (100, 50),
        controls={"right": "ArrowRight", "left": "ArrowLeft",
                  "up": "ArrowUp", "down": "ArrowDown"},
        obstacles=[((20, 50), (0, 0))], viewport=(200, 100))
    keys = [action.get("key")] if action.get("key") else action.get("keys", [])
    assert keys
    assert "ArrowLeft" not in keys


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


def test_path_extraction_keeps_canonical_order_and_direction_is_applied_once():
    image = Image.new("RGB", (100, 30), "black")
    ImageDraw.Draw(image).line((4, 15, 95, 15), fill=(255, 0, 0), width=5)
    points = extract_path_centerline(image,
        [{"lower": [230, 0, 0], "upper": [255, 30, 30]}],
        samples=20, forward="decreasing")
    assert points[0][0] < points[-1][0]
    config = FollowPathConfig({"left": "ArrowLeft", "right": "ArrowRight"}, lookahead_px=15)
    step = follow_path_step((90, 15), points, config, forward="decreasing")
    assert step.action["key"] == "ArrowLeft"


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


def test_follow_target_uses_one_cardinal_input_for_explicitly_discrete_controls():
    definition = {"behavior_type": "follow_target", "objective": "reach the resource",
        "target_entity_type": "resource", "controls": {},
        "parameters": {"duration_s": .2}}
    action = reusable_behavior_step(definition, player=(60, 80), entities=[{
        "entity_type": "resource", "track_id": "resource-1", "centroid": (25, 20),
        "confidence": .9, "missed_observations": 0, "freshness_s": .1}],
        controls={"left": "ArrowLeft", "right": "ArrowRight",
            "up": "ArrowUp", "down": "ArrowDown"},
        allowed_keys={"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"},
        discrete_keys={"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"})
    assert action == {"action": "press_key", "key": "ArrowUp", "duration": .2}


def test_reusable_behavior_ignores_stale_or_missing_tracks():
    definition = {"behavior_type": "avoid_threat", "objective": "survive",
        "target_entity_type": "threat", "target_region": None,
        "controls": {}, "parameters": {}, "completion_condition": {},
        "failure_condition": {}}
    assert reusable_behavior_step(definition, player=(20, 20),
        entities=[{"entity_type": "threat", "centroid": (30, 30),
                   "confidence": .8, "missed_observations": 1, "freshness_s": .1}],
        controls={}, allowed_keys=set()) is None


def test_intercept_target_steers_toward_predicted_position():
    definition = {"behavior_type": "intercept_target", "objective": "meet moving target",
        "target_entity_type": "target", "target_region": None,
        "controls": {"right": "ArrowRight", "down": "ArrowDown"},
        "parameters": {"lookahead_s": .5, "duration_s": .2},
        "completion_condition": {}, "failure_condition": {}}
    action = reusable_behavior_step(definition, player=(0, 0), entities=[{
        "entity_type": "target", "track_id": "moving-1", "centroid": (100, 0),
        "velocity": (0, 100), "confidence": .9, "missed_observations": 0,
        "freshness_s": .1}], controls={"right": "ArrowRight", "down": "ArrowDown"},
        allowed_keys={"ArrowRight", "ArrowDown"})
    assert action == {"action": "press_keys", "keys": ["ArrowRight", "ArrowDown"], "duration": .2}


def test_intercept_target_uses_one_discrete_key_per_turn():
    definition = {"behavior_type": "intercept_target", "objective": "meet moving target",
        "target_entity_type": "target", "target_region": None, "controls": {},
        "parameters": {"lookahead_s": .35, "duration_s": .2}}
    action = reusable_behavior_step(definition, player=(0, 0), entities=[{
        "entity_type": "target", "track_id": "moving-1", "centroid": (80, 60),
        "velocity": (0, 0), "confidence": .9, "missed_observations": 0,
        "freshness_s": .1}], controls={"right": "ArrowRight", "down": "ArrowDown"},
        allowed_keys={"ArrowRight", "ArrowDown"},
        discrete_keys={"ArrowRight", "ArrowDown"})
    assert action == {"action": "press_key", "key": "ArrowRight", "duration": .2}


def test_follow_path_uses_one_discrete_key_per_turn():
    definition = {"behavior_type": "follow_path", "objective": "reach exit",
        "target_entity_type": None, "target_region": [0, 0, 1, 1], "controls": {},
        "parameters": {"_path_points": [(0, 0), (80, 60)], "duration_s": .2}}
    action = reusable_behavior_step(definition, player=(0, 0), entities=[],
        controls={"right": "ArrowRight", "down": "ArrowDown"},
        allowed_keys={"ArrowRight", "ArrowDown"},
        discrete_keys={"ArrowRight", "ArrowDown"}, viewport=(100, 100))
    assert action == {"action": "press_key", "key": "ArrowRight", "duration": .2}


def test_maintain_position_uses_one_discrete_key_per_turn():
    definition = {"behavior_type": "maintain_position", "objective": "hold position",
        "target_entity_type": None, "target_region": [.7, .7, .2, .2], "controls": {},
        "parameters": {"duration_s": .2}}
    action = reusable_behavior_step(definition, player=(0, 0), entities=[],
        controls={"right": "ArrowRight", "down": "ArrowDown"},
        allowed_keys={"ArrowRight", "ArrowDown"},
        discrete_keys={"ArrowRight", "ArrowDown"}, viewport=(100, 100))
    assert action == {"action": "press_key", "key": "ArrowRight", "duration": .2}


def test_maintain_position_corrects_deviation_and_holds_inside_region():
    definition = {"behavior_type": "maintain_position", "objective": "hold safe region",
        "target_entity_type": None, "target_region": [.4, .4, .2, .2],
        "controls": {"right": "ArrowRight"}, "parameters": {"tolerance_px": 8},
        "completion_condition": {}, "failure_condition": {}}
    correct = reusable_behavior_step(definition, player=(20, 50), entities=[],
        controls={"right": "ArrowRight"}, allowed_keys={"ArrowRight"}, viewport=(100, 100))
    hold = reusable_behavior_step(definition, player=(50, 50), entities=[],
        controls={"right": "ArrowRight"}, allowed_keys={"ArrowRight"}, viewport=(100, 100))
    assert correct == {"action": "press_key", "key": "ArrowRight", "duration": .2}
    assert hold == {"action": "wait", "duration": .2}


def test_repeat_interaction_repeats_only_documented_valid_action():
    definition = {"behavior_type": "repeat_interaction", "objective": "open gate",
        "target_entity_type": None, "target_region": None, "controls": {},
        "parameters": {"interaction": {"action": "press_key", "key": "Space",
            "duration": .1}}, "completion_condition": {}, "failure_condition": {}}
    action = reusable_behavior_step(definition, player=None, entities=[], controls={},
        allowed_keys={"Space"})
    assert action == {"action": "press_key", "key": "Space", "duration": .1}


def test_reusable_behavior_rejects_unexecutable_definitions_and_mouse_actions():
    import pytest
    base = {"behavior_type": "maintain_position", "objective": "hold a useful position",
        "target_entity_type": None, "target_region": None, "controls": {}, "parameters": {},
        "completion_condition": {}, "failure_condition": {}}
    with pytest.raises(ValueError, match="target_region"):
        validate_reusable_behavior(base)

    repeat = {**base, "behavior_type": "repeat_interaction",
        "parameters": {"interaction": {"action": "click"}}}
    with pytest.raises(ValueError, match="interaction"):
        validate_reusable_behavior(repeat, allow_mouse=True)

    incomplete = {**base, "behavior_type": "follow_target", "target_entity_type": "resource",
        "target_region": None, "controls": {"right": "ArrowRight"},
        "completion_condition": {"kind": "indicator"}}
    with pytest.raises(ValueError, match="indicator_id"):
        validate_reusable_behavior(incomplete, allowed_keys={"ArrowRight"})


def test_follow_path_behavior_accepts_validated_navigation_path_points():
    definition = {"behavior_type": "follow_path", "objective": "reach the resource",
        "target_entity_type": "resource", "target_region": None,
        "controls": {"right": "ArrowRight"},
        "parameters": {"_path_points": [(10, 10), (90, 10)], "duration_s": .2},
        "completion_condition": {}, "failure_condition": {}}
    action = reusable_behavior_step(definition, player=(10, 10), entities=[],
        controls={"right": "ArrowRight"}, allowed_keys={"ArrowRight"},
        viewport=(100, 100), state={})
    assert action == {"action": "press_key", "key": "ArrowRight", "duration": .2}


def test_auto_path_direction_persists_and_material_change_resets_progress():
    definition = {"behavior_type": "follow_path", "objective": "follow route",
        "target_entity_type": None, "target_region": None, "controls": {},
        "parameters": {"path_color_ranges": [{"lower": [230, 0, 0],
            "upper": [255, 30, 30]}], "duration_s": .2, "horizontal": True},
        "completion_condition": {}, "failure_condition": {}}
    state = {}
    path = Image.new("RGB", (100, 40), "black")
    ImageDraw.Draw(path).line((5, 20, 95, 20), fill=(255, 0, 0), width=5)
    definition["parameters"]["image"] = path
    first = reusable_behavior_step(definition, player=(90, 20), entities=[],
        controls={"left": "ArrowLeft", "right": "ArrowRight"}, allowed_keys={"ArrowLeft", "ArrowRight"},
        viewport=(100, 40), state=state)
    assert first["key"] == "ArrowLeft" and state["path_direction"] == "decreasing"
    state["path_progress_px"] = 70
    second = reusable_behavior_step(definition, player=(10, 20), entities=[],
        controls={"left": "ArrowLeft", "right": "ArrowRight"}, allowed_keys={"ArrowLeft", "ArrowRight"},
        viewport=(100, 40), state=state)
    # Reaching the endpoint in the retained direction ends this behavior; it
    # must not silently flip direction and start retracing the path.
    assert second is None and state["path_direction"] == "decreasing"
    changed = Image.new("RGB", (100, 40), "black")
    ImageDraw.Draw(changed).line((5, 10, 95, 10), fill=(255, 0, 0), width=5)
    reusable_behavior_step({**definition, "parameters": {**definition["parameters"],
        "image": changed}},
        player=(10, 10), entities=[], controls={"right": "ArrowRight"},
        allowed_keys={"ArrowRight"}, viewport=(100, 40), state=state)
    assert state["path_progress_px"] == 0 or state["path_progress_px"] < 70
