from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import pytest

from tools._gcastarter_eval.dataset import load_dataset, select_scenarios
from tools._gcastarter_eval.evaluation import validate_response, summarize_results
from tools._gcastarter_eval.prompts import build_messages, load_variant
from tools._gcastarter_eval.prompts import schema_for_scenario
from tools._gcastarter_eval.evaluation import assess_action
from tools._gcastarter_eval.client import request_completion
from tools.gcastarter_llm_eval import main as run_eval
from tools.gcastarter_llm_eval import build_parser
from tools._gcastarter_eval.judge import assess_with_vision_model


DATASET = Path("data/gcastarter-llm-eval-v2")


def test_reusable_dataset_has_forty_visually_reviewed_scenarios_and_real_images():
    scenarios = load_dataset(DATASET)

    assert len(scenarios) == 40
    assert json.loads((DATASET / "scenarios.json").read_text())["dataset_id"] == "gcastarter-prompt-eval-40-v2"
    assert {s["game_id"] for s in scenarios} == {
        "asteroid_capitalist", "blarglike", "cavebots", "off_line"
    }
    assert all(s["visual_review"]["reviewed"] for s in scenarios)
    assert Counter(s["game_id"] for s in scenarios) == {
        "asteroid_capitalist": 10, "blarglike": 10, "cavebots": 10, "off_line": 10,
    }
    assert all((DATASET / s["screenshot"]).is_file() for s in scenarios)
    assert all(len(s["history"] or []) <= 5 for s in scenarios)
    assert all(s["provenance"]["abti_run"] and s["provenance"]["observation_id"] for s in scenarios)
    assert {s["provenance"]["starter_version"] for s in scenarios} == {"V1.4.6", "V1.4.7", "V1.4.8", "V1.2.3"}
    assert all(s["history"] or s["provenance"]["observation_id"].endswith(":4") for s in scenarios)
    assert all(s["provenance"]["executed_action"]["executed_ok"] for s in scenarios)
    assert all("expected_visible_score" in s and "expected_score_label" in s for s in scenarios)
    assert all(pair["confirmed_by"] == "steps.jsonl ok=true" for s in scenarios for pair in s["history"])
    by_id = {s["id"]: s for s in scenarios}
    for scenario_id in [f"asteroid_capitalist-{i:02d}" for i in range(1, 6)] + ["asteroid_capitalist-09"]:
        x1, y1, x2, y2 = by_id[scenario_id]["acceptable_actions"]["target_region_px"]
        assert x1 <= 800 <= x2 and y1 <= 625 <= y2
    x1, y1, x2, y2 = by_id["cavebots-10"]["acceptable_actions"]["target_region_px"]
    assert x1 <= 800 <= x2 and y1 <= 595 <= y2


def test_dataset_filter_accepts_game_and_scenario_ids():
    scenarios = load_dataset(DATASET)

    chosen = select_scenarios(scenarios, games=["off_line"], scenario_ids=["off_line-01"])

    assert [s["id"] for s in chosen] == ["off_line-01"]


def test_variant_b_schema_requires_six_independent_steps_and_single_scroll():
    variant = load_variant("B")
    valid = {
        "steps": [{"keys": [], "mouse_buttons": []} for _ in range(6)],
        "mouse_dx": 0,
        "mouse_dy": 0,
        "scroll": 2,
    }
    result = validate_response(json.dumps(valid), variant, ["ArrowLeft", "ArrowRight"], mouse_enabled=True)

    assert result["schema_valid"] is True
    assert result["control_valid"] is True
    assert len(result["parsed_action"]["steps"]) == 6
    assert result["parsed_action"]["scroll"] == 2
    assert all("scroll" not in step for step in result["parsed_action"]["steps"])


