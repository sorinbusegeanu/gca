from __future__ import annotations

import json

import pytest
import asyncio
import time
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from PIL import Image

from harnesses.hybrid import (
    HybridHarness, V7_COACHING_INSTRUCTIONS, V7_RESPONSE_SCHEMA_VERSION,
    V71_COACHING_INSTRUCTIONS,
    V71_RESPONSE_SCHEMA_VERSION, structured_response_schema,
    V81_RESPONSE_SCHEMA_VERSION, V80_RESPONSE_SCHEMA_VERSION,
    validate_v7_response, validate_v71_response, prepare_v81_strategy_response,
)
from harnesses.actions import ActionContract
from harnesses.macros import MacroRuntimeConstraints, MACRO_COMMAND_SPECS
from harnesses.macros import ActionProgramError, compile_action_program, normalize_provider_program
import json
from collections import Counter
from harnesses.base import Decision, HarnessContext, HarnessObservation
from harnesses.runtime import StrategicRequest
from harnesses.strategy import StrategicEventDetector, StrategyTrial, assess_trial_outcome
from gca.benchmark import parser


def _response(**overrides):
    value = {
        "situation": "player is moving through the room",
        "objective": "reach the exit",
        "decision": "adjust",
        "preferred_actions": ["right"],
        "ineffective_actions": ["idle"],
        "action_combinations": [["right", "jump"]],
        "trial_duration_s": 0.4,
        "expected_outcomes": ["player moves closer to the exit"],
        "reassessment_conditions": ["no movement after the trial"],
        "mechanics": [{"claim": "right moves the player", "confidence": 0.8,
                       "provenance": "visible movement after right"}],
        "confidence": 0.75,
        "execution_mode": "cpu",
        "macro": None,
        "controller": None,
        "controller_decision": "continue",
    }
    return value | overrides


def test_v7_response_checks_candidate_ids_and_coaching_fields():
    parsed = validate_v7_response(_response(), candidate_ids={"right", "jump", "idle"})
    assert parsed["decision"] == "adjust"
    assert parsed["action_combinations"] == [["right", "jump"]]
    with pytest.raises(ValueError, match="candidate IDs"):
        validate_v7_response(_response(preferred_actions=["unknown"]), candidate_ids={"right"})
    with pytest.raises(ValueError, match="trial_duration"):
        validate_v7_response(_response(trial_duration_s=1.7), candidate_ids={"right", "jump", "idle"})
    normalized = validate_v7_response(_response(macro="not_required",
        controller_decision="replace"), candidate_ids={"right", "jump", "idle"})
    assert normalized["macro"] is None
    assert normalized["controller_decision"] == "continue"
    assert set(normalized["_normalizations"]) == {
        "macro_placeholder_to_null", "unmatched_replace_directive_to_continue"}


def test_v7_response_safely_normalizes_mode_conflicts_to_cpu_or_selected_mode():
    missing_macro = validate_v7_response(
        _response(execution_mode="macro", macro=None),
        candidate_ids={"right", "jump", "idle"})
    assert missing_macro["execution_mode"] == "cpu"
    assert "empty_macro_mode_to_cpu" in missing_macro["_normalizations"]

    unrequested_controller = validate_v7_response(
        _response(controller={"source": "must not activate"}),
        candidate_ids={"right", "jump", "idle"})
    assert unrequested_controller["controller"] is None
    assert unrequested_controller["controller_decision"] == "continue"
    assert "discarded_controller_outside_controller_mode" in unrequested_controller["_normalizations"]

    unrequested_macro = validate_v7_response(
        _response(execution_mode="cpu", macro="hold ArrowRight 800"),
        candidate_ids={"right", "jump", "idle"})
    assert unrequested_macro["execution_mode"] == "cpu"
    assert unrequested_macro["macro"] is None
    assert "discarded_macro_outside_macro_mode" in unrequested_macro["_normalizations"]


def test_v7_dynamic_schema_uses_exact_candidate_vocabulary_and_cache():
    schema = structured_response_schema(V7_RESPONSE_SCHEMA_VERSION, {"left", "jump"})
    assert schema["properties"]["preferred_actions"]["items"]["enum"] == ["jump", "left"]
    assert schema["properties"]["action_combinations"]["items"]["items"]["enum"] == ["jump", "left"]
    assert schema["properties"]["execution_mode"]["enum"] == ["cpu", "macro", "controller"]


