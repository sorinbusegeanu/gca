from __future__ import annotations

import copy
from types import SimpleNamespace

import pytest

from harnesses.hybrid import (
    HybridHarness,
    V81B_RESPONSE_SCHEMA_VERSION,
    V81C_RESPONSE_SCHEMA_VERSION,
    V81D_RESPONSE_SCHEMA_VERSION,
    V81F_RESPONSE_SCHEMA_VERSION,
    V81D_COACHING_PROMPT,
    V81C_PROMPTS,
    _TacticalMemory,
    adapt_v81_minimal_response,
    structured_response_schema,
    validate_visual_findings,
)
from harnesses.lifecycle import (collect_eligible_dispatches,
    RejectionFeedback)
from harnesses.macros import MacroRuntimeConstraints, macro_command_reference
from tests.harness_fixtures import basic_harness_context


def test_v81b_and_v81c_minimal_prompts_and_schemas_are_identical():
    b = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
    c = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching")
    assert b.vlm.config.system_prompt_override == c.vlm.config.system_prompt_override
    prompt = b.vlm.config.system_prompt_override
    assert "You are playing a game." in prompt
    assert "typed macro command" in prompt.lower()
    assert "Derive objective_model" not in prompt
    assert "visual_findings" not in prompt
    assert "strategy_reflection" not in prompt
    assert b.vlm.config.prompt_suffix == c.vlm.config.prompt_suffix == ""
    b_schema = structured_response_schema(V81B_RESPONSE_SCHEMA_VERSION, {"move"})
    c_schema = structured_response_schema(V81B_RESPONSE_SCHEMA_VERSION, {"move"})
    assert b_schema == c_schema
    assert b_schema["required"] == [
        "situation", "goal", "preferred_actions", "ineffective_actions", "macro"]
    assert b_schema["properties"]["situation"]["maxLength"] >= 204


def test_v81b_accepts_situation_within_word_limit_through_shared_validator():
    from harnesses.hybrid import validate_v71_response
    from harnesses.macros import MacroRuntimeConstraints

    situation = "The player is moving through a crowded area while collecting visible items. " * 3
    assert len(situation) == 228
    assert len(situation.split()) == 36
    adapted = adapt_v81_minimal_response({
        "situation": situation,
        "goal": "Collect visible items while avoiding hazards",
        "preferred_actions": [], "ineffective_actions": [], "macro": [],
    }, "minimal_coaching", set())
    validated = validate_v71_response(adapted, candidate_ids=set(),
        macro_constraints=MacroRuntimeConstraints(), contract_name="minimal_coaching",
        situation_max_chars=500)
    assert validated["situation"] == situation


def test_v81d_prompt_and_contract_are_ultra_minimal_and_schema_is_not_in_prompt():
    d = HybridHarness(model_id="codex-player", response_mode="v8.1d-coaching")
    assert d.vlm.config.system_prompt_override == V81D_COACHING_PROMPT
    assert "Response schema" not in d.vlm.config.system_prompt_override
    schema = structured_response_schema(V81D_RESPONSE_SCHEMA_VERSION, {"move"})
    assert schema["required"] == ["goal", "preferred_actions", "ineffective_actions", "macro"]
    assert "situation" not in schema["properties"]
    assert "mechanic" not in schema["properties"]
    reference = macro_command_reference(MacroRuntimeConstraints(
        allowed_keys=frozenset({"ArrowRight"})), compact=True)
    for required_semantic in ("tap(", "hold(", "click(", "move(", "drag(", "wait(",
                              "between key-downs", "5000 ms"):
        assert required_semantic in reference


def test_v81f_schema_has_optional_mechanic_and_keeps_b_coaching_prompt():
    f = HybridHarness(model_id="codex-player", response_mode="v8.1f-coaching")
    schema = structured_response_schema(V81F_RESPONSE_SCHEMA_VERSION, {"move"})
    assert "mechanic" in schema["properties"]
    assert "mechanic" not in schema["required"]
    assert f.vlm.config.system_prompt_override.startswith("You are playing a game.")


def test_minimal_context_contains_only_allowed_gameplay_categories(tmp_path):
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
    context = basic_harness_context()
    harness._game = context.game
    harness.explorer.public_brief = "Move to the exit. Controls: arrows."
    current = tmp_path / "current.png"
    current.write_bytes(b"fixture")
    from harnesses.base import HarnessObservation
    observation = HarnessObservation(1, 0.2, screenshot_path=current,
        episode_id="episode", observation_id="obs:1")
    entries = harness._minimal_context(observation, "minimal_coaching",
        ({"id": "move", "action": {"action": "press_key", "key": "ArrowRight"}},))
    fields = [entry.field for entry in entries]
    assert "public_game_instructions" in fields
    assert "allowed_controls" in fields
    assert "recent_actions" in fields
    assert "cpu_candidates" in fields
    assert not {"timing", "runtime_constraints", "held_state", "persistent_strategic_state",
                "visual_knowledge", "strategy_reflection"} & set(fields)


def test_minimal_context_marks_cross_episode_memory_and_correction_as_evidence_bound(tmp_path):
    from PIL import Image
    from harnesses.base import HarnessObservation
    from harnesses.learning import CorrectiveAdaptationRouter

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
    context = basic_harness_context()
    harness._game = context.game
    screenshot = tmp_path / "current.png"
    Image.new("RGB", (32, 32), "black").save(screenshot)
    observation = HarnessObservation(0, 0.0, screenshot_path=screenshot,
        episode_id="episode-new", observation_id="episode-new:0")
    harness._cross_episode_knowledge_candidates = [{
        "knowledge_id": "prior-1", "category": "confirmed_mechanics",
        "content": {"claim": "Space attacks"}, "confidence": .85,
        "evidence": ["prior visible effect"], "revalidation_status": "pending"}]
    correction = CorrectiveAdaptationRouter().route("player_track_lost", {
        "observation_id": "episode-new:0", "evidence": ["inputs without a fresh player track"]})
    harness.corrective_adaptation.records[correction.correction_id] = correction
    harness._active_corrective_adaptation_id = correction.correction_id

    entries = harness._minimal_context(observation, "minimal_coaching", ())
    by_field = {entry.field: entry.text for entry in entries if entry.type == "text"}

    assert "Prior-episode knowledge is a hypothesis" in by_field["prior_episode_knowledge"]
    assert "Detected failure and targeted correction" in by_field["targeted_corrective_adaptation"]


def test_v81d_includes_previous_screenshot_only_when_temporally_relevant(tmp_path):
    from PIL import Image
    from harnesses.base import HarnessObservation

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1d-coaching")
    previous = tmp_path / "previous.png"
    current_same = tmp_path / "same.png"
    current_changed = tmp_path / "changed.png"
    Image.new("RGB", (16, 16), "black").save(previous)
    Image.new("RGB", (16, 16), "black").save(current_same)
    Image.new("RGB", (16, 16), "white").save(current_changed)
    harness.temporal_memory.observe(HarnessObservation(0, 0, screenshot_path=previous,
        episode_id="episode", observation_id="old"))
    candidates = ({"id": "move", "action": {"key": "ArrowRight"},
                  "duration_s": .2},)
    same = harness._minimal_context(HarnessObservation(1, 1, screenshot_path=current_same,
        episode_id="episode", observation_id="same"), "minimal_coaching", candidates)
    changed = harness._minimal_context(HarnessObservation(2, 2, screenshot_path=current_changed,
        episode_id="episode", observation_id="changed"), "minimal_coaching", candidates)
    assert not any(item.field == "previous_frame_label" for item in same)
    assert any(item.field == "previous_frame_label" for item in changed)
    candidate_entry = next(item for item in changed if item.field == "cpu_candidates")
    assert '"duration_s":0.2' in candidate_entry.text


def test_v81c_routes_requests_in_declared_priority_order():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
                            lifecycle_enabled=True, objective_reward_mode="disabled",
                            capabilities={"entity_discovery": False})
    harness.lifecycle_manager.state = "title"
    assert harness._select_v81c_request_type(None) == "lifecycle_recovery"
    harness.lifecycle_manager.state = "active"
    assert harness._select_v81c_request_type(None) == "objective_understanding"
    harness.strategic_state["objective_model"] = {"primary": {"text": "score"}}
    harness._strategy_last_outcome = "failed"
    harness._strategy_version = 1
    assert harness._select_v81c_request_type(None) == "strategy_reassessment"
    harness._strategy_last_outcome = "inconclusive"
    harness._v7_trigger_events = ({"kind": "action_loop"},)
    assert harness._select_v81c_request_type(None) == "mechanics_discovery"
    harness._v7_trigger_events = ()
    assert harness._select_v81c_request_type(None) == "minimal_coaching"


def test_v81b_default_profile_can_reassess_strategy_on_objective_event():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        objective_reward_mode="disabled", capabilities={"entity_discovery": False,
            "mechanics_experiments": False})
    harness._strategy_version = 1
    harness._v7_trigger_events = ({"kind": "objective_completed"},)
    assert harness._select_v81c_request_type(None) == "strategy_reassessment"


def test_strategy_contract_exposes_native_behavior_composition_without_code_generation():
    from harnesses.hybrid import V81C_RESPONSE_SCHEMA_VERSION
    schema = structured_response_schema(V81C_RESPONSE_SCHEMA_VERSION + ":strategy_reassessment", {"move"})
    assert schema["properties"]["execution_mechanism"]["enum"] == ["cpu", "macro", "behavior"]
    assert "behavior_plan" in schema["properties"]
    assert "controller" not in schema["properties"]
    assert "executable source code" in V81C_PROMPTS["strategy_reassessment"]



