from __future__ import annotations

import asyncio
import time
from pathlib import Path
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parents[1]


def _fake_context():
    controls = SimpleNamespace(lifecycle_keys={"Enter"}, allow_clicks=False)
    return SimpleNamespace(game=SimpleNamespace(player=SimpleNamespace(controls=controls),
        width=320, height=200))


def test_agent_factory_selects_cpu_assisted_lumine_policy():
    from agents.gga_adapter import _default_harness_factory
    from agents.lumine2_cpu import Lumine2CPUPolicy

    policy = _default_harness_factory({"agent_kind": "lumine2-cpu"})

    assert isinstance(policy, Lumine2CPUPolicy)
    assert policy.controller_id == "lumine2-cpu"
    from gca.gga_benchmark import _version_execution_profile
    profile = _version_execution_profile("V10.2.72-lumine2-cpu")
    assert profile["agent"] == "lumine2-cpu"
    assert "lifecycle transition strings" in profile["profile_description"]
    force15 = _version_execution_profile("V10.2.74-lumine2-cpu-force15")
    assert force15["agent"] == "lumine2-cpu"
    assert "15 forced thinking steps" in force15["profile_description"]
    arbitration = _version_execution_profile("V10.2.75-lumine2-cpu-arbitration")
    assert arbitration["agent"] == "lumine2-cpu"
    assert "action candidates arbitrate" in arbitration["profile_description"]
    verified = _version_execution_profile("V10.2.76-lumine2-cpu-verified-recovery")
    assert verified["agent"] == "lumine2-cpu"
    assert "stagnation alone retains Lumine ownership" in verified["profile_description"]
    recovery = _version_execution_profile("V10.2.78-lumine2-cpu-recovery")
    assert recovery["agent"] == "lumine2-cpu"
    assert "prolonged inactivity" in recovery["profile_description"]
    from gca.gga_benchmark import latest_registered_version
    assert latest_registered_version("lumine2") == "V10.2.87-lumine2-shared-candidate-pool"
    assert latest_registered_version("lumine2-cpu") == "V10.2.87-lumine2-cpu-shared-candidate-pool"


def test_cpu_policy_emits_lifecycle_transition_string_without_crashing():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}
        trace_writer = None

    class FakeExplorer:
        async def decide(self, _observation, **_kwargs):
            return SimpleNamespace()

    class FakeLifecycle:
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="active", action=None, control_required=False,
                evidence=("active gameplay visible",), source_recognition=None,
                transition="title->active")

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(),
        lifecycle=FakeLifecycle())
    observation = SimpleNamespace(observation_id="ep:8", public_info={}, t=1.6)

    proposal = asyncio.run(policy._monitor(observation))

    assert proposal is None
    assert policy.controller_id == "lumine2-cpu"
    trace = policy.last_trace
    assert trace["lifecycle"]["state"] == "active"
    assert trace["execution_lifecycle_owner"] == "cpu-selection"


def test_lumine2_mode_starts_under_cpu_lifecycle_ownership():
    from agents.gga_adapter import _default_harness_factory
    from agents.lumine2_cpu import Lumine2CPUPolicy
    policy=_default_harness_factory({"agent_kind":"lumine2"})
    assert isinstance(policy,Lumine2CPUPolicy)
    assert policy.controller_id == "lumine2"
    assert policy.cpu_owner_active


def test_cpu_assisted_lumine_observation_keeps_raw_jpeg_and_cpu_visual_frame(tmp_path):
    from agents.gga_adapter import observation_to_harness
    from tools.gga_runtime import discover_official_gga_runtime
    from tests.test_lumine2 import _jpeg

    raw = _jpeg()
    source = SimpleNamespace(
        image=raw, elapsed_s=0.2, frame=4,
        info={"game_id": "blarglike", "width": 320, "height": 200,
            "fps": 20, "controls": "Arrow keys to move"},
        history=((0.1, raw),), frames=(), held={}, program_left_s=0,
        last_action={}, program=())

    observation = observation_to_harness(source,
        runtime=discover_official_gga_runtime(project_root=ROOT).activate(),
        episode_id="episode-1", screenshot_root=tmp_path / "screenshots",
        standalone_lumine=True, cpu_visual_monitoring=True)

    assert observation.image_bytes == raw
    assert observation.visual_frame is not None
    assert observation.screenshot_path.is_file()
    assert observation.frame_history == ()
    assert len(observation.recent_observations) == 1


def test_cpu_lifecycle_action_preempts_lumine_without_resetting_session():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        controller_id = "lumine2"
        def __init__(self): self.calls = 0; self.resets = 0
        async def activate(self, _context): pass
        async def finish_episode(self): self.resets += 1
        async def close(self): pass
        async def decide(self, _observation):
            self.calls += 1
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action": "lumine_chunk"}])))

    class FakeExplorer:
        controller_id = "cpu-adaptive-explorer-v2"
        async def activate(self, _context): pass
        async def finish_episode(self): pass
        async def close(self): pass
        async def decide(self, _observation, **_kwargs):
            return SimpleNamespace(controller_id=self.controller_id)

    class FakeLifecycle:
        state = "title"
        metrics = {}
        def reset(self): pass
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="title", action={"action": "press_key", "key": "Enter"},
                control_required=True, evidence=("visible start prompt",), confidence=.99,
                source_recognition={"state": "title", "source": "ocr"}, transition=None)

    lumine = FakeLumine()
    policy = Lumine2CPUPolicy(lumine=lumine, explorer=FakeExplorer(),
        lifecycle=FakeLifecycle())
    async def run():
        await policy.activate(_fake_context())
        return await policy.decide(SimpleNamespace(
            observation_id="episode:1", episode_id="episode", t=0.2,
            public_info={"game_id": "demo", "width": 320, "height": 200,
                "fps": 20, "controls": "Press Enter to begin"}))
    result = asyncio.run(run())

    assert result.controller_id == "lumine2-cpu-lifecycle"
    assert result.decision.plan.actions == [{"action": "press_key", "key": "Enter"}]
    assert result.release_inputs is True
    assert lumine.calls == 0
    assert lumine.resets == 0


def test_uncertain_lifecycle_retains_cpu_and_does_not_call_lumine():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Lumine:
        metrics={};trace_writer=None;calls=0
        async def decide(self,_obs):
            self.calls+=1
            return SimpleNamespace(controller_id="lumine2",decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"lumine_chunk"}])))
    class Explorer:
        async def decide(self,_obs,**_kwargs): return SimpleNamespace()
    class Lifecycle:
        def observe(self,*_args,**_kwargs): return SimpleNamespace(state="uncertain",
            action=None,control_required=False,evidence=("still resolving screen",),
            source_recognition=None,transition=None)
    lumine=Lumine()
    policy=Lumine2CPUPolicy(lumine=lumine,explorer=Explorer(),lifecycle=Lifecycle())
    obs=SimpleNamespace(observation_id="ep:0",episode_id="ep",t=.2,
        public_info={"controls":"Use arrow keys to move"},visual_frame=object())
    proposal=asyncio.run(policy.decide(obs))
    assert proposal.controller_id == "lumine2-cpu-lifecycle"
    assert policy.cpu_owner_active
    assert lumine.calls == 0


