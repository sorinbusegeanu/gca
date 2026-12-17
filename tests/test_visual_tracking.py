from dataclasses import replace
from types import SimpleNamespace
import time

from PIL import Image, ImageDraw
import pytest

from harnesses.cpu.tracking import (AutonomousObjectTracker, ObjectTracker,
                                    VisualEntityDescription)
from harnesses.cpu.perception import cv2, np


def test_autonomous_tracker_discovers_and_reacquires_unlabelled_objects():
    tracker = AutonomousObjectTracker(min_area=5, max_objects=12)

    def frame(x=None):
        image = Image.new("RGB", (96, 64), (12, 18, 24))
        if x is not None:
            ImageDraw.Draw(image).rectangle((x, 22, x + 7, 29), fill=(245, 40, 25))
        return image

    first = tracker.update(frame(15), observation_id="o1", episode_id="ep",
                           scene_id="scene", timestamp_s=1.0)
    assert first
    track = max(first, key=lambda row: row.area)
    assert track.semantic_role == "unknown"
    assert track.provisional is True
    second = tracker.update(frame(21), observation_id="o2", episode_id="ep",
                            scene_id="scene", timestamp_s=1.2)
    moved = next(row for row in second if row.track_id == track.track_id)
    assert moved.velocity[0] > 0
    missing = tracker.update(frame(), observation_id="o3", episode_id="ep",
                             scene_id="scene", timestamp_s=1.4)
    assert any(row.track_id == track.track_id and row.missed_observations == 1
               for row in missing)
    reacquired = tracker.update(frame(33), observation_id="o4", episode_id="ep",
                                scene_id="scene", timestamp_s=1.6)
    assert any(row.track_id == track.track_id and row.missed_observations == 0
               for row in reacquired)


def test_autonomous_tracker_resolves_clear_nearest_matches_inside_ambiguous_graph():
    tracker = AutonomousObjectTracker(min_area=8, max_objects=8,
        max_match_distance_px=72)

    def frame(left_x, right_x):
        image = Image.new("RGB", (128, 64), (12, 18, 24))
        draw = ImageDraw.Draw(image)
        draw.rectangle((left_x, 20, left_x + 7, 27), fill=(245, 40, 25))
        draw.rectangle((right_x, 20, right_x + 7, 27), fill=(245, 40, 25))
        return image

    first = tracker.update(frame(20, 60), observation_id="o1", episode_id="ep",
        scene_id="scene", timestamp_s=1.0)
    first_by_x = sorted(first, key=lambda row: row.centroid[0])
    second = tracker.update(frame(25, 55), observation_id="o2", episode_id="ep",
        scene_id="scene", timestamp_s=1.2)
    second_by_x = sorted((row for row in second if row.missed_observations == 0),
        key=lambda row: row.centroid[0])

    assert [row.track_id for row in second_by_x] == [row.track_id for row in first_by_x]


def test_autonomous_tracker_does_not_guess_between_equal_cost_matches():
    tracker = AutonomousObjectTracker(min_area=8, max_objects=8,
        max_match_distance_px=72)

    def frame(positions):
        image = Image.new("RGB", (128, 64), (12, 18, 24))
        draw = ImageDraw.Draw(image)
        for x in positions:
            draw.rectangle((x, 20, x + 7, 27), fill=(245, 40, 25))
        return image

    first = tracker.update(frame([40]), observation_id="o1", episode_id="ep",
        scene_id="scene", timestamp_s=1.0)
    original_id = first[0].track_id
    second = tracker.update(frame([35, 45]), observation_id="o2", episode_id="ep",
        scene_id="scene", timestamp_s=1.2)

    assert any(row.track_id == original_id and row.association_ambiguous
        for row in second)
    assert all(row.track_id != original_id for row in second
        if row.missed_observations == 0)


def test_autonomous_tracker_uses_bitwise_quantization_not_pillow_median_cut(monkeypatch):
    tracker = AutonomousObjectTracker(min_area=5, max_objects=12)
    image = Image.new("RGB", (96, 64), (12, 18, 24))
    ImageDraw.Draw(image).rectangle((15, 22, 22, 29), fill=(245, 40, 25))

    def median_cut_forbidden(*args, **kwargs):
        raise AssertionError("median-cut quantization is not real-time safe")

    monkeypatch.setattr(Image.Image, "quantize", median_cut_forbidden)
    detections = tracker._detections(image, 1.0)

    assert detections
    assert max(detections, key=lambda row: row["area"])["area"] >= 50


def test_autonomous_tracker_retains_small_hue_distinctive_objects():
    if cv2 is None or np is None:
        pytest.skip("salience proposals require OpenCV")
    tracker = AutonomousObjectTracker(min_area=8, max_objects=24,
        processing_size=(320, 200))
    # Many larger blue/cyan regions compete with one small orange object. The
    # latter is deliberately not among the dominant RGB palette colours.
    image = Image.new("RGB", (320, 200), (24, 78, 116))
    draw = ImageDraw.Draw(image)
    for y in range(12, 190, 17):
        for x in range(8, 315, 19):
            draw.rectangle((x, y, x + 5, y + 5), fill=(28 + (x % 12), 96, 142))
    # Texture fragments its RGB quantized bins while preserving a coherent
    # hue/saturation component, as happens for small rendered sprites.
    pixels = np.asarray(image).copy()
    for oy in range(8):
        for ox in range(8):
            pixels[154 + oy, 196 + ox] = (220 + 4 * (ox % 8),
                150 + 5 * (oy % 8), 38 + 3 * ((ox + oy) % 8))
    image = Image.fromarray(pixels)

    detections = tracker._detections(image, 1.0)

    assert any(190 <= row["centroid"][0] <= 210 and
               148 <= row["centroid"][1] <= 168 for row in detections)


def test_official_visual_observations_are_submitted_to_async_entity_worker():
    from harnesses.hybrid import HybridHarness
    from harnesses.cpu.frames import VisualFrame

    class Worker:
        def __init__(self):
            self.frames = []
        def reset_episode(self, episode_id):
            self.reset_to = episode_id
        def publish(self, frame):
            self.frames.append(frame)

    frame = VisualFrame(7, "episode", 1.0, 1.0, b"", b"", b"", (96, 64),
        (0, 0, 96, 64), source_scene_id=None, source_lifecycle_state=None)
    worker = Worker()
    harness = SimpleNamespace(entity_worker=Worker(), lifecycle_manager=SimpleNamespace(state="active"),
        scene_id="episode:0", _visual_worker_episode_id=None,
        enable_visual_workers=lambda: (worker,))
    observation = SimpleNamespace(visual_frame=frame, episode_id="episode", scene_id="episode:0")

    HybridHarness._submit_visual_observation(harness, observation)

    assert worker.reset_to == "episode"
    assert len(worker.frames) == 1
    submitted = worker.frames[0]
    assert submitted.source_scene_id == "episode:0"
    assert submitted.source_lifecycle_state == "active"


def test_hybrid_visual_worker_emits_cpu_discoveries_without_llm_definitions():
    from io import BytesIO
    import threading
    from types import SimpleNamespace
    from harnesses.capabilities import CapabilityConfig
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    image = Image.new("RGB", (96, 64), (12, 18, 24))
    ImageDraw.Draw(image).rectangle((15, 22, 22, 29), fill=(245, 40, 25))
    data = BytesIO(); image.save(data, format="PNG")
    harness = SimpleNamespace(
        _entity_source_frame_cache={}, _entity_detection_results={},
        _entity_worker_lock=threading.RLock(), entity_worker=None,
        visual_entity_descriptions=[], visual_entity_trackers={},
        scene_id="scene", lifecycle_manager=SimpleNamespace(state="active"),
        capabilities=CapabilityConfig(autonomous_object_discovery=True, entity_tracking=True),
        autonomous_object_tracker=AutonomousObjectTracker(),
        explorer=SimpleNamespace(viewport=(96, 64)), entity_detector_budget=1,
        entity_detector_budget_s=.02, _entity_detector_cursor=0,
        _entity_detector_revisions={})
    frame = preprocess_frame(CapturedFrame(1, "ep", 1.0, 1.0, data.getvalue(),
        source_format="png", source_scene_id="scene"))
    entities, _ = HybridHarness._process_visual_entity_frame(harness, frame)
    assert entities
    assert entities[0]["provisional"] is True
    assert entities[0]["semantic_role"] == "unknown"
    assert entities[0]["source_observation_id"] == "frame:ep:1"
    assert entities[0]["appearance_signature"] == pytest.approx((245, 40, 25), abs=1)
    assert entities[0]["area"] > 0


def test_provisional_appearance_survives_id_reassociation_in_spatial_model():
    """CPU discoveries must carry the appearance evidence the spatial model needs."""
    from io import BytesIO
    import threading
    from harnesses.capabilities import CapabilityConfig
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.cpu.spatial import SpatialWorldModel
    from harnesses.hybrid import HybridHarness

    def captured(frame_id, x, timestamp):
        image = Image.new("RGB", (96, 64), (12, 18, 24))
        ImageDraw.Draw(image).rectangle((x, 22, x + 7, 29), fill=(245, 40, 25))
        data = BytesIO(); image.save(data, format="PNG")
        return preprocess_frame(CapturedFrame(frame_id, "ep", timestamp, timestamp,
            data.getvalue(), source_format="png", source_scene_id="scene"))

    tracker = AutonomousObjectTracker(min_area=5, max_objects=12, max_missed=0,
        max_match_distance_px=1)
    harness = SimpleNamespace(_entity_source_frame_cache={}, _entity_detection_results={},
        _entity_worker_lock=threading.RLock(), entity_worker=None,
        visual_entity_descriptions=[], visual_entity_trackers={}, scene_id="scene",
        lifecycle_manager=SimpleNamespace(state="active"),
        capabilities=CapabilityConfig(autonomous_object_discovery=True, entity_tracking=True),
        autonomous_object_tracker=tracker, explorer=SimpleNamespace(viewport=(96, 64)),
        entity_detector_budget=1, entity_detector_budget_s=.02, _entity_detector_cursor=0,
        _entity_detector_revisions={})
    first, _ = HybridHarness._process_visual_entity_frame(harness, captured(1, 15, 1.0))
    second, _ = HybridHarness._process_visual_entity_frame(harness, captured(2, 25, 1.2))
    first_target = max(first, key=lambda row: row.get("area", 0))
    second_target = max(second, key=lambda row: row.get("area", 0))
    assert first_target["track_id"] != second_target["track_id"]

    model = SpatialWorldModel(minimum_identity_observations=1)
    model.update_frame(Image.new("RGB", (96, 64)), observation_id="o1", episode_id="ep",
        scene_id="scene", timestamp_s=1.0, entities=[first_target])
    result = model.update_frame(Image.new("RGB", (96, 64)), observation_id="o2", episode_id="ep",
        scene_id="scene", timestamp_s=1.2, entities=[second_target],
        input_events=[{"event_id": "right", "input_dispatch_monotonic_s": 1.05,
                       "action": {"keys": ["ArrowRight"]}}])
    assert result.entities[second_target["track_id"]].previous_position is not None
    assert result.entities[second_target["track_id"]].velocity[0] > 0


def test_queued_provisional_detection_keeps_source_scene_instead_of_being_dropped():
    from io import BytesIO
    import threading
    from harnesses.capabilities import CapabilityConfig
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    image = Image.new("RGB", (48, 32), (12, 18, 24))
    ImageDraw.Draw(image).rectangle((16, 12, 22, 18), fill=(245, 40, 25))
    data = BytesIO(); image.save(data, format="PNG")
    harness = SimpleNamespace(
        _entity_source_frame_cache={}, _entity_detection_results={},
        _entity_worker_lock=threading.RLock(), entity_worker=None,
        visual_entity_descriptions=[], visual_entity_trackers={},
        scene_id="new-scene", lifecycle_manager=SimpleNamespace(state="active"),
        capabilities=CapabilityConfig(autonomous_object_discovery=True, entity_tracking=True),
        autonomous_object_tracker=AutonomousObjectTracker(),
        explorer=SimpleNamespace(viewport=(48, 32)), entity_detector_budget=1,
        entity_detector_budget_s=.02, _entity_detector_cursor=0,
        _entity_detector_revisions={})
    frame = preprocess_frame(CapturedFrame(9, "ep", 1.0, 1.0, data.getvalue(),
        source_format="png", source_scene_id="captured-scene"))
    entities, _ = HybridHarness._process_visual_entity_frame(harness, frame)
    assert entities
    assert all(row["scene_id"] == "captured-scene" for row in entities)


def test_object_tracker_stable_identity_motion_and_occlusion():
    description = VisualEntityDescription("orb", "target", ({"lower": [240, 0, 0], "upper": [255, 20, 20]},), min_area=4)
    tracker = ObjectTracker(max_distance=20, max_missed=2)
    first = Image.new("RGB", (64, 32), "black")
    ImageDraw.Draw(first).rectangle((5, 10, 10, 15), fill=(250, 0, 0))
    a = tracker.update(first, description, observation_id="o1", timestamp_s=1)[0]
    second = Image.new("RGB", (64, 32), "black")
    ImageDraw.Draw(second).rectangle((9, 10, 14, 15), fill=(250, 0, 0))
    b = tracker.update(second, description, observation_id="o2", timestamp_s=2)[0]
    assert b.track_id == a.track_id
    assert b.velocity[0] > 0
    empty = Image.new("RGB", (64, 32), "black")
    assert tracker.update(empty, description, observation_id="o3", timestamp_s=3)[0].missed_observations == 1
    tracker.update(empty, description, observation_id="o4", timestamp_s=4)
    assert not tracker.update(empty, description, observation_id="o5", timestamp_s=5)


