from __future__ import annotations

from dataclasses import replace
import shutil
from types import SimpleNamespace
import asyncio
import time
from pathlib import Path

import pytest
from PIL import Image

from catalog.games._base import GameDefinition, PlayerRole, RoleContext, RoleControls
from harnesses.actions import ActionContract, ActionPlan
from harnesses.base import ActionOutcome, HarnessContext, HarnessObservation
from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.hybrid import (HybridHarness, V81_RESPONSE_SCHEMA_VERSION,
    structured_response_schema, validate_visual_findings)
from harnesses.lifecycle import (RejectionFeedback, VisualKnowledgeMemory, VisualLifecycleManager,
    causal_dispatched_actions, collect_eligible_dispatches, select_causal_dispatch,
    select_causal_action_identity)
from harnesses.runtime import StrategicProposal, StrategicRequest


def _features(digest: str, *, scene_change: bool = False, static: bool = False):
    return SimpleNamespace(perceptual_hash=digest, scene_change=scene_change, static=static)


def _observation(step: int, elapsed: float = 0.2):
    return HarnessObservation(step, elapsed * step, episode_id="ep", observation_id=f"ep:{step}")


def test_fresh_numeric_gameplay_hud_recovers_from_exhausted_lifecycle(tmp_path):
    from harnesses.lifecycle import _OcrResult

    # This is the retained V8.8.1 Off Line screenshot that showed active play
    # while the historical classifier stayed on the title/recovery path.
    screenshot = (Path(__file__).parent / "fixtures/lifecycle/v8_8_1_20261203_1738/off_line_active.jpg")
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "recovery_exhausted"
    manager._unresolved_state = "uncertain"
    manager._text = "SCORE 2"
    manager._text_source = _OcrResult("SCORE 2", "ep:17", None, now, False,
        3.4, "scene-1", "abcd", "ep", str(screenshot))
    observation = HarnessObservation(17, 3.4, screenshot_path=screenshot,
        episode_id="ep", observation_id="ep:17", captured_at_monotonic_s=now)
    decision = manager.observe(observation, features=_features("abcd"),
        public_instructions="Press Space to start; arrows steer.", scene_id="scene-1")
    assert decision.state == "active"
    assert any("gameplay HUD" in row for row in decision.evidence)


def test_kaggle_cpu_smoke_start_instruction_produces_grounded_key_action():
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    observation = replace(_observation(1, 0.0), captured_at_monotonic_s=now)
    decision = manager.observe(observation, features=_features("0123456789abcdef"),
        public_instructions=("Minimal visual control check. Press W to start. "
                             "The W key is a valid game control."),
        allowed_keys={"w"}, lifecycle_keys={"w"}, scene_id="smoke")
    assert decision.state == "title"
    assert decision.action == {"action": "press_key", "key": "w", "duration": 0.05}


def test_kaggle_lumine_smoke_checks_image_inference_and_episode_fallback():
    import json
    from pathlib import Path

    notebook = Path(__file__).resolve().parents[1] / "docs/gca-v9-kaggle-submission-lumine2.ipynb"
    cells = json.loads(notebook.read_text(encoding="utf-8"))["cells"]
    smoke_cell = next("".join(cell.get("source", ())) for cell in cells
        if "GCA_GGA_AGENT_CONFIG" in "".join(cell.get("source", ())) and
           "unseen_lumine2_fallback_probe" in "".join(cell.get("source", ())))
    assert "agent_probe = Agent()" in smoke_cell
    assert "probe_jpeg" in smoke_cell
    assert "fallback_action == 'cpu-fallback-probe'" in smoke_cell
    assert "fallback_obs" in smoke_cell and "restarted_obs" in smoke_cell


@pytest.mark.parametrize(("text", "visual_label", "expected"), [
    ("GAME OVER SCORE: 250", "failure", "failure"),
    ("PAUSED SCORE: 250", "overlay", "overlay"),
])
def test_numeric_score_does_not_override_terminal_or_overlay_evidence(
        text, visual_label, expected):
    from harnesses.lifecycle import _OcrResult

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager._text = text
    manager._text_source = _OcrResult(text, "ep:1", 1, now, False, .2,
        "scene", "abcd", "ep", "frame.jpg")
    decision = manager.observe(
        replace(_observation(1), captured_at_monotonic_s=now),
        features=_features("abcd"), scene_id="scene",
        visual_matches=({"kind": "lifecycle", "label": visual_label,
            "confidence": .96, "similarity": .98, "signature_id": "terminal",
            "meaning": expected},))
    assert decision.state == expected
    assert not any("gameplay HUD" in item for item in decision.evidence)


def test_current_specific_terminal_signature_beats_stronger_generic_active_match():
    from types import SimpleNamespace

    now = time.monotonic()
    observation = replace(_observation(1), captured_at_monotonic_s=now,
        visual_frame=SimpleNamespace(frame_id=9, captured_at_monotonic_s=now,
            timestamp_uncertain=False))
    manager = VisualLifecycleManager(ocr_executable=None)
    matches = [
        {"kind": "lifecycle", "label": "active", "confidence": .99, "similarity": .99,
         "signature_id": "broad-playfield", "region": [0, 0, 1, 1],
         "source_frame_id": 9, "source_capture_s": now, "source_timestamp_uncertain": False,
         "source_episode_id": "ep"},
        {"kind": "lifecycle", "label": "failure", "confidence": .88, "similarity": .88,
         "signature_id": "game-over", "region": [.3, .3, .4, .2],
         "source_frame_id": 9, "source_capture_s": now, "source_timestamp_uncertain": False,
         "source_episode_id": "ep"},
    ]

    decision = manager.observe(observation, visual_matches=matches, scene_id="scene")

    assert decision.state == "failure"
    assert any("source:ep:1" in row for row in decision.evidence)


def test_visual_lifecycle_match_from_another_frame_is_ignored():
    from types import SimpleNamespace

    now = time.monotonic()
    observation = replace(_observation(2), captured_at_monotonic_s=now,
        visual_frame=SimpleNamespace(frame_id=12, captured_at_monotonic_s=now,
            timestamp_uncertain=False))
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    decision = manager.observe(observation, visual_matches=[{
        "kind": "lifecycle", "label": "active", "confidence": .99,
        "similarity": .99, "source_frame_id": 11, "source_capture_s": now - .1,
        "source_episode_id": "ep"}], scene_id="scene")
    assert decision.state != "active"


def test_lifecycle_verifies_dispatch_using_authoritative_frame_capture_time():
    # Event-driven observations may omit the legacy observation timestamp. The
    # immutable visual frame remains the capture-time authority.
    first = replace(_observation(1), captured_at_monotonic_s=None,
        visual_frame=SimpleNamespace(frame_id=41, captured_at_monotonic_s=100.0,
            capture_timestamp_uncertain=False))
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    action = {"action": "press_key", "key": "Space", "duration": .05}
    manager.track_strategic_dispatch(first, action)

    current = replace(_observation(2), captured_at_monotonic_s=None,
        visual_frame=SimpleNamespace(frame_id=42, captured_at_monotonic_s=101.0,
            capture_timestamp_uncertain=False),
        action_outcome=ActionOutcome(input_events=({
            "event": "keydown", "key": "Space", "action": "press_key",
            "source_observation_id": first.observation_id,
            "input_dispatch_monotonic_s": 100.5,
        },)))
    decision = manager.observe(current, visual_matches=({
        "kind": "lifecycle", "label": "active", "confidence": .98,
        "similarity": .98, "signature_id": "active-playfield",
        "source_frame_id": 42, "source_capture_s": 101.0,
        "source_timestamp_uncertain": False, "source_episode_id": "ep",
    },))

    assert decision.state == "active"
    assert manager.metrics["confirmed_lifecycle_dispatches"] == 1
    assert manager.metrics["successful_transitions"] == 1


def test_changing_playfield_after_actual_input_confirms_active_but_animation_alone_does_not():
    from types import SimpleNamespace

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    def frame_features(frame_id, capture, difference, changed, motion=0.0):
        return SimpleNamespace(perceptual_hash=str(frame_id), scene_change=False,
            static=False, difference=difference, changed_fraction=changed,
            motion_x=motion, motion_y=0.0, source_frame_id=frame_id,
            source_capture_monotonic_s=capture, source_timestamp_uncertain=False,
            source_episode_id="ep", source_scene_id="scene")
    # Establish an input-free animation baseline before testing the response.
    for index, capture in ((1, now - .4), (2, now - .2)):
        manager.observe(replace(_observation(index), captured_at_monotonic_s=capture),
            features=frame_features(index, capture, .03, .03, .1), scene_id="scene",
            allowed_keys=("Space", "ArrowRight"))
    first = replace(_observation(3), captured_at_monotonic_s=now,
        action_outcome=ActionOutcome(input_events=({"event": "keydown", "key": "Space",
            "input_dispatch_monotonic_s": now - .01},)))
    second = replace(_observation(4), captured_at_monotonic_s=now + .2,
        action_outcome=ActionOutcome(input_events=({"event": "keydown", "key": "ArrowRight",
            "input_dispatch_monotonic_s": now + .19},)))
    assert manager.observe(first, features=frame_features(3, now, .08, .12, 1.0),
        scene_id="scene", allowed_keys=("Space", "ArrowRight")).state != "active"
    confirmed = manager.observe(second,
        features=frame_features(4, now + .2, .09, .13, 1.2), scene_id="scene",
        allowed_keys=("Space", "ArrowRight"))
    assert confirmed.state == "active"
    assert any("two changing agent-visible" in item for item in confirmed.evidence)

    passive = VisualLifecycleManager(ocr_executable=None)
    passive.state = "uncertain"
    for index, capture in ((1, now - .4), (2, now - .2), (3, now), (4, now + .2)):
        observation = replace(_observation(index), captured_at_monotonic_s=capture,
            action_outcome=ActionOutcome())
        state = passive.observe(observation,
            features=frame_features(index, capture, .08, .12, 1.0), scene_id="scene").state
    assert state != "active"


def test_uncertain_visual_frame_does_not_confirm_pending_lifecycle_dispatch():
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    first = replace(_observation(1), visual_frame=SimpleNamespace(
        frame_id=10, captured_at_monotonic_s=10.0, capture_timestamp_uncertain=False))
    manager.track_strategic_dispatch(first,
        {"action": "press_key", "key": "Space", "duration": .05})
    current = replace(_observation(2), visual_frame=SimpleNamespace(
        frame_id=11, captured_at_monotonic_s=11.0, capture_timestamp_uncertain=True),
        action_outcome=ActionOutcome(input_events=({
            "event": "keydown", "key": "Space", "action": "press_key",
            "source_observation_id": first.observation_id,
            "input_dispatch_monotonic_s": 10.5,
        },)))

    manager.observe(current)

    assert manager.metrics["confirmed_lifecycle_dispatches"] == 0
    assert manager.metrics["failed_lifecycle_dispatches"] == 0
    assert manager._pending_action is not None


def test_official_frame_order_confirms_current_active_signature_after_dispatch():
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    first_capture = time.monotonic()
    first_frame = SimpleNamespace(frame_id=10, captured_at_monotonic_s=first_capture,
        timestamp_uncertain=True)
    first = replace(_observation(1, .2), frame_number=10,
        captured_at_monotonic_s=first_capture, capture_timestamp_uncertain=True,
        visual_frame=first_frame, public_info={"fps": 60}, scene_id="scene")
    manager.track_strategic_dispatch(first,
        {"action": "press_key", "key": "Space", "duration": .05})

    current_capture = first_capture + .3
    current_frame = SimpleNamespace(frame_id=11, captured_at_monotonic_s=current_capture,
        timestamp_uncertain=True)
    observation = replace(_observation(2, .2), frame_number=11,
        captured_at_monotonic_s=current_capture, capture_timestamp_uncertain=True,
        visual_frame=current_frame, public_info={"fps": 60}, scene_id="scene",
        action_outcome=ActionOutcome(input_events=({
            "event": "keydown", "action": "press_key", "key": "Space",
            "source_observation_id": first.observation_id,
            "input_dispatch_monotonic_s": first_capture + .1,
            "input_dispatch_game_time_s": .25,
        },)))
    features = SimpleNamespace(source_frame_id=11,
        source_capture_monotonic_s=current_capture, source_timestamp_uncertain=True,
        source_episode_id="ep", source_scene_id="scene", perceptual_hash="active-frame",
        difference=.03, changed_fraction=.04, motion_x=.2, motion_y=0.0)
    active_match = {"kind": "lifecycle", "label": "active", "confidence": .98,
        "similarity": .97, "signature_id": "active-playfield", "region": (.2, .2, .4, .4),
        "source_frame_id": 11, "source_capture_s": current_capture,
        "source_timestamp_uncertain": True, "source_episode_id": "ep",
        "source_scene_id": "scene", "source_observation_id": observation.observation_id}

    decision = manager.observe(observation, features=features,
        visual_matches=(active_match,), scene_id="scene",
        allowed_keys=("Space",), lifecycle_keys=("Space",),
        positive_gameplay_evidence=True)

    assert manager.metrics["confirmed_lifecycle_dispatches"] == 1
    assert decision.state == "active"
    assert not decision.control_required


def test_official_frame_order_accepts_fresh_post_dispatch_ocr_hud_with_uncertain_capture():
    from harnesses.lifecycle import _OcrResult

    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    source = replace(_observation(1, .2), frame_number=10,
        captured_at_monotonic_s=100.0, capture_timestamp_uncertain=True,
        visual_frame=SimpleNamespace(frame_id=10, captured_at_monotonic_s=100.0,
            timestamp_uncertain=True), public_info={"fps": 20}, scene_id="scene")
    manager.track_strategic_dispatch(source,
        {"action": "press_key", "key": "Space", "duration": .05})
    current = replace(_observation(2, .5), frame_number=11,
        captured_at_monotonic_s=100.3, capture_timestamp_uncertain=True,
        visual_frame=SimpleNamespace(frame_id=11, captured_at_monotonic_s=100.3,
            timestamp_uncertain=True), public_info={"fps": 20}, scene_id="scene",
        action_outcome=ActionOutcome(input_events=({
            "event": "keydown", "key": "Space", "action": "press_key",
            "source_observation_id": source.observation_id,
            "input_dispatch_monotonic_s": 100.1,
            "input_dispatch_game_time_s": .25,
        },)))
    manager._text = "Score: 25"
    manager._text_source = _OcrResult("Score: 25", current.observation_id, 11,
        100.3, True, .45, "scene", "abcd", "ep", "frame-11.jpg",
        numeric_indicator={"value": 25, "region": (.1, .1, .2, .1)},
        full_frame_scan_complete=True)
    features = SimpleNamespace(source_frame_id=11,
        source_capture_monotonic_s=100.3, source_timestamp_uncertain=True,
        source_episode_id="ep", source_scene_id="scene", perceptual_hash="abcd",
        difference=.03, changed_fraction=.04, motion_x=.2, motion_y=0.0)

    decision = manager.observe(current, features=features, scene_id="scene",
        allowed_keys=("Space",), lifecycle_keys=("Space",))

    assert manager.metrics["confirmed_lifecycle_dispatches"] == 1
    assert decision.state == "active"
    assert any("fresh gameplay HUD" in item or "numeric indicator" in item
               for item in decision.evidence)


@pytest.mark.skipif(shutil.which("tesseract") is None, reason="optional OCR executable unavailable")
def test_numeric_hud_recognition_finds_small_score_glyph_with_blue_object_distractors():
    from harnesses.lifecycle import _numeric_indicator_from_frame

    screenshot = Image.open(Path(__file__).parent / "fixtures/lifecycle/v10_2_off_line_active.png")
    found = _numeric_indicator_from_frame(screenshot, shutil.which("tesseract"))

    assert found is not None
    assert found["value"] == "6"
    x, y, width, height = found["region"]
    assert x < .2 and y < .2
    assert width < .1 and height < .1


@pytest.mark.skipif(shutil.which("tesseract") is None, reason="optional OCR executable unavailable")
def test_official_frame_order_recognizes_source_ocr_score_after_confirmed_input():
    from harnesses.lifecycle import _OcrResult, _frame_perceptual_hash, _ocr_image

    screenshot_path = Path(__file__).parent / "fixtures/lifecycle/v10_2_off_line_active.png"
    ocr = _ocr_image(screenshot_path, shutil.which("tesseract"))
    assert ocr.numeric_indicator is not None
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    source = replace(_observation(1, .2), observation_id="ep:10", frame_number=10,
        captured_at_monotonic_s=100.0, capture_timestamp_uncertain=True,
        visual_frame=SimpleNamespace(frame_id=10, captured_at_monotonic_s=100.0,
            timestamp_uncertain=True), public_info={"fps": 20}, scene_id="scene")
    manager.track_strategic_dispatch(source,
        {"action": "press_key", "key": "Space", "duration": .05})
    current = replace(_observation(2, .25), observation_id="ep:11", frame_number=11,
        captured_at_monotonic_s=100.3, capture_timestamp_uncertain=True,
        visual_frame=SimpleNamespace(frame_id=11, captured_at_monotonic_s=100.3,
            timestamp_uncertain=True), public_info={"fps": 20}, scene_id="scene",
        action_outcome=ActionOutcome(input_events=({
            "event": "keydown", "key": "Space", "action": "press_key",
            "source_observation_id": source.observation_id,
            "input_dispatch_monotonic_s": 100.1,
            "input_dispatch_game_time_s": .25,
        },)))
    manager._text = str(ocr)
    manager._text_source = _OcrResult(str(ocr), current.observation_id, 11,
        100.3, True, .45, "scene", "abcd", "ep", str(screenshot_path),
        numeric_indicator=ocr.numeric_indicator,
        full_frame_scan_complete=ocr.full_frame_scan_complete)
    features = SimpleNamespace(source_frame_id=11,
        source_capture_monotonic_s=100.3, source_timestamp_uncertain=True,
        source_episode_id="ep", source_scene_id="scene", perceptual_hash="abcd",
        difference=.03, changed_fraction=.04, motion_x=.2, motion_y=0.0)

    decision = manager.observe(current, features=features, scene_id="scene",
        allowed_keys=("Space",), lifecycle_keys=("Space",))

    assert manager.metrics["confirmed_lifecycle_dispatches"] == 1
    assert decision.state == "active"
    assert any("numeric indicator" in item for item in decision.evidence)
    assert manager.metrics["recovery_latency_s"] == [.25]


