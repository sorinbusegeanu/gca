from __future__ import annotations

import json

import pytest

from tools._gcastarter_eval.strategic_cpu import (
    STRATEGIC_JUDGE_SCHEMA,
    build_strategic_prompt,
    exploration_schema,
    to_cpu_arm,
    validate_exploration_response,
    load_strategic_dataset,
)


def scenario(*, controls="Use arrow keys to move. Move the mouse to aim and hold the left mouse button to fire."):
    return {"game_name": "Example", "game_rules": "Collect the blue objects to increase score.",
            "controls": controls, "window_start_s": 10, "window_end_s": 40,
            "cpu_configuration": {"arms": [["idle", []]], "arm_persistence_cycles": 4,
                                  "exploration_probability": 0.08},
            "executed_actions": [{"elapsed_s": 12, "action": {"keys": ["ArrowUp"]}}],
            "score_progression": [{"elapsed_s": 30, "score": 4}], "arm_statistics": []}


def test_each_documented_arm_converts_and_executes_as_notebook_explorer_action():
    case = scenario()
    result = validate_exploration_response(json.dumps({
        "arms": [["idle", []], ["keys", ["ArrowUp", "ArrowRight"]],
                 ["click", [0.5, 0.5]], ["fire", [0.5, 0.5]],
                 ["firekey", [0.2, 0.75, "ArrowUp"]]],
        "arm_persistence_cycles": 4, "exploration_probability": 0.08,
    }), case)

    assert result["schema_valid"] and result["cpu_compatible"]
    assert result["cpu_arms"] == [
        ("idle",), ("keys", ("ArrowUp", "ArrowRight")), ("click", (0.5, 0.5)),
        ("fire", (0.5, 0.5)), ("firekey", (0.2, 0.75, "ArrowUp")),
    ]
    assert result["cpu_actions"][0]["action"] == "wait"
    assert result["cpu_actions"][1]["action"] == "gamescaling_chunk"
    assert result["cpu_actions"][2]["action"] == "click"
    assert result["cpu_actions"][3]["steps"][0]["buttons"] == ["left"]
    assert result["cpu_actions"][4]["steps"][0]["keys"] == ["ArrowUp"]


@pytest.mark.parametrize("configuration", [
    {"arms": [["teleport", []]], "arm_persistence_cycles": 4, "exploration_probability": 0.1},
    {"arms": [["keys", ["F12"]]], "arm_persistence_cycles": 4, "exploration_probability": 0.1},
    {"arms": [["keys", []]], "arm_persistence_cycles": 4, "exploration_probability": 0.1},
    {"arms": [["click", [1.1, 0.5]]], "arm_persistence_cycles": 4, "exploration_probability": 0.1},
    {"arms": [["fire", [0.5, 0.5]]], "arm_persistence_cycles": 0, "exploration_probability": 0.1},
    {"arms": [["idle", []]], "arm_persistence_cycles": 4, "exploration_probability": 1.1},
    {"arms": [["idle", ["extra"]]], "arm_persistence_cycles": 4, "exploration_probability": 0.1},
])
def test_invalid_arm_schema_controls_or_parameters_are_rejected(configuration):
    result = validate_exploration_response(json.dumps(configuration), scenario())

    assert not result["schema_valid"]
    assert not result["cpu_compatible"]
    assert result["validation_errors"]


def test_response_requires_valid_json_and_all_configuration_fields():
    assert not validate_exploration_response("not json", scenario())["schema_valid"]
    result = validate_exploration_response(json.dumps({"arms": [["idle", []]]}), scenario())
    assert not result["schema_valid"]


def test_mouse_arms_are_unavailable_for_keyboard_only_game():
    result = validate_exploration_response(json.dumps({
        "arms": [["click", [0.5, 0.5]]], "arm_persistence_cycles": 1,
        "exploration_probability": 0.0,
    }), scenario(controls="Use arrow keys to steer."))

    assert not result["schema_valid"]
    assert not result["cpu_compatible"]