def test_color_roi_expands_to_full_frame_and_reacquires_same_moving_identity():
    description = VisualEntityDescription("bot", "player",
        ({"lower": [220, 220, 220], "upper": [255, 255, 255]},),
        min_area=4, region=(0.0, 0.0, .25, .5))
    tracker = ObjectTracker(max_distance=32, max_missed=8)

    def frame(x=None):
        image = Image.new("RGB", (80, 40), "black")
        if x is not None:
            ImageDraw.Draw(image).rectangle((x, 10, x + 5, 15), fill="white")
        ImageDraw.Draw(image).rectangle((62, 28, 63, 29), fill="white")
        return image

    # The first ROI-grounded frame is visible and establishes identity.
    first = tracker.update(frame(4), description, observation_id="o1", timestamp_s=1)[0]
    # Two completed ROI misses enable bounded full-frame fallback.
    tracker.update(frame(30), description, observation_id="o2", timestamp_s=1.1)
    moved = tracker.update(frame(34), description, observation_id="o3", timestamp_s=1.2)[0]
    assert moved.track_id == first.track_id
    assert len(tracker.tracks) == 1
    assert moved.centroid[0] > first.centroid[0]
    assert moved.velocity[0] > 0
    assert moved.bbox == (34, 10, 40, 16)
    # A short disappearance retains identity internally; reappearance is
    # associated to the predicted location rather than assigned a new ID.
    tracker.update(frame(), description, observation_id="o4", timestamp_s=1.3)
    tracker.update(frame(), description, observation_id="o5", timestamp_s=1.4)
    returned = tracker.update(frame(42), description, observation_id="o6", timestamp_s=1.5)[0]
    assert returned.track_id == first.track_id
    assert returned.centroid[0] > moved.centroid[0]


def test_unique_strong_player_match_preserves_identity_after_fast_reacquisition():
    """A missed frame and fast displacement must not manufacture a new player ID."""
    from harnesses.cpu.perception import VisualComponent
    from harnesses.cpu.tracking import VisualTrack

    description = VisualEntityDescription("player", "player",
        recognition_method="template", template_threshold=.8)
    tracker = ObjectTracker(max_distance=32, max_missed=8)
    prior = VisualTrack("player-stable", "player", "player", (8, 8, 18, 18),
        (13.0, 13.0), (0.0, 0.0), .9, "frame-1", 10.0,
        missed_observations=1, last_frame_id=1)
    tracker.tracks[prior.track_id] = prior

    returned = tracker._associate([VisualComponent(100, (120, 40, 130, 50),
        (125.0, 45.0), .91, (120, 40))], description,
        "frame-2", 10.2, frame_id=2)

    assert len(returned) == 1
    assert returned[0].track_id == prior.track_id
    assert returned[0].centroid == (125.0, 45.0)
    assert returned[0].last_frame_id == 2


def test_component_roi_fallback_keeps_source_provenance():
    description = VisualEntityDescription("orb", "target",
        ({"lower": [240, 0, 0], "upper": [255, 20, 20]},),
        min_area=4, region=(0, 0, .25, 1))
    tracker = ObjectTracker()
    for index in range(2):
        image = Image.new("RGB", (80, 40), "black")
        ImageDraw.Draw(image).rectangle((50, 10, 55, 15), fill=(250, 0, 0))
        tracker.update(image, description, observation_id=f"o{index}",
                       timestamp_s=1 + index * .1)
    image = Image.new("RGB", (80, 40), "black")
    ImageDraw.Draw(image).rectangle((50, 10, 55, 15), fill=(250, 0, 0))
    tracks = tracker.update(image, description, observation_id="o2", timestamp_s=1.2,
                            frame_id=22)
    assert tracks and tracks[0].last_observation_id == "o2"
    assert tracks[0].last_frame_id == 22


def test_incomplete_color_detection_does_not_count_as_missed_observation():
    import time
    description = VisualEntityDescription("orb", "target",
        ({"lower": [240, 0, 0], "upper": [255, 20, 20]},), min_area=4)
    tracker = ObjectTracker()
    image = Image.new("RGB", (64, 32), "black")
    ImageDraw.Draw(image).rectangle((5, 10, 10, 15), fill=(250, 0, 0))
    first = tracker.update(image, description, observation_id="o1", timestamp_s=1)[0]
    tracker.update(image, description, observation_id="o2", timestamp_s=1.1,
        deadline_s=time.perf_counter() - 1)
    assert tracker.tracks[first.track_id].missed_observations == 0
    assert tracker._component_progress["orb"]["source_observation_id"] == "o2"


def test_edge_detector_rejects_components_far_larger_than_declared_object_bounds(monkeypatch):
    import harnesses.cpu.tracking as tracking_module
    from harnesses.cpu.perception import VisualComponent

    description = VisualEntityDescription("small_target", "target",
        min_area=10, max_area=1_000, region=None, shape="square",
        recognition_method="edges")
    tracker = ObjectTracker()
    monkeypatch.setattr(tracking_module, "connected_components",
        lambda *_args, **_kwargs: [VisualComponent(
            area=500, bbox=(0, 0, 100, 100), centroid=(50.0, 50.0))])
    result = tracker.update(Image.new("RGB", (100, 100), "black"), description,
        observation_id="obs", timestamp_s=1.0)
    assert result == []
    assert tracker.tracks == {}


def test_expired_color_detection_state_restarts_on_fresh_source_frame():
    import time
    description = VisualEntityDescription("orb", "target",
        ({"lower": [240, 0, 0], "upper": [255, 20, 20]},), min_area=4)
    tracker = ObjectTracker()
    first = Image.new("RGB", (64, 32), "black")
    ImageDraw.Draw(first).rectangle((5, 10, 10, 15), fill=(250, 0, 0))
    tracker.update(first, description, observation_id="old", timestamp_s=1,
        deadline_s=time.perf_counter() - 1)
    new = Image.new("RGB", (64, 32), "black")
    ImageDraw.Draw(new).rectangle((30, 10, 35, 15), fill=(250, 0, 0))
    tracks = tracker.update(new, description, observation_id="fresh", timestamp_s=1.7)
    assert tracks and tracks[0].last_observation_id == "fresh"


def test_failing_detector_advances_round_robin_cursor_and_keeps_other_results():
    from io import BytesIO
    from types import SimpleNamespace
    import threading
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    image = Image.new("RGB", (32, 24), "black")
    ImageDraw.Draw(image).rectangle((8, 8, 12, 12), fill=(250, 0, 0))
    data = BytesIO(); image.save(data, format="PNG")
    descriptions = [VisualEntityDescription(f"entity{i}", "target",
        ({"lower": [240, 0, 0], "upper": [255, 20, 20]},), min_area=1)
        for i in range(3)]
    class BadTracker:
        has_pending_search = False
        def update(self, *_args, **_kwargs): raise RuntimeError("fixture failure")
        def clear_pending(self): self.cleared = True
    good = ObjectTracker()
    harness = SimpleNamespace(visual_entity_descriptions=descriptions,
        visual_entity_trackers={"entity0": BadTracker(), "entity1": good, "entity2": ObjectTracker()},
        _entity_detection_results={}, _entity_worker_lock=threading.RLock(), entity_worker=None,
        scene_id="scene", lifecycle_manager=SimpleNamespace(state="active"),
        explorer=SimpleNamespace(viewport=(32, 24)), entity_detector_budget=1,
        entity_detector_budget_s=.05, _entity_detector_cursor=0)
    frame = preprocess_frame(CapturedFrame(1, "episode", 1.0, 1.0, data.getvalue(),
        source_format="png", source_scene_id="scene"))
    HybridHarness._process_visual_entity_frame(harness, frame)
    assert harness._entity_detector_cursor == 1
    # Next fair opportunity advances past the failed detector.
    HybridHarness._process_visual_entity_frame(harness, replace(frame, frame_id=2,
        captured_at_monotonic_s=1.1))
    assert harness._entity_detector_cursor == 2


def test_detector_slices_share_one_absolute_processing_deadline(monkeypatch):
    from io import BytesIO
    from types import SimpleNamespace
    import threading
    import harnesses.hybrid as hybrid_module
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    clock = [100.0]
    monkeypatch.setattr(hybrid_module.time, "perf_counter", lambda: clock[0])
    image = Image.new("RGB", (16, 16), "black")
    data = BytesIO(); image.save(data, format="PNG")
    descriptions = [VisualEntityDescription(f"d{i}", "target",
        ({"lower": [240, 0, 0], "upper": [255, 10, 10]},), min_area=1)
        for i in range(3)]
    seen_deadlines = []
    class SlowTracker:
        has_pending_search = False
        def update(self, *_args, deadline_s, **_kwargs):
            seen_deadlines.append(deadline_s)
            # Consume exactly this detector's allocation.
            clock[0] = deadline_s
            return []
    harness = SimpleNamespace(visual_entity_descriptions=descriptions,
        visual_entity_trackers={item.entity_type: SlowTracker() for item in descriptions},
        _entity_detection_results={}, _entity_worker_lock=threading.RLock(), entity_worker=None,
        scene_id="scene", lifecycle_manager=SimpleNamespace(state="active"),
        explorer=SimpleNamespace(viewport=(16, 16)), entity_detector_budget=3,
        entity_detector_budget_s=.012, _entity_detector_cursor=0,
        _entity_detector_revisions={})
    frame = preprocess_frame(CapturedFrame(1, "ep", 1.0, 1.0, data.getvalue(),
        source_format="png", source_scene_id="scene"))
    HybridHarness._process_visual_entity_frame(harness, frame)
    assert len(seen_deadlines) == 3
    assert seen_deadlines == pytest.approx([100.004, 100.008, 100.012])
    assert max(seen_deadlines) <= 100.012


def test_player_template_gets_majority_of_bounded_detector_budget(monkeypatch):
    from io import BytesIO
    from types import SimpleNamespace
    import threading
    import harnesses.hybrid as hybrid_module
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    clock = [200.0]
    monkeypatch.setattr(hybrid_module.time, "perf_counter", lambda: clock[0])
    image = Image.new("RGB", (16, 16), "black")
    data = BytesIO(); image.save(data, format="PNG")
    player = VisualEntityDescription("avatar", "player", recognition_method="template",
        template_region=(.25, .25, .25, .25), min_area=4)
    target = VisualEntityDescription("coin", "resource",
        ({"lower": [240, 0, 0], "upper": [255, 10, 10]},), min_area=1)
    deadlines = {}

    class Tracker:
        has_pending_search = False
        def __init__(self, kind): self.kind = kind
        def update(self, *_args, deadline_s, **_kwargs):
            deadlines[self.kind] = deadline_s - 200.0
            clock[0] = deadline_s
            return []

    harness = SimpleNamespace(visual_entity_descriptions=[target, player],
        visual_entity_trackers={"avatar": Tracker("player"), "coin": Tracker("target")},
        _entity_detection_results={}, _entity_worker_lock=threading.RLock(), entity_worker=None,
        scene_id="scene", lifecycle_manager=SimpleNamespace(state="active"),
        explorer=SimpleNamespace(viewport=(16, 16)), entity_detector_budget=2,
        entity_detector_budget_s=.012, _entity_detector_cursor=0, _entity_detector_revisions={})
    frame = preprocess_frame(CapturedFrame(1, "ep", 1.0, 1.0, data.getvalue(),
        source_format="png", source_scene_id="scene"))

    HybridHarness._process_visual_entity_frame(harness, frame)

    assert deadlines["player"] == pytest.approx(.009)
    assert deadlines["target"] == pytest.approx(.012)



def test_detector_skipped_at_overall_deadline_gets_next_round_robin_opportunity(monkeypatch):
    from io import BytesIO
    from types import SimpleNamespace
    import threading
    import harnesses.hybrid as hybrid_module
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    clock = [200.0]
    monkeypatch.setattr(hybrid_module.time, "perf_counter", lambda: clock[0])
    image = Image.new("RGB", (12, 12), "black")
    data = BytesIO(); image.save(data, format="PNG")
    descriptions = [VisualEntityDescription(f"d{i}", "target",
        ({"lower": [240, 0, 0], "upper": [255, 10, 10]},), min_area=1)
        for i in range(3)]
    calls = []
    class OverrunTracker:
        has_pending_search = False
        def __init__(self, name): self.name = name
        def update(self, *_args, deadline_s, **_kwargs):
            calls.append(self.name)
            clock[0] = 200.01
            return []
    harness = SimpleNamespace(visual_entity_descriptions=descriptions,
        visual_entity_trackers={item.entity_type: OverrunTracker(item.entity_type) for item in descriptions},
        _entity_detection_results={}, _entity_worker_lock=threading.RLock(), entity_worker=None,
        scene_id="scene", lifecycle_manager=SimpleNamespace(state="active"),
        explorer=SimpleNamespace(viewport=(12, 12)), entity_detector_budget=3,
        entity_detector_budget_s=.01, _entity_detector_cursor=0, _entity_detector_revisions={})
    frame = preprocess_frame(CapturedFrame(1, "ep", 1.0, 1.0, data.getvalue(),
        source_format="png", source_scene_id="scene"))
    HybridHarness._process_visual_entity_frame(harness, frame)
    assert calls == ["d0"]
    assert harness._entity_detector_cursor == 1
    # A new frame receives a new deadline and begins at the unserved position.
    clock[0] = 201.0
    HybridHarness._process_visual_entity_frame(harness, replace(frame, frame_id=2,
        captured_at_monotonic_s=1.1))
    assert calls[1] == "d1"


def test_tracker_reset_renews_identity_namespace():
    description = VisualEntityDescription("orb", "target",
        ({"lower": [240, 0, 0], "upper": [255, 20, 20]},), min_area=4)
    image = Image.new("RGB", (64, 32), "black")
    ImageDraw.Draw(image).rectangle((5, 10, 10, 15), fill=(250, 0, 0))
    tracker = ObjectTracker()
    first = tracker.update(image, description, observation_id="o1", timestamp_s=1)[0]
    tracker.reset()
    second = tracker.update(image, description, observation_id="o2", timestamp_s=2)[0]
    assert first.track_id != second.track_id


