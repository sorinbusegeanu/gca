from __future__ import annotations

import pytest
import asyncio
import time
from pathlib import Path
from types import SimpleNamespace
from PIL import Image

from harnesses.hybrid import (
    HybridHarness, V7_COACHING_INSTRUCTIONS, V7_RESPONSE_SCHEMA_VERSION,
    structured_response_schema, validate_v7_response,
)
from harnesses.actions import ActionContract
from harnesses.base import Decision, HarnessContext, HarnessObservation
from harnesses.runtime import StrategicRequest
from harnesses.strategy import StrategicEventDetector, StrategyTrial, assess_trial_outcome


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
                                actual_input=False) == "inconclusive"
    assert assess_trial_outcome(trial, visual_change=0.0, stagnant=True,
                                actual_input=True) == "active"
    assert assess_trial_outcome(trial, visual_change=0.0, stagnant=True,
                                actual_input=True) == "active"
    assert assess_trial_outcome(trial, visual_change=0.0, stagnant=True,
                                actual_input=True) == "ineffective"
    assert assess_trial_outcome(trial, visual_change=0.4, stagnant=False,
                                actual_input=True, objective_progress=True) == "successful"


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
        assert harness.strategic_state == {}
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

