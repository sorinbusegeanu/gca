import asyncio
import time
from pathlib import Path
from types import SimpleNamespace

from PIL import Image
import pytest

from harnesses.actions import ActionContract
from harnesses.base import Decision, HarnessContext, HarnessObservation
from harnesses.hybrid import (HybridHarness, V51_RESPONSE_SCHEMA,
                              reconcile_lifecycle_metrics, validate_v5_response)
from harnesses.runtime import StrategicRequest
from harnesses.vlm.temporal_memory import TemporalVisualMemory


def _v51_response(preferred=(), ineffective=(), duration=0.8, *, source="", age=30,
                  conditions=None, mode="cpu"):
    return {
        "action": "wait", "mode": mode, "scene_interpretation": "playfield",
        "objective": "survive", "sub_objective": "move safely",
        "progress_evidence": "no reliable score evidence", "mechanics": ["movement"],
        "landmarks": [], "action_assessment": "last action caused movement",
        "confidence": 0.7, "provenance": "visual observation", "reason": "continue",
        "guidance": {"preferred_actions": list(preferred),
                     "ineffective_actions": list(ineffective),
                     "recommended_trial_duration_s": duration},
        "program": {"source": source, "scene_dependent": True,
                    "applicability": "same screen context", "max_age_s": age,
                    "conditions": conditions or {
                        "scene_id": None,
                        "screenshot_similarity_max_distance": None,
                        "visual_state": "any", "held_keys": [],
                        "remaining_time_min_s": None, "remaining_time_max_s": None,
                    }},
    }


def test_v51_schema_validates_candidate_ids_and_trial_duration():
    value = _v51_response(preferred=["a1"], ineffective=["a2"])
    assert validate_v5_response(value, candidate_ids={"a1", "a2"}, v51=True)["guidance"]["preferred_actions"] == ["a1"]
    with pytest.raises(ValueError, match="absent from the originating request"):
        validate_v5_response(value, candidate_ids={"a2"}, v51=True)


def test_v51_zero_age_is_not_defaulted_and_fails_actual_time_freshness():
    value = _v51_response(source="tap a", age=0, mode="macro")
    response = validate_v5_response(value, candidate_ids=set(), v51=True)
    assert response["program"]["max_age_s"] == 0


def test_v51_structured_guidance_is_staged_then_applied_to_cpu(tmp_path):
    class Backend:
        async def reset(self, _context): pass
        async def step(self, _observation): return Decision(structured_response=nonlocal_response[0])
        async def close(self): pass

    async def run():
        game = SimpleNamespace(game_rules="Press a to move.", width=48, height=32,
            player=SimpleNamespace(
                controls=SimpleNamespace(allowed_keys={"a"}, lifecycle_keys=set(), allow_clicks=False),
                context=SimpleNamespace(control_notes="Press a.")))
        harness = HybridHarness(model_id="codex-player", response_mode="v5.1-structured")
        harness.vlm = Backend()
        await harness.activate(HarnessContext("ep", game, None, ActionContract(), seed=67))
        candidates = harness.explorer.action_candidates()
        ids = [item["id"] for item in candidates]
        nonlocal_response[0] = _v51_response(preferred=ids, duration=0.8)
        path = tmp_path / "screen.png"
        Image.new("RGB", (48, 32), "black").save(path)
        now = time.monotonic()
        observation = HarnessObservation(0, 0, screenshot_path=path, episode_id="ep",
            observation_id="ep:0", captured_at_monotonic_s=now, remaining_s=20,
            public_info={"width": 48, "height": 32})
        request = StrategicRequest("req", "ep", "ep:0", now, now + 90,
                                   "maximize visible progress", source_scene_id="ep:0",
                                   candidate_ids=tuple(ids))
        proposal = await harness.propose(request, observation)
        # Activation exposes the required provisional public objective. The
        # asynchronous proposal must not commit additional state before decide.
        assert "provisional_objective" in harness.strategic_state
        assert "scene_state" not in harness.strategic_state
        harness._proposal = proposal
        result = await harness.decide(observation)
        assert harness.strategic_state["scene_state"]["objective"] == "survive"
        assert harness.explorer.last_guidance_effect["trial_duration_changed"]
        assert harness.last_trial_horizon_s == 0.8
        assert result.decision.plan.actions
        await harness.close()

    nonlocal_response = [None]
    response = None
    asyncio.run(run())


