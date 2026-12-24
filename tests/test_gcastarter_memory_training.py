import asyncio
import json
from pathlib import Path

from tools.gcastarter_memory_training import consolidate_training_episode


def test_training_consolidator_persists_only_lessons_new_to_prompt_and_memory(tmp_path):
    trace_path = tmp_path / "trace.jsonl"
    events = [
        {"record_type": "trace.header", "game_id": "training-game"},
        {"event_type": "gcastarter.strategic_scripts", "payload": {
            "findings": "Repeated enemy pursuit makes a direct route unsafe.",
            "queue": ["route-left"]}},
        {"event_type": "gcastarter.script_arbitration", "payload": {
            "script_id": "route-left", "selected_source": "gcastarter_cpu_script",
            "outcome": "completed", "visual_response": 0.2}},
        {"event_type": "evaluator.score", "payload": {
            "raw_score": 12.0, "normalized_score": 0.6}},
    ]
    trace_path.write_text("\n".join(json.dumps(event) for event in events), encoding="utf-8")
    memory_path = tmp_path / "memory.md"
    memory_path.write_text("- Change routes when persistent enemy pursuit makes the current route unsafe.\n",
                           encoding="utf-8")

    class Client:
        async def run_structured(self, *, prompt, image_paths, schema):
            self.prompt, self.image_paths, self.schema = prompt, image_paths, schema
            return ({"parsed": {"lessons": [
                "Change routes when enemies keep chasing and the current route is unsafe.",
                "Use a short attack burst before moving when a target enters range."
            ]}}, 0.4)

    client = Client()
    result = asyncio.run(consolidate_training_episode(trace_path, client,
        memory_path=memory_path))

    assert result["status"] == "updated"
    assert result["findings_count"] == 1
    assert result["outcome_count"] == 2
    assert "Existing transferable memory" in client.prompt
    assert "Repeated enemy pursuit" in client.prompt
    assert "route-left" in client.prompt
    assert "normalized_score" in client.prompt
    assert "Strategic system prompt principles" in client.prompt
    assert "already covered by either" in client.prompt
    assert client.image_paths == []
    assert client.schema["required"] == ["lessons"]
    saved = memory_path.read_text(encoding="utf-8")
    assert saved.count("Change routes when persistent enemy pursuit") == 1
    assert "short attack burst" in saved
    assert result["new_lessons_count"] == 1


def test_strategic_prompt_profiles_contain_principles_and_shared_memory_starts_empty():
    profiles = Path("agents/_gcastarter/prompt_profiles")
    prompt_text = "\n".join(json.loads(path.read_text(encoding="utf-8"))["system_prompt"]
        for path in sorted(profiles.glob("strategic_scripts_v2_v*.json")))
    memory = Path("agents/_gcastarter/memory.md").read_text(encoding="utf-8")
    required_concepts = (
        ("scoring objective", "score changes", "optimizing movement"),
        ("action acceptance", "visual change", "score improvement"),
        ("controlled experiments", "one behaviour at a time", "causal link"),
        ("state changes", "position-specific", "scene changes"),
    )
    for concepts in required_concepts:
        assert all(concept in prompt_text.casefold() for concept in concepts)
    assert memory == ""


def test_training_runner_does_not_automatically_accumulate_transferable_memory(
        tmp_path, monkeypatch):
    from agents._gcastarter.config import (
        DebugSettings, EvaluationSettings, GcaStarterV2Config,
        ScriptExecutionSettings)
    from tools import gcastarter

    async def run_game(_config):
        return 0

    monkeypatch.setattr(gcastarter, "run_gcastarter_v2_benchmark", run_game)
    output = tmp_path / "training-run"
    config = GcaStarterV2Config(
        evaluation=EvaluationSettings(game_ids=("one", "two"), duration_s=1,
            repetitions=1, seed=67, benchmark_version="test", run_id="test",
            output=output),
        strategic_model=None, strategic_prompt=None,
        script_execution=ScriptExecutionSettings(), debug=DebugSettings())
    status = asyncio.run(gcastarter._run_training_games(
        config, ("one", "two"), output, []))

    manifest = json.loads((output / "training" / "training-manifest.json").read_text())
    assert status == 0
    assert manifest["memory_accumulation_enabled"] is False
    assert [row["memory_consolidation"]["status"]
            for row in manifest["training_games"]] == ["disabled", "disabled"]
    assert Path("agents/_gcastarter/memory.md").read_text(encoding="utf-8") == ""