def test_v71_command_schema_matches_authoritative_specs_and_runtime_bounds():
    constraints = MacroRuntimeConstraints(
        allowed_keys=frozenset({"Space", "ArrowRight"}), allow_mouse=True,
        viewport=(640, 480))
    schema = structured_response_schema(
        V71_RESPONSE_SCHEMA_VERSION, {"left", "jump"}, constraints)
    macro = schema["properties"]["macro"]
    variants = macro["items"]["anyOf"]
    assert macro["maxItems"] == constraints.max_commands
    assert [variant["properties"]["command"]["enum"][0] for variant in variants] == [
        spec.name for spec in MACRO_COMMAND_SPECS]
    for variant, spec in zip(variants, MACRO_COMMAND_SPECS, strict=True):
        assert set(variant["properties"]) == {"command", *(field.name for field in spec.fields)}
        assert set(variant["required"]) == set(variant["properties"])
        assert variant["additionalProperties"] is False
    tap = variants[0]["properties"]
    assert tap["key"]["enum"] == ["ArrowRight", "Space"]
    assert tap["count"]["maximum"] == constraints.max_tap_count
    assert tap["interval_ms"]["minimum"] == constraints.tap_min_interval_ms
    assert tap["interval_ms"]["maximum"] == constraints.max_horizon_ms
    assert variants[2]["properties"]["x"]["exclusiveMaximum"] == 640
    assert variants[2]["properties"]["y"]["exclusiveMaximum"] == 480
    assert "macro" in schema["required"]
    keyboard_only = MacroRuntimeConstraints(
        allowed_keys=frozenset({"Space"}), allow_mouse=False, viewport=(10, 10))
    limited = structured_response_schema(V71_RESPONSE_SCHEMA_VERSION, {"left"}, keyboard_only)
    assert [variant["properties"]["command"]["enum"][0]
            for variant in limited["properties"]["macro"]["items"]["anyOf"]] == [
                "tap", "hold", "wait"]
    assert limited != schema


def test_v81_duration_is_optional_in_schema_and_defaults_to_no_guidance():
    v81 = structured_response_schema(V81_RESPONSE_SCHEMA_VERSION, {"right", "jump"})
    v80 = structured_response_schema(V80_RESPONSE_SCHEMA_VERSION, {"right", "jump"})
    assert "trial_duration_s" not in v81["required"]
    assert "trial_duration_s" in v80["required"]

    fixtures = json.loads((Path(__file__).parent / "fixtures/v81_missing_trial_duration.json").read_text())
    assert len(fixtures) == 7
    for fixture in fixtures:
        response = {key: value for key, value in fixture["response"].items()
                    if key not in {"visual_findings", "objective_model", "addressed_objective_id"}}
        assert "trial_duration_s" not in response, fixture["request_id"]
        ids = set(response["preferred_actions"]) | set(response["ineffective_actions"])
        for combination in response["action_combinations"]:
            ids.update(combination["actions"])
        parsed = validate_v71_response(prepare_v81_strategy_response(response), candidate_ids=ids,
            macro_constraints=MacroRuntimeConstraints(), contract_name="V8.1")
        assert parsed["trial_duration_s"] is None
        assert parsed["situation"] == response["situation"]

    with pytest.raises(ValueError, match="trial_duration_s"):
        validate_v7_response(_response(trial_duration_s=1.7),
            candidate_ids={"right", "jump", "idle"})
    invalid = _response(macro=[])
    invalid.pop("situation")
    with pytest.raises(ValueError, match=r"V8\.1.*missing: situation"):
        validate_v71_response(prepare_v81_strategy_response(invalid),
            candidate_ids={"right", "jump", "idle"},
            macro_constraints=MacroRuntimeConstraints(), contract_name="V8.1")


def test_v71_invalid_macro_keeps_valid_strategic_guidance():
    constraints = MacroRuntimeConstraints(allowed_keys=frozenset({"Space"}))
    invalid = _response(execution_mode="macro", macro=[{
        "command": "tap", "key": "Space", "count": 2, "interval_ms": 1,
    }])
    parsed = validate_v71_response(
        invalid, candidate_ids={"right", "jump", "idle"}, macro_constraints=constraints)
    assert parsed["execution_mode"] == "macro"
    assert parsed["objective"] == "reach the exit"
    assert parsed["preferred_actions"] == ["right"]
    assert parsed["macro"] == []
    assert "tap interval" in parsed["_macro_validation_error"]

    cpu_with_unrequested_macro = validate_v71_response(
        _response(macro=[{"command": "wait", "duration_ms": 10}]),
        candidate_ids={"right", "jump", "idle"}, macro_constraints=constraints)
    assert cpu_with_unrequested_macro["execution_mode"] == "cpu"
    assert cpu_with_unrequested_macro["objective"] == "reach the exit"
    assert cpu_with_unrequested_macro["_macro_validation_error"]


def test_v7_controller_mode_reuses_validated_v6_controller_contract():
    condition = {"scene_id": None, "screenshot_similarity_max_distance": 0.8,
        "visual_state": "any", "held_keys": None,
        "remaining_time_min_s": None, "remaining_time_max_s": None}
    controller = {"source": "class Controller:\n    def initialize(self, context): pass\n"
        "    def process(self, observation): return {'actions': []}\n"
        "    def terminate(self, reason): pass\n",
        "objective": "move toward the exit", "mechanics": ["arrows move"],
        "visual_detection": "track player", "action_selection": "move toward exit",
        "applicability": "active playfield", "expected_progress": ["player moves"],
        "termination_conditions": ["screen changes"], "handoff_conditions": ["no movement"],
        "max_age_s": 30, "max_lifetime_s": 120, "scene_dependent": False,
        "conditions": condition, "ongoing_conditions": condition}
    value = _response(execution_mode="controller", controller=controller,
                      controller_decision="replace")
    accepted = validate_v7_response(value, candidate_ids={"right", "jump", "idle"})
    assert accepted["controller_decision"] == "replace"

    safe_fallback = validate_v7_response(
        _response(execution_mode="controller", controller=None,
                  controller_decision="continue"),
        candidate_ids={"right", "jump", "idle"})
    assert safe_fallback["execution_mode"] == "cpu"
    assert safe_fallback["controller"] is None
    assert "invalid_controller_mode_to_cpu" in safe_fallback["_normalizations"]