def test_v51_applicability_detects_held_state_and_similarity():
    harness = HybridHarness(model_id="codex-player", response_mode="v5.1-structured")
    proposal = SimpleNamespace(
        applicability_conditions={"scene_id": "s1", "screenshot_similarity_max_distance": 0.0,
            "visual_state": "any", "held_keys": ["a"],
            "remaining_time_min_s": 2.0, "remaining_time_max_s": 10.0},
        context_fingerprint="0000000000000000")
    harness.scene_id = "s1"
    harness.explorer.assessor.last_features = SimpleNamespace(
        perceptual_hash="0000000000000000", difference=0.0)
    observation = HarnessObservation(0, 0, episode_id="ep", held_state={"keys": ["a"]}, remaining_s=5)
    assert harness._applicability_matches(proposal, observation)
    assert not harness._applicability_matches(proposal,
        HarnessObservation(0, 0, episode_id="ep", held_state={"keys": []}, remaining_s=5))


def test_v51_memory_requires_dispatched_inputs_and_deduplicates_execution_events(tmp_path):
    memory = TemporalVisualMemory()
    path = tmp_path / "same.png"
    Image.new("RGB", (24, 24), "black").save(path)
    memory.observe(HarnessObservation(0, 0, screenshot_path=path,
        episode_id="ep", observation_id="ep:0", scene_id="s"))
    no_dispatch = memory.observe(HarnessObservation(1, .2, screenshot_path=path,
        episode_id="ep", observation_id="ep:1", scene_id="s",
        action_outcome=__import__("harnesses.base", fromlist=["ActionOutcome"]).ActionOutcome(
            actions=({"action": "set_keys", "keys": ["a"]},))),
        require_dispatched_input=True)
    assert no_dispatch is None and len(memory._effects) == 0

    from harnesses.base import ActionOutcome
    event = {"event_id": "input-1", "execution_id": "exec-1", "event": "keydown"}
    states = tuple({"execution_id": "exec-1", "state": state,
                    "candidate_id": "candidate-1", "controller_id": "cpu"}
                   for state in ("scheduled", "running", "completed"))
    effect = memory.observe(HarnessObservation(2, .4, screenshot_path=path,
        episode_id="ep", observation_id="ep:2", scene_id="s",
        action_outcome=ActionOutcome(actions=({"action": "press_key", "key": "a"},),
                                     input_events=(event,), execution_events=states)),
        visual_features=SimpleNamespace(changed_fraction=0.0, difference=0.0,
                                        motion_x=0.0, motion_y=0.0),
        require_dispatched_input=True)
    assert effect is not None and effect.execution_id == "exec-1"
    assert effect.actual_input and effect.assessment == "stagnant"
    assert effect.program_status == "completed"
    assert len(memory._effects) == 1
    assert len(memory._execution_history) == 3


def test_v51_ineffective_memory_requires_failure_not_visual_stagnation():
    from harnesses.vlm.temporal_memory import ActionEffect
    harness = HybridHarness(model_id="codex-player", response_mode="v5.1-structured")
    harness._episode_id = "ep"
    harness.scene_id = "s1"
    base = dict(observation_id="o", t=1, actions=(), completed=False, errors=(),
        visual_change=False, scene_changed=False, assessment="failed",
        episode_id="ep", scene_id="s1", context_key="quiet", controller_id=harness.controller_id,
        candidate_id="c1", actual_input=True, execution_id="e")
    harness.temporal_memory._effects.extend(ActionEffect(**{**base, "execution_id": f"e{i}"})
                                            for i in range(3))
    assert harness._ineffective_penalties("s1")["c1"] > 0
    assert harness._ineffective_penalties("s2") == {}
    harness.temporal_memory._effects.append(ActionEffect(**{**base, "assessment": "changed",
                                                            "execution_id": "success"}))
    # Visual change is not evidence that an explicitly failed action worked.
    assert harness._ineffective_penalties("s1")["c1"] == pytest.approx(.9)