def test_numeric_hud_can_confirm_gameplay_after_transition_grace_expires():
    """A delayed but fresh OCR result may arrive after the input grace window."""
    from harnesses.lifecycle import _OcrResult

    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._last_dispatch_game_time_s = 4.4
    manager._last_dispatch_frame_id = 88
    manager._last_dispatch_t = 4.4
    manager._awaiting_transition = False
    manager._gameplay_activity_scene_id = "scene"
    now = time.monotonic()
    current = replace(_observation(32), t=6.4, frame_number=128,
        captured_at_monotonic_s=now, capture_timestamp_uncertain=True,
        visual_frame=SimpleNamespace(frame_id=128, captured_at_monotonic_s=now,
            timestamp_uncertain=True), public_info={"fps": 20}, scene_id="scene")
    manager._text = ""
    manager._text_source = _OcrResult("", "ep:27", 108, now - 1.0, True,
        5.4, "scene", "abcd", "ep", "frame-108.jpg",
        numeric_indicator={"value": "4", "region": (.13, .13, .03, .04)},
        full_frame_scan_complete=True)
    features = SimpleNamespace(source_frame_id=128,
        source_capture_monotonic_s=now, source_timestamp_uncertain=True,
        source_episode_id="ep", source_scene_id="scene", perceptual_hash="abcd",
        difference=.03, changed_fraction=.04, motion_x=.2, motion_y=0.0)

    decision = manager.observe(current, features=features, scene_id="scene",
        public_instructions="Press Space to start.", lifecycle_keys=("Space",))

    assert decision.state == "active"
    assert any("source-grounded numeric indicator 4" in item for item in decision.evidence)


@pytest.mark.parametrize(("age_s", "expected_state"), [
    (.2, "active"), (2.2, "active"), (3.1, "uncertain"),
])
def test_official_frame_ocr_confirms_hud_when_visual_worker_result_is_unavailable(
        monkeypatch, age_s, expected_state):
    """Official frames must provide OCR applicability when CPU features are pending."""
    import asyncio
    import harnesses.lifecycle as lifecycle
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from io import BytesIO
    from PIL import Image

    class OCRText(str):
        full_frame_scan_complete = True

    async def run():
        monkeypatch.setattr(lifecycle, "_ocr_image",
            lambda *_args: OCRText("Battery: 34 / 50 | Nutrients: 1 | Floor: 1 | Score: 1"))
        image = BytesIO()
        Image.new("RGB", (160, 90), "#202040").save(image, format="JPEG")
        source_frame = preprocess_frame(CapturedFrame(10, "ep", 100.0, 100.0,
            image.getvalue(), timestamp_uncertainty_s=.1))
        current_frame_id = 10 + round(age_s * 20)
        current_frame = preprocess_frame(CapturedFrame(current_frame_id, "ep",
            100.0 + age_s, 100.0 + age_s,
            image.getvalue(), timestamp_uncertainty_s=.1))
        manager = VisualLifecycleManager(ocr_executable="tesseract")
        source = replace(_observation(10, .2), observation_id="ep:10",
            visual_frame=source_frame, captured_at_monotonic_s=100.0,
            capture_timestamp_uncertain=True, public_info={"fps": 20}, scene_id="scene")
        manager.observe(source, features=None, scene_id="scene")
        assert manager._task is not None
        await manager._task
        current = replace(_observation(current_frame_id, .2 + age_s),
            observation_id=f"ep:{current_frame_id}", visual_frame=current_frame,
            captured_at_monotonic_s=100.0 + age_s,
            capture_timestamp_uncertain=True, public_info={"fps": 20}, scene_id="scene")
        decision = manager.observe(current, features=None, scene_id="scene")
        assert decision.state == expected_state
        if expected_state == "active":
            assert manager._text_source is not None
            assert manager._text_source.frame_id == 10
        else:
            assert manager._text_source is None

    asyncio.run(run())


def test_official_frame_order_counts_recovery_macro_dispatch_with_uncertain_capture():
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    source_time = time.monotonic()
    manager._lifecycle_start_reference_hash = "0000000000000000"
    manager._lifecycle_start_reference_capture_s = source_time
    manager._lifecycle_start_episode_id = "ep"
    manager._lifecycle_start_scene_id = "scene"
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ())
    manager.begin_recovery_program("macro-1", deadline=source_time + 2.0, macro=True)
    observation = replace(_observation(2, .2), frame_number=11,
        captured_at_monotonic_s=source_time + .3, capture_timestamp_uncertain=True,
        visual_frame=SimpleNamespace(frame_id=11, captured_at_monotonic_s=source_time + .3,
            timestamp_uncertain=True), public_info={"fps": 60}, scene_id="scene",
        action_outcome=ActionOutcome(input_events=({
            "event": "keydown", "key": "Space", "action": "press_key",
            "parent_execution_id": "macro-1", "action_index": 0,
            "input_dispatch_monotonic_s": source_time + .1,
            "input_dispatch_game_time_s": .25,
        },)))
    features = SimpleNamespace(source_frame_id=11,
        source_capture_monotonic_s=source_time + .3, source_timestamp_uncertain=True,
        source_episode_id="ep", source_scene_id="scene", perceptual_hash="ffffffffffffffff",
        difference=.03, changed_fraction=.04, motion_x=.2, motion_y=0.0)

    manager.observe(observation, features=features, scene_id="scene")

    assert manager.metrics["confirmed_lifecycle_dispatches"] == 1
    assert manager._last_dispatch_game_time_s == .25
    assert manager.recovery_program_running

    decision = None
    for step in (3, 4):
        capture = source_time + .3 + step * .2
        frame = SimpleNamespace(frame_id=10 + step, captured_at_monotonic_s=capture,
            timestamp_uncertain=True)
        current = replace(_observation(step, .2), frame_number=10 + step,
            captured_at_monotonic_s=capture, capture_timestamp_uncertain=True,
            visual_frame=frame, public_info={"fps": 60}, scene_id="scene",
            action_outcome=ActionOutcome())
        current_features = SimpleNamespace(source_frame_id=10 + step,
            source_capture_monotonic_s=capture, source_timestamp_uncertain=True,
            source_episode_id="ep", source_scene_id="scene",
            perceptual_hash="ffffffffffffffff", difference=.03,
            changed_fraction=.04, motion_x=.2, motion_y=0.0)
        decision = manager.observe(current, features=current_features, scene_id="scene")

    assert decision is not None and decision.state == "active"
    assert manager.metrics["successful_transitions"] == 1


def test_retained_game_screenshots_decode_and_stale_lifecycle_evidence_is_rejected():
    from harnesses.lifecycle import _OcrResult

    fixtures = Path(__file__).parent / "fixtures/lifecycle/v8_8_1_20261203_1738"
    expected = {"asteroid_capitalist.jpg", "blarglike.jpg", "cavebots.jpg",
                "off_line_title.jpg", "off_line_active.jpg"}
    assert {path.name for path in fixtures.glob("*.jpg")} == expected
    for index, path in enumerate(sorted(fixtures.glob("*.jpg"))):
        with Image.open(path) as image:
            image.load()
            assert image.width > 100 and image.height > 100
        now = time.monotonic()
        manager = VisualLifecycleManager(ocr_executable=None)
        manager.state = "recovery_exhausted"
        manager._text = "SCORE 2"
        manager._text_source = _OcrResult("SCORE 2", "old-episode:1", None, now, False,
            index * .2, "current-scene", "abcd", "old-episode", str(path))
        observation = HarnessObservation(index, index * .2, screenshot_path=path,
            episode_id="new-episode", observation_id=f"new-episode:{index}",
            captured_at_monotonic_s=now, scene_id="current-scene")
        decision = manager.observe(observation, features=_features("ffff"),
            public_instructions="Press Space to start.", scene_id="current-scene")
        assert decision.state != "active"
        assert manager._text_source is None


def _dispatched_observation(step: int, *, source_step: int, t: float, key="Space"):
    event = {"event": "keydown", "action": "press_key", "key": key,
        "source_observation_id": f"ep:{source_step}", "execution_id": f"exec:{source_step}",
        "action_index": 0, "input_dispatch_monotonic_s": time.monotonic() - 0.01}
    return replace(HarnessObservation(step, t, episode_id="ep", observation_id=f"ep:{step}"),
        captured_at_monotonic_s=time.monotonic(),
        action_outcome=ActionOutcome(input_events=(event,)))