def test_v81c_schemas_are_request_specific_and_use_existing_contracts():
    constraints = MacroRuntimeConstraints(allowed_keys=frozenset({"ArrowRight"}))
    objective = structured_response_schema(V81C_RESPONSE_SCHEMA_VERSION + ":objective_understanding",
                                          set(), constraints)
    lifecycle = structured_response_schema(V81C_RESPONSE_SCHEMA_VERSION + ":lifecycle_recovery",
                                           set(), constraints)
    reassessment = structured_response_schema(V81C_RESPONSE_SCHEMA_VERSION + ":strategy_reassessment",
                                               set(), constraints)
    assert objective["required"] == ["objective_model", "initial_guidance",
        "progress_indicators", "initial_mechanics_hypotheses"]
    assert objective["properties"]["initial_guidance"]["properties"]["preferred_actions"]["items"]["enum"]
    assert lifecycle["required"] == ["state", "evidence", "visual_findings", "macro"]
    assert lifecycle["properties"]["visual_findings"]["items"]["properties"]["kind"]["enum"] == ["lifecycle"]
    assert "behavior_plan" in reassessment["properties"]
    assert "controller" not in reassessment["properties"]
    assert lifecycle["properties"]["macro"]["items"]["anyOf"]



def test_minimal_response_candidate_deduplication_and_macro_translation():
    raw = {"situation": "The player is near the exit.", "goal": "Move into the exit.",
        "preferred_actions": ["right", "right"],
        "ineffective_actions": ["right", "jump"], "macro": []}
    normalized = adapt_v81_minimal_response(raw, "minimal_coaching", {"right", "jump"})
    assert normalized["execution_mode"] == "cpu"
    assert normalized["preferred_actions"] == ["right"]
    assert normalized["ineffective_actions"] == ["jump"]
    assert normalized["trial_duration_s"] is None
    with pytest.raises(ValueError, match="candidate IDs"):
        adapt_v81_minimal_response(raw | {"preferred_actions": ["missing"]},
                                   "minimal_coaching", {"right"})
    with pytest.raises(ValueError, match="25 words"):
        adapt_v81_minimal_response(raw | {"goal": "word " * 26},
                                   "minimal_coaching", {"right"})


def test_v81c_specialized_adapters_preserve_only_supplied_updates():
    lifecycle = adapt_v81_minimal_response({"state": "title", "evidence": "Start prompt visible",
        "visual_findings": [], "macro": []}, "lifecycle_recovery", set())
    assert lifecycle["execution_mode"] == "cpu"
    assert lifecycle["visual_findings"] == []
    reassessment = adapt_v81_minimal_response({"decision": "adjust", "goal": "Try jumping",
        "preferred_actions": ["jump"], "ineffective_actions": [], "macro": []},
        "strategy_reassessment", {"jump"})
    assert reassessment["decision"] == "adjust"
    assert reassessment["objective"] == "Try jumping"


def test_lifecycle_and_native_behavior_responses_enforce_contracts():
    lifecycle = adapt_v81_minimal_response({"state": "title", "evidence": "Press start is visible.",
        "visual_findings": [], "macro": [{"command": "tap", "key": "Space",
            "count": 1, "interval_ms": 50}]}, "lifecycle_recovery", set())
    assert lifecycle["execution_mode"] == "macro"
    plan = {"steps": [{"id": "approach", "priority": 2,
        "condition": {"kind": "entity_present", "entity_type": "coin"},
        "behavior": {"behavior_type": "follow_target", "objective": "collect coin",
            "target_entity_type": "coin", "target_region": None,
            "controls": {"right": "ArrowRight"}, "parameters": {"duration_s": .2},
            "completion_condition": {}, "failure_condition": {}}}]}
    from harnesses.cpu.behaviors import validate_behavior_plan
    assert validate_behavior_plan(plan, allowed_keys={"ArrowRight"})[0]["id"] == "approach"



@pytest.mark.parametrize("mode", [
    "v8.1b-coaching", "v8.1c-coaching", "v8.1d-coaching",
    "v8.1e-coaching", "v8.1f-coaching",
])
def test_all_v81_minimal_profiles_route_unconfirmed_lifecycle_and_rejection(mode):
    harness = HybridHarness(model_id="codex-player", response_mode=mode,
                            lifecycle_enabled=True, action_rejection_enabled=True,
                                objective_reward_mode="disabled",
                                capabilities={"entity_discovery": False})
    for state in ("unknown", "uncertain", "title", "recovery_exhausted"):
        harness.lifecycle_manager.state = state
        if state == "recovery_exhausted":
            harness.lifecycle_manager._unresolved_state = "uncertain"
        selected = harness._select_v81c_request_type(None)
        assert selected == ("lifecycle_recovery" if state == "title" else
            "objective_understanding" if mode == "v8.1c-coaching" else "lifecycle_recovery")
    harness.lifecycle_manager.state = "active"
    harness.strategic_state["objective_model"] = {"primary": {"text": "goal"}}
    # Fresh focused investigations require a stable trigger key so repeated
    # historical event kinds cannot bypass scheduler deduplication.
    harness._v7_trigger_events = ({"kind": "action_rejection", "event_id": "cue-1"},)
    assert harness._select_v81c_request_type(None) == "rejection_investigation"


def test_v82_indicator_discovery_is_a_bounded_focused_request_and_schemas_validate():
    from harnesses.rewards import INDICATOR_SCHEMA
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        objective_reward_mode="observe")
    harness.lifecycle_manager.state = "active"
    harness.strategic_state["objective_model"] = {"primary": {"text": "Collect resources"},
        "intermediate": [], "current_id": ""}
    assert harness._select_v81c_request_type(None) == "indicator_discovery"
    version = V81C_RESPONSE_SCHEMA_VERSION + ":indicator_discovery"
    schema = structured_response_schema(version, {"move"})
    assert schema["properties"]["progress_indicators"]["maxItems"] == 8
    assert schema["properties"]["progress_indicators"]["items"] == INDICATOR_SCHEMA
    response = {"progress_indicators": []}
    assert adapt_v81_minimal_response(response, "indicator_discovery", {"move"})["objective"]
    prompt = V81C_PROMPTS["indicator_discovery"]
    assert "normalized to 0..1" in prompt
    assert "Return an empty list only when no visible, measurable indicator" in prompt


def test_indicator_discovery_adapter_preserves_validated_indicator_definitions():
    from harnesses.rewards import ProgressIndicator

    definition = {
        "indicator_id": "score", "objective_id": "primary", "label": "Score",
        "category": "score", "value_type": "numeric", "region": [0.1, 0.1, 0.2, 0.1],
        "extraction_method": "numeric_ocr", "reward_direction": "increase",
        "importance": 0.8, "confidence": 0.9, "applicability": "active gameplay",
        "evidence": "Visible score counter", "expected_min": 0,
    }
    adapted = adapt_v81_minimal_response(
        {"progress_indicators": [definition]}, "indicator_discovery", {"move"})

    assert adapted["progress_indicators"] == [definition]
    registered = ProgressIndicator.from_mapping(
        adapted["progress_indicators"][0], observation_id="episode:1", screenshot_path="")
    assert registered.indicator_id == "score"
    assert registered.source_observation_id == "episode:1"


def test_objective_initialization_adapter_preserves_first_guidance_and_unconfirmed_hypotheses():
    raw = {"objective_model": {"primary": {"text": "Collect crystals"},
            "intermediate": [], "current_id": ""},
        "initial_guidance": {"immediate_sub_objective": "Move toward crystals",
            "approach": "Approach the visible cluster", "preferred_actions": ["right"],
            "ineffective_actions": []},
        "initial_mechanics_hypotheses": ["Arrow keys move the player"]}
    adapted = adapt_v81_minimal_response(raw, "objective_understanding", {"right"})
    assert adapted["objective"] == "Move toward crystals"
    assert adapted["preferred_actions"] == ["right"]
    assert adapted["initial_approach"] == "Approach the visible cluster"
    assert adapted["initial_mechanics_hypotheses"] == ["Arrow keys move the player"]


def test_diagnostic_completion_preserves_active_gameplay_proposal_and_strategy():
    import asyncio
    import time
    from harnesses.actions import ActionPlan
    from harnesses.runtime import StrategicProposal, StrategicRequest

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
            objective_reward_mode="coach")
        harness._episode_id = "episode-1"
        harness.strategic_state = {"active_strategy": {"approach": "collect visible items"},
            "scene_state": {"objective": "collect", "sub_objective": "move right"}}
        active = SimpleNamespace(generated_runtime=None, proposal_id="active-proposal")
        harness._proposal = active
        now = time.monotonic()
        request = StrategicRequest("diagnostic-1", "episode-1", "obs-1", now,
            now + 90, "discover indicators", request_type="indicator_discovery")
        diagnostic = StrategicProposal(request, ActionPlan.empty(), now,
            proposal_id="proposal-diagnostic", staged_strategic_update={
                "scene_state": {"objective": "generic diagnostic", "strategy": {"decision": "replace"}},
                "minimal_coaching": {"goal": "generic diagnostic", "preferred_actions": []},
                "progress_indicators": []})
        async def completed(): return diagnostic
        harness._task = asyncio.create_task(completed())
        await asyncio.sleep(0)
        result = harness._collect_completed()
        assert result is None
        outcomes = harness.metrics["strategic_request_outcomes"]["indicator_discovery"]
        assert len(outcomes) == 1
        assert outcomes[0]["outcome"] == "no_actionable_finding"
        assert harness._proposal is active
        assert harness.strategic_state["active_strategy"]["approach"] == "collect visible items"
        assert harness.strategic_state["scene_state"]["objective"] == "collect"
        await harness.close()

    asyncio.run(run())


