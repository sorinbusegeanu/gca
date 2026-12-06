import asyncio
import json
import shutil
import subprocess
import sys
import time
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

from PIL import Image
import pytest

from harnesses.actions import ActionContract
from harnesses.actions import ActionContractError, validate_competition_actions
from harnesses.base import HarnessContext, HarnessObservation, ObservationFrame
from harnesses.generated_controller import (
    DECISION_BUDGET_S, ControllerSourceError, IsolatedControllerRuntime,
    controller_validation_sequence, dry_run_controller,
    effective_decision_budget_s, serialize_observation, validate_controller_source,
)


SOURCE = '''
from vision import open_png

class Controller:
    def initialize(self, context):
        self.calls = 0

    def process(self, observation):
        self.calls += 1
        image = open_png(observation["screenshot_png_b64"])
        red = image.resize((1, 1)).getpixel((0, 0))[0]
        key = "a" if red < 128 else "d"
        return {"actions": [{"action": "press_key", "key": key}],
                "progress": min(1.0, self.calls / 10), "confidence": 0.9}

    def terminate(self, reason):
        self.termination_reason = reason
'''


def _context():
    game = SimpleNamespace(
        game_rules="Move left and right.", width=24, height=24,
        player=SimpleNamespace(
            controls=SimpleNamespace(allowed_keys={"a", "d"}, lifecycle_keys=set(), allow_clicks=False),
            context=SimpleNamespace(role_description="You control a player.",
                                    control_notes="A and D move."),
        ),
    )
    return HarnessContext("episode-1", game, None, ActionContract(), seed=67)


def _observation(path: Path, *, step=0, episode="episode-1"):
    return HarnessObservation(step, step * 0.2, screenshot_path=path,
        episode_id=episode, observation_id=f"{episode}:{step}",
        captured_at_monotonic_s=time.monotonic(), remaining_s=10 - step * 0.2,
        public_info={"width": 24, "height": 24})


def _v6_response(*, mode="cpu", decision="continue"):
    condition = {"scene_id": None, "screenshot_similarity_max_distance": None,
        "visual_state": "any", "held_keys": None,
        "remaining_time_min_s": None, "remaining_time_max_s": None}
    return {
        "action": "wait", "mode": mode, "controller_decision": decision,
        "scene_interpretation": "scene", "objective": "goal", "sub_objective": "step",
        "progress_evidence": "visible change", "mechanics": [], "landmarks": [],
        "action_assessment": "no action", "confidence": 0.5, "provenance": "screenshot",
        "reason": "continue", "guidance": {"preferred_actions": [], "ineffective_actions": [],
            "recommended_trial_duration_s": None},
        "program": {"source": "", "scene_dependent": False, "applicability": "",
            "max_age_s": 0, "conditions": dict(condition)},
        "controller": {"source": "", "objective": "", "mechanics": [],
            "visual_detection": "", "action_selection": "", "applicability": "",
            "expected_progress": [], "termination_conditions": [], "handoff_conditions": [],
            "max_age_s": 0, "max_lifetime_s": 1, "scene_dependent": False,
            "conditions": dict(condition), "ongoing_conditions": dict(condition)},
    }


def test_controller_source_requires_lifecycle_and_allowlisted_imports():
    validate_controller_source(SOURCE)
    validate_controller_source(SOURCE.replace("from vision import open_png", "import PIL"))
    with pytest.raises(ControllerSourceError, match="imports are not allowlisted"):
        validate_controller_source(SOURCE.replace("from vision import open_png", "import socket"))
    with pytest.raises(ControllerSourceError, match="must define"):
        validate_controller_source("class Controller:\n    def process(self, observation): return {}\n")
    with pytest.raises(ControllerSourceError, match="forbidden capability"):
        validate_controller_source(SOURCE.replace("self.calls += 1", "eval('1 + 1')"))


def test_controller_validation_sequence_is_bounded_ordered_and_agent_only(tmp_path):
    first, second, current = [tmp_path / f"frame-{n}.png" for n in range(3)]
    for index, path in enumerate((first, second, current)):
        Image.new("RGB", (24, 24), (index * 20, 0, 0)).save(path)
    now = time.monotonic()
    observation = replace(_observation(current, step=3), captured_at_monotonic_s=now,
        recent_observations=(ObservationFrame(.2, first, now - .4, 1),
                             ObservationFrame(.4, second, now - .2, 2)))
    sequence = controller_validation_sequence(observation, max_frames=3)
    assert [item.observation_id for item in sequence] == ["episode-1:1", "episode-1:2", "episode-1:3"]
    assert [item.screenshot_path for item in sequence] == [first, second, current]
    assert all(item.action_outcome is None and item.held_state == {"keys": [], "buttons": []}
               for item in sequence[:-1])
    assert all(not item.recent_observations and item.frame_history == () for item in sequence)


def test_controller_dry_run_replays_state_transitions_without_dispatching(tmp_path):
    from harnesses.generated_controller import GeneratedControllerResult

    class FakeRuntime:
        def __init__(self): self.started = None; self.observations = []; self.state = 0
        async def start(self, _context, initial): self.started = initial.observation_id
        async def decide(self, observation):
            self.state += 1
            self.observations.append(observation.observation_id)
            return GeneratedControllerResult(actions=({"action": "press_key", "key": str(self.state)},),
                                             decision_latency_s=.01)

    async def run():
        paths = []
        frames = []
        now = time.monotonic()
        for index in range(3):
            path = tmp_path / f"dry-{index}.png"
            Image.new("RGB", (24, 24), (index, 0, 0)).save(path)
            paths.append(path)
            if index < 2:
                frames.append(ObservationFrame(index * .2, path,
                    now - .4 + index * .2, index))
        current = replace(_observation(paths[-1], step=2), captured_at_monotonic_s=now,
            recent_observations=tuple(frames))
        sequence = controller_validation_sequence(current)
        runtime = FakeRuntime()
        results = await dry_run_controller(runtime, _context(), sequence)
        assert runtime.started == "episode-1:0"
        assert runtime.observations == ["episode-1:1", "episode-1:2"]
        assert len(results) == 2 and results[-1].actions[0]["key"] == "2"
    asyncio.run(run())


def test_worker_routes_controller_debug_prints_to_stderr(tmp_path):
    source = '''
class Controller:
    def initialize(self, context):
        print("init-debug")
    def process(self, observation):
        print("step-debug")
        return {"actions": []}
    def terminate(self, reason):
        print("end-debug")
'''
    messages = "\n".join(json.dumps(item) for item in (
        {"op": "initialize", "source": source, "context": {}, "observation": {}},
        {"op": "observe", "observation": {}},
        {"op": "terminate", "reason": "test"},
    )) + "\n"
    worker = Path(__file__).parents[1] / "harnesses" / "generated_controller_worker.py"
    result = subprocess.run([sys.executable, str(worker)], input=messages, text=True,
                            capture_output=True, check=True, timeout=5)
    lines = [json.loads(line) for line in result.stdout.splitlines()]
    assert [line.get("ok") for line in lines] == [True, True, True]
    assert "init-debug" in result.stderr and "step-debug" in result.stderr


def test_generated_controller_tap_alias_lowers_to_executor_action():
    runtime = IsolatedControllerRuntime(SOURCE)
    result = runtime._validate_output({"actions": [{"action": "tap", "key": "Space"}]},
                                      _observation(Path("missing.png")))
    assert result.actions == ({"action": "press_key", "key": "Space", "duration": 0.05},)