def test_nonactive_transition_restores_cpu_ownership_and_releases_inputs():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Fake:
        metrics={};trace_writer=None
        async def decide(self,_obs,**_kwargs): return SimpleNamespace()
    class Lifecycle:
        def observe(self,*_args,**_kwargs): return SimpleNamespace(state="overlay",
            action={"action":"press_key","key":"Escape"},control_required=True,
            evidence=("pause overlay",),source_recognition=None,transition="active->overlay")
    policy=Lumine2CPUPolicy(lumine=Fake(),explorer=Fake(),lifecycle=Lifecycle())
    policy._owner="lumine2"
    policy._cached_candidate=SimpleNamespace(candidate_id="stale")
    policy._cached_candidate_observation_id="ep:0"
    policy._cached_candidate_lifecycle_state="active"
    obs=SimpleNamespace(observation_id="ep:1",episode_id="ep",t=1,
        public_info={"controls":"Press Escape to resume"},visual_frame=object())
    proposal=asyncio.run(policy.decide(obs))
    assert proposal.controller_id == "lumine2-cpu-lifecycle"
    assert proposal.release_inputs is True
    assert policy.cpu_owner_active
    assert policy._candidate_for_observation(obs) is None


def test_cpu_assisted_lumine_returns_to_latest_observation_and_preserves_reasoning_session():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        controller_id = "lumine2"
        def __init__(self): self.observations = []; self.resets = 0
        async def activate(self, _context): pass
        async def finish_episode(self): self.resets += 1
        async def close(self): pass
        async def decide(self, observation):
            self.observations.append(observation.observation_id)
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action": "lumine_chunk"}])))

    class FakeExplorer:
        controller_id = "cpu-adaptive-explorer-v2"
        def __init__(self): self.signal = SimpleNamespace(stagnated=False, evidence=(), new_evidence=True)
        async def activate(self, _context): pass
        async def finish_episode(self): pass
        async def close(self): pass
        async def decide(self, _observation, **_kwargs):
            return SimpleNamespace(controller_id=self.controller_id)

    class FakeLifecycle:
        state = "unknown"
        metrics = {}
        def reset(self): pass
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="active", action=None, control_required=False,
                evidence=("current gameplay evidence",), confidence=.99,
                source_recognition={"state": "active", "source": "visual"}, transition=None)

    lumine, explorer = FakeLumine(), FakeExplorer()
    policy = Lumine2CPUPolicy(lumine=lumine, explorer=explorer, lifecycle=FakeLifecycle())
    first = SimpleNamespace(observation_id="episode:10", episode_id="episode", t=2.0,
        public_info={"game_id": "demo", "width": 320, "height": 200,
            "fps": 20, "controls": "Arrow keys"})
    async def run():
        await policy.activate(_fake_context())
        result = await policy.decide(first)
        await asyncio.sleep(0)
        await policy.finish_episode()
        return result
    result = asyncio.run(run())

    assert result.controller_id == "lumine2-cpu-idle"
    assert lumine.observations == ["episode:10"]
    assert lumine.resets == 1


def test_async_lumine_empty_response_keeps_continuous_cpu_candidate():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}
        trace_writer = None
        controller_id = "lumine2"
        async def activate(self, _context): pass
        async def decide(self, _obs):
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[]),
                provider_metadata={"lumine_valid_empty_action": True}))

    class FakeExplorer:
        controller_id = "cpu-adaptive-explorer-v2"
        _last_signal = SimpleNamespace(new_evidence=True, stagnated=False)
        assessor = SimpleNamespace(last_features=None)
        def __init__(self): self.selected = 0
        async def activate(self, _context): pass
        async def decide(self, _obs, **_kwargs): return SimpleNamespace()
        def select_from_assessment(self, _obs):
            self.selected += 1
            return SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(
                actions=[{"action": "press_key", "key": "Space"}])) , candidate_id="cpu-1")

    class FakeLifecycle:
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="active", action=None, control_required=False,
                evidence=(), source_recognition=None, transition=None)

    obs = SimpleNamespace(observation_id="ep:1", episode_id="ep", scene_id="scene", t=1,
        public_info={"game_id":"demo", "width":320, "height":200,
            "controls":"Hold Space to fire"}, visual_frame=object())
    explorer = FakeExplorer()
    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=explorer,
        lifecycle=FakeLifecycle())
    async def run():
        first = await policy.decide(obs)
        await asyncio.sleep(0)
        later = SimpleNamespace(**{**vars(obs), "observation_id":"ep:2", "t":1.2})
        return first, await policy.decide(later)
    first, result = asyncio.run(run())

    assert explorer.selected == 2
    assert first.controller_id == "lumine2-cpu-arbitration"
    assert result.controller_id == "lumine2-cpu-arbitration"
    assert result.decision.plan.actions == [{"action":"press_key", "key":"Space"}]
    assert result.decision.note == "continuous_cpu_proposal"


def test_fresh_async_lumine_proposal_can_win_later_arbitration():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None; controller_id = "lumine2"
        async def activate(self, _context): pass
        async def decide(self, _obs):
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[
                    {"keys":["A"], "buttons":[], "wheel":0, "x":160, "y":100}
                    for _ in range(6)]}])))
    class FakeExplorer:
        controller_id="cpu-adaptive-explorer-v2"
        _last_signal=SimpleNamespace(new_evidence=True, stagnated=False)
        assessor=SimpleNamespace(last_features=None)
        async def activate(self,_context): pass
        async def decide(self,_obs,**_kwargs): return SimpleNamespace()
        def select_from_assessment(self,_obs):
            return SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[{"action":"press_key","key":"A"}])))
        def score_external_candidate(self, candidate, _context):
            return {"candidate_id": "action:semantic:lumine-test", "final_score": 1.0,
                "eligible": True, "rejection_penalty": 0.0}
    class FakeLifecycle:
        def observe(self,*_args,**_kwargs): return SimpleNamespace(state="active",action=None,
            control_required=False,evidence=(),source_recognition=None,transition=None)
    obs=SimpleNamespace(observation_id="ep:2",episode_id="ep",scene_id="scene",t=1,
        public_info={"game_id":"demo","width":320,"height":200,"controls":"Press A to move"},
        visual_frame=object())
    policy=Lumine2CPUPolicy(lumine=FakeLumine(),explorer=FakeExplorer(),lifecycle=FakeLifecycle())
    async def run():
        first = await policy.decide(obs)
        await asyncio.sleep(0)
        later = SimpleNamespace(**{**vars(obs), "observation_id":"ep:3", "t":1.2})
        return first, await policy.decide(later)
    first, result = asyncio.run(run())
    assert first.controller_id == "lumine2-cpu-arbitration"
    assert first.decision.plan.actions == [{"action":"press_key","key":"A"}]
    assert result.controller_id == "lumine2"
    assert result.decision.plan.actions[0]["action"] == "lumine_chunk"


