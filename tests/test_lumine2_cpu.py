from __future__ import annotations

import asyncio
import time
from pathlib import Path
from types import SimpleNamespace

import pytest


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
    assert latest_registered_version("lumine2") == "V10.2.89-lumine2-proposal-corrections"
    assert latest_registered_version("lumine2-cpu") == "V10.2.119-lumine2-cpu-shared-spatial-controller"
    spatial = _version_execution_profile("V10.2.88-lumine2-cpu-spatial-feedback")
    assert spatial["capabilities"]["spatial_world_model"] is True
    assert spatial["capabilities"]["robust_spatial_correlation"] is True
    assert spatial["capabilities"]["autonomous_object_discovery"] is True


def test_spatial_movement_effect_changes_shared_direction_candidate_preferences():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        candidates = [
            {"action": "press_key", "key": "ArrowLeft"},
            {"action": "press_key", "key": "ArrowRight"},
            {"action": "press_key", "key": "ArrowUp"},
            {"action": "press_key", "key": "ArrowDown"},
        ]
        @staticmethod
        def _action_id(index, action):
            return f"candidate-{index}-{action['key']}"
        def set_effect_preferences(self, preferences):
            self.effect_preferences = preferences

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    entity = lambda x, y, observation: SimpleNamespace(
        world_position=(x, y), source_observation_id=observation, confidence=.95)
    previous = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=10.0,
        player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:1", entities={"player": entity(20, 30, "ep:1")})
    current = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=11.0,
        player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:2", entities={"player": entity(50, 30, "ep:2")})
    policy._spatial_last_snapshot = previous
    policy._spatial_input_history = [{"input_dispatch_monotonic_s": 10.5,
        "action": {"action": "press_key", "key": "ArrowRight"},
        "candidate_id": "executed-right"}]

    effect = policy._apply_spatial_effect(current)

    assert effect["outcome"] == "displacement_confirmed"
    assert effect["direction"] == "right"
    assert policy.explorer.effect_preferences["candidate-1-ArrowRight"] > 0
    assert "candidate-0-ArrowLeft" not in policy.explorer.effect_preferences


def test_cpu_grounding_accepts_generic_arrow_key_movement_instructions():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    policy = object.__new__(Lumine2CPUPolicy)
    policy._allowed_keys = {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"}
    policy._lifecycle_keys = {"Space", "r"}
    clauses = policy._control_clauses({"controls": "Use the arrow keys to move."})

    assert all(policy._key_control_relevant(key, clauses)
               for key in policy._allowed_keys)


def test_grounded_cpu_candidate_preserves_selector_coverage_and_trial_identity(monkeypatch):
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        candidates = [
            {"action": "press_key", "key": "ArrowLeft", "duration": 0.05},
            {"action": "press_key", "key": "ArrowRight", "duration": 0.05},
        ]
        last_selection_scores = [
            {"candidate_id": "left-id", "final_score": 2.0, "eligible": True},
            {"candidate_id": "right-id", "final_score": 1.0, "eligible": True},
        ]
        @staticmethod
        def _action_id(index, _action): return ("left-id", "right-id")[index]

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    monkeypatch.setattr(policy, "_candidate_grounded", lambda _action, _observation: True)
    selected = SimpleNamespace(candidate_id="right-id", candidate_trial_id="trial-right",
        candidate_context_key="scene-context", decision=SimpleNamespace(plan=SimpleNamespace(
            actions=[{"action": "press_key", "key": "ArrowRight", "duration": 0.05}])))

    result = policy._highest_ranked_grounded_candidate(SimpleNamespace(), selected)

    assert result.candidate_id == "right-id"
    assert result.candidate_trial_id == "trial-right"
    assert result.decision.plan.actions[0]["key"] == "ArrowRight"


def test_spatial_feedback_does_not_reward_pixel_jitter_as_movement():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        candidates = [{"action": "press_key", "key": "ArrowDown", "duration": 0.05}]
        @staticmethod
        def _action_id(index, _action): return f"candidate-{index}"
        def set_effect_preferences(self, preferences): self.effect_preferences = preferences

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    policy._active_game = SimpleNamespace(width=1152, height=720)
    entity = lambda y, observation: SimpleNamespace(world_position=(400.0, y),
        source_observation_id=observation, confidence=.95)
    policy._spatial_last_snapshot = SimpleNamespace(episode_id="ep", scene_id="scene",
        timestamp_s=10.0, player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:1", entities={"player": entity(400.0, "ep:1")})
    policy._spatial_input_history = [{"input_dispatch_monotonic_s": 10.5,
        "action": {"action": "press_key", "key": "ArrowDown", "duration": .05}}]
    current = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=11.0,
        player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:2", entities={"player": entity(402.58, "ep:2")})

    result = policy._apply_spatial_effect(current)

    assert result["outcome"] == "movement_blocked_or_unresponsive"
    assert policy._spatial_direction_effects["down"] < 0
    assert policy._spatial_timing_effects["down:50ms"] < 0


def test_spatial_feedback_ignores_unconfirmed_player_or_ambiguous_direction():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        candidates = []
        def set_effect_preferences(self, preferences):
            self.effect_preferences = preferences

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    entity = lambda x, observation: SimpleNamespace(
        world_position=(x, 20), source_observation_id=observation, confidence=.95)
    policy._spatial_last_snapshot = SimpleNamespace(episode_id="ep", scene_id="scene",
        timestamp_s=10.0, player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:1", entities={"player": entity(20, "ep:1")})
    current = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=11.0,
        player_track_id="player", player_identity_confidence=.4,
        observation_id="ep:2", entities={"player": entity(50, "ep:2")})
    policy._spatial_input_history = [{"input_dispatch_monotonic_s": 10.5,
        "action": {"action": "press_keys", "keys": ["ArrowRight", "ArrowUp"]}}]

    assert policy._apply_spatial_effect(current) is None
    assert policy._spatial_direction_effects == {}


def test_spatial_feedback_attributes_only_completed_input_and_consumes_interval_once():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        candidates = []
        def set_effect_preferences(self, _preferences): pass

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    policy._active_game = SimpleNamespace(width=320, height=200)
    entity = lambda x, observation: SimpleNamespace(world_position=(x, 30),
        source_observation_id=observation, confidence=.95)
    policy._spatial_last_snapshot = SimpleNamespace(episode_id="ep", scene_id="scene",
        timestamp_s=10.0, player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:1", entities={"player": entity(20, "ep:1")})
    policy._spatial_input_history = [{"event_id":"move-1", "input_dispatch_monotonic_s":10.2,
        "action":{"action":"press_key", "key":"ArrowRight", "duration":.2}}]
    early = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=10.3,
        player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:2", entities={"player": entity(35, "ep:2")})

    assert policy._apply_spatial_effect(early) is None
    assert policy._spatial_direction_effects == {}

    completed = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=10.6,
        player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:3", entities={"player": entity(50, "ep:3")})
    effect = policy._apply_spatial_effect(completed)
    assert effect["outcome"] == "displacement_confirmed"
    learned = dict(policy._spatial_direction_effects)
    assert policy._apply_spatial_effect(completed) is None
    assert policy._spatial_direction_effects == learned


def test_blocked_movement_updates_contextual_direction_and_timing_preferences():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        candidates = [{"action":"press_key", "key":"ArrowRight", "duration":.2}]
        def _action_id(self, _index, _action): return "right"
        def set_effect_preferences(self, preferences): self.effect_preferences = preferences

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    policy._active_game = SimpleNamespace(width=320, height=200)
    entity = lambda x, observation: SimpleNamespace(world_position=(x, 30),
        source_observation_id=observation, confidence=.95, tracking_uncertainty_px=1.0)
    policy._spatial_last_snapshot = SimpleNamespace(episode_id="ep", scene_id="scene",
        timestamp_s=10.0, player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:1", entities={"player": entity(20, "ep:1")})
    policy._spatial_input_history = [{"event_id":"blocked", "input_dispatch_monotonic_s":10.1,
        "action":{"action":"press_key", "key":"ArrowRight", "duration":.2}}]
    current = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=10.7,
        player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:2", entities={"player": entity(20.2, "ep:2")})

    result = policy._apply_spatial_effect(current)

    assert result["outcome"] == "movement_blocked_or_unresponsive"
    assert result["local_context"] is not None
    assert policy._spatial_context_direction_effects[result["local_context"] + ":right"] < 0
    assert policy.explorer.effect_preferences["right"] < 0


def test_spatial_effect_threshold_uses_action_duration_speed_and_uncertainty():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        candidates = []
        def set_effect_preferences(self, _preferences): pass

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    policy._active_game = SimpleNamespace(width=320, height=200)
    def entity(x, observation, uncertainty):
        return SimpleNamespace(world_position=(x, 30), source_observation_id=observation,
            confidence=.95, tracking_uncertainty_px=uncertainty, estimated_speed_px_s=100.0)
    policy._spatial_last_snapshot = SimpleNamespace(episode_id="ep", scene_id="scene",
        timestamp_s=10.0, player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:1", entities={"player": entity(20, "ep:1", 1.0)})
    policy._spatial_input_history = [{"event_id":"long", "input_dispatch_monotonic_s":10.1,
        "action":{"action":"press_key", "key":"ArrowRight", "duration":.5}}]
    current = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=10.9,
        player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:2", entities={"player": entity(30, "ep:2", 1.0)})

    result = policy._apply_spatial_effect(current)

    assert result["outcome"] == "movement_blocked_or_unresponsive"
    assert result["minimum_displacement_px"] > 10.0


def test_async_lumine_proposal_uses_learned_spatial_direction_effect():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        _last_features = None
        def score_external_candidate(self, _candidate, _context):
            return {"candidate_id": "lumine-action", "final_score": .4,
                "causal_effect_preference": 0.0, "eligible": True}

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    policy._spatial_direction_effects["right"] = -.18
    proposal = SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[{
        "action": "lumine_chunk", "steps":[
            {"keys": ["ArrowRight"], "buttons": [], "wheel": 0}
            for _ in range(6)]}])))
    observation = SimpleNamespace(observation_id="ep:2", episode_id="ep", scene_id="scene",
        public_info={"width": 320, "height": 200}, visual_results={})

    score = policy._lumine_score_candidate(proposal, observation)

    assert score["spatial_action_effect"] == -.18
    assert abs(score["final_score"] - .22) < 1e-9


def test_async_lumine_proposal_uses_duration_specific_movement_feedback():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        _last_features = None
        def score_external_candidate(self, _candidate, _context):
            return {"candidate_id": "lumine-action", "final_score": .4,
                "causal_effect_preference": 0.0, "eligible": True}

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    policy._spatial_timing_effects["right:600ms"] = -.18
    proposal = SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[{
        "action": "lumine_chunk", "steps":[
            {"keys": ["ArrowRight"], "buttons": [], "duration_ms": 100}
            for _ in range(6)]}])))
    observation = SimpleNamespace(observation_id="ep:2", episode_id="ep", scene_id="scene",
        public_info={"width": 320, "height": 200}, visual_results={})

    score = policy._lumine_score_candidate(proposal, observation)

    assert score["spatial_action_timing_effect"] == -.18
    assert abs(score["final_score"] - .22) < 1e-9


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