def test_entity_track_ids_do_not_collide_after_detector_replacement():
    description = VisualEntityDescription("orb", "target", (
        {"lower": [240, 0, 0], "upper": [255, 20, 20]},), min_area=4)
    image = Image.new("RGB", (64, 32), "black")
    ImageDraw.Draw(image).rectangle((5, 10, 10, 15), fill=(250, 0, 0))
    old = ObjectTracker()
    old_id = old.update(image, description, observation_id="o1", timestamp_s=1)[0].track_id
    # A materially changed detector installs a fresh tracker whose local counter
    # starts at one; its published ID must still be distinct from the old track.
    new = ObjectTracker()
    new_id = new.update(image, description, observation_id="o2", timestamp_s=2)[0].track_id
    assert old_id != new_id


def test_hybrid_rejects_cached_entity_results_from_replaced_detector():
    import time
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
    first = VisualEntityDescription("gem", "resource",
        color_ranges=({"lower": [200, 0, 0], "upper": [255, 50, 50]},),
        applicable_scenes=("scene",))
    harness.configure_visual_entities([first])
    old_revision = harness._entity_detector_revisions["gem"]
    changed = VisualEntityDescription("gem", "resource",
        color_ranges=({"lower": [0, 200, 0], "upper": [50, 255, 50]},),
        applicable_scenes=("scene",))
    harness.configure_visual_entities([changed])
    assert harness._entity_detector_revisions["gem"] != old_revision
    now = time.monotonic()
    harness._episode_id = "episode"
    harness.scene_id = "scene"
    harness._latest_observation_capture_time = now
    harness.entity_worker = SimpleNamespace(is_alive=True, episode_id="episode")
    harness._entity_detection_results["gem"] = [{
        "track_id": "old-gem", "entity_type": "gem", "semantic_role": "resource",
        "detector_revision": old_revision, "episode_id": "episode", "scene_id": "scene",
        "confidence": .9, "track_timestamp_s": now, "captured_at_monotonic_s": now,
        "centroid": (20, 20), "bbox": (10, 10, 30, 30), "velocity": (0, 0),
    }]
    assert harness._current_entity_evidence() == []


def test_hybrid_entity_results_combine_fresh_detector_snapshots(tmp_path):
    from io import BytesIO
    from types import SimpleNamespace
    import threading
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    image = Image.new("RGB", (80, 40), "black")
    draw = ImageDraw.Draw(image)
    draw.rectangle((8, 10, 14, 16), fill=(250, 0, 0))
    draw.rectangle((58, 10, 64, 16), fill=(0, 250, 0))
    source = tmp_path / "discovery.png"; image.save(source)
    red = VisualEntityDescription("red_item", "resource",
        ({"lower": [240, 0, 0], "upper": [255, 20, 20]},), min_area=4,
        applicable_lifecycle_states=("active",))
    green = VisualEntityDescription("green_item", "target",
        ({"lower": [0, 240, 0], "upper": [20, 255, 20]},), min_area=4,
        applicable_lifecycle_states=("active",))
    harness = SimpleNamespace(visual_entity_descriptions=[red, green],
        visual_entity_trackers={"red_item": ObjectTracker(), "green_item": ObjectTracker()},
        _entity_detection_results={}, _entity_worker_lock=threading.RLock(),
        entity_worker=None, scene_id="scene", lifecycle_manager=SimpleNamespace(state="active"),
        explorer=SimpleNamespace(viewport=(80, 40)), entity_detector_budget=1,
        entity_detector_budget_s=.1, _entity_detector_cursor=0)
    def captured(fid, ts):
        data = BytesIO(); image.save(data, format="PNG")
        return preprocess_frame(CapturedFrame(fid, "episode", ts, ts, data.getvalue(),
            source_format="png", source="test"))
    first, _ = HybridHarness._process_visual_entity_frame(harness, captured(1, 1.0))
    second, _ = HybridHarness._process_visual_entity_frame(harness, captured(2, 1.1))
    assert len(first) == 1
    assert {row["entity_type"] for row in second} == {"red_item", "green_item"}
    red_row = next(row for row in second if row["entity_type"] == "red_item")
    green_row = next(row for row in second if row["entity_type"] == "green_item")
    assert red_row["frame_id"] in {1, 2}
    assert green_row["frame_id"] in {1, 2}
    assert red_row["captured_at_monotonic_s"] == {1: 1.0, 2: 1.1}[red_row["frame_id"]]
    assert green_row["captured_at_monotonic_s"] == {1: 1.0, 2: 1.1}[green_row["frame_id"]]


def test_object_tracker_crop_offsets_and_edge_detection():
    image = Image.new("RGB", (80, 40), "black")
    ImageDraw.Draw(image).rectangle((40, 10, 49, 19), fill="white")
    description = VisualEntityDescription("player", "player", region=(.4, 0, .5, 1),
        recognition_method="edges", min_area=4)
    tracks = ObjectTracker().update(image, description, observation_id="o", timestamp_s=1)
    assert tracks
    assert 38 <= tracks[0].centroid[0] <= 53


def test_template_tracker_preserves_source_size_and_finds_multiple_instances(tmp_path):
    # A non-repeating patch avoids broad background matches. It is 20x12 in
    # discovery and appears twice at native size in a larger current frame.
    template = Image.new("RGB", (20, 12), "black")
    draw = ImageDraw.Draw(template)
    draw.rectangle((2, 2, 7, 8), fill="white")
    draw.line((12, 1, 18, 10), fill="white", width=2)
    path = tmp_path / "template.png"
    template.save(path)
    frame = Image.new("RGB", (100, 40), "black")
    frame.paste(template, (12, 8))
    frame.paste(template, (60, 8))
    description = VisualEntityDescription("target", "target", min_area=100,
        max_area=400, recognition_method="template", template_screenshot=str(path),
        template_region=(0, 0, 1, 1), template_threshold=.99)
    matches = ObjectTracker._template_matches(frame, description, 0, 0)
    assert len(matches) == 2
    assert {tuple(round(v) for v in match.centroid) for match in matches} == {
        (22, 14), (70, 14)}


def test_template_is_scaled_from_source_screenshot_to_detector_resolution(tmp_path):
    source = Image.new("RGB", (200, 100), "black")
    patch = Image.new("RGB", (50, 40), "black")
    draw = ImageDraw.Draw(patch)
    draw.rectangle((3, 4, 16, 18), fill="white")
    draw.line((27, 5, 45, 33), fill="white", width=3)
    source.paste(patch, (50, 20))
    path = tmp_path / "source-resolution.png"
    source.save(path)
    detector_patch = patch.resize((25, 20), Image.Resampling.BILINEAR)
    frame = Image.new("RGB", (100, 50), "black")
    frame.paste(detector_patch, (32, 14))
    description = VisualEntityDescription("scaled", "target", min_area=300,
        max_area=700, recognition_method="template", template_screenshot=str(path),
        template_region=(.25, .2, .25, .4), template_threshold=.9)
    matches = ObjectTracker._template_matches(frame, description, 0, 0,
        source_processing_size=(100, 50))
    assert any(abs(item.centroid[0] - 44.5) <= 2 and
               abs(item.centroid[1] - 24) <= 2 for item in matches)


def test_template_matching_keeps_multiple_objects_and_search_boundaries(tmp_path):
    template = Image.new("RGB", (12, 12), "black")
    draw = ImageDraw.Draw(template)
    draw.rectangle((1, 2, 4, 9), fill="white")
    draw.line((7, 1, 10, 10), fill="white", width=1)
    path = tmp_path / "boundary-multiple.png"
    template.save(path)
    frame = Image.new("RGB", (96, 64), "black")
    frame.paste(template, (0, 0))
    frame.paste(template, (84, 52))
    frame.paste(template, (40, 24))
    description = VisualEntityDescription("multi", "target", min_area=100,
        max_area=200, recognition_method="template", template_screenshot=str(path),
        template_region=(0, 0, 1, 1), template_threshold=.98)
    matches = ObjectTracker._template_matches(frame, description, 0, 0)
    centroids = [item.centroid for item in matches]
    for expected in ((6, 6), (90, 58), (46, 30)):
        assert any(abs(x - expected[0]) <= 1 and abs(y - expected[1]) <= 1
                   for x, y in centroids)


def test_r6_cavebots_core_template_reacquires_and_confirms_offscreen_absence():
    """Replay the registered Core detector against the exact R6 source frames."""
    from pathlib import Path
    import time

    evidence = (Path(__file__).resolve().parents[1] / "abti/f07" /
        "F07-20261205-entity-tracking-final-r6/episodes/"
        "F07-20261205-entity-tracking-final-r6_r01_cavebots/evidence")
    source = evidence / "frame_00000589.jpg"
    required_frames = (589, 993, 2020, 2244)
    if not all((evidence / f"frame_{frame_id:08d}.jpg").is_file()
               for frame_id in required_frames):
        pytest.skip("retained R6 Cavebots replay frames are unavailable")
    region = (.888, .485, .03, .045)
    description = VisualEntityDescription("core", "player", min_area=250,
        region=region, shape="roundish", recognition_method="template",
        max_area=2500, template_screenshot=str(source), template_region=region,
        template_threshold=.75)
    tracker = ObjectTracker()

    def replay(frame_id: int, timestamp: float):
        image = Image.open(evidence / f"frame_{frame_id:08d}.jpg").convert("RGB")
        image = image.resize((683, 384), Image.Resampling.BILINEAR)
        rows = []
        attempts = 0
        while attempts < 32:
            attempts += 1
            rows = tracker.update(image, description,
                observation_id=f"r6-frame-{frame_id}", timestamp_s=timestamp,
                scene_id="r6-cavebots-scene", frame_id=frame_id,
                deadline_s=time.perf_counter() + .004)
            if "core" not in tracker._template_progress:
                break
        assert attempts < 32, f"template search did not complete for frame {frame_id}"
        return rows

    first = replay(589, 371415.430693)
    core = next(row for row in first if row.last_frame_id == 589 and
                row.missed_observations == 0)
    core_id = core.track_id
    assert abs(core.centroid[0] - 616) < 5
    assert abs(core.centroid[1] - 194.5) < 5

    moved = replay(993, 371435.645420)
    core = next(row for row in moved if row.last_frame_id == 993 and
                row.missed_observations == 0)
    assert core.track_id == core_id
    assert core.last_observation_id == "r6-frame-993"
    assert core.last_timestamp_s == 371435.645420
    assert abs(core.centroid[0] - 239) < 5
    assert abs(core.centroid[1] - 194) < 5

    for frame_id, timestamp in ((2020, 371486.978645),
                                (2244, 371498.177487)):
        rows = replay(frame_id, timestamp)
        assert not any(row.last_frame_id == frame_id and
                       row.missed_observations == 0 for row in rows)
        retained = next(row for row in rows if row.track_id == core_id)
        assert retained.missed_observations >= 1


def test_confirmed_template_track_expands_beyond_initial_discovery_region(tmp_path):
    """The discovered ROI seeds a moving template; it must not pin the track."""
    source = Image.new("RGB", (100, 80), "gray")
    template = Image.new("RGB", (12, 12), "gray")
    draw = ImageDraw.Draw(template)
    draw.rectangle((1, 2, 4, 9), fill=(245, 240, 230))
    draw.line((7, 1, 10, 10), fill=(40, 120, 230), width=2)
    source.paste(template, (22, 20))
    path = tmp_path / "moving-player.png"
    source.save(path)
    description = VisualEntityDescription("player", "player", min_area=8,
        max_area=1000, recognition_method="template", template_screenshot=str(path),
        region=(.18, .18, .24, .24), template_region=(.22, .25, .12, .15),
        template_threshold=.92)
    tracker = ObjectTracker(max_distance=80)
    first = Image.new("RGB", (100, 80), "gray")
    first.paste(template, (22, 20))
    initial = tracker.update(first, description, observation_id="obs-1",
        timestamp_s=10.0, scene_id="scene", frame_id=1)
    assert len(initial) == 1
    assert initial[0].last_frame_id == 1
    assert "player" in tracker._template_global_search

    moved = Image.new("RGB", (100, 80), "gray")
    moved.paste(template, (58, 42))  # Outside the original normalized search region.
    current = tracker.update(moved, description, observation_id="obs-2",
        timestamp_s=10.2, scene_id="scene", frame_id=2)
    assert len(current) == 1
    assert current[0].track_id == initial[0].track_id
    assert current[0].last_observation_id == "obs-2"
    assert current[0].last_frame_id == 2
    assert current[0].centroid[0] > initial[0].centroid[0]
    assert current[0].velocity[0] > 0


