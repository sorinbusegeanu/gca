from io import BytesIO
from pathlib import Path

from PIL import Image
import pytest

from agents._gcastarter import start_restart as feature


def _frame(rgb=(0, 0, 0), *, size=(160, 90)):
    stream = BytesIO()
    Image.new("RGB", size, rgb).save(stream, format="PNG")
    return stream.getvalue()


def _recognition(monkeypatch, *records):
    rows = iter(records)
    last = records[-1]
    def next_record(*_args):
        nonlocal last
        last = next(rows, last)
        return last
    monkeypatch.setattr(feature.StartRestart, "_ppocr_recognition",
        staticmethod(next_record))


def _retained_v323_event(game_key, observation_suffix):
    import json

    root = Path(__file__).resolve().parents[1] / "data/experiments/v323-20261222_104528-gcastarter/gcastarter_debug"
    directories = [path for path in root.iterdir() if game_key.casefold() in path.name.casefold()]
    if not directories:
        pytest.skip("retained V3.2.3 OCR evidence is unavailable")
    events_path = directories[0] / "events.jsonl"
    for line in events_path.read_text(encoding="utf-8").splitlines():
        event = json.loads(line)
        if (event.get("event_type") == "gcastarter.ppocrv5" and
                str(event.get("observation_id") or "").endswith(observation_suffix)):
            screenshot = directories[0] / str(event["screenshot_ref"])
            return event, screenshot.read_bytes()
    pytest.skip(f"retained {game_key} observation {observation_suffix} is unavailable")


def _recognition_from_retained_ppocr_event(event, image_bytes):
    from agents._gcastarter.start_restart import _classify_lifecycle

    from PIL import Image
    from io import BytesIO

    payload = event["payload"]
    capability = payload.get("tool_results", {}).get("StartRestart", {})
    text = capability.get("measurements", {}).get("text", "")
    regions = payload.get("regions", ())
    boxes = [(f"BUTTON:{region.get('text', '')}", tuple(region["bbox"]))
        for region in regions if region.get("text") and region.get("bbox")]
    size = Image.open(BytesIO(image_bytes)).size
    return _classify_lifecycle(text, boxes, size)