def test_v7_mode_selects_versioned_coaching_prompt_and_contract():
    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml", response_mode="v7-coaching")
    assert harness.vlm.action_contract.structured_schema["required"] == list(
        harness.vlm.action_contract.structured_schema["required"])
    assert harness.vlm.action_contract.structured_schema["properties"]["decision"]["enum"] == [
        "continue", "adjust", "replace", "explore"]
    assert "strategic coach" in harness.vlm.config.prompt_suffix
    assert V7_COACHING_INSTRUCTIONS in harness.vlm.config.prompt_suffix


def test_hybrid_exposes_explorer_reward_updates_for_benchmark_telemetry():
    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    assert harness.last_reward_updates is harness.explorer.last_reward_updates


def test_v71_mode_uses_a_separate_typed_macro_contract():
    v7 = HybridHarness(model_id="codex-player", response_mode="v7-coaching")
    v71 = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    assert v7.vlm.action_contract.structured_name == "v7_strategic_coaching"
    assert v7.vlm.action_contract.structured_schema["properties"]["macro"]["type"] == ["string", "null"]
    assert v71.vlm.action_contract.structured_name == "v7_1_strategic_coaching"
    assert v71.vlm.action_contract.structured_schema["properties"]["macro"]["type"] == "array"
    assert "typed command" in v71.vlm.config.prompt_suffix
    assert "DSL strings" in V71_COACHING_INSTRUCTIONS
    assert "select macro mode and return one tap command" in V71_COACHING_INSTRUCTIONS
    assert "V7.1" in parser()._option_string_actions["--hybrid-config"].choices


def test_v7_historical_macro_attempts_reproduce_compilation_outcomes():
    fixture = Path(__file__).parent / "fixtures" / "v7_macro_attempts.jsonl"
    rows = [json.loads(line) for line in fixture.read_text().splitlines() if line]
    assert len(rows) == 104
    outcomes = Counter(row["reason"] for row in rows if row["outcome"] == "compilation_failed")
    assert outcomes == Counter({
        "tap interval must be a positive integer in milliseconds": 56,
        "unsupported action program command: press_key": 31,
        "unsupported action program command: release_key": 12,
        "unsupported action program command: release": 3,
    })
    compiled = failed = 0
    for row in rows:
        try:
            compile_action_program(normalize_provider_program(row["macro"], max_horizon_s=5.0),
                                  max_horizon_s=5.0)
        except (ActionProgramError, TypeError, ValueError):
            failed += 1
        else:
            compiled += 1
    assert (failed, compiled) == (102, 2)

    orphan_file = fixture.parent / "v7_macro_orphan_responses.json"
    orphan = json.loads(orphan_file.read_text())
    assert len(orphan) == 1
    assert orphan[0]["status"] == "macro mode response without generated lifecycle"


def test_event_detector_prioritizes_deduplicates_and_coalesces_during_inference():
    detector = StrategicEventDetector(cooldown_s=10, periodic_s=60, dedupe_s=5)
    start = detector.emit("episode_start", observation_id="o1", scene_id="s1", now=1)
    assert start and detector.can_request(now=1)
    batch = detector.take_for_request(now=1)
    assert batch == (start,)
    scene = detector.emit("scene_change", observation_id="o2", scene_id="s1", now=2)
    assert scene and not detector.can_request(now=5)
    assert detector.emit("scene_change", observation_id="o3", scene_id="s1", now=3) is None
    assert detector.emit("controller_failure", observation_id="o3", scene_id="s1", now=3)
    assert not detector.can_request(now=10.9)
    assert detector.can_request(now=11)
    pending = detector.take_for_request(now=11)
    assert [item.kind for item in pending] == ["controller_failure", "scene_change"]


def test_strategy_assessment_requires_actual_execution_and_repeated_stagnation():
    trial = StrategyTrial("s1", 1, "reach exit", "adjust", (), (), 0, "o1")
    assert assess_trial_outcome(trial, visual_change=0.0, stagnant=True,
                                actual_input=False) == "uncertain"
    assert assess_trial_outcome(trial, visual_change=0.0, stagnant=True,
                                actual_input=True) == "active"
    assert assess_trial_outcome(trial, visual_change=0.0, stagnant=True,
                                actual_input=True) == "active"
    assert assess_trial_outcome(trial, visual_change=0.0, stagnant=True,
                                actual_input=True) == "stagnant"
    assert assess_trial_outcome(trial, visual_change=0.4, stagnant=False,
                                actual_input=True, objective_progress=True) == "stagnant"