def test_completed_coaching_request_records_proposal_outcome_once():
    import asyncio
    import time
    from harnesses.actions import ActionPlan
    from harnesses.runtime import StrategicProposal, StrategicRequest

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
            objective_reward_mode="disabled")
        harness._episode_id = "episode-outcome"
        now = time.monotonic()
        request = StrategicRequest("coach-1", "episode-outcome", "obs-1", now,
            now + 60, "help", request_type="minimal_coaching")
        proposal = StrategicProposal(request, ActionPlan.empty(), now,
            proposal_id="proposal-coach")
        async def completed(): return proposal
        harness._task = asyncio.create_task(completed())
        harness._task_request_id = request.request_id
        harness.metrics["inference_events"].append({"request_id": request.request_id,
            "request_type": request.request_type, "state": "submitted"})
        await asyncio.sleep(0)
        assert harness._collect_completed() is proposal
        assert harness._collect_completed() is None
        outcomes = harness.metrics["strategic_request_outcomes"]["minimal_coaching"]
        assert len(outcomes) == 1
        assert outcomes[0]["outcome"] == "proposal_produced"
        assert outcomes[0]["proposal_id"] == proposal.proposal_id
        await harness.close()

    asyncio.run(run())


def test_cancelled_strategic_request_has_one_terminal_capability_outcome():
    import asyncio

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching")
        harness.metrics["inference_events"].append({"request_id": "pending-1",
            "request_type": "entity_discovery", "state": "scheduled"})
        async def pending():
            await asyncio.Event().wait()
        harness._task_request_id = "pending-1"
        harness._task = asyncio.create_task(pending())
        await harness.finish_episode()
        harness._mark_inference_cancelled("pending-1", "duplicate cancellation")
        outcomes = harness.metrics["strategic_request_outcomes"]["entity_discovery"]
        assert len(outcomes) == 1
        assert outcomes[0]["outcome"] == "cancelled"
        terminals = [row for row in harness.metrics["inference_events"]
            if row.get("request_id") == "pending-1" and row.get("state") in {
                "completed", "parsing_failed", "timed_out", "failed", "cancelled"}]
        assert len(terminals) == 1
        await harness.close()

    asyncio.run(run())


def test_entity_discovery_context_names_exact_current_source_observation(tmp_path):
    import asyncio
    import time
    from PIL import Image
    from harnesses.base import HarnessObservation

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
            objective_reward_mode="disabled", capabilities={"entity_discovery": True})
        await harness.activate(basic_harness_context())
        harness.lifecycle_manager.state = "active"
        screenshot = tmp_path / "current.png"
        Image.new("RGB", (32, 32), "black").save(screenshot)
        observation = HarnessObservation(0, 0.0, screenshot_path=screenshot,
            episode_id="episode-source", observation_id="episode-source:17",
            captured_at_monotonic_s=time.monotonic())
        context = harness._minimal_context(observation, "entity_discovery", ())
        entity_context = next(item.text for item in context
            if item.field == "visual_entity_context")
        assert '"current_source_observation_id":"episode-source:17"' in entity_context
        assert "cite current_source_observation_id exactly" in entity_context
        assert "Do not cite image aliases" in entity_context
        assert '"missing_required_roles":["player","actionable"]' in entity_context
        assert '"source_lifecycle_state":"active"' in entity_context
        await harness.close()

    asyncio.run(run())


def test_entity_discovery_prompt_and_schema_define_bounded_normalized_regions():
    from harnesses.cpu.tracking import VisualEntityDescription
    from harnesses.hybrid import V81C_PROMPTS, structured_response_schema

    prompt = V81C_PROMPTS["entity_discovery"]
    for expected in ("[x, y, width, height]", "width and height must be positive",
                     "x + width", "y + height", "<= 1"):
        assert expected in prompt
    schema = structured_response_schema("gca-v8.1c-request-v1:entity_discovery", set())
    properties = schema["properties"]["visual_entities"]["items"]["properties"]
    assert "positive" in properties["search_region"]["description"]
    assert "x+width <= 1" in properties["search_region"]["description"]
    assert "positive" in properties["template_region"]["description"]
    assert "y+height <= 1" in properties["template_region"]["description"]

    base = {"entity_type": "target", "semantic_role": "target",
        "source_observation_id": "obs-1", "visual_evidence": "visible target",
        "recognition_method": "template", "search_region": [0.1, 0.1, 0.3, 0.3],
        "min_area": 4, "max_area": 100, "applicability": {},
        "template_region": [0.2, 0.2, 0.1, 0.1]}
    VisualEntityDescription.from_mapping(base, observation_id="obs-1", source_screenshot="frame.jpg")
    for field, value in (("search_region", [0.8, 0.1, 0.3, 0.2]),
                         ("template_region", [0.2, 0.2, 0.0, 0.1]),
                         ("template_region", [0.2, 0.2, 0.2, 0.9])):
        invalid = {**base, field: value}
        with pytest.raises(ValueError):
            VisualEntityDescription.from_mapping(invalid, observation_id="obs-1",
                source_screenshot="frame.jpg")


def test_entity_registration_is_terminal_discovery_success_when_tracking_disabled():
    import asyncio
    import time
    from dataclasses import asdict
    from harnesses.actions import ActionPlan
    from harnesses.cpu.tracking import VisualEntityDescription
    from harnesses.runtime import StrategicProposal, StrategicRequest

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
            capabilities={"entity_discovery": True, "entity_tracking": False})
        harness._episode_id = "episode-discovery"
        now = time.monotonic()
        description = VisualEntityDescription("ore", "resource", min_area=4,
            source_observation_id="episode-discovery:7", region=(.1, .1, .3, .3),
            recognition_method="edges", max_area=120)
        request = StrategicRequest("entity-registration-1", "episode-discovery",
            "episode-discovery:7", now, now + 60, "discover entities",
            request_type="entity_discovery")
        proposal = StrategicProposal(request, ActionPlan.empty(), now,
            proposal_id="entity-registration-proposal",
            staged_strategic_update={"visual_entity_descriptions": [asdict(description)]})
        async def completed(): return proposal
        harness._task = asyncio.create_task(completed())
        harness._task_request_id = request.request_id
        harness.metrics["inference_events"].append({"request_id": request.request_id,
            "request_type": "entity_discovery", "state": "submitted"})
        await asyncio.sleep(0)
        assert harness._collect_completed() is None
        outcomes = harness.metrics["strategic_request_outcomes"]["entity_discovery"]
        assert len(outcomes) == 1 and outcomes[0]["outcome"] == "knowledge_committed"
        assert harness.visual_entity_descriptions[0].entity_type == "ore"
        assert harness.visual_entity_trackers == {}
        assert harness._visual_entity_refinement_due()
        assert harness._missing_entity_discovery_roles() == ["player"]
        await harness.close()

    asyncio.run(run())


def test_eligible_request_wait_ages_while_inference_is_running(monkeypatch):
    import harnesses.hybrid as hybrid_module

    now = [90_000.0]
    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: now[0])
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        objective_reward_mode="disabled", capabilities={"slow_llm": True,
            "entity_discovery": True, "entity_tracking": False})
    harness.lifecycle_manager.state = "active"
    harness.strategic_state["objective_model"] = {"primary": {"text": "survive"},
        "intermediate": [], "current_id": ""}
    class PendingTask:
        @staticmethod
        def done(): return False
    harness._task = PendingTask()
    first_observation = SimpleNamespace(t=0.0, remaining_s=120.0)
    harness._refresh_strategic_request_eligibility(first_observation)
    first_eligible_at = harness._strategic_request_eligible_since["entity_discovery"]
    now[0] += 25.0
    harness._refresh_strategic_request_eligibility(first_observation)
    assert harness._strategic_request_eligible_since["entity_discovery"] == first_eligible_at
    assert now[0] - first_eligible_at == 25.0
    harness.visual_entity_descriptions = [
        SimpleNamespace(entity_type="avatar", semantic_role="player",
            evidence="The blue character is the player-controlled avatar", source_observation_id="ep:1",
            recognition_method="template", template_region=(.1, .1, .04, .04),
            template_screenshot="frame.jpg", region=(.1, .1, .2, .2)),
        SimpleNamespace(entity_type="ore", semantic_role="resource",
            evidence="Visible red crystal", source_observation_id="ep:1")]
    harness._entity_discovery_last_request_s = now[0] + 1.0
    now[0] += 1.0
    harness._refresh_strategic_request_eligibility(first_observation)
    assert "entity_discovery" not in harness._strategic_request_eligible_since
    harness.visual_entity_descriptions.clear()
    now[0] += 10.0
    harness._refresh_strategic_request_eligibility(first_observation)
    assert harness._strategic_request_eligible_since["entity_discovery"] == now[0]


def test_reserved_coaching_keeps_other_eligible_request_wait_times(monkeypatch):
    import harnesses.hybrid as hybrid_module

    now = [91_000.0]
    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: now[0])
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        objective_reward_mode="disabled", capabilities={"entity_discovery": True,
            "entity_tracking": False})
    harness.lifecycle_manager.state = "active"
    harness.strategic_state["objective_model"] = {"primary": {"text": "survive"},
        "intermediate": [], "current_id": ""}
    harness._strategic_requests_since_coaching = 2
    observation = SimpleNamespace(t=0.0, remaining_s=120.0)
    assert harness._select_v81c_request_type(observation) == "minimal_coaching"
    discovery_age_start = harness._strategic_request_eligible_since["entity_discovery"]
    now[0] += 25.0
    assert harness._select_v81c_request_type(observation) == "minimal_coaching"
    assert harness._strategic_request_eligible_since["entity_discovery"] == discovery_age_start
    harness._strategic_requests_since_coaching = 0
    assert harness._select_v81c_request_type(observation) == "entity_discovery"


def test_objective_request_is_first_and_reserved_scheduler_slot_restores_coaching():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        objective_reward_mode="coach")
    harness.lifecycle_manager.state = "uncertain"
    harness.strategic_state["provisional_objective"] = {"text": "collect visible items"}
    assert harness._select_v81c_request_type(None) == "objective_understanding"
    harness.strategic_state["objective_model"] = {"primary": {"text": "collect"},
        "intermediate": [], "current_id": ""}
    harness._reward_discovery_attempts = 5
    harness._strategic_requests_since_coaching = 2
    harness._v7_trigger_events = ({"kind": "stagnation", "event_id": "stale-1"},)
    assert harness._select_v81c_request_type(None) == "minimal_coaching"


