from PIL import Image, ImageDraw

from harnesses.cpu.tracking import ObjectTracker, VisualEntityDescription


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