def test_v7_proposal_is_staged_then_accepted_as_persistent_coaching(tmp_path):
    async def run():
        game = SimpleNamespace(game_rules="Press a to move.", width=48, height=32,
            player=SimpleNamespace(controls=SimpleNamespace(allowed_keys={"a"},
                lifecycle_keys=set(), allow_clicks=False),
                context=SimpleNamespace(control_notes="Press a.", role_description="Player")))
        harness = HybridHarness(model_id="codex-player", response_mode="v7-coaching")
        await harness.activate(HarnessContext("ep", game, None, ActionContract(), seed=67))
        ids = {item["id"] for item in harness.explorer.action_candidates()}
        response = _response(
            preferred_actions=[next(iter(ids))], action_combinations=[[next(iter(ids))]],
            ineffective_actions=[],
            mechanics=[{"claim": "a moves the player", "confidence": .8,
                        "provenance": "observed movement"}])
        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            async def reset(self, _context): pass
            async def step(self, _observation): return Decision(structured_response=response)
            async def close(self): pass
        harness.vlm = Backend()
        path = tmp_path / "screen.png"
        Image.new("RGB", (48, 32), "black").save(path)
        now = time.monotonic()
        observation = HarnessObservation(0, 0, screenshot_path=path, episode_id="ep",
            observation_id="ep:0", captured_at_monotonic_s=now, remaining_s=20,
            public_info={"width": 48, "height": 32})
        request = StrategicRequest("req-v7", "ep", "ep:0", now, now + 90,
            "reach the exit", source_scene_id="ep:0", candidate_ids=tuple(ids),
            triggering_events=({"event_id": "evt", "kind": "episode_start",
                                 "monotonic_s": now},))
        proposal = await harness.propose(request, observation)
        assert "provisional_objective" in harness.strategic_state
        assert "scene_state" not in harness.strategic_state
        assert proposal.guidance.decision == "adjust"
        harness._proposal = proposal
        await harness.decide(observation)
        assert harness.strategic_state["scene_state"]["objective"] == "reach the exit"
        assert harness._active_strategy_trial is not None
        assert harness._active_strategy_trial.expected_outcomes
        assert harness.metrics["strategic_updates_accepted"] == 1
        assert harness.metrics["strategic_event_to_intervention_s"]
        await harness.close()
    asyncio.run(run())


def test_v71_invalid_macro_keeps_guidance_and_records_validation_fallback(tmp_path):
    async def run():
        game = SimpleNamespace(game_rules="Press a to move.", width=48, height=32,
            player=SimpleNamespace(controls=SimpleNamespace(allowed_keys={"a"},
                lifecycle_keys=set(), allow_clicks=False),
                context=SimpleNamespace(control_notes="Press a.", role_description="Player")))
        harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
        await harness.activate(HarnessContext("ep", game, None, ActionContract(), seed=67))
        candidate_ids = tuple(item["id"] for item in harness.explorer.action_candidates())
        response = _response(execution_mode="macro", macro=[{
            "command": "tap", "key": "a", "count": 2, "interval_ms": 1,
        }], preferred_actions=[candidate_ids[0]], ineffective_actions=[],
            action_combinations=[])

        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            async def reset(self, _context): pass
            async def step(self, _observation): return Decision(structured_response=response)
            async def close(self): pass

        harness.vlm = Backend()
        path = tmp_path / "screen.png"
        Image.new("RGB", (48, 32), "black").save(path)
        now = time.monotonic()
        observation = HarnessObservation(0, 0, screenshot_path=path, episode_id="ep",
            observation_id="ep:0", captured_at_monotonic_s=now, remaining_s=20,
            public_info={"width": 48, "height": 32})
        request = StrategicRequest("req-v71", "ep", "ep:0", now, now + 90,
            "reach the exit", source_scene_id="ep:0", candidate_ids=candidate_ids)
        proposal = await harness.propose(request, observation)
        assert proposal.guidance.immediate_objective == "reach the exit"
        assert proposal.action_program is None
        assert proposal.response_mode == "cpu"
        assert "fallback" in proposal.response_reason
        assert proposal.controller_decision == "continue"
        assert harness.metrics["response_modes"]["cpu"] == 1
        assert harness.metrics["response_modes"]["macro"] == 0
        assert harness.metrics["response_mode_events"][-1]["requested_mode"] == "macro"
        assert harness.metrics["response_mode_events"][-1]["effective_mode"] == "cpu"
        strategy_update = proposal.staged_strategic_update["scene_state"]["strategy"]
        assert strategy_update["execution_mode"] == "cpu"
        assert strategy_update["controller_requested"] is False
        assert harness.metrics["macro_validation_attempts"] == 1
        assert harness.metrics["macro_validation_successes"] == 0
        assert harness.metrics["macro_compilation_attempts"] == 0
        assert harness.metrics["macro_validation_failure_reasons"] == {
            "tap interval must be in 50..5000 ms": 1}
        assert harness.metrics["macro_failure_reasons"] == {
            "tap interval must be in 50..5000 ms": 1}
        await harness.close()
    asyncio.run(run())