def test_recent_player_template_uses_local_search_for_animated_sprite(tmp_path):
    """A fresh player track tolerates animation without weakening global search."""
    source = Image.new("RGB", (160, 90), "darkgreen")
    draw = ImageDraw.Draw(source)
    draw.ellipse((71, 34, 88, 50), fill=(210, 220, 235), outline=(30, 40, 50), width=2)
    draw.rectangle((76, 40, 83, 45), fill=(250, 210, 80))
    path = tmp_path / "animated-core.png"
    source.save(path)
    region = (70/160, 33/90, 20/160, 19/90)
    description = VisualEntityDescription("core", "player", min_area=100,
        max_area=600, region=region, shape="roundish", recognition_method="template",
        template_screenshot=str(path), template_region=region, template_threshold=.8)
    tracker = ObjectTracker(max_distance=32)
    initial = tracker.update(source, description, observation_id="core-1",
        timestamp_s=10, scene_id="scene", frame_id=1)
    assert len(initial) == 1

    # A small animated highlight change makes the global match weaker than
    # the declared threshold, but the uniquely matching player can be safely
    # reacquired using the bounded global fallback.
    animated = source.copy()
    ImageDraw.Draw(animated).rectangle((75, 39, 82, 45), fill=(30, 40, 50))
    # A first observation has no grounded template location to reuse; it may
    # use the global player fallback only when the best peak is distinctive.
    unprimed = ObjectTracker(max_distance=32).update(animated, description,
        observation_id="unprimed", timestamp_s=9.9, scene_id="scene", frame_id=0)
    assert unprimed == []
    global_progress = {"global_search": True}
    global_matches = ObjectTracker._template_matches(animated, description, 0, 0,
        progress=global_progress, source_processing_size=animated.size)
    assert len(global_matches) == 1
    assert global_progress["diagnostics"]["relaxed_player_match_accepted"] is True

    current = tracker.update(animated, description, observation_id="core-2",
        timestamp_s=10.2, scene_id="scene", frame_id=2)
    assert len(current) == 1
    assert current[0].track_id == initial[0].track_id
    assert current[0].last_observation_id == "core-2"
    assert current[0].last_frame_id == 2
    assert current[0].missed_observations == 0


def test_global_player_template_accepts_unique_animated_match_from_stale_region(tmp_path):
    """A source-grounded player template can reacquire a changed sprite globally."""
    import numpy as np

    if cv2 is None or np is None:
        pytest.skip("global template correlation requires OpenCV and NumPy")

    rng = np.random.default_rng(2)
    sprite = rng.integers(20, 240, size=(20, 20, 3), dtype=np.uint8)
    source = Image.new("RGB", (120, 100), "black")
    source.paste(Image.fromarray(sprite, "RGB"), (50, 40))
    template_path = tmp_path / "semantic-player.png"
    source.save(template_path)

    animated_sprite = sprite.copy()
    changed = rng.random((20, 20)) < .15
    animated_sprite[changed] = 255 - animated_sprite[changed]
    current = Image.new("RGB", (120, 100), "black")
    current.paste(Image.fromarray(animated_sprite, "RGB"), (82, 66))
    description = VisualEntityDescription("player", "player", min_area=100,
        max_area=1000, region=None, recognition_method="template",
        template_screenshot=str(template_path),
        template_region=(50/120, 40/100, 20/120, 20/100), template_threshold=.8)

    tracker = ObjectTracker(max_distance=48)
    tracks = tracker.update(current, description, observation_id="current",
        timestamp_s=2.0, scene_id="scene", frame_id=20, deadline_s=time.perf_counter() + 1.0)

    assert len(tracks) == 1
    assert tracks[0].semantic_role == "player"
    assert tracks[0].last_observation_id == "current"
    assert tracks[0].centroid == pytest.approx((92.0, 76.0), abs=2.0)
    assert tracker.last_search_diagnostics["search_mode"] == "global"
    assert tracker.last_search_diagnostics["relaxed_player_match_accepted"] is True


def test_global_player_template_rejects_two_equally_plausible_matches(tmp_path):
    import time
    import numpy as np

    if cv2 is None or np is None:
        pytest.skip("global template correlation requires OpenCV and NumPy")
    rng = np.random.default_rng(4)
    sprite = rng.integers(20, 240, size=(20, 20, 3), dtype=np.uint8)
    source = Image.new("RGB", (120, 100), "black")
    source.paste(Image.fromarray(sprite, "RGB"), (50, 40))
    path = tmp_path / "ambiguous-player.png"
    source.save(path)
    current = Image.new("RGB", (120, 100), "black")
    current.paste(Image.fromarray(sprite, "RGB"), (15, 15))
    current.paste(Image.fromarray(sprite, "RGB"), (82, 66))
    description = VisualEntityDescription("player", "player", min_area=100,
        max_area=1000, region=None, recognition_method="template",
        template_screenshot=str(path),
        template_region=(50/120, 40/100, 20/120, 20/100), template_threshold=.8)

    tracker = ObjectTracker(max_distance=48)
    tracks = tracker.update(current, description, observation_id="ambiguous",
        timestamp_s=2.0, scene_id="scene", frame_id=20,
        deadline_s=time.perf_counter() + 1.0)

    assert tracks == []
    assert tracker.last_search_diagnostics["relaxed_player_match_rejected_reason"] == "ambiguous_global_match"


def test_global_player_reacquisition_becomes_stationary_spatial_identity(tmp_path):
    import numpy as np
    from harnesses.cpu.spatial import SpatialWorldModel

    if cv2 is None or np is None:
        pytest.skip("global template correlation requires OpenCV and NumPy")
    rng = np.random.default_rng(8)
    sprite = rng.integers(20, 240, size=(20, 20, 3), dtype=np.uint8)
    source = Image.new("RGB", (120, 100), "black")
    source.paste(Image.fromarray(sprite, "RGB"), (50, 40))
    path = tmp_path / "stationary-player.png"
    source.save(path)
    current = Image.new("RGB", (120, 100), "black")
    current.paste(Image.fromarray(sprite, "RGB"), (82, 66))
    description = VisualEntityDescription("player", "player", min_area=100,
        max_area=1000, region=None, recognition_method="template",
        template_screenshot=str(path),
        template_region=(50/120, 40/100, 20/120, 20/100), template_threshold=.8)
    tracker = ObjectTracker(max_distance=48)
    tracks = tracker.update(current, description, observation_id="obs-1",
        timestamp_s=4.0, scene_id="scene", frame_id=1,
        deadline_s=time.perf_counter() + 1.0)
    assert len(tracks) == 1
    track = tracks[0]
    world = SpatialWorldModel()
    first = world.update_frame(current, observation_id="obs-1", episode_id="ep",
        scene_id="scene", timestamp_s=4.0, entities=[{
            "track_id": track.track_id, "semantic_role": track.semantic_role,
            "centroid": track.centroid, "confidence": track.confidence,
            "captured_at_monotonic_s": track.last_timestamp_s,
            "source_observation_id": track.last_observation_id,
        }])
    assert first.player_track_id == track.track_id
    second = world.update_frame(current, observation_id="obs-2", episode_id="ep",
        scene_id="scene", timestamp_s=4.2, entities=[{
            "track_id": track.track_id, "semantic_role": "unknown",
            "centroid": track.centroid, "confidence": track.confidence,
            "captured_at_monotonic_s": 4.2,
            "source_observation_id": "obs-2",
        }])
    assert second.player_track_id == track.track_id
    assert second.player_identity_confidence >= .6


def test_large_global_player_search_downscales_work_and_restores_viewport_coordinates(tmp_path):
    import numpy as np

    if cv2 is None or np is None:
        pytest.skip("global template correlation requires OpenCV and NumPy")
    rng = np.random.default_rng(12)
    sprite = rng.integers(20, 240, size=(50, 50, 3), dtype=np.uint8)
    source = Image.new("RGB", (1600, 1000), "black")
    source.paste(Image.fromarray(sprite, "RGB"), (60, 50))
    path = tmp_path / "large-player-source.png"
    source.save(path)
    current = Image.new("RGB", (1600, 1000), "black")
    current.paste(Image.fromarray(sprite, "RGB"), (1200, 800))
    description = VisualEntityDescription("player", "player", min_area=500,
        max_area=5000, region=None, recognition_method="template",
        template_screenshot=str(path),
        template_region=(60/1600, 50/1000, 50/1600, 50/1000), template_threshold=.8)

    tracker = ObjectTracker(max_distance=96)
    tracks = tracker.update(current, description, observation_id="large-frame",
        timestamp_s=2.0, scene_id="scene", frame_id=20,
        deadline_s=time.perf_counter() + 2.0)

    assert len(tracks) == 1
    assert tracks[0].centroid == pytest.approx((1225, 825), abs=4)
    assert tracker.last_search_diagnostics["processing_scale"] == pytest.approx([.4, .4])
    assert tracker.last_search_diagnostics["processing_size"] == [640, 400]
    assert tracker.last_search_diagnostics["match_scale_count"] == 1


def test_missing_player_search_region_is_classified_as_global_search(tmp_path):
    """A stale source ROI removed for safety must not masquerade as a seed ROI."""
    import time

    source = Image.new("RGB", (80, 60), "black")
    ImageDraw.Draw(source).rectangle((20, 20, 34, 39), fill="yellow")
    path = tmp_path / "player-seed.png"
    source.save(path)
    description = VisualEntityDescription("player", "player", min_area=20,
        max_area=400, region=None, recognition_method="template",
        template_screenshot=str(path), template_region=(.25, 1/3, .2, 1/3),
        template_threshold=.8)
    tracker = ObjectTracker()

    tracker._update_impl(source, description, observation_id="obs", timestamp_s=1.0,
        scene_id="scene", deadline_s=time.perf_counter() - 1.0, frame_id=1)

    assert tracker._template_progress["player"]["global_search"] is True