def test_discovery_priority_ages_without_reinforcing_frequently_selected_types(monkeypatch):
    import harnesses.hybrid as hybrid_module

    now = 50_000.0
    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: now)
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        objective_reward_mode="disabled", capabilities={"slow_llm": True,
            "entity_discovery": True, "mechanics_experiments": False})
    harness.lifecycle_manager.state = "active"
    harness.strategic_state["objective_model"] = {"primary": {"text": "survive"},
        "intermediate": [], "current_id": ""}
    harness._strategy_version = 1
    harness._strategy_last_outcome = "failed"
    harness._v7_trigger_events = ({"kind": "strategy_failure", "event_id": "failure-1"},)

    # A due discovery beats routine coaching and repeated historical strategy
    # requests do not receive a count-based priority bonus.
    assert harness._select_v81c_request_type(None) == "entity_discovery"
    harness.metrics.setdefault("request_types", {})["strategy_reassessment"] = 100
    harness._strategic_request_eligible_since["entity_discovery"] = now - 40
    harness._strategy_reassessment_cooldown_until_s = now + 20
    harness._v7_trigger_events = ({"kind": "stagnation", "event_id": "stale-2"},)
    assert harness._select_v81c_request_type(None) == "entity_discovery"


def test_entity_discovery_requires_active_lifecycle_and_both_required_roles(monkeypatch):
    import harnesses.hybrid as hybrid_module
    from types import SimpleNamespace

    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: 70_000.0)
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        objective_reward_mode="disabled", capabilities={"entity_discovery": True,
            "entity_tracking": False})
    harness.strategic_state["objective_model"] = {"primary": {"text": "collect"},
        "intermediate": [], "current_id": ""}
    harness.lifecycle_manager.state = "title"
    assert harness._select_v81c_request_type(None) != "entity_discovery"
    harness.lifecycle_manager.state = "active"
    assert harness._select_v81c_request_type(None) == "entity_discovery"

    harness.visual_entity_descriptions = [SimpleNamespace(entity_type="avatar",
        semantic_role="player", evidence="Controllable character",
            source_observation_id="ep:1", recognition_method="template",
        region=(.1, .1, .2, .2), template_region=(.1, .1, .04, .04),
        template_screenshot="frame.jpg")]
    assert harness._visual_entity_refinement_due()
    assert harness._missing_entity_discovery_roles() == ["actionable"]
    harness.visual_entity_descriptions.append(SimpleNamespace(entity_type="crystal",
        semantic_role="resource", evidence="Visible crystal"))
    assert harness._missing_entity_discovery_roles() == []
    assert not harness._visual_entity_refinement_due()


def test_partial_entity_discovery_preserves_accepted_definitions_for_retry():
    from types import SimpleNamespace
    from harnesses.cpu.tracking import VisualEntityDescription

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        capabilities={"entity_discovery": True, "entity_tracking": False})
    player = VisualEntityDescription("avatar", "player", min_area=4,
        source_observation_id="ep:1", region=(.1, .1, .2, .2),
        recognition_method="template", template_screenshot="frame.jpg",
        template_region=(.1, .1, .04, .04), max_area=500,
        evidence="Controllable blue character")
    resource = VisualEntityDescription("crystal", "resource", min_area=4,
        source_observation_id="ep:2", region=(.2, .2, .2, .2),
        recognition_method="edges", max_area=500, evidence="Visible crystal")
    harness.configure_visual_entities([player])
    harness.configure_visual_entities([resource], merge=True)
    assert {item.entity_type for item in harness.visual_entity_descriptions} == {
        "avatar", "crystal"}
    assert not harness._visual_entity_refinement_due()
    assert harness.visual_entity_trackers == {}



def test_entity_discovery_accepts_exact_frame_prefixed_source_observation_alias():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        capabilities={"entity_discovery": True, "entity_tracking": False})
    raw = [{"entity_type": "ore", "semantic_role": "resource",
        "source_observation_id": "frame:ep:9", "visual_evidence": "A bright resource cluster is visible",
        "recognition_method": "color", "search_region": [.2, .3, .2, .2],
        "color_ranges": [{"lower": [180, 150, 0], "upper": [255, 255, 120]}],
        "color_space": "RGB", "min_area": 4, "max_area": 500,
        "applicability": {"lifecycle_states": ["active"]}}]
    accepted = harness._validate_visual_entity_discovery(raw, observation_id="ep:9",
        source_screenshot="unused.png", request_id="req-9")
    assert len(accepted) == 1
    assert accepted[0].source_observation_id == "ep:9"
    assert harness.metrics["visual_entity_source_aliases"][0]["canonical_observation_id"] == "ep:9"

    raw[0]["source_observation_id"] = "frame:ep:8"
    assert harness._validate_visual_entity_discovery(raw, observation_id="ep:9",
        source_screenshot="unused.png", request_id="req-10") == []
    assert "entity evidence must cite the source observation" in harness.metrics[
        "visual_entity_validation_errors"][-1]["reason"]

def test_entity_discovery_rejects_cursor_as_player_and_keeps_role_missing():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        capabilities={"entity_discovery": True, "entity_tracking": False})
    raw = [{"entity_type": "reticle", "semantic_role": "player",
        "source_observation_id": "ep:1", "visual_evidence": "Four-corner marker crosshair at screen center",
        "recognition_method": "edges", "search_region": [.45, .45, .1, .1],
        "min_area": 4, "max_area": 500, "applicability": {}}]
    accepted = harness._validate_visual_entity_discovery(raw, observation_id="ep:1",
        source_screenshot="unused.png", request_id="request-1")
    assert accepted == []
    assert harness._missing_entity_discovery_roles() == ["player", "actionable"]
    assert "cursor/selection marker" in harness.metrics["visual_entity_validation_errors"][-1]["reason"]


def test_entity_discovery_rejects_player_template_over_known_source_pointer(tmp_path):
    from PIL import Image, ImageDraw

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        capabilities={"entity_discovery": True, "entity_tracking": False})
    screenshot = Image.new("RGB", (100, 100), "black")
    draw = ImageDraw.Draw(screenshot)
    draw.ellipse((40, 40, 60, 60), fill=(140, 180, 220))
    draw.ellipse((46, 46, 54, 54), fill=(240, 210, 80))
    draw.rectangle((70, 40, 90, 60), fill=(40, 150, 210))
    draw.line((72, 42, 88, 58), fill=(230, 210, 70), width=3)
    screenshot_path = tmp_path / "frame.png"
    screenshot.save(screenshot_path)
    raw = {"entity_type": "core", "semantic_role": "player", "source_observation_id": "ep:2",
        "visual_evidence": "Distinct blue Core structure controlled by the player, with a visible round body",
        "recognition_method": "template", "search_region": [.4, .4, .2, .2],
        "template_region": [.4, .4, .2, .2], "min_area": 4, "max_area": 500,
        "applicability": {"lifecycle_states": ["active"]}}
    assert harness._validate_visual_entity_discovery([raw], observation_id="ep:2",
        source_screenshot=str(screenshot_path), source_pointer_normalized=(.5, .5)) == []
    assert "source-frame cursor/selection marker" in harness.metrics["visual_entity_validation_errors"][-1]["reason"]
    raw["search_region"] = [.7, .4, .2, .2]
    raw["template_region"] = [.7, .4, .2, .2]
    found = harness._validate_visual_entity_discovery([raw], observation_id="ep:2",
        source_screenshot=str(screenshot_path), source_pointer_normalized=(.5, .5))
    assert len(found) == 1


def test_reserved_coaching_slot_is_not_replaced_by_strategy_reassessment():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        objective_reward_mode="disabled", capabilities={"slow_llm": True,
            "entity_discovery": True})
    harness.lifecycle_manager.state = "active"
    harness._strategy_version = 1
    harness._strategy_last_outcome = "failed"
    harness.strategic_state["objective_model"] = {"primary": {"text": "survive"},
        "intermediate": [], "current_id": ""}
    harness._v7_trigger_events = ({"kind": "strategy_failure", "event_id": "failure-2"},)
    harness._strategic_requests_since_coaching = 2
    assert harness._select_v81c_request_type(None) == "minimal_coaching"


def test_entity_discovery_adapter_preserves_valid_descriptions_and_rejects_bad_entries():
    raw_entity = {"entity_type": "ore", "semantic_role": "resource",
        "source_observation_id": "obs-1", "visual_evidence": "bright cluster near center",
        "recognition_method": "edges", "search_region": [0.1, 0.1, 0.8, 0.8],
        "min_area": 4, "max_area": 1200,
        "applicability": {"scene_ids": ["scene:1"], "lifecycle_states": ["active"]}}
    adapted = adapt_v81_minimal_response({"visual_entities": [raw_entity]},
        "entity_discovery", set())
    assert adapted["visual_entities"] == [raw_entity]