def test_lifecycle_waits_for_positive_transition_evidence():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    first = manager.observe(_observation(0), features=_features("title"),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
    assert first.state == "title"
    assert first.action == {"action": "press_key", "key": "Space", "duration": 0.05}
    waiting = manager.observe(_dispatched_observation(1, source_step=0, t=0.2), features=_features("title", scene_change=True),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
    assert waiting.state == "title"
    assert waiting.control_required and waiting.action is None
    active = manager.observe(replace(_observation(2, elapsed=1.4),
            captured_at_monotonic_s=time.monotonic()), features=_features("game", scene_change=True),
        visual_matches=[{"kind": "lifecycle", "label": "active", "signature_id": "play",
                         "meaning": "HUD and active playfield", "confidence": .95, "similarity": .99}],
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
    assert active.state == "active"
    assert active.action is None
    assert manager.metrics["successful_transitions"] == 1


def test_lifecycle_retry_exhaustion_persists_across_twenty_unchanged_observations():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    action = manager.observe(_observation(0), features=_features("same"),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"}).action
    exhausted = None
    t = 0.0
    source = 0
    for step in range(1, 22):
        t += 1.1
        obs = _dispatched_observation(step, source_step=source, t=t) if action else replace(_observation(step), t=t)
        result = manager.observe(obs, features=_features("same"),
            public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
        action = result.action
        source = step
        if result.state == "recovery_exhausted":
            exhausted = result
    assert exhausted is not None and exhausted.recovery_failed
    assert not exhausted.control_required and exhausted.action is None and exhausted.escalate
    assert manager.metrics["confirmed_lifecycle_dispatches"] == manager.MAX_ATTEMPTS
    assert manager.metrics["start_attempts"] == manager.MAX_ATTEMPTS
    assert manager.metrics["recovery_exhaustions"] == 1
    assert manager.state == "recovery_exhausted"


def test_lifecycle_failed_dispatch_does_not_consume_retry_budget():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    first = manager.observe(_observation(0), features=_features("same"),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
    second = manager.observe(_observation(1), features=_features("same"),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"})
    assert first.action and second.action is None
    assert manager.metrics["confirmed_lifecycle_dispatches"] == 0
    assert manager.metrics["failed_lifecycle_dispatches"] == 1
    assert manager.metrics["start_attempts"] == 0


def test_saved_offline_and_asteroid_active_visuals_confirm_gameplay_without_retry():
    root = Path("data/experiments/V8.1f/20261202_2001/episodes")
    offline = root / "20261202_2001_r01_off_line/observations"
    asteroid = Path("data/experiments/V8.1d/20261202_1850/episodes/") / \
        "20261202_1850_r01_asteroid_capitalist/observations"
    required = [offline / "observation_000000.png", offline / "observation_000002.png",
                asteroid / "observation_000050.png"]
    if not all(path.is_file() for path in required):
        pytest.skip("saved V8.1 lifecycle screenshots are not present")

    memory = VisualKnowledgeMemory()
    active_finding = {"kind": "lifecycle", "label": "Active gameplay",
        "meaning": "active playfield and status indicator", "region": [0, 0, 1, 1],
        "visual_anchor": "distinctive playfield", "associated_action": None, "confidence": .99}
    signature = memory.learn(required[1], active_finding,
        observation_id="offline:2", scene_id="offline:0")
    assert signature is not None and signature.region[2] * signature.region[3] <= .25
    assert not any(item.get("label") == "active"
        for item in memory.recognize(required[0], scene_id="offline:0"))
    assert any(item.get("label") == "active"
        for item in memory.recognize(required[1], scene_id="offline:0"))

    asteroid_memory = VisualKnowledgeMemory()
    assert asteroid_memory.learn(required[2], active_finding,
        observation_id="asteroid:50", scene_id="asteroid:0") is not None
    assert any(item.get("label") == "active"
        for item in asteroid_memory.recognize(required[2], scene_id="asteroid:0"))

    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    initial = HarnessObservation(0, 0, episode_id="offline", observation_id="offline:0",
        screenshot_path=required[0], captured_at_monotonic_s=time.monotonic(), remaining_s=10)
    title = manager.observe(initial, visual_matches=memory.recognize(required[0], scene_id="offline:0"),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"},
        scene_id="offline:0")
    assert title.action and title.action["key"] == "Space"
    dispatch_time = time.monotonic() + .05
    dispatched = {"event": "keydown", "action": "press_key", "key": "Space",
        "source_observation_id": "offline:0", "execution_id": "start", "action_index": 0,
        "input_dispatch_monotonic_s": dispatch_time}
    waiting = HarnessObservation(1, .2, episode_id="offline", observation_id="offline:1",
        screenshot_path=required[0], captured_at_monotonic_s=dispatch_time + .1, remaining_s=9.8,
        action_outcome=ActionOutcome(input_events=(dispatched,)))
    pending = manager.observe(waiting,
        visual_matches=memory.recognize(required[0], scene_id="offline:0"),
        public_instructions="Press Space to start", allowed_keys={"Space"}, lifecycle_keys={"Space"},
        scene_id="offline:0")
    assert pending.action is None
    playing = HarnessObservation(2, 1.2, episode_id="offline", observation_id="offline:2",
        screenshot_path=required[1], captured_at_monotonic_s=dispatch_time + 1.1, remaining_s=8.8)
    confirmed = manager.observe(playing,
        visual_matches=memory.recognize(required[1], scene_id="offline:0"),
        positive_gameplay_evidence=True, public_instructions="Press Space to start",
        allowed_keys={"Space"}, lifecycle_keys={"Space"}, scene_id="offline:0")
    assert confirmed.state == "active" and not confirmed.control_required
    assert manager.metrics["successful_transitions"] == 1
    assert manager.metrics["start_attempts"] == 1


def test_lifecycle_recognizes_terminal_and_overlay_text():
    assert VisualLifecycleManager.classify_text("GAME OVER - press R to restart") == "failure"
    assert VisualLifecycleManager.classify_text(
        "== MISSION SUCCESS == Press ‘'R' to restart! ==") == "success"
    assert VisualLifecycleManager.classify_text("Level complete! Continue") == "success"
    assert VisualLifecycleManager.classify_text("Paused - press Escape to resume") == "overlay"
    assert VisualLifecycleManager.classify_text("Press Space to start") == "title"
    assert VisualLifecycleManager.classify_text("Press Any Key to Begin!") == "title"
    assert VisualLifecycleManager.classify_text("Loading, please wait") == "loading"


def test_cavebots_play_menu_ocr_selects_visible_start_control():
    from harnesses.lifecycle import _OcrResult
    now = time.monotonic()
    text = "CaveBots PLAY SETTINGS CREDITS"
    manager = VisualLifecycleManager(ocr_executable=None)
    manager._text = text
    manager._text_source = _OcrResult(text, "ep:0", 7, now, False, .2,
        "scene", "abcd", "ep", None, (.4, .6, .1, .08))
    observation = replace(_observation(0, .2), captured_at_monotonic_s=now)
    decision = manager.observe(observation, features=_features("abcd"),
        scene_id="scene", allowed_keys={"ArrowLeft"}, allow_mouse=True,
        viewport=(1600, 900))
    assert decision.state == "title"
    assert decision.action == {"action": "click", "x": 720, "y": 576}
    assert any("OCR-confirmed Play" in item for item in decision.evidence)


def test_continuous_input_evidence_survives_hold_past_discrete_window():
    from types import SimpleNamespace

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ("ArrowDown",))
    features = SimpleNamespace(perceptual_hash="f", static=False, difference=.02,
        changed_fraction=.03, motion_x=.4, motion_y=0,
        source_frame_id=1, source_capture_monotonic_s=now + 1.5,
        source_timestamp_uncertain=False, source_episode_id="ep", source_scene_id="scene")
    observation = replace(_observation(1), captured_at_monotonic_s=now + 1.5,
        scene_id="scene", held_state={"keys": ["ArrowRight"]},
        action_outcome=ActionOutcome(input_events=({"event": "keydown", "key": "ArrowRight",
            "episode_id": "ep", "scene_id": "scene", "input_dispatch_monotonic_s": now},)))
    manager._gameplay_activity_idle_baseline.extend(((.001, .002, 0), (.001, .002, 0)))
    manager.observe(observation, features=features, scene_id="scene", allowed_keys=("ArrowRight",))
    assert "key:ArrowRight" in manager._gameplay_activity_dispatches
    assert manager._gameplay_activity_streak == 1


def test_mouse_button_hold_evidence_survives_discrete_window_then_expires_on_release():
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ("ArrowDown",))
    manager._gameplay_activity_idle_baseline.extend(((.001, .002, 0), (.001, .002, 0)))
    def frame(step, capture, held, events=()):
        features = SimpleNamespace(perceptual_hash=str(step), difference=.02,
            changed_fraction=.03, motion_x=.4, motion_y=0, source_frame_id=step,
            source_capture_monotonic_s=capture, source_timestamp_uncertain=False,
            source_episode_id="ep", source_scene_id="scene")
        observation = replace(_observation(step), captured_at_monotonic_s=capture,
            scene_id="scene", held_state={"buttons": held},
            action_outcome=ActionOutcome(input_events=tuple(events)))
        return manager.observe(observation, features=features, scene_id="scene", allow_mouse=True)
    frame(1, now + 1.5, ["left"], ({"event": "mousedown", "button": 0,
        "episode_id": "ep", "scene_id": "scene", "input_dispatch_monotonic_s": now},))
    assert "button:left" in manager._gameplay_activity_dispatches
    frame(2, now + 1.6, [], ({"event": "mouseup", "button": 0,
        "episode_id": "ep", "scene_id": "scene", "input_dispatch_monotonic_s": now + 1.55},))
    assert "button:left" in manager._gameplay_activity_dispatches
    frame(3, now + 2.7, [], ())
    assert "button:left" not in manager._gameplay_activity_dispatches


@pytest.mark.parametrize("age, before_dispatch, wrong_episode, wrong_scene, expected", [
    (.1, False, False, False, True),
    (.8, False, False, False, True),
    (2.2, False, False, False, True),
    (2.6, False, False, False, False),
    (.1, True, False, False, False),
    (.1, False, True, False, False),
    (.1, False, False, True, False),
])
def test_active_hud_ocr_requires_current_matching_post_dispatch_provenance(
        age, before_dispatch, wrong_episode, wrong_scene, expected):
    from harnesses.lifecycle import _OcrResult

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    capture = now - age
    dispatch = capture + .05 if before_dispatch else capture - .2
    manager._last_dispatch_monotonic_s = dispatch
    manager._text = "Battery: 30 Floor: 2"
    manager._text_source = _OcrResult(manager._text, "ep:1", 1, capture, False, .2,
        "old-scene" if wrong_scene else "scene", "abcd", "other-ep" if wrong_episode else "ep", "frame.jpg")
    obs = replace(_observation(2), captured_at_monotonic_s=now, scene_id="scene")
    result = manager.observe(obs, features=_features("abcd"), scene_id="scene")
    assert (result.state == "active") is expected


def test_lower_scored_uncertain_signature_does_not_override_specific_lifecycle_evidence():
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    observation = replace(_observation(1), captured_at_monotonic_s=now)
    matches = [
        {"kind": "lifecycle", "label": "uncertain", "confidence": .8, "similarity": .8,
         "signature_id": "ambiguous", "region": (0, 0, 1, 1),
         "source_capture_s": now, "source_timestamp_uncertain": False, "source_episode_id": "ep"},
        {"kind": "lifecycle", "label": "title", "confidence": .95, "similarity": .97,
         "signature_id": "specific-title", "region": (.2, .2, .3, .2),
         "source_capture_s": now, "source_timestamp_uncertain": False, "source_episode_id": "ep"},
    ]
    assert manager.observe(observation, visual_matches=matches, scene_id="scene").state == "title"


def test_play_menu_click_uses_detected_control_region_not_fixed_coordinates():
    from harnesses.lifecycle import _OcrResult
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    text = "PLAY SETTINGS CREDITS"
    manager._text = text
    manager._text_source = _OcrResult(text, "ep:0", 7, now, False, .2,
        "scene", "abcd", "ep", None, (.35, .6, .2, .08))
    observation = replace(_observation(0, .2), captured_at_monotonic_s=now)
    decision = manager.observe(observation, features=_features("abcd"), scene_id="scene",
        allowed_keys={"ArrowLeft"}, allow_mouse=True, viewport=(1600, 900))
    assert decision.action == {"action": "click", "x": 720, "y": 576}


def test_play_control_with_visible_game_instructions_is_a_general_start_menu():
    from harnesses.lifecycle import _OcrResult
    now=time.monotonic()
    text=("ASTEROID CAPITALIST PLAY USE WASD OR ARROW KEYS TO MOVE "
          "AIM AND SHOOT WITH THE MOUSE")
    manager=VisualLifecycleManager(ocr_executable=None)
    manager._text=text
    manager._text_source=_OcrResult(text,"ep:0",4,now,False,.2,"scene","abcd","ep",
        "retained-v10.2.80-frame-4.jpg",(.42,.62,.16,.08))
    observation=replace(_observation(0,.2),captured_at_monotonic_s=now)
    decision=manager.observe(observation,features=_features("abcd"),scene_id="scene",
        allow_mouse=True,viewport=(1600,900))
    assert decision.state == "title"
    assert decision.action == {"action":"click","x":800,"y":594}


def test_v10_2_80_asteroid_title_screenshot_yields_cpu_grounded_play_click():
    executable=shutil.which("tesseract")
    if not executable:
        pytest.skip("tesseract is required for the retained screenshot OCR regression")
    from harnesses.lifecycle import _OcrResult, _frame_perceptual_hash, _ocr_image
    screenshot=Path(__file__).parent / "fixtures/lifecycle/asteroid_capitalist_play_menu_v10_2_80.jpg"
    now=time.monotonic()
    result=_ocr_image(screenshot,executable)
    image_hash=_frame_perceptual_hash(screenshot)
    manager=VisualLifecycleManager(ocr_executable=None)
    manager._text=str(result)
    manager._text_source=_OcrResult(str(result),"ep:4",4,now,False,.2,"scene",
        image_hash, "ep",str(screenshot),result.play_region,
        result.numeric_indicator,result.full_frame_scan_complete)
    observation=replace(_observation(4,.2),captured_at_monotonic_s=now,
        screenshot_path=screenshot,capture_timestamp_uncertain=False)
    decision=manager.observe(observation,features=_features(image_hash),
        scene_id="scene",allow_mouse=True,
        viewport=(1600,900))
    assert decision.state == "title"
    assert decision.action and decision.action["action"] == "click"
    assert .35 <= decision.action["x"] / 1600 <= .65
    assert .5 <= decision.action["y"] / 900 <= .75


def test_ocr_play_control_region_is_extracted_from_tesseract_word_box(tmp_path, monkeypatch):
    import subprocess
    import harnesses.lifecycle as lifecycle

    image = tmp_path / "menu.png"
    Image.new("RGB", (1000, 600), "white").save(image)
    tsv = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n"
    # The expanded menu crop is enlarged 2x before OCR, so these are crop
    # coordinates that map back to the original 1000x600 viewport location.
    tsv += "5\t1\t1\t1\t1\t1\t250\t252\t200\t80\t92\tPLAY\n"
    calls = 0
    def fake_run(args, **kwargs):
        nonlocal calls
        calls += 1
        if "tessedit_create_tsv=1" in args:
            return SimpleNamespace(returncode=0, stdout=tsv)
        return SimpleNamespace(returncode=0,
            stdout=b"PLAY SETTINGS CREDITS" if args[4] == "11" else b"")
    monkeypatch.setattr(subprocess, "run", fake_run)
    result = lifecycle._ocr_image(image, "tesseract")
    assert str(result) == "PLAY SETTINGS CREDITS"
    assert result.play_region == (.325, .41, .1, 40 / 600)
    assert calls == 5


@pytest.mark.parametrize(("full_frame_text", "expected_state"), [
    ("PAUSED", "overlay"),
    ("PLAY SETTINGS CREDITS", "title"),
    ("CREDITS", "title"),
])
def test_fast_hud_ocr_waits_for_full_frame_menu_and_terminal_scan(
        tmp_path, monkeypatch, full_frame_text, expected_state):
    import subprocess
    import harnesses.lifecycle as lifecycle
    image_path = tmp_path / "frame.png"
    Image.new("RGB", (640, 640), "white").save(image_path)
    calls = []
    def fake_run(args, **_kwargs):
        calls.append(tuple(args))
        text = b"Score: 23" if len(calls) == 1 else full_frame_text.encode()
        return SimpleNamespace(returncode=0, stdout=text)
    monkeypatch.setattr(subprocess, "run", fake_run)
    ocr = lifecycle._ocr_image(image_path, "tesseract")
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager._text = str(ocr)
    manager._text_source = lifecycle._OcrResult(str(ocr), "ep:1", 1, now, False,
        .2, "scene", "abcd", "ep", str(image_path))
    observation = replace(_observation(2), captured_at_monotonic_s=now,
        scene_id="scene")
    decision = manager.observe(observation, features=_features("abcd"), scene_id="scene")
    assert decision.state == expected_state
    assert "Score: 23" in str(ocr) and full_frame_text in str(ocr)
    assert len(calls) >= 2


def test_ocr_recognizes_terminal_banner_outside_the_hud_strip(tmp_path, monkeypatch):
    """Terminal instructions in the lower playfield must outrank an active HUD."""
    import harnesses.lifecycle as lifecycle
    from io import BytesIO
    from PIL import Image
    from types import SimpleNamespace

    source = tmp_path / "lower-terminal-banner.png"
    Image.new("RGB", (1600, 1000), "black").save(source)
    calls = []

    def fake_tesseract(args, *, input, **kwargs):
        calls.append(tuple(args))
        image = Image.open(BytesIO(input))
        # The lower-overlay scan is a wide, thresholded crop; other scans get
        # empty OCR so the lifecycle result can only come from that source.
        if 3.0 < image.width / image.height < 8.0 and image.height > 300:
            # Tesseract on the retained Blarglike trace emits an extra smart
            # quote before the ASCII quote around R.
            output = "== MISSION SUCCESS == Press ‘'R' to restart! ==".encode()
        else:
            output = b""
        return SimpleNamespace(returncode=0, stdout=output)

    monkeypatch.setattr(lifecycle.subprocess, "run", fake_tesseract)
    result = lifecycle._ocr_image(source, "tesseract")

    assert lifecycle.VisualLifecycleManager.classify_text(str(result)) == "success"
    assert any("--psm" in args for args in calls)

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "active"
    manager._text = str(result)
    manager._text_source = lifecycle._OcrResult(str(result), "ep:1", 1, now, False,
        .2, "scene", "abcd", "ep", str(source))
    observation = replace(_observation(1), captured_at_monotonic_s=now, scene_id="scene")
    decision = manager.observe(observation, features=_features("abcd"),
        public_instructions="Use arrow keys to move.", allowed_keys={"ArrowUp"},
        lifecycle_keys={"r"}, scene_id="scene")

    assert decision.state == "success"
    assert decision.action == {"action": "press_key", "key": "r", "duration": 0.05}


def test_cavebots_captured_title_crop_recovers_play_control_missed_by_full_frame_ocr(
        monkeypatch):
    import subprocess
    import harnesses.lifecycle as lifecycle
    from pathlib import Path

    image_path = Path(__file__).parent / "fixtures/lifecycle/cavebots_title.jpg"
    assert image_path.is_file()
    calls = []
    tsv = (
        "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n"
        "5\t1\t1\t1\t1\t1\t629\t117\t181\t56\t96.7\tPLAY\n"
        "5\t1\t1\t1\t2\t1\t536\t370\t368\t56\t96.2\tSETTINGS\n"
        "5\t1\t1\t1\t3\t1\t559\t565\t321\t56\t96.4\tCREDITS\n"
    )

    def fake_run(args, **_kwargs):
        calls.append(tuple(args))
        if "tessedit_create_tsv=1" in args:
            return SimpleNamespace(returncode=0, stdout=tsv.encode())
        # This reproduces the actual full-frame result: title decoration is
        # found, while the small menu words are missed after downscaling.
        return SimpleNamespace(returncode=0,
            stdout=(b"CaveBots\nCae |\nCems |\nL054 build 1\n"
                    if len(calls) == 1 else b""))

    monkeypatch.setattr(subprocess, "run", fake_run)
    result = lifecycle._ocr_image(image_path, "tesseract")

    assert "PLAY" in str(result)
    assert "SETTINGS" in str(result)
    assert "CREDITS" in str(result)
    assert result.play_region is not None
    assert result.play_region[0] == pytest.approx(.3966, abs=.002)
    assert result.play_region[1] == pytest.approx(.265, abs=.002)
    assert result.play_region[3] == pytest.approx(.0311, abs=.002)
    assert len(calls) == 5


def test_cavebots_ocr_grounded_play_region_produces_lifecycle_click():
    import harnesses.lifecycle as lifecycle

    source = Path(__file__).parent / "fixtures/lifecycle/cavebots_title.jpg"
    assert source.is_file()
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager._text = "PLAY SETTINGS CREDITS"
    manager._text_source = lifecycle._OcrResult(
        "PLAY SETTINGS CREDITS", "ep:0", 0, now, False, 0.0, "scene", "abcd",
        "ep", str(source), (.4716, .355, .0566, .0311))
    observation = replace(_observation(1), captured_at_monotonic_s=now,
        scene_id="scene", episode_id="ep")
    features = SimpleNamespace(perceptual_hash="abcd", source_frame_id=0,
        source_capture_monotonic_s=now, source_timestamp_uncertain=False,
        source_episode_id="ep", source_scene_id="scene")

    first = manager.observe(observation, features=features, scene_id="scene", allow_mouse=True,
        viewport=(1600, 900))
    assert first.state == "title" and first.action is None
    observation = replace(_observation(2), captured_at_monotonic_s=now + .2,
        scene_id="scene", episode_id="ep")
    features = SimpleNamespace(perceptual_hash="abcd", source_frame_id=1,
        source_capture_monotonic_s=now + .2, source_timestamp_uncertain=False,
        source_episode_id="ep", source_scene_id="scene")
    decision = manager.observe(observation, features=features, scene_id="scene",
        allow_mouse=True, viewport=(1600, 900))

    assert decision.state == "title"
    assert decision.action is not None
    assert decision.action["action"] == "click"
    assert decision.action["x"] == pytest.approx(800, abs=4)
    assert decision.action["y"] == pytest.approx(333, abs=4)


def test_verified_post_dispatch_activity_can_leave_confirmed_title_state():
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    manager._awaiting_transition = True
    manager._last_dispatch_monotonic_s = now - .5
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ("ArrowDown",))
    manager._gameplay_activity_idle_baseline.extend(((.01, .02, .1), (.01, .02, .1)))
    manager._gameplay_activity_dispatches["key:arrowright"] = {
        "control": "key:arrowright", "timestamp_s": now - .5,
        "episode_id": "ep", "scene_id": "scene", "held_capable": True,
        "released_at_s": None}

    result = None
    for frame_id in (1, 2):
        capture = now + frame_id * .2
        observation = replace(_observation(frame_id), episode_id="ep",
            captured_at_monotonic_s=capture, scene_id="scene",
            held_state={"keys": ["ArrowRight"]})
        features = SimpleNamespace(perceptual_hash=str(frame_id), scene_change=False,
            static=False, difference=.08, changed_fraction=.12, motion_x=1.0,
            motion_y=0.0, source_frame_id=frame_id,
            source_capture_monotonic_s=capture, source_timestamp_uncertain=False,
            source_episode_id="ep", source_scene_id="scene")
        result = manager.observe(observation, features=features, scene_id="scene",
            allowed_keys=("ArrowRight",))

    assert result is not None
    assert result.state == "active", result.evidence
    assert any("activity confirmed after dispatched gameplay input" in item
        for item in result.evidence)


def test_title_start_waits_for_two_fresh_input_free_baseline_frames():
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    result = None
    for frame_id in (1, 2):
        capture = now + frame_id * .2
        observation = replace(_observation(frame_id), episode_id="ep",
            captured_at_monotonic_s=capture, scene_id="scene")
        features = SimpleNamespace(perceptual_hash=f"{frame_id:04x}",
            source_frame_id=frame_id, source_capture_monotonic_s=capture,
            source_timestamp_uncertain=False, source_episode_id="ep",
            source_scene_id="scene", difference=.001, changed_fraction=.002,
            motion_x=.0, motion_y=.0)
        visual = ({"kind": "lifecycle", "label": "title", "confidence": .99,
            "similarity": .99, "region": (.2, .2, .6, .6),
            "associated_action": {"action": "press_key", "key": "Space",
                "duration": .05}, "source_frame_id": frame_id,
            "source_capture_s": capture, "source_episode_id": "ep",
            "source_timestamp_uncertain": False},)
        result = manager.observe(observation, features=features,
            visual_matches=visual, scene_id="scene", allowed_keys=("Space",))
        if frame_id == 1:
            assert result.action is None
            assert manager._gameplay_activity_idle_baseline

    assert result is not None and result.action is not None
    assert result.action["key"] == "Space"
    assert len(manager._gameplay_activity_idle_baseline) >= 2


def test_unclassified_public_start_screen_establishes_provenanced_baseline_before_input():
    from harnesses.cpu.visual import VisualFeatureExtractor

    source = Path(__file__).parent / "fixtures/lifecycle/blarglike_loading.jpg"
    assert source.is_file()
    extractor = VisualFeatureExtractor()
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    result = None
    for frame_id in (1, 2):
        capture = now + frame_id * .2
        feature = extractor.extract(source)
        feature = replace(feature, source_frame_id=frame_id,
            source_capture_monotonic_s=capture, source_timestamp_uncertain=False,
            source_episode_id="ep", source_scene_id="scene")
        observation = replace(_observation(frame_id), episode_id="ep",
            captured_at_monotonic_s=capture, scene_id="scene")
        result = manager.observe(observation, features=feature, scene_id="scene",
            public_instructions="Press any key to begin.", allowed_keys=("r", "ArrowDown"))
        assert manager._lifecycle_start_reference_hash == feature.perceptual_hash
        if frame_id == 1:
            assert result.action is None

    assert result is not None and result.state == "title"
    assert result.action is not None
    assert len(manager._gameplay_activity_idle_baseline) >= 2


def test_blarglike_captured_loading_to_playfield_frames_confirm_static_gameplay():
    from harnesses.cpu.visual import VisualFeatureExtractor

    fixture = Path(__file__).parent / "fixtures/lifecycle"
    loading = fixture / "blarglike_loading.jpg"
    playfield = fixture / "blarglike_playfield.jpg"
    assert loading.is_file() and playfield.is_file()
    extractor = VisualFeatureExtractor()
    source_features = extractor.extract(loading)
    active_features = extractor.extract(playfield)
    assert source_features.perceptual_hash != active_features.perceptual_hash

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._attempts = 1
    manager._last_dispatch_monotonic_s = now - .4
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ("ArrowDown",))
    manager._lifecycle_start_reference_hash = source_features.perceptual_hash
    manager._lifecycle_start_reference_capture_s = now - .5
    manager._lifecycle_start_episode_id = "ep"
    manager._lifecycle_start_scene_id = "scene"

    result = None
    for frame_id in (3, 4):
        capture = now + frame_id * .2
        features = replace(active_features, source_frame_id=frame_id,
            source_capture_monotonic_s=capture, source_timestamp_uncertain=False,
            source_episode_id="ep", source_scene_id="scene")
        observation = replace(_observation(frame_id), episode_id="ep",
            captured_at_monotonic_s=capture, scene_id="scene")
        result = manager.observe(observation, features=features, scene_id="scene",
            allowed_keys=("ArrowDown",))

    assert result is not None and result.state == "active"
    assert any("distinct post-dispatch playfield frames differ from the title source" in item
        for item in result.evidence)


def test_terminal_banner_ocr_preempts_expensive_full_frame_scans(tmp_path, monkeypatch):
    """A clear lower-screen terminal cue should not wait for full-frame OCR."""
    import harnesses.lifecycle as lifecycle
    from io import BytesIO
    from PIL import Image

    source = tmp_path / "terminal-banner.png"
    Image.new("RGB", (1600, 1000), "black").save(source)
    calls = []

    def fake_tesseract(args, *, input, **kwargs):
        image = Image.open(BytesIO(input))
        calls.append(image.size)
        if 4 < image.width / image.height < 7 and image.height > 700:
            return SimpleNamespace(returncode=0,
                stdout=b"== MISSION SUCCESS == Press 'R' to restart! ==")
        raise AssertionError("terminal OCR should return before secondary scans")

    monkeypatch.setattr(lifecycle.subprocess, "run", fake_tesseract)
    text = lifecycle._ocr_image(source, "tesseract")
    assert lifecycle.VisualLifecycleManager.classify_text(str(text)) == "success"
    assert len(calls) == 1
    assert text.full_frame_scan_complete is False

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "active"
    manager._text = text
    manager._text_source = lifecycle._OcrResult(str(text), "ep:1956", 1956, now,
        False, .2, "scene", "abcd", "ep", str(source),
        full_frame_scan_complete=text.full_frame_scan_complete)
    observation = replace(_observation(1957), episode_id="ep",
        captured_at_monotonic_s=now, scene_id="scene")
    features = SimpleNamespace(perceptual_hash="abcd", source_frame_id=1956,
        source_capture_monotonic_s=now, source_timestamp_uncertain=False,
        source_episode_id="ep", source_scene_id="scene")
    assert manager.observe(observation, features=features, scene_id="scene").state == "success"


def test_captured_blarglike_loading_frame_is_recognized_by_center_ocr():
    import shutil
    import harnesses.lifecycle as lifecycle

    source = Path(__file__).parent / "fixtures/lifecycle/blarglike_loading.jpg"
    executable = shutil.which("tesseract") or "/home/zodrak/.local/bin/tesseract"
    if not Path(executable).is_file():
        pytest.skip("local Tesseract is unavailable")
    assert lifecycle.VisualLifecycleManager.classify_text(
        lifecycle._ocr_image(source, executable)) == "loading"


def test_async_ocr_with_matching_source_frame_remains_actionable_within_processing_window():
    from harnesses.lifecycle import _OcrResult

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager._gameplay_activity_scene_id = "scene"
    manager._gameplay_activity_idle_baseline.extend(((0.0, 0.0, 0.0),) * 2)
    text = "PLAY SETTINGS CREDITS"
    manager._text = text
    manager._text_source = _OcrResult(text, "ep:1", 1, now - .6, False,
        .2, "scene", "abcd", "ep", None, (.45, .35, .1, .03), None, True)
    observation = replace(_observation(2), captured_at_monotonic_s=now,
        scene_id="scene")
    decision = manager.observe(observation, features=SimpleNamespace(
        perceptual_hash="abcd", source_frame_id=2,
        source_capture_monotonic_s=now, source_timestamp_uncertain=False,
        source_episode_id="ep", source_scene_id="scene"), scene_id="scene",
        allowed_keys=("Space",))

    assert decision.state == "title"
    assert decision.action is not None


def test_distinct_post_start_playfield_frames_confirm_gameplay_without_hud_ocr():
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    manager._awaiting_transition = True
    manager._attempts = 1
    manager._last_dispatch_monotonic_s = now - .1
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ("ArrowDown",))
    manager._lifecycle_start_reference_hash = "0000000000000000"
    manager._lifecycle_start_reference_capture_s = now - .2
    manager._lifecycle_start_episode_id = "ep"
    manager._lifecycle_start_scene_id = "scene"

    result = None
    for frame_id in (3, 4):
        capture = now + frame_id * .2
        observation = replace(_observation(frame_id), episode_id="ep",
            captured_at_monotonic_s=capture, scene_id="scene")
        features = SimpleNamespace(perceptual_hash="ffffffffffffffff",
            source_frame_id=frame_id, source_capture_monotonic_s=capture,
            source_timestamp_uncertain=False, source_episode_id="ep",
            source_scene_id="scene", difference=.08, changed_fraction=.12,
            motion_x=.0, motion_y=.0)
        result = manager.observe(observation, features=features, scene_id="scene",
            allowed_keys=("ArrowDown",))

    assert result is not None and result.state == "active"
    assert any("distinct post-dispatch playfield frames differ from the title source" in item
        for item in result.evidence)


def test_stable_playfield_frames_confirm_transition_after_input_driven_screen_change():
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._attempts = 1
    manager._last_dispatch_monotonic_s = now - .1
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ("ArrowDown",))
    manager._lifecycle_start_reference_hash = "0000000000000000"
    manager._lifecycle_start_reference_capture_s = now - .2
    manager._lifecycle_start_episode_id = "ep"
    manager._lifecycle_start_scene_id = "scene"

    result = None
    for frame_id in (3, 4):
        capture = now + frame_id * .2
        observation = replace(_observation(frame_id), episode_id="ep",
            captured_at_monotonic_s=capture, scene_id="scene")
        features = SimpleNamespace(perceptual_hash="ffffffffffffffff",
            source_frame_id=frame_id, source_capture_monotonic_s=capture,
            source_timestamp_uncertain=False, source_episode_id="ep",
            source_scene_id="scene", difference=0.0, changed_fraction=0.0,
            motion_x=0.0, motion_y=0.0)
        result = manager.observe(observation, features=features, scene_id="scene",
            allowed_keys=("ArrowDown",))

    assert result is not None and result.state == "active"
    assert any("distinct post-dispatch playfield frames differ from the title source" in item
        for item in result.evidence)


def test_off_line_captured_playfield_and_restart_screen_support_distinct_states():
    from pathlib import Path
    import harnesses.lifecycle as lifecycle

    active_frame = Path(__file__).parent / "fixtures/lifecycle/offline_active.jpg"
    restart_frame = Path(__file__).parent / "fixtures/lifecycle/offline_title_after_death.jpg"
    assert active_frame.is_file() and restart_frame.is_file()
    with Image.open(active_frame) as active, Image.open(restart_frame) as restart:
        assert active.size == restart.size == (640, 640)
        from PIL import ImageChops
        assert ImageChops.difference(active.convert("RGB"), restart.convert("RGB")).getbbox()

    assert VisualLifecycleManager.classify_text(
        "OFF LINE press space to start Score: 32 Highscore: 32") == "title"
    assert VisualLifecycleManager.classify_text("Score: 31") is None

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "active"
    manager._text = "OFF LINE press space to start Score: 32 Highscore: 32"
    manager._text_source = lifecycle._OcrResult(manager._text, "ep:35", 35, now,
        False, 7.0, "scene", "1234", "ep", str(restart_frame))
    title_observation = replace(_observation(36), episode_id="ep",
        captured_at_monotonic_s=now, scene_id="scene")
    title_features = SimpleNamespace(perceptual_hash="1234", source_frame_id=35,
        source_capture_monotonic_s=now, source_timestamp_uncertain=False,
        source_episode_id="ep", source_scene_id="scene")
    title_decision = manager.observe(title_observation, features=title_features,
        scene_id="scene")
    assert title_decision.state == "title"
    assert "ocr:title:ep:35" in title_decision.evidence


def test_fast_hud_is_not_accepted_when_full_screenshot_overlay_scan_times_out(
        tmp_path, monkeypatch):
    import subprocess
    import harnesses.lifecycle as lifecycle
    image_path = tmp_path / "frame.png"
    Image.new("RGB", (640, 640), "white").save(image_path)
    calls = 0
    def fake_run(args, **_kwargs):
        nonlocal calls
        calls += 1
        if calls == 1:
            return SimpleNamespace(returncode=0, stdout=b"Score: 23")
        raise subprocess.TimeoutExpired(args, 1.5)
    monkeypatch.setattr(subprocess, "run", fake_run)
    ocr = lifecycle._ocr_image(image_path, "tesseract")
    assert "Score: 23" in str(ocr)
    assert ocr.full_frame_scan_complete is False

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager._text = ocr
    manager._text_source = lifecycle._OcrResult(str(ocr), "ep:1", 1, now, False,
        .2, "scene", "abcd", "ep", str(image_path),
        full_frame_scan_complete=ocr.full_frame_scan_complete)
    observation = replace(_observation(2), captured_at_monotonic_s=now, scene_id="scene")
    decision = manager.observe(observation, features=_features("abcd"), scene_id="scene")
    assert decision.state != "active"


def test_generic_activity_does_not_override_established_title_or_credits_menu():
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ("ArrowDown",))
    manager._gameplay_activity_streak = 1
    manager._gameplay_activity_idle_baseline.extend(((.001, .002, 0), (.001, .002, 0)))
    manager._last_dispatch_monotonic_s = now - .1
    features = SimpleNamespace(perceptual_hash="abcd", static=False, difference=.05,
        changed_fraction=.2, motion_x=.2, motion_y=.2, source_frame_id=2,
        source_capture_monotonic_s=now, source_timestamp_uncertain=False,
        source_episode_id="ep", source_scene_id="scene")
    outcome = ActionOutcome(input_events=({"event": "keydown", "key": "Enter",
        "episode_id": "ep", "scene_id": "scene", "input_dispatch_monotonic_s": now - .1},))
    observation = replace(_observation(2), captured_at_monotonic_s=now,
        scene_id="scene", action_outcome=outcome)
    decision = manager.observe(observation, features=features, scene_id="scene",
        allowed_keys=("Enter",))
    assert decision.state != "active"
    assert "two changing agent-visible playfield frames followed actual input" in decision.evidence