def test_native_player_global_reacquisition_uses_python_fallback_threshold(tmp_path, monkeypatch):
    import numpy as np
    import harnesses.cpu.tracking as tracking_module

    if tracking_module.cv2 is None or tracking_module.np is None:
        pytest.skip("OpenCV/NumPy native template path is unavailable")
    source = Image.new("RGB", (80, 80), "black")
    draw = ImageDraw.Draw(source)
    draw.ellipse((28, 28, 47, 47), fill=(220, 230, 240), outline=(20, 30, 40), width=2)
    draw.rectangle((34, 35, 41, 40), fill=(245, 205, 80))
    path = tmp_path / "player-global-template.png"
    source.save(path)
    description = VisualEntityDescription("player", "player", region=(0, 0, 1, 1),
        recognition_method="template", min_area=64, max_area=1000,
        template_screenshot=str(path), template_region=(.35, .35, .3, .3),
        template_threshold=.72)

    def near_match(source_pixels, template_pixels, _method):
        response = np.zeros((source_pixels.shape[0] - template_pixels.shape[0] + 1,
            source_pixels.shape[1] - template_pixels.shape[1] + 1), dtype=np.float32)
        response[response.shape[0] // 2, response.shape[1] // 2] = .95
        return response

    monkeypatch.setattr(tracking_module.cv2, "matchTemplate", near_match)
    tracker = ObjectTracker()
    tracker._template_global_search.add("player")
    tracks = tracker.update(source, description, observation_id="current",
        timestamp_s=1.0, scene_id="scene", frame_id=1,
        deadline_s=__import__("time").perf_counter() + 1.0)
    assert len(tracks) == 1
    assert tracks[0].last_frame_id == 1


def test_template_geometry_is_not_rejected_by_component_area_limits(tmp_path):
    source = Image.new("RGB", (64, 64), "black")
    draw = ImageDraw.Draw(source)
    draw.ellipse((24, 24, 39, 39), fill=(225, 230, 240), outline=(20, 30, 40), width=2)
    draw.rectangle((29, 29, 34, 34), fill=(245, 205, 80))
    path = tmp_path / "padded-template-source.png"
    source.save(path)
    description = VisualEntityDescription("player", "player", region=(.25, .25, .25, .25),
        recognition_method="template", min_area=400, max_area=400,
        template_screenshot=str(path), template_region=(.25, .25, .25, .25),
        template_threshold=.8)
    tracks = ObjectTracker().update(source, description, observation_id="source",
        timestamp_s=1.0, scene_id="scene", frame_id=1)
    assert len(tracks) == 1
    assert tracks[0].last_frame_id == 1


def test_resumed_local_template_search_keeps_source_frame_roi_and_offset(tmp_path,
                                                                       monkeypatch):
    """A moving prediction cannot change coordinates of an in-flight scan."""
    source = Image.new("RGB", (683, 384), "darkgreen")
    draw = ImageDraw.Draw(source)
    draw.ellipse((321, 176, 339, 194), fill=(220, 230, 240),
                 outline=(25, 35, 45), width=2)
    draw.rectangle((327, 181, 333, 188), fill=(245, 205, 80))
    template_path = tmp_path / "moving-core.png"
    source.save(template_path)
    template_region = (321/683, 176/384, 19/683, 19/384)
    description = VisualEntityDescription("core", "player", min_area=100,
        max_area=600, region=template_region, shape="roundish",
        recognition_method="template", template_screenshot=str(template_path),
        template_region=template_region, template_threshold=.75)
    tracker = ObjectTracker(max_distance=48)
    first = tracker.update(source, description, observation_id="seed",
        timestamp_s=1.0, scene_id="scene", frame_id=1)
    assert first

    # Force the next local scan to yield, then move the track prediction before
    # the same source frame is resumed on a later decision.
    tracker.tracks[first[0].track_id].centroid = (335.0, 185.0)
    tracker.tracks[first[0].track_id].velocity = (15.0, 0.0)
    monkeypatch.setattr(ObjectTracker, "_template_matches",
        staticmethod(lambda image, description, offset_x, offset_y, deadline_s=None,
                     progress=None, source_processing_size=None,
                     template_source_cache=None: []))
    tracker.update(source, description, observation_id="source-search",
        timestamp_s=1.2, scene_id="scene", frame_id=2)
    progress = tracker._template_progress.get("core")
    assert progress is not None
    original_offset = (progress["source_offset_x"], progress["source_offset_y"])
    assert progress["source_frame_id"] == 2

    # A new predicted position would choose another crop. Resume the pending
    # transaction and verify that its original coordinate origin is retained.
    tracker.tracks[first[0].track_id].centroid = (380.0, 185.0)
    tracker.tracks[first[0].track_id].velocity = (30.0, 0.0)
    tracker.update(source, description, observation_id="later-decision",
        timestamp_s=1.4, scene_id="scene", frame_id=3)
    resumed = tracker._template_progress.get("core")
    assert resumed is not None
    assert resumed["source_frame_id"] == 2
    assert (resumed["source_offset_x"], resumed["source_offset_y"]) == original_offset
    assert resumed["source_observation_id"] == "source-search"


def test_template_expands_search_after_delayed_discovery_misses(tmp_path):
    source = Image.new("RGB", (100, 80), "gray")
    template = Image.new("RGB", (12, 12), "gray")
    draw = ImageDraw.Draw(template)
    draw.rectangle((1, 1, 4, 9), fill="white")
    draw.line((7, 1, 10, 10), fill=(30, 90, 230), width=2)
    source.paste(template, (22, 20))
    path = tmp_path / "delayed-discovery.png"
    source.save(path)
    description = VisualEntityDescription("player", "player", min_area=8,
        max_area=1000, recognition_method="template", template_screenshot=str(path),
        region=(.18, .18, .24, .24), template_region=(.22, .25, .12, .15),
        template_threshold=.92)
    tracker = ObjectTracker(max_distance=80)
    for index, timestamp in ((1, 10.0), (2, 10.2)):
        empty = Image.new("RGB", (100, 80), "gray")
        assert tracker.update(empty, description, observation_id=f"miss-{index}",
            timestamp_s=timestamp, scene_id="scene", frame_id=index) == []
    assert "player" in tracker._template_global_search
    moved = Image.new("RGB", (100, 80), "gray")
    moved.paste(template, (58, 42))
    detected = tracker.update(moved, description, observation_id="reacquired",
        timestamp_s=10.4, scene_id="scene", frame_id=3)
    assert len(detected) == 1
    assert detected[0].last_frame_id == 3
    assert detected[0].centroid[0] > 60


def test_template_and_edge_shape_filters_allow_detector_appropriate_geometry():
    from harnesses.cpu.perception import VisualComponent

    # Template crops include small amounts of surrounding background; their
    # declared shape applies to the detected box geometry, not pixel fill.
    template_component = VisualComponent(250, (0, 0, 20, 15), (10, 7.5), .9, (0, 0))
    assert ObjectTracker._shape_matches(template_component, "roundish", require_fill=False)
    # Edge masks naturally have low fill inside a square object's bounding box.
    edge_component = VisualComponent(60, (0, 0, 20, 20), (10, 10), .9, (0, 0))
    assert ObjectTracker._shape_matches(edge_component, "square", require_fill=False)
    assert not ObjectTracker._shape_matches(edge_component, "square", require_fill=True)


def test_entity_worker_discards_frame_from_obsolete_capture_scene(tmp_path):
    from io import BytesIO
    from types import SimpleNamespace
    import threading
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    image = Image.new("RGB", (32, 24), "black")
    data = BytesIO(); image.save(data, format="PNG")
    frame = preprocess_frame(CapturedFrame(1, "episode", 1.0, 1.0, data.getvalue(),
        source_format="png", source_scene_id="old-scene", source_lifecycle_state="active"))
    assert frame.source_scene_id == "old-scene"
    assert frame.source_lifecycle_state == "active"
    description = VisualEntityDescription("object", "target", min_area=1)
    harness = SimpleNamespace(visual_entity_descriptions=[description],
        visual_entity_trackers={"object": ObjectTracker()}, _entity_detection_results={},
        _entity_worker_lock=threading.RLock(), entity_worker=None, scene_id="new-scene",
        lifecycle_manager=SimpleNamespace(state="active"), explorer=SimpleNamespace(viewport=(32, 24)),
        entity_detector_budget=2, entity_detector_budget_s=.02, _entity_detector_cursor=0)
    entities, _ = HybridHarness._process_visual_entity_frame(harness, frame)
    assert entities == []
    assert harness._entity_detection_results == {}


def test_entity_freshness_uses_original_source_observation_timestamp():
    import time
    from harnesses.hybrid import HybridHarness
    now = time.monotonic()
    row = {"captured_at_monotonic_s": now - .7}
    assert not HybridHarness._entity_row_is_fresh(row, now)
    row["captured_at_monotonic_s"] = now - .2
    assert HybridHarness._entity_row_is_fresh(row, now)


def test_pending_template_searches_leave_round_robin_detector_slots():
    from io import BytesIO
    from types import SimpleNamespace
    import threading
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    image = Image.new("RGB", (32, 24), "black")
    data = BytesIO(); image.save(data, format="PNG")
    descriptions = [VisualEntityDescription(f"entity{i}", "target", min_area=1)
        for i in range(6)]
    calls = {item.entity_type: 0 for item in descriptions}
    class FakeTracker:
        def __init__(self, pending=False):
            self._template_progress = {"pending": {"source_timestamp_s": 1.0}} if pending else {}
        def update(self, _image, description, **_kwargs):
            calls[description.entity_type] += 1
            return []
    harness = SimpleNamespace(visual_entity_descriptions=descriptions,
        visual_entity_trackers={item.entity_type: FakeTracker(item.entity_type == "entity5")
            for item in descriptions}, _entity_detection_results={},
        _entity_worker_lock=threading.RLock(), entity_worker=None, scene_id="scene",
        lifecycle_manager=SimpleNamespace(state="active"), explorer=SimpleNamespace(viewport=(32, 24)),
        entity_detector_budget=4, entity_detector_budget_s=.05, _entity_detector_cursor=0)
    frame = preprocess_frame(CapturedFrame(1, "episode", 1.0, 1.0, data.getvalue(),
        source_format="png", source_scene_id="scene", source_lifecycle_state="active"))
    HybridHarness._process_visual_entity_frame(harness, frame)
    assert calls["entity5"] == 1
    assert sum(calls[name] for name in calls if name != "entity5") >= 2
    assert harness._entity_detector_cursor != 0


def test_player_template_receives_a_bounded_detector_slot_even_when_round_robin_advances():
    from io import BytesIO
    from types import SimpleNamespace
    import threading
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    image = Image.new("RGB", (32, 24), "black")
    data = BytesIO(); image.save(data, format="PNG")
    descriptions = [
        VisualEntityDescription("player", "player", min_area=1,
            recognition_method="template", template_region=(0, 0, .2, .2)),
        VisualEntityDescription("enemy", "threat", min_area=1),
        VisualEntityDescription("pickup", "resource", min_area=1),
    ]
    calls = []
    class FakeTracker:
        has_pending_search = False
        def update(self, _image, description, **_kwargs):
            calls.append(description.entity_type)
            return []
    harness = SimpleNamespace(visual_entity_descriptions=descriptions,
        visual_entity_trackers={item.entity_type: FakeTracker() for item in descriptions},
        _entity_detection_results={}, _entity_worker_lock=threading.RLock(), entity_worker=None,
        scene_id="scene", lifecycle_manager=SimpleNamespace(state="active"),
        explorer=SimpleNamespace(viewport=(32, 24)), entity_detector_budget=1,
        entity_detector_budget_s=.05, _entity_detector_cursor=1,
        _entity_detector_revisions={})
    frame = preprocess_frame(CapturedFrame(1, "episode", 1.0, 1.0, data.getvalue(),
        source_format="png", source_scene_id="scene", source_lifecycle_state="active"))

    HybridHarness._process_visual_entity_frame(harness, frame)

    assert calls == ["player"]


def test_template_tracker_searches_beyond_first_256_positions(tmp_path):
    template = Image.new("RGB", (10, 10), "black")
    draw = ImageDraw.Draw(template)
    draw.rectangle((1, 1, 3, 7), fill="white")
    draw.line((6, 2, 8, 8), fill="white", width=1)
    path = tmp_path / "late-template.png"
    template.save(path)
    frame = Image.new("RGB", (120, 120), "black")
    frame.paste(template, (103, 103))
    description = VisualEntityDescription("late", "target", min_area=64,
        max_area=256, recognition_method="template", template_screenshot=str(path),
        template_region=(0, 0, 1, 1), template_threshold=.99)
    matches = ObjectTracker._template_matches(frame, description, 0, 0)
    assert any(abs(item.centroid[0] - 108) <= 1 and abs(item.centroid[1] - 108) <= 1
               for item in matches)


def test_template_search_resumes_after_deadline(tmp_path, monkeypatch):
    import time
    template = Image.new("RGB", (10, 10), "black")
    draw = ImageDraw.Draw(template); draw.rectangle((1, 1, 3, 7), fill="white")
    draw.line((6, 2, 8, 8), fill="white", width=1)
    source = Image.new("RGB", (120, 120), "black"); source.paste(template, (40, 40))
    path = tmp_path / "resume-template.png"; source.save(path)
    frame = Image.new("RGB", (120, 120), "black"); frame.paste(template, (103, 103))
    description = VisualEntityDescription("resume", "target", min_area=64,
        max_area=256, recognition_method="template", template_screenshot=str(path),
        template_region=(40/120, 40/120, 10/120, 10/120), template_threshold=.99)
    tracker = ObjectTracker()
    first = tracker.update(frame, description, observation_id="o1", timestamp_s=1,
        deadline_s=time.perf_counter() - 1)
    assert not first
    assert tracker._template_progress["resume"]["complete"] is False
    changed = Image.new("RGB", (120, 120), "black")
    changed.paste(template, (30, 30))
    matches = tracker.update(changed, description, observation_id="o2", timestamp_s=1.1,
        deadline_s=time.perf_counter() + 10)
    assert matches and any(abs(item.centroid[0]-108) <= 1 and abs(item.centroid[1]-108) <= 1
                           for item in matches)
    assert all(item.last_observation_id == "o1" for item in matches)
    assert "resume" not in tracker._template_progress


def test_template_search_discards_partial_results_from_stale_source_frame(tmp_path):
    import time
    template = Image.new("RGB", (10, 10), "black")
    ImageDraw.Draw(template).rectangle((1, 1, 8, 8), fill="white")
    source = Image.new("RGB", (120, 120), "black"); source.paste(template, (40, 40))
    path = tmp_path / "stale-template.png"; source.save(path)
    description = VisualEntityDescription("stale", "target", min_area=32,
        max_area=160, recognition_method="template", template_screenshot=str(path),
        template_region=(40/120, 40/120, 10/120, 10/120), template_threshold=.99)
    first = Image.new("RGB", (120, 120), "black"); first.paste(template, (100, 100))
    second = Image.new("RGB", (120, 120), "black"); second.paste(template, (20, 20))
    tracker = ObjectTracker()
    tracker.update(first, description, observation_id="old", timestamp_s=1,
        deadline_s=time.perf_counter()-1)
    matches = tracker.update(second, description, observation_id="new", timestamp_s=2,
        deadline_s=time.perf_counter()+10)
    assert matches
    assert all(item.last_observation_id == "new" for item in matches)
    assert any(abs(item.centroid[0]-25) <= 2 and abs(item.centroid[1]-25) <= 2
               for item in matches)


def test_template_search_completes_within_freshness_window_and_budget(tmp_path):
    import time
    template = Image.new("RGB", (16, 16), "black")
    draw = ImageDraw.Draw(template); draw.rectangle((2, 2, 5, 12), fill="white")
    source = Image.new("RGB", (512, 512), "black"); source.paste(template, (40, 40))
    path = tmp_path / "budgeted-template.png"; source.save(path)
    frame = Image.new("RGB", (512, 512), "black"); frame.paste(template, (400, 400))
    description = VisualEntityDescription("budgeted", "target", min_area=40,
        max_area=500, recognition_method="template", template_screenshot=str(path),
        template_region=(40/512, 40/512, 16/512, 16/512), template_threshold=.9)
    tracker = ObjectTracker()
    matches = []
    for index in range(13):
        matches = tracker.update(frame, description, observation_id=f"obs-{index}",
            timestamp_s=1.0 + index * .05, frame_id=index,
            deadline_s=time.perf_counter() + .012)
        if matches:
            break
    assert matches
    assert matches[0].last_observation_id == "obs-0"
    assert matches[0].last_frame_id == 0
    assert matches[0].last_timestamp_s == 1.0


def test_template_search_is_invalidated_on_scene_or_geometry_change(tmp_path):
    import time
    template = Image.new("RGB", (10, 10), "black")
    ImageDraw.Draw(template).rectangle((1, 1, 8, 8), fill="white")
    path = tmp_path / "scene-template.png"; template.save(path)
    description = VisualEntityDescription("scene_target", "target", min_area=32,
        max_area=160, recognition_method="template", template_screenshot=str(path),
        template_region=(0, 0, 1, 1), template_threshold=.99)
    tracker = ObjectTracker()
    first = Image.new("RGB", (120, 120), "black")
    tracker.update(first, description, observation_id="old", timestamp_s=1,
        scene_id="scene-a", deadline_s=time.perf_counter()-1)
    second = Image.new("RGB", (100, 100), "black")
    tracker.update(second, description, observation_id="new", timestamp_s=1.1,
        scene_id="scene-b", deadline_s=time.perf_counter()-1)
    progress = tracker._template_progress["scene_target"]
    assert progress["source_observation_id"] == "new"
    assert progress["source_scene_id"] == "scene-b"
    assert progress["source_geometry"][0] == (100, 100)


def test_invalid_template_search_region_terminates_instead_of_resuming(tmp_path):
    import time
    path = tmp_path / "valid-template.png"
    Image.new("RGB", (10, 10), "white").save(path)
    description = VisualEntityDescription("invalid", "target", min_area=1,
        recognition_method="template", template_screenshot=str(path),
        template_region=(0, 0, 1, 1), template_threshold=.9)
    tracker = ObjectTracker()
    result = tracker.update(Image.new("RGB", (6, 6), "black"), description,
        observation_id="small", timestamp_s=1, deadline_s=time.perf_counter()+1)
    assert result == []
    assert "invalid" not in tracker._template_progress
    empty_template = replace(description, entity_type="empty_template",
        template_region=(.2, .2, .01, .01))
    result = tracker.update(Image.new("RGB", (100, 100), "black"), empty_template,
        observation_id="empty", timestamp_s=2, deadline_s=time.perf_counter()+1)
    assert result == []
    assert "empty_template" not in tracker._template_progress


def test_uniform_template_color_matches_identical_region(tmp_path):
    template = Image.new("RGB", (12, 12), (90, 90, 90))
    path = tmp_path / "uniform.png"; template.save(path)
    frame = Image.new("RGB", (80, 60), "black"); frame.paste(template, (42, 27))
    description = VisualEntityDescription("uniform", "target", min_area=100,
        max_area=300, recognition_method="template", template_screenshot=str(path),
        template_region=(0, 0, 1, 1), template_threshold=.99)
    matches = ObjectTracker._template_matches(frame, description, 0, 0)
    assert any(abs(item.centroid[0]-48) <= 1 and abs(item.centroid[1]-33) <= 1
               for item in matches)


def test_visual_entity_discovery_contract_validates_evidence_and_applicability(tmp_path):
    path = tmp_path / "frame.png"
    Image.new("RGB", (20, 20), "black").save(path)
    row = {"entity_type": "enemy", "semantic_role": "threat", "source_observation_id": "o1",
        "visual_evidence": "red ship", "search_region": [0, 0, 1, 1],
        "recognition_method": "color", "min_area": 2, "max_area": 100,
        "applicability": {"lifecycle_states": ["active"]},
        "color_ranges": [{"lower": [200, 0, 0], "upper": [255, 60, 60]}]}
    desc = VisualEntityDescription.from_mapping(row, observation_id="o1", source_screenshot=str(path))
    assert desc.entity_type == "enemy" and desc.applicable_lifecycle_states == ("active",)
    with pytest.raises(ValueError, match="source observation"):
        VisualEntityDescription.from_mapping({**row, "source_observation_id": "old"},
            observation_id="o1", source_screenshot=str(path))


def test_player_discovery_may_distinguish_a_real_entity_from_the_cursor(tmp_path):
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    path = tmp_path / "frame.png"
    image = Image.new("RGB", (100, 80), "black")
    draw = ImageDraw.Draw(image)
    draw.ellipse((32, 34, 39, 41), fill=(180, 210, 225))
    draw.ellipse((34, 36, 37, 39), fill=(245, 220, 80))
    image.save(path)
    common = {"semantic_role": "player", "source_observation_id": "obs:4",
        "search_region": [.3, .4, .1, .15], "recognition_method": "template",
        "min_area": 10, "max_area": 300, "applicability": {"lifecycle_states": ["active"]},
        "template_region": [.3, .4, .1, .15]}
    grounded = {**common, "entity_type": "core_bot",
        "visual_evidence": "The controlled player is the silver Core bot, distinct from the cursor marker near the bottom."}
    cursor_claim = {**common, "entity_type": "cursor_player",
        "visual_evidence": "The cursor marker represents the player."}
    harness = SimpleNamespace(metrics={})
    accepted = HybridHarness._validate_visual_entity_discovery(harness,
        [grounded, cursor_claim], observation_id="obs:4", source_screenshot=str(path))
    assert [item.entity_type for item in accepted] == ["core_bot"]
    assert harness.metrics["visual_entity_validation_errors"][0]["entity_index"] == 1


def test_player_signature_learned_on_terminal_frame_remains_applicable_after_restart(tmp_path):
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    path = tmp_path / "terminal-player.png"
    image = Image.new("RGB", (100, 80), "black")
    draw = ImageDraw.Draw(image)
    draw.ellipse((32, 34, 39, 41), fill=(180, 210, 225))
    draw.ellipse((34, 36, 37, 39), fill=(245, 220, 80))
    image.save(path)
    raw = {"entity_type": "core_bot", "semantic_role": "player",
        "source_observation_id": "obs:success", "visual_evidence":
            "The controlled player is the silver Core bot, distinct from the cursor marker near the bottom.",
        "search_region": [.3, .4, .1, .15], "recognition_method": "template",
        "template_region": [.3, .4, .1, .15], "min_area": 10, "max_area": 300,
        "applicability": {"lifecycle_states": ["success"]}}

    accepted = HybridHarness._validate_visual_entity_discovery(SimpleNamespace(metrics={}),
        [raw], observation_id="obs:success", source_screenshot=str(path))

    assert len(accepted) == 1
    assert "active" in accepted[0].applicable_lifecycle_states
    assert "success" in accepted[0].applicable_lifecycle_states


def test_r10_source_grounded_player_responses_survive_role_wording_variants():
    """Player role comes from the schema; image/template evidence grounds it."""
    import json
    from pathlib import Path
    from harnesses.hybrid import HybridHarness

    artifact_dir = Path(__file__).parents[1] / "abti/f07/F07-20261205-entity-tracking-final-r10"
    screenshots = artifact_dir / "entity-discovery-source-screenshots"
    event_file = artifact_dir / "entity-discovery-request-response-events.jsonl"
    required_frames = (972, 1867)
    if not event_file.is_file() or not all(
            (screenshots / f"frame_{frame_id:08d}.jpg").is_file()
            for frame_id in required_frames):
        pytest.skip("retained R10 entity-discovery events or screenshots are unavailable")
    raw_responses = {}
    for line in event_file.read_text().splitlines():
        event = json.loads(line)
        payload = event.get("payload", {})
        if (event.get("event_type") == "model.response" and
                payload.get("request_type") == "entity_discovery"):
            raw_responses[payload["observation_id"]] = payload["raw_text"]

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
                            response_mode="v8.1b-coaching")
    cases = ((244, 972, (.517, .381), (560, 456)),
             (468, 1867, (.5, .5), (827, 460)))
    for observation_number, frame_id, pointer, expected in cases:
        observation_id = f"F07-20261205-entity-tracking-final-r10_r01_cavebots:{observation_number}"
        response = json.loads(raw_responses[observation_id])
        arguments = json.loads(response[0]["function"]["arguments"])
        players = [item for item in arguments["visual_entities"]
                   if item.get("semantic_role") == "player"]
        assert len(players) == 1
        screenshot = screenshots / f"frame_{frame_id:08d}.jpg"
        accepted = harness._validate_visual_entity_discovery(
            players, observation_id=observation_id, source_screenshot=str(screenshot),
            source_pointer_normalized=pointer)
        assert len(accepted) == 1
        assert accepted[0].semantic_role == "player"
        assert accepted[0].template_screenshot == str(screenshot)
        assert HybridHarness._player_description_semantically_grounded(accepted[0])