def test_losing_lumine_proposal_is_reconsidered_while_fresh_and_grounded():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Lumine:
        metrics={}; trace_writer=None
        async def decide(self, _obs):
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[
                    {"keys":["A"], "buttons":[], "wheel":0, "x":160, "y":100}
                    for _ in range(6)]}])))
    class Explorer:
        controller_id="cpu-adaptive-explorer-v2"
        _last_signal=SimpleNamespace(new_evidence=True, stagnated=False)
        _last_features=None
        assessor=SimpleNamespace(last_features=None)
        last_selection_scores=[{"candidate_id":"cpu", "final_score":.7, "eligible":True}]
        calls=0
        async def decide(self, _obs, **_kwargs): return SimpleNamespace()
        def select_from_assessment(self, _obs):
            return SimpleNamespace(candidate_id="cpu", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"press_key", "key":"A"}])))
        def score_external_candidate(self, _candidate, _context):
            self.calls += 1
            return {"candidate_id":"lum", "final_score":.2 if self.calls == 1 else 1.0,
                "eligible":True, "rejection_penalty":0.0}
        def _context_key(self, _features): return "context"
        def register_external_selection(self, *_args): pass
        def discard_pending_outcome(self): pass
    class Lifecycle:
        def observe(self, *_a, **_k): return SimpleNamespace(state="active", action=None,
            control_required=False, evidence=(), source_recognition=None, transition=None)
    observation=SimpleNamespace(observation_id="ep:1",episode_id="ep",scene_id="scene",t=.2,
        captured_at_monotonic_s=time.monotonic(),
        public_info={"controls":"Press A to move", "width":320, "height":200},
        visual_frame=object())
    explorer=Explorer()
    policy=Lumine2CPUPolicy(lumine=Lumine(),explorer=explorer,lifecycle=Lifecycle())
    policy._allowed_keys={"A"}
    async def run():
        first=await policy.decide(observation)
        await asyncio.sleep(0)
        second=await policy.decide(SimpleNamespace(**{**vars(observation),
            "observation_id":"ep:2", "t":.4}))
        third=await policy.decide(SimpleNamespace(**{**vars(observation),
            "observation_id":"ep:3", "t":.6}))
        return first,second,third
    first,second,third=asyncio.run(run())
    assert first.controller_id == "lumine2-cpu-arbitration"
    assert second.controller_id == "lumine2-cpu-arbitration"
    assert third.controller_id == "lumine2"
    assert third.candidate_id == "lum"
    assert [row["reason"] for row in policy.last_trace["arbitration_outcomes"]
        if row.get("proposal_id") == "ep:1"] == ["highest_comparable_score"]


def test_cpu_effectiveness_ranks_against_lumine_without_an_absolute_gate():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Lumine:
        metrics = {}; trace_writer = None; controller_id = "lumine2"
        async def decide(self, _obs):
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[
                    {"keys":["A"], "buttons":[], "wheel":0, "x":160, "y":100}
                    for _ in range(6)]}])))

    class Explorer:
        controller_id = "cpu-adaptive-explorer-v2"
        _last_signal = SimpleNamespace(new_evidence=True, stagnated=False)
        assessor = SimpleNamespace(last_features=None)
        last_selection_scores = [{"candidate_id":"cpu-a", "final_score":0.7,
            "objective_exploitation":0.4, "objective_trials":2,
            "causal_effect_preference":0.1,
            "eligible":True}]
        async def decide(self, _obs, **_kwargs): return SimpleNamespace()
        def select_from_assessment(self, _obs): return SimpleNamespace(candidate_id="cpu-a",
            decision=SimpleNamespace(plan=SimpleNamespace(actions=[{"action":"press_key", "key":"A"}])))
        def score_external_candidate(self, candidate, _context):
            return {"candidate_id": "action:semantic:lumine-test", "final_score": 0.2,
                "eligible": True, "rejection_penalty": 0.0}

    class Lifecycle:
        def observe(self, *_args, **_kwargs): return SimpleNamespace(state="active", action=None,
            control_required=False, evidence=(), source_recognition=None, transition=None)

    observation = SimpleNamespace(observation_id="ep:21", episode_id="ep", scene_id="scene",
        t=4.2, public_info={"controls":"Press A to move", "width":320, "height":200},
        visual_frame=object())
    policy = Lumine2CPUPolicy(lumine=Lumine(), explorer=Explorer(), lifecycle=Lifecycle())
    policy._allowed_keys = {"A"}

    async def run():
        await policy.decide(observation)
        await policy._lumine_task
        later = SimpleNamespace(**{**vars(observation), "observation_id":"ep:22", "t":4.4})
        return await policy.decide(later)

    selected = asyncio.run(run())
    assert selected.controller_id == "lumine2-cpu-arbitration"
    assert selected.decision.plan.actions == [{"action":"press_key", "key":"A"}]


def test_unattributed_cpu_preferences_do_not_count_as_productive_evidence():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    explorer = SimpleNamespace(last_selection_scores=[{"candidate_id":"cpu-a",
        "final_score":0.7, "objective_exploitation":0.4, "objective_trials":0,
        "causal_effect_preference":0.2, "eligible":True}])
    candidate = SimpleNamespace(candidate_id="cpu-a")
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=explorer, lifecycle=SimpleNamespace())
    score = policy._cpu_candidate_evidence(candidate)
    assert score == 0.7


def test_cpu_keeps_selecting_actions_while_lumine_inference_is_pending():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Lumine:
        metrics = {}; trace_writer = None
        def __init__(self):
            self.started = asyncio.Event()
            self.release = asyncio.Event()
            self.calls = 0
        async def decide(self, _observation):
            self.calls += 1
            self.started.set()
            await self.release.wait()
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[
                    {"keys":["A"], "buttons":[], "wheel":0, "x":160, "y":100}
                    for _ in range(6)]}])))

    class Explorer:
        _last_signal = SimpleNamespace(new_evidence=True, stagnated=False)
        assessor = SimpleNamespace(last_features=None)
        async def decide(self, _observation, **_kwargs): return SimpleNamespace()
        def select_from_assessment(self, observation):
            return SimpleNamespace(candidate_id=observation.observation_id,
                decision=SimpleNamespace(plan=SimpleNamespace(actions=[
                    {"action":"press_key", "key":"A"}])))
        def score_external_candidate(self, candidate, _context):
            return {"candidate_id": "action:semantic:lumine-test", "final_score": 1.0,
                "eligible": True, "rejection_penalty": 0.0}

    class Lifecycle:
        def observe(self, *_args, **_kwargs): return SimpleNamespace(state="active", action=None,
            control_required=False, evidence=(), source_recognition=None, transition=None)

    lumine = Lumine()
    policy = Lumine2CPUPolicy(lumine=lumine, explorer=Explorer(), lifecycle=Lifecycle())
    policy._allowed_keys = {"A"}
    def observation(index):
        return SimpleNamespace(observation_id=f"ep:{index}", episode_id="ep", scene_id="scene",
            t=index * .2, public_info={"controls":"Press A to move"}, visual_frame=object())

    async def run():
        first = await policy.decide(observation(1))
        await lumine.started.wait()
        second = await policy.decide(observation(2))
        lumine.release.set()
        await policy._lumine_task
        third = await policy.decide(observation(3))
        return first, second, third

    first, second, third = asyncio.run(run())
    expected = [{"action":"press_key", "key":"A"}]
    assert first.decision.plan.actions == expected
    assert second.decision.plan.actions == expected
    assert third.controller_id == "lumine2"


