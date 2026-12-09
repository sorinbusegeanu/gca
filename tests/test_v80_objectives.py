from __future__ import annotations

import asyncio
import copy
import time
from dataclasses import asdict
from pathlib import Path

import pytest
from PIL import Image

from harnesses.actions import ActionContract
from harnesses.base import Decision, HarnessObservation
from harnesses.hybrid import HybridHarness, V80_RESPONSE_SCHEMA_VERSION, structured_response_schema
from harnesses.objectives import (merge_objectives, validate_objective_model,
    select_current_objective, next_intermediate_objective,
    advance_lifecycle_entry_objective)
from harnesses.runtime import StrategicGuidance, StrategicProposal, StrategicRequest
from tests.test_v7_strategy import _response
from tests.harness_fixtures import basic_harness_context


def test_v80_profile_resolves_and_rejects_mismatched_model():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _resolve_version_execution_profile
    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.0", "--model", "gpt-6-luna", "--reasoning-effort", "medium"])
    assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67) == "V8.0"
    assert args.hybrid_response_mode == "v8.0-coaching"
    args.model = "game2player-4b"
    with pytest.raises(SystemExit, match="model=gpt-6-luna"):
        _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=1, base_seed=67)
    corrected = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.0-corrected", "--model", "gpt-6-luna", "--reasoning-effort", "medium"])
    assert _resolve_version_execution_profile(corrected, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67) == "V8.0"
    assert corrected.hybrid_response_mode == "v8.0-coaching"
    v81 = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.1", "--model", "gpt-6-luna", "--reasoning-effort", "medium"])
    assert _resolve_version_execution_profile(v81, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67) == "V8.1"
    assert v81.hybrid_response_mode == "v8.1-coaching"
    assert v81.v81_lifecycle is None and v81.v81_action_rejection is None


def claim(text="reach exit", source="documented", evidence="public rules", confidence=0.8):
    if isinstance(evidence, str):
        kind = {"documented": "public_instruction", "visual": "screenshot",
                "hypothesis": "prior_knowledge"}[source]
        evidence = {"kind": kind, "reference": evidence,
                    "observation_id": "ep:0" if kind in {"screenshot", "prior_knowledge"} else None}
    return {"text": text, "source": source, "evidence": evidence, "confidence": confidence}


def model():
    return {"primary": claim(), "success_conditions": [claim("exit reached")],
        "failure_conditions": [], "resources": [], "constraints": [],
        "progress_indicators": [claim("exit visible", "visual", "screenshot")], "unknowns": [],
        "intermediate": [{"id": "move", "priority": 2, "claim": claim("move right")},
                         {"id": "start", "priority": 1, "claim": claim("begin play")}],
        "current_id": "move", "refinement_reason": "initial instructions"}


def test_objective_validation_priorities_and_schema():
    result = validate_objective_model(model())
    assert [x["id"] for x in result["intermediate"]] == ["start", "move"]
    schema = structured_response_schema(V80_RESPONSE_SCHEMA_VERSION, {"right"})
    assert "objective_model" in schema["required"]
    assert schema["properties"]["macro"]["items"]["anyOf"]
    for mutate in (lambda x: x.update(current_id="missing"),
                   lambda x: x["primary"].update(confidence=True),
                   lambda x: x["primary"].update(evidence=""),
                   lambda x: x["intermediate"].append(copy.deepcopy(x["intermediate"][0]))):
        bad = model(); mutate(bad)
        with pytest.raises(ValueError): validate_objective_model(bad)
    empty = model(); empty["primary"] = claim("", "hypothesis", "", 0.0)
    empty["current_id"] = ""; empty["intermediate"] = []
    assert not validate_objective_model(empty)["primary"]["text"]


def test_intermediate_objective_selection_preserves_knowledge_and_skips_completed():
    source = model()
    selected = select_current_objective(source, "start")
    assert selected["current_id"] == "start"
    assert selected["primary"] == source["primary"]
    assert next_intermediate_objective(selected, "start") == "move"
    assert next_intermediate_objective(selected, "start", unavailable_ids={"move"}) is None


def test_verified_active_transition_retires_only_lifecycle_entry_objective():
    source = model()
    source["current_id"] = "start"
    advanced, completed_id = advance_lifecycle_entry_objective(
        source, previous_state="title", current_state="active")
    assert completed_id == "start"
    assert advanced["current_id"] == "move"
    unrelated = copy.deepcopy(source)
    unrelated["intermediate"][1]["claim"] = claim("collect the battery")
    unchanged, completed_id = advance_lifecycle_entry_objective(
        unrelated, previous_state="title", current_state="active")
    assert completed_id is None
    assert unchanged["current_id"] == "start"