def test_r10_frame_552_source_grounded_definition_detects_and_absences_remain_absent():
    from pathlib import Path
    from harnesses.hybrid import HybridHarness

    screenshots = (Path(__file__).parents[1] /
        "abti/f07/F07-20261205-entity-tracking-final-r10/entity-discovery-source-screenshots")
    source = screenshots / "frame_00000552.jpg"
    frame_ids = (552, 972, 1867, 344, 756, 1220, 1624)
    if not all((screenshots / f"frame_{frame_id:08d}.jpg").is_file()
               for frame_id in frame_ids):
        pytest.skip("retained R10 source-grounding screenshots are unavailable")
    raw = {"entity_type": "visible_unit", "semantic_role": "player",
        "source_observation_id": "r10:552",
        "visual_evidence": "The public controls identify this round silver-blue unit with a yellow center as the player-controlled avatar, away from the cursor marker.",
        "search_region": [.61, .60, .07, .09], "recognition_method": "template",
        "template_region": [.630, .619, .024, .042], "template_threshold": .9,
        "min_area": 900, "max_area": 2600,
        "applicability": {"lifecycle_states": ["active"]}}
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
                            response_mode="v8.1b-coaching")
    accepted = harness._validate_visual_entity_discovery([raw], observation_id="r10:552",
        source_screenshot=str(source), source_pointer_normalized=(.5, .75))
    assert len(accepted) == 1
    harness.configure_visual_entities(accepted)
    assert harness.visual_entity_descriptions[0].entity_type == "visible_unit"

    detections = {}
    for frame_id in frame_ids:
        frame_path = screenshots / f"frame_{frame_id:08d}.jpg"
        rows = ObjectTracker._template_matches(Image.open(frame_path).convert("RGB"),
            accepted[0], 0, 0)
        detections[frame_id] = [row for row in rows
                                if row.confidence >= accepted[0].template_threshold]
    assert detections[552]
    assert detections[972]
    # The Core is outside the view in these source frames; they must not be
    # converted into fresh player detections by a global reacquisition search.
    for frame_id in (344, 756, 1220, 1624):
        assert not detections[frame_id]


def test_template_discovery_normalizes_area_bounds_to_include_the_template_crop(tmp_path):
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    path = tmp_path / "frame.png"
    image = Image.new("RGB", (100, 80), "black")
    draw = ImageDraw.Draw(image)
    draw.rectangle((30, 16, 49, 31), fill=(45, 100, 180))
    draw.ellipse((34, 18, 45, 29), fill=(230, 200, 60))
    image.save(path)
    raw = {"entity_type": "core", "semantic_role": "player",
        "source_observation_id": "obs:7", "visual_evidence": "The public controls identify the blue robot on the path as the controllable player character",
        "search_region": [.3, .2, .2, .2], "recognition_method": "template",
        "template_region": [.3, .2, .2, .2], "min_area": 20, "max_area": 100,
        "applicability": {"lifecycle_states": ["active"]}}
    harness = SimpleNamespace(metrics={})
    accepted = HybridHarness._validate_visual_entity_discovery(harness, [raw],
        observation_id="obs:7", source_screenshot=str(path))
    assert len(accepted) == 1
    assert accepted[0].min_area <= 320 <= accepted[0].max_area
    assert harness.metrics["visual_entity_definition_corrections"][0]["template_area"] == 320
    accepted = HybridHarness._validate_visual_entity_discovery(harness,
        [{**raw, "max_area": 400}], observation_id="obs:7", source_screenshot=str(path))
    assert len(accepted) == 1


def test_discovery_rejects_actionable_template_grounded_in_unreachable_ui_message():
    from pathlib import Path
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    source = Path(__file__).parent / "fixtures/f07/cavebots_unreachable_target_source.jpg"
    raw = {"entity_type": "stone_block", "semantic_role": "target",
        "source_observation_id": "cavebots:92",
        "visual_evidence": "A stone block that can be dug near the cursor.",
        "search_region": [.42, .48, .16, .12], "recognition_method": "template",
        "template_region": [.45, .51, .06, .06], "template_threshold": .8,
        "min_area": 20, "max_area": 2000,
        "applicability": {"lifecycle_states": ["active"]}}
    harness = SimpleNamespace(metrics={})

    accepted = HybridHarness._validate_visual_entity_discovery(harness, [raw],
        observation_id="cavebots:92", source_screenshot=str(source),
        public_instructions="Dig out from your Core's tunnel and build generators.")

    assert accepted == []
    assert "ui_text" in harness.metrics["visual_entity_validation_errors"][-1]["reason"]


def test_discovery_rejects_template_whose_source_pixels_conflict_with_description():
    from pathlib import Path
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    source = Path(__file__).parent / "fixtures/f07/cavebots_player_template_source.jpg"
    raw = {"entity_type": "red_crystal", "semantic_role": "resource",
        "source_observation_id": "cavebots:150",
        "visual_evidence": "A bright red crystal that can be collected.",
        "search_region": [.58, .38, .18, .18], "recognition_method": "template",
        "template_region": [.62, .43, .04, .04], "template_threshold": .8,
        "min_area": 4, "max_area": 2000,
        "applicability": {"lifecycle_states": ["active"]}}
    harness = SimpleNamespace(metrics={})

    accepted = HybridHarness._validate_visual_entity_discovery(harness, [raw],
        observation_id="cavebots:150", source_screenshot=str(source),
        public_instructions="Collect red crystals to increase the score.")

    assert accepted == []
    assert "template_evidence_color_mismatch" in harness.metrics[
        "visual_entity_validation_errors"][-1]["reason"]


def test_off_line_player_template_can_include_described_entity_and_context_colors():
    from pathlib import Path
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    source = Path(__file__).parent / "fixtures/f07/off_line_active_source.jpg"
    raw = {"entity_type": "line_rider", "semantic_role": "player",
        "source_observation_id": "off_line:active:146",
        "visual_evidence": "Small stacked black and blue rectangular entity centered over the vertical green line.",
        "search_region": [.46, .81, .10, .10], "recognition_method": "template",
        "template_region": [.472, .822, .055, .056], "template_threshold": .8,
        "min_area": 500, "max_area": 900,
        "applicability": {"lifecycle_states": ["active"]}}
    harness = SimpleNamespace(metrics={})

    accepted = HybridHarness._validate_visual_entity_discovery(harness, [raw],
        observation_id="off_line:active:146", source_screenshot=str(source),
        public_instructions="Use the arrow controls to steer. Collect blue healing pickups and avoid orange hazards.")

    assert len(accepted) == 1
    assert accepted[0].semantic_role == "player"


def test_resource_actionability_requires_matching_public_instruction_and_source_evidence(tmp_path):
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    path = tmp_path / "blue_pickup.png"
    image = Image.new("RGB", (64, 64), "black")
    ImageDraw.Draw(image).rectangle((24, 24, 40, 40), fill=(30, 130, 240))
    image.save(path)
    raw = {"entity_type": "blue_pickup", "semantic_role": "resource",
        "source_observation_id": "obs:blue",
        "visual_evidence": "A bright blue square is visible in the playfield.",
        "search_region": [.35, .35, .3, .3], "recognition_method": "template",
        "template_region": [.375, .375, .25, .25], "template_threshold": .8,
        "min_area": 4, "max_area": 1000,
        "applicability": {"lifecycle_states": ["active"]}}
    harness = SimpleNamespace(metrics={})

    accepted = HybridHarness._validate_visual_entity_discovery(harness, [raw],
        observation_id="obs:blue", source_screenshot=str(path),
        public_instructions="Use the arrow keys to move around the arena.")

    assert accepted == []
    assert "actionability_not_supported_by_source_and_public_instructions" in harness.metrics[
        "visual_entity_validation_errors"][-1]["reason"]