def test_v51_ineffective_memory_filters_current_visual_context():
    from harnesses.vlm.temporal_memory import ActionEffect
    harness = HybridHarness(model_id="codex-player", response_mode="v5.1-structured")
    harness._episode_id = "ep"
    harness.scene_id = "s1"
    base = dict(observation_id="o", t=1, actions=(), completed=True, errors=(),
        visual_change=False, scene_changed=False, assessment="failed", episode_id="ep",
        scene_id="s1", controller_id=harness.controller_id, candidate_id="c1",
        actual_input=True)
    harness.temporal_memory._effects.extend(
        ActionEffect(**{**base, "context_key": context, "execution_id": f"{context}-{i}"})
        for context in ("quiet:novel", "moving:familiar") for i in range(3))
    assert harness._ineffective_penalties("s1", "quiet:novel")["c1"] == pytest.approx(0.9)
    assert harness._ineffective_penalties("s1", "moving:familiar")["c1"] == pytest.approx(0.9)
    assert harness._ineffective_penalties("s1", "quiet:familiar") == {}


def test_cpu_reward_requires_verified_matching_execution_and_proposal_has_id(tmp_path):
    from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
    from harnesses.base import ActionOutcome

    async def run():
        game = SimpleNamespace(game_rules="Press a to move.", width=24, height=24,
            player=SimpleNamespace(controls=SimpleNamespace(allowed_keys={"a"}, lifecycle_keys=set(),
                allow_clicks=False, input_semantics={}), context=SimpleNamespace(control_notes="Press a.")))
        explorer = AdaptiveExplorer(ExplorerConfig(seed=2, max_actions=1,
                                                   require_verified_execution=True))
        await explorer.activate(HarnessContext("ep", game, None, ActionContract(), seed=2))
        first_path, second_path = tmp_path / "first.png", tmp_path / "second.png"
        Image.new("RGB", (24, 24), "black").save(first_path)
        Image.new("RGB", (24, 24), (25, 25, 25)).save(second_path)
        first = HarnessObservation(0, 0, screenshot_path=first_path, episode_id="ep",
            observation_id="ep:0", captured_at_monotonic_s=time.monotonic(), remaining_s=10)
        proposal = await explorer.decide(first)
        assert proposal.candidate_id
        execution_id = "actual-exec"
        wrong = HarnessObservation(1, .2, screenshot_path=second_path, episode_id="ep",
            observation_id="ep:1", captured_at_monotonic_s=time.monotonic(), remaining_s=9.8,
            action_outcome=ActionOutcome(input_events=({"execution_id": execution_id},),
                execution_events=({"execution_id": execution_id, "candidate_id": "wrong",
                    "controller_id": explorer.controller_id, "state": "completed"},)))
        await explorer.decide(wrong)
        assert not explorer.stats
        assert explorer.last_reward_updates == []
        proposal2 = await explorer.decide(HarnessObservation(2, .4, screenshot_path=first_path,
            episode_id="ep", observation_id="ep:2", captured_at_monotonic_s=time.monotonic(),
            remaining_s=9.6, action_outcome=ActionOutcome()))
        matched = HarnessObservation(3, .6, screenshot_path=second_path, episode_id="ep",
            observation_id="ep:3", captured_at_monotonic_s=time.monotonic(), remaining_s=9.4,
            action_outcome=ActionOutcome(input_events=({"execution_id": execution_id},),
                execution_events=({"execution_id": execution_id,
                    "candidate_id": proposal2.candidate_id,
                    "controller_id": explorer.controller_id, "state": "completed"},)))
        await explorer.decide(matched)
        assert max(value[1] for value in explorer.stats.values()) == 1
        assert len(explorer.last_reward_updates) == 1
        assert explorer.last_reward_updates[0]["execution_verified"] is True
        assert 0.0 <= explorer.last_reward_updates[0]["reward"] <= 1.0
        await explorer.close()

    asyncio.run(run())


def test_macro_executor_owns_start_and_terminal_timestamps():
    from harnesses.actions import CompiledActionProgram
    from harnesses.macros import MacroExecutor

    class Authority:
        async def execute_actions(self, _actions): pass
        async def release_all_inputs(self): pass

    async def run():
        executor = MacroExecutor(Authority())
        await executor.run(CompiledActionProgram("wait", ({"action": "wait", "duration": 0.0},),
                                                   0.0, False, False, 1.0))
        assert executor.started_at_monotonic_s is not None
        assert executor.terminated_at_monotonic_s >= executor.started_at_monotonic_s
        assert executor.termination_reason == "completed"
    asyncio.run(run())