def test_active_transition_retires_objective_with_press_instruction():
    source = model()
    source["current_id"] = "start"
    source["intermediate"][1]["claim"] = claim(
        "The game is at its start screen; begin by pressing any key.")

    advanced, completed_id = advance_lifecycle_entry_objective(
        source, previous_state="title", current_state="active")

    assert completed_id == "start"
    assert advanced["current_id"] == "move"


def test_active_transition_retires_press_key_begin_before_play_objective():
    source = model()
    source["current_id"] = "start"
    source["intermediate"][1]["claim"] = claim(
        "The game is at its title screen; press any key to begin before play.")

    advanced, completed_id = advance_lifecycle_entry_objective(
        source, previous_state="title", current_state="active")

    assert completed_id == "start"
    assert advanced["current_id"] == "move"


def test_active_transition_retires_title_prompt_press_any_key_to_begin():
    source = model()
    source["current_id"] = "start"
    source["intermediate"][1]["claim"] = claim("Press Any Key to Begin!")

    advanced, completed_id = advance_lifecycle_entry_objective(
        source, previous_state="uncertain", current_state="active")

    assert completed_id == "start"
    assert advanced["current_id"] == "move"


def test_lifecycle_objective_transition_refreshes_guidance_without_redundant_model_request():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        harness._episode_id = "ep"
        objective_model = model()
        objective_model["current_id"] = "start"
        harness.strategic_state = {"objective_model": objective_model,
            "scene_state": {"objective": objective_model["primary"]["text"],
                "sub_objective": "begin play", "addressed_objective_id": "start"},
            "tactical_guidance": {"objective_id": "start", "immediate_objective": "begin play",
                "preferred_actions": ["start-key"], "ineffective_actions": ["old-key"]}}
        harness._active_reusable_behavior = {"behavior_type": "follow_target",
            "objective_id": "start", "applicability": {}}
        harness._active_behavior_started_s = time.monotonic()
        observation = HarnessObservation(1, 1.0, episode_id="ep", observation_id="ep:1")
        harness._advance_lifecycle_entry_objective(observation,
            previous_state="title", current_state="active", transition="title->active",
            evidence=("verified active gameplay",))
        assert harness.strategic_state["objective_model"]["current_id"] == "move"
        assert harness.strategic_state["scene_state"]["addressed_objective_id"] == "move"
        assert harness.strategic_state["tactical_guidance"]["objective_id"] == "move"
        assert harness.strategic_state["tactical_guidance"]["immediate_objective"] == "move right"
        assert harness.strategic_state["tactical_guidance"]["preferred_actions"] == []
        assert harness._active_reusable_behavior is None
        assert not harness._objective_refresh_pending
        await harness.close()
    asyncio.run(run())


def test_strategic_refresh_cannot_restore_lifecycle_completed_objective():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        harness._episode_id = "ep"
        prior = model(); prior["current_id"] = "move"
        harness.strategic_state = {"objective_model": prior, "scene_state": {}}
        harness._completed_objective_ids.add("start")
        proposed = model(); proposed["current_id"] = "start"
        now = time.monotonic()
        proposal = StrategicProposal(StrategicRequest("r", "ep", "ep:2", now,
            now + 30, "refresh", request_type="objective_understanding"),
            ActionContract().normalize([]), now,
            staged_strategic_update={"objective_model": proposed,
                "scene_state": {"addressed_objective_id": "start"}})
        harness._commit_strategic_update(proposal)
        assert harness.strategic_state["objective_model"]["current_id"] == "move"
        await harness.close()
    asyncio.run(run())


def test_objective_initialized_after_gameplay_is_active_advances_entry_objective():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
    harness._episode_id = "ep"
    harness.lifecycle_manager.state = "active"
    harness._latest_observation = HarnessObservation(12, 12.0, episode_id="ep",
        observation_id="ep:12", scene_id="ep:0")
    proposed = model()
    proposed["current_id"] = "start"
    now = time.monotonic()
    request = StrategicRequest("late-objective", "ep", "ep:8", now,
        now + 30, "initial objective", request_type="objective_understanding")
    proposal = StrategicProposal(request, ActionContract().normalize([]), now,
        guidance=StrategicGuidance("title screen", "begin play",
            preferred_actions=("start",), ineffective_actions=("old",)),
        staged_strategic_update={"objective_model": proposed,
            "scene_state": {"addressed_objective_id": "start",
                "sub_objective": "begin play"}})

    harness._commit_strategic_update(proposal)

    assert harness.strategic_state["objective_model"]["current_id"] == "move"
    assert harness._completed_objective_ids == {"start"}
    assert harness.strategic_state["scene_state"]["addressed_objective_id"] == "move"
    assert not harness._objective_refresh_pending
    assert harness.strategic_state["tactical_guidance"]["objective_id"] == "move"
    assert harness.strategic_state["tactical_guidance"]["immediate_objective"] == "move right"
    assert harness.strategic_state["tactical_guidance"]["preferred_actions"] == []