def test_template_tracker_rejects_luminance_only_false_player_match_from_retained_frames():
    from pathlib import Path
    from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription

    fixtures = Path(__file__).parent / "fixtures/f07"
    description = VisualEntityDescription("core", "player", min_area=300,
        max_area=8000, region=(.861, .181, .055, .068),
        recognition_method="template",
        template_screenshot=str(fixtures / "cavebots_player_template_source.jpg"),
        template_region=(.864, .186, .039, .057), template_threshold=.8,
        source_observation_id="cavebots:150",
        evidence="Purple armored rectangular unit with dark lower tracks near upper-right")
    tracker = ObjectTracker()
    tracker._template_global_search.add("core")
    false_source = Image.open(fixtures / "cavebots_false_player_match.jpg").convert("RGB")
    processing_frame = false_source.resize((683, 384), Image.Resampling.BILINEAR)

    detections = ObjectTracker._template_matches(processing_frame, description,
        0, 0, progress={"global_search": True},
        source_processing_size=(683, 384),
        template_source_cache=tracker._template_source_cache)

    assert detections == []


def test_player_discovery_rejects_not_visible_and_cursor_grounding(tmp_path):
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    path = tmp_path / "frame.png"
    image = Image.new("RGB", (100, 80), "black")
    draw = ImageDraw.Draw(image)
    draw.ellipse((32, 34, 39, 41), fill=(180, 210, 225))
    draw.ellipse((34, 36, 37, 39), fill=(245, 220, 80))
    image.save(path)
    common = {"entity_type": "core", "semantic_role": "player",
        "source_observation_id": "obs", "search_region": [.34, .87, .2, .027],
        "recognition_method": "color", "min_area": 2, "max_area": 100,
        "applicability": {"lifecycle_states": ["active"]},
        "color_ranges": [{"lower": [110, 95, 145], "upper": [190, 165, 220]}]}
    harness = SimpleNamespace(metrics={})
    accepted = HybridHarness._validate_visual_entity_discovery(harness,
        [{**common, "visual_evidence": "The Core is not discernible; use a clipped purple structure."}],
        observation_id="obs", source_screenshot=str(path))
    assert accepted == []
    pointer_rejected = HybridHarness._validate_visual_entity_discovery(harness,
        [{**common, "visual_evidence": "A bright marker is visible here."}],
        observation_id="obs", source_screenshot=str(path),
        source_pointer_normalized=(.5, .85))
    assert pointer_rejected == []
    ambiguous = HybridHarness._validate_visual_entity_discovery(harness,
        [{**common, "search_region": [.46, .63, .06, .09],
          "template_region": [.466, .64, .05, .075], "recognition_method": "template",
          "visual_evidence": "A four-cornered Core-like unit, distinct from the cursor marker below."}],
        observation_id="obs", source_screenshot=str(path),
        source_pointer_normalized=(.5, .75))
    assert ambiguous == []
    grounded = HybridHarness._validate_visual_entity_discovery(harness,
        [{**common, "search_region": [.3, .4, .15, .15],
          "recognition_method": "template", "template_region": [.32, .425, .08, .1],
          "visual_evidence": "The public controls identify the small silver-blue Core robot against the grass as the controllable player."}],
        observation_id="obs", source_screenshot=str(path),
        source_pointer_normalized=(.5, .85))
    assert len(grounded) == 1


def test_targeted_player_discovery_does_not_reset_healthy_actionable_definition():
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    existing = VisualEntityDescription("stone", "target", min_area=10,
        region=(.1, .1, .2, .2))
    harness.visual_entity_descriptions = [existing]
    player = VisualEntityDescription("core", "player", min_area=5,
        region=(.4, .4, .1, .1), recognition_method="template",
        template_screenshot="source.jpg", template_region=(.42, .42, .04, .04),
        source_observation_id="o1", evidence="visible player-controlled entity")
    replacement = VisualEntityDescription("stone", "target", min_area=10,
        region=(.3, .3, .2, .2))
    result = HybridHarness._preserve_satisfied_entity_definitions(
        harness, [replacement, player])
    assert result == [player]
    assert harness.metrics["visual_entity_definition_preserved"][0]["entity_types"] == ["stone"]


def test_untracked_role_accepts_new_source_grounded_definition_refinement():
    from harnesses.capabilities import CapabilityConfig
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching",
        capabilities=CapabilityConfig(entity_tracking=False))
    old = VisualEntityDescription("core", "player", min_area=100,
        max_area=1800, region=(.18, .07, .06, .04), shape="any",
        recognition_method="template", template_screenshot="frame-old.jpg",
        template_region=(.20, .08, .03, .03), evidence="Dark purple cluster at tunnel edge.",
        source_observation_id="episode:217")
    revised = VisualEntityDescription("core", "player", min_area=100,
        max_area=1800, region=(.49, .47, .05, .06), shape="roundish",
        recognition_method="template", template_screenshot="frame-new.jpg",
        template_region=(.50, .48, .03, .04), evidence="Silver-blue Core unit on open ground.",
        source_observation_id="episode:509")
    harness.visual_entity_descriptions = [old]

    assert harness._preserve_satisfied_entity_definitions([revised]) == [revised]
    assert harness.metrics["visual_entity_definition_refined"][-1] == {
        "entity_types": ["core"],
        "reason": "fresh_source_definition_without_tracking_evidence"}

    tracked = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching",
        capabilities=CapabilityConfig(entity_tracking=True))
    tracked.visual_entity_descriptions = [old]
    tracked._entity_detector_health["core"] = {
        "successful_searches": 1, "consecutive_empty_searches": 0,
        "runtime_errors": 0, "last_completed_at_monotonic_s": 10.0}
    assert tracked._preserve_satisfied_entity_definitions([revised]) == []


def test_entity_refinement_distinguishes_temporary_invisibility_from_failure():
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    color = ({"lower": [0, 150, 0], "upper": [80, 255, 80]},)
    player = VisualEntityDescription("avatar", "player", color_ranges=color,
        region=(.2, .2, .1, .1), evidence="visible controlled entity",
        source_observation_id="o1", recognition_method="template",
        template_screenshot="source.jpg", template_region=(.22, .22, .04, .04))
    target = VisualEntityDescription("object", "target", color_ranges=color,
        region=(.4, .2, .1, .1), evidence="visible actionable object",
        source_observation_id="o1")
    harness.visual_entity_descriptions = [player, target]
    harness._entity_detector_health["object"] = {
        "successful_searches": 0, "consecutive_empty_searches": 8,
        "runtime_errors": 0, "first_consecutive_empty_at_monotonic_s": 1.0,
        "last_completed_at_monotonic_s": 1.5,
    }
    assert not harness._entity_detector_has_persistent_failure("object")
    assert not harness._visual_entity_refinement_due()

    harness._entity_detector_health["object"]["last_completed_at_monotonic_s"] = 4.1
    assert harness._entity_detector_has_persistent_failure("object")
    assert harness._visual_entity_refinement_due()
    replacement = replace(target, region=(.35, .15, .2, .2))
    assert harness._preserve_satisfied_entity_definitions([replacement]) == [replacement]


def test_successfully_tracked_entity_is_not_refined_due_to_later_invisibility():
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    color = ({"lower": [0, 150, 0], "upper": [80, 255, 80]},)
    player = VisualEntityDescription("avatar", "player", color_ranges=color,
        region=(.2, .2, .1, .1), evidence="visible controlled entity",
        source_observation_id="o1", recognition_method="template",
        template_screenshot="source.jpg", template_region=(.22, .22, .04, .04))
    target = VisualEntityDescription("object", "target", color_ranges=color,
        region=(.4, .2, .1, .1), evidence="visible actionable object",
        source_observation_id="o1")
    harness.visual_entity_descriptions = [player, target]
    harness._entity_detector_health["object"] = {
        "successful_searches": 1, "consecutive_empty_searches": 50,
        "runtime_errors": 0, "first_consecutive_empty_at_monotonic_s": 1.0,
        "last_completed_at_monotonic_s": 10.0,
    }
    assert not harness._entity_detector_has_persistent_failure("object")
    assert not harness._visual_entity_refinement_due()


def test_entity_evidence_uses_causal_published_snapshot_not_future_worker_cache():
    import time
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
    description = VisualEntityDescription("bot", "player", min_area=1,
        applicable_scenes=("scene",), applicable_lifecycle_states=("active",))
    harness.configure_visual_entities([description])
    now = time.monotonic()
    harness._episode_id = "episode"
    harness.scene_id = "scene"
    harness._latest_observation_capture_time = now
    harness.lifecycle_manager.state = "active"
    published = {"track_id": "published-track", "entity_type": "bot",
        "semantic_role": "player", "detector_revision": harness._entity_detector_revisions["bot"],
        "episode_id": "episode", "scene_id": "scene", "confidence": .9,
        "missed_observations": 0, "captured_at_monotonic_s": now - .1,
        "track_timestamp_s": now - .1, "frame_id": 14, "observation_id": "episode:14",
        "centroid": (200, 120), "bbox": (190, 110, 210, 130), "velocity": (2, 0)}
    future = {**published, "track_id": "future-track",
        "captured_at_monotonic_s": now + .1, "track_timestamp_s": now + .1}
    calls = []
    harness.entity_worker = SimpleNamespace(is_alive=True,
        latest=lambda **kwargs: (calls.append(kwargs) or SimpleNamespace(payload=[published])))
    harness._entity_detection_results["bot"] = [future]

    evidence = harness._current_entity_evidence()
    assert [row["track_id"] for row in evidence] == ["published-track"]
    assert evidence[0]["frame_id"] == 14
    assert calls[0]["not_after_monotonic_s"] == now


def test_validated_player_template_remains_perceptually_applicable_while_lifecycle_uncertain():
    import time
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
    description = VisualEntityDescription("bot", "player",
        recognition_method="template", applicable_scenes=("scene",),
        applicable_lifecycle_states=("active",))
    harness.configure_visual_entities([description])
    now = time.monotonic()
    harness._episode_id = "episode"
    harness.scene_id = "scene"
    harness._latest_observation_capture_time = now
    harness.lifecycle_manager.state = "uncertain"
    published = {"track_id": "published-track", "entity_type": "bot",
        "semantic_role": "player", "detector_revision": harness._entity_detector_revisions["bot"],
        "episode_id": "episode", "scene_id": "scene", "confidence": .9,
        "missed_observations": 0, "captured_at_monotonic_s": now - .1,
        "track_timestamp_s": now - .1, "frame_id": 14, "observation_id": "episode:14",
        "centroid": (200, 120), "bbox": (190, 110, 210, 130), "velocity": (2, 0)}
    harness.entity_worker = SimpleNamespace(is_alive=True,
        latest=lambda **kwargs: SimpleNamespace(payload=[published]))

    evidence = harness._current_entity_evidence()

    assert [row["track_id"] for row in evidence] == ["published-track"]
    assert evidence[0]["semantic_role"] == "player"


def test_obstacle_is_a_canonical_discovery_role(tmp_path):
    path = tmp_path / "obstacle.png"
    Image.new("RGB", (20, 20), "black").save(path)
    row = {"entity_type": "wall", "semantic_role": "obstacle", "source_observation_id": "o1",
        "visual_evidence": "solid barrier", "search_region": [0, 0, 1, 1],
        "recognition_method": "color", "min_area": 2, "max_area": 100,
        "applicability": {}, "color_ranges": [{"lower": [0, 0, 0], "upper": [10, 10, 10]}]}
    assert VisualEntityDescription.from_mapping(row, observation_id="o1",
        source_screenshot=str(path)).semantic_role == "obstacle"


def test_survival_assessor_tracks_damage_threat_proximity_and_lifecycle():
    from harnesses.cpu.tracking import SurvivalAssessor, VisualTrack
    assessor = SurvivalAssessor()
    first = assessor.observe(episode_id="ep", timestamp_s=1, lifecycle_state="active",
        health_value=1.0, player_position=(0, 0), threats=[])
    threat = VisualTrack("t", "enemy", "threat", (50, 0, 60, 10), (55, 5),
                         (0, 0), .9, "o2", 2.0)
    second = assessor.observe(episode_id="ep", timestamp_s=2, lifecycle_state="active",
        health_value=.8, player_position=(0, 0), threats=[threat])
    assert second.health_loss and abs(second.health_delta + .2) < 1e-9
    assert not second.threat_closing
    closer = VisualTrack("t", "enemy", "threat", (25, 0, 35, 10), (30, 5),
                         (-25, 0), .9, "o3", 3.0)
    third = assessor.observe(episode_id="ep", timestamp_s=3, lifecycle_state="active",
        health_value=.8, player_position=(0, 0), threats=[closer])
    assert third.threat_closing
    dead = assessor.observe(episode_id="ep", timestamp_s=4, lifecycle_state="failure")
    assert dead.death_or_restart
    assert dead.active_survival_s == 2
    assert dead.current_survival_s == 0 and dead.death_count == 1