def test_initial_start_uses_ocr_grounded_button_and_confirms_active_transition(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PLAY", button=(0.42, 0.67)))
    controller = feature.StartRestart()
    first = controller.observe(_frame(), elapsed_s=0, observation_id="o0", allow_mouse=True)
    assert first.state == "start" and first.owns_input
    assert first.action["buttons"] == ["left"]
    assert first.action["mouse_position"] == [0.42, 0.67]

    _recognition(monkeypatch, feature.LifecycleRecognition("active", "SCORE 10"))
    a = controller.observe(_frame((80, 10, 20)), elapsed_s=.2, observation_id="o1",
        previous_execution_status="completed", previous_execution_attempt_id=first.attempt_id)
    b = controller.observe(_frame((80, 10, 20)), elapsed_s=.4, observation_id="o2")
    c = controller.observe(_frame((80, 10, 20)), elapsed_s=.6, observation_id="o3")
    d = controller.observe(_frame((80, 10, 20)), elapsed_s=.8, observation_id="o4")
    assert not a.owns_input
    assert b.state == "active" and b.transition_confirmed
    assert not c.owns_input
    assert not d.owns_input


def test_changed_unknown_screen_after_completed_start_yields_when_no_control_is_grounded(monkeypatch):
    root = Path(__file__).resolve().parents[1] / "tests/fixtures/lifecycle"
    title = (root / "offline_title_after_death.jpg").read_bytes()
    changed_screen = (root / "offline_active.jpg").read_bytes()
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PLAY", button=(0.5, 0.625)),
        feature.LifecycleRecognition("unknown", ""))
    controller = feature.StartRestart()
    first = controller.observe(title, elapsed_s=0, observation_id="yield-title",
        allowed_keys=("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "w", "a", "s", "d"),
        allow_mouse=True, instructions="Click Play; use WASD to move.")
    assert first.action["buttons"] == ["left"]

    changed = controller.observe(changed_screen, elapsed_s=0.2,
        observation_id="yield-gameplay", previous_execution_status="completed",
        previous_execution_attempt_id=first.attempt_id,
        allowed_keys=("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "w", "a", "s", "d"),
        allow_mouse=True, instructions="Click Play; use WASD to move.")

    assert changed.state == "unknown"  # pixel change alone does not confirm active play
    assert changed.reason == "completed lifecycle input yielded gameplay"
    assert not changed.transition_confirmed
    assert not changed.owns_input
    assert changed.action is None


def test_fresh_ppocr_restart_is_the_lifecycle_classification(monkeypatch):
    image = _frame((40, 60, 90))
    controller = feature.StartRestart()

    result = controller.observe(image, elapsed_s=0, observation_id="same-frame",
        allowed_keys=("r",), restart_keys=("r",), allow_mouse=False,
        ppocr_lifecycle={"state": "restart", "text": "MISSION SUCCESS. Press R to restart.",
            "restart_key": "r", "start_key": None,
            "button_coordinates_normalized": None},
        ppocr_source_observation_id="same-frame", ppocr_source_image_bytes=image)

    assert result.state == "restart"
    assert result.action["keys"] == ["r"]
    assert controller.raw_recognition_for("same-frame").state == "restart"


def test_start_restart_accepts_source_correlated_ppocr_without_another_ocr_engine():
    image = _frame((40, 60, 90))
    controller = feature.StartRestart(asynchronous_ocr=True)
    assert "tesseract_enabled" not in __import__("inspect").signature(
        feature.StartRestart).parameters

    result = controller.observe(image, elapsed_s=0, observation_id="ppocr-frame",
        allowed_keys=("r",), allow_mouse=False,
        ppocr_lifecycle={"state": "restart", "text": "GAME OVER Press R to restart",
            "restart_key": "r"},
        ppocr_source_observation_id="ppocr-frame",
        ppocr_source_image_bytes=image)

    assert result.state == "restart"
    assert result.action["keys"] == ["r"]
    assert controller.raw_recognition_for("ppocr-frame").state == "restart"


def test_ppocr_recovery_key_is_filtered_by_supported_controls():
    image = _frame((40, 60, 90))
    controller = feature.StartRestart()

    result = controller.observe(image, elapsed_s=0, observation_id="same-frame",
        allowed_keys=("Space",), allow_mouse=False,
        ppocr_lifecycle={"state": "restart", "text": "Press Space to restart.",
            "restart_key": "space"},
        ppocr_source_observation_id="same-frame", ppocr_source_image_bytes=image)

    assert result.state == "restart"
    assert result.action["keys"] == ["space"]


def test_stale_ppocr_lifecycle_result_is_rejected_by_existing_similarity_check(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition("active", "SCORE 12"))
    controller = feature.StartRestart()
    source = _frame((10, 20, 30))
    current = _frame((240, 230, 220))

    result = controller.observe(current, elapsed_s=0, observation_id="new-frame",
        allowed_keys=("r",), restart_keys=("r",), allow_mouse=False,
        ppocr_lifecycle={"state": "restart", "text": "Press R to restart.",
            "restart_key": "r"},
        ppocr_source_observation_id="old-frame", ppocr_source_image_bytes=source)

    assert result.state == "active"
    assert result.action is None


def test_cavebots_play_menu_is_lifecycle_start_context():
    recognition = feature._classify_lifecycle(
        "CaveBots PLAY SETTINGS CREDITS", [], (1600, 900))

    assert recognition.state == "start"


@pytest.mark.parametrize("label", ["OK", "Continue", "Play"])
def test_recovery_button_labels_are_grounded_and_localized(label):
    recognition = feature._classify_lifecycle(
        f"GAME OVER {label}", [(f"BUTTON:{label}", (40, 20, 80, 40))],
        (160, 90))

    assert recognition.state in {"restart", "start"}
    assert recognition.button == pytest.approx((.375, 1 / 3))


def test_start_candidate_refreshes_after_lifecycle_change_during_pending_execution(monkeypatch):
    image = _frame((20, 40, 60))
    menu = feature.LifecycleRecognition("start", "CaveBots PLAY SETTINGS CREDITS",
        button=(.5, .374), button_regions_normalized=(
            ("play", (.29, .31, .71, .44)),))
    _recognition(monkeypatch, menu)
    controller = feature.StartRestart()
    controller.state = "restart"
    controller._recovery_from = Image.open(BytesIO(image)).convert("RGB")
    controller._recovery_screen_image = Image.open(BytesIO(image)).convert("RGB")
    controller._candidates = [{"keys": ["r"], "buttons": [], "wheel": 0,
        "duration_ms": 100}]
    controller._previous_attempt = {"action": dict(controller._candidates[0]),
        "attempt_id": "restart-attempt"}

    pending = controller.observe(image, elapsed_s=10.0, observation_id="menu-pending",
        allowed_keys=("r",), restart_keys=("r",), allow_mouse=True,
        previous_execution_pending=True,
        previous_execution_attempt_id="restart-attempt")
    resumed = controller.observe(image, elapsed_s=10.2, observation_id="menu-ready",
        allowed_keys=("r",), restart_keys=("r",), allow_mouse=True,
        previous_execution_status="completed", previous_script_id="restart-r",
        previous_execution_attempt_id="restart-attempt")

    assert pending.state == "start"
    assert pending.reason == "waiting for prior native execution"
    assert resumed.state == "start"
    assert resumed.action == {"keys": [], "buttons": ["left"],
        "mouse_position": [.5, .374], "wheel": 0, "duration_ms": 50}


def test_lifecycle_classifier_handles_fused_mission_success_from_ppocr():
    recognition = feature._classify_lifecycle(
        "Battery 0/50 Score 1 == MISSIONSUCCESS == Press R to restart! ==",
        [], (1600, 1000))

    assert recognition.state == "restart"


def test_lifecycle_classifier_accepts_ppocr_restart_label_with_one_trailing_error():
    # Captured at gga-1:blarglike:1180 in V3.3.93. PP-OCR saw only this
    # high-confidence lifecycle label from the visible success/restart banner.
    recognition = feature._classify_lifecycle("restartl", [], (1600, 1000))

    assert recognition.state == "restart"


def test_new_restart_opportunity_does_not_reuse_old_start_confirmation(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PRESS SPACE TO START", start_key="Space"),
        feature.LifecycleRecognition("active", "SCORE 1"),
        feature.LifecycleRecognition("active", "SCORE 1"),
        feature.LifecycleRecognition("restart", "GAME OVER PRESS R TO RESTART", restart_key="r"),
        feature.LifecycleRecognition("unknown", ""),
        feature.LifecycleRecognition("unknown", ""))
    controller = feature.StartRestart()
    controller._stable = lambda *_args: True
    controls = {"allowed_keys": ("Space", "r"), "start_keys": ("Space",),
        "restart_keys": ("r",), "allow_mouse": False}

    start = controller.observe(_frame(), elapsed_s=0, observation_id="title", **controls)
    controller.observe(_frame((20, 80, 20)), elapsed_s=.2,
        observation_id="active-1", previous_execution_status="completed",
        previous_script_id="start-space", previous_execution_attempt_id=start.attempt_id,
        **controls)
    active = controller.observe(_frame((20, 80, 20)), elapsed_s=.4,
        observation_id="active-2", **controls)
    assert active.transition_confirmed
    assert controller._last_confirmed_action is not None

    restart_image = _frame((80, 20, 20))
    waiting_native = controller.observe(restart_image, elapsed_s=.6,
        observation_id="restart-1", previous_execution_pending=True, **controls)
    assert waiting_native.state == "restart"
    assert waiting_native.action is None

    first_unknown = controller.observe(_frame((10, 10, 80)), elapsed_s=.8,
        observation_id="restart-2", **controls)
    second_unknown = controller.observe(_frame((10, 10, 80)), elapsed_s=1.0,
        observation_id="restart-3", **controls)
    assert first_unknown.state == "restart"
    assert second_unknown.state == "restart"
    assert not second_unknown.transition_confirmed


def test_completed_start_yields_gameplay_during_active_screen_assessment(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"),
        feature.LifecycleRecognition("active", "SCORE 2"),
        feature.LifecycleRecognition("active", "SCORE 2"))
    controller = feature.StartRestart()
    title = _frame()
    active = _frame((20, 80, 30))
    start = controller.observe(title, elapsed_s=0, observation_id="title",
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)

    assessing = controller.observe(active, elapsed_s=.2, observation_id="active-1",
        previous_execution_status="completed", previous_script_id="start-space",
        previous_execution_attempt_id=start.attempt_id,
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)

    assert assessing.state == "start"
    assert not assessing.owns_input
    assert assessing.action is None
    assert assessing.reason == "awaiting fresh active-game confirmation"

    confirmed = controller.observe(active, elapsed_s=.4, observation_id="active-2",
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)
    assert confirmed.state == "active" and confirmed.transition_confirmed
    assert not confirmed.owns_input


def test_unchanged_completed_start_yields_until_retry_candidate_is_dispatched(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"),
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"),
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"),
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"))
    controller = feature.StartRestart()
    title = _frame()
    controls = {"allowed_keys": ("Space",), "start_keys": ("Space",),
        "allow_mouse": False}
    first = controller.observe(title, elapsed_s=0, observation_id="title", **controls)

    assessment = controller.observe(title, elapsed_s=.2, observation_id="unchanged-1",
        previous_execution_status="completed", previous_script_id="start-space",
        previous_execution_attempt_id=first.attempt_id, **controls)
    assert assessment.reason == "waiting for recovery transition"
    assert not assessment.owns_input
    assert assessment.action is None

    still_assessing = controller.observe(title, elapsed_s=.4,
        observation_id="unchanged-2", **controls)
    assert not still_assessing.owns_input
    assert still_assessing.action is None

    retry = controller.observe(title, elapsed_s=.6, observation_id="unchanged-3", **controls)
    assert retry.owns_input
    assert retry.action == first.action


def test_recovery_ownership_ends_only_after_active_gameplay_confirmation(monkeypatch):
    root = Path(__file__).resolve().parents[1] / "tests/fixtures/lifecycle"
    title = (root / "offline_title_after_death.jpg").read_bytes()
    active = (root / "offline_active.jpg").read_bytes()
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "OFF LINE press space to start", start_key="Space"),
        feature.LifecycleRecognition("active", "Score 32"),
        feature.LifecycleRecognition("active", "Score 32"),
        feature.LifecycleRecognition("active", "Score 32"),
        feature.LifecycleRecognition("start", "OFF LINE press space to start", start_key="Space"),
        feature.LifecycleRecognition("start", "OFF LINE press space to start", start_key="Space"),
        feature.LifecycleRecognition("start", "OFF LINE press space to start", start_key="Space"))
    controller = feature.StartRestart()
    controls = {"allowed_keys": ("Space",), "start_keys": ("Space",),
        "allow_mouse": False}

    start = controller.observe(title, elapsed_s=0, observation_id="title", **controls)
    first_active = controller.observe(active, elapsed_s=.2, observation_id="active-1",
        previous_execution_status="completed", previous_script_id="start-space",
        previous_execution_attempt_id=start.attempt_id, **controls)
    assert not first_active.owns_input
    confirmed_active = controller.observe(active, elapsed_s=.4,
        observation_id="active-2", **controls)
    assert confirmed_active.state == "active"

    still_active = controller.observe(active, elapsed_s=.6,
        observation_id="active-3", **controls)
    assert still_active.state == "active"
    assert not still_active.owns_input
    assert still_active.action is None

    # The same start wording becomes actionable again when the screen returns
    # to the saved title reference.
    controller.observe(title, elapsed_s=.8, observation_id="returned-title-1", **controls)
    controller.observe(title, elapsed_s=1.0, observation_id="returned-title-2", **controls)
    returned_title = controller.observe(title, elapsed_s=1.2,
        observation_id="returned-title-3", **controls)
    assert returned_title.state in {"start", "restart"}
    assert returned_title.action is None or returned_title.action["keys"] == ["Space"]


def test_active_transition_confirmation_survives_terminal_execution_on_first_active_frame(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"),
        feature.LifecycleRecognition("active", "SCORE 4"),
        feature.LifecycleRecognition("active", "SCORE 5"))
    controller = feature.StartRestart()
    start = controller.observe(_frame(), elapsed_s=0, observation_id="title",
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)
    first_active = controller.observe(_frame((20, 80, 30)), elapsed_s=.2,
        observation_id="active-1", previous_execution_status="completed",
        previous_script_id="start-space",
        previous_execution_attempt_id=start.attempt_id,
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)
    second_active = controller.observe(_frame((20, 80, 30)), elapsed_s=.4,
        observation_id="active-2", allowed_keys=("Space",),
        start_keys=("Space",), allow_mouse=False)

    assert first_active.state == "start" and not first_active.owns_input
    assert second_active.state == "active"
    assert second_active.transition_confirmed


def test_changed_start_screen_confirms_transition_and_preserves_original_reference(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"),
        feature.LifecycleRecognition("active", "SCORE 4"),
        feature.LifecycleRecognition("active", "SCORE 5"),
        feature.LifecycleRecognition("active", "SCORE 6"))
    controller = feature.StartRestart()
    original = _frame()
    changed_lifecycle_frame = _frame((50, 10, 10))
    start = controller.observe(original, elapsed_s=0, observation_id="title-original",
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)
    original_reference = controller._recovery_from.copy()
    retry_wait = controller.observe(changed_lifecycle_frame, elapsed_s=.2,
        observation_id="title-updated", previous_execution_status="completed",
        previous_script_id="start-space",
        previous_execution_attempt_id=start.attempt_id,
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)

    assert retry_wait.state == "start"
    # A changed screen begins transition assessment while the lifecycle source
    # stays tied to the original title across subsequent observations.
    active_confirmed = controller.observe(changed_lifecycle_frame, elapsed_s=.4,
        observation_id="active-without-hud", allowed_keys=("Space",),
        start_keys=("Space",), allow_mouse=False)
    assert active_confirmed.state == "active" and active_confirmed.transition_confirmed
    still_active = controller.observe(changed_lifecycle_frame, elapsed_s=.6,
        observation_id="active-confirmed", allowed_keys=("Space",),
        start_keys=("Space",), allow_mouse=False)
    assert still_active.state == "active" and not still_active.owns_input
    assert feature._screen_similarity(controller._recovery_from, original_reference) == 1.0
    controller.observe(changed_lifecycle_frame, elapsed_s=.6,
        observation_id="transition-check-1", allowed_keys=("Space",),
        start_keys=("Space",), allow_mouse=False)
    controller.observe(changed_lifecycle_frame, elapsed_s=.8,
        observation_id="transition-check-2", allowed_keys=("Space",),
        start_keys=("Space",), allow_mouse=False)
    assert feature._screen_similarity(controller._recovery_from, original_reference) == 1.0


def test_new_recovery_opportunity_refreshes_reference_before_pending_execution_return(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"),
        feature.LifecycleRecognition("active", "SCORE 4"),
        feature.LifecycleRecognition("active", "SCORE 5"),
        feature.LifecycleRecognition("restart", "GAME OVER"),
        feature.LifecycleRecognition("restart", "GAME OVER"))
    controller = feature.StartRestart()
    initial_screen = _frame()
    active_screen = _frame((20, 80, 30))
    restart_screen = _frame((0, 0, 255))

    start = controller.observe(initial_screen, elapsed_s=0, observation_id="start",
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)
    first_active = controller.observe(active_screen, elapsed_s=.2,
        observation_id="active-1", previous_execution_status="completed",
        previous_script_id="start-space", previous_execution_attempt_id=start.attempt_id,
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)
    assert first_active.reason in {"awaiting fresh active-game confirmation",
        "recovery screen changed; assessing current state"}
    active = controller.observe(active_screen, elapsed_s=.4, observation_id="active-2",
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)
    assert active.transition_confirmed

    waiting = controller.observe(restart_screen, elapsed_s=.6,
        observation_id="new-restart-pending", previous_execution_pending=True,
        allowed_keys=("Space",), restart_keys=("Space",), allow_mouse=False)
    assert waiting.reason == "waiting for prior native execution"
    assert feature._screen_similarity(controller._recovery_from,
        Image.open(BytesIO(restart_screen)).convert("RGB")) == 1.0
    assert controller._candidates == []

    ready = controller.observe(restart_screen, elapsed_s=.8, observation_id="new-restart-ready",
        allowed_keys=("Space",), restart_keys=("Space",), allow_mouse=False)
    assert feature._screen_similarity(controller._recovery_from,
        Image.open(BytesIO(restart_screen)).convert("RGB")) == 1.0
    assert ready.action["keys"] == ["Space"]
    assert controller._recovery_attempt_history == []


def test_restart_key_quotes_and_retries_until_screen_transition(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "MISSION SUCCESS Press ‘'R' to restart!",
                                     restart_key="r"))
    controller = feature.StartRestart()
    decision = controller.observe(_frame(), elapsed_s=0, observation_id="r0",
        allowed_keys=("r", "Space"), restart_keys=("Space",))
    assert decision.action["keys"] == ["r"]

    # A failed physical attempt advances to a supported public fallback.
    second_attempt = controller.observe(_frame(), elapsed_s=.2, observation_id="r1",
        allowed_keys=("r", "Space"), restart_keys=("Space",),
        previous_execution_status="failed", previous_execution_attempt_id=decision.attempt_id)
    assert second_attempt.action["keys"] == ["Space"]