def test_variant_profiles_keep_single_action_and_reasoning_switch_separate():
    variant_a = load_variant("A")
    variant_b = load_variant("B")
    variant_c = load_variant("C")
    variant_d = load_variant("D")
    variant_e = load_variant("E")

    assert '"keys": [], "mouse_dx": 0' in variant_a["prompt_template"]
    assert variant_a["schema"]["required"] == ["keys", "mouse_dx", "mouse_dy", "mouse_buttons", "scroll"]
    assert variant_b["reasoning"] == "off"
    assert variant_c["reasoning"] == "on"
    assert variant_b["schema"]["properties"]["steps"]["maxItems"] == 6
    assert variant_d["reasoning"] == variant_e["reasoning"] == "off"
    assert variant_d["schema"] == variant_e["schema"] == variant_b["schema"]
    assert variant_d["max_tokens"] == variant_e["max_tokens"] == variant_b["max_tokens"]
    assert len(variant_d["prompt_template"]) < len(variant_b["prompt_template"])
    assert "Determine what changed following previous actions" in variant_e["prompt_template"]
    assert "Calculate the relative displacement" in variant_e["prompt_template"]


def test_keyboard_only_scenario_schema_forbids_mouse_actions():
    variant = load_variant("B")
    scenario = {"allowed_keys": ["Space"], "mouse_enabled": False}

    schema = schema_for_scenario(variant, scenario)

    assert schema["properties"]["mouse_dx"] == {"const": 0}
    assert schema["properties"]["scroll"] == {"const": 0}
    assert schema["properties"]["steps"]["items"]["properties"]["mouse_buttons"]["maxItems"] == 0


def test_response_validation_reports_invalid_structure_and_unsupported_keys():
    variant = load_variant("A")

    bad_json = validate_response("not json", variant, ["Space"], mouse_enabled=False)
    unsupported = validate_response(
        json.dumps({"keys": ["F12"], "mouse_dx": 0, "mouse_dy": 0, "mouse_buttons": [], "scroll": 0}),
        variant,
        ["Space"],
        mouse_enabled=False,
    )

    assert bad_json["schema_valid"] is False
    assert unsupported["schema_valid"] is False
    assert unsupported["control_valid"] is False


def test_repetition_check_flags_actions_matching_human_marked_ineffective_history():
    variant = load_variant("A")
    scenario = {
        "acceptable_actions": {"mouse_buttons_any_of": ["left"]},
        "ineffective_action_examples": [{"keys": [], "mouse_buttons": ["left"], "note": "did not start"}],
    }

    assessed = assess_action(
        {"keys": [], "mouse_dx": 0, "mouse_dy": 0, "mouse_buttons": ["left"], "scroll": 0},
        variant,
        scenario,
    )

    assert assessed["intention_aligned"] is True
    assert assessed["repeats_ineffective_action"] is True


def test_summary_keeps_vision_scores_missing_when_no_judge_was_configured():
    summary = summarize_results([{
        "variant": "C", "game_id": "off_line", "scenario_id": "off_line-02",
        "schema_valid": True, "control_valid": True, "intention_aligned": True,
        "repeats_ineffective_action": False, "latency_s": 0.42,
    }])

    assert summary["overall"]["C"]["spatial_accuracy_mean"] is None
    assert summary["decision"]["winner"] == "C"
    assert "vision judge" in summary["decision"]["recommendation"]
    assert summary["overall"]["C"]["press_hold_release_mean"] is None
    assert summary["overall"]["C"]["latency_mean_s"] == 0.42


def test_endpoint_client_sends_schema_reasoning_and_sampling_configuration(monkeypatch):
    captured = {}

    class FakeResponse:
        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def read(self):
            return b'{"choices":[]}'

    def fake_urlopen(request, timeout):
        captured["url"] = request.full_url
        captured["payload"] = json.loads(request.data)
        captured["timeout"] = timeout
        return FakeResponse()

    monkeypatch.setattr("urllib.request.urlopen", fake_urlopen)
    schema = {"type": "object", "properties": {"keys": {"type": "array"}}}
    request_completion(
        endpoint="http://llm.local/v1", model="test-model", messages=[], schema=schema,
        temperature=0.25, max_tokens=321, reasoning="on", timeout_s=9,
    )

    assert captured["url"] == "http://llm.local/v1/chat/completions"
    assert captured["payload"]["model"] == "test-model"
    assert captured["payload"]["temperature"] == 0.25
    assert captured["payload"]["max_tokens"] == 321
    assert captured["payload"]["chat_template_kwargs"]["enable_thinking"] is True
    assert captured["payload"]["response_format"]["json_schema"]["schema"] == schema