def test_entity_discovery_commit_registers_its_valid_progress_indicators():
    from harnesses.rewards import ProgressIndicator

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        objective_reward_mode="observe")
    harness._episode_id = "ep"
    now = time.monotonic()
    indicator = ProgressIndicator.from_mapping({
        "indicator_id": "battery", "objective_id": "primary", "label": "Battery",
        "category": "resource", "value_type": "numeric", "region": [0.8, 0.02, 0.1, 0.04],
        "extraction_method": "numeric_ocr", "reward_direction": "decrease",
        "importance": .8, "confidence": .9, "applicability": "visible HUD",
        "evidence": "A numeric battery value is visible in the screenshot.",
    }, observation_id="ep:1", screenshot_path="retained-frame.png")
    request = StrategicRequest("entity-request", "ep", "ep:1", now, now + 30,
        "discover visible entities and HUD indicators", request_type="entity_discovery")
    proposal = StrategicProposal(request, ActionContract().normalize([]), now,
        staged_strategic_update={"visual_entity_descriptions": [],
            "progress_indicators": [asdict(indicator)]})

    harness._commit_strategic_update(proposal)

    assert "battery" in harness.objective_reward_engine.indicators


def test_primary_persistence_and_evidence_based_refinement():
    old = validate_objective_model(model())
    new = model(); new["primary"] = claim("survive", "documented", "updated public rules", .9)
    new["refinement_reason"] = ""
    assert merge_objectives(old, new)["primary"] == old["primary"]
    new["refinement_reason"] = "objective shown on screen"
    assert merge_objectives(old, new)["primary"]["text"] == "survive"


def test_incomplete_update_preserves_established_objective_claims():
    old = validate_objective_model(model())
    update = model()
    update["success_conditions"] = []
    update["intermediate"] = []
    update["current_id"] = ""
    merged = merge_objectives(old, update)
    assert merged["success_conditions"] == old["success_conditions"]
    assert merged["intermediate"] == old["intermediate"]
    assert merged["current_id"] == old["current_id"]


def test_unsupported_high_confidence_replacement_cannot_degrade_evidence():
    old = validate_objective_model(model())
    update = model()
    update["primary"] = claim("collect every coin", "hypothesis", "guess", .99)
    update["refinement_reason"] = "new thought"
    assert merge_objectives(old, update)["primary"] == old["primary"]


def test_obsolete_claim_is_replaced_only_with_explicit_stronger_evidence():
    old = validate_objective_model(model())
    update = model()
    update["success_conditions"] = [claim("collect the key", "documented", "updated level rules", .95)]
    update["refinement_reason"] = "supersedes: exit reached; the updated rules require the key"
    merged = merge_objectives(old, update)
    assert [item["text"] for item in merged["success_conditions"]] == ["collect the key"]
    weaker = model()
    weaker["success_conditions"] = [claim("collect the key", "hypothesis", "guess", .99)]
    weaker["refinement_reason"] = "supersedes: exit reached; I suspect this changed"
    assert merge_objectives(old, weaker)["success_conditions"] == old["success_conditions"]


def test_objective_capacity_eviction_protects_current_and_uses_priority_and_evidence():
    old = model()
    old["intermediate"] = [
        {"id": f"item-{i}", "priority": 10, "claim": claim(
            f"old objective {i}", "hypothesis", f"prior {i}", .2)} for i in range(6)]
    old["current_id"] = "item-0"
    update = model()
    update["intermediate"] = [
        {"id": "item-0", "priority": 10, "claim": claim("old objective 0", "hypothesis", "prior 0", .2)},
        {"id": "new-important", "priority": 1,
         "claim": claim("new objective", "documented", "public instructions", .9)}]
    update["current_id"] = "item-0"
    update["refinement_reason"] = "new prioritized objective from public evidence"
    merged = merge_objectives(old, update)
    ids = {item["id"] for item in merged["intermediate"]}
    assert len(ids) == 6 and "item-0" in ids and "new-important" in ids


