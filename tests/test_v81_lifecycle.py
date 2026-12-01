from __future__ import annotations

from types import SimpleNamespace

from harnesses.base import HarnessObservation
from harnesses.lifecycle import RejectionFeedback, VisualLifecycleManager


def _features(digest: str, *, scene_change: bool = False, static: bool = False):
    return SimpleNamespace(perceptual_hash=digest, scene_change=scene_change, static=static)


def _observation(step: int, elapsed: float = 0.2):
    return HarnessObservation(step, elapsed * step, episode_id="ep", observation_id=f"ep:{step}")


def test_lifecycle_starts_from_public_instructions_and_verifies_fresh_transition():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    first = manager.observe(_observation(0), features=_features("title"),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
    assert first.state == "title"
    assert first.action == {"action": "press_key", "key": "Space", "duration": 0.05}
    retry = manager.observe(_observation(1), features=_features("title"),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
    assert retry.action == first.action
    active = manager.observe(_observation(2), features=_features("game", scene_change=True),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
    assert active.state == "active"
    assert active.action is None
    assert manager.metrics["successful_transitions"] == 1


def test_lifecycle_bounds_retries_and_marks_failed_recovery():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    decisions = [manager.observe(_observation(i), features=_features("same"),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
        for i in range(4)]
    assert [bool(item.action) for item in decisions] == [True, True, True, False]
    assert decisions[-1].recovery_failed
    assert manager.metrics["start_attempts"] == manager.MAX_ATTEMPTS
    assert manager.metrics["recovery_failures"] == 1


def test_lifecycle_recognizes_terminal_and_overlay_text():
    assert VisualLifecycleManager.classify_text("GAME OVER - press R to restart") == "failure"
    assert VisualLifecycleManager.classify_text("Level complete! Continue") == "success"
    assert VisualLifecycleManager.classify_text("Paused - press Escape to resume") == "overlay"
    assert VisualLifecycleManager.classify_text("Press Space to start") == "title"


def test_rejection_feedback_requires_dispatch_and_penalizes_only_same_scene_target():
    feedback = RejectionFeedback(enabled=True, suppression_s=30)
    action = {"action": "click", "x": 400, "y": 160, "candidate_id": "click-a"}
    assert feedback.observe("Can't dig here", action, scene_id="scene-1", now=1,
                            confirmed_dispatch=False) is None
    event = feedback.observe("Can't dig here", action, scene_id="scene-1", now=2,
                             confirmed_dispatch=True)
    assert event and event["candidate_id"] == "click-a"
    assert event["target_region"] == "5:2"
    assert feedback.penalties(scene_id="scene-1", now=3)["click-a"] > 0
    assert not feedback.penalties(scene_id="scene-2", now=3)
    assert not feedback.penalties(scene_id="scene-1", now=40)


def test_repeated_rejection_increases_penalty_and_scene_change_reconsiders():
    feedback = RejectionFeedback(enabled=True, suppression_s=30)
    action = {"action": "click", "x": 400, "y": 160, "candidate_id": "click-a"}
    feedback.observe("Can't dig here", action, scene_id="scene-1", now=1,
                    confirmed_dispatch=True)
    feedback.observe("Can't dig here", action, scene_id="scene-1", now=2,
                    confirmed_dispatch=True)
    penalty = feedback.penalties(scene_id="scene-1", now=3)["click-a"]
    assert penalty == 1.6
    feedback.scene_changed("scene-2")
    assert not feedback.penalties(scene_id="scene-1", now=3)
