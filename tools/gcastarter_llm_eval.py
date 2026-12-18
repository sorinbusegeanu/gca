"""Run recorded GCA Starter scenarios against OpenAI-compatible LLM endpoints."""

from __future__ import annotations

import argparse
import atexit
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from tools._gcastarter_eval.client import request_completion, response_text
from tools._gcastarter_eval.dataset import load_dataset, select_scenarios
from tools._gcastarter_eval.evaluation import assess_action, summarize_results, validate_response
from tools._gcastarter_eval.judge import assess_with_vision_model
from tools._gcastarter_eval.prompts import build_messages, load_variant, schema_for_scenario


ROOT = Path(__file__).resolve().parents[1]
DATASET_ROOT = ROOT / "data" / "gcastarter-llm-eval"
TOOL_VERSION = "V0.2"


def _csv_or_repeated(values: list[str] | None) -> list[str] | None:
    if not values:
        return None
    return [part.strip() for value in values for part in value.split(",") if part.strip()]


def _safe_slug(value: str) -> str:
    return "".join(char if char.isalnum() or char in "-_" else "_" for char in value)


def _request_snapshot(messages: list[dict[str, Any]], scenario: dict[str, Any]) -> dict[str, Any]:
    return {
        "messages": [
            {"role": message["role"], "content": message["content"] if isinstance(message["content"], str) else [
                item.get("text", {"type": "image_ref"}) for item in message["content"]
            ]}
            for message in messages
        ],
        "image_assets": [pair["screenshot"] for pair in scenario.get("history", [])[-5:]] + [scenario["screenshot"]],
    }


