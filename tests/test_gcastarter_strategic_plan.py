from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

from agents._gcastarter.strategic_scripts import (
    format_compact_progress_feedback,
    gameplay_plan_focus,
    strategic_response_schema,
)


def test_v7_prompt_uses_compact_gameplay_plan_contract_without_execution_history():
    from tools.gcastarter import _argument_parser

    args = _argument_parser().parse_args(["--strategic-prompt", "v7", "--qwen4"])
    assert args.strategic_prompt == "v7"
    profile = json.loads(Path(
        "agents/_gcastarter/prompt_profiles/strategic_scripts_v2_v7.json").read_text())
    assert "CPU independently locates" in profile["system_prompt"]
    assert "{gameplay_plan}" in profile["user_prompt"]
    assert "execution history" not in profile["user_prompt"].casefold()
    assert "strategic_plan" not in profile["user_prompt"]
    schema = strategic_response_schema(prompt_variant="v7")
    assert set(schema["properties"]) == {
        "target", "gameplay_plan", "findings",
        "objective_indicators", "score", "indicator_values", "gameplay_failures"}
    assert "gameplay_plan" not in schema["required"]
    assert "recommended_script_ids" not in profile["user_prompt"]
    assert "new_scripts" not in profile["user_prompt"]
    assert "directional sequences" in profile["system_prompt"]


def test_v7_target_contract_validation_and_null_target():
    import pytest
    from agents._gcastarter.strategic_scripts import validate_target_contract

    target = {"target_id": "nutrient-1", "target_description": "small blue orb",
        "target_type": "resource", "visual_attributes": {"colour": "blue", "shape": "round"},
        "objective": "collect the nutrient", "priority": .9, "rationale": "it increases score"}
    assert validate_target_contract(target) == target
    assert validate_target_contract(None) is None
    with pytest.raises(ValueError, match="visual_attributes"):
        validate_target_contract({**target, "visual_attributes": {}})
    with pytest.raises(ValueError, match="priority"):
        validate_target_contract({**target, "priority": 2})

    from agents._gcastarter.strategic_scripts import ScriptLibrary
    library = ScriptLibrary(allowed_keys={"ArrowRight"}, allow_mouse=False)
    validation = library.validate_response({"target": target, "findings": "",
        "objective_indicators": [], "score": None, "indicator_values": [],
        "gameplay_failures": []})
    assert validation.target == target
    assert validation.registered_scripts == []


def test_target_navigation_localizes_and_moves_one_step_then_waits_for_motion():
    from agents._gcastarter.target_navigation import TargetNavigator, locate_target

    target = {"target_id": "nutrient-1", "target_description": "blue nutrient orb",
        "target_type": "resource", "visual_attributes": {"colour": "blue"},
        "objective": "collect", "priority": .8, "rationale": "score"}
    entities = [
        {"track_id": "p", "semantic_role": "player", "entity_type": "player",
            "centroid": (10, 10), "confidence": .95},
        {"track_id": "n", "semantic_role": "resource", "entity_type": "blue nutrient orb",
            "centroid": (40, 10), "confidence": .9, "colour": "blue"},
    ]
    player, found = locate_target(target, entities)
    assert player["track_id"] == "p" and found["track_id"] == "n"
    navigator = TargetNavigator()
    navigator.set_target(target)
    first = navigator.observe(entities, now_s=1)
    assert first["action"]["keys"] == ["ArrowRight"]
    waiting = navigator.observe(entities, now_s=1.2)
    assert waiting["state"] == "waiting_for_movement" and waiting["action"] is None
    moved = [{**entities[0], "centroid": (20, 10)}, entities[1]]
    assert navigator.observe(moved, now_s=1.3)["state"] == "waiting_for_movement"
    assert navigator.observe(moved, now_s=1.4)["state"] == "waiting_for_movement"
    second = navigator.observe(moved, now_s=1.5)
    assert second["state"] == "move"
    assert second["action"]["keys"] == ["ArrowRight"]


