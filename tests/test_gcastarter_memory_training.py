import asyncio
import json

from tools.gcastarter_memory_training import consolidate_training_episode


def test_training_consolidator_reads_episode_findings_outcomes_and_updates_memory(tmp_path):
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
    memory_path.write_text("- Verify that a strategy improves the scoring objective.\n",
                           encoding="utf-8")

    class Client:
        async def run_structured(self, *, prompt, image_paths, schema):
            self.prompt, self.image_paths, self.schema = prompt, image_paths, schema
            return ({"parsed": {"memory": "- Verify that a strategy improves the scoring objective.\n"
                "- Break pursuit by changing routes when pressure persists."}}, 0.4)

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
    assert client.image_paths == []
    assert client.schema["required"] == ["memory"]
    assert memory_path.read_text(encoding="utf-8").count(
        "Verify that a strategy improves the scoring objective") == 1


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