def test_full_frame_menu_evidence_overrules_fast_hud_text():
    from harnesses.lifecycle import _OcrResult
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager._text = "Score: 23\nCredits"
    manager._text_source = _OcrResult(manager._text, "ep:1", 1, now, False, .2,
        "scene", "abcd", "ep", "frame.jpg", full_frame_scan_complete=True)
    observation = replace(_observation(2), captured_at_monotonic_s=now, scene_id="scene")
    decision = manager.observe(observation, features=_features("abcd"), scene_id="scene")
    assert decision.state == "title"


@pytest.mark.parametrize(("positive", "visual_label", "ocr_text", "expected"), [
    (True, None, "GAME OVER", "failure"),
    (True, "loading", "", "loading"),
    (True, "overlay", "", "overlay"),
    (True, None, "", "active"),
])
def test_positive_gameplay_confirmation_arbitrates_against_stronger_current_state(
        positive, visual_label, ocr_text, expected):
    from harnesses.lifecycle import _OcrResult
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._text = ocr_text
    manager._text_source = _OcrResult(ocr_text, "ep:1", 1, now, False, .2,
        "scene", "abcd", "ep", "frame.jpg") if ocr_text else None
    visual = (() if visual_label is None else ({
        "kind": "lifecycle", "label": visual_label, "confidence": .99,
        "similarity": .99, "signature_id": "current-state", "region": (.2,.2,.3,.2),
        "source_frame_id": 2, "source_capture_s": now,
        "source_timestamp_uncertain": False, "source_episode_id": "ep"},))
    observation = replace(_observation(2), captured_at_monotonic_s=now,
        scene_id="scene", visual_frame=SimpleNamespace(frame_id=2,
            captured_at_monotonic_s=now, timestamp_uncertain=False))
    decision = manager.observe(observation, features=_features("abcd"),
        visual_matches=visual, scene_id="scene", positive_gameplay_evidence=positive)
    assert decision.state == expected


@pytest.mark.parametrize(("changed", "expected"), [(.02, "active"), (0.0, "uncertain")])
def test_source_grounded_numeric_indicator_requires_observed_gameplay_change(changed, expected):
    from harnesses.lifecycle import _OcrResult
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ("ArrowDown",))
    manager._text = ""
    manager._text_source = _OcrResult("", "ep:1", 1, now - .05, False, .2,
        "scene", "abcd", "ep", "frame.jpg", None,
        {"value": "23", "region": (.13, .13, .04, .03)})
    features = SimpleNamespace(perceptual_hash="abcd", static=False,
        difference=.003 if changed else 0.0, changed_fraction=changed,
        motion_x=0.0, motion_y=0.0, source_frame_id=2,
        source_capture_monotonic_s=now, source_timestamp_uncertain=False,
        source_episode_id="ep", source_scene_id="scene")
    action = ActionOutcome(input_events=({"event": "keydown", "key": "ArrowRight",
        "episode_id": "ep", "scene_id": "scene", "input_dispatch_monotonic_s": now - .1},))
    observation = replace(_observation(2), captured_at_monotonic_s=now,
        scene_id="scene", action_outcome=action)
    decision = manager.observe(observation, features=features, scene_id="scene",
        allowed_keys=("ArrowRight",))
    assert decision.state == expected
    if expected == "active":
        assert any("source-grounded numeric indicator 23" in row and
            "observed post-input visual change" in row for row in decision.evidence)


def test_numeric_indicator_region_is_derived_from_source_glyph_components(monkeypatch):
    import subprocess
    import harnesses.lifecycle as lifecycle

    image = Image.new("RGB", (800, 600), "black")
    from PIL import ImageDraw, ImageFont
    draw = ImageDraw.Draw(image)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
    except OSError:
        font = ImageFont.load_default()
    draw.text((300, 240), "23", font=font, fill=(20, 120, 255))
    calls = 0
    def fake_run(*_args, **_kwargs):
        nonlocal calls
        calls += 1
        return SimpleNamespace(returncode=0, stdout=b"23")
    monkeypatch.setattr(subprocess, "run", fake_run)
    finding = lifecycle._numeric_indicator_from_frame(image, "tesseract")
    assert finding is not None and finding["value"] == "23"
    x, y, width, height = finding["region"]
    assert .35 < x < .5 and .35 < y < .5
    assert 0 < width < .1 and 0 < height < .1
    assert calls == 1


def test_fresh_title_ocr_outranks_broad_active_visual_signature():
    from harnesses.lifecycle import _OcrResult
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager._text = "Press Space to start"
    manager._text_source = _OcrResult(manager._text, "ep:1", 1, now, False, .2,
        "scene", "abcd", "ep", "frame.jpg")
    observation = replace(_observation(2), captured_at_monotonic_s=now, scene_id="scene")
    active = {"kind": "lifecycle", "label": "active", "confidence": .93,
        "similarity": .94, "signature_id": "broad-active", "region": (0, 0, 1, 1),
        "source_capture_s": now, "source_timestamp_uncertain": False, "source_episode_id": "ep"}
    assert manager.observe(observation, features=_features("abcd"),
        visual_matches=(active,), scene_id="scene").state == "title"


def test_low_motion_activity_below_old_idle_threshold_is_confirmed_after_input():
    from types import SimpleNamespace
    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._gameplay_activity_scene_id = "scene"
    manager._evidence_key = (None, None, None, None, "", ("ArrowDown",))
    manager._gameplay_activity_idle_baseline.extend(((.001, .003, .01), (.001, .003, .01)))
    result = None
    for index in (1, 2):
        capture = now + index * .2
        feature = SimpleNamespace(perceptual_hash=str(index), difference=.003,
            changed_fraction=.012, motion_x=.16, motion_y=0, source_frame_id=index,
            source_capture_monotonic_s=capture, source_timestamp_uncertain=False,
            source_episode_id="ep", source_scene_id="scene")
        event = ({"event": "keydown", "key": "ArrowRight", "episode_id": "ep",
            "scene_id": "scene", "input_dispatch_monotonic_s": capture - .01},) if index == 1 else ()
        obs = replace(_observation(index), captured_at_monotonic_s=capture,
            scene_id="scene", action_outcome=ActionOutcome(input_events=event))
        result = manager.observe(obs, features=feature, scene_id="scene", allowed_keys=("ArrowRight",))
    assert result.state == "active"


def test_learned_lifecycle_signature_supplies_its_public_transition_action():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    item = {"kind": "lifecycle", "label": "title", "meaning": "Start menu",
        "signature_id": "title-1", "region": (.2,.2,.6,.4), "confidence": .95,
        "associated_action": {"action": "press_key", "key": "Enter"}}
    result = manager.observe(_observation(0), features=_features("title"),
        visual_matches=[item], public_instructions="Start when ready",
        allowed_keys={"Enter"}, lifecycle_keys={"Enter"})
    assert result.state == "title"
    assert result.action["key"] == "Enter"


def test_lifecycle_mouse_action_is_normalized_validated_and_region_grounded():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    match = {"kind": "lifecycle", "label": "title", "meaning": "Start button",
        "signature_id": "title-click", "region": (.25, .4, .5, .2),
        "associated_action": {"action": "click"}, "confidence": .95}
    decision = manager.observe(_observation(0), features=_features("title"), visual_matches=[match],
        allowed_keys=(), allow_mouse=True, viewport=(200, 100))
    assert decision.action == {"action": "click", "x": 100, "y": 50}
    denied = manager.observe(_observation(0), features=_features("title"), visual_matches=[match],
        allowed_keys=(), allow_mouse=False, viewport=(200, 100))
    assert denied.action is None and denied.control_required


def test_lifecycle_success_continuation_is_retried_then_exhausted():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    manager.MAX_ATTEMPTS = 2
    success = [{"kind": "lifecycle", "label": "success", "meaning": "Level complete",
        "signature_id": "complete", "region": (.4, .4, .2, .2), "confidence": .98,
        "associated_action": {"action": "press_key", "key": "Enter"}}]
    first = manager.observe(_observation(0), visual_matches=success, allowed_keys={"Enter"})
    assert first.state == "success" and first.action["key"] == "Enter"
    waiting = manager.observe(_dispatched_observation(1, source_step=0, t=1.1, key="Enter"),
        visual_matches=success, allowed_keys={"Enter"})
    assert waiting.state == "success" and waiting.action is None and waiting.control_required
    retry = manager.observe(_observation(2, elapsed=2.2), visual_matches=success, allowed_keys={"Enter"})
    assert retry.state == "success" and retry.action["key"] == "Enter"
    exhausted = manager.observe(_dispatched_observation(3, source_step=2, t=3.3, key="Enter"),
        visual_matches=success, allowed_keys={"Enter"})
    assert exhausted.state == "success" and exhausted.action is None
    exhausted = manager.observe(replace(_observation(5), t=4.5), visual_matches=success, allowed_keys={"Enter"})
    assert exhausted.state == "recovery_exhausted" and exhausted.escalate
    assert manager.metrics["restart_attempts"] == 2


def test_animated_title_screen_does_not_become_gameplay_from_motion_alone():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    title = [{"kind": "lifecycle", "label": "title", "meaning": "Animated title screen",
        "signature_id": "title", "region": (.1, .1, .8, .5), "confidence": .98,
        "associated_action": {"action": "press_key", "key": "Space"}}]
    first = manager.observe(_observation(0), features=_features("hash1"), visual_matches=title,
        allowed_keys={"Space"})
    second = manager.observe(_observation(1), features=_features("hash2", scene_change=True), visual_matches=title,
        allowed_keys={"Space"})
    assert first.state == second.state == "title"
    assert second.control_required
    uncertain = VisualLifecycleManager(enabled=True, ocr_executable=None).observe(
        _observation(0), features=_features("changing", scene_change=True))
    assert uncertain.state == "uncertain" and not uncertain.control_required and uncertain.escalate


def test_lifecycle_recovery_exhaustion_resets_for_new_visual_strategy():
    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    manager.MAX_ATTEMPTS = 1
    first_signature = [{"kind": "lifecycle", "label": "failure", "meaning": "Try again button",
        "signature_id": "fail-a", "region": (.2, .2, .5, .4), "confidence": .98,
        "associated_action": {"action": "press_key", "key": "r"}}]
    first = manager.observe(_observation(0), visual_matches=first_signature, allowed_keys={"r"})
    exhausted = manager.observe(_dispatched_observation(1, source_step=0, t=1.1, key="r"),
        visual_matches=first_signature, allowed_keys={"r"})
    exhausted = manager.observe(replace(_observation(2), t=2.3),
        visual_matches=first_signature, allowed_keys={"r"})
    assert exhausted.state == "recovery_exhausted"
    replacement = [{**first_signature[0], "signature_id": "fail-b",
        "associated_action": {"action": "press_key", "key": "Enter"}}]
    recovered = manager.observe(_observation(3, elapsed=1.3), visual_matches=replacement,
        allowed_keys={"r", "Enter"})
    assert recovered.state == "failure" and recovered.action["key"] == "Enter"
    assert manager.metrics["confirmed_lifecycle_dispatches"] == 1


def test_rejection_penalties_use_keyboard_identity_and_are_scene_scoped():
    feedback = RejectionFeedback(enabled=True, suppression_s=30)
    action = {"action": "press_key", "key": "ArrowLeft", "candidate_id": "left"}
    candidates = ({"id": "left", "action": action},
                  {"id": "right", "action": {"action": "press_key", "key": "ArrowRight"}})
    cue = {"signature_id": "reject-1", "meaning": "Can't dig here"}
    _, onset = feedback.begin_frame(text="", visual_rejection=cue)
    event = feedback.observe("", action, scene_id="scene-1", now=1,
        confirmed_dispatch=True, visual_rejection=cue, execution_id="exec-1",
        observation_id="obs-1", cue_onset=onset)
    penalties = feedback.penalties(scene_id="scene-1", now=2, candidates=candidates)
    assert event and event["action_identity"] == "keys:ArrowLeft"
    assert penalties["left"] > 0 and "right" not in penalties
    assert not feedback.penalties(scene_id="scene-2", now=2, candidates=candidates)
    assert not feedback.penalties(scene_id="scene-1", now=40, candidates=candidates)