def test_target_navigator_handles_disappearance_collection_and_replacement():
    from agents._gcastarter.target_navigation import TargetNavigator

    player = {"track_id": "p", "semantic_role": "player", "centroid": (10, 10)}
    resource = {"track_id": "r", "semantic_role": "resource", "entity_type": "red diamond",
        "centroid": (40, 10), "confidence": .9, "colour": "red", "shape": "diamond"}
    target = {"target_id": "r1", "target_description": "red diamond", "target_type": "resource",
        "visual_attributes": {"colour": "red"}, "objective": "collect", "priority": .8,
        "rationale": "score"}
    navigator = TargetNavigator()
    navigator.set_target(target)
    assert navigator.observe([player], now_s=1)["state"] == "target_unlocated"
    far = {**resource, "centroid": (100, 10)}
    assert navigator.observe([player, far], now_s=1.1, collected=True)["state"] == "move"
    assert navigator.observe([player], now_s=1.2, collected=True)["state"] == "target_unlocated"
    replacement = {**target, "target_id": "r2", "target_description": "another red diamond"}
    navigator.set_target(replacement)
    assert navigator.target["target_id"] == "r2"


def test_target_collection_requires_visual_proximity_and_indicator_feedback():
    from agents._gcastarter.target_navigation import TargetNavigator
    target = {"target_id": "r", "target_description": "red diamond", "target_type": "resource",
        "visual_attributes": {"colour": "red"}, "objective": "collect", "priority": .9,
        "rationale": "score"}
    player = {"track_id": "p", "semantic_role": "player", "centroid": (10, 10)}
    resource = {"track_id": "r", "semantic_role": "resource", "entity_type": "red diamond",
        "centroid": (200, 200), "confidence": .9}
    navigator = TargetNavigator()
    navigator.set_target(target)
    assert navigator.observe([player, resource], now_s=0, collected=True)["state"] == "move"


def test_target_navigator_marks_repeated_ignored_movement_unreachable():
    from agents._gcastarter.target_navigation import TargetNavigator
    navigator = TargetNavigator(movement_timeout_s=.2)
    navigator.set_target({"target_id": "r", "target_description": "blue orb",
        "target_type": "resource", "visual_attributes": {"colour": "blue"},
        "objective": "collect", "priority": .9, "rationale": "score"})
    entities = [{"track_id": "p", "semantic_role": "player", "centroid": (10, 10)},
        {"track_id": "r", "semantic_role": "resource", "entity_type": "blue orb",
            "centroid": (40, 10), "confidence": .9}]
    for attempt in range(3):
        start = attempt * .3
        assert navigator.observe(entities, now_s=start)["state"] == "move"
        assert navigator.observe(entities, now_s=start + .21)["state"] == "movement_timeout"
    assert navigator.observe(entities, now_s=1.0)["state"] == "target_unreachable"


def test_gameplay_plan_extracts_objective_and_strategy_for_cpu():
    assert gameplay_plan_focus(
        "OBJECTIVE: Collect nutrients, then reach stairs.\n"
        "STRATEGY: Gather nearby nutrients and use the north route.") == (
            "Collect nutrients, then reach stairs.",
            "Gather nearby nutrients and use the north route.")
    assert gameplay_plan_focus("Collect nutrients, then reach stairs.") == (
        "Collect nutrients, then reach stairs.", "")


def test_active_v7_plan_is_published_to_cpu_with_registered_script_labels():
    from agents._gcastarter.agent import GcaStarterGameplayPolicy
    from agents._gcastarter.strategic_scripts import ScriptLibrary

    policy = GcaStarterGameplayPolicy({"gcastarter_cpu_only": True,
        "gcastarter_strategic_prompt_variant": "v7"})
    policy._gameplay_plan = (
        "OBJECTIVE: Collect nutrients, then reach stairs. "
        "STRATEGY: Gather nearby nutrients first.")
    policy._script_library = ScriptLibrary(allowed_keys={"w"}, allow_mouse=False)
    policy._script_library.register_cpu_script({"script_id": "collect-nutrients",
        "steps": [{"keys": ["w"], "mouse_buttons": [], "mouse_position": None,
            "wheel": 0, "duration_ms": 100}]})

    policy._update_cpu_strategic_context()

    assert "nutrients" in policy.explorer._strategic_objective_text.casefold()
    assert "gather" in policy.explorer._strategic_strategy_text.casefold()
    assert policy.explorer._script_descriptions["collect-nutrients"]


