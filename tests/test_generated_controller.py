import asyncio
import json
import shutil
import subprocess
import time
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

from PIL import Image
import pytest

from harnesses.actions import ActionContract
from harnesses.base import HarnessContext, HarnessObservation
from harnesses.generated_controller import (
    DECISION_BUDGET_S, ControllerSourceError, IsolatedControllerRuntime,
    serialize_observation, validate_controller_source,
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


def test_controller_source_requires_lifecycle_and_allowlisted_imports():
    validate_controller_source(SOURCE)
    validate_controller_source(SOURCE.replace("from vision import open_png", "import PIL"))
    with pytest.raises(ControllerSourceError, match="imports are not allowlisted"):
        validate_controller_source(SOURCE.replace("from vision import open_png", "import socket"))
    with pytest.raises(ControllerSourceError, match="must define"):
        validate_controller_source("class Controller:\n    def process(self, observation): return {}\n")
    with pytest.raises(ControllerSourceError, match="forbidden capability"):
        validate_controller_source(SOURCE.replace("self.calls += 1", "eval('1 + 1')"))


def test_generated_controller_tap_alias_lowers_to_executor_action():
    runtime = IsolatedControllerRuntime(SOURCE)
    result = runtime._validate_output({"actions": [{"action": "tap", "key": "Space"}]},
                                      _observation(Path("missing.png")))
    assert result.actions == ({"action": "press_key", "key": "Space", "duration": 0.05},)


def test_v6_response_contract_rejects_unknown_candidate_ids_and_validates_source():
    from harnesses.hybrid import validate_v6_response
    condition = {"scene_id": None, "screenshot_similarity_max_distance": None,
        "visual_state": "any", "held_keys": None,
        "remaining_time_min_s": None, "remaining_time_max_s": None}
    response = {
        "action": "wait", "mode": "controller", "scene_interpretation": "playfield",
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
            "conditions": condition},
    }
    assert validate_v6_response(response, candidate_ids=set())["mode"] == "controller"


def test_v6_controller_conditions_apply_safe_defaults():
    from harnesses.hybrid import validate_v6_response
    condition = {"visual_state": "any"}
    response = {
        "action": "wait", "mode": "cpu", "scene_interpretation": "title",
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
            "conditions": condition},
    }
    result = validate_v6_response(response, candidate_ids=set())
    assert result["controller"]["conditions"]["held_keys"] is None
    assert result["controller"]["conditions"]["scene_id"] is None
    response["guidance"]["preferred_actions"] = ["missing"]
    with pytest.raises(ValueError, match="originating request"):
        validate_v6_response(response, candidate_ids=set())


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


@pytest.mark.skipif(not shutil.which("docker"), reason="Docker is not installed")
def test_docker_controller_smoke_persists_state_and_adapts_to_new_screenshot(tmp_path):
    async def run():
        dark, bright = tmp_path / "dark.png", tmp_path / "bright.png"
        Image.new("RGB", (24, 24), (0, 0, 0)).save(dark)
        Image.new("RGB", (24, 24), (255, 255, 255)).save(bright)
        runtime = IsolatedControllerRuntime(SOURCE, decision_budget_s=DECISION_BUDGET_S)
        smoke = await runtime.start(_context(), _observation(dark))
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
                "conditions": condition},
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
        first_action = await harness.decide(first)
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