def test_spatial_model_ignores_nonactive_lifecycle_screens():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        _last_signal = None
        assessor = SimpleNamespace(last_features=None)
        async def decide(self, _observation, **_kwargs):
            return SimpleNamespace()

    class FakeLifecycle:
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="title", action={"action":"press_key", "key":"Enter"},
                control_required=True, evidence=("start prompt visible",),
                source_recognition=None, transition=None)

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(),
        lifecycle=FakeLifecycle())
    spatial_updates = []
    policy._update_visual_mouse_targets = lambda _obs: (object(), [])
    policy._update_spatial_state = lambda *args: spatial_updates.append(args)
    observation = SimpleNamespace(observation_id="ep:1", episode_id="ep", scene_id="title",
        t=.2, remaining_s=59.8, public_info={}, visual_frame=object(),
        visual_results={}, action_outcome=None)

    asyncio.run(policy._monitor(observation))

    assert spatial_updates == []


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
        result = await policy.decide(SimpleNamespace(
            observation_id="episode:1", episode_id="episode", t=0.2,
            public_info={"game_id": "demo", "width": 320, "height": 200,
                "fps": 20, "controls": "Press Enter to begin"}))
        await policy._lumine_task
        return result
    result = asyncio.run(run())

    assert result.controller_id == "lumine2-cpu-lifecycle"
    assert result.decision.plan.actions == [{"action": "press_key", "key": "Enter"}]
    assert result.release_inputs is True
    assert lumine.calls == 1
    assert lumine.resets == 0


def test_uncertain_lifecycle_retains_cpu_while_inference_runs_asynchronously():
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
    async def run():
        proposal=await policy.decide(obs)
        await policy._lumine_task
        return proposal
    proposal=asyncio.run(run())
    assert proposal.controller_id == "lumine2-cpu-lifecycle"
    assert policy.cpu_owner_active
    assert lumine.calls == 1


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
            return {"candidate_id": "action:semantic:lumine-test", "final_score": -100.0,
                "eligible": False, "rejection_penalty": 1.0,
                "predicted_collision_penalty":0.0}
    class FakeLifecycle:
        def observe(self,*_args,**_kwargs): return SimpleNamespace(state="active",action=None,
            control_required=False,evidence=(),source_recognition=None,transition=None)
    capture_base=time.monotonic()
    obs=SimpleNamespace(observation_id="ep:2",episode_id="ep",scene_id="scene",t=1,
        captured_at_monotonic_s=capture_base,
        public_info={"game_id":"demo","width":320,"height":200,"controls":"Press A to move"},
        visual_frame=object())
    policy=Lumine2CPUPolicy(lumine=FakeLumine(),explorer=FakeExplorer(),lifecycle=FakeLifecycle())
    async def run():
        first = await policy.decide(obs)
        await asyncio.sleep(0)
        later = SimpleNamespace(**{**vars(obs), "observation_id":"ep:3", "t":1.2,
            "captured_at_monotonic_s":capture_base+.2})
        return first, await policy.decide(later)
    first, result = asyncio.run(run())
    assert first.controller_id == "lumine2-cpu-arbitration"
    assert first.decision.plan.actions == [{"action":"press_key","key":"A"}]
    assert result.controller_id == "lumine2"
    assert result.decision.plan.actions[0]["action"] == "lumine_chunk"