def test_codex_luna_medium_app_server_is_default_judge():
    args = build_parser().parse_args([])

    assert args.variants == ["A", "B", "C", "D", "E"]
    assert args.judge_backend == "codex_app_server"
    assert args.judge_model == "gpt-6-luna"
    assert args.judge_effort == "medium"
    assert args.stage == "llm"


def test_cli_exposes_independent_gameplay_score_and_combined_stages():
    parser = build_parser()
    assert parser.parse_args(["--llm"]).stage == "llm"
    assert parser.parse_args(["--agent57"]).stage == "agent57"
    assert parser.parse_args(["--all"]).stage == "all"
    with pytest.raises(SystemExit):
        parser.parse_args(["--llm", "--agent57"])


def test_score_reader_configs_are_independently_editable_and_use_structured_schema():
    from tools._gcastarter_eval.score_reader import load_score_variant

    variants = [load_score_variant(name) for name in "ABC"]
    assert all(item["schema_file"] == "schema_agent57.json" for item in variants)
    assert all(item["schema"]["properties"]["score"]["type"] == ["number", "null"] for item in variants)
    assert len({item["system_prompt"] for item in variants}) == 3


def test_requested_f_g_and_score_d_e_profiles_preserve_baseline_inference_settings():
    from tools._gcastarter_eval.score_reader import load_score_variant

    d, f, g = [load_variant(name) for name in ("D", "F", "G")]
    score_b, score_d, score_e = [load_score_variant(name) for name in ("B", "D", "E")]
    for candidate in (f, g):
        assert candidate["schema_file"] == d["schema_file"]
        assert (candidate["reasoning"], candidate["temperature"], candidate["max_tokens"]) == (
            d["reasoning"], d["temperature"], d["max_tokens"])
        assert candidate["schema"] == d["schema"]
    for candidate in (score_d, score_e):
        assert candidate["schema_file"] == score_b["schema_file"]
        assert (candidate["reasoning"], candidate["temperature"], candidate["max_tokens"]) == (
            score_b["reasoning"], score_b["temperature"], score_b["max_tokens"])
        assert candidate["schema"] == score_b["schema"]
    assert "Identify the player, cursor, relevant targets and obstacles" in f["prompt_template"]
    assert "Determine the most useful action for the next 200 milliseconds" in g["prompt_template"]
    assert "Identify the scoring objective from the game rules" in score_d["user_prompt_template"]
    assert "current score rather than the historical best score" in score_e["user_prompt_template"]


def test_cli_accepts_recommended_gameplay_and_agent57_variant_sets():
    args = build_parser().parse_args([
        "--all", "--variants", "D", "F", "G", "--agent57-variants", "B", "D", "E",
    ])
    assert args.variants == ["D", "F", "G"]
    assert args.agent57_variants == ["B", "D", "E"]


def test_agent57_cli_runs_score_stage_and_writes_deterministic_metrics(tmp_path, monkeypatch):
    from tools._gcastarter_eval.score_reader import build_score_messages, load_score_variant

    calls = []
    def fake_request(**kwargs):
        calls.append(kwargs)
        return ({"choices": [{"message": {"content": '{"score":0,"confidence":1,"visible_text":"Score: 0"}'}}]}, 0.125)
    monkeypatch.setattr("tools.gcastarter_llm_eval.request_completion", fake_request)
    out = tmp_path / "score-run"
    assert run_eval(["--agent57", "--scenario", "off_line-01", "--output", str(out)]) == 0

    rows = [json.loads(line) for line in (out / "results.jsonl").read_text().splitlines()]
    assert len(rows) == 3 and {row["stage"] for row in rows} == {"agent57"}
    assert all(row["score_correct"] and row["schema_valid"] for row in rows)
    assert len(calls) == 3
    prompt = calls[0]["messages"]
    assert "Game: Off Line" in prompt[1]["content"][0]["text"]
    assert "Stay on the green line" in prompt[1]["content"][0]["text"]
    assert prompt[1]["content"][1]["type"] == "image_url"
    summary = (out / "summary.md").read_text()
    assert "## Agent57 score reading" in summary
    assert "Correct scores (%)" in summary
    assert "Best Agent57 score-reading configuration: **A**" in summary
    assert "## Gameplay LLM" not in summary


