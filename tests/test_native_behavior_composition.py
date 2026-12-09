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
    # Relative velocity is target minus source.
    assert relation.relative_velocity == pytest.approx((-3, -1))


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


def test_sequential_behavior_plan_advances_when_spatial_completion_condition_is_met():
    from harnesses.cpu.behaviors import validate_behavior_plan, select_behavior_plan_step

    def step(step_id, behavior_type, target, condition, completion):
        return {"id": step_id, "priority": 1, "condition": condition,
            "behavior": {"behavior_type": behavior_type, "objective": step_id,
                "target_entity_type": target, "target_region": None,
                "controls": {"right": "ArrowRight"}, "parameters": {},
                "completion_condition": completion, "failure_condition": {}}}

    plan = validate_behavior_plan({"mode": "sequence", "steps": [
        step("approach", "follow_target", "coin", {"kind": "always"},
            {"kind": "spatial", "entity_type": "coin", "measure": "distance_px",
             "operator": "lte", "value": 25}),
        step("align", "maintain_position", "coin", {"kind": "always"},
            {"kind": "entity_absent", "entity_type": "coin"}),
    ]}, allowed_keys={"ArrowRight"})
    state = {}
    player = {"track_id": "p", "entity_type": "avatar", "semantic_role": "player",
        "centroid": (0, 0), "velocity": (0, 0), "freshness_s": .1,
        "confidence": .9, "missed_observations": 0}
    coin = {"track_id": "c", "entity_type": "coin", "centroid": (60, 0),
        "velocity": (0, 0), "freshness_s": .1, "confidence": .9,
        "missed_observations": 0}

    first = select_behavior_plan_step(plan, entities=[player, coin], plan_state=state)
    assert first["id"] == "approach"
    coin["centroid"] = (20, 0)
    second = select_behavior_plan_step(plan, entities=[player, coin], plan_state=state)

    assert second["id"] == "align"
    assert state["completed_steps"] == ["approach"]


def test_sequential_behavior_plan_interrupts_then_resumes_cursor_step():
    from harnesses.cpu.behaviors import validate_behavior_plan, select_behavior_plan_step

    def step(step_id, priority, condition, completion):
        return {"id": step_id, "priority": priority, "condition": condition,
            "behavior": {"behavior_type": "maintain_position", "objective": step_id,
                "target_entity_type": None, "target_region": [.4, .4, .2, .2],
                "controls": {"right": "ArrowRight"}, "parameters": {},
                "completion_condition": completion, "failure_condition": {}}}

    plan = validate_behavior_plan({"mode": "sequence", "steps": [
        step("main", 1, {"kind": "always"},
            {"kind": "indicator", "indicator_id": "done", "operator": "gte", "value": 1}),
        step("urgent", 10, {"kind": "entity_present", "entity_type": "threat"},
            {"kind": "lifecycle", "state": "active"}),
    ]}, allowed_keys={"ArrowRight"})
    state = {}
    player = {"track_id": "p", "entity_type": "avatar", "semantic_role": "player",
        "centroid": (0, 0), "freshness_s": .1, "confidence": .9,
        "missed_observations": 0}
    threat = {"track_id": "t", "entity_type": "threat", "semantic_role": "threat",
        "centroid": (20, 0), "freshness_s": .1, "confidence": .9,
        "missed_observations": 0}

    assert select_behavior_plan_step(plan, entities=[player], plan_state=state)["id"] == "main"
    assert select_behavior_plan_step(plan, entities=[player, threat],
        lifecycle_state="loading", plan_state=state)["id"] == "urgent"
    resumed = select_behavior_plan_step(plan, entities=[player, threat],
        lifecycle_state="active", plan_state=state)

    assert resumed["id"] == "main"
    assert state["cursor"] == 0
    assert "urgent" in state["completed_steps"]


def test_failed_sequential_step_terminates_composition_and_yields_to_cpu():
    from harnesses.cpu.behaviors import validate_behavior_plan, select_behavior_plan_step

    plan = validate_behavior_plan({"mode": "sequence", "steps": [{
        "id": "approach", "priority": 1, "condition": {"kind": "always"},
        "behavior": {"behavior_type": "follow_target", "objective": "approach coin",
            "target_entity_type": "coin", "target_region": None,
            "controls": {"right": "ArrowRight"}, "parameters": {},
            "completion_condition": {"kind": "entity_absent", "entity_type": "coin"},
            "failure_condition": {"kind": "lifecycle", "state": "failure"}}}]},
        allowed_keys={"ArrowRight"})
    state = {}
    coin = {"track_id": "c", "entity_type": "coin", "centroid": (20, 20),
        "freshness_s": .1, "confidence": .9, "missed_observations": 0}

    assert select_behavior_plan_step(plan, entities=[coin], plan_state=state)["id"] == "approach"
    selected = select_behavior_plan_step(plan, entities=[coin],
        lifecycle_state="failure", plan_state=state)

    assert selected is None
    assert state["sequence_failed"] is True
    assert state["failed_steps"] == ["approach"]