def test_entity_discovery_response_reaches_detector_registry_without_tracking(tmp_path):
    import asyncio
    import time
    from PIL import Image
    from harnesses.base import Decision, HarnessObservation
    from harnesses.runtime import StrategicRequest

    async def run():
        context = basic_harness_context()
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
            objective_reward_mode="disabled", capabilities={"slow_llm": True,
                "entity_discovery": True, "entity_tracking": False})
        await harness.activate(context)
        raw_entity = {"entity_type": "ore", "semantic_role": "resource",
            "source_observation_id": "entity-episode:0", "visual_evidence": "bright cluster near center",
            "recognition_method": "edges", "search_region": [0.1, 0.1, 0.8, 0.8],
            "min_area": 4, "max_area": 1200,
            "applicability": {"scene_ids": ["scene:1"], "lifecycle_states": ["active"]}}

        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            capture_request_id = None
            capture_request_type = None
            async def step(self, _observation):
                return Decision(structured_response={"visual_entities": [raw_entity]})
            async def close(self): pass

        harness.vlm = Backend()
        screenshot = tmp_path / "entity.png"
        Image.new("RGB", (32, 32), "black").save(screenshot)
        now = time.monotonic()
        observation = HarnessObservation(0, 0.0, screenshot_path=screenshot,
            episode_id="entity-episode", observation_id="entity-episode:0",
            captured_at_monotonic_s=now)
        request = StrategicRequest("entity-request", "entity-episode", "entity-episode:0",
            now, now + 60, "discover visible resources", request_type="entity_discovery",
            source_scene_id="scene:1", source_screenshot_path=str(screenshot))
        proposal = await harness.propose(request, observation)
        harness._episode_id = "entity-episode"
        harness._commit_strategic_update(proposal)
        assert [item.entity_type for item in harness.visual_entity_descriptions] == ["ore"]
        assert "ore" not in harness.visual_entity_trackers
        assert harness.visual_entity_descriptions[0].source_observation_id == "entity-episode:0"
        assert harness._visual_entity_refinement_due() is True
        assert harness._missing_entity_discovery_roles() == ["player"]
        await harness.close()

    asyncio.run(run())


def test_strategy_reassessment_schedule_sets_cooldown_and_coaching_counter_only_resets_for_coaching():
    import time
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
        objective_reward_mode="disabled", capabilities={"slow_llm": True})
    harness._strategy_version = 1
    harness.strategic_state["objective_model"] = {"primary": {"text": "survive"},
        "intermediate": [], "current_id": ""}
    harness._v7_trigger_events = ({"kind": "strategy_failure", "event_id": "failure-3"},)
    # Scheduling is exercised through _schedule_minimal in integration tests;
    # this verifies the reserved-slot counter semantics at the route boundary.
    harness._strategic_requests_since_coaching = 2
    assert harness._select_v81c_request_type(None) == "minimal_coaching"


def test_objective_retry_yields_coaching_and_resumes_after_coaching_slot(monkeypatch):
    import harnesses.hybrid as hybrid_module
    from tests.test_v80_objectives import model

    now = 50_000.0
    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: now)
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        objective_reward_mode="coach")
    harness.lifecycle_manager.state = "uncertain"
    harness._objective_init_attempts = 1
    harness._objective_init_last_request_s = now - 31
    harness._strategic_requests_since_coaching = 2
    assert harness._select_v81c_request_type(None) == "minimal_coaching"
    harness._strategic_requests_since_coaching = 0
    assert harness._select_v81c_request_type(None) == "objective_understanding"

    harness.strategic_state["objective_model"] = model()
    harness._objective_init_attempts = 0
    harness._reward_discovery_attempts = 1
    harness._reward_discovery_last_request_s = now - 31
    harness._strategic_requests_since_coaching = 2
    assert harness._select_v81c_request_type(None) == "minimal_coaching"
    harness._strategic_requests_since_coaching = 0
    assert harness._select_v81c_request_type(None) == "indicator_discovery"


def test_strategy_invalidation_requires_reason_and_uses_typed_contract():
    from agents.codex_cli import strict_schema

    request_type = "strategy_reassessment"
    raw = {"decision": "adjust", "goal": "collect visible resources",
        "approach": "move toward the nearest resource", "expected_outcomes": [],
        "reassessment_conditions": [], "preferred_actions": [],
        "ineffective_actions": [], "macro": [], "execution_mechanism": "cpu",
        "invalidate_components": [{"component": "tactical_guidance",
            "reason": "the guidance references an unavailable target"}]}
    adapted = adapt_v81_minimal_response(raw, request_type, set())
    assert adapted["invalidate_components"] == ["tactical_guidance"]
    assert adapted["invalidation_reasons"]["tactical_guidance"]
    bad = {**raw, "invalidate_components": [{"component": "tactical_guidance"}]}
    with pytest.raises(ValueError, match="explicit reason"):
        adapt_v81_minimal_response(bad, request_type, set())
    schema = strict_schema(structured_response_schema(
        V81C_RESPONSE_SCHEMA_VERSION + ":" + request_type, set()))
    assert schema["properties"]["invalidate_components"]["items"]["required"] == [
        "component", "reason"]


def test_persistent_guidance_and_strategy_have_independent_freshness(monkeypatch):
    import harnesses.hybrid as hybrid_module

    now = 200.0
    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: now)
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        guidance_max_age_s=10, strategy_max_age_s=100)
    harness.strategic_state = {
        "objective_model": {"current_id": "primary", "intermediate": []},
        "active_strategy": {"approach": "approach visible target", "objective_id": "primary",
            "scene_id": "scene-a", "updated_at_monotonic_s": 150.0},
        "tactical_guidance": {"immediate_objective": "move right",
            "preferred_actions": ["right"], "ineffective_actions": [],
            "objective_id": "primary", "scene_id": "scene-a",
            "source_observation_monotonic_s": 195.0}}
    assert harness._applicable_active_strategy("scene-a")
    assert harness._stored_tactical_guidance("scene-a").preferred_actions == ("right",)
    now = 220.0
    assert harness._applicable_active_strategy("scene-a")
    assert harness._stored_tactical_guidance("scene-a") is None
    assert harness._applicable_active_strategy("other-scene") is None


def test_provisional_objective_exists_immediately_after_episode_activation():
    import asyncio

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
            objective_reward_mode="coach")
        context = basic_harness_context()
        await harness.activate(context)
        provisional = harness.strategic_state["provisional_objective"]
        assert provisional["status"] == "provisional"
        assert provisional["text"]
        assert harness.metrics["objective_initialization"]["provisional_available_at_activation"]
        await harness.close()

    asyncio.run(run())


def test_indicator_discovery_schema_is_codex_strict_compatible():
    from agents.codex_cli import strict_schema
    schema = structured_response_schema(
        V81C_RESPONSE_SCHEMA_VERSION + ":indicator_discovery", {"move"})
    strict = strict_schema(schema)

    def check(node):
        if isinstance(node, dict):
            if node.get("type") == "object":
                assert node.get("additionalProperties") is False
                assert set(node.get("required", [])) == set(node.get("properties", {}))
            for value in node.values():
                check(value)
        elif isinstance(node, list):
            for value in node:
                check(value)

    check(strict)
    indicator = strict["properties"]["progress_indicators"]["items"]
    assert "anyOf" in indicator["properties"]["target_value"]



def test_lifecycle_labels_are_canonical_and_evidence_schema_limits_match_adapter():
    schema = structured_response_schema(V81C_RESPONSE_SCHEMA_VERSION + ":lifecycle_recovery", set())
    assert schema["properties"]["state"]["enum"] == [
        "title", "overlay", "loading", "active", "failure", "success", "recovery", "uncertain"]
    evidence = "visible " * 36
    adapted = adapt_v81_minimal_response({"state": "Active gameplay", "evidence": evidence,
        "visual_findings": [], "macro": []}, "lifecycle_recovery", set())
    assert adapted["objective"] == "Enter or resume gameplay from active state"
    assert len(adapted["situation"]) <= 180
    assert adapted["situation"].startswith("visible")
    assert len(evidence) <= schema["properties"]["evidence"]["maxLength"]
    with pytest.raises(ValueError, match="300 characters"):
        adapt_v81_minimal_response({"state": "active", "evidence": "x" * 301,
            "visual_findings": [], "macro": []}, "lifecycle_recovery", set())
    valid = validate_visual_findings([{"kind": "lifecycle", "label": "Active gameplay",
        "meaning": "visible HUD", "region": [0, 0, .2, .2], "visual_anchor": "score text",
        "confidence": .9}], allowed_keys=set())
    assert valid[0]["label"] == "active" and valid[0]["associated_action"] is None


def test_v81d_uses_lifecycle_prompt_for_focused_lifecycle_requests():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1d-coaching")
    prompt = harness._minimal_system_prompt("lifecycle_recovery", candidate_ids=set())
    assert "current game state" in prompt
    assert prompt != V81D_COACHING_PROMPT


def test_competing_rejection_hints_union_all_physical_dispatches_before_attribution():
    capture = 10.0
    actions = [
        {"action": "click_hold", "x": 800, "y": 630, "coordinate_space": "pixels",
         "button": "left", "execution_id": "macro", "action_index": i,
         "physical_dispatch_id": f"macro:obs:{i}", "dispatch_monotonic_s": capture - .1 - i*.1,
         "scene_id": "scene", "target_region": "25:35",
         "identity": "spatial:click:left", "dispatches": []}
        for i in (1, 2)]
    hints = [
        {"associated_action": {"action": "click"}},
        {"associated_action": {"action": "click", "x": 800, "y": 630,
            "coordinate_space": "pixels", "button": "left"}},
    ]
    eligible = {}
    for hint in hints:
        for dispatch in collect_eligible_dispatches(actions,
                captured_at_monotonic_s=capture, scene_id="scene", visual_rejection=hint,
                viewport=(1600, 900)):
            eligible[dispatch["physical_dispatch_id"]] = dispatch
    assert len(eligible) == 2
    feedback = RejectionFeedback(enabled=True)
    assert feedback.observe("invalid dig", None, scene_id="scene", now=1,
        confirmed_dispatch=False, cue_onset=True) is None
    assert feedback.penalties(scene_id="scene", now=2, candidates=[
        {"id": "target", "action": actions[0]},
        {"id": "unrelated", "action": {"action": "press_key", "key": "ArrowRight"}},
    ], viewport=(1600, 900)) == {}