def test_schema_and_prompt_contain_game_evidence_and_supported_arm_contract():
    case = scenario()
    prompt = build_strategic_prompt(case)
    schema = exploration_schema(case)

    assert "Collect the blue objects" in prompt
    assert '"score": 4' in prompt
    assert "firekey" in prompt
    assert schema["properties"]["arm_persistence_cycles"]["minimum"] == 1
    assert STRATEGIC_JUDGE_SCHEMA["properties"]["quality"] == {
        "type": "integer", "minimum": 0, "maximum": 3,
    }


def test_arm_tuple_conversion_rejects_unknown_and_malformed_arms():
    assert to_cpu_arm(["idle", []]) == ("idle",)
    with pytest.raises(ValueError):
        to_cpu_arm(["unknown", []])
    with pytest.raises(ValueError):
        to_cpu_arm(["keys"])


def test_checked_in_dataset_has_eight_real_two_second_samples_and_actions():
    scenarios = load_strategic_dataset("data/gcastarter-strategic-cpu-v1")
    from collections import Counter

    assert Counter(item["game_id"] for item in scenarios) == {
        "asteroid_capitalist": 2, "blarglike": 2, "cavebots": 2, "off_line": 2,
    }
    assert all(len(item["screenshots"]) == 15 for item in scenarios)
    assert all(item["executed_actions"] and item["score_progression"] for item in scenarios)
    assert all(item["cpu_configuration"]["arms"] for item in scenarios)
    assert all(item["cpu_configuration"]["direct_arm_ids_available"] is False for item in scenarios)
    assert all(all(action["controller_id"] and action["confirmed"]
                   for action in item["executed_actions"]) for item in scenarios)
    assert all(all(image["sampling_offset_s"] is not None for image in item["screenshots"])
               for item in scenarios)


def test_strategic_cli_uses_codex_clients_and_writes_debug_bundle(tmp_path, monkeypatch):
    from agents import codex_app_server
    from tools.gcastarter_llm_eval import main

    class FakeCodex:
        def __init__(self, **kwargs):
            self.kwargs = kwargs
            self.started = []
            self.closed = False

        def start_episode(self, *, system_prompt):
            self.started.append(system_prompt)

        def run_structured(self, *, prompt, image_paths, schema):
            assert len(image_paths) == 15
            if schema == STRATEGIC_JUDGE_SCHEMA:
                return ({"parsed": {"quality": 2, "rule_consistency": 2, "gameplay_relevance": 2,
                                     "score_improvement_potential": 2, "evidence_support": 2,
                                     "reason": "Uses the supplied action and score history."},
                         "text": "judge raw"}, 0.4)
            return ({"parsed": {"arms": [["idle", []]], "arm_persistence_cycles": 4,
                                 "exploration_probability": 0.08}, "text": "model raw"}, 0.7)

        def close(self):
            self.closed = True

    instances = []
    def fake_factory(**kwargs):
        client = FakeCodex(**kwargs)
        instances.append(client)
        return client

    monkeypatch.setattr(codex_app_server, "CodexAppServerBackend", fake_factory)
    output = tmp_path / "strategic-out"
    assert main(["--strategic-cpu", "--scenario", "asteroid_capitalist-01",
                 "--output", str(output), "--debug"]) == 0

    row = json.loads((output / "results.jsonl").read_text().strip())
    assert row["status"] == "completed"
    assert row["model"] == "gpt-6-luna"
    assert row["provider"] == "codex_app_server"
    assert row["reasoning_effort"] == "medium"
    assert row["raw_text"] == "model raw"
    assert row["parsed_configuration"]["arms"] == [["idle", []]]
    assert row["vision_judge"]["quality"] == 2
    assert row["inference_latency_s"] == 0.7
    debug_request = json.loads((output / "debug/asteroid_capitalist-01_strategic_request.json").read_text())
    assert "Fly home" in debug_request["user_prompt"]
    assert len(debug_request["screenshots"]) == 15
    assert all((output / asset["path"]).is_file() for asset in debug_request["screenshots"])
    summary = (output / "summary.md").read_text()
    assert "asteroid_capitalist" in summary and "2.00" in summary
    assert instances[0].kwargs == {"model": "gpt-6-luna", "effort": "medium", "timeout_s": 90.0}