def test_cpu_prefers_plan_relevant_recommendation_and_keeps_ucb_exploration():
    from agents._gcastarter.cpu import NotebookExplorer

    explorer = NotebookExplorer(seed=67)
    collect = ("script", "collect-nutrients")
    stairs = ("script", "reach-stairs")
    unrelated = ("script", "fire-left")
    explorer.arms = [collect, stairs, unrelated]
    explorer.set_strategic_context("Collect nutrients, then reach stairs.",
        "Gather nutrients before following the north route.", {
            "collect-nutrients": "move toward nutrient objects",
            "reach-stairs": "navigate to stairs",
            "fire-left": "fire left"}, required_capabilities=("collection",),
        preferred_target_types=("resource",), script_metadata={
            "collect-nutrients": {"capabilities": ["collection", "movement"],
                "target_types": ["resource"], "risk_level": "low"},
            "reach-stairs": {"capabilities": ["movement", "exploration"],
                "target_types": ["exit"], "risk_level": "medium"},
            "fire-left": {"capabilities": ["combat"],
                "target_types": ["enemy"], "risk_level": "high"}})
    explorer._selection_info = {"width": 100, "height": 100}

    chosen = explorer.select_action(recommended_arms=[collect, unrelated])
    assert chosen["script_id"] == "collect-nutrients"
    assert explorer._last_selection_details["objective_relevance"] > 0
    assert explorer._last_selection_details["strategic_recommendation_influence"]

    # Strong learned effectiveness can outweigh textual plan relevance.
    explorer._strategic_recommendation_attempted.update({collect, unrelated})
    explorer.execution_counts[unrelated] = 1
    explorer.stats[unrelated] = [12.0, 1.0]
    explorer.arm = None
    chosen = explorer.select_action(recommended_arms=[])
    assert chosen["script_id"] == "fire-left"
    assert explorer.arms == [collect, stairs, unrelated]


def test_structured_script_metadata_validation_and_registration():
    import pytest
    from agents._gcastarter.strategic_scripts import ScriptLibrary

    library = ScriptLibrary(allowed_keys={"w"}, allow_mouse=False)
    script = {"script_id": "collect", "steps": [{"keys": ["w"],
        "mouse_buttons": [], "mouse_position": None, "wheel": 0,
        "duration_ms": 100}], "capabilities": ["movement", "collection"],
        "target_types": ["resource"], "risk_level": "low"}
    registered = library.register_cpu_script(script)
    assert registered["capabilities"] == ["movement", "collection"]
    assert registered["target_types"] == ["resource"]
    assert registered["risk_level"] == "low"
    assert library.register_cpu_script(script) is registered
    with pytest.raises(ValueError, match="capabilities"):
        library.register_cpu_script({**script, "script_id": "bad", "capabilities": ["teleport"]})


def test_capability_target_and_risk_matching_and_missing_metadata():
    from agents._gcastarter.cpu import NotebookExplorer

    explorer = NotebookExplorer(seed=5)
    matched = ("script", "matched")
    target_only = ("script", "target-only")
    wrong_risk = ("script", "wrong-risk")
    missing = ("script", "missing")
    explorer.set_strategic_context("", "Preserve health and avoid danger.",
        required_capabilities=("avoidance", "recovery"),
        preferred_target_types=("obstacle",), script_metadata={
            "matched": {"capabilities": ["avoidance", "recovery"],
                "target_types": ["obstacle"], "risk_level": "low"},
            "target-only": {"capabilities": ["avoidance"],
                "target_types": ["obstacle"], "risk_level": "low"},
            "wrong-risk": {"capabilities": ["avoidance", "recovery"],
                "target_types": ["obstacle"], "risk_level": "high"}})
    assert explorer._objective_relevance(matched) == 1.0
    assert explorer._objective_relevance(target_only) < explorer._objective_relevance(matched)
    assert explorer._objective_relevance(wrong_risk) < explorer._objective_relevance(matched)
    assert explorer._objective_relevance(missing) == 0.0