def test_sequence_does_not_skip_an_inapplicable_cursor_step():
    from harnesses.cpu.behaviors import validate_behavior_plan, select_behavior_plan_step

    def row(step_id, entity_type):
        return {"id": step_id, "priority": 0, "condition": {"kind": "entity_present",
                "entity_type": entity_type},
            "behavior": {"behavior_type": "maintain_position", "objective": step_id,
                "target_entity_type": None, "target_region": [.4, .4, .2, .2],
                "controls": {"right": "ArrowRight"}, "parameters": {},
                "completion_condition": {"kind": "lifecycle", "state": "active"},
                "failure_condition": {}}}

    plan = validate_behavior_plan({"mode": "sequence", "steps": [
        row("first", "key"), row("second", "coin")]}, allowed_keys={"ArrowRight"})
    selected = select_behavior_plan_step(plan, entities=[{
        "track_id": "coin-1", "entity_type": "coin", "confidence": .9,
        "missed_observations": 0}], plan_state={})

    assert selected is None


def test_plan_priority_reaches_cpu_action_scoring():
    from harnesses.cpu.adaptive_explorer import AdaptiveExplorer

    explorer = AdaptiveExplorer()
    explorer.candidates = [
        {"action": "press_key", "key": "Space"},
        {"action": "press_key", "key": "ArrowRight",
         "_candidate_key": "behavior:follow_target:coin:collect:coin-1",
         "_behavior_plan_step_id": "approach-coin",
         "_behavior_plan_priority": 100},
    ]
    chosen, _reason = explorer._select("unknown", force_explore=False)

    assert chosen == 1


@pytest.mark.parametrize(("measure", "operator", "value", "expected"), [
    ("distance_px", "lte", 61, True),
    ("horizontal_offset_px", "eq", 60, True),
    ("vertical_offset_px", "eq", -10, True),
    ("relative_direction_x", "eq", "right", True),
    ("alignment_y_px", "lte", 11, True),
    ("relative_velocity_x_px_s", "eq", -3, True),
])
def test_behavior_spatial_conditions_use_fresh_tracked_relation_outputs(
        measure, operator, value, expected):
    from harnesses.cpu.behaviors import spatial_condition_matches

    entities = [
        {"track_id": "p", "entity_type": "avatar", "semantic_role": "player",
         "centroid": (10, 20), "velocity": (4, 2), "freshness_s": .1,
         "confidence": .9, "missed_observations": 0},
        {"track_id": "target", "entity_type": "coin", "centroid": (70, 10),
         "velocity": (1, 2), "freshness_s": .1, "confidence": .8,
         "missed_observations": 0},
    ]
    condition = {"kind": "spatial", "entity_type": "coin", "measure": measure,
        "operator": operator, "value": value}

    assert spatial_condition_matches(condition, entities) is expected
    entities[1]["freshness_s"] = 1.0
    assert spatial_condition_matches(condition, entities) is False


def test_behavior_outcome_tracker_uses_spatial_predicates_and_keeps_stale_unknown():
    from harnesses.cpu.programs import ExecutionProgressTracker

    condition = {"kind": "spatial", "entity_type": "coin", "measure": "distance_px",
        "operator": "lte", "value": 30}
    entities = [
        {"track_id": "p", "entity_type": "avatar", "semantic_role": "player",
         "centroid": (10, 10), "velocity": (0, 0), "freshness_s": .1,
         "confidence": .9, "missed_observations": 0},
        {"track_id": "c", "entity_type": "coin", "centroid": (30, 10),
         "velocity": (0, 0), "freshness_s": .1, "confidence": .8,
         "missed_observations": 0},
    ]

    assert ExecutionProgressTracker.condition_met(condition, entities=entities) is True
    entities[1]["freshness_s"] = .8
    assert ExecutionProgressTracker.condition_met(condition, entities=entities) is None