def test_competition_action_validation_checks_nested_keys_permissions_and_finite_bounds():
    validate_competition_actions([{"action": "key_chunk", "steps": [
        {"keys": ["a", "d"], "duration": 0.2}, {"keys": [], "duration": 0.0}],
        "release_after": False}], allowed_keys={"a", "d"}, viewport=(24, 24))
    for bad in (
        [{"action": "key_chunk", "steps": [{"keys": ["x"], "duration": 0.2}]}],
        [{"action": "mouse_move", "x": float("nan"), "y": 1}],
        [{"action": "click", "x": 24, "y": 1}],
        [{"action": "set_keys", "keys": list("asdfghjkl")}],
        [{"action": "press_key", "key": "a", "duration": 11}],
        [{"action": "click", "x": 2, "y": 2}],
        [{"action": "mouse_move", "x": 2, "y": 2}],
    ):
        with pytest.raises(ActionContractError):
            validate_competition_actions(bad, allowed_keys={"a", "d"},
                allow_clicks=False, viewport=(24, 24), max_simultaneous_keys=8)


def test_generated_controller_budget_is_bounded_by_next_execution_boundary():
    assert effective_decision_budget_s(10.0, 0.150, 10.200) == pytest.approx(0.150)
    assert effective_decision_budget_s(10.175, 0.150, 10.200) == pytest.approx(0.025)
    assert effective_decision_budget_s(10.201, 0.150, 10.200) == 0.0


def test_coordinate_macro_freshness_compares_target_regions_only(tmp_path):
    from harnesses.hybrid import HybridHarness
    from harnesses.macros import compile_action_program
    from harnesses.runtime import StrategicProposal, StrategicRequest

    source = tmp_path / "source.png"
    outside = tmp_path / "outside.png"
    target = tmp_path / "target.png"
    disappeared = tmp_path / "disappeared.png"
    displaced = tmp_path / "displaced.png"
    replaced = tmp_path / "replaced.png"
    base = Image.new("RGB", (100, 100), "black")
    base.paste("white", (20, 20, 40, 40))
    base.save(source)
    changed_outside = base.copy()
    changed_outside.paste("white", (70, 70, 90, 90))
    changed_outside.save(outside)
    changed_target = base.copy()
    changed_target.paste("white", (5, 5, 55, 55))
    changed_target.save(target)
    Image.new("RGB", (100, 100), "black").save(disappeared)
    moved_target = Image.new("RGB", (100, 100), "black")
    moved_target.paste("white", (60, 20, 80, 40))
    moved_target.save(displaced)
    replaced_target = base.copy()
    replaced_target.paste("red", (20, 20, 40, 40))
    replaced_target.save(replaced)
    request = StrategicRequest("r", "ep", "ep:0", 1.0, 10.0, "click",
                               source_scene_hash="same", source_scene_id="scene",
                               source_screenshot_path=str(source))
    proposal = StrategicProposal(request, ActionContract().normalize([]), 1.0,
        action_program=compile_action_program("click 30 30", allow_mouse=True,
            width=100, height=100),
        applicability_conditions={"screenshot_similarity_max_distance": 0.5})
    assert HybridHarness._coordinate_region_distance(
        proposal, _observation(outside, episode="ep")) == 0.0
    assert HybridHarness._coordinate_region_distance(
        proposal, _observation(target, episode="ep")) > 0.5
    from harnesses.macros import COORDINATE_REGION_MAX_DISTANCE
    assert COORDINATE_REGION_MAX_DISTANCE == 0.02
    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    harness.scene_id = "scene"
    harness.explorer.assessor.last_features = SimpleNamespace(perceptual_hash="same")
    harness.temporal_memory.hash_distance = lambda _old, _new: 0.0
    assert "coordinate_region_changed" in harness._applicability_failures(
        proposal, _observation(target, episode="ep"))
    for changed in (disappeared, displaced, replaced):
        assert HybridHarness._coordinate_region_distance(
            proposal, _observation(changed, episode="ep")) > COORDINATE_REGION_MAX_DISTANCE
        assert "coordinate_region_changed" in harness._applicability_failures(
            proposal, _observation(changed, episode="ep"))
    assert "coordinate_region_changed" not in harness._applicability_failures(
        proposal, _observation(source, episode="ep"))
    two_target_program = compile_action_program(
        "click 30 30; click 70 70", allow_mouse=True, width=100, height=100)
    two_target_proposal = StrategicProposal(request, ActionContract().normalize([]), 1.0,
        action_program=two_target_program,
        applicability_conditions={"scene_id": "scene",
            "screenshot_similarity_max_distance": 0.5})
    second_target_changed = base.copy()
    second_target_changed.paste("white", (60, 60, 80, 80))
    latest = tmp_path / "second-target-changed.png"
    second_target_changed.save(latest)
    current = _observation(latest, episode="ep")
    assert harness._coordinate_region_distance(
        two_target_proposal, current, actions=[two_target_program.actions[0]]) == 0.0
    assert harness._coordinate_region_distance(
        two_target_proposal, current, actions=[two_target_program.actions[1]]) > COORDINATE_REGION_MAX_DISTANCE
    assert "coordinate_region_changed" not in harness._applicability_failures(
        two_target_proposal, current, during_execution=True,
        actions=[two_target_program.actions[0]])
    assert "coordinate_region_changed" in harness._applicability_failures(
        two_target_proposal, current, during_execution=True,
        actions=[two_target_program.actions[1]])


def test_coordinate_region_distance_detects_tiny_target_changes(tmp_path):
    from harnesses.hybrid import HybridHarness
    from harnesses.macros import COORDINATE_REGION_MAX_DISTANCE, compile_action_program
    from harnesses.runtime import StrategicProposal, StrategicRequest

    source = tmp_path / "tiny-source.png"
    unchanged = tmp_path / "tiny-unchanged.png"
    disappeared = tmp_path / "tiny-disappeared.png"
    moved = tmp_path / "tiny-moved.png"
    replaced = tmp_path / "tiny-replaced.png"
    baseline = Image.new("RGB", (100, 100), "black")
    target = baseline.copy()
    target.paste("white", (30, 30, 33, 33))
    target.save(source)
    target.save(unchanged)
    baseline.save(disappeared)
    moved_target = baseline.copy()
    moved_target.paste("white", (37, 30, 40, 33))
    moved_target.save(moved)
    replaced_target = baseline.copy()
    replaced_target.paste("red", (30, 30, 33, 33))
    replaced_target.save(replaced)
    proposal = StrategicProposal(
        StrategicRequest("r-tiny", "ep", "ep:0", 1.0, 10.0, "click",
                         source_screenshot_path=str(source)),
        ActionContract().normalize([]), 1.0,
        action_program=compile_action_program("click 31 31", width=100, height=100),
    )
    assert HybridHarness._coordinate_region_distance(
        proposal, _observation(unchanged, episode="ep")) == 0.0
    for changed in (disappeared, moved, replaced):
        distance = HybridHarness._coordinate_region_distance(
            proposal, _observation(changed, episode="ep"))
        assert distance is not None and distance > COORDINATE_REGION_MAX_DISTANCE