def test_all_stage_runs_gameplay_before_agent57_and_records_both_summaries(tmp_path, monkeypatch):
    order = []
    action = {"keys": ["Space"], "mouse_dx": 0, "mouse_dy": 0, "mouse_buttons": [], "scroll": 0}
    def fake_request(**kwargs):
        schema = kwargs["schema"]
        if "steps" in schema.get("properties", {}) or "keys" in schema.get("properties", {}):
            order.append("llm")
            body = json.dumps(action)
        else:
            order.append("agent57")
            body = '{"score":0,"confidence":1,"visible_text":"Score: 0"}'
        return ({"choices": [{"message": {"content": body}}]}, 0.1)
    monkeypatch.setattr("tools.gcastarter_llm_eval.request_completion", fake_request)
    monkeypatch.setattr(
        "tools.gcastarter_llm_eval.assess_with_vision_model",
        lambda *_args, **_kwargs: ({"intention_alignment": 4, "spatial_accuracy": 4,
                                    "press_hold_release": 4, "recovery": 4}, .2, {}),
    )
    out = tmp_path / "all-run"
    assert run_eval(["--all", "--scenario", "off_line-01", "--variants", "A",
                     "--agent57-variants", "A", "--output", str(out)]) == 0
    assert order == ["llm", "agent57"]
    summary = json.loads((out / "summary.json").read_text())
    assert summary["gameplay"]["decision"]["winner"] == "A"
    assert summary["agent57"]["decision"]["winner"] == "A"
    markdown = (out / "summary.md").read_text()
    assert "## Gameplay LLM" in markdown and "## Agent57 score reading" in markdown


def test_score_response_validation_distinguishes_exact_scores_and_abstentions():
    from tools._gcastarter_eval.score_evaluation import assess_score_response

    scenario = {"expected_visible_score": 7, "expected_score_label": "Score"}
    valid = assess_score_response('{"score":7,"confidence":0.9,"visible_text":"Score: 7"}', scenario)
    wrong = assess_score_response('{"score":1,"confidence":0.9,"visible_text":"Score: 1"}', scenario)
    missing_label = assess_score_response('{"score":7,"confidence":0.9,"visible_text":"7"}', scenario)
    assert valid["schema_valid"] is True and valid["score_correct"] is True
    assert wrong["schema_valid"] is True and wrong["score_correct"] is False
    assert missing_label["score_value_correct"] is True and missing_label["score_correct"] is False

    unavailable = {"expected_visible_score": None, "expected_score_label": None}
    abstained = assess_score_response('{"score":null,"confidence":0.8,"visible_text":""}', unavailable)
    guessed = assess_score_response('{"score":0,"confidence":0.8,"visible_text":"Score: 0"}', unavailable)
    assert abstained["schema_valid"] is True and abstained["correct_abstention"] is True
    assert guessed["correct_abstention"] is False


def test_score_summary_has_independent_best_variant_and_abstention_rate():
    from tools._gcastarter_eval.score_evaluation import summarize_score_results

    summary = summarize_score_results([
        {"variant": "A", "status": "completed", "schema_valid": True, "score_correct": True,
         "correct_abstention": None, "latency_s": .1},
        {"variant": "A", "status": "completed", "schema_valid": True, "score_correct": None,
         "correct_abstention": True, "latency_s": .2},
        {"variant": "B", "status": "completed", "schema_valid": True, "score_correct": False,
         "correct_abstention": None, "latency_s": .05},
    ])
    assert summary["overall"]["A"]["score_correct_rate"] == 1
    assert summary["overall"]["A"]["correct_abstention_rate"] == 1
    assert summary["decision"]["winner"] == "A"


