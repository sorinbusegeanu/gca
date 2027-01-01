"""Regression coverage for the V4 action-centric policy path."""
from agents._gcav4.cpu import V4UCBExplorer


def test_strategy_bindings_preserve_declared_gameplay_pool():
    cpu = V4UCBExplorer()
    keys = {"ArrowLeft", "j", "Space", "x"}
    cpu.reset_game({"controls": "Move left with j"}, allowed_keys=keys,
        allow_mouse=True, mouse_buttons={"left", "right"}, discrete_movement=True)
    cpu.install_control_bindings({"movement": [{"key": "ArrowLeft", "direction": "left"}],
        "motion": "continuous"}, keys, {"left", "right"})
    assert set(cpu.brief["keys"]) == keys
    assert cpu.brief["movement_bindings"] == [{"key": "j", "direction": "left"}]
    assert cpu.brief["mouse_buttons"] == ["left", "right"]
    assert cpu._discrete_movement
    assert all(len(arm[1]) == 1 for arm in cpu.arms if arm[0] == "keys")


def test_v9_validates_partial_policy_controls_and_wait_stage():
    import pytest

    from agents._gcav4.prompt_v9 import validate

    response = {"measurements": {}, "gameplay_policy": "Fire after waiting",
        "controls": {"movement": [], "actions": [{"name": "fire", "key": "x", "mouse_button": None}]},
        "behaviour_sequence": [{"id": "pause", "behaviour": "wait", "duration_ms": 250},
            {"id": "fire", "behaviour": "action", "action_name": "fire"}]}
    accepted = validate(response, {"x"})
    assert accepted["gameplay_policy"] == response["gameplay_policy"]
    assert accepted["behaviour_sequence"][0]["target"] is None
    with pytest.raises(ValueError, match="unsupported"):
        validate(response, {"y"})


def test_cpu_executes_policy_wait_and_named_action_without_player():
    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.gameplay import GcaV4GameplayMixin, _merge_behaviour

    cpu = GcaV4GameplayMixin()
    cpu.behaviour = BehaviourController()
    cpu.explorer = V4UCBExplorer()
    cpu._game_info = {}
    cpu._viewport = (300, 200)
    cpu.behaviour.install({"player": {"mode": "unknown"}, "guidance": [],
        "controls": {"movement": [], "actions": [{"name": "fire", "key": "x", "mouse_button": None}]},
        "behaviour_sequence": [
            {"id": "wait", "behaviour": "wait", "duration_ms": 250, "max_attempts": 1},
            {"id": "fire", "behaviour": "action", "action_name": "fire", "max_attempts": 1}]})
    scores = {("keys", ("x",)): 1.0, ("idle",): 0.0}
    pause = cpu.behaviour_choice(scores)
    assert _merge_behaviour(None, pause["step"], cpu._viewport)["action"] == "wait"
    cpu.behaviour.dispatched(pause["step"], pause["kinds"], action_id="pause")
    cpu.behaviour.observe(b"", .25, previous_action_id="pause", physical="completed")
    fire = cpu.behaviour_choice(scores)
    assert fire["step"]["keys"] == ["x"]
    assert fire["kinds"] == ("action",)


def test_same_observation_reuses_unchanged_descriptor_detections(monkeypatch):
    from io import BytesIO
    from PIL import Image

    from agents._gcav4.behaviour import BehaviourController
    from agents._gcav4.perception import Detector
    from agents._gcav4.visuals import ObservationFrame

    buf = BytesIO()
    Image.new("RGB", (150, 100)).save(buf, format="PNG")
    raw = buf.getvalue()
    frame = ObservationFrame.decode(raw)
    seen = []
    original = Detector.detect

    def detect(self, image, descriptor, **kwargs):
        seen.append(descriptor)
        return original(self, image, descriptor, **kwargs)

    monkeypatch.setattr(Detector, "detect", detect)
    cpu = BehaviourController()

    def policy(colours):
        return {"player": {"mode": "unknown", "anchor": None}, "controls": {"movement": []},
            "guidance": [{"behaviour": "collect", "priority": 1.0,
                "target": {"colour": colour, "shape": None, "size": None}}
                for colour in colours]}

    cpu.install(policy(["red"]))
    cpu.observe(raw, 1, observation_id="frame", decoded_frame=frame)
    cpu.install(policy(["red", "green"]))
    cpu.observe(raw, 1, observation_id="frame", decoded_frame=frame, relocalization_pass=True)
    assert seen == [("red", None, None), ("green", None, None)]


def test_native_wait_and_key_dispatch_share_the_runtime_observation(monkeypatch):
    import asyncio
    from io import BytesIO
    from types import SimpleNamespace

    from PIL import Image

    from agents._gcav4.agent import GcaV4Policy
    from agents._gcav4.prompt_v9 import validate
    from agents._gcav4.start_restart import StartRestartDecision
    from agents._gcav4.visuals import ObservationFrame

    decode = ObservationFrame.decode
    frames = []

    def count_decode(image):
        frame = decode(image)
        frames.append(frame)
        return frame

    monkeypatch.setattr(ObservationFrame, "decode", staticmethod(count_decode))

    async def exercise():
        controls = SimpleNamespace(allowed_keys={"x", "Space"}, allow_clicks=False,
            lifecycle_keys=("Enter",))
        player = SimpleNamespace(controls=controls)
        policy = GcaV4Policy({"gcav4_backend": "cpu"})
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player)))
        policy._tesseract_executable = None
        seen_rgb = []

        def lifecycle(_image, *, decoded_image, **_kwargs):
            seen_rgb.append(decoded_image)
            return StartRestartDecision("active", False)

        policy._start_restart.observe = lifecycle
        update = validate({"measurements": {}, "gameplay_policy": "Wait, then fire",
            "controls": {"actions": [{"name": "fire", "key": "x", "mouse_button": None}]},
            "behaviour_sequence": [{"id": "pause", "behaviour": "wait", "duration_ms": 250},
                {"id": "fire", "behaviour": "action", "action_name": "fire"}]},
            *policy.strategy_controls())
        policy.behaviour.install(policy.strategy._normalize_v9_response(policy, update))

        png = BytesIO()
        Image.new("RGB", (150, 100)).save(png, format="PNG")
        observation = SimpleNamespace(image_bytes=png.getvalue(), screenshot_path=None,
            t=1.0, observation_id="first", previous_result=None, public_info={})
        first = await policy._decide_native(observation)
        assert first.decision.plan.actions == [{"action": "wait", "duration": .25}]
        await policy._decide_native(observation)
        assert len(frames) == 1 and seen_rgb == [frames[0].rgb, frames[0].rgb]
        assert policy.behaviour._current_perception_context is None

        observation.t, observation.observation_id = 1.25, "second"
        observation.action_outcome = SimpleNamespace(program_status="completed")
        second = await policy._decide_native(observation)
        assert second.decision.plan.actions[0]["keys"] == ["x"]
        assert set(policy.explorer.brief["keys"]) == {"x", "Space"}

    asyncio.run(exercise())