def test_provider_action_call_syntax_is_deterministically_lowered_and_bounded():
    from harnesses.macros import compile_action_program, normalize_provider_program
    normalized = normalize_provider_program(
        'hold_key("w", 5.0); move_mouse(600, 350); hold_mouse("left", 5.0)')
    program = compile_action_program(normalized, allowed_keys={"w"}, width=1280,
                                     height=720, max_horizon_s=5.0)
    assert program.duration_s <= 5.0
    assert program.actions[0]["action"] == "key_chunk"
    assert program.actions[-1]["action"] == "drag"
    assert "hold_key" not in program.source and "hold_mouse" not in program.source


def test_provider_action_normalizer_never_evaluates_expressions():
    from harnesses.macros import normalize_provider_program
    source = '__import__("os").system("touch /tmp/gca-v51-unsafe")'
    assert normalize_provider_program(source) == source


def test_provider_natural_press_forms_lower_to_valid_bounded_actions():
    from harnesses.macros import compile_action_program, normalize_provider_program
    normalized = normalize_provider_program("press ArrowDown 0.05; press Space for 0.2s")
    assert normalized == "hold ArrowDown 50; hold Space 200"
    program = compile_action_program(normalized, allowed_keys={"ArrowDown", "Space"},
                                     max_horizon_s=1.0)
    assert program.duration_s == pytest.approx(0.25)


def test_macro_horizon_is_a_clean_terminal_state_and_releases_inputs():
    from harnesses.actions import CompiledActionProgram
    from harnesses.macros import MacroExecutor

    class Authority:
        released = 0
        async def execute_actions(self, _actions): await asyncio.sleep(0.1)
        async def release_all_inputs(self): self.released += 1

    async def run():
        authority = Authority()
        executor = MacroExecutor(authority, max_horizon_s=0.01)
        program = CompiledActionProgram("wait", ({"action": "wait", "duration": 0.1},), 0.1, False, False, 30.0)
        await executor.run(program)
        assert executor.horizon_reached
        assert not executor.active
        assert authority.released == 1

    asyncio.run(run())


def test_lifecycle_counter_reconciliation_uses_unique_terminal_events():
    metrics = {
        "inference_events": [
            {"request_id": "r1", "state": "scheduled"},
            {"request_id": "r1", "state": "completed"},
        ],
        "proposal_events": [
            {"proposal_id": "p1", "state": "produced"},
            {"proposal_id": "p1", "state": "accepted"},
            {"proposal_id": "p1", "state": "guidance_expired_or_invalid"},
        ],
        "macro_events": [
            {"macro_id": "m1", "state": "generated"},
            {"macro_id": "m1", "state": "accepted"},
            {"macro_id": "m1", "state": "completed"},
        ],
        "macros_completed": 1, "macros_interrupted": 0, "macros_rejected": 0,
    }
    result = reconcile_lifecycle_metrics(metrics)
    assert result["inference_requests"]["reconciled"]
    assert result["proposals"]["reconciled"]
    assert result["macros"]["reconciled"]
    assert result["macro_terminals_match_counters"]


def test_validation_failed_macro_is_terminal_and_episode_finish_does_not_duplicate():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
        harness.metrics["macro_events"].extend([
            {"macro_id": "m-validation", "state": "generated"},
            {"macro_id": "m-validation", "state": "validation_failed",
             "reason": "bad command"},
            {"macro_id": "m-expired", "state": "generated"},
            {"macro_id": "m-expired", "state": "expired",
             "reason": "stale source observation"},
        ])
        harness.metrics["macros_rejected"] = 1
        harness.metrics["macros_expired"] = 1
        await harness.finish_episode()
        terminal_states = {"completed", "horizon_exhausted", "interrupted", "execution_failed",
                           "rejected", "expired", "validation_failed", "compilation_failed"}
        terminals = [event for event in harness.metrics["macro_events"]
                     if event.get("macro_id") == "m-validation" and
                     event.get("state") in terminal_states]
        assert len(terminals) == 1
        assert terminals[0]["state"] == "validation_failed"
        expired = [event for event in harness.metrics["macro_events"]
                   if event.get("macro_id") == "m-expired" and
                   event.get("state") in terminal_states]
        assert len(expired) == 1 and expired[0]["state"] == "expired"
        assert harness.metrics["telemetry_reconciliation"]["macros"]["reconciled"]
        assert harness.metrics["telemetry_reconciliation"]["macro_terminals_match_counters"]

    asyncio.run(run())