def test_structured_bonus_changes_ucb_selection_without_changing_reward_or_exploration():
    from agents._gcastarter.cpu import NotebookExplorer

    explorer = NotebookExplorer(seed=1)
    desired, baseline = ("script", "desired"), ("script", "baseline")
    explorer.arms = [baseline, desired]
    explorer.execution_counts = {baseline: 3, desired: 3}
    explorer.stats = {baseline: (3.0, 3.0), desired: (3.0, 3.0)}
    explorer.set_strategic_context("", "", required_capabilities=("collection",),
        preferred_target_types=("resource",), script_metadata={
            "desired": {"capabilities": ["collection"], "target_types": ["resource"], "risk_level": "medium"},
            "baseline": {"capabilities": ["combat"], "target_types": ["enemy"], "risk_level": "medium"}})
    explorer._selection_info = {"width": 100, "height": 100}
    assert explorer._choose() == desired
    details = explorer._last_ucb_details
    assert details["objective_relevance"] == 0.8
    assert details["learned_mean_reward"] == 1.0
    assert details["ucb_exploration_bonus"] > 0


def test_description_and_script_id_contribute_relevance_only_for_script_candidates():
    from agents._gcastarter.cpu import NotebookExplorer

    explorer = NotebookExplorer(seed=3)
    explorer.set_strategic_context("Reach the stairs", "Move toward the exit", {
        "stair-route": "Navigate safely toward the stairs", "other": "wait"})
    assert explorer._objective_relevance(("script", "stair-route")) > 0
    assert explorer._objective_relevance(("script", "other")) == 0
    assert explorer._objective_relevance(("key", "ArrowUp")) == 0
    assert explorer._objective_relevance(("click", (0.5, 0.5))) == 0


def test_recommendation_attempts_are_scoped_to_accepted_generation():
    from agents._gcastarter.cpu import NotebookExplorer

    explorer = NotebookExplorer(seed=7)
    recommended = ("script", "reused")
    productive = ("script", "productive")
    explorer.arms = [recommended, productive]
    explorer._selection_info = {"width": 100, "height": 100}
    explorer.stats[productive] = [100, 100]
    explorer.stats[recommended] = [0, 100]
    explorer.rng.random = lambda: 1.0

    first = explorer.select_action(recommended_arms=(recommended,),
        recommendation_generation=4)
    assert first["script_id"] == "reused"
    assert explorer._last_selection_details["mechanism"] == "ucb_untried_recommendation"

    explorer.arm_age = 4
    explorer.select_action(recommended_arms=(recommended,), recommendation_generation=4)
    assert explorer._last_selection_details["mechanism"] != "ucb_untried_recommendation"
    explorer.arm_age = 4
    repeated = explorer.select_action(recommended_arms=(recommended,),
        recommendation_generation=5)
    assert repeated["script_id"] == "reused"
    assert explorer._last_selection_details["mechanism"] == "ucb_untried_recommendation"