def test_recovery_candidate_progress_survives_same_screen_observations(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER", restart_key="r"),
        feature.LifecycleRecognition("restart", "GAME OVER", restart_key="r"),
        feature.LifecycleRecognition("restart", "GAME OVER", restart_key="r"))
    controller = feature.StartRestart()
    first = controller.observe(_frame(), elapsed_s=0, observation_id="same-0",
        allowed_keys=("r", "Space"), restart_keys=("r", "Space"), allow_mouse=False)
    second = controller.observe(_frame(), elapsed_s=.2, observation_id="same-1",
        allowed_keys=("r", "Space"), restart_keys=("r", "Space"), allow_mouse=False,
        previous_execution_status="failed", previous_execution_attempt_id=first.attempt_id)
    index = controller._candidate_index
    history = list(controller._recovery_attempt_history)
    controller.observe(_frame(), elapsed_s=.4, observation_id="same-2",
        allowed_keys=("r", "Space"), restart_keys=("r", "Space"), allow_mouse=False)

    assert first.action["keys"] == ["r"]
    assert second.action["keys"] == ["Space"]
    assert controller._candidate_index == index
    assert controller._recovery_attempt_history == history


def test_fresh_strategic_click_without_visible_target_is_rejected(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER"))
    controller = feature.StartRestart()

    result = controller.observe(_frame(), elapsed_s=0, observation_id="restart-screen",
        allowed_keys=("r",), restart_keys=("r",), allow_mouse=True,
        strategic_recovery_action={"click_coordinates": [.72, .64],
            "source_observation_id": "restart-screen"})

    assert result.action == {"keys": ["r"], "buttons": [], "wheel": 0,
        "duration_ms": 100}
    assert controller._candidates[controller._candidate_index] == result.action


def test_strategic_recovery_click_outside_normalized_screen_is_rejected(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER"))
    controller = feature.StartRestart()

    result = controller.observe(_frame(), elapsed_s=0, observation_id="restart-screen",
        allowed_keys=("r",), restart_keys=("r",), allow_mouse=True,
        strategic_recovery_action={"click_coordinates": [1.01, .5]})

    assert result.action["keys"] == ["r"]


def test_recovery_candidates_exhaust_without_restarting_the_same_cycle(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER"),
        feature.LifecycleRecognition("restart", "GAME OVER"),
        feature.LifecycleRecognition("restart", "GAME OVER"))
    controller = feature.StartRestart()
    controls = {"allowed_keys": ("r",), "restart_keys": ("r",),
        "allow_mouse": False}

    attempt = controller.observe(_frame(), elapsed_s=0, observation_id="restart-1",
        **controls)
    exhausted = controller.observe(_frame(), elapsed_s=.2, observation_id="restart-2",
        previous_execution_status="failed",
        previous_execution_attempt_id=attempt.attempt_id, **controls)
    repeated = controller.observe(_frame(), elapsed_s=.4, observation_id="restart-3",
        **controls)

    assert attempt.action["keys"] == ["r"]
    assert not exhausted.owns_input
    assert not repeated.owns_input
    assert repeated.reason == "recovery candidates exhausted"


def test_completed_restart_click_is_retried_once_when_the_screen_does_not_change(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "CONGRATULATIONS YOU EARNED 650 PLAY",
            button=(.5125, .616)))
    controller = feature.StartRestart()
    controls = {"allow_mouse": True}

    first = controller.observe(_frame(), elapsed_s=0, observation_id="play-screen-1",
        **controls)
    waiting = controller.observe(_frame(), elapsed_s=.2, observation_id="play-screen-2",
        previous_execution_status="completed", previous_script_id="restart-click-play",
        previous_execution_attempt_id=first.attempt_id, **controls)
    controller.observe(_frame(), elapsed_s=.4, observation_id="play-screen-3", **controls)
    retry = controller.observe(_frame(), elapsed_s=.6, observation_id="play-screen-4", **controls)

    assert first.action["mouse_position"] == retry.action["mouse_position"]
    assert first.action["buttons"] == retry.action["buttons"] == ["left"]
    assert waiting.reason == "waiting for recovery transition"
    exhausted = controller.observe(_frame(), elapsed_s=.8, observation_id="play-screen-5",
        previous_execution_status="completed", previous_script_id="restart-click-play",
        previous_execution_attempt_id=retry.attempt_id, **controls)
    assert exhausted.reason == "recovery candidates exhausted"
    assert not exhausted.owns_input


def test_death_screen_uses_supported_restart_control(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER", restart_key=None))
    controller = feature.StartRestart()
    decision = controller.observe(_frame(), elapsed_s=0, observation_id="d0",
        allowed_keys=("Enter",), restart_keys=("Enter",))
    assert decision.state == "restart"
    assert decision.action["keys"] == ["Enter"]


def test_off_line_lifecycle_space_is_accepted_alongside_allowed_arrow_controls(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition("start", "PRESS SPACE TO START"))
    controller = feature.StartRestart()
    decision = controller.observe(_frame(), elapsed_s=0, observation_id="offline-start",
        allowed_keys=("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"),
        lifecycle_keys=("Space",))
    assert decision.action is not None
    assert decision.action["keys"] == ["Space"]


def test_explicit_keyboard_instruction_precedes_grounded_visible_button_candidate(monkeypatch):
    recognition = feature.LifecycleRecognition("start", "PRESS SPACE TO START",
        button=(0.5, 0.5), start_key="Space")
    candidates = feature.StartRestart._build_candidates(recognition,
        allowed_keys=("ArrowUp", "ArrowDown"), lifecycle_keys=("Space",),
        start_keys=(), restart_keys=(), allow_mouse=True,
        instructions="Press any key to begin.")

    assert candidates[0] == {"keys": ["Space"], "buttons": [], "wheel": 0,
        "duration_ms": 100}
    assert candidates[1] == {"keys": [], "buttons": ["left"],
        "mouse_position": [.5, .5], "wheel": 0, "duration_ms": 50}


def test_click_play_instruction_ranks_matching_visible_button_above_declared_keys():
    recognition = feature.LifecycleRecognition("start", "PLAY", button=(0.5, 0.6),
        button_regions_normalized=(("Play", (.4, .5, .6, .7)),))

    candidates = feature.StartRestart._build_candidates(recognition,
        allowed_keys=("ArrowUp", "ArrowDown"), lifecycle_keys=("Space",),
        start_keys=("Space",), restart_keys=(), allow_mouse=True,
        instructions="Click Play to start.")

    assert candidates[0] == {"keys": [], "buttons": ["left"],
        "mouse_position": [.5, .6], "wheel": 0, "duration_ms": 50}
    assert {"keys": ["Space"], "buttons": [], "wheel": 0,
        "duration_ms": 100} in candidates[1:]


def test_off_line_runtime_executes_start_key_outside_gameplay_control_list(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    import numpy as np
    from agents._gcastarter.agent import GcaStarterGameplayPolicy

    controls = SimpleNamespace(allowed_keys=("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"),
        lifecycle_keys=(), start_keys=("Space",), restart_keys=(), allow_clicks=False)
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(
        control_notes="Move around with Arrow Keys. Press Space to start."))
    game = SimpleNamespace(game_id="off_line", game_name="Off Line", player=player,
        game_rules="Stay on the green line.", description="", width=640, height=640)
    context = SimpleNamespace(game=game, episode_id="offline-test")
    policy = GcaStarterGameplayPolicy({"gcastarter_cpu_only": True})
    asyncio.run(policy.activate(context))
    policy._start_restart = feature.StartRestart(asynchronous_ocr=False)
    _recognition(monkeypatch, feature.LifecycleRecognition("start", "PRESS SPACE TO START"))
    observation = SimpleNamespace(t=0.0, observation_id="offline-title", image_bytes=_frame(),
        public_info={"controls": "Arrow keys move; Space starts"})
    handled, action = policy._lifecycle_decision(observation,
        np.zeros((90, 160), dtype=np.uint8), None, "unverified")

    assert handled
    assert action is not None
    assert action["steps"][1]["keys"] == ["Space"]


def test_runtime_yields_gameplay_after_completed_start_while_transition_is_assessed(monkeypatch):
    import asyncio
    from types import SimpleNamespace
    import numpy as np
    from agents._gcastarter.agent import GcaStarterGameplayPolicy

    controls = SimpleNamespace(allowed_keys=("ArrowUp", "ArrowDown"),
        lifecycle_keys=(), start_keys=("Space",), restart_keys=(), allow_clicks=False)
    player = SimpleNamespace(controls=controls, context=SimpleNamespace(
        control_notes="Press Space to start."))
    game = SimpleNamespace(game_id="off_line", game_name="Off Line", player=player,
        game_rules="Stay on the green line.", description="", width=640, height=640)
    context = SimpleNamespace(game=game, episode_id="offline-yield-test")
    policy = GcaStarterGameplayPolicy({"gcastarter_cpu_only": True})
    asyncio.run(policy.activate(context))
    policy._start_restart = feature.StartRestart(asynchronous_ocr=False)
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"),
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"))
    image = _frame()
    first_observation = SimpleNamespace(t=0.0, observation_id="title",
        image_bytes=image, public_info={"controls": "Space starts"})

    handled, action = policy._lifecycle_decision(first_observation,
        np.zeros((90, 160), dtype=np.uint8), None, None)
    assert handled and action is not None
    recovery = policy._lifecycle_recovery
    previous = dict(policy._previous_script)

    next_observation = SimpleNamespace(t=.2, observation_id="still-title",
        image_bytes=image, public_info={"controls": "Space starts"})
    handled, action = policy._lifecycle_decision(next_observation,
        np.zeros((90, 160), dtype=np.uint8), previous, "completed")

    assert not handled and action is None
    assert policy._lifecycle_recovery is recovery
    assert policy._start_restart.state == "start"
    assert policy._gameplay_evidence_eligible_since == .2

    policy._previous_script = None
    waiting_observation = SimpleNamespace(t=.4, observation_id="still-waiting",
        image_bytes=image, public_info={"controls": "Space starts"})
    handled, action = policy._lifecycle_decision(waiting_observation,
        np.zeros((90, 160), dtype=np.uint8), None, None)
    assert not handled and action is None
    assert policy._lifecycle_recovery is recovery
    assert policy._gameplay_evidence_eligible_since == .2

    retry_observation = SimpleNamespace(t=.6, observation_id="retry-start",
        image_bytes=image, public_info={"controls": "Space starts"})
    handled, action = policy._lifecycle_decision(retry_observation,
        np.zeros((90, 160), dtype=np.uint8), None, None)
    assert handled and action is not None
    assert policy._lifecycle_recovery is recovery
    assert policy._gameplay_evidence_eligible_since is None


def test_successful_restart_transition_retains_confirmed_script_identity(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER"),
        feature.LifecycleRecognition("active", "SCORE 7"))
    controller = feature.StartRestart()
    start = controller.observe(_frame(), elapsed_s=0, observation_id="x0",
        allowed_keys=("r",), restart_keys=("r",))
    assert start.action is not None
    active_image = _frame((100, 20, 20))
    controller.observe(active_image, elapsed_s=.2, observation_id="x1",
        allowed_keys=("r",), restart_keys=("r",),
        previous_execution_status="completed", previous_script_id="restart-r",
        previous_execution_attempt_id=start.attempt_id)
    result = controller.observe(active_image, elapsed_s=.4, observation_id="x2",
        allowed_keys=("r",), restart_keys=("r",))
    assert result.transition_confirmed
    assert controller.latest_successful_script_id("restart") == "restart-r"
    assert controller.successful_lifecycle_scripts[-1]["action"]["keys"] == ["r"]


def test_active_gameplay_recognizes_different_restart_screen_without_title_match(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("active", "SCORE 2"),
        feature.LifecycleRecognition("restart", "GAME OVER"))
    controller = feature.StartRestart()
    controller.observe(_frame(), elapsed_s=0, observation_id="in-game")
    controller.observe(_frame((100, 10, 10)), elapsed_s=.2,
        observation_id="terminal-1", allowed_keys=("r",), restart_keys=("r",))
    controller.observe(_frame((100, 10, 10)), elapsed_s=.4,
        observation_id="terminal-2", allowed_keys=("r",), restart_keys=("r",))
    result = controller.observe(_frame((100, 10, 10)), elapsed_s=.6,
        observation_id="terminal-3", allowed_keys=("r",), restart_keys=("r",))
    assert result.state == "restart"
    assert result.action is None or result.action["keys"] == ["r"]


def test_active_hud_prevents_initial_reference_similarity_from_triggering_restart(monkeypatch):
    image = _frame((20, 30, 40))
    _recognition(monkeypatch,
        feature.LifecycleRecognition("active", "Energy: 20"),
        feature.LifecycleRecognition("active", "Energy: 20"),
        feature.LifecycleRecognition("active", "Energy: 20"),
        feature.LifecycleRecognition("active", "Energy: 20"))
    controller = feature.StartRestart()

    start = controller.observe(image, elapsed_s=0, observation_id="initial",
        instructions="Press any key to start", allowed_keys=("r",),
        lifecycle_keys=("r",), allow_mouse=False)
    assert start.state == "active"
    assert not start.owns_input
    assert start.action is None

    still_active = controller.observe(image, elapsed_s=.8, observation_id="active-3",
        allowed_keys=("r",), lifecycle_keys=("r",), allow_mouse=False)

    assert still_active.state == "active"
    assert not still_active.owns_input
    assert still_active.action is None


def test_active_state_does_not_use_stale_visual_reference_as_restart_evidence(monkeypatch):
    image = _frame((20, 30, 40))
    _recognition(monkeypatch, feature.LifecycleRecognition("unknown", ""))
    controller = feature.StartRestart()
    controller.state = "active"
    controller._has_been_active = True
    controller._last_recognition = feature.LifecycleRecognition("active", "Energy: 20")
    controller._reference_start = Image.open(BytesIO(image))
    controller.successful_lifecycle_scripts.append({
        "screen_reference": Image.open(BytesIO(image)), "state": "start",
        "action": {"keys": ["Space"], "buttons": [], "wheel": 0,
            "duration_ms": 100}, "script_id": "start-space",
        "transition_confirmed": True})

    result = controller.observe(image, elapsed_s=1.0, observation_id="active-unknown",
        allowed_keys=("r", "Space"), restart_keys=("r",), allow_mouse=False)

    assert result.state == "active"
    assert result.action is None


def test_recovery_checks_fresh_active_frames_without_waiting_for_stability(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER"),
        feature.LifecycleRecognition("active", "SCORE 1"),
        feature.LifecycleRecognition("active", "SCORE 2"))
    controller = feature.StartRestart()
    attempt = controller.observe(_frame(), elapsed_s=0, observation_id="dead",
        allowed_keys=("r",), restart_keys=("r",))
    first = controller.observe(_frame((100, 0, 0)), elapsed_s=.2,
        observation_id="new-game-1", allowed_keys=("r",), restart_keys=("r",),
        previous_execution_status="completed", previous_execution_attempt_id=attempt.attempt_id)
    second = controller.observe(_frame((0, 100, 0)), elapsed_s=.4,
        observation_id="new-game-2", allowed_keys=("r",), restart_keys=("r",))
    assert first.owns_input
    assert second.state == "active" and second.transition_confirmed


def test_recovery_cycle_resets_confirmation_and_associates_current_attempt(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER"),
        feature.LifecycleRecognition("active", "SCORE 1"),
        feature.LifecycleRecognition("active", "SCORE 2"),
        feature.LifecycleRecognition("restart", "MISSION FAILED"),
        feature.LifecycleRecognition("restart", "MISSION FAILED"),
        feature.LifecycleRecognition("restart", "MISSION FAILED"))
    controller = feature.StartRestart()
    first = controller.observe(_frame(), elapsed_s=0, observation_id="dead-1",
        allowed_keys=("r",), restart_keys=("r",))
    controller.observe(_frame((80, 0, 0)), elapsed_s=.2, observation_id="active-1",
        allowed_keys=("r",), restart_keys=("r",),
        previous_execution_status="completed",
        previous_execution_attempt_id=first.attempt_id)
    active = controller.observe(_frame((0, 80, 0)), elapsed_s=.4, observation_id="active-2",
        allowed_keys=("r",), restart_keys=("r",))
    assert active.transition_confirmed
    controller.observe(_frame((0, 0, 80)), elapsed_s=.6, observation_id="dead-2a",
        allowed_keys=("r",), restart_keys=("r",))
    controller.observe(_frame((0, 0, 80)), elapsed_s=.8, observation_id="dead-2b",
        allowed_keys=("r",), restart_keys=("r",))
    second = controller.observe(_frame((0, 0, 80)), elapsed_s=1.0, observation_id="dead-2c",
        allowed_keys=("r",), restart_keys=("r",))
    assert second.state == "restart"
    assert second.attempt_id != first.attempt_id
    stale = controller.observe(_frame((10, 0, 80)), elapsed_s=.8, observation_id="dead-2b",
        allowed_keys=("r",), restart_keys=("r",),
        previous_execution_status="completed",
        previous_execution_attempt_id=first.attempt_id)
    assert not stale.transition_confirmed
    # This synthetic attempt omitted its script ID, so it cannot be learned as
    # a reusable lifecycle script despite the confirmed transition.
    assert controller.successful_lifecycle_scripts == []


def test_unsupported_or_unverified_recovery_candidate_does_not_raise(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "Press Q to start"))
    controller = feature.StartRestart()
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "Press Q to start", start_key="q"))
    decision = controller.observe(_frame(), elapsed_s=0, observation_id="u0",
        allowed_keys=())
    assert not decision.owns_input and decision.action is None
    assert decision.reason == "no supported recovery control"


