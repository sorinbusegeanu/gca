import cv2
import numpy as np

from agents._gcav4.perception import Detector
from agents._gcav4.behaviour import combine_scores


def test_detector_preserves_multiple_same_colour_tracks():
    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(frame, (50, 50), 8, (0, 255, 0), -1)
    cv2.circle(frame, (200, 100), 8, (0, 255, 0), -1)
    detector = Detector()
    first = detector.detect(frame, ("green", None, None))
    second = detector.detect(frame, ("green", None, None))
    assert len(first) == 2
    assert {item.id for item in first} == {item.id for item in second}


def test_ucb_and_guidance_both_influence_selection():
    assert combine_scores({"a": 2, "b": 1}, {"a": 0, "b": 1}, 0.5) == "a"
    assert combine_scores({"a": 2, "b": 1}, {"a": 0, "b": 1}, 1.5) == "b"
    assert combine_scores({"a": 2, "b": 1}, {"a": 1, "b": 1}, 1.5) == "a"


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
                                                        "size": "small"}},
                     {"behaviour": "avoid", "target": {"colour": "red", "shape": None,
                                                      "size": "small"}}],
        "shoot": False, "gameplay_plan": "Collect nearby objects.", "strategic_findings": "",
        "score": None, "objective_indicators": [], "indicator_values": [], "gameplay_failures": [],
    }


def _frame(player=(150, 100), *, collection=True):
    frame = np.zeros((200, 300, 3), np.uint8)
    cv2.circle(frame, player, 7, (0, 255, 255), -1)
    cv2.circle(frame, (124, 100), 7, (0, 0, 255), -1)
    if collection:
        cv2.circle(frame, (175, 100), 7, (0, 133, 255), -1)
    return cv2.imencode(".png", frame)[1].tobytes()


def _step(key):
    return {"keys": [key], "mouse_buttons": [], "mouse_position": None,
            "duration_ms": 100, "wheel": 0}


def test_v8_validates_contract_and_explicit_controls():
    import pytest

    from agents._gcav4.prompt_v8 import validate

    strategy = _strategy()
    allowed = {"ArrowRight", "ArrowUp", "ArrowLeft"}
    assert validate(strategy, allowed, set()) == strategy
    strategy["controls"]["attack"]["key"] = "Unsupported"
    with pytest.raises(ValueError, match="unsupported attack key"):
        validate(strategy, allowed, set())


def test_visual_guidance_increases_clearance_and_persists_after_target_disappears():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy())
    cpu.observe(_frame(), 1.0)
    targets = cpu.targets()
    assert {kind for kind, _, _ in targets} == {"collect", "avoid"}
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
        "disappeared_near_player", "distance_improved"}
    assert not cpu.settling
    assert len(cpu.strategy["guidance"]) == 2


def test_motion_evidence_corrects_ambiguous_player_colour():
    from agents._gcav4.behaviour import BehaviourController

    cpu = BehaviourController()
    cpu.install(_strategy(colour="cyan"))
    cpu.observe(_frame(), 1.0)
    cpu.observe(_frame((160, 100)), 1.1, previous_step=_step("ArrowRight"),
                physical="completed")
    cpu.observe(_frame((160, 90)), 1.2, previous_step=_step("ArrowUp"),
                physical="completed")
    assert cpu.localization_source == "action_correlated"
    assert cpu.player.point == (160, 90)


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
    assert label == "V4.0.1-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.0") == "V4.0.0-GCA-Starter"
    assert resolve_registered_version("gcastarter", "V4.0.1") == label
    profile = _version_execution_profile(label)
    policy = _default_harness_factory({"agent_kind": "gcastarter",
                                      "gcastarter_architecture": profile["starter_architecture"],
                                      "gcav4_backend": "cpu"})
    assert isinstance(policy, GcaV4Policy)
    assert policy.cpu_only
    assert policy.strategic_prompt_variant == "v8"
    assert policy.explorer.__class__.__module__ == "agents._gcav4.cpu"


def test_capability_health_requires_observed_v4_success():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"], "gcastarter_architecture": "target_v4"}
    request = {"event_type": "model.request.created", "payload": {"request_type": "strategic_v8"}}
    response = {"event_type": "gca_v4.strategy", "payload": {"state": "completed", "guidance_count": 2}}
    guided = {"event_type": "gca_v4.behaviour", "payload": {
        "state": "guided", "player_located": True, "target_located": True}}
    outcome = {"event_type": "gca_v4.behaviour", "payload": {
        "state": "outcome", "guided_behaviours": ["collect"],
        "outcomes": [{"behaviour": "collect", "outcome": "distance_improved"}]}}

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


def test_active_policy_keeps_deciding_during_delayed_v8_reply():
    import asyncio
    from types import SimpleNamespace

    from agents._gcav4.agent import GcaV4Policy
    from harnesses.base import HarnessObservation

    async def exercise():
        ready = asyncio.Event()
        calls = []

        async def infer(**request):
            calls.append(request["prompt"])
            await ready.wait()
            return {"parsed": _strategy(), "usage": {}}, 0.2

        async def activate(*args, **kwargs):
            pass

        policy = GcaV4Policy({"gcav4_backend": "gamescaling"})
        policy.client = SimpleNamespace(run_structured=infer, invalidate_pending=lambda: None,
                                        activate=activate)
        controls = SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
                                   allow_clicks=False)
        player = SimpleNamespace(controls=controls,
            context=SimpleNamespace(control_notes="Use the arrow keys to move."))
        await policy.activate(SimpleNamespace(game=SimpleNamespace(player=player,
            game_name="Prompt Test", game_rules="Collect objects.")))
        policy._strategic_interval_s = 0.1

        def observation(step):
            return HarnessObservation(step, 1 + step / 4, image_bytes=_frame(),
                observation_id=f"test:{step}", public_info={"width": 300, "height": 200, "fps": 20})

        try:
            first = await policy.decide(observation(0))
            assert first.decision.plan.actions
            await asyncio.sleep(0)
            assert calls and policy.strategy.inflight is not None
            assert "Game: Prompt Test" in calls[0]
            assert "Controls:" in calls[0] and "allowed_keys" in calls[0]
            assert "Behavioural guidance:" in calls[0]
            assert "Shooting:" in calls[0]
            assert "Objective indicators:" in calls[0]
            assert "Gameplay feedback:" in calls[0] and "Memory:" in calls[0]
            second = await policy.decide(observation(1))
            assert second.decision.plan.actions and not policy.strategy.inflight.done()
            ready.set()
            await policy.strategy.inflight
            await policy.decide(observation(2))
            await asyncio.sleep(0)
            assert len(calls) == 2
            assert '"enabled":false' in calls[1]
            assert "Current measurements:\nnull\n[]" in calls[1]
            assert policy.behaviour.strategy["guidance"] == _strategy()["guidance"]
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