def test_lumine_selects_newest_hard_valid_screenshot_proposal_directly():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Lumine:
        metrics = {}; trace_writer = None

    class Explorer:
        _last_features = None
        def score_external_candidate(self, candidate, _context):
            return {"candidate_id":candidate.get("label", "candidate"),
                "final_score":-100.0, "eligible":False, "rejection_penalty":1.0,
                "predicted_collision_penalty":0.0}
        def register_external_selection(self, *_args): pass
        def discard_pending_outcome(self): pass

    policy = Lumine2CPUPolicy(lumine=Lumine(), explorer=Explorer(), lifecycle=None)
    now = time.monotonic()
    observation = SimpleNamespace(observation_id="ep:current", episode_id="ep",
        scene_id="scene", captured_at_monotonic_s=now, t=1.0,
        public_info={"width":320, "height":200, "controls":"Press A to move"},
        visual_frame=object())
    def proposal(label):
        action = {"action":"lumine_chunk", "label":label,
            "steps":[{"keys":["A"], "buttons":[], "wheel":0,
                "x":160, "y":100} for _ in range(6)]}
        return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
            plan=SimpleNamespace(actions=[action])))
    cpu = SimpleNamespace(candidate_id="cpu", candidate_eligible=True,
        candidate_rejection_penalty=0.0, decision=SimpleNamespace(plan=SimpleNamespace(
            actions=[{"action":"press_key", "key":"A"}])))
    policy._monitor = lambda _observation: asyncio.sleep(0, result=None)
    policy._candidate_for_observation = lambda _observation: cpu
    policy._candidate_grounded = lambda *_args: True
    policy._cpu_candidate_evidence = lambda _candidate: 100.0
    policy._lumine_proposal_grounded = lambda *_args: True
    policy._record_cpu_candidate_outcomes = lambda *_args, **_kwargs: None
    policy._decision_lifecycle = {"state":"active"}
    policy._gameplay_attempt_id = "attempt"
    policy._cached_lumine_proposals = [
        (proposal("older"), {"request_id":"req-older", "proposal_id":"older", "observation_id":"ep:old",
            "episode_id":"ep", "scene_id":"scene", "gameplay_attempt_id":"attempt",
            "source_screenshot_capture_monotonic_s":now-.2, "started_monotonic_s":now-.2,
            "proposal_deadline_monotonic_s":now+2, "inference_completed_monotonic_s":now-.1}),
        (proposal("newer"), {"request_id":"req-newer", "proposal_id":"newer", "observation_id":"ep:new",
            "episode_id":"ep", "scene_id":"scene", "gameplay_attempt_id":"attempt",
            "source_screenshot_capture_monotonic_s":now-.1, "started_monotonic_s":now-.1,
            "proposal_deadline_monotonic_s":now+2, "inference_completed_monotonic_s":now-.1}),
    ]

    selected = asyncio.run(policy.decide(observation, submit_lumine=False))

    assert selected.controller_id == "lumine2"
    assert selected.lumine_proposal_source_observation_id == "ep:new"
    outcomes = policy.last_trace["arbitration_outcomes"]
    assert {row["proposal_id"]:row["reason"] for row in outcomes} == {
        "older":"superseded_by_newer_source_screenshot",
        "newer":"selected_direct_fresh_proposal"}
    assert not policy._cached_lumine_proposals


def test_fresh_grounded_lumine_proposal_executes_at_first_boundary():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Lumine:
        metrics={}; trace_writer=None
        async def decide(self, _obs):
            return SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
                plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[
                    {"keys":["A"], "buttons":[], "wheel":0, "x":160, "y":100}
                    for _ in range(6)]}])))
        async def finish_episode(self): pass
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
                "eligible":True, "rejection_penalty":0.0,
                "predicted_collision_penalty":0.0}
        def _context_key(self, _features): return "context"
        def register_external_selection(self, *_args): pass
        def discard_pending_outcome(self): pass
    class Lifecycle:
        def observe(self, *_a, **_k): return SimpleNamespace(state="active", action=None,
            control_required=False, evidence=(), source_recognition=None, transition=None)
        def reset(self): pass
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
        await policy.finish_episode()
        return first,second,third
    first,second,third=asyncio.run(run())
    assert first.controller_id == "lumine2-cpu-arbitration"
    assert second.controller_id == "lumine2"
    assert second.candidate_id == "lum"
    assert third.controller_id == "lumine2-cpu-arbitration"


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
                "eligible": True, "rejection_penalty": 0.0,
                "predicted_collision_penalty":0.0}

    class Lifecycle:
        def observe(self, *_args, **_kwargs): return SimpleNamespace(state="active", action=None,
            control_required=False, evidence=(), source_recognition=None, transition=None)

    lumine = Lumine()
    policy = Lumine2CPUPolicy(lumine=lumine, explorer=Explorer(), lifecycle=Lifecycle())
    policy._allowed_keys = {"A"}
    # Keep synthetic screenshot captures in the monotonic past: the request
    # scheduler correctly rejects observations timestamped in the future.
    capture_base = time.monotonic() - 1.0
    def observation(index):
        return SimpleNamespace(observation_id=f"ep:{index}", episode_id="ep", scene_id="scene",
            t=index * .2, captured_at_monotonic_s=capture_base + index * .2,
            public_info={"controls":"Press A to move"}, visual_frame=object())

    async def run():
        first = await policy.decide(observation(1))
        await lumine.started.wait()
        second = await policy.decide(observation(2))
        lumine.release.set()
        await policy._lumine_task
        lumine.started.clear()
        third = await policy.decide(observation(3))
        await lumine.started.wait()
        return first, second, third

    first, second, third = asyncio.run(run())
    expected = [{"action":"press_key", "key":"A"}]
    assert first.decision.plan.actions == expected
    assert second.decision.plan.actions == expected
    assert lumine.calls == 2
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

    capture = time.monotonic() - 1.0
    observation = SimpleNamespace(observation_id="ep:11", episode_id="ep", scene_id="scene",
        t=2.2, captured_at_monotonic_s=capture,
        public_info={"controls":"Press A to move"}, visual_frame=object())
    policy = Lumine2CPUPolicy(lumine=Lumine(), explorer=Explorer(), lifecycle=Lifecycle())
    policy._allowed_keys = {"A"}

    async def run():
        await policy.decide(observation)
        await policy._lumine_task
        next_observation = SimpleNamespace(**{**vars(observation), "observation_id":"ep:12",
            "captured_at_monotonic_s":capture + .2, "t":2.4})
        return await policy.decide(next_observation)

    proposal = asyncio.run(run())
    assert proposal.controller_id == "lumine2-cpu-arbitration"
    assert proposal.decision.plan.actions == [{"action":"press_key", "key":"A"}]
    reasons = [item["reason"] for item in policy.last_trace["arbitration_outcomes"]]
    assert "selected" in reasons
    # Continuous inference can complete the successor request before this
    # assertion; each completed empty response is retained once.
    assert reasons.count("empty_action") >= 1
    assert reasons.count("selected") == 1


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
    spatial_entity = SimpleNamespace(track_id="target-1", viewport_position=(180, 150),
        estimated_speed_px_s=0.0)
    obs.scene_id = "scene"
    obs.captured_at_monotonic_s = 5.0
    policy._spatial_result = SimpleNamespace(snapshot=SimpleNamespace(timestamp_s=5.0,
        observation_id="ep:9", episode_id="ep", scene_id="scene",
        entities={"target-1":spatial_entity}))
    assert not policy._lumine_proposal_grounded(proposal(click), obs)
    spatial_entity.viewport_position = (42, 52)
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
    obs.public_info["controls"] = "Click a visible object to interact"
    obs.visual_results["targets"] = [{"visible": True, "observation_id": "ep:1",
        "x": 44, "y": 55}]
    policy._rank_visual_mouse_candidate(obs)
    assert not explorer.candidates