def test_failed_registration_feedback_advances_start_restart_candidate(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition("restart", "GAME OVER"))
    controller = feature.StartRestart()
    first = controller.observe(_frame(), elapsed_s=0, observation_id="register-fail-0",
        allowed_keys=("r", "Space"), restart_keys=("r",), allow_mouse=False)
    controller.report_execution_feedback(first.attempt_id, "failed")

    next_candidate = controller.observe(_frame(), elapsed_s=.2,
        observation_id="register-fail-1", allowed_keys=("r", "Space"),
        restart_keys=("r",), allow_mouse=False)

    assert next_candidate.action["keys"] == ["Space"]
    assert next_candidate.attempt_id != first.attempt_id


def test_unknown_and_exhausted_recovery_release_input_for_gameplay_and_assistance(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition("unknown", ""),
        feature.LifecycleRecognition("restart", "GAME OVER"),
        feature.LifecycleRecognition("restart", "GAME OVER"))
    unknown = feature.StartRestart().observe(_frame(), elapsed_s=0,
        observation_id="ownership-unknown")
    controller = feature.StartRestart()
    first = controller.observe(_frame(), elapsed_s=0, observation_id="ownership-restart-0",
        allowed_keys=("r",), restart_keys=("r",), allow_mouse=False)
    exhausted = controller.observe(_frame(), elapsed_s=.2,
        observation_id="ownership-restart-1", previous_execution_status="failed",
        previous_execution_attempt_id=first.attempt_id, allowed_keys=("r",),
        restart_keys=("r",), allow_mouse=False)

    assert unknown.state == "unknown" and not unknown.owns_input
    assert first.owns_input
    assert not exhausted.owns_input
    assert controller.needs_strategic_assistance