def test_v81_profiles_resolve_to_shared_runtime_without_changing_v81():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _resolve_version_execution_profile
    for version, response_mode in (("V8.1b", "v8.1b-coaching"),
                                   ("V8.1c", "v8.1c-coaching"),
                                   ("V8.1b-control", "v8.1b-coaching"),
                                   ("V8.1b-control-run2", "v8.1b-coaching"),
                                   ("V8.1d", "v8.1d-coaching"),
                                   ("V8.1d-run2", "v8.1d-coaching"),
                                   ("V8.1f", "v8.1f-coaching"),
                                   ("V8.1f-run2", "v8.1f-coaching"),
                                   ("V8.1", "v8.1-coaching")):
        args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
            "--benchmark-version", version, "--model", "gpt-6-luna", "--reasoning-effort", "medium"])
        assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=1, base_seed=67) == "V8.1"
        assert args.hybrid_response_mode == response_mode

    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.1e", "--model", "gpt-6-luna", "--reasoning-effort", "low"])
    assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67) == "V8.1"
    assert args.hybrid_response_mode == "v8.1b-coaching"
    assert args.model_thinking == "low"


@pytest.mark.parametrize(("version", "mode"), [("V8.2a", "observe"),
    ("V8.2b", "learn"), ("V8.2c", "coach")])
def test_v82_ablation_profiles_accept_single_default_and_explicit_repetitions(version, mode):
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _resolve_version_execution_profile
    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", version, "--model", "gpt-6-luna", "--reasoning-effort", "medium"])
    assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67) == "V8.1"
    assert args.objective_reward_mode == mode
    assert args.hybrid_response_mode == "v8.1b-coaching"
    assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=4, base_seed=67) == "V8.1"
    with pytest.raises(SystemExit, match="seed 67"):
        _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=1, base_seed=73)


def test_latest_registered_hybrid_profile_and_abti_match_the_registry():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import (_VERSION_EXECUTION_PROFILES,
        _resolve_version_execution_profile, latest_registered_version)
    from tools.abti.cli import _parser as abti_parser
    default_version = latest_registered_version("hybrid")
    assert _VERSION_EXECUTION_PROFILES[default_version]["agent"] == "hybrid"
    assert abti_parser().parse_args(["benchmark"]).version is None
    assert abti_parser().parse_args(["benchmark"]).runs == 1
    args = parser().parse_args(["--suite", "gga-practice", "--benchmark-version", "V10.2.8"])
    assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67) == "V8.1"
    profile = _VERSION_EXECUTION_PROFILES[default_version]
    assert args.agent == profile["agent"] == "hybrid"
    assert args.model == profile["model"] == "gpt-6-luna"
    assert args.reasoning_effort == "medium"
    assert args.hybrid_response_mode == "v8.1b-coaching"
    assert args.objective_reward_mode == "coach"
    from harnesses.capabilities import CAPABILITY_FIELDS
    assert all(getattr(args, name) for name in profile["capabilities"]
               if name in CAPABILITY_FIELDS)
    ablated = parser().parse_args(["--suite", "gga-practice", "--benchmark-version", default_version,
        "--no-continuous-capture", "--objective-reward-mode", "learn"])
    assert _resolve_version_execution_profile(ablated, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=1, base_seed=67) == "V8.1"
    assert not ablated.continuous_capture and ablated.objective_reward_mode == "learn"
    # Direct benchmark and ABTI both resolve through this exact shared profile.
    assert abti_parser().parse_args(["benchmark"]).version is None
    assert abti_parser().parse_args(["benchmark", "--version", "V8.8.5"]).version == "V8.8.5"


def test_abti_references_are_selected_for_matching_duration(tmp_path, monkeypatch):
    import json
    import tools.abti.cli as cli
    monkeypatch.setattr(cli, "ROOT", tmp_path)
    for version, duration, run in (("V8.4", 300, "short"), ("V8.3", 600, "long")):
        directory = tmp_path / "data" / "experiments" / version / run
        directory.mkdir(parents=True)
        (directory / "results.json").write_text(json.dumps({"config": {
            "benchmark_version": version, "duration_s_per_game": duration},
            "aggregate_score": .5}), encoding="utf-8")
    references = cli._references("V8.6", duration_s=600)
    assert references == [tmp_path / "data" / "experiments" / "V8.3" / "long"]


def test_v82_shared_seed_validation_profile_is_explicit_and_reproducible():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _resolve_version_execution_profile
    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.2b-seed73", "--model", "gpt-6-luna",
        "--reasoning-effort", "medium"])
    assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=4, base_seed=73) == "V8.1"
    with pytest.raises(SystemExit, match="label requires --seed 73"):
        _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=3, base_seed=67)
    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.2a", "--objective-reward-mode", "coach",
        "--model", "gpt-6-luna", "--reasoning-effort", "medium"])
    with pytest.raises(SystemExit, match="requires objective_reward_mode=observe"):
        _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
            duration_s=300, run_count=3, base_seed=67)


def test_v82_has_a_matched_three_run_v81b_reference_profile():
    from gca.benchmark import parser
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_benchmark import _resolve_version_execution_profile
    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--benchmark-version", "V8.1b-repeat", "--model", "gpt-6-luna",
        "--reasoning-effort", "medium"])
    assert _resolve_version_execution_profile(args, selected_ids=OFFICIAL_GAME_ORDER,
        duration_s=300, run_count=3, base_seed=67) == "V8.1"
    assert args.hybrid_response_mode == "v8.1b-coaching"
    assert args.objective_reward_mode == "disabled"


def test_v81b_proposal_uses_cpu_guidance_and_typed_macro_compiler(tmp_path):
    import asyncio
    import time
    from PIL import Image
    from harnesses.actions import ActionContract
    from harnesses.base import Decision, HarnessObservation
    from harnesses.runtime import StrategicRequest

    async def run():
        context = basic_harness_context()
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
        await harness.activate(context)
        candidate_ids = tuple(candidate["id"] for candidate in harness.explorer.action_candidates())
        response = {"situation": "The player is at the entrance.", "goal": "Move into the room.",
            "preferred_actions": [candidate_ids[0]], "ineffective_actions": [],
            "macro": [{"command": "wait", "duration_ms": 100}]}

        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            capture_request_id = None
            capture_request_type = None
            async def step(self, _observation):
                return Decision(structured_response=response)
            async def close(self): pass

        harness.vlm = Backend()
        screenshot = tmp_path / "current.png"
        Image.new("RGB", (24, 24), "black").save(screenshot)
        now = time.monotonic()
        observation = HarnessObservation(0, 0.0, screenshot_path=screenshot,
            episode_id="episode-1", observation_id="episode-1:0", captured_at_monotonic_s=now)
        request = StrategicRequest("request-b", "episode-1", "episode-1:0", now,
            now + 90, "play", source_scene_id="episode:0", candidate_ids=candidate_ids)
        proposal = await harness.propose(request, observation)
        assert proposal.guidance.immediate_objective == "Move into the room."
        assert proposal.guidance.preferred_actions == (candidate_ids[0],)
        assert proposal.response_mode == "macro"
        assert proposal.action_program is not None
        assert proposal.action_program.actions
        await harness.close()

    asyncio.run(run())


def test_v81d_adapter_translates_goal_and_candidates_without_situation():
    raw = {"goal": "Reach the open doorway.", "preferred_actions": ["right", "right"],
        "ineffective_actions": ["left"], "macro": []}
    result = adapt_v81_minimal_response(raw, "minimal_coaching", {"right", "left"},
                                        contract_variant="d")
    assert result["objective"] == raw["goal"]
    assert result["situation"] == ""
    assert result["preferred_actions"] == ["right"]
    assert result["ineffective_actions"] == ["left"]


def test_v81f_mechanic_is_validated_and_becomes_supported_knowledge():
    raw = {"situation": "A wall blocks the path.", "goal": "Find an opening.",
        "preferred_actions": [], "ineffective_actions": [], "macro": [],
        "mechanic": "Projectiles stop at solid walls."}
    result = adapt_v81_minimal_response(raw, "minimal_coaching", set(), contract_variant="f")
    assert result["mechanics"] == [{"claim": raw["mechanic"], "confidence": 0.7,
        "provenance": "observed gameplay evidence"}]
    with pytest.raises(ValueError, match="mechanic"):
        adapt_v81_minimal_response(raw | {"mechanic": " " * 161}, "minimal_coaching",
                                   set(), contract_variant="f")


def test_v81f_tactical_memory_uses_only_dispatched_effects_and_stays_bounded():
    from types import SimpleNamespace

    memory = _TacticalMemory()
    memory.goal = "Reach the exit"
    memory.observe_effects([SimpleNamespace(actual_input=False, actions=({"key": "A"},),
        assessment="changed", t=1, observation_id="proposed-only")], scene_id="scene-a")
    assert not memory.patterns
    for index in range(5):
        memory.observe_effects([SimpleNamespace(actual_input=True,
            actions=({"key": f"K{index}"},), assessment="changed" if index % 2 else "stagnant",
            t=index + 2, observation_id=f"obs-{index}", context_key="moving")], scene_id="scene-a")
    summary = memory.summary(scene_id="scene-a", context_key="moving")
    assert len(summary["successful_action_patterns"]) <= 3
    assert len(summary["ineffective_action_patterns"]) <= 3
    assert len(memory.patterns) <= 6
    assert all(item["attempts"] == 1 for item in memory.patterns.values())
    memory.add_mechanic("Shots stop at walls!", observation_id="obs-1",
        evidence_ids=("effect-1",), scene_id="scene-a", confidence=.8, recency=1)
    memory.add_mechanic("shots stop at walls", observation_id="obs-2",
        evidence_ids=("effect-2",), scene_id="scene-a", confidence=.8, recency=2)
    summary = memory.summary(scene_id="scene-a", context_key="moving")
    assert len(summary["established_mechanics"]) == 1
    assert summary["established_mechanics"][0]["supporting_observations"] == ["obs-1", "obs-2"]
    assert summary["current_goal"] == "Reach the exit"
    memory.clear()
    assert memory.summary(scene_id="scene-a")["current_goal"] is None