def test_bug21_ongoing_coordinate_check_only_revalidates_pending_target(tmp_path):
    from harnesses.hybrid import HybridHarness
    from harnesses.macros import COORDINATE_REGION_MAX_DISTANCE, compile_action_program
    from harnesses.runtime import StrategicProposal, StrategicRequest

    source = tmp_path / "pending-source.png"
    current_path = tmp_path / "pending-current.png"
    baseline = Image.new("RGB", (100, 100), "black")
    baseline.paste("white", (20, 20, 40, 40))
    baseline.paste("white", (70, 70, 90, 90))
    baseline.save(source)
    after_first_command = baseline.copy()
    after_first_command.paste("black", (20, 20, 40, 40))
    after_first_command.save(current_path)
    program = compile_action_program("click 30 30; click 80 80", width=100, height=100)
    proposal = StrategicProposal(
        StrategicRequest("ongoing", "ep", "ep:0", 1, 10, "two targets",
            source_scene_id="old-scene", source_screenshot_path=str(source)),
        ActionContract().normalize([]), 1, action_program=program,
        applicability_conditions={"scene_id": "old-scene",
            "screenshot_similarity_max_distance": COORDINATE_REGION_MAX_DISTANCE})
    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    harness.scene_id = "scene-after-first-click"
    observation = _observation(current_path, episode="ep")

    # Broad monitoring ignores prior-target changes/scene motion; the next target
    # remains actionable, while its own immediate pre-dispatch check is required.
    assert harness._applicability_failures(proposal, observation,
        during_execution=True) == []
    assert harness._applicability_failures(proposal, observation, during_execution=True,
        actions=[program.actions[1]]) == []
    assert "coordinate_region_changed" in harness._applicability_failures(
        proposal, observation, during_execution=True, actions=[program.actions[0]])


def test_empty_generated_response_preserves_inputs_and_explicit_release_is_validated():
    runtime = IsolatedControllerRuntime(SOURCE)
    empty = runtime._validate_output({}, _observation(Path("missing.png")))
    assert empty.actions == () and not empty.release_inputs
    release = runtime._validate_output({"release_inputs": True}, _observation(Path("missing.png")))
    assert release.release_inputs
    with pytest.raises(ValueError, match="release_inputs"):
        runtime._validate_output({"release_inputs": "yes"}, _observation(Path("missing.png")))


def test_cpu_visual_assessment_can_run_without_selecting_or_crediting_an_action(tmp_path):
    from harnesses.cpu import AdaptiveExplorer

    async def run():
        image = tmp_path / "frame.png"
        Image.new("RGB", (24, 24), "black").save(image)
        explorer = AdaptiveExplorer()
        await explorer.activate(_context())
        proposal = await explorer.decide(_observation(image), select_action=False)
        assert not proposal.decision.plan.actions
        assert proposal.candidate_id is None
        assert explorer._last_signal is not None
        assert explorer._pending is None
        await explorer.close()

    asyncio.run(run())


def test_v6_response_contract_rejects_unknown_candidate_ids_and_validates_source():
    from harnesses.hybrid import validate_v6_response
    condition = {"scene_id": None, "screenshot_similarity_max_distance": None,
        "visual_state": "any", "held_keys": None,
        "remaining_time_min_s": None, "remaining_time_max_s": None}
    response = {
        "action": "wait", "mode": "controller", "scene_interpretation": "playfield",
        "controller_decision": "replace",
        "objective": "move", "sub_objective": "find a path", "progress_evidence": "visible movement",
        "mechanics": ["left and right movement"], "landmarks": [],
        "action_assessment": "movement is visible", "confidence": 0.8,
        "provenance": "screenshot", "reason": "react to the scene",
        "guidance": {"preferred_actions": [], "ineffective_actions": [],
                     "recommended_trial_duration_s": 0.4},
        "program": {"source": "", "scene_dependent": True, "applicability": "", "max_age_s": 0,
                    "conditions": condition},
        "controller": {"source": SOURCE, "objective": "move", "mechanics": ["movement"],
            "visual_detection": "inspect the top-left pixel", "action_selection": "select direction by pixel",
            "applicability": "same level", "expected_progress": ["position changes"],
            "termination_conditions": ["level changes"], "handoff_conditions": ["stagnation"],
            "max_age_s": 30, "max_lifetime_s": 120, "scene_dependent": True,
            "conditions": condition, "ongoing_conditions": condition},
    }
    assert validate_v6_response(response, candidate_ids=set())["mode"] == "controller"


def test_v6_controller_conditions_apply_safe_defaults():
    from harnesses.hybrid import validate_v6_response
    condition = {"visual_state": "any"}
    response = {
        "action": "wait", "mode": "cpu", "scene_interpretation": "title",
        "controller_decision": "continue",
        "objective": "start", "sub_objective": "press a key", "progress_evidence": "title prompt",
        "mechanics": [], "landmarks": [], "action_assessment": "start screen",
        "confidence": 0.8, "provenance": "screenshot", "reason": "use CPU",
        "guidance": {"preferred_actions": [], "ineffective_actions": [],
                     "recommended_trial_duration_s": None},
        "program": {"source": "", "scene_dependent": False, "applicability": "",
                    "max_age_s": 0, "conditions": condition},
        "controller": {"source": "", "objective": "", "mechanics": [],
            "visual_detection": "", "action_selection": "", "applicability": "",
            "expected_progress": [], "termination_conditions": [], "handoff_conditions": [],
            "max_age_s": 0, "max_lifetime_s": 1, "scene_dependent": False,
            "conditions": condition, "ongoing_conditions": condition},
    }
    result = validate_v6_response(response, candidate_ids=set())
    assert result["controller"]["conditions"]["held_keys"] is None
    assert result["controller"]["conditions"]["scene_id"] is None
    response["guidance"]["preferred_actions"] = ["missing"]
    with pytest.raises(ValueError, match="originating request"):
        validate_v6_response(response, candidate_ids=set())


def test_v6_explicit_controller_decisions_are_validated():
    from harnesses.hybrid import validate_v6_response
    base = _v6_response(mode="cpu", decision="continue")
    assert validate_v6_response(base)["controller_decision"] == "continue"
    base["controller_decision"] = "replace"
    with pytest.raises(ValueError, match="controller mode"):
        validate_v6_response(base)


def test_failed_controller_replacement_preserves_current_owner(tmp_path):
    from harnesses.generated_controller import GeneratedControllerSpec
    from harnesses.hybrid import HybridHarness
    from harnesses.runtime import StrategicProposal, StrategicRequest

    class Runtime:
        def __init__(self, controller_id):
            self.controller_id = controller_id
            self._cleanup_task = None
            self.closed = False
            self.termination_reason = None
        async def close(self, reason):
            self.closed = True
            self.termination_reason = reason

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
        active = Runtime("generated:active")
        failed = Runtime("generated:failed")
        harness._active_generated_runtime = active
        request = StrategicRequest("r", "episode-1", "episode-1:0", 1.0, 10.0, "move")
        proposal = StrategicProposal(request, ActionContract().normalize([]), 1.0,
            proposal_id="p", generated_runtime=failed)
        error_task = asyncio.get_running_loop().create_future()
        error_task.set_exception(RuntimeError("mock initialize failure"))
        spec = GeneratedControllerSpec(SOURCE, "move", (), "same scene", (), (), ())
        harness._pending_controller_activation = (spec, failed, proposal, error_task)
        assert not await harness._finish_pending_activation(_observation(Path("missing.png")), "scene")
        assert harness._active_generated_runtime is active
        assert not active.closed
        assert failed.closed
        assert harness.metrics["controllers_rejected"] == 1

    asyncio.run(run())


def test_controller_termination_revokes_authority_before_async_cleanup():
    from harnesses.hybrid import HybridHarness

    class Runtime:
        controller_id = "generated:owner"
        _cleanup_task = None
        termination_reason = None
        terminated_at_monotonic_s = None
        async def close(self, reason):
            self.termination_reason = reason
            self.terminated_at_monotonic_s = time.monotonic()
            self._cleanup_task = asyncio.create_task(asyncio.sleep(0.05))

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
        runtime = Runtime()
        harness._active_generated_runtime = runtime
        harness._active_generated_started_s = time.monotonic() - 1
        started = time.monotonic()
        await harness._stop_generated_controller("handoff")
        assert time.monotonic() - started < 0.02
        assert harness._active_generated_runtime is None
        assert runtime._cleanup_task in harness._cleanup_tasks
        await harness._drain_runtime_cleanup()

    asyncio.run(run())