def test_vision_judge_uses_codex_app_server_with_local_screenshots(tmp_path):
    image_dir = tmp_path / "images"
    image_dir.mkdir()
    (image_dir / "prior.jpg").write_bytes(b"prior")
    (image_dir / "current.jpg").write_bytes(b"current")
    scenario = {
        "game_name": "Test Game", "game_rules": "Move to the goal.", "controls": "ArrowRight",
        "history": [{"screenshot": "images/prior.jpg", "action": {"keys": ["ArrowRight"]}, "elapsed_s": 1.0}],
        "screenshot": "images/current.jpg", "expected_intention": "Move toward the goal.",
        "acceptable_actions": {"keys_any_of": [["ArrowRight"]]},
    }

    class FakeCodexJudge:
        effort = None
        system_prompt = None
        request = None

        def start_episode(self, *, system_prompt):
            self.system_prompt = system_prompt

        def run_structured(self, *, prompt, image_paths, schema):
            self.effort = "medium"
            self.request = (prompt, image_paths, schema)
            return {"parsed": {
                "intention_alignment": 5, "spatial_accuracy": 4,
                "press_hold_release": 4, "recovery": 4, "reason": "supported",
            }, "text": '{"intention_alignment":5}'}, 0.23

    client = FakeCodexJudge()
    result, latency, raw = assess_with_vision_model(
        scenario, {"keys": ["ArrowRight"]}, tmp_path, endpoint="unused", model="gpt-6-luna",
        system_prompt="judge instructions", timeout_s=10, backend="codex_app_server", effort="medium", client=client,
    )

    assert result["intention_alignment"] == 5
    assert latency == 0.23
    assert raw["text"] == '{"intention_alignment":5}'
    assert client.system_prompt == "judge instructions"
    prompt, images, schema = client.request
    assert "[Screenshot 1 attached]" in prompt
    assert "[Screenshot 2 attached]" in prompt
    assert [Path(path).name for path in images] == ["prior.jpg", "current.jpg"]
    assert schema["required"] == ["intention_alignment", "spatial_accuracy", "press_hold_release", "recovery", "reason"]


def test_codex_app_server_runs_a_structured_vision_turn(tmp_path):
    from agents.codex_app_server import CodexAppServerBackend

    backend = CodexAppServerBackend(model="gpt-6-luna", effort="medium", timeout_s=2)
    backend._thread_id = "thread-1"
    image = tmp_path / "screen.jpg"
    image.write_bytes(b"screen")
    captured = {}

    def fake_rpc(method, params, timeout_s=None):
        captured["method"] = method
        captured["params"] = params
        return {"turn": {"id": "turn-1"}}

    backend._rpc = fake_rpc
    backend._backlog = [
        {"method": "item/completed", "params": {"threadId": "thread-1", "turnId": "turn-1", "item": {
            "type": "agentMessage", "text": '{"score":4}',
        }}},
        {"method": "turn/completed", "params": {"threadId": "thread-1", "turn": {
            "id": "turn-1", "status": "completed",
        }}},
    ]
    try:
        response, latency = backend.run_structured(
            prompt="Assess this screen", image_paths=[image],
            schema={"type": "object", "properties": {"score": {"type": "integer"}}, "required": ["score"]},
        )
    finally:
        backend.close()

    assert captured["method"] == "turn/start"
    assert captured["params"]["input"][1]["type"] == "localImage"
    assert captured["params"]["input"][1]["path"] == str(image.resolve())
    assert captured["params"]["effort"] == "medium"
    assert response["parsed"] == {"score": 4}
    assert latency >= 0