def test_v71_compilation_failure_updates_staged_mode_and_preserves_controller_decision(tmp_path, monkeypatch):
    import harnesses.hybrid as hybrid_module

    def fail_compile(*_args, **_kwargs):
        raise ActionProgramError("forced compiler rejection")

    monkeypatch.setattr(hybrid_module, "compile_typed_macro", fail_compile)

    async def run():
        game = SimpleNamespace(game_rules="Press a to move.", width=48, height=32,
            player=SimpleNamespace(controls=SimpleNamespace(allowed_keys={"a"},
                lifecycle_keys=set(), allow_clicks=False),
                context=SimpleNamespace(control_notes="Press a.", role_description="Player")))
        harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
        await harness.activate(HarnessContext("ep", game, None, ActionContract(), seed=67))
        candidate_ids = tuple(item["id"] for item in harness.explorer.action_candidates())
        response = _response(execution_mode="macro", macro=[{
            "command": "tap", "key": "a", "count": 1, "interval_ms": 50,
        }], preferred_actions=[candidate_ids[0]], ineffective_actions=[], action_combinations=[])

        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            async def reset(self, _context): pass
            async def step(self, _observation): return Decision(structured_response=response)
            async def close(self): pass

        harness.vlm = Backend()
        path = tmp_path / "compiler-failure.png"
        Image.new("RGB", (48, 32), "black").save(path)
        now = time.monotonic()
        observation = HarnessObservation(0, 0, screenshot_path=path, episode_id="ep",
            observation_id="ep:0", captured_at_monotonic_s=now, remaining_s=20,
            public_info={"width": 48, "height": 32})
        request = StrategicRequest("req-compile-failure", "ep", "ep:0", now, now + 90,
            "reach the exit", source_scene_id="ep:0", candidate_ids=candidate_ids)
        proposal = await harness.propose(request, observation)
        assert proposal.guidance.immediate_objective == "reach the exit"
        assert proposal.action_program is None
        assert proposal.response_mode == "cpu"
        assert proposal.controller_decision == "continue"
        assert harness.metrics["response_modes"]["cpu"] == 1
        assert harness.metrics["response_modes"]["macro"] == 0
        assert harness.metrics["response_mode_events"][-1]["requested_mode"] == "macro"
        assert harness.metrics["response_mode_events"][-1]["effective_mode"] == "cpu"
        assert proposal.staged_strategic_update["scene_state"]["strategy"]["execution_mode"] == "cpu"
        assert proposal.staged_strategic_update["scene_state"]["strategy"]["controller_requested"] is False
        assert harness.metrics["macro_compilation_attempts"] == 1
        assert len([event for event in harness.metrics["macro_events"]
                    if event.get("state") == "compilation_attempted"]) == 1
        await harness.close()

    asyncio.run(run())


def test_v71_coordinate_macro_survives_one_second_when_latest_target_is_unchanged(tmp_path):
    async def run():
        game = SimpleNamespace(game_rules="Click the target.", width=48, height=32,
            player=SimpleNamespace(controls=SimpleNamespace(allowed_keys={"a"},
                lifecycle_keys=set(), allow_clicks=True),
                context=SimpleNamespace(control_notes="Click targets.", role_description="Player")))
        harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
        await harness.activate(HarnessContext("ep", game, None, ActionContract(), seed=67))
        candidate_ids = tuple(item["id"] for item in harness.explorer.action_candidates())
        response = _response(execution_mode="macro", macro=[{
            "command": "click", "x": 20, "y": 16, "button": "left",
        }], preferred_actions=[candidate_ids[0]], ineffective_actions=[], action_combinations=[])

        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            async def reset(self, _context): pass
            async def step(self, _observation): return Decision(structured_response=response)
            async def close(self): pass

        harness.vlm = Backend()
        harness.scene_id = "ep:0"
        harness.explorer.assessor.last_features = SimpleNamespace(perceptual_hash="same-frame")
        harness.temporal_memory.hash_distance = lambda _old, _new: 0.0
        source = tmp_path / "source.png"
        Image.new("RGB", (48, 32), "black").save(source)
        now = time.monotonic()
        observation = HarnessObservation(0, 0, screenshot_path=source, episode_id="ep",
            observation_id="ep:0", captured_at_monotonic_s=now, remaining_s=20,
            public_info={"width": 48, "height": 32})
        request = StrategicRequest("req-coordinate", "ep", "ep:0", now, now + 90,
            "click the target", source_scene_hash="same-frame", source_scene_id="ep:0",
            candidate_ids=candidate_ids,
            source_screenshot_path=str(source))
        proposal = await harness.propose(request, observation)
        assert proposal.action_program is not None
        assert proposal.action_program.max_observation_age_s == 30.0
        assert harness.metrics["macro_compilation_attempts"] == 1
        compile_attempts = [event for event in harness.metrics["macro_events"]
                            if event.get("state") == "compilation_attempted"]
        assert len(compile_attempts) == 1
        assert harness.metrics["macro_compilation_successes"] == 0
        assert harness.metrics["response_modes"]["macro"] == 1
        from harnesses.macros import COORDINATE_REGION_MAX_DISTANCE
        assert proposal.applicability_conditions["screenshot_similarity_max_distance"] == COORDINATE_REGION_MAX_DISTANCE
        assert proposal.is_action_program_valid_for(observation, now + 1.5, scene_id="ep:0")
        assert harness._applicability_failures(proposal, observation) == []
        proposal = replace(proposal, staged_strategic_update={
            "persistent_knowledge": {"confidence": 0.7},
            "scene_state": {"objective": "reach the exit",
                "strategy": {"execution_mode": "macro", "controller_requested": False}},
        })
        harness._episode_id = "ep"
        harness._commit_strategic_update(proposal)
        scene_state_before_rejection = harness.strategic_state["scene_state"].copy()
        assert scene_state_before_rejection["strategy"]["execution_mode"] == "macro"
        assert harness._record_macro_terminal(proposal, state="rejected", reason="test arbitration rejection")
        scene_state_after_rejection = harness.strategic_state["scene_state"]
        assert scene_state_after_rejection["objective"] == "reach the exit"
        assert scene_state_after_rejection["strategy"]["execution_mode"] == "cpu"
        assert harness.metrics["response_modes"]["macro"] == 0
        assert harness.metrics["response_modes"]["cpu"] == 1
        assert harness.metrics["response_mode_events"][-1]["effective_mode"] == "cpu"
        await harness.close()

    asyncio.run(run())