def test_observation_serializer_excludes_policy_and_evaluator_state(tmp_path):
    path = tmp_path / "public.png"
    Image.new("RGB", (8, 8), "black").save(path)
    observation = HarnessObservation(0, 0, screenshot_path=path,
        policy_state={"hidden": "must not cross"},
        previous_result={"evaluator_score": 999},
        episode_id="ep", observation_id="ep:0")
    payload = serialize_observation(observation)
    serialized = json.dumps(payload)
    assert "hidden" not in serialized and "evaluator_score" not in serialized


def test_controller_observation_uses_persistent_archive_when_scratch_is_missing(tmp_path):
    archive = tmp_path / "archive.png"
    Image.new("RGB", (16, 16), "black").save(archive)
    observation = replace(_observation(tmp_path / "deleted-scratch.png"),
                          screenshot_archive_path=archive)
    payload = serialize_observation(observation)
    assert payload["screenshot_png_b64"]
    assert payload["screenshot_png_b64"]
    assert "policy_state" not in payload


def test_controller_history_sends_only_new_frames(tmp_path):
    first, second = tmp_path / "first.png", tmp_path / "second.png"
    Image.new("RGB", (8, 8), "black").save(first)
    Image.new("RGB", (8, 8), "white").save(second)
    observation = replace(_observation(second), recent_observations=(
        ObservationFrame(0.2, first, frame_number=1),
        ObservationFrame(0.4, second, frame_number=2),
    ))
    payload = serialize_observation(observation, known_observation_ids={"episode-1:1"})
    assert [item["t"] for item in payload["recent_observations"]] == [0.4]


@pytest.mark.skipif(not shutil.which("docker"), reason="Docker is not installed")
def test_docker_controller_smoke_persists_state_and_adapts_to_new_screenshot(tmp_path):
    async def run():
        dark, bright = tmp_path / "dark.png", tmp_path / "bright.png"
        Image.new("RGB", (24, 24), (0, 0, 0)).save(dark)
        Image.new("RGB", (24, 24), (255, 255, 255)).save(bright)
        runtime = IsolatedControllerRuntime(SOURCE, decision_budget_s=DECISION_BUDGET_S)
        await runtime.start(_context(), _observation(dark))
        smoke = await runtime.decide(_observation(dark))
        assert smoke.actions[0]["key"] == "a"
        inspect = subprocess.run(["docker", "inspect", runtime.container_name],
            check=True, capture_output=True, text=True)
        docker_state = json.loads(inspect.stdout)[0]
        assert docker_state["HostConfig"]["Memory"] == 1024 * 1024 * 1024
        assert docker_state["HostConfig"]["NanoCpus"] == 2_000_000_000
        assert docker_state["HostConfig"]["NetworkMode"] == "none"
        assert docker_state["HostConfig"]["ReadonlyRootfs"] is True
        result = await runtime.decide(_observation(bright, step=1))
        assert result.actions[0]["key"] == "d"
        assert result.progress == 0.2
        assert result.decision_latency_s <= DECISION_BUDGET_S
        await runtime.close("test_complete")
        await runtime.wait_closed()
        assert runtime.process.returncode is not None
        assert runtime.termination_reason == "test_complete"
        ps = subprocess.run(["docker", "ps", "-aq", "--filter", f"name={runtime.container_name}"],
            check=True, capture_output=True, text=True)
        assert runtime.container_name not in ps.stdout

    asyncio.run(run())


@pytest.mark.skipif(not shutil.which("docker"), reason="Docker is not installed")
def test_controller_deadline_terminates_worker(tmp_path):
    source = SOURCE.replace(
        'self.calls += 1',
        'self.calls += 1\n        if observation["step_index"] > 0:\n            while True: pass',
    )

    async def run():
        image = tmp_path / "frame.png"
        Image.new("RGB", (16, 16), "black").save(image)
        runtime = IsolatedControllerRuntime(source, decision_budget_s=0.15)
        await runtime.start(_context(), _observation(image))
        with pytest.raises(TimeoutError):
            await runtime.decide(_observation(image, step=1))
        await runtime.wait_closed()
        assert runtime.process.returncode is not None
        assert runtime.termination_reason == "decision_deadline_exceeded"

    asyncio.run(run())


@pytest.mark.skipif(not shutil.which("docker"), reason="Docker is not installed")
def test_hybrid_activates_generated_controller_and_attributes_live_feedback(tmp_path):
    from harnesses.base import ActionOutcome, Decision
    from harnesses.hybrid import HybridHarness
    from harnesses.runtime import StrategicRequest
    from harnesses.cpu.visual import VisualFeatureExtractor

    source = SOURCE.replace('red = image.resize((1, 1)).getpixel((0, 0))[0]',
                            'red = image.getpixel((0, 0))[0]')

    async def run():
        dark, changed = tmp_path / "dark.png", tmp_path / "changed.png"
        Image.new("RGB", (24, 24), (0, 0, 0)).save(dark)
        frame = Image.new("RGB", (24, 24), (0, 0, 0))
        frame.putpixel((0, 0), (255, 255, 255))
        frame.save(changed)
        context = _context()
        harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
        await harness.activate(context)
        harness._schedule = lambda _observation: None
        first = _observation(dark)
        features = VisualFeatureExtractor().extract(dark)
        condition = {"scene_id": "episode-1:0", "screenshot_similarity_max_distance": 1.0,
            "visual_state": "any", "held_keys": None,
            "remaining_time_min_s": None, "remaining_time_max_s": None}
        ids = {item["id"] for item in harness.explorer.action_candidates()}
        response = {
            "action": "wait", "mode": "controller", "scene_interpretation": "reactive movement",
            "controller_decision": "replace",
            "objective": "navigate", "sub_objective": "keep moving", "progress_evidence": "visual change",
            "mechanics": ["movement"], "landmarks": [], "action_assessment": "react to pixels",
            "confidence": 0.8, "provenance": "current screenshot", "reason": "closed-loop movement",
            "guidance": {"preferred_actions": [], "ineffective_actions": [],
                         "recommended_trial_duration_s": None},
            "program": {"source": "", "scene_dependent": True,
                        "applicability": "same playfield", "max_age_s": 0,
                        "conditions": condition},
            "controller": {"source": source, "objective": "navigate", "mechanics": ["movement"],
                "visual_detection": "read top-left pixel", "action_selection": "choose a/d by pixel",
                "applicability": "within the current scene", "expected_progress": ["movement"],
                "termination_conditions": ["scene changes"], "handoff_conditions": ["stagnation"],
                "max_age_s": 30, "max_lifetime_s": 120, "scene_dependent": True,
                "conditions": condition, "ongoing_conditions": condition},
        }
        request = StrategicRequest("req-v6", "episode-1", "episode-1:0",
            first.captured_at_monotonic_s, first.captured_at_monotonic_s + 90,
            "navigate", source_scene_id="episode-1:0", source_scene_hash=features.perceptual_hash,
            candidate_ids=tuple(ids))
        async def model_step(_observation):
            return Decision(structured_response=response)
        harness.vlm.step = model_step
        harness.metrics["inference_events"].append({"request_id": request.request_id, "state": "scheduled"})
        proposal = await harness.propose(request, first)
        assert proposal.generated_runtime and proposal.generated_controller
        harness._task_request_id = request.request_id
        harness._task = asyncio.get_running_loop().create_future()
        harness._task.set_result(proposal)
        cpu_during_initialization = await harness.decide(first)
        assert cpu_during_initialization.controller_id == harness.controller_id
        pending_activation = harness._pending_controller_activation
        assert pending_activation is not None
        await pending_activation[3]
        from harnesses.macros import compile_action_program
        racing_macro = replace(proposal, response_mode="strategic", generated_runtime=None,
            generated_controller=None, controller_decision="continue",
            immediate_action={"action": "press_key", "key": "a", "duration": 0.05},
            action_program=compile_action_program(
                "wait 100", allowed_keys={"a"}, allow_mouse=False, width=24, height=24,
                scene_dependent=True), macro_id="macro-raced-activation")
        harness._task_request_id = "macro-race-request"
        harness._task = asyncio.get_running_loop().create_future()
        harness._task.set_result(racing_macro)
        activation = await harness.decide(first)
        assert activation.controller_id.startswith("generated:")
        assert activation.release_inputs is True
        assert activation.decision.plan.actions == []
        assert activation.macro_proposal is None
        assert harness.metrics["immediate_events"][-1]["reason"] == "suppressed_by_controller_activation"
        terminal = [event for event in harness.metrics["macro_events"]
                    if event.get("macro_id") == "macro-raced-activation" and event.get("state") == "rejected"]
        assert len(terminal) == 1 and terminal[0]["reason"] == "suppressed_by_controller_activation"
        clean_first = replace(first, held_state={"keys": [], "buttons": []})
        first_action = await harness.decide(clean_first)
        assert first_action.controller_id.startswith("generated:"), {
            "events": harness.metrics["controller_events"],
            "proposal_events": harness.metrics["proposal_events"],
            "rejections": harness.metrics.get("rejection_reasons"),
            "trace": harness.last_trace,
            "pending_task": harness._task,
        }
        assert first_action.candidate_id is None
        assert first_action.decision.plan.actions[0]["key"] == "a"
        runtime_id = first_action.controller_id
        outcome = ActionOutcome(
            input_events=({"event_id": "input-v6", "execution_id": "exec-v6", "event": "keydown"},),
            execution_events=({"execution_id": "exec-v6", "state": "running",
                "controller_id": runtime_id, "candidate_id": None, "held_keys": ["a"]},),
        )
        second = HarnessObservation(1, .2, screenshot_path=changed, episode_id="episode-1",
            observation_id="episode-1:1", captured_at_monotonic_s=time.monotonic(),
            remaining_s=9.8, public_info={"width": 24, "height": 24}, action_outcome=outcome)
        second_action = await harness.decide(second)
        assert second_action.controller_id == runtime_id
        assert second_action.decision.plan.actions[0]["key"] == "d"
        assert harness.temporal_memory._effects[-1].controller_id == runtime_id
        assert harness.temporal_memory._effects[-1].actual_input is True
        assert harness.metrics["controllers_activated"] == 1
        assert harness.metrics["controller_decisions"] == 2
        await harness.close()

    asyncio.run(run())