def test_lifecycle_key_exhaustion_retains_supported_gameplay_key_fallbacks():
    recognition = feature.LifecycleRecognition("start", "Press Space to start",
        start_key="Space")
    candidates = feature.StartRestart._build_candidates(recognition,
        allowed_keys=("w", "Space", "Enter"), lifecycle_keys=("Space",),
        start_keys=("Space",), restart_keys=(), allow_mouse=True,
        instructions="Use W to move.")

    assert candidates[0]["keys"] == ["Space"]
    assert any(candidate["keys"] == ["w"] for candidate in candidates)
    assert any(candidate["keys"] == ["Enter"] for candidate in candidates)


def test_fresh_recovery_control_resumes_after_candidate_pool_was_exhausted(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "Press Space to start", start_key="Space"),
        feature.LifecycleRecognition("start", "Press R to start", start_key="r"),
        feature.LifecycleRecognition("start", "Press R to start", start_key="r"))
    controller = feature.StartRestart()
    first = controller.observe(_frame(), elapsed_s=0, observation_id="retry-0",
        allowed_keys=("space",), allow_mouse=False)
    exhausted = controller.observe(_frame(), elapsed_s=.2, observation_id="retry-1",
        allowed_keys=("space",), allow_mouse=False,
        previous_execution_status="failed", previous_execution_attempt_id=first.attempt_id)
    resumed = controller.observe(_frame(), elapsed_s=.4, observation_id="retry-2",
        allowed_keys=("space", "r"), allow_mouse=False)

    assert not exhausted.owns_input
    assert resumed.action["keys"] == ["r"]
    assert resumed.owns_input


def test_ppocr_recovery_evidence_keeps_its_key_and_grounded_button():
    recognition = feature.LifecycleRecognition("restart",
        "Mission complete Press R to restart", button=(.7, .6), restart_key="r")
    candidates = feature.StartRestart._build_candidates(recognition,
        allowed_keys=("r",), lifecycle_keys=(), start_keys=(), restart_keys=(),
        allow_mouse=True, instructions="")

    assert any(candidate.get("keys") == ["r"] for candidate in candidates)
    assert any(candidate.get("mouse_position") == [.7, .6] for candidate in candidates)