def _write_markdown_summary(summary: dict[str, Any], config: dict[str, Any], path: Path) -> None:
    decision = summary["decision"]

    def percent(value: Any) -> str:
        return "N/A" if value is None else f"{value * 100:.1f}%"

    def p99_ms(value: Any) -> str:
        return "N/A" if value is None else f"{value * 1000:.1f}"

    variants = ["A", "B", "C"]
    lines = [
        "# Offline LLM Evaluation", "",
        "## Configuration",
        f"- Model: {config['model']} (vision judge: {config['judge_model']}, {config['judge_backend']}, {config['judge_effort']})",
        f"- Dataset: {config['dataset_id']} ({len(config['scenario_ids'])} selected scenarios)",
        f"- Prompt variants: {', '.join(config['variants'])}", "",
        "## Results", "",
        "| Metric | A | B | C |",
        "|---|---:|---:|---:|",
    ]
    metrics = [
        ("Valid responses (%)", "valid_response_rate", percent),
        ("Appropriate actions (%)", "intention_aligned_rate", percent),
        ("Ineffective repetitions (%)", "repeat_ineffective_rate", percent),
        ("P99 latency (ms)", "latency_p99_s", p99_ms),
    ]
    for label, key, formatter in metrics:
        lines.append("| " + " | ".join([label, *(formatter(summary["overall"].get(v, {}).get(key)) for v in variants)]) + " |")

    baseline = summary["overall"].get("A")
    winner = summary["overall"].get(decision["winner"], {}) if decision["winner"] else {}
    improvements: list[str] = []
    if baseline and winner and decision["winner"] != "A":
        before_vision, after_vision = baseline.get("vision_quality_mean"), winner.get("vision_quality_mean")
        if before_vision is not None and after_vision is not None and after_vision > before_vision:
            improvements.append(f"vision quality: {before_vision:.2f}/5 → {after_vision:.2f}/5")
        for label, key, lower_is_better in (
            ("appropriate actions", "intention_aligned_rate", False),
            ("ineffective repetitions", "repeat_ineffective_rate", True),
            ("P99 latency", "latency_p99_s", True),
        ):
            before, after = baseline.get(key), winner.get(key)
            if before is not None and after is not None and ((after < before) if lower_is_better else (after > before)):
                unit = "ms" if key == "latency_p99_s" else "%"
                before_value = before * 1000 if unit == "ms" else before * 100
                after_value = after * 1000 if unit == "ms" else after * 100
                improvements.append(f"{label}: {before_value:.1f}{unit} → {after_value:.1f}{unit}")
    if not improvements:
        improvements.append("No measured improvement over A on the displayed metrics.")

    failures = []
    for variant in config["variants"]:
        row = summary["overall"].get(variant, {})
        if row.get("failed_response_count", 0):
            failures.append(f"{variant}: {row['failed_response_count']} gameplay inference requests failed.")
        valid_rate = row.get("valid_response_rate")
        if valid_rate is not None and valid_rate < 1.0:
            failures.append(f"{variant}: {100 - valid_rate * 100:.1f}% of responses failed schema/control validation.")
        if row.get("vision_judge_failure_count", 0):
            failures.append(f"{variant}: {row['vision_judge_failure_count']} vision-judge requests failed.")
    judge_quality_available = any(row.get("vision_quality_mean") is not None for row in summary["overall"].values())
    judge_failed = any(row.get("vision_judge_failure_count", 0) for row in summary["overall"].values())
    if not judge_quality_available and not judge_failed:
        failures.append("Vision judge not run; spatial targeting and action-sequence quality are unscored.")
    if not failures:
        failures.append("No schema/control failures recorded.")

    next_experiment = decision["recommendation"]
    if decision["winner"] is None:
        best_variant = "None (no variant passed schema/control validation)"
    elif winner.get("vision_quality_mean") is not None:
        best_variant = f"{decision['winner']} (vision quality {winner['vision_quality_mean']:.2f}/5)"
    else:
        best_variant = f"{decision['winner']} (appropriate actions {percent(winner.get('intention_aligned_rate'))})"
    lines += [
        "", "## Findings", f"- Main improvements: {'; '.join(improvements)}",
        f"- Main failures: {'; '.join(failures)}", "",
        "## Conclusion", f"- Best variant: {best_variant}",
        f"- Next experiment: {next_experiment}", "",
        "Valid means schema and supported controls both pass. P99 uses successful inference calls only.",
        "Detailed per-scenario results and raw responses: `results.jsonl` and `responses/`.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DATASET_ROOT)
    parser.add_argument("--endpoint", default=os.getenv("GCA_LLM_EVAL_ENDPOINT", "http://127.0.0.1:8000/v1"))
    parser.add_argument("--model", default=os.getenv("GCA_LLM_EVAL_MODEL", "Qwen/Qwen3.5-0.8B"))
    parser.add_argument("--variants", nargs="+", choices=["A", "B", "C"], default=["A", "B", "C"])
    parser.add_argument("--prompt-template", type=Path, help="Text file replacing the selected variant's system prompt template")
    parser.add_argument("--schema", type=Path, help="JSON Schema file replacing the selected variant's base schema")
    parser.add_argument("--response-format", choices=["json_schema", "json_object"], default="json_schema")
    parser.add_argument("--reasoning", choices=["on", "off"])
    parser.add_argument("--temperature", type=float)
    parser.add_argument("--max-tokens", type=int)
    parser.add_argument("--game", action="append", help="Game ID; repeat or comma-separate")
    parser.add_argument("--scenario", action="append", help="Scenario ID; repeat or comma-separate")
    parser.add_argument("--repetitions", type=int, default=1)
    parser.add_argument("--timeout-s", type=float, default=90.0)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--judge-backend", choices=["codex_app_server", "openai_compatible"], default="codex_app_server")
    parser.add_argument("--judge-model", default="gpt-6-luna", help="Vision judge model (default: GPT-6-Luna)")
    parser.add_argument("--judge-effort", default="medium", help="Codex judge reasoning effort (default: medium)")
    parser.add_argument("--judge-endpoint", help="OpenAI-compatible judge endpoint; only used with --judge-backend openai_compatible")
    parser.add_argument("--judge-prompt", type=Path, help="JSON file containing system_prompt for the vision judge")
    parser.add_argument("--list-scenarios", action="store_true", help="List dataset IDs without calling an endpoint")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.repetitions < 1:
        raise SystemExit("--repetitions must be at least 1")
    if args.max_tokens is not None and args.max_tokens < 1:
        raise SystemExit("--max-tokens must be positive")
    scenarios = load_dataset(args.dataset)
    scenarios = select_scenarios(scenarios, games=_csv_or_repeated(args.game), scenario_ids=_csv_or_repeated(args.scenario))
    if not scenarios:
        raise SystemExit("No scenarios matched the selected filters")
    if args.list_scenarios:
        for scenario in scenarios:
            print(f"{scenario['id']}\t{scenario['game_name']}\t{scenario['category']}\t{scenario['expected_intention']}")
        return 0

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = args.output or ROOT / "data" / "experiments" / "GCA-Starter" / "offline-eval" / TOOL_VERSION / timestamp
    out.mkdir(parents=True, exist_ok=True)
    dataset_meta = json.loads((args.dataset / "scenarios.json").read_text(encoding="utf-8"))
    run_config = {
        "tool_version": TOOL_VERSION,
        "dataset_id": dataset_meta.get("dataset_id"),
        "scenario_ids": [scenario["id"] for scenario in scenarios],
        "variants": args.variants,
        "model": args.model,
        "endpoint": args.endpoint,
        "response_format": args.response_format,
        "reasoning_override": args.reasoning,
        "temperature_override": args.temperature,
        "max_tokens_override": args.max_tokens,
        "repetitions": args.repetitions,
        "judge_backend": args.judge_backend,
        "judge_model": args.judge_model,
        "judge_effort": args.judge_effort,
        "judge_endpoint": (args.judge_endpoint or args.endpoint) if args.judge_backend == "openai_compatible" else None,
        "prompt_template_override": str(args.prompt_template) if args.prompt_template else None,
        "schema_override": str(args.schema) if args.schema else None,
    }
    (out / "run_config.json").write_text(json.dumps(run_config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    judge_cfg = json.loads(args.judge_prompt.read_text(encoding="utf-8")) if args.judge_prompt else json.loads(
        (Path(__file__).resolve().parent / "_gcastarter_eval/configs/vision_judge.json").read_text(encoding="utf-8")
    )
    judge_client = None
    if args.judge_backend == "codex_app_server":
        from agents.codex_app_server import CodexAppServerBackend

        judge_client = CodexAppServerBackend(model=args.judge_model, effort=args.judge_effort, timeout_s=args.timeout_s)
        atexit.register(judge_client.close)
    rows: list[dict[str, Any]] = []
    request_path = out / "requests.jsonl"
    response_dir = out / "responses"
    response_dir.mkdir(exist_ok=True)
    with request_path.open("w", encoding="utf-8") as request_stream:
        for scenario in scenarios:
            for variant_name in args.variants:
                variant = load_variant(variant_name)
                if args.prompt_template:
                    variant["prompt_template"] = args.prompt_template.read_text(encoding="utf-8")
                if args.schema:
                    variant["schema"] = json.loads(args.schema.read_text(encoding="utf-8"))
                if args.reasoning:
                    variant["reasoning"] = args.reasoning
                if args.temperature is not None:
                    variant["temperature"] = args.temperature
                if args.max_tokens is not None:
                    variant["max_tokens"] = args.max_tokens
                messages = build_messages(scenario, variant, args.dataset)
                schema = variant["schema"] if args.schema else schema_for_scenario(variant, scenario)
                request_stream.write(json.dumps({
                    "scenario_id": scenario["id"], "variant": variant_name,
                    "model": args.model, "endpoint": args.endpoint,
                    "temperature": variant["temperature"], "max_tokens": variant["max_tokens"],
                    "reasoning": variant["reasoning"], "prompt_snapshot": _request_snapshot(messages, scenario),
                    "response_schema": schema,
                }, ensure_ascii=False) + "\n")
                request_stream.flush()
                for repetition in range(1, args.repetitions + 1):
                    row: dict[str, Any] = {
                        "scenario_id": scenario["id"], "game_id": scenario["game_id"],
                        "variant": variant_name, "repetition": repetition,
                        "model": args.model, "expected_intention": scenario["expected_intention"],
                    }
                    raw_response: dict[str, Any] | None = None
                    raw_text = ""
                    try:
                        raw_response, latency = request_completion(
                            endpoint=args.endpoint, model=args.model, messages=messages, schema=schema,
                            temperature=float(variant["temperature"]), max_tokens=int(variant["max_tokens"]),
                            reasoning=str(variant["reasoning"]), timeout_s=args.timeout_s,
                            response_format=args.response_format,
                        )
                        raw_text = response_text(raw_response)
                        checks = validate_response(raw_text, variant, scenario["allowed_keys"], mouse_enabled=scenario["mouse_enabled"], schema=schema)
                        action_checks = assess_action(checks["parsed_action"], variant, scenario)
                        row.update({
                            "status": "completed", "latency_s": latency,
                            **checks, **action_checks, "raw_text": raw_text,
                            "raw_response": raw_response,
                        })
                        try:
                            judge_response, judge_latency, judge_raw_response = assess_with_vision_model(
                                scenario, checks["parsed_action"], args.dataset,
                                endpoint=args.judge_endpoint or args.endpoint,
                                model=args.judge_model, system_prompt=judge_cfg["system_prompt"],
                                timeout_s=args.timeout_s, backend=args.judge_backend,
                                effort=args.judge_effort, client=judge_client,
                            )
                            row["vision_assessment"] = judge_response
                            row["vision_assessment_latency_s"] = judge_latency
                            row["vision_assessment_raw_response"] = judge_raw_response
                        except Exception as exc:  # retain the gameplay response even if independent judging fails
                            row["vision_assessment_error"] = f"{type(exc).__name__}: {exc}"
                    except Exception as exc:
                        row.update({
                            "status": "failed", "latency_s": None, "schema_valid": False,
                            "control_valid": False, "intention_aligned": False,
                            "repeats_ineffective_action": False,
                            "error": f"{type(exc).__name__}: {exc}", "raw_text": raw_text,
                            "raw_response": raw_response,
                        })
                    response_file = response_dir / f"{_safe_slug(scenario['id'])}_{variant_name}_r{repetition:02d}.json"
                    response_file.write_text(json.dumps(row, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    row["response_artifact"] = response_file.relative_to(out).as_posix()
                    rows.append(row)

    with (out / "results.jsonl").open("w", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")
    summary = summarize_results(rows)
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    _write_markdown_summary(summary, run_config, out / "summary.md")
    if judge_client is not None:
        judge_client.close()
    print(f"gcastarter_llm_eval={TOOL_VERSION} results={out}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("interrupted", file=sys.stderr)
        raise SystemExit(130)

