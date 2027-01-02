from dataclasses import replace

import cv2
import numpy as np
import pytest

from agents._gcav4.perception import (COLOURS, Detector,
    MIN_COMPONENT_AREA_FRACTION, MIN_COMPONENT_AREA_PX, Object)
from agents._gcav4.behaviour import BehaviourController, combine_scores


def test_component_memory_uses_detector_identity_and_descriptor_association():
    frame = np.zeros((120, 160, 3), np.uint8)
    cv2.circle(frame, (70, 60), 9, (0, 255, 0), -1)
    detector = Detector()

    detected = detector.detect(frame, ("green", "round", "small"), now=1.0)

    assert len(detected) == 1
    component = detected[0]
    memory = detector.component_memory[component.component_id]
    assert component.component_id == component.id
    assert memory["component_id"] == component.component_id
    assert memory["bbox"] == component.bbox
    assert memory["colour"] == "green"
    assert memory["descriptor"] == ("green", "round", "small")
    assert memory["descriptors"] == (("green", "round", "small"),)
    assert memory["last_seen_observation"] == 1.0
    memory["semantics"]["physical-component-test"] = {"role": "test"}

    moved = np.zeros_like(frame)
    cv2.circle(moved, (73, 60), 9, (0, 255, 0), -1)
    updated = detector.detect(moved, ("green", "round", "small"), now=1.1)
    assert updated[0].id == component.id
    assert updated[0].component_id == component.component_id
    assert detector.component_memory[component.component_id]["bbox"] == updated[0].bbox
    assert detector.component_memory[component.component_id]["last_seen_observation"] == 1.1
    assert detector.component_memory[component.component_id]["semantics"][
        "physical-component-test"] == {"role": "test"}


def test_detector_applies_absolute_and_relative_component_area_thresholds():
    assert MIN_COMPONENT_AREA_PX == 18
    assert MIN_COMPONENT_AREA_FRACTION == .000008
    frame = np.zeros((100, 100, 3), np.uint8)
    cv2.rectangle(frame, (10, 10), (14, 13), (0, 255, 0), -1)  # 20 px
    cv2.rectangle(frame, (40, 10), (42, 15), (0, 255, 0), -1)  # 18 px
    cv2.rectangle(frame, (70, 10), (74, 12), (0, 255, 0), -1)  # 15 px
    components = Detector._connected_colour_components(
        cv2.cvtColor(frame, cv2.COLOR_BGR2HSV), "green")
    areas = [int(components[3][index, cv2.CC_STAT_AREA])
        for index in range(1, components[1])]
    assert sorted(areas) == [15, 18, 20]
    detected = Detector().detect(frame, ("green", None, None), now=1.0)
    assert [item.bbox for item in detected] == [(10, 10, 5, 4), (40, 10, 3, 6)]

    larger_frame = np.zeros((1700, 1700, 3), np.uint8)
    cv2.rectangle(larger_frame, (10, 10), (14, 13), (0, 255, 0), -1)
    relative_floor = int(1700 * 1700 * MIN_COMPONENT_AREA_FRACTION)
    assert relative_floor == 23
    assert Detector().detect(larger_frame, ("green", None, None), now=1.0) == []


def test_lightweight_color_only_extraction_skips_unused_shape_geometry(monkeypatch):
    frame = np.zeros((120, 160, 3), np.uint8)
    cv2.circle(frame, (45, 60), 8, (0, 255, 0), -1)
    cv2.rectangle(frame, (100, 50), (118, 62), (0, 255, 0), -1)

    def unexpected_shape_geometry(*_args, **_kwargs):
        raise AssertionError("lightweight color-only extraction must not calculate shape geometry")

    original_shape_features = Detector._shape_features_from_mask
    monkeypatch.setattr(Detector, "_shape_features_from_mask",
        staticmethod(unexpected_shape_geometry))
    detector = Detector()
    detected = detector.detect(frame, ("green", None, None), now=1.0,
        observation_id="lightweight-color-only", track=False)

    assert [item.bbox for item in detected] == [
        (100, 50, 19, 13), (37, 52, 17, 17)]
    assert all(item.component_id is None for item in detected)
    assert all(item.confidence == pytest.approx(1.0) for item in detected)
    assert all(item.observation_id == "lightweight-color-only" and
        item.source_observation_id == "lightweight-color-only" and
        item.detected_at == pytest.approx(1.0) for item in detected)

    monkeypatch.setattr(Detector, "_shape_features_from_mask",
        staticmethod(original_shape_features))
    profile = {"p03_calls": []}
    shaped = detector.detect(frame, ("green", "round", "small"), now=1.0,
        observation_id="lightweight-color-only", pipeline_profile=profile)

    assert {item.bbox for item in shaped} == {
        (100, 50, 19, 13), (37, 52, 17, 17)}
    assert profile["p03_calls"][0]["component_cache_hit"] is True


def test_retained_blarglike_panel_uses_18_pixel_area_floor():
    from pathlib import Path

    path = Path(__file__).resolve().parents[1] / "data/experiments/V4.5.43-GCA-Starter/20261230T122344Z/green-round-tiny-diagnostic-438/threshold-sweep-input-original-panel.png"
    frame = cv2.imread(str(path))
    assert frame is not None and frame.shape == (480, 800, 3)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    components = Detector._connected_colour_components(hsv, "green")
    areas = [int(components[3][index, cv2.CC_STAT_AREA])
        for index in range(1, components[1])]
    before = sum(area >= 7 for area in areas)
    after = sum(area >= 18 for area in areas)

    assert before == 233
    assert after == 0
    assert Detector().detect(frame, ("green", "round", "tiny"), now=1.0) == []


def test_detector_preserves_multiple_same_colour_tracks():
    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(frame, (50, 50), 8, (0, 255, 0), -1)
    cv2.circle(frame, (200, 100), 8, (0, 255, 0), -1)
    detector = Detector()
    first = detector.detect(frame, ("green", None, None))
    second = detector.detect(frame, ("green", None, None))
    assert len(first) == 2
    assert {item.id for item in first} == {item.id for item in second}
    assert {item.component_id for item in first} == {
        item.component_id for item in second}
    assert all(item.component_id is not None for item in first)


def test_component_ids_and_descriptor_outputs_are_repeatable():
    frames = []
    for offset in (0, 4):
        frame = np.zeros((180, 260, 3), np.uint8)
        cv2.circle(frame, (60 + offset, 60), 9, (0, 255, 0), -1)
        cv2.rectangle(frame, (160 + offset, 80), (185 + offset, 94),
            (0, 255, 0), -1)
        frames.append(frame)
    descriptor = ("green", None, None)
    outputs = []
    for _ in range(2):
        detector = Detector()
        observations = [detector.detect(frame, descriptor, now=timestamp)
            for frame, timestamp in zip(frames, (1.0, 1.1))]
        outputs.append([[(item.id, item.component_id, item.point, item.bbox,
            item.confidence) for item in row] for row in observations])
    assert outputs[0] == outputs[1]
    assert [item[1] for item in outputs[0][0]] == [
        item[1] for item in outputs[0][1]]


def test_registered_component_lookup_uses_current_colour_spatial_index(monkeypatch):
    detector = Detector()
    for index in range(50):
        component_id = 1_000_000_001 + index
        bbox = (index * 50, 40, 20, 20)
        detector._component_ids_by_frame_bbox[("green", bbox)] = component_id
    similarity_calls = 0
    original = Detector._component_box_similarity

    def count_similarity(first, second):
        nonlocal similarity_calls
        similarity_calls += 1
        return original(first, second)

    monkeypatch.setattr(Detector, "_component_box_similarity",
        staticmethod(count_similarity))

    assert detector._registered_component_id_for("green", (1251, 40, 20, 20)) == \
        1_000_000_026
    assert similarity_calls == 1
    cached_index = detector._registered_component_spatial_cache["green"]
    assert detector._registered_component_id_for("green", (1251, 40, 20, 20)) == \
        1_000_000_026
    assert detector._registered_component_spatial_cache["green"] is cached_index
    assert similarity_calls == 2


def test_component_memory_shares_identity_across_matching_descriptors():
    frame = np.zeros((220, 320, 3), np.uint8)
    cv2.circle(frame, (70, 80), 10, (0, 255, 0), -1)
    cv2.rectangle(frame, (210, 90), (238, 104), (0, 255, 0), -1)
    detector = Detector()
    broad = detector.detect(frame, ("green", None, None), now=1.0)
    round_only = detector.detect(frame, ("green", "round", "small"), now=1.0)

    circle = next(row for row in broad if row.bbox == round_only[0].bbox)
    assert circle.id == round_only[0].id
    assert circle.component_id == round_only[0].component_id
    memory = detector.component_memory[circle.component_id]
    assert memory["descriptors"] == (("green", None, None),
        ("green", "round", "small"))
    assert len({row.component_id for row in broad}) == len(broad)


def test_component_appearance_change_invalidates_descriptor_evaluation():
    frame = np.zeros((140, 180, 3), np.uint8)
    cv2.circle(frame, (80, 70), 12, (0, 255, 0), -1)
    detector = Detector()
    descriptor = ("green", "round", "small")
    physical = detector.observe_components(frame, now=1.0,
        observation_id="appearance-o1", colours=("green",), max_width=180)[0]
    detector.detect(frame, descriptor, now=1.0,
        observation_id="appearance-o1")
    record = detector.component_memory[physical.component_id]
    original_revision = record["visual_revision"]
    assert descriptor in record["descriptor_evaluations"]

    changed = frame.copy()
    cv2.rectangle(changed, (77, 67), (83, 73), (0, 180, 0), -1)
    observed = detector.observe_components(changed, now=1.1,
        observation_id="appearance-o2", colours=("green",), max_width=180)[0]

    record = detector.component_memory[physical.component_id]
    assert observed.component_id == physical.component_id
    assert record["bbox"] == physical.bbox
    assert record["pixel_area"] == 441
    assert record["visual_revision"] > original_revision
    assert descriptor not in record.get("descriptor_evaluations", {})


def test_descriptor_detection_populates_complete_visible_colour_registry_first(
        monkeypatch):
    frame = np.zeros((240, 320, 3), np.uint8)
    cv2.circle(frame, (70, 80), 9, (0, 255, 0), -1)
    cv2.circle(frame, (220, 150), 25, (0, 255, 0), -1)
    detector = Detector()
    original = Detector._connected_colour_components
    calls = 0

    def counted(hsv, colour, **kwargs):
        nonlocal calls
        calls += 1
        return original(hsv, colour, **kwargs)

    monkeypatch.setattr(Detector, "_connected_colour_components", staticmethod(counted))
    found = detector.detect(frame, ("green", "round", "tiny"), now=1.0,
        observation_id="registry-first")

    assert len(found) == 1
    assert calls == 1
    current = [record for record in detector.component_memory.values()
        if record.get("component_observation_id") == "registry-first"]
    lightweight = list(detector.lightweight_component_records.values())
    assert len(current) == 1
    assert len(lightweight) == 1
    assert all(record.get("component_id") is None for record in lightweight)
    frame_context_id = next(iter(
        detector._incremental_frame_streams.values()))["context"][
            "frame_context_id"]
    assert detector._component_registry_observation_by_colour["green"] == \
        ((1.0, "registry-first"), frame_context_id)


def test_registered_descriptor_views_reuse_physical_tracking_without_assignment(
        monkeypatch):
    frame = np.zeros((180, 260, 3), np.uint8)
    cv2.circle(frame, (70, 80), 10, (0, 255, 0), -1)
    detector = Detector()
    physical = detector.observe_components(frame, now=1.0,
        observation_id="shared-o1", colours=("green",), max_width=260)
    assert len(physical) == 1
    expected = physical[0]

    def unexpected_assignment(*_args, **_kwargs):
        raise AssertionError("descriptor views must reuse physical tracking")

    monkeypatch.setattr(detector, "_local_assignment", unexpected_assignment)
    descriptor_view = detector.detect(frame, ("green", "round", "small"),
        now=1.0, observation_id="shared-o1", hsv=cv2.cvtColor(
            frame, cv2.COLOR_BGR2HSV))

    assert len(descriptor_view) == 1
    assert descriptor_view[0].id == expected.id
    assert descriptor_view[0].component_id == expected.component_id
    assert descriptor_view[0].point == expected.point
    assert descriptor_view[0].displacement == expected.displacement
    assert detector._states[("green", "round", "small")][expected.id] is \
        detector._states[("green", None, None)][expected.id]
    assert detector.component_memory[expected.component_id]["physical_object"].id == expected.id


def test_descriptor_views_preserve_authoritative_displacement_for_one_observation():
    detector = Detector()
    descriptor_a = ("green", "round", "small")
    descriptor_b = ("green", None, None)

    def frame(x):
        image = np.zeros((180, 260, 3), np.uint8)
        cv2.circle(image, (x, 80), 10, (0, 255, 0), -1)
        return image

    detector.detect(frame(50), descriptor_a, now=1.0, observation_id="move-1")
    moved = detector.detect(frame(65), descriptor_a, now=1.2,
        observation_id="move-2")[0]
    record = detector.component_memory[moved.component_id]
    physical = record["physical_object"]
    tracking_state = record["tracking_state"]
    state_age = tracking_state.age
    descriptor_b_view = detector.detect(frame(65), descriptor_b, now=1.21,
        observation_id="move-2")[0]

    assert physical.displacement == (15.0, 0.0)
    assert physical.displacement_start_at == 1.0
    assert physical.displacement_end_at == 1.2
    assert descriptor_b_view.displacement == physical.displacement
    assert descriptor_b_view.displacement_start_at == physical.displacement_start_at
    assert descriptor_b_view.displacement_end_at == physical.displacement_end_at
    assert record["physical_object"].displacement == physical.displacement
    assert record["tracking_state"] is tracking_state
    assert tracking_state.age == state_age


def test_extraction_rows_are_cached_under_extraction_level_key():
    detector = Detector()
    frame = np.zeros((100, 140, 3), np.uint8)
    cv2.circle(frame, (50, 50), 8, (0, 255, 0), -1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    components = detector._connected_colour_components(hsv, "green")
    frame_context = {}
    registered = detector._register_component_sets([(components, 0, 0)],
        "green", 140, 100, 1, (1.0, 1.0), 1.0, "cache-o1",
        frame_context, frame)
    row = next(iter(registered[(id(components), 0, 0)].values()))
    row["component_id"] = 77
    row["record"]["visual_attributes"]["shape_features"] = (0.9, 8, 0.8)

    repeated = detector._register_component_sets([(components, 0, 0)],
        "green", 140, 100, 1, (1.0, 1.0), 1.0, "cache-o1",
        frame_context, frame)

    extraction_key = (id(components), "green", 0, 0, 1.0, 1.0)
    assert tuple(frame_context["registered_component_extractions"]) == (extraction_key,)
    reused = next(iter(repeated[(id(components), 0, 0)].values()))
    assert reused is row
    assert reused["component_id"] == 77
    assert reused["record"]["visual_attributes"]["shape_features"] == (0.9, 8, 0.8)


def test_component_identity_reconciliation_migrates_registry_state_and_caches():
    detector = Detector()
    descriptor = ("green", "round", "small")
    bbox = (30, 40, 20, 20)
    retained_id, superseded_id = 1_000_000_021, 1_000_000_022
    shared_state = detector._states.setdefault(descriptor, {})
    from agents._gcav4.perception import _TrackState
    state = _TrackState(42, np.zeros((4, 1)), np.eye(4), 1.0, 1.0,
        (40.0, 50.0), 20.0, .9, bbox)
    shared_state[42] = state
    detector._component_identity_by_track[(descriptor, 42)] = retained_id
    detector._component_ids_by_frame_bbox[("green", bbox)] = superseded_id
    detector._component_boxes_by_frame_id = {
        retained_id: [(30, 40, 20, 20)], superseded_id: [bbox]}
    retained = {"component_id": retained_id, "colour": "green",
        "bbox": bbox, "descriptors": (descriptor,),
        "semantics": {"retained": {"role": "player"}}}
    superseded = {"component_id": superseded_id, "colour": "green",
        "bbox": bbox, "descriptors": (("green", None, None),),
        "semantics": {"superseded": {"role": "target"}},
        "detector_views": {"view": {"candidate": (1, 2, 3, 4, bbox)}},
        "group_member_component_ids": (superseded_id,)}
    detector.component_memory = {retained_id: retained,
        superseded_id: superseded}
    detector._incremental_view_metadata["view"] = {
        "component_ids": (superseded_id,)}

    assigned = detector._component_id_for(descriptor, 42, bbox, now=1.0,
        observation_id="merge-frame")

    assert assigned == retained_id
    assert superseded_id not in detector.component_memory
    assert detector._component_ids_by_frame_bbox[("green", bbox)] == retained_id
    assert detector._component_identity_by_track[(descriptor, 42)] == retained_id
    assert detector._incremental_view_metadata["view"]["component_ids"] == \
        (retained_id,)
    assert detector.component_memory[retained_id]["semantics"] == {
        "retained": {"role": "player"}, "superseded": {"role": "target"}}
    assert detector.component_memory[retained_id]["group_member_component_ids"] == \
        (retained_id,)


def test_scaled_registry_descriptor_uses_source_scale_for_size_and_appearance(
        monkeypatch):
    source = np.zeros((300, 480, 3), np.uint8)
    cv2.circle(source, (120, 100), 9, (0, 255, 0), -1)
    working = cv2.resize(source, (240, 150), interpolation=cv2.INTER_AREA)
    detector = Detector()
    original_size_fit = Detector._size_fit
    size_dimensions = []

    def record_size_context(size, width, height, frame_width, frame_height, shape):
        size_dimensions.append((frame_width, frame_height))
        return original_size_fit(size, width, height, frame_width, frame_height,
            shape)

    monkeypatch.setattr(Detector, "_size_fit", staticmethod(record_size_context))
    appearance_inputs = []
    original_appearance_data = detector._appearance_data

    def record_appearance_input(image, bbox, cache, **kwargs):
        appearance_inputs.append((image.shape[:2], tuple(bbox)))
        return original_appearance_data(image, bbox, cache, **kwargs)

    detector._appearance_data = record_appearance_input
    detected = detector.detect(working, ("green", "round", "tiny"), now=1.0,
        observation_id="scaled-frame", coordinate_scale=(2.0, 2.0))

    assert len(detected) == 1
    assert detected[0].bbox == (110, 90, 20, 20)
    assert (480, 300) in size_dimensions
    assert appearance_inputs == [((300, 480), (110, 90, 20, 20))]


def test_component_registry_expires_physical_tracks_even_without_descriptor_call():
    detector = Detector()
    descriptor = ("green", "round", "small")
    component_id = 1_000_000_031
    from agents._gcav4.perception import _TrackState
    state = _TrackState(51, np.zeros((4, 1)), np.eye(4), 1.0, 1.0,
        (20.0, 20.0), 12.0, .9, (14, 14, 12, 12))
    detector._states[descriptor] = {51: state}
    detector._component_identity_by_track[(descriptor, 51)] = component_id
    detector.component_memory[component_id] = {"component_id": component_id,
        "colour": "green", "bbox": (14, 14, 12, 12),
        "last_seen_observation": 1.0, "tracking_state": state,
        "descriptors": (descriptor,), "descriptor_last_seen": {descriptor: 1.0}}

    detector.detect(np.zeros((80, 100, 3), np.uint8),
        ("blue", None, None), now=4.0, observation_id="unrelated-frame")

    assert component_id not in detector.component_memory
    assert (descriptor, 51) not in detector._component_identity_by_track
    assert all(51 not in states for states in detector._states.values())


def test_descriptor_association_expires_while_physical_component_remains():
    detector = Detector()
    descriptor = ("green", "round", "small")
    component_id = 1_000_000_032
    from agents._gcav4.perception import _TrackState
    state = _TrackState(52, np.zeros((4, 1)), np.eye(4), 3.0, 3.0,
        (20.0, 20.0), 12.0, .9, (14, 14, 12, 12))
    detector._states[("green", None, None)] = {52: state}
    detector._states[descriptor] = {52: state}
    detector._component_identity_by_track[("green", None, None), 52] = component_id
    detector._component_identity_by_track[descriptor, 52] = component_id
    detector.component_memory[component_id] = {"component_id": component_id,
        "colour": "green", "bbox": (14, 14, 12, 12),
        "last_seen_observation": 3.0, "tracking_state": state,
        "descriptors": (descriptor,), "descriptor_last_seen": {descriptor: 1.0}}

    detector.detect(np.zeros((80, 100, 3), np.uint8),
        ("blue", None, None), now=4.0, observation_id="descriptor-expiry")

    assert component_id in detector.component_memory
    assert descriptor not in detector.component_memory[component_id]["descriptors"]
    assert descriptor not in detector.component_memory[component_id][
        "descriptor_last_seen"]
    assert (descriptor, 52) not in detector._component_identity_by_track
    assert 52 in detector._states[("green", None, None)]


def test_expanded_region_cache_is_scoped_to_coordinate_context():
    detector = Detector()
    component_id = 1_000_000_041
    detector.component_memory[component_id] = {"component_id": component_id,
        "colour": "green", "bbox": (15, 15, 20, 20)}
    previous = np.zeros((100, 100, 3), np.uint8)
    current = previous.copy()
    cv2.circle(current, (18, 18), 4, (0, 255, 0), -1)
    context = {"previous_frame": previous,
        "previous_hsv": cv2.cvtColor(previous, cv2.COLOR_BGR2HSV),
        "current_frame": current, "regions": (), "colour_delta_regions": {}}
    current_hsv = cv2.cvtColor(current, cv2.COLOR_BGR2HSV)

    full = detector._shared_incremental_regions(context, "green", 100, 100,
        (1.0, 1.0), current_hsv=current_hsv)
    half = detector._shared_incremental_regions(context, "green", 100, 100,
        (2.0, 2.0), current_hsv=current_hsv)

    assert full["regions"] != half["regions"]


def test_registered_descriptor_detection_skips_component_extraction(monkeypatch):
    frame = np.zeros((180, 260, 3), np.uint8)
    cv2.circle(frame, (70, 80), 10, (0, 255, 0), -1)
    detector = Detector()
    physical = detector.observe_components(frame, now=1.0,
        observation_id="shared-o1", colours=("green",), max_width=260)[0]

    def unexpected_extraction(*_args, **_kwargs):
        raise AssertionError("descriptor matching must read registered attributes")

    monkeypatch.setattr(Detector, "_connected_colour_components",
        staticmethod(unexpected_extraction))
    profile = {"p03_calls": [], "p06_calls": []}
    view = detector.detect(frame, ("green", "round", "small"), now=1.0,
        observation_id="shared-o1", pipeline_profile=profile)

    assert [item.component_id for item in view] == [physical.component_id]
    assert profile["p03_calls"][0]["incremental_mode"] == \
        "shared_component_registry"
    assert profile["p06_calls"][0]["association_algorithm"] == \
        "shared_component_registry"


def test_descriptor_localization_uses_registered_component_displacement():
    detector = Detector()
    controller = BehaviourController()
    controller.install(_strategy(colour="green"))
    observations = []
    for now, center, observation_id in (
            (1.0, (70, 80), "physical-o1"),
            (1.1, (75, 80), "physical-o2")):
        frame = np.zeros((180, 260, 3), np.uint8)
        cv2.circle(frame, center, 10, (0, 255, 0), -1)
        physical = detector.observe_components(frame, now=now,
            observation_id=observation_id, colours=("green",), max_width=260)
        descriptor = detector.detect(frame, ("green", "round", "small"),
            now=now, observation_id=observation_id,
            hsv=cv2.cvtColor(frame, cv2.COLOR_BGR2HSV))
        observations.append((physical[0], descriptor[0]))

    physical, localized = observations[1]
    assert localized.component_id == physical.component_id
    assert localized.id == physical.id
    assert localized.displacement == physical.displacement
    assert localized.displacement == pytest.approx((5.0, 0.0))
    assert controller._player([localized], ["ArrowRight"], (1.0, 1.1)) is localized
    assert controller.last_descriptor_action_alignment == pytest.approx(1.0)


def test_approximate_component_memory_association_preserves_identity_across_descriptors():
    frame = np.zeros((180, 260, 3), np.uint8)
    cv2.circle(frame, (70, 80), 10, (0, 255, 0), -1)
    detector = Detector()
    original = detector.detect(frame, ("green", None, None), now=1.0,
        observation_id="observation-1")[0]
    detector._component_ids_by_frame_bbox = {}

    associated = detector._component_id_for(("green", "round", "small"),
        9001, (original.bbox[0] + 3, original.bbox[1] + 2,
            original.bbox[2] - 1, original.bbox[3]),
        now=1.1, observation_id="observation-2")

    assert associated == original.component_id
    assert detector._component_identity_by_track[(
        ("green", "round", "small"), 9001)] == original.component_id


def test_approximate_component_memory_keeps_spatially_separated_objects_distinct():
    frame = np.zeros((180, 320, 3), np.uint8)
    cv2.circle(frame, (60, 80), 10, (0, 255, 0), -1)
    cv2.circle(frame, (220, 80), 10, (0, 255, 0), -1)
    detector = Detector()
    original = detector.detect(frame, ("green", None, None), now=1.0,
        observation_id="observation-1")
    by_x = sorted(original, key=lambda item: item.point[0])
    assert by_x[0].component_id != by_x[1].component_id
    detector._component_ids_by_frame_bbox = {}

    left = detector._component_id_for(("green", "round", "small"), 9101,
        (by_x[0].bbox[0] + 2, by_x[0].bbox[1], *by_x[0].bbox[2:]),
        now=1.1, observation_id="observation-2")
    right = detector._component_id_for(("green", "round", "small"), 9102,
        (by_x[1].bbox[0] - 2, by_x[1].bbox[1], *by_x[1].bbox[2:]),
        now=1.1, observation_id="observation-2")

    assert left == by_x[0].component_id
    assert right == by_x[1].component_id
    assert left != right


def test_same_observation_approximate_component_matching_does_not_merge_close_boxes():
    detector = Detector()
    descriptor = ("green", "round", "small")
    component_id = 1_000_000_123
    detector.component_memory[component_id] = {
        "component_id": component_id, "bbox": (98, 40, 2, 20),
        "colour": "green", "last_seen_observation": 2.0,
        "last_seen_observation_id": "observation-2",
    }

    first = detector._component_id_for(descriptor, 9201, (98, 40, 2, 20),
        now=2.0, observation_id="observation-2")
    detector.component_memory[component_id].update({"bbox": (98, 40, 2, 20),
        "last_seen_observation": 2.0,
        "last_seen_observation_id": "observation-2"})
    second = detector._component_id_for(descriptor, 9202, (102, 40, 2, 20),
        now=2.0, observation_id="observation-2")

    assert first == component_id
    assert second != first


def test_same_observation_matching_preserves_shifted_high_overlap_component():
    detector = Detector()
    descriptor = ("green", "round", "small")
    component_id = 1_000_000_124
    detector.component_memory[component_id] = {
        "component_id": component_id, "bbox": (50, 40, 20, 20),
        "colour": "green", "last_seen_observation": 2.0,
        "last_seen_observation_id": "observation-2",
    }
    detector._component_ids_by_frame_bbox[("green", (50, 40, 20, 20))] = component_id

    shifted = detector._component_id_for(descriptor, 9301, (55, 40, 20, 20),
        now=2.0, observation_id="observation-2")

    assert shifted == component_id


def test_same_observation_matching_does_not_merge_distinct_overlapping_boxes():
    detector = Detector()
    descriptor = ("green", "round", "small")
    component_id = 1_000_000_125
    detector.component_memory[component_id] = {
        "component_id": component_id, "bbox": (0, 0, 20, 20),
        "colour": "green", "last_seen_observation": 2.0,
        "last_seen_observation_id": "observation-2",
    }
    detector._component_ids_by_frame_bbox[("green", (0, 0, 20, 20))] = component_id

    distinct = detector._component_id_for(descriptor, 9401, (10, 0, 20, 20),
        now=2.0, observation_id="observation-2")

    assert distinct != component_id


def test_component_identity_is_unique_and_persistent_across_descriptor_updates():
    first = np.zeros((180, 260, 3), np.uint8)
    cv2.circle(first, (60, 60), 9, (0, 255, 0), -1)
    cv2.circle(first, (190, 120), 9, (0, 255, 0), -1)
    moved = np.zeros_like(first)
    cv2.circle(moved, (64, 61), 9, (0, 255, 0), -1)
    cv2.circle(moved, (186, 118), 9, (0, 255, 0), -1)
    detector = Detector()
    descriptor = ("green", "round", "small")

    first_view = detector.detect(first, descriptor, now=1.0,
        observation_id="o1")
    broad_view = detector.detect(first, ("green", None, None), now=1.0,
        observation_id="o1")
    second_view = detector.detect(moved, descriptor, now=1.1,
        observation_id="o2")
    second_broad = detector.detect(moved, ("green", None, None), now=1.1,
        observation_id="o2")

    by_x = lambda rows: sorted(rows, key=lambda row: row.point[0])
    assert [row.component_id for row in by_x(first_view)] == [
        row.component_id for row in by_x(broad_view)]
    assert [row.component_id for row in by_x(first_view)] == [
        row.component_id for row in by_x(second_view)]
    assert [row.component_id for row in by_x(second_view)] == [
        row.component_id for row in by_x(second_broad)]
    assert len({row.component_id for row in second_view}) == 2


def test_descriptor_change_inherits_the_shared_colour_track_identity():
    first = np.zeros((140, 180, 3), np.uint8)
    cv2.circle(first, (70, 60), 9, (0, 255, 0), -1)
    second = np.zeros_like(first)
    cv2.circle(second, (73, 62), 9, (0, 255, 0), -1)
    detector = Detector()

    detector.observe_components(first, now=1.0, observation_id="o1",
        colours=("green",))
    original = detector.detect(first, ("green", "round", "small"), now=1.0,
        observation_id="o1")[0]
    detector.observe_components(second, now=1.1, observation_id="o2",
        colours=("green",))
    updated = detector.detect(second, ("green", None, "small"), now=1.1,
        observation_id="o2")[0]

    assert updated.component_id == original.component_id


def test_unchanged_component_preserves_detection_origin_and_stationary_interval():
    frame = np.zeros((120, 160, 3), np.uint8)
    cv2.circle(frame, (70, 60), 9, (0, 255, 0), -1)
    detector = Detector()
    descriptor = ("green", "round", "small")
    first = detector.detect(frame, descriptor, now=1.0,
        observation_id="observation-1")[0]
    second = detector.detect(frame.copy(), descriptor, now=1.1,
        observation_id="observation-2")[0]

    assert second.component_id == first.component_id
    assert second.reused_unchanged
    assert second.observation_id == "observation-2"
    assert second.source_observation_id == "observation-1"
    assert second.detected_at == 1.0
    assert second.displacement == (0.0, 0.0)
    assert second.displacement_start_at == 1.0
    assert second.displacement_end_at == 1.1


def test_unchanged_shared_components_reuse_track_ids_without_candidate_matching():
    frame = np.zeros((480, 800, 3), np.uint8)
    cv2.circle(frame, (400, 240), 12, (0, 255, 0), -1)
    detector = Detector()
    first = detector.observe_components(frame, now=1.0,
        observation_id="origin", colours=("green",), max_width=640)[0]
    profile = {}
    second = detector.observe_components(frame.copy(), now=1.1,
        observation_id="unchanged", colours=("green",), max_width=640,
        pipeline_profile=profile)[0]

    assert second.id == first.id
    assert second.component_id == first.component_id
    assert second.observation_id == "unchanged"
    assert second.source_observation_id == "origin"
    assert second.detected_at == 1.0
    assert second.reused_unchanged
    assert second.displacement == (0.0, 0.0)
    call = profile["p06_calls"][0]
    assert call["association_algorithm"] == "unchanged_track_identity_reuse"
    assert call["spatial_query_result_count"] == 0
    assert call["local_matching_count"] == 0


def test_small_colour_threshold_crossing_invalidates_cached_component_region():
    detector = Detector()

    def frame(colour, unrelated_change=False):
        image = np.zeros((200, 300, 3), np.uint8)
        cv2.rectangle(image, (100, 70), (140, 110), colour, -1)
        if unrelated_change:
            cv2.rectangle(image, (240, 20), (265, 45), (255, 255, 255), -1)
        return image

    first = detector.observe_components(frame((207, 235, 15)), now=1.0,
        observation_id="green-frame", colours=("green", "cyan"),
        max_width=640)
    assert len(first) == 1 and first[0].detector_provenance[0] == "green"
    profile = {}
    second = detector.observe_components(frame((207, 229, 10), True), now=1.1,
        observation_id="cyan-frame", colours=("green", "cyan"),
        max_width=640, pipeline_profile=profile)

    assert len(second) == 1
    assert second[0].detector_provenance[0] == "cyan"
    assert second[0].source_observation_id == "cyan-frame"
    assert not second[0].reused_unchanged
    assert all(row["incremental_mode"] != "unchanged_reuse" or
        row["candidate_count"] == 0 for row in profile["p04_calls"])


def test_mutated_same_observation_frame_invalidates_scaled_candidate_cache():
    detector = Detector()
    frame = np.zeros((480, 800, 3), np.uint8)
    cv2.rectangle(frame, (100, 100), (140, 140), (207, 235, 15), -1)
    first = detector.observe_components(frame, now=1.0,
        observation_id="same-observation", colours=("green", "cyan"),
        max_width=640)
    assert len(first) == 1 and first[0].detector_provenance[0] == "green"

    # Reuse the exact ndarray and observation token after a small HSV threshold
    # crossing. Both the downscaled image and detector candidate cache must refresh.
    frame[100:141, 100:141] = (207, 229, 10)
    profile = {}
    second = detector.observe_components(frame, now=1.0,
        observation_id="same-observation", colours=("green", "cyan"),
        max_width=640, pipeline_profile=profile)

    assert len(second) == 1
    assert second[0].detector_provenance[0] == "cyan"
    assert not second[0].reused_unchanged


def test_scaled_motion_observation_preserves_source_area_threshold():
    frame = np.zeros((480, 800, 3), np.uint8)
    cv2.rectangle(frame, (100, 100), (104, 103), (0, 255, 0), -1)
    detector = Detector()

    components = detector.observe_components(frame, now=1.0,
        observation_id="scaled-source", colours=("green",))

    assert len(components) == 1
    assert components[0].bbox is not None
    assert components[0].bbox[2] * components[0].bbox[3] >= 18


def test_scaled_shared_components_keep_tracker_and_memory_in_source_coordinates():
    detector = Detector()
    descriptor_colour = "green"
    observations = []
    for now, x in ((1.0, 400), (1.1, 408)):
        frame = np.zeros((480, 800, 3), np.uint8)
        cv2.circle(frame, (x, 240), 12, (0, 255, 0), -1)
        rows = detector.observe_components(frame, now=now,
            observation_id=f"obs-{now}", colours=(descriptor_colour,),
            max_width=640)
        assert len(rows) == 1
        observations.append(rows[0])

    state = next(state for states in detector._states.values()
        for state in states.values())
    last = observations[-1]
    assert observations[0].point == (400.0, 240.0)
    assert last.point[0] - observations[0].point[0] == pytest.approx(8.0,
        abs=.5)
    assert last.displacement == pytest.approx(
        (last.point[0] - observations[0].point[0], 0.0), abs=.5)
    assert state.last_observed_point == last.point
    assert state.bbox == last.bbox
    assert detector.component_memory[last.component_id]["bbox"] == last.bbox


def test_lightweight_motion_discovery_associates_ids_and_promotes_only_selected():
    detector = Detector()
    frames = []
    lightweight = []
    for observation_id, now, x in (("light-1", 1.0, 30),
            ("light-2", 1.1, 35)):
        frame = np.zeros((120, 160, 3), np.uint8)
        cv2.circle(frame, (x, 60), 8, (0, 255, 0), -1)
        frames.append(frame)
        rows = detector.observe_components(frame, now=now,
            observation_id=observation_id, colours=("green",), max_width=None,
            track=False, associate_lightweight=True)
        assert len(rows) == 1
        lightweight.append(rows[0])

    first, current = lightweight
    assert current.component_id == first.component_id
    assert current.displacement == pytest.approx((5.0, 0.0), abs=1.0)
    assert current.displacement_start_at == pytest.approx(1.0)
    assert current.displacement_end_at == pytest.approx(1.1)
    promoted = detector.observe_components(frames[-1], now=1.1,
        observation_id="light-2", colours=("green",), max_width=None,
        track=True, component_ids={current.component_id})
    assert len(promoted) == 1
    assert promoted[0].component_id == current.component_id
    assert promoted[0].displacement == pytest.approx((5.0, 0.0), abs=1.0)


def test_lightweight_cache_is_associated_before_reuse_and_preserves_authority():
    detector = Detector()
    first = np.zeros((120, 160, 3), np.uint8)
    cv2.circle(first, (30, 60), 8, (0, 255, 0), -1)
    initial = detector.observe_components(first, now=1.0,
        observation_id="cache-1", colours=("green",), max_width=None,
        track=True)
    assert len(initial) == 1
    component_id = initial[0].component_id
    record = detector.component_memory[component_id]
    authoritative_object = record["physical_object"]
    authoritative_state = record["tracking_state"]

    moved = np.zeros_like(first)
    cv2.circle(moved, (35, 60), 8, (0, 255, 0), -1)
    unassociated = detector.observe_components(moved, now=1.1,
        observation_id="cache-2", colours=("green",), max_width=None,
        track=False, associate_lightweight=False)
    assert len(unassociated) == 1
    assert unassociated[0].component_id is None
    metadata = next(value for key, value in detector._incremental_view_metadata.items()
        if key[0] == ("green", None, None) and
        value.get("observation_token") == detector._prepare_incremental_frame(
            moved, 1.1, "cache-2")["observation_token"])
    assert metadata["lightweight_association_ready"] is False
    batch_associations = []
    associate_batch = detector._associate_physical_component_batch
    def count_association_batch(*args, **kwargs):
        batch_associations.append(None)
        return associate_batch(*args, **kwargs)
    detector._associate_physical_component_batch = count_association_batch
    associated = detector.observe_components(moved, now=1.1,
        observation_id="cache-2", colours=("green",), max_width=None,
        track=False, associate_lightweight=True)
    assert len(associated) == 1
    assert associated[0].component_id == component_id
    assert associated[0].displacement == pytest.approx((5.0, 0.0), abs=1.0)
    metadata = next(value for key, value in detector._incremental_view_metadata.items()
        if key[0] == ("green", None, None) and
        value.get("observation_token") == detector._prepare_incremental_frame(
            moved, 1.1, "cache-2")["observation_token"])
    assert metadata["lightweight_association_ready"] is True
    assert len(batch_associations) == 1
    repeated_lightweight = detector.observe_components(moved, now=1.1,
        observation_id="cache-2", colours=("green",), max_width=None,
        track=False, associate_lightweight=True)
    assert repeated_lightweight[0].component_id == component_id
    assert len(batch_associations) == 1
    assert record["physical_object"] is authoritative_object
    assert record["tracking_state"] is authoritative_state
    assert record["physical_observation_id"] == "cache-1"

    promoted = detector.observe_components(moved, now=1.1,
        observation_id="cache-2", colours=("green",), max_width=None,
        track=True, component_ids={component_id})
    assert len(promoted) == 1
    assert promoted[0].component_id == component_id
    assert promoted[0].displacement == pytest.approx((5.0, 0.0), abs=1.0)
    assert record["physical_observation_id"] == "cache-2"
    state_after_promotion = record["tracking_state"]
    repeated = detector.observe_components(moved, now=1.1,
        observation_id="cache-2", colours=("green",), max_width=None,
        track=True, component_ids={component_id})
    assert repeated[0].displacement == promoted[0].displacement
    assert record["tracking_state"] is state_after_promotion


def test_observe_components_filters_each_colour_without_dropping_prior_rows():
    detector = Detector()
    frame = np.zeros((100, 140, 3), np.uint8)
    cv2.circle(frame, (35, 50), 8, (0, 255, 0), -1)
    cv2.circle(frame, (100, 50), 8, (0, 0, 255), -1)
    green, red = detector.observe_components(frame, now=1.0,
        observation_id="filter-1", colours=("green", "red"),
        max_width=None, track=False, associate_lightweight=True)
    assert green.component_id != red.component_id
    selected = detector.observe_components(frame, now=1.0,
        observation_id="filter-1", colours=("green", "red"),
        max_width=None, track=False, associate_lightweight=True,
        component_ids={green.component_id})
    assert [item.component_id for item in selected] == [green.component_id]
    assert detector.observe_components(frame, now=1.0,
        observation_id="filter-1", colours=("green", "red"),
        max_width=None, track=False, associate_lightweight=True,
        component_ids=set()) == ()


def test_red_enemy_round_descriptor_is_resolution_consistent_in_full_and_incremental_views():
    from pathlib import Path

    source = cv2.imread(str(Path(__file__).resolve().parent / "fixtures" /
        "asteroid_red_enemy_descriptor.png"))
    assert source is not None and source.shape == (400, 1050, 3)
    reduced_source = cv2.resize(source, (420, 160),
        interpolation=cv2.INTER_AREA)
    previous_source = source.copy()
    previous_source[32:83, 26:64] = 0
    previous_reduced = cv2.resize(previous_source, (420, 160),
        interpolation=cv2.INTER_AREA)
    source_hsv = cv2.cvtColor(source, cv2.COLOR_BGR2HSV)
    previous_hsv = cv2.cvtColor(previous_source, cv2.COLOR_BGR2HSV)
    descriptor = ("red", "round", "small")

    source_full = Detector().detect(source, descriptor, now=1.1,
        observation_id="red-full-frame", incremental=False)
    reduced_full = Detector().detect(reduced_source, descriptor, now=1.1,
        observation_id="red-reduced-frame", coordinate_scale=(2.5, 2.5),
        source_hsv=source_hsv, incremental=False)
    source_full_points = sorted(row.point for row in source_full)
    reduced_full_points = sorted(row.point for row in reduced_full)
    assert len(source_full_points) == len(reduced_full_points)
    assert all(np.allclose(first, second, atol=2.0)
        for first, second in zip(source_full_points, reduced_full_points))

    full_detector = Detector()
    full_detector.detect(previous_source, descriptor, now=1.0,
        observation_id="red-before", track=True)
    full_profile = {}
    full = full_detector.detect(source, descriptor, now=1.1,
        observation_id="red-after", track=True, pipeline_profile=full_profile)

    reduced_detector = Detector()
    reduced_detector.detect(previous_reduced, descriptor, now=1.0,
        observation_id="red-before", track=True,
        coordinate_scale=(2.5, 2.5), source_hsv=previous_hsv)
    reduced_profile = {}
    reduced = reduced_detector.detect(reduced_source, descriptor, now=1.1,
        observation_id="red-after", track=True, coordinate_scale=(2.5, 2.5),
        source_hsv=source_hsv, pipeline_profile=reduced_profile)

    assert full_profile["p03_calls"][0]["incremental_mode"] == "changed_regions"
    assert reduced_profile["p03_calls"][0]["incremental_mode"] == "changed_regions"
    assert len(full) == len(reduced)
    full_points = sorted(row.point for row in full)
    reduced_points = sorted(row.point for row in reduced)
    assert len(full_points) == len(reduced_points)
    assert all(np.allclose(full_point, reduced_point, atol=2.0)
        for full_point, reduced_point in zip(full_points, reduced_points))


def test_reduced_resolution_association_gate_matches_source_scale_distance():
    full, reduced = Detector(), Detector()
    descriptor = ("green", "round", "small")
    first = np.zeros((480, 800, 3), np.uint8)
    second = np.zeros_like(first)
    cv2.circle(first, (200, 240), 12, (0, 255, 0), -1)
    cv2.circle(second, (265, 240), 12, (0, 255, 0), -1)
    full_first = full.detect(first, descriptor, now=1.0, observation_id="f1")[0]
    full_second = full.detect(second, descriptor, now=1.1, observation_id="f2")[0]

    reduced_rows = []
    for now, frame in ((1.0, first), (1.1, second)):
        working = cv2.resize(frame, (640, 384), interpolation=cv2.INTER_AREA)
        reduced_rows.append(reduced.detect(working, descriptor, now=now,
            observation_id=f"r{now}", coordinate_scale=(1.25, 1.25))[0])

    assert full_second.id == full_first.id
    assert reduced_rows[1].id == reduced_rows[0].id


def test_same_observation_component_cache_reuses_identity_across_coordinate_scales():
    detector = Detector()
    frame = np.zeros((480, 800, 3), np.uint8)
    cv2.circle(frame, (400, 240), 12, (0, 255, 0), -1)
    small = detector.observe_components(frame, now=1.0,
        observation_id="same-frame", colours=("green",), max_width=640)[0]
    full = detector.observe_components(frame, now=1.0,
        observation_id="same-frame", colours=("green",), max_width=None)[0]

    assert small.point == pytest.approx((400.0, 240.0))
    assert full.point == pytest.approx((400.0, 240.0))
    assert full.component_id == small.component_id
    states = [state for rows in detector._states.values() for state in rows.values()]
    assert len(states) == 1
    assert all(state.last_observed_point == pytest.approx((400.0, 240.0))
        for state in states)


def test_component_id_allocation_does_not_merge_nearby_distinct_same_frame_components():
    detector = Detector()
    descriptor = ("green", None, None)
    first_id = detector._component_id_for(descriptor, 1, (10, 20, 20, 20),
        now=1.0, observation_id="same-frame")
    detector.component_memory[first_id] = {
        "component_id": first_id, "colour": "green",
        "bbox": (10, 20, 20, 20), "last_seen_observation": 1.0,
        "last_seen_observation_id": "same-frame"}

    # A descriptor-specific candidate can overlap the first box enough to pass
    # the old same-observation occupancy tolerance while representing another
    # physical component.
    detector._component_memory_match_cache = {}
    second_id = detector._component_id_for(("green", "round", "small"), 1,
        (16, 20, 20, 20), now=1.0, observation_id="same-frame")

    assert second_id != first_id


def test_component_id_track_mapping_is_checked_against_current_frame_occupancy():
    detector = Detector()
    descriptor = ("green", None, None)
    component_id = 1_000_000_250
    detector._component_identity_by_track[(descriptor, 9)] = component_id
    detector.component_memory[component_id] = {
        "component_id": component_id, "colour": "green",
        "bbox": (10, 20, 20, 20), "last_seen_observation": 1.0,
        "last_seen_observation_id": "older-observation"}
    detector._component_boxes_by_frame_id[component_id] = [(10, 20, 20, 20)]

    assigned = detector._component_id_for(descriptor, 9, (16, 20, 20, 20),
        now=2.0, observation_id="current-observation")

    assert assigned != component_id


def test_incremental_cache_isolated_between_scaled_and_full_resolution_views(
        monkeypatch):
    detector = Detector()
    first = np.zeros((480, 800, 3), np.uint8)
    cv2.circle(first, (400, 240), 12, (0, 255, 0), -1)
    descriptor = ("green", None, None)
    detector.observe_components(first, now=1.0, observation_id="o1",
        colours=("green",), max_width=640)
    detector.detect(first.copy(), descriptor, now=1.0,
        observation_id="o1-full")

    second = first.copy()
    second[18:28, 18:28] = (255, 255, 255)
    original = Detector._connected_colour_components
    shapes = []

    def counted(hsv, colour, **kwargs):
        shapes.append(hsv.shape[:2])
        return original(hsv, colour, **kwargs)

    monkeypatch.setattr(Detector, "_connected_colour_components", staticmethod(counted))
    detector.observe_components(second, now=1.1, observation_id="o2",
        colours=("green",), max_width=640)

    assert shapes == []


def test_changed_region_extraction_is_shared_across_descriptors_of_one_colour(
        monkeypatch):
    detector = Detector()
    first = np.zeros((200, 320, 3), np.uint8)
    cv2.circle(first, (50, 100), 9, (0, 255, 0), -1)
    cv2.circle(first, (150, 100), 30, (0, 255, 0), -1)
    descriptors = (("green", "round", "small"), ("green", None, None))
    first_hsv = cv2.cvtColor(first, cv2.COLOR_BGR2HSV)
    for descriptor in descriptors:
        detector.detect(first, descriptor, hsv=first_hsv, now=1.0,
            observation_id="o1", component_cache={})

    second = np.zeros_like(first)
    cv2.circle(second, (100, 100), 9, (0, 255, 0), -1)
    cv2.circle(second, (150, 100), 30, (0, 255, 0), -1)
    second_hsv = cv2.cvtColor(second, cv2.COLOR_BGR2HSV)
    original = Detector._connected_colour_components
    extracted_shapes = []

    def counted(hsv, colour, **kwargs):
        extracted_shapes.append(hsv.shape[:2])
        return original(hsv, colour, **kwargs)

    monkeypatch.setattr(Detector, "_connected_colour_components", staticmethod(counted))
    cache = {}
    profiles = []
    profile_rows = []
    for descriptor in descriptors:
        profile = {"p03_calls": [], "p06_calls": []}
        detector.detect(second, descriptor, hsv=second_hsv, now=1.1,
            observation_id="o2", component_cache=cache,
            pipeline_profile=profile)
        profile_rows.append(profile["p03_calls"])
        profiles.append(next(row for row in profile["p03_calls"]
            if row["descriptor"] == list(descriptor)))

    assert len(extracted_shapes) == 2
    assert extracted_shapes[0] != second.shape[:2]
    assert profiles[0]["incremental_mode"] == "changed_regions"
    assert profiles[1]["incremental_mode"] == "changed_regions"
    assert len(profile_rows[0]) == len(profile_rows[1]) == 1
    assert len(extracted_shapes) == profiles[0]["changed_region_count"]


def test_colour_delta_is_combined_before_shared_component_region_expansion(monkeypatch):
    detector = Detector()
    frame_context = {"previous_frame": np.zeros((80, 100, 3), np.uint8),
        "regions": (), "colour_delta_regions": {}}
    detector.component_memory[91] = {
        "component_id": 91, "colour": "green", "bbox": (40, 20, 20, 20)}
    delta_calls = []

    def colour_delta(_hsv, _context, colour):
        delta_calls.append(colour)
        return ((36, 24, 8, 8),), None

    monkeypatch.setattr(detector, "_incremental_colour_delta_regions", colour_delta)
    first = detector._shared_incremental_regions(frame_context, "green", 100, 80,
        (1.0, 1.0), current_hsv=np.zeros((80, 100, 3), np.uint8))
    second = detector._shared_incremental_regions(frame_context, "green", 100, 80,
        (1.0, 1.0), current_hsv=np.zeros((80, 100, 3), np.uint8))

    assert first == second
    assert delta_calls == ["green"]
    assert any(x <= 28 and x + width >= 72
        for x, _y, width, _height in first["regions"])


def test_shared_expanded_regions_apply_full_frame_fallback_after_expansion(
        monkeypatch):
    detector = Detector()
    detector.component_memory[92] = {
        "component_id": 92, "colour": "green", "bbox": (0, 0, 70, 70)}
    monkeypatch.setattr(detector, "_incremental_colour_delta_regions",
        lambda *_args: ((), None))
    frame_context = {"regions": ((60, 60, 4, 4),)}

    result = detector._shared_incremental_regions(frame_context, "green", 100, 100,
        (1.0, 1.0), current_hsv=np.zeros((100, 100, 3), np.uint8))

    assert result["regions"] is None
    assert result["fallback_reason"] == \
        "large_or_fragmented_expanded_colour_delta"


def test_component_touching_screenshot_boundary_does_not_force_full_frame_fallback():
    detector = Detector()
    first = np.zeros((160, 220, 3), np.uint8)
    second = first.copy()
    cv2.rectangle(second, (0, 55), (22, 78), (0, 255, 0), -1)
    descriptor = ("green", None, None)
    detector.detect(first, descriptor, now=1.0, observation_id="o1")
    profile = {"p03_calls": [], "p06_calls": []}

    detector.detect(second, descriptor, now=1.1, observation_id="o2",
        pipeline_profile=profile)

    call = next(row for row in profile["p03_calls"]
        if row["descriptor"] == list(descriptor))
    assert call["incremental_mode"] == "changed_regions"
    assert call["incremental_fallback_reason"] is None


def test_component_identity_deduplicates_matching_guidance_rows():
    first = Object(1, (50, 60), 18, .8, None, bbox=(41, 51, 18, 18),
        component_id=44, detector_provenance=("green", None, None))
    second = Object(2, (50, 60), 18, .9, None, bbox=(41, 51, 18, 18),
        component_id=44, detector_provenance=("green", "round", "small"))

    result = BehaviourController._deduplicate_visible_targets([
        ("collect", ("green", None, None), [first], .5),
        ("avoid", ("green", "round", "small"), [second], .9)])

    assert sum(len(group[2]) for group in result) == 1
    assert result[0][2][0].component_id == 44


def test_player_component_identity_survives_descriptor_update():
    behavior = BehaviourController()
    behavior.install(_strategy(colour="green"))
    behavior.track_component_id = 44
    behavior.track_votes[44] = 2.0

    behavior.install(_strategy(colour="red"))

    assert behavior.track_component_id == 44
    assert behavior.track_votes == {44: 2.0}
    candidate = Object(99, (80, 90), 18, .9, None,
        bbox=(71, 81, 18, 18), component_id=44)
    assert behavior._player([candidate], ()) is candidate


@pytest.mark.parametrize("previous_visible", [True, False])
def test_player_identity_does_not_switch_to_unrelated_single_candidate(previous_visible):
    from agents._gcav4.perception import Object

    behavior = BehaviourController()
    behavior.install(_strategy(colour="green"))
    behavior.track_id = 7
    behavior.track_component_id = 7007
    behavior.last_player_point = (40.0, 50.0)
    behavior.observation_id = "player-id-retained"
    behavior.now = 1.0
    behavior.detector.component_memory[7007] = {
        "component_id": 7007, "physical_observation_id":
            "player-id-retained" if previous_visible else "older-frame",
        "physical_observation_timestamp": 1.0 if previous_visible else .8}
    unrelated = Object(8, (250, 120), 12, .95, None,
        bbox=(244, 114, 12, 12), component_id=7008)

    assert behavior._player([unrelated], ()) is None
    assert behavior.track_component_id == 7007
    assert behavior.track_id == 7


def test_player_motion_evidence_must_overlap_the_dispatched_action():
    controller = BehaviourController()
    controller.install(_strategy())
    controller.tracking_confidence = .9
    controller.action_intervals["right-now"] = (1.8, 2.0)
    player = Object(17, (150, 95), 14, .9, (10, 0),
        bbox=(143, 88, 14, 14), displacement_start_at=1.0,
        displacement_end_at=1.1, component_id=17)
    controller.detector.detect = lambda *_args, **_kwargs: [player]
    controller._motion_player = lambda *_args, **_kwargs: None
    controller.observe(_frame(), 2.0, previous_step=_step("ArrowRight"),
        previous_action_id="right-now", physical="completed")

    assert controller.player.id == 17
    assert controller.localization_source == "visual_descriptor"
    assert controller.tracking_confidence == pytest.approx(.9)


def test_stale_player_and_faint_target_cannot_satisfy_spatial_preconditions():
    controller = BehaviourController()
    controller.install(_strategy())
    controller.observation_id = "current"
    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    target = Object(8, (50, 50), 12, .1, None, observation_id="current")
    controller.player = Object(7, (40, 50), 14, .95, None, observation_id="previous")
    condition = {"kind": "distance", "operator": "lt", "value": 30, "target": descriptor}
    assert not controller._condition_met(condition, candidate=target)
    controller.player = replace(controller.player, observation_id="current")
    assert not controller._condition_met(condition, candidate=target)
    assert controller._condition_met(condition, candidate=replace(target, confidence=.95))


def test_player_does_not_localize_an_untracked_singleton_without_action_evidence():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy(colour="green"))
    controller.observation_id = "hud-singleton"
    controller.now = 1.0
    hud_candidate = Object(371, (63.5, 24.5), 18.0, .79,
        displacement=(-.1, -27.3), bbox=(55, 16, 18, 17), component_id=1000000371)

    assert controller._player([hud_candidate], (), frame_shape=(720, 1280, 3)) is None
    assert controller.track_component_id is None

    controller.observation_id = "hud-stationary"
    controller.now = 1.1
    stationary_hud = Object(371, (63.5, 24.5), 18.0, .81,
        displacement=(0.0, 0.0), bbox=(55, 16, 18, 17), component_id=1000000371)
    assert controller._player([stationary_hud], (), frame_shape=(720, 1280, 3)) is None
    assert controller.track_component_id is None


def test_gray_foreground_mask_removes_stable_background_fragments_but_keeps_motion():
    detector = Detector()
    previous = np.zeros((160, 220, 3), dtype=np.uint8)
    previous[:, :] = (111, 49, 52)
    current = previous.copy()
    previous[35:40, 45:50] = (111, 49, 70)
    current[35:40, 45:50] = (111, 49, 70)
    previous[90:95, 105:110] = (111, 49, 70)
    current[90:95, 112:117] = (111, 49, 70)

    foreground = Detector._neutral_gray_foreground_mask(current,
        Detector._colour_mask(current, "gray"), previous_hsv=previous,
        camera_displacement=(0.0, 0.0))

    assert not np.any(foreground[35:40, 45:50])
    assert np.any(foreground[90:95, 112:117])


def test_gray_temporal_filter_uses_previous_base_mask_after_final_filtering():
    detector = Detector()
    detector.camera_displacement = (0.0, 0.0)
    background_hsv = np.full((160, 220, 3), (111, 49, 52), dtype=np.uint8)
    background = cv2.cvtColor(background_hsv, cv2.COLOR_HSV2BGR)
    gray_fragment_bgr = cv2.cvtColor(
        np.asarray([[[111, 49, 70]]], dtype=np.uint8), cv2.COLOR_HSV2BGR)[0, 0]
    static_fragment = (slice(35, 40), slice(45, 50))
    moving_fragment = (slice(90, 95), slice(105, 110))
    contexts = []
    results = []

    for index in range(3):
        frame = background.copy()
        frame[static_fragment] = gray_fragment_bgr
        moving_x = 105 + 7 * index
        frame[90:95, moving_x:moving_x + 5] = gray_fragment_bgr
        context = detector._prepare_incremental_frame(frame, 1.0 + index * .1,
            f"gray-base-{index}")
        mask = detector._gray_foreground_mask(context,
            cv2.cvtColor(frame, cv2.COLOR_BGR2HSV))
        key = (int(context["frame_context_id"]), frame.shape[1], frame.shape[0])
        base = context["base_foreground_masks"][key]
        contexts.append(context)
        results.append((base, mask))

    assert np.any(results[1][0][static_fragment])
    assert not np.any(results[1][1][static_fragment])
    assert not np.any(results[2][1][static_fragment])
    assert np.any(results[2][1][90:95, 119:124])
    previous_key = (int(contexts[1]["frame_context_id"]), 220, 160)
    assert contexts[2]["previous_base_foreground_masks"][previous_key] is \
        results[1][0]
    assert contexts[2]["previous_foreground_masks"][previous_key] is results[1][1]


def test_incremental_detector_reuses_candidates_on_unchanged_frame(monkeypatch):
    frame = np.zeros((240, 320, 3), np.uint8)
    cv2.circle(frame, (90, 100), 10, (0, 255, 0), -1)
    detector, full = Detector(), Detector()
    full.incremental_detection_enabled = False
    descriptor = ("green", "round", "small")
    detector.detect(frame, descriptor, now=1.0)
    full.detect(frame, descriptor, now=1.0)
    original = Detector._connected_colour_components
    calls = []

    def counted(hsv, colour, **kwargs):
        calls.append((hsv.shape[:2], colour))
        return original(hsv, colour, **kwargs)

    monkeypatch.setattr(Detector, "_connected_colour_components", staticmethod(counted))
    second = detector.detect(frame.copy(), descriptor, now=1.1)
    incremental_calls = tuple(calls)
    calls.clear()
    expected = full.detect(frame.copy(), descriptor, now=1.1)

    assert incremental_calls == ()
    assert [(item.id, item.bbox, item.confidence) for item in second] == [
        (item.id, item.bbox, item.confidence) for item in expected]


def test_incremental_detector_changed_region_matches_full_detection(monkeypatch):
    base = np.zeros((240, 320, 3), np.uint8)
    cv2.circle(base, (90, 100), 10, (0, 255, 0), -1)
    changed = np.zeros_like(base)
    cv2.circle(changed, (94, 102), 10, (0, 255, 0), -1)
    descriptor = ("green", "round", "small")
    incremental, full = Detector(), Detector()
    full.incremental_detection_enabled = False
    incremental.detect(base, descriptor, now=1.0)
    full.detect(base, descriptor, now=1.0)
    original = Detector._connected_colour_components
    calls = []

    def counted(hsv, colour, **kwargs):
        calls.append(hsv.shape[:2])
        return original(hsv, colour, **kwargs)

    monkeypatch.setattr(Detector, "_connected_colour_components", staticmethod(counted))
    actual = incremental.detect(changed, descriptor, now=1.1)
    incremental_shapes = tuple(calls)
    calls.clear()
    expected = full.detect(changed, descriptor, now=1.1)

    assert incremental_shapes and all(shape != changed.shape[:2]
        for shape in incremental_shapes)
    assert [(item.id, item.bbox, item.confidence) for item in actual] == [
        (item.id, item.bbox, item.confidence) for item in expected]


def test_incremental_detector_uses_colour_delta_when_global_frame_changes():
    first = np.zeros((240, 320, 3), np.uint8)
    second = np.full_like(first, 35)
    cv2.circle(first, (90, 100), 10, (0, 255, 0), -1)
    cv2.circle(second, (94, 102), 10, (0, 255, 0), -1)
    detector = Detector()
    descriptor = ("green", "round", "small")
    detector.detect(first, descriptor, now=1.0, observation_id="first")

    profile = {"p03_calls": [], "p06_calls": []}
    detector.detect(second, descriptor, now=1.1, observation_id="second",
        pipeline_profile=profile)

    assert profile["p03_calls"][0]["incremental_mode"] == "changed_regions"
    assert profile["p03_calls"][0]["incremental_fallback_reason"] is None


def test_incremental_detection_reuses_unchanged_track_associations(monkeypatch):
    first = np.zeros((240, 320, 3), np.uint8)
    second = np.zeros_like(first)
    for image, moved_x in ((first, 90), (second, 94)):
        cv2.circle(image, (moved_x, 100), 10, (0, 255, 0), -1)
        cv2.circle(image, (235, 165), 10, (0, 255, 0), -1)
    descriptor = ("green", "round", "small")
    incremental, full = Detector(), Detector()
    full.incremental_detection_enabled = False
    incremental.detect(first, descriptor, now=1.0)
    full.detect(first, descriptor, now=1.0)

    profile = {"p03_calls": [], "p06_calls": []}
    actual = incremental.detect(second, descriptor, now=1.1,
        observation_id="changed", pipeline_profile=profile)
    expected = full.detect(second, descriptor, now=1.1,
        observation_id="changed")

    by_box = lambda rows: sorted((item.id, item.component_id, item.bbox,
        item.confidence, item.displacement) for item in rows)
    assert by_box(actual) == by_box(expected)
    call = next(row for row in profile["p03_calls"]
        if row["descriptor"] == list(descriptor))
    assert call["association_reused_candidate_count"] == 2
    assert call["association_candidate_count"] == 0
    assert call["association_track_count"] == 0
    assert profile["p06_calls"][0]["association_algorithm"] == \
        "shared_component_registry"


def test_incremental_detector_reuses_shape_and_appearance_for_stable_components(monkeypatch):
    frame = np.zeros((240, 320, 3), np.uint8)
    cv2.circle(frame, (90, 100), 10, (0, 255, 0), -1)
    detector = Detector()
    descriptor = ("green", "round", "small")
    detector.detect(frame, descriptor, now=1.0)
    geometry = Detector._component_shape_features
    appearance = Detector._appearance_features
    geometry_calls, appearance_calls = [], []

    def count_geometry(labels, index, stats_row):
        geometry_calls.append(index)
        return geometry(labels, index, stats_row)

    def count_appearance(bgr, bbox):
        appearance_calls.append(tuple(bbox))
        return appearance(bgr, bbox)

    monkeypatch.setattr(Detector, "_component_shape_features",
        staticmethod(count_geometry))
    monkeypatch.setattr(Detector, "_appearance_features",
        staticmethod(count_appearance))
    detector.detect(frame.copy(), descriptor, now=1.1)

    assert geometry_calls == []
    assert appearance_calls == []


def test_full_frame_shape_filter_avoids_discarded_component_geometry(monkeypatch):
    frame = np.zeros((240, 320, 3), np.uint8)
    cv2.circle(frame, (90, 100), 10, (0, 255, 0), -1)
    original = Detector._component_shape_features
    calls = []

    def count_discarded_geometry(labels, index, stats_row):
        calls.append(index)
        return original(labels, index, stats_row)

    monkeypatch.setattr(Detector, "_component_shape_features",
        staticmethod(count_discarded_geometry))

    detected = Detector().detect(frame, ("green", "round", "small"),
        now=1.0, incremental=False)

    assert len(detected) == 1
    assert calls == []


def test_incremental_descriptor_views_are_stored_in_component_registry():
    frame = np.zeros((160, 220, 3), np.uint8)
    cv2.circle(frame, (90, 80), 12, (0, 255, 0), -1)
    detector = Detector()
    descriptor = ("green", "round", "small")
    first = detector.detect(frame, descriptor, now=1.0,
        observation_id="registry-first")

    assert first
    assert not hasattr(detector, "_incremental_candidates")
    component = detector.component_memory[first[0].component_id]
    view = component["detector_views"][detector._view_key(descriptor, frame,
        (1.0, 1.0))]
    assert view["candidate"][4] == first[0].bbox
    assert view["object"].component_id == first[0].component_id
    assert view["origin"]["source_observation_id"] == "registry-first"

    second = detector.detect(frame.copy(), descriptor, now=1.1,
        observation_id="registry-second")
    assert [(item.component_id, item.bbox) for item in second] == [
        (item.component_id, item.bbox) for item in first]
    assert second[0].reused_unchanged


def test_incremental_detector_forces_periodic_and_resize_reconciliation(monkeypatch):
    frame = np.zeros((120, 180, 3), np.uint8)
    cv2.circle(frame, (60, 60), 9, (0, 255, 0), -1)
    detector = Detector()
    detector.incremental_full_reconcile_interval = 2
    descriptor = ("green", "round", "small")
    detector.detect(frame, descriptor, now=1.0)
    original = Detector._connected_colour_components
    calls = []

    def counted(hsv, colour, **kwargs):
        calls.append(hsv.shape[:2])
        return original(hsv, colour, **kwargs)

    monkeypatch.setattr(Detector, "_connected_colour_components", staticmethod(counted))
    detector.detect(frame.copy(), descriptor, now=1.1)
    assert calls == [frame.shape[:2]]
    calls.clear()
    resized = np.zeros((130, 190, 3), np.uint8)
    cv2.circle(resized, (65, 65), 9, (0, 255, 0), -1)
    detector.detect(resized, descriptor, now=1.2)
    assert calls == [resized.shape[:2]]


def test_incremental_detector_reconciles_spawned_and_disappeared_components():
    first = np.zeros((240, 320, 3), np.uint8)
    cv2.circle(first, (70, 80), 9, (0, 255, 0), -1)
    cv2.circle(first, (230, 160), 9, (0, 255, 0), -1)
    second = np.zeros_like(first)
    cv2.circle(second, (74, 81), 9, (0, 255, 0), -1)
    cv2.circle(second, (185, 100), 9, (0, 255, 0), -1)
    descriptor = ("green", "round", "small")
    incremental, full = Detector(), Detector()
    full.incremental_detection_enabled = False
    initial = incremental.detect(first, descriptor, now=1.0)
    full.detect(first, descriptor, now=1.0)

    actual = incremental.detect(second, descriptor, now=1.1)
    expected = full.detect(second, descriptor, now=1.1)

    assert [(item.id, item.bbox) for item in actual] == [
        (item.id, item.bbox) for item in expected]
    assert initial[0].id in {item.id for item in actual}
    assert initial[1].id not in {item.id for item in actual}
    moved = min(actual, key=lambda item: abs(item.point[0] - 74) +
        abs(item.point[1] - 81))
    spawned = min(actual, key=lambda item: abs(item.point[0] - 185) +
        abs(item.point[1] - 100))
    assert moved.component_id == initial[0].component_id
    assert spawned.component_id not in {item.component_id for item in initial}

    third = np.zeros_like(first)
    cv2.circle(third, (75, 82), 9, (0, 255, 0), -1)
    cv2.circle(third, (230, 160), 9, (0, 255, 0), -1)
    reappeared = incremental.detect(third, descriptor, now=1.2)
    restored = min(reappeared, key=lambda item: abs(item.point[0] - 230) +
        abs(item.point[1] - 160))
    assert restored.component_id == initial[1].component_id


def test_detector_reuses_colour_components_without_changing_descriptor_results(monkeypatch):
    frame = np.zeros((160, 220, 3), np.uint8)
    cv2.circle(frame, (55, 70), 12, (0, 133, 255), -1)
    cv2.rectangle(frame, (130, 60), (176, 78), (0, 133, 255), -1)
    descriptors = (("orange", "round", "small"),
        ("orange", "rectangular", "small"))
    reference = Detector()
    expected = [reference.detect(frame, descriptor, now=1.0)
        for descriptor in descriptors]

    shared = Detector()
    original = Detector._connected_colour_components
    calls = []

    def counted(hsv, colour, **kwargs):
        calls.append(colour)
        return original(hsv, colour, **kwargs)

    monkeypatch.setattr(Detector, "_connected_colour_components", staticmethod(counted))
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    cache = {}
    actual = [shared.detect(frame, descriptor, hsv=hsv, now=1.0,
        component_cache=cache) for descriptor in descriptors]

    assert calls == ["orange"]
    for expected_rows, actual_rows in zip(expected, actual):
        assert [(obj.id, obj.point, obj.bbox, obj.confidence)
            for obj in actual_rows] == [(obj.id, obj.point, obj.bbox, obj.confidence)
                for obj in expected_rows]


def test_observation_defers_persistent_registry_association_until_after_filtering(
        monkeypatch):
    from collections import Counter

    controller = BehaviourController()
    controller.install(_strategy())
    extracted_colours = []
    descriptor_registry_counts = []
    original_extract = Detector._connected_colour_components
    original_view = Detector._registered_descriptor_view

    def counted_extract(hsv, colour, **kwargs):
        extracted_colours.append(colour)
        return original_extract(hsv, colour, **kwargs)

    def observe_registry(self, bgr, descriptor, *args, **kwargs):
        if descriptor[1] is not None or descriptor[2] is not None:
            descriptor_registry_counts.append(sum(
                record.get("colour") == descriptor[0] and
                    (record.get("physical_object") is not None or
                     record.get("lightweight"))
                for record in self.component_memory.values()))
        return original_view(self, bgr, descriptor, *args, **kwargs)

    monkeypatch.setattr(Detector, "_connected_colour_components",
        staticmethod(counted_extract))
    monkeypatch.setattr(Detector, "_registered_descriptor_view", observe_registry)

    controller.observe(_frame(), 1.0, observation_id="shared-components")

    assert Counter(extracted_colours) == Counter({
        "yellow": 1, "orange": 1, "red": 1})
    assert descriptor_registry_counts
    assert all(count == 0 for count in descriptor_registry_counts)
    assert any(record.get("physical_object") is not None
        for record in controller.detector.component_memory.values())


def test_physical_components_are_registered_before_descriptor_filtering_and_reused():
    detector = Detector()
    frame = np.zeros((180, 260, 3), np.uint8)
    cv2.circle(frame, (65, 70), 10, (0, 255, 0), -1)
    cv2.circle(frame, (190, 120), 12, (0, 255, 0), -1)
    descriptor = ("green", "round", "small")
    profile = {"p03_calls": [], "p06_calls": []}

    detailed = detector.detect(frame, descriptor, now=1.0,
        observation_id="registry-first", pipeline_profile=profile)
    broad = detector.detect(frame, ("green", None, None), now=1.0,
        observation_id="registry-first")

    assert len(detailed) == len(broad) == 2
    assert {row.component_id for row in detailed} == {
        row.component_id for row in broad}
    assert len(detector.component_memory) == 2
    assert all(record.get("registry_source") == "component_extraction"
        for record in detector.component_memory.values())
    assert all(record.get("visual_attributes", {}).get("area", 0) >= 18
        for record in detector.component_memory.values())


def test_rejected_components_remain_lightweight_and_unassociated():
    frame = np.zeros((220, 320, 3), np.uint8)
    cv2.circle(frame, (60, 100), 7, (0, 255, 0), -1)
    cv2.rectangle(frame, (180, 95), (260, 105), (0, 255, 0), -1)
    detector = Detector()

    accepted = detector.detect(frame, ("green", "round", "small"),
        now=1.0, observation_id="selective-registration")

    assert len(accepted) == 1
    assert accepted[0].bbox[0] < 100
    assert len(detector.component_memory) == 1
    assert tuple(next(iter(detector.component_memory.values()))["bbox"]) == \
        accepted[0].bbox


def test_detector_reuses_component_geometry_and_appearance_features(monkeypatch):
    frame = np.zeros((160, 220, 3), np.uint8)
    cv2.circle(frame, (90, 80), 12, (0, 133, 255), -1)
    descriptors = (("orange", None, "small"), ("orange", None, "medium"))
    reference = Detector()
    expected = [reference.detect(frame, descriptor, now=1.0)
        for descriptor in descriptors]
    shared = Detector()
    original_geometry = Detector._shape_features_from_mask
    original_appearance = Detector._appearance_features
    geometry_calls = []
    appearance_calls = []

    def count_geometry(component, *, area=None):
        geometry_calls.append(component.shape)
        return original_geometry(component, area=area)

    def count_appearance(bgr, bbox):
        appearance_calls.append(tuple(bbox))
        return original_appearance(bgr, bbox)

    monkeypatch.setattr(Detector, "_shape_features_from_mask",
        staticmethod(count_geometry))
    monkeypatch.setattr(Detector, "_appearance_features",
        staticmethod(count_appearance))
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    component_cache, appearance_cache = {}, {}
    actual = [shared.detect(frame, descriptor, hsv=hsv, now=1.0,
        component_cache=component_cache, appearance_cache=appearance_cache)
        for descriptor in descriptors]

    assert len(geometry_calls) == 1
    assert appearance_calls == []
    for expected_rows, actual_rows in zip(expected, actual):
        assert [(obj.id, obj.point, obj.bbox, obj.confidence,
            obj.appearance_signature) for obj in actual_rows] == [
                (obj.id, obj.point, obj.bbox, obj.confidence,
                    obj.appearance_signature) for obj in expected_rows]


def test_detector_pipeline_profile_records_descriptor_and_assignment_work():
    frame = np.zeros((120, 160, 3), np.uint8)
    cv2.circle(frame, (50, 50), 9, (0, 165, 255), -1)
    cv2.circle(frame, (105, 75), 7, (0, 165, 255), -1)
    detector = Detector()
    profile = {"p03_calls": [], "p06_calls": []}
    component_cache, appearance_cache = {}, {}
    first = detector.detect(frame, ("orange", None, None), now=1.0,
        component_cache=component_cache, appearance_cache=appearance_cache,
        pipeline_profile=profile, profile_stage="p03")
    second = detector.detect(frame, ("orange", "round", "small"), now=1.1,
        component_cache=component_cache, appearance_cache=appearance_cache,
        pipeline_profile=profile, profile_stage="p03")

    assert len(first) == len(second) == 2
    assert [row["descriptor"] for row in profile["p03_calls"]] == [
        ["orange", None, None], ["orange", "round", "small"]]
    assert all(row["candidate_count"] == 2 for row in profile["p03_calls"])
    assert profile["p03_calls"][0]["component_extraction_ms"] >= 0
    assert profile["p03_calls"][1].get("component_extraction_ms", 0) == 0
    assert len(profile["p06_calls"]) == 2
    assert profile["p06_calls"][0]["candidate_count"] == 2
    assert profile["p06_calls"][0]["eligible_pair_count"] == 0
    assert profile["p06_calls"][0]["association_algorithm"] == \
        "partial_unchanged_track_identity_reuse"
    assert profile["p06_calls"][0]["local_matching_count"] == 0


def test_registered_descriptor_profile_skips_redundant_association():
    frame_a = np.zeros((180, 240, 3), np.uint8)
    frame_b = np.zeros_like(frame_a)
    for x, y in ((45, 55), (115, 90), (185, 130)):
        cv2.circle(frame_a, (x, y), 9, (0, 255, 0), -1)
        cv2.circle(frame_b, (x + 2, y - 1), 9, (0, 255, 0), -1)
    detector = Detector()
    descriptor = ("green", "round", "tiny")
    detector.observe_components(frame_a, now=1.0, observation_id="a",
        colours=("green",), max_width=240)
    detector.observe_components(frame_b, now=1.1, observation_id="b",
        colours=("green",), max_width=240)
    profile = {"p03_calls": [], "p06_calls": []}

    detector.detect(frame_b, descriptor, now=1.1, observation_id="b",
        pipeline_profile=profile)

    row = profile["p03_calls"][0]
    assert row["incremental_mode"] == "shared_component_registry"
    assert row["candidate_track_comparison_count"] == 0
    assert row["association_ms"] == 0
    assert profile["p06_calls"][0]["association_algorithm"] == \
        "shared_component_registry"


def test_p06_batches_candidate_queries_per_spatial_group(monkeypatch):
    from agents._gcav4 import perception

    frame_a = np.zeros((360, 520, 3), np.uint8)
    frame_b = np.zeros_like(frame_a)
    for index in range(150):
        x = 8 + (index % 25) * 20
        y = 8 + (index // 25) * 55
        cv2.circle(frame_a, (x, y), 4, (0, 255, 0), -1)
        cv2.circle(frame_b, (x + (4 if index % 2 else -3), y), 4,
            (0, 255, 0), -1)

    exact = perception.cKDTree
    query_shapes = []
    class RecordingTree:
        def __init__(self, points):
            self.tree = exact(points)
        def query_ball_point(self, points, radii):
            if np.asarray(points).ndim == 2:
                query_shapes.append((np.asarray(points).ndim, len(points)))
            return self.tree.query_ball_point(points, radii)

    detector = Detector()
    descriptor = ("green", "round", "tiny")
    detector.detect(frame_a, descriptor, now=1.0)
    monkeypatch.setattr(perception, "cKDTree", RecordingTree)

    detector.detect(frame_b, descriptor, now=1.1)

    assert not query_shapes


def test_p06_grouped_spatial_queries_keep_all_exactly_eligible_associations(monkeypatch):
    from agents._gcav4 import perception

    frame_a = np.zeros((360, 520, 3), np.uint8)
    frame_b = np.zeros_like(frame_a)
    for index in range(150):
        x = 8 + (index % 25) * 20
        y = 8 + (index // 25) * 55
        cv2.circle(frame_a, (x, y), 4, (0, 255, 0), -1)
        cv2.circle(frame_b, (x + (4 if index % 2 else -3), y), 4,
            (0, 255, 0), -1)

    exact = perception.cKDTree
    class AllTrackTree:
        def __init__(self, points):
            self.count = len(points)
            self.tree = exact(points)
        def query_ball_point(self, points, _radius):
            if np.asarray(points).ndim == 1:
                return self.tree.query_ball_point(points, _radius)
            return [list(range(self.count)) for _point in points]

    reference = Detector()
    optimized = Detector()
    descriptor = ("green", "round", "tiny")
    reference.detect(frame_a, descriptor, now=1.0)
    optimized.detect(frame_a, descriptor, now=1.0)
    monkeypatch.setattr(perception, "cKDTree", AllTrackTree)
    reference_profile = {"p03_calls": [], "p06_calls": []}
    expected = reference.detect(frame_b, descriptor, now=1.1,
        pipeline_profile=reference_profile)
    monkeypatch.setattr(perception, "cKDTree", exact)
    profile = {"p03_calls": [], "p06_calls": []}
    actual = optimized.detect(frame_b, descriptor, now=1.1,
        pipeline_profile=profile)

    assert [(item.id, item.point, item.confidence, item.bbox) for item in actual] == [
        (item.id, item.point, item.confidence, item.bbox) for item in expected]
    assert profile["p06_calls"][0]["association_algorithm"] == \
        "shared_component_registry"
    assert profile["p06_calls"][0]["spatial_query_group_count"] == 0


def test_p04_conditional_motion_runs_for_uncertain_identity_and_skips_stable_tracking():
    from agents._gcav4.perception import Object
    controller = BehaviourController()
    descriptor = Object(2, (80, 60), 12, .95, None)
    decisions = (
        (None, True, "descriptor_missing_or_ambiguous"),
        (descriptor, False, "stable_descriptor_tracking"),
    )
    for candidate, expected_run, reason in decisions:
        run, actual_reason = controller._motion_detection_decision(candidate,
            action_confirmed=False, keys=(), descriptor_action_alignment=0.0,
            reacquisition_pending=False)
        assert run is expected_run
        assert actual_reason == reason
    controller.tracking_confidence = .6
    run, reason = controller._motion_detection_decision(descriptor,
        action_confirmed=False, keys=(), descriptor_action_alignment=0.0,
        reacquisition_pending=False)
    assert run and reason == "tracking_uncertain"
    run, reason = controller._motion_detection_decision(descriptor,
        action_confirmed=True, keys=("ArrowRight",),
        descriptor_action_alignment=0.1, reacquisition_pending=False)
    assert run and reason == "tracking_uncertain"


def test_p04_waits_for_action_evidence_during_unestablished_reacquisition():
    from agents._gcav4.perception import Object
    controller = BehaviourController()
    candidate = Object(2, (80, 60), 12, .95, None)

    run, reason = controller._motion_detection_decision(candidate,
        action_confirmed=False, keys=(), descriptor_action_alignment=0.0,
        reacquisition_pending=True, action_interval_available=False)

    assert run is False
    assert reason == "reacquisition_waiting_for_action_evidence"

    run, reason = controller._motion_detection_decision(candidate,
        action_confirmed=True, keys=("ArrowRight",), descriptor_action_alignment=0.0,
        reacquisition_pending=True, action_interval_available=True)

    assert run is True
    assert reason == "reacquisition"

    controller.motion_id = (("green", None, None), 17)
    run, reason = controller._motion_detection_decision(candidate,
        action_confirmed=False, keys=(), descriptor_action_alignment=0.0,
        reacquisition_pending=True, action_interval_available=False)
    assert run is True
    assert reason == "reacquisition"


def test_p04_profile_classifies_observations_without_visual_discovery():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.install(_strategy(mode="fixed"))
    profile = {"p04": {}}

    controller.observe(_frame(), 1.0, localization_eligible=False,
        pipeline_profile=profile)

    assert profile["p04"]["motion_detection_ran"] is False
    assert profile["p04"]["motion_detection_reason"] == "lifecycle_ineligible"


def test_p04_reacquisition_waits_without_action_interval_in_observe():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.install(_strategy())
    controller.reacquisition_pending = True
    profile = {"p04_color_calls": [], "p04_diagnostic_payload_ms": 0.0}

    controller.observe(_frame(), 1.0, previous_step=_step("ArrowRight"),
        previous_action_id="not-yet-executed", physical="pending",
        pipeline_profile=profile)

    assert profile["p04"]["motion_detection_ran"] is False
    assert profile["p04"]["motion_detection_reason"] == \
        "reacquisition_waiting_for_action_evidence"
    assert profile["p04_color_calls"] == []


def test_local_assignment_is_deterministic_and_uses_each_track_once():
    profile = {"local_matching_ms": 0.0}
    edges = [[(0, 1.0), (1, 2.0)], [(0, 1.5)], []]
    first = Detector._local_assignment(edges, profile=profile)
    second = Detector._local_assignment(edges)

    assert first == second == {0: 1, 1: 0}
    assert profile["local_matching_ms"] >= 0
    assert profile["local_matching_edge_count"] == 3
    assert profile["local_matching_count"] == 2


def test_motion_pipeline_profile_records_shared_component_calls():
    controller = BehaviourController()
    frame = np.zeros((80, 120, 3), np.uint8)
    profile = {"shared_component_calls": [], "p04_diagnostic_payload_ms": 0.0}
    controller._localization_diagnostics_enabled = True
    controller._motion_preprocess_context = {"frame": frame, "hsv": cv2.cvtColor(
        frame, cv2.COLOR_BGR2HSV), "component_cache": {},
        "template_mask_cache": {}, "template_gray_cache": {},
        "appearance_cache": {}, "pipeline_profile": profile}

    assert controller._motion_player(frame, (), None) is None
    assert len(profile["shared_component_calls"]) == 12
    assert {row["colour"] for row in profile["shared_component_calls"]} == {
        "red", "orange", "yellow", "green", "cyan", "blue", "purple",
        "pink", "brown", "white", "gray", "black"}
    assert all(row["candidate_count"] == 0
        for row in profile["shared_component_calls"])
    assert profile["p04_diagnostic_payload_ms"] >= 0


def test_phase_correlation_reuses_float_frame_and_matches_uint8_reference():
    rng = np.random.default_rng(11)
    first = rng.integers(0, 256, size=(96, 128, 3), dtype=np.uint8)
    cv2.rectangle(first, (17, 22), (45, 54), (255, 255, 255), -1)
    cv2.circle(first, (83, 60), 11, (120, 200, 70), -1)
    transform = np.float32(((1, 0, 3), (0, 1, -2)))
    second = cv2.warpAffine(first, transform, (128, 96),
        flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    previous_gray = cv2.cvtColor(first, cv2.COLOR_BGR2GRAY)
    current_gray = cv2.cvtColor(second, cv2.COLOR_BGR2GRAY)
    expected_shift, expected_response = cv2.phaseCorrelate(
        previous_gray.astype(np.float32), current_gray.astype(np.float32))

    controller = BehaviourController()
    controller.previous_gray = previous_gray.astype(np.float32)
    profile = {}
    controller._estimate_camera_motion(second, profile=profile)

    assert controller.previous_gray.dtype == np.float32
    assert np.allclose(controller.environment_displacement,
        (-expected_shift[0], -expected_shift[1]), atol=1e-7)
    assert controller.environment_motion_confidence == pytest.approx(
        min(1.0, max(0.0, expected_response)), abs=1e-7)
    assert profile["frame_conversion_ms"] >= 0
    assert profile["phase_correlation_ms"] >= 0
    assert profile["phase_correlation_ran"] is True
    assert not np.shares_memory(controller.previous_gray, second)


def test_phase_correlation_matches_legacy_estimates_on_retained_screenshots():
    from pathlib import Path

    screenshot_root = Path("data/experiments/V4.5.42-GCA-Starter/20261230T113450Z/episodes")
    episodes = sorted(screenshot_root.glob("*/screenshots/frame-*.jpg"))
    paths = episodes[:8]
    if len(paths) < 2:
        pytest.skip("retained V4.5.41 screenshots are unavailable")

    controller = BehaviourController()
    previous_gray = None
    for path in paths:
        frame = cv2.imread(str(path), cv2.IMREAD_COLOR)
        assert frame is not None
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if previous_gray is not None and previous_gray.shape == gray.shape:
            changed_fraction = np.count_nonzero(
                cv2.absdiff(previous_gray.astype(np.float32),
                    gray.astype(np.float32)) > 12.0) / gray.size
        else:
            changed_fraction = 0.0
        if previous_gray is not None and previous_gray.shape == gray.shape and \
                changed_fraction >= .12:
            expected_shift, expected_response = cv2.phaseCorrelate(
                previous_gray.astype(np.float32), gray.astype(np.float32))
            expected_displacement = (-float(expected_shift[0]),
                -float(expected_shift[1]))
            expected_confidence = min(1.0, max(0.0, float(expected_response)))
        elif previous_gray is not None and previous_gray.shape == gray.shape:
            expected_displacement, expected_confidence = (0.0, 0.0), 1.0
        else:
            expected_displacement, expected_confidence = None, 0.0

        profile = {}
        controller._estimate_camera_motion(frame, profile=profile)

        if expected_displacement is None:
            assert controller.environment_displacement is None
        else:
            assert np.allclose(controller.environment_displacement,
                expected_displacement, atol=1e-7)
        assert controller.environment_motion_confidence == pytest.approx(
            expected_confidence, abs=1e-7)
        assert profile["phase_correlation_ran"] == (changed_fraction >= .12)
        previous_gray = gray


def test_stable_camera_frame_delta_skips_phase_correlation():
    first = np.zeros((120, 160, 3), np.uint8)
    cv2.circle(first, (45, 60), 8, (0, 255, 0), -1)
    second = first.copy()
    cv2.circle(second, (48, 61), 8, (0, 255, 0), -1)
    controller = BehaviourController()
    controller._estimate_camera_motion(first)
    profile = {}

    controller._estimate_camera_motion(second, profile=profile)

    assert profile["phase_correlation_ran"] is False
    assert profile["phase_correlation_skip_reason"] == "stable_camera_frame_delta"
    assert profile["phase_correlation_ms"] == 0.0
    assert controller.environment_displacement == (0.0, 0.0)


def test_visible_target_index_tracks_replaced_and_relocalized_groups():
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    descriptor = ("orange", None, "small")
    first = Object(1, (20.0, 30.0), 10.0, .9, None)
    second = Object(2, (40.0, 50.0), 10.0, .9, None)
    controller.visible = [("collect", descriptor, [first], .7)]
    assert controller._visible_objects_by_identity[("collect", descriptor, 1)] is first

    # Same-frame relocalization replaces the current visible observations.
    controller.visible = [("collect", descriptor, [second], .8)]
    assert ("collect", descriptor, 1) not in controller._visible_objects_by_identity
    assert controller._visible_objects_by_identity[("collect", descriptor, 2)] is second


def test_observation_spatial_cache_reuses_prediction_distance_and_direction(monkeypatch):
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.viewport = (300, 200)
    target = Object(7, (180.0, 90.0), 18.0, .9, None,
        bbox=(170, 80, 20, 20))
    calls = {"predict": 0, "measurements": 0, "vector": 0}
    original_predict = controller._predict_target
    original_measurements = controller._geometry_measurements
    original_vector = controller._geometry_vector

    def predict(*args):
        calls["predict"] += 1
        return original_predict(*args)

    def measurements(*args):
        calls["measurements"] += 1
        return original_measurements(*args)

    def vector(*args):
        calls["vector"] += 1
        return original_vector(*args)

    monkeypatch.setattr(controller, "_predict_target", predict)
    monkeypatch.setattr(controller, "_geometry_measurements", measurements)
    monkeypatch.setattr(controller, "_geometry_vector", vector)
    predicted = controller._predict_target_for_observation(target, .2)
    assert controller._predict_target_for_observation(target, .2) is predicted
    controller._geometry_distance_for_observation((100, 90), predicted, 6)
    controller._geometry_distance_for_observation((100, 90), predicted, 4)
    controller._geometry_vector_for_observation((100, 90), predicted)

    assert calls == {"predict": 1, "measurements": 3, "vector": 1}
    # The pair's raw geometry is computed once and reused across actor radii.


def test_motion_pipeline_reuses_same_observation_colour_components(monkeypatch):
    frame = np.zeros((180, 280, 3), np.uint8)
    cv2.circle(frame, (140, 90), 9, (0, 255, 0), -1)
    controller = BehaviourController()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    caches = {"component_cache": {}, "template_mask_cache": {},
        "template_gray_cache": {}, "appearance_cache": {}}
    calls = []
    original = Detector._connected_colour_components

    def counted(frame_hsv, colour, **kwargs):
        calls.append(colour)
        return original(frame_hsv, colour, **kwargs)

    monkeypatch.setattr(Detector, "_connected_colour_components", staticmethod(counted))
    controller.detector.detect(frame, ("green", None, None), hsv=hsv, now=1.0,
        **caches)
    controller.now = 1.0
    controller._motion_player_for_observation(frame, (), None, hsv=hsv, **caches)

    assert calls.count("green") == 1
    assert len(calls) == len(set(calls))


def test_motion_pipeline_shared_detection_matches_independent_sequential_tracking():
    reference = BehaviourController()
    optimized = BehaviourController()
    observations = (
        (1.0, (110, 90), ()),
        (1.1, (120, 90), ("ArrowRight",)),
        (1.2, (120, 100), ("ArrowDown",)),
    )
    for now, point, keys in observations:
        frame = np.zeros((180, 280, 3), np.uint8)
        cv2.circle(frame, point, 9, (0, 255, 0), -1)
        reference.now = optimized.now = now
        reference_hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        optimized_hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        reference_caches = {"component_cache": {}, "template_mask_cache": {},
            "template_gray_cache": {}, "appearance_cache": {}}
        optimized_caches = {"component_cache": {}, "template_mask_cache": {},
            "template_gray_cache": {}, "appearance_cache": {}}
        reference.detector.detect(frame, ("green", None, None), hsv=reference_hsv,
            now=now, **reference_caches)
        optimized.detector.detect(frame, ("green", None, None), hsv=optimized_hsv,
            now=now, **optimized_caches)
        interval = (now - .1, now) if keys else None
        expected = reference._motion_player(frame, keys, interval)
        pipeline_profile = {"p04_color_calls": [],
            "p04_diagnostic_payload_ms": 0.0, "p03_calls": [], "p06_calls": []}
        actual = optimized._motion_player_for_observation(frame, keys, interval,
            hsv=optimized_hsv, pipeline_profile=pipeline_profile,
            **optimized_caches)

        def signature(item):
            return None if item is None else (item.id, item.point, item.confidence,
                item.displacement, item.bbox, item.detector_provenance)

        assert signature(actual) == signature(expected)
        assert optimized.motion_id == reference.motion_id
        assert optimized.motion_votes == reference.motion_votes
        assert len(pipeline_profile["shared_component_calls"]) == len(COLOURS)
        assert {key: tuple(obj.id for obj in rows)
            for key, rows in optimized.motion_detector.tracks.items()} == {
                key: tuple(obj.id for obj in rows)
                for key, rows in reference.motion_detector.tracks.items()}


def test_motion_validation_can_restrict_to_player_colour_without_dropping_other_votes():
    controller = BehaviourController()
    controller.motion_votes[777] = (2.0, frozenset({(1, 0)}))
    frame = np.zeros((120, 160, 3), np.uint8)
    cv2.circle(frame, (70, 60), 9, (0, 255, 0), -1)
    profile = {"shared_component_calls": []}

    controller._motion_player_for_observation(frame, (), None,
        hsv=cv2.cvtColor(frame, cv2.COLOR_BGR2HSV), component_cache={},
        template_mask_cache={}, template_gray_cache={}, appearance_cache={},
        pipeline_profile=profile, colours=("green",))

    assert [row["colour"] for row in profile["shared_component_calls"]] == ["green"]
    # Motion votes decay only on a new observation carrying displacement
    # associated with a confirmed movement action.
    assert controller.motion_votes[777][0] == pytest.approx(2.0)


def test_motion_action_validation_reuses_descriptor_component_candidates(monkeypatch):
    controller = BehaviourController()
    controller.bootstrap_movement_bindings = {
        "ArrowRight": "right", "ArrowDown": "down"}
    frame = np.zeros((120, 160, 3), np.uint8)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    def unexpected_discovery(*_args, **_kwargs):
        raise AssertionError("shared descriptor candidates should avoid rediscovery")

    monkeypatch.setattr(controller.detector, "observe_components", unexpected_discovery)
    for now, key, displacement, interval in (
            (1.1, "ArrowRight", (4.0, 0.0), (1.0, 1.1)),
            (1.2, "ArrowDown", (0.0, 4.0), (1.1, 1.2))):
        candidate = Object(id=4, point=(60.0, 60.0), size=18.0,
            confidence=.9, displacement=displacement,
            displacement_start_at=interval[0], displacement_end_at=interval[1],
            bbox=(51, 51, 18, 18), component_id=1001,
            observation_id=f"obs-{now}", source_observation_id=f"obs-{now}")
        selected = controller._motion_player_for_observation(frame, (key,), interval,
            hsv=hsv, component_cache={}, template_mask_cache={},
            template_gray_cache={}, appearance_cache={},
            shared_candidates=(candidate,))

    assert selected is not None
    assert selected.component_id == 1001
    assert controller.motion_id == 1001
    assert len(controller.motion_votes[1001][1]) == 2


def test_tracking_uncertainty_reuses_current_player_descriptor_candidates(monkeypatch):
    controller = BehaviourController()
    controller.install(_strategy())
    controller.tracking_confidence = .6
    shared = []
    original = controller._motion_player_for_observation

    def capture(*args, **kwargs):
        shared.append(kwargs.get("shared_candidates"))
        return original(*args, **kwargs)

    registry_calls = []
    original_registry = controller.detector.observe_components

    def capture_registry(*args, **kwargs):
        registry_calls.append(tuple(kwargs.get("colours", ())))
        return original_registry(*args, **kwargs)

    monkeypatch.setattr(controller, "_motion_player_for_observation", capture)
    monkeypatch.setattr(controller.detector, "observe_components", capture_registry)
    profile = {"p02": {}, "p03_calls": [], "p04": {},
        "p04_color_calls": [], "p06_calls": []}

    controller.observe(_frame(), 1.0, pipeline_profile=profile)

    assert registry_calls == [("yellow", "orange", "red")]
    assert profile["p04"]["motion_detection_reason"] == "tracking_uncertain"
    assert profile["p04"]["motion_detection_ran"]
    assert profile["p04"]["motion_candidate_source"] == "shared_descriptor_candidates"
    assert len(shared) == 1
    assert shared[0]


def test_visually_continuous_player_identity_survives_wrong_way_action_feedback(monkeypatch):
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.player = Object(5, (100.0, 100.0), 20.0, .95, None,
        bbox=(90, 90, 20, 20), component_id=100)
    controller.last_player_point = (100.0, 100.0)
    controller.track_id = 5
    controller.track_component_id = 100
    controller.track_votes = {100: 2.0}
    controller.inconsistent_actions = 2
    controller.action_intervals["wrong-way"] = (1.0, 1.1)
    candidate = Object(5, (96.0, 100.0), 20.0, .95, (-4.0, 0.0),
        displacement_start_at=1.0,
        displacement_end_at=1.1, bbox=(86, 90, 20, 20),
        component_id=100, observation_id="obs-2", source_observation_id="obs-2")
    monkeypatch.setattr(controller.detector, "detect",
        lambda *args, **kwargs: [candidate])
    monkeypatch.setattr(controller, "_motion_player_for_observation",
        lambda *args, **kwargs: None)

    controller.observe(_frame(), 1.1,
        previous_step={"keys": ["ArrowRight"], "duration_ms": 100},
        previous_action_id="wrong-way", physical="completed",
        action_dispatch_confirmed=True, diagnostics=True)

    assert controller.player is not None
    assert controller.player.component_id == 100
    assert controller.track_component_id == 100
    assert controller.track_id == 5
    assert controller.reacquisition_pending is False
    assert controller.tracking_identity_reset_reason is None


def test_incremental_frame_histories_are_isolated_by_resolution():
    detector = Detector()
    source_frames = []
    for x in (180, 184):
        frame = np.zeros((480, 800, 3), np.uint8)
        cv2.circle(frame, (x, 220), 11, (0, 255, 0), -1)
        source_frames.append(frame)

    first_profile = {}
    first = detector.detect(source_frames[0], ("green", "round", "small"),
        now=1.0, observation_id="obs-1", pipeline_profile=first_profile)
    detector.observe_components(source_frames[0], now=1.0,
        observation_id="obs-1", colours=("green",), max_width=320)

    next_profile = {}
    second = detector.detect(source_frames[1], ("green", "round", "small"),
        now=1.1, observation_id="obs-2", pipeline_profile=next_profile)

    descriptor_call = next(row for row in next_profile["p03_calls"]
        if row["descriptor"] == ["green", "round", "small"])
    assert descriptor_call["incremental_mode"] == "changed_regions"
    assert first and second
    assert second[0].id == first[0].id


def test_round_descriptor_rejects_the_retained_cavebots_wall_component():
    # The retained Cavebots frame contains a pale fragment and the actual Core.
    # The fragment is less circular and has lower fill than the Core.
    assert not Detector._shape_compatible("round", .469, 54, 60,
        .12575, 6, .3895)
    assert not Detector._shape_compatible("round", .417, 11, 14,
        .28169, 5, .3571)
    assert Detector._shape_compatible("round", .677, 29, 21,
        .53078, 5, .6034)
    # Multi-lobed round objects remain eligible through the corner/fill rule.
    assert Detector._shape_compatible("round", .454, 39, 39,
        .2448, 8, .453)


def test_initial_motion_discovery_is_seeded_once_then_requires_action_evidence(monkeypatch):
    controller = BehaviourController()
    controller.bootstrap_movement_bindings = {"ArrowRight": "right"}
    calls = []
    monkeypatch.setattr(controller, "_motion_player_for_observation",
        lambda *args, **kwargs: calls.append(kwargs.get("pipeline_profile")) or None)

    first_profile = {"p04": {}}
    controller.observe(_frame(), 1.0, pipeline_profile=first_profile)
    assert first_profile["p04"]["motion_detection_reason"] == \
        "initial_localization_baseline"
    assert first_profile["p04"]["motion_detection_ran"]

    idle_profile = {"p04": {}}
    controller.observe(_frame(), 1.1, pipeline_profile=idle_profile)
    assert idle_profile["p04"]["motion_detection_reason"] == \
        "awaiting_confirmed_action_evidence"
    assert not idle_profile["p04"]["motion_detection_ran"]

    step = {"keys": ["ArrowRight"], "duration_ms": 200}
    assert controller.dispatched(step, (), action_id="bootstrap-move")
    action_profile = {"p04": {}}
    controller.observe(_frame(), 1.3, previous_step=step,
        previous_action_id="bootstrap-move", physical="completed",
        pipeline_profile=action_profile)
    assert action_profile["p04"]["motion_detection_reason"] == \
        "initial_action_correlated_motion"
    assert action_profile["p04"]["motion_detection_ran"]
    assert len(calls) == 2


def test_motion_detector_skips_unused_appearance_features_without_changing_tracks(monkeypatch):
    baseline, optimized = Detector(), Detector()
    baseline_calls, optimized_calls = [], []
    original_appearance = Detector._appearance_features

    def counted(calls):
        def record(bgr, bbox):
            calls.append(tuple(bbox))
            return original_appearance(bgr, bbox)
        return record

    monkeypatch.setattr(baseline, "_appearance_features", counted(baseline_calls))
    monkeypatch.setattr(optimized, "_appearance_features", counted(optimized_calls))
    for now, x in ((1.0, 75), (1.1, 83), (1.2, 91)):
        frame = np.zeros((160, 220, 3), np.uint8)
        cv2.circle(frame, (x, 80), 8, (0, 255, 0), -1)
        expected = baseline.detect(frame, ("green", None, None), now=now)
        actual = optimized.detect(frame, ("green", None, None), now=now,
            include_appearance_signature=False)
        assert [(obj.id, obj.point, obj.confidence, obj.displacement)
            for obj in actual] == [(obj.id, obj.point, obj.confidence, obj.displacement)
                for obj in expected]
        assert all(obj.appearance_signature is None for obj in actual)

    assert baseline_calls == []
    assert optimized_calls == []
    assert baseline._states[("green", None, None)]
    assert optimized._states[("green", None, None)]


def test_motion_discovery_uses_shared_component_detector_and_memory():
    behavior = BehaviourController()
    frame = np.zeros((180, 260, 3), np.uint8)
    cv2.circle(frame, (80, 90), 9, (0, 255, 0), -1)
    behavior.now = 1.0

    assert behavior.motion_detector is behavior.detector
    behavior._motion_player(frame, (), None)
    detected = behavior.detector.detect(frame, ("green", None, None),
        now=behavior.now, incremental=False)

    assert detected
    component_id = detected[0].component_id
    assert component_id in behavior.detector.component_memory
    assert behavior.detector.component_memory[component_id]["descriptor"] == (
        "green", None, None)


def test_detector_uses_motion_prediction_to_keep_consistent_object_identities():
    detector = Detector()

    def frame(positions):
        image = np.zeros((200, 300, 3), np.uint8)
        for point in positions:
            cv2.circle(image, point, 9, (0, 255, 0), -1)
        return image

    first = detector.detect(frame(((60, 50), (120, 50))),
        ("green", None, None))
    first_left = min(first, key=lambda obj: obj.point[0]).id
    detector.detect(frame(((80, 50), (100, 50))), ("green", None, None))
    crossed = detector.detect(frame(((75, 50), (105, 50))), ("green", None, None))
    assert next(obj for obj in crossed if obj.point[0] == 75).id == first_left


def test_detector_shape_threshold_is_independent_of_size_confidence():
    from agents._gcav4.perception import Detector

    circle = np.zeros((120, 120, 3), np.uint8)
    cv2.circle(circle, (60, 60), 22, (0, 133, 255), -1)
    assert Detector().detect(circle, ("orange", "round", "small"), now=1.0)
    assert Detector().detect(circle, ("orange", "rectangular", "small"), now=1.0) == []

    rectangle = np.zeros_like(circle)
    cv2.rectangle(rectangle, (36, 47), (84, 73), (0, 133, 255), -1)
    assert Detector().detect(rectangle, ("orange", "rectangular", "small"), now=1.0)
    assert Detector().detect(rectangle, ("orange", "elongated", "large"), now=1.0) == []


def test_elongated_size_uses_longest_bbox_dimension():
    from agents._gcav4.perception import Detector

    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.rectangle(frame, (80, 94), (145, 106), (0, 133, 255), -1)
    detected = Detector().detect(frame, ("orange", "elongated", "medium"), now=1.0)
    assert len(detected) == 1
    assert detected[0].bbox[2] >= 60


def test_degenerate_appearance_template_is_rejected_but_colour_detection_remains():
    from agents._gcav4.perception import Detector

    frame = np.zeros((80, 100, 3), np.uint8)
    cv2.rectangle(frame, (25, 25), (49, 45), (0, 133, 255), -1)
    detector = Detector()
    objects = detector.detect(frame, ("orange", None, "small"), now=1.0)
    assert len(objects) == 1
    flat = np.full_like(frame, 90)
    assert detector.learn_appearance(flat, ("orange", None, "small"),
        (20, 20, 30, 25), track_id=objects[0].id) is False
    assert not detector.appearance_templates
    assert len(detector.detect(frame, ("orange", None, "small"), now=1.1)) == 1


def test_template_candidates_apply_colour_shape_and_size_compatibility():
    from agents._gcav4.perception import Detector

    orange = np.zeros((100, 100, 3), np.uint8)
    cv2.circle(orange, (50, 50), 15, (0, 133, 255), -1)
    blue = np.zeros_like(orange)
    cv2.circle(blue, (50, 50), 15, (255, 0, 0), -1)
    assert Detector._template_descriptor_compatibility(blue, (35, 35, 30, 30),
        ("orange", "round", "small"), .90) is None
    assert Detector._template_descriptor_compatibility(orange, (35, 35, 30, 30),
        ("orange", "rectangular", "small"), .90) is None
    assert Detector._template_descriptor_compatibility(orange, (35, 35, 30, 30),
        ("orange", "round", "tiny"), .90) is None


def test_template_suppression_uses_original_response_location():
    from agents._gcav4.perception import Detector

    training = np.zeros((80, 120, 3), np.uint8)
    cv2.rectangle(training, (20, 30), (29, 39), (0, 133, 255), -1)
    detector = Detector()
    assert detector.learn_appearance(training, ("orange", None, None), (20, 30, 10, 10))
    image = np.zeros_like(training)
    cv2.rectangle(image, (20, 30), (29, 39), (0, 133, 255), -1)
    cv2.rectangle(image, (75, 30), (84, 39), (0, 133, 255), -1)
    candidates = detector._template_candidates(image, ("orange", None, None), [])
    assert len(candidates) == 2


def test_measured_displacements_keep_their_observation_interval():
    from agents._gcav4.perception import Detector

    detector = Detector()
    first = np.zeros((100, 120, 3), np.uint8)
    cv2.circle(first, (30, 50), 8, (0, 133, 255), -1)
    second = np.zeros_like(first)
    cv2.circle(second, (40, 50), 8, (0, 133, 255), -1)
    detector.detect(first, ("orange", None, "small"), now=2.0)
    moved = detector.detect(second, ("orange", None, "small"), now=2.2)[0]
    assert moved.displacement == (10.0, 0.0)
    assert moved.displacement_start_at == 2.0
    assert moved.displacement_end_at == 2.2


def test_player_action_correlation_ignores_displacement_outside_action_interval():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    stale = Object(1, (30, 30), 10, .9, (8, 0),
        displacement_start_at=.1, displacement_end_at=.2)
    current = Object(2, (50, 30), 10, .9, (8, 0),
        displacement_start_at=1.0, displacement_end_at=1.1)
    result = controller._player([stale, current], ("ArrowRight",), (1.0, 1.1))
    assert result is current
    assert controller.track_votes[1] == 0
    assert controller.track_votes[2] == pytest.approx(.95)


def test_player_motion_votes_decay_during_temporary_component_occlusion():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.track_votes = {7007: 2.0, 7008: .5}

    assert controller._player([], ()) is None
    assert controller.track_votes == pytest.approx({7007: 2.0, 7008: .5})


def test_right_click_observation_target_is_passed_to_motion_localization(monkeypatch):
    controller = BehaviourController()
    controller.install(_strategy())
    controller.now = 1.0
    step = {"keys": [], "mouse_buttons": ["right"],
        "mouse_position": [.75, .5], "duration_ms": 200}
    assert controller.dispatched(step, (), action_id="mouse-move")
    captured = []
    monkeypatch.setattr(controller.detector, "detect", lambda *_args, **_kwargs: [])

    def motion(_frame, keys, interval, **kwargs):
        captured.append((tuple(keys), interval, kwargs.get("mouse_target")))
        return None

    monkeypatch.setattr(controller, "_motion_player_for_observation", motion)
    controller.observe(_frame(), 1.2, previous_step=step,
        previous_action_id="mouse-move", physical="completed",
        observation_id="mouse-move-result")

    assert captured == [((), (1.0, 1.2), (225.0, 100.0))]


def test_running_mouse_execution_correlates_descriptor_displacement(monkeypatch):
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy(colour="yellow"))
    controller.now = 1.0
    step = {"keys": [], "mouse_buttons": ["right"],
        "mouse_position": [.75, .5], "duration_ms": 200}
    assert controller.dispatched(step, (), action_id="mouse-running")
    candidate = Object(7, (40, 50), 12, .9, (10, 0),
        bbox=(34, 44, 12, 12), component_id=7007,
        displacement_start_at=1.0, displacement_end_at=1.1)
    monkeypatch.setattr(controller.detector, "detect",
        lambda *_args, **_kwargs: [candidate])

    controller.observe(_frame(), 1.1, previous_step=step,
        previous_action_id="mouse-running", physical="pending",
        observation_id="mouse-running-result", action_dispatch_confirmed=True)

    assert controller.last_descriptor_action_alignment > .9
    assert controller.track_votes[7007] == pytest.approx(
        controller.last_descriptor_action_alignment * .95)
    assert controller.action_intervals["mouse-running"] == (1.0, 1.2)


def test_mouse_target_displacement_contributes_to_motion_identity_votes(monkeypatch):
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.now = 1.1
    candidate = Object(7, (40, 50), 12, .9, (10, 0),
        bbox=(34, 44, 12, 12), component_id=7007,
        displacement_start_at=1.0, displacement_end_at=1.1)
    controller.motion_votes[7007] = (1.0, frozenset({(0.0, 1.0)}))
    monkeypatch.setattr(controller.detector, "observe_components",
        lambda *_args, **_kwargs: [candidate])

    result = controller._motion_player(np.zeros((100, 120, 3), np.uint8), (),
        (1.0, 1.1), mouse_target=(70.0, 50.0))

    assert result is candidate or result.component_id == candidate.component_id
    assert controller.motion_votes[7007][0] == pytest.approx(1.87)
    assert len(controller.motion_votes[7007][1]) == 2


def test_mouse_target_correlates_descriptor_displacement_with_action_interval():
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    candidate = Object(7, (40, 50), 12, .9, (10, 0),
        bbox=(34, 44, 12, 12), component_id=7007,
        displacement_start_at=1.0, displacement_end_at=1.1)

    assert controller._player([candidate], (), (1.0, 1.1),
        mouse_target=(70.0, 50.0)) is candidate
    assert controller.last_descriptor_action_alignment == pytest.approx(1.0)
    assert controller.track_votes[7007] == pytest.approx(.95)


def test_mouse_action_evidence_can_start_reacquisition_discovery():
    controller = BehaviourController()

    run, reason = controller._motion_detection_decision(None,
        action_confirmed=True, keys=(), descriptor_action_alignment=0.0,
        reacquisition_pending=True, action_interval_available=True,
        action_motion_available=True)

    assert run is True
    assert reason == "reacquisition"


def test_tracked_descriptor_candidate_survives_ambiguity_with_position_continuity():
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    tracked = Object(7, (102, 100), 12, .9, None,
        bbox=(96, 94, 12, 12), component_id=7007)
    distractor = Object(8, (250, 100), 12, .9, None,
        bbox=(244, 94, 12, 12), component_id=7008)
    controller.track_id = tracked.id
    controller.track_component_id = tracked.component_id

    result = controller._player([distractor, tracked], (),
        previous_player_point=(100, 100))

    assert result is tracked
    assert controller.track_component_id == 7007


def test_same_component_descriptor_continuity_completes_reacquisition(monkeypatch):
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy(colour="yellow"))
    controller.reacquisition_pending = True
    controller.track_id = 7
    controller.track_component_id = 7007
    controller.last_player_point = (40.0, 50.0)
    tracked = Object(7, (58, 50), 12, .9, None,
        bbox=(52, 44, 12, 12), component_id=7007)
    distractor = Object(8, (250, 120), 12, .9, None,
        bbox=(244, 114, 12, 12), component_id=7008)
    monkeypatch.setattr(controller.detector, "detect",
        lambda *_args, **_kwargs: [distractor, tracked])

    controller.observe(_frame(), 2.0, observation_id="continuity-reacquisition",
        diagnostics=True)

    assert controller.player is not None
    assert controller.player.component_id == tracked.component_id
    assert controller.player.point == tracked.point
    assert controller.reacquisition_pending is False
    assert controller.last_descriptor_continuity_confirmed is True
    assert controller.last_localization_diagnostics["accepted"] is True


def test_target_history_moves_with_physical_component_across_descriptor_change():
    controller = BehaviourController()
    previous = ("collect", ("orange", "rectangular", "small"), 7001)
    current = ("collect", ("yellow", "round", "small"), 7001)
    other_behaviour = ("avoid", ("orange", "rectangular", "small"), 7001)
    controller.target_progress[previous] = {
        "initial_distance": 70.0, "cumulative_progress": 12.0}
    controller.target_failures[previous] = 2
    controller.resolved_targets.add(previous)
    controller.pending_achievement_confirmations[previous] = {
        "action-1": {"target_action_dispatched": True}}
    controller.action_targets["action-1"] = (previous, other_behaviour)
    controller.target_failures[other_behaviour] = 1

    controller._reassociate_component_target_state("collect", 7001, current)
    assert previous not in controller.target_progress
    assert controller.target_progress[current]["cumulative_progress"] == 12.0
    assert controller.target_failures[current] == 2
    assert current in controller.resolved_targets
    assert controller.pending_achievement_confirmations[current]["action-1"][
        "target_action_dispatched"] is True
    assert controller.action_targets["action-1"] == (current, other_behaviour)
    assert controller.target_failures[other_behaviour] == 1


def test_observation_reassociates_target_history_after_descriptor_change():
    controller = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    controller.install(strategy)
    controller.observe(_frame(), 1.0)
    kind, old_descriptor, objects, _priority = controller.visible[0]
    old_identity = (kind, old_descriptor, objects[0].component_id)
    controller.target_progress[old_identity] = {
        "initial_distance": 70.0, "cumulative_progress": 12.0}
    controller.target_failures[old_identity] = 2
    controller.action_targets["descriptor-change-action"] = (old_identity,)

    updated = _strategy()
    updated["guidance"] = [{**strategy["guidance"][0],
        "target": {"colour": "orange", "shape": "round", "size": "small"}}]
    controller.install(updated)
    controller.observe(_frame(), 1.1)

    kind, descriptor, objects, _priority = controller.visible[0]
    new_identity = (kind, descriptor, objects[0].component_id)
    assert new_identity != old_identity
    assert objects[0].component_id == old_identity[2]
    assert new_identity in controller.target_progress
    assert new_identity in controller.target_failures
    assert controller.action_targets["descriptor-change-action"] == (new_identity,)


def test_dormant_prediction_translates_bbox_without_resizing():
    from agents._gcav4.perception import _TrackState

    state = _TrackState(1, np.array([[20.], [30.], [10.], [5.]]), np.eye(4),
        1.0, 1.0, (20., 30.), 12., .9, (14, 24, 12, 12))
    state.predict(1.0)
    moved = state.predict(1.5)
    obj = state.as_object()
    assert moved == (25.0, 32.5)
    assert obj.bbox == (19, 26, 12, 12)


def test_detector_association_uses_size_when_nearby_similar_targets_compete():
    detector = Detector()

    def frame(items):
        image = np.zeros((220, 300, 3), np.uint8)
        for x, radius in items:
            cv2.circle(image, (x, 110), radius, (0, 133, 255), -1)
        return image

    initial = detector.detect(frame(((90, 7), (150, 12))),
        ("orange", None, "small"))
    small_id = min(initial, key=lambda obj: obj.size).id
    large_id = max(initial, key=lambda obj: obj.size).id
    # The candidates are now closer to the other track's old position, while
    # their sizes and predicted motion still identify which object is which.
    detector.detect(frame(((106, 7), (134, 12))), ("orange", None, "small"))
    moved = detector.detect(frame(((134, 7), (106, 12))),
        ("orange", None, "small"))
    small = min(moved, key=lambda obj: obj.size)
    large = max(moved, key=lambda obj: obj.size)
    assert small.id == small_id
    assert large.id == large_id


def test_detector_uses_local_matching_to_preserve_separated_track_ids():
    detector = Detector()

    def frame(positions):
        image = np.zeros((180, 300, 3), np.uint8)
        for x in positions:
            cv2.circle(image, (x, 90), 5, (0, 255, 0), -1)
        return image

    first = detector.detect(frame((150, 175)), ("green", None, None), now=1.0)
    left_id = min(first, key=lambda obj: obj.point[0]).id
    right_id = max(first, key=lambda obj: obj.point[0]).id

    moved = detector.detect(frame((128, 159)), ("green", None, None), now=1.1)

    assert next(obj for obj in moved if obj.point[0] < 140).id == left_id
    assert next(obj for obj in moved if obj.point[0] > 140).id == right_id


def test_detector_tracks_elapsed_time_and_reacquires_through_bounded_occlusion():
    detector = Detector()

    def frame(x):
        image = np.zeros((160, 240, 3), np.uint8)
        if x is not None:
            cv2.circle(image, (x, 80), 6, (0, 255, 0), -1)
        return image

    first = detector.detect(frame(50), ("green", None, None), now=10.0)[0]
    second = detector.detect(frame(60), ("green", None, None), now=11.0)[0]
    detector.detect(frame(None), ("green", None, None), now=12.0)
    reacquired = detector.detect(frame(80), ("green", None, None), now=13.0)[0]

    assert second.id == first.id == reacquired.id
    assert second.age == 2 and reacquired.age == 4
    assert second.last_observed_at == 11.0
    assert second.velocity[0] == pytest.approx(10.0, abs=3.0)
    assert reacquired.last_observed_at == 13.0
    assert reacquired.position_uncertainty >= 0


def test_detector_expires_dormant_track_after_real_time_bound():
    detector = Detector()

    def frame(x):
        image = np.zeros((120, 180, 3), np.uint8)
        if x is not None:
            cv2.circle(image, (x, 60), 6, (0, 255, 0), -1)
        return image

    original = detector.detect(frame(60), ("green", None, None), now=20.0)[0]
    detector.detect(frame(None), ("green", None, None), now=20.4)

    replacement = detector.detect(frame(60), ("green", None, None), now=23.0)[0]

    assert replacement.id != original.id


def test_detector_reacquires_track_after_more_than_two_missed_observations():
    detector = Detector()

    def frame(present):
        image = np.zeros((160, 240, 3), np.uint8)
        if present:
            cv2.circle(image, (80, 80), 7, (0, 255, 0), -1)
        return image

    original = detector.detect(frame(True), ("green", None, None), now=1.0)[0]
    for index in range(1, 5):
        detector.detect(frame(False), ("green", None, None), now=1.0 + index * .1)
    reacquired = detector.detect(frame(True), ("green", None, None), now=1.5)[0]

    assert reacquired.id == original.id


@pytest.mark.parametrize("offsets", [
    ((-12, 0), (12, 0), (0, -12), (0, 12)),
    ((-9, -9), (9, -9), (-9, 9), (9, 9)),
])
def test_detector_keeps_animated_irregular_pink_flower_candidates(offsets):
    frame = np.zeros((200, 300, 3), np.uint8)
    centre = (150, 100)
    pink = (145, 124, 209)
    for dx, dy in offsets:
        cv2.circle(frame, (centre[0] + dx, centre[1] + dy), 7, pink, -1)
    cv2.circle(frame, centre, 5, pink, -1)

    detections = Detector().detect(frame, ("pink", "round", "small"), now=1.0)

    assert detections, "shape constraints should not drop a colour-matched animated sprite"


def test_detector_matches_every_geometrically_eligible_reacquisition_before_dummy():
    detector = Detector()

    def frame(x, radius):
        image = np.zeros((200, 200, 3), np.uint8)
        if x is not None:
            cv2.circle(image, (x, 100), radius, (0, 255, 0), -1)
        return image

    original = detector.detect(frame(60, 4), ("green", None, None), now=30.0)[0]
    detector.detect(frame(None, 4), ("green", None, None), now=30.4)

    reacquired = detector.detect(frame(80, 12), ("green", None, None), now=30.8)[0]

    assert reacquired.id == original.id


def test_target_reassociation_does_not_duplicate_selected_identity():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    cpu.visible = [("collect", descriptor, [
        Object(3, (103, 100), 12, .95, None),
        Object(4, (108, 100), 12, .95, None)], .7)]
    cpu.selected_target = ("collect", descriptor, 2)
    cpu.selected_target_point = (100, 100)
    cpu.selected_target_size = 12

    selected = cpu.targets()

    ids = [obj.id for _kind, _descriptor, objects, _priority in cpu.visible
           for obj in objects]
    assert len(ids) == len(set(ids))
    assert selected[0][2].id == 3


def test_evaluate_aims_at_kalman_predicted_target_position():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["controls"]["aim"] = "cursor"
    strategy["controls"]["attack"] = {"key": None, "mouse_button": "left"}
    cpu.install(strategy)
    cpu.player = Object(1, (80, 100), 12, .95, None)
    cpu.viewport = (300, 200)
    target = Object(2, (120, 100), 12, .95, (10, 0),
        velocity=(20, 0), last_observed_at=2.0)

    step = _step("ArrowRight")
    step["duration_ms"] = 500
    action, _score, _confidence, _active = cpu.evaluate(step,
        (("attack", ("orange", None, "small"), target, 1.0),))

    assert action["mouse_position"] == pytest.approx([131 / 300, .5])


def test_target_prediction_applies_only_future_velocity_uncertainty():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    target = Object(2, (100, 80), 12, .8, None, velocity=(5, 0),
        position_uncertainty=10, velocity_uncertainty=40)

    predicted = BehaviourController._predict_target(target, .5)

    assert predicted.point == (102.5, 80.0)
    assert predicted.confidence == pytest.approx(
        .8 * np.exp(-(np.sqrt(500.0 + 25.0 / 64.0) - 10.0) / 48.0))


def test_prediction_uncertainty_propagates_position_velocity_covariance_and_noise():
    from agents._gcav4.perception import Object

    target = Object(2, (100, 80), 12, .8, None, position_uncertainty=2,
        velocity_uncertainty=10,
        state_covariance=(4, 4, 100, 100, 5, 5), process_noise=25)

    short_horizon = target.forecast_uncertainty(.5)
    long_horizon = target.forecast_uncertainty(1.0)

    assert short_horizon > 0
    assert long_horizon > short_horizon


def test_astar_penalizes_revisited_nodes_when_equal_routes_exist():
    from agents._gcav4.behaviour import BehaviourController, Movement
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.navigation_graph_active = True
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (40, 40), 12, .95, None)
    route = (
        ((40, 40), (60, 40), ("ArrowRight",)),
        ((40, 40), (40, 60), ("ArrowUp",)),
        ((60, 40), (80, 40), ("ArrowRight",)),
        ((40, 60), (80, 40), ("ArrowRight",)),
    )
    for index, (origin, destination, keys) in enumerate(route):
        cpu._record_transition(Movement(keys=keys, origin=origin, started=0,
            targets=(), confidence=.95, last_point=origin,
            validated_displacement=tuple(b - a for a, b in zip(origin, destination)),
            action_id=f"route-{index}"), destination)
    cpu.navigation_graph.nodes[cpu._position_cell((60, 40))]["visits"] = 20
    target = Object(2, (80, 40), 12, .95, None)

    path = cpu._astar_to_target(target)

    assert path == [cpu._position_cell((40, 40)),
        cpu._position_cell((40, 60)), cpu._position_cell((80, 40))]


def test_repeated_three_edge_transition_cycle_marks_recovery_edges():
    from agents._gcav4.behaviour import BehaviourController, Movement
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.navigation_graph_active = True
    cpu.viewport = (300, 200)
    target = Object(7, (120, 100), 12, .95, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.target_failures[identity] = 1
    points = ((80, 80), (100, 80), (100, 100), (80, 80),
              (100, 80), (100, 100), (80, 80))
    controls = ("ArrowRight", "ArrowUp", "ArrowLeft") * 2
    for index, keys in enumerate(controls):
        origin, destination = points[index:index + 2]
        cpu._record_transition(Movement(keys=(keys,), origin=origin, started=0,
            targets=((identity[0], identity[1], target, .7),), confidence=.95, last_point=origin,
            validated_displacement=tuple(b - a for a, b in zip(origin, destination)),
            action_id=f"cycle-{index}"), destination)

    assert cpu.oscillating_edges


def test_unrelated_target_failure_does_not_suppress_transition_cycle():
    from agents._gcav4.behaviour import BehaviourController, Movement
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    affected = Object(8, (120, 100), 12, .95, None)
    affected_id = ("collect", ("orange", None, "small"), affected.id)
    cpu.target_failures[("collect", ("orange", None, "small"), 7)] = 1
    points = ((80, 80), (100, 80), (100, 100), (80, 80),
              (100, 80), (100, 100), (80, 80))
    for index, key in enumerate(("ArrowRight", "ArrowUp", "ArrowLeft") * 2):
        origin, destination = points[index:index + 2]
        cpu._record_transition(Movement(keys=(key,), origin=origin, started=0,
            targets=((affected_id[0], affected_id[1], affected, .7),),
            confidence=.95, last_point=origin,
            validated_displacement=tuple(b - a for a, b in zip(origin, destination)),
            action_id=f"unrelated-cycle-{index}"), destination)

    assert not cpu.oscillating_edges


def test_navigation_plans_from_predicted_target_position():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.now = 1.0
    cpu.environment_displacement = (0., 0.)
    cpu.environment_motion_confidence = 1.
    cpu.player = Object(1, (100, 100), 12, .95, None)
    from agents._gcav4.behaviour import Movement
    cpu._record_transition(Movement(("ArrowUp",), (100, 120), 0, (), .95,
        (100, 120), validated_displacement=(0, -20)), (100, 100))
    target = Object(2, (140, 100), 12, .95, None, velocity=(0, 10))
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.blocked[cpu._edge_key(cpu.player.point, ("ArrowRight",))] = 5.0
    seen = []
    cpu._astar_to_target = lambda predicted, _kind="collect": seen.append(predicted.point) or None
    cpu._frontier_plan = lambda _predicted, _kind="collect": {"mode": "frontier", "keys": None,
        "route": (), "frontier": cpu._position_cell(cpu.player.point)}

    plan = cpu.navigation_decision(((identity[0], identity[1], target, .7),), .5)

    assert seen == [(140.0, 105.0)]
    assert plan["mode"] == "frontier"


def test_close_stagnant_target_triggers_navigation_recovery():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.environment_displacement = (0., 0.)
    cpu.environment_motion_confidence = 1.
    cpu.player = Object(1, (100, 100), 12, .95, None)
    from agents._gcav4.behaviour import Movement
    cpu._record_transition(Movement(("ArrowUp",), (100, 120), 0, (), .95,
        (100, 120), validated_displacement=(0, -20)), (100, 100))
    target = Object(2, (108, 100), 12, .95, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.target_failures[identity] = 2
    cpu._astar_to_target = lambda _target, _kind="collect": None
    cpu._frontier_plan = lambda _target, _kind="collect": {"mode": "frontier", "keys": ("ArrowUp",),
        "route": (), "frontier": cpu._position_cell(cpu.player.point)}

    plan = cpu.navigation_decision(((identity[0], identity[1], target, .7),))

    assert plan["mode"] == "frontier"


def test_cpu_uses_each_candidate_action_duration_for_prediction(monkeypatch):
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4 import gameplay
    from agents._gcav4.perception import Object

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._game_info = {"width": 300, "height": 200}
    policy._viewport = (300, 200)
    cpu = policy.behaviour
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"),
        [Object(2, (160, 100), 12, .95, None, velocity=(20, 0))], .7)]
    recorded = []

    def step_for(arm, *_args):
        step = _step(arm[1][0])
        step["duration_ms"] = 100 if arm[1][0] == "ArrowRight" else 500
        return step

    def navigation(_targets, horizon):
        return {"mode": "reactive", "keys": None, "route": (), "horizon": horizon}

    def evaluate(step, _targets, navigation=None, prediction_horizon=None, **_kwargs):
        recorded.append((step["duration_ms"], prediction_horizon, navigation["horizon"]))
        return step, 0.0, .8, ()

    monkeypatch.setattr(gameplay, "_arm_step", step_for)
    cpu.navigation_decision = navigation
    cpu.evaluate = evaluate
    arms = {("keys", ("ArrowRight",)): 1.0, ("keys", ("ArrowUp",)): 1.0}

    policy.behaviour_choice(arms)

    assert len(recorded) == 2
    assert recorded[0][1] != recorded[1][1]
    assert all(horizon == nav_horizon for _, horizon, nav_horizon in recorded)


def test_validated_movement_graph_records_cost_and_reset_clears_spatial_knowledge():
    from collections import deque
    from agents._gcav4.behaviour import BehaviourController, Movement

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.navigation_graph_active = True
    cpu.viewport = (300, 200)
    move = Movement(keys=("ArrowRight",), origin=(60, 100), started=1.0,
        targets=(), confidence=.95, last_point=(60, 100),
        validated_displacement=(12, 0), action_id="edge-1")
    cpu.now = 1.4

    cpu._record_transition(move, (72, 100))

    source = cpu._position_cell((60, 100))
    destination = cpu._position_cell((72, 100))
    edge = cpu.navigation_graph[source][destination]
    assert edge["controls"] == {("ArrowRight",)}
    assert edge["cost"] == pytest.approx(.4)
    assert cpu.direction_status((60, 100), ("ArrowRight",)) == "traversable"
    assert cpu.navigation_graph.nodes[source]["position"] == (60, 100)
    assert cpu.navigation_graph.nodes[destination]["visits"] == 1

    cpu.resource_depletion_samples["battery"] = deque((1.0, 1.1), maxlen=9)
    cpu.resource_depletion_processed_requests.add("cost-1")
    cpu.resource_measurement_values["Battery"] = 8.0
    cpu.pending_achievement_confirmations[("collect", ("orange", None, "small"), 8)] = {
        "pickup-step": {"target_disappeared_near": True}}
    cpu.reset_episode_context()
    assert cpu.navigation_graph.number_of_nodes() == 0
    assert list(cpu.resource_depletion_samples["battery"]) == [1.0, 1.1]
    assert cpu.resource_depletion_processed_requests == {"cost-1"}
    assert cpu.resource_measurement_values == {}
    assert cpu.pending_achievement_confirmations == {}


def test_navigation_resolution_changes_only_with_rebuild_and_reindexes_all_history():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.navigation_cell_size = 10.0
    cpu.movement_lengths.clear()
    cpu.movement_lengths.extend((12.0,) * 5)
    old_source = cpu._position_cell((80, 80))
    cpu._add_graph_transition((80, 80), (100, 80), ("ArrowRight",), .2, 1.0)
    cpu.frontier_visits[(old_source, ("ArrowUp",))] = 3
    cpu.target_failures[("collect", ("orange", None, "small"), 9)] = 1
    points = ((80, 80), (100, 80), (100, 100), (80, 80),
              (100, 80), (100, 100), (80, 80))
    for index, key in enumerate(("ArrowRight", "ArrowUp", "ArrowLeft") * 2):
        origin, destination = points[index:index + 2]
        cpu.movement_transitions.append({"from": cpu._position_cell(origin),
            "to": cpu._position_cell(destination), "from_position": origin,
            "to_position": destination, "keys": (key,),
            "displacement": tuple(b - a for a, b in zip(origin, destination)),
            "cost": .2, "action_id": f"cell-cycle-{index}",
            "target_ids": (("collect", ("orange", None, "small"), 9),), "at": 1.0})
    cpu.blocked_transition_history.append({"origin": (80, 80),
        "attempted_destination": (80, 60), "keys": ("ArrowUp",),
        "cost": .2, "at": 1.0, "expires": 10.0})

    cpu._adapt_navigation_resolution((12, 0))

    assert cpu.navigation_cell_size == 10.0
    assert cpu._position_cell((80, 80)) == old_source
    for _ in range(8):
        cpu._adapt_navigation_resolution((30, 0))

    new_source = cpu._position_cell((80, 80))
    assert cpu.navigation_cell_size != 10.0
    assert (new_source, ("ArrowUp",)) in cpu.frontier_visits
    assert cpu.direction_status((80, 80), ("ArrowUp",)) == "blocked"
    assert (new_source, ("ArrowRight",)) in cpu.oscillating_edges
    assert all(row["from"] == cpu._position_cell(row["from_position"])
        and row["to"] == cpu._position_cell(row["to_position"])
        for row in cpu.movement_transitions)


def test_progress_uses_immediate_distance_and_tracks_cumulative_progress_separately():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    target = Object(2, (200, 100), 12, .95, None)
    identity = ("collect", descriptor, target.id)

    def completed(action_id, player_point, target_point):
        nonlocal target
        target = Object(target.id, target_point, target.size, target.confidence, None)
        cpu.visible = [("collect", descriptor, [target], .7)]
        cpu.now += 1.0
        assert cpu.dispatched(_step("ArrowRight"), (), action_id=action_id,
            targets=(("collect", descriptor, target, .7),))
        cpu.pending.confirmed_at = cpu.now - .8
        cpu.player = Object(1, player_point, 12, .95, None)
        return cpu._feedback("completed", action_id)

    first = completed("progress-1", (108, 100), (200, 100))
    second = completed("progress-2", (116, 100), (208, 100))
    third = completed("progress-3", (124, 100), (216, 100))

    assert first["outcomes"][0]["outcome"] == "distance_improved"
    assert second["outcomes"][0]["outcome"] == "no_progress"
    assert third["outcomes"][0]["outcome"] == "no_progress"
    assert cpu.target_failures[identity] == 2
    assert cpu.target_progress[identity]["cumulative_progress"] == pytest.approx(8.0)


def test_zero_length_astar_recovery_uses_frontier_and_proximity_keeps_failure():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.viewport = (300, 200)
    cpu.environment_displacement = (0., 0.)
    cpu.environment_motion_confidence = 1.
    cpu.player = Object(1, (100, 100), 12, .95, None)
    from agents._gcav4.behaviour import Movement
    cpu._record_transition(Movement(("ArrowUp",), (100, 120), 0, (), .95,
        (100, 120), validated_displacement=(0, -20)), (100, 100))
    target = Object(2, (100, 100), 12, .95, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.visible = [(identity[0], identity[1], [target], .7)]
    cpu.target_failures[identity] = 2
    cpu._remember_position(cpu.player.point)

    plan = cpu.navigation_decision(((identity[0], identity[1], target, .7),))

    assert cpu._astar_to_target(target) == [cpu._position_cell(cpu.player.point)]
    assert plan["mode"] == "frontier"
    cpu.now += 1
    assert cpu.dispatched(_step("ArrowRight"), (), action_id="close-unreachable",
        targets=((identity[0], identity[1], target, .7),))
    cpu.pending.confirmed_at = cpu.now - .8
    cpu.player = Object(1, (100, 100), 12, .95, None)
    result = cpu._feedback("completed", "close-unreachable")
    assert result["outcomes"][0]["outcome"] == "blocked_movement"
    assert cpu.target_failures[identity] >= 2
    assert not cpu.direction_status((60, 100), ("ArrowRight",)) == "traversable"


def test_local_assignment_keeps_disjoint_nearby_components_independent():
    edges = [[(0, 1.0), (1, 1.2)], [(0, 1.1)],
        [(2, 2.0), (3, 2.3)], [(2, 2.1)], []]

    assignment = Detector._local_assignment(edges)

    assert assignment == {0: 1, 1: 0, 2: 3, 3: 2}
    assert len(set(assignment.values())) == len(assignment)


def test_resource_confirmation_uses_strategic_target_indicator_association():
    from agents._gcav4.behaviour import _target_resource_increased

    association = [{"target": {"colour": "green", "shape": "round", "size": "small"},
                    "resource_indicator": "Fuel"}]

    assert _target_resource_increased(("green", "round", "small"), {"fuel": 1}, association)
    assert not _target_resource_increased(("orange", None, "small"), {"Battery": 1}, association)


def test_reassociation_keeps_detector_id_and_moves_target_state_one_to_one():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    old = ("collect", descriptor, 2)
    current = Object(3, (103, 100), 12, .95, None)
    cpu.selected_target = old
    cpu.selected_target_point = (100, 100)
    cpu.selected_target_size = 12
    cpu.target_failures[old] = 2
    cpu.target_progress[old] = {"initial_distance": 80, "last_distance": 50,
        "cumulative_progress": 30.0}
    cpu.action_targets["old-action"] = (old,)
    cpu.visible = [("collect", descriptor, [current], .7)]

    selected = cpu.targets()

    assert selected[0][2].id == current.id
    assert cpu.selected_target == ("collect", descriptor, current.id)
    assert old in cpu.target_progress
    assert ("collect", descriptor, current.id) not in cpu.target_progress
    assert cpu.action_targets["old-action"] == (old,)


def test_predicted_and_merged_mouse_coordinates_stay_in_viewport():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.gameplay import _merge_behaviour
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.viewport = (300, 200)
    predicted = cpu._predict_target(Object(2, (295, 195), 12, .9, None,
        velocity=(100, 100)), 1.0, cpu.viewport)
    merged = _merge_behaviour({}, {"keys": [], "mouse_buttons": ["left"],
        "mouse_position": [1.5, -0.2]}, cpu.viewport)

    assert predicted.point == (299.0, 199.0)
    assert (merged["x"], merged["y"]) == (299, 0)


def test_kalman_update_keeps_state_and_covariance_mathematically_consistent():
    from agents._gcav4.perception import _TrackState

    state = _TrackState(1, np.array([[0.], [0.], [0.], [0.]]),
        np.diag([9., 9., 100., 100.]), 0.0, 0.0, (0., 0.), 10., .9)
    state.predict(1.0)
    state.update((10., 0.), 10., .9, 1.0)

    assert 0 < state.state[0, 0] < 10
    assert np.allclose(state.covariance, state.covariance.T)
    assert np.linalg.eigvalsh(state.covariance).min() >= -1e-8


def test_behaviour_selection_reuses_navigation_for_equivalent_horizons():
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.perception import Object

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._game_info = {"width": 300, "height": 200}
    policy._viewport = (300, 200)
    cpu = policy.behaviour
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"),
        [Object(2, (180, 100), 12, .95, None)], .7)]
    cpu.expected_action_horizon = lambda _step=None: .5
    original = cpu.navigation_decision
    calls = []
    def counted(targets, horizon=None):
        calls.append(horizon)
        return original(targets, horizon)
    cpu.navigation_decision = counted

    policy.behaviour_choice({("keys", ("ArrowRight",)): 1,
        ("keys", ("ArrowUp",)): 2})

    assert calls == [.5]


def test_moving_target_classification_uses_time_normalized_velocity():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    plans = []
    for displacement in ((1., 0.), (25., 0.)):
        target = Object(2, (200, 100), 12, .95, displacement,
            velocity=(30., 0.), velocity_uncertainty=1.)
        plans.append(cpu.navigation_decision((("collect", descriptor, target, .7),))["mode"])

    assert plans == ["reactive", "reactive"]


def test_frontier_ranking_shares_one_shortest_path_traversal(monkeypatch):
    import networkx as nx
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu._add_graph_transition((100, 100), (120, 100), ("ArrowRight",), .2, 1.0)
    calls = []
    original = nx.single_source_dijkstra
    def counted(*args, **kwargs):
        calls.append(args[1])
        return original(*args, **kwargs)
    monkeypatch.setattr(nx, "single_source_dijkstra", counted)

    cpu._frontier_plan(Object(2, (200, 100), 12, .95, None))

    assert calls == [cpu._position_cell(cpu.player.point)]


def test_blocked_confirmed_movement_counts_as_target_failure_from_empty_history():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    target = Object(2, (150, 100), 12, .95, None)
    cpu.visible = [("collect", descriptor, [target], .7)]
    identity = ("collect", descriptor, target.id)
    cpu.now = 1.0
    assert cpu.dispatched(_step("ArrowRight"), ("collect",),
        action_id="blocked-fresh", targets=(('collect', descriptor, target, .7),))
    cpu.pending.confirmed_at = .1
    result = cpu._feedback("completed", "blocked-fresh")

    assert result["movement_status"] == "blocked"
    assert result["outcomes"][0]["outcome"] == "blocked_movement"
    assert cpu.target_failures[identity] == 1


def test_repeated_close_target_no_progress_activates_recovery_from_empty_history():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    descriptor = ("orange", None, "small")
    cpu.environment_displacement = (0., 0.)
    cpu.environment_motion_confidence = 1.
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu._remember_position(cpu.player.point)
    target = Object(2, (112, 100), 12, .95, None)
    identity = ("collect", descriptor, target.id)
    for index in range(2):
        action_id = f"close-no-progress-{index}"
        cpu.now = float(index + 1)
        action_target = Object(target.id, (112 + index * 8, 100), 12, .95, None)
        current_target = Object(target.id, (120 + index * 8, 100), 12, .95, None)
        cpu.visible = [("collect", descriptor, [current_target], .7)]
        assert cpu.dispatched(_step("ArrowRight"), ("collect",), action_id=action_id,
            targets=(("collect", descriptor, action_target, .7),))
        cpu.pending.confirmed_at = cpu.now - .8
        cpu.player = Object(1, (108 + index * 8, 100), 12, .95, (8, 0))
        feedback = cpu._feedback("completed", action_id)
        assert feedback["outcomes"][0]["outcome"] == "reached"

    assert cpu.target_failures[identity] == 2
    plan = cpu.navigation_decision(((cpu.visible[0][0], cpu.visible[0][1],
        cpu.visible[0][2][0], .7),))
    assert plan["mode"] in {"astar", "frontier"}


def test_unrelated_measurement_does_not_clear_target_recovery_state():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    target = Object(2, (150, 100), 12, .95, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.action_targets["unrelated"] = (identity,)
    cpu.target_failures[identity] = 2
    cpu.target_failure_positions[identity] = target.point

    feedback = cpu.apply_measurement_feedback({"request_id": "wrong-resource",
        "reward": .5, "attributed_action_ids": ["unrelated"],
        "shared_action_attribution": True,
        "resource_indicator_changes": {"Nutrients": 1}})

    assert feedback[0]["outcome"] == "objective_measurement_unconfirmed"
    assert cpu.target_failures[identity] == 2
    assert cpu.target_failure_positions[identity] == target.point


def test_nearby_new_detector_id_does_not_inherit_target_identity_state():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    descriptor = ("orange", None, "small")
    cpu.player = Object(1, (100, 100), 12, .95, None)
    previous = ("collect", descriptor, 2)
    cpu.selected_target = previous
    cpu.selected_target_point = (150, 100)
    cpu.selected_target_size = 12
    cpu.target_progress[previous] = {"initial_distance": 50, "last_distance": 20}
    cpu.target_failures[previous] = 2
    cpu.pending_achievement_confirmations[previous] = {"old": {"target_disappeared_near": True}}
    cpu.action_targets["old-action"] = (previous,)
    new_object = Object(3, (151, 100), 12, .95, None)
    cpu.visible = [("collect", descriptor, [new_object], .7)]

    selected = cpu.targets()

    current = ("collect", descriptor, new_object.id)
    assert selected[0][2].id == new_object.id
    assert current not in cpu.target_progress
    assert current not in cpu.target_failures
    assert current not in cpu.pending_achievement_confirmations
    assert cpu.action_targets["old-action"] == (previous,)


def test_future_prediction_uses_filtered_position_while_object_keeps_measured_position():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import _TrackState

    track = _TrackState(7, np.array([[100.], [80.], [10.], [-4.]]),
        np.diag([4., 9., 16., 25.]), 2.0, 2.0, (103., 82.), 12., .9)
    observed = track.as_object((3., 2.), measured_point=(103., 82.))
    predicted = BehaviourController._predict_target(observed, .5, (300, 200))

    assert observed.point == (103., 82.)
    assert observed.predicted_point(.5) == (105., 78.)
    assert predicted.point == (105., 78.)
    assert predicted.forecast_uncertainty(.5) >= 0


def test_graph_rebuild_aggregates_accumulated_node_visit_counts():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.navigation_cell_size = 10.0
    cpu.navigation_graph.add_node((1, 1), position=(14., 14.), observed=True, visits=3)
    cpu.navigation_graph.add_node((2, 2), position=(15., 15.), observed=True, visits=4)
    cpu.movement_lengths.extend((30.0,) * 5)

    cpu._adapt_navigation_resolution((30., 0.))

    cell = cpu._position_cell((14., 14.))
    assert cell == cpu._position_cell((15., 15.))
    assert cpu.navigation_graph.nodes[cell]["visits"] == 7


def test_blocked_movement_is_recorded_as_a_blocked_direction():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.environment_displacement = (0., 0.)
    cpu.environment_motion_confidence = 1.
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (180, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .7)]
    assert cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="blocked-1")
    cpu.pending.confirmed_at = 1.0
    cpu.now = 1.8

    outcome = cpu._feedback("completed", "blocked-1")

    assert outcome["movement_status"] == "blocked"
    assert cpu.direction_status((100, 100), ("ArrowRight",)) == "blocked"
    attempted = tuple(b + d for b, d in zip(cpu.player.point,
        tuple(value * max(8.0, min(cpu.viewport) * .033) for value in (1, 0))))
    assert not cpu.navigation_graph
    assert cpu.blocked_transition_history[-1]["attempted_destination"] == attempted
    assert attempted not in cpu.navigation_positions


def test_blocked_control_does_not_erase_another_validated_control_edge():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu._add_graph_transition((100, 100), (120, 100), ("ArrowRight",), .2, 1.0)
    cpu._add_graph_blocked_transition((100, 100), (120, 100), ("ArrowLeft",),
        .3, 1.1, 5.1)
    source = cpu._position_cell((100, 100))
    destination = cpu._position_cell((120, 100))

    edge = cpu.navigation_graph[source][destination]

    assert edge["traversable"] is True
    assert edge["control_costs"] == {("ArrowRight",): .2}
    assert edge["blocked_controls"] == {("ArrowLeft",)}
    assert cpu.direction_status((100, 100), ("ArrowRight",)) == "traversable"
    assert cpu.direction_status((100, 100), ("ArrowLeft",)) == "blocked"


def test_navigation_edges_follow_current_controls_and_return_when_reaccepted():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    cpu.install(strategy)
    cpu._add_graph_transition((100, 100), (120, 100), ("ArrowRight",), .2, 1.0)
    source, destination = cpu._position_cell((100, 100)), cpu._position_cell((120, 100))
    edge = cpu.navigation_graph[source][destination]
    assert cpu._edge_keys(source, destination) == ("ArrowRight",)
    assert cpu._graph_edge_cost(source, destination, edge) is not None

    removed = _strategy()
    removed["controls"]["movement"] = [row for row in removed["controls"]["movement"]
        if row["key"] != "ArrowRight"]
    cpu.install(removed)
    assert cpu._edge_keys(source, destination) is None
    assert cpu._graph_edge_cost(source, destination, edge) is None
    assert cpu.navigation_graph.has_edge(source, destination)

    cpu.install(strategy)
    assert cpu._edge_keys(source, destination) == ("ArrowRight",)
    assert cpu._graph_edge_cost(source, destination, edge) is not None


def test_successful_transition_clears_matching_blocked_restriction():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu._add_graph_blocked_transition((100, 100), (120, 100), ("ArrowRight",),
        .3, 1.0, 5.0)
    source = cpu._position_cell((100, 100))
    destination = cpu._position_cell((120, 100))
    assert cpu.direction_status((100, 100), ("ArrowRight",)) == "blocked"

    cpu._add_graph_transition((100, 100), (120, 100), ("ArrowRight",), .2, 2.0)
    assert cpu.direction_status((100, 100), ("ArrowRight",)) == "traversable"
    assert cpu.blocked.get((source, ("ArrowRight",)), 0.0) == 0.0
    assert cpu.navigation_graph[source][destination]["blocked_controls"] == set()


def test_graph_rebuild_replays_navigation_transitions_chronologically():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.now = 3.0
    cpu.navigation_cell_size = 10.0
    cpu.movement_transitions.append({"from_position": (100, 100),
        "to_position": (120, 100), "keys": ("ArrowRight",), "cost": .2,
        "at": 1.0})
    cpu.blocked_transition_history.append({"origin": (100, 100),
        "attempted_destination": (120, 100), "keys": ("ArrowRight",),
        "cost": .3, "at": 2.0, "expires": 6.0})
    cpu._rebuild_navigation_graph()
    assert cpu.direction_status((100, 100), ("ArrowRight",)) == "blocked"
    source, destination = cpu._position_cell((100, 100)), cpu._position_cell((120, 100))
    assert cpu._edge_keys(source, destination) is None

    cpu.movement_transitions.append({"from_position": (100, 100),
        "to_position": (120, 100), "keys": ("ArrowRight",), "cost": .2,
        "at": 2.5})
    cpu._rebuild_navigation_graph()
    assert cpu.direction_status((100, 100), ("ArrowRight",)) == "traversable"
    assert cpu._edge_keys(source, destination) == ("ArrowRight",)

    cpu.movement_transitions.pop()
    cpu.now = 7.0
    cpu._rebuild_navigation_graph()
    assert cpu.direction_status((100, 100), ("ArrowRight",)) == "traversable"
    assert cpu._edge_keys(source, destination) == ("ArrowRight",)


def test_graph_rebuild_preserves_observed_state_when_cells_merge():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.navigation_cell_size = 10.0
    cpu.navigation_graph.add_node((1, 1), position=(14., 14.), observed=False, visits=2)
    cpu.navigation_graph.add_node((2, 2), position=(15., 15.), observed=True, visits=3)
    cpu.movement_lengths.extend((30.0,) * 5)
    cpu._adapt_navigation_resolution((30., 0.))
    cell = cpu._position_cell((14., 14.))
    assert cell == cpu._position_cell((15., 15.))
    assert cpu.navigation_graph.nodes[cell]["observed"] is True


def test_active_oscillation_restriction_blocks_route_until_expiration():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu._add_graph_transition((100, 100), (120, 100), ("ArrowRight",), .2, 1.0)
    source, destination = cpu._position_cell((100, 100)), cpu._position_cell((120, 100))
    cpu.oscillating_edges[(source, ("ArrowRight",))] = 5.0
    assert cpu.direction_status((100, 100), ("ArrowRight",)) == "blocked"
    assert cpu._edge_keys(source, destination) is None

    cpu.now = 5.1
    assert cpu.direction_status((100, 100), ("ArrowRight",)) == "traversable"
    assert cpu._edge_keys(source, destination) == ("ArrowRight",)


def test_frontier_direction_uses_nearest_target_geometry():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (50, 50), 12, .95, None)
    # The target's reported center points left, while its occupied region is
    # directly to the right of the player.
    target = Object(2, (10, 50), 12, .95, None, bbox=(60, 40, 40, 20))
    plan = cpu._frontier_plan(target, "collect")
    assert plan["keys"] == ("ArrowRight",)

    avoid = cpu._frontier_plan(target, "avoid")
    assert avoid["keys"] == ("ArrowLeft",)


def test_astar_uses_known_transitions_around_a_blocked_direct_direction():
    from agents._gcav4.behaviour import BehaviourController, Movement
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["controls"]["movement"].append({"key": "ArrowDown", "direction": "down"})
    cpu.install(strategy)
    cpu.viewport = (300, 200)
    cpu.environment_displacement = (0., 0.)
    cpu.environment_motion_confidence = 1.
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (140, 100), 12, .95, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.visible = [(identity[0], identity[1], [target], .7)]
    transitions = [((100, 100), (100, 80), "ArrowUp"),
        ((100, 80), (120, 80), "ArrowRight"),
        ((120, 80), (140, 80), "ArrowRight"),
        ((140, 80), (140, 100), "ArrowDown")]
    for index, (origin, destination, key) in enumerate(transitions):
        displacement = tuple(b - a for a, b in zip(origin, destination))
        cpu._record_transition(Movement(keys=(key,), origin=origin,
            started=float(index), targets=(), confidence=.95,
            last_point=origin, validated_displacement=displacement,
            action_id=f"known-{index}"), destination)
    cpu._record_blocked_transition(Movement(keys=("ArrowRight",),
        origin=(100, 100), started=0.0, targets=(), confidence=.95,
        last_point=(100, 100), action_id="blocked-route"))
    cpu.target_failures[identity] = 2

    navigation = cpu.navigation_decision(((identity[0], identity[1], target, .7),))

    assert navigation["mode"] == "astar"
    assert navigation["keys"] == ("ArrowUp",)
    assert navigation["route"][0] == cpu._position_cell((100, 100))


def test_cpu_ucb_selection_executes_astar_recommended_movement():
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.behaviour import Movement
    from agents._gcav4.perception import Object

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._game_info = {"width": 300, "height": 200}
    policy._viewport = (300, 200)
    cpu = policy.behaviour
    strategy = _strategy()
    strategy["controls"]["movement"].append({"key": "ArrowDown", "direction": "down"})
    cpu.install(strategy)
    cpu.viewport = (300, 200)
    cpu.environment_displacement = (0., 0.)
    cpu.environment_motion_confidence = 1.
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (140, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .7)]
    for index, (origin, destination, key) in enumerate((
            ((100, 100), (100, 80), "ArrowUp"),
            ((100, 80), (120, 80), "ArrowRight"),
            ((120, 80), (140, 80), "ArrowRight"),
            ((140, 80), (140, 100), "ArrowDown"))):
        cpu._record_transition(Movement(keys=(key,), origin=origin,
            started=float(index), targets=(), confidence=.95, last_point=origin,
            validated_displacement=tuple(b - a for a, b in zip(origin, destination)),
            action_id=f"cpu-route-{index}"), destination)
    cpu.blocked[cpu._edge_key((100, 100), ("ArrowRight",))] = 20.0

    route_arm = ("keys", ("ArrowUp",))
    ucb_favoured_arm = ("keys", ("ArrowLeft",))
    selection = policy.behaviour_choice({route_arm: 1.0, ucb_favoured_arm: 10.0})

    assert selection["navigation"]["mode"] == "astar"
    assert selection["navigation"]["keys"] == ("ArrowUp",)
    assert selection["arm"] == route_arm
    assert selection["step"]["keys"] == ["ArrowUp"]


def test_frontier_exploration_selects_unexplored_direction_without_known_route():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.environment_displacement = (0., 0.)
    cpu.environment_motion_confidence = 1.
    cpu.player = Object(1, (100, 100), 12, .95, None)
    from agents._gcav4.behaviour import Movement
    cpu._record_transition(Movement(("ArrowUp",), (100, 120), 0, (), .95,
        (100, 120), validated_displacement=(0, -20)), (100, 100))
    target = Object(2, (180, 100), 12, .95, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.visible = [(identity[0], identity[1], [target], .7)]
    cpu.blocked[cpu._edge_key((100, 100), ("ArrowRight",))] = 20.0

    navigation = cpu.navigation_decision(((identity[0], identity[1], target, .7),))

    assert navigation["mode"] == "frontier"
    assert navigation["keys"] in {("ArrowLeft",), ("ArrowUp",)}
    assert cpu.dispatched(_step(navigation["keys"][0]), ("collect",),
        action_id="frontier-probe")
    assert cpu.frontier_visits == {}
    direction = cpu._expected_direction(navigation["keys"])
    cpu.player = Object(1, (100 + direction[0] * 8, 100 + direction[1] * 8),
        12, .95, (direction[0] * 8, direction[1] * 8))
    cpu.pending.confirmed_at = 0.0
    cpu.now = 1.0
    cpu._feedback("completed", "frontier-probe")
    assert cpu.frontier_visits[(cpu._position_cell((100, 100)), navigation["keys"])] == 1


def test_frontier_transit_does_not_count_as_an_exploration_probe():
    from agents._gcav4.behaviour import BehaviourController, Movement
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (70, 80), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .7)]
    cpu._record_transition(Movement(keys=("ArrowUp",), origin=(100, 100),
        started=0, targets=(), confidence=.95, last_point=(100, 100),
        validated_displacement=(0, -20), action_id="frontier-route"), (100, 80))
    cpu._record_transition(Movement(keys=("ArrowLeft",), origin=(100, 80),
        started=0, targets=(), confidence=.95, last_point=(100, 80),
        validated_displacement=(-8, 0), action_id="frontier-route-2"), (92, 80))
    cpu._record_blocked_transition(Movement(keys=("ArrowLeft",),
        origin=(100, 100), started=0, targets=(), confidence=.95,
        last_point=(100, 100), action_id="direct-blocked"))

    source = cpu._position_cell(cpu.player.point)
    frontier = cpu._position_cell((92, 80))
    cpu.navigation_plan = {"mode": "frontier", "keys": ("ArrowUp",),
        "route": (source, frontier), "frontier": frontier}

    assert cpu.dispatched(_step("ArrowUp"), ("collect",),
        action_id="transit-only")
    assert cpu.frontier_visits == {}


def test_blocked_direct_route_triggers_recovery_even_for_moving_target():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.environment_displacement = (0., 0.)
    cpu.environment_motion_confidence = 1.
    cpu.player = Object(1, (100, 100), 12, .95, None)
    from agents._gcav4.behaviour import Movement
    cpu._record_transition(Movement(("ArrowUp",), (100, 120), 0, (), .95,
        (100, 120), validated_displacement=(0, -20)), (100, 100))
    target = Object(2, (180, 100), 12, .95, (6, 0))
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.blocked[cpu._edge_key((100, 100), ("ArrowRight",))] = 20.0

    navigation = cpu.navigation_decision(((identity[0], identity[1], target, .7),))

    assert navigation["mode"] in {"astar", "frontier"}
    assert navigation["keys"] is not None
    cpu.blocked.clear()
    reactive = cpu.navigation_decision(((identity[0], identity[1], target, .7),))
    assert reactive["mode"] == "reactive"


def test_detector_uses_shape_and_size_as_confidence_modifiers():
    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.rectangle(frame, (40, 40), (58, 58), (0, 133, 255), -1)
    detector = Detector()
    round_match = detector.detect(frame, ("orange", "round", "small"))[0]
    tiny_match = detector.detect(frame, ("orange", "rectangular", "tiny"))[0]
    rectangle_match = detector.detect(frame, ("orange", "rectangular", "small"))[0]
    assert rectangle_match.confidence > round_match.confidence
    assert rectangle_match.confidence > tiny_match.confidence


def test_blarglike_hsv_buckets_separate_target_colours_from_nearby_environment():
    hsv = np.zeros((220, 520, 3), np.uint8)
    hsv[:] = (105, 105, 165)

    def circle(center, radius, colour):
        cv2.circle(hsv, center, radius, colour, -1)

    def rectangle(start, end, colour):
        cv2.rectangle(hsv, start, end, colour, -1)

    circle((55, 65), 12, (174, 110, 220))  # flower pink under Blarglike lighting
    circle((115, 65), 12, (0, 220, 220))  # saturated red
    rectangle((165, 50), (183, 80), (12, 180, 220))  # battery orange
    rectangle((225, 50), (245, 80), (28, 120, 240))  # player yellow
    rectangle((285, 50), (315, 80), (105, 70, 225))  # cool gray stair tile
    cv2.rectangle(hsv, (290, 66), (309, 75), (105, 70, 225), 2)
    rectangle((365, 50), (395, 80), (0, 0, 230))  # neutral white object
    rectangle((445, 50), (470, 85), (105, 100, 170))  # blue-gray wall
    frame = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    pink = Detector().detect(frame, ("pink", "round", "small"))
    red = Detector().detect(frame, ("red", "round", "small"))
    orange = Detector().detect(frame, ("orange", "rectangular", "small"))
    yellow = Detector().detect(frame, ("yellow", "rectangular", "small"))
    gray = Detector().detect(frame, ("gray", "rectangular", "small"))
    white = Detector().detect(frame, ("white", "rectangular", "small"))

    assert len(pink) == 1 and abs(pink[0].point[0] - 55) < 5
    assert len(red) == 1 and abs(red[0].point[0] - 115) < 5
    assert len(orange) == 1 and abs(orange[0].point[0] - 174) < 5
    assert len(yellow) == 1 and abs(yellow[0].point[0] - 235) < 5
    assert len(gray) == 1 and abs(gray[0].point[0] - 300) < 8
    assert sorted(round(item.point[0]) for item in white) == [300, 380]


def test_detector_suppresses_white_hud_fragments_and_finds_light_stairs():
    hsv = np.zeros((500, 900, 3), np.uint8)
    hsv[:] = (105, 105, 165)  # blue-gray environment
    # Small neutral-white HUD glyphs create many colour components in gameplay.
    for x in (70, 100, 135, 175, 220, 275):
        cv2.putText(hsv, "1", (x, 36), cv2.FONT_HERSHEY_SIMPLEX,
            .55, (0, 0, 235), 1, cv2.LINE_8)
    # The stairs are light cool-gray pixel art with a broad, irregular silhouette.
    cv2.rectangle(hsv, (410, 320), (448, 357), (105, 70, 225), 3)
    cv2.line(hsv, (416, 350), (442, 350), (105, 70, 225), 3)
    cv2.line(hsv, (416, 342), (436, 342), (105, 70, 225), 3)
    cv2.line(hsv, (416, 334), (430, 334), (105, 70, 225), 3)
    frame = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    stairs = Detector().detect(frame, ("white", "rectangular", "small"))
    assert len(stairs) == 1
    assert abs(stairs[0].point[0] - 429) < 8
    assert abs(stairs[0].point[1] - 338) < 8


def test_detector_reuses_target_identity_after_brief_detection_loss():
    detector = Detector()

    def frame(point=None):
        image = np.zeros((200, 300, 3), np.uint8)
        if point is not None:
            cv2.circle(image, point, 9, (180, 90, 210), -1)
        return image

    initial = detector.detect(frame((80, 70)), ("pink", "round", "small"))[0]
    assert detector.detect(frame(), ("pink", "round", "small")) == []
    reacquired = detector.detect(frame((85, 72)), ("pink", "round", "small"))[0]
    assert reacquired.id == initial.id
    assert reacquired.displacement is not None
    assert abs(reacquired.displacement[0] - 5) < 2


def test_detector_keeps_neighbouring_same_colour_sprites_as_distinct_objects():
    hsv = np.zeros((180, 260, 3), np.uint8)
    for x in (90, 124):
        cv2.circle(hsv, (x, 90), 11, (174, 110, 220), -1)
    frame = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    detected = Detector().detect(frame, ("pink", "round", "small"))
    assert len(detected) == 2
    assert sorted(round(obj.point[0]) for obj in detected) == [90, 124]


def test_detector_merges_fragmented_pixel_art_and_keeps_irregular_flower_targets():
    frame = np.zeros((200, 300, 3), np.uint8)
    pink = (120, 90, 210)
    orange = (0, 133, 255)
    white = (230, 230, 230)
    # Four separated petals form one irregular flower silhouette.
    for point in ((75, 70), (86, 70), (80, 64), (80, 76)):
        cv2.rectangle(frame, (point[0] - 3, point[1] - 3),
            (point[0] + 3, point[1] + 3), pink, -1)
    # A broken battery outline should close into a single component.
    cv2.rectangle(frame, (145, 55), (160, 88), orange, 3)
    frame[69:72, 144:148] = 0
    # Pixel stair outline and steps are irregular but remain one target.
    cv2.rectangle(frame, (220, 120), (247, 147), white, 2)
    cv2.line(frame, (225, 140), (240, 140), white, 2)
    cv2.line(frame, (225, 135), (236, 135), white, 2)
    cv2.line(frame, (225, 130), (232, 130), white, 2)

    assert len(Detector().detect(frame, ("pink", "round", "small"))) == 1
    assert len(Detector().detect(frame, ("orange", "rectangular", "small"))) == 1
    assert len(Detector().detect(frame, ("white", "rectangular", "small"))) == 1


def test_detector_groups_nearby_colour_fragments_for_rotated_elongated_object():
    mask = np.zeros((100, 110), np.uint8)
    cv2.rectangle(mask, (20, 20), (41, 32), 255, -1)
    cv2.rectangle(mask, (44, 35), (75, 69), 255, -1)
    cv2.rectangle(mask, (78, 54), (87, 75), 255, -1)
    count, labels, stats, centres = cv2.connectedComponentsWithStats(mask)
    components = (7, count, labels, stats, centres, mask, {})

    rows = Detector()._filter_component_sets(((components, 0, 0),),
        ("green", "elongated", "small"), 1000, 1000, 18)

    assert len(rows) == 1
    point, _diameter, _area, _confidence, bbox = rows[0]
    assert bbox == (20, 20, 68, 56)
    assert point == pytest.approx((57.0, 48.0), abs=5.0)


def test_fragment_grouping_keeps_individually_undersized_components():
    mask = np.zeros((1000, 1000), np.uint8)
    for x in (100, 109, 118, 127, 136):
        cv2.rectangle(mask, (x, 200), (x + 5, 205), 255, -1)
    count, labels, stats, centres = cv2.connectedComponentsWithStats(mask)
    components = (7, count, labels, stats, centres, mask, {})

    rows = Detector()._filter_component_sets(((components, 0, 0),),
        ("green", "elongated", "medium"), 1000, 1000, 18)

    assert len(rows) == 1
    assert rows[0][4] == (100, 200, 42, 6)


def test_detector_groups_fragmented_round_object_when_combined_match_is_stronger():
    def frame(x_offset=0):
        image = np.zeros((200, 300, 3), np.uint8)
        # Four separated round fragments form one larger, approximately round
        # pickup. Each fragment is too small for the strategic medium descriptor.
        for point in ((150, 88), (150, 112), (138, 100), (162, 100)):
            cv2.circle(image, (point[0] + x_offset, point[1]), 4,
                (0, 255, 0), -1)
        return image

    detector = Detector()
    descriptor = ("green", "round", "medium")
    first = detector.detect(frame(), descriptor, now=1.0,
        observation_id="round-fragments-1", incremental=False)

    assert len(first) == 1
    assert first[0].bbox == (134, 84, 33, 33)
    component_id = first[0].component_id
    record = detector.component_memory[component_id]
    assert record["component_kind"] == "group"
    assert len(record["group_member_component_ids"]) == 4

    moved = detector.detect(frame(2), descriptor, now=1.1,
        observation_id="round-fragments-2", incremental=False)
    assert len(moved) == 1
    assert moved[0].component_id == component_id
    assert detector.component_memory[component_id]["bbox"] == moved[0].bbox


def test_red_round_descriptor_uses_combined_fragment_extent_and_keeps_neighbours_separate():
    frame = np.zeros((240, 360, 3), np.uint8)
    for x in (80, 190):
        cv2.rectangle(frame, (x, 80), (x + 35, 95), (0, 0, 255), -1)
        cv2.rectangle(frame, (x, 115), (x + 35, 130), (0, 0, 255), -1)

    detected = Detector().detect(frame, ("red", "round", "small"),
        now=1.0, observation_id="red-paired-fragments", incremental=False)

    assert len(detected) == 2
    assert {row.bbox for row in detected} == {
        (80, 80, 36, 51), (190, 80, 36, 51)}

    reduced = cv2.resize(frame, (144, 96), interpolation=cv2.INTER_AREA)
    reduced_detected = Detector().detect(reduced,
        ("red", "round", "small"), now=1.0,
        observation_id="red-paired-fragments-reduced",
        coordinate_scale=(2.5, 2.5), incremental=False)
    assert len(reduced_detected) == len(detected)
    assert [row.bbox[:2] for row in reduced_detected] == \
        [row.bbox[:2] for row in detected]
    for full_row, reduced_row in zip(detected, reduced_detected):
        assert reduced_row.bbox[2:] == pytest.approx(full_row.bbox[2:], abs=3)


def test_two_partial_round_fragments_form_one_object():
    frame = np.zeros((200, 300, 3), np.uint8)
    mask = np.zeros(frame.shape[:2], np.uint8)
    cv2.circle(mask, (100, 100), 11, 255, -1)
    mask[:, 99:102] = 0
    frame[mask > 0] = (0, 255, 0)

    detector = Detector()
    detected = detector.detect(frame, ("green", "round", "medium"),
        now=1.0, observation_id="two-round-fragments", incremental=False)

    assert len(detected) == 1
    assert detected[0].bbox == (89, 90, 23, 21)
    assert detector.component_memory[detected[0].component_id][
        "component_kind"] == "group"


def test_group_evaluation_runs_when_registered_individuals_meet_size():
    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(frame, (50, 50), 6, (0, 255, 0), -1)
    cv2.circle(frame, (62, 62), 6, (0, 255, 0), -1)
    detector = Detector()
    calls = []
    original = detector._filter_component_sets

    def record_group_evaluation(*args, **kwargs):
        if args[1] == ("green", "round", "small"):
            calls.append(args[1])
        return original(*args, **kwargs)

    detector._filter_component_sets = record_group_evaluation
    detected = detector.detect(frame, ("green", "round", "small"),
        now=1.0, observation_id="individual-size-satisfied", incremental=False)

    assert len(detected) == 2
    assert calls == [("green", "round", "small")]


def test_group_identity_is_shared_across_descriptor_updates():
    detector = Detector()
    first, _ = detector._component_group_id_for(
        ("green", "elongated", "small"), 21, (20, 30, 45, 12),
        area=220, shape_features=(.7, 4, .4), member_ids=(100, 101),
        now=1.0, observation_id="group-1", visual_fingerprint=b"first")
    second, record = detector._component_group_id_for(
        ("green", "elongated", "medium"), 32, (21, 30, 45, 12),
        area=220, shape_features=(.7, 4, .4), member_ids=(100, 101),
        now=1.1, observation_id="group-2", visual_fingerprint=b"second")

    assert second == first
    assert ("green", "elongated", "small") in record["descriptors"]
    assert ("green", "elongated", "medium") in record["descriptors"]


def test_motion_component_discovery_reuses_registered_colours(monkeypatch):
    detector = Detector()
    frame = np.zeros((720, 1280, 3), np.uint8)
    cv2.circle(frame, (150, 150), 12, (0, 255, 0), -1)
    cv2.circle(frame, (350, 150), 12, (0, 0, 255), -1)
    detector.detect(frame, ("green", None, None), now=1.0,
        observation_id="registry-reuse")
    calls = []
    original = detector._connected_colour_components

    def count_calls(hsv, colour, **kwargs):
        calls.append(colour)
        return original(hsv, colour, **kwargs)

    monkeypatch.setattr(detector, "_connected_colour_components", count_calls)
    observed = detector.observe_components(frame, now=1.0,
        observation_id="registry-reuse", colours=("green", "red"))

    assert "green" not in calls
    assert calls.count("red") == 1
    assert {row.detector_provenance[0] for row in observed} == {"green", "red"}


def test_motion_displacement_bounds_scale_with_resolution_and_observation_gap():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    sample = Object(1, (10, 10), 20, .9, (60, 0),
        displacement_start_at=1.0, displacement_end_at=1.4)
    minimum, maximum = cpu._motion_displacement_bounds(sample, (900, 1600, 3))

    assert minimum == pytest.approx(2.125)
    assert maximum == pytest.approx(112.5)
    low_minimum, low_maximum = cpu._motion_displacement_bounds(sample,
        (360, 640, 3))
    assert low_minimum == pytest.approx(.85)
    assert low_maximum == pytest.approx(45.0)


def test_shared_movement_eligibility_uses_source_frame_dimensions():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    moving = Object(1, (100, 100), 20, .9, (50, 0),
        displacement_start_at=1.0, displacement_end_at=1.2)

    assert cpu._eligible_movement_observation([moving], ("ArrowRight",),
        (1.0, 1.2), frame_shape=(900, 1600, 3)) is True
    assert cpu._eligible_movement_observation([moving], ("ArrowRight",),
        (1.0, 1.2)) is False


def test_accepted_descriptor_confidence_uses_same_downstream_floor():
    from agents._gcav4.perception import DESCRIPTOR_CONFIDENCE_MIN, Detector

    accepted = Detector._evaluate_descriptor_geometry(
        ("green", None, None), (0, 0, 20, 20), (200, 200), (),
        size_fit=.28, colour_fit=1.0)

    assert accepted["confidence"] == pytest.approx(.64)
    assert accepted["accepted"] is True
    assert accepted["confidence"] >= DESCRIPTOR_CONFIDENCE_MIN


def test_player_descriptor_update_preserves_component_motion_votes():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    first = _strategy()
    cpu.install(first)
    cpu.motion_id = 700
    cpu.motion_votes[700] = (2.0, frozenset({(1, 0), (0, 1)}))
    cpu.action_intervals["confirmed"] = (1.0, 1.2)
    updated = _strategy(colour="cyan")
    cpu.install(updated)

    assert cpu.motion_id == 700
    assert cpu.motion_votes[700][0] == pytest.approx(2.0)
    assert cpu.action_intervals["confirmed"] == (1.0, 1.2)


def test_motion_vote_is_added_once_per_observation():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.now = 1.2
    cpu.observation_id = "motion-2"
    candidate = Object(44, (105.0, 100.0), 20.0, .9,
        displacement=(5.0, 0.0), bbox=(95, 90, 20, 20),
        displacement_start_at=1.0, displacement_end_at=1.2,
        component_id=44)
    frame = np.zeros((200, 300, 3), np.uint8)
    kwargs = dict(hsv=np.zeros((200, 300, 3), np.uint8),
        component_cache={}, template_mask_cache={}, template_gray_cache={},
        appearance_cache={}, colours=("green",), shared_candidates=[candidate])
    cpu._motion_player_for_observation(frame, ["ArrowRight"], (1.0, 1.2), **kwargs)
    first = cpu.motion_votes[44][0]
    cpu._motion_player_for_observation(frame, ["ArrowRight"], (1.0, 1.2), **kwargs)

    assert first == pytest.approx(1.0)
    assert cpu.motion_votes[44][0] == pytest.approx(first)


def test_motion_discovery_advances_after_three_confirmed_unresolved_observations():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.motion_votes[44] = (1.25, frozenset({(1, 0)}))
    for index in range(3):
        cpu.now = 1.0 + index * .1
        cpu.observation_id = f"stage-{index}"
        frame = np.zeros((120, 160, 3), np.uint8)
        kwargs = dict(hsv=np.zeros_like(frame), component_cache={},
            template_mask_cache={}, template_gray_cache={}, appearance_cache={},
            colours=("yellow",), shared_candidates=[Object(100 + index,
                (40.0 + index * 3, 50.0), 12.0, .8, (3.0, 0.0),
                bbox=(34 + index * 3, 44, 12, 12), component_id=100 + index,
                displacement_start_at=cpu.now - .1,
                displacement_end_at=cpu.now)], discovery_stage=1)
        cpu._motion_player_for_observation(frame, ["ArrowRight"],
            (cpu.now - .1, cpu.now), **kwargs)
        if index == 0:
            cpu._motion_player_for_observation(frame, ["ArrowRight"],
                (cpu.now - .1, cpu.now), **kwargs)
            assert cpu.motion_stage_failure_count == 1

    assert cpu.motion_discovery_stage == 2
    assert cpu.motion_stage_failure_count == 0
    assert cpu.motion_votes[44][0] == pytest.approx(1.25 * .87 ** 3)
    assert cpu.motion_votes[44][1] == frozenset({(1, 0)})


def test_motion_stage_candidate_population_is_cumulative_and_deduplicated():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu._localization_diagnostics_enabled = True
    cpu.observation_id, cpu.now = "cumulative-motion", 2.0
    frame = np.zeros((120, 160, 3), np.uint8)
    shared = Object(1, (20, 20), 10, .5, None, component_id=101)
    yellow = Object(2, (40, 20), 10, .5, (5, 0),
        displacement_start_at=1.9, displacement_end_at=2.0,
        component_id=102)
    red = Object(3, (60, 20), 10, .5, (5, 0),
        displacement_start_at=1.9, displacement_end_at=2.0,
        component_id=103)
    blue = Object(4, (80, 20), 10, .5, (5, 0),
        displacement_start_at=1.9, displacement_end_at=2.0,
        component_id=104)
    def components_for_colours(_frame, *, track=True, component_ids=None, **kwargs):
        by_colour = {"yellow": yellow, "red": red, "blue": blue}
        rows = tuple(by_colour[colour] for colour in kwargs["colours"]
            if colour in by_colour)
        if track:
            allowed = set(component_ids or ())
            return tuple(row for row in rows if row.component_id in allowed)
        return rows
    cpu.detector.observe_components = components_for_colours
    cpu._motion_player_for_observation(frame, ("ArrowRight",), (1.9, 2.0),
        hsv=np.zeros_like(frame), component_cache={}, template_mask_cache={},
        template_gray_cache={}, appearance_cache={}, colours=("yellow",),
        shared_candidates=(shared,), discovery_stage=4,
        registered_colours=("red",))

    assert {key.removeprefix("motion:")
        for key in cpu._localization_candidate_details} == {
            "101", "102", "103", "104"}


def test_registry_distinguishes_screen_and_camera_relative_stationarity():
    detector = Detector()
    detector.camera_displacement = (5.0, 0.0)
    first = detector._register_physical_component("green", (20, 30, 10, 10),
        area=80, now=1.0, observation_id="static-1")
    component_id = first["component_id"]
    detector._component_ids_by_frame_bbox = {}
    detector._component_boxes_by_frame_id = {}
    second = detector._register_physical_component("green", (25, 30, 10, 10),
        area=80, now=1.1, observation_id="static-2")

    assert second["component_id"] == component_id
    assert second["screen_stationary"] is False
    assert second["camera_relative_stationary"] is True


def test_environment_region_split_assigns_previous_identity_to_one_group():
    detector = Detector()
    detector.environment_regions = {77: {"region_id": 77, "colour": "green",
        "stationarity": "screen", "component_ids": (1, 2, 3, 4),
        "bbox": (0, 30, 40, 6), "last_seen_observation": 1.0}}
    detector._environment_component_snapshots = {"green": {
        1: ((0, 30, 10, 6), "screen", (0.0, 0.0)),
        2: ((10, 30, 10, 6), "screen", (0.0, 0.0)),
        3: ((20, 30, 10, 6), "screen", (0.0, 0.0)),
        4: ((30, 30, 10, 6), "screen", (0.0, 0.0))}}
    for component_id, x in ((1, 0), (2, 10), (3, 100), (4, 110)):
        detector.component_memory[component_id] = {"component_id": component_id,
            "colour": "green", "component_kind": "colour",
            "bbox": (x, 30, 10, 6), "pixel_area": 60,
            "screen_stationary": True, "camera_relative_stationary": False,
            "component_observation_id": "split", "registered_displacement": (0, 0)}

    detector._refresh_environment_regions("green", 1.1, "split")
    regions = [region for region in detector.environment_regions.values()
        if region["colour"] == "green"]

    assert len(regions) == 2
    assert sum(region["region_id"] == 77 for region in regions) == 1
    assert len({region["region_id"] for region in regions}) == 2


def test_environment_region_merge_retires_superseded_identity():
    detector = Detector()
    detector.environment_regions = {
        21: {"region_id": 21, "colour": "green", "stationarity": "screen",
            "component_ids": (1, 2), "bbox": (0, 30, 20, 6),
            "last_seen_observation": 1.0},
        22: {"region_id": 22, "colour": "green", "stationarity": "screen",
            "component_ids": (3, 4), "bbox": (100, 30, 20, 6),
            "last_seen_observation": 1.0}}
    detector._environment_component_snapshots = {"green": {
        1: ((0, 30, 10, 6), "screen", (0.0, 0.0)),
        2: ((10, 30, 10, 6), "screen", (0.0, 0.0)),
        3: ((100, 30, 10, 6), "screen", (0.0, 0.0)),
        4: ((110, 30, 10, 6), "screen", (0.0, 0.0))}}
    for component_id, x in ((1, 0), (2, 10), (3, 20), (4, 30)):
        detector.component_memory[component_id] = {"component_id": component_id,
            "colour": "green", "component_kind": "colour",
            "bbox": (x, 30, 10, 6), "pixel_area": 60,
            "screen_stationary": True, "camera_relative_stationary": False,
            "component_observation_id": "merge", "registered_displacement": (0, 0)}

    detector._refresh_environment_regions("green", 1.1, "merge")
    regions = [region for region in detector.environment_regions.values()
        if region["colour"] == "green"]

    assert len(regions) == 1
    assert set(regions[0]["component_ids"]) == {1, 2, 3, 4}
    assert regions[0]["region_id"] in {21, 22}


def test_environment_region_identity_is_not_reused_across_stationarity_classes():
    detector = Detector()
    detector.environment_regions = {31: {"region_id": 31, "colour": "green",
        "stationarity": "screen", "component_ids": (1, 2),
        "bbox": (0, 30, 20, 6), "last_seen_observation": 1.0}}
    detector._environment_component_snapshots = {"green": {
        1: ((0, 30, 10, 6), "screen", (0.0, 0.0)),
        2: ((10, 30, 10, 6), "screen", (0.0, 0.0))}}
    for component_id, x in ((1, 0), (2, 10)):
        detector.component_memory[component_id] = {"component_id": component_id,
            "colour": "green", "component_kind": "colour",
            "bbox": (x, 30, 10, 6), "pixel_area": 60,
            "screen_stationary": False, "camera_relative_stationary": True,
            "component_observation_id": "camera", "registered_displacement": (0, 0)}

    detector._refresh_environment_regions("green", 1.1, "camera")
    regions = [region for region in detector.environment_regions.values()
        if region["colour"] == "green"]

    assert len(regions) == 1
    assert regions[0]["stationarity"] == "camera"
    assert regions[0]["region_id"] != 31


def test_physical_batch_assignment_resolves_competing_ids_one_to_one():
    detector = Detector()
    first = detector._register_physical_component("green", (0, 20, 20, 20),
        area=300, now=1.0, observation_id="before")
    second = detector._register_physical_component("green", (32, 20, 20, 20),
        area=300, now=1.0, observation_id="before")
    detector._component_ids_by_frame_bbox = {}
    detector._component_boxes_by_frame_id = {}

    assigned = detector._associate_physical_component_batch([
        ("green", (15, 20, 20, 20), 300, "colour"),
        ("green", (-8, 20, 20, 20), 300, "colour")],
        now=1.1, observation_id="after")

    assert assigned == [second["component_id"], first["component_id"]]
    assert len(set(assigned)) == 2


def test_component_prediction_radius_is_cached_once_per_colour_bucket_observation():
    import copy
    from agents._gcav4.perception import _TrackState

    detector = Detector()
    record = detector._register_physical_component("green", (20, 20, 12, 12),
        area=100, now=1.0, observation_id="radius-o1")
    state = _TrackState(record["component_id"],
        np.asarray((26.0, 26.0, 10.0, 0.0), dtype=float).reshape(4, 1),
        np.eye(4), 1.0, 1.0, (26.0, 26.0), 12.0, .9, (20, 20, 12, 12))
    record["tracking_state"] = state
    detector._component_memory_match_cache = {}

    detector._nearby_component_memory("green", (30, 20, 12, 12), now=1.2,
        observation_id="radius-o2")
    cached = dict(detector._component_prediction_radius_cache)
    initial_key = next(iter(cached))
    assert initial_key == ("green", initial_key[1], ("id", "radius-o2"))
    assert isinstance(initial_key[1], int)
    assert len(initial_key) == 3
    state.state[2, 0] = 1000.0
    detector._nearby_component_memory("green", (31, 20, 12, 12), now=1.2,
        observation_id="radius-o2")

    assert len(detector._component_prediction_radius_cache) == 1
    assert detector._component_prediction_radius_cache == cached
    detector._nearby_component_memory("green", (32, 20, 12, 12), now=1.3,
        observation_id="radius-o3")
    assert next(iter(detector._component_prediction_radius_cache)) == (
        "green", initial_key[1], ("id", "radius-o3"))

    detector._component_memory_match_cache = {}
    detector._nearby_component_memory("green", (32, 20, 12, 12), now=1.3,
        observation_id="radius-o3")
    rebuilt_key = next(iter(detector._component_prediction_radius_cache))
    assert rebuilt_key[0] == "green"
    assert rebuilt_key[1] > initial_key[1]
    assert len(detector._component_prediction_radius_cache) == 1

    copied = copy.deepcopy(detector)
    assert copied._next_component_spatial_bucket_id == \
        detector._next_component_spatial_bucket_id


def test_source_frame_fingerprint_is_cached_per_observation_and_representation(monkeypatch):
    import agents._gcav4.perception as perception

    detector = Detector()
    frame = np.zeros((30, 40, 3), np.uint8)
    calls = 0
    original = perception.hashlib.blake2b

    def count_hash(*args, **kwargs):
        nonlocal calls
        calls += 1
        return original(*args, **kwargs)

    monkeypatch.setattr(perception.hashlib, "blake2b", count_hash)
    context = detector._prepare_incremental_frame(frame, 1.0, "o1")
    source = detector._source_frame_fingerprint(frame, context,
        representation="source")
    assert detector._source_frame_fingerprint(frame, context,
        representation="source") == source
    detector._source_frame_fingerprint(frame, context, representation="resized")
    assert calls == 2
    next_context = detector._prepare_incremental_frame(frame, 1.1, "o2")
    detector._source_frame_fingerprint(frame, next_context,
        representation="source")
    assert calls == 3


def test_frame_context_ids_validate_pixels_and_scope_fingerprint_cache(monkeypatch):
    import agents._gcav4.perception as perception

    detector = Detector()
    frame = np.zeros((24, 32, 3), np.uint8)
    first_context = detector._prepare_incremental_frame(frame, 1.0, "same-id")
    same_context = detector._prepare_incremental_frame(frame.copy(), 1.0,
        "same-id")
    first_id = first_context["frame_context_id"]
    assert same_context["frame_context_id"] == first_id
    first_fingerprint = detector._source_frame_fingerprint(frame, first_context,
        representation="source")
    assert detector._source_frame_fingerprint(frame.copy(), same_context,
        representation="source") == first_fingerprint

    frame[8:16, 10:22] = 255
    changed_context = detector._prepare_incremental_frame(frame, 1.0, "same-id")
    assert changed_context["frame_context_id"] > first_id
    changed_fingerprint = detector._source_frame_fingerprint(frame,
        changed_context, representation="source")
    assert changed_fingerprint != first_fingerprint
    assert detector._source_frame_fingerprint(frame, changed_context,
        representation="resized") == changed_fingerprint
    assert len(detector._source_frame_fingerprint_cache) == 3


def test_descriptor_view_refreshes_physical_object_when_same_observation_pixels_change():
    detector = Detector()
    frame = np.zeros((180, 260, 3), np.uint8)
    cv2.circle(frame, (100, 90), 9, (0, 140, 255), -1)
    descriptor = ("orange", "round", "small")
    first = detector.detect(frame, descriptor, now=1.0,
        observation_id="mutated-frame")
    assert len(first) == 1
    first_context_id = detector.component_memory[
        first[0].component_id]["physical_frame_context_id"]

    frame[:] = 0
    cv2.circle(frame, (103, 90), 9, (0, 140, 255), -1)
    second = detector.detect(frame, descriptor, now=1.0,
        observation_id="mutated-frame")

    assert len(second) == 1
    assert second[0].component_id == first[0].component_id
    assert second[0].bbox != first[0].bbox
    assert second[0].point[0] > first[0].point[0]
    assert second[0].displacement is None
    record = detector.component_memory[second[0].component_id]
    assert record["physical_frame_context_id"] > first_context_id
    assert record["tracking_state"].last_observed_point == second[0].point

    frame[:] = 0
    cv2.circle(frame, (108, 90), 9, (0, 140, 255), -1)
    third = detector.detect(frame, descriptor, now=1.1,
        observation_id="next-observation")
    assert third[0].component_id == first[0].component_id
    assert third[0].displacement == pytest.approx((5.0, 0.0), abs=1.0)


def test_gray_foreground_background_discrimination_is_cached_per_frame_context(
        monkeypatch):
    detector = Detector()
    calls = []
    original = detector._neutral_gray_foreground_mask

    def counted(hsv, mask, **kwargs):
        calls.append(tuple(hsv.shape[:2]))
        return original(hsv, mask, **kwargs)

    monkeypatch.setattr(detector, "_neutral_gray_foreground_mask", counted)
    first_frame = np.full((180, 260, 3), (52, 45, 42), np.uint8)
    second_frame = first_frame.copy()
    cv2.circle(second_frame, (140, 90), 14, (175, 168, 151), -1)
    descriptor = ("gray", "round", "small")
    detector.detect(first_frame, descriptor, now=1.0,
        observation_id="gray-context-1")
    result = detector.detect(second_frame, descriptor, now=1.1,
        observation_id="gray-context-2")

    assert len(result) == 1
    assert calls == [(180, 260), (180, 260)]


def test_gray_source_classification_is_shared_by_reduced_extraction(monkeypatch):
    detector = Detector()
    frame = np.full((400, 800, 3), (45, 45, 45), dtype=np.uint8)
    cv2.circle(frame, (300, 180), 20, (125, 125, 125), -1)
    original = Detector._neutral_gray_foreground_mask
    calls = []

    def counted(hsv, mask, **kwargs):
        calls.append(hsv.shape[:2])
        return original(hsv, mask, **kwargs)

    monkeypatch.setattr(Detector, "_neutral_gray_foreground_mask",
        staticmethod(counted))
    detector.observe_components(frame, now=1.0, observation_id="gray-source",
        colours=("gray",), max_width=640)
    context = next(iter(detector._incremental_frame_streams.values()))["context"]
    source_mask = context["foreground_masks"][(
        context["frame_context_id"], 800, 400)]
    reduced_mask = detector._gray_mask_for_resolution(context, source_mask,
        640, 320)
    assert calls == [(400, 800)]
    assert np.array_equal(reduced_mask, cv2.resize(source_mask, (640, 320),
        interpolation=cv2.INTER_NEAREST))


def test_incremental_context_keeps_only_previous_context_id_and_mask_cache():
    detector = Detector()
    first = np.zeros((32, 48, 3), np.uint8)
    second = first.copy()
    third = second.copy()
    first_context = detector._prepare_incremental_frame(first, 1.0, "ctx-1")
    first_context["foreground_masks"] = {(1, 48, 32): np.ones((32, 48),
        np.uint8)}
    second_context = detector._prepare_incremental_frame(second, 1.1, "ctx-2")
    third_context = detector._prepare_incremental_frame(third, 1.2, "ctx-3")

    assert "previous_frame_context" not in second_context
    assert "previous_frame_context" not in third_context
    assert second_context["previous_frame_context_id"] == \
        first_context["frame_context_id"]
    assert third_context["previous_frame_context_id"] == \
        second_context["frame_context_id"]
    assert second_context["previous_foreground_masks"] is \
        first_context["foreground_masks"]


def test_incremental_view_metadata_does_not_retain_frame_context_objects():
    detector = Detector()
    frame = np.zeros((80, 120, 3), np.uint8)
    cv2.circle(frame, (40, 40), 8, (0, 255, 0), -1)
    detector.detect(frame, ("green", "round", "small"), now=1.0,
        observation_id="metadata-context-1")
    changed = frame.copy()
    cv2.circle(changed, (80, 40), 8, (0, 255, 0), -1)
    detector.detect(changed, ("green", "round", "small"), now=1.1,
        observation_id="metadata-context-2")

    assert detector._incremental_view_metadata
    assert all("frame_context" not in entry for entry in
        detector._incremental_view_metadata.values())
    assert all(isinstance(entry.get("frame_context_id"), int) for entry in
        detector._incremental_view_metadata.values())


def test_gray_delta_reuses_previous_mask_cache_without_recomputing_current_mask(
        monkeypatch):
    detector = Detector()
    previous = np.full((40, 60, 3), (50, 45, 40), np.uint8)
    current = previous.copy()
    cv2.circle(current, (30, 20), 5, (180, 175, 160), -1)
    previous_context = detector._prepare_incremental_frame(previous, 1.0, "gray-1")
    previous_hsv = cv2.cvtColor(previous, cv2.COLOR_BGR2HSV)
    previous_mask = detector._gray_foreground_mask(previous_context, previous_hsv)
    current_context = detector._prepare_incremental_frame(current, 1.1, "gray-2")
    assert current_context["previous_foreground_masks"][
        (previous_context["frame_context_id"], 60, 40)] is previous_mask

    ordinary_colour_calls = []
    original_colour_mask = Detector._colour_mask
    original_gray_mask = detector._gray_foreground_mask
    gray_calls = []

    def colour_mask(hsv, colour):
        ordinary_colour_calls.append(colour)
        return original_colour_mask(hsv, colour)

    def gray_mask(context, hsv):
        gray_calls.append(context["frame_context_id"])
        return original_gray_mask(context, hsv)

    monkeypatch.setattr(Detector, "_colour_mask", staticmethod(colour_mask))
    monkeypatch.setattr(detector, "_gray_foreground_mask", gray_mask)
    delta, fallback = detector._incremental_colour_delta_regions(
        cv2.cvtColor(current, cv2.COLOR_BGR2HSV), current_context, "gray")

    assert fallback is None
    assert ordinary_colour_calls == ["gray"]
    assert gray_calls == [current_context["frame_context_id"]]


def test_gray_delta_populates_missing_previous_context_mask_cache(monkeypatch):
    detector = Detector()
    previous = np.full((40, 60, 3), (52, 45, 42), np.uint8)
    current = previous.copy()
    cv2.rectangle(current, (25, 15), (35, 25), (190, 184, 170), -1)
    previous_context = detector._prepare_incremental_frame(previous, 1.0,
        "gray-cache-previous")
    current_context = detector._prepare_incremental_frame(current, 1.1,
        "gray-cache-current")
    previous_key = (previous_context["frame_context_id"], 60, 40)
    assert previous_key not in current_context["previous_foreground_masks"]
    calls = []
    original = detector._neutral_gray_foreground_mask

    def counted(hsv, mask, **kwargs):
        calls.append(tuple(hsv.shape[:2]))
        return original(hsv, mask, **kwargs)

    monkeypatch.setattr(detector, "_neutral_gray_foreground_mask", counted)
    detector._incremental_colour_delta_regions(
        cv2.cvtColor(current, cv2.COLOR_BGR2HSV), current_context, "gray")

    assert previous_key in current_context["previous_foreground_masks"]
    assert calls == [(40, 60), (40, 60)]


def test_fallback_descriptor_view_preserves_same_observation_authoritative_state(
        monkeypatch):
    detector = Detector()
    frame = np.zeros((180, 260, 3), np.uint8)
    cv2.circle(frame, (90, 80), 10, (0, 255, 0), -1)
    first = detector.detect(frame, ("green", "round", "small"), now=1.0,
        observation_id="fallback-same-frame")
    assert len(first) == 1
    record = detector.component_memory[first[0].component_id]
    authoritative = record["physical_object"]
    tracking_state = record["tracking_state"]
    age = tracking_state.age

    monkeypatch.setattr(detector, "_registered_descriptor_view",
        lambda *_args, **_kwargs: None)
    monkeypatch.setattr(detector, "_reuse_registered_tracking",
        lambda *_args, **_kwargs: {})
    second = detector.detect(frame, ("green", None, None), now=1.0,
        observation_id="fallback-same-frame")

    assert len(second) == 1
    assert record["physical_object"] is authoritative
    assert record["tracking_state"] is tracking_state
    assert tracking_state.age == age
    assert second[0].displacement == authoritative.displacement
    assert second[0].velocity == authoritative.velocity


def test_fallback_changed_context_refreshes_geometry_without_advancing_tracking(
        monkeypatch):
    detector = Detector()

    def frame(x):
        image = np.zeros((180, 260, 3), np.uint8)
        cv2.circle(image, (x, 80), 10, (0, 255, 0), -1)
        return image

    detector.detect(frame(80), ("green", "round", "small"), now=.9,
        observation_id="fallback-before")
    current_frame = frame(90)
    current = detector.detect(current_frame, ("green", "round", "small"),
        now=1.0, observation_id="fallback-current")
    assert len(current) == 1
    record = detector.component_memory[current[0].component_id]
    authoritative = record["physical_object"]
    tracking_state = record["tracking_state"]
    previous_age = tracking_state.age
    previous_covariance = tracking_state.covariance.copy()
    previous_displacement = authoritative.displacement
    previous_start = authoritative.displacement_start_at
    previous_end = authoritative.displacement_end_at
    previous_velocity = authoritative.velocity
    previous_context_id = record["physical_frame_context_id"]

    changed_frame = frame(94)
    monkeypatch.setattr(detector, "_registered_descriptor_view",
        lambda *_args, **_kwargs: None)
    monkeypatch.setattr(detector, "_reuse_registered_tracking",
        lambda *_args, **_kwargs: {})
    refreshed = detector.detect(changed_frame, ("green", None, None), now=1.0,
        observation_id="fallback-current")

    assert len(refreshed) == 1
    assert record["physical_frame_context_id"] > previous_context_id
    assert record["physical_object"].point == pytest.approx((94.0, 80.0), abs=1.0)
    assert record["physical_object"].displacement == previous_displacement
    assert record["physical_object"].displacement_start_at == previous_start
    assert record["physical_object"].displacement_end_at == previous_end
    assert record["physical_object"].velocity == previous_velocity
    assert record["tracking_state"] is tracking_state
    assert tracking_state.age == previous_age
    assert np.array_equal(tracking_state.covariance, previous_covariance)


def test_neutral_colour_mask_uses_complete_hsv_value_ranges():
    hsv = np.asarray([[[0, 0, 47], [0, 0, 48], [0, 0, 178],
        [0, 0, 179]]], dtype=np.uint8)

    black = Detector._colour_mask(hsv, "black")
    gray = Detector._colour_mask(hsv, "gray")
    white = Detector._colour_mask(hsv, "white")

    assert black[0].tolist() == [255, 0, 0, 0]
    assert gray[0].tolist() == [0, 255, 255, 0]
    assert white[0].tolist() == [0, 0, 0, 255]


def test_registry_expiration_runs_once_per_observation(monkeypatch):
    detector = Detector()
    calls = 0
    original = detector._expire_component_registry

    def count_expiration(now):
        nonlocal calls
        calls += 1
        return original(now)

    monkeypatch.setattr(detector, "_expire_component_registry", count_expiration)
    frame = np.zeros((60, 80, 3), np.uint8)
    detector.detect(frame, ("green", None, None), now=1.0,
        observation_id="expiration-o1")
    detector.detect(frame, ("red", None, None), now=1.01,
        observation_id="expiration-o1")
    detector.detect(frame, ("red", None, None), now=1.1,
        observation_id="expiration-o2")
    assert calls == 2


def test_gray_segmentation_separates_light_gray_object_from_dark_background():
    frame = np.full((900, 1600, 3), (52, 45, 42), np.uint8)
    cv2.circle(frame, (800, 450), 40, (175, 168, 151), -1)

    objects = Detector().detect(frame, ("gray", "round", "medium"), now=1.0,
        observation_id="gray-asteroid")

    assert len(objects) == 1
    assert objects[0].bbox[2] >= 75


def test_gray_descriptor_classification_matches_full_incremental_and_resized_paths():
    background = np.full((900, 1600, 3), (52, 45, 42), np.uint8)
    first_frame = background.copy()
    moved_frame = background.copy()
    cv2.circle(first_frame, (800, 450), 40, (175, 168, 151), -1)
    cv2.circle(moved_frame, (808, 450), 40, (175, 168, 151), -1)
    descriptor = ("gray", "round", "medium")

    full = Detector().detect(moved_frame, descriptor, now=1.0,
        observation_id="gray-full", incremental=False)
    incremental_detector = Detector()
    incremental_detector.detect(first_frame * 0, descriptor, now=1.0,
        observation_id="gray-incremental-before")
    incremental_profile = {}
    incremental = incremental_detector.detect(moved_frame, descriptor, now=1.1,
        observation_id="gray-incremental-after",
        pipeline_profile=incremental_profile)
    reduced = cv2.resize(moved_frame, (800, 450), interpolation=cv2.INTER_AREA)
    reduced_objects = Detector().detect(reduced, descriptor, now=1.0,
        observation_id="gray-reduced", incremental=False, coordinate_scale=2.0)

    assert len(full) == len(incremental) == len(reduced_objects) == 1
    assert incremental_profile["p03_calls"][-1]["incremental_mode"] == "changed_regions"
    assert full[0].bbox[2:] == pytest.approx(reduced_objects[0].bbox[2:], abs=2)
    assert full[0].confidence == pytest.approx(reduced_objects[0].confidence, abs=.12)


def test_registered_displacement_and_stationarity_use_timestamps_without_ids():
    detector = Detector()
    first = detector._register_physical_component("green", (20, 30, 10, 10),
        area=80, now=1.0, observation_id=None)
    detector._component_ids_by_frame_bbox = {}
    detector._component_boxes_by_frame_id = {}
    second = detector._register_physical_component("green", (25, 30, 10, 10),
        area=80, now=1.1, observation_id=None)

    assert second["component_id"] == first["component_id"]
    assert second["registered_displacement"] == pytest.approx((5.0, 0.0))
    assert second["registered_displacement_start_at"] == pytest.approx(1.0)
    assert second["registered_displacement_end_at"] == pytest.approx(1.1)


def test_stationary_component_fragments_form_spatial_environment_region():
    detector = Detector()
    for timestamp, observation_id in ((1.0, "static-1"), (1.1, "static-2"),
            (1.2, "static-3")):
        detector._component_ids_by_frame_bbox = {}
        detector._component_boxes_by_frame_id = {}
        detector._register_physical_component("green", (20, 30, 10, 6),
            area=60, now=timestamp, observation_id=observation_id)
        detector._register_physical_component("green", (30, 30, 10, 6),
            area=60, now=timestamp, observation_id=observation_id)
        detector._refresh_environment_regions("green", timestamp, observation_id)

    assert len(detector.environment_regions) == 1
    region = next(iter(detector.environment_regions.values()))
    assert region["bbox"] == (20, 30, 20, 6)
    assert len(region["component_ids"]) == 2
    assert region["stationarity"] == "screen"

    from agents._gcav4.behaviour import BehaviourController
    controller = BehaviourController()
    controller.environment_regions = (region,)
    controller.navigation_graph.add_node((0, 0), position=(25, 33), visits=0)
    controller._prepare_obstacle_pressure()
    assert controller._obstacle_pressure[(0, 0)] == 1


def test_colour_prepopulation_keeps_lightweight_records_until_promotion():
    frame = np.zeros((180, 260, 3), np.uint8)
    cv2.circle(frame, (70, 80), 10, (0, 255, 0), -1)
    detector = Detector()

    light = detector.observe_components(frame, now=1.0,
        observation_id="light-o1", colours=("green",), max_width=260,
        track=False)
    assert light[0].component_id is None
    assert not detector.component_memory

    promoted = detector.observe_components(frame, now=1.0,
        observation_id="light-o1", colours=("green",), max_width=260,
        track=True)

    component_id = promoted[0].component_id
    assert component_id is not None
    assert detector.component_memory[component_id]["physical_object"] is promoted[0]
    assert detector.component_memory[component_id]["visual_fingerprint"] is not None


def test_shape_features_include_all_fragment_contours():
    mask = np.zeros((40, 40), np.uint8)
    for point in ((20, 6), (20, 34), (6, 20), (34, 20)):
        cv2.circle(mask, point, 4, 1, -1)

    features = Detector._shape_features_from_mask(mask)

    assert len(features) >= 5
    circularity, corners, fill, aspect, contour_count = features[:5]
    assert circularity > .6
    assert corners == 4
    assert fill == pytest.approx(np.count_nonzero(mask) / mask.size)
    assert aspect == pytest.approx(1.0)
    assert contour_count == 4


def test_round_descriptor_rejects_the_s04_cavebots_tooltip_component():
    tooltip = Detector._evaluate_descriptor_geometry(
        ("white", "round", "small"), (529, 444, 54, 41), (900, 1600),
        (.537, 5, .407, .598, 1))
    core = Detector._evaluate_descriptor_geometry(
        ("white", "round", "small"), (759, 500, 29, 21), (900, 1600),
        (.568, 5, .568, .735, 1))

    assert not tooltip["accepted"]
    assert core["accepted"]


def test_detector_keeps_nearby_distinct_round_objects_apart_for_medium_descriptor():
    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(frame, (145, 95), 4, (0, 255, 0), -1)
    cv2.circle(frame, (158, 108), 4, (0, 255, 0), -1)

    detected = Detector().detect(frame, ("green", "round", "medium"),
        incremental=False)

    assert len(detected) == 2
    assert sorted(tuple(item.bbox) for item in detected) == [
        (141, 91, 9, 9), (154, 104, 9, 9)]


def test_grouped_descriptor_has_persistent_registry_identity_and_current_state(
        monkeypatch):
    def image(x_offset=0):
        frame = np.zeros((240, 260, 3), np.uint8)
        cv2.circle(frame, (35 + x_offset, 50), 7, (0, 255, 0), -1)
        cv2.circle(frame, (110 + x_offset, 80), 7, (0, 255, 0), -1)
        return frame
    detector = Detector()
    original_filter = Detector._filter_component_sets

    def grouped_filter(self, component_sets, descriptor, width, height,
            minimum_area, *, profile=None, registered_components=None,
            grouped_components=None, **kwargs):
        if descriptor != ("green", "elongated", "small"):
            return original_filter(self, component_sets, descriptor, width,
                height, minimum_area, profile=profile,
                registered_components=registered_components,
                    grouped_components=grouped_components, **kwargs)
        # The test's two raw components model fragments that the established
        # elongated grouping filter has joined into this physical target.
        bbox = (20, 25, 105, 85)
        member_ids = tuple(sorted(set(self._component_ids_by_frame_bbox.values())))
        if grouped_components is not None:
            grouped_components[bbox] = {"area": 300,
                "member_component_ids": member_ids,
                "shape_features": (.7, 4, .65)}
        return [((72.5, 67.5), 105, 300, .9, bbox)]

    monkeypatch.setattr(Detector, "_filter_component_sets", grouped_filter)
    descriptor = ("green", "elongated", "small")
    first = detector.detect(image(), descriptor, now=1.0,
        observation_id="group-o1")
    assert len(first) == 1
    component_id = first[0].component_id
    record = detector.component_memory[component_id]
    assert record["component_kind"] == "group"
    assert record["physical_object"].bbox == first[0].bbox

    moved = detector.detect(image(3), descriptor, now=1.1,
        observation_id="group-o2")
    assert len(moved) == 1
    assert moved[0].component_id == component_id
    assert detector.component_memory[component_id]["physical_object"].bbox == \
        moved[0].bbox
    assert detector.component_memory[component_id][
        "physical_observation_timestamp"] == 1.1


def test_target_selection_preserves_distinct_nested_object_inside_player_region():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    player = Object(1, (100.0, 100.0), 24, .95, None,
        bbox=(88, 88, 24, 24), component_id=17)
    nested = Object(2, (100.0, 100.0), 6, .95, None,
        bbox=(97, 97, 6, 6), component_id=17)
    assert not BehaviourController._same_tracked_component(player, nested,
        ("yellow", "round", "medium"), ("white", "round", "tiny"))

    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(frame, (100, 100), 12, (0, 255, 255), -1)
    cv2.circle(frame, (100, 100), 3, (230, 230, 230), -1)
    cv2.rectangle(frame, (200, 140), (226, 166), (230, 230, 230), 2)
    strategy = _strategy()
    strategy["guidance"] = [{"behaviour": "approach",
        "target": {"colour": "white", "shape": "rectangular", "size": "small"},
        "priority": .8}]
    cpu = BehaviourController()
    cpu.install(strategy)
    screenshot = cv2.imencode(".png", frame)[1].tobytes()

    cpu.observe(screenshot, 1.0)
    target = cpu.targets()[0][2]
    assert target.point == (100.0, 100.0)


def test_detector_reacquires_same_target_identity_after_short_detection_gap():
    detector = Detector()

    def frame(target):
        image = np.zeros((200, 300, 3), np.uint8)
        if target:
            cv2.circle(image, (120, 90), 8, (0, 133, 255), -1)
        return image

    target_id = detector.detect(frame(True), ("orange", None, "small"))[0].id
    assert detector.detect(frame(False), ("orange", None, "small")) == []
    reacquired = detector.detect(frame(True), ("orange", None, "small"))
    assert reacquired[0].id == target_id


def test_ucb_and_guidance_both_influence_selection():
    assert combine_scores({"a": 2, "b": 1}, {"a": 0, "b": 1}, 0.5) == "a"
    assert combine_scores({"a": 2, "b": 1}, {"a": 0, "b": 1}, 1.5) == "b"
    assert combine_scores({"a": 2, "b": 1}, {"a": 1, "b": 1}, 1.5) == "a"


def test_behavior_scoring_excludes_unreliable_player_and_target_localization():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .4, None)
    target = Object(2, (140, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .8)]
    assert cpu.targets() == ()
    _, score, confidence, kinds = cpu.evaluate(_step("ArrowRight"),
        (("collect", ("orange", None, "small"), target, .8),))
    assert (score, confidence, kinds) == (0.0, 0.0, ())


def test_unreliable_localization_does_not_accumulate_target_failure():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    target = Object(2, (140, 100), 12, .95, None)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .7)]
    assert cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="uncertain")
    cpu.pending.confirmed_at = 0.0
    cpu.player = Object(1, (100, 100), 12, .4, None)
    cpu.now = 1.0
    outcome = cpu._feedback("completed", "uncertain")
    assert outcome["movement_status"] == "unreliable_localization"
    assert outcome["outcomes"][0]["outcome"] == "unreliable_localization"
    assert not cpu.target_failures


def test_opposite_displacement_is_unreliable_evidence_not_a_blocked_move():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (150, 100), 12, .95, None)
    assert cpu.dispatched(_step("ArrowRight"), (), action_id="wrong-way")
    cpu.pending.confirmed_at = 0.0
    cpu.player = Object(1, (140, 100), 12, .95, (-10, 0))
    cpu.now = 1.0
    outcome = cpu._feedback("completed", "wrong-way")
    assert outcome["movement_status"] == "unreliable_localization"
    assert outcome["blocked"] is False
    assert cpu.effects == {}


def test_mismatched_action_id_cannot_validate_player_motion(monkeypatch):
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy(colour="cyan"))
    observed_keys = []
    monkeypatch.setattr(cpu, "_motion_player", lambda _frame, keys, action_interval=None:
        observed_keys.append(tuple(keys)))
    cpu.observe(_frame(), 1.0)
    observed_keys.clear()
    cpu.player = Object(1, (150, 100), 12, .95, None)
    step = _step("ArrowRight")
    assert cpu.dispatched(step, (), action_id="expected-action")
    cpu.observe(_frame((160, 100)), 1.2, previous_step=step,
        previous_action_id="different-action", physical="completed")
    assert observed_keys == [()]
    assert cpu.pending is not None


def test_blocked_direct_movement_promotes_a_lateral_detour():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    cpu.observe(_frame(), 1.1)
    target = cpu.targets()
    step = _step("ArrowRight")
    assert cpu.dispatched(step, ("collect",), action_id="blocked-right", targets=target)
    cpu.observe(_frame(), 1.2, previous_step=step,
        previous_action_id="blocked-right", physical="completed")
    outcome = cpu.observe(_frame(), 2.0, previous_action_id="blocked-right")
    assert outcome["movement_status"] == "blocked"
    assert cpu._edge_blocked(cpu.pending.origin if cpu.pending else (150, 100),
                             ("ArrowRight",))
    cpu.now = 5.0
    assert cpu._edge_blocked((150, 100), ("ArrowRight",))
    _, direct, _, _ = cpu.evaluate(_step("ArrowRight"), cpu.targets())
    _, detour, _, _ = cpu.evaluate(_step("ArrowDown"), cpu.targets())
    assert detour > direct

    from agents._gcav4.agent import GcaV4Policy
    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy.behaviour = cpu
    policy._game_info = {"width": 300, "height": 200}
    policy._viewport = (300, 200)
    direct_arm = ("keys", ("ArrowRight",))
    selected = policy.behaviour_choice({direct_arm: 100.0,
        ("keys", ("ArrowDown",)): 1.0,
        ("keys", ("ArrowUp",)): 1.0,
        ("keys", ("ArrowLeft",)): 1.0})
    assert selected["arm"] != direct_arm
    cpu.now = 6.1
    assert not cpu._edge_blocked((150, 100), ("ArrowRight",))


def test_validated_movement_records_location_transition_and_detects_oscillation():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.navigation_graph_active = True
    positions = (150, 160, 150, 160, 150, 160)
    for index, x in enumerate(positions[:-1]):
        next_x = positions[index + 1]
        step = _step("ArrowRight" if next_x > x else "ArrowLeft")
        action_id = f"oscillation-{index}"
        cpu.observe(_frame((x, 100)), 1.0 + index, previous_step=None)
        assert cpu.dispatched(step, (), action_id=action_id)
        cpu.observe(_frame((next_x, 100)), 1.2 + index,
            previous_step=step, previous_action_id=action_id, physical="completed")
        cpu.observe(_frame((next_x, 100)), 1.4 + index,
            previous_action_id=action_id)
        cpu.observe(_frame((next_x, 100)), 1.5 + index,
            previous_action_id=action_id)
    assert len(cpu.movement_transitions) >= 4
    assert cpu.oscillating_edges


def test_repeated_blocked_route_retains_target_and_promotes_lateral_detour():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    image = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(image, (150, 100), 7, (0, 255, 255), -1)
    cv2.circle(image, (175, 100), 7, (0, 133, 255), -1)
    screenshot = cv2.imencode(".png", image)[1].tobytes()
    cpu.observe(screenshot, 1.0)
    blocked_id = cpu.targets()[0][2].component_id
    for index in range(3):
        started = 1.0 + index * 1.1
        cpu.observe(screenshot, started)
        step = _step("ArrowRight")
        action_id = f"unreachable-{index}"
        assert cpu.dispatched(step, ("collect",), action_id=action_id)
        cpu.observe(screenshot, started + .1, previous_step=step,
            previous_action_id=action_id, physical="completed")
        result = cpu.observe(screenshot, started + .9,
            previous_action_id=action_id)
        assert result["movement_status"] == "blocked"
    selected = cpu.targets()
    assert selected[0][2].component_id == blocked_id
    assert cpu.target_failures.get(("collect", ("orange", None, "small"), blocked_id), 0) == 3
    _, detour_score, _, detour_behaviours = cpu.evaluate(_step("ArrowUp"), selected)
    assert detour_score > 0 and "collect" in detour_behaviours


def test_repeated_target_failures_reselect_an_actionable_same_descriptor_object():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    first = Object(2, (130, 100), 12, .95, None)
    alternative = Object(3, (210, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    identity = ("collect", descriptor, first.id)
    cpu.visible = [("collect", descriptor, [first, alternative], .8)]
    cpu.selected_target = identity
    cpu.selected_target_point = first.point
    cpu.target_failures[identity] = 6

    selected = cpu.targets()

    assert selected[0][2].id == alternative.id
    assert cpu.selected_target == ("collect", descriptor, alternative.id)


def test_target_reselection_waits_beyond_initial_navigation_recovery_failures():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    current = Object(2, (130, 100), 12, .95, None)
    alternative = Object(3, (210, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    identity = ("collect", descriptor, current.id)
    cpu.visible = [("collect", descriptor, [current, alternative], .8)]
    cpu.selected_target = identity
    cpu.target_failures[identity] = 2

    selected = cpu.targets()

    assert selected[0][2].id == current.id
    assert cpu.selected_target == identity


def test_repeated_target_failures_keep_recovery_target_without_alternative():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (130, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    identity = ("collect", descriptor, target.id)
    cpu.visible = [("collect", descriptor, [target], .8)]
    cpu.selected_target = identity
    cpu.target_failures[identity] = 3

    selected = cpu.targets()

    assert selected[0][2].id == target.id


def test_positive_objective_measurement_confirms_correlated_target_progress():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (140, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .7)]
    assert cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="objective-action")
    confirmed = cpu.apply_measurement_feedback({"reward": .5,
        "shared_action_attribution": True,
        "attributed_action_ids": ["objective-action"], "indicator_changes": {"Battery": 1},
        "resource_indicator_changes": {"Battery": 1}})
    assert confirmed[0]["outcome"] == "resource_change_unconfirmed"
    assert confirmed[0]["target_id"] == target.id
    assert ("collect", ("orange", None, "small"), target.id) not in cpu.resolved_targets
    cpu.pending.confirmed_at = 0.0
    cpu.player = Object(1, target.point, 12, .95, (40, 0))
    cpu.visible = []
    cpu.now = 1.0
    visual = cpu._feedback("completed", "objective-action")
    assert visual["outcomes"][0]["outcome"] == "collection_confirmed"
    assert ("collect", ("orange", None, "small"), target.id) in cpu.resolved_targets


def test_attack_target_disappearance_is_reported_as_visual_attack_effect():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (110, 100), 12, .95, None)
    cpu.visible = [("attack", ("red", None, "small"), [target], .8)]
    cpu.dispatched(_step("ArrowRight"), ("attack",), action_id="attack-action")
    cpu.pending.confirmed_at = 0.0
    cpu.now = 1.0
    cpu.visible = []
    result = cpu._feedback("completed", "attack-action")
    assert result["outcomes"][0]["outcome"] == "effect_inconclusive"
    assert result["outcomes"][0]["visual_effect_observed"]
    assert not result["outcomes"][0]["achievement_confirmed"]


def test_discrete_cardinal_controls_have_individual_direction_candidates():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.reset_game({}, allowed_keys={"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"},
        allow_mouse=False)
    assert {("keys", (key,)) for key in
        ("ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown")} <= set(explorer.arms)


def test_mouse_action_step_uses_the_observed_viewport():
    from agents._gcav4.gameplay import _action_step, _merge_behaviour

    viewport = (300, 200)
    step = _action_step({"x": 225, "y": 50, "buttons": ["left"]}, viewport)
    assert step["mouse_position"] == [.75, .25]
    merged = _merge_behaviour(None, {**step, "mouse_position": [.75, .25]}, viewport)
    assert (merged["x"], merged["y"]) == (225, 50)


def test_v8_bindings_preserve_supported_native_ucb_actions():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.reset_game({}, allowed_keys={"d", "e", "Space"}, allow_mouse=True)
    explorer.install_control_bindings({
        "movement": [{"key": "d", "direction": "right"}],
        "attack": {"key": None, "mouse_button": "right"},
        "interact": {"key": "e", "mouse_button": None},
        "shoot": {"key": "Space", "mouse_button": None}, "aim": "cursor",
    }, {"d", "e", "Space"}, {"left", "right"})
    assert ("keys", ("e",)) in explorer.arms
    assert ("keys", ("Space",)) in explorer.arms
    assert ("click", (.5, .4), "right") in explorer.arms
    assert ("click", (.5, .4)) in explorer.arms


def test_accepted_discrete_bindings_preserve_keys_and_remove_diagonal_arms():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.reset_game({}, allowed_keys={"ArrowLeft", "ArrowRight", "ArrowUp",
        "ArrowDown", "r", "0"}, allow_mouse=False)
    stale_arm = ("keys", ("r",))
    explorer.stats[stale_arm] = [4.0, 2.0]
    explorer.install_control_bindings({
        "movement": [{"key": key, "direction": direction} for key, direction in (
            ("ArrowLeft", "left"), ("ArrowRight", "right"),
            ("ArrowUp", "up"), ("ArrowDown", "down"))],
        "attack": {"key": None, "mouse_button": None},
        "interact": {"key": None, "mouse_button": None},
        "shoot": {"key": None, "mouse_button": None},
        "aim": "none", "motion": "discrete",
    }, {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"}, set())

    expected = {("keys", (key,)) for key in
        ("ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown")}
    assert set(explorer.arms) == {("idle",), *expected, stale_arm, ("keys", ("0",))}
    assert stale_arm in explorer.stats
    explorer.brief["keys"] = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "r", "0"]
    explorer._discrete_movement = False
    explorer.arms = explorer._build_arms()
    explorer.restrict_active_keys({"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"},
        discrete_movement=True)
    assert set(explorer.arms) == {("idle",), *expected}


def test_observed_controls_rebuild_current_pool_and_keep_old_arm_statistics():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.reset_game({}, allowed_keys={"a", "Space"}, allow_mouse=True)
    retired = ("keys", ("a",))
    explorer.stats[retired] = [3.0, 2.0]
    explorer.add_observed_controls("press Space and click the left mouse button at 0.5, 0.5",
        viewport=(100, 100), allowed_keys={"Space"}, allow_mouse=False)
    assert retired not in explorer.arms
    assert ("keys", ("Space",)) in explorer.arms
    assert not any(arm[0] in {"click", "fire", "firekey", "aim"}
        for arm in explorer.arms)
    assert explorer.stats[retired] == [3.0, 2.0]


def test_indicator_rewards_follow_verified_native_arm_after_it_leaves_pool():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.reset_game({}, allowed_keys={"Space"}, allow_mouse=False)
    arm = ("keys", ("Space",))
    explorer.record_execution_attempt("native-exec", arm)
    explorer.install_control_bindings({"movement": [{"key": "a", "direction": "left"}],
        "attack": {"key": None, "mouse_button": None},
        "interact": {"key": None, "mouse_button": None},
        "shoot": {"key": None, "mouse_button": None}, "aim": "none"}, {"a"}, set())
    assert explorer.mark_execution_terminal("native-exec", arm, completed_at_s=2.0)
    item = {"previous_value": 4, "current_value": 8,
        "reward_semantics": {"direction": "increase"}, "indicator_kind": "resource",
        "executions": [{"execution_id": "native-exec", "arm": arm,
            "script_id": "must-not-be-used", "physical_execution_status": "completed",
            "started_at_s": 1.0, "completed_at_s": 2.0}],
        "source_observation_id": "obs-reward"}
    result = explorer._indicator_execution_rewards([item])
    assert result["native-exec"]["arm"] == arm
    assert "script_id" not in result["native-exec"]
    assert explorer._credit_execution_reward("native-exec", arm,
        result["native-exec"]["reward"], component="objective",
        evidence_id="obs-reward")
    explorer.finalize_execution_rewards(now_s=3.0, force=True)
    assert explorer.execution_counts[arm] == 1.0
    assert explorer.reward_update_counts[arm] == 1


def test_delayed_positive_objective_reward_resolves_failure_exclusion():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer(reward_settle_s=0.0)
    arm = explorer.arms[1]
    explorer.set_context("screen-1")
    explorer.last_elapsed = 0.0
    explorer._failure_excluded_arms.add(arm)
    explorer._failure_context_by_arm[arm] = "screen-1"
    explorer._failure_time_by_arm[arm] = 0.0
    explorer.failure_evidence.append({"arm": arm, "action_signature": None,
        "context_id": "screen-1", "failed_at_s": 0.0})
    assert explorer.record_execution_attempt("resolved-later", arm)
    assert explorer.mark_execution_terminal("resolved-later", arm, completed_at_s=1.0)
    explorer.finalize_execution_rewards(now_s=1.0)
    assert arm in explorer._failure_excluded_arms

    assert explorer._credit_execution_reward("resolved-later", arm, .8,
        component="objective", evidence_id="delayed-indicator",
        resolves_failure=True)
    contribution = explorer._reward_contributions[arm]["resolved-later"]
    assert contribution["resolves_failure"] is True
    assert arm not in explorer._failure_excluded_arms
    assert explorer.failure_evidence[-1]["resolved_by_objective_progress"] is True
    assert "resolved-later" not in explorer._pending_reward_finalizations


def test_delayed_reward_cannot_resolve_newer_or_other_context_failure():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer(reward_settle_s=0.0)
    arm = explorer.arms[1]
    explorer.set_context("screen-a")
    explorer.last_elapsed = 1.0
    explorer.record_execution_attempt("old-execution", arm)
    explorer.mark_execution_terminal("old-execution", arm, completed_at_s=2.0)
    explorer.finalize_execution_rewards(now_s=2.0, force=True)
    explorer.last_elapsed = 3.0
    explorer.penalize_action(arm, message="later failure", context_id="screen-a")
    explorer.set_context("screen-b")
    assert explorer._credit_execution_reward("old-execution", arm, .8,
        component="objective", evidence_id="delayed", resolves_failure=True)
    assert arm in explorer._failure_excluded_arms

    explorer.record_execution_attempt("other-context", arm)
    explorer.mark_execution_terminal("other-context", arm, completed_at_s=4.0)
    explorer.finalize_execution_rewards(now_s=4.0, force=True)
    assert explorer._credit_execution_reward("other-context", arm, .8,
        component="objective", evidence_id="other-delayed", resolves_failure=True)
    assert arm in explorer._failure_excluded_arms


def test_finalized_execution_resolves_failure_only_from_effective_objective():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer(reward_settle_s=0.0)
    arm = explorer.arms[1]
    explorer.set_context("screen-a")
    explorer.last_elapsed = 0.0
    explorer.penalize_action(arm, message="failure", context_id="screen-a")
    explorer.record_execution_attempt("mixed-execution", arm)
    explorer._credit_execution_reward("mixed-execution", arm, .8,
        component="objective", evidence_id="objective", resolves_failure=True)
    explorer._credit_execution_reward("mixed-execution", arm, -.5,
        component="failure", evidence_id="failure", resolves_failure=False)
    explorer.mark_execution_terminal("mixed-execution", arm, completed_at_s=1.0)
    explorer.finalize_execution_rewards(now_s=1.0, force=True)

    assert explorer._reward_contributions[arm]["mixed-execution"][
        "resolves_failure"] is False
    assert arm in explorer._failure_excluded_arms


def test_corrected_objective_evidence_replaces_prior_value_and_resolution():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer(reward_settle_s=0.0)
    arm = explorer.arms[1]
    explorer.set_context("screen-a")
    explorer.last_elapsed = 0.0
    explorer.penalize_action(arm, message="failure", context_id="screen-a")
    explorer.record_execution_attempt("corrected-execution", arm)
    explorer._credit_execution_reward("corrected-execution", arm, .8,
        component="objective", evidence_id="same-source", resolves_failure=True)
    explorer.mark_execution_terminal("corrected-execution", arm, completed_at_s=1.0)
    explorer.finalize_execution_rewards(now_s=1.0, force=True)
    assert arm not in explorer._failure_excluded_arms

    assert explorer._credit_execution_reward("corrected-execution", arm, -.4,
        component="objective", evidence_id="same-source", resolves_failure=False)
    record = explorer._execution_reward_components["corrected-execution"]
    assert record["component_evidence"]["objective"]["same-source"] == -.4
    assert record["resolves_failure"] is False
    assert explorer._reward_contributions[arm]["corrected-execution"][
        "resolves_failure"] is False
    assert explorer._credit_execution_reward("corrected-execution", arm, -.4,
        component="objective", evidence_id="same-source", available=False,
        resolves_failure=False)
    assert "objective" not in record["components"]
    assert "objective" not in record["available_components"]
    assert "corrected-execution" not in explorer._reward_contributions[arm]


def test_duplicate_execution_evidence_skips_finalized_reconciliation():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer(reward_settle_s=0.0)
    arm = explorer.arms[1]
    explorer.record_execution_attempt("duplicate-execution", arm)
    explorer._credit_execution_reward("duplicate-execution", arm, .5,
        component="objective", evidence_id="source")
    explorer.mark_execution_terminal("duplicate-execution", arm, completed_at_s=1.0)
    explorer.finalize_execution_rewards(now_s=1.0, force=True)
    calls = []
    original = explorer._reconcile_finalized_execution
    def capture(execution_id, record):
        calls.append(execution_id)
        return original(execution_id, record)
    explorer._reconcile_finalized_execution = capture

    assert not explorer._credit_execution_reward("duplicate-execution", arm, .5,
        component="objective", evidence_id="source")
    assert calls == []


def test_latest_contribution_order_keys_track_incremental_and_rebuilt_history():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer(reward_settle_s=0.0)
    arm = explorer.arms[1]
    for execution_id, completed in (("later", 3.0), ("earlier", 1.0)):
        explorer.record_execution_attempt(execution_id, arm)
        explorer._credit_execution_reward(execution_id, arm, .4,
            component="objective", evidence_id=execution_id)
        explorer.mark_execution_terminal(execution_id, arm, completed_at_s=completed)
        explorer.finalize_execution_rewards(now_s=completed, force=True)
    assert explorer._latest_reward_contribution_key[arm] == (3.0, "later")
    assert explorer._latest_visual_contribution_key.get(arm) is None
    explorer._rebuild_arm_stats(arm)
    assert explorer._latest_reward_contribution_key[arm] == (3.0, "later")
    explorer._reward_contributions[arm].pop("later")
    explorer._rebuild_arm_stats(arm)
    assert explorer._latest_reward_contribution_key[arm] == (1.0, "earlier")


def test_direct_arm_credits_survive_reward_ledger_rebuild_once():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    arm = explorer.arms[1]
    explorer.last_elapsed = 3.0
    explorer._credit_arm(arm, .4)
    explorer._credit_arm(arm, -.1, resolves_failure=False)
    before = tuple(explorer.stats[arm])
    assert len(explorer._reward_contributions[arm]) == 2
    explorer._rebuild_arm_stats(arm)
    assert tuple(explorer.stats[arm]) == pytest.approx(before)
    assert explorer.reward_update_counts[arm] == 2


def test_reward_finalization_is_incremental_and_reconciles_changed_history():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer(reward_settle_s=0.0)
    arm = explorer.arms[1]
    for execution_id, completed, reward in (("first", 1.0, .2),
            ("second", 2.0, .8)):
        explorer.record_execution_attempt(execution_id, arm)
        explorer._credit_execution_reward(execution_id, arm, reward,
            component="objective", evidence_id=f"evidence-{execution_id}")
        explorer.mark_execution_terminal(execution_id, arm, completed_at_s=completed)
    assert explorer._pending_reward_finalizations == {"first", "second"}
    rebuild_calls = []
    original_rebuild = explorer._rebuild_arm_stats
    def capture_rebuild(target_arm):
        rebuild_calls.append(target_arm)
        return original_rebuild(target_arm)
    explorer._rebuild_arm_stats = capture_rebuild

    explorer.finalize_execution_rewards(now_s=2.0)
    assert explorer._pending_reward_finalizations == set()
    assert explorer._finalized_execution_ids == {"first", "second"}
    assert rebuild_calls == []
    assert explorer.reward_update_counts[arm] == 2

    explorer._credit_execution_reward("first", arm, .6,
        component="objective", evidence_id="late-evidence")
    assert rebuild_calls == [arm]
    expected = (.35 * .4) * .92 + (.35 * .8)
    assert explorer.stats[arm][0] == pytest.approx(expected)


def test_build_arms_uses_accepted_semantic_movement_bindings():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.reset_game({}, allowed_keys={"h", "n", "r", "j", "Space"})
    explorer.install_control_bindings({"movement": [
        {"key": "h", "direction": "left"},
        {"key": "n", "direction": "up"},
        {"key": "r", "direction": "right"},
        {"key": "j", "direction": "down"}],
        "attack": {"key": None, "mouse_button": None},
        "interact": {"key": None, "mouse_button": None},
        "shoot": {"key": "Space", "mouse_button": None}, "aim": "none"},
        {"h", "n", "r", "j", "Space"}, set())
    assert ("keys", ("h", "n")) in explorer.arms
    assert ("keys", ("h", "j")) in explorer.arms
    assert ("keys", ("h", "r")) not in explorer.arms
    assert ("keys", ("j", "n")) not in explorer.arms
    assert ("keys", ("h", "Space")) in explorer.arms
    assert ("keys", ("j", "Space")) in explorer.arms


def test_camera_scroll_controls_are_not_treated_as_player_movement():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.reset_game({"controls": "Arrow keys scroll the camera."},
        allowed_keys={"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"})

    assert set(explorer.brief["keys"]) == {
        "ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"}
    assert explorer.brief["movement_bindings"] == []
    assert all(arm[0] != "move" for arm in explorer.arms)
    assert all(not (arm[0] == "keys" and len(arm[1]) > 1 and
        set(arm[1]) <= {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"})
        for arm in explorer.arms)

    explorer.install_control_bindings({"movement": [
        {"key": "ArrowLeft", "direction": "left"},
        {"key": "ArrowRight", "direction": "right"}],
        "attack": {"key": None, "mouse_button": None},
        "interact": {"key": None, "mouse_button": None},
        "shoot": {"key": None, "mouse_button": None}, "aim": "none"},
        {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"}, set())
    assert explorer.brief["movement_bindings"] == []


def test_v9_default_movement_bindings_respect_camera_scroll_instructions():
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(800, 480)),
        strategy_controls=lambda: ({"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"}, set()),
        _initial_discrete_movement=False,
        _game_info={"controls": "Arrow keys scroll the camera."},
        _episode_memory=[], _gameplay_plan="", _objective_indicators=[])
    normalized = Strategy._normalize_v9_response(policy, {"objects": [], "player": None})
    assert normalized["controls"]["movement"] == []


def test_explicit_build_keys_are_not_inferred_as_movement_bindings():
    from agents._gcav4.cpu import V4UCBExplorer
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    notes = ("Right-click to move the Core; hover a building spot and press Q, W, E "
        "or R to build. Arrow keys scroll.")
    explorer = V4UCBExplorer()
    explorer.reset_game({"controls": notes},
        allowed_keys={"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown",
            "q", "w", "e", "r"})
    assert {row["key"] for row in explorer.brief["movement_bindings"]} == set()
    assert set(explorer.brief["keys"]) == {
        "ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "q", "w", "e", "r"}

    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(800, 480)),
        strategy_controls=lambda: ({"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown",
            "q", "w", "e", "r"}, set()), _initial_discrete_movement=False,
        _game_info={"controls": notes}, _episode_memory=[], _gameplay_plan="",
        _objective_indicators=[])
    normalized = Strategy._normalize_v9_response(policy, {"objects": [], "player": None})
    assert normalized["controls"]["movement"] == []


def test_declared_moved_object_resolves_unknown_or_conflicting_player_descriptor():
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(800, 480)),
        strategy_controls=lambda: ({"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown",
            "q", "w", "e", "r"}, set()), _initial_discrete_movement=False,
        _game_info={"controls": "Right-click to move the Core; arrow keys scroll."},
        _episode_memory=[], _gameplay_plan="", _objective_indicators=[], _v9_objects={},
        _v9_object_aliases={})
    object_update = [{"id": "core", "colour": "white", "shape": "round",
        "size": "small", "behaviour": "interact", "priority": 1.0,
        "effect": {"score": "maintain"}}]
    for mode, current_identity in (("unknown", None), ("visual", {
            "colour": "cyan", "shape": "round", "size": "medium"})):
        response = {"player": {"mode": mode, "identity": current_identity, "anchor": None},
            "objects": object_update, "measurements": {}, "memory": []}
        normalized = Strategy._normalize_v9_response(policy, response)
        assert normalized["player"] == {"mode": "visual",
            "identity": {"colour": "white", "shape": "round", "size": "small"},
            "anchor": None}


def test_control_parser_preserves_explicit_right_click_button():
    from agents._gcav4.cpu import _parse_brief

    assert _parse_brief("Right-click to move the Core.")["mouse_buttons"] == ["right"]
    assert _parse_brief("Click a block to dig.")["mouse_buttons"] == ["left"]


def test_strategy_bindings_preserve_runtime_declared_mouse_movement_control():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.reset_game({"controls": "Right-click to move the Core."},
        allowed_keys={"ArrowLeft", "ArrowRight"}, allow_mouse=True)
    explorer.install_control_bindings({"movement": [],
        "attack": {"key": None, "mouse_button": None},
        "interact": {"key": None, "mouse_button": None},
        "shoot": {"key": None, "mouse_button": None}, "aim": "none"},
        {"ArrowLeft", "ArrowRight"}, {"left", "right", "middle"})

    assert explorer.brief["mouse_buttons"] == ["left", "middle", "right"]
    assert explorer.brief["mouse"] is True
    assert ("click", (0.5, 0.4), "right") in explorer.arms


def test_duplicate_observation_preserves_learning_until_episode_changes():
    from types import SimpleNamespace
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    arm = explorer.arms[1]
    explorer.stats[arm] = [.7, 1.0]
    explorer.execution_counts[arm] = 2.0
    explorer.last_elapsed = 1.0
    explorer.last_episode_id = "episode-a"
    observation = SimpleNamespace(image=_frame(), elapsed_s=1.0,
        info={"episode_id": "episode-a"}, last_action={}, observation_id="same")
    explorer.observe(observation)
    assert explorer.stats[arm] == [.7, 1.0]
    assert explorer.execution_counts[arm] == 2.0

    next_episode = SimpleNamespace(image=_frame(), elapsed_s=0.0,
        info={"episode_id": "episode-b"}, last_action={}, observation_id="new-episode")
    explorer.observe(next_episode)
    assert arm not in explorer.stats
    assert explorer.execution_counts == {}


def test_novelty_signature_cache_evicts_oldest_and_recognizes_retained_duplicates():
    from collections import deque
    from types import SimpleNamespace
    from agents._gcav4.cpu import V4UCBExplorer, _gray

    explorer = V4UCBExplorer()
    old = b"oldest-signature"
    retained = [f"cached-{index}".encode() for index in range(3999)]
    explorer.seen_order = deque([old, *retained])
    explorer.seen = set(explorer.seen_order)
    observed = []
    original_credit = explorer._credit_execution_reward
    def capture(execution_id, arm, reward, **kwargs):
        if kwargs.get("component") == "visual":
            observed.append(reward)
        return original_credit(execution_id, arm, reward, **kwargs)
    explorer._credit_execution_reward = capture
    arm = explorer.arms[1]
    image = _frame()
    explorer.observe(SimpleNamespace(image=image, elapsed_s=0.0, info={},
        last_action={"keys": ["x"]}, observation_id="novel-1"), execution_id="novel-exec",
        execution_arm=arm, action_had_input=True)
    signature = (_gray(image)[::10, ::10] // 32).astype(np.uint8).tobytes()
    assert old not in explorer.seen
    assert signature in explorer.seen
    assert len(explorer.seen) == 4000
    explorer.observe(SimpleNamespace(image=image, elapsed_s=.1, info={},
        last_action={"keys": ["x"]}, observation_id="novel-2"), execution_id="novel-exec",
        execution_arm=arm, action_had_input=True)
    assert observed[0] > observed[1]


@pytest.mark.parametrize(("previous", "current", "semantics", "expected_sign"), [
    (10, 12, {"direction": "maintain"}, -1),
    (5, 9, {"direction": "maintain", "target_range": [8, 10]}, 1),
    (9, 6, {"direction": "maintain", "target_range": [8, 10]}, -1),
])
def test_maintain_indicator_reward_semantics_match_across_native_reward_functions(
        previous, current, semantics, expected_sign):
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    arm = explorer.arms[1]
    explorer.record_execution_attempt("maintain-exec", arm)
    explorer.mark_execution_terminal("maintain-exec", arm, completed_at_s=2.0)
    item = {"previous_value": previous, "current_value": current,
        "reward_semantics": semantics, "executions": [{"execution_id": "maintain-exec",
            "arm": arm, "physical_execution_status": "completed",
            "started_at_s": 1.0, "completed_at_s": 2.0}]}
    legacy_reward, legacy_arms, _ = explorer._indicator_reward([item])
    execution_reward = explorer._indicator_execution_rewards([item])["maintain-exec"]["reward"]
    assert legacy_arms == {arm}
    assert legacy_reward == pytest.approx(execution_reward)
    assert legacy_reward * expected_sign > 0


def test_score_measurements_deduplicate_ids_and_timestamps_and_keep_latest_baseline():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer._score_reward([{"value": 5, "source_observation_id": "obs-1",
        "source_timestamp_s": 1.0}], True)
    duplicate = {"value": 20, "source_observation_id": "obs-1",
        "source_timestamp_s": 1.0}
    explorer._score_reward([duplicate], True)
    assert duplicate["attribution_status"] == "duplicate_reading"
    assert explorer.last_cumulative_score == 5
    same_time = {"value": 7, "source_observation_id": "obs-different",
        "source_timestamp_s": 1.0}
    explorer._score_reward([same_time], True)
    assert same_time["attribution_status"] == "duplicate_reading"
    assert explorer.last_cumulative_score == 5
    explorer._score_reward([{"value": 6, "source_observation_id": "obs-2",
        "source_timestamp_s": 2.0}], True)
    stale = {"value": 99, "source_observation_id": "obs-old",
        "source_timestamp_s": 1.5}
    explorer._score_reward([stale], True)
    assert stale["attribution_status"] == "stale_reading"
    assert explorer.last_cumulative_score == 6
    assert explorer.last_score_source_timestamp == 2.0


def test_delayed_score_rewards_credit_retired_native_arm_history():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.reset_game({}, allowed_keys={"Space"}, allow_mouse=False)
    arm = ("keys", ("Space",))
    explorer.record_execution_attempt("delayed-score-exec", arm)
    explorer.install_control_bindings({"movement": [{"key": "a", "direction": "left"}],
        "attack": {"key": None, "mouse_button": None},
        "interact": {"key": None, "mouse_button": None},
        "shoot": {"key": None, "mouse_button": None}, "aim": "none"}, {"a"}, set())
    assert explorer.mark_execution_terminal("delayed-score-exec", arm,
        completed_at_s=1.5)
    explorer._score_reward([{"value": 10, "source_observation_id": "score-1",
        "source_timestamp_s": 1.0}], True)
    reading = {"value": 20, "source_observation_id": "score-2",
        "source_timestamp_s": 2.0, "verified_executions": [{
            "execution_id": "delayed-score-exec", "arm": arm,
            "physical_execution_status": "completed", "started_at_s": 1.2,
            "completed_at_s": 1.5}]}
    explorer._score_reward([reading], True)
    explorer.finalize_execution_rewards(now_s=3.0, force=True)
    assert reading["attribution_status"] == "credited"
    assert explorer.execution_counts[arm] == 1.0
    assert explorer.reward_update_counts[arm] == 1
    assert explorer.stats[arm][0] > 0


def test_cursor_aim_preserves_permitted_clicks_and_native_move_is_executable():
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.cpu import V4UCBExplorer
    from agents._gcav4.gameplay import _arm_action

    explorer = V4UCBExplorer()
    explorer.reset_game({}, allowed_keys={"Space"}, allow_mouse=True)
    explorer.install_control_bindings({"movement": [],
        "attack": {"key": None, "mouse_button": None},
        "interact": {"key": None, "mouse_button": None},
        "shoot": {"key": "Space", "mouse_button": None}, "aim": "cursor"},
        {"Space"}, {"left", "right"})
    assert explorer.brief["cursor_aim"] is True
    assert explorer.brief["mouse_buttons"] == ["left", "middle", "right"]
    assert any(arm[0] == "click" for arm in explorer.arms)
    aim_arm = next(arm for arm in explorer.arms if arm[0] == "aim")
    action = _arm_action(aim_arm, explorer, {"width": 100, "height": 80}, (100, 80))
    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    decision = policy._decision(action, "cpu_aim").decision
    assert decision.plan.actions == [{"action": "mouse_move", "x": action["x"],
        "y": action["y"], "duration": .2}]


def test_initial_cpu_exploration_excludes_lifecycle_keys_and_respects_discrete_controls():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    arrows = {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"}
    controls = SimpleNamespace(allowed_keys=arrows | {"0"}, lifecycle_keys={"r"},
        start_keys=(), restart_keys=("r",), allow_clicks=False,
        input_semantics={})
    player = SimpleNamespace(controls=controls,
        context=SimpleNamespace(control_notes=("Use the arrow keys for one grid step "
            "per press. Press R to restart when the battery reaches 0.")))
    game = SimpleNamespace(player=player, game_rules="Turn based game", width=1600,
        height=1000, game_name="test")
    context = SimpleNamespace(game=game, episode_id="test-episode")
    policy = GcaV4Policy({"gcav4_backend": "cpu"})

    asyncio.run(policy.activate(context))

    assert "r" in policy._allowed_keys
    assert "0" in policy._allowed_keys
    assert policy.strategy_controls()[0] == arrows | {"0"}
    assert all("r" not in arm[-1] for arm in policy.explorer.arms if arm[0] == "keys")
    assert {("keys", (key,)) for key in arrows} <= set(policy.explorer.arms)
    assert ("keys", ("0",)) in policy.explorer.arms
    assert not any(arm[0] == "keys" and len(arm[1]) > 1
        for arm in policy.explorer.arms)


def test_shared_lifecycle_gameplay_key_remains_in_gameplay_pool():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    controls = SimpleNamespace(allowed_keys={"ArrowRight", "r"},
        lifecycle_keys={"r", "Space"}, start_keys=("Space",),
        restart_keys=("r",), allow_clicks=False, input_semantics={})
    player = SimpleNamespace(controls=controls,
        context=SimpleNamespace(control_notes="Use ArrowRight and R to move/fire. "
            "Press R to restart; press Space to start."))
    policy = GcaV4Policy({"gcav4_backend": "cpu"})

    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
        width=300, height=200))))

    assert {"ArrowRight", "r"} <= policy._gameplay_keys
    assert "Space" not in policy._gameplay_keys
    assert policy.strategy_controls()[0] == {"ArrowRight", "r"}
    assert ("keys", ("r",)) in policy.explorer.arms


def test_v4_runtime_gameplay_controls_are_not_removed_by_partial_text_description():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    controls = SimpleNamespace(allowed_keys={"ArrowLeft", "ArrowRight", "Space", "x"},
        lifecycle_keys=set(), start_keys=(), restart_keys=(), allow_clicks=False,
        input_semantics={})
    player = SimpleNamespace(controls=controls,
        context=SimpleNamespace(control_notes="Use the arrow keys to move."))
    game = SimpleNamespace(player=player, game_rules="Move and interact", width=320,
        height=240, game_name="test")
    policy = GcaV4Policy({"gcav4_backend": "cpu"})

    asyncio.run(policy.activate(SimpleNamespace(game=game, episode_id="controls")))

    assert policy.strategy_controls()[0] == {"ArrowLeft", "ArrowRight", "Space", "x"}
    assert {("keys", (key,)) for key in policy.strategy_controls()[0]} <= set(policy.explorer.arms)
    asyncio.run(policy.finish_episode())


def test_v4_debug_capture_failure_does_not_abort_decision():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._last_observation_time = 0
    policy.debug_dump_writer = SimpleNamespace(capture_observation=lambda _obs:
        (_ for _ in ()).throw(RuntimeError("debug storage unavailable")))
    async def decide_native(_obs):
        return "decision"

    policy._decide_native = decide_native

    assert asyncio.run(policy.decide(SimpleNamespace(t=1))) == "decision"


def test_v4_debug_writer_shutdown_is_detached_from_decision_and_joined_at_finish():
    import asyncio
    import threading
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        events = []
        policy._emit_debug_event = lambda kind, payload: events.append((kind, dict(payload)))
        close_started = threading.Event()
        release_close = threading.Event()

        class Writer:
            def capture_observation(self, _observation):
                raise OSError("debug storage unavailable")

            def close(self):
                close_started.set()
                release_close.wait(1.0)

        async def decide_native(_observation):
            return "decision"

        policy.debug_dump_writer = Writer()
        policy._decide_native = decide_native
        result = await asyncio.wait_for(policy.decide(SimpleNamespace(t=1)), .05)
        assert result == "decision"
        assert await asyncio.to_thread(close_started.wait, .5)
        assert policy.debug_dump_writer is None
        release_close.set()
        await policy.finish_episode()
        assert not policy._writer_cleanup_tasks

    asyncio.run(exercise())


def test_v4_finish_episode_releases_ocr_and_debug_writer_when_strategy_close_fails():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        closed = []

        async def fail_close(_policy):
            raise RuntimeError("strategy shutdown failed")

        async def ocr_work():
            closed.append("ocr")

        policy.strategy.close = fail_close
        policy._ocr_task = asyncio.create_task(ocr_work())
        await asyncio.sleep(0)
        policy.debug_dump_writer = SimpleNamespace(close=lambda: closed.append("debug"))
        try:
            await policy.finish_episode()
        except RuntimeError as exc:
            assert str(exc) == "strategy shutdown failed"
        else:
            raise AssertionError("strategy shutdown failure was swallowed")
        assert closed == ["ocr", "debug"]
        assert policy.debug_dump_writer is None
        assert policy._ocr_task is None

    asyncio.run(exercise())


def test_v4_reactivation_finalizes_previous_episode_before_reset():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        context = SimpleNamespace(game=SimpleNamespace(player=SimpleNamespace(
            controls=SimpleNamespace(allowed_keys={"ArrowRight"}, lifecycle_keys=set(),
                start_keys=(), restart_keys=(), allow_clicks=False),
            context=SimpleNamespace(control_notes="Move right.")), game_rules="Move right.",
            width=320, height=240), episode_id="first")
        await policy.activate(context)
        events = []
        original_close = policy.strategy.close

        async def close_then_record(owner):
            await original_close(owner)
            events.append(("strategy", owner._last_score))

        policy.strategy.close = close_then_record
        policy._last_score = 17
        await policy.activate(SimpleNamespace(episode_id="second"))
        assert events == [("strategy", 17)]
        assert policy._last_score is None
        await policy.finish_episode()

    asyncio.run(exercise())


def test_v4_reactivation_proceeds_after_finalization_error_and_cleanup():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight"}, lifecycle_keys=set(),
            start_keys=(), restart_keys=(), allow_clicks=False)
        context = SimpleNamespace(game=SimpleNamespace(
            player=SimpleNamespace(controls=controls,
                context=SimpleNamespace(control_notes="Move right.")),
            game_rules="Move right.", width=320, height=240), episode_id="first")
        await policy.activate(context)
        finished = []

        async def fail_after_release(_owner):
            finished.append("strategy")
            raise RuntimeError("finalization failed after release")

        policy.strategy.close = fail_after_release
        await policy.activate(SimpleNamespace(game=context.game, episode_id="second"))
        assert finished == ["strategy"]
        assert policy._context is not context
        assert policy._context.episode_id == "second"
        await policy.finish_episode()

    asyncio.run(exercise())


def test_v4_activation_failure_closes_client_and_episode_resources(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    import agents._gcav4.debug_dump as debug_dump

    closed = []

    class Writer:
        def __init__(self, *_args, **_kwargs):
            pass

        def close(self):
            closed.append("writer")

    class Client:
        debug_writer = None

        async def activate(self, *_args, **_kwargs):
            raise RuntimeError("client activation failed")

        async def close(self):
            closed.append("client")

    monkeypatch.setattr(debug_dump, "AsyncDebugDumpWriter", Writer)
    policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_debug": True})
    policy.client = Client()
    controls = SimpleNamespace(allowed_keys={"ArrowRight"}, lifecycle_keys=set(),
        start_keys=(), restart_keys=(), allow_clicks=False)
    game = SimpleNamespace(player=SimpleNamespace(controls=controls,
        context=SimpleNamespace(control_notes="Move right.")), game_rules="Move right.",
        width=320, height=240, game_id="activation-test")

    try:
        asyncio.run(policy.activate(SimpleNamespace(game=game, episode_id="activation")))
    except RuntimeError as exc:
        assert str(exc) == "client activation failed"
    else:
        raise AssertionError("client activation failure was swallowed")
    assert closed == ["writer", "client"]


def test_v4_ocr_shutdown_terminates_owned_tesseract_process(monkeypatch):
    import asyncio
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})

        class Process:
            def __init__(self):
                self.returncode = None
                self.terminated = False
                self.done = asyncio.Event()

            async def communicate(self, _data):
                await self.done.wait()
                return b"", b""

            def terminate(self):
                self.terminated = True
                self.returncode = -15
                self.done.set()

            def kill(self):
                self.returncode = -9
                self.done.set()

            async def wait(self):
                return self.returncode

        process = Process()
        events = []
        policy._emit_debug_event = lambda kind, payload: events.append((kind, dict(payload)))

        async def create_process(*_args, **_kwargs):
            return process

        monkeypatch.setattr("agents._gcav4.gameplay.asyncio.create_subprocess_exec",
            create_process)
        policy._ocr_task = asyncio.create_task(policy._tesseract_async(_frame(), "tesseract"))
        policy._ocr_source = "ocr-source"
        await asyncio.sleep(0)
        await asyncio.sleep(0)
        policy._ocr_process = process
        await policy._cancel_lifecycle_ocr()
        assert process.terminated
        assert policy._ocr_task is None
        assert policy._ocr_process is None
        terminal = [payload for kind, payload in events
            if kind == "gcav4.lifecycle_ocr" and payload.get("state") == "cancelled"]
        assert len(terminal) == 1
        assert terminal[0]["source_observation_id"] == "ocr-source"

    asyncio.run(exercise())


def test_v4_harvesting_cancelled_ocr_emits_one_terminal_event_and_clears_state():
    import asyncio
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        events = []
        policy._emit_debug_event = lambda kind, payload: events.append((kind, dict(payload)))

        async def cancelled_ocr():
            raise asyncio.CancelledError()

        task = asyncio.create_task(cancelled_ocr())
        await asyncio.sleep(0)
        policy._ocr_task = task
        policy._ocr_source = "cancelled-source"
        policy._ocr_timestamp_s = 3.5
        policy._harvest_lifecycle_ocr()
        policy._harvest_lifecycle_ocr()

        terminal = [payload for kind, payload in events
            if kind == "gcav4.lifecycle_ocr" and payload.get("state") in
                {"completed", "failed", "cancelled"}]
        assert len(terminal) == 1
        assert terminal[0]["state"] == "cancelled"
        assert terminal[0]["source_observation_id"] == "cancelled-source"
        assert policy._ocr_task is None
        assert policy._ocr_source is None

    asyncio.run(exercise())


def test_v4_client_close_runs_even_when_episode_finalization_fails():
    import asyncio
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        closed = []

        async def fail_finish():
            raise RuntimeError("episode finalization failed")

        async def close_client():
            closed.append(True)

        policy.finish_episode = fail_finish
        policy.client = type("Client", (), {"close": lambda self: close_client()})()
        try:
            await policy.close()
        except RuntimeError as exc:
            assert str(exc) == "episode finalization failed"
        else:
            raise AssertionError("episode finalization failure was swallowed")
        assert closed == [True]

    asyncio.run(exercise())


def test_episode_activation_passes_context_episode_id_to_explorer():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    controls = SimpleNamespace(allowed_keys={"ArrowRight"}, lifecycle_keys=set(),
        start_keys=(), restart_keys=(), allow_clicks=False)
    game = SimpleNamespace(player=SimpleNamespace(controls=controls),
        game_rules="Move right", width=320, height=240)
    policy = GcaV4Policy({"gcav4_backend": "cpu"})

    policy._activate_episode(SimpleNamespace(episode_id="episode-context"), game,
        SimpleNamespace(control_notes=""))

    assert policy.explorer.last_episode_id == "episode-context"


def test_action_feedback_status_preserves_unavailable_pending_and_failures():
    from agents._gcav4.gameplay import _physical_status
    from harnesses.base import ActionOutcome, HarnessObservation

    assert _physical_status(HarnessObservation(0, 0)) == "unavailable"
    assert _physical_status(HarnessObservation(0, 0,
        action_outcome=ActionOutcome(program_status="running", completed=False))) == "pending"
    assert _physical_status(HarnessObservation(0, 0,
        action_outcome=ActionOutcome(program_status="completed"))) == "completed"
    assert _physical_status(HarnessObservation(0, 0,
        action_outcome=ActionOutcome(program_status="interrupted", completed=False))) == "failed"


def test_lifecycle_wait_preserves_pending_recovery_action_feedback():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import ActionOutcome, HarnessObservation

    class Lifecycle:
        def __init__(self):
            self.calls = []

        def observe(self, *_args, **kwargs):
            self.calls.append(kwargs)
            if len(self.calls) == 1:
                return StartRestartDecision("start", True,
                    action={"keys": ["Space"], "duration_ms": 100},
                    attempt_id="lifecycle-start")
            if len(self.calls) == 2:
                return StartRestartDecision("start", True,
                    reason="waiting for prior native execution")
            return StartRestartDecision("active", False,
                reason="active screen transition confirmed", transition_confirmed=True)

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
            allow_clicks=False, start_keys=("Space",), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move.", width=300, height=200)))
        lifecycle = Lifecycle()
        policy._start_restart = lifecycle
        policy._tesseract_executable = None
        recovery_events = []
        policy._emit_debug_event = lambda kind, payload: (
            recovery_events.append(payload) if kind == "gca_v4.lifecycle_recovery" else None)

        def obs(t, status=None, attempt_id="lifecycle-start"):
            outcome = None if status is None else ActionOutcome(program_status=status,
                completed=status == "completed", execution_events=({
                    "gca_action_id": attempt_id, "execution_id": "adapter-lifecycle",
                    "state": status},))
            return HarnessObservation(int(t * 10), t, image_bytes=_frame(),
                observation_id=f"obs-{t}", action_outcome=outcome)

        try:
            started = await policy.decide(obs(0.4))
            assert started.decision.note == "lifecycle_recovery"
            attempt_id = policy._last_native_action["attempt_id"]

            waiting = await policy.decide(obs(0.6, "running", attempt_id))
            assert waiting.decision.note == "lifecycle_wait"
            assert lifecycle.calls[1]["previous_execution_attempt_id"] == attempt_id
            assert lifecycle.calls[1]["previous_execution_pending"] is True

            handed_off = await policy.decide(obs(0.8, "completed", attempt_id))
            assert lifecycle.calls[2]["previous_execution_attempt_id"] == attempt_id
            assert lifecycle.calls[2]["previous_execution_status"] == "completed"
            assert handed_off.decision.note != "lifecycle_wait"
            assert [event["state"] for event in recovery_events] == ["selected", "handoff"]
        finally:
            await policy.finish_episode()

    asyncio.run(exercise())


def test_behavior_feedback_is_correlated_and_keeps_unresolved_movement():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.observe(_frame(), 1.0)
    cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="move-1")
    assert cpu.observe(_frame((165, 100)), 1.2, previous_step=_step("ArrowRight"),
        previous_action_id="other-action", physical="completed") is None
    assert cpu.pending is not None and cpu.pending.action_id == "move-1"
    result = cpu.observe(_frame((165, 100)), 1.3, previous_step=_step("ArrowRight"),
        previous_action_id="move-1", physical="failed")
    assert result["outcome"] == "execution_failed"
    assert cpu.pending is None


def test_tesseract_active_result_requires_current_or_visually_matching_frame():
    from io import BytesIO
    from PIL import Image

    from agents._gcav4.start_restart import StartRestart

    source = _frame()
    with Image.open(BytesIO(source)) as source_image:
        equivalent = source_image.convert("RGB")
    different = Image.new("RGB", (300, 200), "purple")
    result = {"state": "active", "text": "Score: 4"}
    current_observation = StartRestart._external_recognition(result, "same-frame", None,
        different, "same-frame", .8, 1.0, 1.5)
    equivalent_observation = StartRestart._external_recognition(result, "old-frame",
        source, equivalent, "current-frame", .8, 1.0, 1.5)
    delayed_different_frame = StartRestart._external_recognition(result, "old-frame",
        source, different,
        "current-frame", .8, 1.0, 1.5)
    stale = StartRestart._external_recognition(result, "old-frame", source, different,
        "current-frame", .8, 1.0, 3.0)
    assert current_observation is not None and current_observation.state == "active"
    assert equivalent_observation is not None and equivalent_observation.state == "active"
    assert delayed_different_frame is None
    assert stale is None

    output = BytesIO()
    different.save(output, format="PNG")
    controller = StartRestart(asynchronous_ocr=True)
    controller.state = "restart"
    controller._has_been_active = True
    controller._recovery_from = different.copy()
    controller._recovery_screen_image = different.copy()
    controller._recovery_context_initialized = True
    controller._previous_attempt = {"attempt_id": "restart-attempt", "state": "restart",
        "action": {"keys": ["Space"]}, "screen_reference": equivalent}
    transition = controller.observe(output.getvalue(), elapsed_s=1.5,
        observation_id="current-frame", allowed_keys=("Space",),
        restart_keys=("Space",), previous_execution_status="completed",
        previous_execution_attempt_id="restart-attempt",
        previous_execution_dispatched=True, lifecycle_ocr=result,
        lifecycle_ocr_observation_id="old-frame", lifecycle_ocr_image_bytes=source,
        lifecycle_ocr_source_timestamp_s=1.0)
    assert transition.state == "restart"
    assert not transition.transition_confirmed


def test_tesseract_uses_sparse_text_tsv_and_cpu_safe_timeout(monkeypatch):
    from types import SimpleNamespace

    from agents._gcav4.gameplay import GcaV4GameplayMixin

    called = {}

    def fake_run(command, **kwargs):
        called.update(command=command, timeout=kwargs["timeout"])
        output = ("level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\t"
            "top\twidth\theight\tconf\ttext\n5\t1\t1\t1\t1\t1\t10\t10\t40\t10\t90\tScore:\n"
            "5\t1\t1\t1\t1\t2\t55\t10\t10\t10\t90\t4\n").encode()
        return SimpleNamespace(returncode=0, stdout=output, stderr=b"")

    monkeypatch.setattr("agents._gcav4.gameplay.subprocess.run", fake_run)
    result = GcaV4GameplayMixin._tesseract(_frame(), "/usr/bin/tesseract")
    assert result["state"] == "active"
    assert called["command"][called["command"].index("--psm") + 1] == "11"
    assert called["timeout"] == 8.0


def test_lifecycle_attempt_id_correlates_physical_feedback_and_active_transition():
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0, observation_id="start-1",
        allowed_keys=("Space",), lifecycle_keys=("Space",), start_keys=("Space",),
        lifecycle_ocr={"state": "start", "text": "Press Space to Begin",
            "start_key": "Space"}, lifecycle_ocr_observation_id="start-1")
    assert start.action is not None and start.attempt_id
    transition = controller.observe(_frame(), elapsed_s=.2, observation_id="active-1",
        allowed_keys=("Space",), lifecycle_keys=("Space",), start_keys=("Space",),
        previous_execution_status="completed", previous_execution_attempt_id=start.attempt_id,
        previous_execution_dispatched=True,
        lifecycle_ocr={"state": "active", "text": "Score: 0"},
        lifecycle_ocr_observation_id="active-1", lifecycle_ocr_source_timestamp_s=.2)
    assert transition.state == "active" and transition.transition_confirmed


def test_completed_restart_input_hands_off_on_first_fresh_active_observation():
    from io import BytesIO
    from PIL import Image

    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    controller.state = "restart"
    controller._has_been_active = True
    source_screen = Image.open(BytesIO(_frame())).convert("RGB")
    controller._recovery_from = Image.new("RGB", source_screen.size)
    controller._previous_attempt = {"attempt_id": "restart-attempt", "state": "restart",
        "action": {"keys": ["Space"]}, "screen_reference": source_screen}
    transition = controller.observe(_frame(), elapsed_s=.4, observation_id="restarted",
        allowed_keys=("Space",), lifecycle_keys=("Space",), restart_keys=("Space",),
        previous_execution_status="completed",
        previous_execution_attempt_id="restart-attempt",
        previous_execution_dispatched=True,
        lifecycle_ocr={"state": "active", "text": "Score: 1"},
        lifecycle_ocr_observation_id="restarted", lifecycle_ocr_source_timestamp_s=.4)
    assert transition.state == "active" and transition.transition_confirmed
    saved = controller.successful_lifecycle_actions[0]
    assert saved["state"] == "restart"
    assert saved["screen_reference"] is source_screen


def test_successful_lifecycle_reference_retains_originating_recovery_state():
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import LifecycleRecognition, StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    controller.state = "restart"
    controller._recovery_from = Image.open(BytesIO(_frame())).convert("RGB")
    controller._last_confirmed_action = {"action": {"keys": ["Space"]},
        "state": "restart", "screen_reference": controller._recovery_from}
    controller._confirm_active_handoff(controller._recovery_from, 1.0)

    assert controller.successful_lifecycle_actions[0]["state"] == "restart"
    controller.state = "restart"
    reused = controller._apply_visual_reference(LifecycleRecognition("unknown", ""),
        controller.successful_lifecycle_actions[0]["screen_reference"])
    assert reused.state == "restart"
    assert controller._matched_recovery_reference["action"] == {"keys": ["Space"]}


def test_only_qualified_recovery_references_compete_for_best_match(monkeypatch):
    from types import SimpleNamespace
    from PIL import Image
    from agents._gcav4 import observation_tools
    from agents._gcav4.start_restart import LifecycleRecognition, StartRestart

    controller = StartRestart()
    rejected, accepted = Image.new("RGB", (8, 8)), Image.new("RGB", (8, 8))
    controller.successful_lifecycle_actions = [
        {"screen_reference": rejected, "source_observation_id": "source-1", "state": "start"},
        {"screen_reference": accepted, "source_observation_id": "source-2", "state": "restart"},
    ]
    requests = []
    def match(request):
        requests.append(request)
        return SimpleNamespace(status=("uncertain" if request.reference is rejected else "found"),
            measurements={
                "matches": True, "similarity": .96})
    monkeypatch.setattr(observation_tools, "MatchVisualReference", match)

    assert controller._apply_visual_reference(LifecycleRecognition("unknown", ""),
        Image.new("RGB", (8, 8)), observation_id="current-obs", elapsed_s=2.0).state == "restart"
    assert requests[0].source.observation_id == "current-obs"
    assert requests[0].source.timestamp_s == 2.0
    assert requests[0].source.related_observation_ids == ("source-1", "source-2")
    assert controller.last_visual_reference_matches == (
        {"source_observation_id": "current-obs", "reference_observation_id": "source-1",
            "status": "uncertain", "similarity": .96, "matches": True},
        {"source_observation_id": "current-obs", "reference_observation_id": "source-2",
            "status": "found", "similarity": .96, "matches": True})


def test_lifecycle_stability_supplies_observation_ids_and_requires_measured_status(monkeypatch):
    from PIL import Image
    from types import SimpleNamespace
    from agents._gcav4 import observation_tools
    from agents._gcav4.start_restart import StartRestart

    requests = []
    monkeypatch.setattr(observation_tools, "DetectScreenStability", lambda request:
        requests.append(request) or SimpleNamespace(status="uncertain",
            measurements={"is_stable": True}))
    controller = StartRestart(sample_interval_s=0)
    controller._samples = [(0.0, Image.new("RGB", (8, 8)), "obs-1"),
        (0.1, Image.new("RGB", (8, 8)), "obs-2")]

    assert controller._stable(Image.new("RGB", (8, 8)), .2, "obs-3") is False
    assert requests[0].observation_ids == ("obs-1", "obs-2", "obs-3")


def test_lifecycle_stability_requires_distinct_source_observations():
    from PIL import Image

    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(sample_interval_s=0)
    frame = Image.new("RGB", (8, 8))
    assert not controller._stable(frame, 0., "obs-1")
    assert not controller._stable(frame, .1, "obs-1")
    assert not controller._stable(frame, .2, "obs-1")


def test_cached_visual_reference_metrics_match_historical_tile_metrics():
    import numpy as np
    from PIL import Image
    from agents._gcav4.observation_tools import (visual_reference_metrics,
        visual_reference_thumbnail)
    from agents._gcav4.start_restart import _localized_similarity, _screen_similarity

    first = Image.fromarray(np.random.default_rng(11).integers(
        0, 256, (180, 320, 3), dtype=np.uint8), "RGB")
    second = Image.fromarray(np.random.default_rng(12).integers(
        0, 256, (180, 320, 3), dtype=np.uint8), "RGB")
    global_score, localized_score = visual_reference_metrics(
        visual_reference_thumbnail(first), visual_reference_thumbnail(second))

    assert global_score == _screen_similarity(first, second)
    assert localized_score == pytest.approx(_localized_similarity(first, second), abs=1e-12)


def test_visual_recovery_references_are_skipped_for_confirmed_active_screen(
        monkeypatch):
    from agents._gcav4 import observation_tools
    from agents._gcav4.start_restart import LifecycleRecognition, StartRestart

    def unexpected_match(_request):
        raise AssertionError("known lifecycle state must not scan recovery references")

    monkeypatch.setattr(observation_tools, "MatchVisualReference", unexpected_match)
    controller = StartRestart()
    controller.successful_lifecycle_actions = [{"screen_reference": object(), "state": "start"}]
    controller._matched_recovery_reference = controller.successful_lifecycle_actions[0]

    recognized = LifecycleRecognition("active", "Score: 0")
    assert controller._apply_visual_reference(recognized, object()) is recognized
    assert controller._matched_recovery_reference is None


def test_stale_active_lifecycle_state_does_not_mark_start_reference_frame_active(
        monkeypatch):
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart
    import agents._gcav4.start_restart as lifecycle_module

    monkeypatch.setattr(lifecycle_module, "_visual_similarity", lambda _a, _b: .99)
    frame = _frame()
    image = Image.open(BytesIO(frame)).convert("RGB")
    controller = StartRestart(asynchronous_ocr=True)
    controller.state = "active"
    controller._reference_start = image.copy()

    decision = controller.observe(frame, elapsed_s=1.0, observation_id="obs-current",
        decoded_image=image)

    assert decision.state == "active"
    assert decision.active_observation_id is None
    assert decision.start_reference_similarity == pytest.approx(.99)


def test_stale_source_active_ocr_does_not_override_current_start_reference(monkeypatch):
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import LifecycleRecognition, StartRestart
    import agents._gcav4.start_restart as lifecycle_module

    monkeypatch.setattr(lifecycle_module, "_visual_similarity", lambda _a, _b: .99)
    monkeypatch.setattr(StartRestart, "_external_recognition",
        lambda *_args, **_kwargs: LifecycleRecognition("active", "Score: 1"))
    frame = _frame()
    image = Image.open(BytesIO(frame)).convert("RGB")
    controller = StartRestart(asynchronous_ocr=True)
    controller.state = "active"
    controller._reference_start = image.copy()

    decision = controller.observe(frame, elapsed_s=1.0, observation_id="obs-current",
        lifecycle_ocr={"state": "active", "text": "Score: 1"},
        lifecycle_ocr_observation_id="obs-older", decoded_image=image)

    assert decision.active_evidence_current is False
    assert decision.active_observation_id is None


def test_obsolete_guidance_merges_by_descriptor_and_keeps_current_conflicting_action():
    from agents._gcav4.strategy import Strategy

    current = [{"behaviour": "collect",
        "target": {"colour": "blue", "shape": "rectangular", "size": "small"},
        "priority": .8}]
    obsolete = [{"behaviour": "avoid",
        "target": {"colour": "blue", "shape": "rectangular", "size": "small"},
        "priority": .95}, {"behaviour": "collect",
        "target": {"colour": "orange", "shape": "round", "size": "small"},
        "priority": .5}]

    merged = Strategy._merge_obsolete_guidance(current, obsolete,
        current_objects={"new-id": {"colour": "blue", "shape": "rectangular",
            "size": "small", "behaviour": "collect", "priority": .8}},
        current_aliases={"new-alias": "new-id"},
        obsolete_objects={"old-id": {"colour": "blue", "shape": "rectangular",
            "size": "small", "behaviour": "avoid", "priority": .95},
            "other": {"colour": "orange", "shape": "round", "size": "small",
                "behaviour": "collect", "priority": .5}},
        obsolete_aliases={"old-alias": "old-id"})

    assert [(row["behaviour"], row["target"]["colour"]) for row in merged] == [
        ("collect", "blue"), ("collect", "orange")]


def test_visual_only_cpu_reward_is_reported_as_visual_learning_update():
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer(reward_settle_s=0.0)
    arm = explorer.arms[1]
    explorer.record_execution_attempt("visual-only", arm)
    explorer._credit_execution_reward("visual-only", arm, .7,
        component="visual", evidence_id="visual-observation")
    explorer.mark_execution_terminal("visual-only", arm, completed_at_s=1.0)
    event = explorer.finalize_execution_rewards(now_s=1.0, force=True)[0]

    assert explorer.visual_update_counts[arm] == 1
    assert explorer._choose(candidates=[arm]) == arm
    assert event["learning_updated"] is False
    assert event["visual_learning_updated"] is True


def test_gameplay_ucb_score_uses_visual_reward_statistics():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    arm = ("keys", ("ArrowRight",))
    policy.explorer.arms = [arm]
    policy.explorer.execution_counts[arm] = 2
    policy.explorer.stats[arm] = [0.0, 0.0]
    policy.explorer.visual_stats[arm] = [0.0, 0.0]
    policy.explorer.visual_update_counts[arm] = 0
    without_visual_evidence = policy._ucb_scores()[arm]

    policy.explorer.visual_stats[arm] = [0.8, 1.0]
    policy.explorer.visual_update_counts[arm] = 1
    with_visual_evidence = policy._ucb_scores()[arm]

    assert with_visual_evidence == pytest.approx(without_visual_evidence + 0.06)


def test_v4_decision_carries_distinct_gameplay_and_lifecycle_permissions():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._gameplay_keys = {"ArrowRight"}
    policy._lifecycle_keys = ("Space",)
    policy._start_keys = ()
    policy._restart_keys = ()
    policy._allow_mouse = False
    policy._lifecycle_state = "active"

    decision = policy._decision({"keys": ["ArrowRight"], "duration_ms": 200},
        "ucb_exploration").decision

    assert decision.provider_metadata["gcav4_control_permissions"] == {
        "gameplay_keys": ["ArrowRight"], "lifecycle_keys": ["Space"],
        "allow_mouse": False, "mouse_buttons": []}


def test_behaviour_outcome_payload_keeps_action_and_source_observation_ids():
    from agents._gcav4.gameplay import GcaV4GameplayMixin

    payload = GcaV4GameplayMixin._behaviour_outcome_payload(
        {"state": "outcome", "outcome": "reached"},
        action_id="action-7", source_observation_id="obs-9")

    assert payload["action_id"] == "action-7"
    assert payload["source_observation_id"] == "obs-9"


def test_lifecycle_observation_reuses_already_decoded_screenshot(monkeypatch):
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart

    def unexpected_open(*_args, **_kwargs):
        raise AssertionError("screenshot should not be decoded twice")

    monkeypatch.setattr(Image, "open", unexpected_open)
    controller = StartRestart()
    result = controller.observe(b"already-decoded", elapsed_s=0,
        observation_id="decoded", decoded_image=Image.new("RGB", (16, 12)))
    assert result.state == "unknown"


def test_recovery_candidate_keeps_highest_priority_when_already_recognized():
    from agents._gcav4.start_restart import LifecycleRecognition, StartRestart

    recognition = LifecycleRecognition("start", "", start_key="Space",
        alternative_start_keys=("Enter",))
    candidates = StartRestart._build_candidates(recognition, allowed_keys=("Space", "Enter"),
        lifecycle_keys=(), start_keys=(), restart_keys=(), allow_mouse=False,
        instructions="", preferred_action={"keys": ["Enter"], "duration_ms": 100})
    assert candidates[0]["keys"] == ["Enter"]
    assert sum(row["keys"] == ["Enter"] for row in candidates) == 1


def test_changed_screen_after_completed_recovery_synchronizes_active_state():
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0.0, observation_id="handoff-start",
        allowed_keys=("Space",), start_keys=("Space",),
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"}, lifecycle_ocr_observation_id="handoff-start")
    assert start.action is not None
    image = Image.new("RGB", (640, 640), (0, 0, 0))
    output = BytesIO()
    image.save(output, format="PNG")

    transition = controller.observe(output.getvalue(), elapsed_s=.2,
        observation_id="handoff-changed", allowed_keys=("Space",),
        start_keys=("Space",), previous_execution_status="completed",
        previous_execution_attempt_id=start.attempt_id,
        previous_execution_action=start.action, previous_execution_dispatched=True)

    assert transition.state == controller.state == "active"
    assert transition.transition_confirmed and not transition.owns_input
    assert controller._previous_attempt is None
    assert controller._deferred_execution_feedback is None
    assert controller._candidates == []
    assert controller._recovery_attempt_history == []
    next_observation = controller.observe(output.getvalue(), elapsed_s=.4,
        observation_id="handoff-next", allowed_keys=("Space",), start_keys=("Space",))
    assert next_observation.state == "active" and not next_observation.owns_input


def test_dispatched_lifecycle_input_and_changed_screen_confirm_gameplay_handoff():
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0.0, observation_id="dispatch-start",
        allowed_keys=("Space",), start_keys=("Space",),
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"}, lifecycle_ocr_observation_id="dispatch-start")
    changed = Image.new("RGB", (640, 640), (12, 24, 36))
    output = BytesIO()
    changed.save(output, format="PNG")

    transition = controller.observe(output.getvalue(), elapsed_s=.4,
        observation_id="dispatch-gameplay", allowed_keys=("Space",),
        start_keys=("Space",), previous_execution_status="pending",
        previous_execution_attempt_id=start.attempt_id,
        previous_execution_action=start.action, previous_execution_dispatched=True)

    assert transition.state == controller.state == "active"
    assert transition.transition_confirmed and not transition.owns_input


def test_changed_screen_after_unlinked_completion_does_not_confirm_lifecycle_handoff():
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0.0, observation_id="unlinked-start",
        allowed_keys=("Space",), start_keys=("Space",),
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"}, lifecycle_ocr_observation_id="unlinked-start")
    changed = Image.new("RGB", (640, 640), (12, 24, 36))
    output = BytesIO()
    changed.save(output, format="PNG")

    transition = controller.observe(output.getvalue(), elapsed_s=.4,
        observation_id="unlinked-gameplay", allowed_keys=("Space",),
        start_keys=("Space",), previous_execution_status="completed",
        previous_execution_attempt_id=start.attempt_id,
        previous_execution_action=start.action, previous_execution_dispatched=False)

    assert transition.state != "active"
    assert not transition.transition_confirmed


def test_stale_confirmed_lifecycle_dispatch_cannot_authorize_later_attempt():
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0.0, observation_id="stale-start",
        allowed_keys=("Space",), start_keys=("Space",),
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"}, lifecycle_ocr_observation_id="stale-start")
    controller.observe(_frame(), elapsed_s=.2, observation_id="stale-retry",
        allowed_keys=("Space",), start_keys=("Space",),
        previous_execution_status="completed",
        previous_execution_attempt_id=start.attempt_id,
        previous_execution_action=start.action, previous_execution_dispatched=True)
    changed = Image.new("RGB", (640, 640), (12, 24, 36))
    output = BytesIO()
    changed.save(output, format="PNG")

    transition = controller.observe(output.getvalue(), elapsed_s=.4,
        observation_id="stale-changed", allowed_keys=("Space",), start_keys=("Space",),
        previous_execution_status="completed", previous_execution_attempt_id="unmatched",
        previous_execution_action={"keys": ["Space"]}, previous_execution_dispatched=False)

    assert transition.state != "active"
    assert not transition.transition_confirmed


def test_initial_exploration_motion_localization_uses_confirmed_displacement():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.bootstrap_movement_bindings = {"ArrowRight": "right"}
    controller.now = 1.0
    assert controller.dispatched(_step("ArrowRight"), (), action_id="explore-1")
    calls = []
    candidate = Object(7, (42, 50), 8, .9, (4, 0), bbox=(38, 46, 8, 8))
    controller._motion_player = lambda frame, keys, action_interval=None: (
        calls.append((tuple(keys), action_interval)) or candidate)

    controller.observe(_frame(), 1.2, previous_step=_step("ArrowRight"),
        previous_action_id="explore-1", physical="completed", observation_id="obs-2",
        localization_eligible=True)

    assert calls == [(('ArrowRight',), (1.0, 1.1))]
    assert controller.player is candidate
    assert controller.localization_source == "action_correlated"


def test_initial_exploration_keeps_action_interval_until_execution_completes():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.bootstrap_movement_bindings = {"ArrowRight": "right"}
    controller.now = 1.0
    assert controller.dispatched(_step("ArrowRight"), (), action_id="explore-pending")
    calls = []
    controller._motion_player = lambda frame, keys, action_interval=None: (
        calls.append((tuple(keys), action_interval)) or None)

    controller.observe(_frame(), 1.2, previous_step=_step("ArrowRight"),
        previous_action_id="explore-pending", physical="pending",
        observation_id="obs-pending", localization_eligible=True)

    assert controller.action_intervals["explore-pending"] == (1.0, 1.1)
    assert calls[-1] == ((), None)

    controller.observe(_frame(), 1.4, previous_step=_step("ArrowRight"),
        previous_action_id="explore-pending", physical="completed",
        observation_id="obs-completed", localization_eligible=True)

    assert calls[-1] == (("ArrowRight",), (1.0, 1.1))
    assert "explore-pending" not in controller.action_intervals


def test_detector_spatial_component_merge_matches_pairwise_reference():
    import math
    from agents._gcav4.perception import Detector

    candidates = [
        ((5.8, 5.0), 10.0, 20, .9, (1, 1, 10, 10)),
        ((11.4, 5.0), 9.0, 10, .8, (6, 1, 10, 10)),
        ((17.0, 5.0), 8.0, 5, .7, (12, 1, 10, 10)),
        ((80.0, 80.0), 10.0, 30, .95, (75, 75, 10, 10)),
        ((80.0, 80.0), 10.0, 25, .85, (75, 75, 10, 10)),
        ((5.0, 40.0), 80.0, 3, .7, (0, 35, 10, 10)),
        ((11.0, 40.0), 10.0, 2, .6, (5, 35, 10, 10)),
    ]
    pairwise = []
    for candidate in candidates:
        point, diameter, area, confidence, bbox = candidate
        match = next((index for index, prior in enumerate(pairwise)
            if math.dist(point, prior[0]) <= 6 and
            .15 <= diameter / max(1.0, prior[1]) <= 5.0 and
            bbox[0] < prior[4][0] + prior[4][2] and
            bbox[0] + bbox[2] > prior[4][0] and
            bbox[1] < prior[4][1] + prior[4][3] and
            bbox[1] + bbox[3] > prior[4][1]), None)
        if match is None:
            pairwise.append(candidate)
            continue
        old_point, old_diameter, old_area, old_confidence, old_bbox = pairwise[match]
        total_area = old_area + area
        center = tuple((old_point[axis] * old_area + point[axis] * area) /
            max(1, total_area) for axis in (0, 1))
        left, top = min(old_bbox[0], bbox[0]), min(old_bbox[1], bbox[1])
        right, bottom = max(old_bbox[0] + old_bbox[2], bbox[0] + bbox[2]), max(
            old_bbox[1] + old_bbox[3], bbox[1] + bbox[3])
        pairwise[match] = (center, max(old_diameter, diameter,
            math.dist(old_point, point) + min(old_diameter, diameter)),
            total_area, max(old_confidence, confidence),
            (left, top, right - left, bottom - top))

    assert Detector._merge_components(candidates, 3) == pairwise


def test_initial_exploration_keeps_motion_baseline_before_first_action():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    calls = []
    controller._motion_player = lambda frame, keys, action_interval=None: (
        calls.append((tuple(keys), action_interval)) or None)

    controller.observe(_frame(), 1.0, observation_id="initial-baseline",
        localization_eligible=True)

    assert calls == [((), None)]


def test_initial_exploration_ignores_unrecorded_completed_action_for_motion():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.bootstrap_movement_bindings = {"ArrowRight": "right"}
    calls = []
    controller._motion_player = lambda frame, keys, action_interval=None: (
        calls.append((tuple(keys), action_interval)) or None)

    controller.observe(_frame(), 1.2, previous_step=_step("ArrowRight"),
        previous_action_id="not-dispatched-here", physical="completed",
        observation_id="unrecorded-completion", localization_eligible=True)

    assert calls == [((), None)]


def test_visible_target_deduplication_limits_comparisons_to_nearby_candidates(monkeypatch):
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    calls = 0
    original = BehaviourController._same_physical_detection

    def counted(cls, *args):
        nonlocal calls
        calls += 1
        return original(*args)

    monkeypatch.setattr(BehaviourController, "_same_physical_detection",
        classmethod(counted))
    far_objects = [Object(index, (index * 24.0, 40.0), 8.0, .8, None,
        bbox=(index * 24.0 - 4, 36.0, 8.0, 8.0),
        appearance_signature=(1.0, .5, .25)) for index in range(180)]
    duplicate = Object(900, (0.5, 40.0), 8.0, .9, None,
        bbox=(-3.5, 36.0, 8.0, 8.0), appearance_signature=(1.0, .5, .25))

    merged = BehaviourController._deduplicate_visible_targets([
        ("collect", ("orange", None, "small"), far_objects, .5),
        ("approach", ("yellow", None, "small"), [duplicate], .8)])

    assert sum(len(row[2]) for row in merged) == len(far_objects)
    assert calls < 100


def test_visible_target_deduplication_preserves_shared_track_identity_across_distance():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    first = Object(17, (20.0, 30.0), 8.0, .8, None,
        bbox=(16, 26, 8, 8), detector_provenance=("green", None, None))
    second = Object(17, (420.0, 300.0), 8.0, .9, None,
        bbox=(416, 296, 8, 8), detector_provenance=("green", None, None))

    merged = BehaviourController._deduplicate_visible_targets([
        ("collect", ("green", None, "small"), [first], .5),
        ("avoid", ("green", None, "small"), [second], .8)])

    assert sum(len(row[2]) for row in merged) == 1
    assert merged[0][0] == "avoid"




def test_recovery_exhaustion_releases_input_for_cpu_exploration():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import HarnessObservation

    class ExhaustedLifecycle:
        def __init__(self):
            self.calls = 0

        def observe(self, *_args, **_kwargs):
            self.calls += 1
            return StartRestartDecision("start", False,
                reason="recovery candidates exhausted")

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowLeft"},
            allow_clicks=False, start_keys=("Space",), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move with arrow keys.", width=300, height=200)))
        lifecycle = ExhaustedLifecycle()
        policy._start_restart = lifecycle
        policy._harvest_lifecycle_ocr = lambda: None
        policy._submit_lifecycle_ocr = lambda *_args: None
        policy.behaviour.observe = lambda *_args, **_kwargs: None
        try:
            result = await policy.decide(HarnessObservation(1, .2, image_bytes=_frame(),
                observation_id="exhausted-1"))
            assert result.decision.note == "ucb_exploration"
            assert lifecycle.calls == 1
            assert policy._last_native_action["lifecycle"] is False
        finally:
            await policy.close()

    asyncio.run(exercise())


def test_exhausted_recovery_resumes_for_new_actionable_lifecycle_key():
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    controller.state = "start"
    controller._recovery_context_initialized = True
    controller._recovery_screen_generation = 3
    controller._recovery_screen_image = Image.open(BytesIO(_frame())).convert("RGB")
    controller._candidates = [{"keys": ["Space"], "duration_ms": 100}]
    controller._candidate_index = 1
    controller._recovery_attempt_history = [{"action": {"keys": ["Space"],
        "duration_ms": 100}, "status": "completed", "screen_generation": 3}]
    controller._last_recovery_observation_id = "exhausted-old"

    resumed = controller.observe(_frame(), elapsed_s=1.0,
        observation_id="exhausted-new", allowed_keys=("Space", "Enter"),
        start_keys=("Space", "Enter"),
        lifecycle_ocr={"state": "start", "text": "Press Enter to start",
            "start_key": "Enter"}, lifecycle_ocr_observation_id="exhausted-new")

    assert resumed.action["keys"] == ["Enter"]
    assert resumed.action["duration_ms"] == 100
    assert resumed.owns_input and resumed.attempt_id


def test_restart_instruction_alone_does_not_override_active_gameplay_evidence():
    from agents._gcav4.start_restart import _classify_lifecycle, _lifecycle_cues

    assert _lifecycle_cues("Press R to restart") == (False, False)
    assert _classify_lifecycle("Press R to restart", (), (300, 200)).state == "unknown"
    active = _classify_lifecycle("Score: 12 Lives: 3 Press R to restart",
        (), (300, 200))
    assert active.state == "active"
    assert active.restart_key == "r"
    assert _classify_lifecycle("Game over. Press R to restart", (),
        (300, 200)).state == "restart"


@pytest.mark.parametrize("initial_state", ["unknown", "active"])
def test_explicit_start_prompt_with_score_dispatches_supported_start_key(initial_state):
    from agents._gcav4.start_restart import _classify_lifecycle, StartRestart

    prompt = "Title Press Space to start Score: 12 Highscore: 25"
    recognized = _classify_lifecycle(prompt, (), (300, 200))
    assert recognized.state == "start"
    assert _classify_lifecycle("Score: 12 Press F to start firing", (),
        (300, 200)).state == "active"
    controller = StartRestart(asynchronous_ocr=True)
    controller.state = initial_state
    controller._has_been_active = initial_state == "active"
    decision = controller.observe(_frame(), elapsed_s=.2, observation_id="menu",
        allowed_keys=("ArrowRight",), start_keys=("Space",),
        lifecycle_ocr={"state": recognized.state, "text": prompt,
            "start_key": recognized.start_key}, lifecycle_ocr_observation_id="menu")
    assert decision.owns_input
    assert decision.action["keys"] == ["Space"]


def test_lifecycle_attempt_timeout_retires_only_its_correlated_attempt():
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0.0, observation_id="timeout-start",
        allowed_keys=("Space", "Enter"), start_keys=("Space", "Enter"),
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"}, lifecycle_ocr_observation_id="timeout-start",
        lifecycle_ocr_image_bytes=_frame(), lifecycle_ocr_source_timestamp_s=0.0)
    assert start.action is not None and start.attempt_id

    recovered = controller.observe(_frame(), elapsed_s=2.0, observation_id="timeout-next",
        allowed_keys=("Space", "Enter"), start_keys=("Space", "Enter"),
        previous_execution_pending=True,
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"}, lifecycle_ocr_observation_id="timeout-next",
        lifecycle_ocr_image_bytes=_frame(), lifecycle_ocr_source_timestamp_s=2.0)
    assert recovered.attempt_id and recovered.attempt_id != start.attempt_id
    timed_out = next(item for item in controller._recovery_attempt_history
        if item["attempt_id"] == start.attempt_id)
    assert timed_out["status"] == "unavailable"

    delayed = controller.observe(_frame(), elapsed_s=2.2, observation_id="timeout-delayed",
        allowed_keys=("Space", "Enter"), start_keys=("Space", "Enter"),
        previous_execution_status="completed",
        previous_execution_attempt_id=start.attempt_id,
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"}, lifecycle_ocr_observation_id="timeout-delayed",
        lifecycle_ocr_image_bytes=_frame(), lifecycle_ocr_source_timestamp_s=2.2)
    assert delayed.reason == "execution evidence belongs to another recovery action"
    assert controller._previous_attempt["attempt_id"] == recovered.attempt_id


def test_lifecycle_accepts_matching_terminal_execution_after_deadline():
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0.0, observation_id="late-start",
        allowed_keys=("Space", "Enter"), start_keys=("Space", "Enter"),
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"}, lifecycle_ocr_observation_id="late-start",
        lifecycle_ocr_image_bytes=_frame(), lifecycle_ocr_source_timestamp_s=0.0)
    assert start.attempt_id

    controller.observe(_frame(), elapsed_s=2.0, observation_id="late-terminal",
        allowed_keys=("Space", "Enter"), start_keys=("Space", "Enter"),
        previous_execution_status="completed",
        previous_execution_attempt_id=start.attempt_id,
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"}, lifecycle_ocr_observation_id="late-terminal",
        lifecycle_ocr_image_bytes=_frame(), lifecycle_ocr_source_timestamp_s=2.0)

    attempt = next(row for row in controller._recovery_attempt_history
        if row["attempt_id"] == start.attempt_id)
    assert attempt["status"] == "completed"


def test_lifecycle_candidates_refresh_permissions_without_losing_valid_attempts():
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0.0, observation_id="refresh-start",
        allowed_keys=("Space", "Enter"), start_keys=("Space",),
        lifecycle_ocr={"state": "start", "text": "Title screen"},
        lifecycle_ocr_observation_id="refresh-start", lifecycle_ocr_image_bytes=_frame(),
        lifecycle_ocr_source_timestamp_s=0.0)
    assert start.action is not None
    generation = controller._recovery_screen_generation
    controller.observe(_frame(), elapsed_s=.2, observation_id="refresh-next",
        allowed_keys=("Enter", "x"), start_keys=("Enter",),
        previous_execution_status="failed", previous_execution_attempt_id=start.attempt_id,
        lifecycle_ocr={"state": "start", "text": "Title screen"},
        lifecycle_ocr_observation_id="refresh-next", lifecycle_ocr_image_bytes=_frame(),
        lifecycle_ocr_source_timestamp_s=.2)
    assert controller._recovery_screen_generation == generation
    assert controller._candidates[controller._candidate_index]["keys"] == ["Enter"]
    assert all("Space" not in candidate["keys"] for candidate in controller._candidates)


def test_cancelled_lifecycle_proposal_retries_same_candidate_without_failure():
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0.0, observation_id="cancel-start",
        allowed_keys=("Space",), start_keys=("Space",),
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"},
        lifecycle_ocr_observation_id="cancel-start", lifecycle_ocr_image_bytes=_frame(),
        lifecycle_ocr_source_timestamp_s=0.0)
    assert start.action is not None

    retry = controller.observe(_frame(), elapsed_s=.2, observation_id="cancel-next",
        allowed_keys=("Space",), start_keys=("Space",),
        previous_execution_status="not_dispatched",
        previous_execution_attempt_id=start.attempt_id,
        lifecycle_ocr={"state": "start", "text": "Press Space to start",
            "start_key": "Space"},
        lifecycle_ocr_observation_id="cancel-next", lifecycle_ocr_image_bytes=_frame(),
        lifecycle_ocr_source_timestamp_s=.2)

    assert retry.action == start.action
    assert retry.attempt_id != start.attempt_id
    assert controller._recovery_attempt_history == []


def test_explicit_click_start_instruction_does_not_fall_back_to_gameplay_keys():
    from agents._gcav4.start_restart import LifecycleRecognition, StartRestart

    candidates = StartRestart._build_candidates(
        LifecycleRecognition("start", "Click Play to start. Use WASD to fly.",
            button=(.5, .625),
            button_regions_normalized=(("play", (.42, .58, .58, .67)),)),
        allowed_keys=("s", "w", "a", "d"), lifecycle_keys=(), start_keys=(),
        restart_keys=(), allow_mouse=True,
        instructions="Click Play to start. Use WASD or arrow keys to fly.")

    assert candidates == [{"keys": [], "buttons": ["left"], "wheel": 0,
        "duration_ms": 50, "mouse_position": [.5, .625]}]


def test_recovery_attempt_history_survives_incidental_screen_change():
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart

    controller = StartRestart(asynchronous_ocr=True)
    start = controller.observe(_frame(), elapsed_s=0.0, observation_id="screen-start",
        allowed_keys=("Space", "Enter"), start_keys=("Space", "Enter"),
        lifecycle_ocr={"state": "start", "text": "Title screen"},
        lifecycle_ocr_observation_id="screen-start", lifecycle_ocr_image_bytes=_frame(),
        lifecycle_ocr_source_timestamp_s=0.0)
    assert start.attempt_id
    generation = controller._recovery_screen_generation
    changed_frame = Image.new("RGB", (300, 200), "navy")
    output = BytesIO()
    changed_frame.save(output, format="PNG")
    controller.observe(output.getvalue(), elapsed_s=1.6, observation_id="animated-frame",
        allowed_keys=("Space", "Enter"), start_keys=("Space", "Enter"),
        previous_execution_status="unavailable",
        previous_execution_attempt_id=start.attempt_id,
        lifecycle_ocr={"state": "start", "text": "Title screen"},
        lifecycle_ocr_observation_id="animated-frame",
        lifecycle_ocr_image_bytes=output.getvalue(), lifecycle_ocr_source_timestamp_s=1.6)
    assert controller._recovery_screen_generation == generation
    assert any(item["attempt_id"] == start.attempt_id
        and item["screen_generation"] == generation
        for item in controller._recovery_attempt_history)


def test_restart_buttons_are_ranked_by_lifecycle_relevance():
    from agents._gcav4.start_restart import _classify_lifecycle, StartRestart

    boxes = [("BUTTON:OK", (400, 500, 500, 550)),
        ("BUTTON:Play Again", (200, 400, 500, 460))]
    recognition = _classify_lifecycle("Game over", boxes, (1000, 800))
    assert recognition.state == "restart"
    assert recognition.button == pytest.approx((.35, .5375))
    candidates = StartRestart._build_candidates(recognition, allowed_keys=(),
        lifecycle_keys=(), start_keys=(), restart_keys=(), allow_mouse=True,
        instructions="")
    assert candidates[0]["mouse_position"] == pytest.approx([.35, .5375])
    assert len(recognition.alternative_buttons) == 1


def test_visual_button_rectangles_reject_nonrectangular_contours():
    from io import BytesIO
    from PIL import Image, ImageDraw
    from agents._gcav4.start_restart import _visual_button_rectangles

    image = Image.new("RGB", (500, 300), "black")
    draw = ImageDraw.Draw(image)
    draw.rectangle((40, 50, 220, 100), outline="white", width=3)
    draw.polygon(((280, 50), (460, 50), (420, 100), (320, 100)),
        outline="white", width=3)
    output = BytesIO()
    image.save(output, format="PNG")
    rectangles = _visual_button_rectangles(output.getvalue())
    assert any(left < 250 for left, _top, _right, _bottom in rectangles)
    assert not any(left > 250 for left, _top, _right, _bottom in rectangles)


def test_null_score_reading_preserves_interval_start_for_later_score_attribution():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    controls = SimpleNamespace(allowed_keys={"x"}, allow_clicks=False,
        start_keys=(), restart_keys=(), lifecycle_keys=())
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=player))))
    policy._last_score = 4.0
    policy._last_measurements = {"score": 4.0, "score_observed_at_s": 2.0,
        "indicator_values": [], "gameplay_failures": []}
    policy._last_measurement_source_timestamp_s = 2.0
    arm = ("keys", ("x",))
    policy._action_history.append({"action_id": "score-window", "action": {"keys": ["x"]},
        "status": "completed", "arm": arm, "started_at_s": 3.0,
        "completed_at_s": 4.0})
    null_result = policy._apply_strategic_measurements({"score": None,
        "indicator_values": []}, {"request_id": "null-score", "source_timestamp_s": 5.0},
        SimpleNamespace(t=5.0))
    assert null_result["score_observed_at_s"] == 2.0
    assert null_result["score"] == 4.0
    valid_result = policy._apply_strategic_measurements({"score": 8.0,
        "indicator_values": []}, {"request_id": "valid-score", "source_timestamp_s": 8.0,
        "measurement_interval_s": [2.0, 8.0]}, SimpleNamespace(t=8.0))
    assert valid_result["measurement_interval_s"] == [2.0, 8.0]
    assert valid_result["attributed_action_ids"] == ["score-window"]


def test_completed_score_and_indicator_feedback_credits_only_actions_in_source_interval():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    left, right = policy.explorer.arms[1:3]
    policy._apply_strategic_measurements({"score": 10,
        "indicator_values": [{"name": "Battery", "value": 10, "max_value": 20}],
        "gameplay_failures": [], "objective_indicators": [], "gameplay_plan": ""},
        {"request_id": "baseline", "measurement_interval_s": None}, None)
    policy._last_measurement_source_timestamp_s = 1.0
    policy._register_action("confirmed", {"keys": ["ArrowRight"]}, left,
        {"keys": ["ArrowRight"]}, 1.2)
    policy._resolve_action_feedback({"attempt_id": "confirmed"}, "completed", 2.0,
        SimpleNamespace(actions=({"action": "press_keys", "keys": ["ArrowRight"], "duration": .2},), execution_events=({"actual_input": True, "gca_action_id": "confirmed",
            "execution_id": "adapter-confirmed", "state": "completed"},)))
    policy._register_action("failed", {"keys": ["ArrowLeft"]}, right,
        {"keys": ["ArrowLeft"]}, 2.1)
    policy._resolve_action_feedback({"attempt_id": "failed"}, "failed", 2.2,
        SimpleNamespace(execution_events=({"gca_action_id": "failed",
            "execution_id": "adapter-failed", "state": "failed"},)))
    policy._register_action("cross_interval", {"keys": ["ArrowLeft"]}, right,
        {"keys": ["ArrowLeft"]}, .9)
    policy._resolve_action_feedback({"attempt_id": "cross_interval"}, "completed", 1.1,
        SimpleNamespace(actions=({"action": "press_keys", "keys": ["ArrowLeft"], "duration": .2},), execution_events=({"actual_input": True, "gca_action_id": "cross_interval",
            "execution_id": "adapter-cross", "state": "completed"},)))
    before_left = policy.explorer.stats.get(left, (0.0, 0.0))
    before_right = policy.explorer.stats.get(right, (0.0, 0.0))
    parsed = {"score": 20, "indicator_values": [
        {"name": "Battery", "value": 15, "max_value": 20}],
        "gameplay_failures": [], "objective_indicators": [], "gameplay_plan": ""}
    result = policy._apply_strategic_measurements(parsed,
        {"request_id": "measurement-2", "measurement_interval_s": [1.0, 3.0]}, None)
    assert result["attributed_action_ids"] == ["confirmed", "cross_interval"]
    policy.explorer.finalize_execution_rewards(now_s=20.)
    assert policy.explorer.stats == {}


def test_null_measurements_retain_last_valid_score_and_resource_values_once():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    first = {"score": 17, "indicator_values": [
        {"name": "Battery", "value": 8, "max_value": 50}],
        "gameplay_failures": [], "objective_indicators": [], "gameplay_plan": ""}
    second = {"score": None, "indicator_values": [
        {"name": "Battery", "value": None, "max_value": None}],
        "gameplay_failures": [], "objective_indicators": [], "gameplay_plan": ""}
    policy._apply_strategic_measurements(first, {"request_id": "one"}, None)
    retained = policy._apply_strategic_measurements(second, {"request_id": "two"}, None)
    assert policy._last_score == retained["score"] == 17
    assert retained["indicator_values"][0]["value"] == 8
    assert retained["indicator_values"][0]["max_value"] == 50
    duplicate = {**second, "score": 99}
    policy._apply_strategic_measurements(duplicate, {"request_id": "two"}, None)
    assert policy._last_score == 17


def test_empty_indicator_redetection_preserves_resource_classification_for_feedback():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._objective_indicators = [
        {"name": "Battery", "kind": "resource", "bbox_normalized": [.02, .01, .2, .04]},
        {"name": "Score", "kind": "score", "bbox_normalized": [.3, .01, .4, .04]},
    ]
    policy._last_measurements = {"score": 2, "indicator_values": [
        {"name": "Battery", "value": 14, "max_value": 50},
        {"name": "Score", "value": 2, "max_value": None},
    ]}

    result = policy._apply_strategic_measurements({
        "score": 2,
        "indicator_values": [
            {"name": "Battery", "value": 8, "max_value": 50},
            {"name": "Score", "value": 2, "max_value": None},
        ],
        "gameplay_failures": [],
        "objective_indicators": [],
        "gameplay_plan": "",
    }, {"request_id": "empty-redetection", "measurement_interval_s": [80, 90]}, None)

    assert result["indicator_changes"]["battery"] == -6
    assert result["resource_indicator_changes"] == {"battery": -6}
    assert {row["name"]: row["kind"] for row in policy._objective_indicators} == {
        "battery": "resource", "score": "score"}


def test_active_lifecycle_allows_cpu_actions_and_discrete_settling_waits():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from harnesses.base import HarnessObservation

    class ActiveLifecycle:
        def observe(self, *args, **kwargs):
            return SimpleNamespace(state="active", owns_input=False, action=None,
                                   attempt_id=None)

    async def make_policy(settling):
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowLeft", "ArrowRight"}, allow_clicks=False,
            start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls,
            context=SimpleNamespace(control_notes="Use arrow keys."))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move." , width=300, height=200)))
        policy._tesseract_executable = None
        policy._start_restart = ActiveLifecycle()
        policy.behaviour.install(_strategy())
        if settling:
            policy.behaviour.observe(_frame(), 1.0)
            policy.behaviour.dispatched(_step("ArrowRight"), ("collect",))
            policy.behaviour.pending.confirmed_at = 1.0
        observation = HarnessObservation(1, 1.2, image_bytes=_frame(),
            observation_id="active-frame", public_info={"width": 300, "height": 200})
        try:
            return await policy.decide(observation)
        finally:
            await policy.finish_episode()

    active = asyncio.run(make_policy(False))
    settling = asyncio.run(make_policy(True))
    assert active.decision.plan.actions
    assert settling.decision.note == "movement_settling"
    assert not settling.decision.plan.actions


def test_v4_inference_rejects_an_unconfigured_implicit_endpoint(monkeypatch):
    import pytest

    from agents._gcav4.agent import GcaV4Policy

    for name in ("GAMESCALING_API_URL", "MODEL_API_URL", "MODEL_BASE_URL"):
        monkeypatch.delenv(name, raising=False)
    with pytest.raises(ValueError, match="refusing the implicit"):
        GcaV4Policy({"gcav4_backend": "gamescaling"})


def _strategy(*, mode="visual", colour="yellow"):
    empty = {"key": None, "mouse_button": None}
    return {
        "player": {"mode": mode, "identity": {"colour": colour, "shape": None, "size": "small"},
                   "anchor": [0.5, 0.5] if mode == "fixed" else None},
        "controls": {"movement": [{"key": "ArrowRight", "direction": "right"},
                                  {"key": "ArrowUp", "direction": "up"},
                                  {"key": "ArrowLeft", "direction": "left"}],
                     "motion": "discrete", "aim": "none", "attack": empty,
                     "interact": empty, "shoot": empty},
        "guidance": [{"behaviour": "collect", "target": {"colour": "orange", "shape": None,
                                                        "size": "small"}, "priority": 0.7},
                     {"behaviour": "avoid", "target": {"colour": "red", "shape": None,
                                                      "size": "small"}, "priority": 0.5}],
        "resource_associations": [
            {"target": {"colour": "orange", "shape": None, "size": "small"},
             "resource_indicator": "Battery", "critical_threshold": None},
            {"target": {"colour": "pink", "shape": None, "size": "small"},
             "resource_indicator": "Nutrients", "critical_threshold": None}],
        "shoot": False, "gameplay_plan": "Collect nearby objects.", "strategic_findings": "",
        "score": None, "objective_indicators": [], "indicator_values": [], "gameplay_failures": [],
    }


def test_v9_descriptor_and_policy_contract_is_incremental():
    from agents._gcav4.prompt_v9 import response_schema, validate

    schema = response_schema()
    assert set(schema["properties"]) == {"player", "objects", "measurements", "memory",
        "gameplay_failures", "controls", "gameplay_policy", "behaviour_sequence", "objective_indicators"}
    assert schema["required"] == ["measurements"]
    payload = {"objects": [{"id": "coin", "colour": "yellow", "shape": "round",
        "size": "small",
        "behaviour": "collect", "priority": .7}],
        "measurements": {"score": 18, "health": None},
        "memory": ["Collecting yellow circles increased score."]}
    accepted = validate(payload, {"ArrowRight"}, {"left"},
        objective_indicators=[{"name": "health"}])
    assert accepted == payload
    with pytest.raises(ValueError, match="V9 response fields"):
        validate({**payload, "native_program": []}, {"ArrowRight"}, {"left"})


def _frame(player=(150, 100), *, collection=True):
    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(frame, player, 7, (0, 255, 255), -1)
    cv2.circle(frame, (124, 100), 7, (0, 0, 255), -1)
    if collection:
        cv2.circle(frame, (175, 100), 7, (0, 133, 255), -1)
    return cv2.imencode(".png", frame)[1].tobytes()


def test_visual_pipeline_profile_records_motion_effectiveness_and_reacquisition():
    controller = BehaviourController()
    controller.install(_strategy())
    profile = {"p02": {}, "p03_calls": [], "p04": {},
        "p04_color_calls": [], "p04_diagnostic_payload_ms": 0.0,
        "p06_calls": []}

    controller.observe(_frame(), 1.0, diagnostics=True, pipeline_profile=profile)

    assert profile["p04"]["descriptor_localization_succeeded"] is True
    assert profile["p04"]["motion_candidate_found"] is False
    assert profile["p04"]["motion_changed_localization"] is False
    assert profile["p04"]["motion_confirmed_existing_identity"] is False
    assert profile["p04"]["motion_action_correlated_evidence"] is False
    assert profile["p04"]["reacquisition_pending_before"] is False
    assert profile["p04"]["reacquisition_pending_after"] is False
    assert len(profile["p04_color_calls"]) == 0
    assert profile["p04"]["motion_detection_ran"] is False
    assert profile["p04"]["motion_detection_reason"] == "stable_descriptor_tracking"


def _step(key):
    return {"keys": [key], "mouse_buttons": [], "mouse_position": None,
            "duration_ms": 100, "wheel": 0}


def test_v8_validates_contract_and_explicit_controls():
    import pytest

    from agents._gcav4.prompt_v8 import SYSTEM, validate

    strategy = _strategy()
    allowed = {"ArrowRight", "ArrowUp", "ArrowLeft"}
    validated = validate(strategy, allowed, set())
    assert {key: value for key, value in validated.items()
        if key not in {"outcome_associations", "behaviour_sequence", "memory_updates",
            "semantic_objects"}} == strategy
    assert validated["outcome_associations"] == []
    assert validated["behaviour_sequence"] == []
    assert validated["memory_updates"] == []
    strategy["guidance"][0]["priority"] = 1.01
    with pytest.raises(ValueError, match="invalid V8 guidance"):
        validate(strategy, allowed, set())
    strategy = _strategy()
    del strategy["guidance"][0]["priority"]
    with pytest.raises(ValueError, match="invalid V8 guidance"):
        validate(strategy, allowed, set())
    strategy = _strategy()
    guidance_schema = __import__("agents._gcav4.prompt_v8",
        fromlist=["response_schema"]).response_schema()["properties"]["guidance"]
    assert guidance_schema["items"]["required"] == ["behaviour", "target", "priority"]
    association_schema = __import__("agents._gcav4.prompt_v8",
        fromlist=["response_schema"]).response_schema()["properties"]["resource_associations"]
    assert association_schema["items"]["required"] == [
        "target", "resource_indicator", "critical_threshold"]
    assert "resource_associations" in strategy
    assert "priority" in SYSTEM.lower()
    strategy = _strategy()
    strategy["controls"]["attack"]["key"] = "Unsupported"
    with pytest.raises(ValueError, match="unsupported attack key"):
        validate(strategy, allowed, set())


def test_v9_incremental_objects_and_measurements_reject_retired_fields():
    import pytest
    from agents._gcav4.prompt_v9 import validate

    answer = {"player": {"colour": "yellow", "shape": "round", "size": "small"},
        "objects": [{"id": "coin", "colour": "orange", "shape": "round",
            "size": "small", "behaviour": "collect", "priority": .8},
            {"id": "coin", "priority": .95}],
        "measurements": {"score": 18, "health": None},
        "memory": ["Collecting orange objects increased score."]}
    accepted = validate(answer, max_words=50,
        objective_indicators=[{"name": "health"}],
        existing_objects={"coin": {"id": "coin", "colour": "orange", "shape": "round",
            "size": "small", "behaviour": "collect", "priority": .8}})
    assert accepted == answer
    with pytest.raises(ValueError, match="V9 response fields"):
        validate({**answer, "native_program": []})
    with pytest.raises(ValueError, match="V9 response fields"):
        validate({"objects": [], "memory": []})
    filtered = validate({"objects": [{"id": "bad-box", "colour": "orange",
        "behaviour": "collect", "bbox": [.4, .2, .1, .8]}],
        "measurements": {"score": 1, "broken": float("inf")}})
    assert "objects" not in filtered
    assert filtered["measurements"] == {"score": 1}


def test_v9_max_words_limits_only_new_knowledge_not_strategy_definitions():
    from agents._gcav4.prompt_v9 import validate

    result = validate({
        "player": {"colour": "yellow", "shape": "round", "size": "small"},
        "objects": [{"id": "coins", "colour": "orange", "shape": "round",
            "size": "small", "behaviour": "collect", "priority": .8}],
        "measurements": {},
        "memory": ["Collect coins to increase score", "Ignore this extra note"],
    }, max_words=5)

    assert result["objects"] and result["player"]
    assert " ".join(result["memory"][0].split()) == "Collect coins to increase score"
    assert sum(len(note.split()) for note in result["memory"]) <= 5


def test_v9_prompt_separates_stable_game_context_from_dynamic_observation():
    from agents._gcav4.prompt_v9 import (EPISODE_BOOTSTRAP, SYSTEM, USER,
        response_schema)

    assert EPISODE_BOOTSTRAP == "Game: {game_name}\n\nRules:\n{game_rules}\n\nControls:\n{available_controls}"
    assert "Limit new knowledge to {max_words} words." in SYSTEM
    assert "behaviour and priority" in SYSTEM
    assert "Associate expected effects with measurable indicators," in SYSTEM
    assert "visual descriptor values" in SYSTEM
    assert "candidate" not in SYSTEM.lower()
    assert "bounding box" not in SYSTEM.lower()
    assert "Report values for registered and newly declared indicators" in SYSTEM
    assert "Use null when a value is unreadable." in SYSTEM
    assert "new, reusable gameplay mechanics and strategic" in SYSTEM
    assert "STRATEGIC PRINCIPLES" in SYSTEM
    assert "scoring objective" in SYSTEM
    assert "Current strategy:" in USER and "Visual candidates:" not in USER
    assert "Execution feedback:" in USER and "Screenshots are chronological, newest last." in USER
    assert set(response_schema()["properties"]) == {
        "player", "objects", "measurements", "memory", "gameplay_failures",
        "controls", "gameplay_policy", "behaviour_sequence", "objective_indicators"}


def test_v9_new_classes_require_complete_supported_definitions_but_updates_are_incremental():
    from agents._gcav4.prompt_v9 import validate

    incomplete = validate({"objects": [{"id": "partial", "colour": "orange",
        "behaviour": "collect", "priority": .7}], "measurements": {}})
    assert "objects" not in incomplete
    unsupported = validate({"objects": [{"id": "bad", "colour": "ultraviolet",
        "shape": "round", "size": "small", "behaviour": "collect", "priority": .7}],
        "measurements": {}})
    assert "objects" not in unsupported
    updated = validate({"objects": [{"id": "coin", "priority": .9}],
        "measurements": {}}, existing_objects={"coin": {"id": "coin",
            "colour": "orange", "shape": "round", "size": "small",
            "behaviour": "collect", "priority": .7}})
    assert updated["objects"] == [{"id": "coin", "priority": .9}]


def test_v9_feedback_contains_all_registered_classes_and_incomplete_attributes():
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    behaviour = SimpleNamespace(strategy={"guidance": []}, visible=[], evidence=[],
        player=None, localization_source=None, viewport=(100, 100), selected_target=None,
        target_failures={}, navigation_plan={"mode": "reactive"},
        blocked_transition_history=[], perception_counts={
            ("collect", ("orange", None, "small")): {
                "raw_detector_match_count": 4, "actionable_instance_count": 2}},
        _effective_priority=lambda _descriptor, priority: priority)
    policy = SimpleNamespace(behaviour=behaviour, _v9_objects={
        "coins": {"id": "coins", "colour": "orange", "shape": None,
            "size": "small", "behaviour": "collect", "priority": .8},
        "unknown": {"id": "unknown", "colour": "blue"}},
        _last_measurements=None, _gameplay_plan="", _objective_indicators=[])
    matches = Strategy._gameplay_feedback(policy)["current_matches"]
    assert matches == [
        {"class_id": "coins", "descriptor": {"colour": "orange", "shape": None,
            "size": "small"}, "behaviour": "collect", "raw_detector_match_count": 4,
            "actionable_instance_count": 2, "target_positions_normalized": [],
            "incomplete": False, "missing_attributes": []},
        {"class_id": "unknown", "descriptor": {"colour": "blue", "shape": None,
            "size": None}, "behaviour": None, "raw_detector_match_count": 0,
            "actionable_instance_count": 0, "target_positions_normalized": [],
            "incomplete": True,
            "missing_attributes": ["shape", "size", "behaviour", "priority"]}]


def test_v9_requested_indicators_default_to_null_and_failures_reach_gameplay_path():
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    response = validate({"measurements": {"score": 8}, "gameplay_failures": [
        {"description": "timer expired", "observed": True},
        {"description": "possible hazard", "observed": False}]},
        objective_indicators=[{"name": "Health"}, {"name": "Score"}])
    assert response["measurements"] == {"score": 8, "Health": None, "Score": None}
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(10, 10)),
        strategy_controls=lambda: (set(), set()), _initial_discrete_movement=False,
        _game_info={}, _episode_memory=[], _gameplay_plan="", _objective_indicators=[])
    normalized = Strategy._normalize_v9_response(policy, response)
    assert normalized["gameplay_failures"] == ["timer expired"]


def test_v9_normalization_preserves_omitted_effect_associations():
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    existing = {"coin": {"id": "coin", "colour": "orange", "shape": "round",
        "size": "small", "behaviour": "collect", "priority": .7,
        "effect": {"score": "increase"}}}
    response = validate({"objects": [{"id": "coin", "priority": .9}],
        "measurements": {}}, existing_objects=existing)
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(10, 10)),
        strategy_controls=lambda: (set(), set()), _initial_discrete_movement=False,
        _game_info={}, _episode_memory=[], _gameplay_plan="", _objective_indicators=[],
        _v9_objects=existing)
    normalized = Strategy._normalize_v9_response(policy, response)
    assert normalized["_v9_objects"]["coin"]["effect"] == {"score": "increase"}
    assert normalized["outcome_associations"][0]["expected_change"] == "increase"


def test_v9_removing_last_class_clears_registry_guidance_and_effects():
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    definition = {"id": "coin", "colour": "orange", "shape": "round",
        "size": "small", "behaviour": "collect", "priority": .8,
        "effect": {"score": "increase"}}
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy={"controls": None,
        "player": {"mode": "unknown", "identity": None, "anchor": None},
        "guidance": [{"behaviour": "collect", "target": {"colour": "orange",
            "shape": "round", "size": "small"}, "priority": .8}]}, viewport=(10, 10)),
        strategy_controls=lambda: (set(), set()), _initial_discrete_movement=False,
        _game_info={}, _episode_memory=[], _gameplay_plan="", _objective_indicators=[],
        _v9_objects={"coin": definition}, _v9_object_aliases={})
    response = validate({"objects": [{"id": "coin", "remove": True}],
        "measurements": {"score": 12}}, existing_objects=policy._v9_objects)
    normalized = Strategy._normalize_v9_response(policy, response)
    assert normalized["_v9_objects"] == {}
    assert normalized["guidance"] == []
    assert normalized["outcome_associations"] == []
    assert normalized["score"] == 12


def test_v9_player_descriptor_updates_merge_existing_attributes():
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    old_player = {"mode": "visual", "identity": {"colour": "yellow",
        "shape": "round", "size": "small"}, "anchor": None}
    response = validate({"player": {"shape": "rectangular"}, "measurements": {}},
        previous_player=old_player)
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy={"player": old_player,
        "controls": None}, viewport=(10, 10)), strategy_controls=lambda: (set(), set()),
        _initial_discrete_movement=False, _game_info={}, _episode_memory=[],
        _gameplay_plan="", _objective_indicators=[], _v9_objects={})
    normalized = Strategy._normalize_v9_response(policy, response)
    assert normalized["player"]["identity"] == {"colour": "yellow",
        "shape": "rectangular", "size": "small"}


def test_v9_class_updates_and_removals_use_independent_ids():
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    base = {"a": {"id": "a", "colour": "orange", "shape": "round",
        "size": "small", "behaviour": "collect", "priority": .6},
        "b": {"id": "b", "colour": "orange", "shape": "round",
        "size": "small", "behaviour": "collect", "priority": .8}}
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(10, 10)),
        strategy_controls=lambda: (set(), set()), _initial_discrete_movement=False,
        _game_info={}, _episode_memory=[], _gameplay_plan="", _objective_indicators=[],
        _v9_objects=base, _v9_object_aliases={})
    initial = validate({"measurements": {}}, existing_objects=base)
    first = Strategy._normalize_v9_response(policy, initial)
    assert list(first["_v9_objects"]) == ["a", "b"]
    assert first["_v9_object_aliases"] == {}
    policy._v9_objects = first["_v9_objects"]
    policy._v9_object_aliases = first["_v9_object_aliases"]
    update = validate({"objects": [{"id": "b", "priority": .9}],
        "measurements": {}}, existing_objects=policy._v9_objects,
        existing_aliases=policy._v9_object_aliases)
    changed = Strategy._normalize_v9_response(policy, update)
    assert list(changed["_v9_objects"]) == ["a", "b"]
    assert changed["_v9_objects"]["b"]["priority"] == .9
    assert changed["_v9_objects"]["a"]["priority"] == .6
    removal = validate({"objects": [{"id": "b", "remove": True}],
        "measurements": {}}, existing_objects=changed["_v9_objects"],
        existing_aliases=changed["_v9_object_aliases"])
    removed = Strategy._normalize_v9_response(policy, removal)
    assert removed["_v9_objects"] == {"a": base["a"]}


def test_v9_behaviour_change_replaces_effects_and_priority_resolves_visual_class_conflict():
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    existing = {"coin": {"id": "coin", "colour": "orange", "shape": "round",
        "size": "small", "behaviour": "collect", "priority": .8,
        "effect": {"score": "increase"}}}
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(10, 10)),
        strategy_controls=lambda: (set(), set()), _initial_discrete_movement=False,
        _game_info={}, _episode_memory=[], _gameplay_plan="", _objective_indicators=[],
        _v9_objects=existing, _v9_object_aliases={})
    response = validate({"objects": [{"id": "coin", "behaviour": "avoid",
        "priority": .9, "effect": {"health": "decrease"}},
        {"id": "other", "colour": "orange", "shape": "round", "size": "small",
         "behaviour": "collect", "priority": .7, "effect": {"score": "increase"}}],
        "measurements": {}}, existing_objects=existing)
    normalized = Strategy._normalize_v9_response(policy, response)
    row = normalized["_v9_objects"]["coin"]
    assert row["behaviour"] == "avoid"
    assert row["effect"] == {"health": "decrease"}
    assert [(row["class_id"], row["behaviour"]) for row in normalized["guidance"]] == [
        ("coin", "avoid"), ("other", "collect")]
    assert [(row["class_id"], row["indicators"]) for row in
        normalized["outcome_associations"]] == [("coin", ["health"]), ("other", ["score"])]



def test_v9_capacity_and_word_budget_reject_only_object_updates_and_keep_measurements():
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    colours = ("red", "orange", "yellow", "green", "cyan", "blue", "purple", "pink",
        "brown", "white", "gray", "black")
    existing = {}
    for index in range(48):
        colour = colours[index % len(colours)]
        shape = ("round", "rectangular", "elongated")[index // len(colours) % 3]
        size = ("tiny", "small", "medium", "large")[index // (len(colours) * 3)]
        identifier = f"c{index}"
        existing[identifier] = {"id": identifier, "colour": colour, "shape": shape,
            "size": size, "behaviour": "collect", "priority": .5}
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(10, 10)),
        strategy_controls=lambda: (set(), set()), _initial_discrete_movement=False,
        _game_info={}, _episode_memory=[], _gameplay_plan="", _objective_indicators=[],
        _v9_objects=existing, _v9_object_aliases={})
    candidate = {"id": "overflow", "colour": "red", "shape": "round", "size": "large",
        "behaviour": "collect", "priority": .8}
    response = validate({"objects": [candidate], "measurements": {"score": 9}},
        existing_objects=existing)
    normalized = Strategy._normalize_v9_response(policy, response)
    assert len(normalized["_v9_objects"]) == 48
    assert normalized["score"] == 9
    assert normalized["_object_rejections"][-1]["reason"] == "object class capacity 48 exceeded"
    limited = validate({"objects": [{**candidate, "id": "new"}],
        "measurements": {"score": 5}, "memory": ["Reusable lesson"]}, max_words=4)
    assert limited["objects"] == [{**candidate, "id": "new"}]
    assert limited["measurements"]["score"] == 5
    assert limited["memory"] == ["Reusable lesson"]


def test_v9_invalid_class_update_preserves_definition_and_reports_reason():
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy
    from types import SimpleNamespace

    existing = {"coin": {"id": "coin", "colour": "orange", "shape": "round",
        "size": "small", "behaviour": "collect", "priority": .8,
        "effect": {"score": "increase"}}}
    response = validate({"objects": [{"id": "coin", "priority": 1.5},
        {"id": "hazard", "colour": "red", "shape": "round", "size": "small",
         "behaviour": "avoid", "priority": .9}], "measurements": {"score": 11}},
        existing_objects=existing)
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(10, 10)),
        strategy_controls=lambda: (set(), set()), _initial_discrete_movement=False,
        _game_info={}, _episode_memory=[], _gameplay_plan="", _objective_indicators=[],
        _v9_objects=existing, _v9_object_aliases={})
    normalized = Strategy._normalize_v9_response(policy, response)
    assert normalized["_v9_objects"]["coin"] == existing["coin"]
    assert "hazard" in normalized["_v9_objects"]
    assert normalized["score"] == 11
    rejection = normalized["_object_rejections"][0]
    assert rejection["class_id"] == "coin"
    assert rejection["attributes"] == ["priority"]


def test_v9_strategy_normalizes_updates_into_metadata_controls_and_cpu_behaviours():
    from types import SimpleNamespace
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy

    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(300, 200)),
        strategy_controls=lambda: ({"x"}, set()),
        _game_info={"controls": "Move right with X."},
        _initial_discrete_movement=True, _episode_memory=[], _gameplay_plan="",
        _objective_indicators=[])
    response = validate({"objects": [{"id": "coin", "colour": "orange",
        "shape": None, "size": "small", "behaviour": "collect", "priority": .8,
        "effect": {"health": "increase"}}],
        "measurements": {"score": 18, "health": 3},
        "memory": ["Orange objects increase score when collected."]},
        objective_indicators=[{"name": "health"}])
    result = Strategy._normalize_v9_response(policy, response, ())
    assert result["controls"]["movement"] == [{"key": "x", "direction": "right"}]
    assert result["guidance"] == [{"behaviour": "collect", "class_id": "coin", "target": {
        "colour": "orange", "shape": None, "size": "small"}, "priority": .8}]
    assert result["score"] == 18
    assert result["outcome_associations"] == [{"behaviour": "collect", "class_id": "coin",
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "indicators": ["health"], "expected_change": "increase"}]
    assert result["indicator_values"] == [{"name": "health", "value": 3,
        "max_value": None}]
    assert len(result["memory_updates"]) == 1

    assert "bbox" not in response["objects"][0]


def test_v9_effect_mapping_and_measurements_are_filtered_individually():
    from agents._gcav4.prompt_v9 import validate

    response = validate({
        "objects": [{"id": "door", "colour": "blue", "shape": "rectangular",
            "size": "medium", "behaviour": "interact",
            "priority": .8, "effect": {"score": "increase", "alarm": "decrease",
                "lives": "maintain", "bad": "sideways"}},
            {"id": "coin", "colour": "orange", "shape": "round", "size": "small",
                "behaviour": "collect",
                "priority": .7, "bbox": [.7, .2, .3, .4], "candidate": "old"}],
        "measurements": {"score": 12, "health": None, "nan": float("nan"),
            "bad": {"nested": True}, "bool_is_not_numeric": True},
        "memory": ["A useful new observation."]},
        objective_indicators=[{"name": "health"}])
    assert "objects" not in response
    assert {row["class_id"] for row in response["_object_rejections"]
        if row["field"] == "objects"} == {"door", "coin"}
    assert response["measurements"] == {"score": 12, "health": None}



def test_v9_measurement_validation_reports_invalid_names_and_values_but_keeps_null():
    from agents._gcav4.prompt_v9 import response_schema, validate

    schema = response_schema(objective_indicators=[{"name": "health"}, {"name": "armor"}])
    assert set(schema["properties"]["measurements"]["properties"]) == {
        "score", "health", "armor"}
    assert schema["properties"]["measurements"]["additionalProperties"]["anyOf"]
    response = validate({"measurements": {"score": None, "health": True,
        "armor": None, "unconfigured": 4}}, objective_indicators=[
            {"name": "health"}, {"name": "armor"}])

    assert response["measurements"] == {"score": None, "armor": None}
    feedback = response["_object_rejections"]
    assert {(row["field"], tuple(row["attributes"]), row["reason"]) for row in feedback} == {
        ("measurements", ("health",), "measurement value does not match the V9 schema"),
        ("measurements", ("unconfigured",), "measurement name is not permitted")}


def test_v9_malformed_top_level_fields_are_rejected_individually():
    from agents._gcav4.prompt_v9 import validate

    response = validate({"player": [], "objects": {}, "measurements": [],
        "memory": "not a list", "gameplay_failures": {}})

    assert response["measurements"] == {}
    assert not {"player", "objects", "memory", "gameplay_failures"} & response.keys()
    assert {row["field"] for row in response["_object_rejections"]} == {
        "player", "objects", "measurements", "memory", "gameplay_failures"}


def test_v9_object_ids_over_schema_limit_are_rejected_without_truncation_or_aliasing():
    from agents._gcav4.prompt_v9 import validate

    long_id = "x" * 81
    response = validate({"objects": [{"id": long_id, "priority": .8}],
        "measurements": {}}, existing_objects={"x" * 80: {"id": "x" * 80}},
        existing_aliases={long_id: "canonical"})

    assert "objects" not in response
    rejection = response["_object_rejections"][0]
    assert rejection["attributes"] == ["id"]
    assert rejection["reason"] == "class ID exceeds the 80-character schema limit"


def test_v9_effect_indicator_names_are_rejected_over_limit_and_preserved_when_valid():
    from agents._gcav4.prompt_v9 import validate

    valid_name = "health/" + "x" * 73
    response = validate({"objects": [
        {"id": "valid", "colour": "orange", "shape": None, "size": "small",
            "behaviour": "collect", "priority": .8, "effect": {valid_name: "increase"}},
        {"id": "invalid", "colour": "red", "shape": None, "size": "small",
            "behaviour": "avoid", "priority": .8, "effect": {"z" * 81: "decrease"}}],
        "measurements": {}})

    assert response["objects"] == [{"id": "valid", "colour": "orange", "shape": None,
        "size": "small", "behaviour": "collect", "priority": .8,
        "effect": {valid_name: "increase"}}]
    rejection = next(row for row in response["_object_rejections"]
        if row.get("class_id") == "invalid")
    assert rejection["attributes"] == ["effect"]
    assert rejection["reason"] == "effect indicator name exceeds the 80-character schema limit"


def test_v9_gameplay_failures_follow_complete_schema_and_report_invalid_rows():
    from agents._gcav4.prompt_v9 import validate

    long_description = "x" * 181
    response = validate({"measurements": {}, "gameplay_failures": [
        {"description": "observed failure", "observed": True},
        {"description": "not confirmed", "observed": False},
        {"description": long_description, "observed": True},
        {"description": "unsupported field", "observed": True, "confidence": .9},
        {"description": "bad flag", "observed": 1}]})

    assert response["gameplay_failures"] == [
        {"description": "observed failure", "observed": True},
        {"description": "not confirmed", "observed": False}]
    failures = [row for row in response["_object_rejections"]
        if row.get("field") == "gameplay_failures"]
    assert [row["index"] for row in failures] == [2, 3, 4]
    assert failures[0]["reason"] == "gameplay failure does not match the V9 schema"


def test_v9_collection_limits_reject_overflow_entries_with_feedback():
    from agents._gcav4.prompt_v9 import validate

    object_ids = [f"class-{index}" for index in range(49)]
    response = validate({"objects": [{"id": identifier, "priority": .5}
            for identifier in object_ids],
        "measurements": {}, "memory": [f"lesson {index}" for index in range(33)],
        "gameplay_failures": [{"description": f"failure {index}", "observed": True}
            for index in range(9)]},
        existing_objects={identifier: {"id": identifier, "priority": .5}
            for identifier in object_ids}, max_words=1000)

    assert len(response["objects"]) == 48
    assert len(response["memory"]) == 32
    assert len(response["gameplay_failures"]) == 8
    overflow = {(row["field"], row["index"]) for row in response["_object_rejections"]}
    assert overflow == {("objects", 48), ("memory", 32), ("gameplay_failures", 8)}


def test_v9_object_classes_keep_independent_measured_effects():
    from types import SimpleNamespace
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.strategy import Strategy

    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None, viewport=(300, 200)),
        strategy_controls=lambda: ({"ArrowRight"}, set()), _initial_discrete_movement=False,
        _game_info={"controls": "ArrowRight"}, _episode_memory=[], _gameplay_plan="",
        _objective_indicators=[])
    response = validate({"objects": [
        {"id": "coins-a", "colour": "orange", "shape": None, "size": "small",
            "behaviour": "collect", "priority": .6, "effect": {"score": "increase"}},
        {"id": "coins-b", "colour": "orange", "shape": None, "size": "small",
            "behaviour": "collect", "priority": .9, "effect": {"health": "maintain"}}],
        "measurements": {"score": 3, "health": 5}})
    result = Strategy._normalize_v9_response(policy, response, ())
    assert len(result["_v9_objects"]) == 2
    assert len(result["guidance"]) == 2
    assert result["guidance"][1]["priority"] == .9
    assert result["outcome_associations"] == [
        {"behaviour": "collect", "target": {"colour": "orange",
            "shape": None, "size": "small"}, "class_id": "coins-a", "indicators": ["score"],
            "expected_change": "increase"},
        {"behaviour": "collect", "target": {"colour": "orange",
            "shape": None, "size": "small"}, "class_id": "coins-b", "indicators": ["health"],
            "expected_change": "maintain"}]


def test_v9_class_removals_free_capacity_before_row_ordered_additions():
    from types import SimpleNamespace
    from itertools import product
    from agents._gcav4.strategy import Strategy

    descriptors = list(product(("red", "orange", "yellow", "green"),
        (None, "round", "rectangular", "elongated"), ("tiny", "small", "medium")))[:48]
    existing = {f"class-{index}": {"id": f"class-{index}",
        "colour": descriptor[0], "shape": descriptor[1], "size": descriptor[2],
        "behaviour": "collect", "priority": .5}
        for index, descriptor in enumerate(descriptors)}
    policy = SimpleNamespace(behaviour=SimpleNamespace(strategy=None,
            viewport=(300, 200)), _v9_objects=existing, _v9_object_aliases={},
        strategy_controls=lambda: ({"ArrowRight"}, set()),
        _initial_discrete_movement=False, _game_info={"controls": ""},
        _episode_memory=[], _gameplay_plan="", _objective_indicators=[])
    addition = {"id": "replacement", "colour": "blue", "shape": "round",
        "size": "large", "behaviour": "collect", "priority": .7}
    removal = {"id": "class-0", "remove": True}

    for rows in ((addition, removal), (removal, addition)):
        policy._v9_objects = dict(existing)
        response = Strategy._normalize_v9_response(policy,
            {"objects": rows, "measurements": {}}, ())
        assert "class-0" not in response["_v9_objects"]
        assert "replacement" in response["_v9_objects"]
        assert len(response["_v9_objects"]) == 48
        assert not any("capacity 48" in row["reason"]
            for row in response["_object_rejections"])


def test_bootstrap_rules_are_preserved_when_full_budget_allows_them():
    from agents._gcav4.strategy import Strategy

    bootstrap = ("Game: test\n\nRules:\n" + "rules " * 1000 +
        "\n\nControls:\nArrowRight")
    fitted = Strategy._fit_bootstrap_message("system", bootstrap,
        model="test")

    assert fitted.startswith("Game: test\n\nRules:\n")
    assert "[game rules compacted]" not in fitted
    assert "rules " * 1000 in fitted
    assert "\n\nControls:\nArrowRight" in fitted


def test_v9_schema_is_descriptor_only_and_strips_retired_grounding_fields():
    from agents._gcav4.prompt_v9 import response_schema, validate

    schema = response_schema()
    assert set(schema["properties"]["player"]["properties"]) == {
        "colour", "shape", "size"}
    assert set(schema["properties"]["objects"]["items"]["properties"]).isdisjoint(
        {"candidate", "bbox", "fixed_anchor"})
    accepted = validate({"player": {"colour": "yellow"},
        "objects": [{"id": "coin", "colour": "orange", "shape": "round",
            "size": "small", "behaviour": "collect", "priority": .8}],
        "measurements": {}})
    assert accepted["player"] == {"colour": "yellow"}
    assert accepted["objects"] == [{"id": "coin", "colour": "orange", "shape": "round",
        "size": "small", "behaviour": "collect", "priority": .8}]


def test_v9_descriptor_localization_runs_without_candidate_submission():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.install(_strategy())
    controller.observe(_frame(), 1.0)
    assert controller.player is not None
    assert any(kind == "collect" and descriptor[0] == "orange"
        for kind, descriptor, _objects, _priority in controller.visible)


def test_player_localization_debug_snapshot_exposes_candidates_and_decision_reason():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.install(_strategy())
    controller.observe(_frame(), 1.25, previous_action_id="move-7", diagnostics=True,
        observation_id="episode:frame-9")

    diagnostics = controller.last_localization_diagnostics
    assert diagnostics["source_observation_id"] == "episode:frame-9"
    assert diagnostics["source_timestamp_s"] == 1.25
    assert diagnostics["originating_action_id"] == "move-7"
    assert diagnostics["active_player_descriptor"] == _strategy()["player"]["identity"]
    assert diagnostics["selected_candidate"] is not None
    assert diagnostics["accepted"] is True
    assert diagnostics["rejection_reason"] is None
    assert diagnostics["decision_reason"].startswith("accepted_")
    assert diagnostics["candidates"]
    candidate = diagnostics["candidates"][0]
    assert {"candidate_id", "bbox", "confidence", "displacement",
        "tracking_votes", "motion_votes", "action_alignment",
        "temporal_correlation", "selected"} <= set(candidate)


def test_player_tracking_reset_reason_is_carried_into_localization_diagnostics():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.install(_strategy())
    replacement = _strategy()
    replacement["player"]["identity"]["colour"] = "purple"
    controller.install(replacement)
    controller.observe(_frame(), 2.0, diagnostics=True, observation_id="reset:frame-1")

    assert controller.last_localization_diagnostics[
        "tracking_identity_reset_reason"] == "player_descriptor_changed"


def test_action_evidence_is_forwarded_when_strategy_enables_same_frame_relocalization():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import HarnessObservation

    class Lifecycle:
        def observe(self, *_args, **_kwargs):
            return StartRestartDecision("active", False,
                active_evidence_current=True, active_observation_id="obs-2")

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"},
            allow_clicks=False, start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move.", width=300, height=200)))
        unknown = _strategy()
        unknown["player"] = {"mode": "unknown", "identity": None, "anchor": None}
        policy.behaviour.install(unknown)
        policy._start_restart = Lifecycle()
        policy._tesseract_executable = None
        policy._last_native_action = {"attempt_id": "move-1", "step": _step("ArrowUp"),
            "action": {"keys": ["ArrowUp"], "duration_ms": 200},
            "arm": None, "lifecycle": False}
        policy._action_records["move-1"] = {"action_id": "move-1", "status": "completed"}
        policy._resolve_action_feedback = lambda *_args: "completed"
        policy.strategy.last_applied_request_id = "before-response"
        calls = []
        original_observe = policy.behaviour.observe
        def record_observe(*args, **kwargs):
            calls.append(dict(kwargs))
            return original_observe(*args, **kwargs)
        policy.behaviour.observe = record_observe

        def apply_response(_observation):
            policy.behaviour.install(_strategy())
            policy.strategy.last_applied_request_id = "new-response"

        policy._harvest_strategic_response = apply_response
        try:
            await policy.decide(HarnessObservation(2, 0.2, image_bytes=_frame(),
                observation_id="obs-2"))
            return calls
        finally:
            await policy.finish_episode()

    calls = asyncio.run(exercise())
    assert len(calls) == 2
    assert calls[1]["previous_step"] == _step("ArrowUp")
    assert calls[1]["previous_action_id"] == "move-1"
    assert calls[1]["physical"] == "completed"
    assert calls[1]["relocalization_pass"] is True


def test_confirmed_action_motion_can_select_candidate_after_visual_mode_arrives():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    unknown = _strategy()
    unknown["player"] = {"mode": "unknown", "identity": None, "anchor": None}
    controller.install(unknown)
    step = _step("ArrowUp")
    controller.observe(_frame(), 1.0, previous_step=step,
        previous_action_id="move-1", physical="completed")

    controller.install(_strategy())
    player = Object(17, (150, 95), 14, .9, (0, -5),
        bbox=(143, 88, 14, 14), displacement_start_at=.9,
        displacement_end_at=1.0)
    controller.detector.detect = lambda *_args, **_kwargs: [player]
    controller._motion_player = lambda *_args, **_kwargs: None
    controller.observe(_frame(), 1.0, previous_step=step,
        previous_action_id="move-1", physical="completed", diagnostics=True)

    assert controller.player is not None
    assert controller.player.id == 17
    candidate = controller.last_localization_diagnostics["selected_candidate"]
    assert candidate["candidate_id"] == 17
    detail = next(row for row in controller.last_localization_diagnostics["candidates"]
        if row["candidate_source"] == "descriptor")
    assert detail["temporal_correlation"] is True
    assert detail["action_alignment"] == pytest.approx(1.0)


def test_same_screenshot_relocalization_does_not_reprocess_movement_feedback():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.now = .9
    controller.player = Object(17, (150, 100), 14, .9, None,
        bbox=(143, 93, 14, 14))
    step = _step("ArrowRight")
    assert controller.dispatched(step, (), action_id="move-1")
    controller.detector.detect = lambda *_args, **_kwargs: [Object(17,
        (150, 100), 14, .9, None, bbox=(143, 93, 14, 14))]
    controller._motion_player = lambda *_args, **_kwargs: None

    first = controller.observe(_frame((150, 100)), 1.0, previous_step=step,
        previous_action_id="move-1", physical="completed", observation_id="obs-1")
    assert first is None
    assert controller.pending is not None
    assert controller.pending.stable == 1

    second = controller.observe(_frame((150, 100)), 1.0, previous_step=step,
        previous_action_id="move-1", physical="unavailable", observation_id="obs-1",
        relocalization_pass=True)

    assert second is None
    assert controller.pending is not None
    assert controller.pending.stable == 1


def test_same_screenshot_relocalization_reuses_confirmed_cursor_position():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    unknown = _strategy()
    unknown["player"] = {"mode": "unknown", "identity": None, "anchor": None}
    controller.install(unknown)
    step = {**_step("ArrowRight"), "mouse_position": (.25, .75)}
    controller.observe(_frame(), 1.0, previous_step=step,
        previous_action_id="click-1", physical="completed")

    controller.install(_strategy(mode="cursor"))
    controller.observe(_frame(), 1.0, previous_step=step,
        previous_action_id="click-1", physical="completed",
        relocalization_pass=True)

    assert controller.cursor == (.25, .75)
    assert controller.player.point == (75.0, 150.0)


def test_relocalization_does_not_confirm_action_that_never_reached_input():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    step = _step("ArrowUp")
    candidate = Object(17, (150, 95), 14, .9, (0, -5),
        bbox=(143, 88, 14, 14), displacement_start_at=.9,
        displacement_end_at=1.0)
    controller.detector.detect = lambda *_args, **_kwargs: [candidate]
    player_calls = []
    controller._player = lambda _detections, keys, interval, **_kwargs: (
        player_calls.append((keys, interval)) or candidate)

    controller.observe(_frame(), 1.0, previous_step=step,
        previous_action_id="move-never-dispatched", physical="cancelled",
        observation_id="same-frame-relocalization", relocalization_pass=True)

    assert player_calls == [((), None)]


def test_confirmed_dispatch_uses_valid_fallback_interval_for_motion_evidence():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    step = _step("ArrowRight")
    candidate = Object(17, (150, 95), 14, .9, None,
        bbox=(143, 88, 14, 14))
    controller.detector.detect = lambda *_args, **_kwargs: [candidate]
    player_calls = []
    motion_calls = []
    controller._player = lambda _objects, keys, interval, **_kwargs: (
        player_calls.append((keys, interval)) or candidate)
    controller._motion_player = lambda _frame, keys, interval, **_kwargs: (
        motion_calls.append((keys, interval)) or None)

    controller.observe(_frame(), 1.0, previous_step=step,
        previous_action_id="confirmed-dispatch", physical="running",
        observation_id="dispatch-observation", action_dispatch_confirmed=True)

    assert player_calls == [(("ArrowRight",), (.9, 1.0))]
    assert motion_calls == [(("ArrowRight",), (.9, 1.0))]


def test_lifecycle_ineligible_observation_skips_player_localization():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.install(_strategy())
    detected_descriptors = []
    def detect(_frame, descriptor, **_kwargs):
        detected_descriptors.append(descriptor)
        return []
    controller.detector.detect = detect

    controller.observe(_frame(), 1.0, diagnostics=True,
        observation_id="restart-menu", localization_eligible=False)

    assert _strategy()["player"]["identity"]["colour"] not in detected_descriptors
    assert controller.player is None
    assert controller.last_localization_diagnostics["decision_reason"] == \
        "lifecycle_not_active"


def test_localization_waits_when_current_lifecycle_evidence_is_not_active():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import HarnessObservation

    class Lifecycle:
        def observe(self, *_args, **_kwargs):
            return StartRestartDecision("active", False,
                reason="current frame lacks active evidence",
                active_evidence_current=False, active_observation_id=None)

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowUp"}, allow_clicks=False,
            start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move.", width=300, height=200)))
        policy._start_restart = Lifecycle()
        policy._tesseract_executable = None
        calls = []
        policy.behaviour.observe = lambda *args, **kwargs: calls.append(kwargs)
        try:
            result = await policy.decide(HarnessObservation(1, 0.2,
                image_bytes=_frame(), observation_id="menu-frame"))
            return result.decision.note, calls
        finally:
            await policy.finish_episode()

    note, calls = asyncio.run(exercise())
    assert note == "ucb_exploration"
    assert len(calls) == 1
    assert calls[0]["localization_eligible"] is False


def test_localization_debug_event_keeps_observation_action_and_screenshot_correlation():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy.debug_dump_enabled = True
    policy.behaviour.last_detection_metrics = {"detected_instances": 2}
    policy.behaviour.last_localization_diagnostics = {
        "source_observation_id": "episode:frame-4", "source_timestamp_s": 1.0,
        "originating_action_id": "action-3", "active_player_descriptor": {},
        "candidates": [], "selected_candidate": None, "accepted": False,
        "rejection_reason": "no_descriptor_candidates",
        "tracking_identity_reset_reason": None}
    emitted = []
    policy._emit_debug_event = lambda kind, payload, **correlation: emitted.append(
        (kind, dict(payload), correlation))

    policy._emit_player_localization_diagnostics(SimpleNamespace(
        captured_at_monotonic_s=12.5), "episode:frame-4", "action-3")

    kind, payload, correlation = emitted[0]
    assert kind == "gcav4.perception_stage_detail"
    assert payload["screenshot_observation_id"] == "episode:frame-4"
    assert payload["screenshot_storage_event"] == "observation.captured"
    assert payload["originating_action_id"] == "action-3"
    assert payload["captured_at_monotonic_s"] == 12.5
    assert correlation == {"observation_id": "episode:frame-4", "action_id": "action-3"}


def test_localization_debug_event_is_not_emitted_when_debug_is_disabled():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy.behaviour.last_localization_diagnostics = {"accepted": False}
    emitted = []
    policy._emit_debug_event = lambda *args, **kwargs: emitted.append(args)

    policy._emit_player_localization_diagnostics(SimpleNamespace(), "obs-1", None)

    assert emitted == []


def test_approach_scoring_uses_target_region_and_protects_region_occupancy():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [{"behaviour": "approach", "target": {
        "colour": "orange", "shape": None, "size": "small"}, "priority": .9}]
    controller.install(strategy)
    controller.viewport = (100, 100)
    controller.player = Object(1, (5, 5), 10, .95, None, bbox=(0, 0, 10, 10))
    target = Object(2, (25, 5), 10, .95, None, bbox=(20, 0, 10, 10))
    row = ("approach", ("orange", None, "small"), target, .9)
    controller.effects[("ArrowRight",)] = (20, 0)
    controller.effects[("ArrowLeft",)] = (-20, 0)
    _right, right_score, *_ = controller.evaluate(_step("ArrowRight"), [row],
        navigation={"mode": "reactive"}, prediction_horizon=.1)
    _left, left_score, *_ = controller.evaluate(_step("ArrowLeft"), [row],
        navigation={"mode": "reactive"}, prediction_horizon=.1)
    assert right_score > left_score

    target = Object(2, (5, 5), 10, .95, None, bbox=(0, 0, 10, 10))
    row = ("approach", ("orange", None, "small"), target, .9)
    controller.effects[("ArrowRight",)] = (20, 0)
    controller.evaluate(_step("ArrowRight"), [row], navigation={"mode": "reactive"},
        prediction_horizon=.1)
    assert controller.last_region_departure
    controller.effects[("ArrowLeft",)] = (-6, 0)
    controller.evaluate(_step("ArrowLeft"), [row], navigation={"mode": "reactive"},
        prediction_horizon=.1)
    assert not controller.last_region_departure


def test_navigation_bonus_requires_the_matching_target_and_behaviour():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.viewport = (100, 100)
    controller.player = Object(1, (20, 50), 10, .95, None)
    target = Object(2, (70, 50), 10, .95, None)
    row = ("collect", ("orange", None, "small"), target, .8)
    controller.effects[("ArrowRight",)] = (0, 0)
    step = _step("ArrowRight")
    base = controller.evaluate(step, (row,), navigation={"mode": "reactive"})[1]
    matching = controller.evaluate(step, (row,), navigation={"mode": "astar",
        "keys": ("ArrowRight",), "target": ("collect", row[1], target.id)})[1]
    wrong_target = controller.evaluate(step, (row,), navigation={"mode": "astar",
        "keys": ("ArrowRight",), "target": ("collect", row[1], 99)})[1]
    wrong_behaviour = controller.evaluate(step, (row,), navigation={"mode": "astar",
        "keys": ("ArrowRight",), "target": ("approach", row[1], target.id)})[1]
    assert matching > base
    assert wrong_target == pytest.approx(base)
    assert wrong_behaviour == pytest.approx(base)


def test_ucb_cannot_override_a_high_priority_region_maintenance_objective():
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.perception import Object

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._game_info = {"width": 100, "height": 100}
    policy._viewport = (100, 100)
    strategy = _strategy()
    strategy["guidance"] = [{"behaviour": "approach", "target": {
        "colour": "orange", "shape": None, "size": "small"}, "priority": .9}]
    policy.behaviour.install(strategy)
    policy.behaviour.viewport = (100, 100)
    policy.behaviour.player = Object(1, (5, 5), 10, .95, None, bbox=(0, 0, 10, 10))
    policy.behaviour.visible = [("approach", ("orange", None, "small"),
        [Object(2, (5, 5), 10, .95, None, bbox=(0, 0, 10, 10))], .9)]
    policy.behaviour.effects[("ArrowRight",)] = (20, 0)
    policy.behaviour.effects[("ArrowLeft",)] = (-6, 0)
    right = ("keys", ("ArrowRight",))
    left = ("keys", ("ArrowLeft",))
    choice = policy.behaviour_choice({right: 100.0, left: 1.0})
    assert choice["arm"] == left


def test_higher_priority_explicit_objective_can_release_approach_region_guard():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [{"behaviour": "approach", "target": {
        "colour": "orange", "shape": None, "size": "small"}, "priority": .8},
        {"behaviour": "collect", "target": {"colour": "blue", "shape": None,
            "size": "small"}, "priority": .95}]
    controller.install(strategy)
    controller.viewport = (100, 100)
    controller.player = Object(1, (5, 5), 10, .95, None, bbox=(0, 0, 10, 10))
    approach = ("approach", ("orange", None, "small"),
        Object(2, (5, 5), 10, .95, None, bbox=(0, 0, 10, 10)), .8)
    collect = ("collect", ("blue", None, "small"),
        Object(3, (24, 5), 10, .95, None, bbox=(19, 0, 10, 10)), .95)
    controller.effects[("ArrowRight",)] = (20, 0)
    controller.evaluate(_step("ArrowRight"), [approach, collect],
        navigation={"mode": "reactive"}, prediction_horizon=.1)
    assert not controller.last_region_departure


def test_observe_compares_descriptor_and_action_correlated_player_identity():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    descriptor_match = Object(1, (40, 40), 10, .97, None, bbox=(35, 35, 10, 10))
    correlated_match = Object(90, (120, 80), 14, .84, (8, 0), bbox=(113, 73, 14, 14))
    controller.detector.detect = lambda *_args, **_kwargs: [descriptor_match]
    calls = []
    controller._player = lambda objects, keys, action_interval=None, **_kwargs: descriptor_match
    def motion(frame, keys, action_interval=None):
        calls.append(tuple(keys))
        return correlated_match
    controller._motion_player = motion

    controller.observe(_frame(), 1.0, previous_step=_step("ArrowRight"),
        previous_action_id="a1", physical="completed", observation_id="obs-1")
    assert calls == [("ArrowRight",)]
    assert controller.player.point == correlated_match.point
    assert controller.localization_source == "action_correlated"
    controller.observe(_frame(), 1.1, observation_id="obs-2")
    assert calls == [("ArrowRight",), ()]
    assert controller.player.point == correlated_match.point
    assert controller.localization_source == "action_correlated"


def test_motion_player_uses_shared_component_geometry_in_source_frame():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.motion_id = 17
    controller.motion_votes[17] = (3.2, frozenset({(1, 0), (0, 1)}))
    frame = np.zeros((640, 1280, 3), np.uint8)
    detected = Object(17, (200, 100), 24, .7, (8, 0),
        displacement_start_at=1.0, displacement_end_at=1.2,
        bbox=(188, 88, 24, 24), component_id=17)
    lightweight = [
        Object(-1, (200, 100), 24, .5, (8, 0),
            displacement_start_at=1.0, displacement_end_at=1.2,
            bbox=(188, 88, 24, 24), component_id=17),
        Object(-2, (300, 100), 24, .5, (0, 8),
            displacement_start_at=1.0, displacement_end_at=1.2,
            bbox=(288, 88, 24, 24), component_id=18)]
    tracking_ids = []

    def observe(*_args, track=True, component_ids=None, **_kwargs):
        if not track:
            return lightweight
        tracking_ids.extend(component_ids or ())
        return [detected] if 17 in (component_ids or ()) else []

    controller.motion_detector.observe_components = observe
    controller.now = 1.2
    controller.observation_id = "motion-observation"
    controller._motion_preprocess_context = {"frame": frame,
        "hsv": cv2.cvtColor(frame, cv2.COLOR_BGR2HSV),
        "component_cache": {}, "template_mask_cache": {},
        "template_gray_cache": {}, "appearance_cache": {},
        "shared_candidates": (), "discovery_stage": 2,
        "colours": ("green",), "registered_colours": ()}
    result = controller._motion_player(frame, ("ArrowRight",), (1.0, 1.2))
    assert result.point == (200, 100)
    assert result.size == 24
    assert result.bbox == (188, 88, 24, 24)
    assert result.displacement == (8, 0)
    assert result.confidence > .86
    assert tracking_ids == [17]


def test_motion_identity_confidence_waits_for_new_action_correlated_displacement():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    identity = 17
    controller.motion_id = identity
    controller.motion_votes[identity] = (2.2, frozenset({(1, 0), (0, 1)}))
    detected = Object(17, (100, 50), 12, .7, None, bbox=(94, 44, 12, 12),
        component_id=17)
    first_frame = np.zeros((640, 1280, 3), np.uint8)
    controller._motion_preprocess_context = {"frame": first_frame,
        "hsv": cv2.cvtColor(first_frame, cv2.COLOR_BGR2HSV),
        "component_cache": {}, "template_mask_cache": {},
        "template_gray_cache": {}, "appearance_cache": {},
        "shared_candidates": (detected,), "discovery_stage": 1,
        "colours": (), "registered_colours": ()}
    first = controller._motion_player(first_frame, ())
    assert first is not None and first.confidence > .65
    assert controller.motion_votes[identity][0] == pytest.approx(2.2)
    controller.motion_votes[identity] = (.4, frozenset({(1, 0)}))
    controller.now = .1
    second_frame = np.zeros((640, 1280, 3), np.uint8)
    controller._motion_preprocess_context = {"frame": second_frame,
        "hsv": cv2.cvtColor(second_frame, cv2.COLOR_BGR2HSV),
        "component_cache": {}, "template_mask_cache": {},
        "template_gray_cache": {}, "appearance_cache": {},
        "shared_candidates": (detected,), "discovery_stage": 1,
        "colours": (), "registered_colours": ()}
    assert controller._motion_player(second_frame, ()) is None
    assert controller.motion_id == identity


def test_player_correlation_votes_once_per_tracked_object_per_observation():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    item = Object(44, (40, 40), 10, .8, (5, 0),
        displacement_start_at=1.0, displacement_end_at=1.1)
    assert controller._player([item], ("ArrowRight",), (1.0, 1.1)) is item
    assert controller.track_votes[44] == pytest.approx(.9)


def test_outcome_feedback_deduplicates_same_record_and_keeps_latest_measurements():
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    evidence = [
        {"evidence_sequence": 1, "action_id": "a1", "source_observation_id": "o1",
            "outcome": "achievement_confirmed", "indicator_changes": {"score": 1},
            "outcomes": [{"behaviour": "collect", "descriptor": ("orange", None, "small"),
                "target_id": 8, "outcome": "achievement_confirmed",
                "indicator_changes": {"score": 1}},
                {"behaviour": "collect", "descriptor": ("orange", None, "small"),
                 "target_id": 8, "outcome": "achievement_confirmed",
                 "indicator_changes": {"score": 1}}]},
        {"evidence_sequence": 2, "action_id": "a2", "source_observation_id": "o2",
            "outcomes": [{"behaviour": "collect", "descriptor": ("orange", None, "small"),
                "target_id": 8, "outcome": "achievement_confirmed",
                "indicator_changes": {"score": 2}}]},
    ]
    behaviour = SimpleNamespace(strategy={"guidance": []}, visible=[], evidence=evidence,
        player=None, localization_source=None, viewport=(100, 100), selected_target=None,
        target_failures={}, navigation_plan={"mode": "reactive"},
        blocked_transition_history=[], perception_counts={},
        _effective_priority=lambda _descriptor, priority: priority)
    feedback = Strategy._gameplay_feedback(SimpleNamespace(behaviour=behaviour,
        _last_measurements=None, _gameplay_plan="", _objective_indicators=[]),
        outcome_cursor=0)
    outcome = feedback["behaviour_outcomes"][0]
    assert outcome["count"] == 2
    assert outcome["indicator_changes"] == {"score": 2}
    assert outcome["action_id"] == outcome["representative_action_id"] == "a2"
    assert outcome["source_observation_id"] == outcome[
        "representative_source_observation_id"] == "o2"
    assert outcome["action_ids"] == ["a1", "a2"]
    assert outcome["source_observation_ids"] == ["o1", "o2"]


def test_tracked_component_identity_requires_matching_detector_provenance():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    player = Object(4, (10, 10), 10, .9, None, bbox=(5, 5, 10, 10),
        detector_provenance=("yellow", None, None))
    other = Object(4, (10, 10), 10, .9, None, bbox=(5, 5, 10, 10),
        detector_provenance=("blue", None, None))
    assert not BehaviourController._same_tracked_component(player, other,
        ("yellow", None, None), ("blue", None, None))


def test_dedup_requires_compatible_appearance_and_geometry():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    same_first = Object(1, (30, 30), 20, .8, None, bbox=(20, 20, 20, 20),
        appearance_similarity=.91, detector_provenance=("orange", None, None),
        appearance_signature=(1.0, .1, .2))
    same_second = Object(8, (31, 30), 21, .9, None, bbox=(20, 20, 22, 20),
        appearance_similarity=.88, detector_provenance=("orange", None, None),
        appearance_signature=(1.0, .1, .2))
    distinct_nested = Object(2, (30, 30), 7, .95, None, bbox=(27, 27, 7, 7),
        appearance_similarity=.2)
    distinct_overlap = Object(3, (43, 30), 12, .9, None, bbox=(38, 24, 12, 12),
        appearance_similarity=.15)
    groups = BehaviourController._deduplicate_visible_targets([
        ("collect", ("orange", None, "small"), [same_first], .8),
        ("approach", ("orange", None, None), [same_second], .9),
        ("avoid", ("blue", None, None), [distinct_nested, distinct_overlap], .7)])
    assert sum(len(objects) for _kind, _descriptor, objects, _priority in groups) == 3
    assert BehaviourController._same_tracked_component(same_first, same_second,
        ("orange", None, "small"), ("orange", None, None))
    assert not BehaviourController._same_tracked_component(same_first, distinct_nested,
        ("orange", None, "small"), ("blue", None, None))


def test_gameplay_feedback_filters_by_outcome_cursor_and_reports_zero_count_classes():
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    behaviour = SimpleNamespace(strategy={"guidance": [
        {"behaviour": "collect", "target": {"colour": "orange", "shape": None,
            "size": "small"}, "priority": .8},
        {"behaviour": "avoid", "target": {"colour": "red", "shape": None,
            "size": "large"}, "priority": .6}]},
        visible=[("collect", ("orange", None, "small"), [object(), object()], .8)],
        evidence=[{"evidence_sequence": 4, "action_id": "old", "source_observation_id": "obs-4",
            "outcomes": [{"behaviour": "collect", "outcome": "no_progress"}]},
            {"evidence_sequence": 5, "action_id": "new", "source_observation_id": "obs-5",
                "outcomes": [{"behaviour": "collect", "outcome": "collected"}]}],
        player=SimpleNamespace(point=(20, 30), confidence=.73),
        localization_source="action_correlated", viewport=(100, 80), selected_target=None,
        target_failures={}, navigation_plan={"mode": "reactive"},
        blocked_transition_history=[], _effective_priority=lambda _descriptor, priority: priority)
    policy = SimpleNamespace(behaviour=behaviour, _last_measurements=None,
        _gameplay_plan="", _objective_indicators=[])
    feedback = Strategy._gameplay_feedback(policy, outcome_cursor=4)
    assert [row["outcome"] for row in feedback["behaviour_outcomes"]] == ["collected"]
    assert feedback["behaviour_outcomes"][0]["action_ids"] == ["new"]
    assert feedback["behaviour_outcomes"][0]["source_observation_ids"] == ["obs-5"]
    assert feedback["current_matches"] == [
        {"behaviour": "collect", "target_descriptor": {"colour": "orange",
            "shape": None, "size": "small"}, "detected_object_count": 2,
            "raw_detector_match_count": 0, "actionable_instance_count": 2, "priority": .8},
        {"behaviour": "avoid", "target_descriptor": {"colour": "red",
            "shape": None, "size": "large"}, "detected_object_count": 0,
            "raw_detector_match_count": 0, "actionable_instance_count": 0, "priority": .6}]
    assert feedback["player_localization_confidence"] == .73
    assert feedback["player_location_source"] == "action_correlated"
    assert feedback["outcome_cursor_end"] == 5
    behaviour.evidence.append({"evidence_sequence": 6, "action_id": "late",
        "source_observation_id": "obs-6", "outcomes": [
            {"behaviour": "collect", "outcome": "no_progress"}]})
    delayed = Strategy._gameplay_feedback(policy, outcome_cursor=5)
    assert delayed["behaviour_outcomes"][0]["action_ids"] == ["late"]
    assert delayed["behaviour_outcomes"][0]["source_observation_ids"] == ["obs-6"]


def test_outcome_cursor_waits_for_harvest_application_after_request_delivery(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    async def exercise():
        strategy = Strategy()
        strategy.outcome_cursor = 4
        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(
            lambda *_args: ("system", "prompt", [("obs-1", b"image", 0)],
                12, (), "bootstrap")))

        async def delivered(_client, *_args, **_kwargs):
            return {"parsed": {}}, .1

        monkeypatch.setattr(Strategy, "_request", delivered)
        metadata = {}
        await strategy._prepare_and_request(SimpleNamespace(), {
            "max_words": 100, "prompt_variant": "v9", "_outcome_cursor_end": 5},
            [(1.0, "obs-1", b"image", 0)], max_images=1, request_id="r1",
            elapsed_s=1.0, source_observation_id="obs-1", request_metadata=metadata)
        assert strategy.outcome_cursor == 4
        assert "outcome_cursor_delivered" not in metadata

        async def failed(_client, *_args, **_kwargs):
            raise OSError("delivery failed")

        monkeypatch.setattr(Strategy, "_request", failed)
        try:
            await strategy._prepare_and_request(SimpleNamespace(), {
                "max_words": 100, "prompt_variant": "v9", "_outcome_cursor_end": 6},
                [(1.1, "obs-2", b"image", 0)], max_images=1, request_id="r2",
                elapsed_s=1.1, source_observation_id="obs-2")
        except OSError:
            pass
        else:
            raise AssertionError("request failure should propagate")
        assert strategy.outcome_cursor == 4

    asyncio.run(exercise())


def test_failed_execution_feedback_keeps_action_and_observation_identity():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.player = Object(1, (150, 100), 14, .9, None, bbox=(143, 93, 14, 14))
    controller.dispatched(_step("ArrowRight"), ("collect",), action_id="action-7")
    controller.observe(_frame(), 1.0, previous_step=_step("ArrowRight"),
        previous_action_id="action-7", physical="failed", observation_id="obs-7")
    evidence = next(row for row in controller.evidence if row.get("action_id") == "action-7")
    assert evidence["source_observation_id"] == "obs-7"
    assert evidence["evidence_sequence"] == 1


def test_targets_rank_by_distance_to_object_geometry():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.viewport = (200, 100)
    controller.player = Object(1, (0, 5), 10, .95, None, bbox=(-5, 0, 10, 10))
    center_near = Object(2, (25, 5), 10, .9, None, bbox=(20, 0, 10, 10))
    region_near = Object(3, (60, 5), 100, .9, None, bbox=(10, 0, 100, 10))
    controller.visible = [("collect", ("blue", None, None), [center_near], .8),
        ("collect", ("orange", None, None), [region_near], .8)]
    targets = controller.targets()
    assert targets[0][2].id == region_near.id


def test_player_detection_is_removed_and_overlapping_descriptor_detections_are_deduped():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [{"behaviour": "collect", "target": {
        "colour": "yellow", "shape": None, "size": None}, "priority": .8}]
    controller.install(strategy)
    controller.observe(_frame(collection=False), 1.0)
    assert controller.player is not None
    assert controller.visible == []
    counts = controller.perception_counts[("collect", ("yellow", None, None))]
    assert counts == {"raw_detector_match_count": 1, "actionable_instance_count": 0}

    first = Object(10, (30, 30), 16, .8, None, bbox=(20, 20, 20, 20),
        appearance_similarity=.92, appearance_signature=(.9, .1, .2))
    duplicate = Object(2, (31, 31), 22, .95, None, bbox=(19, 19, 22, 22),
        appearance_similarity=.90, appearance_signature=(.9, .1, .2))
    other = Object(3, (70, 70), 14, .9, None, bbox=(63, 63, 14, 14))
    groups = controller._deduplicate_visible_targets([
        ("collect", ("orange", None, None), [first, other], .6),
        ("approach", ("red", None, None), [duplicate], .9)])
    assert sum(len(objects) for *_prefix, objects, _priority in groups) == 2


def test_v9_dynamic_prompt_omits_candidates_and_describes_classes():
    from agents._gcav4.strategy import Strategy

    snapshot = {"prompt_variant": "v9", "guidance": {"player": {}, "guidance": []},
        "measurements": {}, "controls": {}, "gameplay_plan": "", "memory": {}, "notes": "",
        "feedback": {}, "objective_indicators": [], "v9_objects": {},
        "visual_candidates": [{"candidate_id": "c1"}]}
    prompt = Strategy._build_prompt(snapshot)
    assert "c1" not in prompt
    assert "Visual candidates:" not in prompt


def test_direct_avoidance_scoring_uses_the_occupied_target_region():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.viewport = (300, 200)
    controller.player = Object(1, (40, 100), 10, .95, None)
    target = Object(2, (120, 100), 40, .95, None, bbox=(100, 90, 40, 20))
    descriptor = ("orange", None, "medium")
    controller.effects[("ArrowLeft",)] = (-20, 0)
    controller.effects[("ArrowRight",)] = (20, 0)
    row = ("avoid", descriptor, target, 1.0)
    _left, left_score, *_ = controller.evaluate(_step("ArrowLeft"), [row],
        navigation={"mode": "reactive"})
    _right, right_score, *_ = controller.evaluate(_step("ArrowRight"), [row],
        navigation={"mode": "reactive"})
    assert left_score > right_score


def test_v9_strategy_waits_after_active_handoff_while_sampling_frames(monkeypatch):
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.strategy import Strategy

    async def exercise():
        submitted = []
        timing_events = []
        def prepare(snapshot, entries, max_images):
            submitted.append(max_images)
            return "system", "prompt", [(row[1], row[2]) for row in entries], 4, ()
        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(prepare))

        class Client:
            debug_writer = None
            model = "test-model"
            async def run_structured(self, **_kwargs):
                return {"text": "{}", "parsed": {}, "usage": {},
                    "finish_reason": "stop"}, .01

        policy = SimpleNamespace(client=Client(), _context=SimpleNamespace(game=
            SimpleNamespace(name="test", description="rules", player=None)),
            behaviour=SimpleNamespace(strategy={}, visible=[], evidence=[], player=None,
                localization_source=None, viewport=(300, 200)),
            _last_measurements=None, _gameplay_plan="", _objective_indicators=[],
            _strategic_max_words=100, _strategic_screenshot_frequency_s=.3,
            _strategic_initial_wait_s=10, _strategic_interval_s=10,
            _score_context_generation=0, strategic_model_id="test",
            strategy_controls=lambda: ({"ArrowRight"}, set()),
            _emit_debug_event=lambda name, payload: timing_events.append((name, payload)))
        strategy = Strategy()
        strategy.submit(policy, SimpleNamespace(t=1, observation_id="active-1", image_bytes=_frame(),
            screenshot_path=None), active=True)
        strategy.submit(policy, SimpleNamespace(t=10.9, observation_id="active-2", image_bytes=_frame(),
            screenshot_path=None), active=True)
        assert strategy.inflight is None
        assert [row[1] for row in strategy.frames] == ["active-1", "active-2"]
        strategy.submit(policy, SimpleNamespace(t=11, observation_id="active-3", image_bytes=_frame(),
            screenshot_path=None), active=True)
        assert strategy.inflight is not None
        await strategy.inflight
        assert submitted == [4]
        stages = {payload.get("stage") for name, payload in timing_events
            if name == "gcav4.strategic_preparation_timing"}
        assert {"synchronous_snapshot_capture", "snapshot_assembly",
            "asynchronous_screenshot_prompt_preparation",
            "provider_payload_preparation"} <= stages

    asyncio.run(exercise())


def test_v9_initial_wait_spans_lifecycle_resets_and_uses_fresh_screenshots(monkeypatch):
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.strategy import Strategy

    async def exercise():
        prepared = []
        def prepare(snapshot, entries, max_images):
            prepared.append([row[1] for row in entries])
            return "system", "prompt", [(row[1], row[2]) for row in entries], 4, ()
        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(prepare))

        class Client:
            debug_writer = None
            model = "test-model"
            async def run_structured(self, **_kwargs):
                return {"text": "{}", "parsed": {}, "usage": {},
                    "finish_reason": "stop"}, .01

        policy = SimpleNamespace(client=Client(), _context=SimpleNamespace(game=
            SimpleNamespace(name="test-game", description="rules", player=None)),
            behaviour=SimpleNamespace(strategy={}, visible=[], evidence=[], player=None,
                localization_source=None, viewport=(300, 200)),
            _last_measurements=None, _gameplay_plan="", _objective_indicators=[],
            _strategic_max_words=100, _strategic_screenshot_frequency_s=.1,
            _strategic_initial_wait_s=10, _strategic_interval_s=8,
            _score_context_generation=0, strategic_model_id="test-model",
            strategy_controls=lambda: ({"ArrowRight"}, set()),
            _emit_debug_event=lambda *_args: None)
        strategy = Strategy()

        def obs(t, name):
            return SimpleNamespace(t=t, observation_id=name, image_bytes=_frame(),
                screenshot_path=None)

        strategy.submit(policy, obs(1, "episode-frame-1"), active=True)
        strategy.submit(policy, obs(3, "episode-frame-3"), active=False)
        policy._score_context_generation = 1
        strategy.invalidate_context(1)
        strategy.submit(policy, obs(4, "new-context-frame-4"), active=True)
        strategy.submit(policy, obs(10.9, "new-context-frame-10"), active=True)
        assert strategy.inflight is None
        strategy.submit(policy, obs(11.1, "new-context-frame-11"), active=True)
        assert strategy.inflight is None
        strategy.submit(policy, obs(12.0, "new-context-frame-12"), active=True)
        assert strategy.inflight is not None
        await strategy.inflight
        assert prepared == [["new-context-frame-4", "new-context-frame-10",
            "new-context-frame-11", "new-context-frame-12"]]

    asyncio.run(exercise())


def test_v9_screenshots_sample_during_uncertain_lifecycle_and_refill_before_request(
        monkeypatch):
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.strategy import Strategy

    async def exercise():
        prepared = []

        def prepare(snapshot, entries, max_images):
            selected = Strategy._select_representative_frames(entries,
                max_images=max_images)
            prepared.append([row[1] for row in selected])
            return "system", "prompt", [(row[1], row[2]) for row in selected], 4, ()

        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(prepare))

        class Client:
            debug_writer = None
            model = "test-model"

            async def run_structured(self, **_kwargs):
                return {"text": "{}", "parsed": {}, "usage": {},
                    "finish_reason": "stop"}, .01

        policy = SimpleNamespace(client=Client(), _context=SimpleNamespace(game=
            SimpleNamespace(name="test-game", description="rules", player=None)),
            behaviour=SimpleNamespace(strategy={}, visible=[], evidence=[], player=None,
                localization_source=None, viewport=(300, 200)),
            _last_measurements=None, _gameplay_plan="", _objective_indicators=[],
            _strategic_max_words=100, _strategic_screenshot_frequency_s=.4,
            _strategic_initial_wait_s=1, _strategic_interval_s=3,
            _score_context_generation=0, strategic_model_id="test-model",
            strategy_controls=lambda: ({"ArrowRight"}, set()),
            _emit_debug_event=lambda *_args: None)
        strategy = Strategy(max_images=2)

        def obs(timestamp, identifier):
            return SimpleNamespace(t=timestamp, observation_id=identifier,
                image_bytes=_frame(), screenshot_path=None)

        strategy.submit(policy, obs(1, "uncertain-1"), active=False)
        strategy.submit(policy, obs(1.5, "uncertain-2"), active=False)
        assert [row[1] for row in strategy.frames] == ["uncertain-1", "uncertain-2"]

        policy._score_context_generation = 1
        strategy.invalidate_context(1)
        strategy.submit(policy, obs(2.1, "new-uncertain-1"), active=False)
        assert [row[1] for row in strategy.frames] == ["new-uncertain-1"]
        strategy.submit(policy, obs(5, "active-before-due"), active=True)
        assert strategy.inflight is None
        strategy.submit(policy, obs(6, "active-due"), active=True)
        assert strategy.inflight is not None
        await strategy.inflight

        assert len(prepared) == 1
        assert prepared[0][-1] == "active-due"
        assert len(prepared[0]) == 2
        assert not set(prepared[0]) & {"uncertain-1", "uncertain-2"}

    asyncio.run(exercise())


def test_v9_named_action_is_added_to_the_native_candidate_action():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.gameplay import _merge_behaviour
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["controls"]["actions"] = [{"name": "dig", "key": "e", "mouse_button": None}]
    strategy["guidance"] = [{"behaviour": "collect", "target": {
        "colour": "orange", "shape": None, "size": "small"}, "priority": .9,
        "action_name": "dig"}]
    cpu.install(strategy)
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (150, 100), 14, .95, None)
    target = Object(2, (160, 100), 12, .95, None)
    evaluated, score, *_ = cpu.evaluate(_step("ArrowRight"),
        [("collect", ("orange", None, "small"), target, .9)])
    dispatched = _merge_behaviour(None, evaluated, cpu.viewport)
    assert score > 0
    assert "e" in dispatched["keys"]


def test_target_specific_named_mouse_action_replaces_conflicting_button_and_targets_object():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.gameplay import _merge_behaviour
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["controls"]["actions"] = [{"name": "construct", "key": None,
        "mouse_button": "right"}]
    strategy["guidance"] = [{"behaviour": "collect", "target": {
        "colour": "orange", "shape": None, "size": "small"}, "priority": .9,
        "action_name": "construct"}]
    cpu.install(strategy)
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (116, 108), 12, .95, None)
    evaluated, _score, _confidence, _kinds = cpu.evaluate(
        {**_step("ArrowRight"), "mouse_buttons": ["left"]},
        [("collect", ("orange", None, "small"), target, .9)])
    dispatched = _merge_behaviour(None, evaluated, cpu.viewport)
    assert dispatched["buttons"] == ["right"]
    assert (dispatched["x"], dispatched["y"]) == (116, 108)
    names = [row.get("action_name") for row in cpu.strategy["guidance"]
        if row["behaviour"] == "collect"]
    assert names == ["construct"]


def test_runtime_named_mouse_dispatch_evidence_uses_final_canonical_action():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.perception import Object
    from harnesses.base import HarnessObservation

    class ActiveLifecycle:
        def observe(self, *args, **kwargs):
            return SimpleNamespace(state="active", owns_input=False,
                action=None, attempt_id=None)

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
            allow_clicks=True, start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            width=300, height=200)))
        policy._start_restart = ActiveLifecycle()
        strategy = _strategy()
        strategy["controls"]["actions"] = [{"name": "construct", "key": None,
            "mouse_button": "right"}]
        strategy["guidance"] = [{"behaviour": "collect", "target": {
            "colour": "orange", "shape": None, "size": "small"}, "priority": .9,
            "action_name": "construct"}]
        policy.behaviour.install(strategy)
        policy.behaviour_choice = lambda: {
            "final_action": {"buttons": ["right"], "x": 183, "y": 108, "duration_ms": 100},
            "arm": ("idle",), "step": {"keys": [], "mouse_buttons": ["right"],
                "mouse_position": [.61, .54], "duration_ms": 100},
            "kinds": ("collect",),
            "targets": [("collect", ("orange", None, "small"),
                Object(22, (183, 108), 12, .9, None), .9)],
            "navigation": {"mode": "reactive", "route": ()}}
        events = []
        policy._emit_debug_event = lambda name, payload: events.append((name, payload))
        try:
            result = await policy.decide(HarnessObservation(1, 1.0,
                image_bytes=_frame(), observation_id="named-action-frame",
                public_info={"width": 300, "height": 200}))
            return policy, result, events
        finally:
            await policy.finish_episode()

    policy, result, events = asyncio.run(exercise())
    canonical = result.decision.plan.actions[0]
    assert canonical["action"] == "click"
    assert canonical["button"] == "right"
    assert (canonical["x"], canonical["y"]) == (183, 108)
    action = policy._last_native_action
    assert policy._action_records[action["attempt_id"]]["named_action_names"] == (
        "construct",)
    assert not any(name == "gca_v4.named_action_dispatched" for name, _ in events)
    proposed = next(payload for name, payload in events
        if name == "gca_v4.action_proposed")
    assert proposed["action_id"] == action["attempt_id"]
    assert proposed["source_observation_id"] == "named-action-frame"
    assert proposed["state"] == "selected"

    from types import SimpleNamespace
    policy._resolve_action_feedback({"attempt_id": action["attempt_id"]}, "pending",
        1.1, SimpleNamespace(
            input_events=({"gca_action_id": action["attempt_id"],
                "source_observation_id": "named-action-frame",
                "physical_dispatch_id": "dispatch-1"},),
            execution_events=({"gca_action_id": action["attempt_id"],
                "pre_action_observation_id": "named-action-frame", "state": "running"},)))
    dispatched = next(payload for name, payload in events
        if name == "gca_v4.named_action_dispatched")
    assert dispatched["action_id"] == action["attempt_id"]
    assert dispatched["source_observation_id"] == "named-action-frame"
    assert dispatched["physical_dispatch_ids"] == ["dispatch-1"]
    assert dispatched["target_ids"] == [22]
    policy._resolve_action_feedback({"attempt_id": action["attempt_id"]}, "pending",
        1.2, SimpleNamespace(input_events=(), execution_events=({
            "gca_action_id": action["attempt_id"],
            "pre_action_observation_id": "named-action-frame", "state": "completed"},)))
    executed = next(payload for name, payload in events
        if name == "gca_v4.named_action_execution")
    assert executed["action_id"] == action["attempt_id"]
    assert executed["source_observation_id"] == "named-action-frame"


def test_sequence_retry_limit_blocks_exhausted_action_for_localized_and_unlocalized_paths():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    strategy = _strategy()
    strategy["controls"]["actions"] = [{"name": "dig", "key": "x",
        "mouse_button": None}]
    strategy["guidance"] = [{"behaviour": "collect", "target": descriptor,
        "priority": .8, "action_name": "dig"}]
    strategy["behaviour_sequence"] = [{"id": "dig-once", "behaviour": "collect",
        "target": descriptor, "action_name": "dig", "start_conditions": [],
        "success_conditions": [{"kind": "action_outcome", "target": None,
            "indicator": None, "operator": "eq", "value": None, "relation": None,
            "outcome": "achievement_confirmed"}],
        "interrupt_conditions": [], "max_attempts": 1}]
    localized = BehaviourController()
    localized.install(strategy)
    localized.viewport = (300, 200)
    localized.player = Object(1, (100, 100), 12, .9, None)
    target = Object(2, (105, 100), 12, .9, None)
    localized.visible = [("collect", ("orange", None, "small"), [target], .8)]
    from agents._gcav4.agent import GcaV4Policy
    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy.behaviour = localized
    policy._game_info = {"controls": "", "description": "", "width": 300, "height": 200}
    policy._viewport = (300, 200)
    chosen = policy.behaviour_choice({("idle",): 0.0, ("keys", ("x",)): 1.0})
    assert "x" in chosen["step"]["keys"]
    assert localized.dispatched(chosen["step"], chosen["kinds"],
        action_id="first-stage-action", targets=chosen["targets"],
        named_action_names=("dig",))
    localized._record_action_outcome("other-action", "achievement_confirmed")
    assert localized._active_behaviour_stage() is not None
    localized._record_action_outcome("first-stage-action", "input_execution_confirmed")
    assert localized.behaviour_sequence_state[0]["state"] == "awaiting_verification"
    assert localized._active_behaviour_stage() is not None
    # The final action is suspended until target-specific measurement arrives.
    evaluated, _score, _confidence, _kinds = localized.evaluate(_step("ArrowRight"),
        [("collect", ("orange", None, "small"), target, .8)])
    assert "x" not in evaluated["keys"]
    identity = ("collect", ("orange", None, "small"), target.id)
    localized.pending_achievement_confirmations[identity] = {
        "first-stage-action": {"target_disappeared_near": True, "target_point": target.point}}
    feedback = localized.apply_measurement_feedback({"request_id": "stage-verification",
        "reward": .1, "indicator_changes": {"Battery": 1},
        "resource_indicator_changes": {"Battery": 1},
        "indicator_values": [{"name": "Battery", "value": 10}],
        "attributed_action_ids": [], "attributed_action_ids_by_indicator": {
            "Battery": ["first-stage-action"]}, "action_count_by_indicator": {"Battery": 1}})
    assert feedback[0]["achievement_confirmed"] is True
    assert localized.behaviour_sequence_state[0]["state"] == "succeeded"

    unlocalized = BehaviourController()
    unlocalized.install(strategy)
    unlocalized.visible = [("collect", ("orange", None, "small"), [target], .8)]
    assert unlocalized.dispatched({"keys": ["x"], "mouse_buttons": [],
        "mouse_position": None, "duration_ms": 100}, ("collect",),
        action_id="unlocalized-stage", targets=[("collect", ("orange", None, "small"),
            target, .8)], named_action_names=("dig",))
    state = unlocalized.behaviour_sequence_state[0]
    assert state["attempts"] == 1
    unlocalized._record_action_outcome("unlocalized-stage", "input_execution_confirmed")
    assert unlocalized._active_behaviour_stage() is not None
    assert state["state"] == "awaiting_verification"
    unlocalized.apply_measurement_feedback({"request_id": "unlocalized-verification",
        "reward": 0, "indicator_changes": {}, "resource_indicator_changes": {},
        "indicator_values": [], "attributed_action_ids": [],
        "attributed_action_ids_by_indicator": {"Battery": ["unlocalized-stage"]},
        "action_count_by_indicator": {"Battery": 1}})
    assert unlocalized._active_behaviour_stage() is None
    assert unlocalized.behaviour_sequence_attempts["dig-once"] == 1

    timed_out = BehaviourController()
    timed_out.install(strategy)
    timed_out.visible = [("collect", ("orange", None, "small"), [target], .8)]
    timed_out.dispatched({"keys": ["x"], "mouse_buttons": [],
        "mouse_position": None, "duration_ms": 100}, ("collect",),
        action_id="timeout-stage", targets=[("collect", ("orange", None, "small"),
            target, .8)], named_action_names=("dig",))
    timed_out._record_action_outcome("timeout-stage", "input_execution_confirmed")
    timeout_state = timed_out.behaviour_sequence_state[0]
    assert timeout_state["state"] == "awaiting_verification"
    timed_out.strategic_measurement_started("timeout-request", 0.0, 130.0)
    timed_out.now = timeout_state["verification_deadline_s"]
    assert timed_out._active_behaviour_stage() is None


def test_stage_success_conditions_cannot_be_bypassed_by_achievement_outcome():
    from agents._gcav4.behaviour import BehaviourController

    strategy = _strategy()
    strategy["behaviour_sequence"] = [{"id": "explicit-check",
        "behaviour": "interact", "target": {"colour": "orange", "shape": None,
            "size": "small"}, "start_conditions": [],
        "success_conditions": [{"kind": "action_outcome", "target": None,
            "indicator": None, "operator": "eq", "value": None, "relation": None,
            "outcome": "visual_effect_observed"}],
        "interrupt_conditions": [], "max_attempts": 1}]
    cpu = BehaviourController()
    cpu.install(strategy)
    state = cpu.behaviour_sequence_state[0]
    state.update(state="awaiting_verification", last_action_id="the-action",
        verification_received=True)
    cpu.action_outcomes["the-action"] = "achievement_confirmed"

    assert cpu._active_behaviour_stage()["id"] == "explicit-check"
    assert state["state"] == "awaiting_verification"


def test_stage_without_success_conditions_accepts_only_correlated_achievement():
    from agents._gcav4.behaviour import BehaviourController

    strategy = _strategy()
    strategy["behaviour_sequence"] = [{"id": "implicit-check",
        "behaviour": "interact", "target": {"colour": "orange", "shape": None,
            "size": "small"}, "start_conditions": [], "success_conditions": [],
        "interrupt_conditions": [], "max_attempts": 1}]
    cpu = BehaviourController()
    cpu.install(strategy)
    state = cpu.behaviour_sequence_state[0]
    state.update(state="awaiting_verification", last_action_id="the-action",
        verification_received=True)
    cpu.action_outcomes["different-action"] = "achievement_confirmed"
    assert cpu._active_behaviour_stage() is not None
    cpu.action_outcomes["the-action"] = "achievement_confirmed"
    assert cpu._active_behaviour_stage() is None
    assert state["state"] == "succeeded"


def test_stage_verification_uses_correlated_request_lifecycle():
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.perception import Object

    policy = GcaV4Policy({"gcav4_backend": "cpu",
        "gcav4_strategy_interval_s": 5, "gcav4_timeout_s": 20})
    cpu = policy.behaviour
    strategy = _strategy()
    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    strategy["behaviour_sequence"] = [{"id": "verify-collect",
        "behaviour": "collect", "target": descriptor, "start_conditions": [],
        "success_conditions": [], "interrupt_conditions": [], "max_attempts": 1}]
    cpu.install(strategy)
    assert cpu.stage_verification_window_s == 25
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (130, 100), 12, .95, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.visible = [("collect", identity[1], [target], .8)]
    assert cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="collect-action",
        targets=[("collect", identity[1], target, .8)])
    cpu._record_action_outcome("collect-action", "input_execution_confirmed")
    state = cpu.behaviour_sequence_state[0]
    cpu.strategic_measurement_started("measurement-1", 20.0, 20.0)
    assert state["verification_deadline_s"] == 40.0
    assert state["verification_request_id"] == "measurement-1"
    cpu.strategic_measurement_started("measurement-2", 30.0, 20.0)
    assert state["verification_deadline_s"] == 40.0
    cpu.now = 39.0
    assert cpu._active_behaviour_stage() is not None
    assert state["state"] == "awaiting_verification"

    cpu.pending_achievement_confirmations[identity] = {
        "collect-action": {"target_disappeared_near": True,
            "target_point": target.point}}
    result = cpu.apply_measurement_feedback({"request_id": "post-action-measurement",
        "reward": .1, "indicator_changes": {"Battery": 1},
        "resource_indicator_changes": {"Battery": 1},
        "indicator_values": [{"name": "Battery", "value": 11}],
        "attributed_action_ids": ["collect-action"],
        "attributed_action_ids_by_indicator": {"Battery": ["collect-action"]},
        "action_count_by_indicator": {"Battery": 1}})
    assert result[0]["action_id"] == "collect-action"
    assert result[0]["achievement_confirmed"]
    assert state["state"] == "succeeded"


def test_stage_verification_resolves_on_correlated_measurement_failure():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["behaviour_sequence"] = [{"id": "verify", "behaviour": "collect",
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "start_conditions": [], "success_conditions": [],
        "interrupt_conditions": [], "max_attempts": 2}]
    cpu.install(strategy)
    state = cpu.behaviour_sequence_state[0]
    state.update(state="awaiting_verification", last_action_id="action-1",
        attempt_started_at_s=3.0)
    cpu.strategic_measurement_started("request-1", 4.0, 9.0)
    cpu.strategic_measurement_finished("request-1", success=False)
    assert state["state"] == "pending"
    assert state["verification_outcome"] is None
    assert state["verification_request_id"] is None


def test_action_outcome_preserves_verified_result_and_deadline():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["behaviour_sequence"] = [{"id": "verify", "behaviour": "collect",
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "start_conditions": [], "success_conditions": [],
        "interrupt_conditions": [], "max_attempts": 2}]
    cpu.install(strategy)
    state = cpu.behaviour_sequence_state[0]
    state.update(state="running", last_action_id="action-1", attempts=1)
    cpu._record_action_outcome("action-1", "achievement_confirmed", measurement=True)
    cpu.now = 5.0
    cpu._record_action_outcome("action-1", "input_execution_confirmed")
    assert cpu.last_action_outcome == "achievement_confirmed"
    assert cpu.action_outcomes["action-1"] == "achievement_confirmed"
    assert state["verification_received"] is True
    assert state["state"] == "running"


def test_behaviour_feedback_records_distinct_action_outcome_classes():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (110, 100), 12, .95, None)
    cpu.visible = [("attack", ("red", None, "small"), [target], .8)]
    cpu.dispatched(_step("ArrowRight"), ("attack",), action_id="classified-action",
        targets=[("attack", ("red", None, "small"), target, .8)])
    cpu.pending.confirmed_at = 0
    cpu.now = 1
    cpu.visible = []
    feedback = cpu._feedback("completed", "classified-action")

    assert feedback["input_execution_confirmed"] is True
    assert feedback["visual_effect_observed"] is True
    assert feedback["effect_inconclusive"] is True
    assert feedback["achievement_confirmed"] is False
    assert feedback["gameplay_failure_confirmed"] is False
    assert cpu.action_outcomes["classified-action"] == "effect_inconclusive"

    cpu._record_action_outcome("classified-action", "achievement_confirmed",
        measurement=True)
    cpu._record_action_outcome("classified-action", "input_execution_confirmed")
    assert cpu.action_outcomes["classified-action"] == "achievement_confirmed"


def test_confirmed_behaviour_progress_credits_one_weighted_action_reward():
    from types import SimpleNamespace
    from agents._gcav4.gameplay import GcaV4GameplayMixin

    action_id = "progress-action"
    arm = ("keys", ("ArrowRight",))
    from agents._gcav4.cpu import V4UCBExplorer
    explorer = V4UCBExplorer()
    events = []
    policy = SimpleNamespace(
        _action_records={action_id: {"status": "completed", "arm": arm}},
        explorer=explorer,
        _emit_debug_event=lambda *args: events.append(args))
    outcome = {"input_execution_completed": True,
        "outcomes": [
            {"behaviour": "collect", "target_id": 4, "priority": .8,
                "outcome": "distance_improved"},
            {"behaviour": "collect", "target_id": 5, "priority": .8,
                "outcome": "distance_improved"},
            {"behaviour": "collect", "target_id": 18, "priority": .8,
                "outcome": "movement_away"}]}

    assert GcaV4GameplayMixin._credit_behaviour_outcome(
        policy, outcome, action_id=action_id) is True
    assert GcaV4GameplayMixin._credit_behaviour_outcome(
        policy, outcome, action_id=action_id) is False

    explorer.finalize_execution_rewards(now_s=20.)
    assert explorer.stats[arm] == pytest.approx([.2 / 3, 1.])
    assert events[0][0] == "gcav4.behaviour_action_feedback"
    assert events[0][1]["action_id"] == action_id
    assert events[0][1]["target_ids"] == [4, 5, 18]


def test_unconfirmed_behaviour_outcome_does_not_credit_action_reward():
    from types import SimpleNamespace
    from agents._gcav4.gameplay import GcaV4GameplayMixin

    credits = []
    policy = SimpleNamespace(
        _action_records={"unconfirmed": {"status": "completed",
            "arm": ("keys", ("ArrowRight",))}},
        explorer=SimpleNamespace(_credit_arm=lambda *args, **kwargs:
            credits.append((args, kwargs))),
        _emit_debug_event=lambda *args: None)

    assert GcaV4GameplayMixin._credit_behaviour_outcome(policy, {
        "action_id": "unconfirmed", "input_execution_completed": False,
        "outcomes": [{"behaviour": "collect", "target_id": 4,
            "priority": .8, "outcome": "distance_improved"}]}) is False
    assert credits == []


def test_physical_movement_failure_is_not_reported_as_gameplay_failure():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"),
        [Object(2, (150, 100), 12, .95, None)], .8)]
    assert cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="failed-input")
    result = cpu._feedback("failed", "failed-input")
    assert result["outcome"] == "execution_failed"
    assert result["input_execution_confirmed"] is False
    assert result["gameplay_failure_confirmed"] is False


def test_episode_memory_consolidation_uses_selected_prompt_system_message(
        tmp_path, monkeypatch):
    import asyncio
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4 import prompt_v8, prompt_v9, strategic_memory

    captured = []
    def save(_path, _lessons, *, system_prompts):
        captured.append(system_prompts[0])
        return {"memory": "retained"}
    monkeypatch.setattr(strategic_memory, "add_transferable_lessons", save)

    async def exercise(variant):
        policy = GcaV4Policy({"gcav4_backend": "cpu",
            "gcav4_strategic_prompt": variant,
            "gcastarter_training_memory": True,
            "gcav4_memory_path": str(tmp_path / f"{variant}.md"),
            "gcav4_max_words": 41})
        content = "Verified approach then interaction raised the objective."
        policy._episode_memory = [{"id": "lesson", "category": "TECHNIQUES",
            "content": content}]
        policy._confirmed_lesson_provenance = [{"entry_id": "lesson",
            "action_id": "action-1", "measurement_request_id": "measure-1",
            "verified_content": content, "execution_status": "completed",
            "objective_evidence": {"indicators": {"Goal": 1}}}]
        await policy._consolidate_episode_memory()

    asyncio.run(exercise("v8"))
    asyncio.run(exercise("v9"))
    expected = [prompt_v8.SYSTEM.format(max_words=41),
        prompt_v9.SYSTEM.format(max_words=41)]
    assert captured == expected


def test_v9_unlocalized_sequence_action_waits_for_its_start_condition():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.viewport = (300, 200)
    strategy = _strategy()
    target_descriptor = {"colour": "gray", "shape": None, "size": "small"}
    strategy["controls"]["actions"] = [{"name": "dig", "key": "e",
        "mouse_button": None}]
    strategy["guidance"] = [{"behaviour": "collect", "target": target_descriptor,
        "priority": .8}]
    strategy["behaviour_sequence"] = [{"id": "dig-when-ready", "behaviour": "collect",
        "target": target_descriptor, "action_name": "dig",
        "start_conditions": [{"kind": "resource", "target": None,
            "indicator": "Stone", "operator": "gt", "value": 2,
            "relation": None, "outcome": None}],
        "success_conditions": [], "interrupt_conditions": [], "max_attempts": 2}]
    cpu.install(strategy)
    cpu.visible = [("collect", ("gray", None, "small"),
        [Object(6, (90, 70), 14, .9, None)], .8)]
    cpu.resource_measurement_values["Stone"] = 1
    step, kinds, targets = cpu.unlocalized_action(_step("ArrowRight"))
    assert step["keys"] == ["ArrowRight"]
    assert kinds == () and targets == ()


def test_v9_named_target_action_executes_without_player_localization():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.viewport = (300, 200)
    strategy = _strategy()
    strategy["controls"]["actions"] = [{"name": "construct", "key": None,
        "mouse_button": "right"}]
    target_descriptor = {"colour": "gray", "shape": None, "size": "small"}
    strategy["guidance"] = [{"behaviour": "interact", "target": target_descriptor,
        "priority": .8, "action_name": "construct"}]
    cpu.install(strategy)
    cpu.visible = [("interact", ("gray", None, "small"),
        [Object(6, (90, 70), 14, .9, None)], .8)]
    step, kinds, targets = cpu.unlocalized_action(_step("ArrowRight"))
    assert step["mouse_buttons"] == ["right"]
    assert step["mouse_position"] == [.3, .35]
    assert kinds == ("interact",)
    assert targets[0][2].id == 6


def test_v9_spatial_precondition_applies_to_the_selected_instance():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.viewport = (300, 200)
    strategy = _strategy()
    descriptor = {"colour": "gray", "shape": None, "size": "small"}
    strategy["guidance"] = [{"behaviour": "collect", "target": descriptor, "priority": .8}]
    strategy["behaviour_sequence"] = [{"id": "collect-nearby", "behaviour": "collect",
        "target": descriptor, "max_attempts": 2, "success_conditions": [],
        "interrupt_conditions": [], "start_conditions": [{
            "kind": "distance", "target": descriptor, "operator": "lt", "value": 30}]}]
    controller.install(strategy)
    controller.player = Object(1, (50, 50), 8, .95, None)
    near = Object(2, (60, 50), 6, .90, None)
    far = Object(3, (180, 50), 6, .95, None)
    controller.visible = [("collect", ("gray", None, "small"), [far], .8)]
    assert not controller.targets()
    assert controller.behaviour_sequence_state[0]["state"] == "pending"
    controller.visible = [("collect", ("gray", None, "small"), [far, near], .8)]
    assert [row[2].id for row in controller.targets()] == [near.id]


def test_v9_player_is_available_as_a_semantic_screenshot_candidate():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    candidates = cpu.visual_candidates("frame-player")
    assert any("player" in row["behaviours"] and row["descriptor"] ==
        strategy["player"]["identity"] for row in candidates)


def test_v9_feedback_counts_repeated_equivalent_outcomes_and_keeps_significant_events():
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    outcome = {"behaviour": "collect", "target_id": 4,
        "descriptor": ("orange", None, "small"), "outcome": "no_progress"}
    behaviour = SimpleNamespace(visible=[], evidence=[
        {"action_id": f"a{index}", "outcomes": [dict(outcome)]}
        for index in range(5)] + [{"action_id": "a-collected", "outcomes": [
            {**outcome, "outcome": "collected"}]},
        {"action_id": "failed-action", "outcome": "execution_failed",
            "guided_behaviours": ["collect"], "outcomes": []},
        {"action_id": "blocked-action", "blocked": True,
            "outcomes": [{**outcome, "action_id": "blocked-action",
                "outcome": "blocked_movement"}]}], player=None, localization_source=None,
        viewport=(300, 200), selected_target=None, target_failures={},
        navigation_plan={"mode": "frontier", "route": ()}, blocked_transition_history=[])
    feedback = Strategy._gameplay_feedback(SimpleNamespace(behaviour=behaviour,
        _last_measurements=None))
    repeated = next(row for row in feedback["behaviour_outcomes"]
        if row["outcome"] == "no_progress")
    assert repeated["count"] == 5
    assert any(row["outcome"] == "collected" and row.get("recent")
        for row in feedback["behaviour_outcomes"])
    execution_failure = next(row for row in feedback["behaviour_outcomes"]
        if row["outcome"] == "execution_failed")
    assert execution_failure["action_ids"] == ["failed-action"]
    blocked = [row for row in feedback["behaviour_outcomes"]
        if row["outcome"] == "blocked_movement"]
    assert len(blocked) == 1
    assert blocked[0]["action_ids"] == ["blocked-action"]
    assert feedback["navigation"]["recovery_active"] is True
    assert any(row["outcome"] == "frontier_recovery_active"
        for row in feedback["behaviour_outcomes"])


def test_v9_selects_latest_and_three_representative_preceding_screenshots():
    from agents._gcav4.strategy import Strategy

    frames = []
    for index in range(8):
        image = np.zeros((48, 64, 3), np.uint8)
        if index >= 4:
            cv2.rectangle(image, (index * 2, 4), (min(63, index * 2 + 8), 20),
                (0, 0, 255), -1)
        frames.append((index, f"frame-{index}", cv2.imencode(".png", image)[1].tobytes()))
    selected = Strategy._select_representative_frames(frames, max_images=4)
    assert len(selected) == 4
    assert selected[-1][1] == "frame-7"
    assert [row[0] for row in selected] == sorted(row[0] for row in selected)


def test_v8_findings_limit_is_configurable_but_plan_stays_at_50_words():
    import pytest

    from agents._gcav4.prompt_v8 import SYSTEM, validate

    strategy = _strategy()
    strategy["strategic_findings"] = "one two three"
    assert validate(strategy, {"ArrowRight", "ArrowUp", "ArrowLeft"}, set(),
                    max_words=3)["strategic_findings"] == "one two three"
    with pytest.raises(ValueError, match="strategic findings exceed 2 words"):
        validate(strategy, {"ArrowRight", "ArrowUp", "ArrowLeft"}, set(), max_words=2)
    strategy["strategic_findings"] = ""
    strategy["gameplay_plan"] = " ".join(["word"] * 51)
    with pytest.raises(ValueError, match="gameplay plan exceeds 50 words"):
        validate(strategy, {"ArrowRight", "ArrowUp", "ArrowLeft"}, set(), max_words=100)
    assert "100 words" in SYSTEM.format(max_words=100)


def test_v4_runtime_receives_configured_llm_and_sampling_values(monkeypatch):
    from agents import gamescaling
    from agents._gcav4.agent import GcaV4Policy

    captured = {}

    class FakeClient:
        def __init__(self, **kwargs):
            captured.update(kwargs)

    monkeypatch.setattr(gamescaling, "GameScalingProposalClient", FakeClient)
    policy = GcaV4Policy({"gcav4_backend": "gamescaling",
        "gcav4_api_url": "http://127.0.0.1:8080/v1",
        "gcav4_model": "qwen4-35b-a3b-compact", "gcav4_reasoning": False,
        "gcav4_reasoning_effort": "off", "gcav4_strategy_interval_s": 6,
        "gcav4_initial_wait_s": 10, "gcav4_screenshot_frequency_s": .3,
        "gcav4_max_words": 100, "gcav4_max_images": 10})
    assert captured["model"] == "qwen4-35b-a3b-compact"
    assert captured["max_tokens"] == 4096
    assert captured["reasoning"] is False and captured["reasoning_effort"] == "off"
    assert captured["strata_prefix_cache"] is True
    assert policy._strategic_interval_s == 6
    assert policy._strategic_initial_wait_s == 10
    assert policy._strategic_screenshot_frequency_s == .3
    assert policy.strategy.max_images == 10
    assert policy.strategy.frames.maxlen == 80
    assert policy._strategic_max_words == 100


def test_v4_strategy_budget_keeps_core_v9_sections_and_counts_text_only():
    import json

    from agents._gcav4.strategy import Strategy

    strategy = Strategy()
    system = "planner " * 20
    prompt = ("Game: test\n\nRules:\n" + "rules " * 1200 +
              "\n\nAvailable controls:\nArrow keys\n\nCurrent strategy:\n"
              "Collect the orange target.\n\nVisual candidates:\n[]\n\n"
              "Objective indicators and latest measurements:\n"
              '{"score":4,"indicators":[{"name":"Score"}],"values":[{"value":4}]}'
              "\n\nExecution and gameplay feedback:\n" +
              json.dumps({"behaviour_outcomes": [{"outcome": "no_progress"}]
                  * 500, "navigation": {"recovery_active": True}}) +
              "\n\nRelevant memory:\n" + json.dumps({"knowledge": ["old finding"] * 1500}))
    fit, token_count = strategy._fit_text_budget(system, prompt, tokenizer=lambda text: len(text))

    assert token_count <= 3000
    assert "Rules:" in fit and "Available controls:" in fit
    assert "Collect the orange target." in fit
    assert '"score":4' in fit and '"recovery_active":true' in fit
    assert "old finding" not in fit


def test_v4_text_budget_counts_stable_bootstrap_with_system_and_dynamic_text():
    from agents._gcav4 import prompt_v9
    from agents._gcav4.strategy import Strategy, TEXT_INPUT_TOKEN_BUDGET

    system = "S" * 700
    bootstrap = "B" * 1400
    dynamic = prompt_v9.USER.format(current_strategy='{"objects":[]}',
        measurements='{"score":2}', gameplay_feedback='{}', memory='["' + "D" * 1800 + '"]')
    fitted, counted = Strategy._fit_text_budget(system, dynamic,
        tokenizer=lambda _model, value: len(value), model="test",
        context_messages=({"role": "user", "content": bootstrap},))

    actual = Strategy._input_token_counter("test", lambda _model, value: len(value))(
        system, fitted, ({"role": "user", "content": bootstrap},))
    assert counted == actual
    assert counted <= TEXT_INPUT_TOKEN_BUDGET


def test_v9_text_budget_preserves_policy_and_compacts_serialized_history():
    import json

    from agents._gcav4.strategy import Strategy, TEXT_INPUT_TOKEN_BUDGET

    objects = {f"old-{i}": {"id": f"old-{i}", "colour": "blue", "shape": "round",
        "size": "small", "behaviour": "approach", "priority": .2} for i in range(46)}
    objects["selected"] = {"id": "selected", "colour": "red", "shape": "round",
        "size": "small", "behaviour": "attack", "priority": .9}
    objects["stage-target"] = {**objects["selected"], "id": "stage-target",
        "colour": "yellow", "effect": {"score": "increase"}}
    objects["stage-threat"] = {**objects["selected"], "id": "stage-threat"}
    strategy = {"controls": {"attack": {"key": "Space"}},
        "gameplay_policy": "Attack the yellow target.",
        "behaviour_sequence": [{"id": "attack", "behaviour": "attack",
            "class_id": "stage-target", "interrupt_conditions": [{"kind": "threat",
                "class_id": "stage-threat", "operator": "gt", "value": 0}]}]}
    feedback = {"player_position_normalized": [.4, .6],
        "selected_target": {"class_id": "selected", "position_normalized": [.1, .2]},
        "current_matches": [{"class_id": name, "raw_detector_match_count": 10,
            "target_positions_normalized": [[.1, .2]] * 20} for name in objects],
        "policy_stages": [{"id": "attack", "state": "running", "attempts": 1}],
        "policy_feedback": {"execution_ids": [str(i) for i in range(800)],
            "new_failures": ["blocked"] * 100},
        "behaviour_outcomes": [{"class_id": "selected", "behaviour": "attack",
            "outcome": "blocked_movement", "count": 2, "recent": True}] * 60 + [
            {"class_id": "old-0", "behaviour": "approach", "outcome": f"old-result-{i}"}
            for i in range(70)]}
    prompt = Strategy._build_prompt({"game_name": "Test", "game_rules": "Use cover.",
        "notes": "Space attacks.", "guidance": strategy, "feedback": feedback,
        "measurements": {"score": 3, "values": {"energy": 9}}, "controls": {},
        "gameplay_plan": "", "objective_indicators": [{"name": "health"}],
        "v9_objects": objects,
        "memory": {"episode": [{"content": f"Old lesson {i} " + "remember " * 100}
            for i in range(45)]}})
    bootstrap = ({"role": "user", "content": "Rules:\nUse cover.\n\nControls:\nSpace attacks."},)
    tokenizer = lambda text: len(text) // 2
    fitted, tokens = Strategy._fit_text_budget("system", prompt, tokenizer=tokenizer,
        context_messages=bootstrap)
    count = Strategy._input_token_counter(tokenizer=tokenizer)
    assert tokens == count("system", fitted, bootstrap) <= TEXT_INPUT_TOKEN_BUDGET
    assert count("system", prompt, bootstrap) > TEXT_INPUT_TOKEN_BUDGET

    def sections(value):
        return [json.loads(section.split("\n", 1)[1])
            for section in value.split("\n\n")[:4]]

    original, original_measurements, _, original_memory = sections(prompt)
    compacted, measurements, execution, memory = sections(fitted)
    assert measurements == original_measurements == {"score": 3, "health": None, "energy": 9}
    assert {field: compacted[field] for field in strategy} == strategy
    assert len(compacted["objects"]) < len(original["objects"])
    full_descriptors = {row["id"]: row for row in original["objects"]}
    assert {"selected", "stage-target", "stage-threat"} <= {
        row["id"] for row in compacted["objects"]}
    assert all(row == full_descriptors[row["id"]] for row in compacted["objects"])
    assert execution["policy_stages"] == feedback["policy_stages"]
    assert execution["selected_target"] == feedback["selected_target"]
    assert [row for row in execution["behaviour_outcomes"] if row.get("recent")] == [{
        **feedback["behaviour_outcomes"][0], "count": 120}]
    assert len(memory) < len(original_memory)


@pytest.mark.parametrize(("system", "measurements", "cause"), [
    ("S" * 3100, "{}", "stable"),
    ("system", '{"indicator_' + "X" * 3100 + '":1}', "dynamic"),
])
def test_v9_text_budget_identifies_irreducible_overflow(system, measurements, cause):
    from agents._gcav4 import prompt_v9
    from agents._gcav4.strategy import Strategy

    prompt = prompt_v9.USER.format(current_strategy='{"objects":[]}',
        measurements=measurements, gameplay_feedback='{}', memory='[]')
    with pytest.raises(ValueError, match=rf"^{cause} .*3000-token budget"):
        Strategy._fit_text_budget(system, prompt, tokenizer=len)


def test_strategy_screenshot_preparation_keeps_current_frame_in_chronological_order():
    from agents._gcav4.strategy import Strategy

    prepared = Strategy._prepare_frames([
        (1.0, "older", _frame(), 4), (2.0, "middle", _frame(), 4),
        (3.0, "current", _frame(), 5)], max_images=2)

    assert [row[0] for row in prepared][-1] == "current"
    assert len(prepared) == 2
    assert all(isinstance(row[1], bytes) for row in prepared)
    assert prepared[-1][2] == 5


def test_strategy_submit_defers_prompt_and_image_preparation_off_gameplay_callback(monkeypatch):
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.strategy import Strategy

    async def exercise():
        prepared = []

        def prepare(snapshot, entries, max_images):
            prepared.append((snapshot["game_name"], [row[1] for row in entries], max_images))
            return "system", "prompt", [(row[1], row[2]) for row in entries], 42, ()

        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(prepare))

        class Client:
            debug_writer = None
            model = "test-model"
            async def run_structured(self, **_kwargs):
                return {"text": "{}", "parsed": {}, "usage": {}, "finish_reason": "stop"}, .01

        behaviour = SimpleNamespace(strategy={}, visible=[], evidence=[], player=None,
            localization_source=None, viewport=(300, 200))
        policy = SimpleNamespace(client=Client(), _context=SimpleNamespace(game=
            SimpleNamespace(name="test-game", description="rules", player=None)),
            behaviour=behaviour, _last_measurements=None, _gameplay_plan="",
            _objective_indicators=[], _strategic_max_words=100,
            _strategic_screenshot_frequency_s=.5, _strategic_initial_wait_s=0,
            _strategic_interval_s=10, _score_context_generation=0,
            strategic_model_id="test-model", strategy_controls=lambda: ({"ArrowRight"}, set()),
            _emit_debug_event=lambda *_args: None)
        strategy = Strategy(max_images=2)
        observation = SimpleNamespace(t=1, observation_id="current", image_bytes=_frame(),
            screenshot_path=None)
        strategy.submit(policy, observation, active=True)
        assert prepared == []
        await strategy.inflight
        assert prepared == [("test-game", ["current"], 2)]
        assert "candidate_ids" not in strategy.source
        assert "visual_candidates" not in strategy.source
        assert strategy.source["screenshot_observation_ids"] == ["current"]

    asyncio.run(exercise())


def test_strategy_sampling_frequency_caps_history_and_attaches_sampled_frames(monkeypatch):
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.strategy import Strategy

    async def exercise():
        captured = []
        def prepare(snapshot, entries, max_images):
            selected = Strategy._select_representative_frames(entries, max_images=max_images)
            captured.append(([(row[1], row[2]) for row in selected], max_images))
            return "system", "prompt", [(row[1], row[2]) for row in selected], 12, ()
        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(prepare))

        class Client:
            debug_writer = None
            model = "test-model"
            async def run_structured(self, **_kwargs):
                return {"text": "{}", "parsed": {}, "usage": {}, "finish_reason": "stop"}, .01

        behaviour = SimpleNamespace(strategy={}, visible=[], evidence=[], player=None,
            localization_source=None, viewport=(300, 200))
        policy = SimpleNamespace(client=Client(), _context=SimpleNamespace(game=
            SimpleNamespace(name="test-game", description="rules", player=None)),
            behaviour=behaviour, _last_measurements=None, _gameplay_plan="",
            _objective_indicators=[], _strategic_max_words=100,
            _strategic_screenshot_frequency_s=.5, _strategic_initial_wait_s=0,
            _strategic_interval_s=10, _score_context_generation=0,
            strategic_model_id="test-model", strategy_controls=lambda: ({"ArrowRight"}, set()),
            _emit_debug_event=lambda *_args: None)
        strategy = Strategy(max_images=2)
        strategy.submit(policy, SimpleNamespace(t=1.0, observation_id="first",
            image_bytes=_frame(), screenshot_path=None), active=True)
        await strategy.inflight
        strategy.inflight = None
        for timestamp, identifier in ((1.2, "too-soon"), (1.6, "sampled")):
            strategy.submit(policy, SimpleNamespace(t=timestamp, observation_id=identifier,
                image_bytes=_frame(), screenshot_path=None), active=True)
        assert [row[1] for row in strategy.frames] == ["first", "sampled"]

        strategy.inflight = None
        strategy.next_at = 0
        strategy.submit(policy, SimpleNamespace(t=1.7, observation_id="current",
            image_bytes=_frame(), screenshot_path=None), active=True)
        await strategy.inflight
        selected_ids = [row[0] for row in captured[-1][0]]
        assert selected_ids[-1] == "sampled"
        assert "too-soon" not in selected_ids and "current" not in selected_ids
        assert len(selected_ids) <= captured[-1][1]
        assert len(captured[-1][0]) <= captured[-1][1]
        assert captured[-1][1] == 2
        assert strategy.source["source_observation_id"] == "sampled"
        assert strategy.source["source_timestamp_s"] == 1.6

    asyncio.run(exercise())


def test_strategic_feedback_is_bound_to_current_screenshot_observation():
    from types import SimpleNamespace
    from agents._gcav4.perception import Object
    from agents._gcav4.strategy import Strategy

    behaviour = SimpleNamespace(strategy={"guidance": [{"behaviour": "collect",
        "target": {"colour": "orange", "shape": "round", "size": "small"},
        "priority": .8}]}, visible=[("collect", ("orange", "round", "small"),
        [Object(4, (75, 50), 10, .9, None)], .8)], evidence=[],
        player=Object(1, (25, 40), 10, .9, None), localization_source="visual_descriptor",
        viewport=(100, 100), selected_target=None, target_failures={},
        navigation_plan={"mode": "reactive"}, blocked_transition_history=[],
        perception_counts={("collect", ("orange", "round", "small")): {
            "raw_detector_match_count": 1, "actionable_instance_count": 1}},
        _effective_priority=lambda _descriptor, priority: priority)
    policy = SimpleNamespace(behaviour=behaviour, _v9_objects={"coin": {
        "id": "coin", "colour": "orange", "shape": "round", "size": "small",
        "behaviour": "collect", "priority": .8}}, _last_measurements={
            "source_observation_id": "old", "measurement_source_timestamp_s": 2.0},
        _gameplay_plan="", _objective_indicators=[])
    feedback = Strategy._gameplay_feedback(policy, source_observation_id="obs-9",
        source_timestamp_s=9.0)
    assert feedback["source_observation_id"] == "obs-9"
    assert feedback["source_timestamp_s"] == 9.0
    assert feedback["previous_measurement_source"] == {
        "observation_id": "old", "timestamp_s": 2.0}
    assert feedback["current_matches"][0]["target_positions_normalized"] == [[.75, .5]]


def test_invalid_current_screenshot_is_rejected_during_async_preparation(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    async def exercise():
        called = []
        async def run_structured(**_kwargs):
            called.append(True)
            return {"parsed": {}}, .1
        strategy = Strategy()
        def reject(_snapshot, _entries, _max_images):
            raise ValueError("invalid screenshot bytes")
        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(reject))
        strategy._snapshot = lambda *_args, **_kwargs: {
            "prompt_variant": "v9", "max_words": 100, "model": "test",
            "feedback": {"behaviour_outcomes": []}}
        policy = SimpleNamespace(client=SimpleNamespace(model="test",
                debug_writer=None, run_structured=run_structured),
            _score_context_generation=0, _lifecycle_state="active",
            _strategic_screenshot_frequency_s=.1, _strategic_initial_wait_s=0,
            _strategic_interval_s=1, _strategic_max_words=100,
            behaviour=SimpleNamespace(viewport=(10, 10)),
            _emit_debug_event=lambda *_args: None)
        strategy.submit(policy, SimpleNamespace(t=1.0, observation_id="bad",
            image_bytes=b"not an image", screenshot_path=None), active=True)
        task = strategy.inflight
        assert task is not None
        assert [row[1] for row in strategy.frames] == ["bad"]
        with pytest.raises(ValueError, match="invalid screenshot bytes"):
            await task
        assert called == []

    asyncio.run(exercise())


def test_strategy_deadlines_keep_fixed_cadence_after_delayed_inference(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    async def exercise():
        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(
            lambda snapshot, entries, _max: ("system", "prompt",
                [(entries[-1][1], entries[-1][2])], 1, (), "")))
        class Client:
            model = "test"
            debug_writer = None
            async def run_structured(self, **_kwargs):
                return {"parsed": {}, "usage": {}}, .01
        policy = SimpleNamespace(client=Client(), _context=SimpleNamespace(game=
            SimpleNamespace(name="cadence", description="rules", player=None)),
            _score_context_generation=0,
            _strategic_screenshot_frequency_s=.1, _strategic_initial_wait_s=0,
            _strategic_interval_s=10, behaviour=SimpleNamespace(viewport=(10, 10),
                strategy=None, visible=[], evidence=[], player=None,
                localization_source=None, perception_counts={}, target_failures={},
                navigation_plan={"mode": "reactive"}, blocked_transition_history=[]),
            _last_measurements=None, _gameplay_plan="", _objective_indicators=[],
            _strategic_max_words=100, strategy_controls=lambda: (set(), set()),
            _emit_debug_event=lambda *_args: None)
        strategy = Strategy()
        def obs(t): return SimpleNamespace(t=t, observation_id=f"o{t}",
            image_bytes=_frame(), screenshot_path=None)
        strategy.submit(policy, obs(1), active=True)
        await strategy.inflight
        assert strategy.next_at == 11
        strategy.inflight = None
        strategy.submit(policy, obs(35), active=True)
        assert strategy.next_at == 41
        await strategy.inflight
    asyncio.run(exercise())


def test_cancelled_strategic_task_releases_request_state_and_allows_resubmission(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    async def exercise():
        monkeypatch.setattr(Strategy, "_prepare_request", staticmethod(
            lambda *_args: ("system", "prompt", [("next", b"image")], 1, (), "")))

        class Client:
            model = "test"
            debug_writer = None
            async def run_structured(self, **_kwargs):
                return {"parsed": {}, "usage": {}}, .01

        completed = []
        strategy = Strategy()
        task = asyncio.create_task(asyncio.sleep(60))
        strategy.inflight = task
        strategy.source = {"request_id": "cancelled-request", "source_timestamp_s": 1.0}
        task.cancel()
        await asyncio.gather(task, return_exceptions=True)
        policy = SimpleNamespace(client=Client(), _score_context_generation=0,
            _lifecycle_state="active", _strategic_screenshot_frequency_s=.1,
            _strategic_initial_wait_s=0, _strategic_interval_s=1,
            _strategic_inference_timeout_s=9, _strategic_max_words=100,
            strategic_model_id="test", behaviour=SimpleNamespace(viewport=(10, 10),
                strategic_measurement_finished=lambda request_id, *, success:
                    completed.append((request_id, success)),
                strategic_measurement_started=lambda *_args: None),
            strategy_controls=lambda: (set(), set()),
            _emit_debug_event=lambda *_args: None)
        strategy.harvest(policy, SimpleNamespace(t=1.1))
        assert strategy.inflight is None and strategy.source is None
        assert completed == [("cancelled-request", False)]

        strategy._snapshot = lambda *_args, **_kwargs: {"prompt_variant": "v9",
            "max_words": 100, "model": "test", "feedback": {"behaviour_outcomes": []}}
        strategy.submit(policy, SimpleNamespace(t=2.0, observation_id="next",
            image_bytes=_frame(), screenshot_path=None), active=True)
        assert strategy.inflight is not None
        await strategy.inflight

    asyncio.run(exercise())


def test_debug_writer_failures_do_not_interrupt_strategic_inference():
    import asyncio
    from agents._gcav4.strategy import Strategy

    class BrokenWriter:
        def start_request(self, *_args, **_kwargs):
            raise OSError("start failed")
        def submit(self, *_args, **_kwargs):
            raise OSError("submit failed")

    class Client:
        model = "test"
        debug_writer = BrokenWriter()
        async def run_structured(self, **_kwargs):
            return {"parsed": {"measurements": {"score": 1}}, "usage": {}}, .01

    reply, _latency = asyncio.run(Strategy()._request(Client(), "prompt", (_frame(),),
        max_words=20))
    assert reply["parsed"]["measurements"]["score"] == 1


def test_truncated_v8_response_keeps_last_strategy_and_debug_termination_details():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.strategy import Strategy
    from agents.gamescaling import IncompleteStructuredResponse

    events = []
    old_strategy = _strategy()
    policy = SimpleNamespace(_score_context_generation=4,
        _emit_debug_event=lambda name, payload: events.append((name, payload)),
        strategy_controls=lambda: ({"ArrowRight", "ArrowUp", "ArrowLeft"}, set()),
        _strategic_max_words=300)
    strategy = Strategy()
    strategy.source = {"request_id": "request-1", "source_timestamp_s": 5.0,
        "source_observation_id": "frame-5", "score_generation": 4}
    policy.behaviour = SimpleNamespace(strategy=old_strategy)

    async def truncated():
        raise IncompleteStructuredResponse('{"player":', "length")

    # Store the failed task without propagating it, as the production harvester does.
    async def failed_task():
        task = asyncio.create_task(truncated())
        await asyncio.gather(task, return_exceptions=True)
        return task

    strategy.inflight = asyncio.run(failed_task())
    strategy.harvest(policy, SimpleNamespace(t=5.2))

    assert policy.behaviour.strategy == old_strategy
    response = next(payload for name, payload in events if name == "model.response")
    assert response["state"] == "incomplete"
    assert response["raw_text"] == '{"player":'
    assert response["finish_reason"] == "length"


def test_incomplete_v8_request_persists_raw_response_and_finish_reason_to_debug_writer():
    import asyncio
    from agents._gcav4.strategy import Strategy
    from agents.gamescaling import IncompleteStructuredResponse

    class Writer:
        def __init__(self):
            self.rows = []
        def submit(self, prompt, answer, *, metadata):
            self.rows.append((prompt, answer, metadata))

    class Client:
        model = "qwen4"
        def __init__(self):
            self.debug_writer = Writer()
        async def run_structured(self, **_kwargs):
            raise IncompleteStructuredResponse('{"controls":', "length")

    async def exercise():
        client = Client()
        try:
            await Strategy()._request(client, "V8 user prompt", (_frame(),),
                system_prompt="V8 system prompt", max_words=100)
        except IncompleteStructuredResponse:
            pass
        return client

    client = asyncio.run(exercise())
    _prompt, answer, metadata = client.debug_writer.rows[0]
    assert answer == {"raw_text": '{"controls":', "finish_reason": "length"}
    assert metadata["status"] == "incomplete"
    assert metadata["raw_text"] == '{"controls":'
    assert metadata["finish_reason"] == "length"


def test_dispatched_strategy_request_is_written_before_response_returns(tmp_path):
    import asyncio
    import json
    from agents._gcav4.debug_dump import AsyncDebugDumpWriter
    from agents._gcav4.strategy import Strategy

    class Client:
        model = "qwen4"
        def __init__(self): self.debug_writer = AsyncDebugDumpWriter(tmp_path)
        async def run_structured(self, **_kwargs):
            return {"text": "{}", "parsed": {}, "usage": {"total_tokens": 9},
                "finish_reason": "stop"}, .25

    async def exercise():
        client = Client()
        await Strategy()._request(client, "new dynamic prompt", (_frame(),),
            system_prompt="stable", max_words=100, request_id="dispatched")
        client.debug_writer.close()
        return client

    client = asyncio.run(exercise())
    prompt = json.loads((tmp_path / "prompt_000001.json").read_text())
    events = [json.loads(row) for row in (tmp_path / "events.jsonl").read_text().splitlines()]
    assert prompt["prompt"] == "new dynamic prompt"
    request = next(row for row in events if row["event_type"] == "vlm.request")
    response = next(row for row in events if row["event_type"] == "vlm.response")
    assert request["request_id"] == response["request_id"] == "dispatched"
    assert response["payload"]["status"] == "received"
    assert response["payload"]["usage"]["total_tokens"] == 9


def test_cancelled_dispatched_request_keeps_prompt_and_terminal_record(tmp_path):
    import asyncio
    import json
    from agents._gcav4.debug_dump import AsyncDebugDumpWriter
    from agents._gcav4.strategy import Strategy

    class Client:
        model = "qwen4"
        def __init__(self): self.debug_writer = AsyncDebugDumpWriter(tmp_path)
        async def run_structured(self, **_kwargs):
            await asyncio.Future()

    async def exercise():
        client = Client()
        strategy = Strategy()
        task = asyncio.create_task(strategy._request(client, "captured before await", (),
            system_prompt="system", max_words=100, request_id="cancelled-request"))
        await asyncio.sleep(0)
        task.cancel()
        await asyncio.gather(task, return_exceptions=True)
        client.debug_writer.close()

    asyncio.run(exercise())
    prompt = json.loads((tmp_path / "prompt_000001.json").read_text())
    events = [json.loads(row) for row in (tmp_path / "events.jsonl").read_text().splitlines()]
    assert prompt["prompt"] == "captured before await"
    response = next(row for row in events if row["event_type"] == "vlm.response")
    assert response["request_id"] == "cancelled-request"
    assert response["payload"]["status"] == "cancelled"


def test_gameplay_feedback_keeps_multiple_targets_with_the_same_behaviour():
    from types import SimpleNamespace

    from agents._gcav4.strategy import Strategy

    policy = SimpleNamespace(behaviour=SimpleNamespace(
        visible=[("collect", ("orange", None, "small"), [1, 2], .8),
                 ("collect", ("green", "circle", "small"), [3], .4)],
        evidence=[], player=None, localization_source=None, viewport=(300, 200), strategy={}),
        _last_measurements=None, _gameplay_plan="", _objective_indicators=[])
    feedback = Strategy._gameplay_feedback(policy)

    assert feedback["current_matches"] == [
        {"behaviour": "collect", "target_descriptor": {"colour": "orange", "shape": None,
         "size": "small"}, "detected_object_count": 2, "raw_detector_match_count": 0,
         "actionable_instance_count": 2, "priority": .8},
        {"behaviour": "collect", "target_descriptor": {"colour": "green", "shape": "circle",
         "size": "small"}, "detected_object_count": 1, "raw_detector_match_count": 0,
         "actionable_instance_count": 1, "priority": .4}]


def test_episode_activation_preserves_llm_image_limit_in_strategy():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_max_images": 2})
        controls = SimpleNamespace(allowed_keys={"ArrowRight"}, allow_clicks=False,
            start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player)))
        return policy

    policy = asyncio.run(exercise())
    assert policy._strategic_max_images == 2
    assert policy.strategy.max_images == 2
    assert policy.strategy.frames.maxlen == 32


def test_v9_response_application_updates_cpu_guidance_memory_and_measurements():
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowLeft", "ArrowUp", "ArrowDown"}, allow_clicks=False,
        start_keys=(), restart_keys=(), lifecycle_keys=())
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
    import asyncio
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=player))))
    previous = _strategy()
    previous["guidance"] = [previous["guidance"][0]]
    previous["guidance"][0]["priority"] = .1
    policy.behaviour.install(previous)
    policy.behaviour.observe(_frame(), 1.0)
    accepted = {"objects": [{"id": "orange-object",
        "colour": "orange",
        "shape": None, "size": "small", "behaviour": "collect", "priority": .8}],
        "measurements": {"score": 12, "Goal": 3},
        "memory": ["Orange objects increase the score."],
        "controls": {"actions": [{"name": "advance", "key": "ArrowRight", "mouse_button": None}]},
        "gameplay_policy": "Advance to gather orange objects",
        "behaviour_sequence": [{"id": "advance", "behaviour": "action", "action_name": "advance"}]}

    class CompletedTask:
        def done(self):
            return True

        def result(self):
            return (({"parsed": accepted, "usage": {}}, .2), 120, ("obs-1",))

    policy.strategy.inflight = CompletedTask()
    policy.strategy.source = {"request_id": "response-1", "score_generation": 0,
        "source_observation_id": "obs-1", "source_timestamp_s": 1.0,
        "outcome_cursor_end": 7}
    events = []
    policy._emit_debug_event = lambda name, payload: events.append((name, payload))
    policy._objective_indicators = [{"name": "Score", "kind": "score",
        "bbox_normalized": [.1, .2, .3, .3]}]
    policy.strategy.harvest(policy, SimpleNamespace(t=1.2))

    assert policy.strategy.inflight is None
    assert policy.strategy.outcome_cursor == 7
    assert ("keys", ("ArrowRight",)) in policy.explorer.arms
    assert policy.behaviour.strategy["guidance"] == [{"behaviour": "collect", "class_id": "orange-object", "target": {
        "colour": "orange", "shape": None, "size": "small"}, "priority": .8}]
    assert policy.behaviour.strategy["gameplay_policy"] == accepted["gameplay_policy"]
    assert policy.behaviour.strategy["behaviour_sequence"][0]["id"] == "advance"
    policy._viewport = policy.behaviour.viewport
    policy.behaviour.player = None
    chosen = policy.behaviour_choice({("idle",): 1.0, ("keys", ("ArrowRight",)): 0.0})
    assert chosen["step"]["keys"] == ["ArrowRight"]
    assert chosen["kinds"] == ("action",)
    assert policy.behaviour.visible[0][3] == .8
    assert policy.behaviour.strategy["strategic_findings"] == ""
    assert policy._gameplay_plan == ""
    assert policy._last_score == policy._last_measurements["score"] == 12
    assert {item["name"] for item in policy._objective_indicators} == {"Score"}
    assert len(policy._episode_memory) == 1
    assert policy._episode_memory[0]["content"] == accepted["memory"][0]
    response_event = next(payload for name, payload in events if name == "model.response")
    assert response_event["accepted_object_registry"]["orange-object"]["behaviour"] == "collect"
    assert response_event["accepted_object_aliases"] == {}
    assert response_event["object_registry_applied"] is True
    assert response_event["object_rejections"] == [{
        "class_id": "measurements", "field": "measurements",
        "attributes": ["Goal"], "reason": "measurement name is not permitted"}]
    strategy_event = next(payload for name, payload in events if name == "gca_v4.strategy")
    assert strategy_event["accepted_object_registry"] == response_event["accepted_object_registry"]
    assert strategy_event["object_rejections"] == response_event["object_rejections"]


def test_response_after_confirmed_restart_keeps_reusable_strategy_only():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategic_prompt": "v8"})
    controls = SimpleNamespace(allowed_keys={"x"}, allow_clicks=False,
        start_keys=(), restart_keys=(), lifecycle_keys=())
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=player))))
    accepted = _strategy()
    accepted["player"] = {"mode": "fixed", "identity": None,
        "anchor": [.25, .75]}
    accepted["controls"]["movement"] = [{"key": "x", "direction": "right"}]
    accepted["guidance"] = [{"behaviour": "collect", "target": {
        "colour": "pink", "shape": None, "size": "small"}, "priority": .9}]
    accepted["score"] = 99
    accepted["objective_indicators"] = [{"name": "Score", "kind": "score",
        "bbox_normalized": [.1, .1, .2, .2]}]
    accepted["indicator_values"] = [{"name": "Score", "value": 99,
        "max_value": None}]
    accepted["memory_updates"] = [{"op": "ADD", "id": "durable-rule",
        "category": "MECHANICS", "content": "A confirmed restart returns to play."},
        {"op": "ADD", "id": "durable-failure",
            "category": "FAILURES", "content": "This action failed before restart."},
        {"op": "ADD", "id": "old-location", "category": "SPATIAL",
            "content": "The old player location."}]
    class CompletedTask:
        def done(self): return True
        def result(self): return (({"parsed": accepted, "usage": {}}, .2), 80, ())
    policy._score_context_generation = 1
    policy._last_score = 3
    policy._last_measurements = {"score": 3, "indicator_values": []}
    policy.strategy.inflight = CompletedTask()
    events = []
    policy._emit_debug_event = lambda name, payload: events.append((name, payload))
    policy.strategy.source = {"request_id": "before-restart", "score_generation": 0,
        "source_observation_id": "old-frame", "source_timestamp_s": 1.0}
    policy.strategy.harvest(policy, SimpleNamespace(t=4.0))
    assert policy.behaviour.strategy is not None, events
    assert policy.behaviour.strategy["controls"]["movement"] == accepted["controls"]["movement"]
    assert policy.behaviour.strategy["guidance"] == accepted["guidance"]
    assert policy.behaviour.strategy["player"] == accepted["player"]
    assert policy._last_score == 3
    assert policy._last_measurements["score"] == 3
    assert policy._objective_indicators == []
    assert {row["id"] for row in policy._episode_memory} >= {
        "durable-rule", "durable-failure"}
    assert not any(row["id"] == "old-location" for row in policy._episode_memory)


def test_v9_stale_response_keeps_reusable_memory_and_drops_old_context():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategic_prompt": "v9",
        "gcav4_max_words": 100})
    controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
        allow_clicks=False, start_keys=(), restart_keys=(), lifecycle_keys=())
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
        game_rules="Collect coins."))))
    policy._episode_memory = [{"id": "durable", "category": "MECHANICS",
        "content": "Coins increase the score."}, {"id": "stale-space",
        "category": "SPATIAL", "content": "Old player position."}]
    policy._invalidate_gameplay_context("restart", 2.0)
    current = _strategy(colour="blue")
    current["guidance"][0]["priority"] = .3
    current["behaviour_sequence"] = [{"id": "current-stage", "state": "running"}]
    current["outcome_associations"] = [{"behaviour": "collect", "indicator": "Score"}]
    policy.behaviour.install(current)
    policy.behaviour.pending = SimpleNamespace(keys=("ArrowRight",))
    policy.behaviour.action_intervals = {"current-action": {"started_at_s": 2.5}}
    policy.behaviour.behaviour_sequence_state = [{"id": "current-stage", "state": "running"}]
    current_objects = {"current-blue": {"colour": "blue", "shape": None,
        "size": "small", "behaviour": "collect", "priority": .5}}
    policy._v9_objects = current_objects
    policy._v9_object_aliases = {"old-blue": "current-blue"}
    policy._objective_indicators = [{"name": "Score", "kind": "score",
        "bbox_normalized": [.1, .2, .3, .3]}]
    policy._last_score = 4.0
    policy._last_measurements = {"score": 4.0, "indicator_values": []}

    class CompletedTask:
        def done(self): return True
        def result(self):
            return (({"parsed": {"objects": [{"id": "coins", "colour": "orange",
                "shape": "round", "size": "small", "behaviour": "collect",
                "priority": .9}], "measurements": {},
                "memory": ["Collecting coins increased the score."],
                "gameplay_failures": [{"description": "old failure", "observed": True}]},
                "usage": {}}, .1), 100, ("old-observation",))

    policy.strategy.inflight = CompletedTask()
    policy.strategy.source = {"request_id": "pre-restart", "score_generation": 0,
        "source_observation_id": "old-observation", "source_timestamp_s": 1.0}
    debug_events = []
    policy._emit_debug_event = lambda name, payload: debug_events.append((name, payload))
    policy.strategy.harvest(policy, SimpleNamespace(t=3.0))

    contents = {row["content"] for row in policy._episode_memory}
    response_debug = next(payload for name, payload in debug_events if name == "model.response")
    assert response_debug["state"] == "completed", response_debug.get("error")
    assert "Coins increase the score." in contents
    assert "Collecting coins increased the score." in contents
    assert "Old player position." not in contents
    assert policy.behaviour.strategy["gameplay_failures"] == []
    assert policy.behaviour.strategy["player"]["identity"]["colour"] == "blue"
    assert policy.behaviour.strategy["guidance"][0]["priority"] == .3
    assert policy.behaviour.strategy["behaviour_sequence"] == current["behaviour_sequence"]
    assert policy.behaviour.strategy["outcome_associations"] == current["outcome_associations"]
    assert policy.behaviour.pending.keys == ("ArrowRight",)
    assert policy.behaviour.action_intervals == {"current-action": {"started_at_s": 2.5}}
    assert policy._v9_objects == current_objects
    assert policy._v9_object_aliases == {"old-blue": "current-blue"}
    assert policy._objective_indicators == [{"name": "Score", "kind": "score",
        "bbox_normalized": [.1, .2, .3, .3]}]
    assert policy._last_score == 4.0
    assert policy._last_measurements == {"score": 4.0, "indicator_values": []}


def test_response_with_many_memory_updates_respects_total_operation_limit(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    import agents._gcav4.episode_memory as episode_memory
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategic_prompt": "v8"})
    controls = SimpleNamespace(allowed_keys={"x"}, allow_clicks=False,
        start_keys=(), restart_keys=(), lifecycle_keys=())
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=player))))
    accepted = _strategy()
    accepted["controls"]["movement"] = [{"key": "x", "direction": "right"}]
    accepted["memory_updates"] = [{"op": "ADD", "id": f"m-{index}",
        "category": "MECHANICS", "content": f"Finding {index}."}
        for index in range(32)]

    class CompletedTask:
        def done(self): return True
        def result(self):
            return (({"parsed": accepted, "usage": {}}, .2), 120, ("obs-cap",))

    policy.strategy.inflight = CompletedTask()
    policy.strategy.source = {"request_id": "cap-request", "score_generation": 0,
        "source_observation_id": "obs-cap", "source_timestamp_s": 1.0}
    calls = []
    original = episode_memory.apply_memory_updates_compacted
    def counted(entries, updates, **kwargs):
        calls.extend(updates)
        return original(entries, updates, **kwargs)
    monkeypatch.setattr(episode_memory, "apply_memory_updates_compacted", counted)
    policy.strategy.harvest(policy, SimpleNamespace(t=1.2))
    assert len(calls) <= 32
    assert any(row.get("id") == "current-objective" for row in calls)
    assert policy.behaviour.strategy["guidance"] == accepted["guidance"]
    assert policy._last_measurements["score"] is None


def test_strategy_response_processing_failure_preserves_prior_accepted_state(monkeypatch):
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.gameplay import GcaV4GameplayMixin

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    controls = SimpleNamespace(allowed_keys={"x"}, allow_clicks=False,
        start_keys=(), restart_keys=(), lifecycle_keys=())
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
    import asyncio
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=player))))
    prior = _strategy()
    prior["guidance"] = [prior["guidance"][0]]
    prior["strategic_findings"] = "Previous accepted guidance."
    policy.behaviour.install(prior)
    policy._gameplay_plan = "Prior plan."
    policy._objective_indicators = [{"name": "Prior", "kind": "score"}]
    policy._last_score = 4.0
    policy._last_measurements = {"score": 4.0, "indicator_values": []}
    old_arms = set(policy.explorer.arms)

    accepted = _strategy()
    accepted["controls"]["movement"] = [{"key": "x", "direction": "right"}]
    accepted["score"] = 99
    accepted["gameplay_plan"] = "Replacement plan."

    class CompletedTask:
        def done(self):
            return True

        def result(self):
            return (({"parsed": accepted, "usage": {}}, .2), 100, ("obs",))

    def fail_processing(*_args, **_kwargs):
        raise RuntimeError("measurement processing failed")

    monkeypatch.setattr(GcaV4GameplayMixin, "_apply_strategic_measurements",
        fail_processing)
    policy.strategy.inflight = CompletedTask()
    policy.strategy.source = {"request_id": "bad-commit", "score_generation": 0,
        "source_observation_id": "obs", "source_timestamp_s": 1.0}
    policy.strategy.harvest(policy, SimpleNamespace(t=1.2))
    assert policy.behaviour.strategy["strategic_findings"] == "Previous accepted guidance."
    assert policy._gameplay_plan == "Prior plan."
    assert policy._objective_indicators == [{"name": "Prior", "kind": "score"}]
    assert policy._last_score == 4.0 and policy._last_measurements["score"] == 4.0
    assert set(policy.explorer.arms) == old_arms
    assert policy.strategy.last_applied_request_id is None


def test_strategy_caps_actual_screenshots_submitted_after_episode_activation():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        submitted = []

        class Client:
            async def run_structured(self, *, image_paths, **_kwargs):
                submitted.append(len(image_paths))
                return {"parsed": _strategy(), "usage": {}}, .1

        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_max_images": 2,
            "gcav4_initial_wait_s": 0, "gcav4_screenshot_frequency_s": .01})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
            allow_clicks=False, start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_name="Image limit", game_rules="Move.")))
        policy.client = Client()

        def obs(t):
            return SimpleNamespace(t=t, image_bytes=_frame(), screenshot_path=None,
                observation_id=f"obs-{t}")

        policy._lifecycle_state = "active"
        policy.strategy.submit(policy, obs(1), active=True)
        await policy.strategy.inflight
        policy.strategy.harvest(policy, obs(1.1))
        policy.strategy.next_at = 100
        policy.strategy.submit(policy, obs(2), active=True)
        policy.strategy.submit(policy, obs(3), active=True)
        policy.strategy.next_at = 0
        policy.strategy.submit(policy, obs(4), active=True)
        await policy.strategy.inflight
        return submitted, policy

    submitted, policy = asyncio.run(exercise())
    assert policy.strategy.frames.maxlen == 32
    assert submitted == [1, 2]


def test_v8_request_persists_prompt_screens_and_response_for_html_history():
    import asyncio

    from agents._gcav4.strategy import Strategy

    class DebugWriter:
        def __init__(self):
            self.submissions = []

        def submit(self, prompt, answer, *, metadata):
            self.submissions.append((prompt, answer, metadata))

    class Client:
        model = "test-v8"

        def __init__(self):
            self.debug_writer = DebugWriter()

        async def run_structured(self, **_kwargs):
            return {"text": "V8 answer", "parsed": {"score": 4}, "usage": {}}, .25

    async def exercise():
        client = Client()
        result = await Strategy()._request(client, "User prompt text", (_frame(),),
            max_words=100, request_id="request-1", observation_ids=("episode:game:7",),
            elapsed_s=2.0)
        return client, result

    client, result = asyncio.run(exercise())
    prompt, answer, metadata = client.debug_writer.submissions[0]
    assert prompt["system_prompt"] and prompt["prompt"] == "User prompt text"
    assert prompt["images"][0]["type"] == "image_url"
    assert prompt["images"][0]["image_url"]["url"].startswith(
        "data:image/jpeg;base64,")
    assert answer["parsed"] == {"score": 4}
    assert result[0]["text"] == answer["raw_text"] == "V8 answer"
    assert metadata["request_id"] == "request-1"
    assert metadata["screenshot_observation_ids"] == ["episode:game:7"]


def test_configured_strategic_prompt_selects_request_schema_and_validator():
    import asyncio
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.prompt_v8 import response_schema

    policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategic_prompt": "v8"})
    assert policy.strategic_prompt_variant == "v8"
    assert policy.strategy.prompt_variant == "v8"
    response = _strategy()
    response["controls"].pop("actions", None)
    accepted = policy.strategy.prompt_module.validate(response,
        {"ArrowLeft", "ArrowRight", "ArrowUp"},
        {"left", "right"})
    assert accepted["guidance"] == response["guidance"]

    class Client:
        model = "test-v8"
        debug_writer = None
        async def run_structured(self, **kwargs):
            assert kwargs["schema"] == response_schema(37)
            return {"text": "raw v8", "parsed": {}, "usage": {}}, .01

    asyncio.run(policy.strategy._request(Client(), "prompt", (), max_words=37,
        prompt_variant="v8"))


def test_context_invalidation_keeps_pending_request_single_flight(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    async def exercise():
        release_old = asyncio.Event()
        old_task = asyncio.create_task(release_old.wait())
        strategy = Strategy()
        strategy.context_generation = 0
        strategy.inflight = old_task
        strategy.source = {"request_id": "old", "score_generation": 0}
        strategy.next_at = 10
        strategy.frames.append((1, "old-frame", _frame()))
        strategy.last_frame_at = 1
        strategy.invalidate_context(1)
        assert strategy.inflight is old_task
        assert strategy.source["request_id"] == "old"
        assert strategy.source["obsolete"] is True
        assert strategy.next_at == 10
        assert len(strategy.frames) == 0
        assert strategy.last_frame_at == float("-inf")
        assert not old_task.cancelling()

        class Client:
            model = "test"
            debug_writer = None
            async def run_structured(self, **_kwargs):
                return {"text": "{}", "parsed": {}, "usage": {}}, .01
        behaviour = SimpleNamespace(strategy={}, visible=[], evidence=[], player=None,
            localization_source=None, viewport=(300, 200))
        policy = SimpleNamespace(client=Client(), _context=SimpleNamespace(game=
            SimpleNamespace(name="test", description="rules", player=None)),
            behaviour=behaviour, _last_measurements=None, _gameplay_plan="",
            _objective_indicators=[], _strategic_max_words=100,
            _strategic_screenshot_frequency_s=.1, _strategic_initial_wait_s=0,
            _strategic_interval_s=10, _score_context_generation=1,
            strategic_model_id="test", strategy_controls=lambda: ({"x"}, set()),
            _emit_debug_event=lambda *_args: None)
        strategy.submit(policy, SimpleNamespace(t=2.1, observation_id="newer",
            image_bytes=_frame(), screenshot_path=None), active=True)
        assert strategy.inflight is old_task
        assert strategy.source["request_id"] == "old"
        assert strategy.frames[-1][1] == "newer"
        assert strategy.frames[-1][3] == 1
        release_old.set()
        await asyncio.gather(old_task, return_exceptions=True)
        strategy.harvest(policy, SimpleNamespace(t=2.2, observation_id="newer",
            image_bytes=_frame(), screenshot_path=None))
        assert strategy.inflight is None
        scheduled = []

        async def prepare_current(*_args, source_observation_id=None, **_kwargs):
            scheduled.append(source_observation_id)
            return (({"parsed": {"measurements": {}}}, .01), 0, (source_observation_id,))

        strategy._prepare_and_request = prepare_current
        strategy.submit(policy, SimpleNamespace(t=2.2, observation_id="newer",
            image_bytes=_frame(), screenshot_path=None), active=True)
        assert strategy.inflight is None
        assert strategy.next_at == 12.1
        strategy.submit(policy, SimpleNamespace(t=12.1, observation_id="newer",
            image_bytes=_frame(), screenshot_path=None), active=True)
        assert strategy.source["score_generation"] == 1
        assert strategy.source["source_observation_id"] == "newer"
        assert strategy.inflight is not old_task
        await strategy.inflight
        assert scheduled == ["newer"]

    asyncio.run(exercise())


def test_unverified_lifecycle_state_does_not_open_strategic_request_gate():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision

    class Lifecycle:
        def observe(self, *_args, **_kwargs):
            return StartRestartDecision("unknown", False, reason="lifecycle state unverified")

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategic_prompt": "v8"})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=None,
            width=300, height=200, game_name="test", game_rules="rules")))
        policy._start_restart = Lifecycle()
        calls = []
        policy.strategy.publish = lambda _policy, _observation, *, active: calls.append(active)
        policy._harvest_strategic_response = lambda _observation: None
        result = await policy._decide_native(SimpleNamespace(image_bytes=_frame(),
            screenshot_path=None, t=0.0, observation_id="unverified", previous_result=None,
            public_info={}))
        assert result.decision.note != "lifecycle_wait"
        assert result.decision.note in {"ucb_exploration", "execution_pending"}
        assert calls == [False]

        class StaleActiveLifecycle:
            def observe(self, *_args, **_kwargs):
                return StartRestartDecision("active", False,
                    reason="old active state; current frame matches start reference",
                    active_evidence_current=False, start_reference_similarity=.99)

        policy._start_restart = StaleActiveLifecycle()
        calls.clear()
        result = await policy._decide_native(SimpleNamespace(image_bytes=_frame(),
            screenshot_path=None, t=.2, observation_id="stale-active", previous_result=None,
            public_info={}))
        assert result.decision.note in {"ucb_exploration", "execution_pending"}
        assert calls == [False]

    asyncio.run(exercise())


def test_html_separates_raw_rejected_response_from_validation_error(tmp_path):
    import json
    from tools.gcastarter_html import render_screen_prompt_history

    (tmp_path / "prompt.json").write_text(json.dumps({"system_prompt": "rules",
        "prompt": "evaluate"}), encoding="utf-8")
    raw = '{"score": 1, "guidance": []}'
    (tmp_path / "answer.json").write_text(json.dumps({"raw_text": raw,
        "parsed": {"score": 1}}), encoding="utf-8")
    events = [
        {"event_type": "model.request.created", "request_id": "r1",
            "payload": {"request_id": "r1", "prompt_ref": "prompt.json",
                "response_ref": "answer.json", "request_type": "strategic_v8",
                "model": "test"}},
        {"event_type": "model.response", "request_id": "r1",
            "payload": {"request_id": "r1", "state": "invalid",
                "error": "ValueError: invalid V8 guidance", "raw_text": None}},
    ]
    (tmp_path / "events.jsonl").write_text("\n".join(json.dumps(row)
        for row in events), encoding="utf-8")
    page = render_screen_prompt_history(tmp_path)
    import html
    assert html.escape(raw) in page
    assert "Validation or application error" in page
    assert "ValueError: invalid V8 guidance" in page


def test_html_resolves_nested_prepared_prompt_image_references(tmp_path):
    import json
    from PIL import Image
    from tools.gcastarter_html import render_screen_prompt_history

    screenshots = tmp_path / "screenshots"
    screenshots.mkdir()
    Image.new("RGB", (32, 32), (20, 80, 180)).save(
        screenshots / "prepared.jpg", format="JPEG")
    prompt = {"system_prompt": "system", "prompt": "user", "images": [{
        "type": "image_url", "image_url": {"url": {
            "type": "image_ref", "observation_id": "episode:frame-1",
            "asset": "screenshots/prepared.jpg"}}}]}
    answer = {"raw_text": "{}", "parsed": {}}
    (tmp_path / "prompt.json").write_text(json.dumps(prompt), encoding="utf-8")
    (tmp_path / "answer.json").write_text(json.dumps(answer), encoding="utf-8")
    events = [
        {"event_type": "observation.captured", "observation_id": "episode:frame-1",
            "screenshot_ref": "screenshots/prepared.jpg", "timestamp_monotonic": 1.0,
            "elapsed_s": 0.0, "payload": {}},
        {"event_type": "model.request.created", "request_id": "r1",
            "payload": {"request_id": "r1", "prompt_ref": "prompt.json",
                "response_ref": "answer.json", "request_type": "strategic_v9",
                "screenshot_refs": ["screenshots/prepared.jpg"], "state": "started"}},
    ]
    (tmp_path / "events.jsonl").write_text("\n".join(
        json.dumps(event) for event in events), encoding="utf-8")

    page = render_screen_prompt_history(tmp_path)

    assert "Attached screens (1)" in page
    assert "Observation frame-1" in page
    assert "status started" in page
    assert "data:image/jpeg;base64," in page
    assert "Screenshot file was not retained." not in page
    import base64
    import re
    from io import BytesIO
    from PIL import Image
    image_data = re.search(r'data:image/jpeg;base64,([^" ]+)', page).group(1)
    with Image.open(BytesIO(base64.b64decode(image_data))) as embedded:
        assert embedded.size == (32, 32)


def test_html_loads_response_ref_from_vlm_response_when_application_fails(tmp_path):
    import html
    import json
    from tools.gcastarter_html import render_screen_prompt_history

    raw = '{"score":7,"guidance":[]}'
    (tmp_path / "prompt_000001.json").write_text(json.dumps({
        "system_prompt": "system", "prompt": "dynamic"}), encoding="utf-8")
    (tmp_path / "answer_000001.json").write_text(json.dumps({
        "raw_text": raw, "parsed": {"score": 7}}), encoding="utf-8")
    events = [
        {"event_type": "vlm.request", "request_id": "r1", "timestamp_monotonic": 1,
            "payload": {"request_type": "strategic_v9", "model": "test",
                "prompt_ref": "prompt_000001.json", "status": "dispatched"}},
        {"event_type": "vlm.response", "request_id": "r1", "timestamp_monotonic": 2,
            "payload": {"response_ref": "answer_000001.json", "status": "received",
                "raw_text": raw}},
        {"event_type": "model.response", "request_id": "r1", "timestamp_monotonic": 2,
            "payload": {"state": "invalid", "raw_text": None,
                "error": "ValueError: validation failed"}},
    ]
    (tmp_path / "events.jsonl").write_text("\n".join(json.dumps(row)
        for row in events), encoding="utf-8")

    page = render_screen_prompt_history(tmp_path)

    assert html.escape(raw) in page
    assert html.escape('"score": 7') in page
    assert "ValueError: validation failed" in page


def test_benchmark_wait_llm_call_help_describes_initial_delay():
    from gca.benchmark import parser

    help_text = parser().format_help()
    assert "wait after confirmed gameplay handoff" in help_text


def test_action_feedback_stays_pending_until_terminal_state_or_deadline():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    previous = {"attempt_id": "slow-action"}
    record = policy._register_action("slow-action", {"keys": ["ArrowRight"],
        "duration_ms": 200}, None, None, 1.0)

    assert policy._resolve_action_feedback(previous, "unavailable", 1.5) == "pending"
    assert record["status"] == "pending"
    assert policy._resolve_action_feedback(previous, "pending", 2.6) == "unavailable"
    assert record["status"] == "unavailable"
    late_event = SimpleNamespace(execution_events=({"gca_action_id": "slow-action",
        "execution_id": "late-adapter", "state": "completed"},))
    assert policy._resolve_action_feedback(previous, "completed", 2.7,
        late_event) == "completed"


def test_late_terminal_feedback_resolves_pending_action_after_noop_replaces_pointer():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("dispatched-before-noop", {"buttons": ["left"],
        "x": 1065, "y": 436, "duration_ms": 200}, None, None, 1.0,
        source_observation_id="observation-1596")
    record["dispatch_source_observation_id"] = "dispatch-observation-1600"
    running = SimpleNamespace(execution_events=({"gca_action_id": "dispatched-before-noop",
        "execution_id": "adapter-execution",
        "pre_action_observation_id": "dispatch-observation-1600",
        "state": "running", "actual_input": True},))
    assert policy._resolve_action_feedback({"attempt_id": "dispatched-before-noop"},
        "pending", 1.2, running) == "pending"

    # A later no-op is now the immediate previous action, while the dispatched
    # action's terminal event arrives asynchronously in this observation.
    completed = SimpleNamespace(execution_events=({
        "gca_action_id": "dispatched-before-noop", "execution_id": "adapter-execution",
        "pre_action_observation_id": "dispatch-observation-1600", "state": "completed",
        "actual_input": True},))
    policy._resolve_pending_action_feedback(completed, 1.6,
        exclude_action_id="later-noop")

    assert record["status"] == "completed"
    assert record["runtime_execution_id"] == "adapter-execution"
    assert record["execution_evidence_received"] is True


def test_late_terminal_feedback_requires_matching_observation_provenance():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("provenance-bound", {"keys": ["ArrowRight"]},
        None, None, 1.0, source_observation_id="source-a")
    wrong_source = SimpleNamespace(execution_events=({
        "gca_action_id": "provenance-bound", "execution_id": "wrong-source",
        "pre_action_observation_id": "source-b", "state": "completed",
        "actual_input": False},))

    policy._resolve_pending_action_feedback(wrong_source, 1.4,
        exclude_action_id="newer-action")

    assert record["status"] == "pending"


def test_delayed_dispatch_uses_action_id_and_records_actual_dispatch_observation():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("delayed-dispatch", {"buttons": ["left"],
        "x": 400, "y": 300, "duration_ms": 200}, None, None, 1.0,
        source_observation_id="proposal-observation")
    outcome = SimpleNamespace(
        actions=({"action": "click", "x": 400, "y": 300, "button": "left"},),
        input_events=({"gca_action_id": "delayed-dispatch",
            "source_observation_id": "dispatch-observation",
            "pre_action_observation_id": "dispatch-observation",
            "physical_dispatch_id": "physical-1",
            "action": {"action": "click", "x": 400, "y": 300, "button": "left"}},),
        execution_events=({"gca_action_id": "delayed-dispatch",
            "execution_id": "adapter-delayed", "pre_action_observation_id": "dispatch-observation",
            "state": "completed", "actual_input": True},))

    assert policy._resolve_action_feedback({"attempt_id": "delayed-dispatch"},
        "completed", 1.6, outcome) == "completed"
    assert record["dispatch_confirmed"] is True
    assert record["actual_action_signature"] == ("click", (), ("left",), (400, 300), 0, 200)
    assert record["dispatch_source_observation_id"] == "dispatch-observation"


def test_action_terminal_status_and_completion_timestamp_are_latched_once():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    previous = {"attempt_id": "latched-action"}
    record = policy._register_action("latched-action", {"keys": ["ArrowRight"]},
        None, None, 1.0)
    completed_event = SimpleNamespace(execution_events=({"gca_action_id": "latched-action",
        "execution_id": "latched-adapter", "state": "completed"},))
    assert policy._resolve_action_feedback(previous, "completed", 1.25,
        completed_event) == "completed"
    assert record["completed_at_s"] == 1.25
    assert policy._resolve_action_feedback(previous, "failed", 1.5) == "completed"
    assert policy._resolve_action_feedback(previous, "completed", 1.75) == "completed"
    assert record["status"] == "completed" and record["completed_at_s"] == 1.25


def test_execution_status_requires_terminal_event_for_matching_gca_action_id():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("expected", {"keys": ["ArrowRight"]},
        policy.explorer.arms[1], None, 1.0)
    running = SimpleNamespace(execution_events=({"gca_action_id": "expected",
        "execution_id": "adapter-expected", "state": "running"},))
    assert policy._resolve_action_feedback({"attempt_id": "expected"},
        "completed", 1.2, running) == "pending"
    mismatch = SimpleNamespace(execution_events=({"gca_action_id": "other",
        "execution_id": "adapter-other", "state": "completed"},))
    assert policy._resolve_action_feedback({"attempt_id": "expected"},
        "completed", 1.3, mismatch) == "pending"
    completed = SimpleNamespace(execution_events=({"gca_action_id": "expected",
        "execution_id": "adapter-expected", "state": "completed"},))
    assert policy._resolve_action_feedback({"attempt_id": "expected"},
        "failed", 1.4, completed) == "completed"
    assert record["accepted_action"] == {"keys": ["ArrowRight"]}


def test_action_interval_attribution_requires_physical_completion_inside_interval():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    arm = policy.explorer.arms[1]
    policy._register_action("spanning", {"keys": ["ArrowRight"]}, arm,
        None, .5)
    completed = SimpleNamespace(actions=({"action": "press_keys", "keys": ["ArrowRight"], "duration": .2},), execution_events=({"actual_input": True, "gca_action_id": "spanning",
        "execution_id": "adapter-spanning", "state": "completed"},))
    policy._resolve_action_feedback({"attempt_id": "spanning"}, "completed", 1.5,
        completed)
    policy.explorer.arms.remove(arm)

    assert policy._confirmed_actions_between(.8, 1.0) == []
    assert policy._confirmed_actions_between(1.0, 1.4) == []
    assert [row["action_id"] for row in policy._confirmed_actions_between(1.0, 1.5)] == [
        "spanning"]
    assert policy._confirmed_actions_between(1.5, 2.0) == []


def test_action_record_capacity_evicts_resolved_records_before_pending_dependencies():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    resolved = {"action_id": "resolved", "action": {"keys": ["x"]},
        "accepted_action": {"keys": ["x"]}, "arm": policy.explorer.arms[1],
        "status": "completed", "measurement_processed": True,
        "execution_evidence_received": True}
    policy._action_history.append(resolved)
    policy._action_records["resolved"] = resolved
    needed = policy._register_action("needed", {"keys": ["x"]},
        policy.explorer.arms[1], None, 1.0)
    needed.update(status="completed", accepted_action={"keys": ["x"]},
        execution_evidence_received=True)
    for index in range(510):
        policy._register_action(f"pending-{index}", {"keys": ["x"]},
            policy.explorer.arms[1], None, 1.0)

    policy._register_action("new-pending", {"keys": ["x"]},
        policy.explorer.arms[1], None, 2.0)

    assert "resolved" not in policy._action_records
    assert policy._action_records["needed"] is needed
    assert "new-pending" in policy._action_records
    assert len(policy._action_records) == 512


def test_decision_stage_timing_is_emitted_only_with_debug_evidence():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    events = []
    policy._emit_debug_event = lambda kind, payload: events.append((kind, payload))
    policy._trace_writer = None
    policy.debug_dump_enabled = False
    policy._emit_decision_stage_timing("cpu_action_selection", 0.0, "obs-1")
    assert events == []

    policy.debug_dump_enabled = True
    policy._emit_decision_stage_timing("cpu_action_selection", 0.0, "obs-1")
    assert events[0][0] == "gcav4.decision_stage_timing"
    assert events[0][1]["stage"] == "cpu_action_selection"
    assert events[0][1]["source_observation_id"] == "obs-1"
    assert events[0][1]["duration_ms"] >= 0


def test_action_record_capacity_bounds_unmeasured_terminal_actions():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    arm = policy.explorer.arms[0]
    feedback = SimpleNamespace(program_status="completed")
    for index in range(520):
        identity = f"action-{index}"
        policy._register_action(identity, {}, arm, None, index)
        assert policy._resolve_action_feedback({"attempt_id": identity},
            "completed", index + .1, feedback) == "completed"

    assert len(policy._action_records) == len(policy._action_history) == 512
    assert "action-0" not in policy._action_records
    assert "action-519" in policy._action_records


def test_lifecycle_recovery_clears_strategic_screenshot_history():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy.strategy.frames.extend([(1.0, "old-1", _frame()),
        (2.0, "old-2", _frame())])
    policy.strategy.last_frame_at = 2.0
    policy.strategy.last_applied_request_id = "old-request"
    policy._processed_measurement_ids.append("old-measurement")
    policy._processed_measurement_id_set.add("old-measurement")
    policy._episode_memory = [
        {"id": "durable-mechanic", "category": "MECHANICS", "content": "Known rule."},
        {"id": "old-spatial", "category": "SPATIAL", "content": "Old location."}]
    policy._confirmed_lesson_provenance = [{"entry_id": "durable-mechanic"}]
    behavior = policy.behaviour
    behavior.install(_strategy())
    behavior.detector.tracks[("orange", None, "small")] = [object()]
    behavior.motion_detector.tracks[("yellow", None, "small")] = [object()]
    behavior.blocked[((4, 5), ("ArrowRight",))] = 50.0
    behavior.oscillating_edges[((4, 5), ("ArrowLeft",))] = 50.0
    behavior.movement_transitions.append({"from": (4, 5), "to": (5, 5)})
    behavior.target_progress[("collect", ("orange", None, "small"), 9)] = {"initial_distance": 12}
    behavior.selected_target = ("collect", ("orange", None, "small"), 9)
    behavior.resolved_targets.add(behavior.selected_target)
    behavior.pending_achievement_confirmations[behavior.selected_target] = {
        "action-9": {"target_disappeared_near": True}}
    behavior.evidence.append({"outcome": "old evidence"})
    behavior.behaviour_sequence_state = [{"state": "running", "attempts": 1,
        "last_action_id": "old-stage-action"}]
    behavior.behaviour_sequence_attempts["old-stage"] = 1
    behavior.last_stage_action_id = "old-stage-action"
    behavior.last_action_outcome = "achievement_confirmed"
    behavior.last_action_outcome_action_id = "old-stage-action"
    behavior.action_outcomes["old-stage-action"] = "achievement_confirmed"
    behavior.latest_indicator_changes = {"Battery": 5}
    behavior.effects[("ArrowRight",)] = (9.0, 0.0)
    behavior.movement_dynamics.setdefault(("ArrowRight",), []).append(
        {"displacement": (9, 0)})
    behavior.reliability[("collect", ("orange", None, "small"))] = .9
    policy._invalidate_gameplay_context("recovery", 3.0)
    assert not policy.strategy.frames
    assert policy.strategy.last_frame_at == float("-inf")
    assert policy.strategy.last_applied_request_id is None
    assert not policy._processed_measurement_ids and not policy._processed_measurement_id_set
    assert behavior.player is None and not behavior.visible and behavior.pending is None
    assert not behavior.detector.tracks and not behavior.motion_detector.tracks
    assert not behavior.blocked and not behavior.oscillating_edges
    assert not behavior.movement_transitions and not behavior.target_progress
    assert not behavior.selected_target and not behavior.resolved_targets
    assert not behavior.pending_achievement_confirmations and not behavior.evidence
    assert behavior.behaviour_sequence_state == []
    assert not behavior.behaviour_sequence_attempts and behavior.last_stage_action_id is None
    assert behavior.last_action_outcome is None and not behavior.action_outcomes
    assert not behavior.latest_indicator_changes
    assert [row["id"] for row in policy._episode_memory] == ["durable-mechanic"]
    assert policy._confirmed_lesson_provenance == [{"entry_id": "durable-mechanic"}]
    assert behavior.effects[("ArrowRight",)] == (9.0, 0.0)
    assert behavior.movement_dynamics[("ArrowRight",)][-1]["displacement"] == (9, 0)
    assert behavior.reliability[("collect", ("orange", None, "small"))] == .9
    assert behavior.strategy["controls"] == _strategy()["controls"]


def test_decide_native_waits_for_unresolved_action_then_resumes_after_terminal_or_timeout():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from harnesses.base import ActionOutcome, HarnessObservation

    class ActiveLifecycle:
        def observe(self, *args, **kwargs):
            return SimpleNamespace(state="active", owns_input=False, action=None,
                attempt_id=None)

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
            allow_clicks=False, start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move.", width=300, height=200)))
        policy._start_restart = ActiveLifecycle()
        policy._tesseract_executable = None

        def obs(t, status=None, attempt_id=None):
            outcome = None if status is None else ActionOutcome(program_status=status,
                completed=status == "completed", execution_events=({
                    "gca_action_id": attempt_id, "execution_id": f"adapter-{attempt_id}",
                    "state": status},))
            return HarnessObservation(int(t * 10), t, image_bytes=_frame(),
                observation_id=f"obs-{t}", action_outcome=outcome)

        try:
            first = await policy.decide(obs(1.0))
            assert first.decision.plan.actions
            first_id = policy._last_native_action["attempt_id"]
            waiting = await policy.decide(obs(1.1, "running", first_id))
            assert waiting.decision.note == "execution_pending"
            assert not waiting.decision.plan.actions
            assert policy._action_records[first_id]["status"] == "pending"

            completed = await policy.decide(obs(1.2, "completed", first_id))
            assert completed.decision.plan.actions
            completed_id = policy._last_native_action["attempt_id"]
            assert completed_id != first_id

            failed = await policy.decide(obs(1.3, "failed", completed_id))
            assert failed.decision.plan.actions
            failed_id = policy._last_native_action["attempt_id"]
            assert failed_id != completed_id

            timed_out = await policy.decide(obs(3.0))
            assert timed_out.decision.plan.actions
            assert policy._action_records[failed_id]["status"] == "unavailable"
            assert policy._last_native_action["attempt_id"] != failed_id
        finally:
            await policy.finish_episode()

    asyncio.run(exercise())


def test_lifecycle_recovery_resets_measurements_and_rejects_old_v8_generation():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from harnesses.base import HarnessObservation

    class ActiveThenRecovery:
        def observe(self, *args, **kwargs):
            return SimpleNamespace(state="restart", owns_input=True, action=None,
                attempt_id=None, transition_confirmed=True)

    class CompletedTask:
        def done(self):
            return True

        def result(self):
            stale = _strategy()
            stale["score"] = 99
            stale["strategic_findings"] = "Stale prior-game finding."
            return (({"parsed": stale, "usage": {}}, .1), 120, ("obs",))

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategic_prompt": "v8"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
            allow_clicks=False, start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move.", width=300, height=200)))
        policy._lifecycle_state = "active"
        policy._last_score = 20
        policy._last_measurements = {"score": 20, "indicator_values": []}
        policy._last_measurement_source_timestamp_s = 5.0
        policy.explorer.last_cumulative_score = 20
        policy.behaviour.install(_strategy())
        policy.behaviour.dispatched(_step("ArrowRight"), ("collect",), action_id="old-move")
        policy.strategy.inflight = CompletedTask()
        policy.strategy.source = {"request_id": "old-response", "score_generation": 0,
            "source_observation_id": "old-obs", "source_timestamp_s": 5.5}
        policy._start_restart = ActiveThenRecovery()
        policy._tesseract_executable = None
        try:
            await policy.decide(HarnessObservation(1, 6.0, image_bytes=_frame(),
                observation_id="restart-screen"))
            return policy
        finally:
            await policy.finish_episode()

    policy = asyncio.run(exercise())
    assert policy._score_context_generation == 1
    assert policy._last_score is None and policy._last_measurements is None
    assert policy._last_measurement_source_timestamp_s is None
    assert policy.explorer.last_cumulative_score is None
    assert policy.behaviour.pending is None
    assert policy.behaviour.strategy["strategic_findings"] == "Stale prior-game finding."
    assert policy.strategy.last_applied_request_id == "old-response"


def test_visual_guidance_reports_target_disappearance_without_claiming_collection():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.observe(_frame(), 1.0)
    targets = cpu.targets()
    assert {kind for kind, _, _, _ in targets} == {"collect", "avoid"}
    right = _step("ArrowRight")
    _, right_score, weight, kinds = cpu.evaluate(right, targets)
    _, left_score, _, _ = cpu.evaluate(_step("ArrowLeft"), targets)
    assert right_score > left_score
    assert weight > 0
    assert set(kinds) == {"collect", "avoid"}
    cpu.dispatched(right, kinds)
    assert cpu.observe(_frame((155, 100)), 2.0, previous_step=right, physical="pending") is None
    assert cpu.pending is not None
    assert cpu.observe(_frame((165, 100), collection=False), 2.3,
                       previous_step=right, physical="completed") is None
    assert cpu.settling
    cpu.observe(_frame((165, 100), collection=False), 2.4)
    result = cpu.observe(_frame((165, 100), collection=False), 2.5)
    assert {row["outcome"] for row in result["outcomes"]} == {
        "target_disappeared_near", "distance_improved"}
    assert not cpu.resolved_targets
    cpu.observe(_frame((165, 100), collection=True), 2.6)
    assert cpu.targets()
    assert not cpu.settling
    assert len(cpu.strategy["guidance"]) == 2


def test_guidance_priority_scales_behaviour_score_and_updates_on_install():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    strategy["guidance"][0]["priority"] = 0.25
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    target = cpu.targets()[0]
    low_score, low_quality = cpu.evaluate(_step("ArrowRight"), (target,))[1:3]

    updated = _strategy()
    updated["guidance"] = [updated["guidance"][0]]
    updated["guidance"][0]["priority"] = 1.0
    cpu.install(updated)
    high_target = cpu.targets()[0]
    high_score, high_quality = cpu.evaluate(_step("ArrowRight"), (high_target,))[1:3]
    assert high_score == 4 * low_score
    assert high_quality == 4 * low_quality


def test_selected_target_identity_persists_when_another_target_becomes_nearer():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    first = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(first, (150, 100), 7, (0, 255, 255), -1)
    cv2.circle(first, (120, 100), 7, (0, 133, 255), -1)
    cv2.circle(first, (186, 100), 7, (0, 133, 255), -1)
    cpu.observe(cv2.imencode(".png", first)[1].tobytes(), 1.0)
    selected_id = cpu.targets()[0][2].id

    second = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(second, (160, 100), 7, (0, 255, 255), -1)
    cv2.circle(second, (120, 100), 7, (0, 133, 255), -1)
    cv2.circle(second, (186, 100), 7, (0, 133, 255), -1)
    cpu.observe(cv2.imencode(".png", second)[1].tobytes(), 1.1)
    assert cpu.targets()[0][2].id == selected_id


def test_selected_target_identity_survives_temporary_detection_loss():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    target_id = cpu.targets()[0][2].component_id
    cpu.observe(_frame(collection=False), 1.1)
    assert cpu.targets() == ()
    assert cpu.selected_target == ("collect", ("orange", None, "small"), target_id)
    cpu.observe(_frame(), 1.2)
    assert cpu.targets()[0][2].component_id == target_id


def test_selected_target_is_released_when_detection_disappears():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    target_id = cpu.targets()[0][2].component_id
    cpu.observe(_frame(collection=False), 1.1)
    cpu.observe(_frame(collection=False), 1.2)
    cpu.observe(_frame(collection=False), 1.3)
    assert cpu.targets() == ()
    assert cpu.selected_target is not None
    cpu.observe(_frame(), 1.4)
    assert cpu.targets()[0][2].component_id == target_id


def test_reliably_reacquired_target_restores_selection_eligibility():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    target = cpu.targets()[0][2]
    identity = ("collect", ("orange", None, "small"), target.component_id)
    cpu.target_failures[identity] = 3
    cpu.target_failure_positions[identity] = target.point
    assert cpu.targets()[0][2].id == target.id
    cpu.observe(_frame(collection=False), 1.1)
    cpu.observe(_frame(), 1.2)
    assert cpu.targets()[0][2].id == target.id
    assert cpu.target_failures[identity] == 3


def test_gameplay_feedback_publishes_selected_target_identity_and_relative_position():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object
    from agents._gcav4.strategy import Strategy

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(7, (160, 140), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .8)]
    cpu.selected_target = ("collect", ("orange", None, "small"), target.id)
    cpu.selected_target_point = target.point
    policy = type("Policy", (), {"behaviour": cpu, "_last_measurements": None})()

    feedback = Strategy._gameplay_feedback(policy)
    assert feedback["selected_target"]["target_id"] == 7
    assert feedback["selected_target"]["relative_position_normalized"] == [.2, .2]


def test_gameplay_feedback_publishes_navigation_recovery_state():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object
    from agents._gcav4.strategy import Strategy

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(7, (160, 140), 12, .95, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.visible = [(identity[0], identity[1], [target], .8)]
    cpu.selected_target = identity
    cpu.target_failures[identity] = 3
    cpu.navigation_plan = {"mode": "frontier", "keys": ("ArrowLeft",),
        "route": ((10, 10),), "frontier": (10, 10)}
    cpu.blocked_transition_history.extend([
        {"origin": (100, 100), "keys": ("ArrowUp",)},
        {"origin": (100, 100), "keys": ("ArrowUp",)},
    ])

    feedback = Strategy._gameplay_feedback(type("Policy", (), {
        "behaviour": cpu, "_last_measurements": None})())

    assert feedback["navigation"] == {
        "mode": "frontier", "route_available": False,
        "repeated_blocked_transitions": 1, "recovery_active": True,
        "selected_target_failure_count": 3}


def test_recovery_navigation_control_is_the_control_selected_for_execution():
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.perception import Object

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._game_info = {"width": 300, "height": 200}
    policy._viewport = (300, 200)
    cpu = policy.behaviour
    cpu.install(_strategy())
    cpu.player = Object(1, (200, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    target = Object(2, (120, 100), 12, .95, None)
    cpu.visible = [("collect", descriptor, [target], .7)]
    identity = ("collect", descriptor, target.id)
    cpu.target_failures[identity] = 2
    cpu.navigation_decision = lambda *_args, **_kwargs: {
        "mode": "frontier", "keys": ("ArrowLeft",),
        "route": ((20, 10),), "frontier": (20, 10), "target": identity}

    choice = policy.behaviour_choice({
        ("keys", ("ArrowDown",)): 4.0,
        ("keys", ("ArrowLeft",)): 1.0,
        ("keys", ("ArrowRight",)): .5,
        ("keys", ("ArrowUp",)): .4,
        ("idle",): .1,
    })

    assert choice["navigation"]["mode"] == "frontier"
    assert choice["step"]["keys"] == ["ArrowLeft"]


def test_target_disappearance_is_not_reported_as_successful_collection():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (140, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .8)]
    assert cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="vanish")
    cpu.pending.confirmed_at = 1.0
    cpu.now = 1.8
    cpu.player = Object(1, (128, 100), 12, .95, (28, 0))
    cpu.visible = []

    result = cpu._feedback("completed", "vanish")
    assert result["outcomes"][0]["outcome"] == "target_disappeared_near"
    assert ("collect", ("orange", None, "small"), 2) not in cpu.resolved_targets
    feedback = cpu.apply_measurement_feedback({"request_id": "collect-check",
        "reward": .2, "attributed_action_ids": ["vanish"],
        "shared_action_attribution": True,
        "indicator_changes": {"Battery": 1},
        "resource_indicator_changes": {"Battery": 1}})
    assert feedback[0]["outcome"] == "collection_confirmed"


def test_unconfirmed_collection_measurements_accumulate_target_recovery_failures_once_per_request():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    descriptor = ("orange", None, "small")
    identity = ("collect", descriptor, 2)
    for action_id in ("collect-1", "collect-2"):
        cpu.action_targets[action_id] = (identity,)
    measurement = {"reward": -.2, "attributed_action_ids": ["collect-1", "collect-2"],
        "shared_action_attribution": True,
        "resource_indicator_changes": {"Battery": -3}}

    first = cpu.apply_measurement_feedback({**measurement, "request_id": "interval-1"})
    assert first and all(row["outcome"] == "objective_measurement_unconfirmed" for row in first)
    assert cpu.target_failures[identity] == 1
    assert cpu.apply_measurement_feedback({**measurement, "request_id": "interval-1"}) == []
    second = cpu.apply_measurement_feedback({**measurement, "request_id": "interval-2"})

    assert second
    assert cpu.target_failures[identity] == 2
    cpu.player = Object(1, (200, 100), 12, .95, None)
    target = Object(2, (120, 100), 12, .95, None)
    cpu.visible = [("collect", descriptor, [target], .7)]
    assert cpu.navigation_decision((("collect", descriptor, target, .7),))["mode"] == "reactive"


def test_target_failure_history_survives_temporary_detection_loss():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    target_id = cpu.visible[0][2][0].component_id
    identity = ("collect", ("orange", None, "small"), target_id)
    cpu.target_failures[identity] = 2
    cpu.target_failure_positions[identity] = (175, 100)

    for timestamp in (1.1, 1.2, 1.3):
        cpu.observe(_frame(collection=False), timestamp)

    assert identity not in cpu.target_misses
    assert cpu.target_failures[identity] == 2
    assert cpu.target_failure_positions[identity] == (175, 100)


def test_fixed_localization_updates_keep_tracking_and_pending_move():
    from agents._gcav4.behaviour import BehaviourController, Movement

    cpu = BehaviourController()
    strategy = _strategy(mode="fixed")
    cpu.install(strategy)
    cpu.track_id = 42
    pending = Movement(("ArrowRight",), (150, 100), 1.0, (), 1.0,
        (150, 100), action_id="moving")
    cpu.pending = pending
    updated = _strategy(mode="fixed")
    updated["player"]["anchor"] = [.48, .52]
    cpu.install(updated)
    assert cpu.track_id == 42
    assert cpu.pending is pending

    changed_mode = _strategy(mode="cursor")
    cpu.install(changed_mode)
    assert cpu.pending is None
    assert cpu.track_id is None


def test_critical_resource_urgency_breaks_equal_priority_tie_only():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [
        {"behaviour": "collect", "target": {"colour": "orange", "shape": None,
            "size": "small"}, "priority": .8},
        {"behaviour": "collect", "target": {"colour": "pink", "shape": None,
            "size": "small"}, "priority": .8},
    ]
    strategy["resource_associations"] = [{
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "resource_indicator": "Battery", "critical_threshold": 12.0}]
    cpu.install(strategy)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu.visible = [
        ("collect", ("orange", None, "small"), [Object(2, (170, 100), 12, .95, None)], .8),
        ("collect", ("pink", None, "small"), [Object(3, (105, 100), 12, .95, None)], .8),
    ]
    cpu.apply_measurement_feedback({"request_id": "critical", "reward": 0,
        "indicator_values": [{"name": "Battery", "value": 8}]})
    assert cpu.targets()[0][1] == ("orange", None, "small")
    cpu.apply_measurement_feedback({"request_id": "recovered", "reward": 0,
        "indicator_values": [{"name": "Battery", "value": 20}]})
    assert cpu._effective_priority(("orange", None, "small"), .8) == .8
    assert not cpu._critical_resource(("orange", None, "small"))
    cpu.selected_target = None
    assert cpu.targets()[0][1] == ("pink", None, "small")


def test_measurement_null_preserves_indicator_timestamp_and_uses_its_interval():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._objective_indicators = [{"name": "Battery", "kind": "resource"}]
    policy._last_measurements = {"indicator_values": [{"name": "Battery", "value": 10,
        "observed_at_s": 4.0, "max_value": 20}], "gameplay_failures": []}
    policy._last_score = 0
    policy._apply_strategic_measurements({"score": None,
        "indicator_values": [{"name": "Battery", "value": None}]},
        {"request_id": "null-battery", "source_timestamp_s": 9.0,
         "measurement_interval_s": [4.0, 9.0]}, None)
    row, = policy._last_measurements["indicator_values"]
    assert row["value"] == 10
    assert row["observed_at_s"] == 4.0


def test_one_resource_gain_does_not_confirm_two_collection_events():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    first = ("collect", ("orange", None, "small"), 2)
    second = ("collect", ("orange", None, "small"), 3)
    cpu.action_targets["pickup-a"] = (first,)
    cpu.action_targets["pickup-b"] = (second,)
    cpu.pending_achievement_confirmations[first] = {"pickup-a": {
        "target_disappeared_near": True}}
    cpu.pending_achievement_confirmations[second] = {"pickup-b": {
        "target_disappeared_near": True}}
    result = cpu.apply_measurement_feedback({"request_id": "ambiguous-gain", "reward": 0,
        "resource_indicator_changes": {"Battery": 5},
            "shared_action_attribution": True,
        "attributed_action_ids": ["pickup-a", "pickup-b"]})
    assert {row["outcome"] for row in result} == {"objective_measurement_unconfirmed"}
    assert first in cpu.pending_achievement_confirmations
    assert second in cpu.pending_achievement_confirmations


def test_runtime_decision_uses_configured_agent_version():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_agent_version": "V4.test"})
    result = policy._decision(None, "test")
    assert result.decision.provider_metadata["agent_version"] == "V4.test"


def test_avoid_scoring_and_recovery_choose_controls_away_from_threat():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy(mode="fixed")
    strategy["guidance"] = [strategy["guidance"][1]]
    cpu.install(strategy)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu.viewport = (300, 200)
    threat = Object(2, (145, 100), 12, .95, None)
    target_row = ("avoid", ("red", None, "small"), threat, .5)
    cpu.visible = [("avoid", ("red", None, "small"), [threat], .5)]
    toward, toward_score, _, _ = cpu.evaluate(_step("ArrowRight"), (target_row,))
    away, away_score, _, _ = cpu.evaluate(_step("ArrowLeft"), (target_row,))
    assert toward["keys"] == ["ArrowRight"]
    assert away["keys"] == ["ArrowLeft"]
    assert away_score > toward_score


def test_avoid_astar_and_frontier_select_safer_destinations():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy(mode="fixed"))
    cpu.viewport = (300, 200)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    threat = Object(2, (125, 100), 12, .95, None)
    cpu._add_graph_transition((100, 100), (130, 100), ("ArrowRight",), .25, 1.0)
    cpu._add_graph_transition((100, 100), (70, 100), ("ArrowLeft",), .25, 1.0)
    route = cpu._astar_to_target(threat, "avoid")
    assert route is not None
    assert cpu.navigation_graph.nodes[route[-1]]["position"] == (70.0, 100.0)

    frontier_cpu = BehaviourController()
    frontier_cpu.install(_strategy(mode="fixed"))
    frontier_cpu.viewport = (300, 200)
    frontier_cpu.player = Object(1, (100, 100), 12, .95, None)
    frontier_cpu._remember_position(frontier_cpu.player.point)
    frontier = frontier_cpu._frontier_plan(threat, "avoid")
    assert frontier["keys"] == ("ArrowLeft",)


def test_fixed_camera_feedback_uses_environment_displacement_and_gates_blocked_edges():
    from agents._gcav4.behaviour import BehaviourController, Movement
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy(mode="fixed"))
    cpu.player = Object(0, (150, 100), 0, .95, None)
    cpu.now = 1.2
    cpu.environment_displacement = (8.0, 0.0)
    cpu.environment_motion_confidence = .9
    cpu.pending = Movement(("ArrowRight",), (150, 100), .5, (), .95,
        (150, 100), confirmed_at=.8, action_id="fixed-right")
    moved = cpu._feedback("completed", "fixed-right")
    assert moved["movement_status"] == "moved"
    assert cpu.effects[("ArrowRight",)] == (8.0, 0.0)

    cpu.pending = Movement(("ArrowRight",), (150, 100), 1.3, (), .95,
        (150, 100), confirmed_at=1.3, action_id="uncertain")
    cpu.now = 2.2
    cpu.environment_displacement = None
    cpu.environment_motion_confidence = 0.0
    result = cpu._feedback("completed", "uncertain")
    assert result["movement_status"] == "unreliable_localization"
    assert not cpu.blocked


def test_target_state_expires_with_detector_track_lifecycle():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    identity = ("collect", ("orange", None, "small"),
        cpu.visible[0][2][0].component_id)
    cpu.target_failures[identity] = 3
    cpu.target_progress[identity] = {"cumulative_progress": 10}
    cpu.selected_target = identity
    cpu.pending_achievement_confirmations[identity] = {"old-action": {}}
    cpu.observe(_frame(collection=False), 1.2)
    assert cpu.target_failures[identity] == 3
    assert identity in cpu.pending_achievement_confirmations
    cpu.observe(_frame(collection=False), 3.7)
    assert identity not in cpu.target_failures
    assert identity not in cpu.target_progress
    assert identity not in cpu.pending_achievement_confirmations
    assert cpu.selected_target != identity


def test_resource_measurement_interval_and_action_count_are_indicator_specific():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._objective_indicators = [{"name": "Battery", "kind": "resource"},
        {"name": "Score", "kind": "score"}]
    policy._last_measurements = {"indicator_values": [
        {"name": "Battery", "value": 12, "observed_at_s": 6.0},
        {"name": "Score", "value": 4, "observed_at_s": 6.0}],
        "gameplay_failures": []}
    policy._last_score = 4
    policy._action_history.extend([
        {"action_id": "battery-action", "action": {"keys": ["ArrowRight"]},
         "status": "completed", "arm": ("keys", ("ArrowRight",)),
         "started_at_s": 7.0, "completed_at_s": 8.0},
        {"action_id": "score-action", "action": {"keys": ["ArrowUp"]},
         "status": "completed", "arm": ("keys", ("ArrowUp",)),
         "started_at_s": 4.0, "completed_at_s": 5.0},
    ])
    result = policy._apply_strategic_measurements({"score": None,
        "indicator_values": [{"name": "Battery", "value": 9},
            {"name": "Score", "value": None}]},
        {"request_id": "per-indicator", "source_timestamp_s": 10.0,
         "measurement_interval_s": [3.0, 10.0]}, None)
    assert result["indicator_measurement_intervals"]["battery"] == [6.0, 10.0]
    assert result["attributed_action_ids_by_indicator"]["battery"] == ["battery-action"]
    assert result["action_count_by_indicator"]["battery"] == 1
    rows = {row["name"]: row for row in result["indicator_values"]}
    assert rows["score"]["observed_at_s"] == 6.0
    from agents._gcav4.behaviour import BehaviourController
    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.apply_measurement_feedback(result)
    assert cpu.resource_depletion_samples["battery"][-1] == 3.0


def test_critical_resource_threshold_dynamically_promotes_and_restores_target_priority():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [
        {"behaviour": "collect", "target": {"colour": "orange", "shape": None,
            "size": "small"}, "priority": .8},
        {"behaviour": "collect", "target": {"colour": "pink", "shape": None,
            "size": "small"}, "priority": .8},
    ]
    strategy["resource_associations"] = [{
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "resource_indicator": "Battery", "critical_threshold": 12.0}]
    cpu.install(strategy)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    orange = Object(2, (160, 100), 12, .95, None)
    pink = Object(3, (120, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [orange], .8),
        ("collect", ("pink", None, "small"), [pink], .8)]

    cpu.apply_measurement_feedback({"request_id": "low-battery", "reward": 0,
        "indicator_values": [{"name": "Battery", "value": 8, "max_value": 50}]})
    assert cpu.targets()[0][1] == ("orange", None, "small")

    cpu.apply_measurement_feedback({"request_id": "battery-recovered", "reward": 0,
        "indicator_values": [{"name": "Battery", "value": 20, "max_value": 50}]})
    cpu.selected_target = None
    assert cpu.targets()[0][1] == ("pink", None, "small")


def test_measurement_feedback_separates_resource_indicators_from_score_changes():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._objective_indicators = [
        {"name": "Battery", "kind": "resource", "reward_semantics": {"direction": "increase"}},
        {"name": "Points", "kind": "score", "reward_semantics": {"direction": "increase"}}]
    policy._last_measurements = {"score": 2, "indicator_values": [
        {"name": "Battery", "value": 2}, {"name": "Points", "value": 5}],
        "gameplay_failures": []}
    policy._last_score = 2
    parsed = {"score": 3, "indicator_values": [
        {"name": "Battery", "value": 4}, {"name": "Points", "value": 8}],
        "gameplay_failures": [], "objective_indicators": policy._objective_indicators,
        "gameplay_plan": "Collect resources."}
    result = policy._apply_strategic_measurements(parsed,
        {"request_id": "resource-delta", "source_timestamp_s": 4.0,
         "measurement_interval_s": None}, None)
    assert result["resource_indicator_changes"] == {"battery": 2.0}
    assert result["indicator_changes"] == {"battery": 2.0, "points": 3.0}
    assert next(row for row in result["indicator_values"]
        if row["name"] == "battery")["observed_at_s"] == 4.0


def test_objective_feedback_is_deduplicated_by_action_and_measurement_request():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (140, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .8)]
    cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="credit-me")
    measurement = {"request_id": "request-1", "reward": .5,
        "shared_action_attribution": True,
        "attributed_action_ids": ["credit-me"], "indicator_changes": {"Coins": 1},
        "resource_indicator_changes": {"Coins": 1}}
    first = cpu.apply_measurement_feedback(measurement)
    assert len(first) == 1
    assert cpu.apply_measurement_feedback(measurement) == []
    second = cpu.apply_measurement_feedback({**measurement, "request_id": "request-2"})
    assert len(second) == 1


def test_collection_feedback_accounts_for_measured_resource_use_per_action():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["resource_associations"] = [{
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "resource_indicator": "Battery", "critical_threshold": 12.0}]
    cpu.install(strategy)

    for request_id in ("drain-1", "drain-2"):
        cpu.apply_measurement_feedback({
            "request_id": request_id,
            "measurement_interval_s": [0.0, 10.0] if request_id == "drain-1"
                else [10.0, 20.0],
            "resource_indicator_changes": {"Battery": -10.0},
                "shared_action_attribution": True,
            "attributed_action_ids": [f"{request_id}-{index}" for index in range(10)],
            "reward": 0,
        })

    identity = ("collect", ("orange", None, "small"), 7)
    cpu.action_targets["pickup-step"] = (identity,)
    cpu.pending_achievement_confirmations[identity] = {
        "pickup-step": {"target_disappeared_near": True}}
    result = cpu.apply_measurement_feedback({
        "request_id": "pickup-measurement",
        "measurement_interval_s": [20.0, 30.0],
        "resource_indicator_changes": {"Battery": -6.0},
            "shared_action_attribution": True,
        "attributed_action_ids": [
            *[f"pickup-context-{index}" for index in range(10)], "pickup-step"],
        "reward": 0,
    })

    assert result[0]["outcome"] == "collection_confirmed"
    assert result[0]["resource_use_estimate"] == [{
        "resource_indicator": "Battery", "sample_count": 2,
        "expected_use": pytest.approx(11.0), "residual_gain": pytest.approx(5.0),
        "minimum_residual": pytest.approx(2.75), "sufficient": True,
        "exceeds_expected_use": True,
    }]
    assert identity in cpu.resolved_targets
    assert identity not in cpu.pending_achievement_confirmations
    assert len(cpu.resource_depletion_samples["battery"]) == 2


def test_collection_feedback_keeps_unexplained_resource_loss_unconfirmed():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["resource_associations"] = [{
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "resource_indicator": "Battery", "critical_threshold": 12.0}]
    cpu.install(strategy)
    for request_id in ("drain-1", "drain-2"):
        cpu.apply_measurement_feedback({
            "request_id": request_id,
            "measurement_interval_s": [0.0, 10.0] if request_id == "drain-1"
                else [10.0, 20.0],
            "resource_indicator_changes": {"Battery": -10.0},
            "attributed_action_ids": [f"{request_id}-{index}" for index in range(10)],
            "reward": 0,
        })

    identity = ("collect", ("orange", None, "small"), 7)
    cpu.action_targets["pickup-step"] = (identity,)
    cpu.pending_achievement_confirmations[identity] = {
        "pickup-step": {"target_disappeared_near": True}}
    result = cpu.apply_measurement_feedback({
        "request_id": "no-gain-measurement",
        "resource_indicator_changes": {"Battery": -11.0},
            "shared_action_attribution": True,
        "attributed_action_ids": [
            *[f"no-gain-context-{index}" for index in range(10)], "pickup-step"],
        "reward": 0,
    })

    assert result[0]["outcome"] == "objective_measurement_unconfirmed"
    assert identity not in cpu.resolved_targets
    assert cpu.pending_achievement_confirmations[identity]["pickup-step"][
        "target_disappeared_near"] is True


def test_alternating_opposite_movements_use_net_progress_for_same_target():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    target = Object(2, (200, 100), 12, .95, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .8)]
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu.now = 1.0
    assert cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="right")
    cpu.pending.confirmed_at = 1.0
    cpu.player = Object(1, (108, 100), 12, .95, (8, 0))
    cpu.now = 1.8
    first = cpu._feedback("completed", "right")
    assert first["outcomes"][0]["outcome"] == "distance_improved"

    cpu.now = 2.0
    assert cpu.dispatched(_step("ArrowLeft"), ("collect",), action_id="left")
    cpu.pending.confirmed_at = 2.0
    cpu.player = Object(1, (100, 100), 12, .95, (-8, 0))
    cpu.now = 2.8
    second = cpu._feedback("completed", "left")
    assert second["outcomes"][0]["outcome"] == "no_progress"


def test_v8_prompt_aligns_priority_with_resource_urgency_and_refreshes_findings():
    from agents._gcav4 import prompt_v8

    prompt = " ".join(prompt_v8.SYSTEM.casefold().split())
    assert "battery" in prompt
    assert "same immediate objective" in prompt
    assert "if you describe a resource as critical" in prompt
    assert "threshold must activate at its current measured value" in prompt
    assert "ordinary strategic priority" in prompt
    assert "temporary survival urgency" in prompt
    assert "reassess" in prompt
    assert "contradicted" in prompt


def test_reached_visible_target_is_not_immediately_selected_again():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    step = _step("ArrowRight")
    assert cpu.dispatched(step, ("collect",), action_id="reach-1")
    target_id = cpu.pending.targets[0][2].component_id
    identity = ("collect", ("orange", None, "small"), target_id)
    cpu.target_failures[identity] = 3
    cpu.target_failure_positions[identity] = (175, 100)
    cpu.observe(_frame((160, 100)), 1.2, previous_step=step,
        previous_action_id="reach-1", physical="completed")
    cpu.observe(_frame((160, 100)), 1.3, previous_action_id="reach-1")
    result = cpu.observe(_frame((160, 100)), 1.4, previous_action_id="reach-1")
    assert result["outcomes"][0]["outcome"] == "reached"
    target_id = result["outcomes"][0]["target_id"]
    assert cpu.targets()[0][2].component_id == target_id
    assert cpu.selected_target == ("collect", ("orange", None, "small"), target_id)
    assert cpu.target_failures[identity] == 3
    assert not any(identity[2] == target_id for identity in cpu.resolved_targets)


def test_equal_priority_actionable_target_replaces_unavailable_selection():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    descriptor = ("orange", None, "small")
    cpu.selected_target = ("collect", descriptor, 2)
    cpu.selected_target_point = (260, 100)
    cpu.selected_target_size = 12
    replacement = Object(3, (130, 100), 12, .95, None)
    cpu.visible = [("collect", descriptor, [replacement], .7)]

    selected = cpu.targets()

    assert len(selected) == 1
    assert selected[0][2].id == replacement.id
    assert cpu.selected_target == ("collect", descriptor, replacement.id)


def test_target_reassociation_preserves_navigation_baseline():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"] = [strategy["guidance"][0]]
    cpu.install(strategy)
    descriptor = ("orange", None, "small")
    old_identity = ("collect", descriptor, 2)
    new_object = Object(3, (180, 100), 12, .95, None)
    cpu.player = Object(1, (100, 100), 12, .95, None)
    cpu.selected_target = old_identity
    cpu.selected_target_point = (178, 100)
    cpu.selected_target_size = 12
    baseline = {"origin": (100, 100), "initial_distance": 100,
        "last_distance": 70, "last_action_id": "progress-1"}
    cpu.target_progress[old_identity] = baseline.copy()
    cpu.target_failures[old_identity] = 1
    cpu.target_failure_positions[old_identity] = (178, 100)
    cpu.visible = [("collect", descriptor, [new_object], .7)]

    selected = cpu.targets()

    new_identity = ("collect", descriptor, new_object.id)
    assert selected[0][2].id == new_object.id
    assert cpu.target_progress[old_identity] == baseline
    assert new_identity not in cpu.target_progress
    assert cpu.target_failures[old_identity] == 1
    assert new_identity not in cpu.target_failures


def test_collection_measurements_require_resource_matching_target_behaviour():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    def controller_for(colour, action_id):
        cpu = BehaviourController()
        strategy = _strategy()
        strategy["guidance"] = [{"behaviour": "collect", "target":
            {"colour": colour, "shape": None, "size": "small"}, "priority": .7}]
        cpu.install(strategy)
        target = Object(2, (150, 100), 12, .95, None)
        cpu.player = Object(1, (100, 100), 12, .95, None)
        cpu.visible = [("collect", (colour, None, "small"), [target], .7)]
        assert cpu.dispatched(_step("ArrowRight"), ("collect",), action_id=action_id)
        return cpu, target

    battery_cpu, battery = controller_for("orange", "battery-action")
    unrelated = battery_cpu.apply_measurement_feedback({"request_id": "nutrients",
        "attributed_action_ids": ["battery-action"], "reward": .4,
            "shared_action_attribution": True,
        "resource_indicator_changes": {"Nutrients": 1}})
    assert unrelated[0]["outcome"] == "objective_measurement_unconfirmed"
    assert ("collect", ("orange", None, "small"), battery.id) not in battery_cpu.resolved_targets

    disappearance_cpu, disappeared_battery = controller_for("orange", "wrong-resource")
    disappearance_cpu.apply_measurement_feedback({"request_id": "nutrients",
        "attributed_action_ids": ["wrong-resource"], "reward": .4,
        "resource_indicator_changes": {"Nutrients": 1}})
    disappearance_cpu.pending.confirmed_at = 0.0
    disappearance_cpu.player = Object(1, disappeared_battery.point, 12, .95, (50, 0))
    disappearance_cpu.visible = []
    disappearance_cpu.now = 1.0
    disappearance = disappearance_cpu._feedback("completed", "wrong-resource")
    assert disappearance["outcomes"][0]["outcome"] == "target_disappeared_near"
    assert ("collect", ("orange", None, "small"), disappeared_battery.id) not in disappearance_cpu.resolved_targets

    battery_cpu, battery = controller_for("orange", "battery-action-matched")
    battery_identity = ("collect", ("orange", None, "small"), battery.id)
    battery_cpu.target_failures[battery_identity] = 2
    battery_cpu.target_failure_positions[battery_identity] = battery.point
    battery_evidence = battery_cpu.apply_measurement_feedback({"request_id": "battery",
        "attributed_action_ids": ["battery-action-matched"], "reward": .4,
        "shared_action_attribution": True,
        "resource_indicator_changes": {"Battery": 2}})
    assert battery_evidence[0]["outcome"] == "resource_change_unconfirmed"
    assert battery_cpu.target_failures[battery_identity] == 2

    flower_cpu, flower = controller_for("pink", "flower-action")
    unrelated = flower_cpu.apply_measurement_feedback({"request_id": "battery",
        "attributed_action_ids": ["flower-action"], "reward": .4,
        "shared_action_attribution": True,
        "resource_indicator_changes": {"Battery": 10}})
    assert unrelated[0]["outcome"] == "objective_measurement_unconfirmed"
    assert ("collect", ("pink", None, "small"), flower.id) not in flower_cpu.resolved_targets
    nutrient_evidence = flower_cpu.apply_measurement_feedback({"request_id": "nutrients",
        "attributed_action_ids": ["flower-action"], "reward": .4,
        "shared_action_attribution": True,
        "resource_indicator_changes": {"Nutrients": 1}})
    assert nutrient_evidence[0]["outcome"] == "resource_change_unconfirmed"


def test_behaviour_choice_returns_the_evaluated_action_for_execution():
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.perception import Object

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._game_info = {"width": 300, "height": 200}
    policy._viewport = (300, 200)
    policy._gameplay_keys = {"ArrowLeft"}
    policy._gameplay_mouse_buttons = {"left"}
    policy.behaviour.install(_strategy())
    policy.behaviour.player = Object(1, (150, 100), 10, .95, None)
    policy.behaviour.visible = [("collect", ("orange", None, "small"),
        [Object(2, (175, 100), 10, .95, None)], .7)]
    calls = []

    def evaluate(step, targets, navigation=None, prediction_horizon=None, **_kwargs):
        calls.append((step, targets))
        changed = {**step, "keys": ["ArrowLeft"], "mouse_buttons": ["left"]}
        policy.behaviour.last_evaluated_targets = tuple(targets)
        return changed, 1.0, .9, ("collect",)

    policy.behaviour.evaluate = evaluate
    selection = policy.behaviour_choice({("keys", ("ArrowLeft",)): 1.0})
    assert len(calls) == 1
    assert selection["step"]["keys"] == ["ArrowLeft"]
    assert selection["step"]["mouse_buttons"] == ["left"]
    assert selection["targets"] == calls[0][1]
    diagnostics = selection["score_diagnostics"]
    assert diagnostics["ucb_preferred_arm"] == ["keys", ["ArrowLeft"]]
    assert diagnostics["combined_preferred_arm"] == diagnostics["final_selected_arm"]
    assert diagnostics["candidate_scores"] == [{
        "arm": ["keys", ["ArrowLeft"]], "ucb_score": 1.0,
        "ucb_normalized_score": 0.0, "behaviour_score": 1.0,
        "behaviour_normalized_score": 0.0, "combined_score": 0.0,
        "eligible": True, "proposed_step": selection["step"]}]

    policy.behaviour.evaluate = lambda *args, **kwargs: (
        {**args[0], "keys": ["ArrowLeft"]}, 1.0, .9, ("collect",))
    policy.behaviour.last_evaluated_targets = ()
    uncertain = policy.behaviour_choice({("keys", ("ArrowLeft",)): 1.0})
    assert uncertain["targets"] == ()


def test_behaviour_choice_diagnostics_match_normalized_score_blending():
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.perception import Object

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._game_info = {"width": 300, "height": 200}
    policy._viewport = (300, 200)
    policy.behaviour.install(_strategy())
    policy.behaviour.player = Object(1, (100, 100), 10, .95, None)
    target = Object(2, (160, 100), 10, .95, None)
    policy.behaviour.visible = [("collect", ("orange", None, "small"), [target], .7)]
    policy.behaviour.navigation_decision = lambda *_args: {
        "mode": "reactive", "keys": None, "route": ()}

    def evaluate(step, targets, **_kwargs):
        policy.behaviour.last_evaluated_targets = tuple(targets)
        policy.behaviour.last_region_departure = False
        score = 1.0 if "ArrowLeft" in step.get("keys", ()) else 0.0
        return step, score, .9, ("collect",) if score else ()

    policy.behaviour.evaluate = evaluate
    left, right = ("keys", ("ArrowLeft",)), ("keys", ("ArrowRight",))
    selection = policy.behaviour_choice({right: 2.0, left: 1.0})
    diagnostics = selection["score_diagnostics"]
    candidates = {tuple(row["arm"][1]): row for row in diagnostics["candidate_scores"]}
    assert diagnostics["ucb_preferred_arm"] == ["keys", ["ArrowRight"]]
    assert diagnostics["combined_preferred_arm"] == ["keys", ["ArrowLeft"]]
    assert diagnostics["final_selected_arm"] == ["keys", ["ArrowLeft"]]
    assert candidates[("ArrowRight",)]["ucb_normalized_score"] == 1.0
    assert candidates[("ArrowRight",)]["behaviour_normalized_score"] == 0.0
    assert candidates[("ArrowLeft",)]["ucb_normalized_score"] == 0.0
    assert candidates[("ArrowLeft",)]["behaviour_normalized_score"] == 1.0
    assert candidates[("ArrowLeft",)]["combined_score"] > candidates[("ArrowRight",)][
        "combined_score"]


def test_decide_native_dispatches_the_same_behaviour_candidate_it_scored():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from harnesses.base import HarnessObservation

    class ActiveLifecycle:
        def observe(self, *args, **kwargs):
            return SimpleNamespace(state="active", owns_input=False,
                action=None, attempt_id=None)

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        debug_events = []
        policy._emit_debug_event = lambda name, payload: debug_events.append((name, payload))
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
            allow_clicks=True, start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move." , width=300, height=200)))
        policy._start_restart = ActiveLifecycle()
        policy._tesseract_executable = None
        policy.behaviour.install(_strategy())
        evaluated = []

        def evaluate(step, targets, navigation=None, prediction_horizon=None, **_kwargs):
            evaluated.append((step, targets))
            return {**step, "keys": ["ArrowLeft"], "mouse_buttons": ["left"],
                "mouse_position": [.4, .5]}, 1.0, .9, ("collect",)

        policy.behaviour.evaluate = evaluate
        try:
            result = await policy.decide(HarnessObservation(1, 1.0,
                image_bytes=_frame(), observation_id="behaviour-candidate",
                public_info={"width": 300, "height": 200}))
            return policy, result, evaluated, debug_events
        finally:
            await policy.finish_episode()

    policy, result, evaluated, debug_events = asyncio.run(exercise())
    action = result.decision.plan.actions[0]
    assert len(evaluated) == sum(arm != ("idle",) for arm in policy.explorer.arms)
    assert action["keys"] == ["ArrowLeft"]
    assert action["buttons"] == ["left"]
    assert (action["x"], action["y"]) == (120, 100)
    assert policy._last_native_action["step"]["keys"] == ["ArrowLeft"]
    event = next(payload for name, payload in debug_events
        if name == "gcav4.action_selection")
    assert event["action_id"] == policy._last_native_action["attempt_id"]
    assert event["final_selected_arm"] == event["arm"]
    assert event["candidate_scores"]
    assert any(row["arm"] == event["ucb_preferred_arm"]
        for row in event["candidate_scores"])


def test_movement_learning_updates_from_same_player_moving_unexpectedly():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    cpu.install(strategy)
    cpu.effects[("ArrowRight",)] = (8.0, 0.0)
    cpu.observe(_frame(), 1.0)
    step = _step("ArrowRight")
    assert cpu.dispatched(step, (), action_id="right-1")
    cpu.observe(_frame((140, 100)), 1.2, previous_step=step,
        previous_action_id="right-1", physical="completed")
    cpu.observe(_frame((140, 100)), 1.3, previous_action_id="right-1")
    cpu.observe(_frame((140, 100)), 1.4, previous_action_id="right-1")
    assert cpu.effects[("ArrowRight",)] == pytest.approx((1.7, 0.))


def test_completed_input_without_validated_displacement_is_not_movement():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.effects[("ArrowRight",)] = (8.0, 0.0)
    cpu.observe(_frame(), 1.0)
    step = _step("ArrowRight")
    assert cpu.dispatched(step, ("collect",), action_id="no-motion")
    cpu.observe(_frame(), 1.2, previous_step=step,
        previous_action_id="no-motion", physical="completed")
    cpu.observe(_frame(), 1.5, previous_action_id="no-motion")
    outcome = cpu.observe(_frame(), 2.0, previous_action_id="no-motion")
    assert outcome["input_execution_completed"] is True
    assert outcome["movement_confirmed"] is False
    assert cpu.effects[("ArrowRight",)] == (8.0, 0.0)
    assert outcome["outcomes"][0]["outcome"] != "distance_improved"


def test_validated_action_correlated_identity_overrides_appearance_only_player(monkeypatch):
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    monkeypatch.setattr(cpu, "_motion_player", lambda _frame, _keys, action_interval=None:
        Object(99, (40, 40), 10, .99, (10, 0)))
    cpu.observe(_frame(), 1.0)
    assert cpu.localization_source == "visual_descriptor"
    assert cpu.player.point == (150, 100)


def test_inconsistent_action_motion_is_not_reported_as_correlated_localization():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.observe(_frame(), 1.0)
    cpu.observe(_frame((145, 100)), 1.1, previous_step=_step("ArrowRight"),
        previous_action_id="right-1", physical="completed")
    assert cpu.localization_source == "visual_descriptor"
    assert cpu.tracking_confidence == 1.0


def test_keep_applicable_target_when_other_target_priority_increases():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["guidance"][0]["priority"] = 0.2
    strategy["guidance"][1]["priority"] = 0.9
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    assert cpu.targets()[0][0] == "avoid"

    replacement = _strategy()
    replacement["guidance"][0]["priority"] = 1.0
    replacement["guidance"][1]["priority"] = 0.9
    cpu.install(replacement)
    assert cpu.targets()[0][0] == "avoid"


def test_action_correlated_motion_disambiguates_player_descriptor_candidates():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.track_id = 1
    wrong = Object(1, (145, 100), 14, .95, (-5, 0),
        displacement_start_at=1.0, displacement_end_at=1.1)
    correct = Object(2, (155, 100), 14, .65, (5, 0),
        displacement_start_at=1.0, displacement_end_at=1.1)
    assert cpu._player([wrong, correct], ("ArrowRight",), (1.0, 1.1)).id == correct.id


def test_unexpected_movement_preserves_independently_tracked_identity():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu._motion_player = lambda _frame, _keys, action_interval=None: None
    for index, x in enumerate((150, 145, 140, 135)):
        cpu.observe(_frame((x, 100)), 1.0 + index * .1,
            previous_step=_step("ArrowRight") if index else None,
            previous_action_id=f"move-{index}" if index else None,
            physical="completed" if index else None)
    assert cpu.tracking_confidence == 1.0
    assert cpu.player is not None
    assert cpu.player.component_id == cpu.track_component_id
    assert cpu.reacquisition_pending is False


def test_reliable_confirmed_movement_updates_validated_effect():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.effects[("ArrowRight",)] = (8.0, 0.0)
    cpu.observe(_frame(), 1.0)
    step = _step("ArrowRight")
    assert cpu.dispatched(step, (), action_id="right-good")
    cpu.observe(_frame((160, 100)), 1.2, previous_step=step,
        previous_action_id="right-good", physical="completed")
    cpu.observe(_frame((160, 100)), 1.3, previous_action_id="right-good")
    cpu.observe(_frame((160, 100)), 1.4, previous_action_id="right-good")
    assert cpu.effects[("ArrowRight",)] == (8.7, 0.0)


def test_validated_movement_effect_survives_unrelated_binding_update():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    cpu.install(strategy)
    cpu.effects[("ArrowRight",)] = (8.0, 0.0)
    updated = _strategy()
    updated["controls"]["movement"].append({"key": "ArrowDown", "direction": "down"})
    cpu.install(updated)
    assert cpu.effects[("ArrowRight",)] == (8.0, 0.0)


def test_motion_evidence_corrects_ambiguous_player_colour():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy(colour="cyan"))
    cpu.observe(_frame(), 1.0)
    moves = [((160, 100), "ArrowRight"), ((160, 90), "ArrowUp"),
        ((170, 90), "ArrowRight"), ((170, 80), "ArrowUp"),
        ((180, 80), "ArrowRight"), ((180, 70), "ArrowUp"),
        ((190, 70), "ArrowRight"), ((190, 60), "ArrowUp"),
        ((200, 60), "ArrowRight"), ((200, 50), "ArrowUp"),
        ((210, 50), "ArrowRight"), ((210, 40), "ArrowUp")]
    for index, (position, key) in enumerate(moves):
        cpu.observe(_frame(position), 1.1 + index * .1,
            previous_step=_step(key), previous_action_id=f"move-{index}",
            physical="completed")
    assert cpu.localization_source == "action_correlated"
    assert cpu.player.point == (210, 40)


def test_fixed_and_confirmed_cursor_localization():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy(mode="fixed"))
    cpu.observe(_frame(), 1)
    assert cpu.player.point == (150, 100)
    cpu.install(_strategy(mode="cursor"))
    cpu.observe(_frame(), 2, previous_step={"mouse_position": (.2, .3)}, physical="failed")
    assert cpu.player is None
    cpu.observe(_frame(), 3, previous_step={"mouse_position": (.2, .3)}, physical="completed")
    assert cpu.player.point == (60, 60)


def test_v4_registry_constructs_independent_policy():
    from agents._gcav4.agent import GcaV4Policy
    from agents.gga_adapter import _default_harness_factory
    from gca.gga_benchmark import (
        _version_execution_profile, latest_registered_version, resolve_registered_version,
    )

    label = latest_registered_version("gcastarter")
    assert label == "V4.5.160-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.0") == "V4.0.0-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.1") == "V4.0.1-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.2") == "V4.0.2-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.3") == "V4.0.3-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.4") == "V4.0.4-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.5") == "V4.0.5-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.6") == "V4.0.6-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.7") == "V4.0.7-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.8") == "V4.0.8-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.9") == "V4.0.9-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.10") == "V4.0.10-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.11") == "V4.0.11-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.12") == "V4.0.12-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.1.0") == "V4.1.0-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.2.0") == "V4.2.0-GCA-Starter"
    profile = _version_execution_profile(label)
    assert "fragment-aware shape features" in profile["profile_description"]
    policy = _default_harness_factory({"agent_kind": "gcastarter",
                                      "gcastarter_architecture": profile["starter_architecture"],
                                      "gcav4_agent_version": profile["starter_version"],
                                      "gcav4_backend": "cpu"})
    assert isinstance(policy, GcaV4Policy)
    assert policy.cpu_only
    assert policy.strategic_prompt_variant == "v9"
    assert policy._decision(None, "version-check").decision.provider_metadata[
        "agent_version"] == profile["starter_version"]
    assert policy.explorer.__class__.__module__ == "agents._gcav4.cpu"


def test_direct_action_evaluation_keeps_multiple_objects_and_action_attribution():
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.perception import Object

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    controller = policy.behaviour
    policy._game_info = {"controls": "", "description": "", "width": 300, "height": 200}
    policy._viewport = (300, 200)
    strategy = _strategy(mode="fixed")
    strategy["guidance"] = [
        {"behaviour": "collect", "target": {"colour": "orange", "shape": None,
            "size": "small"}, "priority": .8},
        {"behaviour": "avoid", "target": {"colour": "red", "shape": None,
            "size": "small"}, "priority": .9},
    ]
    controller.install(strategy)
    controller.viewport = (300, 200)
    controller.player = Object(1, (150, 100), 12, .95, None)
    controller.visible = [
        ("collect", ("orange", None, "small"), [Object(2, (230, 100), 12, .95, None)], .8),
        ("avoid", ("red", None, "small"), [Object(3, (150, 40), 12, .95, None)], .9),
    ]
    targets = controller.targets()
    assert len(targets) == 2
    scores = {arm: 1.0 for arm in policy.explorer.arms}
    selection = policy.behaviour_choice(scores)
    assert selection["arm"] == ("keys", ("ArrowRight",))
    proposed, direct_score, _, _ = controller.evaluate(selection["step"], targets,
        prediction_horizon=.2)
    assert direct_score != 0
    assert proposed["keys"] == selection["step"]["keys"]
    assert controller.dispatched(selection["step"], selection["kinds"],
        action_id="spatial-dispatch", targets=selection["targets"])
    assert controller.action_targets["spatial-dispatch"]


def test_confirmed_movement_updates_duration_and_velocity_dynamics():
    from agents._gcav4.behaviour import BehaviourController, Movement
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.viewport = (300, 200)
    controller.player = Object(1, (110, 100), 12, .95, None)
    controller.now = 1.7
    controller.pending = Movement(("ArrowRight",), (100, 100), .5, (), .95,
        (110, 100), confirmed_at=.8, action_id="dynamics")
    controller._feedback("completed", "dynamics")
    model = controller.movement_dynamics[("ArrowRight",)]
    assert model[-1]["displacement"] == (10.0, 0.0)
    assert model[-1]["duration_s"] > 0
    assert model[-1]["velocity"] == (10.0 / model[-1]["duration_s"], 0.0)
    assert controller.predict_action_trajectory(("ArrowRight",), .2)[-1] == (120.0, 100.0)

    from agents._gcav4.agent import GcaV4Policy
    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy.behaviour = controller
    policy._game_info = {"controls": "", "description": "", "width": 300, "height": 200}
    policy._viewport = (300, 200)
    controller.visible = [("collect", ("orange", None, "small"),
        [Object(2, (150, 100), 12, .95, None)], .8)]
    selected = policy.behaviour_choice({("keys", ("ArrowRight",)): 1.0,
        ("keys", ("ArrowLeft",)): 1.0})
    assert selected["arm"] == ("keys", ("ArrowRight",))
    assert controller.dispatched(selected["step"], selected["kinds"],
        action_id="learned-motion-dispatch", targets=selected["targets"])
    assert controller.pending.requested_duration_s == .2


def test_continuous_motion_prediction_reproduces_action_and_coasting_displacement():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.install(_strategy())
    controller.strategy["controls"]["motion"] = "continuous"
    controller.viewport = (300, 200)
    driven = controller._learn_movement_dynamics(("ArrowRight",), (20, 0), 1.0,
        motion="continuous")
    # Replay under the same initial velocity used by the measured action.
    controller.motion_state["velocity"] = driven["previous_velocity"]
    predicted = controller.predict_action_trajectory(("ArrowRight",), 1.0,
        motion="continuous", origin=(100, 100))[-1]
    assert predicted == pytest.approx((120, 100), abs=.05)

    controller.motion_state["velocity"] = (10.0, 0.0)
    coasting = controller._learn_movement_dynamics((), (15, 0), 1.0,
        motion="continuous")
    controller.motion_state["velocity"] = coasting["previous_velocity"]
    coast_prediction = controller.predict_action_trajectory((), 1.0,
        motion="continuous", origin=(100, 100))[-1]
    assert coast_prediction == pytest.approx((115, 100), abs=.05)


def test_continuous_motion_learning_and_prediction_share_turning_trajectory():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.install(_strategy())
    controller.strategy["controls"]["motion"] = "continuous"
    controller.viewport = (500, 500)
    controller.motion_state = {"velocity": (10.0, 0.0), "heading_rad": 0.0}
    sample = controller._learn_movement_dynamics(("ArrowUp",), (0.0, 10.0),
        1.0, motion="continuous")
    controller.motion_state["velocity"] = sample["previous_velocity"]
    predicted = controller.predict_action_trajectory(("ArrowUp",), 1.0,
        motion="continuous", origin=(100.0, 100.0))[-1]
    assert sample["rotation_rad"] == pytest.approx(1.57079632679)
    assert predicted == pytest.approx((100.0, 110.0), abs=.05)


def test_pending_achievement_expiry_preserves_execution_evidence_for_dependents():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    identity = ("collect", ("orange", None, "small"), 7)
    controller.pending_achievement_confirmations[identity] = {
        "action-7": {"target_action_dispatched": True, "expires_at_s": 10.0}}
    controller.action_targets["action-7"] = (identity,)
    controller.action_intervals["action-7"] = (1.0, 2.0)
    controller.action_target_outcomes["action-7"] = {"pending": True}
    controller.action_outcomes["action-7"] = {"outcome": "effect_inconclusive"}
    controller.unlocalized_action_ids.add("action-7")
    controller.measurement_confirmed_actions.add(("request-7", "action-7"))

    controller._expire_pending_achievement_confirmations(9.99)
    assert identity in controller.pending_achievement_confirmations
    assert "action-7" in controller.action_targets
    controller._expire_pending_achievement_confirmations(10.0)
    assert identity not in controller.pending_achievement_confirmations
    assert controller.action_targets["action-7"] == (identity,)
    assert controller.action_intervals["action-7"] == (1.0, 2.0)
    assert controller.action_target_outcomes["action-7"] == {"pending": True}
    assert controller.action_outcomes["action-7"] == {"outcome": "effect_inconclusive"}
    assert "action-7" in controller.unlocalized_action_ids
    assert ("request-7", "action-7") in controller.measurement_confirmed_actions


def test_not_dispatched_action_clears_motion_correlation_without_failure_evidence():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    controller.install(_strategy())
    controller.action_intervals["late-action"] = (1.0, 1.1)
    controller.action_targets["late-action"] = (("collect", ("orange", None, "small"), 7),)
    controller.unlocalized_action_ids.add("late-action")

    controller.observe(_frame(), 1.2, previous_step={"duration_ms": 100},
        previous_action_id="late-action", physical="not_dispatched",
        action_dispatch_confirmed=False)

    assert "late-action" not in controller.action_intervals
    assert "late-action" not in controller.action_targets
    assert "late-action" not in controller.unlocalized_action_ids
    assert controller.action_outcomes.get("late-action") is None


def test_install_invalidates_navigation_evidence_only_for_changed_bindings():
    from copy import deepcopy
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    original = _strategy()
    controller.install(original)
    controller.movement_transitions.extend([
        {"from_position": (20, 20), "to_position": (40, 20),
         "keys": ("ArrowRight",), "cost": .2, "at": 1.0},
        {"from_position": (20, 20), "to_position": (20, 40),
         "keys": ("ArrowUp",), "cost": .2, "at": 1.0},
    ])
    controller.blocked_transition_history.extend([
        {"origin": (20, 20), "attempted_destination": (40, 20),
         "keys": ("ArrowRight",), "cost": .2, "at": 1.0, "expires": 20.0},
        {"origin": (20, 20), "attempted_destination": (20, 40),
         "keys": ("ArrowUp",), "cost": .2, "at": 1.0, "expires": 20.0},
    ])
    changed = deepcopy(original)
    changed["controls"]["movement"] = [
        {"key": "ArrowRight", "direction": "left"},
        {"key": "ArrowUp", "direction": "up"},
        {"key": "ArrowLeft", "direction": "left"},
    ]

    controller.install(changed)

    assert [row["keys"] for row in controller.movement_transitions] == [("ArrowUp",)]
    assert [row["keys"] for row in controller.blocked_transition_history] == [("ArrowUp",)]
    assert controller.direction_status((20, 20), ("ArrowRight",)) == "unexplored"
    assert controller.direction_status((20, 20), ("ArrowUp",)) == "blocked"


def test_attack_disappearance_is_inconclusive_until_associated_measurement():
    from agents._gcav4.behaviour import BehaviourController, Movement
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    strategy = _strategy(mode="fixed")
    strategy["guidance"] = [{"behaviour": "attack", "target": {
        "colour": "red", "shape": None, "size": "small"}, "priority": .8}]
    controller.install(strategy)
    controller.player = Object(1, (100, 100), 12, .95, None)
    controller.environment_motion_confidence = .9
    target = Object(2, (120, 100), 12, .95, None)
    controller.now = 1.0
    controller.pending = Movement((), (100, 100), .5,
        (("attack", ("red", None, "small"), target, .8),), .95,
        (100, 100), confirmed_at=.8, strategies=("attack",), action_id="attack-action")
    controller.visible = []
    feedback = controller._feedback("completed", "attack-action")
    outcome = feedback["outcomes"][0]
    assert outcome["effect_inconclusive"]
    assert not outcome["achievement_confirmed"]
    assert controller.pending_achievement_confirmations[
        ("attack", ("red", None, "small"), 2)]["attack-action"][
            "visual_effect_observed"]


def test_attack_achievement_uses_correlated_indicator_direction():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    strategy = _strategy()
    descriptor = {"colour": "red", "shape": None, "size": "small"}
    strategy["guidance"] = [{"behaviour": "attack", "target": descriptor,
        "priority": .8}]
    strategy["outcome_associations"] = [{"behaviour": "attack", "target": descriptor,
        "indicators": ["Enemy health"], "expected_change": "decrease"}]
    controller.install(strategy)
    controller.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (140, 100), 12, .95, None)
    controller.visible = [("attack", ("red", None, "small"), [target], .8)]
    assert controller.dispatched(_step("ArrowRight"), ("attack",),
        action_id="attack-measurement", targets=controller.targets())
    result = controller.apply_measurement_feedback({"request_id": "attack-observed",
        "attributed_action_ids": ["attack-measurement"],
        "attributed_action_ids_by_indicator": {"Enemy health": ["attack-measurement"]},
        "indicator_changes": {"Enemy health": -5}, "resource_indicator_changes": {}})
    assert result[0]["achievement_confirmed"]
    assert result[0]["outcome"] == "achievement_confirmed"


def test_outcome_associations_confirm_each_supported_behaviour():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    for kind, colour in (("attack", "red"), ("interact", "pink"),
            ("approach", "blue"), ("collect", "orange"), ("avoid", "gray")):
        controller = BehaviourController()
        descriptor = {"colour": colour, "shape": None, "size": "small"}
        strategy = _strategy()
        strategy["guidance"] = [{"behaviour": kind, "target": descriptor,
            "priority": .8}]
        strategy["objective_indicators"] = [{"name": "Score", "kind": "score",
            "bbox_normalized": [.1, .1, .2, .2]}]
        strategy["outcome_associations"] = [{"behaviour": kind, "target": descriptor,
            "indicators": ["Score"], "expected_change": "increase"}]
        controller.install(strategy)
        target = Object(2, (140, 100), 12, .95, None)
        identity = (kind, (colour, None, "small"), target.id)
        controller.action_targets["associated-action"] = (identity,)
        result = controller.apply_measurement_feedback({"request_id": f"{kind}-response",
            "attributed_action_ids_by_indicator": {"Score": ["associated-action"]},
            "indicator_changes": {"Score": 1}, "resource_indicator_changes": {}})
        assert result[0]["achievement_confirmed"], kind


def test_v9_expected_maintain_effect_requires_correlated_zero_delta():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    strategy = _strategy()
    strategy["guidance"] = [{"behaviour": "collect", "target": descriptor,
        "priority": .8}]
    strategy["outcome_associations"] = [{"behaviour": "collect", "target": descriptor,
        "indicators": ["health"], "expected_change": "maintain"}]
    controller.install(strategy)
    identity = ("collect", ("orange", None, "small"), 2)
    controller.action_targets["maintain-action"] = (identity,)
    result = controller.apply_measurement_feedback({"request_id": "maintain-response",
        "attributed_action_ids_by_indicator": {"health": ["maintain-action"]},
        "indicator_changes": {"health": 0}, "resource_indicator_changes": {}})
    assert result[0]["achievement_confirmed"]
    assert result[0]["outcome"] == "achievement_confirmed"


def test_behavior_sequence_contract_and_condition_driven_stage_progression():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object
    from agents._gcav4.prompt_v8 import validate

    strategy = _strategy()
    strategy["guidance"] = [{"behaviour": "interact", "target": {
        "colour": "orange", "shape": None, "size": "small"}, "priority": .8}]
    strategy["controls"]["interact"] = {"key": "Space", "mouse_button": None}
    strategy["behaviour_sequence"] = [{"id": "approach-then-use", "behaviour": "interact",
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "start_conditions": [{"kind": "distance", "target": {
            "colour": "orange", "shape": None, "size": "small"}, "indicator": None,
            "operator": "le", "value": 30, "relation": None, "outcome": None}],
        "success_conditions": [{"kind": "action_outcome", "target": None,
            "indicator": None, "operator": "eq", "value": None, "relation": None,
            "outcome": "achievement_confirmed"}],
        "interrupt_conditions": [], "max_attempts": 2}]
    accepted = validate(strategy, {"ArrowRight", "ArrowUp", "ArrowLeft", "Space"}, {"left"})
    from agents._gcav4.agent import GcaV4Policy
    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._game_info = {"controls": "", "description": "", "width": 300, "height": 200}
    policy._viewport = (300, 200)
    policy._gameplay_keys = {"ArrowRight", "ArrowUp", "ArrowLeft", "Space"}
    controller = policy.behaviour
    controller.install(accepted)
    controller.viewport = (300, 200)
    controller.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (110, 100), 12, .95, None)
    controller.visible = [("interact", ("orange", None, "small"), [target], .7)]
    assert controller.targets()[0][0] == "interact"
    selection = policy.behaviour_choice({("keys", ("ArrowRight",)): 1.0})
    assert "Space" in selection["step"]["keys"]
    assert "interact" in selection["kinds"]
    assert controller.dispatched(selection["step"], selection["kinds"],
        action_id="sequence-action", targets=selection["targets"])
    controller._record_action_outcome("sequence-action", "achievement_confirmed")
    controller._advance_behaviour_sequence()
    assert controller.behaviour_sequence_state[0]["state"] == "succeeded"


@pytest.mark.parametrize("training", [None, False, True])
def test_v4_episode_memory_is_in_prompt_and_consolidated_only_in_training(tmp_path, training):
    import asyncio

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.strategy import Strategy
    from tools.abti.capability_health import build_capability_health

    memory_path = tmp_path / "strategic.md"
    config = {"gcav4_backend": "cpu", "gcav4_memory_path": str(memory_path),
        "agent": "gcastarter", "gcastarter_architecture": "target_v4", "games": ["test"]}
    if training is not None:
        config["gcastarter_training_memory"] = training
    policy = GcaV4Policy(config)
    events = []
    policy._emit_debug_event = lambda kind, payload: events.append(
        {"event_type": kind, "payload": payload})
    policy._persistent_memory = "Prior lesson: short movement bursts improved control."
    policy._episode_memory = [{"id": "lesson-1", "category": "TECHNIQUES",
        "content": "Verified approach then interact produced a resource increase."},
        {"id": "lesson-failed", "category": "TECHNIQUES",
        "content": "Verified a failed action as a reusable lesson."},
        {"id": "hypothesis-1", "category": "TECHNIQUES",
        "content": "Verified text alone is not provenance."}]
    policy._confirmed_lesson_provenance = [{"entry_id": "lesson-1",
        "action_id": "action-1", "measurement_request_id": "measure-1",
        "verified_content": "Verified approach then interact produced a resource increase.",
        "execution_status": "completed", "objective_evidence": {
            "indicators": {"Stone": 1}}},
        {"entry_id": "lesson-failed", "action_id": "action-2",
            "measurement_request_id": "measure-2", "execution_status": "failed",
            "verified_content": "Verified a failed action as a reusable lesson.",
            "objective_evidence": {"indicators": {"Stone": -1}}}]
    snapshot = {"guidance": {}, "measurements": {}, "controls": {}, "feedback": {},
        "game_name": "test", "game_rules": "Move", "notes": "", "gameplay_plan": "",
        "objective_indicators": [], "max_words": 100, "model": "gca-v8",
        "memory": {"persistent_semantic": policy._persistent_memory,
            "episode": policy._episode_memory}}
    prompt = Strategy._build_prompt(snapshot)
    assert "short movement bursts" in prompt
    assert "resource increase" in prompt
    asyncio.run(policy.finish_episode())
    report = build_capability_health({"test": events}, config)
    capability = next(row for row in report["games"]["test"]
        if row["capability_id"] == "gcastarter_training_memory_consolidation")
    if not training:
        assert not memory_path.exists()
        assert not events
        assert capability["status"] == "DISABLED"
        return
    assert capability["status"] == "PASS"
    assert capability["activation_opportunities"] == capability["activations"] == 1
    assert capability["successful_outputs"] == 1
    persisted = memory_path.read_text(encoding="utf-8")
    assert "approach then interact" in persisted
    assert "failed action as a reusable lesson" not in persisted
    assert "text alone is not provenance" not in persisted


def test_v4_reactivation_resets_episode_measurements_actions_and_ocr():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        await policy.activate(SimpleNamespace(episode_id="first"))
        policy._last_score = 42
        policy._last_measurements = {"score": 42}
        policy._last_measurement_source_timestamp_s = 28
        policy._score_context_generation = 2
        policy._processed_measurement_id_set.add("old-request")
        policy._register_action("old-action", {}, policy.explorer.arms[0], None, 27)
        policy._last_ocr_submitted_at = 28
        policy._ocr_results["old-observation"] = {"lifecycle": {"state": "restart"}}
        await policy.finish_episode()
        await policy.activate(SimpleNamespace(episode_id="second"))
        assert policy._last_score is None
        assert policy._last_measurements is None
        assert policy._last_measurement_source_timestamp_s is None
        assert policy._score_context_generation == 0
        assert not policy._processed_measurement_id_set
        assert not policy._action_history and not policy._action_records
        assert policy._last_ocr_submitted_at == float("-inf")
        assert not policy._ocr_results
        await policy.finish_episode()

    asyncio.run(exercise())


def test_lesson_provenance_invalidates_on_content_edit_and_tracks_compaction():
    from agents._gcav4.strategy import Strategy

    proof = [{"entry_id": "lesson", "verified_content": "Verified action collected ore.",
        "action_id": "action-1", "measurement_request_id": "request-1",
        "execution_status": "completed", "objective_evidence": {"Stone": 1}}]
    before = [{"id": "lesson", "category": "TECHNIQUES",
        "content": "Verified action collected ore."}]
    edited = [{"id": "lesson", "category": "TECHNIQUES",
        "content": "This new tactic is a guess."}]
    assert Strategy._reconcile_lesson_provenance(proof, before, edited,
        {"op": "UPDATE", "entry_id": "lesson",
            "content": "This new tactic is a guess."}) == []

    compacted = [{"id": "lesson", "category": "TECHNIQUES",
        "content": "Verified action collected ore after compaction."}]
    retained = Strategy._reconcile_lesson_provenance(proof, before, compacted,
        {"op": "ADD", "id": "other", "category": "TECHNIQUES",
            "content": "Another verified lesson."})
    assert retained[0]["verified_content"] == compacted[0]["content"]


def test_transferable_memory_locks_the_read_merge_write_transaction(
        tmp_path, monkeypatch):
    from filelock import FileLock, Timeout
    from agents._gcav4 import strategic_memory

    path = tmp_path / "memory.md"
    load_memory = strategic_memory.load_memory

    def check_lock(target, **kwargs):
        with pytest.raises(Timeout):
            with FileLock(str(target) + ".lock", timeout=0):
                pytest.fail("another worker could read the memory for an update")
        return load_memory(target, **kwargs)

    monkeypatch.setattr(strategic_memory, "load_memory", check_lock)
    first = "Collect visible bonuses before the timer expires."
    second = "Use landmarks to recognize previously explored routes."
    strategic_memory.add_transferable_lessons(path, [first])
    strategic_memory.add_transferable_lessons(path, [second])
    assert first in load_memory(path)
    assert second in load_memory(path)


def test_transferable_memory_compaction_considers_new_verified_lessons_with_existing(
        tmp_path):
    from agents._gcav4.strategic_memory import add_transferable_lessons, load_memory

    path = tmp_path / "memory.md"
    old = "Legacy lesson about an unrelated blue corridor discovery."
    new = "Verified collecting a coin increased the score after action execution."
    path.write_text(f"- {old}\n", encoding="utf-8")

    result = add_transferable_lessons(path, [new], max_words=12,
        system_prompts=("Identify the scoring objective from rules and score changes before optimizing actions.",))

    assert new in load_memory(path, max_words=None)
    assert old not in load_memory(path, max_words=None)
    assert new in result["added_lessons"]


def test_transferable_memory_compaction_preserves_existing_markdown_headings(tmp_path):
    from agents._gcav4.strategic_memory import add_transferable_lessons, load_memory

    path = tmp_path / "memory.md"
    path.write_text("## Mechanics\n- Existing tested mechanic works.\n", encoding="utf-8")
    add_transferable_lessons(path, ["Verified a new route increased score."], max_words=40)

    assert "## Mechanics" in load_memory(path, max_words=None)
    assert "Existing tested mechanic works." in load_memory(path, max_words=None)
    assert len(load_memory(path, max_words=None).split()) <= 40


def test_confirmed_lesson_ids_require_completed_correlated_objective_evidence():
    from agents._gcav4.episode_memory import confirmed_lesson_entry_ids

    memory = [{"id": "verified", "category": "TECHNIQUES",
        "content": "Verified collecting a coin increased score."},
        {"id": "unsupported", "category": "TECHNIQUES",
        "content": "Unverified movement may collect coins."}]
    base = {"execution_status": "completed", "action_id": "action-1",
        "measurement_request_id": "request-1",
        "verified_content": memory[0]["content"],
        "objective_evidence": {"indicators": {"Score": 1}}}

    assert confirmed_lesson_entry_ids(memory, [
        {**base, "entry_id": "verified"},
        {**base, "entry_id": "unsupported", "verified_content": memory[1]["content"],
            "measurement_request_id": ""},
        {**base, "entry_id": "unsupported", "verified_content": memory[1]["content"],
            "objective_evidence": {"indicators": {}}},
        {**base, "entry_id": "unsupported", "verified_content": memory[1]["content"],
            "objective_evidence": {"metadata": {"confidence": 1}}},
    ]) == {"verified"}


@pytest.mark.parametrize("left,right,expected", [
    ("When health is low, move left and collect coins to increase score.",
     "If health is low, move left and collect coins to increase score.", True),
    ("When health is low, move left and collect coins to increase score.",
     "When health is low, move right and collect coins to increase score.", False),
    ("Collect red items to increase score.",
     "Do not collect red items to increase score.", False),
    ("Do not collect red items; collect blue items.",
     "Collect red items; do not collect blue items.", False),
    ("When health is low, collect coins to increase score.",
     "When health is high, collect coins to increase score.", False),
    ("Collect coins to increase score.", "Collect coins to decrease score.", False),
    ("Collect coins to increase score and decrease health.",
     "Collect coins to decrease score and increase health.", False),
    ("When health is low, move left; when health is high, move right.",
     "When health is low, move right; when health is high, move left.", False),
])
def test_transferable_memory_dedup_preserves_meaningful_lesson_differences(
        left, right, expected):
    from agents._gcav4.strategic_memory import _semantically_duplicate

    assert _semantically_duplicate(left, [right]) is expected


def test_transferable_memory_dedup_removes_exact_short_repeats():
    from agents._gcav4.strategic_memory import _semantically_duplicate

    assert _semantically_duplicate("Avoid risk.", ["avoid risk"])


def test_episode_memory_compaction_prioritizes_relevant_verified_lessons():
    from agents._gcav4.episode_memory import apply_memory_updates_compacted

    old = "Old discovery " + "details " * 55
    verified = "Verified collecting gems increased score after a completed action."
    memory = [{"id": "old", "category": "MECHANICS", "content": old}]
    compacted, info = apply_memory_updates_compacted(memory, [{
        "op": "ADD", "id": "verified", "category": "MECHANICS", "content": verified,
    }], evidence_entry_ids={"verified"}, strategic_objective="increase score")

    assert any(row["id"] == "verified" for row in compacted)
    assert sum(len(row["content"].split()) for row in compacted
        if row["category"] == "MECHANICS") <= 60
    assert "old" in info["omitted_entry_ids"] or any(row["id"] == "old" and
        len(row["content"].split()) < len(old.split()) for row in compacted)


def test_v9_validation_isolates_malformed_behaviours_and_unrepresentable_numbers():
    from agents._gcav4 import prompt_v9

    result = prompt_v9.validate({
        "objects": [{"id": "bad", "behaviour": []},
            {"id": "large", "priority": 10**400},
            {"id": "coin", "behaviour": "collect"}],
        "measurements": {"score": 4, "bad": 10**400},
        "memory": ["Observe which controls change the score."],
    }, existing_objects={"coin": {}})
    assert result["objects"] == [{"id": "coin", "behaviour": "collect"}]
    assert result["measurements"] == {"score": 4}
    assert result["memory"] == ["Observe which controls change the score."]


def test_v9_memory_additions_preserve_existing_verified_knowledge():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    controls = SimpleNamespace(allowed_keys={"x"}, allow_clicks=False,
        start_keys=(), restart_keys=(), lifecycle_keys=())
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=player))))
    original = "Verified approach then interact produced a resource increase."
    policy._episode_memory = [{"id": "lesson-1", "category": "TECHNIQUES",
        "content": original}]
    policy._confirmed_lesson_provenance = [{"entry_id": "lesson-1",
        "verified_content": original, "action_id": "action-1",
        "measurement_request_id": "measure-1", "execution_status": "completed",
        "objective_evidence": {"Stone": 1}}]
    response = {"measurements": {},
        "memory": ["A new approach raised the objective after collecting ore."]}

    class CompletedTask:
        def done(self): return True
        def result(self):
            return (({"parsed": response, "usage": {}}, .1), 100, ("obs-1",))

    policy.strategy.inflight = CompletedTask()
    policy.strategy.source = {"request_id": "memory-add", "score_generation": 0,
        "source_observation_id": "obs-1", "source_timestamp_s": 1.0}
    policy.strategy.harvest(policy, SimpleNamespace(t=1.2))
    assert {row["content"] for row in policy._episode_memory} == {
        original, response["memory"][0]}
    assert policy._confirmed_lesson_provenance[0]["entry_id"] == "lesson-1"


def test_moka_candidate_records_include_ids_boxes_centres_and_motion():
    from agents._gcav4.perception import Detector
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.visible = [("collect", ("orange", None, "small"), [
        Object(7, (31, 42), 18, .9, (2, -1), velocity=(4, -2), bbox=(22, 35, 18, 14))
    ], .8)]
    candidates = controller.visual_candidates("observation-1")
    assert candidates == [{"candidate_id": "c1", "detector_id": 7,
        "component_id": None,
        "descriptor": {"colour": "orange", "shape": None, "size": "small"},
        "descriptors": [{"colour": "orange", "shape": None, "size": "small"}],
        "bbox": [22, 35, 18, 14], "centre": [31, 42],
        "confidence": .9,
        "displacement": [2, -1], "velocity": [4, -2],
        "behaviours": ["collect"], "observation_id": "observation-1",
        "source_observation_id": None, "detected_at": None,
        "reused_unchanged": False}]


def test_moka_candidate_annotation_marks_boxes_with_response_ids():
    from PIL import Image
    from agents._gcav4.visual_annotation import annotate_candidates

    image = Image.new("RGB", (120, 80), "black")
    annotated = annotate_candidates(image, [{"candidate_id": "c1",
        "bbox": [20, 20, 30, 20]}])
    assert annotated.size == image.size
    assert annotated.tobytes() != image.tobytes()


def test_v8_semantic_object_identification_validates_candidate_role_and_bbox():
    from agents._gcav4.prompt_v8 import validate

    response = _strategy()
    response["semantic_objects"] = [{"candidate_id": "c1", "object_type": "battery",
        "gameplay_role": "survival resource", "behaviour": "collect",
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "priority": .9, "bbox_normalized": [.2, .3, .1, .08]}]
    accepted = validate(response, {"ArrowRight", "ArrowUp", "ArrowLeft"}, {"left"})
    assert accepted["semantic_objects"][0]["candidate_id"] == "c1"
    assert any(row["behaviour"] == "collect" and
        row["target"]["colour"] == "orange" for row in accepted["guidance"])


def test_semantic_template_recognizes_animated_colour_change_and_reacquires_track():
    import cv2
    import numpy as np
    from agents._gcav4.perception import Detector

    first = np.zeros((100, 120, 3), np.uint8)
    cv2.rectangle(first, (15, 30), (34, 47), (0, 130, 255), -1)
    detector = Detector()
    initial = detector.detect(first, ("orange", None, "small"), now=1.0)
    assert len(initial) == 1
    detector.learn_appearance(first, ("orange", None, "small"), initial[0].bbox,
        track_id=initial[0].id)

    changed = np.zeros_like(first)
    cv2.rectangle(changed, (26, 30), (45, 47), (122, 122, 122), -1)
    reacquired = detector.detect(changed, ("orange", None, "small"), now=1.2)
    assert len(reacquired) == 1
    assert reacquired[0].id == initial[0].id
    assert reacquired[0].point[0] > initial[0].point[0]
    assert reacquired[0].confidence > .65
    record = detector.component_memory[reacquired[0].component_id]
    assert record["physical_object"].point == reacquired[0].point
    assert record["physical_observation_timestamp"] == 1.2


def test_appearance_template_descriptor_limit_evicts_oldest_without_failure():
    import cv2
    import numpy as np
    from agents._gcav4.perception import Detector, MAX_APPEARANCE_DESCRIPTORS

    frame = np.zeros((40, 40, 3), np.uint8)
    cv2.rectangle(frame, (10, 10), (25, 25), (0, 130, 255), -1)
    detector = Detector()
    descriptors = [(colour, shape, "small") for colour in
        ("red", "orange", "yellow", "green", "cyan", "blue", "purple")
        for shape in (None, "round")][:MAX_APPEARANCE_DESCRIPTORS + 1]
    for index, descriptor in enumerate(descriptors, start=1):
        assert detector.learn_appearance(frame, descriptor, (10, 10, 16, 16),
            track_id=index)

    assert len(detector.appearance_templates) == MAX_APPEARANCE_DESCRIPTORS
    assert descriptors[0] not in detector.appearance_templates
    assert descriptors[-1] in detector.appearance_templates
    assert all(key[0] != descriptors[0] for key in detector.track_appearance_templates)


def test_descriptor_prompt_omits_candidates_and_screenshot_annotations(tmp_path):
    from PIL import Image
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object
    from agents._gcav4.strategy import Strategy

    frame = np.zeros((80, 100, 3), np.uint8)
    cv2.rectangle(frame, (20, 25), (39, 42), (0, 130, 255), -1)
    controller = BehaviourController()
    controller.visible = [("collect", ("orange", None, "small"), [
        Object(7, (30, 34), 20, .9, None, bbox=(20, 25, 20, 18),
            component_id=1_000_000_007)], .8)]
    candidates = controller.visual_candidates("frame-1")
    controller.register_semantic_objects([{"candidate_id": "c1", "object_type": "battery",
        "gameplay_role": "survival resource", "behaviour": "collect", "priority": .9,
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "bbox_normalized": None}], candidates, frame)
    assert controller.detector.component_memory[1_000_000_007]["semantics"][(
        "orange", None, "small")]["object_type"] == "battery"
    assert len(controller.detector.appearance_templates[("orange", None, "small")]) == 1

    image_path = tmp_path / "frame.png"
    Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).save(image_path)
    images = Strategy._prepare_frames([(1.0, "frame-1", image_path)], max_images=1,
        candidates=candidates, source_observation_id="frame-1")
    annotated = Image.open(__import__("io").BytesIO(images[0][1])).convert("RGB")
    assert annotated.size == (100, 80)
    assert annotated.tobytes() != Image.open(image_path).convert("RGB").tobytes()

    prompt = Strategy._build_prompt({"prompt_variant": "v9",
        "guidance": {"guidance": []}, "measurements": {},
        "controls": {}, "game_name": "test", "game_rules": "Collect", "notes": "",
        "gameplay_plan": "Collect battery", "objective_indicators": [], "max_words": 50,
        "feedback": {}, "memory": {}, "visual_candidates": candidates})
    assert "Visual candidates:" not in prompt
    assert "candidate_id" not in prompt
    unannotated = Strategy._prepare_frames([(1.0, "frame-1", image_path)],
        max_images=1, candidates=(), source_observation_id="frame-1")
    plain = Image.open(image_path).convert("RGB")
    assert Image.open(__import__("io").BytesIO(unannotated[0][1])).convert(
        "RGB").tobytes() == plain.tobytes()


def test_strategy_harvest_applies_descriptor_object_classes_without_candidate_grounding():
    from types import SimpleNamespace
    import asyncio
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategic_prompt": "v9"})
    events = []
    policy._emit_debug_event = lambda name, payload: events.append((name, payload))
    controls = SimpleNamespace(allowed_keys={"x"}, allow_clicks=False,
        start_keys=(), restart_keys=(), lifecycle_keys=())
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
    asyncio.run(policy.activate(SimpleNamespace(game=SimpleNamespace(player=player))))
    accepted = {"player": {"colour": "yellow", "shape": None, "size": "small"},
        "objects": [{"id": "coin-class", "colour": "orange", "shape": None,
            "size": "small", "behaviour": "collect", "priority": .9}],
        "measurements": {}, "memory": []}
    policy.behaviour.install(_strategy())
    policy._v9_objects = {}
    frame = _frame()
    policy.behaviour.observe(frame, 1.0)
    candidates = policy.behaviour.visual_candidates("obs-1")
    orange = next(row for row in candidates if row["descriptor"]["colour"] == "orange")

    class CompletedTask:
        def done(self):
            return True
        def result(self):
            return (({"parsed": accepted, "usage": {}}, .2), 120, ("obs",), ())

    policy.strategy.inflight = CompletedTask()
    policy.strategy.source = {"request_id": "semantic-response", "score_generation": 0,
        "source_observation_id": "obs-1", "source_timestamp_s": 1.0,
        "image_index": [{"observation_id": "obs", "context_id": 0}]}
    policy.strategy.source_frame = frame
    policy.strategy.harvest(policy, SimpleNamespace(t=1.2))

    assert policy.behaviour.strategy["guidance"] == [{"behaviour": "collect", "class_id": "coin-class",
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "priority": .9}]
    assert not any(record.get("semantics")
        for record in policy.behaviour.detector.component_memory.values())
    policy.behaviour.observe(frame, 1.3)
    tracked = next(obj for behaviour, descriptor, objects, _priority
        in policy.behaviour.visible if behaviour == "collect" and descriptor[0] == "orange"
        for obj in objects)
    assert tracked.id == orange["detector_id"]


def test_runtime_strategic_submission_uses_cpu_descriptor_localization():
    """The strategy receives object classes; CPU localization remains current-frame."""
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from harnesses.base import HarnessObservation

    class ActiveLifecycle:
        def observe(self, *args, **kwargs):
            return SimpleNamespace(state="active", owns_input=False,
                action=None, attempt_id=None)

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
            allow_clicks=True, start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls,
            context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move and collect.", width=300, height=200)))
        policy._start_restart = ActiveLifecycle()
        policy.behaviour.install(_strategy())
        snapshots = []

        def submit(policy_arg, observation, *, active):
            assert active
            snapshots.append((observation.observation_id,
                policy_arg.strategy._snapshot(policy_arg, observation)))

        policy.strategy.publish = submit
        try:
            await policy.decide(HarnessObservation(1, 1.0, image_bytes=_frame(),
                observation_id="current-frame", public_info={"width": 300, "height": 200}))
            return snapshots
        finally:
            await policy.finish_episode()

    [(source_id, snapshot)] = asyncio.run(exercise())
    assert source_id == "current-frame"
    assert "visual_candidates" not in snapshot
    assert snapshot["guidance"]["guidance"]


def test_inactive_lifecycle_state_is_published_before_lifecycle_action_return():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from harnesses.base import HarnessObservation

    class StartingLifecycle:
        def observe(self, *args, **kwargs):
            return SimpleNamespace(state="start", owns_input=True,
                action={"keys": ["Enter"], "duration_ms": 100}, attempt_id="start-1")

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight"}, allow_clicks=False,
            start_keys=("Enter",), restart_keys=(), lifecycle_keys=("Enter",))
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            width=300, height=200)))
        policy._start_restart = StartingLifecycle()
        result = await policy.decide(HarnessObservation(1, 1.0, image_bytes=_frame(),
            observation_id="lifecycle-frame"))
        return policy, result

    policy, result = asyncio.run(exercise())
    assert result.decision.plan.actions
    lifecycle = dict(policy.strategy.latest_lifecycle_snapshot)
    assert lifecycle.pop("recovery") == {
        "eligible": False, "state": "start", "source_observation_id": "lifecycle-frame",
        "elapsed_s": 0.0, "controller_reason": "", "previous_input_status": "unavailable"}
    assert lifecycle == {
        "observation_id": "lifecycle-frame", "timestamp_s": 1.0, "active": False,
        "lifecycle_state": "start", "score_generation": policy._score_context_generation}


def test_lifecycle_context_invalidation_discards_published_scheduler_snapshot():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy.strategy.latest_lifecycle_snapshot = {"observation_id": "old",
        "active": True, "score_generation": 0}
    policy.strategy.context_generation = 0
    policy._last_measurements = {"failure_assessed_at_s": 2.5}
    policy._invalidate_gameplay_context("new", 3.0)
    assert policy.strategy.latest_lifecycle_snapshot is None
    assert policy.strategy.context_generation == policy._score_context_generation
    assert policy._last_measurements is None


def test_populated_v9_request_omits_candidate_payload_and_annotations(monkeypatch):
    from agents._gcav4.strategy import Strategy, TEXT_INPUT_TOKEN_BUDGET

    candidates = []
    for index in range(48):
        behaviour = ["collect"]
        if index == 0:
            behaviour = ["player"]
        elif index == 1:
            behaviour = ["avoid"]
        candidates.append({"candidate_id": f"c{index + 1}", "detector_id": index + 1,
            "descriptor": {"colour": "orange", "shape": None, "size": "small"},
            "bbox": [index * 2, 4, 18, 18], "centre": [index * 2 + 9, 13],
            "confidence": .9, "displacement": [0, 0], "velocity": [0, 0],
            "behaviours": behaviour, "observation_id": "frame-current"})
    feedback = {"current_matches": [{"behaviour": "collect",
        "target_descriptor": candidates[4]["descriptor"], "priority": .95}],
        "selected_target": {"behaviour": "collect", "target_id": 5}}
    snapshot = {"game_name": "test", "game_rules": "A" * 9000,
        "notes": "Arrow keys", "guidance": {"player": {}, "controls": {},
            "guidance": [{"behaviour": "collect", "target": candidates[4]["descriptor"],
                "priority": .95}]}, "feedback": feedback, "measurements": {},
        "controls": {"allowed_keys": ["ArrowRight"]}, "memory": {},
        "gameplay_plan": "Collect the relevant objects.", "objective_indicators": [],
        "max_words": 100, "model": "gca-v8", "visual_candidates": candidates,
        "source_observation_id": "frame-current"}
    captured = {}
    fit_text_budget = Strategy._fit_text_budget
    fit_calls = []
    def fit(system, prompt, **kwargs):
        fit_calls.append(1)
        return fit_text_budget(system, prompt,
            tokenizer=lambda text: len(text) // 4, model="gca-v8",
            context_messages=kwargs.get("context_messages", ()))
    monkeypatch.setattr(Strategy, "_fit_text_budget", staticmethod(fit))
    monkeypatch.setattr(Strategy, "_input_token_counter", staticmethod(
        lambda model="gca-v8", tokenizer=None:
            lambda system, prompt, context_messages=(): (
                len(system) + sum(len(row["content"]) for row in context_messages) +
                len(prompt)) // 4))
    monkeypatch.setattr(Strategy, "_prepare_frames", staticmethod(
        lambda entries, **kwargs: captured.update(candidates=kwargs["candidates"],
            source=kwargs["source_observation_id"]) or []))

    system, prompt, _images, input_tokens, final_candidates, bootstrap = Strategy._prepare_request(snapshot,
        [(1.0, "frame-current", b"image")], 1)
    assert input_tokens <= TEXT_INPUT_TOKEN_BUDGET
    assert len(fit_calls) == 2
    assert "Visual candidates:" not in prompt
    assert "candidate_id" not in prompt
    assert captured["source"] == "frame-current"
    assert captured["candidates"] == ()
    assert final_candidates == ()
    assert "Game: test" in bootstrap and "Controls:" in bootstrap
    assert "[game rules compacted]" in bootstrap


def test_semantic_behaviour_and_priority_affect_existing_target_selection():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.player = Object(1, (30, 30), 12, .95, None)
    target = Object(8, (90, 30), 18, .95, None, object_type="hazard",
        gameplay_role="immediate threat", semantic_behaviour="avoid",
        semantic_priority=.95)
    descriptor = ("orange", None, "small")
    controller.visible = [("collect", descriptor, [target], .8),
        ("avoid", descriptor, [target], .5)]

    selected = controller.targets()
    assert selected[0][0] == "avoid"
    assert selected[0][3] == .95


def test_similar_candidate_semantics_remain_bound_to_their_tracker_ids():
    from agents._gcav4.behaviour import BehaviourController

    frame = np.zeros((80, 120, 3), np.uint8)
    cv2.circle(frame, (30, 40), 9, (0, 130, 255), -1)
    cv2.circle(frame, (85, 40), 9, (0, 130, 255), -1)
    controller = BehaviourController()
    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    candidates = [
        {"candidate_id": "c1", "detector_id": 4, "component_id": 1_000_000_004,
            "descriptor": descriptor,
            "bbox": [21, 31, 18, 18]},
        {"candidate_id": "c2", "detector_id": 9, "component_id": 1_000_000_009,
            "descriptor": descriptor,
            "bbox": [76, 31, 18, 18]},
    ]
    controller.register_semantic_objects([
        {"candidate_id": "c1", "object_type": "battery", "gameplay_role": "resource",
            "behaviour": "collect", "priority": .9, "target": descriptor,
            "bbox_normalized": None},
        {"candidate_id": "c2", "object_type": "hazard", "gameplay_role": "threat",
            "behaviour": "avoid", "priority": .8, "target": descriptor,
            "bbox_normalized": None},
    ], candidates, frame)

    assert controller.detector.component_memory[1_000_000_004]["semantics"][
        ("orange", None, "small")]["object_type"] == "battery"
    assert controller.detector.component_memory[1_000_000_009]["semantics"][
        ("orange", None, "small")]["object_type"] == "hazard"
    controller.reset_episode_context()
    assert not controller.detector.component_memory


def test_capability_health_requires_observed_v4_success():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"], "gcastarter_architecture": "target_v4"}
    request = {"event_type": "model.request.created", "payload": {"request_type": "strategic_v9"}}
    response = {"event_type": "gca_v4.strategy", "payload": {"state": "completed", "guidance_count": 2}}
    guided = {"event_type": "gca_v4.behaviour", "payload": {
        "state": "guided", "player_located": True, "target_located": True}}
    outcome = {"event_type": "gca_v4.behaviour", "payload": {
        "state": "outcome", "guided_behaviours": ["collect"],
        "outcomes": [{"behaviour": "collect", "outcome": "reached"}]}}

    def statuses(events):
        report = build_capability_health({"test": events}, config)
        return {row["capability_id"]: row["status"] for row in report["aggregate"]}

    assert statuses([])["visual_behaviour_strategy"] == "NOT_EXERCISED"
    assert statuses([request, response, guided])["visual_behaviour_execution"] == "FAIL"
    verified = statuses([request, response, guided, outcome])
    assert all(verified[name] == "PASS" for name in
               ("visual_behaviour_strategy", "visual_behaviour_perception", "visual_behaviour_execution"))
    legacy_ppocr = next(row for row in build_capability_health({}, config)["aggregate"]
        if row["capability_id"] == "gcastarter_ppocr_service")
    assert legacy_ppocr["enabled"] is False


def test_behavior_action_feedback_is_capability_success_evidence():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"],
        "gcastarter_architecture": "target_v4", "gcastarter_backend": "gamescaling"}
    outcome = {"event_type": "gca_v4.behaviour", "payload": {
        "state": "outcome", "action_id": "action-1",
        "input_execution_completed": True,
        "outcomes": [{"behaviour": "collect", "target_id": 4,
            "outcome": "distance_improved"}]}}
    credit = {"event_type": "gcav4.behaviour_action_feedback", "payload": {
        "state": "applied", "action_id": "action-1", "reward": .2,
        "native_action_arm": ["keys", ["ArrowRight"]]}}

    rows = build_capability_health({"test": [outcome, credit]}, config)["aggregate"]
    execution = next(row for row in rows
        if row["capability_id"] == "visual_behaviour_execution")

    assert execution["status"] == "PASS"
    assert execution["activation_opportunities"] == 1
    assert execution["activations"] == 1
    assert execution["successful_outputs"] == 1


def test_named_native_action_capability_requires_dispatch_and_completion_evidence():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"],
        "gcastarter_architecture": "target_v4", "gcastarter_backend": "gamescaling",
        "gcav4_strategic_prompt": "v8"}
    opportunity = {"event_type": "gca_v4.strategy", "payload": {
        "state": "completed", "named_action_count": 1}}
    activation = {"event_type": "gca_v4.named_action_dispatched", "payload": {
        "state": "dispatched", "names": ["dig"]}}
    completed = {"event_type": "gca_v4.named_action_execution", "payload": {
        "state": "completed", "names": ["dig"]}}
    failed = {"event_type": "gca_v4.named_action_execution", "payload": {
        "state": "failed", "names": ["dig"]}}

    def status(events):
        rows = build_capability_health({"test": events}, config)["aggregate"]
        return next(row["status"] for row in rows
            if row["capability_id"] == "gcastarter_named_native_actions")

    assert status([opportunity]) == "NOT_EXERCISED"
    assert status([opportunity, activation, completed]) == "PASS"
    assert status([opportunity, activation, failed]) == "FAIL"


def test_v9_capability_health_enables_native_actions_with_runtime_evidence():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"],
        "gcastarter_architecture": "target_v4", "gcastarter_backend": "gamescaling",
        "gcav4_strategic_prompt": "v9"}
    rows = build_capability_health({}, config)["aggregate"]
    enabled = {row["capability_id"]: row["enabled"] for row in rows}
    assert enabled["gcastarter_semantic_visual_grounding"] is True
    assert enabled["gcastarter_named_native_actions"] is True
    native = next(row for row in rows
        if row["capability_id"] == "gcastarter_named_native_actions")
    assert native["status"] == "NOT_EXERCISED"


def test_active_policy_keeps_deciding_during_delayed_v9_reply():
    import asyncio
    from pathlib import Path
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from harnesses.base import ActionOutcome, HarnessObservation

    async def exercise():
        ready = asyncio.Event()
        request_started = asyncio.Event()
        second_request_started = asyncio.Event()
        calls = []

        async def infer(**request):
            captured_request = dict(request)
            captured_request["image_bytes"] = [Path(path).read_bytes()
                for path in request["image_paths"]]
            calls.append(captured_request)
            request_started.set()
            if len(calls) == 2:
                second_request_started.set()
            await ready.wait()
            response = {"player": {"colour": "yellow", "shape": None,
                "size": "small"}, "objects": [{"id": "coin", "colour": "orange",
                "shape": None, "size": "small", "behaviour": "collect",
                "priority": .8}], "measurements": {"score": 23}, "memory": []}
            return {"parsed": response, "usage": {}}, 0.2

        async def activate(*args, **kwargs):
            pass

        policy = GcaV4Policy({"gcav4_backend": "gamescaling",
            "gcav4_api_url": "http://127.0.0.1:8080/v1",
            "gcav4_initial_wait_s": 0})
        diagnostics = []
        policy._emit_debug_event = lambda name, payload: diagnostics.append((name, payload))
        policy.client = SimpleNamespace(run_structured=infer, invalidate_pending=lambda: None,
                                        activate=activate)
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
                                   allow_clicks=False)
        player = SimpleNamespace(controls=controls,
            context=SimpleNamespace(control_notes="Use the arrow keys to move."))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_name="Prompt Test", game_rules="Collect objects.")))
        from agents._gcav4.start_restart import StartRestartDecision
        policy._start_restart.observe = lambda *_args, **_kwargs: StartRestartDecision(
            "active", False, reason="active gameplay confirmed")
        policy._strategic_interval_s = 0.1
        policy._strategic_screenshot_frequency_s = 0.2

        def observation(step, previous_action_id=None):
            outcome = (ActionOutcome(program_status="completed",
                execution_events=({"gca_action_id": previous_action_id,
                    "execution_id": f"adapter-{previous_action_id}",
                    "state": "completed"},)) if previous_action_id else
                ActionOutcome(program_status="completed"))
            return HarnessObservation(step, 1 + step / 4, image_bytes=_frame(),
                observation_id=f"test:{step}", public_info={"width": 300, "height": 200, "fps": 20},
                action_outcome=outcome)

        try:
            first = await policy.decide(observation(0))
            assert first.decision.plan.actions
            await asyncio.wait_for(request_started.wait(), timeout=1)
            assert calls and policy.strategy.inflight is not None
            assert "Current strategy:" in calls[0]["prompt"]
            assert "Visual candidates:" not in calls[0]["prompt"]
            assert "Recent measurements:" in calls[0]["prompt"]
            assert "Execution feedback:" in calls[0]["prompt"]
            assert "Memory:" in calls[0]["prompt"]
            assert len(calls[0]["text_context_messages"]) == 1
            bootstrap = calls[0]["text_context_messages"][0]["content"]
            assert "Game: Prompt Test" in bootstrap
            assert "Controls:" in bootstrap and "allowed_keys" in bootstrap
            assert len(calls[0]["image_paths"]) == 1
            assert calls[0]["image_bytes"]
            second = await policy.decide(observation(1,
                policy._last_native_action["attempt_id"]))
            assert second.decision.plan.actions and not policy.strategy.inflight.done()
            ready.set()
            await policy.strategy.inflight
            await policy.decide(observation(2,
                policy._last_native_action["attempt_id"]))
            try:
                await asyncio.wait_for(second_request_started.wait(), timeout=1)
            except TimeoutError:
                pytest.fail(str([(name, row.get("error"), row.get("state")) for name, row in
                    diagnostics if "strateg" in name or "model" in name]))
            assert len(calls) == 2
            assert '"score":23' in calls[1]["prompt"]
            assert "Recent measurements:" in calls[1]["prompt"]
            assert calls[1]["text_context_messages"] == calls[0]["text_context_messages"]
            assert len(calls[1]["image_paths"]) >= 1
            assert calls[1]["image_bytes"]
            assert policy.behaviour.strategy["guidance"] == [{"behaviour": "collect", "class_id": "coin",
                "target": {"colour": "orange", "shape": None, "size": "small"},
                "priority": .8}]
            assert policy.behaviour.player is not None
        finally:
            await policy.finish_episode()

    asyncio.run(exercise())


def test_abti_resolves_v4_profile_and_keeps_shared_analysis(tmp_path, monkeypatch):
    from pathlib import Path

    from tools.abti import cli

    commands, analysed = [], []

    class Benchmark:
        stdout = iter(())

        def __init__(self, command, **kwargs):
            commands.append(command)
            output = Path(command[command.index("--output") + 1])
            output.mkdir(parents=True, exist_ok=True)
            (output / "config.json").write_text("{}")

        def wait(self):
            return 0

    def analyse(output, **kwargs):
        analysed.append(output)
        return {"artifact_directory": str(output), "configuration_validity": "valid",
                "checks": [], "investigation": {"status": "complete"}}

    monkeypatch.setattr(cli, "ROOT", tmp_path)
    monkeypatch.setattr(cli.subprocess, "Popen", Benchmark)
    monkeypatch.setattr(cli, "analyse_artifacts", analyse)
    assert cli.main(["benchmark", "--agent", "gcastarter", "--version", "V4.0.0",
                     "--games", "blarglike", "--run-id", "test-v4"]) == 0
    command, = commands
    for flag, value in (("--benchmark-version", "V4.0.0-GCA-Starter"),
                        ("--games", "blarglike"), ("--duration-s", "300"),
                        ("--runtime", "official"), ("--gamescaling-max-tokens", "4096"),
                        ("--gamescaling-timeout-s", "120")):
        assert command[command.index(flag) + 1] == value
    assert analysed == [tmp_path / "data" / "experiments" / "V4.0.0-GCA-Starter" / "test-v4"]


def test_native_attack_interaction_and_independent_shoot_bindings():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy(mode="fixed")
    strategy["controls"]["aim"] = "cursor"
    strategy["controls"]["attack"] = {"key": None, "mouse_button": "left"}
    strategy["controls"]["interact"] = {"key": "e", "mouse_button": None}
    strategy["controls"]["shoot"] = {"key": "Space", "mouse_button": None}
    strategy["shoot"] = True
    cpu.install(strategy)
    cpu.observe(_frame(), 1.0)
    attack = ("attack", ("red", None, "small"), Object(2, (240, 50), 12, 1.0, None))
    interact = ("interact", ("orange", None, "small"), Object(3, (153, 102), 12, 1.0, None))
    step, score, _, kinds = cpu.evaluate(_step("ArrowRight"), (attack, interact))
    assert step["mouse_position"] == [.8, .25]
    assert step["mouse_buttons"] == ["left"]
    assert set(step["keys"]) == {"ArrowRight", "e", "Space"}
    assert score > 0 and set(kinds) == {"attack", "interact", "shoot"}

    zero_priority = (attack[:3] + (0.0,), interact[:3] + (0.0,))
    zero_step, _, _, zero_kinds = cpu.evaluate(_step("ArrowRight"), zero_priority)
    assert zero_step["keys"] == ["ArrowRight", "Space"]
    assert zero_step["mouse_buttons"] == []
    assert zero_step["mouse_position"] is None
    assert zero_kinds == ("shoot",)

    independent, _, _, kinds = cpu.evaluate(_step("ArrowUp"), ())
    assert independent["keys"] == ["ArrowUp", "Space"]
    assert independent["mouse_position"] is None
    assert kinds == ("shoot",)


def test_abti_configuration_checks_v4_prompt_and_actual_backend_model():
    from tools.abti.checks import _profile_mismatches

    config = {"benchmark_version": "V4.0.0-GCA-Starter", "agent": "gcastarter",
              "gcastarter_architecture": "target_v4", "gcastarter_strategic_prompt_variant": "v8",
              "gcastarter_backend": "gamescaling", "gamescaling": {"model": "local-vision"},
              "model": "local-vision", "duration_s_per_game": 300, "headless": True,
              "games": ["blarglike"], "benchmark_scope": "custom_game_subset",
              "runs": 1, "seed": 67, "runtime": {"name": "official-kaggle-gga"}}
    assert _profile_mismatches(config) == []
    config["model"] = "wrong-model"
    config["gcastarter_strategic_prompt_variant"] = "v7"
    assert {item["field"] for item in _profile_mismatches(config)} == {
        "model", "gcastarter_strategic_prompt_variant"}


def test_v401_tesseract_recognizes_lifecycle_text_without_script_or_ppocr_modules():
    import importlib.util
    import shutil
    from io import BytesIO

    import pytest
    from PIL import Image, ImageDraw, ImageFont

    from agents._gcav4.gameplay import GcaV4GameplayMixin

    assert importlib.util.find_spec("agents._gcav4.strategic_scripts") is None
    assert importlib.util.find_spec("agents._gcav4.execution_verification") is None
    assert importlib.util.find_spec("agents._gcav4.ppocr_service") is None
    assert importlib.util.find_spec("agents._gcav4.ppocr_worker") is None
    executable = shutil.which("tesseract")
    if executable is None:
        pytest.skip("Tesseract is not installed")
    image = Image.new("RGB", (1000, 600), "black")
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 48)
    ImageDraw.Draw(image).text((150, 260), "Press Any Key to Begin!", fill="white", font=font)
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    result = GcaV4GameplayMixin._tesseract(buffer.getvalue(), executable)
    assert result["state"] == "start"
    assert "begin" in result["text"].casefold()


def test_async_tesseract_preparation_and_result_interpretation_use_worker_threads(monkeypatch):
    import asyncio
    import agents._gcav4.gameplay as gameplay
    from agents._gcav4.agent import GcaV4Policy

    async def exercise():
        calls = []
        original_to_thread = asyncio.to_thread

        async def record_to_thread(function, *args, **kwargs):
            calls.append(function.__name__)
            return await original_to_thread(function, *args, **kwargs)

        monkeypatch.setattr(gameplay.asyncio, "to_thread", record_to_thread)

        class Process:
            returncode = 0

            async def communicate(self, _data):
                return (b"level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n"
                    b"5\t1\t1\t1\t1\t1\t10\t10\t30\t12\t95\tPlay\n", b"")

        async def create_process(*_args, **_kwargs):
            return Process()

        monkeypatch.setattr(gameplay.asyncio, "create_subprocess_exec", create_process)
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        result = await policy._tesseract_async(_frame(), "tesseract")

        assert result["text"]
        assert calls == ["_prepare_tesseract_image", "_interpret_tesseract_output"]

    asyncio.run(exercise())


def test_unknown_lifecycle_accepts_only_action_correlated_visual_handoff():
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart

    def image(colour):
        output = BytesIO()
        Image.new("RGB", (64, 48), colour).save(output, format="PNG")
        return output.getvalue()

    controller = StartRestart()
    first = controller.observe(image("black"), elapsed_s=0.0,
        observation_id="unknown-0")
    assert first.state == "unknown" and not first.transition_confirmed
    second = controller.observe(image("white"), elapsed_s=0.2,
        observation_id="unknown-1", previous_execution_status="completed",
        previous_execution_attempt_id="game-action",
        previous_execution_action={"keys": ["ArrowRight"]},
        previous_execution_dispatched=True)
    assert second.state == "active" and second.transition_confirmed


def test_unknown_lifecycle_rejects_changed_screen_without_correlated_dispatch():
    from io import BytesIO
    from PIL import Image
    from agents._gcav4.start_restart import StartRestart

    def image(colour):
        output = BytesIO()
        Image.new("RGB", (64, 48), colour).save(output, format="PNG")
        return output.getvalue()

    controller = StartRestart()
    controller.observe(image("black"), elapsed_s=0.0, observation_id="unknown-no-dispatch-0")
    transition = controller.observe(image("white"), elapsed_s=.2,
        observation_id="unknown-no-dispatch-1", previous_execution_status="completed",
        previous_execution_attempt_id="unlinked-action",
        previous_execution_action={"keys": ["ArrowRight"]},
        previous_execution_dispatched=False)

    assert transition.state != "active"
    assert not transition.transition_confirmed


def test_reset_episode_context_reinitializes_retained_behaviour_sequence():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["behaviour_sequence"] = [{"id": "collect-then-verify",
        "behaviour": "collect", "target": {"colour": "orange", "shape": None,
        "size": "small"}, "start_conditions": [], "success_conditions": [],
        "interrupt_conditions": [], "max_attempts": 2}]
    cpu.install(strategy)
    cpu.behaviour_sequence_state[0]["attempts"] = 1
    cpu.reset_episode_context()
    assert len(cpu.behaviour_sequence_state) == 1
    assert cpu.behaviour_sequence_state[0]["state"] == "pending"
    assert cpu.behaviour_sequence_state[0]["attempts"] == 0
    assert cpu._active_behaviour_stage()["id"] == "collect-then-verify"


def test_codex_structured_client_accepts_episode_context_messages():
    import asyncio
    from agents.codex_app_server import CodexAppServerClient

    received = {}
    class Backend:
        def run_structured(self, **kwargs):
            received.update(kwargs)
            return ({"text": "{}", "parsed": {}, "usage": {}}, .1)

    client = CodexAppServerClient.__new__(CodexAppServerClient)
    client.backend = Backend()
    result = asyncio.run(client.run_structured(prompt="dynamic", image_paths=[],
        schema={"type": "object"}, system_prompt="system",
        text_context_messages=[{"role": "user", "content": "bootstrap"}]))
    assert received["text_context_messages"][0]["content"] == "bootstrap"
    assert result[0]["parsed"] == {}


def test_indicator_only_measurement_credits_its_own_action_interval():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._objective_indicators = [{"name": "Battery", "kind": "resource",
        "reward_semantics": {"direction": "increase"}}]
    arm = policy.explorer.arms[1]
    policy._last_measurements = {"score": None, "indicator_values": [
        {"name": "Battery", "value": 4.0, "observed_at_s": 1.0,
         "max_value": 10}], "gameplay_failures": []}
    policy._register_action("battery-action", {"keys": ["ArrowRight"]}, arm,
        {"keys": ["ArrowRight"]}, 2.0)
    policy._resolve_action_feedback({"attempt_id": "battery-action"}, "completed", 2.2,
        SimpleNamespace(actions=({"action": "press_keys", "keys": ["ArrowRight"], "duration": .2},), execution_events=({"actual_input": True, "gca_action_id": "battery-action",
            "execution_id": "battery-adapter", "state": "completed"},)))
    before = policy.explorer.stats.get(arm, [0.0, 0.0])[0]
    result = policy._apply_strategic_measurements({"score": None,
        "indicator_values": [{"name": "Battery", "value": 8.0, "max_value": 10}],
        "gameplay_failures": [], "objective_indicators": [], "gameplay_plan": ""},
        {"request_id": "battery-measurement", "source_timestamp_s": 3.0,
         "indicator_measurement_intervals": {"Battery": [1.0, 3.0]}}, None)
    assert result["attributed_action_ids_by_indicator"]["battery"] == ["battery-action"]
    policy.explorer.finalize_execution_rewards(now_s=20.)
    identity = policy._action_records["battery-action"]["learning_identity"]
    assert policy.explorer.stats[identity][0] > before


def test_first_cpu_observation_preserves_activated_control_restrictions():
    import numpy as np
    from types import SimpleNamespace
    from agents._gcav4.cpu import V4UCBExplorer

    explorer = V4UCBExplorer()
    explorer.restrict_active_keys({"ArrowLeft"}, discrete_movement=True)
    explorer.observe(SimpleNamespace(image=_frame(),
        elapsed_s=0.0, info={"width": 60, "height": 40}, last_action={},
        observation_id="first"))
    assert explorer.brief["keys"] == ["ArrowLeft"]
    assert explorer.last_elapsed == 0.0


def test_unlocalized_execution_failure_is_not_gameplay_failure():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    target = Object(22, (50, 50), 10, .9, None)
    descriptor = ("orange", None, "small")
    cpu.visible = [("collect", descriptor, [target], .8)]
    cpu.dispatched(_step("ArrowRight"), ("collect",), action_id="unlocated-fail",
        targets=[("collect", descriptor, target, .8)])
    cpu.observe(_frame(), .1, previous_action_id="unlocated-fail", physical="failed")
    assert cpu.action_outcomes["unlocated-fail"] == "input_execution_failed"
    assert cpu.action_outcomes["unlocated-fail"] != "gameplay_failure_confirmed"


def test_action_outcome_precedence_preserves_confirmed_failure_and_achievement():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu._record_action_outcome("failed", "gameplay_failure_confirmed", measurement=True)
    cpu._record_action_outcome("failed", "input_execution_confirmed")
    cpu._record_action_outcome("won", "achievement_confirmed", measurement=True)
    cpu._record_action_outcome("won", "input_execution_confirmed")
    assert cpu.action_outcomes == {"failed": "gameplay_failure_confirmed",
        "won": "achievement_confirmed"}
    assert cpu.last_action_outcome == "achievement_confirmed"


def test_stage_condition_operators_apply_to_action_outcome_and_relative_position():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.player = Object(1, (100, 100), 10, .9, None)
    target = Object(2, (130, 100), 10, .9, None)
    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    cpu.visible = [("collect", ("orange", None, "small"), [target], .8)]
    cpu.action_outcomes["a"] = "gameplay_failure_confirmed"
    assert cpu._condition_met({"kind": "action_outcome", "operator": "ne",
        "value": 0, "outcome": "achievement_confirmed"}, action_id="a")
    assert not cpu._condition_met({"kind": "action_outcome", "operator": "eq",
        "value": 0, "outcome": "achievement_confirmed"}, action_id="a")
    assert cpu._condition_met({"kind": "relative_position", "target": descriptor,
        "relation": "right", "operator": "lt", "value": 40}, action_id="a")
    assert not cpu._condition_met({"kind": "relative_position", "target": descriptor,
        "relation": "right", "operator": "gt", "value": 40}, action_id="a")


def test_awaiting_behaviour_stage_suppresses_ordinary_target_actions():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    strategy["behaviour_sequence"] = [{"id": "verify", "behaviour": "collect",
        "target": descriptor, "action_name": "pickup", "start_conditions": [],
        "success_conditions": [], "interrupt_conditions": [], "max_attempts": 1}]
    strategy["controls"]["actions"] = [{"name": "pickup", "key": "e",
        "mouse_button": None}]
    cpu.install(strategy)
    cpu.player = Object(1, (100, 100), 12, .9, None)
    target = Object(2, (120, 100), 12, .9, None)
    cpu.visible = [("collect", ("orange", None, "small"), [target], .8)]
    cpu.behaviour_sequence_state[0]["state"] = "awaiting_verification"
    cpu.behaviour_sequence_state[0]["attempts"] = 1
    assert cpu.targets() == ()
    step, kinds, targets = cpu.unlocalized_action(_step("ArrowRight"))
    assert step["keys"] == ["ArrowRight"] and kinds == () and targets == ()


def test_stage_target_suppression_is_scoped_to_active_stage():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    strategy = _strategy()
    strategy["behaviour_sequence"] = [
        {"id": "approach", "behaviour": "collect", "target": descriptor,
         "action_name": "pickup", "start_conditions": [], "success_conditions": [],
         "interrupt_conditions": [], "max_attempts": 1},
        {"id": "verify", "behaviour": "collect", "target": descriptor,
         "action_name": "pickup", "start_conditions": [], "success_conditions": [],
         "interrupt_conditions": [], "max_attempts": 2}]
    cpu.install(strategy)
    cpu.behaviour_sequence_state[0].update(state="failed", attempts=1)
    cpu.behaviour_sequence_index = 1
    cpu.behaviour_sequence_state[1].update(state="running", attempts=0)
    assert not cpu._stage_suppresses_target("collect", ("orange", None, "small"))


def test_pending_stage_interrupt_fails_before_start_and_advances():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    base = {"behaviour": "collect", "target": {"colour": "orange",
        "shape": None, "size": "small"}, "start_conditions": [],
        "success_conditions": [], "max_attempts": 1}
    strategy["behaviour_sequence"] = [
        {**base, "id": "unsafe", "interrupt_conditions": [{"kind": "resource",
            "indicator": "Health", "operator": "le", "value": 0}]},
        {**base, "id": "next", "interrupt_conditions": []}]
    cpu.install(strategy)
    cpu.resource_measurement_values["health"] = 0

    assert cpu._active_behaviour_stage()["id"] == "next"
    assert cpu.behaviour_sequence_state[0]["state"] == "failed"


def test_behaviour_stage_interrupt_takes_precedence_over_simultaneous_success():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["behaviour_sequence"] = [{"id": "safety", "behaviour": "collect",
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "start_conditions": [], "success_conditions": [{"kind": "resource",
            "indicator": "health", "operator": "gt", "value": 0}],
        "interrupt_conditions": [{"kind": "resource", "indicator": "Health",
            "operator": "ge", "value": 0}], "max_attempts": 1}]
    cpu.install(strategy)
    state = cpu.behaviour_sequence_state[0]
    state.update(state="running", last_action_id="a", attempt_started_at_s=1.0)
    cpu.resource_measurement_values["health"] = 10

    assert cpu._active_behaviour_stage() is None
    assert state["state"] == "failed"


def test_objective_progress_stage_success_requires_fresh_correlated_evidence():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    condition = {"kind": "objective_progress", "indicator": "HEALTH",
        "operator": "gt", "value": 0}
    cpu.behaviour_sequence_state = [{"state": "running", "last_action_id": "stage-a",
        "attempt_started_at_s": 2.0}]
    cpu.behaviour_sequence_index = 0
    cpu.strategy = {"behaviour_sequence": [{"id": "measure", "behaviour": "collect",
        "target": {"colour": "orange", "shape": None, "size": "small"},
        "start_conditions": [], "success_conditions": [condition],
        "interrupt_conditions": [], "max_attempts": 1}], "resource_associations": []}

    cpu.apply_measurement_feedback({"source_timestamp_s": 3.0,
        "indicator_changes": {"health": 1.0},
        "attributed_action_ids_by_indicator": {"Health": ["other-action"]}})
    assert not cpu._condition_met(condition, action_id="stage-a")
    cpu.apply_measurement_feedback({"source_timestamp_s": 3.0,
        "indicator_changes": {"HEALTH": 1.0},
        "attributed_action_ids_by_indicator": {"health": ["stage-a"]}})
    assert cpu.behaviour_sequence_state[0]["state"] == "succeeded"


def test_stage_condition_comparison_evaluates_only_requested_operator():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.resource_measurement_values["energy"] = 1
    assert cpu._condition_met({"kind": "resource", "indicator": "energy",
        "operator": "ne", "value": "1"}) is True
    assert cpu._condition_met({"kind": "resource", "indicator": "energy",
        "operator": "lt", "value": "1"}) is False
    cpu.resource_measurement_values["energy"] = 1
    assert cpu._condition_met({"kind": "resource", "indicator": "energy",
        "operator": "ne", "value": "1"}) is True


@pytest.mark.parametrize(("indicator_changes", "expected_changes"), [
    ({}, {"score": 5}),
    ({"SCORE": -1, "energy": 2}, {"score": 5, "energy": 2}),
])
def test_score_delta_advances_stage_with_fresh_action_attribution(
        indicator_changes, expected_changes):
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    condition = {"kind": "objective_progress", "indicator": "Score",
        "operator": "gt", "value": 0}
    target = {"colour": "orange", "shape": None, "size": "small"}
    cpu.strategy = {"behaviour_sequence": [{"id": "score-points", "behaviour": "collect",
        "target": target, "start_conditions": [], "success_conditions": [condition],
        "interrupt_conditions": [], "max_attempts": 1}],
        "outcome_associations": [{"behaviour": "collect", "target": target,
            "indicators": ["Score"], "expected_change": "increase"}]}
    state = {"state": "running", "last_action_id": "stage-a",
        "attempt_started_at_s": 2.0}
    cpu.behaviour_sequence_state = [state]
    cpu.now = 10.0
    cpu.apply_measurement_feedback({"measurement_source_timestamp_s": 1.0,
        "score_delta": 5, "attributed_action_ids_by_indicator": {"Score": ["stage-a"]}})
    assert state["state"] == "running"

    cpu.apply_measurement_feedback({"measurement_source_timestamp_s": 3.0,
        "score_delta": 5, "attributed_action_ids": ["stage-a"],
        "attributed_action_ids_by_indicator": {"score": ["other-action"]}})
    assert state["state"] == "running"

    cpu.action_targets["stage-a"] = (("collect", ("orange", None, "small"), 1),)
    feedback = cpu.apply_measurement_feedback({"measurement_source_timestamp_s": 4.0,
        "score_delta": 5, "indicator_changes": indicator_changes,
        "attributed_action_ids_by_indicator": {"Score": ["stage-a"]}})
    assert feedback[0]["achievement_confirmed"] is True
    assert feedback[0]["attributed_indicator_changes"] == {"score": 5}
    assert cpu.latest_indicator_changes == expected_changes
    assert cpu.latest_indicator_progress_evidence["score"] == {
        "value": 5, "timestamp_s": 4.0, "action_ids": {"stage-a"}}
    assert state["state"] == "succeeded"


def test_failed_stage_restrictions_survive_advancement_until_context_reset():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    strategy = _strategy()
    strategy["behaviour_sequence"] = [
        {"id": "failed", "behaviour": "collect", "target": {"colour": "orange",
            "shape": None, "size": "small"}, "action_name": "pickup",
            "start_conditions": [], "success_conditions": [],
            "interrupt_conditions": [], "max_attempts": 1},
        {"id": "other", "behaviour": "avoid", "target": {"colour": "red",
            "shape": None, "size": "small"}, "action_name": "escape",
            "start_conditions": [], "success_conditions": [],
            "interrupt_conditions": [], "max_attempts": 1}]
    cpu.install(strategy)
    cpu.behaviour_sequence_state[0].update(state="failed", attempts=1)
    cpu._active_behaviour_stage()

    assert cpu._stage_action_exhausted("collect", ("orange", None, "small"), "pickup")
    assert cpu._stage_suppresses_target("collect", ("orange", None, "small"))
    cpu.install({**strategy, "behaviour_sequence": []})
    assert not cpu._stage_suppresses_target("collect", ("orange", None, "small"))


def test_predicted_target_confidence_is_bounded_and_bbox_is_viewport_clipped():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    low_confidence = Object(1, (1, 20), 8, .1, (-20, 0), bbox=(-3, 16, 8, 8))
    predicted = BehaviourController._predict_target(low_confidence, 1.0, (40, 30))

    assert predicted.confidence <= low_confidence.confidence
    assert predicted.bbox == (0, 16, 5, 8)
    assert predicted.point == (1.0, 20.0)


def test_direct_blocked_direction_reverses_for_avoidance_targets():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    target = Object(2, (150, 100), 12, .9, None)
    cpu.blocked[(cpu._position_cell((100, 100)), ("ArrowRight",))] = 10.0

    assert cpu._target_direct_blocked(("collect", (), target, .8), (100, 100))
    assert not cpu._target_direct_blocked(("avoid", (), target, .8), (100, 100))
    cpu.blocked[(cpu._position_cell((100, 100)), ("ArrowLeft",))] = 10.0
    assert cpu._target_direct_blocked(("avoid", (), target, .8), (100, 100))


def test_successful_same_cell_movement_clears_blocked_direction():
    from agents._gcav4.behaviour import BehaviourController, Movement

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (100, 80)
    origin = (29.0, 30.0)
    source = cpu._position_cell(origin)
    keys = ("ArrowRight",)
    cpu.direction_states[(source, keys)] = "blocked"
    cpu.blocked[(source, keys)] = 20.0
    cpu.blocked_transition_history.append({"origin": origin, "keys": keys,
        "attempted_destination": (40.0, 30.0), "expires": 20.0})
    cpu._add_graph_blocked_transition(origin, (40.0, 30.0), keys, 1.0, 1.0, 20.0)
    cpu.now = 2.0

    cpu._record_transition(Movement(keys=keys, origin=origin, started=1.0,
        targets=(), confidence=.9, last_point=origin), (29.1, 30.0))

    assert cpu.direction_states[(source, keys)] == "traversable"
    assert (source, keys) not in cpu.blocked
    assert not cpu.blocked_transition_history
    assert not cpu.navigation_graph.has_edge(source, cpu._position_cell((40.0, 30.0)))


def test_blocked_transition_keeps_out_of_viewport_attempt_without_invalid_node():
    from agents._gcav4.behaviour import BehaviourController, Movement

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.viewport = (100, 80)
    cpu._record_blocked_transition(Movement(keys=("ArrowLeft",), origin=(0.0, 30.0),
        started=1.0, targets=(), confidence=.9, last_point=(0.0, 30.0)))

    assert cpu.blocked_transition_history[-1]["attempted_destination"][0] < 0
    assert all(0 <= data["position"][0] <= 99 and 0 <= data["position"][1] <= 79
        for _node, data in cpu.navigation_graph.nodes(data=True))


def test_invalid_measurement_feedback_preserves_existing_measurement_state():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.resource_measurement_values["health"] = 7.0
    cpu.latest_indicator_changes = {"energy": 2.0}
    cpu.latest_indicator_progress_evidence = {"energy": {"value": 2.0,
        "timestamp_s": 4.0, "action_ids": {"old"}}}
    before = (dict(cpu.resource_measurement_values), dict(cpu.latest_indicator_changes),
        dict(cpu.latest_indicator_progress_evidence))

    assert cpu.apply_measurement_feedback({"reward": .1,
        "indicator_values": [{"name": "Health", "value": 1}],
        "indicator_changes": {"energy": -1},
        "attributed_action_ids_by_indicator": {"energy": "invalid"}}) == []
    assert (cpu.resource_measurement_values, cpu.latest_indicator_changes,
        cpu.latest_indicator_progress_evidence) == before


def test_indicator_attribution_does_not_fall_back_to_unrelated_global_actions():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    strategy = _strategy()
    descriptor = {"colour": "orange", "shape": None, "size": "small"}
    strategy["resource_associations"] = [{"target": descriptor,
        "resource_indicator": "Battery"}]
    cpu.install(strategy)
    target = Object(2, (100, 100), 12, .9, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.action_targets["global-only"] = (identity,)
    cpu.pending_achievement_confirmations[identity] = {
        "global-only": {"target_disappeared_near": True}}

    result = cpu.apply_measurement_feedback({"request_id": "unattributed",
        "reward": .2, "attributed_action_ids": ["global-only"],
        "indicator_changes": {"battery": 1},
        "resource_indicator_changes": {"Battery": 1}})

    assert result == []
    assert identity not in cpu.resolved_targets


def test_indicator_attribution_distinguishes_empty_and_valid_specific_actions():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    def setup():
        cpu = BehaviourController()
        strategy = _strategy()
        descriptor = {"colour": "orange", "shape": None, "size": "small"}
        strategy["resource_associations"] = [{"target": descriptor,
            "resource_indicator": "Battery"}]
        cpu.install(strategy)
        target = Object(2, (100, 100), 12, .9, None)
        identity = ("collect", ("orange", None, "small"), target.id)
        cpu.action_targets["action"] = (identity,)
        cpu.pending_achievement_confirmations[identity] = {
            "action": {"target_disappeared_near": True}}
        return cpu, identity

    measurement = {"request_id": "specific", "reward": .2,
        "attributed_action_ids": ["action"], "indicator_changes": {"Battery": 1},
        "resource_indicator_changes": {"Battery": 1}}
    empty, empty_identity = setup()
    empty_result = empty.apply_measurement_feedback({**measurement,
        "attributed_action_ids_by_indicator": {"Battery": []}})
    assert empty_result == []
    assert empty_identity not in empty.resolved_targets

    valid, valid_identity = setup()
    valid_result = valid.apply_measurement_feedback({**measurement,
        "attributed_action_ids_by_indicator": {"battery": ["action"]}})
    assert valid_result[0]["outcome"] == "collection_confirmed"
    assert valid_identity in valid.resolved_targets


def test_target_specific_action_condition_requires_matching_evidence():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    condition = {"kind": "action_outcome", "operator": "eq", "value": None,
        "outcome": "achievement_confirmed", "target": {"colour": "pink",
            "shape": "flower", "size": "small"}}
    cpu.action_outcomes["action"] = "achievement_confirmed"
    assert not cpu._condition_met(condition, action_id="action")
    cpu.action_target_outcomes["action"] = {
        ("collect", ("pink", "flower", "small"), 12): "achievement_confirmed"}
    assert cpu._condition_met(condition, action_id="action")


def test_strategy_invalidation_keeps_inflight_task_until_it_finishes():
    import asyncio
    from agents._gcav4.strategy import Strategy

    async def exercise():
        strategy = Strategy()
        entered = asyncio.Event()
        release = asyncio.Event()
        async def pending():
            entered.set()
            await release.wait()
        strategy.inflight = asyncio.create_task(pending())
        await entered.wait()
        task = strategy.inflight
        strategy.invalidate_context(2)
        assert strategy.inflight is task
        assert not task.cancelling()
        release.set()
        await task
        assert strategy.inflight is task
    asyncio.run(exercise())


def test_debug_writer_persists_request_before_response_and_updates_same_id(tmp_path):
    import json
    from agents._gcav4.debug_dump import AsyncDebugDumpWriter

    writer = AsyncDebugDumpWriter(tmp_path)
    request_id = writer.start_request({"prompt": "captured"}, metadata={
        "request_id": "dispatched-1", "request_type": "strategic_v9",
        "status": "dispatched"})
    writer.update_request(request_id, {"raw_text": "{}"}, metadata={
        "request_id": request_id, "status": "completed"})
    writer.close()
    request = json.loads((tmp_path / "prompt_000001.json").read_text())
    events = [json.loads(row) for row in (tmp_path / "events.jsonl").read_text().splitlines()]
    assert request["prompt"] == "captured"
    assert any(row.get("request_id") == "dispatched-1" and
        row["event_type"] == "vlm.request" for row in events)
    assert any(row.get("request_id") == "dispatched-1" and
        row["event_type"] == "vlm.response" and
        row["payload"]["status"] == "completed" for row in events)
    assert writer.summary["inference_calls"] == 1


def test_lifecycle_context_invalidates_only_on_confirmed_transition():
    from types import SimpleNamespace
    from agents._gcav4.gameplay import GcaV4GameplayMixin

    assert not GcaV4GameplayMixin._confirmed_context_transition("active",
        SimpleNamespace(state="restart", transition_confirmed=False))
    assert GcaV4GameplayMixin._confirmed_context_transition("restart",
        SimpleNamespace(state="active", transition_confirmed=True))


@pytest.mark.parametrize("has_active_ocr", [False, True])
def test_repeated_lifecycle_handoffs_resume_confirmed_gameplay(has_active_ocr):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import HarnessObservation

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu", "gcav4_strategy_interval_s": 5})
        controls = SimpleNamespace(allowed_keys={"ArrowRight"}, allow_clicks=False)
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes="Move."))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player, game_rules="Move.")))
        policy._tesseract_executable = None
        policy._lifecycle_state = "restart"
        stable_at = 7 if has_active_ocr else 10
        decisions = {
            1: StartRestartDecision("active", False, transition_confirmed=True,
                active_evidence_current=True),
            2: StartRestartDecision("active", False, active_evidence_current=True),
            3: StartRestartDecision("unknown", False),
            4: StartRestartDecision("restart", True),
            5: StartRestartDecision("active", False, transition_confirmed=True,
                active_evidence_current=True),
            6: StartRestartDecision("active", False, active_evidence_current=True),
            stable_at: StartRestartDecision("active", False, active_evidence_current=True),
            11: StartRestartDecision("restart", True, transition_confirmed=True),
        }
        policy._start_restart.observe = lambda *_args, **kwargs: decisions[kwargs["elapsed_s"]]
        if has_active_ocr:
            policy._start_restart.raw_recognition_for = (
                lambda frame: SimpleNamespace(state="active") if frame == "recovery-7" else None)
        published = []
        policy._publish_strategic_scheduler_snapshot = (
            lambda obs, *, active_gameplay: published.append((obs.t, active_gameplay)))

        async def observe(t):
            await policy.decide(HarnessObservation(t, float(t), image_bytes=_frame(),
                observation_id=f"recovery-{t}"))

        await observe(1)
        assert policy._score_context_generation == 1
        policy._last_score = 7
        policy._last_measurements = {"score": 7}
        for t in (2, 3, 4, 5, 6):
            await observe(t)
            assert not policy._context_interruption_latched
            assert policy._score_context_generation == (2 if t >= 5 else 1)
        await observe(stable_at)
        assert not policy._context_interruption_latched
        await observe(11)
        assert policy._score_context_generation == 3
        assert policy._last_score is None
        assert [t for t, active in published if active] == [1, 2, 5, 6, stable_at]
        await policy.finish_episode()

    asyncio.run(exercise())


def test_pending_collection_evidence_survives_detector_track_expiry():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Object

    cpu = BehaviourController()
    cpu.install(_strategy())
    target = Object(23, (50, 50), 10, .9, None)
    identity = ("collect", ("orange", None, "small"), target.id)
    cpu.visible = [("collect", identity[1], [target], .8)]
    cpu.selected_target = identity
    cpu.action_targets["pickup"] = (identity,)
    cpu.pending_achievement_confirmations[identity] = {"pickup": {
        "target_action_dispatched": True, "target_disappeared_near": True}}
    cpu.observe(_frame(), .1, physical="unavailable")
    assert identity in cpu.pending_achievement_confirmations
    assert cpu.pending_achievement_confirmations[identity]["pickup"][
        "target_disappeared_near"] is True


def test_indicator_null_preserves_previous_timestamp_and_value():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._last_measurements = {"score": None, "indicator_values": [
        {"name": "Battery", "value": 5, "observed_at_s": 4.0}],
        "gameplay_failures": []}
    result = policy._apply_strategic_measurements({"score": None,
        "indicator_values": [{"name": "Battery", "value": None, "max_value": None}],
        "gameplay_failures": [], "objective_indicators": [], "gameplay_plan": ""},
        {"request_id": "null-reading", "source_timestamp_s": 8.0}, None)
    battery = next(row for row in result["indicator_values"] if row["name"] == "battery")
    assert battery["value"] == 5 and battery["observed_at_s"] == 4.0


def test_action_merge_releases_old_mouse_buttons_for_empty_behaviour_step():
    from agents._gcav4.gameplay import _merge_behaviour

    merged = _merge_behaviour({"keys": [], "buttons": ["left"], "x": 20, "y": 20},
        {"keys": [], "mouse_buttons": [], "mouse_position": None, "duration_ms": 100},
        (100, 80))
    assert merged is None or merged.get("buttons") == []


def test_v4_decision_preserves_all_mouse_buttons():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._last_native_action = {"attempt_id": "mouse-combo"}
    decision = policy._decision({"keys": [], "buttons": ["left", "right"],
        "x": 20, "y": 30, "duration_ms": 100}, "test").decision
    assert [action["button"] for action in decision.plan.actions] == ["left", "right"]
    assert decision.provider_metadata["gca_action_id"] == "mouse-combo"


def test_idle_decision_does_not_reuse_previous_action_id():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._last_native_action = {"attempt_id": "older-action"}
    decision = policy._decision(None, "settling").decision
    assert decision.plan.actions == []
    assert decision.provider_metadata["gca_action_id"] is None


def test_behaviour_action_uses_selected_duration_and_lifecycle_clamps_mouse():
    from agents._gcav4.gameplay import _lifecycle_action, _merge_behaviour

    merged = _merge_behaviour({"keys": ["ArrowRight"], "duration_ms": 200},
        {"keys": ["ArrowLeft"], "mouse_buttons": [], "mouse_position": None,
         "duration_ms": 750}, (100, 80))
    assert merged["duration_ms"] == 750
    action = _lifecycle_action({"keys": [], "buttons": ["left"],
        "mouse_position": [1.0, 1.0], "duration_ms": 100}, (100, 80))
    assert (action["x"], action["y"]) == (99, 79)


def test_failure_reward_uses_previous_assessment_timestamp():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    arm = policy.explorer.arms[1]
    policy._last_measurements = {"score": None, "indicator_values": [],
        "gameplay_failures": [], "failure_observed_at_s": 1.0,
        "failure_assessed_at_s": 1.0, "measurement_source_timestamp_s": 1.0}
    policy._action_history.append({"action_id": "failure-window",
        "action": {"keys": ["x"]}, "status": "completed", "arm": arm,
        "started_at_s": 3.0, "completed_at_s": 4.0})
    assessment = policy._apply_strategic_measurements({"score": None,
        "indicator_values": [], "gameplay_failures": [],
        "objective_indicators": []}, {"request_id": "no-failure", "source_timestamp_s": 5.0}, None)
    assert assessment["failure_assessed_at_s"] == 5.0
    result = policy._apply_strategic_measurements({"score": None,
        "indicator_values": [], "gameplay_failures": ["collision"],
        "objective_indicators": []}, {"request_id": "failure", "source_timestamp_s": 8.0}, None)
    assert result["failure_observed_at_s"] == 8.0
    assert result["reward"] == -0.15
    assert policy.explorer.stats.get(arm, (0.0, 0.0)) == (0.0, 0.0)


def test_indicator_names_are_canonicalized_across_definition_and_measurement_updates():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._objective_indicators = [{"name": "Health", "kind": "resource",
        "reward_semantics": {"direction": "decrease"}}]
    policy._last_measurements = {"score": None, "indicator_values": [
        {"name": "health", "value": 10, "observed_at_s": 1.0}],
        "gameplay_failures": []}
    result = policy._apply_strategic_measurements({"score": None,
        "indicator_values": [{"name": "HEALTH", "value": 8},
            {"name": "health", "value": 7}],
        "gameplay_failures": [], "objective_indicators": [
            {"name": "health", "kind": "resource",
             "reward_semantics": {"direction": "decrease"}}]},
        {"request_id": "health", "source_timestamp_s": 2.0}, None)
    assert len(result["indicator_values"]) == 1
    assert result["indicator_values"][0]["name"] == "health"
    assert result["indicator_changes"] == {"health": -3.0}
    assert result["resource_indicator_changes"] == {"health": -3.0}
    assert len(policy._objective_indicators) == 1


def test_invalid_screenshot_returns_empty_observation_decision(tmp_path):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    result = asyncio.run(policy._decide_native(SimpleNamespace(
        image_bytes=b"not an image", screenshot_path=None)))
    assert result.decision.plan.actions == []
    assert result.decision.note == "empty_observation"
    missing = asyncio.run(policy._decide_native(SimpleNamespace(
        image_bytes=None, screenshot_path=tmp_path / "missing.png")))
    assert missing.decision.plan.actions == []
    assert missing.decision.note == "empty_observation"


def test_debug_writer_errors_do_not_escape_gameplay():
    from agents._gcav4.agent import GcaV4Policy

    class BrokenWriter:
        def submit_event(self, *args, **kwargs):
            raise OSError("debug storage unavailable")

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy.debug_dump_writer = BrokenWriter()
    policy._trace_writer = BrokenWriter()
    policy._emit_debug_event("event", {})


def test_measurement_feedback_batches_spatial_memory_updates(monkeypatch):
    from agents._gcav4 import episode_memory

    memory = []
    operations = [{"op": "ADD", "id": f"spatial-{name}", "category": "SPATIAL",
        "content": f"player at {name}; target={name}"}
        for name in ("player", "enemy", "resource")]
    updated = episode_memory.apply_memory_updates_compacted(memory, operations)[0]
    assert {row["content"].split("target=")[-1] for row in updated} == {
        "player", "enemy", "resource"}


def test_prompt_budget_compacts_large_strategy_without_aborting():
    from agents._gcav4.strategy import Strategy, TEXT_INPUT_TOKEN_BUDGET

    prompt = ("Current strategy:\n" + __import__("json").dumps({
        "player": {"mode": "visual", "identity": {"colour": "yellow"}},
        "controls": {"movement": [{"key": "ArrowRight", "direction": "right"}],
            "actions": []}, "gameplay_plan": "Collect points.",
        "guidance": [{"behaviour": "collect", "target": {"colour": "pink"},
            "priority": .8, "long_detail": "x" * 15000} for _ in range(30)],
        "behaviour_sequence": []}) + "\n\nVisual candidates:\n[]\n\n" +
        "Execution and gameplay feedback:\n" + __import__("json").dumps({
            "outcomes": [{"detail": "y" * 12000} for _ in range(20)]}) +
        "\n\nRelevant memory:\n{" + '"knowledge":[]}' )
    fitted, tokens = Strategy._fit_text_budget("system", prompt,
        tokenizer=lambda _model, value: max(1, len(value) // 4), model="test")
    assert tokens <= TEXT_INPUT_TOKEN_BUDGET
    assert '"controls"' in fitted and '"gameplay_plan"' in fitted


def test_completed_request_is_harvested_during_close():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    async def exercise():
        strategy = Strategy()
        task = asyncio.create_task(asyncio.sleep(0, result="done"))
        await task
        strategy.inflight = task
        strategy.source = {"source_timestamp_s": 1.0}
        calls = []
        strategy.harvest = lambda _policy, observation: calls.append(observation.t)
        await strategy.close(SimpleNamespace(_emit_debug_event=lambda *_args: None,
            behaviour=SimpleNamespace(strategic_measurement_finished=lambda *_args,
                **_kwargs: None)))
        assert calls == [1.0]
    asyncio.run(exercise())


def test_candidate_request_history_is_limited_to_current_interval(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    async def exercise():
        captured = []
        async def prepare(_client, _snapshot, entries, **_kwargs):
            captured.extend(row[1] for row in entries)
            return (({"parsed": {}}, .1), 10, tuple(row[1] for row in entries), ())
        strategy = Strategy()
        strategy._valid_screenshot = lambda _frame: (_ for _ in ()).throw(
            AssertionError("screenshot validation ran synchronously in submit"))
        monkeypatch.setattr(strategy, "_prepare_and_request", prepare)
        strategy._snapshot = lambda _policy, _observation, **_kwargs: {"prompt_variant": "v9",
            "max_words": 100, "feedback": {"behaviour_outcomes": []},
            "visual_candidates": []}
        policy = SimpleNamespace(client=object(), _score_context_generation=1,
            _lifecycle_state="active", _strategic_screenshot_frequency_s=.1,
            _strategic_initial_wait_s=0, _strategic_interval_s=10,
            _strategic_max_words=100, _objective_indicators=[], _gameplay_plan="",
            _last_measurements=None, _episode_memory=[], _confirmed_lesson_provenance=[],
            _last_score=None, _last_measurement_source_timestamp_s=None,
            _last_observation_time=20, strategic_model_id="test",
            behaviour=SimpleNamespace(visible=[], evidence=[], player=None,
                localization_source=None, viewport=(100, 80), strategy=None),
            _emit_debug_event=lambda *_args: None)
        strategy.frames.extend([(1.0, "old", _frame()), (15.0, "recent", _frame())])
        strategy.submit(policy, SimpleNamespace(t=20.0, observation_id="current",
            image_bytes=_frame(), screenshot_path=None), active=True)
        await strategy.inflight
        assert "old" not in captured and "recent" in captured and "current" in captured
    asyncio.run(exercise())


def test_strategy_reuses_prepared_screenshot_for_same_observation():
    from agents._gcav4.strategy import Strategy

    prepared = _frame()
    entries = [(1.0, "cached-frame", b"broken-source", 4, prepared)]

    images = Strategy._prepare_frames(entries, max_images=1)

    assert images == [("cached-frame", prepared, 4)]


def test_completed_cpu_execution_is_finalized_once():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    arm = policy.explorer.arms[1]
    record = policy._register_action("terminal-action", {"keys": ["ArrowRight"]},
        arm, {"keys": ["ArrowRight"]}, 1.0)
    assert policy._resolve_action_feedback({"attempt_id": "terminal-action"},
        "completed", 1.5, SimpleNamespace(actions=({"action": "press_keys", "keys": ["ArrowRight"], "duration": .2},), execution_events=({"actual_input": True, "gca_action_id": "terminal-action", "execution_id": "adapter-terminal",
            "state": "completed"},))) == "completed"
    assert policy.explorer._execution_reward_components["terminal-action"]["terminal"]
    policy._resolve_action_feedback({"attempt_id": "terminal-action"}, "completed", 2.0)
    assert record["completed_at_s"] == 1.5
    assert policy.explorer._execution_reward_components["terminal-action"][
        "completed_at_s"] == 1.5


def test_execution_feedback_requires_matching_adapter_execution_identity():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("policy-id", {"keys": ["ArrowRight"]},
        None, None, 1.0)
    mismatched = SimpleNamespace(execution_events=({"execution_id": "adapter-1",
        "gca_action_id": "different-policy-id"},))
    assert policy._resolve_action_feedback({"attempt_id": "policy-id"},
        "completed", 1.2, mismatched) == "pending"
    matched = SimpleNamespace(execution_events=({"execution_id": "adapter-2",
        "gca_action_id": "policy-id", "state": "completed"},))
    assert policy._resolve_action_feedback({"attempt_id": "policy-id"},
        "completed", 1.3, matched) == "completed"
    assert record["completed_at_s"] == 1.3


def test_duplicate_action_registration_preserves_original_record_and_history():
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    first = policy._register_action("same-id", {"keys": ["ArrowRight"]}, None,
        None, 1.0, source_observation_id="source-one")
    first["status"] = "completed"
    first["measurement_processed"] = True
    first["execution_event"] = {"state": "completed", "evidence": "original"}

    duplicate = policy._register_action("same-id", {"keys": ["ArrowLeft"]}, None,
        None, 2.0, source_observation_id="source-two")

    assert duplicate is first
    assert duplicate["action"] == {"keys": ["ArrowRight"]}
    assert duplicate["status"] == "completed"
    assert duplicate["measurement_processed"] is True
    assert duplicate["execution_event"]["evidence"] == "original"
    assert list(policy._action_records) == ["same-id"]
    assert list(policy._action_history) == [first]


def test_action_feedback_uses_latest_matching_terminal_event():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("latest-terminal", {"keys": ["Space"]},
        None, None, 1.0, source_observation_id="origin")
    outcome = SimpleNamespace(execution_events=(
        {"gca_action_id": "latest-terminal", "pre_action_observation_id": "origin",
            "state": "running", "sequence": 1},
        {"gca_action_id": "latest-terminal", "pre_action_observation_id": "origin",
            "state": "completed", "sequence": 2},
    ))

    assert policy._resolve_action_feedback({"attempt_id": "latest-terminal"},
        "pending", 1.5, outcome) == "completed"
    assert record["execution_event"]["sequence"] == 2


def test_dispatched_action_signature_survives_later_terminal_event_without_learning_identity():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    action = {"action": "click", "buttons": ["left"], "x": 200, "y": 180,
        "duration_ms": 200}
    record = policy._register_action("gca-1", action, None, None, 1.0,
        source_observation_id="frame-1")
    dispatch = {"gca_action_id": "gca-1", "pre_action_observation_id": "frame-1",
        "physical_dispatch_id": "adapter:0", "action": {"action": "click",
            "buttons": ["left"], "x": 200, "y": 180, "duration": .2}}
    policy._resolve_action_feedback({"attempt_id": "gca-1"}, "pending", 1.1,
        SimpleNamespace(actions=(dispatch["action"],), input_events=(dispatch,),
            execution_events=({"gca_action_id": "gca-1", "pre_action_observation_id": "frame-1",
                "execution_id": "adapter", "state": "running", "actual_input": True},)))
    assert record["dispatch_confirmed"] is True
    assert record["actual_action_signature"] is not None
    policy._resolve_action_feedback({"attempt_id": "gca-1"}, "completed", 1.2,
        SimpleNamespace(actions=(), input_events=(), execution_events=({
            "gca_action_id": "gca-1", "pre_action_observation_id": "frame-1",
            "execution_id": "adapter", "state": "completed", "actual_input": True},)))
    assert record["actual_action_signature"] is not None


def test_cancelled_lifecycle_dispatch_is_not_a_physical_recovery_failure():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("lifecycle-cancelled", {"buttons": ["left"]},
        None, {"buttons": ["left"]}, 1.0, source_observation_id="menu:1",
        lifecycle=True)
    outcome = SimpleNamespace(execution_events=({
        "gca_action_id": "lifecycle-cancelled",
        "pre_action_observation_id": "menu:1", "state": "cancelled",
        "actual_input": False,
    },))

    assert policy._resolve_action_feedback({"attempt_id": "lifecycle-cancelled"},
        "pending", 1.2, outcome) == "not_dispatched"
    assert record["status"] == "not_dispatched"
    assert record["execution_event"]["actual_input"] is False


def test_pre_dispatch_decision_deadline_does_not_fail_gameplay_action():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("late-decision", {"keys": ["ArrowRight"]},
        ("keys", ("ArrowRight",)), {"keys": ["ArrowRight"]}, 1.0,
        source_observation_id="game:12")
    outcome = SimpleNamespace(execution_events=({
        "execution_id": "discarded:late-decision",
        "gca_action_id": "late-decision",
        "pre_action_observation_id": "game:12",
        "state": "cancelled", "actual_input": False,
        "error": "decision_deadline_expired",
    },))

    status = policy._resolve_action_feedback({"attempt_id": "late-decision"},
        "pending", 1.2, outcome)

    assert status == "not_dispatched"
    assert record["status"] == "not_dispatched"
    assert record["execution_evidence_received"] is True
    assert record["measurement_processed"] is False
    assert record["completed_at_s"] is None


def test_action_feedback_uses_confirmed_terminal_frame_for_completion_time():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    arm = ("keys", ("ArrowRight",))
    record = policy._register_action("frame-timed", {"keys": ["ArrowRight"]},
        arm, {"keys": ["ArrowRight"]}, 0.5, source_observation_id="obs:10")
    outcome = SimpleNamespace(execution_events=({
        "gca_action_id": "frame-timed", "execution_id": "exec-frame-timed",
        "pre_action_observation_id": "obs:10", "state": "completed",
        "terminated_frame": 18, "frame_duration_ms": 50.0,
        "termination_timing_source": "runtime_program_horizon_confirmed",
    },))

    assert policy._resolve_action_feedback({"attempt_id": "frame-timed"},
        "pending", 1.0, outcome) == "completed"
    assert record["completed_at_s"] == pytest.approx(0.9)


def test_measurement_attribution_excludes_execution_completed_after_interval_end():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    arm = ("keys", ("ArrowRight",))
    policy._register_action("after-interval", {"keys": ["ArrowRight"]}, arm,
        {"keys": ["ArrowRight"]}, 0.8, source_observation_id="obs:16")
    policy._resolve_action_feedback({"attempt_id": "after-interval"}, "pending",
        3.2, SimpleNamespace(execution_events=({
            "gca_action_id": "after-interval", "execution_id": "exec-late",
            "pre_action_observation_id": "obs:16", "state": "completed",
        },)))

    assert policy._confirmed_actions_between(1.0, 3.0) == []


def test_action_feedback_keeps_pending_when_matching_events_are_nonterminal():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("running-only", {"keys": ["Space"]},
        None, None, 1.0, source_observation_id="origin")
    outcome = SimpleNamespace(program_status="completed", execution_events=(
        {"gca_action_id": "running-only", "pre_action_observation_id": "origin",
            "state": "running"},
        {"gca_action_id": "running-only", "pre_action_observation_id": "origin",
            "state": "submitted"},
    ))

    assert policy._resolve_action_feedback({"attempt_id": "running-only"},
        "pending", 1.2, outcome) == "pending"
    assert record["status"] == "pending"


def test_lifecycle_dispatch_confirmation_requires_matching_action_and_source_ids():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("lifecycle-dispatch", {"buttons": ["left"]},
        None, None, 1.0, source_observation_id="origin", lifecycle=True)
    event = {"gca_action_id": "lifecycle-dispatch",
        "pre_action_observation_id": "origin", "physical_dispatch_id": "dispatch-1"}

    policy._resolve_action_feedback({"attempt_id": "lifecycle-dispatch"}, "pending", 1.2,
        SimpleNamespace(input_events=(event,), execution_events=()))
    assert record["dispatch_confirmed"] is True

    record["dispatch_confirmed"] = False
    mismatched = {**event, "pre_action_observation_id": "other-observation"}
    policy._resolve_action_feedback({"attempt_id": "lifecycle-dispatch"}, "pending", 1.3,
        SimpleNamespace(input_events=(mismatched,), execution_events=()))
    assert record["dispatch_confirmed"] is False


def test_action_feedback_uses_latest_terminal_after_multiple_matching_events():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    record = policy._register_action("terminal-order", {"keys": ["Space"]},
        None, None, 1.0, source_observation_id="origin")
    outcome = SimpleNamespace(execution_events=(
        {"gca_action_id": "terminal-order", "pre_action_observation_id": "origin",
            "state": "completed", "sequence": 2},
        {"gca_action_id": "terminal-order", "pre_action_observation_id": "origin",
            "state": "cancelled", "sequence": 3},
    ))

    assert policy._resolve_action_feedback({"attempt_id": "terminal-order"},
        "pending", 1.5, outcome) == "failed"
    assert record["execution_event"]["state"] == "cancelled"


@pytest.mark.parametrize(("event_state", "expected"), [
    ("completed", "completed"), ("complete", "completed"),
    ("failed", "failed"), ("interrupted", "failed"),
])
def test_action_feedback_accepts_adapter_terminal_states_without_action_id(
        event_state, expected):
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._register_action("adapter-correlated", {"keys": ["Space"]}, None,
        None, 1.0, source_observation_id="expected-frame")
    unrelated = SimpleNamespace(execution_events=({"execution_id": "adapter-0",
        "state": event_state, "pre_action_observation_id": "other-frame"},))
    outcome = SimpleNamespace(execution_events=({"execution_id": "adapter-1",
        "state": event_state, "pre_action_observation_id": "expected-frame"},))

    assert policy._resolve_action_feedback({"attempt_id": "adapter-correlated"},
        "pending", 1.1, unrelated) == "pending"
    assert policy._resolve_action_feedback({"attempt_id": "adapter-correlated"},
        "pending", 1.2, outcome) == expected


def test_action_feedback_uses_correlated_adapter_aggregate_without_events():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    completed = policy._register_action("aggregate-complete", {"keys": ["Space"]},
        None, None, 1.0)
    failed = policy._register_action("aggregate-failure", {"keys": ["Space"]},
        None, None, 1.0)
    assert policy._resolve_action_feedback({"attempt_id": "aggregate-complete"},
        "unavailable", 1.2, SimpleNamespace(program_status="completed",
            completed=True, execution_events=())) == "completed"
    assert policy._resolve_action_feedback({"attempt_id": "aggregate-failure"},
        "unavailable", 1.2, SimpleNamespace(program_status="failed",
            completed=False, execution_events=())) == "failed"
    assert completed["execution_evidence_received"] is True
    assert failed["execution_evidence_received"] is True


def test_mismatched_adapter_event_blocks_aggregate_status_fallback():
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy

    policy = GcaV4Policy({"gcav4_backend": "cpu"})
    policy._register_action("expected-id", {"keys": ["ArrowRight"]}, None, None, 1.0)
    outcome = SimpleNamespace(program_status="completed", completed=True,
        execution_events=({"gca_action_id": "different-id", "state": "completed"},))
    assert policy._resolve_action_feedback({"attempt_id": "expected-id"},
        "completed", 1.2, outcome) == "pending"


def test_debug_inference_persists_exact_prepared_screenshot(tmp_path):
    import base64
    import json
    from types import SimpleNamespace
    from agents._gcav4.debug_dump import AsyncDebugDumpWriter

    original = _frame()
    prepared = _frame()
    writer = AsyncDebugDumpWriter(tmp_path)
    writer.capture_observation(SimpleNamespace(image_bytes=original,
        observation_id="same-frame", t=1.0, episode_id="episode", observation_index=1))
    writer.submit({"images": [{"type": "image_url", "image_url": {
        "url": "data:image/jpeg;base64," + base64.b64encode(prepared).decode()}}]},
        {"raw_text": "{}"}, metadata={"request_id": "r", "episode_id": "episode",
            "screenshot_observation_ids": ["same-frame"], "status": "completed"})
    writer.close()
    prompt = json.loads((tmp_path / "prompt_000001.json").read_text())
    ref = prompt["images"][0]["image_url"]["url"]["asset"]
    assert (tmp_path / ref).read_bytes() == prepared


def test_debug_capture_can_reuse_resolved_screenshot_bytes(tmp_path):
    import json
    from types import SimpleNamespace
    from agents._gcav4.debug_dump import AsyncDebugDumpWriter

    image = _frame()
    writer = AsyncDebugDumpWriter(tmp_path)
    writer.capture_observation(SimpleNamespace(image_bytes=None,
        observation_id="resolved-frame", t=2.0, episode_id="episode",
        observation_index=7), image_bytes=image)
    writer.close()

    event = json.loads((tmp_path / "events.jsonl").read_text().splitlines()[0])
    screenshot = tmp_path / event["screenshot_ref"]
    assert event["observation_id"] == "resolved-frame"
    assert screenshot.read_bytes() == image


def test_strategy_response_log_preserves_request_source_timestamp():
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    strategy = Strategy()
    class Task:
        def done(self): return True
        def result(self): raise RuntimeError("synthetic failed response")
    strategy.inflight = Task()
    strategy.source = {"request_id": "timestamped", "source_timestamp_s": 2.0,
        "score_generation": 9}
    events = []
    behaviour = SimpleNamespace(strategic_measurement_finished=lambda *_args,
        **_kwargs: None)
    policy = SimpleNamespace(_score_context_generation=10, behaviour=behaviour,
        _emit_debug_event=lambda event, payload: events.append((event, payload)))
    strategy.harvest(policy, SimpleNamespace(t=9.0))
    response = next(payload for name, payload in events if name == "model.response")
    assert response["source_timestamp_s"] == 2.0
    assert response["response_observed_at_s"] == 9.0


def test_stage_verification_deadline_includes_request_wait_and_timeout():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.configure_stage_verification_timing(8, 30)
    assert cpu.stage_verification_window_s == 38


def test_gameplay_passes_previous_action_id_and_arm_to_visual_reward_observer():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import ActionOutcome, HarnessObservation

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowLeft"},
            allow_clicks=False, start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls, context=SimpleNamespace(control_notes=""))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_name="reward test", game_rules="Move.")))
        policy._start_restart.observe = lambda *_args, **_kwargs: StartRestartDecision(
            "active", False, reason="active gameplay confirmed")
        policy._tesseract_executable = None
        arm = policy.explorer.arms[1]
        policy._register_action("previous-cpu-action", {"keys": ["ArrowRight"]}, arm,
            {"keys": ["ArrowRight"]}, 0.5)
        policy._last_native_action = {"attempt_id": "previous-cpu-action", "arm": arm,
            "step": {"keys": ["ArrowRight"]}, "action": {"keys": ["ArrowRight"]},
            "lifecycle": False}
        received = {}
        original = policy.explorer.observe
        def capture(observation, **kwargs):
            received.update(kwargs)
            return original(observation, **kwargs)
        policy.explorer.observe = capture
        observation = HarnessObservation(1, 1.0, image_bytes=_frame(),
            observation_id="reward:1", action_outcome=ActionOutcome(
                program_status="completed", completed=True, execution_events=({
                    "gca_action_id": "previous-cpu-action",
                    "execution_id": "adapter-previous-cpu-action",
                    "state": "completed"},)))
        await policy.decide(observation)
        assert received["execution_id"] == "previous-cpu-action"
        assert received["execution_arm"] == policy._action_records[
            "previous-cpu-action"]["learning_identity"]
        assert received["action_had_input"] is True
        await policy.finish_episode()
    asyncio.run(exercise())


def test_gameplay_processes_visual_and_reward_evidence_before_harvest_and_submit():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import HarnessObservation

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight"}, allow_clicks=False,
            start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls,
            context=SimpleNamespace(control_notes="Move right."))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move right.")))
        policy._start_restart.observe = lambda *_args, **_kwargs: StartRestartDecision(
            "active", False, reason="confirmed active")
        policy._tesseract_executable = None
        order = []
        original_behaviour_observe = policy.behaviour.observe
        original_explorer_observe = policy.explorer.observe
        def observe(*args, **kwargs):
            order.append("visual")
            return original_behaviour_observe(*args, **kwargs)
        def reward(*args, **kwargs):
            order.append(("reward", kwargs.get("reward_eligible")))
            return original_explorer_observe(*args, **kwargs)
        policy.behaviour.observe = observe
        policy.explorer.observe = reward
        policy._harvest_strategic_response = lambda _observation: order.append("harvest")
        policy._publish_strategic_scheduler_snapshot = lambda _observation, *, active_gameplay: \
            order.append(("submit", active_gameplay))
        await policy.decide(HarnessObservation(1, 1.0, image_bytes=_frame(),
            observation_id="order-frame"))
        assert order.index("visual") < order.index(("reward", True))
        assert order.index(("reward", True)) < order.index("harvest")
        assert order.index("harvest") < order.index(("submit", True))
        await policy.finish_episode()

    asyncio.run(exercise())


def test_uncertain_lifecycle_allows_cpu_exploration_without_reward_eligibility():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import HarnessObservation

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowLeft"},
            allow_clicks=False, start_keys=(), restart_keys=(), lifecycle_keys=())
        player = SimpleNamespace(controls=controls,
            context=SimpleNamespace(control_notes="Use arrow keys."))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move.")))
        policy._tesseract_executable = None
        policy._start_restart.observe = lambda *_args, **_kwargs: StartRestartDecision(
            "unknown", False, reason="lifecycle uncertain")
        eligibility = []
        original = policy.explorer.observe
        def observe(*args, **kwargs):
            eligibility.append(kwargs.get("reward_eligible"))
            return original(*args, **kwargs)
        policy.explorer.observe = observe
        decision = await policy.decide(HarnessObservation(1, 1.0, image_bytes=_frame(),
            observation_id="uncertain-frame"))
        assert decision.decision.plan.actions
        assert eligibility == [False]
        await policy.finish_episode()

    asyncio.run(exercise())


def test_confirmed_lifecycle_transition_resolves_previous_action_before_context_reset():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import ActionOutcome, HarnessObservation

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "Space"},
            allow_clicks=False, start_keys=("Space",), restart_keys=("Space",),
            lifecycle_keys=("Space",))
        player = SimpleNamespace(controls=controls,
            context=SimpleNamespace(control_notes="Move right. Press Space to restart."))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move and collect.")))
        policy._tesseract_executable = None
        policy._lifecycle_state = "active"
        policy.behaviour.install(_strategy())
        arm = policy.explorer.arms[1]
        policy._register_action("prior-gameplay", {"keys": ["ArrowRight"]}, arm,
            {"keys": ["ArrowRight"]}, .5)
        policy._last_native_action = {"attempt_id": "prior-gameplay", "arm": arm,
            "step": {"keys": ["ArrowRight"], "duration_ms": 200},
            "action": {"keys": ["ArrowRight"]}, "lifecycle": False}
        policy._start_restart.observe = lambda *_args, **_kwargs: StartRestartDecision(
            "restart", True, action={"keys": ["Space"], "duration_ms": 100},
            reason="confirmed restart screen", transition_confirmed=True,
            attempt_id="restart-now")
        order = []
        original_behaviour = policy.behaviour.observe
        original_explorer = policy.explorer.observe
        original_invalidate = policy._invalidate_gameplay_context
        def behaviour(*args, **kwargs):
            order.append("visual")
            return original_behaviour(*args, **kwargs)
        def explorer(*args, **kwargs):
            order.append(("reward", kwargs.get("reward_eligible")))
            return original_explorer(*args, **kwargs)
        def invalidate(*args, **kwargs):
            order.append("invalidate")
            return original_invalidate(*args, **kwargs)
        policy.behaviour.observe = behaviour
        policy.explorer.observe = explorer
        policy._invalidate_gameplay_context = invalidate
        result = await policy.decide(HarnessObservation(1, 1.0, image_bytes=_frame(),
            observation_id="transition-frame", action_outcome=ActionOutcome(
                program_status="completed", completed=True, execution_events=({
                    "gca_action_id": "prior-gameplay", "state": "completed"},))))
        assert result.decision.note == "lifecycle_recovery"
        assert order == ["visual", ("reward", False), "invalidate"]
        assert policy._action_records["prior-gameplay"]["status"] == "completed"
        await policy.finish_episode()

    asyncio.run(exercise())


def test_terminal_gameplay_action_is_observed_before_lifecycle_recovery_and_retained():
    import asyncio
    from types import SimpleNamespace
    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.start_restart import StartRestartDecision
    from harnesses.base import ActionOutcome, HarnessObservation

    async def exercise():
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "Space"},
            allow_clicks=False, start_keys=("Space",), restart_keys=("Space",),
            lifecycle_keys=("Space",))
        player = SimpleNamespace(controls=controls,
            context=SimpleNamespace(control_notes="Move right. Press Space to restart."))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_rules="Move and collect.")))
        policy._lifecycle_state = "active"
        policy.behaviour.install(_strategy())
        arm = policy.explorer.arms[1]
        policy._register_action("terminal-gameplay", {"keys": ["ArrowRight"]}, arm,
            {"keys": ["ArrowRight"]}, .5)
        policy._last_native_action = {"attempt_id": "terminal-gameplay", "arm": arm,
            "step": {"keys": ["ArrowRight"], "duration_ms": 200},
            "action": {"keys": ["ArrowRight"]}, "lifecycle": False}
        decisions = iter((StartRestartDecision("restart", True,
            action={"keys": ["Space"], "duration_ms": 100},
            reason="recognized terminal screen", attempt_id="restart-action"),
            StartRestartDecision("active", False,
                reason="confirmed active handoff", transition_confirmed=True)))
        policy._start_restart.observe = lambda *_args, **_kwargs: next(decisions)
        observed = []
        def observe(image, now, **kwargs):
            observed.append(kwargs.get("previous_action_id"))
            if len(observed) == 1:
                policy.behaviour.evidence_sequence += 1
                row = {"evidence_sequence": policy.behaviour.evidence_sequence,
                    "action_id": kwargs["previous_action_id"],
                    "source_observation_id": kwargs["observation_id"],
                    "outcome": "movement_unreliable"}
                policy.behaviour.evidence.append(row)
                return row
            return None
        policy.behaviour.observe = observe

        terminal = await policy.decide(HarnessObservation(1, 1.0,
            image_bytes=_frame(), observation_id="terminal-frame",
            action_outcome=ActionOutcome(program_status="completed", completed=True,
                execution_events=({"gca_action_id": "terminal-gameplay",
                    "state": "completed"},))))
        assert terminal.decision.note == "lifecycle_recovery"
        assert observed == ["terminal-gameplay"]
        assert len(policy._pending_lifecycle_evidence) == 1

        await policy.decide(HarnessObservation(2, 1.2, image_bytes=_frame(),
            observation_id="active-frame", action_outcome=ActionOutcome(
                program_status="completed", completed=True, execution_events=(
                    {"gca_action_id": "restart-action", "state": "completed"},))))
        assert any(row.get("action_id") == "terminal-gameplay"
            for row in policy.behaviour.evidence)
        assert not policy._pending_lifecycle_evidence
        await policy.finish_episode()

    asyncio.run(exercise())


def test_gameplay_feedback_flattens_nested_and_retains_parent_execution_failures():
    from types import SimpleNamespace
    from agents._gcav4.strategy import Strategy

    behaviour = SimpleNamespace(visible=[], player=None, localization_source=None,
        viewport=(100, 80), evidence=[{"action_id": "action-1",
            "outcome": "execution_failed", "movement_status": "unreliable_localization",
            "outcomes": []}], _effective_priority=lambda _descriptor, priority: priority,
        selected_target=None, navigation_plan={"mode": "reactive"},
        target_failures={})
    policy = SimpleNamespace(behaviour=behaviour, _last_measurements=None)
    feedback = Strategy._gameplay_feedback(policy)
    outcomes = feedback["behaviour_outcomes"]
    assert any(row["outcome"] == "execution_failed" and
        row["action_ids"] == ["action-1"] for row in outcomes)
    assert any(row["outcome"] == "movement_unreliable" for row in outcomes)


def test_noop_during_native_program_preserves_original_execution_identity():
    from agents.gga_adapter import _action_outcome

    continued = {"tool": "skip", "canonical_action": None, "canonical_actions": [],
        "execution_id": "adapter-program", "gca_action_id": "policy-program",
        "program_owner": "gamescaling:adapter-program", "continued_program": True,
        "controller_id": "gamescaling", "fps": 20}
    running = _action_outcome({"ok": True}, continued, 1.0,
        program_left_s=.1, fps=20, frame=20)
    completed = _action_outcome({"ok": True}, continued, 1.2,
        program_left_s=0, fps=20, frame=24)
    assert running.program_status == "running"
    assert completed.program_status == "completed"
    assert completed.execution_events[0]["execution_id"] == "adapter-program"
    assert completed.execution_events[0]["gca_action_id"] == "policy-program"


def test_exhausted_target_reenters_selection_when_its_geometry_changes():
    from dataclasses import replace
    from agents._gcav4.behaviour import BehaviourController, TARGET_RESELECTION_FAILURES
    from agents._gcav4.perception import Object

    controller = BehaviourController()
    controller.install(_strategy())
    controller.player = Object(1, (100, 100), 12, .95, None)
    target = Object(2, (130, 100), 12, .95, None, component_id=2)
    descriptor = ("orange", None, "small")
    identity = ("collect", descriptor, 2)
    controller.target_failures[identity] = TARGET_RESELECTION_FAILURES
    controller.target_failure_positions[identity] = target.point
    controller.visible = [("collect", descriptor, [target], .8)]

    assert not controller.targets()
    moved = replace(target, point=(130, 120))
    controller.visible = [("collect", descriptor, [moved], .8)]

    assert controller.targets()[0][2] is moved
    assert identity not in controller.target_failures


def test_confirmed_spatial_stage_progress_allows_another_movement_attempt():
    from agents._gcav4.behaviour import BehaviourController

    controller = BehaviourController()
    strategy = _strategy()
    stage = {"id": "reach-pickup", "class_id": "pickup", "behaviour": "approach",
        "target": {"colour": "orange", "shape": "round", "size": "small"},
        "start_conditions": [], "success_conditions": [], "interrupt_conditions": [],
        "max_attempts": 1}
    strategy["behaviour_sequence"] = [stage]
    controller.install(strategy)
    state = controller.behaviour_sequence_state[0]
    state.update(state="awaiting_verification", attempts=1, last_action_id="move",
        verification_deadline_s=30)
    controller.action_outcomes["move"] = "input_execution_confirmed"
    controller.action_target_outcomes["move"] = {("approach", "pickup", 3): "distance_improved"}

    assert controller._active_behaviour_stage()["id"] == stage["id"]
    assert state["state"] == "pending" and state["attempts"] == 0

    state.update(state="awaiting_verification", attempts=1, last_action_id="next-move",
        verification_deadline_s=30)
    controller.action_outcomes["next-move"] = "input_execution_confirmed"
    controller.action_target_outcomes["next-move"] = {("approach", "pickup", 3): "reached"}
    assert controller._active_behaviour_stage() is None
    assert state["state"] == "succeeded"