def test_priority_behavior_plan_selects_highest_priority_satisfied_step():
    from harnesses.cpu.behaviors import validate_behavior_plan, select_behavior_plan_step

    def step(step_id, priority):
        return {"id": step_id, "priority": priority, "condition": {"kind": "always"},
            "behavior": {"behavior_type": "maintain_position", "objective": step_id,
                "target_entity_type": None, "target_region": [.4, .4, .2, .2],
                "controls": {"right": "ArrowRight"}, "parameters": {},
                "completion_condition": {}, "failure_condition": {}}}

    plan = validate_behavior_plan({"mode": "priority", "steps": [step("low", 1), step("high", 5)]},
        allowed_keys={"ArrowRight"})
    assert select_behavior_plan_step(plan, entities=[])["id"] == "high"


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


def test_offline_controller_logic_enters_native_cpu_candidate_pool():
    """The recorded line-following rule is represented as an ordinary CPU candidate."""
    import asyncio
    from dataclasses import asdict
    from harnesses.cpu.adaptive_explorer import AdaptiveExplorer
    from harnesses.cpu.behaviors import validate_behavior_plan
    from harnesses.cpu.tracking import ObjectTracker
    from tests.harness_fixtures import basic_harness_context

    async def scenario():
        frame = Image.new("RGB", (120, 100), (15, 15, 15))
        draw = ImageDraw.Draw(frame)
        draw.rectangle((58, 8, 61, 91), fill=(150, 230, 40))
        draw.rectangle((46, 75, 53, 82), fill=(45, 145, 230))
        tracker = ObjectTracker(max_distance=24)
        line_tracks = tracker.update(frame, _offline_descriptions()[0],
            observation_id="off-line-4932", timestamp_s=10.0, scene_id="playfield")
        player_tracks = tracker.update(frame, _offline_descriptions()[1],
            observation_id="off-line-4932", timestamp_s=10.0, scene_id="playfield")
        tracks = [{**asdict(track), "timestamp_s": track.last_timestamp_s,
                   "freshness_s": 0.0} for track in (*line_tracks, *player_tracks)]
        line = next(row for row in tracks if row["entity_type"] == "green_course_line")
        player = next(row for row in tracks if row["entity_type"] == "blue_player")
        plan = validate_behavior_plan({"mode": "sequence", "steps": [{
            "id": "center-player-on-course", "priority": 10,
            "condition": {"kind": "entity_present", "entity_type": "blue_player"},
            "behavior": {"behavior_type": "maintain_position",
                "objective": "align the player with the course line",
                "target_entity_type": "green_course_line", "target_region": None,
                "controls": {"left": "a", "right": "d"},
                "parameters": {"alignment": "x", "tolerance_px": 8,
                    "duration_s": .2},
                "completion_condition": {"kind": "spatial", "entity_type": "green_course_line",
                    "measure": "alignment_x_px", "operator": "lte", "value": 8},
                "failure_condition": {"kind": "lifecycle", "state": "failure"}}}]},
            allowed_keys={"a", "d"})
        explorer = AdaptiveExplorer()
        try:
            await explorer.activate(basic_harness_context())
            explorer.viewport = (120, 100)
            explorer.update_visual_candidates(tracks,
                player_position=player["centroid"], timestamp_s=10.0,
                lifecycle_state="active", objective_id="stay-on-course",
                behavior_plan=plan,
                gameplay_context={"lifecycle_state": "active",
                    "objective": "align the player with the course line"})
            candidate = next(row for row in explorer.candidates
                if row.get("_behavior_type") == "maintain_position")
            assert candidate["action"] == "press_key"
            assert candidate["key"] == "d"
            assert candidate["_behavior_target_track_id"] == line["track_id"]
            assert candidate["_behavior_plan_step_id"] == "center-player-on-course"
            assert candidate["_behavior_plan_priority"] == 10
            assert explorer._behavior_plan_state["mode"] == "sequence"
        finally:
            await explorer.close()

    asyncio.run(scenario())


def test_behavior_prerequisite_gaps_request_visual_help_only_for_missing_inputs():
    from harnesses.cpu.adaptive_explorer import AdaptiveExplorer

    explorer = AdaptiveExplorer()
    gaps = explorer.behavior_prerequisite_gaps([])
    assert "player_localization" in gaps
    assert "actionable_entity_definition" in gaps
    assert explorer.behavior_prerequisite_gaps([
        {"track_id": "p", "entity_type": "avatar", "semantic_role": "player",
         "confidence": .9, "missed_observations": 0,
         "centroid": (40, 50), "captured_at_monotonic_s": 2.0},
        {"track_id": "t", "entity_type": "coin", "semantic_role": "resource",
         "confidence": .9, "missed_observations": 0,
         "centroid": (60, 50), "velocity": (0.0, 0.0),
         "captured_at_monotonic_s": 2.0},
    ]) == []