def test_cavebots_ocr_rejection_text_is_attributed_and_penalizes_same_action():
    feedback = RejectionFeedback(enabled=True, suppression_s=30)
    action = {"action": "press_key", "key": "d", "candidate_id": "dig"}
    cue_id, onset = feedback.begin_frame(text="Error: can't dig here", visual_rejection=None)
    assert cue_id and onset
    rejection = feedback.observe("Error: can't dig here", action, scene_id="cavebots:1",
        now=10, confirmed_dispatch=True, observation_id="obs:1", execution_id="exec:1",
        cue_onset=onset)
    assert rejection and rejection["confirmed"]
    penalties = feedback.penalties(scene_id="cavebots:1", now=11,
        candidates=({"id": "dig", "action": action},
                    {"id": "move", "action": {"action": "press_key", "key": "a"}}))
    assert penalties == {"dig": 0.8}


def test_ocr_wall_collision_feedback_penalizes_only_the_causal_direction():
    feedback = RejectionFeedback(enabled=True, suppression_s=30)
    action = {"action": "press_key", "key": "ArrowRight", "candidate_id": "right"}
    cue_text = "Ooof! You've run inte a wall."
    cue_id, onset = feedback.begin_frame(text=cue_text, visual_rejection=None)
    assert cue_id and onset
    rejection = feedback.observe(cue_text, action, scene_id="dungeon:1", now=10,
        confirmed_dispatch=True, observation_id="obs:wall", execution_id="exec:wall",
        physical_dispatch_id="dispatch:wall", cue_onset=onset)
    penalties = feedback.penalties(scene_id="dungeon:1", now=11,
        candidates=({"id": "right", "action": action},
                    {"id": "up", "action": {"action": "press_key", "key": "ArrowUp"}}))
    assert rejection and rejection["confirmed"]
    assert penalties == {"right": 0.8}


def test_wall_word_without_collision_feedback_is_not_a_rejection():
    feedback = RejectionFeedback(enabled=True)
    cue_id, onset = feedback.begin_frame(text="A wall is visible ahead", visual_rejection=None)
    assert cue_id is None and not onset


def test_persistent_wall_cue_identity_ignores_changing_hud_values():
    feedback = RejectionFeedback(enabled=True)
    first = "Battery: 23 / 50. Ooof! You've run inte a wall."
    second = "Battery: 22 / 50. Ooof! You've run inte a wall."
    first_id, first_onset = feedback.begin_frame(text=first, visual_rejection=None)
    second_id, second_onset = feedback.begin_frame(text=second, visual_rejection=None)
    assert first_id == second_id
    assert first_onset and not second_onset


def test_uncertain_capture_can_attribute_consistent_action_identity_by_game_time():
    def dispatch(execution_id, game_time, key="ArrowRight"):
        return {"event": "keydown", "key": key, "execution_id": execution_id,
            "event_id": f"physical:{execution_id}",
            "physical_dispatch_id": f"physical:{execution_id}",
            "parent_execution_id": execution_id, "source_observation_id": f"obs:{execution_id}",
            "source_scene_id": "scene", "action_index": 0,
            "input_dispatch_monotonic_s": 100.0 + game_time,
            "input_dispatch_game_time_s": game_time,
            "action": {"action": "press_key", "key": key, "duration": 0.05}}
    actions = causal_dispatched_actions(SimpleNamespace(action_outcome=SimpleNamespace(
        input_events=(dispatch("one", 1.7), dispatch("two", 1.9)))))
    causal, confidence = select_causal_action_identity(actions,
        captured_at_monotonic_s=None, captured_at_game_time_s=2.0,
        max_age_s=0.5, scene_id="scene")
    assert causal is not None and confidence == pytest.approx(0.8)
    assert causal["identity"] == "keys:ArrowRight"
    assert causal["execution_id"] is None
    assert causal["causal_dispatch_ids"] == ["physical:one", "physical:two"]
    mixed = causal_dispatched_actions(SimpleNamespace(action_outcome=SimpleNamespace(
        input_events=(dispatch("one", 1.7), dispatch("two", 1.9, "ArrowUp")))))
    assert select_causal_action_identity(mixed, captured_at_monotonic_s=None,
        captured_at_game_time_s=2.0, max_age_s=0.5, scene_id="scene")[0] is None


def test_repeated_rejection_increases_penalty_and_scene_change_reconsiders():
    feedback = RejectionFeedback(enabled=True, suppression_s=30)
    action = {"action": "click", "x": 400, "y": 160, "candidate_id": "click-a"}
    cue = {"signature_id": "same-cue", "meaning": "Can't dig here"}
    _, onset = feedback.begin_frame(text="", visual_rejection=cue)
    feedback.observe("", action, scene_id="scene-1", now=1,
        confirmed_dispatch=True, visual_rejection=cue, execution_id="exec-1", observation_id="obs-1",
        cue_onset=onset, viewport=(800, 400))
    # The same visible indicator persists after an unrelated action: no second count.
    _, onset = feedback.begin_frame(text="", visual_rejection=cue)
    assert not onset
    assert feedback.observe("", {"action": "press_key", "key": "Space"}, scene_id="scene-1", now=2,
        confirmed_dispatch=True, visual_rejection=cue, execution_id="exec-2", observation_id="obs-2",
        cue_onset=onset, viewport=(800, 400)) is None
    # A clear frame followed by the cue creates a distinct attributable occurrence.
    feedback.begin_frame(text="", visual_rejection=None)
    _, onset = feedback.begin_frame(text="", visual_rejection=cue)
    feedback.observe("", action, scene_id="scene-1", now=3,
        confirmed_dispatch=True, visual_rejection=cue, execution_id="exec-3", observation_id="obs-3",
        cue_onset=onset, viewport=(800, 400))
    candidates = ({"id": "click-a", "action": action},)
    penalty = feedback.penalties(scene_id="scene-1", now=4, candidates=candidates,
                                 viewport=(800, 400))["click-a"]
    assert penalty == 1.6
    feedback.scene_changed("scene-2")
    assert not feedback.penalties(scene_id="scene-2", now=3, candidates=candidates,
                                  viewport=(800, 400))


def test_pixel_and_normalized_coordinates_share_a_spatial_penalty_region():
    pixel = RejectionFeedback.action_identity(
        {"action": "click", "x": 200, "y": 200, "button": "left"}, viewport=(800, 400))
    normalized = RejectionFeedback.action_identity(
        {"action": "click", "x": .25, "y": .5, "coordinate_space": "normalized", "button": "left"}, viewport=(800, 400))
    distinct = RejectionFeedback.action_identity(
        {"action": "click", "x": .75, "y": .5, "coordinate_space": "normalized", "button": "left"}, viewport=(800, 400))
    assert pixel == normalized
    assert pixel != distinct


def test_delayed_macro_click_attribution_uses_visual_action_evidence():
    capture = time.monotonic()
    events = (
        {"event": "keydown", "action": "press_key", "key": "ArrowLeft",
         "execution_id": "macro:a", "parent_execution_id": "macro", "action_index": 0,
         "source_observation_id": "obs", "input_dispatch_monotonic_s": capture - .02},
        {"event": "mousedown", "action": "click_hold", "client_x": 600, "client_y": 200,
         "button_name": "left", "execution_id": "macro:b", "parent_execution_id": "macro",
         "action_index": 1, "source_observation_id": "obs",
         "input_dispatch_monotonic_s": capture - .18},
    )
    observation = HarnessObservation(1, .2, observation_id="obs", captured_at_monotonic_s=capture,
        action_outcome=ActionOutcome(input_events=events))
    actions = causal_dispatched_actions(observation, viewport=(800, 400))
    assert select_causal_dispatch(actions, captured_at_monotonic_s=capture) == (None, 0.0)
    selected, confidence = select_causal_dispatch(actions, captured_at_monotonic_s=capture,
        visual_rejection={"associated_action": {"action": "click"}})
    assert selected["action"] == "click_hold" and selected["x"] == 600
    assert selected["execution_id"] == "macro"
    assert confidence >= .8


def test_simultaneous_competing_dispatches_are_not_overconfidently_attributed():
    capture = time.monotonic()
    events = tuple({"event": "mousedown", "action": "click", "client_x": x, "client_y": 20,
        "button_name": "left", "execution_id": f"e{x}", "action_index": x,
        "source_observation_id": "obs", "input_dispatch_monotonic_s": capture - .01}
        for x in (10, 80))
    observation = HarnessObservation(1, .2, observation_id="obs", captured_at_monotonic_s=capture,
        action_outcome=ActionOutcome(input_events=events))
    actions = causal_dispatched_actions(observation, viewport=(100, 100))
    selected, confidence = select_causal_dispatch(actions, captured_at_monotonic_s=capture)
    assert selected is None and confidence == 0


def test_same_target_multiple_executions_remain_causally_ambiguous():
    capture = time.monotonic()
    events = tuple({"event": "mousedown", "action": "click_hold", "client_x": 40,
        "client_y": 70, "coordinate_space": "pixels", "button_name": "left",
        "execution_id": f"exec:{index}", "action_index": index,
        "source_observation_id": "obs", "input_dispatch_monotonic_s": capture-.1-index*.1}
        for index in range(2))
    observation = HarnessObservation(1, .2, observation_id="obs", captured_at_monotonic_s=capture,
        action_outcome=ActionOutcome(input_events=events))
    actions = causal_dispatched_actions(observation, viewport=(100, 100))
    selected, confidence = select_causal_dispatch(actions, captured_at_monotonic_s=capture,
        visual_rejection={"associated_action": {"action": "click", "x": .4, "y": .7,
            "coordinate_space": "normalized", "button": "left"}}, viewport=(100, 100))
    assert selected is None and confidence == 0


def test_saved_cavebots_rejection_onset_replay_recognizes_attributes_and_changes_cpu_selection():
    import json

    artifact = Path("data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots")
    trace_path = artifact/"trace.jsonl"
    if not trace_path.is_file():
        pytest.skip("saved V8.1 Cavebots trace is not present in this checkout")
    rows = [json.loads(line) for line in trace_path.read_text(encoding="utf-8").splitlines()]
    memory = VisualKnowledgeMemory()
    scene = "20261201_2155_r01_cavebots:3"
    for row in rows:
        payload = row.get("payload") or {}
        if (row.get("event_type") == "visual.signature_learned" and
                payload.get("kind") == "rejection" and
                payload.get("observation_id") in {
                    "20261201_2155_r01_cavebots:393", "20261201_2155_r01_cavebots:653"}):
            source_step = int(payload["observation_id"].rsplit(":", 1)[1])
            memory.learn(artifact/"observations"/f"observation_{source_step:06d}.png", payload,
                observation_id=payload["observation_id"], scene_id=payload.get("scene_id"))

    frame_paths = {step: artifact/"observations"/f"observation_{step:06d}.png"
                   for step in (1035, 1036, 1037)}
    assert memory.recognize(frame_paths[1035], scene_id=scene) == []
    matched = memory.recognize(frame_paths[1036], scene_id=scene)
    cue = next(item for item in matched if item["kind"] == "rejection")
    feedback = RejectionFeedback(enabled=True, suppression_s=30)
    _, onset_before = feedback.begin_frame(text="", visual_rejection=None)
    assert not onset_before
    cue_id, onset = feedback.begin_frame(text="", visual_rejection=cue)
    assert cue_id and onset

    observation_event = next(row for row in rows if row.get("event_type") == "observation.available"
        and (row.get("payload") or {}).get("step") == 1036)
    capture = observation_event["payload"]["capture_started_monotonic_s"]
    inputs = [dict(row["payload"]) for row in rows if row.get("event_type") == "input.dispatched"
        and capture - 2 <= (row.get("payload") or {}).get("input_dispatch_monotonic_s", float("inf")) <= capture]
    for event in inputs:
        event["source_scene_id"] = scene
    observation = HarnessObservation(1036, 218.3, episode_id="20261201_2155_r01_cavebots",
        observation_id="20261201_2155_r01_cavebots:1036", screenshot_path=frame_paths[1036],
        captured_at_monotonic_s=capture,
        action_outcome=ActionOutcome(input_events=tuple(inputs)))
    actions = causal_dispatched_actions(observation, viewport=(1600, 900))
    eligible_dispatches = {}
    eligible_hints = {}
    for hint in memory.action_hints(cue):
        for dispatch in collect_eligible_dispatches(actions, captured_at_monotonic_s=capture,
            scene_id=scene, visual_rejection={**cue, "associated_action": hint}, viewport=(1600, 900)):
            eligible_dispatches[dispatch["physical_dispatch_id"]] = dispatch
            eligible_hints[dispatch["physical_dispatch_id"]] = hint
    assert len(eligible_dispatches) == 1
    selected = next(iter(eligible_dispatches.values()))
    confidence, hint = .95, eligible_hints[selected["physical_dispatch_id"]]
    assert selected["action"] == "click_hold"
    assert selected["execution_id"] == "eef212c913ea4e56a35ce9098f728449"
    assert (selected.get("x"), selected.get("y")) == (800.0, 630.0)
    assert hint["y"] == .7
    rejection = feedback.observe("", selected, scene_id=scene, now=1,
        confirmed_dispatch=True, visual_rejection={**cue, "associated_action": hint},
        observation_id=observation.observation_id, execution_id=selected["execution_id"],
        certainty=confidence, viewport=(1600, 900), cue_onset=onset)
    assert rejection and rejection["target_region"] == "25:35"

    rejected = {"action": "click", "x": .5, "y": .7,
                "coordinate_space": "normalized", "button": "left"}
    alternative = {"action": "click", "x": .75, "y": .7,
                   "coordinate_space": "normalized", "button": "left"}
    baseline = AdaptiveExplorer(ExplorerConfig(seed=1))
    baseline.candidates = [rejected, alternative]
    assert baseline._select("replay", force_explore=True)[0] == 0
    adapted = AdaptiveExplorer(ExplorerConfig(seed=1))
    adapted.candidates = [rejected, alternative]
    pool = adapted.action_candidates()
    penalties = feedback.penalties(scene_id=scene, now=2, candidates=pool, viewport=(1600, 900))
    assert penalties[pool[0]["id"]] >= .8
    adapted.set_action_penalties(penalties)
    assert adapted._select("replay", force_explore=True)[0] == 1
    assert feedback.penalties(scene_id=scene, now=32, candidates=pool, viewport=(1600, 900)) == {}

    persistent = memory.recognize(frame_paths[1037], scene_id=scene)
    assert any(item["kind"] == "rejection" for item in persistent)
    _, persistent_onset = feedback.begin_frame(text="", visual_rejection=persistent[0])
    assert not persistent_onset


def test_visual_signatures_reject_low_quality_conflicting_and_inapplicable_matches(tmp_path: Path):
    learned = tmp_path / "learned.png"
    black = tmp_path / "black.png"
    red = Image.new("RGB", (64, 64), "black")
    for x in range(8, 56):
        for y in range(8, 56):
            red.putpixel((x, y), (255, 0, 0) if (x + y) % 2 else (0, 0, 255))
    red.save(learned)
    Image.new("RGB", (64, 64), "black").save(black)
    memory = VisualKnowledgeMemory()
    finding = {"kind": "lifecycle", "label": "title", "meaning": "Start menu",
        "region": [.1, .1, .8, .8], "visual_anchor": "red blue patterned menu",
        "associated_action": None, "confidence": .98}
    assert memory.learn(learned, dict(finding, confidence=.3), observation_id="low", scene_id="s") is None
    assert memory.learn(learned, finding, observation_id="title", scene_id="s") is not None
    assert memory.learn(learned, dict(finding, label="overlay", meaning="Pause overlay"),
        observation_id="overlay", scene_id="s") is not None
    conflict = memory.recognize(learned, scene_id="s")
    assert conflict and conflict[0]["label"] == "uncertain"
    # Resolve the conflict by removing the alternate label; black background stays a non-match.
    memory._items = [item for item in memory._items if item.label == "title"]
    assert memory.recognize(learned, scene_id="s")[0]["label"] == "title"
    assert memory.recognize(black, scene_id="s") == []
    mechanic = dict(finding, kind="mechanic", label="diggable", meaning="dirt tile")
    memory.learn(learned, mechanic, observation_id="mechanic", scene_id="s")
    assert not any(item["kind"] == "mechanic" for item in memory.recognize(learned, scene_id="other"))


def test_delayed_ocr_is_discarded_when_capture_or_scene_is_stale():
    async def run():
        manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
        future = asyncio.get_running_loop().create_future()
        future.set_result("GAME OVER")
        manager._task = future
        manager._task_source = ("old-observation", None, time.monotonic() - .1,
            False, 0.0, "same-scene", "ffffffffffffffff", "ep", None)
        result = manager.observe(_observation(1), features=_features("0000000000000000"),
            scene_id="same-scene")
        assert manager._text == ""
        assert result.state == "uncertain"
        await asyncio.sleep(0)
    asyncio.run(run())


def test_delayed_ocr_from_before_new_lifecycle_dispatch_cannot_confirm_transition():
    from harnesses.lifecycle import _OcrResult

    manager = VisualLifecycleManager(enabled=True, ocr_executable=None)
    manager.state = "title"
    manager._awaiting_transition = True
    dispatch = time.monotonic()
    manager._last_dispatch_monotonic_s = dispatch
    manager._last_dispatch_t = 0.2
    manager._text = "SCORE 42"
    manager._text_source = _OcrResult("SCORE 42", "ep:1", 1, dispatch - .1,
        False, .2, "scene", "abcd", "ep", "frame-1.jpg")
    current = replace(_observation(2, .2), t=.4,
        captured_at_monotonic_s=dispatch + .05, scene_id="scene")

    decision = manager.observe(current, features=_features("abcd"), scene_id="scene",
        public_instructions="Press Space to start", allowed_keys={"Space"})

    assert decision.state != "active"


def test_generic_activity_requires_distinct_certain_post_input_frames():
    from types import SimpleNamespace

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    def obs(index, capture, frame_id, *, dispatch=None, uncertain=False, difference=.1, changed=.15):
        events = (() if dispatch is None else ({"event": "keydown", "key": "ArrowRight",
            "input_dispatch_monotonic_s": dispatch},))
        features = SimpleNamespace(perceptual_hash=str(frame_id), static=False,
            difference=difference, changed_fraction=changed, motion_x=1.0, motion_y=0.0,
            source_frame_id=frame_id, source_capture_monotonic_s=capture,
            source_timestamp_uncertain=uncertain, source_episode_id="ep", source_scene_id="scene")
        observation = replace(_observation(index), captured_at_monotonic_s=capture,
            action_outcome=ActionOutcome(input_events=events))
        result = manager.observe(observation, features=features, scene_id="scene",
            allowed_keys=("ArrowRight",))
        return result
    # Input-free animated menu frames establish a baseline.
    obs(1, now - .4, 1, difference=.02, changed=.02)
    obs(2, now - .2, 2, difference=.02, changed=.02)
    first = obs(3, now, 3, dispatch=now - .01)
    assert first.state != "active"
    assert manager._gameplay_activity_streak == 1
    duplicate = obs(4, now + .05, 3, dispatch=now - .01)
    assert manager._gameplay_activity_streak == 1
    # A fresh manager sees only an input dispatched after its source frame.
    pre_dispatch = VisualLifecycleManager(ocr_executable=None)
    pre_dispatch.state = "uncertain"
    pre_capture = now + .1
    pre_features = SimpleNamespace(perceptual_hash="pre", static=False,
        difference=.1, changed_fraction=.15, motion_x=1.0, motion_y=0.0,
        source_frame_id=4, source_capture_monotonic_s=pre_capture,
        source_timestamp_uncertain=False, source_episode_id="ep", source_scene_id="scene")
    before = replace(_observation(5), captured_at_monotonic_s=pre_capture,
        action_outcome=ActionOutcome(input_events=({"event": "keydown", "key": "ArrowRight",
            "input_dispatch_monotonic_s": pre_capture + .01},)))
    assert pre_dispatch.observe(before, features=pre_features, scene_id="scene",
        allowed_keys=("ArrowRight",)).state != "active"
    uncertain = obs(6, now + .2, 5, dispatch=now + .19, uncertain=True)
    assert uncertain.state != "active"