def test_pending_cpu_monitor_refreshes_trace_with_current_cpu_selection():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Lumine:
        metrics={}; trace_writer=None
        async def decide(self, _obs): return None
    class Explorer:
        _last_signal=SimpleNamespace(new_evidence=True, stagnated=False)
        assessor=SimpleNamespace(last_features=None)
        async def decide(self, _obs, **_kwargs): return SimpleNamespace()
        def select_from_assessment(self, _obs): return SimpleNamespace(candidate_id="cpu-now",
            decision=SimpleNamespace(plan=SimpleNamespace(actions=[{"action":"press_key","key":"A"}])))
    class Lifecycle:
        def observe(self, *_a, **_k): return SimpleNamespace(state="active",action=None,
            control_required=False,evidence=(),source_recognition=None,transition=None)
    policy=Lumine2CPUPolicy(lumine=Lumine(),explorer=Explorer(),lifecycle=Lifecycle())
    policy._allowed_keys={"A"}
    policy._last_selected_source="lumine2"
    policy._last_selected_action={"action":"lumine_chunk"}
    observation=SimpleNamespace(observation_id="ep:pending",episode_id="ep",scene_id="scene",t=.4,
        public_info={"controls":"Press A to move"},visual_frame=object())
    result=asyncio.run(policy.decide_cpu_while_lumine_pending(observation))
    assert result.controller_id == "lumine2-cpu-arbitration"
    trace=policy.last_trace
    assert trace["selected_execution_mode"] == "cpu"
    assert trace["selected_action"] == {"action":"press_key","key":"A"}
    assert trace["selected_candidate_id"] == "cpu-now"


def test_valid_empty_lumine_response_does_not_replace_productive_cpu_candidate():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Lumine:
        metrics = {}; trace_writer = None
        async def decide(self, _observation):
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[]),
                provider_metadata={"lumine_valid_empty_action": True}))

    class Explorer:
        _last_signal = SimpleNamespace(new_evidence=True, stagnated=False)
        assessor = SimpleNamespace(last_features=None)
        async def decide(self, _observation, **_kwargs): return SimpleNamespace()
        def select_from_assessment(self, observation):
            return SimpleNamespace(candidate_id=observation.observation_id,
                decision=SimpleNamespace(plan=SimpleNamespace(actions=[
                    {"action":"press_key", "key":"A"}])))

    class Lifecycle:
        def observe(self, *_args, **_kwargs): return SimpleNamespace(state="active", action=None,
            control_required=False, evidence=(), source_recognition=None, transition=None)

    observation = SimpleNamespace(observation_id="ep:11", episode_id="ep", scene_id="scene",
        t=2.2, public_info={"controls":"Press A to move"}, visual_frame=object())
    policy = Lumine2CPUPolicy(lumine=Lumine(), explorer=Explorer(), lifecycle=Lifecycle())
    policy._allowed_keys = {"A"}

    async def run():
        await policy.decide(observation)
        await policy._lumine_task
        next_observation = SimpleNamespace(**{**vars(observation), "observation_id":"ep:12", "t":2.4})
        return await policy.decide(next_observation)

    proposal = asyncio.run(run())
    assert proposal.controller_id == "lumine2-cpu-arbitration"
    assert proposal.decision.plan.actions == [{"action":"press_key", "key":"A"}]
    assert [item["reason"] for item in policy.last_trace["arbitration_outcomes"]] == ["empty_action"]


def test_delayed_lumine_actions_are_revalidated_against_current_controls_and_targets():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(), lifecycle=SimpleNamespace())
    policy._allowed_keys = {"A"}
    policy._allow_mouse = True
    obs = SimpleNamespace(observation_id="ep:9", episode_id="ep", public_info={
        "controls":"Press A to move; click visible targets to interact", "width":320, "height":200},
        visual_results={"targets":[{"visible":True, "observation_id":"ep:9",
            "episode_id":"ep", "track_id":"target-1", "x":40, "y":50, "radius":12}]})
    def proposal(step):
        return SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[{
            "action":"lumine_chunk", "steps":[dict(step) for _ in range(6)]}])))

    assert not policy._lumine_proposal_grounded(proposal({"keys":[],"buttons":[],"wheel":0}), obs)
    assert not policy._lumine_proposal_grounded(proposal({"keys":["Escape"],"buttons":[],"wheel":0}), obs)
    click = {"keys":[], "buttons":["left"], "wheel":0, "x":40, "y":50}
    assert policy._lumine_proposal_grounded(proposal(click), obs)
    click["x"] = 200
    assert not policy._lumine_proposal_grounded(proposal(click), obs)
    click["x"] = 40
    obs.observation_id = "ep:10"
    assert not policy._lumine_proposal_grounded(proposal(click), obs)
    obs.observation_id = "ep:9"
    obs.public_info["controls"] = "Middle mouse click a visible target to activate it"
    middle = {"keys":[], "buttons":["middle"], "wheel":0, "x":40, "y":50}
    assert policy._lumine_proposal_grounded(proposal(middle), obs)


def test_visual_stagnation_alone_does_not_take_cpu_ownership():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Lumine:
        metrics={}; trace_writer=None; controller_id="lumine2"
        async def decide(self,_obs): return SimpleNamespace(controller_id="lumine2",
            decision=SimpleNamespace(plan=SimpleNamespace(actions=[{"action":"wait","duration":.2}])))
    class Explorer:
        controller_id="cpu-adaptive-explorer-v2"
        _last_signal=SimpleNamespace(new_evidence=True,stagnated=True)
        assessor=SimpleNamespace(last_features=None)
        async def decide(self,_obs,**_kwargs): return SimpleNamespace()
        def select_from_assessment(self,_obs): return SimpleNamespace(decision=SimpleNamespace(
            plan=SimpleNamespace(actions=[{"action":"press_key","key":"ArrowDown"}])))
    class Lifecycle:
        def observe(self,*_a,**_k): return SimpleNamespace(state="active",action=None,
            control_required=False,evidence=(),source_recognition=None,transition=None)
    obs=SimpleNamespace(observation_id="ep:3",episode_id="ep",t=3,
            public_info={"game_id":"cavebots","controls":"ArrowDown to move; click blocks to dig"},
        action_outcome=None,visual_frame=object())
    policy=Lumine2CPUPolicy(lumine=Lumine(),explorer=Explorer(),lifecycle=Lifecycle())
    result=asyncio.run(policy.decide(obs))
    assert result.controller_id == "lumine2-cpu-arbitration"
    assert policy.cpu_owner_active is True


