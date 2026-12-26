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
    assert "autonomous" in profile["system_prompt"]
    assert "{gameplay_plan}" in profile["user_prompt"]
    assert "execution history" not in profile["user_prompt"].casefold()
    assert "strategic_plan" not in profile["user_prompt"]
    schema = strategic_response_schema(prompt_variant="v7")
    assert set(schema["properties"]) == {
        "recommended_script_ids", "new_scripts", "gameplay_plan", "findings",
        "objective_indicators", "score", "indicator_values", "gameplay_failures"}
    assert "gameplay_plan" not in schema["required"]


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
            "fire-left": "fire left"})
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

    base = {"recommended_script_ids": [], "new_scripts": [], "findings": "",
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