def test_pending_native_recovery_does_not_advance_candidate_or_retry(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER"))
    controller = feature.StartRestart()
    first = controller.observe(_frame(), elapsed_s=0, observation_id="pending-0",
        allowed_keys=("r", "Space"), restart_keys=("r", "Space"))
    assert first.action["keys"] == ["r"]
    controller.observe(_frame(), elapsed_s=.2, observation_id="pending-1",
        allowed_keys=("r", "Space"), restart_keys=("r", "Space"),
        previous_execution_status="unverified", previous_execution_attempt_id=first.attempt_id,
        previous_execution_pending=True)
    pending = controller.observe(_frame(), elapsed_s=.4, observation_id="pending-2",
        allowed_keys=("r", "Space"), restart_keys=("r", "Space"),
        previous_execution_status="unverified", previous_execution_attempt_id=first.attempt_id,
        previous_execution_pending=True)
    assert pending.action is None
    assert pending.reason == "waiting for prior native execution"
    completed = controller.observe(_frame(), elapsed_s=.6, observation_id="pending-3",
        allowed_keys=("r", "Space"), restart_keys=("r", "Space"),
        previous_execution_status="completed", previous_script_id="restart-r",
        previous_execution_attempt_id=first.attempt_id)
    assert completed.action is None or completed.action["keys"] == ["r"]
    assert controller._candidate_index == 0


def test_first_recovery_action_waits_for_inflight_gameplay_script(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER"))
    controller = feature.StartRestart()
    waiting = controller.observe(_frame(), elapsed_s=0, observation_id="terminal",
        allowed_keys=("r",), restart_keys=("r",), previous_execution_pending=True)
    assert waiting.state == "restart"
    assert waiting.action is None and waiting.attempt_id is None
    assert waiting.reason == "waiting for prior native execution"

    recovery = controller.observe(_frame(), elapsed_s=.2, observation_id="terminal-next",
        allowed_keys=("r",), restart_keys=("r",), previous_execution_pending=False)
    assert recovery.action is not None
    assert recovery.action["keys"] == ["r"]


def test_stationary_active_gameplay_does_not_take_recovery_ownership(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("active", "SCORE 3"),
        feature.LifecycleRecognition("active", "SCORE 3"),
        feature.LifecycleRecognition("active", "SCORE 3"),
        feature.LifecycleRecognition("active", "SCORE 3"))
    controller = feature.StartRestart()
    controller.observe(_frame((8, 8, 8)), elapsed_s=0, observation_id="a0")
    for index in range(1, 4):
        decision = controller.observe(_frame((8, 8, 8)), elapsed_s=index * .2,
            observation_id=f"a{index}", allowed_keys=("Space", "r"))
        assert decision.state == "active"
        assert not decision.owns_input
        assert decision.action is None


def test_public_start_instructions_do_not_override_active_visual_evidence(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition("active", "SCORE 3"))
    controller = feature.StartRestart()
    result = controller.observe(_frame(), elapsed_s=0, observation_id="already-active",
        instructions="Press Space to start", allowed_keys=("Space",), start_keys=("Space",))
    assert result.state == "active"
    assert not result.owns_input
    assert result.action is None


def test_fresh_ppocr_recovery_evidence_does_not_wait_for_visual_stability(monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("active", "SCORE 1"),
        feature.LifecycleRecognition("restart", "GAME OVER"))
    controller = feature.StartRestart()
    controller.observe(_frame(), elapsed_s=0, observation_id="s0")
    result = controller.observe(_frame(), elapsed_s=.2, observation_id="s1")
    assert result.state == "restart"
    result = controller.observe(_frame(), elapsed_s=.4, observation_id="s2")
    assert result.state == "restart"
    assert not result.owns_input


def test_historical_sampling_and_similarity_parameters_are_explicit():
    assert feature.SAMPLE_INTERVAL_S == .20
    assert feature.SIMILARITY_THRESHOLD == .80
    assert feature.SAMPLES_REQUIRED == 3


def test_restart_key_parser_accepts_plain_and_nested_typographic_quotes():
    for text in ("Press 'R' to restart!", "Press ‘'R' to restart!",
                 "Press \"Space\" to play again"):
        match = feature._RESTART_KEY.search(text)
        assert match is not None
        assert feature._normalize_key(match.group(1)) in {"r", "Space"}


def test_missing_ppocr_evidence_is_unknown_not_active():
    assert feature.LifecycleRecognition("unknown", "").state == "unknown"


def test_fuzzy_lifecycle_instruction_and_completion_cues():
    start = feature._classify_lifecycle("PRESS 5PACE TO START", [], (96, 60))
    assert start.state == "start"
    assert start.start_key == "Space"
    assert feature._lifecycle_cues("Congratulations, you earned a reward") == (True, False)
    assert feature._lifecycle_cues("Play") == (False, False)


def test_button_localization_rejects_similar_word_outside_button_context():
    assert feature._button_from_boxes([("PAY", (10, 10, 30, 20))], (100, 100)) is None
    assert feature._button_from_boxes([("PLAY", (40, 40, 60, 50))], (100, 100)) == (.5, .45)


def test_grounded_play_button_alone_classifies_initial_start_screen():
    recognition = feature._classify_lifecycle("BUTTON:play", [
        ("BUTTON:play", (700, 560, 900, 680))], (1280, 720))
    assert recognition.state == "start"
    assert recognition.button == (0.625, 0.8611111111111112)


def test_previous_successful_click_is_not_reused_without_current_screen_grounding():
    from agents._gcastarter.start_restart import LifecycleRecognition

    candidates = feature.StartRestart._build_candidates(
        LifecycleRecognition("restart", "PLAY", (0.625, 0.86)),
        allowed_keys=(), lifecycle_keys=(), start_keys=(), restart_keys=(),
        allow_mouse=True, instructions="",
        preferred_action={"keys": [], "buttons": ["left"],
            "mouse_position": [0.25, 0.694], "wheel": 0, "duration_ms": 50})
    assert candidates[0]["mouse_position"] == [0.625, 0.86]
    assert all(candidate.get("mouse_position") != [0.25, 0.694]
        for candidate in candidates)


def test_visual_reference_matching_tolerates_localized_animated_regions():
    reference = Image.new("RGB", (160, 90), (30, 30, 30))
    changed = reference.copy()
    # A localized score/animation region changes while most of the screen stays.
    for x in range(0, 16):
        for y in range(0, 12):
            changed.putpixel((x, y), (240, 240, 240))
    assert feature._localized_similarity(reference, changed) >= .94


def test_learned_recovery_reference_restores_its_successful_action(monkeypatch):
    reference = Image.new("RGB", (160, 90), (30, 30, 30))
    changed = reference.copy()
    for x in range(0, 16):
        for y in range(0, 12):
            changed.putpixel((x, y), (240, 240, 240))
    stream = BytesIO()
    changed.save(stream, format="PNG")
    _recognition(monkeypatch, feature.LifecycleRecognition("unknown", ""))
    controller = feature.StartRestart()
    controller.successful_lifecycle_scripts.append({"screen_reference": reference,
        "state": "restart", "action": {"keys": ["r"], "buttons": [],
        "wheel": 0, "duration_ms": 100}, "script_id": "restart-r",
        "transition_confirmed": True})
    decision = controller.observe(stream.getvalue(), elapsed_s=0,
        observation_id="matching-restart", allowed_keys=("r", "Space"),
        restart_keys=("Space",))

    assert decision.state == "restart"
    assert decision.action["keys"] == ["r"]


@pytest.mark.parametrize("screen_state,role_key", [("start", "start"),
    ("restart", "restart")])
def test_successful_lifecycle_script_precedes_declared_key_for_matching_screen(
        monkeypatch, screen_state, role_key):
    reference = Image.new("RGB", (160, 90), (30, 30, 30))
    stream = BytesIO()
    reference.save(stream, format="PNG")
    recognition = feature.LifecycleRecognition(screen_state,
        "Press Space to start" if role_key == "start" else "Press Space to restart",
        start_key="Space" if role_key == "start" else None,
        restart_key="Space" if role_key == "restart" else None)
    _recognition(monkeypatch, recognition)
    controller = feature.StartRestart()
    controller.successful_lifecycle_scripts.append({
        "screen_reference": reference, "state": screen_state,
        "action": {"keys": ["r"], "buttons": [], "wheel": 0,
            "duration_ms": 100}, "script_id": f"successful-{role_key}",
        "transition_confirmed": True})

    decision = controller.observe(stream.getvalue(), elapsed_s=0.0,
        observation_id="matching-lifecycle", allowed_keys=("r", "Space"),
        start_keys=("Space",), restart_keys=("Space",), allow_mouse=False)

    assert decision.action["keys"] == ["r"]
    assert controller._candidates[0]["keys"] == ["r"]


def test_successful_script_is_not_reused_on_a_different_lifecycle_screen(monkeypatch):
    stored = Image.new("RGB", (160, 90), (30, 30, 30))
    current = Image.new("RGB", (160, 90), (220, 220, 220))
    stream = BytesIO()
    current.save(stream, format="PNG")
    _recognition(monkeypatch, feature.LifecycleRecognition("restart",
        "Press Space to restart", restart_key="Space"))
    controller = feature.StartRestart()
    controller.successful_lifecycle_scripts.append({
        "screen_reference": stored, "state": "restart",
        "action": {"keys": ["r"], "buttons": [], "wheel": 0,
            "duration_ms": 100}, "script_id": "other-screen-r",
        "transition_confirmed": True})

    decision = controller.observe(stream.getvalue(), elapsed_s=0.0,
        observation_id="different-screen", allowed_keys=("r", "Space"),
        restart_keys=("Space",), allow_mouse=False)

    assert decision.action["keys"] == ["Space"]
    assert controller._matched_recovery_reference is None


def test_successful_lifecycle_script_falls_back_after_execution_failure(monkeypatch):
    reference = Image.new("RGB", (160, 90), (30, 30, 30))
    stream = BytesIO()
    reference.save(stream, format="PNG")
    _recognition(monkeypatch, feature.LifecycleRecognition("restart",
        "Press Space to restart", restart_key="Space"))
    controller = feature.StartRestart()
    controller.successful_lifecycle_scripts.append({
        "screen_reference": reference, "state": "restart",
        "action": {"keys": ["r"], "buttons": [], "wheel": 0,
            "duration_ms": 100}, "script_id": "restart-r-success",
        "transition_confirmed": True})

    first = controller.observe(stream.getvalue(), elapsed_s=0.0,
        observation_id="restart-1", allowed_keys=("r", "Space"),
        restart_keys=("Space",), allow_mouse=False)
    fallback = controller.observe(stream.getvalue(), elapsed_s=.2,
        observation_id="restart-2", allowed_keys=("r", "Space"),
        restart_keys=("Space",), allow_mouse=False,
        previous_execution_status="failed",
        previous_execution_attempt_id=first.attempt_id)

    assert first.action["keys"] == ["r"]
    assert fallback.action["keys"] == ["Space"]


@pytest.mark.parametrize("state,key_kw", [("start", "start_key"),
    ("restart", "restart_key")])
def test_verified_start_and_restart_transitions_register_successful_scripts(
        monkeypatch, state, key_kw):
    kwargs = {key_kw: "r"}
    _recognition(monkeypatch,
        feature.LifecycleRecognition(state,
            "Press R to start" if state == "start" else "Press R to restart",
            **kwargs),
        feature.LifecycleRecognition("active", "SCORE 1"),
        feature.LifecycleRecognition("active", "SCORE 2"))
    controller = feature.StartRestart()
    attempt = controller.observe(_frame(), elapsed_s=0.0, observation_id="screen",
        allowed_keys=("r",), start_keys=("r",), restart_keys=("r",),
        allow_mouse=False)
    controller.observe(_frame((100, 20, 20)), elapsed_s=.2,
        observation_id="active-1", allowed_keys=("r",),
        previous_execution_status="completed", previous_script_id=f"{state}-script",
        previous_execution_attempt_id=attempt.attempt_id)
    transition = controller.observe(_frame((100, 20, 20)), elapsed_s=.4,
        observation_id="active-2", allowed_keys=("r",))

    assert transition.transition_confirmed
    assert controller.successful_lifecycle_scripts[-1]["script_id"] == f"{state}-script"
    assert controller.successful_lifecycle_scripts[-1]["state"] == state


def test_successful_mouse_script_requires_current_visual_target(monkeypatch):
    reference = Image.new("RGB", (160, 90), (30, 30, 30))
    stream = BytesIO()
    reference.save(stream, format="PNG")
    _recognition(monkeypatch, feature.LifecycleRecognition("restart", "PLAY",
        button=(.7, .5)))
    controller = feature.StartRestart()
    controller.successful_lifecycle_scripts.append({
        "screen_reference": reference, "state": "restart",
        "action": {"keys": [], "buttons": ["left"],
            "mouse_position": [.4, .5], "wheel": 0, "duration_ms": 50},
        "script_id": "restart-click-success", "transition_confirmed": True})

    decision = controller.observe(stream.getvalue(), elapsed_s=0.0,
        observation_id="restart-relocated-target", allow_mouse=True)

    assert decision.action["mouse_position"] == [.7, .5]
    assert decision.action["mouse_position"] != [.4, .5]


def test_successful_scripts_survive_new_lifecycle_context_until_episode_reset(
        monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER", restart_key="r"),
        feature.LifecycleRecognition("active", "SCORE 7"),
        feature.LifecycleRecognition("active", "SCORE 8"),
        feature.LifecycleRecognition("restart", "GAME OVER", restart_key="Space"))
    controller = feature.StartRestart()
    first = controller.observe(_frame(), elapsed_s=0.0, observation_id="dead-1",
        allowed_keys=("r", "Space"), restart_keys=("r", "Space"), allow_mouse=False)
    controller.observe(_frame((100, 20, 20)), elapsed_s=.2, observation_id="active-1",
        allowed_keys=("r", "Space"), previous_execution_status="completed",
        previous_script_id="restart-r", previous_execution_attempt_id=first.attempt_id)
    active = controller.observe(_frame((100, 20, 20)), elapsed_s=.4,
        observation_id="active-2", allowed_keys=("r", "Space"))
    assert active.transition_confirmed
    learned = list(controller.successful_lifecycle_scripts)

    later = controller.observe(_frame(), elapsed_s=.6, observation_id="dead-2",
        allowed_keys=("r", "Space"), restart_keys=("r", "Space"), allow_mouse=False)

    assert controller.successful_lifecycle_scripts == learned
    assert controller.latest_successful_script_id("restart") == "restart-r"
    assert later.action["keys"] == ["r"]
    controller.reset()
    assert controller.successful_lifecycle_scripts == []


def test_confirmed_start_action_and_two_non_lifecycle_screens_confirm_active(monkeypatch):
    root = Path(__file__).resolve().parents[1] / "tests/fixtures/lifecycle"
    title = (root / "offline_title_after_death.jpg").read_bytes()
    active = (root / "offline_active.jpg").read_bytes()
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PRESS SPACE TO START", start_key="Space"),
        feature.LifecycleRecognition("active", "SCORE 4"),
        feature.LifecycleRecognition("active", "SCORE 5"))
    controller = feature.StartRestart()
    decision = controller.observe(title, elapsed_s=0.0, observation_id="title",
        allowed_keys=("Space",), start_keys=("Space",))
    assert decision.state == "start"
    assert decision.action is not None

    first = controller.observe(active, elapsed_s=.2, observation_id="active-1",
        allowed_keys=("Space",), previous_execution_status="completed",
        previous_script_id="start-space", previous_execution_attempt_id=decision.attempt_id)
    assert first.state == "start" and not first.owns_input
    second = controller.observe(active, elapsed_s=.4, observation_id="active-2",
        allowed_keys=("Space",))
    assert second.state == "active"
    assert second.transition_confirmed


def test_evaluator_does_not_confirm_visual_change_without_active_evidence():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1] / "tests/fixtures/lifecycle"
    title = (root / "offline_title_after_death.jpg").read_bytes()
    active = (root / "offline_active.jpg").read_bytes()
    monitor = feature.StartRestartEvaluationMonitor()
    start = monitor.observe(title, elapsed_s=0.0, observation_id="eval-title",
        feature_action=None,
        recognition=feature.LifecycleRecognition("start", "PRESS SPACE TO START"))
    attempt = "eval-start-attempt"
    monitor.observe(title, elapsed_s=.2, observation_id="eval-action",
        feature_action={"keys": ["Space"]}, feature_attempt_id=attempt,
        recognition=feature.LifecycleRecognition("start", "PRESS SPACE TO START"))
    first = monitor.observe(active, elapsed_s=.4, observation_id="eval-active-1",
        feature_action=None, previous_execution_status="completed",
        previous_execution_attempt_id=attempt,
        recognition=feature.LifecycleRecognition("unknown", ""))
    assert not any(item["phase"] == "opportunity_evaluated" for item in first)
    second = monitor.observe(active, elapsed_s=.6, observation_id="eval-active-2",
        feature_action=None, recognition=feature.LifecycleRecognition("unknown", ""))
    assert not any(item["phase"] == "opportunity_evaluated" for item in second)
    assert monitor.pending is not None


def test_unclassified_recovery_progress_yields_gameplay_without_repeating_lifecycle_input(monkeypatch):
    root = Path(__file__).resolve().parents[1] / "tests/fixtures/lifecycle"
    title = (root / "offline_title_after_death.jpg").read_bytes()
    changed = (root / "offline_active.jpg").read_bytes()
    _recognition(monkeypatch,
        feature.LifecycleRecognition("start", "PRESS SPACE TO START"),
        feature.LifecycleRecognition("unknown", ""),
        feature.LifecycleRecognition("unknown", ""))
    monkeypatch.setattr(feature.StartRestart, "_stable", lambda *_args: True)
    controller = feature.StartRestart()
    action = controller.observe(title, elapsed_s=0, observation_id="title",
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False)

    result = controller.observe(changed, elapsed_s=.2, observation_id="changed-1",
        previous_execution_status="completed", previous_script_id="start-space",
        previous_execution_attempt_id=action.attempt_id,
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False,
        strategic_recovery_action={"key": "Space",
            "source_observation_id": "changed-1"})

    assert result.state == "unknown"
    assert not result.owns_input
    assert result.action is None
    assert not result.transition_confirmed
    assert result.attempt_id is None
    assert controller._recovery_attempt_history[-1]["status"] == "completed"
    assert controller._candidate_index == 0

    repeated = controller.observe(changed, elapsed_s=.4, observation_id="changed-2",
        allowed_keys=("Space",), start_keys=("Space",), allow_mouse=False,
        strategic_recovery_action={"key": "Space", "source_observation_id": "changed-2"})
    assert repeated.state == "unknown" and not repeated.owns_input
    assert repeated.action is None