def test_resource_importance_can_decrease_with_new_evidence():
    old = model()
    old["resources"] = [{"id": "battery", "importance": "critical",
        "claim": claim("battery", "documented", "initial rules", .8)}]
    update = model()
    update["resources"] = [{"id": "battery", "importance": "low",
        "claim": claim("battery", "documented", "updated rules", .95)}]
    update["refinement_reason"] = "updated rules establish battery is optional"
    assert merge_objectives(old, update)["resources"][0]["importance"] == "low"


def test_objective_validation_failure_does_not_discard_valid_coaching():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        harness._episode_id = "ep"
        response = _response(execution_mode="macro",
            macro=[{"command": "wait", "duration_ms": 100}],
            objective_model=model(), addressed_objective_id="move")
        response["objective_model"]["current_id"] = "not-present"
        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            async def step(self, observation): return Decision(structured_response=response)
            async def close(self): pass
        harness.vlm = Backend()
        path = Path("/tmp/gca-v80-invalid-objective.png")
        Image.new("RGB", (48, 32)).save(path)
        now = time.monotonic()
        obs = HarnessObservation(0, 0, screenshot_path=path, episode_id="ep", observation_id="ep:0",
            captured_at_monotonic_s=now, remaining_s=20, public_info={"width": 48, "height": 32})
        req = StrategicRequest("r", "ep", "ep:0", now, now + 90, "objective", candidate_ids=("right", "idle", "jump"))
        proposal = await harness.propose(req, obs)
        assert proposal is not None and proposal.guidance.immediate_objective == "reach the exit"
        assert proposal.action_program is not None
        assert harness.metrics["objective_validation_errors"]
        await harness.close()
    asyncio.run(run())


def test_objective_guidance_is_consistent_with_accepted_model():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        harness._episode_id = "ep"
        now = time.monotonic()
        req = StrategicRequest("r", "ep", "ep:0", now, now + 30, "goal")
        update = {"objective_model": model(), "scene_state": {"objective": "collect unrelated items"}}
        proposal = StrategicProposal(req, ActionContract().normalize([]), now,
            staged_strategic_update=update)
        harness._commit_strategic_update(proposal)
        assert harness.strategic_state["scene_state"]["objective"] == "reach exit"
        await harness.close()
    asyncio.run(run())


def test_persistent_resource_definition_is_separate_from_transient_scene_reading():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        harness._episode_id = "ep"
        established = model()
        established["resources"] = [{"id": "battery", "importance": "critical",
            "claim": claim("battery powers movement", "documented", "rules#battery")}]
        now = time.monotonic()
        first = StrategicProposal(StrategicRequest("r1", "ep", "ep:0", now, now + 20, "goal"),
            ActionContract().normalize([]), now, proposal_id="p1",
            staged_strategic_update={"objective_model": established, "scene_state": {"resource_observations": {"battery": 5}}})
        harness._commit_strategic_update(first)
        incomplete = model(); incomplete["resources"] = []; incomplete["refinement_reason"] = ""
        second = StrategicProposal(StrategicRequest("r2", "ep", "ep:1", now, now + 20, "goal"),
            ActionContract().normalize([]), now, proposal_id="p2",
            staged_strategic_update={"objective_model": incomplete,
                "scene_state": {"resource_observations": {"battery": 2}}})
        harness._commit_strategic_update(second)
        assert harness.strategic_state["objective_model"]["resources"][0]["importance"] == "critical"
        assert harness.strategic_state["scene_state"]["resource_observations"]["battery"] == 2
        await harness.close()
    asyncio.run(run())


def test_resource_importance_and_structured_evidence_provenance_are_required():
    value = model()
    value["resources"] = [{"id": "battery", "importance": "critical",
        "claim": claim("battery powers movement", "documented", "rules") }]
    value["primary"]["evidence"] = {"kind": "public_instruction", "reference": "rules#objective", "observation_id": None}
    parsed = validate_objective_model(value)
    assert parsed["resources"][0]["importance"] == "critical"
    assert parsed["primary"]["evidence"]["reference"] == "rules#objective"


def test_non_visual_evidence_may_omit_observation_id_but_screenshot_may_not():
    value = model()
    del value["primary"]["evidence"]["observation_id"]
    parsed = validate_objective_model(value, observation_ids={"ep:0"})
    assert parsed["primary"]["evidence"]["observation_id"] is None
    value["primary"]["source"] = "visual"
    value["primary"]["evidence"] = {"kind": "screenshot", "reference": "HUD", "observation_id": "ep:other"}
    with pytest.raises(ValueError, match="unavailable observation"):
        validate_objective_model(value, observation_ids={"ep:0"})