def test_lumine_scoring_preserves_all_six_native_slices():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Explorer:
        _last_features = None
        def _context_key(self, _features):
            return "ctx|active"
        def score_external_candidate(self, candidate, _context):
            self.scored = candidate
            return {"candidate_id": "id", "final_score": 1.0, "eligible": True}

    steps = [
        {"keys": ["ArrowLeft"], "buttons": [], "dx": -5, "dy": 1,
         "x": 90, "y": 51, "wheel": 0, "duration_ms": 33},
        {"keys": [], "buttons": ["left"], "dx": 0, "dy": 4,
         "x": 90, "y": 55, "wheel": 0, "duration_ms": 66},
        {"keys": ["Space"], "buttons": ["right"], "dx": 2, "dy": 0,
         "x": 92, "y": 55, "wheel": -1, "duration_ms": 99},
        {"keys": [], "buttons": [], "dx": 0, "dy": 0,
         "x": 92, "y": 55, "wheel": 0, "duration_ms": 33},
        {"keys": ["ArrowUp"], "buttons": [], "dx": 0, "dy": -2,
         "x": 92, "y": 53, "wheel": 0, "duration_ms": 33},
        {"keys": [], "buttons": ["middle"], "dx": 1, "dy": 0,
         "x": 93, "y": 53, "wheel": 2, "duration_ms": 33},
    ]
    proposal = SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[{
        "action": "lumine_chunk", "steps": steps, "mouse_endpoint": (93, 53),
        "release_at_end": False}])) )
    explorer = Explorer()
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=explorer, lifecycle=SimpleNamespace())

    policy._lumine_score_candidate(proposal, SimpleNamespace(observation_id="ep:1",
        visual_results={"targets": []}))

    assert explorer.scored["steps"] == steps
    assert explorer.scored["mouse_endpoint"] == (93, 53)
    assert explorer.scored["release_at_end"] is False


def test_absolute_mouse_destination_has_direction_from_confirmed_pointer():
    from harnesses.base import HarnessObservation
    from harnesses.cpu.adaptive_explorer import AdaptiveExplorer, ExplorerConfig

    explorer = AdaptiveExplorer(ExplorerConfig())
    explorer._last_observation = HarnessObservation(step_index=0, t=0.0,
        held_state={"pointer": (50, 50)})
    right = explorer._semantic_action_id({"action": "mouse_move", "x": 80, "y": 52})
    left = explorer._semantic_action_id({"action": "mouse_move", "x": 20, "y": 52})

    assert right != left


def test_blocked_movement_penalizes_timing_without_blacklisting_direction():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class FakeLumine:
        metrics = {}; trace_writer = None

    class FakeExplorer:
        candidates = [
            {"action": "press_key", "key": "ArrowRight", "duration_ms": 100},
            {"action": "press_key", "key": "ArrowRight", "duration_ms": 500},
        ]
        @staticmethod
        def _action_id(index, action):
            return f"candidate-{index}-{action['duration_ms']}"
        def set_effect_preferences(self, preferences):
            self.effect_preferences = preferences

    policy = Lumine2CPUPolicy(lumine=FakeLumine(), explorer=FakeExplorer(), lifecycle=None)
    entity = lambda x, observation: SimpleNamespace(
        world_position=(x, 30), source_observation_id=observation, confidence=.95)
    policy._spatial_last_snapshot = SimpleNamespace(episode_id="ep", scene_id="scene",
        timestamp_s=10.0, player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:1", entities={"player": entity(20, "ep:1")})
    policy._spatial_input_history = [{"input_dispatch_monotonic_s": 10.5,
        "action": {"action": "press_key", "key": "ArrowRight", "duration_ms": 100},
        "candidate_id": "short-right"}]
    current = SimpleNamespace(episode_id="ep", scene_id="scene", timestamp_s=11.0,
        player_track_id="player", player_identity_confidence=.95,
        observation_id="ep:2", entities={"player": entity(20, "ep:2")})

    result = policy._apply_spatial_effect(current)

    assert result["outcome"] == "movement_blocked_or_unresponsive"
    assert policy._spatial_direction_effects["right"] < 0
    assert policy.explorer.effect_preferences["candidate-0-100"] < 0
    assert policy.explorer.effect_preferences["candidate-1-500"] < 0
    assert policy.explorer.effect_preferences["candidate-0-100"] < policy.explorer.effect_preferences["candidate-1-500"]


def test_lumine_proposal_age_uses_source_screenshot_capture_not_response_time():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Explorer:
        _last_signal = SimpleNamespace(new_evidence=True, stagnated=False)
        assessor = SimpleNamespace(last_features=None)
        candidates = []
        last_selection_scores = []
        async def decide(self, _observation, **_kwargs):
            return SimpleNamespace()
        def select_from_assessment(self, _observation):
            return None

    class Lifecycle:
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="active", action=None, control_required=False,
                evidence=(), source_recognition=None, transition=None)

    proposal = SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
        plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[]}])) )
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=Explorer(), lifecycle=Lifecycle())
    policy._cached_lumine_proposals = [(proposal, {
        "proposal_id":"p1", "observation_id":"ep:10", "episode_id":"ep",
        "scene_id":"scene", "source_screenshot_capture_monotonic_s":10.0,
        "gameplay_attempt_id":"ep:1", "inference_completed_monotonic_s":time.monotonic(),
        "proposal_deadline_monotonic_s":time.monotonic() + 100})]
    policy._gameplay_attempt_id = "ep:1"
    observation = SimpleNamespace(observation_id="ep:20", episode_id="ep",
        scene_id="scene", t=12.1, captured_at_monotonic_s=12.1,
        public_info={"controls":"Press A to move"}, visual_frame=object())

    asyncio.run(policy.decide(observation, submit_lumine=False))

    assert any(row.get("proposal_id") == "p1" and row.get("reason") == "expired"
        and row.get("proposal_age_s") == pytest.approx(2.1)
        for row in policy.last_trace["arbitration_outcomes"])


def test_empty_grounded_pool_refreshes_current_visual_exploration_candidates():
    from agents.lumine2_cpu import Lumine2CPUPolicy

    class Explorer:
        candidates = []
        last_selection_scores = []
        refreshed = False
        def update_visual_candidates(self, entities, **kwargs):
            self.refreshed = True
            assert kwargs["lifecycle_state"] == "active"
            assert kwargs["timestamp_s"] == 4.0
            assert entities[0]["source_observation_id"] == "ep:3"
            self.candidates[:] = [{"action":"press_key", "key":"W"}]
            self.last_selection_scores[:] = [{"candidate_id":"explore-w",
                "eligible":True, "final_score":.2}]
        def _action_id(self, _index, _action): return "explore-w"
        def select_from_assessment(self, _observation):
            return SimpleNamespace(controller_id="cpu", candidate_id="explore-w",
                decision=SimpleNamespace(plan=SimpleNamespace(actions=self.candidates)))

    explorer = Explorer()
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=explorer, lifecycle=None)
    policy._allowed_keys = {"W"}
    entity = SimpleNamespace(track_id="target-1", semantic_role="target",
        viewport_position=(30, 40), velocity=(0, 0), confidence=.9,
        source_timestamp_s=3.9, source_observation_id="ep:3")
    snapshot = SimpleNamespace(timestamp_s=3.9, episode_id="ep", scene_id="scene",
        observation_id="ep:3", entities={"target-1":entity}, player_track_id=None,
        player_identity_confidence=0.0)
    policy._spatial_result = SimpleNamespace(snapshot=snapshot, navigation={})
    observation = SimpleNamespace(observation_id="ep:4", episode_id="ep", scene_id="scene",
        captured_at_monotonic_s=4.0, public_info={"controls":"Press W to move"},
        visual_frame=object())

    selected = policy._refresh_exploration_candidates(observation)

    assert explorer.refreshed
    assert selected.candidate_id == "explore-w"
    assert selected.decision.plan.actions == explorer.candidates


