from __future__ import annotations

import asyncio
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
        return await policy.decide(first)
    result = asyncio.run(run())

    assert result.controller_id == "lumine2"
    assert lumine.observations == ["episode:10"]
    assert lumine.resets == 0


def test_cpu_arbitration_generates_candidate_and_uses_it_for_empty_lumine_response():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}
        trace_writer = None
        controller_id = "lumine2"
        async def activate(self, _context): pass
        async def decide(self, _obs):
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[])))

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

    obs = SimpleNamespace(observation_id="ep:1", episode_id="ep", t=1,
        public_info={"game_id":"demo", "width":320, "height":200,
            "controls":"Hold Space to fire"}, visual_frame=object())
    explorer = FakeExplorer()
    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=explorer,
        lifecycle=FakeLifecycle())
    result = asyncio.run(policy.decide(obs))

    assert explorer.selected == 1
    assert result.controller_id == "lumine2-cpu-arbitration"
    assert result.decision.plan.actions == [{"action":"press_key", "key":"Space"}]
    assert result.decision.note == "lumine_empty_response"


def test_cpu_arbitration_prefers_lumine_during_normal_gameplay():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None; controller_id = "lumine2"
        async def activate(self, _context): pass
        async def decide(self, _obs):
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"wait", "duration":.2}])))
    class FakeExplorer:
        controller_id="cpu-adaptive-explorer-v2"
        _last_signal=SimpleNamespace(new_evidence=True, stagnated=False)
        assessor=SimpleNamespace(last_features=None)
        async def activate(self,_context): pass
        async def decide(self,_obs,**_kwargs): return SimpleNamespace()
        def select_from_assessment(self,_obs):
            return SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[{"action":"press_key","key":"A"}])))
    class FakeLifecycle:
        def observe(self,*_args,**_kwargs): return SimpleNamespace(state="active",action=None,
            control_required=False,evidence=(),source_recognition=None,transition=None)
    obs=SimpleNamespace(observation_id="ep:2",episode_id="ep",t=1,
        public_info={"game_id":"demo","width":320,"height":200,"controls":"A"})
    policy=Lumine2CPUPolicy(lumine=FakeLumine(),explorer=FakeExplorer(),lifecycle=FakeLifecycle())
    result=asyncio.run(policy.decide(obs))
    assert result.controller_id == "lumine2"
    assert result.decision.plan.actions == [{"action":"wait","duration":.2}]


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
        public_info={"game_id":"cavebots","controls":"Arrow keys scroll; click blocks to dig"},
        action_outcome=None,visual_frame=object())
    policy=Lumine2CPUPolicy(lumine=Lumine(),explorer=Explorer(),lifecycle=Lifecycle())
    result=asyncio.run(policy.decide(obs))
    assert result.controller_id == "lumine2"
    assert policy.cpu_owner_active is False


def test_cpu_recovery_candidate_requires_mechanical_grounding_and_current_visual_target():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Fake:
        metrics={}; trace_writer=None
    policy=Lumine2CPUPolicy(lumine=Fake(),explorer=Fake(),lifecycle=Fake())
    cavebots=SimpleNamespace(public_info={"controls":
        "Click blocks next to open ground to dig; arrow keys scroll."}, visual_frame=object())
    assert policy._candidate_grounded({"action":"press_key","key":"ArrowDown"},cavebots) is False
    assert policy._candidate_grounded({"action":"click","x":10,"y":20,"button":"left"},cavebots) is True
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


def test_verified_ineffective_lumine_action_allows_grounded_cpu_recovery():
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
    policy._ineffective_action_signature=repr(obs.action_outcome.actions)
    policy._ineffective_action_count=2
    result=asyncio.run(policy.decide(obs))
    assert result.controller_id == "lumine2-cpu-recovery"
    assert result.decision.plan.actions == [{"action":"press_key","key":"W"}]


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