def test_cpu_recovery_candidate_requires_mechanical_grounding_and_current_visual_target():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Fake:
        metrics={}; trace_writer=None
    policy=Lumine2CPUPolicy(lumine=Fake(),explorer=Fake(),lifecycle=Fake())
    cavebots=SimpleNamespace(observation_id="ep:1", episode_id="ep", public_info={"controls":
        "Click blocks next to open ground to dig; arrow keys scroll."}, visual_frame=object(),
        visual_results={})
    policy._allowed_keys = {"ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"}
    policy._allow_mouse = True
    assert policy._candidate_grounded({"action":"press_key","key":"ArrowDown"},cavebots) is False
    click = {"action":"click","x":10,"y":20,"button":"left",
        "_entity_track_id":"block-1", "_entity_semantic_role":"interactable"}
    policy.explorer.candidates = [dict(click)]
    policy.explorer.last_visual_candidate_diagnostics = {
        "episode_id":"ep", "source_observation_id":"ep:1",
        "accepted_track_ids":["block-1"]}
    cavebots.visual_results={"targets":[{"visible":True,"observation_id":"ep:1",
        "track_id":"block-1","x":10,"y":20}]}
    assert policy._candidate_grounded(click,cavebots) is True
    policy.explorer.last_visual_candidate_diagnostics["source_observation_id"] = "ep:0"
    assert policy._candidate_grounded(click,cavebots) is False
    policy.explorer.last_visual_candidate_diagnostics["source_observation_id"] = "ep:1"
    assert policy._candidate_grounded({"action":"execute_python"},cavebots) is False
    assert policy._candidate_grounded({"action":"click","x":10,"y":20,"button":"left"},cavebots) is False
    cavebots.visual_frame=None
    cavebots.image_bytes=None
    cavebots.screenshot_path=None
    assert policy._candidate_grounded({"action":"click","x":10,"y":20,"button":"left"},cavebots) is False


def test_intentional_lumine_wait_is_not_counted_as_failed_gameplay():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Fake:
        metrics={}; trace_writer=None
    policy=Lumine2CPUPolicy(lumine=Fake(),explorer=Fake(),lifecycle=Fake())
    observation=SimpleNamespace(action_outcome=SimpleNamespace(
        input_events=({"controller_id":"lumine2","event":"dispatched"},),
        actions=({"action":"wait","duration":.8},)))
    signal=SimpleNamespace(new_evidence=True,stagnated=True)
    assert policy._repeated_ineffective_lumine_action(observation,signal) is False


def test_verified_ineffective_lumine_action_keeps_continuous_cpu_selection():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Lumine:
        metrics={}; trace_writer=None; controller_id="lumine2"
        async def decide(self,_obs): return SimpleNamespace(controller_id="lumine2",
            decision=SimpleNamespace(plan=SimpleNamespace(actions=[{"action":"press_key","key":"A"}])))
    class Explorer:
        controller_id="cpu-adaptive-explorer-v2"
        _last_signal=SimpleNamespace(new_evidence=True,stagnated=True)
        assessor=SimpleNamespace(last_features=None)
        async def decide(self,_obs,**_kwargs): return SimpleNamespace()
        def select_from_assessment(self,_obs): return SimpleNamespace(candidate_id="grounded-w",
            decision=SimpleNamespace(plan=SimpleNamespace(actions=[{"action":"press_key","key":"W"}])))
    class Lifecycle:
        def observe(self,*_a,**_k): return SimpleNamespace(state="active",action=None,
            control_required=False,evidence=(),source_recognition=None,transition=None)
    obs=SimpleNamespace(observation_id="ep:4",episode_id="ep",t=8,
        public_info={"game_id":"game","controls":"Press W to build"}, visual_frame=object(),
        action_outcome=SimpleNamespace(
            input_events=({"controller_id":"lumine2","event":"dispatched"},),
            actions=({"action":"press_key","key":"A"},)))
    policy=Lumine2CPUPolicy(lumine=Lumine(),explorer=Explorer(),lifecycle=Lifecycle())
    policy._ineffective_action_signature=policy._semantic_action_signature(obs.action_outcome.actions)
    policy._ineffective_action_count=2
    result=asyncio.run(policy.decide(obs))
    assert result.controller_id == "lumine2-cpu-arbitration"
    assert result.decision.plan.actions == [{"action":"press_key","key":"W"}]


def test_ineffective_lumine_action_matching_ignores_coordinates_distances_and_durations():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Fake:
        metrics={}; trace_writer=None
    policy=Lumine2CPUPolicy(lumine=Fake(),explorer=Fake(),lifecycle=Fake())
    signal=SimpleNamespace(new_evidence=True,stagnated=True,measured_at_monotonic_s=10.0)
    for index, action in enumerate((
            {"action":"press_key","key":"ArrowRight","duration":.2},
            {"action":"press_key","key":"ArrowRight","duration":.8},
            {"action":"press_key","key":"ArrowRight","duration":.4}), 1):
        observation=SimpleNamespace(episode_id="ep",scene_id="scene",action_outcome=SimpleNamespace(
            actions=(action,), input_events=({"controller_id":"lumine2",
                "input_dispatch_monotonic_s":9.0+index/10,"source_episode_id":"ep",
                "source_scene_id":"scene","event":"keydown","key":"ArrowRight"},)))
        repeated=policy._repeated_ineffective_lumine_action(observation,signal)
    assert repeated is True
    assert policy._ineffective_action_count == 3
    pointer_signatures = [policy._semantic_action_signature(({
        "action":"click", "x":x, "y":y, "duration":duration},),
        SimpleNamespace(public_info={"width":320,"height":200}))
        for x, y, duration in ((10, 20, .1), (12, 22, .8), (11, 21, .4))]
    assert pointer_signatures[0] == pointer_signatures[1] == pointer_signatures[2]
    chunk_signatures = [policy._semantic_action_signature(({
        "action":"lumine_chunk", "dx":distance, "dy":0,
        "steps":[{"keys":["ArrowRight"], "x":distance, "y":30,
                  "duration_ms":duration}]},))
        for distance, duration in ((2, 100), (14, 800), (7, 400))]
    assert chunk_signatures[0] == chunk_signatures[1] == chunk_signatures[2]


def test_semantic_signatures_preserve_movement_direction_target_and_interaction_kind():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=SimpleNamespace(),lifecycle=SimpleNamespace())
    obs=SimpleNamespace(public_info={"width":320,"height":200})
    right=policy._semantic_action_signature(({"action":"press_key","key":"ArrowRight"},),obs)
    left=policy._semantic_action_signature(({"action":"press_key","key":"ArrowLeft"},),obs)
    near=policy._semantic_action_signature(({"action":"click","x":70,"y":80},),obs)
    same_target=policy._semantic_action_signature(({"action":"click","x":72,"y":82},),obs)
    other_target=policy._semantic_action_signature(({"action":"click","x":260,"y":150},),obs)
    right_click=policy._semantic_action_signature(({"action":"right_click","x":70,"y":80},),obs)
    assert right != left
    assert near == same_target
    assert near != other_target
    assert near != right_click


def test_mouse_only_slice_signatures_preserve_displacement_direction():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=SimpleNamespace(),lifecycle=SimpleNamespace())
    right=policy._semantic_action_signature(({"action":"lumine_chunk","steps":[{"dx":8}]},))
    right_farther=policy._semantic_action_signature(({"action":"lumine_chunk","steps":[{"dx":40}]},))
    left=policy._semantic_action_signature(({"action":"lumine_chunk","steps":[{"dx":-8}]},))
    assert right == right_farther
    assert right != left


