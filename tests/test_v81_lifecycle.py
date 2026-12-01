from __future__ import annotations

from types import SimpleNamespace
import asyncio
import time
from pathlib import Path

from PIL import Image

from catalog.games._base import GameDefinition, PlayerRole, RoleContext, RoleControls
from harnesses.actions import ActionContract
from harnesses.base import HarnessContext, HarnessObservation
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.hybrid import (HybridHarness, V81_RESPONSE_SCHEMA_VERSION,
    structured_response_schema, validate_visual_findings)
from harnesses.lifecycle import RejectionFeedback, VisualKnowledgeMemory, VisualLifecycleManager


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


def test_learned_lifecycle_signature_supplies_its_public_transition_action():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    item = {"kind": "lifecycle", "label": "title", "meaning": "Start menu",
        "signature_id": "title-1", "associated_action": "Enter"}
    result = manager.observe(_observation(0), features=_features("title"),
        visual_matches=[item], public_instructions="Start when ready",
        allowed_keys={"Enter"}, lifecycle_keys={"Enter"})
    assert result.state == "title"
    assert result.action["key"] == "Enter"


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


def test_vlm_visual_finding_schema_and_validation_are_explicit():
    schema = structured_response_schema(V81_RESPONSE_SCHEMA_VERSION, {"left", "space"})
    assert "visual_findings" in schema["required"]
    finding = {"kind": "lifecycle", "label": "title",
        "meaning": "Start menu is visible", "region": [0.1, 0.1, 0.8, 0.3],
        "visual_anchor": "large centered title text", "associated_action": "Space",
        "confidence": 0.9}
    valid = validate_visual_findings([finding], allowed_keys={"Space"})
    assert valid[0]["associated_action"] == "Space"
    invalid = dict(finding, associated_action="F12")
    try:
        validate_visual_findings([invalid], allowed_keys={"Space"})
    except ValueError as exc:
        assert "available public control" in str(exc)
    else:
        raise AssertionError("unknown visual action was accepted")


def test_vlm_learned_visual_signature_is_cpu_recognizable_without_ocr(tmp_path: Path):
    title = tmp_path / "title.png"
    replay = tmp_path / "title-replay.png"
    changed = tmp_path / "changed.png"
    image = Image.new("RGB", (64, 64), "black")
    for x in range(10, 54):
        for y in range(8, 24):
            image.putpixel((x, y), (255, 255, 255))
    image.save(title)
    image.save(replay)
    changed_image = Image.new("RGB", (64, 64), "black")
    changed_image.save(changed)
    memory = VisualKnowledgeMemory()
    signature = memory.learn(title, {"kind": "lifecycle", "label": "title",
        "meaning": "Start screen", "region": [0.1, 0.1, 0.8, 0.4],
        "visual_anchor": "white title bar", "associated_action": "Space",
        "confidence": 0.95}, observation_id="ep:0", scene_id="scene:0")
    assert signature is not None
    assert memory.recognize(replay)[0]["label"] == "title"
    assert not memory.recognize(changed)
    assert memory.summaries()[0]["meaning"] == "Start screen"


def test_learned_visual_rejection_is_correlated_to_actual_dispatched_action():
    feedback = RejectionFeedback(enabled=True)
    action = {"action": "click", "x": 400, "y": 160, "candidate_id": "dig"}
    signature = {"signature_id": "sig-1", "meaning": "Can't dig here"}
    assert feedback.observe("", action, scene_id="cave", now=1,
        confirmed_dispatch=False, visual_rejection=signature) is None
    result = feedback.observe("", action, scene_id="cave", now=2,
        confirmed_dispatch=True, visual_rejection=signature)
    assert result["signature_id"] == "sig-1"
    assert result["candidate_id"] == "dig"


def test_accepted_visual_findings_are_stored_in_episode_memory(tmp_path: Path):
    image_path = tmp_path / "known.png"
    Image.new("RGB", (32, 32), "white").save(image_path)
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1-coaching")
    harness._episode_id = "ep"
    proposal = SimpleNamespace(
        request=SimpleNamespace(episode_id="ep", observation_id="ep:1",
            source_scene_id="scene:1", source_screenshot_path=str(image_path)),
        staged_strategic_update={"persistent_knowledge": {}, "scene_state": {},
            "visual_findings": [{"kind": "rejection", "label": "can't dig",
                "meaning": "The target cannot be dug", "region": [0, 0, 1, 1],
                "visual_anchor": "red error banner", "associated_action": "",
                "confidence": 0.9}]},
        proposal_id="p1")
    harness._commit_strategic_update(proposal)
    assert harness.metrics["visual_signatures_learned"] == 1
    assert harness.visual_knowledge.recognize(image_path)[0]["meaning"] == "The target cannot be dug"


def test_deterministic_rejection_replay_reduces_rejected_candidate_selection_by_over_80_percent():
    rejected = {"action": "click", "x": 0.25, "y": 0.5, "button": "left"}
    alternative = {"action": "click", "x": 0.75, "y": 0.5, "button": "left"}
    baseline = AdaptiveExplorer(ExplorerConfig(seed=67))
    adapted = AdaptiveExplorer(ExplorerConfig(seed=67))
    baseline.candidates = [rejected, alternative]
    adapted.candidates = [rejected, alternative]
    rejected_id = adapted._action_id(0, rejected)
    adapted.set_action_penalties({rejected_id: 1.6})
    baseline_repeats = sum(baseline._select("replay", force_explore=True)[0] == 0
                           for _ in range(100))
    adapted_repeats = sum(adapted._select("replay", force_explore=True)[0] == 0
                          for _ in range(100))
    assert baseline_repeats > 0
    assert adapted_repeats <= baseline_repeats * 0.2


def test_hybrid_lifecycle_action_uses_existing_proposal_and_release_authority(tmp_path: Path):
    async def run():
        game = GameDefinition(game_name="test", game_rules="Press Space to start the game.",
            game_roles=[PlayerRole(name="player",
                controls=RoleControls(allowed_keys={"Space"}, lifecycle_keys={"Space"}),
                context=RoleContext(role_description="player", control_notes="Press Space to start"))],
            width=32, height=32)
        context = HarnessContext("test", game, None, ActionContract(), seed=67)
        harness = HybridHarness(model_id="codex-player", response_mode="strategic",
            explorer_config=ExplorerConfig(seed=67), lifecycle_enabled=True)
        await harness.activate(context)
        harness._schedule = lambda observation: None
        first_path = tmp_path / "title.png"
        active_path = tmp_path / "active.png"
        Image.new("RGB", (32, 32), "black").save(first_path)
        image = Image.new("RGB", (32, 32), "black")
        for x in range(12, 22):
            for y in range(12, 22):
                image.putpixel((x, y), (255, 255, 255))
        image.save(active_path)
        started = time.monotonic()
        first = await harness.decide(HarnessObservation(0, 0, screenshot_path=first_path,
            episode_id="test", observation_id="test:0", captured_at_monotonic_s=started,
            remaining_s=10))
        assert first.decision.plan.actions[0]["key"] == "Space"
        assert first.release_inputs
        second = await harness.decide(HarnessObservation(1, 0.2, screenshot_path=active_path,
            episode_id="test", observation_id="test:1",
            captured_at_monotonic_s=time.monotonic(), remaining_s=9.8))
        assert harness.last_trace["lifecycle"]["state"] == "active"
        assert all(action.get("key") != "Space" for action in second.decision.plan.actions)
        await harness.close()
    asyncio.run(run())