def test_survival_health_revision_resets_and_threat_identity_is_not_cross_compared():
    from harnesses.cpu.tracking import SurvivalAssessor, VisualTrack
    assessor = SurvivalAssessor()
    assessor.observe(episode_id="ep", timestamp_s=1, lifecycle_state="active",
        health_value=1, health_indicator_id="health", health_indicator_revision=1)
    reset = assessor.observe(episode_id="ep", timestamp_s=2, lifecycle_state="active",
        health_value=.2, health_indicator_id="health", health_indicator_revision=2)
    assert reset.health_delta is None
    first = VisualTrack("threat-a", "enemy", "threat", (0, 0, 1, 1), (10, 0), (0, 0), .9, "a", 3)
    second = VisualTrack("threat-b", "enemy", "threat", (0, 0, 1, 1), (2, 0), (0, 0), .9, "b", 4)
    assessor.observe(episode_id="ep", timestamp_s=3, lifecycle_state="active",
        player_position=(0, 0), threats=[first])
    changed = assessor.observe(episode_id="ep", timestamp_s=4, lifecycle_state="active",
        player_position=(0, 0), threats=[second])
    assert not changed.threat_closing
    assert changed.longest_survival_s >= changed.current_survival_s


def test_startup_recovery_is_not_counted_as_death_and_restart_resets_health():
    from harnesses.cpu.tracking import SurvivalAssessor
    assessor = SurvivalAssessor()
    startup = assessor.observe(episode_id="ep", timestamp_s=1,
        lifecycle_state="recovery", health_value=0)
    assert startup.death_count == 0 and not startup.death_or_restart
    active = assessor.observe(episode_id="ep", timestamp_s=2,
        lifecycle_state="active", health_value=.9, health_indicator_id="hp",
        health_indicator_revision=1)
    assert active.death_count == 0 and active.restart_count == 1
    failure = assessor.observe(episode_id="ep", timestamp_s=3,
        lifecycle_state="failure", health_value=0)
    repeated = assessor.observe(episode_id="ep", timestamp_s=3.2,
        lifecycle_state="failure", health_value=0)
    assert failure.death_count == 1 and repeated.death_count == 1
    recovered = assessor.observe(episode_id="ep", timestamp_s=4,
        lifecycle_state="active", health_value=.8, health_indicator_id="hp",
        health_indicator_revision=1)
    assert recovered.restart_count == 2 and recovered.health_delta is None
    assert recovered.health_loss is False


def test_obsolete_health_measurement_is_ignored_and_recovery_exhaustion_is_not_death():
    from harnesses.cpu.tracking import SurvivalAssessor
    assessor = SurvivalAssessor()
    assessor.observe(episode_id="ep", timestamp_s=10, lifecycle_state="active",
        health_value=.8, health_indicator_id="hp", health_indicator_revision=1)
    stale = assessor.observe(episode_id="ep", timestamp_s=9, lifecycle_state="active",
        health_value=.1, health_indicator_id="hp", health_indicator_revision=1)
    assert stale.health_delta is None and stale.death_count == 0
    exhausted = assessor.observe(episode_id="ep", timestamp_s=11,
        lifecycle_state="recovery_exhausted")
    assert exhausted.death_count == 0 and not exhausted.death_or_restart


def test_hybrid_configured_perception_feeds_cpu_candidates(tmp_path):
    import time
    from types import SimpleNamespace
    from harnesses.base import HarnessObservation
    from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
    from harnesses.hybrid import HybridHarness

    path = tmp_path / "frame.png"
    image = Image.new("RGB", (100, 100), "black")
    ImageDraw.Draw(image).rectangle((70, 40, 80, 50), fill=(250, 0, 0))
    image.save(path)
    explorer = AdaptiveExplorer(ExplorerConfig())
    explorer.viewport = (100, 100)
    explorer._allow_mouse = True
    explorer._allowed_keys = {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"}
    harness = SimpleNamespace(
        visual_entity_descriptions=[], visual_entity_trackers={}, explorer=explorer,
        metrics={}, strategic_state={},
        capabilities=SimpleNamespace(dynamic_cpu_candidates=True, semantic_learning=True),
        objective_reward_engine=SimpleNamespace(last_measurements=[], indicators={}),
        lifecycle_manager=SimpleNamespace(state="active"))
    captured_at = time.monotonic()
    observation = HarnessObservation(step_index=1, t=1, screenshot_path=path,
        episode_id="ep", observation_id="obs-1", captured_at_monotonic_s=captured_at)
    from harnesses.hybrid import adapt_v81_minimal_response
    discovery = adapt_v81_minimal_response({"visual_entities": [{
        "entity_type": "orb", "semantic_role": "resource", "source_observation_id": "obs-1",
        "visual_evidence": "red collectible", "search_region": [0, 0, 1, 1],
        "recognition_method": "color", "min_area": 4, "max_area": 500,
        "applicability": {"lifecycle_states": ["active"]},
        "color_ranges": [{"lower": [240, 0, 0], "upper": [255, 20, 20]}]}]},
        "entity_discovery", set())
    parsed = HybridHarness._validate_visual_entity_discovery(harness,
        discovery["visual_entities"], observation_id="obs-1", source_screenshot=str(path),
        request_id="request-1")
    HybridHarness.configure_visual_entities(harness, parsed)
    HybridHarness._update_visual_entity_candidates(harness, observation, "scene-1")
    assert any(item["action"]["action"] == "click" for item in explorer.action_candidates())


def test_stale_entity_worker_result_expires_dynamic_cpu_candidates():
    from io import BytesIO
    from types import SimpleNamespace
    from harnesses.base import HarnessObservation
    from harnesses.cpu import AdaptiveExplorer
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.hybrid import HybridHarness

    buffer = BytesIO()
    Image.new("RGB", (320, 120), "black").save(buffer, format="PNG")
    now = __import__("time").monotonic()
    frame = preprocess_frame(CapturedFrame(51, "stale-ep", now, now,
        buffer.getvalue(), source_format="png", source="test"))
    explorer = AdaptiveExplorer()
    explorer.viewport = (320, 120)
    explorer._base_candidates = [{"_candidate_key": "static", "action": {"keys": ["Space"]}}]
    explorer.candidates = [*explorer._base_candidates,
        {"_candidate_key": "entity:old", "action": {"action": "click", "x": 3, "y": 4}}]
    harness = SimpleNamespace(
        capabilities=SimpleNamespace(entity_tracking=True, dynamic_cpu_candidates=True,
            semantic_learning=True, reusable_behaviors=True),
        explorer=explorer, _entity_worker_enabled=True,
        entity_worker=SimpleNamespace(latest=lambda **kwargs: None),
        visual_entity_descriptions=[], visual_entity_trackers={},
        lifecycle_manager=SimpleNamespace(state="active"),
        objective_reward_engine=SimpleNamespace(last_measurements=[], indicators={}),
        strategic_state={}, _active_reusable_behavior=None)
    observation = HarnessObservation(step_index=1, t=1.0, visual_frame=frame,
        episode_id="stale-ep", captured_at_monotonic_s=now)
    HybridHarness._update_visual_entity_candidates(harness, observation, "scene-current")
    assert [row["_candidate_key"] for row in explorer.candidates] == ["static"]


def test_path_behavior_uses_in_memory_visual_frame_without_archive_path(monkeypatch):
    from io import BytesIO
    import time
    from harnesses.cpu import AdaptiveExplorer
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    import harnesses.cpu.behaviors as behaviors

    buffer = BytesIO()
    Image.new("RGB", (80, 40), "green").save(buffer, format="PNG")
    now = time.monotonic()
    frame = preprocess_frame(CapturedFrame(3, "path-ep", now, now, buffer.getvalue(),
        source_format="png", source="test"))
    seen = {}
    def fake_step(definition, **kwargs):
        seen.update(definition["parameters"])
        return {"keys": ["ArrowRight"]}
    monkeypatch.setattr(behaviors, "reusable_behavior_step", fake_step)
    explorer = AdaptiveExplorer()
    explorer._allowed_keys = {"ArrowRight"}
    explorer._base_candidates = []
    explorer.update_visual_candidates([], player_position=(10, 10), visual_frame=frame,
        screenshot_path=None, reusable_behavior={"behavior_type": "follow_path",
            "parameters": {"path_color_ranges": [{"lower": [0, 0, 0], "upper": [1, 1, 1]}]},
            "target_entity_type": None, "target_region": None})
    assert seen["image"].size == (80, 40)


def test_opencv_segmentation_and_components_match_pillow_reference(monkeypatch):
    import harnesses.cpu.perception as perception
    assert perception.cv2 is not None and perception.np is not None
    image = Image.new("RGB", (96, 64), (10, 20, 30))
    draw = ImageDraw.Draw(image)
    draw.rectangle((5, 7, 12, 14), fill=(220, 15, 20))
    draw.rectangle((40, 20, 55, 34), fill=(225, 10, 25))
    ranges = ({"lower": [200, 0, 0], "upper": [255, 40, 50]},)
    native_mask = perception.color_mask(image, ranges, rows_per_slice=13)
    native_components = perception.connected_components(native_mask, min_area=4)
    cv2_module, numpy_module = perception.cv2, perception.np
    monkeypatch.setattr(perception, "cv2", None)
    monkeypatch.setattr(perception, "np", None)
    pillow_mask = perception.color_mask(image, ranges, rows_per_slice=13)
    pillow_components = perception.connected_components(pillow_mask, min_area=4)
    assert native_mask.tobytes() == pillow_mask.tobytes()
    assert [(row.area, row.bbox) for row in native_components] == [
        (row.area, row.bbox) for row in pillow_components]
    monkeypatch.setattr(perception, "cv2", cv2_module)
    monkeypatch.setattr(perception, "np", numpy_module)


def test_resumed_and_expired_detector_work_is_accounted_once():
    import time
    description = VisualEntityDescription("red", "target",
        ({"lower": [200, 0, 0], "upper": [255, 20, 20]},), min_area=1)
    image = Image.new("RGB", (512, 384), "black")
    ImageDraw.Draw(image).rectangle((200, 100, 300, 200), fill=(240, 0, 0))
    tracker = ObjectTracker()
    tracker.update(image, description, observation_id="old", timestamp_s=10,
        frame_id=1, deadline_s=time.perf_counter()-1)
    assert tracker.has_pending_search
    tracker.update(image, description, observation_id="fresh", timestamp_s=10.7,
        frame_id=2, deadline_s=time.perf_counter()+.1)
    stats = tracker.processing_stats
    assert stats["resumed_slices"] == 1
    assert stats["expired_searches"] == 1
    assert stats["completed_searches"] == 1
    assert stats["processing_seconds"] >= stats["last_processing_seconds"]


def test_template_source_is_retained_across_path_eviction_and_track_identity(tmp_path):
    """A long-lived detector must not depend on its discovery screenshot path."""
    template = Image.new("RGB", (12, 12), "black")
    draw = ImageDraw.Draw(template)
    draw.rectangle((1, 1, 10, 10), fill=(30, 100, 220))
    draw.point((5, 5), fill="white")
    source = Image.new("RGB", (80, 48), "black")
    source.paste(template, (20, 16))
    source_path = tmp_path / "discovery.png"
    source.save(source_path)
    description = VisualEntityDescription("player", "player", min_area=30,
        recognition_method="template", template_screenshot=str(source_path),
        template_region=(.25, 1/3, .15, .25), template_threshold=.90)
    tracker = ObjectTracker(max_distance=32, max_missed=3)

    def viewport(x: int):
        frame = Image.new("RGB", (80, 48), "black")
        frame.paste(template, (x, 16))
        return frame

    first = tracker.update(viewport(22), description, observation_id="discover-1",
        timestamp_s=1.0, scene_id="scene", frame_id=10)
    assert first
    original_id = first[0].track_id
    source_path.unlink()
    moved = tracker.update(viewport(25), description, observation_id="discover-2",
        timestamp_s=1.1, scene_id="scene", frame_id=11)
    assert moved and moved[0].track_id == original_id
    assert moved[0].centroid[0] > first[0].centroid[0]
    assert tracker.last_search_diagnostics["outcome"] == "detected"


def test_r7_core_reacquires_after_global_match_score_falls_above_discovered_threshold():
    """Replay exact R7 frames where the player remained visible after misses."""
    from pathlib import Path
    import time

    evidence = (Path(__file__).resolve().parents[1] / "data/experiments/V1" /
        "F07-20261205-perception-opencv-r7/episodes/"
        "F07-20261205-perception-opencv-r7_r01_cavebots/evidence")
    if not evidence.is_dir():
        pytest.skip("Retained F07 R7 tracking frames are not available in this checkout")
    description = VisualEntityDescription("core", "player", min_area=300,
        max_area=1800, region=(.49, .45, .055, .09), shape="roundish",
        recognition_method="template",
        template_screenshot=str(evidence / "frame_00000512.jpg"),
        template_region=(.502, .484, .025, .037), template_threshold=.72)
    tracker = ObjectTracker(max_distance=64, max_missed=8)
    timestamps = {512: 384501.4569737911, 979: 384524.8240580559,
        1135: 384532.6275975704, 1183: 384535.0224471092}
    observed = {}
    for frame_id in (512, 979, 1135, 1183):
        with Image.open(evidence / f"frame_{frame_id:08d}.jpg") as source:
            frame = source.convert("RGB").resize((683, 384))
        rows = tracker.update(frame, description,
            observation_id=f"r7:{frame_id}", timestamp_s=timestamps[frame_id],
            scene_id="r7:scene", frame_id=frame_id,
            deadline_s=time.perf_counter() + 1.0)
        fresh = next((row for row in rows if row.missed_observations == 0), None)
        if fresh:
            observed[frame_id] = fresh
    assert 512 in observed and 1183 in observed
    # The intervening sampled frames show the same object hidden by the scene;
    # the last frame makes it visible at its original screen location again.
    assert observed[1183].track_id == observed[512].track_id
    assert abs(observed[1183].centroid[0] - 146.5) <= 3
    assert abs(observed[1183].centroid[1] - 181.0) <= 3
    assert tracker.last_search_diagnostics["match_threshold"] == .72