def test_off_line_524_completed_space_recovery_invocations_yield_on_changed_unknown_screen(monkeypatch):
    root = Path(__file__).resolve().parents[1] / "tests/fixtures/lifecycle"
    title = (root / "offline_title_after_death.jpg").read_bytes()
    changed = (root / "offline_active.jpg").read_bytes()
    _recognition(monkeypatch, feature.LifecycleRecognition("unknown", ""))
    controller = feature.StartRestart()
    controller.state = "start"
    controller._recovery_context_initialized = True
    controller._recovery_from = Image.open(BytesIO(title)).convert("RGB")
    controller._recovery_screen_image = controller._recovery_from.copy()
    controller._last_confirmed_action = {"keys": ["Space"], "buttons": [],
        "wheel": 0, "duration_ms": 100}
    controller._recovery_attempt_history = [{"attempt_id": f"offline-space-{index}",
        "action": dict(controller._last_confirmed_action), "status": "completed"}
        for index in range(524)]
    controller._previous_attempt = {"attempt_id": "offline-space-524",
        "action": dict(controller._last_confirmed_action), "elapsed_s": 100.0}

    result = controller.observe(changed, elapsed_s=100.2, observation_id="offline-unknown",
        previous_execution_status="completed", previous_script_id="start-space",
        previous_execution_attempt_id="offline-space-524",
        allowed_keys=("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"),
        lifecycle_keys=("Space",), start_keys=("Space",), allow_mouse=False)

    assert result.state == "unknown" and not result.owns_input
    assert result.action is None
    assert len(controller._recovery_attempt_history) == 525
    assert controller._recovery_attempt_history[-1]["status"] == "completed"


def test_static_start_instruction_does_not_classify_initial_screen_as_start(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition("unknown", ""))
    monkeypatch.setattr(feature.StartRestart, "_stable", lambda *_args: True)
    controller = feature.StartRestart()

    result = controller.observe(_frame(), elapsed_s=0, observation_id="initial",
        instructions="Press J to start.", allowed_keys=("j",), allow_mouse=False)

    assert result.state == "unknown"
    assert result.action is None


def test_start_restart_decision_exposes_typed_recovery_status_and_diagnostic_reason():
    result = feature.StartRestartDecision("start", False,
        reason="awaiting fresh active-game confirmation")

    assert result.status is feature.RecoveryStatus.WAITING_ACTIVE_CONFIRMATION
    assert result.reason == "awaiting fresh active-game confirmation"


def test_postmortem_renderer_includes_deterministic_recovery_counts():
    from tools.gga_postmortem import calculate_start_restart_metrics, render_postmortem

    events = [
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 0.0,
         "payload": {"phase": "recovery_started", "kind": "start"}},
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 2.0,
         "payload": {"phase": "recovery_succeeded", "kind": "start", "duration_s": 2.0}},
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 10.0,
         "payload": {"phase": "recovery_started", "kind": "restart"}},
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 14.0,
         "payload": {"phase": "recovery_succeeded", "kind": "restart", "duration_s": 4.0}},
    ]
    metrics = calculate_start_restart_metrics(events)
    assert metrics["start_average_s"] == 2.0
    assert metrics["restart_average_s"] == 4.0
    report = render_postmortem({"episodes": [{"game_id": "example",
        "episode_id": "episode-1", "benchmark_score": {},
        "start_restart_metrics": {**metrics, "attempt_count": metrics["started_count"],
            "successful_recovery_count": metrics["confirmed_count"],
            "failed_recovery_count": metrics["unconfirmed_count"]}}], "games": []})
    assert "Recovery attempts / confirmed / unconfirmed: 2 / 2 / 0" in report


def test_start_restart_metrics_deduplicate_and_pair_recovery_ids():
    from tools.gga_postmortem import calculate_start_restart_metrics

    events = [
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 1.0,
         "payload": {"phase": "recovery_started", "kind": "start",
                     "recovery_id": "owned-1", "owns_input": True}},
        # Repeated trace delivery for the same opportunity must not count twice.
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 1.0,
         "payload": {"phase": "recovery_started", "kind": "start",
                     "recovery_id": "owned-1", "owns_input": True}},
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 2.5,
         "payload": {"phase": "recovery_succeeded", "kind": "start",
                     "recovery_id": "owned-1", "duration_s": 1.5}},
        # A screen that never acquired ownership is not a recovery opportunity.
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 3.0,
         "payload": {"phase": "recovery_started", "kind": "restart",
                     "recovery_id": "not-owned", "owns_input": False}},
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 4.0,
         "payload": {"phase": "recovery_started", "kind": "restart",
                     "recovery_id": "owned-2", "owns_input": True}},
    ]

    metrics = calculate_start_restart_metrics(events)

    assert metrics["started_count"] == 2
    assert metrics["confirmed_count"] == 1
    assert metrics["unconfirmed_count"] == 1


def test_start_restart_success_keeps_original_opportunity_class_after_reclassification():
    from tools.gga_postmortem import calculate_start_restart_metrics

    events = [
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 1,
         "payload": {"phase": "recovery_started", "kind": "restart",
             "recovery_id": "r1", "owns_input": True}},
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 2,
         "payload": {"phase": "assessment", "kind": "start", "current_kind": "start",
             "original_kind": "restart", "recovery_id": "r1"}},
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 4,
         "payload": {"phase": "recovery_succeeded", "kind": "start",
             "current_kind": "start", "original_kind": "restart",
             "recovery_id": "r1", "duration_s": 3}},
    ]
    metrics = calculate_start_restart_metrics(events)
    assert metrics["restart_count"] == 1
    assert metrics["start_count"] == 0
    assert metrics["confirmed_count"] == 1
    assert metrics["restart_durations_s"] == [3.0]


def test_start_restart_metrics_do_not_confirm_an_unmatched_success():
    from tools.gga_postmortem import calculate_start_restart_metrics

    events = [{"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 2.0,
               "payload": {"phase": "recovery_succeeded", "kind": "restart",
                           "recovery_id": "orphan", "duration_s": 1.0}}]

    metrics = calculate_start_restart_metrics(events)

    assert metrics["confirmed_count"] == 0
    assert metrics["unconfirmed_count"] == 0


def test_start_restart_metrics_keep_terminal_unconfirmed_outcome():
    from tools.gga_postmortem import calculate_start_restart_metrics

    events = [
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 1.0,
         "payload": {"phase": "recovery_started", "kind": "restart",
                     "recovery_id": "recovery-1", "owns_input": True}},
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 2.0,
         "payload": {"phase": "recovery_unconfirmed", "kind": "restart",
                     "recovery_id": "recovery-1"}},
        # A duplicate or late success cannot rewrite a terminal outcome.
        {"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": 2.1,
         "payload": {"phase": "recovery_succeeded", "kind": "restart",
                     "recovery_id": "recovery-1", "duration_s": 1.0}},
    ]

    metrics = calculate_start_restart_metrics(events)

    assert metrics["started_count"] == 1
    assert metrics["confirmed_count"] == 0
    assert metrics["unconfirmed_count"] == 1


def test_start_restart_metrics_collapse_repeated_legacy_markers_until_resolution():
    from tools.gga_postmortem import calculate_start_restart_metrics

    events = [{"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": t,
               "payload": {"phase": "recovery_started", "kind": "start"}}
              for t in (1.0, 1.2, 1.4, 1.6)]

    metrics = calculate_start_restart_metrics(events)

    assert metrics["started_count"] == 1
    assert metrics["confirmed_count"] == 0
    assert metrics["unconfirmed_count"] == 1


def test_strategic_recovery_key_is_grounded_and_prioritized(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition(
        "restart", "GAME OVER Press Space to restart", restart_key="Space"))
    controller = feature.StartRestart()

    decision = controller.observe(_frame(), elapsed_s=0.0, observation_id="obs-1",
        allowed_keys=("Space", "r"), strategic_recovery_action={"key": "Space",
            "source_observation_id": "obs-1"})

    assert decision.action is not None
    assert decision.action["keys"] == ["Space"]
    assert decision.reason == "strategic recovery recommendation"


def test_delayed_strategic_recovery_response_is_rejected_after_screen_changes(tmp_path,
                                                                               monkeypatch):
    _recognition(monkeypatch,
        feature.LifecycleRecognition("restart", "GAME OVER Press Space to restart"))
    controller = feature.StartRestart()
    source_path = tmp_path / "recovery-source.png"
    source_path.write_bytes(_frame())

    first = controller.observe(_frame(), elapsed_s=0.0, observation_id="recovery-1",
        allowed_keys=("Space",), allow_mouse=False)
    # The opportunity and lifecycle label persist, but a new menu is now shown.
    changed = _frame((220, 220, 220))
    decision = controller.observe(changed, elapsed_s=.2, observation_id="recovery-2",
        allowed_keys=("Space",), allow_mouse=False,
        previous_execution_status="completed",
        previous_execution_attempt_id=first.attempt_id,
        strategic_recovery_action={"key": "Space",
            "source_screenshot_path": str(source_path),
            "source_observation_id": "recovery-1"})

    assert first.state == decision.state == "restart"
    assert controller._recovery_from is not None
    assert decision.action is not None
    assert decision.action["keys"] == ["Space"]
    assert decision.reason == "grounded lifecycle recovery"


def test_delayed_recovery_click_survives_background_animation_when_button_is_unchanged():
    from PIL import Image, ImageDraw

    # Model the V3.3.5 Asteroid trace: the background changes while the OCR-
    # recognized Play control remains at the source location.
    source = Image.new("RGB", (400, 250), (12, 18, 24))
    current = Image.new("RGB", (400, 250), (34, 47, 63))
    for image in (source, current):
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle((165, 135, 235, 170), radius=5,
            fill=(70, 150, 90), outline=(240, 240, 220), width=2)
        draw.text((185, 146), "PLAY", fill=(255, 255, 255))
    recognition = feature.LifecycleRecognition("start", "Play",
        button_regions_normalized=(("play", (.4125, .54, .5875, .68)),))
    action = {"click_coordinates": [.5, .61]}

    assert not feature._ocr_cache_matches(source, current, .8)
    assert feature._recovery_target_matches(source, current, action,
        (recognition,), .8)