def test_neutral_strategy_does_not_favour_medium_risk_scripts():
    from agents._gcastarter.cpu import NotebookExplorer

    explorer = NotebookExplorer(seed=2)
    explorer.set_strategic_context("Collect the key", "Move toward the key",
        required_capabilities=("collection",), script_metadata={
            "medium": {"capabilities": ["collection"], "target_types": [],
                "risk_level": "medium"},
            "low": {"capabilities": ["collection"], "target_types": [],
                "risk_level": "low"}})
    medium = explorer._objective_relevance(("script", "medium"))
    low = explorer._objective_relevance(("script", "low"))
    assert medium == low

    explorer.set_strategic_context("", "Accept medium risk", script_metadata={
        "r1": {"capabilities": [], "target_types": [], "risk_level": "medium"},
        "r2": {"capabilities": [], "target_types": [], "risk_level": "low"}})
    assert explorer._objective_relevance(("script", "r1")) > explorer._objective_relevance(
        ("script", "r2"))


def test_response_validation_registration_publication_and_cpu_selection_flow(monkeypatch):
    from agents._gcastarter.agent import GcaStarterGameplayPolicy
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    from agents._gcastarter.strategic_scripts import ScriptLibrary, ScriptPriorityQueue

    monkeypatch.setattr(GcaStarterGameplayMixin, "_apply_strategic_measurements",
        staticmethod(lambda *_args: None))
    monkeypatch.setattr(GcaStarterGameplayMixin, "_process_accepted_strategic_measurements",
        staticmethod(lambda *_args: None))
    monkeypatch.setattr(GcaStarterGameplayMixin, "_commit_strategic_text_context",
        staticmethod(lambda *_args: None))

    policy = GcaStarterGameplayPolicy({"gcastarter_cpu_only": True,
        "gcastarter_strategic_prompt_variant": "v7"})
    policy._script_library = ScriptLibrary(allowed_keys={"w", "f"}, allow_mouse=False)
    policy._script_queue = ScriptPriorityQueue()
    policy.explorer.arms = []
    policy.explorer._selection_info = {"width": 100, "height": 100}
    policy._strategic_max_scripts = 10
    policy._strategic_max_words = 50
    policy._lifecycle_script_ids = set()
    policy._lifecycle_keys = set()
    policy._script_origin_request_ids = {}
    policy._script_recommendation_request_ids = {}
    policy._script_applicability_request_ids = {}
    policy._script_provenance = {}
    policy._strategic_request_sources = {}
    policy._strategic_submissions = {}
    policy._metrics = {}
    policy._trace_writer = None
    policy.debug_dump_writer = None
    policy._strategic_completed_queue.clear()

    response = {"target": {"target_id": "blue-orb-1",
        "target_description": "small blue round resource", "target_type": "resource",
        "visual_attributes": {"colour": "blue", "shape": "round"},
        "objective": "collect the resource", "priority": .9,
        "rationale": "collection increases score"},
        "gameplay_plan": "OBJECTIVE: Collect the resource. STRATEGY: Approach the blue orb.",
        "findings": "",
        "objective_indicators": [], "score": None, "indicator_values": [],
        "gameplay_failures": []}
    request_id = "integration-response"
    policy._strategic_completed = (request_id, {"parsed": response},
        .1, None, 1.0, 1.1)
    submission = {"request_id": request_id, "context_generation": 0,
        "request_type": "strategic_scripts", "source_observation_id": "source-observation",
        "strategic_prompt_variant": "v7"}
    policy._strategic_submission = submission
    policy._strategic_submissions[request_id] = submission

    policy._harvest_strategic_response(SimpleNamespace(t=2.0, episode_id="integration-episode"))

    assert policy._script_library.scripts == {}
    assert list(policy._script_queue) == []
    assert policy._active_target == response["target"]
    assert policy.target_navigator.target == response["target"]
    assert policy._gameplay_plan == response["gameplay_plan"]
    policy._update_cpu_strategic_context()
    assert policy.explorer._script_metadata == {}

def test_progress_feedback_reports_changes_and_repeated_actions_without_progress():
    history = [
        {"script_id": "collect", "execution_id": "e1"},
        {"script_id": "collect", "execution_id": "e1"},
        {"script_id": "move", "execution_id": "e2"},
    ]
    text = format_compact_progress_feedback(history, [], [])
    assert "2 gameplay invocation(s)" in text
    assert "no measurable score or indicator change" in text
    changed = format_compact_progress_feedback(history, [
        {"indicator_name": "Nutrients", "delta": 2,
         "attribution_status": "action-associated"}], [])
    assert "Nutrients +2" in changed