def test_low_amplitude_gameplay_motion_confirms_active_after_idle_baseline():
    """Small moving sprites over a steady playfield still count as gameplay."""
    from types import SimpleNamespace

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "loading"

    def observe(index, capture, *, difference, changed, motion=0.0, dispatch=None):
        events = (() if dispatch is None else ({
            "event": "keydown", "key": "ArrowRight",
            "episode_id": "ep", "scene_id": "scene",
            "input_dispatch_monotonic_s": dispatch,
        },))
        features = SimpleNamespace(perceptual_hash=f"frame-{index}", static=True,
            difference=difference, changed_fraction=changed,
            motion_x=motion, motion_y=0.0,
            source_frame_id=index, source_capture_monotonic_s=capture,
            source_timestamp_uncertain=False, source_episode_id="ep",
            source_scene_id="scene")
        observation = replace(_observation(index), episode_id="ep", scene_id="scene",
            captured_at_monotonic_s=capture,
            action_outcome=ActionOutcome(input_events=events))
        return manager.observe(observation, features=features, scene_id="scene",
            allowed_keys=("ArrowRight",))

    observe(1, now - .4, difference=.0001, changed=.001)
    observe(2, now - .2, difference=.0002, changed=.002)
    first = observe(3, now, difference=.009, changed=.045, motion=1.0,
        dispatch=now - .01)
    assert first.state != "active"
    second = observe(4, now + .2, difference=.010, changed=.05, motion=1.0,
        dispatch=now + .19)
    assert second.state == "active"
    assert any("source:ep:4:capture=" in item and "uncertain=False" in item
        for item in second.evidence)
    assert any("two changing agent-visible" in item for item in second.evidence)


def test_sync_lifecycle_observation_does_not_schedule_ocr_without_event_loop():
    screenshot = Path(__file__).parent / "fixtures/lifecycle/v8_8_1_20261203_1738/off_line_title.jpg"
    manager = VisualLifecycleManager(ocr_executable="tesseract")
    observation = replace(_observation(1), screenshot_path=screenshot,
        captured_at_monotonic_s=time.monotonic())
    manager.observe(observation, scene_id="scene")
    assert manager._task is None


def test_delayed_ocr_recognizes_original_source_state_without_overwriting_current(monkeypatch):
    from io import BytesIO
    from PIL import Image
    from types import SimpleNamespace
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    import harnesses.lifecycle as lifecycle

    async def run():
        monkeypatch.setattr(lifecycle, "_ocr_image", lambda *_args: "Loading...")
        manager = VisualLifecycleManager(ocr_executable="tesseract")
        image = BytesIO()
        Image.new("RGB", (80, 60), "black").save(image, format="JPEG")
        captured = time.monotonic()
        source_frame = preprocess_frame(CapturedFrame(31, "ep", captured, captured,
            image.getvalue()))
        source = replace(_observation(1), visual_frame=source_frame,
            screenshot_path=None, captured_at_monotonic_s=captured,
            capture_timestamp_uncertain=False)
        manager.observe(source, features=SimpleNamespace(perceptual_hash="0000000000000000"),
            scene_id="scene")
        first_task = manager._task
        assert first_task is not None
        await first_task

        later_capture = captured + .2
        current_frame = preprocess_frame(CapturedFrame(32, "ep", later_capture, later_capture,
            image.getvalue()))
        current = replace(_observation(2), visual_frame=current_frame,
            screenshot_path=None, captured_at_monotonic_s=later_capture,
            capture_timestamp_uncertain=False)
        # This startup cadence is intentionally faster than the steady-state
        # OCR cadence while preserving one in-flight request.
        manager._last_ocr_schedule = time.monotonic() - .3
        result = manager.observe(current,
            features=SimpleNamespace(perceptual_hash="ffffffffffffffff"), scene_id="scene")
        assert result.source_recognition == {
            "state": "loading",
            "evidence_type": "text_state",
            "recognized_text_excerpt": "Loading...",
            "numeric_indicator": None,
            "source_observation_id": "ep:1",
            "source_frame_id": 31,
            "source_capture_monotonic_s": captured,
            "source_capture_timestamp_uncertain": False,
            "source_episode_id": "ep",
            "source_scene_id": "scene",
            "source_screenshot": None,
            "recognized_at_monotonic_s": result.source_recognition["recognized_at_monotonic_s"],
        }
        assert result.state == "uncertain"
        assert manager._text == ""
        assert manager._task is not None and manager._task is not first_task
        manager._task.cancel()
        try:
            await manager._task
        except asyncio.CancelledError:
            pass

    asyncio.run(run())


def test_numeric_ocr_source_is_traced_even_when_not_yet_supported_as_active():
    from concurrent.futures import Future
    from harnesses.lifecycle import _OcrText

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    source = _OcrText("", numeric_indicator={"value": "4",
        "region": (.13, .13, .03, .04)}, full_frame_scan_complete=True)
    future = Future(); future.set_result(source)
    manager._task = future
    manager._task_source = ("ep:10", 10, now, False, 2.0, "scene", "abcd", "ep", None)
    current = replace(_observation(11), t=2.2, episode_id="ep", observation_id="ep:11",
        captured_at_monotonic_s=now + .2, scene_id="scene")

    decision = manager.observe(current, features=_features("abcd"), scene_id="scene")

    assert decision.source_recognition is not None
    assert decision.source_recognition["evidence_type"] == "numeric_indicator"
    assert decision.source_recognition["state"] is None
    assert decision.source_recognition["numeric_indicator"]["value"] == "4"


def test_scene_change_invalidates_old_dispatch_and_new_scene_input_can_qualify():
    from types import SimpleNamespace

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"

    def observe(index, capture, scene, *, difference=.01, dispatch=None, held=None):
        events = (() if dispatch is None else ({"event": "keydown", "key": "ArrowRight",
            "episode_id": "ep", "scene_id": scene,
            "input_dispatch_monotonic_s": dispatch},))
        features = SimpleNamespace(perceptual_hash=f"{scene}-{index}", static=False,
            difference=difference, changed_fraction=.15 if difference > .025 else .01,
            motion_x=1.0 if difference > .025 else 0.0, motion_y=0.0,
            source_frame_id=index, source_capture_monotonic_s=capture,
            source_timestamp_uncertain=False, source_episode_id="ep", source_scene_id=scene)
        observation = replace(_observation(index), episode_id="ep", scene_id=scene,
            captured_at_monotonic_s=capture, held_state=held,
            action_outcome=ActionOutcome(input_events=events))
        return manager.observe(observation, features=features, scene_id=scene,
            allowed_keys=("ArrowRight",))

    observe(1, now, "scene-a", difference=.01,
        dispatch=now - .01, held={"keys": ["ArrowRight"]})
    assert manager._gameplay_activity_dispatches
    # The old held control and dispatch are discarded at the scene boundary.
    observe(2, now + .1, "scene-b", difference=.1,
        held={"keys": ["ArrowRight"]})
    assert not manager._gameplay_activity_dispatches
    assert manager._gameplay_activity_streak == 0
    observe(3, now + .2, "scene-b", difference=.01)
    observe(4, now + .3, "scene-b", difference=.01)
    first = observe(5, now + .4, "scene-b", difference=.1,
        dispatch=now + .39, held={"keys": ["ArrowRight"]})
    assert first.state != "active"
    assert manager._gameplay_activity_streak == 1
    assert first.confirmation_gates["activity_streak"] == 1
    assert "two_frame_activity_or_title_transition_confirmation_not_reached" in \
        first.confirmation_gates["rejection_gates"]
    second = observe(6, now + .5, "scene-b", difference=.12,
        held={"keys": ["ArrowRight"]})
    assert second.state == "active"
    assert second.confirmation_gates["accepted_active_confirmation"]


def test_unrelated_held_key_and_released_input_do_not_extend_dispatch_evidence():
    from types import SimpleNamespace

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"

    def observe(index, capture, events=(), held=None, difference=.01):
        scene = "scene"
        features = SimpleNamespace(perceptual_hash=str(index), static=False,
            difference=difference, changed_fraction=.15 if difference > .025 else .01,
            motion_x=1.0 if difference > .025 else 0.0, motion_y=0.0,
            source_frame_id=index, source_capture_monotonic_s=capture,
            source_timestamp_uncertain=False, source_episode_id="ep", source_scene_id=scene)
        observation = replace(_observation(index), episode_id="ep", scene_id=scene,
            captured_at_monotonic_s=capture, held_state=held,
            action_outcome=ActionOutcome(input_events=tuple(events)))
        return manager.observe(observation, features=features, scene_id=scene,
            allowed_keys=("ArrowRight", "q"))

    observe(1, now - .4)
    observe(2, now - .2)
    observe(3, now, ({"event": "keydown", "key": "ArrowRight", "episode_id": "ep",
        "scene_id": "scene", "input_dispatch_monotonic_s": now - .01},),
        held={"keys": ["ArrowRight"]})
    # The observation showing release starts the discrete response window.
    observe(4, now + 1.2, held={"keys": ["q"]}, difference=.12)
    assert manager._gameplay_activity_streak == 1
    # A different held key cannot extend that window after it expires.
    observe(5, now + 2.3, held={"keys": ["q"]}, difference=.12)
    assert manager._gameplay_activity_streak == 0
    assert not manager._gameplay_activity_dispatches

    # A new physical input can qualify only while its own held interval remains
    # open, and the corresponding keyup closes that interval.
    observe(6, now + 2.4, ({"event": "keydown", "key": "ArrowRight", "episode_id": "ep",
        "scene_id": "scene", "input_dispatch_monotonic_s": now + 2.39},),
        held={"keys": ["ArrowRight"]}, difference=.01)
    observe(7, now + 2.9, held={"keys": ["ArrowRight"]}, difference=.12)
    assert manager._gameplay_activity_streak == 1
    observe(8, now + 3.6, ({"event": "keyup", "key": "ArrowRight", "episode_id": "ep",
        "scene_id": "scene", "input_dispatch_monotonic_s": now + 3.59},),
        held={}, difference=.12)
    assert manager._gameplay_activity_streak == 2
    observe(9, now + 4.7, held={}, difference=.12)
    assert manager._gameplay_activity_streak == 0


def test_animated_title_and_unrelated_held_input_do_not_confirm_gameplay():
    from types import SimpleNamespace

    now = time.monotonic()
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "title"
    for index in range(1, 5):
        capture = now + index * .1
        features = SimpleNamespace(perceptual_hash=str(index), static=False,
            difference=.2, changed_fraction=.4, motion_x=3.0, motion_y=1.0,
            source_frame_id=index, source_capture_monotonic_s=capture,
            source_timestamp_uncertain=False, source_episode_id="ep", source_scene_id="scene")
        observation = replace(_observation(index), captured_at_monotonic_s=capture,
            held_state={"keys": ["Shift"]}, action_outcome=ActionOutcome(input_events=({
                "event": "keydown", "key": "Shift", "input_dispatch_monotonic_s": capture - .01},)))
        decision = manager.observe(observation, features=features,
            public_instructions="Arrow keys move. Press Space to start.",
            allowed_keys=("ArrowLeft", "ArrowRight"), scene_id="scene")
    assert decision.state != "active"
    assert manager.metrics["successful_transitions"] == 0


def test_ocr_rejection_provenance_uses_visual_frame_capture_metadata(monkeypatch):
    from io import BytesIO
    from PIL import Image
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    import harnesses.lifecycle as lifecycle

    async def run():
        monkeypatch.setattr(lifecycle, "_ocr_image", lambda *_args: "INVALID ACTION")
        manager = VisualLifecycleManager(enabled=True, ocr_executable="tesseract")
        payload = BytesIO()
        Image.new("RGB", (80, 60), "white").save(payload, format="JPEG")
        captured = time.monotonic() - .01
        frame = preprocess_frame(CapturedFrame(42, "ep", captured, captured,
            payload.getvalue()))
        observation = replace(_observation(2), visual_frame=frame,
            screenshot_path=None, captured_at_monotonic_s=captured + .02,
            capture_timestamp_uncertain=False)
        manager.observe(observation, features=_features("abcd"), scene_id="ep:0")
        assert manager._task_source[1] == 42
        assert manager._task_source[2] == captured
        assert manager._task_source[3] is False
        await manager._task
        manager.observe(replace(observation, step_index=3, t=.6),
            features=_features("abcd"), scene_id="ep:0")
        assert manager._text_source.frame_id == 42
        assert manager._text_source.captured_at_monotonic_s == captured
    asyncio.run(run())


def test_vlm_visual_finding_schema_and_validation_are_explicit():
    schema = structured_response_schema(V81_RESPONSE_SCHEMA_VERSION, {"left", "space"})
    assert "visual_findings" in schema["required"]
    finding = {"kind": "lifecycle", "label": "title",
        "meaning": "Start menu is visible", "region": [0.1, 0.1, 0.8, 0.3],
        "visual_anchor": "large centered title text",
        "associated_action": {"action": "press_key", "key": "Space"},
        "confidence": 0.9}
    valid = validate_visual_findings([finding], allowed_keys={"Space"})
    assert valid[0]["associated_action"]["key"] == "Space"
    mouse = dict(finding, associated_action={"action": "click", "x": .5, "y": .5,
        "coordinate_space": "normalized"})
    assert validate_visual_findings([mouse], allowed_keys={"Space"})[0]["associated_action"]["action"] == "click"
    try:
        validate_visual_findings([mouse], allowed_keys={"Space"}, allow_mouse=False)
    except ValueError as exc:
        assert "mouse input" in str(exc)
    else:
        raise AssertionError("unavailable mouse lifecycle action was accepted")
    invalid = dict(finding, associated_action={"action": "press_key", "key": "F12"})
    try:
        validate_visual_findings([invalid], allowed_keys={"Space"})
    except ValueError as exc:
        assert "public control" in str(exc)
    else:
        raise AssertionError("unknown visual action was accepted")


def test_vlm_learned_visual_signature_is_cpu_recognizable_without_ocr(tmp_path: Path):
    title = tmp_path / "title.png"
    replay = tmp_path / "title-replay.png"
    changed = tmp_path / "changed.png"
    image = Image.new("RGB", (64, 64), "black")
    for x in range(10, 54):
        for y in range(8, 24):
            image.putpixel((x, y), (255, 0, 0) if (x + y) % 2 else (255, 255, 255))
    image.save(title)
    image.save(replay)
    changed_image = Image.new("RGB", (64, 64), "black")
    changed_image.save(changed)
    memory = VisualKnowledgeMemory()
    signature = memory.learn(title, {"kind": "lifecycle", "label": "title",
        "meaning": "Start screen", "region": [0.1, 0.1, 0.8, 0.4],
        "visual_anchor": "red and white title pattern",
        "associated_action": {"action": "press_key", "key": "Space"},
        "confidence": 0.95}, observation_id="ep:0", scene_id="scene:0")
    assert signature is not None
    assert memory.recognize(replay, scene_id="different-scene")[0]["label"] == "title"
    assert not memory.recognize(changed, scene_id="scene:0")
    assert memory.summaries()[0]["meaning"] == "Start screen"


def test_learned_visual_rejection_is_correlated_to_actual_dispatched_action():
    feedback = RejectionFeedback(enabled=True)
    action = {"action": "click", "x": 400, "y": 160, "candidate_id": "dig"}
    signature = {"signature_id": "sig-1", "meaning": "Can't dig here"}
    _, onset = feedback.begin_frame(text="", visual_rejection=signature)
    assert feedback.observe("", action, scene_id="cave", now=1,
        confirmed_dispatch=False, visual_rejection=signature, cue_onset=onset) is None
    feedback.begin_frame(text="", visual_rejection=None)
    _, onset = feedback.begin_frame(text="", visual_rejection=signature)
    result = feedback.observe("", action, scene_id="cave", now=2,
        confirmed_dispatch=True, visual_rejection=signature, execution_id="macro:act:2",
        observation_id="obs-2", cue_onset=onset)
    assert result["signature_id"] == "sig-1"
    assert result["candidate_id"] == "dig"


def test_duplicate_rejection_representation_is_deduplicated_by_observation_and_execution():
    feedback = RejectionFeedback(enabled=True)
    action = {"action": "press_key", "key": "ArrowDown"}
    cue = {"signature_id": "cue-1", "meaning": "Cannot dig here"}
    result = feedback.observe("", action, scene_id="cave", now=1,
        confirmed_dispatch=True, visual_rejection=cue, observation_id="obs-1",
        execution_id="exec-1", cue_onset=True)
    repeated = feedback.observe("", action, scene_id="cave", now=1,
        confirmed_dispatch=True, visual_rejection=cue, observation_id="obs-1",
        execution_id="exec-1", cue_onset=True)
    assert result is not None and repeated is None
    assert len(feedback.events) == 1


def test_accepted_visual_findings_are_stored_in_episode_memory(tmp_path: Path):
    image_path = tmp_path / "known.png"
    image = Image.new("RGB", (32, 32), "black")
    for x in range(32):
        for y in range(32):
            image.putpixel((x, y), (255, 0, 0) if x % 2 else (0, 0, 255))
    image.save(image_path)
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1-coaching")
    harness._episode_id = "ep"
    proposal = SimpleNamespace(
        request=SimpleNamespace(episode_id="ep", request_id="request-1", observation_id="ep:1",
            request_type="minimal_coaching",
            source_scene_id="scene:1", source_screenshot_path=str(image_path)),
        guidance=None,
        staged_strategic_update={"persistent_knowledge": {}, "scene_state": {},
            "visual_findings": [{"kind": "rejection", "label": "can't dig",
                "meaning": "The target cannot be dug", "region": [0, 0, 1, 1],
                "visual_anchor": "red error banner", "associated_action": None,
                "confidence": 0.9}]},
        proposal_id="p1")
    harness._commit_strategic_update(proposal)
    assert harness.metrics["visual_signatures_learned"] == 1
    assert harness.visual_knowledge.recognize(image_path, scene_id="scene:1")[0]["meaning"] == "The target cannot be dug"