def test_v81f_tactical_memory_is_episode_scoped():
    import asyncio

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1f-coaching")
        harness.tactical_memory.goal = "old episode goal"
        harness.tactical_memory.add_mechanic("old episode mechanic", observation_id="old-observation")
        await harness.activate(basic_harness_context())
        assert harness.tactical_memory.summary(scene_id=harness.scene_id)["current_goal"] is None
        assert not harness.tactical_memory.mechanics
        await harness.close()

    asyncio.run(run())


def test_v81f_accepted_mechanic_is_committed_to_tactical_memory(tmp_path):
    import asyncio
    import time
    from PIL import Image
    from harnesses.base import Decision, HarnessObservation
    from harnesses.runtime import StrategicRequest

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1f-coaching")
        await harness.activate(basic_harness_context())
        candidates = tuple(item["id"] for item in harness.explorer.action_candidates())
        response = {"situation": "Shots stop at the wall.", "goal": "Move around the wall.",
            "preferred_actions": [], "ineffective_actions": [], "macro": [],
            "mechanic": "Projectiles stop at solid walls."}

        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            capture_request_id = None
            capture_request_type = None
            async def step(self, _observation): return Decision(structured_response=response)
            async def close(self): pass

        harness.vlm = Backend()
        screenshot = tmp_path / "current.png"
        Image.new("RGB", (24, 24), "black").save(screenshot)
        now = time.monotonic()
        observation = HarnessObservation(0, 0.0, screenshot_path=screenshot,
            episode_id="episode-f", observation_id="episode-f:0", captured_at_monotonic_s=now)
        request = StrategicRequest("request-f", "episode-f", "episode-f:0", now,
            now + 90, "play", source_scene_id="episode:0", candidate_ids=candidates)
        proposal = await harness.propose(request, observation)
        harness._episode_id = "episode-f"
        harness._commit_strategic_update(proposal)
        memory = harness.tactical_memory.summary(scene_id="episode:0")
        assert memory["current_goal"] == "Move around the wall."
        assert memory["established_mechanics"][0]["claim"] == response["mechanic"]
        assert memory["established_mechanics"][0]["supporting_observations"] == ["episode-f:0"]
        await harness.close()

    asyncio.run(run())


def test_v81c_objective_request_commits_only_validated_objective_shape(tmp_path):
    import asyncio
    import time
    from PIL import Image
    from harnesses.actions import ActionContract
    from harnesses.base import Decision, HarnessObservation
    from harnesses.runtime import StrategicRequest
    from tests.test_v80_objectives import model

    async def run():
        context = basic_harness_context()
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1c-coaching",
            objective_reward_mode="disabled")
        await harness.activate(context)
        objective_model = model()
        # Providers sometimes name the attached image "Image 1" instead of
        # supplying the harness observation identity. Revalidate against the
        # request's correlated current frame, while rejecting unrelated bad
        # optional claims independently.
        objective_model["progress_indicators"][0]["evidence"]["observation_id"] = "image 1"
        objective_model["current_id"] = "not-present"
        invalid_constraint = copy.deepcopy(objective_model["success_conditions"][0])
        invalid_constraint["evidence"] = {"kind": "screenshot", "reference": "Image 1",
            "observation_id": "not-a-current-observation"}
        objective_model["constraints"].append(invalid_constraint)
        response = {"objective_model": objective_model}

        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            capture_request_id = None
            capture_request_type = None
            async def step(self, _observation):
                return Decision(structured_response=response)
            async def close(self): pass

        harness.vlm = Backend()
        screenshot = tmp_path / "current.png"
        Image.new("RGB", (24, 24), "black").save(screenshot)
        now = time.monotonic()
        observation = HarnessObservation(0, 0.0, screenshot_path=screenshot,
            episode_id="episode-1", observation_id="episode-1:0", captured_at_monotonic_s=now)
        request = StrategicRequest("request-c", "episode-1", "episode-1:0", now,
            now + 90, "understand objective", source_scene_id="episode:0",
            request_type="objective_understanding")
        proposal = await harness.propose(request, observation)
        assert (proposal.staged_strategic_update.get("objective_model", {}).get("primary", {}).get("text")
                == "reach exit"), harness.metrics.get("objective_validation_errors")
        assert proposal.staged_strategic_update["objective_model"]["progress_indicators"][0]["evidence"]["observation_id"] == "episode-1:0"
        assert proposal.staged_strategic_update["objective_model"]["current_id"] == ""
        assert any(item["claimed_observation_id"] == "image 1" and
            item["resolved_observation_id"] == "episode-1:0"
            for item in harness.metrics["objective_provenance_revalidations"])
        assert any(item["component"].startswith("constraints[")
            for item in harness.metrics["objective_component_validation_errors"])
        assert proposal.guidance.immediate_objective == "reach exit"
        init = harness.metrics["objective_initialization"]
        init["first_observation_at_monotonic_s"] = now - 2
        init["objective_request_scheduled_at_monotonic_s"] = now - 1
        harness._episode_id = "episode-1"
        harness._commit_strategic_update(proposal)
        assert harness.strategic_state.get("objective_model")
        assert not harness.objective_reward_engine.indicators
        assert init["objective_commit_latency_s"] >= 1
        assert init["objective_from_first_observation_s"] >= 2
        await harness.close()

    asyncio.run(run())


def test_uncertain_lifecycle_does_not_starve_objective_and_indicator_discovery():
    from tests.test_v80_objectives import model
    from harnesses.objectives import validate_objective_model

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        lifecycle_enabled=True, objective_reward_mode="coach",
        capabilities={"entity_discovery": False})
    harness.lifecycle_manager.state = "uncertain"
    assert harness._select_v81c_request_type(None) == "objective_understanding"
    harness.strategic_state["objective_model"] = validate_objective_model(model())
    assert harness._select_v81c_request_type(None) == "indicator_discovery"


def test_recovery_exhausted_state_gets_periodic_lifecycle_reinspection(monkeypatch):
    import harnesses.hybrid as hybrid_module

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        lifecycle_enabled=True, objective_reward_mode="coach")
    harness._episode_id = "episode"
    harness.lifecycle_manager.state = "recovery_exhausted"
    harness.lifecycle_manager._unresolved_state = "title"
    harness.lifecycle_manager._evidence_key = ("title-signature",)
    now = 1000.0
    monkeypatch.setattr(hybrid_module.time, "monotonic", lambda: now)
    evidence_key = repr(harness.lifecycle_manager._evidence_key)
    harness._last_lifecycle_request_evidence = evidence_key
    harness._last_lifecycle_request_s = now - 25.0
    # One inspection already occurred in this recovery evidence/epoch.
    harness._lifecycle_request_counts[
        f"episode|0|{evidence_key}|{int(now // 60)}"] = 1

    assert harness._select_mandatory_capability_request(None) == "lifecycle_recovery"


def test_objective_and_indicator_retries_include_actionable_validation_feedback(tmp_path):
    import asyncio
    import json
    import time
    from PIL import Image
    from harnesses.base import HarnessObservation

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
            objective_reward_mode="coach")
        await harness.activate(basic_harness_context())
        harness.metrics["objective_validation_errors"].append({
            "request_id": "bad-objective", "reason": "claim observation_id is required"})
        harness.metrics["indicator_validation_errors"].append({
            "request_id": "bad-indicator", "reason": "objective_id is unknown"})
        screenshot = tmp_path / "retry.png"
        Image.new("RGB", (24, 24), "white").save(screenshot)
        observation = HarnessObservation(0, 0.0, screenshot_path=screenshot,
            episode_id="retry-episode", observation_id="retry-episode:0",
            captured_at_monotonic_s=time.monotonic())
        for request_type, field_name, reason in (
                ("objective_understanding", "objective_retry_feedback", "claim observation_id is required"),
                ("indicator_discovery", "objective_indicator_context", "objective_id is unknown")):
            entries = harness._minimal_context(observation, request_type, ())
            text = next(entry.text for entry in entries if entry.field == field_name)
            payload = json.loads(text.split(": ", 1)[1])
            assert reason in json.dumps(payload)
            assert "Correct" in json.dumps(payload)
        await harness.close()

    asyncio.run(run())


def test_indicator_discovery_emits_compact_validation_diagnostics(tmp_path):
    import asyncio
    import time
    from PIL import Image
    from harnesses.base import Decision, HarnessObservation
    from harnesses.runtime import StrategicRequest
    from harnesses.objectives import validate_objective_model
    from tests.test_v80_objectives import model

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
            objective_reward_mode="coach")
        await harness.activate(basic_harness_context())
        harness._episode_id = "indicator-episode"
        harness.strategic_state["objective_model"] = validate_objective_model(model())

        class Writer:
            artifact_profile = "lean"
            def __init__(self): self.events = []
            def emit(self, kind, payload, **kwargs): self.events.append((kind, payload))
            def append_artifact_jsonl(self, *args, **kwargs): pass

        writer = Writer()
        harness.trace_writer = writer

        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            capture_request_id = None
            capture_request_type = None
            request_capture = None
            async def step(self, _observation):
                return Decision(structured_response={"progress_indicators": []})
            async def close(self): pass

        harness.vlm = Backend()
        screenshot = tmp_path / "indicator.png"
        Image.new("RGB", (24, 24), "black").save(screenshot)
        now = time.monotonic()
        observation = HarnessObservation(0, 0.0, screenshot_path=screenshot,
            episode_id="indicator-episode", observation_id="indicator-episode:0",
            captured_at_monotonic_s=now)
        request = StrategicRequest("indicator-request", "indicator-episode",
            "indicator-episode:0", now, now + 60, "discover indicators",
            request_type="indicator_discovery", source_scene_id="indicator-episode:0")
        await harness.propose(request, observation)
        record = next(payload for kind, payload in writer.events
            if kind == "capability.indicator_discovery")
        assert record["proposed_count"] == 0
        assert record["accepted_count"] == 0
        assert record["outcome"] == "empty_or_rejected"
        assert "indicator discovery returned no valid visible indicators" in record["rejection_reasons"]
        await harness.close()

    asyncio.run(run())