def test_v7_next_request_receives_progress_summary_not_execution_history():
    from agents._gcastarter.agent import GcaStarterGameplayPolicy

    policy = GcaStarterGameplayPolicy({"gcastarter_cpu_only": True,
        "gcastarter_strategic_prompt_variant": "v7"})
    policy._context = SimpleNamespace(game=SimpleNamespace(game_name="Example",
        game_rules="Collect nutrients and reach the stairs.",
        player=SimpleNamespace(controls=SimpleNamespace(),
            context=SimpleNamespace(control_notes="Move with arrows."))))
    prompt, _, _ = policy._strategic_prompt(10, snapshot={
        "history": [{"script_id": "collect-nutrients", "execution_id": "e1", "t": 1.0},
            {"script_id": "collect-nutrients", "execution_id": "e2", "t": 1.1}],
        "indicator_changes": [{"indicator_name": "Nutrients", "delta": 2,
            "progress_attribution": "action-associated", "source_timestamp_s": 1.1}],
        "score_changes": [], "objective_indicators": [], "objective_values": [],
        "episode_memory": [], "script_library": {}})
    assert "Current gameplay plan:" in prompt
    assert "Current target:" in prompt
    assert "2 gameplay invocation(s)" in prompt
    assert "Nutrients +2" in prompt
    assert "## Execution history" not in prompt
    assert "collect-nutrients: 1 invocations" not in prompt


def test_cpu_can_select_while_strategic_inference_future_is_pending():
    import asyncio
    from agents._gcastarter.cpu import NotebookExplorer

    async def run():
        pending_llm = asyncio.get_running_loop().create_future()
        explorer = NotebookExplorer(seed=67)
        explorer.arms = [("script", "collect-nutrients")]
        explorer._selection_info = {"width": 80, "height": 60}
        explorer.set_strategic_context("Collect nutrients", "Move to nearby nutrients",
            {"collect-nutrients": "move toward nutrients"})
        selected = explorer.select_action()
        assert selected["script_id"] == "collect-nutrients"
        assert not pending_llm.done()
        pending_llm.cancel()

    asyncio.run(run())