def test_deterministic_rejection_replay_reduces_rejected_candidate_selection_by_over_80_percent(tmp_path: Path):
    from harnesses.base import ActionOutcome
    rejected = {"action": "click", "x": 0.25, "y": 0.5, "coordinate_space": "normalized", "button": "left"}
    alternative = {"action": "click", "x": 0.75, "y": 0.5, "coordinate_space": "normalized", "button": "left"}
    baseline = AdaptiveExplorer(ExplorerConfig(seed=1))
    adapted = AdaptiveExplorer(ExplorerConfig(seed=1))
    baseline.candidates = [rejected, alternative]
    adapted.candidates = [rejected, alternative]
    signature_image = tmp_path / "rejection.png"
    image = Image.new("RGB", (100, 100), "black")
    for x in range(10, 40):
        for y in range(5, 20):
            image.putpixel((x, y), (255, 0, 0) if (x + y) % 2 else (0, 0, 255))
    image.save(signature_image)
    visual = VisualKnowledgeMemory()
    signature = visual.learn(signature_image, {"kind": "rejection", "label": "can't dig",
        "meaning": "Can't dig here", "region": [.1, .05, .3, .15],
        "visual_anchor": "red and blue rejection banner", "associated_action": None,
        "confidence": .98}, observation_id="discover", scene_id="scene")
    feedback = RejectionFeedback(enabled=True)
    baseline_repeats = 0
    adapted_repeats = 0
    candidates = adapted.action_candidates()
    for step in range(100):
        baseline_repeats += baseline._select("replay", force_explore=True)[0] == 0
        selected, _ = adapted._select("replay", force_explore=True)
        if selected == 0:
            adapted_repeats += 1
            capture = time.monotonic()
            event = {"event": "mousedown", "action": "click", "client_x": 25,
                "client_y": 50, "button_name": "left", "execution_id": f"macro:{step}",
                "parent_execution_id": f"macro:{step}", "candidate_id": adapted._action_id(0, rejected),
                "action_index": 0, "source_observation_id": f"obs:{step}",
                "input_dispatch_monotonic_s": capture - .01}
            observation = HarnessObservation(step, step * .2, screenshot_path=signature_image,
                observation_id=f"obs:{step}", captured_at_monotonic_s=capture,
                action_outcome=ActionOutcome(input_events=(event,)))
            matched = visual.recognize(signature_image, scene_id="scene")[0]
            causal, certainty = select_causal_dispatch(
                causal_dispatched_actions(observation, viewport=(100, 100)),
                captured_at_monotonic_s=capture)
            _, onset = feedback.begin_frame(text="", visual_rejection=matched)
            feedback.observe("", causal, scene_id="scene", now=1,
                confirmed_dispatch=bool(causal and causal["dispatches"]),
                visual_rejection=matched, observation_id=f"obs:{step}",
                execution_id=causal["execution_id"], certainty=certainty,
                viewport=(100, 100), cue_onset=onset)
            adapted.set_action_penalties(feedback.penalties(scene_id="scene", now=1,
                candidates=candidates, viewport=(100, 100)))
        else:
            feedback.begin_frame(text="", visual_rejection=None)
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
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1-coaching",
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
        for x in range(12, 22):
            for y in range(12, 22):
                image.putpixel((x, y), (255, 0, 0) if (x + y) % 2 else (0, 0, 255))
        image.save(active_path)
        started = time.monotonic()
        first = await harness.decide(HarnessObservation(0, 0, screenshot_path=first_path,
            episode_id="test", observation_id="test:0", captured_at_monotonic_s=started,
            remaining_s=10))
        assert first.decision.plan.actions[0].get("key") == "Space", first.decision.plan.actions
        assert first.release_inputs
        harness.visual_knowledge.learn(active_path, {"kind": "lifecycle", "label": "active",
            "meaning": "HUD and active playfield", "region": [.2, .2, .6, .6],
            "visual_anchor": "colored active field", "associated_action": None,
            "confidence": .98}, observation_id="learned", scene_id="scene:0")
        dispatch = {"event": "keydown", "action": "press_key", "key": "Space",
            "source_observation_id": "test:0", "execution_id": "start:0",
            "action_index": 0, "input_dispatch_monotonic_s": started + .05}
        second = await harness.decide(HarnessObservation(1, 0.2, screenshot_path=first_path,
            episode_id="test", observation_id="test:1",
            captured_at_monotonic_s=started + .2, remaining_s=9.8,
            action_outcome=ActionOutcome(input_events=(dispatch,))))
        assert harness.last_trace["lifecycle"]["state"] == "title"
        assert not second.release_inputs and not second.decision.plan.actions
        third = await harness.decide(HarnessObservation(2, 1.4, screenshot_path=active_path,
            episode_id="test", observation_id="test:2",
            captured_at_monotonic_s=started + 1.4, remaining_s=8.6))
        assert harness.last_trace["lifecycle"]["state"] == "active"
        assert {"action_effect_processing", "visual_signature_recognition",
                "lifecycle_and_rejection", "arbitration"} <= set(
                    harness.last_trace["decision_phase_latency_s"])
        assert abs(harness.lifecycle_manager.metrics["recovery_latency_s"][0] - 1.35) < 1e-6
        assert all(action.get("key") != "Space" for action in third.decision.plan.actions)
        await harness.close()
    asyncio.run(run())


@pytest.mark.parametrize(("with_visual_frame", "timestamp_uncertain"), [
    (False, False), (True, False), (True, True)])
def test_hybrid_decide_recognizes_rejection_from_source_frame(
        tmp_path, with_visual_frame, timestamp_uncertain):
    async def run():
        from harnesses.cpu.frames import CapturedFrame, preprocess_frame
        game = GameDefinition(game_name="test", game_rules="Click targets with the mouse.",
            game_roles=[PlayerRole(name="player", controls=RoleControls(allowed_keys={"Space"}),
                context=RoleContext(role_description="player", control_notes="Use mouse"))],
            width=100, height=100)
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
            explorer_config=ExplorerConfig(seed=67), lifecycle_enabled=False,
            action_rejection_enabled=True)
        await harness.activate(HarnessContext("test", game, None, ActionContract(), seed=67))
        harness._schedule = lambda observation: None
        harness.visual_knowledge.recognize = lambda *_args, **_kwargs: [{
            "kind": "rejection", "label": "invalid", "meaning": "Invalid action",
            "signature_id": "rejection-1", "region": (.4, .4, .2, .2),
            "confidence": .99, "similarity": .99,
            "associated_action": {"action": "click", "x": .5, "y": .5,
                "coordinate_space": "normalized"}}]
        capture = time.monotonic()
        event = {"event": "mousedown", "action": "click", "client_x": 50,
            "client_y": 50, "button_name": "left", "source_observation_id": "ep:0",
            "source_scene_id": "ep:0", "execution_id": "exec-1", "action_index": 0,
            "candidate_id": "click-center", "input_dispatch_monotonic_s": capture - .05}
        observation = HarnessObservation(1, .2, screenshot_path=tmp_path / "frame.png",
            episode_id="ep", observation_id="ep:1", captured_at_monotonic_s=capture,
            action_outcome=ActionOutcome(input_events=(event,)))
        Image.new("RGB", (100, 100), "black").save(observation.screenshot_path)
        if with_visual_frame:
            payload = observation.screenshot_path.read_bytes()
            observation = replace(observation, visual_frame=preprocess_frame(CapturedFrame(
                22, "ep", capture, capture, payload),
                timestamp_uncertain=timestamp_uncertain),
                capture_timestamp_uncertain=timestamp_uncertain)
        await harness.decide(observation)
        expected_confirmed = not timestamp_uncertain
        assert harness.metrics["action_rejections"] == int(expected_confirmed), {
            "cues": harness.metrics.get("rejection_cue_events"),
            "unattributed": harness.metrics.get("unattributed_rejection_cues"),
            "scene": harness.scene_id,
            "history": harness._rejection_dispatch_history,
            "learned": harness.learned_rejections}
        cue = harness.metrics["rejection_cue_events"][-1]
        assert cue["frame_id"] == (22 if with_visual_frame else None)
        assert cue["observation_id"] == "ep:1"
        if timestamp_uncertain:
            assert harness.metrics["unattributed_rejection_cues"] == 1
            assert not harness.learned_rejections
        else:
            assert harness.learned_rejections[-1]["physical_dispatch_id"].startswith("exec-1:")
        await harness.close()
    asyncio.run(run())


def test_expired_guidance_visual_findings_are_revalidated_on_current_frame(tmp_path: Path):
    async def run():
        game = GameDefinition(game_name="test", game_rules="Explore the playfield.",
            game_roles=[PlayerRole(name="player", controls=RoleControls(allowed_keys={"Space"}),
                context=RoleContext(role_description="player", control_notes="Space starts"))],
            width=64, height=64)
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1-coaching",
            explorer_config=ExplorerConfig(seed=67), lifecycle_enabled=True)
        await harness.activate(HarnessContext("test", game, None, ActionContract(), seed=67))
        harness._schedule = lambda observation: None
        image = Image.new("RGB", (64, 64), "black")
        for x in range(8, 56):
            for y in range(8, 56):
                image.putpixel((x, y), ((x * 17) % 255, (y * 13) % 255, ((x+y) * 7) % 255))
        frame = tmp_path / "vlm-active.png"
        image.save(frame)
        now = time.monotonic()
        finding = {"kind": "lifecycle", "label": "active", "meaning": "HUD and active playfield",
            "region": [.125, .125, .75, .75], "visual_anchor": "playfield and HUD",
            "associated_action": None, "confidence": .98}
        request = StrategicRequest("req-1", "test", "test:0", now - 5, now + 10,
            "play", source_scene_id="scene:old", source_screenshot_path=str(frame))
        harness._proposal = StrategicProposal(request, ActionPlan([]), now,
            max_observation_age_s=.1, staged_strategic_update={"visual_findings": [finding]},
            proposal_id="proposal-old")
        observation = HarnessObservation(1, 1, screenshot_path=frame, episode_id="test",
            observation_id="test:1", captured_at_monotonic_s=now, remaining_s=9)
        await harness.decide(observation)
        assert harness.metrics["visual_signatures_learned"] == 1
        assert harness.last_trace["lifecycle"]["state"] == "active"
        assert harness.metrics["strategic_updates_accepted"] == 0
        await harness.close()
    asyncio.run(run())


def test_failed_dispatches_exhaust_and_positive_confirmation_wins():
    manager = VisualLifecycleManager()
    options = dict(public_instructions="Press Space to start", allowed_keys={"Space"},
        visual_matches=[{"kind": "lifecycle", "label": "title", "confidence": .99, "signature_id": "visible"}])
    for step in range(25):
        result = manager.observe(_observation(step, elapsed=1.2), **options)
    assert result.state == "recovery_exhausted"
    assert manager.metrics["failed_lifecycle_dispatches"] == manager.MAX_ATTEMPTS
    assert manager.observe(_observation(25, elapsed=1.2),
        positive_gameplay_evidence=True, **options).state == "active"


def test_renewed_rejection_after_expiry_starts_new_count():
    feedback = RejectionFeedback(suppression_s=1)
    action = {"action": "press_key", "key": "Space"}
    for now in (1, 3):
        event = feedback.observe("invalid action", action, scene_id="scene", now=now,
            confirmed_dispatch=True, cue_onset=True)
        assert event["count"] == 1


def test_explicit_pixel_one_is_not_right_edge():
    identity = RejectionFeedback.action_identity
    pixel = {"action": "click", "x": 1, "y": 0, "coordinate_space": "pixels"}
    normalized = dict(pixel, x=.01, coordinate_space="normalized")
    assert identity(pixel, viewport=(100, 100)) == identity(normalized, viewport=(100, 100))
    assert identity(pixel, viewport=(100, 100)) != identity(dict(normalized, x=1), viewport=(100, 100))


@pytest.mark.parametrize("mode, duration, terminal", [
    ("key", 0, None), ("macro", 2, "completed"), ("macro", 5, "completed"),
    ("macro", 2, "cancelled"), ("macro", 2, "failed"), ("macro", 2, "deadline"),
])
def test_production_strategic_recovery_dispatch_and_visual_confirmation(tmp_path, mode, duration, terminal):
    from gca.gga_benchmark import _execute_program
    from harnesses.base import ActionPlan, Decision
    from harnesses.runtime import StrategicRequest
    from tests.test_v7_strategy import _response

    async def run():
        game = GameDefinition(game_name="test", game_rules="Press Space to start.",
            game_roles=[PlayerRole(name="player",
                controls=RoleControls(allowed_keys={"Space", "Enter"}),
                context=RoleContext(role_description="player", control_notes="Press Space to start"))],
            width=32, height=32)
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1-coaching", lifecycle_enabled=True)
        await harness.activate(HarnessContext("test", game, None, ActionContract(), seed=67))
        harness.lifecycle_manager.ocr_executable = None
        harness.lifecycle_manager.MAX_ATTEMPTS = 1
        harness._schedule = lambda observation: None
        title, active = tmp_path / "title.png", tmp_path / "active.png"
        menu = Image.new("RGB", (32, 32), "black")
        menu.paste("red", (4, 4, 20, 20))
        menu.save(title)
        image = Image.new("RGB", (32, 32), "black")
        image.paste("yellow", (4, 4, 20, 20))
        image.save(active)

        def observation(step, t, path=title, events=()):
            return HarnessObservation(step, t, episode_id="test", observation_id=f"test:{step}",
                captured_at_monotonic_s=time.monotonic(), screenshot_path=path,
                remaining_s=20, action_outcome=ActionOutcome(input_events=events))

        async def model_result(obs, response, actions=()):
            class Backend:
                async def step(self, observation):
                    return Decision(plan=ActionPlan(list(actions)), structured_response=response)
                async def close(self):
                    pass
            harness.vlm = Backend()
            req = StrategicRequest("r:" + obs.observation_id, "test", obs.observation_id,
                obs.captured_at_monotonic_s, time.monotonic() + 20, "recover",
                source_scene_id=harness.scene_id, source_screenshot_path=str(obs.screenshot_path),
                source_scene_hash=harness.explorer.assessor.last_features.perceptual_hash,
                lifecycle_state=harness.lifecycle_manager.recovery_context_state,
            lifecycle_evidence_key=harness.lifecycle_manager._evidence_key,
            request_type="lifecycle_recovery")
            harness._task = asyncio.create_task(harness.propose(req, obs))
            await harness._task

        first_frame = replace(observation(0, 0), captured_at_monotonic_s=time.monotonic() - .5)
        first = await harness.decide(first_frame)
        assert first.decision.plan.actions[0]["key"] == "Space"
        exhausted = observation(1, 2)
        await harness.decide(exhausted)
        assert harness.lifecycle_manager.state == "recovery_exhausted"
        response = _response(preferred_actions=[], ineffective_actions=[], action_combinations=[],
                             visual_findings=[])
        response["visual_findings"] = [{
            "kind": "lifecycle", "label": "title", "meaning": "visible title menu",
            "region": [0, 0, 1, 1], "visual_anchor": "red title panel",
            "associated_action": {"action": "press_key", "key": "Enter"}, "confidence": .99}]
        if mode == "macro":
            response.update(execution_mode="macro", macro=[
                {"command": "hold", "keys": ["Enter"], "duration_ms": duration * 1000}])
        await model_result(exhausted, response,
            [{"action": "press_key", "key": "Enter"}] if mode == "key" else [])
        recovery_frame = observation(2, 2.2)
        recovery = await harness.decide(recovery_frame)
        if mode == "macro":
            assert harness.lifecycle_manager.recovery_program_running, (
                harness.lifecycle_manager.state, harness.last_trace,
                harness.lifecycle_manager._awaiting_transition,
            )
        if mode == "key":
            assert recovery.decision.plan.actions[0]["key"] == "Enter"
            assert harness.last_trace["immediate_proposal_used"]
        context, events = {}, []
        class Executor:
            async def execute(self, action):
                events.append({**context, "event": "keydown", "key": "Enter",
                               "input_dispatch_monotonic_s": time.monotonic()})

        async def dispatch(frame, actions, *, macro_id=None, controller=None):
            events.clear()
            await _execute_program(Executor(), actions, {}, time.monotonic(),
                execution_id=macro_id, controller_id=controller,
                source_observation_id=frame.observation_id, execution_context=context)

        if mode == "macro":
            macro = recovery.macro_proposal
            assert macro is not None, (harness.metrics["macro_events"][-1].get("failed_conditions"), harness.metrics["inference_errors"])
            await dispatch(recovery_frame, macro.action_program.actions, macro_id=macro.macro_id)
            start = time.monotonic()
            for step in range(1, duration * 5):
                frame = replace(observation(step + 2, 2.2 + step * .2, events=tuple(events) if step == 1 else ()),
                                captured_at_monotonic_s=start + step * .2)
                holding = await harness.decide(frame)
                assert not holding.release_inputs and not holding.decision.plan.actions, (
                    harness.lifecycle_manager.state,
                    harness.lifecycle_manager.recovery_context_state,
                    harness.lifecycle_manager.recovery_program_running,
                    harness.last_trace,
                )
            final = replace(observation(30, 2.2 + duration), captured_at_monotonic_s=start + duration,
                action_outcome=ActionOutcome(execution_events=({"execution_id": macro.macro_id,
                    "state": terminal, "completed_at_monotonic_s": start + duration - .01},)))
            if terminal == "deadline":
                final = replace(final, captured_at_monotonic_s=start + 6,
                                action_outcome=ActionOutcome())
            ended = await harness.decide(final)
            assert ended.release_inputs
            assert harness.lifecycle_manager._awaiting_transition == (terminal == "completed")
            assert not harness.lifecycle_manager.recovery_program_running
            assert harness.lifecycle_manager.metrics["recovery_program_attempts"] == 1
            if terminal != "completed":
                await harness.close()
                return
        else:
            await dispatch(recovery_frame, recovery.decision.plan.actions)

        discovered = observation(31, 8, active, tuple(events) if mode != "macro" else ())
        await harness.decide(discovered)
        assert harness.lifecycle_manager.state != "active"
        await model_result(discovered, dict(response, visual_findings=[{
            "kind": "lifecycle", "label": "active", "meaning": "visible playfield",
            "region": [0, 0, 1, 1], "visual_anchor": "yellow playfield",
            "associated_action": None, "confidence": .99}]))
        result = await harness.decide(observation(32, 8.2, active))
        assert harness.lifecycle_manager.state == "active"
        assert harness.lifecycle_manager.metrics["confirmed_lifecycle_dispatches"] == 1
        assert harness.lifecycle_manager.metrics["recovery_latency_s"][0] > 0
        assert harness.last_trace["execution_lifecycle_owner"] is None
        await harness.close()

    asyncio.run(run())


def test_recovery_latency_uses_capture_time_and_ignores_pre_dispatch_frame():
    manager = VisualLifecycleManager()
    options = dict(public_instructions="Press Space to start", allowed_keys={"Space"})
    manager.observe(replace(_observation(0), captured_at_monotonic_s=49.8), **options)
    dispatched = _dispatched_observation(1, source_step=0, t=.1)
    event = dict(dispatched.action_outcome.input_events[0], input_dispatch_monotonic_s=50.0)
    stale = replace(dispatched, captured_at_monotonic_s=49.9,
                    action_outcome=ActionOutcome(input_events=(event,)))
    assert manager.observe(stale, positive_gameplay_evidence=True, **options).state == "title"
    fresh = replace(_observation(2), t=.5, captured_at_monotonic_s=50.4,
                    action_outcome=ActionOutcome(input_events=(event,)))
    assert manager.observe(fresh, positive_gameplay_evidence=True, **options).state == "active"
    assert abs(manager.metrics["recovery_latency_s"][0] - .4) < 1e-9