def test_monitor_refreshes_spatial_candidates_before_selecting_cpu_action(monkeypatch):
    from agents.lumine2_cpu import Lumine2CPUPolicy

    events = []
    candidate = SimpleNamespace(candidate_id="cpu-direction",
        decision=SimpleNamespace(plan=SimpleNamespace(actions=[{
            "action": "press_key", "key": "ArrowRight"}])) )

    class Explorer:
        controller_id = "cpu-adaptive-explorer-v2"
        _last_signal = SimpleNamespace(new_evidence=False, stagnated=False)
        assessor = SimpleNamespace(last_features=None)
        last_visual_candidate_diagnostics = {}
        candidates = [{"action": "press_key", "key": "ArrowRight"}]
        last_selection_scores = []
        navigation_direction = None
        def update_visual_candidates(self, _entities, **kwargs):
            events.append("refresh")
            self.navigation_direction = kwargs.get("navigation_direction")
        async def decide(self, _observation, **_kwargs): return SimpleNamespace()
        def select_from_assessment(self, _observation):
            events.append("select")
            return candidate

    class Lifecycle:
        def observe(self, *_args, **_kwargs):
            return SimpleNamespace(state="active", action=None, control_required=False,
                evidence=(), source_recognition=None, transition=None)

    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=Explorer(), lifecycle=Lifecycle())
    policy._spatial_result = SimpleNamespace(snapshot=None,
        navigation={"direction": "right", "target_role": "frontier", "path": [(0, 0), (1, 0)]})
    policy._update_visual_mouse_targets = lambda _observation: (None, [])
    policy._spatial_image = lambda _observation: None
    policy._update_spatial_state = lambda *_args: None
    policy._build_lifecycle_decision = lambda *_args: SimpleNamespace(state="active",
        action=None, evidence=(), source_recognition=None, transition=None)
    policy._highest_ranked_grounded_candidate = lambda _observation, selected: selected
    policy._candidate_grounded = lambda *_args: True
    policy._visual_progress = lambda *_args, **_kwargs: False
    policy._repeated_ineffective_lumine_action = lambda *_args, **_kwargs: False
    policy._intentional_lumine_wait = lambda *_args: False
    policy._set_owner = lambda *_args: False
    policy._emit = lambda *_args: None
    observation = SimpleNamespace(observation_id="ep:1", episode_id="ep", scene_id="scene",
        t=1.0, public_info={"controls": "Arrow keys move"}, visual_frame=object())

    asyncio.run(policy._monitor(observation))

    assert events == ["refresh", "select"]
    assert policy.explorer.navigation_direction == "right"


@pytest.mark.parametrize(("cpu_grounded", "cpu_eligible", "cpu_penalty", "lumine_eligible",
                          "lumine_penalty", "expected_source"), [
    (True, True, 0.0, False, 0.9, "lumine2"),
    (True, False, 0.8, False, 0.1, "lumine2"),
    (False, False, 0.8, False, 0.1, "lumine2"),
])
def test_fresh_grounded_lumine_proposal_bypasses_learned_eligibility(
        cpu_grounded, cpu_eligible, cpu_penalty, lumine_eligible, lumine_penalty,
        expected_source):
    from agents.lumine2_cpu import Lumine2CPUPolicy
    cpu_action = {"action":"press_key", "key":"A"}
    lumine_action = {"action":"lumine_chunk", "steps":[
        {"keys":["A"], "buttons":[], "wheel":0, "x":100, "y":100} for _ in range(6)]}
    cpu_candidate = SimpleNamespace(candidate_id="cpu-id", candidate_eligible=cpu_eligible,
        candidate_rejection_penalty=cpu_penalty, decision=SimpleNamespace(
            plan=SimpleNamespace(actions=[cpu_action])))
    proposal = SimpleNamespace(controller_id="lumine2", episode_id="ep", decision=SimpleNamespace(
        plan=SimpleNamespace(actions=[lumine_action])))
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(candidates=[cpu_action, {"action":"press_key", "key":"B"}],
            last_selection_scores=[{"candidate_id":"cpu-id", "eligible":cpu_eligible,
                "rejection_penalty":cpu_penalty, "final_score":1.0},
                {"candidate_id":"cpu-other", "eligible":cpu_eligible,
                    "rejection_penalty":cpu_penalty, "final_score":.5}],
            _action_id=lambda index, _action: ("cpu-id", "cpu-other")[index]),
        lifecycle=SimpleNamespace())
    policy._decision_lifecycle = {"state":"active"}
    async def monitor(_observation): return None
    policy._monitor = monitor
    policy._candidate_for_observation = lambda _observation: cpu_candidate
    policy._candidate_grounded = lambda _action, _observation: cpu_grounded
    policy._lumine_proposal_grounded = lambda _proposal, _observation: True
    policy._lumine_score_candidate = lambda _proposal, _observation: {
        "candidate_id":"lumine-id", "final_score":100.0, "eligible":lumine_eligible,
        "rejection_penalty":lumine_penalty, "predicted_collision_penalty":0.0}
    capture = time.monotonic()
    policy._cached_lumine_proposals = [(proposal, {"proposal_id":"l1",
        "request_id":"r1",
        "observation_id":"ep:1", "episode_id":"ep", "scene_id":"scene",
        "gameplay_attempt_id":"ep:1", "source_screenshot_capture_monotonic_s":capture,
        "proposal_deadline_monotonic_s":capture+2,
        "inference_completed_monotonic_s":capture+.1})]
    policy._gameplay_attempt_id = "ep:1"
    observation = SimpleNamespace(observation_id="ep:1", episode_id="ep", scene_id="scene",
        captured_at_monotonic_s=capture+.1, public_info={}, visual_frame=object())

    selected = asyncio.run(policy.decide(observation, submit_lumine=False))

    assert ("lumine2" if selected.controller_id == "lumine2" else "cpu") == expected_source
    outcomes = policy.last_trace["arbitration_outcomes"]
    assert len([row for row in outcomes if row.get("candidate_source") == "cpu"]) == 2
    assert {row["candidate_id"] for row in outcomes
        if row.get("candidate_source") == "cpu"} == {"cpu-id", "cpu-other"}
    cpu_rows = [row for row in outcomes if row.get("candidate_source") == "cpu"]
    assert sum(bool(row["selected"]) for row in cpu_rows) == int(expected_source == "cpu")
    lumine_rows = [row for row in outcomes if row.get("candidate_source") == "lumine2"]
    assert len(lumine_rows) == 1
    assert bool(lumine_rows[0]["selected"]) == (expected_source == "lumine2")


def test_lifecycle_transition_invalidates_pending_result_and_next_attempt_id_changes():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(), lifecycle=None)
    policy._spatial_lifecycle_state = "active"
    policy._gameplay_attempt_counter = 1
    policy._gameplay_attempt_episode_id = "ep"
    policy._gameplay_attempt_id = "ep:1"
    policy._lumine_task_meta = {"gameplay_attempt_id":"ep:1"}

    policy._update_gameplay_attempt("success", "ep")
    assert policy._lumine_task_meta["invalidated"] is True
    assert policy._lumine_task_meta["invalidation_reason"] == "lifecycle_transition"
    policy._spatial_lifecycle_state = "success"
    next_attempt = policy._update_gameplay_attempt("active", "ep")

    assert next_attempt == "ep:2"


