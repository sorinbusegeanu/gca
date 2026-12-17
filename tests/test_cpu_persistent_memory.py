import asyncio

from harnesses.cpu.adaptive_explorer import AdaptiveExplorer
from harnesses.learning import GameKnowledgeStore


def test_confirmed_action_effect_persists_without_evaluator_data(tmp_path):
    store = GameKnowledgeStore(tmp_path)
    explorer = AdaptiveExplorer(knowledge_store=store)
    explorer._knowledge_game_id = "game-x"
    explorer._allowed_keys = {"ArrowRight"}
    action = {"action":"press_key", "key":"ArrowRight"}
    candidate_id = explorer._action_id(0, action)
    semantic_id = explorer._semantic_action_id(action)
    explorer._candidate_semantic_ids[candidate_id] = semantic_id

    async def run():
        explorer._persist_confirmed_action_effect({"candidate_id":candidate_id,
            "context_key":"ctx|objective=navigate", "reward":.4,
            "execution_verified":True},
            type("Observation", (), {"observation_id":"obs-current"})())
        await explorer._flush_memory_tasks()
    asyncio.run(run())

    rows = store.load_candidates("game-x")
    assert len(rows) == 1
    assert rows[0]["category"] == "action_effectiveness"
    assert rows[0]["content"]["semantic_action_id"] == semantic_id
    assert rows[0]["content"]["mean_reward"] == .4
    assert rows[0]["revalidation_status"] == "pending"
    assert rows[0]["provenance"]["observation_id"] == "obs-current"


def test_persisted_action_effect_applies_only_after_current_visual_revalidation(tmp_path):
    store = GameKnowledgeStore(tmp_path)
    action = {"action":"press_key", "key":"ArrowRight"}
    explorer = AdaptiveExplorer(knowledge_store=store)
    semantic_id = explorer._semantic_action_id(action)
    row = store.remember("game-x", "action_effectiveness", {
        "semantic_action_id":semantic_id, "context_key":"ctx|objective=navigate",
        "mean_reward":.5, "sample_count":3, "controls":["ArrowRight"]},
        confidence=.8, provenance={"source":"confirmed_cpu_action_effect",
            "observation_id":"old-observation", "confidence_method":"confirmed"},
        evidence=["confirmed dispatch followed by observed visual change"])
    context = type("Context", (), {"game_id":"game-x", "seed":67,
        "game":type("Game", (), {"game_rules":"", "width":80, "height":80,
            "player":type("Player", (), {"controls":type("Controls", (), {
                "allowed_keys":["ArrowRight"], "input_semantics":{},
                "allow_clicks":False})(), "context":type("Notes", (), {
                    "control_notes":"ArrowRight moves"})()})()})(),
        "task":type("Task", (), {"task_prompt":"Move using ArrowRight"})()})()
    asyncio.run(explorer.activate(context))
    assert explorer._provisional_action_memory
    explorer.candidates = [action]
    observation = type("Observation", (), {"observation_id":"new-observation",
        "visual_frame":object()})()

    async def run():
        context = "ctx|objective=navigate|lifecycle=active"
        explorer._refresh_persistent_action_memory(observation, context)
        await asyncio.sleep(.02)
        explorer._refresh_persistent_action_memory(observation, context)
    asyncio.run(run())

    assert explorer.stats[("ctx|objective=navigate", semantic_id)] == [1.5, 3.0]
    assert row["knowledge_id"] in explorer._memory_applied_ids
    assert store._read("game-x")["records"][0]["revalidation_status"] == "validated"


def test_persisted_action_effect_is_not_used_with_incompatible_controls(tmp_path):
    store = GameKnowledgeStore(tmp_path)
    action = {"action":"press_key", "key":"ArrowRight"}
    explorer = AdaptiveExplorer(knowledge_store=store)
    semantic_id = explorer._semantic_action_id(action)
    store.remember("game-x", "action_effectiveness", {
        "semantic_action_id":semantic_id, "context_key":"ctx|objective=navigate",
        "mean_reward":.5, "sample_count":3, "controls":["ArrowRight"]},
        confidence=.8, provenance={"source":"confirmed_cpu_action_effect",
            "observation_id":"old-observation"}, evidence=["visual effect verified"])
    explorer._knowledge_game_id = "game-x"
    explorer._provisional_action_memory = store.load_candidates("game-x")
    explorer._allowed_keys = {"ArrowLeft"}
    explorer.candidates = [{"action":"press_key", "key":"ArrowLeft"}]
    observation = type("Observation", (), {"observation_id":"new-observation",
        "visual_frame":object()})()

    asyncio.run(_refresh(explorer, observation))

    assert not explorer._memory_revalidation_tasks
    assert not explorer.stats


def _refresh(explorer, observation):
    async def run():
        explorer._refresh_persistent_action_memory(
            observation, "ctx|objective=navigate|lifecycle=active")
        await asyncio.sleep(0)
    return run()