def test_paraphrasing_same_objective_identity_does_not_reset_cpu_trial():
    from harnesses.runtime import StrategicGuidance
    from harnesses.cpu.adaptive_explorer import AdaptiveExplorer
    explorer = AdaptiveExplorer()
    first = StrategicGuidance("scene", "move right", objective_id="move")
    second = StrategicGuidance("scene", "head east", objective_id="move")
    explorer.set_guidance(first)
    explorer._active_trial_action = 3
    explorer._active_trial_remaining = 2
    explorer.set_guidance(second)
    assert explorer._active_trial_action == 3
    assert explorer._active_trial_remaining == 2


def test_strategy_trial_restarts_only_when_stable_objective_id_changes():
    async def run():
        from harnesses.strategy import StrategyTrial
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        harness._episode_id = "ep"
        old = model()
        harness.strategic_state = {"objective_model": old, "scene_state": {"objective": "reach exit"}}
        harness._active_strategy_trial = StrategyTrial("old", 1, "move right", "continue",
            (), (), time.monotonic(), "ep:0", objective_id="move")
        update = model()
        update["current_id"] = "start"
        update["refinement_reason"] = "new intermediate has supporting public instruction"
        now = time.monotonic()
        req = StrategicRequest("r", "ep", "ep:1", now, now + 30, "goal")
        staged = {"objective_model": update, "scene_state": {"objective": "paraphrased primary",
            "sub_objective": "begin play", "addressed_objective_id": "start",
            "strategy": {"decision": "continue", "expected_outcomes": [], "reassessment_conditions": []}}}
        harness._commit_strategic_update(StrategicProposal(req, ActionContract().normalize([]), now,
            proposal_id="new", staged_strategic_update=staged))
        assert harness._active_strategy_trial.strategy_id != "old"
        assert harness._active_strategy_trial.objective_id == "start"
        assert any(item.get("reason") == "active objective changed"
                   for item in harness.metrics["strategy_lifecycles"])
        await harness.close()
    asyncio.run(run())


def test_objective_proposal_commit_and_episode_isolation(tmp_path: Path):
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        harness._episode_id = "ep"
        ids = ("right", "jump", "idle")
        response = _response(macro=[], objective_model=model(), addressed_objective_id="move")
        del response["objective_model"]["primary"]["evidence"]["observation_id"]
        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            async def step(self, observation): return Decision(structured_response=response)
            async def close(self): pass
        harness.vlm = Backend()
        path = tmp_path / "shot.png"; Image.new("RGB", (48, 32)).save(path)
        now = time.monotonic()
        obs = HarnessObservation(0, 0, screenshot_path=path, episode_id="ep", observation_id="ep:0",
            captured_at_monotonic_s=now, remaining_s=20, public_info={"width": 48, "height": 32},
            policy_state={"trusted_score": 999})
        req = StrategicRequest("r", "ep", "ep:0", now, now + 90, "objective", candidate_ids=ids)
        proposal = await harness.propose(req, obs)
        assert proposal.guidance.immediate_objective == "move right"
        assert not harness.metrics["objective_validation_errors"]
        assert harness.strategic_state == {}  # no activation: proposal parsing is side-effect-free
        harness._commit_strategic_update(proposal)
        assert harness.strategic_state["objective_model"]["current_id"] == "move"
        assert harness.strategic_state["scene_state"]["addressed_objective_id"] == "move"
        assert "trusted_score" not in str(harness.strategic_state)
        invalid = StrategicProposal(StrategicRequest("r2", "other", "other:0", now, now + 90, "x"),
            ActionContract().normalize([]), now, staged_strategic_update={"objective_model": model()})
        harness._commit_strategic_update(invalid)
        assert harness.metrics["strategic_updates_rejected"] == 1
        await harness.close()
    asyncio.run(run())


def test_objectives_survive_scene_state_reset_and_reset_on_new_game():
    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.0-coaching")
        class Backend:
            async def reset(self, context): pass
            async def close(self): pass
        harness.vlm = Backend()
        context = basic_harness_context()
        await harness.activate(context)
        harness._episode_id = "episode-1"
        now = time.monotonic()
        req = StrategicRequest("r", "episode-1", "episode-1:0", now, now + 30, "goal")
        update = {"objective_model": model(), "scene_state": {"objective": "move right"}}
        harness._commit_strategic_update(StrategicProposal(req, ActionContract().normalize([]), now,
            proposal_id="p", staged_strategic_update=update))
        harness.strategic_state["scene_state"] = {}
        assert harness.strategic_state["objective_model"]["primary"]["text"] == "reach exit"
        await harness.activate(context)
        assert set(harness.strategic_state) == {"provisional_objective"}
        assert harness.strategic_state["provisional_objective"]["status"] == "provisional"
        await harness.close()
    asyncio.run(run())