def test_future_screenshot_timestamp_cannot_make_lumine_proposal_fresh():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    proposal = SimpleNamespace(controller_id="lumine2", episode_id="ep", decision=SimpleNamespace(
        plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[{}] * 6}])))
    cpu_action = {"action":"press_key", "key":"A"}
    cpu = SimpleNamespace(candidate_id="cpu", candidate_eligible=True,
        decision=SimpleNamespace(plan=SimpleNamespace(actions=[cpu_action])))
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(candidates=[cpu_action], last_selection_scores=[]), lifecycle=None)
    policy._decision_lifecycle = {"state":"active"}
    policy._gameplay_attempt_id = "ep:1"
    policy._monitor = lambda _obs: _async_none()
    policy._candidate_for_observation = lambda _obs: cpu
    policy._candidate_grounded = lambda *_args: True
    policy._lumine_proposal_grounded = lambda *_args: True
    policy._lumine_score_candidate = lambda *_args: {"candidate_id":"l","final_score":2.0,
        "eligible":True,"rejection_penalty":0.0,"predicted_collision_penalty":0.0}
    policy._cached_lumine_proposals = [(proposal, {"proposal_id":"future",
        "observation_id":"ep:1", "episode_id":"ep", "scene_id":"s",
        "gameplay_attempt_id":"ep:1", "source_screenshot_capture_monotonic_s":3.0})]
    observation = SimpleNamespace(observation_id="ep:2", episode_id="ep", scene_id="s", t=1.0,
        captured_at_monotonic_s=2.0, public_info={}, visual_frame=object())

    selected = asyncio.run(policy.decide(observation, submit_lumine=False))

    assert selected.controller_id != "lumine2"
    assert any(row.get("proposal_id") == "future" and
        row.get("reason") == "proposal_timestamp_out_of_order"
        for row in policy.last_trace["arbitration_outcomes"])


def test_inflight_result_from_prior_attempt_is_drained_but_never_arbitrated():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    proposal = SimpleNamespace(controller_id="lumine2", episode_id="ep", decision=SimpleNamespace(
        plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[{}] * 6}])))
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(candidates=[], last_selection_scores=[]), lifecycle=None)
    policy._decision_lifecycle = {"state":"active"}
    policy._gameplay_attempt_id = "ep:2"
    policy._lumine_task_meta = {"request_id":"old-request", "proposal_id":"old", "observation_id":"ep:1",
        "episode_id":"ep", "scene_id":"s", "gameplay_attempt_id":"ep:1",
        "source_screenshot_capture_monotonic_s":1.0, "invalidated":True,
        "invalidation_reason":"lifecycle_transition"}
    policy._monitor = lambda _obs: _async_none()
    observation = SimpleNamespace(observation_id="ep:3", episode_id="ep", scene_id="s", t=2.0,
        captured_at_monotonic_s=2.0, public_info={}, visual_frame=object())

    async def run():
        future = asyncio.get_running_loop().create_future()
        future.set_result(proposal)
        policy._lumine_task = future
        return await policy.decide(observation, submit_lumine=False)

    selected = asyncio.run(run())

    assert selected.controller_id == "lumine2-cpu-idle"
    assert policy._cached_lumine_proposals == []
    assert any(row.get("proposal_id") == "old" and
        row.get("reason") == "lifecycle_transition" and row.get("selected_source") == "idle"
        for row in policy.last_trace["arbitration_outcomes"])


def test_hard_grounding_failure_cannot_enter_recoverable_penalty_fallback():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    proposal = SimpleNamespace(controller_id="lumine2", episode_id="ep", decision=SimpleNamespace(
        plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[{}] * 6}])))
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(candidates=[], last_selection_scores=[]), lifecycle=None)
    policy._decision_lifecycle = {"state":"active"}
    policy._gameplay_attempt_id = "ep:1"
    policy._monitor = lambda _obs: _async_none()
    policy._candidate_for_observation = lambda _obs: None
    policy._lumine_proposal_grounded = lambda *_args: False
    policy._lumine_score_candidate = lambda *_args: {"candidate_id":"bad", "final_score":1e9,
        "eligible":False, "rejection_penalty":0.0,"predicted_collision_penalty":0.0}
    policy._cached_lumine_proposals = [(proposal, {"request_id":"bad-request", "proposal_id":"bad", "observation_id":"ep:1",
        "episode_id":"ep", "scene_id":"s", "gameplay_attempt_id":"ep:1",
        "source_screenshot_capture_monotonic_s":1.0,
        "proposal_deadline_monotonic_s":time.monotonic()+2,
        "inference_completed_monotonic_s":time.monotonic()})]
    observation = SimpleNamespace(observation_id="ep:2", episode_id="ep", scene_id="s", t=1.1,
        captured_at_monotonic_s=1.1, public_info={}, visual_frame=object())

    selected = asyncio.run(policy.decide(observation, submit_lumine=False))

    assert selected.controller_id == "lumine2-cpu-idle"
    row = next(row for row in policy.last_trace["arbitration_outcomes"]
        if row.get("proposal_id") == "bad")
    assert row["reason"] == "grounding_failure"
    assert row["selected_source"] == "idle"
    assert row["selected"] is False


async def _async_none():
    return None


def test_grounded_exploration_fallback_runs_when_both_candidate_pools_are_empty():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    action = {"action":"press_key", "key":"W"}
    candidate = SimpleNamespace(controller_id="cpu", candidate_id="explore",
        candidate_eligible=True, decision=SimpleNamespace(plan=SimpleNamespace(actions=[action])))
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(candidates=[], last_selection_scores=[]), lifecycle=None)
    policy._monitor = lambda _obs: _async_none()
    policy._candidate_for_observation = lambda _obs: None
    policy._refresh_exploration_candidates = lambda _obs: candidate
    policy._candidate_grounded = lambda *_args: True
    policy._decision_lifecycle = {"state":"active"}
    observation = SimpleNamespace(observation_id="ep:2", episode_id="ep", scene_id="s", t=1.0,
        captured_at_monotonic_s=1.0, public_info={}, visual_frame=object())

    selected = asyncio.run(policy.decide(observation, submit_lumine=False))

    assert selected.controller_id.startswith("lumine2-cpu")
    assert selected.decision.plan.actions == [action]
    assert policy.last_trace["selected_action"] == action


def test_lumine_arbitration_reports_actual_winner_for_all_proposals():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    def proposal(action):
        return SimpleNamespace(controller_id="lumine2", episode_id="ep", decision=SimpleNamespace(
            plan=SimpleNamespace(actions=[action])))
    first = proposal({"action":"lumine_chunk", "label":"first", "steps":[{}] * 6})
    second = proposal({"action":"lumine_chunk", "label":"second", "steps":[{}] * 6})
    cpu_action = {"action":"press_key", "key":"A"}
    cpu = SimpleNamespace(candidate_id="cpu", candidate_eligible=True,
        decision=SimpleNamespace(plan=SimpleNamespace(actions=[cpu_action])))
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(candidates=[cpu_action], last_selection_scores=[]), lifecycle=None)
    policy._monitor = lambda _obs: _async_none()
    policy._candidate_for_observation = lambda _obs: cpu
    policy._candidate_grounded = lambda *_args: True
    policy._lumine_proposal_grounded = lambda *_args: True
    policy._lumine_score_candidate = lambda proposal, _obs: {"candidate_id":proposal.decision.plan.actions[0]["label"],
        "final_score":2.0 if proposal is first else 1.0, "eligible":True,"rejection_penalty":0.0,
        "predicted_collision_penalty":0.0}
    def meta(proposal_id): return {"request_id":f"request-{proposal_id}", "proposal_id":proposal_id, "observation_id":"ep:1",
        "episode_id":"ep", "scene_id":"s", "gameplay_attempt_id":"ep:1",
        "source_screenshot_capture_monotonic_s":1.0,
        "proposal_deadline_monotonic_s":time.monotonic()+2,
        "inference_completed_monotonic_s":time.monotonic()}
    policy._cached_lumine_proposals = [(first, meta("p1")), (second, meta("p2"))]
    policy._gameplay_attempt_id = "ep:1"
    observation = SimpleNamespace(observation_id="ep:2", episode_id="ep", scene_id="s", t=1.1,
        captured_at_monotonic_s=1.1, public_info={}, visual_frame=object())

    asyncio.run(policy.decide(observation, submit_lumine=False))

    outcomes = [row for row in policy.last_trace["arbitration_outcomes"]
        if row.get("candidate_source") == "lumine2"]
    assert len(outcomes) == 2
    assert sum(bool(row.get("selected")) for row in outcomes) == 1
    assert {row.get("selected_source") for row in outcomes} == {"lumine2"}
    assert all(row.get("winner_action") is not None for row in outcomes)


