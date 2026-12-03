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


def test_hybrid_configured_perception_feeds_cpu_candidates(tmp_path):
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
        objective_reward_engine=SimpleNamespace(last_measurements=[], indicators={}),
        lifecycle_manager=SimpleNamespace(state="active"))
    HybridHarness.configure_visual_entities(harness, [VisualEntityDescription(
        "orb", "resource", ({"lower": [240, 0, 0], "upper": [255, 20, 20]},), min_area=4)])
    observation = HarnessObservation(step_index=1, t=1, screenshot_path=path,
        episode_id="ep", observation_id="obs-1", captured_at_monotonic_s=1.0)
    HybridHarness._update_visual_entity_candidates(harness, observation, "scene-1")
    assert any(item["action"]["action"] == "click" for item in explorer.action_candidates())