def test_controller_termination_directives_validate_episode_scene_deadline_and_target():
    from harnesses.generated_controller import GeneratedControllerSpec
    from harnesses.hybrid import HybridHarness
    from harnesses.runtime import StrategicProposal, StrategicRequest

    class Runtime:
        def __init__(self, controller_id):
            self.controller_id = controller_id
            self._closed = False
            self._cleanup_task = None
            self.terminated_at_monotonic_s = None
        async def close(self, reason):
            self._closed = True
            self.termination_reason = reason
            self.terminated_at_monotonic_s = time.monotonic()

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
        spec = GeneratedControllerSpec(SOURCE, "move", (), "active", (), (), ())
        active = Runtime("generated:current")
        harness._active_generated_runtime = active
        harness._active_generated_spec = spec
        harness._active_generated_started_s = time.monotonic()
        harness._active_generated_scene_id = "scene:1"
        harness._active_generated_proposal = None
        harness.scene_id = "scene:1"
        now = time.monotonic()

        def proposal(*, target_id="generated:current", target_version=spec.version,
                     episode="episode-1", scene="scene:1", deadline=None):
            if deadline is None:
                deadline = now + 90.0
            request = StrategicRequest("r", episode, "episode-1:0", now, deadline,
                "stop", source_scene_id=scene, target_controller_id=target_id,
                target_controller_version=target_version)
            return StrategicProposal(request, ActionContract().normalize([]), now,
                guidance_max_age_s=30, controller_decision="terminate")

        obs = _observation(Path("missing.png"))
        obs = replace(obs, captured_at_monotonic_s=now)
        for stale, expected in (
            (proposal(scene="scene:old"), "scene_mismatch"),
            (proposal(target_id="generated:previous"), "target_controller_id_mismatch"),
            (proposal(target_version="old-version"), "target_controller_version_mismatch"),
            (proposal(deadline=now - 1), "request_deadline_expired"),
            (proposal(episode="episode-old"), "episode_mismatch"),
        ):
            applied, reason = await harness._apply_controller_termination_directive(
                stale, obs, "scene:1")
            assert not applied and reason == expected
            assert harness._active_generated_runtime is active
        assert harness.metrics["controller_directives_rejected"] == 5
        assert {event["reason"] for event in harness.metrics["controller_events"]
                if event["state"] == "directive_rejected"} == {
            "scene_mismatch", "target_controller_id_mismatch",
            "target_controller_version_mismatch", "request_deadline_expired",
            "episode_mismatch"}

        fresh = proposal()
        applied, reason = await harness._apply_controller_termination_directive(
            fresh, obs, "scene:1")
        assert applied and reason is None
        assert harness._active_generated_runtime is None
        assert active.termination_reason == "model_requested_termination"

    asyncio.run(run())


def test_generated_controller_uses_one_absolute_deadline_after_serialization(monkeypatch):
    import harnesses.generated_controller as module
    from harnesses.generated_controller import GeneratedControllerResult

    class Clock:
        now = 100.0
        @classmethod
        def monotonic(cls):
            return cls.now

    async def run():
        runtime = IsolatedControllerRuntime(SOURCE, decision_budget_s=0.150)
        runtime.process = SimpleNamespace(returncode=None)
        runtime._closed = False
        runtime._sent_history_ids = set()
        timeouts = {}

        def serialize(_observation, **_kwargs):
            Clock.now += 0.030
            return {"screenshot_png_b64": ""}
        async def send(encoded):
            assert isinstance(encoded, bytes)
            timeouts["send_started"] = Clock.now
            Clock.now += 0.020
        async def read(*, timeout_s):
            timeouts["read"] = timeout_s
            Clock.now += 0.010
            return {"ok": True, "output": {}}
        def validate(_output, _observation):
            timeouts["validate_started"] = Clock.now
            Clock.now += 0.020
            return GeneratedControllerResult()

        monkeypatch.setattr(module, "time", Clock)
        monkeypatch.setattr(module, "serialize_observation", serialize)
        runtime._send_encoded = send
        runtime._read = read
        runtime._validate_output = validate
        result = await runtime.decide(_observation(Path("unused.png")),
                                      deadline_monotonic_s=100.120)
        assert result.decision_latency_s == pytest.approx(0.080)
        assert timeouts["read"] == pytest.approx(0.070)
        assert timeouts["validate_started"] == pytest.approx(100.060)

    asyncio.run(run())


def test_controller_assessment_reuse_selects_cpu_without_reassessing_or_double_counting(tmp_path):
    from harnesses.cpu.adaptive_explorer import AdaptiveExplorer

    async def run():
        frame = tmp_path / "frame.png"
        Image.new("RGB", (24, 24), "black").save(frame)
        explorer = AdaptiveExplorer()
        await explorer.activate(_context())
        assess_calls = 0
        original = explorer.assessor.assess
        async def counted(previous, current):
            nonlocal assess_calls
            assess_calls += 1
            return await original(previous, current)
        explorer.assessor.assess = counted
        observation = _observation(frame)
        assessed = await explorer.decide(observation, select_action=False)
        decision_index = explorer._decision_index
        assert assessed.candidate_id is None and not assessed.decision.plan.actions
        fallback = explorer.select_from_assessment(observation)
        assert fallback.candidate_id is not None and fallback.decision.plan.actions
        assert assess_calls == 1
        assert explorer._decision_index == decision_index
        await explorer.close()

    asyncio.run(run())