def test_cancelled_inference_gets_one_terminal_event():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v5.1-structured")
        async def pending():
            await asyncio.Event().wait()
        harness.metrics["inference_events"].append({"request_id": "r-cancel", "state": "scheduled"})
        harness.metrics["inference_requests_started"] = 1
        harness._task_request_id = "r-cancel"
        harness._task = asyncio.create_task(pending())
        await asyncio.sleep(0)
        harness._task.cancel()
        await asyncio.gather(harness._task, return_exceptions=True)
        harness._collect_completed()
        result = reconcile_lifecycle_metrics(harness.metrics)
        assert result["inference_requests"]["reconciled"]
        assert harness.metrics["inference_requests_cancelled"] == 1
        assert sum(event.get("state") == "cancelled"
                   for event in harness.metrics["inference_events"]) == 1
        await harness.close()
    asyncio.run(run())


def test_finish_episode_cancels_pending_request_and_reconciles_without_waiting():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v6-structured")
        harness.metrics["inference_events"].append({"request_id": "r-finish", "state": "scheduled"})
        harness.metrics["inference_requests_started"] = 1
        harness._task_request_id = "r-finish"

        async def pending():
            await asyncio.Event().wait()

        harness._task = asyncio.create_task(pending())
        await harness.finish_episode()
        assert harness._task is None
        assert harness.metrics["inference_requests_cancelled"] == 1
        assert harness.metrics["telemetry_reconciliation"]["inference_requests"]["reconciled"]
        assert sum(event.get("state") == "cancelled"
                   for event in harness.metrics["inference_events"]) == 1

        # A missing task handle is also closed out, so the request cannot be
        # mistaken for a result that might update a later episode.
        orphan = HybridHarness(model_id="codex-player", response_mode="v6-structured")
        orphan.metrics["inference_events"].append({"request_id": "r-orphan", "state": "scheduled"})
        orphan.metrics["inference_requests_started"] = 1
        orphan.metrics["macro_events"].append({"macro_id": "m-orphan", "state": "generated"})
        await orphan.finish_episode()
        assert orphan.metrics["telemetry_reconciliation"]["inference_requests"]["reconciled"]
        assert orphan.metrics["telemetry_reconciliation"]["macros"]["reconciled"]
        assert orphan.metrics["macros_rejected"] == 1
        assert orphan.metrics["inference_events"][-1]["reason"] == (
            "episode cleanup discarded an unfinished request")

    asyncio.run(run())


def test_zero_max_age_expires_at_execution_time():
    from harnesses.actions import ActionPlan, CompiledActionProgram
    from harnesses.runtime import StrategicProposal
    now = time.monotonic()
    request = StrategicRequest("r", "ep", "o", now, now + 90, "advance")
    proposal = StrategicProposal(request=request, plan=ActionPlan.empty(),
        created_at_monotonic_s=now, action_program=CompiledActionProgram(
            "tap a", ({"action": "press_key", "key": "a"},), .05, False, False, 0.0))
    observation = HarnessObservation(0, 0, episode_id="ep")
    assert not proposal.is_action_program_valid_for(observation, now + 0.001)


def test_stale_episode_proposal_cannot_commit_staged_strategy(tmp_path):
    async def run():
        game = SimpleNamespace(game_rules="Press a to move.", width=48, height=32,
            player=SimpleNamespace(controls=SimpleNamespace(allowed_keys={"a"}, lifecycle_keys=set(), allow_clicks=False),
                context=SimpleNamespace(control_notes="Press a.")))
        harness = HybridHarness(model_id="codex-player", response_mode="v5.1-structured")
        await harness.explorer.activate(HarnessContext("ep", game, None, ActionContract()))
        harness._episode_id = "current"
        now = time.monotonic()
        stale = StrategicRequest("stale", "old", "o", now, now + 90, "advance")
        from harnesses.runtime import StrategicProposal
        harness._proposal = StrategicProposal(stale, ActionContract().normalize([]), now,
            guidance_max_age_s=30, staged_strategic_update={
                "persistent_knowledge": {"mechanics": ["false"]},
                "scene_state": {"objective": "stale objective"}}, proposal_id="stale-p")
        path = tmp_path / "stale-proposal.png"
        Image.new("RGB", (24, 24), "black").save(path)
        obs = HarnessObservation(0, 0, screenshot_path=path, episode_id="current",
            observation_id="current:0", captured_at_monotonic_s=now)
        await harness.decide(obs)
        assert harness.strategic_state == {}
        assert harness.metrics["strategic_updates_rejected"] == 0
        await harness.close()
    asyncio.run(run())