def test_lumine_spatial_cache_is_invalidated_for_stale_or_changed_context():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(), lifecycle=None)
    result = SimpleNamespace(snapshot=SimpleNamespace(episode_id="ep", scene_id="s",
        observation_id="o1", timestamp_s=10.0))
    policy._spatial_result = result
    assert not policy._spatial_result_is_fresh(SimpleNamespace(episode_id="ep", scene_id="s",
        observation_id="o2", captured_at_monotonic_s=10.7))
    assert policy._spatial_result is None
    policy._spatial_result = result
    assert not policy._spatial_result_is_fresh(SimpleNamespace(episode_id="ep", scene_id="other",
        observation_id="o3", captured_at_monotonic_s=10.1))
    assert policy._spatial_result is None


def test_lumine_spatial_handoff_preserves_actual_track_quality_and_gates_player_identity():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    player = SimpleNamespace(track_id="p", semantic_role="player", viewport_position=(20, 20),
        velocity=(1, 0), confidence=.8, tracking_confidence=.7,
        tracking_freshness_s=.2, missed_observations=2,
        source_observation_id="o1", source_timestamp_s=10.0)
    snapshot = SimpleNamespace(episode_id="ep", scene_id="s", observation_id="o1",
        timestamp_s=10.0, entities={"p":player}, player_track_id="p",
        player_identity_confidence=.5)
    captured = {}
    class Explorer:
        candidates=[]
        def update_visual_candidates(self, rows, **kwargs):
            captured["rows"], captured["kwargs"] = rows, kwargs
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=Explorer(), lifecycle=None)
    policy._spatial_result = SimpleNamespace(snapshot=snapshot, navigation={})
    policy._visual_tracker_episode_id = "ep"
    policy._visual_track_quality["p"] = {"tracking_confidence":.7,
        "tracking_freshness_s":.2, "missed_observations":2,
        "episode_id":"ep", "scene_id":"s"}
    policy._visual_target_tracker = SimpleNamespace(update=lambda *_a, **_k: [])
    policy._spatial_image = lambda _obs: object()
    observation = SimpleNamespace(episode_id="ep", scene_id="s", observation_id="o2",
        captured_at_monotonic_s=10.2, public_info={}, screenshot_path=None, visual_frame=None)
    policy._refresh_exploration_candidates(observation, select_after_refresh=False)
    row = captured["rows"][0]
    assert row["missed_observations"] == 2
    assert row["tracking_confidence"] == .7
    assert row["tracking_freshness_s"] == .2
    assert captured["kwargs"]["spatial_control"] is False


def test_lumine_submission_obeys_capture_and_remaining_gameplay_deadline():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    now = time.monotonic()
    class Lumine:
        metrics={}; trace_writer=None; timeout=60.0
        def __init__(self): self.calls=[]
        async def decide_with_deadline(self, observation, *, timeout_s, request_id):
            self.calls.append((observation.observation_id, timeout_s))
    lumine = Lumine()
    policy = Lumine2CPUPolicy(lumine=lumine, explorer=SimpleNamespace(), lifecycle=None)
    policy._decision_lifecycle = {"state":"active"}
    policy._gameplay_attempt_id = "ep:1"
    expired = SimpleNamespace(observation_id="expired", episode_id="ep", scene_id="s",
        captured_at_monotonic_s=now, public_info={"remaining_time_s":0})
    async def run():
        policy._submit_lumine_if_due(expired, submit_lumine=True, now=now)
        assert not lumine.calls
        live = SimpleNamespace(observation_id="live", episode_id="ep", scene_id="s",
            captured_at_monotonic_s=now, public_info={"remaining_time_s":.1})
        policy._submit_lumine_if_due(live, submit_lumine=True, now=now)
        await policy._lumine_task
        assert lumine.calls[0][1] <= .1
    asyncio.run(run())


def test_lumine_successful_proposals_have_unique_attempt_and_proposal_ids():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Lumine:
        metrics={}; trace_writer=None; timeout=2.0
        async def decide_with_deadline(self, _observation, *, timeout_s, request_id):
            return SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[
                {"action":"lumine_chunk", "steps":[{}]*6}])))
    policy = Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(), lifecycle=None)
    policy.lumine = Lumine()
    policy._decision_lifecycle = {"state":"active"}
    policy._gameplay_attempt_id = "ep:1"
    now = time.monotonic()
    async def run():
        ids=[]
        for index in range(2):
            captured=time.monotonic()
            observation=SimpleNamespace(observation_id=f"o{index+1}",episode_id="ep",scene_id="s",
                captured_at_monotonic_s=captured,public_info={"remaining_time_s":2})
            policy._submit_lumine_if_due(observation,submit_lumine=True,now=captured)
            request_id=policy._lumine_task_meta["request_id"]
            await policy._lumine_task
            await asyncio.sleep(0)
            policy._harvest_lumine_request(observation,now=time.monotonic())
            proposal,meta=policy._cached_lumine_proposals[-1]
            ids.append((request_id,meta["proposal_id"],meta["observation_id"]))
        return ids
    ids=asyncio.run(run())
    assert ids[0][0] != ids[1][0]
    assert ids[0][1] != ids[1][1]
    assert ids[0][0] != ids[0][2] and ids[1][0] != ids[1][2]


def test_lumine_cached_proposal_eviction_emits_request_and_proposal_ids():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    class Trace:
        def __init__(self): self.events=[]
        def emit(self, kind, payload, **_kwargs): self.events.append((kind,payload))
    trace=Trace()
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(), lifecycle=None)
    policy.trace_writer=trace
    policy._cached_lumine_proposals=[(object(), {"request_id":f"req-{i}", "proposal_id":f"p-{i}"})
        for i in range(8)]
    policy._cache_lumine_proposal(object(), {"request_id":"req-new", "proposal_id":"p-new"},
        SimpleNamespace(observation_id="o", t=1))
    eviction=next(payload for kind,payload in trace.events
        if kind == "lumine_cpu.arbitration" and payload.get("reason") == "proposal_cache_eviction")
    assert eviction["request_id"] == "req-0" and eviction["proposal_id"] == "p-0"


def test_lumine_scoring_failure_cannot_make_proposal_execution_eligible():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    proposal=SimpleNamespace(controller_id="lumine2", decision=SimpleNamespace(
        plan=SimpleNamespace(actions=[{"action":"lumine_chunk", "steps":[{}]*6}])))
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(candidates=[], last_selection_scores=[]), lifecycle=None)
    policy._lumine_score_candidate=lambda *_args: (_ for _ in ()).throw(RuntimeError("score failed"))
    row=policy._score_lumine_for_execution(proposal, SimpleNamespace())
    assert row["execution_eligible"] is False
    assert row["score_error"] == "RuntimeError: score failed"