def test_controller_activation_and_ongoing_applicability_are_independent():
    from harnesses.hybrid import HybridHarness
    from harnesses.runtime import StrategicProposal, StrategicRequest

    harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
    harness.scene_id = "scene:1"
    harness.explorer.assessor.last_features = SimpleNamespace(
        perceptual_hash="new-frame", difference=0.5)
    harness.temporal_memory.hash_distance = lambda _old, _new: 0.9
    request = StrategicRequest("r", "episode-1", "episode-1:0", 1.0, 10.0,
                               "navigate", source_scene_id="scene:1")
    proposal = StrategicProposal(request, ActionContract().normalize([]), 1.0,
        context_fingerprint="old-frame", applicability_conditions={
            "activation": {"scene_id": "scene:1", "screenshot_similarity_max_distance": 0.2,
                "visual_state": "any", "held_keys": ["a"],
                "remaining_time_min_s": None, "remaining_time_max_s": None},
            "ongoing": {"scene_id": "scene:1", "screenshot_similarity_max_distance": 0.2,
                "visual_state": "any", "held_keys": None,
                "remaining_time_min_s": None, "remaining_time_max_s": None},
        })
    observation = replace(_observation(Path("unused.png")), held_state={"keys": ["d"]})
    assert set(harness._applicability_failures(proposal, observation, phase="activation")) == {
        "screenshot_similarity", "held_keys"}
    assert harness._applicability_failures(proposal, observation, phase="ongoing") == []


def test_suppressed_macro_has_exactly_one_terminal_event():
    from harnesses.hybrid import HybridHarness, reconcile_lifecycle_metrics
    from harnesses.runtime import StrategicProposal, StrategicRequest

    harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
    request = StrategicRequest("r", "episode-1", "episode-1:0", 1.0, 10.0, "move")
    proposal = StrategicProposal(request, ActionContract().normalize([]), 1.0,
        proposal_id="proposal-1", macro_id="macro-1")
    harness.metrics["macro_events"].append({"macro_id": "macro-1", "state": "generated"})
    assert harness._record_macro_terminal(proposal, state="rejected",
        reason="suppressed_by_active_controller")
    assert not harness._record_macro_terminal(proposal, state="rejected",
        reason="another_suppression")
    events = [item for item in harness.metrics["macro_events"]
              if item.get("macro_id") == "macro-1" and item.get("state") == "rejected"]
    assert len(events) == 1 and events[0]["reason"] == "suppressed_by_active_controller"
    reconciliation = reconcile_lifecycle_metrics(harness.metrics)
    assert reconciliation["macros"]["reconciled"]
    assert reconciliation["macro_terminal_event_counts"]["macro-1"] == 1


def test_runtime_cleanup_bounds_blocked_ipc_and_handles_already_exited_process():
    from harnesses.generated_controller import IsolatedControllerRuntime

    class Stream:
        def is_closing(self):
            return False
        def write(self, _data):
            return None
        async def readline(self):
            await asyncio.Event().wait()
        async def drain(self):
            await asyncio.Event().wait()

    class Process:
        def __init__(self, returncode=None):
            self.returncode = returncode
            self.stdin = Stream()
            self.stdout = Stream()
            self.terminated = False
            self.killed = False
        def terminate(self):
            self.terminated = True
            self.returncode = 0
        def kill(self):
            self.killed = True
            self.returncode = 0
        async def wait(self):
            return self.returncode

    async def run():
        runtime = IsolatedControllerRuntime(SOURCE)
        runtime.process = Process()
        runtime._closed = True
        runtime.termination_reason = "test"
        runtime.cleanup_errors = []
        runtime.cleanup_forced = False
        runtime._stderr_task = None
        started = time.monotonic()
        await runtime._cleanup()
        assert time.monotonic() - started < 1.0
        assert runtime.process.terminated
        assert any(item.startswith("graceful_termination:") for item in runtime.cleanup_errors)

        class ForceProcess(Process):
            def terminate(self):
                self.terminated = True
            def kill(self):
                self.killed = True
                self.returncode = -9
            async def wait(self):
                while self.returncode is None:
                    await asyncio.sleep(0.001)
                return self.returncode

        forced = IsolatedControllerRuntime(SOURCE)
        forced.process = ForceProcess()
        forced._closed = True
        forced.termination_reason = "force-test"
        forced.cleanup_errors = []
        forced.cleanup_forced = False
        forced._stderr_task = None
        await forced._cleanup()
        assert forced.process.terminated and forced.process.killed
        assert forced.cleanup_status == "forced_with_errors"

        exited = IsolatedControllerRuntime(SOURCE)
        exited.process = Process(returncode=0)
        exited._closed = True
        exited.termination_reason = "already-exited"
        exited.cleanup_errors = []
        exited.cleanup_forced = False
        exited._stderr_task = None
        await exited._cleanup()
        assert not exited.process.terminated and not exited.process.killed
        assert exited.cleanup_status == "completed"

    asyncio.run(run())


def test_expired_macro_terminal_updates_only_expiration_counter_once():
    from harnesses.hybrid import HybridHarness, reconcile_lifecycle_metrics
    from harnesses.macros import MACRO_TERMINAL_STATES
    from harnesses.runtime import StrategicProposal, StrategicRequest

    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    request = StrategicRequest("r-expired", "episode-1", "episode-1:0", 1.0, 10.0, "move")
    proposal = StrategicProposal(request, ActionContract().normalize([]), 1.0,
        proposal_id="proposal-expired", macro_id="macro-expired",
        staged_strategic_update={"persistent_knowledge": {"confidence": 0.7},
            "scene_state": {"objective": "reach the exit",
                "strategy": {"execution_mode": "macro", "controller_requested": False}}})
    harness._episode_id = "episode-1"
    harness._commit_strategic_update(proposal)
    harness.metrics["response_modes"]["macro"] = 1
    harness.metrics["response_mode_events"].append({
        "proposal_id": "proposal-expired", "requested_mode": "macro",
        "effective_mode": "macro"})
    harness.metrics["macro_events"].append({"macro_id": "macro-expired", "state": "generated"})
    assert {"horizon_exhausted", "validation_failed"} <= MACRO_TERMINAL_STATES
    assert harness._record_macro_terminal(proposal, state="expired", reason="stale")
    assert not harness._record_macro_terminal(proposal, state="expired", reason="duplicate")
    assert harness.metrics["macros_expired"] == 1
    assert harness.metrics["macros_rejected"] == 0
    assert harness.strategic_state["scene_state"]["objective"] == "reach the exit"
    assert harness.strategic_state["scene_state"]["strategy"]["execution_mode"] == "cpu"
    assert harness.metrics["response_modes"]["macro"] == 0
    assert harness.metrics["response_modes"]["cpu"] == 1
    result = reconcile_lifecycle_metrics(harness.metrics)
    assert result["macros"]["reconciled"]
    assert result["macro_terminals_match_counters"]