def test_intentional_wait_suppresses_repeated_action_recovery_trigger():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Fake:
        metrics={};trace_writer=None;last_trace={"lumine_thought":"Wait for the door to open.",
            "lumine_observation_id":"ep:2"}
    policy=Lumine2CPUPolicy(lumine=Fake(),explorer=Fake(),lifecycle=Fake())
    policy._owner="lumine2"
    signal=SimpleNamespace(new_evidence=True,stagnated=True,measured_at_monotonic_s=10.0)
    for i in range(3):
        observation=SimpleNamespace(episode_id="ep",scene_id="scene",observation_id="ep:2",
            action_outcome=SimpleNamespace(actions=({"action":"wait"},),input_events=(),
                execution_events=({"controller_id":"lumine2","pre_action_observation_id":"ep:2",
                    "held_keys":[],"held_buttons":[]},)))
        assert policy._repeated_ineffective_lumine_action(observation,signal) is False
    assert policy._ineffective_action_count == 0


def test_wait_intent_requires_correlated_executed_action_and_no_physical_input():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    lumine=SimpleNamespace(metrics={},trace_writer=None,last_trace={
        "lumine_thought":"Wait for the door to open.","lumine_observation_id":"ep:1"})
    policy=Lumine2CPUPolicy(lumine=lumine,explorer=SimpleNamespace(),lifecycle=SimpleNamespace())
    policy._owner="lumine2"
    def obs(action, input_event):
        return SimpleNamespace(observation_id="ep:1", action_outcome=SimpleNamespace(
            actions=(action,),input_events=(input_event,) if input_event else (),
            execution_events=({"controller_id":"lumine2","pre_action_observation_id":"ep:1",
                "held_keys":[],"held_buttons":[]},)))
    assert policy._intentional_lumine_wait(obs({"action":"wait"},None))
    assert not policy._intentional_lumine_wait(obs({"action":"wait"},{"controller_id":"lumine2",
        "event":"mousemove","dx":3}))
    assert not policy._intentional_lumine_wait(obs({"action":"wait"},{"controller_id":"lumine2",
        "event":"wheel","wheel":1}))
    displacement=obs({"action":"lumine_chunk","steps":[{"dx":1}]},None)
    displacement.action_outcome.execution_events[0]["actual_input"]=True
    displacement.action_outcome.execution_events[0]["action"]={"action":"lumine_chunk",
        "steps":[{"dx":1}]}
    assert not policy._intentional_lumine_wait(displacement)


def test_failed_cpu_recovery_candidate_keeps_ownership_until_deadline():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Lumine:
        metrics={};trace_writer=None;last_trace={}
        async def decide(self,_obs): return SimpleNamespace()
    class Explorer:
        controller_id="cpu-adaptive-explorer-v2"
        _last_signal=SimpleNamespace(new_evidence=True,stagnated=False,measured_at_monotonic_s=20)
        assessor=SimpleNamespace(last_features=None)
        async def decide(self,_obs,**_kwargs): return SimpleNamespace()
        def select_from_assessment(self,_obs): return SimpleNamespace(decision=SimpleNamespace(
            plan=SimpleNamespace(actions=[{"action":"unsupported"}])))
    class Lifecycle:
        def observe(self,*_a,**_k): return SimpleNamespace(state="active",action=None,
            control_required=False,evidence=(),source_recognition=None,transition=None)
    policy=Lumine2CPUPolicy(lumine=Lumine(),explorer=Explorer(),lifecycle=Lifecycle())
    policy._recovery_started_s=8.0
    obs=SimpleNamespace(observation_id="ep:20",episode_id="ep",scene_id="scene",t=9.0,
        public_info={"controls":"Press W to move"},visual_frame=object(),action_outcome=None)

    asyncio.run(policy._monitor(obs))

    assert policy._recovery_started_s == 8.0
    assert policy.cpu_owner_active


def test_recovery_returns_to_lumine_on_meaningful_objective_progress():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=SimpleNamespace(),lifecycle=SimpleNamespace())
    policy._owner="cpu-recovery"
    policy._recovery_started_s=5
    policy._end_recovery(6,SimpleNamespace(observation_id="ep:6"),"objective_progress")
    assert policy._owner == "lumine2"
    assert policy._recovery_started_s is None


def test_visual_change_without_action_effect_is_not_progress():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    explorer=SimpleNamespace(assessor=SimpleNamespace(last_features=SimpleNamespace(
        difference=.08,changed_fraction=.2,source_episode_id="ep",source_scene_id="scene")))
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=explorer,lifecycle=SimpleNamespace())
    signal=SimpleNamespace(new_evidence=True,visual_change=.08,measured_at_monotonic_s=10)
    obs=SimpleNamespace(observation_id="ep:1",episode_id="ep",scene_id="scene",
        action_outcome=SimpleNamespace(input_events=({"controller_id":"lumine2",
            "input_dispatch_monotonic_s":9},),execution_events=()))
    assert not policy._visual_progress(signal,obs,controller_family="lumine")


def test_untracked_mouse_target_must_match_proposed_coordinates():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=SimpleNamespace(candidates=[]),lifecycle=SimpleNamespace())
    policy._allow_mouse=True
    obs=SimpleNamespace(observation_id="ep:1",episode_id="ep",public_info={"width":100,
        "height":100,"controls":"Click objects to interact"},visual_frame=object(),
        visual_results={"targets":[{"visible":True,"observation_id":"ep:1","x":20,"y":30}]})
    action={"action":"click","x":21,"y":31,"button":"left"}
    assert policy._candidate_grounded(action,obs)
    action["x"],action["y"]=80,80
    assert not policy._candidate_grounded(action,obs)


def test_tracked_mouse_target_must_match_proposed_coordinates():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    click={"action":"click","x":20,"y":30,"button":"left",
        "_entity_track_id":"target-1","_entity_semantic_role":"interactable"}
    explorer=SimpleNamespace(candidates=[click],last_visual_candidate_diagnostics={
        "episode_id":"ep","source_observation_id":"ep:1","accepted_track_ids":["target-1"]})
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=explorer,lifecycle=SimpleNamespace())
    policy._allow_mouse=True
    obs=SimpleNamespace(observation_id="ep:1",episode_id="ep",public_info={"width":100,
        "height":100,"controls":"Click objects to interact"},visual_frame=object(),
        visual_results={"targets":[{"visible":True,"observation_id":"ep:1",
            "track_id":"target-1","x":20,"y":30}]})
    assert policy._candidate_grounded(click,obs)
    click["x"],click["y"]=80,80
    assert not policy._candidate_grounded(click,obs)


def test_candidate_selection_skips_higher_ranked_ungrounded_candidate():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    top={"action":"press_key","key":"Q"}
    next_candidate={"action":"press_key","key":"W"}
    explorer=SimpleNamespace(candidates=[top,next_candidate],
        last_selection_scores=[{"candidate_id":"top","eligible":True,"final_score":2},
            {"candidate_id":"next","eligible":True,"final_score":1}],
        _action_id=lambda index,_candidate: ("top","next")[index])
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=explorer,lifecycle=SimpleNamespace())
    policy._allowed_keys={"W"}
    obs=SimpleNamespace(observation_id="ep:1",episode_id="ep",public_info={
        "controls":"Press W to move"},visual_frame=object())
    selected=SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[top])),
        candidate_id="top")
    grounded=policy._highest_ranked_grounded_candidate(obs,selected)
    assert grounded.decision.plan.actions == [next_candidate]
    assert grounded.candidate_id == "next"