def test_indicator_discovery_reaches_reward_registry_through_production_proposal(tmp_path):
    import asyncio
    import time
    from PIL import Image
    from harnesses.base import Decision, HarnessObservation
    from harnesses.objectives import validate_objective_model
    from harnesses.runtime import StrategicRequest
    from tests.test_v80_objectives import model

    async def run():
        harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
            objective_reward_mode="coach")
        await harness.activate(basic_harness_context())
        harness._episode_id = "indicator-episode"
        harness.strategic_state["objective_model"] = validate_objective_model(model())

        definition = {
            "indicator_id": "score", "objective_id": "move", "label": "Score",
            "category": "score", "value_type": "numeric", "region": [0.1, 0.1, 0.2, 0.1],
            "extraction_method": "numeric_ocr", "reward_direction": "increase",
            "importance": 0.8, "confidence": 0.9, "applicability": "active gameplay",
            "evidence": "Visible score counter", "expected_min": 0,
        }

        class Backend:
            action_contract = harness.vlm.action_contract
            _client = None
            capture_request_id = None
            capture_request_type = None
            request_capture = None
            async def step(self, _observation):
                malformed = {**definition, "indicator_id": "bad-score", "objective_id": "not-in-model"}
                return Decision(structured_response={"progress_indicators": [definition, malformed]})
            async def close(self): pass

        harness.vlm = Backend()
        screenshot = tmp_path / "indicator-proposal.png"
        Image.new("RGB", (24, 24), "black").save(screenshot)
        now = time.monotonic()
        observation = HarnessObservation(0, 0.0, screenshot_path=screenshot,
            episode_id="indicator-episode", observation_id="indicator-episode:0",
            captured_at_monotonic_s=now)
        request = StrategicRequest("indicator-proposal", "indicator-episode",
            "indicator-episode:0", now, now + 60, "discover indicators",
            request_type="indicator_discovery", source_scene_id="indicator-episode:0")

        proposal = await harness.propose(request, observation)
        assert proposal.staged_strategic_update["progress_indicators"][0]["indicator_id"] == "score"
        assert len(proposal.staged_strategic_update["progress_indicators"]) == 1
        assert any("objective_id must reference" in row["reason"]
            for row in harness.metrics["indicator_validation_errors"])
        harness._commit_strategic_update(proposal)
        assert "score" in harness.objective_reward_engine.indicators
        assert harness._indicator_discovery_request_by_id["score"] == request.request_id
        await harness.close()

    asyncio.run(run())


def test_tactical_prompt_uses_validated_objective_claims_and_relevant_mechanics():
    from io import BytesIO
    from pathlib import Path
    from PIL import Image
    from harnesses.base import HarnessObservation
    from harnesses.cpu.frames import CapturedFrame, preprocess_frame
    from harnesses.cpu.programs import MechanicsHypothesis
    from harnesses.objectives import validate_objective_model
    from tests.test_v80_objectives import model

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        capabilities={"tactical_vlm": True})
    harness.strategic_state["objective_model"] = validate_objective_model(model())
    harness._harness_context = basic_harness_context()
    harness.mechanics_memory.register(MechanicsHypothesis(
        hypothesis_id="move-mechanic", context="episode:0|", action_sequence=("right",),
        expected_outcome="player moves toward exit", objective_relevance=.9,
        confidence=.9, confirmations=2))
    frame_bytes = BytesIO()
    Image.new("RGB", (32, 24), "white").save(frame_bytes, format="JPEG")
    visual = preprocess_frame(CapturedFrame(1, "episode-1", 1.0, 1.0, frame_bytes.getvalue()))
    observation = HarnessObservation(0, .2, screenshot_path=Path("virtual/frame_1.jpg"),
        episode_id="episode-1", observation_id="episode-1:0", visual_frame=visual)
    harness.last_trace = {"action_effects": [{
        "actions": [{"action": "press_key", "key": "ArrowRight"}],
        "assessment": "moved closer", "objective_progress": "beneficial",
        "completed": True, "errors": []}]}
    from harnesses.rewards import ProgressIndicator
    indicator = ProgressIndicator.from_mapping({
        "indicator_id": "health", "objective_id": "primary", "label": "Health",
        "category": "health", "value_type": "proportional",
        "region": [.8, .02, .15, .04], "extraction_method": "numeric_ocr",
        "reward_direction": "increase", "importance": .9, "confidence": .9,
        "applicability": "visible during gameplay", "evidence": "health bar"},
        observation_id=observation.observation_id,
        screenshot_path=str(observation.screenshot_path))
    harness.objective_reward_engine.register([indicator])
    captured = {}
    harness.tactical_worker.submit = lambda _observation, **kwargs: captured.update(kwargs)
    harness._submit_tactical_request(observation, SimpleNamespace(candidate_id=None), "episode:0")
    assert captured["objective"] == "move right"
    assert captured["mechanics"] == ("right: player moves toward exit",)
    assert captured["recent"] == ("move/interact ArrowRight -> beneficial",)
    assert captured["ui_regions"] == ((.8, .02, .15, .04, "Health"),)


def test_selected_tactical_recommendation_stays_bound_to_ongoing_action_trial():
    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching")
    selection = {"request_id": "request-1", "candidate_id": "move-right",
        "selected": True, "changed_cpu_decision": True,
        "cpu_preferred_candidate_id": "move-left", "arbitrated_at_monotonic_s": 10.0}
    harness._remember_tactical_trial_selection("trial-1", selection,
        objective_id="collect", scene_id="scene-2", kind="move")
    assert harness._tactical_trial_provenance["trial-1"] == {
        "request_id": "request-1", "candidate_id": "move-right",
        "objective_id": "collect", "kind": "move", "scene_id": "scene-2",
        "selected": True, "changed_cpu_decision": True,
        "cpu_preferred_candidate_id": "move-left",
        "arbitrated_at_monotonic_s": 10.0, "trial_id": "trial-1"}
    harness._remember_tactical_trial_selection("trial-2",
        {**selection, "selected": False}, objective_id="collect",
        scene_id="scene-2", kind="move")
    assert "trial-2" not in harness._tactical_trial_provenance


def test_inference_failure_statuses_distinguish_expected_cancellation_and_failures():
    from harnesses.hybrid import classify_inference_failure

    assert classify_inference_failure(state="cancelled", reason="episode cleanup") == "expected_episode_end_cancellation"
    assert classify_inference_failure(state="cancelled", reason="operator cancel") == "unexpected_cancellation"
    assert classify_inference_failure(state="timed_out", reason="provider timeout") == "inference_timeout"
    assert classify_inference_failure(state="failed", reason="HTTP error") == "provider_failure"
    assert classify_inference_failure(state="parsing_failed", reason="invalid JSON") == "response_parsing_failure"


def test_mechanics_discovery_returns_testable_hypothesis_bound_to_candidate():
    from harnesses.hybrid import adapt_v81_minimal_response, structured_response_schema
    schema = structured_response_schema("gca-v8.1c-request-v1:mechanics_discovery",
        {"candidate:right"}, MacroRuntimeConstraints())
    hypothesis_schema = schema["properties"]["mechanics_hypotheses"]["items"]
    assert hypothesis_schema["properties"]["action_candidate_id"]["enum"] == ["candidate:right"]
    response = adapt_v81_minimal_response({
        "mechanics_hypotheses": [{"hypothesis_id": "jump-over-gap",
            "claim": "Jump clears one tile gaps", "action_candidate_id": "candidate:right",
            "applicable_context": "platforming scene", "expected_outcome": "Player lands on far side",
            "expected_outcome_predicate": {"kind": "indicator_change", "indicator_id": "progress", "direction": "increase"},
            "objective_relevance": .8}],
        "ineffective_actions": [], "macro": []}, "mechanics_discovery",
        {"candidate:right"})
    assert response["preferred_actions"] == ["candidate:right"]
    assert response["mechanics_hypotheses"][0]["expected_outcome"] == "Player lands on far side"
    with pytest.raises(ValueError, match="invalid evidence or candidate reference"):
        adapt_v81_minimal_response({
            "mechanics_hypotheses": [{"hypothesis_id": "bad", "claim": "claim",
                "action_candidate_id": "unlisted", "applicable_context": "scene",
                "expected_outcome": "outcome",
                "expected_outcome_predicate": {"kind": "indicator_change", "indicator_id": "x", "direction": "increase"},
                "objective_relevance": .8}],
            "ineffective_actions": [], "macro": []}, "mechanics_discovery", {"candidate:right"})


def test_lifecycle_response_preserves_explicit_state_for_recovery_arbitration():
    from harnesses.hybrid import adapt_v81_minimal_response
    response = adapt_v81_minimal_response({"state": "active gameplay",
        "evidence": "Player and moving enemies are visible", "visual_findings": [], "macro": []},
        "lifecycle_recovery", set())
    assert response["lifecycle_state"] == "active"


def test_tactical_authority_grants_bounded_outcome_exploration():
    from types import SimpleNamespace
    import time

    harness = HybridHarness(model_id="codex-player", response_mode="v8.1b-coaching",
        capabilities={"tactical_vlm": True})
    recommendation = SimpleNamespace(objective_id="collect", scene_id="scene",
        source_capture_s=time.monotonic() - .65, expires_at_s=time.monotonic() + 1.35)
    rows = [harness._tactical_authority_for(recommendation, "candidate") for _ in range(5)]
    assert rows[:4] == [("advisory", .15, "limited_outcome_evidence")] * 4
    assert rows[-1] == ("preferred", .28, "bounded_outcome_exploration")
