from PIL import Image, ImageDraw
import pytest

from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription


def _offline_descriptions():
    """Declarative equivalent of the actual Off Line controller at trace 8675."""
    return (
        VisualEntityDescription.from_mapping({
            "entity_type": "green_course_line",
            "semantic_role": "objective",
            "source_observation_id": "off-line-4932",
            "visual_evidence": "narrow bright green vertical stripe through the playfield",
            "search_region": [0.2, 0.05, 0.6, 0.9],
            "recognition_method": "color",
            "color_ranges": [{"lower": [90, 151, 0], "upper": [210, 255, 99]}],
            "shape": "vertical", "min_area": 20, "max_area": 2000,
            "min_width": 2, "max_width": 8, "min_height": 30, "max_height": 90,
            "applicability": {"lifecycle_states": ["active"]},
        }, observation_id="off-line-4932", source_screenshot="frame-4932.png"),
        VisualEntityDescription.from_mapping({
            "entity_type": "blue_player",
            "semantic_role": "player",
            "source_observation_id": "off-line-4932",
            "visual_evidence": "small blue square near the lower playfield",
            "search_region": [0.2, 0.2, 0.6, 0.75],
            "recognition_method": "color",
            "color_ranges": [{"lower": [0, 101, 171], "upper": [99, 255, 255]}],
            "shape": "square", "min_area": 16, "max_area": 900,
            "min_width": 4, "max_width": 16, "min_height": 4, "max_height": 16,
            "applicability": {"lifecycle_states": ["active"]},
        }, observation_id="off-line-4932", source_screenshot="frame-4932.png"),
    )


def test_offline_8675_detector_definitions_track_player_and_course_line():
    frame = Image.new("RGB", (120, 100), (15, 15, 15))
    draw = ImageDraw.Draw(frame)
    draw.rectangle((58, 8, 61, 91), fill=(150, 230, 40))
    draw.rectangle((46, 75, 53, 82), fill=(45, 145, 230))
    descriptions = _offline_descriptions()
    tracker = ObjectTracker(max_distance=24)

    line = tracker.update(frame, descriptions[0], observation_id="off-line-4932",
        timestamp_s=1.0, scene_id="playfield")
    player = tracker.update(frame, descriptions[1], observation_id="off-line-4932",
        timestamp_s=1.0, scene_id="playfield")

    line_track = next(track for track in line if track.entity_type == "green_course_line")
    player_track = next(track for track in player if track.entity_type == "blue_player")
    assert line_track.bbox[0] <= 58 and line_track.bbox[2] >= 62
    assert line_track.confidence > 0
    assert player_track.bbox == (46, 75, 54, 83)
    assert player_track.centroid == pytest.approx((49.5, 78.5))
    assert player_track.last_observation_id == "off-line-4932"


def test_spatial_relation_reports_alignment_distance_and_relative_motion():
    from harnesses.cpu.spatial import spatial_relation

    relation = spatial_relation(
        {"position": (50, 79), "velocity": (3, 1)},
        {"position": (60, 20), "velocity": (0, 0)},
        horizontal_tolerance_px=12,
        vertical_tolerance_px=4,
    )
    assert relation.distance_px == pytest.approx(59.841457202)
    assert relation.direction == "up"
    assert relation.horizontal_aligned is True
    assert relation.vertical_aligned is False
    assert relation.relative_velocity == pytest.approx((3, 1))


def test_behavior_plan_validates_prioritized_conditional_sequence():
    from harnesses.cpu.behaviors import validate_behavior_plan

    plan = validate_behavior_plan({
        "steps": [
            {"id": "align", "priority": 8,
             "condition": {"kind": "entity_present", "entity_type": "blue_player"},
             "behavior": {"behavior_type": "maintain_position", "objective": "stay on course",
                "target_entity_type": "green_course_line", "target_region": None,
                "controls": {"left": "ArrowLeft", "right": "ArrowRight"},
                "parameters": {"alignment": "x", "tolerance_px": 8},
                "completion_condition": {}, "failure_condition": {}}},
            {"id": "explore", "priority": 1,
             "condition": {"kind": "always"},
             "behavior": {"behavior_type": "maintain_position", "objective": "explore safely",
                "target_entity_type": None, "target_region": [.4, .4, .2, .2],
                "controls": {"left": "ArrowLeft", "right": "ArrowRight"},
                "parameters": {"tolerance_px": 10},
                "completion_condition": {}, "failure_condition": {}}},
        ]}, allowed_keys={"ArrowLeft", "ArrowRight"})
    assert [step["id"] for step in plan] == ["align", "explore"]
    assert plan[0]["priority"] == 8


def test_maintain_position_can_align_to_a_tracked_axis_without_moving_other_axis():
    from harnesses.cpu.behaviors import reusable_behavior_step

    behavior = {"behavior_type": "maintain_position", "objective": "stay on course",
        "target_entity_type": "green_course_line", "target_region": None,
        "controls": {"left": "ArrowLeft", "right": "ArrowRight"},
        "parameters": {"alignment": "x", "tolerance_px": 8, "duration_s": .2},
        "completion_condition": {}, "failure_condition": {}}
    entities = [{"track_id": "line-1", "entity_type": "green_course_line",
        "semantic_role": "objective", "bbox": (58, 8, 62, 92),
        "centroid": (60, 50), "confidence": .9, "freshness_s": .01,
        "missed_observations": 0}]
    action = reusable_behavior_step(behavior, entities=entities, player=(50, 79),
        controls={"left": "ArrowLeft", "right": "ArrowRight"},
        allowed_keys={"ArrowLeft", "ArrowRight"}, viewport=(120, 100))
    assert action["action"] == "press_key"
    assert action["key"] == "ArrowRight"