def test_v81b_least_rejected_grounded_candidate_is_used_as_exploration_fallback():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    candidates=[{"action":"press_key","key":"Q"}, {"action":"press_key","key":"W"}]
    explorer=SimpleNamespace(candidates=candidates,
        last_selection_scores=[{"candidate_id":"q","eligible":False,"rejection_penalty":1.2,
            "final_score":10.0}, {"candidate_id":"w","eligible":False,"rejection_penalty":.9,
            "final_score":-2.0}],
        _action_id=lambda index,_action:("q","w")[index])
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=explorer,lifecycle=SimpleNamespace())
    policy._allowed_keys={"Q","W"}
    observation=SimpleNamespace(observation_id="ep:1",episode_id="ep",public_info={
        "controls":"Press Q or W to move"},visual_frame=object())
    selected=SimpleNamespace(controller_id="cpu",decision=SimpleNamespace(
        plan=SimpleNamespace(actions=[candidates[0]])),candidate_id="q")
    result=policy._highest_ranked_grounded_candidate(observation,selected)
    assert result.candidate_id == "w"
    assert result.decision.note == "V8.1b grounded exploration fallback"


def test_candidate_selection_handles_frozen_explorer_proposals():
    from dataclasses import make_dataclass
    from agents.lumine2_cpu import Lumine2CPUPolicy
    top={"action":"press_key","key":"Q"}
    next_candidate={"action":"press_key","key":"W"}
    explorer=SimpleNamespace(candidates=[top,next_candidate],
        last_selection_scores=[{"candidate_id":"top","eligible":True,"final_score":2},
            {"candidate_id":"next","eligible":True,"final_score":1}],
        _action_id=lambda index,_candidate: ("top","next")[index])
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=explorer,lifecycle=SimpleNamespace())
    policy._allowed_keys={"W"}
    obs=SimpleNamespace(observation_id="ep:1",episode_id="ep",public_info={
        "controls":"Press W to move"},visual_frame=object())
    FrozenProposal=make_dataclass("FrozenProposal",[("decision",object),("candidate_id",object),
        ("candidate_trial_id",object),("candidate_context_key",object)],frozen=True)
    selected=FrozenProposal(SimpleNamespace(plan=SimpleNamespace(actions=[top])),"top","trial-top","ctx")
    grounded=policy._highest_ranked_grounded_candidate(obs,selected)
    assert grounded.decision.plan.actions == [next_candidate]
    assert grounded.candidate_id == "next"
    assert grounded.candidate_trial_id is None


def test_cached_cpu_candidate_is_invalidated_when_lifecycle_changes():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Fake:
        metrics={};trace_writer=None
        async def decide(self,_obs,**_kwargs): return SimpleNamespace()
    class Lifecycle:
        def observe(self,*_a,**_k): return SimpleNamespace(state="title",action=None,
            control_required=False,evidence=(),source_recognition=None,transition="active->title")
    policy=Lumine2CPUPolicy(lumine=Fake(),explorer=Fake(),lifecycle=Lifecycle())
    policy._cached_candidate=SimpleNamespace(candidate_id="stale")
    policy._cached_candidate_observation_id="ep:2"
    policy._cached_candidate_lifecycle_state="active"
    obs=SimpleNamespace(observation_id="ep:3",episode_id="ep",t=3,public_info={})

    asyncio.run(policy._monitor(obs))

    assert policy._candidate_for_observation(obs) is None


def test_visual_progress_requires_fresh_lumine_correlated_change_or_objective_evidence():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Fake:
        metrics={}; trace_writer=None
    explorer=Fake()
    explorer.assessor=SimpleNamespace(last_features=SimpleNamespace(
        difference=.04, changed_fraction=.05, source_episode_id="ep", source_scene_id="scene"))
    policy=Lumine2CPUPolicy(lumine=Fake(),explorer=explorer,lifecycle=Fake())
    signal=SimpleNamespace(new_evidence=True,visual_change=.04,measured_at_monotonic_s=10.0,
        observation_id="ep:2",source_frame_id=2,progress=None)
    observation=SimpleNamespace(episode_id="ep",scene_id="scene",observation_id="ep:2",
        action_outcome=SimpleNamespace(input_events=(),execution_events=()))
    assert policy._visual_progress(signal,observation) is False
    signal.progress=1.0
    assert policy._visual_progress(signal,observation) is False
    signal.progress=None
    observation.action_outcome=SimpleNamespace(input_events=({"controller_id":"lumine2",
        "input_dispatch_monotonic_s":9.5,"source_episode_id":"ep","source_scene_id":"scene",
        "source_observation_id":"ep:1"},),
        execution_events=())
    assert policy._visual_progress(signal,observation) is False
    observation.action_outcome=SimpleNamespace(input_events=({"controller_id":"lumine2",
        "input_dispatch_monotonic_s":10.1,"source_episode_id":"ep","source_scene_id":"scene"},),
        execution_events=())
    assert policy._visual_progress(signal,observation) is False
    observation.action_outcome=SimpleNamespace(input_events=({"controller_id":"lumine2",
        "input_dispatch_monotonic_s":9.5,"source_episode_id":"ep","source_scene_id":"scene",
        "source_observation_id":"ep:1"},),
        execution_events=({"controller_id":"lumine2","actual_input":True,
            "pre_action_observation_id":"ep:1","effect_assessment":"positive"},))
    assert policy._visual_progress(signal,observation) is True
    observation.action_outcome.execution_events=()
    explorer.last_reward_updates=[{"reward_scope":"objective progress from attributed physical execution",
        "reward":1.0,"source_observation_id":"ep:2"}]
    explorer.assessor.last_features.difference=0.0
    assert policy._visual_progress(signal,observation) is True


def test_prolonged_inactivity_keeps_cpu_selection_without_watchdog_ownership_handoff():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Lumine:
        metrics={}; trace_writer=None; controller_id="lumine2"
        last_trace={}
        async def decide(self,_obs):
            return SimpleNamespace(controller_id="lumine2",decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"wait","duration":.2}])))
    class Explorer:
        controller_id="cpu-adaptive-explorer-v2"
        _last_signal=SimpleNamespace(new_evidence=True,stagnated=False,
            measured_at_monotonic_s=20.0,visual_change=0.0)
        assessor=SimpleNamespace(last_features=None)
        async def decide(self,_obs,**_kwargs): return SimpleNamespace()
        def select_from_assessment(self,_obs):
            return SimpleNamespace(candidate_id="move-w", decision=SimpleNamespace(plan=SimpleNamespace(
                actions=[{"action":"press_key","key":"W"}])))
    class Lifecycle:
        def observe(self,*_args,**_kwargs): return SimpleNamespace(state="active",action=None,
            control_required=False,evidence=(),source_recognition=None,transition=None)
    policy=Lumine2CPUPolicy(lumine=Lumine(),explorer=Explorer(),lifecycle=Lifecycle())
    policy._allowed_keys={"W"}
    policy._unproductive_since_s=0.0
    obs=SimpleNamespace(observation_id="ep:20",episode_id="ep",scene_id="scene",t=12.0,
        captured_at_monotonic_s=20.0,public_info={"controls":"Press W to move"},
        visual_frame=object(),action_outcome=None)
    result=asyncio.run(policy.decide(obs))
    assert result.controller_id == "lumine2-cpu-arbitration"
    assert result.decision.note == "continuous_cpu_proposal"

    policy._recovery_started_s=None
    policy._owner="lumine2"
    policy._unproductive_since_s=0.0
    obs.action_outcome=SimpleNamespace(actions=({"action":"wait","duration":20.0},),
        input_events=(),execution_events=({"controller_id":"lumine2",
            "pre_action_observation_id":"ep:30","held_keys":[],"held_buttons":[]},))
    obs.observation_id="ep:30"
    obs.t=30.0
    policy.lumine.last_trace={"lumine_thought":"Wait for the visible animation to finish.",
        "lumine_observation_id":"ep:30"}
    result=asyncio.run(policy.decide(obs))
    assert result.controller_id == "lumine2-cpu-arbitration"
    assert result.decision.plan.actions == [{"action":"press_key","key":"W"}]
    assert policy.cpu_owner_active is True