def test_bug18_older_macro_terminal_cannot_overwrite_newer_strategic_owner():
    from harnesses.runtime import StrategicProposal, StrategicRequest

    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    harness._episode_id = "ep"
    old = StrategicProposal(StrategicRequest("r-old", "ep", "ep:0", 1, 10, "old"),
        ActionContract().normalize([]), 1, proposal_id="proposal-old", macro_id="macro-old",
        staged_strategic_update={"scene_state": {"objective": "old",
            "strategy": {"execution_mode": "macro", "controller_requested": False}}})
    harness._committed_update_ids.update({"proposal-old", "proposal-new"})
    harness._strategic_state_owner_proposal_id = "proposal-new"
    harness.strategic_state = {"persistent_knowledge": {}, "scene_state": {"objective": "new",
            "strategy": {"execution_mode": "controller", "controller_requested": True}}}
    harness.metrics["response_modes"].update({"macro": 1, "cpu": 0, "controller": 1})
    harness.metrics["response_mode_events"].append({"proposal_id": "proposal-old",
        "requested_mode": "macro", "selected_mode": "macro", "effective_mode": "macro"})
    harness.metrics["macro_events"].append({"macro_id": "macro-old", "state": "generated"})

    assert harness._record_macro_terminal(old, state="rejected", reason="stale_macro_rejected")
    assert harness._strategic_state_owner_proposal_id == "proposal-new"
    assert harness.strategic_state["scene_state"]["objective"] == "new"
    assert harness.strategic_state["scene_state"]["strategy"]["execution_mode"] == "controller"


def test_bug19_suppressed_macro_records_active_controller_as_owner():
    from harnesses.runtime import StrategicProposal, StrategicRequest

    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    harness._active_generated_runtime = SimpleNamespace(controller_id="generated:owner", _closed=False)
    proposal = StrategicProposal(StrategicRequest("r", "ep", "ep:0", 1, 10, "objective"),
        ActionContract().normalize([]), 1, proposal_id="p", macro_id="m")
    harness.metrics["response_modes"].update({"macro": 1, "controller": 0})
    harness.metrics["response_mode_events"].append({"proposal_id": "p", "requested_mode": "macro",
        "selected_mode": "macro", "effective_mode": "macro"})
    harness.metrics["macro_events"].append({"macro_id": "m", "state": "generated"})

    assert harness._record_macro_terminal(proposal, state="rejected",
        reason="suppressed_by_active_controller")
    event = harness.metrics["response_mode_events"][-1]
    assert event["requested_mode"] == "macro"
    assert event["effective_mode"] == event["selected_mode"] == "controller"
    assert event.get("executed_mode") is None
    assert event["execution_owner"] == "generated:owner"
    assert harness.metrics["response_modes"]["controller"] == 1
    assert harness.metrics["response_modes"]["macro"] == 0


def test_bug20_interruption_preserves_macro_execution_history():
    from harnesses.runtime import StrategicProposal, StrategicRequest

    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    proposal = StrategicProposal(StrategicRequest("r", "ep", "ep:0", 1, 10, "objective"),
        ActionContract().normalize([]), 1, proposal_id="p", macro_id="m")
    harness.metrics["response_modes"].update({"macro": 1, "cpu": 0})
    harness.metrics["response_mode_events"].append({"proposal_id": "p", "requested_mode": "macro",
        "selected_mode": "macro", "effective_mode": "macro", "executed_mode": None})
    harness.metrics["macro_events"].append({"macro_id": "m", "state": "generated"})
    harness._record_macro_selection(proposal, mode="macro", execution_owner="macro:m", executed=True)
    harness.metrics["macro_compilation_successes"] = 1
    harness.metrics["macro_execution_attempts"] = 1

    assert harness._record_macro_terminal(proposal, state="interrupted", reason="controller_handoff")
    event = harness.metrics["response_mode_events"][-1]
    assert event["requested_mode"] == event["selected_mode"] == event["executed_mode"] == "macro"
    assert event["effective_mode"] == "cpu"
    assert event["execution_owner"] == "macro:m"
    assert event["macro_terminal_state"] == "interrupted"
    assert harness.metrics["macro_compilation_successes"] == 1
    assert harness.metrics["macro_execution_attempts"] == 1
    assert harness.metrics["macros_interrupted"] == 1