def test_v7_plan_persists_replaces_and_invalid_or_missing_plan_preserves_previous(monkeypatch):
    from agents._gcastarter.agent import GcaStarterGameplayPolicy
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    from agents._gcastarter.strategic_scripts import ScriptLibrary, ScriptPriorityQueue

    monkeypatch.setattr(GcaStarterGameplayMixin, "_apply_strategic_measurements",
        staticmethod(lambda *_args: None))
    monkeypatch.setattr(GcaStarterGameplayMixin, "_commit_strategic_text_context",
        staticmethod(lambda *_args: None))
    policy = GcaStarterGameplayPolicy({"gcastarter_cpu_only": True,
        "gcastarter_strategic_prompt_variant": "v7"})
    policy._script_library = ScriptLibrary(allowed_keys={"w"}, allow_mouse=False)
    policy._script_library.register_cpu_script({"script_id": "collect", "steps": [{
        "keys": ["w"], "mouse_buttons": [], "mouse_position": None,
        "wheel": 0, "duration_ms": 100}]})
    policy._script_queue = ScriptPriorityQueue()
    policy.explorer.arms = [("script", "collect")]
    policy._gameplay_plan = "OBJECTIVE: Find the exit. STRATEGY: Search north."
    policy._strategic_completed_queue.clear()
    policy._strategic_context_generation = 0
    policy._strategic_max_scripts = 10
    policy._strategic_max_words = 50
    policy._lifecycle_script_ids = set()
    policy._lifecycle_keys = set()
    policy._script_origin_request_ids = {}
    policy._script_recommendation_request_ids = {}
    policy._script_applicability_request_ids = {}
    policy._script_provenance = {"collect": "cpu_generated"}
    policy._metrics = {}
    policy._trace_writer = None
    policy.debug_dump_writer = None
    policy._strategic_request_sources = {}
    policy._strategic_screenshots = []
    policy._episode_memory = []
    policy._objective_indicators = []
    policy._indicator_baselines = {}

    observation = SimpleNamespace(t=3.0, episode_id="ep")

    def harvest(request_id, parsed, source_time):
        policy._strategic_completed = (request_id, {"parsed": parsed},
            .1, None, source_time, source_time + .1)
        submission = {"request_id": request_id, "context_generation": 0,
            "request_type": "strategic_scripts", "source_observation_id": "obs"}
        policy._strategic_submission = submission
        policy._strategic_submissions = {request_id: submission}
        policy._harvest_strategic_response(observation)

    base = {"target": None, "findings": "",
        "objective_indicators": [], "score": None, "indicator_values": [],
        "gameplay_failures": []}
    harvest("v7-1", {**base, "gameplay_plan":
        "OBJECTIVE: Collect nutrients, then reach stairs. STRATEGY: Gather first."}, 1.0)
    accepted = policy._gameplay_plan
    assert "Collect nutrients" in accepted
    policy._context = SimpleNamespace(game=SimpleNamespace(game_name="Example",
        game_rules="Collect nutrients.", player=SimpleNamespace(controls=SimpleNamespace(),
            context=SimpleNamespace(control_notes="Move."))))
    rendered, _, _ = policy._strategic_prompt(3.0)
    assert accepted in rendered
    harvest("v7-2", {**base, "gameplay_plan":
        "OBJECTIVE: Defeat the guardian. STRATEGY: Preserve health."}, 2.0)
    assert "Defeat the guardian" in policy._gameplay_plan
    harvest("v7-3", {**base, "gameplay_plan": "invalid " * 51}, 3.0)
    assert policy._gameplay_plan == "OBJECTIVE: Defeat the guardian. STRATEGY: Preserve health."
    harvest("v7-4", base, 4.0)
    assert policy._gameplay_plan == "OBJECTIVE: Defeat the guardian. STRATEGY: Preserve health."


def test_cpu_target_navigation_runs_while_llm_request_is_pending():
    import asyncio
    from agents._gcastarter.target_navigation import TargetNavigator

    async def run():
        pending_llm = asyncio.get_running_loop().create_future()
        navigator = TargetNavigator()
        navigator.set_target({"target_id": "r", "target_description": "blue orb",
            "target_type": "resource", "visual_attributes": {"colour": "blue"},
            "objective": "collect", "priority": .9, "rationale": "score"})
        entities = [{"track_id": "p", "semantic_role": "player", "centroid": (10, 10)},
            {"track_id": "r", "semantic_role": "resource", "entity_type": "blue orb",
                "centroid": (40, 10), "confidence": .9}]
        result = navigator.observe(entities, now_s=1)
        assert result["action"]["keys"] == ["ArrowRight"]
        assert not pending_llm.done()
        pending_llm.cancel()

    asyncio.run(run())


def test_v7_plan_is_cleared_on_lifecycle_or_game_time_context_reset():
    from agents._gcastarter.agent import GcaStarterGameplayPolicy

    policy = GcaStarterGameplayPolicy({"gcastarter_cpu_only": True,
        "gcastarter_strategic_prompt_variant": "v7"})
    policy._gameplay_plan = "OBJECTIVE: Reach the stairs. STRATEGY: Move north."
    policy._invalidate_stale_gameplay_recommendations(lifecycle_transition=True)
    assert policy._gameplay_plan == ""

    policy._gameplay_plan = "OBJECTIVE: Reach the stairs. STRATEGY: Move north."
    policy._invalidate_stale_gameplay_recommendations()
    assert policy._gameplay_plan
    policy._reset_short_term_strategic_context(0.0)
    assert policy._gameplay_plan == ""