def test_recovery_controller_counts_one_attempt_for_five_dispatches():
    manager = VisualLifecycleManager()
    manager.begin_recovery_program("controller", deadline=20, macro=False)
    for step in range(5):
        obs = _dispatched_observation(step + 1, source_step=step, t=float(step))
        dispatch = dict(obs.action_outcome.input_events[0], controller_id="controller",
                        input_dispatch_monotonic_s=10.0 + step)
        manager.observe(replace(obs, captured_at_monotonic_s=10.1 + step,
            action_outcome=ActionOutcome(input_events=(dispatch,))))
        assert manager.recovery_program_running
    manager.observe(replace(_observation(6), captured_at_monotonic_s=16),
                    positive_gameplay_evidence=True)
    assert manager.metrics["confirmed_lifecycle_dispatches"] == 5
    assert manager.metrics["recovery_program_attempts"] == 5


def test_recovery_macro_uses_terminal_event_to_begin_verification():
    manager = VisualLifecycleManager()
    base = time.monotonic()
    manager.begin_recovery_program("macro", deadline=base + 20, macro=True)
    for step in range(5):
        events = ({"parent_execution_id": "macro", "event": "keydown",
                   "input_dispatch_monotonic_s": base + .1},) if step == 0 else ()
        manager.observe(replace(_observation(step, elapsed=1), captured_at_monotonic_s=base + .2 + step,
                                action_outcome=ActionOutcome(input_events=events)))
        assert manager.recovery_program_running
    terminal = {"execution_id": "macro", "state": "completed", "completed_at_monotonic_s": base + 5.1}
    manager.observe(replace(_observation(5, elapsed=1), captured_at_monotonic_s=base + 5.2,
        action_outcome=ActionOutcome(execution_events=(terminal,))))
    assert not manager.recovery_program_running
    assert manager._awaiting_transition



def test_stale_or_low_confidence_title_yields_and_watchdog_bounds_persistent_cue():
    manager = VisualLifecycleManager()
    cue = {"kind": "lifecycle", "label": "title", "signature_id": "title", "confidence": .95}
    assert manager.observe(_observation(0), visual_matches=[cue]).control_required
    weak = manager.observe(_observation(1), visual_matches=[dict(cue, confidence=.3)])
    assert weak.state == "uncertain" and not weak.control_required
    for step in range(2, 30):
        current = manager.observe(_observation(step), visual_matches=[cue])
    assert current.state == "title" and not current.control_required and current.escalate
    assert manager.metrics["ownership_timeouts"] == 1
    assert manager.observe(_observation(30), visual_matches=[cue],
                           positive_gameplay_evidence=True).state == "active"


def test_uncertain_screens_keep_dispatching_while_strategic_request_is_pending(tmp_path):
    async def run():
        game = GameDefinition(game_name="test", game_rules="Press q to use an ability; click to play.",
            game_roles=[PlayerRole(name="player", controls=RoleControls(allowed_keys={"q"}),
                context=RoleContext(role_description="player", control_notes="Press q to use an ability."))],
            width=32, height=32)
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1-coaching", lifecycle_enabled=True)
        await harness.activate(HarnessContext("test", game, None, ActionContract(), seed=67))
        harness.lifecycle_manager.ocr_executable = None
        harness._schedule = lambda observation: None
        harness._task = asyncio.create_task(asyncio.Event().wait())
        screenshot = tmp_path / "scene.png"
        Image.new("RGB", (32, 32), "red").save(screenshot)
        try:
            baseline_pauses = 0
            for step in range(35):
                observation = replace(_observation(step), screenshot_path=screenshot,
                    episode_id="test", captured_at_monotonic_s=time.monotonic(), remaining_s=20)
                result = await harness.decide(observation)
                if not result.decision.plan.actions:
                    # The harness may briefly release controls to collect its
                    # bounded input-free animation baseline, then CPU play resumes.
                    baseline_pauses += 1
                else:
                    assert baseline_pauses <= 2
                assert harness.last_trace["execution_lifecycle_owner"] is None
                assert harness.last_trace["inference_pending"]
            assert baseline_pauses <= 2
        finally:
            await harness.close()

    asyncio.run(run())


def test_uncertain_official_frames_bound_baseline_pause_when_capture_clock_is_proxy():
    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    for frame_id in range(2):
        observation = replace(_observation(frame_id), frame_number=frame_id,
            public_info={"fps": 20, "grid_frames": 4},
            captured_at_monotonic_s=time.monotonic(), capture_timestamp_uncertain=True)
        manager.observe(observation, scene_id="ep:0")
    assert manager.requires_idle_baseline is False


def test_dispatch_after_capture_is_confirmed_by_the_following_frame():
    manager = VisualLifecycleManager()
    options = dict(public_instructions="Press Space to start", allowed_keys={"Space"})
    first = replace(_observation(0), captured_at_monotonic_s=10.0)
    assert manager.observe(first, **options).action
    early = replace(_observation(1), captured_at_monotonic_s=10.2)
    assert manager.observe(early, **options).action is None
    assert manager.metrics["failed_lifecycle_dispatches"] == 0
    dispatch = dict(_dispatched_observation(2, source_step=0, t=.4).action_outcome.input_events[0],
                    input_dispatch_monotonic_s=10.201)
    late = replace(_observation(2), captured_at_monotonic_s=10.4,
                   action_outcome=ActionOutcome(input_events=(dispatch,)))
    assert manager.observe(late, **options).action is None
    assert manager.metrics["confirmed_lifecycle_dispatches"] == 1
    assert manager.metrics["failed_lifecycle_dispatches"] == 0


def test_saved_cavebots_rejections_match_adapted_dispatch_and_penalty():
    import json

    fixture = Path(__file__).parent / "fixtures/v81_cavebots_rejection.json"
    for row in json.loads(fixture.read_text()):
        finding, capture = row["finding"], row["capture"]
        observation = HarnessObservation(0, 0, observation_id=finding["observation_id"],
            captured_at_monotonic_s=capture, action_outcome=ActionOutcome(input_events=tuple(row["inputs"])))
        actions = causal_dispatched_actions(observation, viewport=(1600, 900))
        action, confidence = select_causal_dispatch(actions, captured_at_monotonic_s=capture,
            scene_id=finding["scene_id"], visual_rejection=finding, viewport=(1600, 900))
        assert action is not None and action["action"] == "click_hold"
        feedback = RejectionFeedback()
        cue, onset = feedback.begin_frame(text="", visual_rejection=finding)
        record = feedback.observe("", action, scene_id=finding["scene_id"], now=capture,
            confirmed_dispatch=True, visual_rejection=finding, observation_id=finding["observation_id"],
            execution_id=action["execution_id"], certainty=confidence, viewport=(1600, 900), cue_onset=onset)
        assert cue and record
        target = finding["associated_action"]
        penalties = feedback.penalties(scene_id=finding["scene_id"], now=capture,
            candidates=({"id": "target", "action": target},
                        {"id": "other", "action": {**target, "x": 0.1}}), viewport=(1600, 900))
        assert penalties == {"target": 0.8}


def test_saved_cavebots_rejection_screenshots_recognize_without_ocr():
    import json

    fixture = Path(__file__).parent / "fixtures/v81_cavebots_rejection.json"
    for row in json.loads(fixture.read_text()):
        path = Path(__file__).resolve().parents[1] / row["screenshot"]
        if not path.is_file():
            pytest.skip("Saved Cavebots screenshots are not installed")
        finding = row["finding"]
        memory = VisualKnowledgeMemory()
        assert memory.learn(path, finding, observation_id=finding["observation_id"],
                            scene_id=finding["scene_id"])
        assert any(match["label"] == "invalid_dig" for match in
                   memory.recognize(path, scene_id=finding["scene_id"]))


def test_learning_same_rejection_in_another_scene_preserves_original_template(tmp_path):
    path = tmp_path / "cue.png"
    image = Image.new("RGB", (64, 64), "black")
    image.paste("cyan", (12, 12, 32, 32))
    image.save(path)
    finding = {"kind": "rejection", "label": "invalid", "meaning": "Invalid action",
               "region": [0.0, 0.0, 1.0, 1.0], "visual_anchor": "cyan sign",
               "associated_action": None, "confidence": 0.8}
    memory = VisualKnowledgeMemory()
    first = memory.learn(path, finding, observation_id="a:0", scene_id="a")
    second = memory.learn(path, finding, observation_id="b:0", scene_id="b")
    assert first is not None and second is not None
    assert [item["signature_id"] for item in memory.recognize(path, scene_id="a")] == [
        first.signature_id]


def test_visual_signature_native_difference_matches_previous_pixel_score():
    from harnesses.lifecycle import VisualSignature

    color = Image.new("RGB", (48, 36), "black")
    color.paste((210, 40, 90), (10, 8, 38, 30))
    gray = color.convert("L")
    box = (8, 6, 40, 32)
    gray_bytes = gray.crop(box).resize((32, 32), Image.Resampling.BILINEAR).tobytes()
    color_bytes = color.crop(box).resize((32, 32), Image.Resampling.BILINEAR).tobytes()
    signature = VisualSignature("sig", "lifecycle", "active", "evidence", (0, 0, 1, 1),
        "anchor", None, "ep:0", "scene", .9, gray_bytes, color_bytes, 10.0)
    candidate_color = Image.new("RGB", (48, 36), "black")
    candidate_color.paste((200, 50, 100), (10, 8, 38, 30))
    candidate_gray = candidate_color.convert("L")
    candidate_gray_image = candidate_color.convert("L")
    gray_candidate = candidate_gray_image.crop(box).resize((32, 32), Image.Resampling.BILINEAR).tobytes()
    color_candidate = candidate_color.crop(box).resize((32, 32), Image.Resampling.BILINEAR).tobytes()
    expected_gray = 1 - sum(abs(a - b) for a, b in zip(gray_bytes, gray_candidate)) / (255 * len(gray_bytes))
    expected_color = 1 - sum(abs(a - b) for a, b in zip(color_bytes, color_candidate)) / (255 * len(color_bytes))
    expected = .4 * expected_gray + .6 * expected_color
    actual = VisualKnowledgeMemory._similarity(signature, candidate_gray_image,
        candidate_color, box)
    assert actual == pytest.approx(expected, abs=1e-12)


def test_rejection_signature_without_action_skips_expensive_relocation_search(tmp_path, monkeypatch):
    from harnesses.lifecycle import VisualSignature

    screenshot = tmp_path / "game.png"
    Image.new("RGB", (80, 60), "white").save(screenshot)
    template = Image.new("RGB", (32, 32), "black")
    template.paste("red", (4, 4, 28, 28))
    signature = VisualSignature("defeat", "rejection", "defeat", "terminal text",
        (0.2, 0.2, 0.6, 0.6), "center", None, "ep:1", "scene", .99,
        template.convert("L").tobytes(), template.tobytes(), 20.0)
    memory = VisualKnowledgeMemory()
    memory._items.append(signature)
    calls = []
    monkeypatch.setattr(VisualKnowledgeMemory, "_relocated_rejection_match",
        staticmethod(lambda *_args: calls.append(True)))

    assert memory.recognize(screenshot, scene_id="scene") == []
    assert calls == []


def test_rejection_relocation_search_is_bounded_and_finds_shifted_cue(monkeypatch):
    from PIL import ImageDraw
    from harnesses.lifecycle import VisualKnowledgeMemory, VisualSignature

    width, height = 400, 900
    region = (.2, .25, .3, .2)
    rw, rh = round(region[2] * width), round(region[3] * height)
    template = Image.new("RGB", (rw, rh), "black")
    for x in range(8, rw - 8, 12):
        ImageDraw.Draw(template).rectangle((x, 20, x + 5, rh - 20), fill=(30, 220, 245))
    gray_bytes = template.convert("L").resize((32, 32), Image.Resampling.BILINEAR).tobytes()
    color_bytes = template.resize((32, 32), Image.Resampling.BILINEAR).tobytes()
    signature = VisualSignature("rejection", "rejection", "denied", "denial cue", region,
        "visible cue", {"action": "click", "x": .5, "y": .5}, "ep:1", "scene", .99,
        gray_bytes, color_bytes, 20.0)
    current = Image.new("RGB", (width, height), "black")
    current.paste(template, (round(region[0] * width), round((region[1] + .12) * height)))

    calls = 0
    original = VisualKnowledgeMemory._similarity
    def counted(*args):
        nonlocal calls
        calls += 1
        return original(*args)
    monkeypatch.setattr(VisualKnowledgeMemory, "_similarity", staticmethod(counted))

    match = VisualKnowledgeMemory._relocated_rejection_match(signature,
        current.convert("L"), current)
    assert match is not None
    assert match[0] >= .98
    assert calls <= 120


def test_saved_lifecycle_findings_accept_observed_aliases_and_missing_optional_action():
    import json

    fixture = Path(__file__).parent / "fixtures/v81_lifecycle_findings.json"
    rows = json.loads(fixture.read_text())
    assert len(rows) == 9
    for row in rows:
        finding = validate_visual_findings([row["finding"]], allowed_keys={"Space"})[0]
        expected = "title" if "off_line" in row["observation_id"] else "active"
        assert finding["label"] == expected
        if "associated_action" not in row["finding"]:
            assert finding["associated_action"] is None


def test_saved_lifecycle_signatures_drive_current_state():
    import json

    fixture = Path(__file__).parent / "fixtures/v81_lifecycle_findings.json"
    rows = json.loads(fixture.read_text())
    classified = set()
    for row in rows:
        path = Path(__file__).resolve().parents[1] / row["screenshot"]
        if not path.is_file():
            pytest.skip("Saved lifecycle screenshots are not installed")
        finding = validate_visual_findings([row["finding"]], allowed_keys={"Space"})[0]
        memory = VisualKnowledgeMemory()
        signature = memory.learn(path, finding, observation_id=row["observation_id"], scene_id=row["scene_id"])
        if signature is None:
            continue
        matches = memory.recognize(path, scene_id=row["scene_id"])
        manager = VisualLifecycleManager()
        result = manager.observe(HarnessObservation(0, 0, screenshot_path=path,
            observation_id=row["observation_id"]), visual_matches=matches,
            lifecycle_keys={"Space"}, scene_id=row["scene_id"])
        assert result.state == finding["label"]
        if result.state == "title":
            assert result.action["key"] == "Space"
        classified.add(result.state)
    assert classified == {"active", "title"}


def test_delayed_numeric_hud_uses_pre_source_dispatch_when_a_newer_input_followed_capture():
    """A later unrelated dispatch must not invalidate a screenshot captured after input."""
    from harnesses.lifecycle import _OcrResult

    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._gameplay_activity_scene_id = "scene"
    now = time.monotonic()
    manager._last_dispatch_game_time_s = 6.0
    manager._last_dispatch_frame_id = 120
    manager._gameplay_activity_dispatches = {
        "key:space": {"control": "key:space", "timestamp_s": now - 1.1,
            "game_time_s": 4.2, "source_frame_id": 80, "episode_id": "ep",
            "scene_id": "scene", "held_capable": True, "released_at_s": now - 1.0},
        "key:arrowdown": {"control": "key:arrowdown", "timestamp_s": now - .4,
            "game_time_s": 6.0, "source_frame_id": 120, "episode_id": "ep",
            "scene_id": "scene", "held_capable": True, "released_at_s": None},
    }
    manager._gameplay_dispatch_history.extend(manager._gameplay_activity_dispatches.values())
    manager._text = ""
    manager._text_source = _OcrResult("", "ep:1", 108, now - 1.0, True,
        5.4, "scene", "abcd", "ep", "frame-108.jpg",
        numeric_indicator={"value": "4", "region": (.13, .13, .03, .04)},
        full_frame_scan_complete=True)
    current = replace(_observation(32), t=6.4, frame_number=128,
        captured_at_monotonic_s=now, capture_timestamp_uncertain=True,
        visual_frame=SimpleNamespace(frame_id=128, captured_at_monotonic_s=now,
            timestamp_uncertain=True), public_info={"fps": 20}, scene_id="scene")
    features = SimpleNamespace(source_frame_id=128, source_capture_monotonic_s=now,
        source_timestamp_uncertain=True, source_episode_id="ep", source_scene_id="scene",
        perceptual_hash="abcd", difference=.03, changed_fraction=.04,
        motion_x=.2, motion_y=0.0)

    decision = manager.observe(current, features=features, scene_id="scene",
        public_instructions="Press Space to start.", lifecycle_keys=("Space",))

    assert decision.state == "active"
    assert any("source-grounded numeric indicator 4" in item for item in decision.evidence)


def test_repeated_increasing_numeric_hud_confirms_gameplay_despite_small_frame_motion():
    from harnesses.lifecycle import _OcrResult

    manager = VisualLifecycleManager(ocr_executable=None)
    manager.state = "uncertain"
    manager._gameplay_activity_scene_id = "scene"
    now = time.monotonic()
    manager._last_dispatch_monotonic_s = now - .2
    manager._last_dispatch_game_time_s = .6
    manager._last_dispatch_frame_id = 8
    result = None
    for index, (source_frame, source_time, value) in enumerate(
            ((16, .8, "1"), (24, 1.2, "3"), (32, 1.6, "5"))):
        current_frame = source_frame + 8
        capture = now + index * .4
        manager._text = ""
        manager._text_source = _OcrResult("", f"ep:{source_frame}", source_frame, capture - .1,
            True, source_time, "scene", "abcd", "ep", None,
            numeric_indicator={"value": value, "region": (.13, .13, .03, .04)},
            full_frame_scan_complete=True)
        # The production adapter carries frame identity on visual_frame; the
        # HarnessObservation.frame_number field is intentionally absent.
        observation = replace(_observation(current_frame), episode_id="ep", t=source_time + .4,
            frame_number=None, captured_at_monotonic_s=capture,
            capture_timestamp_uncertain=True,
            visual_frame=SimpleNamespace(frame_id=current_frame,
                captured_at_monotonic_s=capture, timestamp_uncertain=True),
            public_info={"fps": 20}, scene_id="scene",
            action_outcome=(ActionOutcome(input_events=({
                "event": "keydown", "key": "Space", "episode_id": "ep",
                "scene_id": "scene", "input_dispatch_monotonic_s": now - .2,
                "input_dispatch_game_time_s": .6,
            },)) if index == 0 else ActionOutcome()))
        feature_source_frame = current_frame - (8 if index == 2 else 0)
        features = SimpleNamespace(source_frame_id=feature_source_frame,
            source_capture_monotonic_s=capture - (.4 if index == 2 else 0),
            source_timestamp_uncertain=True, source_episode_id="ep", source_scene_id="scene",
            perceptual_hash="abcd",
            difference=0.0, changed_fraction=0.0, motion_x=0.0, motion_y=0.0)
        result = manager.observe(observation, features=features, scene_id="scene",
            public_instructions="Press Space to start.", lifecycle_keys=("Space",))

    assert result.state == "active", result.evidence
    assert any("repeated increasing source-grounded indicator" in item
        for item in result.evidence)
    assert any("numeric_hud_gate=" in item and '"active":true' in item
        for item in result.evidence)