def test_controller_replacement_provenance_and_pending_activation_preservation():
    from harnesses.generated_controller import GeneratedControllerSpec
    from harnesses.hybrid import HybridHarness
    from harnesses.runtime import StrategicProposal, StrategicRequest

    class Runtime:
        def __init__(self, controller_id):
            self.controller_id = controller_id
            self._closed = False
            self._cleanup_task = None
            self.initialized = False
            self.closed = False
        async def initialize(self, _observation):
            self.initialized = True
        async def close(self, _reason):
            self.closed = True
            self._closed = True

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
        active = Runtime("generated:active")
        active_spec = GeneratedControllerSpec(SOURCE, "move", (), "same scene", (), (), ())
        harness._active_generated_runtime = active
        harness._active_generated_spec = active_spec
        pending_runtime = Runtime("generated:pending")
        pending_task = asyncio.create_task(asyncio.Event().wait())
        pending_proposal = SimpleNamespace(proposal_id="pending")
        harness._pending_controller_activation = (
            active_spec, pending_runtime, pending_proposal, pending_task)
        candidate = Runtime("generated:candidate")
        candidate_spec = GeneratedControllerSpec(
            SOURCE.replace("red < 128", "red >= 128"), "move", (), "same scene", (), (), ())
        now = time.monotonic()
        wrong_target = StrategicRequest("r", "episode-1", "episode-1:0", now,
            now + 30, "replace", source_scene_id="scene",
            target_controller_id="generated:old",
            target_controller_version=active_spec.version)
        proposal = StrategicProposal(
            request=wrong_target, plan=ActionContract().normalize([]),
            created_at_monotonic_s=now, guidance_max_age_s=30,
            response_mode="controller", generated_controller=candidate_spec,
            generated_runtime=candidate, controller_decision="replace")
        reason = await harness._queue_controller_replacement(
            proposal, _observation(Path("unused.png")), "scene")
        assert reason == "target_controller_id_mismatch"
        assert harness._pending_controller_activation[3] is pending_task
        assert not pending_task.cancelled()
        assert not pending_runtime.closed and not candidate.initialized
        pending_task.cancel()
        await asyncio.gather(pending_task, return_exceptions=True)

        # A request created without an active controller can replace only while
        # the episode still has no active controller.
        harness._active_generated_runtime = None
        harness._active_generated_spec = None
        no_target = replace(wrong_target, request_id="r-none", target_controller_id=None,
                            target_controller_version=None)
        proposal = replace(proposal, request=no_target, generated_runtime=candidate)
        assert await harness._queue_controller_replacement(
            proposal, _observation(Path("unused.png")), "scene") is None
        task = harness._pending_controller_activation[3]
        await task
        assert candidate.initialized
        await harness._discard_pending_activation("test_cleanup")

    asyncio.run(run())


def test_controller_observation_is_serialized_once_and_sent_as_validated_bytes(monkeypatch):
    import harnesses.generated_controller as generated

    class Stdin:
        def __init__(self):
            self.messages = []
        def write(self, value):
            self.messages.append(value)
        async def drain(self):
            return None

    async def run():
        runtime = IsolatedControllerRuntime(SOURCE)
        stdin = Stdin()
        runtime.process = SimpleNamespace(stdin=stdin, returncode=None)
        calls = []
        monkeypatch.setattr(generated, "serialize_observation",
                            lambda *_args, **_kwargs: calls.append("serialized") or {"frame": 1})
        async def read(*, timeout_s):
            assert timeout_s > 0
            return {"ok": True, "output": {"actions": []}}
        runtime._read = read
        result = await runtime.decide(_observation(Path("unused.png")))
        assert result.actions == ()
        assert calls == ["serialized"]
        assert len(stdin.messages) == 1
        assert json.loads(stdin.messages[0]) == {
            "op": "observe", "observation": {"frame": 1}}

    asyncio.run(run())


@pytest.mark.parametrize("failure", ["deadline", "revoked"])
def test_controller_final_decision_authority_check(monkeypatch, failure):
    import harnesses.generated_controller as generated

    class Stdin:
        def write(self, _value):
            return None
        async def drain(self):
            return None

    async def run():
        runtime = IsolatedControllerRuntime(SOURCE)
        runtime.process = SimpleNamespace(stdin=Stdin(), returncode=None)
        async def read(*, timeout_s):
            return {"ok": True, "output": {"actions": []}}
        runtime._read = read
        close_reasons = []
        async def close(reason):
            close_reasons.append(reason)
            runtime._closed = True
            runtime._decision_generation += 1
        runtime.close = close
        original_validate = runtime._validate_output
        clock = [100.0]
        async def no_timeout(awaitable, timeout):
            assert timeout > 0
            return await awaitable
        monkeypatch.setattr(generated.asyncio, "wait_for", no_timeout)
        monkeypatch.setattr(generated.time, "monotonic", lambda: clock[0])
        def validate(*args):
            value = original_validate(*args)
            if failure == "deadline":
                clock[0] = 100.2
            else:
                runtime._decision_generation += 1
            return value
        runtime._validate_output = validate
        with pytest.raises((TimeoutError, RuntimeError)):
            await runtime.decide(_observation(Path("unused.png")))
        assert close_reasons == (["decision_deadline_exceeded_after_validation"]
                                 if failure == "deadline" else [])

    asyncio.run(run())


@pytest.mark.parametrize(("returncode", "stderr", "expected"), [
    (0, b"", "completed"),
    (1, b"Error: No such container: gca-controller-test", "completed"),
    (1, b"permission denied", "failed"),
])
def test_container_cleanup_verifies_removal_result(monkeypatch, returncode, stderr, expected):
    import harnesses.generated_controller as generated

    class DockerCommand:
        def __init__(self, args):
            self.args = args
            self.returncode = 1 if args[1] == "inspect" and expected == "completed" else returncode
        async def communicate(self):
            if self.args[1] == "inspect":
                detail = b"Error: No such container: gca-controller-test" if expected == "completed" else b"cannot connect to Docker daemon"
                return b"", detail
            return (b"gca-controller-test\n" if returncode == 0 else b"", stderr)

    async def run():
        async def start(*args, **kwargs):
            assert kwargs["stdout"] == asyncio.subprocess.PIPE
            assert kwargs["stderr"] == asyncio.subprocess.PIPE
            return DockerCommand(args)
        monkeypatch.setattr(generated.asyncio, "create_subprocess_exec", start)
        runtime = IsolatedControllerRuntime(SOURCE)
        runtime.container_name = "gca-controller-test"
        runtime.cleanup_errors = []
        runtime.cleanup_forced = False
        runtime._stderr_task = None
        await runtime._cleanup()
        assert runtime.cleanup_status == expected
        assert bool(runtime.cleanup_errors) == (expected == "failed")
        assert runtime.container_absence_verified is (True if expected == "completed" else None)
        assert runtime.docker_rm_client_returncodes

    asyncio.run(run())


def test_container_cleanup_retries_when_rm_client_exits_but_container_remains(monkeypatch):
    import harnesses.generated_controller as generated
    calls = {"rm": 0, "inspect": 0}
    class DockerCommand:
        def __init__(self, args):
            self.args = args
            self.returncode = 0 if args[1] == "rm" else (0 if calls["inspect"] == 0 else 1)
        async def communicate(self):
            if self.args[1] == "inspect":
                calls["inspect"] += 1
                return (b"{}", b"") if calls["inspect"] == 1 else (b"", b"No such container")
            calls["rm"] += 1
            return b"name\n", b""
    async def run():
        async def start(*args, **_kwargs):
            return DockerCommand(args)
        monkeypatch.setattr(generated.asyncio, "create_subprocess_exec", start)
        runtime = IsolatedControllerRuntime(SOURCE)
        runtime.container_name = "gca-controller-test"
        runtime.cleanup_errors = []
        runtime.cleanup_forced = False
        runtime._stderr_task = None
        await runtime._cleanup()
        assert calls == {"rm": 2, "inspect": 3}
        assert runtime.cleanup_status == "forced"
        assert not runtime.cleanup_errors
        assert runtime.container_absence_verified is True
        assert runtime.docker_rm_client_returncodes == [0, 0]
    asyncio.run(run())