def test_bug25_macro_is_not_executed_until_first_input_dispatch():
    from harnesses.runtime import StrategicProposal, StrategicRequest

    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    proposal = StrategicProposal(StrategicRequest("r", "ep", "ep:0", 1, 10, "objective"),
        ActionContract().normalize([]), 1, proposal_id="dispatch-p", macro_id="dispatch-m")
    harness.metrics["response_mode_events"].append({"proposal_id": "dispatch-p",
        "requested_mode": "macro", "selected_mode": "macro", "executed_mode": None})
    harness.metrics["response_selected_modes"]["macro"] += 1
    harness._record_macro_selection(proposal, mode="macro", execution_owner="macro:dispatch-m")
    event = harness.metrics["response_mode_events"][-1]
    assert event.get("executed_mode") is None
    assert harness.metrics["response_executed_modes"]["macro"] == 0

    harness._record_macro_selection(proposal, mode="macro",
        execution_owner="macro:dispatch-m", executed=True)
    assert event["executed_mode"] == "macro" and event["executed_inputs"] == 1
    assert harness.metrics["response_executed_modes"]["macro"] == 1
    harness._record_macro_terminal(proposal, state="interrupted", reason="later_interrupt")
    assert event["executed_mode"] == "macro"  # terminal outcome does not rewrite history


def test_bug28_actual_program_dispatch_is_recorded_before_interruption():
    from gca.gga_benchmark import _execute_program, _record_macro_input_dispatch

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
        proposal = SimpleNamespace(proposal_id="p")
        harness.metrics["response_mode_events"].append({"proposal_id": "p",
            "selected_mode": "macro", "executed_mode": None})
        context = {}
        class Executor:
            async def execute(self, action):
                _record_macro_input_dispatch(harness, proposal, "m", context)
                raise asyncio.CancelledError()
        with pytest.raises(asyncio.CancelledError):
            await _execute_program(Executor(), [{"action": "press_key", "key": "a"}],
                {}, time.monotonic(), execution_id="m", execution_context=context)
        assert harness.metrics["response_mode_events"][-1]["executed_mode"] == "macro"
        assert harness.metrics["response_executed_modes"]["macro"] == 1
    asyncio.run(run())


def test_bug33_generated_controller_macro_records_actual_dispatch_without_response():
    from gca.gga_benchmark import _execute_program, _record_macro_input_dispatch

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
        proposal = SimpleNamespace(proposal_id="generated-p", controller_id="generated:1")
        context = {}
        class Executor:
            async def execute(self, action):
                _record_macro_input_dispatch(harness, proposal, "generated-m", context)
                _record_macro_input_dispatch(harness, proposal, "generated-m", context)
        events = []
        await _execute_program(Executor(), [{"action": "press_key", "key": "a"}], {},
            time.monotonic(), execution_id="generated-m", controller_id="generated:1",
            execution_context=context, execution_events=events)
        dispatched = [e for e in harness.metrics["macro_events"] if e["state"] == "input_dispatched"]
        assert len(dispatched) == 1
        assert dispatched[0]["controller_id"] == "generated:1"
        assert dispatched[0]["execution_owner"] == "macro:generated-m"
        assert dispatched[0]["execution_id"] == events[0]["execution_id"]
        assert any(e["state"] == "completed" and e["controller_id"] == "generated:1" for e in events)
    asyncio.run(run())


@pytest.mark.parametrize("controller_active", [True, False])
@pytest.mark.parametrize("terminal_state", ["rejected", "interrupted", "compilation_failed"])
def test_bug34_macro_terminal_uses_actual_execution_owner(controller_active, terminal_state):
    from harnesses.runtime import StrategicProposal, StrategicRequest

    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    if controller_active:
        harness._active_generated_runtime = SimpleNamespace(controller_id="generated:1", _closed=False)
    proposal = StrategicProposal(StrategicRequest("r", "ep", "ep:0", 1, 10, "objective"),
        ActionContract().normalize([]), 1, proposal_id="p", macro_id="m")
    harness.metrics["response_modes"]["macro"] = 1
    harness.metrics["response_mode_events"].append({"proposal_id": "p", "requested_mode": "macro",
        "effective_mode": "macro", "selected_mode": "macro", "executed_mode": "macro",
        "execution_owner": "macro:m"})
    assert harness._record_macro_terminal(proposal, state=terminal_state, reason="runtime_failure")
    event = harness.metrics["response_mode_events"][-1]
    assert event["effective_mode"] == ("controller" if controller_active else "cpu")
    assert event["effective_execution_owner"] == ("generated:1" if controller_active else harness.controller_id)
    assert event["execution_owner"] == "macro:m" and event["executed_mode"] == "macro"