def test_delayed_recovery_click_is_rejected_when_its_button_region_changes():
    from PIL import Image, ImageDraw

    source = Image.new("RGB", (400, 250), (12, 18, 24))
    current = source.copy()
    ImageDraw.Draw(source).rectangle((165, 135, 235, 170), fill=(70, 150, 90))
    ImageDraw.Draw(current).rectangle((165, 135, 235, 170), fill=(210, 40, 30))
    recognition = feature.LifecycleRecognition("start", "Play",
        button_regions_normalized=(("play", (.4125, .54, .5875, .68)),))

    assert not feature._recovery_target_matches(source, current,
        {"click_coordinates": [.5, .61]}, (recognition,), .8)


def test_delayed_ppocr_recovery_evidence_survives_background_change_when_button_is_unchanged():
    from io import BytesIO
    from PIL import Image, ImageDraw

    source = Image.new("RGB", (400, 250), (12, 18, 24))
    current = Image.new("RGB", (400, 250), (34, 47, 63))
    for image in (source, current):
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle((165, 135, 235, 170), radius=5,
            fill=(70, 150, 90), outline=(240, 240, 220), width=2)
        draw.text((185, 146), "PLAY", fill=(255, 255, 255))
    evidence = {"state": "restart", "text": "Congratulations Play",
        "button_coordinates_normalized": [.5, .61],
        "button_regions_normalized": [{"label": "play",
            "bbox": [.4125, .54, .5875, .68]}]}
    encoded = BytesIO()
    source.save(encoded, format="PNG")

    recognized = feature.StartRestart._ppocr_recognition(evidence,
        "source-observation", encoded.getvalue(), current, "next-observation", .8)

    assert recognized is not None
    assert recognized.state == "restart"
    assert recognized.button == (.5, .61)


def test_delayed_ppocr_recovery_evidence_is_rejected_when_button_changed():
    from io import BytesIO
    from PIL import Image, ImageDraw

    source = Image.new("RGB", (400, 250), (12, 18, 24))
    current = Image.new("RGB", (400, 250), (12, 18, 24))
    ImageDraw.Draw(source).rectangle((165, 135, 235, 170), fill=(70, 150, 90))
    ImageDraw.Draw(current).rectangle((165, 135, 235, 170), fill=(210, 40, 30))
    evidence = {"state": "restart", "text": "Play",
        "button_coordinates_normalized": [.5, .61],
        "button_regions_normalized": [{"label": "play",
            "bbox": [.4125, .54, .5875, .68]}]}
    encoded = BytesIO()
    source.save(encoded, format="PNG")

    recognized = feature.StartRestart._ppocr_recognition(evidence,
        "source-observation", encoded.getvalue(), current, "next-observation", .8)

    assert recognized is None


def test_strategic_recovery_click_must_match_current_visible_button(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition(
        "restart", "GAME OVER Play", button=(0.5, 0.5)))
    controller = feature.StartRestart()

    decision = controller.observe(_frame(), elapsed_s=0.0, observation_id="obs-1",
        allow_mouse=True, strategic_recovery_action={"click_coordinates": [0.1, 0.1]})

    assert decision.action is not None
    assert decision.action.get("mouse_position") == [0.5, 0.5]
    assert decision.reason == "grounded lifecycle recovery"


def test_fresh_strategic_recovery_click_must_match_visible_button(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition(
        "restart", "GAME OVER Play", button=(0.5, 0.5)))
    controller = feature.StartRestart()

    decision = controller.observe(_frame(), elapsed_s=0.0, observation_id="fresh-frame",
        allow_mouse=True, strategic_recovery_action={
            "click_coordinates": [0.1, 0.1], "source_observation_id": "fresh-frame"})

    assert decision.action is not None
    assert decision.action["mouse_position"] == [0.5, 0.5]
    assert decision.reason == "grounded lifecycle recovery"


def test_fresh_strategic_click_can_add_new_candidate_inside_current_visual_button(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition("restart", "GAME OVER",
        button_regions_normalized=(("continue", (.65, .35, .9, .65)),)))
    controller = feature.StartRestart()

    decision = controller.observe(_frame(), elapsed_s=1.0, observation_id="recovery-obs",
        allow_mouse=True, strategic_recovery_action={
            "click_coordinates": [.8, .5], "source_observation_id": "recovery-obs"})

    assert decision.reason == "strategic recovery recommendation"
    assert decision.action["mouse_position"] == [.775, .5]
    assert decision.action["buttons"] == ["left"]


def test_failed_strategic_recovery_coordinate_yields_to_untried_visible_target():
    failed = {"keys": [], "buttons": ["left"], "mouse_position": [.8, .5],
        "wheel": 0, "duration_ms": 50}
    candidates = [failed, {**failed, "mouse_position": [.3, .5]}]

    result = feature.StartRestart._ground_strategic_recovery_action(
        {"click_coordinates": [.8, .5]}, candidates, allow_mouse=True,
        button_regions=(("continue", (.65, .35, .9, .65)),),
        unsuccessful_actions=[failed])

    assert result is None


def test_strategic_recovery_cannot_reopen_an_exhausted_mouse_candidate_on_same_screen():
    failed = {"keys": [], "buttons": ["left"], "mouse_position": [.5, .5],
        "wheel": 0, "duration_ms": 50}
    result = feature.StartRestart._ground_strategic_recovery_action(
        {"click_coordinates": [.5, .5]}, [failed], allow_mouse=True,
        button_regions=(("retry", (.4, .4, .6, .6)),),
        unsuccessful_actions=[failed])
    assert result is None


def test_strategic_click_inside_visual_target_dispatches_at_button_center():
    result = feature.StartRestart._ground_strategic_recovery_action(
        {"click_coordinates": [.78, .61]}, [], allow_mouse=True,
        button_regions=(("play", (.60, .50, .90, .75)),))
    assert result is not None
    assert result["mouse_position"] == [.75, .625]


def test_failed_recovery_click_reassesses_and_uses_relocalized_button(monkeypatch):
    rows = iter((feature.LifecycleRecognition("start", "PLAY", button=(0.5, 0.5)),
        feature.LifecycleRecognition("start", "PLAY", button=(0.72, 0.55))))
    monkeypatch.setattr(feature.StartRestart, "_ppocr_recognition",
        staticmethod(lambda *_args: next(rows)))
    controller = feature.StartRestart()
    first = controller.observe(_frame((1, 1, 1)), elapsed_s=0.0,
        observation_id="start-1", allow_mouse=True)

    second = controller.observe(_frame((40, 10, 10)), elapsed_s=0.2,
        observation_id="start-2", allow_mouse=True,
        previous_execution_status="failed",
        previous_execution_attempt_id=first.attempt_id)

    assert first.action["mouse_position"] == [0.5, 0.5]
    assert second.action is not None
    assert second.action["mouse_position"] == [0.72, 0.55]
    assert second.attempt_id != first.attempt_id


def test_strategic_mouse_recommendation_is_classified_when_mouse_is_allowed(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition("restart", "GAME OVER Play",
        button=(0.4, 0.6)))
    controller = feature.StartRestart()
    original_ground = feature.StartRestart._ground_strategic_recovery_action
    mouse_permissions = []
    def ground(action, candidates, *, allow_mouse=False, **kwargs):
        mouse_permissions.append(allow_mouse)
        return original_ground(action, candidates, allow_mouse=allow_mouse, **kwargs)
    monkeypatch.setattr(feature.StartRestart, "_ground_strategic_recovery_action",
        staticmethod(ground))
    first = controller.observe(_frame(), elapsed_s=0.0, observation_id="mouse-rec-1",
        allow_mouse=True)
    controller.observe(_frame(), elapsed_s=.2, observation_id="mouse-rec-2",
        allow_mouse=True, previous_execution_status="failed",
        previous_execution_attempt_id=first.attempt_id)
    decision = controller.observe(_frame(), elapsed_s=.4, observation_id="mouse-rec-3",
        allow_mouse=True, strategic_recovery_action={"click_coordinates": [0.4, 0.6]})
    assert mouse_permissions and all(mouse_permissions)


def test_strategic_mouse_recommendation_is_rejected_when_mouse_is_not_allowed(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition("restart", "GAME OVER Play",
        button=(0.4, 0.6)))
    controller = feature.StartRestart()
    decision = controller.observe(_frame(), elapsed_s=0.0, observation_id="mouse-denied",
        allow_mouse=False, strategic_recovery_action={"click_coordinates": [0.4, 0.6]})
    assert decision.action is None or decision.action.get("mouse_position") is None


def test_same_screen_strategic_action_cannot_reopen_exhausted_candidate_pool(monkeypatch):
    _recognition(monkeypatch, feature.LifecycleRecognition(
        "restart", "GAME OVER Press Space to restart", restart_key="Space"))
    controller = feature.StartRestart()
    first = controller.observe(_frame(), elapsed_s=0.0, observation_id="obs-1",
        allowed_keys=("Space",), allow_mouse=False)
    exhausted = controller.observe(_frame(), elapsed_s=.2, observation_id="obs-2",
        allowed_keys=("Space",), allow_mouse=False,
        previous_execution_status="failed", previous_execution_attempt_id=first.attempt_id)

    assert exhausted.reason == "recovery candidates exhausted"
    assert controller.needs_strategic_assistance
    recommended = controller.observe(_frame(), elapsed_s=.4, observation_id="obs-3",
        allowed_keys=("Space",), allow_mouse=False,
        strategic_recovery_action={"key": "Space", "source_observation_id": "obs-3"})

    assert recommended.action is None
    assert recommended.reason == "recovery candidates exhausted"
    assert not recommended.owns_input


def test_ocr_lifecycle_phrase_allows_one_inserted_short_noise_token():
    from agents._gcastarter.start_restart import _classify_lifecycle

    text = "Battery: 0 / 50 MI8SION H SUcCESs Press 2 tD rastar"
    lifecycle = _classify_lifecycle(text, [], (1280, 720))

    assert lifecycle.state == "restart"