def test_semantic_consolidation_keeps_overlapping_lesson_with_new_actionable_detail(tmp_path):
    from agents._gcastarter.strategic_memory import add_transferable_lessons
    path = tmp_path / "memory.md"
    existing = "When enemies pursue, change to a safer route."
    extension = "When enemies pursue, change to a safer route; alternate direction after each attack."
    path.write_text(f"- {existing}\n", encoding="utf-8")

    result = add_transferable_lessons(path, [extension])

    assert result["added_lessons"] == [extension]
    assert extension in path.read_text(encoding="utf-8")


def test_semantic_memory_deduplication_checks_prompt_and_existing_knowledge(tmp_path):
    from agents._gcastarter.strategic_memory import add_transferable_lessons
    path = tmp_path / "memory.md"
    path.write_text("- Change routes when persistent enemy pursuit makes the current route unsafe.\n",
                    encoding="utf-8")
    system_prompt = ("Identify the score objective before optimizing movement. "
        "Treat visual changes as execution evidence, not proof of score improvement.")

    result = add_transferable_lessons(path, [
        "Before changing movement, identify the scoring objective.",
        "Screen changes show execution but do not prove the score improved.",
        "Change the route when enemies continue chasing and the current path is unsafe.",
        "A low energy budget may require alternating brief attacks and recovery periods."
    ], system_prompts=[system_prompt])

    assert result["added_lessons"] == [
        "A low energy budget may require alternating brief attacks and recovery periods."]
    saved = path.read_text(encoding="utf-8")
    assert saved.count("current path is unsafe") == 0
    assert saved.count("current route unsafe") == 1
    assert "brief attacks and recovery periods" in saved


def test_semantic_memory_keeps_useful_extension_of_existing_lesson(tmp_path):
    from agents._gcastarter.strategic_memory import add_transferable_lessons
    path = tmp_path / "memory.md"
    existing = ("When movement causes repeated collisions, test perpendicular movement "
        "to bypass the obstacle before resuming the original direction.")
    extension = (existing + " Then wait until the collision count reaches zero before "
        "resuming.")
    path.write_text(f"- {existing}\n", encoding="utf-8")

    result = add_transferable_lessons(path, [extension])

    assert result["added_lessons"] == [extension]
    assert result["duplicate_lessons"] == []
    assert extension in path.read_text(encoding="utf-8")


def test_multisentence_lesson_is_reported_as_added_when_persisted(tmp_path):
    from agents._gcastarter.strategic_memory import add_transferable_lessons
    path = tmp_path / "memory.md"
    lesson = ("When repeated collisions block movement, try a perpendicular route. "
        "Resume the original route only after the collision counter clears.")

    result = add_transferable_lessons(path, [lesson])

    assert lesson in path.read_text(encoding="utf-8")
    assert result["added_lessons"] == [lesson]


def test_training_consolidator_accepts_empty_lesson_list_without_overwriting_memory(tmp_path):
    trace_path = tmp_path / "trace.jsonl"
    trace_path.write_text("\n".join(json.dumps(event) for event in [
        {"record_type": "trace.header", "game_id": "training-game"},
        {"event_type": "gcastarter.strategic_scripts", "payload": {
            "findings": "The available evidence did not establish a transferable lesson."}},
    ]), encoding="utf-8")
    memory_path = tmp_path / "memory.md"
    original = "- Short attack bursts were more effective than prolonged fire.\n"
    memory_path.write_text(original, encoding="utf-8")

    class Client:
        async def run_structured(self, **_kwargs):
            return ({"parsed": {"lessons": []}}, 0.2)

    result = asyncio.run(consolidate_training_episode(trace_path, Client(),
        memory_path=memory_path))

    assert result["status"] == "no_new_knowledge"
    assert result["new_lessons_count"] == 0
    assert memory_path.read_text(encoding="utf-8") == original


def test_training_consolidator_skips_games_without_findings(tmp_path):
    trace_path = tmp_path / "trace.jsonl"
    trace_path.write_text(json.dumps({"record_type": "trace.header", "game_id": "empty"}),
                          encoding="utf-8")

    class Client:
        async def run_structured(self, **_kwargs):
            raise AssertionError("no model call expected without strategic findings")

    result = asyncio.run(consolidate_training_episode(trace_path, Client(),
        memory_path=tmp_path / "memory.md"))

    assert result["status"] == "no_findings"