def test_bug26_final_controller_failure_arbitration_selects_cpu():
    from harnesses.hybrid import _final_execution_mode

    assert _final_execution_mode(macro_selected=False, generated_controller=False,
        controller_preserved=False, controller_terminated=True, immediate_used=False,
        requested_mode="controller") == "cpu"


def test_immediate_model_action_has_its_own_execution_mode():
    from harnesses.hybrid import _final_execution_mode
    assert _final_execution_mode(macro_selected=False, generated_controller=False,
        controller_preserved=False, controller_terminated=False, immediate_used=True,
        requested_mode="native-qwen") == "immediate"


def test_productive_strategy_continues_through_short_pause_then_reassesses_stagnation():
    trial = StrategyTrial("s", 1, "goal", "continue", (), (), 0, "o")
    assert assess_trial_outcome(trial, visual_change=0.1, stagnant=False,
        actual_input=True, objective_progress=True) == "productive"
    for _ in range(2):
        assert assess_trial_outcome(trial, visual_change=0, stagnant=True,
            actual_input=True) == "active"
    assert assess_trial_outcome(trial, visual_change=0, stagnant=True,
        actual_input=True) == "stagnant"


def test_strategy_outcome_prioritizes_objective_progress_over_visual_activity():
    productive = StrategyTrial("p", 1, "collect", "adjust", (), (), 0, "o")
    assert assess_trial_outcome(productive, visual_change=0.0, stagnant=True,
        actual_input=True, objective_reward=.25) == "productive"
    regressing = StrategyTrial("r", 1, "survive", "continue", (), (), 0, "o")
    assert assess_trial_outcome(regressing, visual_change=.9, stagnant=False,
        actual_input=True, objective_reward=-.2) == "active"
    assert assess_trial_outcome(regressing, visual_change=.9, stagnant=False,
        actual_input=True, objective_reward=-.2) == "regressing"
    completed = StrategyTrial("c", 1, "exit", "continue", (), (), 0, "o")
    assert assess_trial_outcome(completed, visual_change=None, stagnant=None,
        actual_input=False, objective_completed=True) == "completed"


def test_strategy_review_frequency_and_outcome_history_are_bounded():
    detector = StrategicEventDetector(periodic_s=60)
    assert detector.adapt_review_frequency(productive=True) == 90
    assert detector.adapt_review_frequency(uncertain=True) == 30
    detector.reset()
    assert detector.periodic_s == 60
    row = detector.record_strategy_outcome(objective_id="exit", approach="move",
        mechanism="cpu", status="stagnant", scene_id="scene", now=5)
    assert row["objective_id"] == "exit" and row["monotonic_s"] == 5


def test_bug23_runtime_macro_rejection_can_reuse_valid_cpu_candidate():
    from gca.gga_benchmark import _validated_cpu_macro_fallback

    harness = SimpleNamespace(last_trace={"cpu_action": {"action": "press_key",
        "key": "ArrowRight", "duration": 0.1}})
    actions = _validated_cpu_macro_fallback(harness, "game", lambda values: values)
    assert actions == [{"action": "press_key", "key": "ArrowRight", "duration": 0.1}]
    harness.last_trace["cpu_action"] = None
    assert _validated_cpu_macro_fallback(harness, "game", lambda values: values) == []


def test_bug24_scene_identity_ignores_expected_per_action_visual_changes():
    from gca.gga_benchmark import _macro_scene_transitioned

    assert not _macro_scene_transitioned("ep:0", "ep:0")
    assert _macro_scene_transitioned("ep:0", "ep:1")


def test_bug22_generated_controller_compile_attempts_are_registered_once():
    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    assert harness._register_macro_compilation_attempt("generated-macro", "controller-proposal",
        controller_id="generated:1")
    assert not harness._register_macro_compilation_attempt("generated-macro", "controller-proposal",
        controller_id="generated:1")
    proposal = SimpleNamespace(macro_id="generated-macro", proposal_id="controller-proposal")
    harness._record_runtime_macro_compilation(proposal, success=True)
    attempts = [event for event in harness.metrics["macro_events"]
                if event.get("macro_id") == "generated-macro" and
                event.get("state") == "compilation_attempted"]
    assert len(attempts) == 1
    assert harness.metrics["macro_compilation_attempts"] == 1
    assert harness.metrics["macro_compilation_successes"] == 1


def test_bug22_generated_controller_compile_failure_has_one_attempt_and_terminal_state():
    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    harness._register_macro_compilation_attempt("generated-failure", "controller-proposal",
        controller_id="generated:1")
    proposal = SimpleNamespace(macro_id="generated-failure", proposal_id="controller-proposal",
                               staged_strategic_update=None)
    harness._record_runtime_macro_compilation(proposal, success=False,
        reason="invalid controller macro: bad command")
    attempts = [event for event in harness.metrics["macro_events"]
                if event.get("macro_id") == "generated-failure" and
                event.get("state") == "compilation_attempted"]
    terminal = [event for event in harness.metrics["macro_events"]
                if event.get("macro_id") == "generated-failure" and
                event.get("state") == "compilation_failed"]
    assert len(attempts) == len(terminal) == 1
    assert harness.metrics["macro_compilation_attempts"] == 1
    assert harness.metrics["macro_compilation_successes"] == 0