def test_cli_saves_raw_response_parsed_action_vision_result_and_comparison(tmp_path, monkeypatch):
    raw = {"id": "response-1", "choices": [{"message": {"content": json.dumps({
        "keys": ["Space"], "mouse_dx": 0, "mouse_dy": 0, "mouse_buttons": [], "scroll": 0,
    })}}]}
    monkeypatch.setattr("tools.gcastarter_llm_eval.request_completion", lambda **_kwargs: (raw, 0.31))
    judge_raw = {"id": "judge-1", "choices": []}
    monkeypatch.setattr(
        "tools.gcastarter_llm_eval.assess_with_vision_model",
        lambda *_args, **_kwargs: ({"intention_alignment": 5, "spatial_accuracy": 4, "press_hold_release": 3, "recovery": 4, "reason": "looks good"}, 0.2, judge_raw),
    )
    output = tmp_path / "run"

    result = run_eval([
        "--scenario", "off_line-01", "--variants", "A", "--repetitions", "2",
        "--output", str(output), "--judge-model", "vision-model", "--judge-endpoint", "http://vision.local/v1",
    ])

    assert result == 0
    rows = [json.loads(line) for line in (output / "results.jsonl").read_text().splitlines()]
    assert len(rows) == 2
    assert rows[0]["raw_response"] == raw
    assert rows[0]["parsed_action"]["keys"] == ["Space"]
    assert rows[0]["vision_assessment_raw_response"] == judge_raw
    assert rows[0]["latency_s"] == 0.31
    assert (output / "summary.json").is_file()
    summary_md = (output / "summary.md").read_text()
    assert "Best gameplay configuration: **A**" in summary_md
    assert "## Configuration" in summary_md
    assert "| Valid responses (%) |" in summary_md
    assert "| P99 latency (ms) |" in summary_md
    assert "## Conclusion" in summary_md
    assert len(summary_md.splitlines()) < 35
    run_config = json.loads((output / "run_config.json").read_text())
    assert run_config["model"] == "Qwen/Qwen3.5-0.8B"
    assert run_config["scenario_ids"] == ["off_line-01"]
    assert run_config["judge_backend"] == "codex_app_server"
    assert run_config["judge_model"] == "vision-model"
    assert run_config["judge_effort"] == "medium"


def test_prompt_builder_includes_recent_action_pairs_before_current_screen(tmp_path):
    variant = load_variant("A")
    root = tmp_path / "dataset"
    (root / "images").mkdir(parents=True)
    (root / "images/previous.jpg").write_bytes(b"previous")
    (root / "images/current.jpg").write_bytes(b"current")
    scenario = {
        "game_name": "Test",
        "game_rules": "Move right.",
        "controls": "ArrowRight",
        "screenshot": "images/current.jpg",
        "history": [{
            "screenshot": "images/previous.jpg",
            "action": {"keys": ["ArrowRight"]},
            "elapsed_s": 2.0,
        }],
    }

    messages = build_messages(scenario, variant, root)
    content = messages[-1]["content"]

    text_content = "\n".join(item.get("text", "") for item in content if item["type"] == "text")
    assert text_content.index("Previous screenshot/action pairs") < text_content.index("current game screen")
    assert [item["image_url"]["url"] for item in content if item["type"] == "image_url"] == [
        "data:image/jpeg;base64," + __import__("base64").b64encode(
            (root / p).read_bytes()
        ).decode()
        for p in ("images/previous.jpg", "images/current.jpg")
    ]


def test_comparison_summary_aggregates_overall_per_game_and_per_scenario():
    rows = [
        {"variant": "A", "game_id": "cavebots", "scenario_id": "cavebots-01", "schema_valid": True, "control_valid": True, "latency_s": 0.4},
        {"variant": "B", "game_id": "cavebots", "scenario_id": "cavebots-01", "schema_valid": False, "control_valid": False, "latency_s": 0.8},
    ]

    summary = summarize_results(rows)

    assert summary["overall"]["A"]["schema_valid_rate"] == 1.0
    assert summary["overall"]["B"]["schema_valid_rate"] == 0.0
    assert "cavebots" in summary["per_game"]
    assert "cavebots-01" in summary["per_scenario"]


def test_winner_requires_schema_and_control_validity_and_uses_vision_quality():
    rows = [
        {
            "variant": variant, "game_id": "cavebots", "scenario_id": f"cavebots-{index}",
            "schema_valid": True, "control_valid": variant != "B", "intention_aligned": True,
            "repeats_ineffective_action": False, "latency_s": 0.5,
            "vision_assessment": {
                "intention_alignment": score, "spatial_accuracy": score,
                "press_hold_release": score, "recovery": score,
            },
        }
        for index, (variant, score) in enumerate([("A", 3), ("B", 5), ("C", 4)], start=1)
    ]

    summary = summarize_results(rows)

    assert summary["decision"]["winner"] == "B"
    assert "vision-judge quality" in summary["decision"]["basis"]
    assert "validity remains a separate" in summary["decision"]["basis"]