def test_lumine_risk_must_be_explicitly_validated_before_execution():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    proposal=SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[
        {"action":"lumine_chunk", "steps":[{}]*6}])))
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={}, trace_writer=None),
        explorer=SimpleNamespace(), lifecycle=None)
    policy._lumine_score_candidate=lambda *_args: {"candidate_id":"candidate",
        "final_score":1.0, "eligible":True}
    row=policy._score_lumine_for_execution(proposal, SimpleNamespace())
    assert not row["execution_eligible"]
    assert row["execution_ineligibility_reason"] == "collision_risk_unavailable"


def test_lumine_route_progress_begins_only_for_the_final_cpu_winner_and_requires_dispatch_correlation():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    action={"action":"press_key", "key":"ArrowRight", "duration":.2}
    player=SimpleNamespace(track_id="p", viewport_position=(32.0,32.0),
        source_observation_id="o1", source_timestamp_s=10.0)
    snapshot=SimpleNamespace(observation_id="o1", episode_id="ep", scene_id="s",
        timestamp_s=10.0, player_track_id="p", player_identity_confidence=.9,
        entities={"p":player})
    navigation={"source_observation_id":"o1", "direction":"right",
        "path":[(1,1),(2,1)], "target_role":"objective"}
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=SimpleNamespace(),lifecycle=None)
    policy._spatial_result=SimpleNamespace(snapshot=snapshot,navigation=navigation,
        grid={"cell_size_px":32})
    obs=SimpleNamespace(observation_id="o1",episode_id="ep",scene_id="s",
        captured_at_monotonic_s=10.0)
    assert policy._start_route_progress_for_winner(obs,action,"route-candidate")
    pending=policy.route_progress.pending
    assert pending["candidate_id"] == "route-candidate"
    assert pending["require_execution_correlation"] is True
    wrong=[{"action":action,"source_observation_id":"o0","execution_id":"wrong",
        "candidate_id":"route-candidate","input_dispatch_monotonic_s":10.05}]
    later=SimpleNamespace(observation_id="o2",episode_id="ep",scene_id="s",
        timestamp_s=10.3,player_track_id="p",player_identity_confidence=.9,
        entities={"p":SimpleNamespace(viewport_position=(64,32),
            source_observation_id="o2",source_timestamp_s=10.3)})
    assert policy.route_progress.observe(later,timestamp_s=10.3,input_events=wrong) is None
    correct=[{"action":action,"source_observation_id":"o1","execution_id":"exec",
        "candidate_id":"route-candidate","input_dispatch_monotonic_s":10.05}]
    outcome=policy.route_progress.observe(later,timestamp_s=10.3,input_events=correct)
    assert outcome["state"] == "reached" and outcome["execution_id"] == "exec"


def test_lumine_completed_request_is_harvested_before_lifecycle_early_return():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    proposal=SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[
        {"action":"lumine_chunk","steps":[{}]*6}])))
    policy=Lumine2CPUPolicy(lumine=SimpleNamespace(metrics={},trace_writer=None),
        explorer=SimpleNamespace(),lifecycle=None)
    policy._monitor=lambda _obs: _async_lifecycle_proposal(policy)
    now=time.monotonic()
    policy._lumine_task_meta={"request_id":"request-1","observation_id":"o1",
        "episode_id":"ep","scene_id":"s","gameplay_attempt_id":"ep:1",
        "source_screenshot_capture_monotonic_s":now,
        "proposal_deadline_monotonic_s":now+2}
    policy._gameplay_attempt_id="ep:1"
    policy._decision_lifecycle={"state":"menu","gameplay_attempt_id":"ep:1"}
    async def run():
        future=asyncio.get_running_loop().create_future(); future.set_result(proposal)
        policy._lumine_task=future
        obs=SimpleNamespace(observation_id="o2",episode_id="ep",scene_id="s",
            captured_at_monotonic_s=now+.1,public_info={})
        result=await policy.decide(obs,submit_lumine=False)
        assert result.controller_id == "lumine2-cpu-lifecycle"
        assert policy._lumine_task is None
    asyncio.run(run())
    assert any(row.get("request_id")=="request-1" and
        row.get("reason")=="lifecycle_inactive"
        for row in policy.last_trace["arbitration_outcomes"])


def test_lumine_successor_request_starts_from_latest_observation_without_cpu_selection():
    from agents.lumine2_cpu import Lumine2CPUPolicy
    proposal=SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=[
        {"action":"lumine_chunk","steps":[{}]*6}])))
    class Lumine:
        metrics={}; trace_writer=None; timeout=5.0
        def __init__(self):
            self.calls=[]; self.release=asyncio.Event(); self.second_release=asyncio.Event()
            self.second_started=asyncio.Event(); self.active=0
        async def decide(self, observation):
            self.active+=1
            assert self.active == 1, "Lumine requests must remain sequential"
            self.calls.append(observation.observation_id)
            try:
                if len(self.calls)==1: await self.release.wait()
                else:
                    self.second_started.set()
                    await self.second_release.wait()
                return proposal
            finally:
                self.active-=1
        async def finish_episode(self): pass
    lumine=Lumine()
    lifecycle=SimpleNamespace(reset=lambda: None)
    policy=Lumine2CPUPolicy(lumine=lumine,explorer=SimpleNamespace(),lifecycle=lifecycle)
    policy._decision_lifecycle={"state":"unknown"}
    policy._gameplay_attempt_id="ep:1"
    now=time.monotonic()
    first=SimpleNamespace(observation_id="o1",episode_id="ep",scene_id="s",
        captured_at_monotonic_s=now-.1,public_info={"remaining_time_s":10})
    latest=SimpleNamespace(observation_id="o2",episode_id="ep",scene_id="s",
        captured_at_monotonic_s=now,public_info={"remaining_time_s":10})
    async def run():
        policy._latest_observation=first
        policy._submit_lumine_if_due(first,submit_lumine=True,now=now)
        await asyncio.sleep(0)
        policy._latest_observation=latest
        lumine.release.set()
        await asyncio.wait_for(lumine.second_started.wait(),timeout=1)
        assert lumine.calls[:2] == ["o1","o2"]
        assert policy._lumine_task_meta["observation_id"] == "o2"
        lumine.second_release.set()
        await policy.finish_episode()
    asyncio.run(run())


async def _async_lifecycle_proposal(policy):
    policy._decision_lifecycle={"state":"menu","gameplay_attempt_id":"ep:1"}
    return SimpleNamespace(controller_id="lumine2-cpu-lifecycle",
        decision=SimpleNamespace(plan=SimpleNamespace(actions=[{"action":"wait"}])))


def test_lumine_lifecycle_proposal_preserves_source_and_arbitration_timestamps():
    from agents.gga_adapter import _dispatch_provenance
    event={"keys":["A"]}
    execution={"execution_id":"exec", "observation_id":"arbitration-o2",
        "request_id":"req", "proposal_id":"proposal", "candidate_id":"candidate",
        "proposal_source_observation_id":"source-o1",
        "proposal_source_capture_monotonic_s":10.0,
        "inference_started_monotonic_s":10.1,
        "inference_completed_monotonic_s":10.4,
        "arbitration_observation_id":"arbitration-o2",
        "arbitration_monotonic_s":10.5}
    row=_dispatch_provenance(event,{"action":"press_key","key":"A"},execution,
        0,0,10.6,1.0,"browser")
    assert row["source_observation_id"] == "arbitration-o2"
    assert row["proposal_source_observation_id"] == "source-o1"
    assert row["proposal_source_capture_monotonic_s"] == 10.0
    assert row["request_id"] == "req" and row["proposal_id"] == "proposal"
    assert row["arbitration_observation_id"] == "arbitration-o2"