@pytest.mark.parametrize("termination", ["lifetime", "failure", "handoff", "context", "directive"])
def test_controller_termination_selects_cpu_fallback_in_same_observation(termination, tmp_path):
    from harnesses.generated_controller import GeneratedControllerResult, GeneratedControllerSpec
    from harnesses.hybrid import HybridHarness
    from harnesses.runtime import StrategicProposal, StrategicRequest

    class Runtime:
        controller_id = "generated:current"
        _closed = False
        _context = None
        _cleanup_task = None
        termination_reason = None
        terminated_at_monotonic_s = None
        async def decide(self, observation, **_kwargs):
            if termination == "failure":
                raise RuntimeError("controlled worker failure")
            if termination == "handoff":
                return GeneratedControllerResult(handoff_reason="stagnation")
            return GeneratedControllerResult()
        async def close(self, reason):
            self._closed = True
            self.termination_reason = reason
            self.terminated_at_monotonic_s = time.monotonic()

    async def run():
        image = tmp_path / f"{termination}.png"
        Image.new("RGB", (24, 24), "black").save(image)
        context = _context()
        harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
        await harness.explorer.activate(context)
        harness._harness_context = context
        harness._game = context.game
        harness._episode_id = "episode-1"
        harness._schedule = lambda _observation: None
        active = Runtime()
        spec = GeneratedControllerSpec(SOURCE, "move", (), "active", (), (), ())
        from harnesses.base import ActionOutcome
        candidate_id = harness.explorer.action_candidates()[0]["id"]
        harness.explorer._pending = (candidate_id, "test-context", 0.0)
        harness._active_generated_runtime = active
        harness._active_generated_spec = spec
        harness._active_generated_started_s = time.monotonic() - (
            130 if termination == "lifetime" else 0)
        harness._active_generated_scene_id = "episode-1:0"
        request = StrategicRequest("r", "episode-1", "episode-1:0",
            time.monotonic(), time.monotonic() + 90, "stop",
            source_scene_id="episode-1:0", target_controller_id=active.controller_id,
            target_controller_version=spec.version)
        directive = StrategicProposal(request, ActionContract().normalize([]),
            time.monotonic(), guidance_max_age_s=30, controller_decision="terminate")
        if termination == "directive":
            harness._collect_completed = lambda: directive
        elif termination == "context":
            harness._active_generated_proposal = StrategicProposal(
                request, ActionContract().normalize([]), time.monotonic(),
                applicability_conditions={"ongoing": {"scene_id": "different-scene"}})
        else:
            harness._active_generated_proposal = None
        assessments = 0
        original_assess = harness.explorer.assessor.assess
        async def count_assess(previous, current):
            nonlocal assessments
            assessments += 1
            return await original_assess(previous, current)
        harness.explorer.assessor.assess = count_assess
        temporal_observes = 0
        original_observe = harness.temporal_memory.observe
        def count_observe(*args, **kwargs):
            nonlocal temporal_observes
            temporal_observes += 1
            return original_observe(*args, **kwargs)
        harness.temporal_memory.observe = count_observe

        observation = replace(_observation(image), action_outcome=ActionOutcome(
            input_events=({"execution_id": "prior-exec"},),
            execution_events=({"execution_id": "prior-exec", "candidate_id": candidate_id,
                "controller_id": harness.explorer.controller_id, "state": "completed",
                "held_keys": ["a"]},)))
        proposal = await harness.decide(observation)
        assert proposal.decision.plan.actions, termination
        assert proposal.candidate_id is not None
        assert proposal.release_inputs
        assert harness._active_generated_runtime is None
        assert assessments == temporal_observes == 1
        assert harness.explorer._decision_index == 1
        assert max(values[1] for values in harness.explorer.stats.values()) == 1
        await harness.explorer.close()

    asyncio.run(run())


def test_macro_generated_during_controller_ownership_is_terminally_suppressed(tmp_path):
    from harnesses.generated_controller import GeneratedControllerResult, GeneratedControllerSpec
    from harnesses.hybrid import HybridHarness, reconcile_lifecycle_metrics
    from harnesses.macros import compile_action_program
    from harnesses.runtime import StrategicProposal, StrategicRequest

    class Runtime:
        controller_id = "generated:owner"
        _closed = False
        _context = None
        _cleanup_task = None
        async def decide(self, _observation, **_kwargs):
            return GeneratedControllerResult()
        async def close(self, reason):
            self._closed = True
            self.termination_reason = reason
            self.terminated_at_monotonic_s = time.monotonic()

    async def run():
        frame = tmp_path / "macro-suppression.png"
        Image.new("RGB", (24, 24), "black").save(frame)
        context = _context()
        harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
        await harness.explorer.activate(context)
        harness._harness_context = context
        harness._game = context.game
        harness._episode_id = "episode-1"
        harness._schedule = lambda _observation: None
        owner = Runtime()
        harness._active_generated_runtime = owner
        harness._active_generated_spec = GeneratedControllerSpec(SOURCE, "move", (), "active", (), (), ())
        harness._active_generated_started_s = time.monotonic()
        harness._active_generated_scene_id = "episode-1:0"
        observation = _observation(frame)
        now = time.monotonic()
        request = StrategicRequest("request", "episode-1", "episode-1:0", now,
            now + 30, "move", source_scene_id="episode-1:0")
        proposal = StrategicProposal(request, ActionContract().normalize([]), now,
            action_program=compile_action_program("tap a", allowed_keys={"a"}),
            response_mode="macro", proposal_id="proposal", macro_id="macro",
            controller_decision="continue")
        harness._collect_completed = lambda: proposal
        harness.metrics["macros_generated"] = 1
        harness.metrics["macro_events"].append({"macro_id": "macro", "state": "generated"})
        result = await harness.decide(observation)
        assert result.macro_proposal is None
        terminals = [event for event in harness.metrics["macro_events"]
                     if event.get("macro_id") == "macro" and event.get("state") in {
                         "completed", "interrupted", "execution_failed", "rejected", "expired",
                         "compilation_failed"}]
        assert terminals == [{"macro_id": "macro", "proposal_id": "proposal",
                              "state": "rejected", "reason": "suppressed_by_active_controller"}]
        assert reconcile_lifecycle_metrics(harness.metrics)["macros"]["reconciled"]
        await harness.explorer.close()

    asyncio.run(run())


def test_generated_controller_vision_api_exposes_bounded_follow_path_step():
    from harnesses.generated_controller_worker import _VisionAPI

    step = _VisionAPI.follow_path_step((0, 0), [(100, 0)],
        controls={"right": "d", "left": "a", "up": "w", "down": "s"},
        max_waypoints=10000)
    assert step["action"] == {"action": "press_key", "key": "d", "duration": .2}
    assert step["target"] == (100, 0)
    assert not step["complete"]
    done = _VisionAPI.follow_path_step((95, 0), [(100, 0)],
        controls={"right": "d", "left": "a", "up": "w", "down": "s"})
    assert done["complete"]
    assert _VisionAPI.rotational_steering((0, 0), (1, 0), (0, 10),
        accelerate="w", reverse="s", turn_left="a", turn_right="d") == ["w", "d"]
    plan = _VisionAPI.plan_spatial_action((0, 0), (0, 0), (20, 0), [],
        controls={"right": "d", "left": "a"},
        max_speed_px_s=100, acceleration_px_s2=200)
    assert plan["action"]["action"] in {"wait", "press_key"}
    assert "right" in plan["first_action_options"]