def test_lumine_chunk_without_confirmed_inputs_can_represent_intentional_wait():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Fake:
        metrics={}; trace_writer=None; last_trace={"lumine_thought":"Let it finish before moving.",
            "lumine_observation_id":"ep:1"}
    policy=Lumine2CPUPolicy(lumine=Fake(),explorer=Fake(),lifecycle=Fake())
    policy._owner="lumine2"
    observation=SimpleNamespace(action_outcome=SimpleNamespace(actions=({"action":"wait"},),
        input_events=(),execution_events=({"controller_id":"lumine2",
            "pre_action_observation_id":"ep:1","held_keys":[],"held_buttons":[]},)))
    assert policy._intentional_lumine_wait(observation) is True


def test_controller_handoff_releases_previous_owners_held_keys_before_new_action():
    from agents.gga_adapter import GGAAgentAdapter
    from tools.gga_runtime import discover_official_gga_runtime

    runtime = discover_official_gga_runtime(project_root=ROOT).activate()
    adapter = GGAAgentAdapter(runtime=runtime, harness=SimpleNamespace(
        controller_id="lumine2-cpu", last_trace={}, metrics={}))
    adapter._previous_execution = {"controller_id": "lumine2", "mode": "lumine2"}
    adapter._active_program = None
    proposal = SimpleNamespace(controller_id="lumine2-cpu-lifecycle",
        decision=SimpleNamespace(plan=SimpleNamespace(actions=[{
            "action": "press_key", "key": "Enter", "duration_ms": 50}]), note=""),
        release_inputs=True)
    observation = SimpleNamespace(public_info={"width": 320, "height": 200},
        observation_id="episode:4", scene_id="episode:0")

    action, record = adapter._tool_action(
        proposal.decision.plan.actions, observation=observation, proposal=proposal,
        mode="cpu", macro_proposal=None,
        tools=runtime.protocol.tools(320, 200))

    assert action.tool == "sequence"
    steps = action.params["steps"]
    assert steps[0]["keys"] == []
    assert steps[0]["duration_ms"] == 0
    assert steps[1]["keys"] == ["Enter"]
    assert record["controller_id"] == "lumine2-cpu-lifecycle"

    adapter._previous_execution = {"controller_id": "lumine2", "mode": "lumine2"}
    scroll_proposal = SimpleNamespace(controller_id="lumine2-cpu-recovery",
        decision=SimpleNamespace(plan=SimpleNamespace(actions=[{
            "action": "scroll", "x": 20, "y": 20, "delta_y": -1}]), note=""),
        release_inputs=True)
    wheel_action, wheel_record = adapter._tool_action(
        scroll_proposal.decision.plan.actions, observation=observation,
        proposal=scroll_proposal, mode="cpu", macro_proposal=None,
        tools=runtime.protocol.tools(320, 200))
    assert wheel_action.tool == "wait"
    assert wheel_action.params["release_inputs"] is True
    assert wheel_record["wheel_action_deferred_for_handoff"] is True
    adapter.close()


def test_cpu_mouse_recovery_candidate_is_grounded_to_current_moving_visual_target():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Tracker:
        def reset(self, **_kwargs):
            pass
        def update(self, _image, **_kwargs):
            return [SimpleNamespace(track_id="moving-1", centroid=(44.0, 55.0),
                velocity=(12.0, 0.0), confidence=.8, missed_observations=0, area=64)]

    class Explorer:
        def __init__(self):
            self.candidates=[]
            self.last_selection_scores=()
            self.last_visual_candidate_diagnostics={}
        @staticmethod
        def _action_id(_index, candidate):
            return candidate["_candidate_key"]

    frame=SimpleNamespace(episode_id="ep", captured_at_monotonic_s=1.0,
        rgb_image=lambda: object())
    obs=SimpleNamespace(episode_id="ep", observation_id="ep:1", scene_id="active",
        t=1.0, visual_frame=frame, visual_results={}, public_info={"width":100,
            "height":100,"controls":"Move the mouse to aim and hold the left mouse button to fire continuously"})
    explorer=Explorer()
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=explorer,lifecycle=SimpleNamespace())
    policy._allow_mouse=True
    policy._visual_target_tracker=Tracker()

    policy._update_visual_mouse_targets(obs)
    policy._rank_visual_mouse_candidate(obs)

    action=explorer.candidates[0]
    assert action["action"] == "click_hold"
    assert (action["x"], action["y"]) == (44.0, 55.0)
    # Current source, episode, observation and coordinate evidence is sufficient
    # for CPU-generated tracks even when explorer entity diagnostics are absent.
    explorer.last_visual_candidate_diagnostics={}
    assert policy._candidate_grounded(action,obs)
    obs.observation_id="ep:2"
    assert not policy._candidate_grounded(action,obs)


def test_cpu_mouse_recovery_rejects_static_or_noncombat_visual_targets():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Tracker:
        def reset(self, **_kwargs):
            pass
        def update(self, _image, **_kwargs):
            return [SimpleNamespace(track_id="static-1", centroid=(44.0, 55.0),
                velocity=(0.0, 0.0), confidence=.9, missed_observations=0, area=64)]

    explorer=SimpleNamespace(candidates=[],last_selection_scores=[],
        last_visual_candidate_diagnostics={},_action_id=lambda _i,a:a["_candidate_key"])
    frame=SimpleNamespace(episode_id="ep",captured_at_monotonic_s=1.0,
        rgb_image=lambda:object())
    obs=SimpleNamespace(episode_id="ep",observation_id="ep:1",scene_id="active",t=1.0,
        visual_frame=frame,visual_results={},public_info={"controls":"Move the mouse to aim and hold the left mouse button to fire"})
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=explorer,lifecycle=SimpleNamespace())
    policy._allow_mouse=True
    policy._visual_target_tracker=Tracker()
    policy._update_visual_mouse_targets(obs)
    policy._rank_visual_mouse_candidate(obs)
    assert not explorer.candidates

    obs.public_info["controls"]="Click a visible object to interact"
    obs.visual_results["targets"]=[{"visible":True,"observation_id":"ep:1","x":44,"y":55}]
    policy._rank_visual_mouse_candidate(obs)
    assert not explorer.candidates

