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
from tools._gcastarter_eval.score_evaluation import assess_score_response, summarize_score_results
from tools._gcastarter_eval.score_reader import build_score_messages, load_score_variant, score_schema
from tools._gcastarter_eval.strategic_cpu import (
    STRATEGIC_EFFORT, STRATEGIC_JUDGE_SCHEMA, STRATEGIC_MODEL, STRATEGIC_PROVIDER,
    STRATEGIC_SYSTEM_PROMPT, build_judge_prompt, build_strategic_prompt,
    copy_debug_request, cpu_arm_to_json, exploration_schema, load_strategic_dataset,
    validate_exploration_response,
)


ROOT = Path(__file__).resolve().parents[1]
DATASET_ROOT = ROOT / "data" / "gcastarter-llm-eval-v2"
TOOL_VERSION = "V0.6.0"
STRATEGIC_DATASET_ROOT = ROOT / "data" / "gcastarter-strategic-cpu-v1"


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

    def p95_ms(value: Any) -> str:
        return "N/A" if value is None else f"{value * 1000:.1f}"

    variants = config["variants"]
    lines = [
        "# Offline LLM Evaluation", "",
        "## Configuration",
        f"- Model: {config['model']} (vision judge: {config['judge_model']}, {config['judge_backend']}, {config['judge_effort']})",
        f"- Dataset: {config['dataset_id']} ({len(config['scenario_ids'])} selected scenarios)",
        f"- Prompt variants: {', '.join(config['variants'])}", "",
        "## Results", "",
        "| Metric | " + " | ".join(variants) + " |",
        "|---|" + "---:|" * len(variants),
    ]
    metrics = [
        ("Valid responses (%)", "valid_response_rate", percent),
        ("Appropriate actions (%)", "intention_aligned_rate", percent),
        ("Ineffective repetitions (%)", "repeat_ineffective_rate", percent),
        ("Vision quality (/5)", "vision_quality_mean", lambda value: "N/A" if value is None else f"{value:.2f}"),
        ("P95 latency (ms)", "latency_p95_s", p95_ms),
    ]
    for label, key, formatter in metrics:
        lines.append("| " + " | ".join([label, *(formatter(summary["overall"].get(v, {}).get(key)) for v in variants)]) + " |")

    baseline_variant = "B" if "B" in summary["overall"] else "A"
    baseline = summary["overall"].get(baseline_variant)
    winner = summary["overall"].get(decision["winner"], {}) if decision["winner"] else {}
    improvements: list[str] = []
    if baseline:
        for label, key, lower_is_better, unit in (
            ("vision quality", "vision_quality_mean", False, "/5"),
            ("appropriate actions", "intention_aligned_rate", False, "%"),
            ("ineffective repetitions", "repeat_ineffective_rate", True, "%"),
            ("P95 latency", "latency_p95_s", True, "ms"),
        ):
            candidates = [
                (variant, row.get(key)) for variant, row in summary["overall"].items()
                if variant != baseline_variant and row.get(key) is not None
            ]
            if not candidates or baseline.get(key) is None:
                continue
            best_variant, after = (min if lower_is_better else max)(candidates, key=lambda item: item[1])
            before = baseline[key]
            improved = after < before if lower_is_better else after > before
            if improved:
                scale = 1000 if unit == "ms" else 100 if unit == "%" else 1
                improvements.append(
                    f"{label}: {best_variant} {after * scale:.1f}{unit} vs {baseline_variant} {before * scale:.1f}{unit}"
                )
    if not improvements:
        improvements.append(f"No measured improvement over baseline {baseline_variant} on the displayed metrics.")

    failures = []
    for variant in config["variants"]:
        row = summary["overall"].get(variant, {})
        if row.get("failed_response_count", 0):
            failures.append(f"{variant}: {row['failed_response_count']} gameplay inference requests failed.")
        if row.get("truncated_response_count", 0):
            failures.append(f"{variant}: {row['truncated_response_count']} outputs reached the max-token limit.")
        valid_rate = row.get("valid_response_rate")
        if valid_rate is not None and valid_rate < 1.0:
            failures.append(f"{variant}: {100 - valid_rate * 100:.1f}% of responses failed schema/control validation.")
        appropriate_rate = row.get("intention_aligned_rate")
        if appropriate_rate is not None and appropriate_rate < 1.0:
            failures.append(f"{variant}: {100 - appropriate_rate * 100:.1f}% failed the acceptable-action check.")
        if row.get("vision_judge_failure_count", 0):
            failures.append(f"{variant}: {row['vision_judge_failure_count']} vision-judge requests failed.")
    judge_quality_available = any(row.get("vision_quality_mean") is not None for row in summary["overall"].values())
    judge_failed = any(row.get("vision_judge_failure_count", 0) for row in summary["overall"].values())
    if not judge_quality_available and not judge_failed:
        failures.append("Vision judge not run; spatial targeting and action-sequence quality are unscored.")
    if not failures:
        failures.append("No schema/control failures recorded.")

    next_experiment = decision["recommendation"]
    b_results = summary["overall"].get("B", {})
    b_appropriate = b_results.get("intention_aligned_rate")
    if b_appropriate is not None and b_appropriate < 0.8 and not {"D", "E"}.issubset(config["variants"]):
        next_experiment = "Compare B, D and E offline on the corrected V2 dataset before considering a full ABTI benchmark."
    if decision["winner"] is None:
        best_variant = "None (no variant passed schema/control validation)"
    elif winner.get("intention_aligned_rate") is not None:
        vision_quality = winner.get("vision_quality_mean")
        vision_text = "N/A" if vision_quality is None else f"{vision_quality:.2f}/5"
        best_variant = (
            f"{decision['winner']} (appropriate actions {percent(winner.get('intention_aligned_rate'))}; "
            f"vision quality {vision_text}; "
            f"valid {percent(winner.get('valid_response_rate'))})"
        )
    else:
        best_variant = f"{decision['winner']} (appropriate actions {percent(winner.get('intention_aligned_rate'))})"
    lines += [
        "", "## Findings", f"- Main improvements: {'; '.join(improvements)}",
        f"- Main failures: {'; '.join(failures)}", "",
        "## Conclusion", f"- Best variant: {best_variant}",
        f"- Next experiment: {next_experiment}", "",
        "Valid means schema and supported controls both pass. P95 measures successful inference from request start through complete response-body receipt; action parsing is excluded and failed transport/HTTP requests are excluded.",
        "Detailed per-scenario results and raw responses: `results.jsonl` and `responses/`.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _write_combined_summary(
    gameplay: dict[str, Any] | None, agent57: dict[str, Any] | None,
    gameplay_variants: list[str], score_variants: list[str], config: dict[str, Any], path: Path,
) -> None:
    def pct(value: Any) -> str:
        return "N/A" if value is None else f"{value * 100:.1f}%"

    def p95(value: Any) -> str:
        return "N/A" if value is None else f"{value * 1000:.1f}"

    lines = ["# Offline LLM Evaluation", "", "## Configuration",
             f"- Model: {config['model']}",
             f"- Dataset: {config['dataset_id']} ({len(config['scenario_ids'])} selected scenarios)",
             f"- Prompt variants: gameplay {', '.join(gameplay_variants) if gameplay else 'not run'}; "
             f"Agent57 {', '.join(score_variants) if agent57 else 'not run'}", ""]
    if gameplay is not None:
        lines += ["## Gameplay LLM", "", "| Metric | " + " | ".join(gameplay_variants) + " |",
                  "|---|" + "---:|" * len(gameplay_variants)]
        for label, key, fmt in (
            ("Valid responses (%)", "valid_response_rate", pct),
            ("Appropriate actions (%)", "intention_aligned_rate", pct),
            ("Vision quality (/5)", "vision_quality_mean", lambda x: "N/A" if x is None else f"{x:.2f}"),
            ("P95 latency (ms)", "latency_p95_s", p95),
        ):
            lines.append("| " + " | ".join([label, *(fmt(gameplay["overall"].get(v, {}).get(key)) for v in gameplay_variants)]) + " |")
        lines.append("")
    if agent57 is not None:
        lines += ["## Agent57 score reading", "", "| Metric | " + " | ".join(score_variants) + " |",
                  "|---|" + "---:|" * len(score_variants)]
        for label, key, fmt in (
            ("Valid responses (%)", "valid_response_rate", pct),
            ("Correct scores (%)", "score_correct_rate", pct),
            ("Correct abstentions (%)", "correct_abstention_rate", pct),
            ("P95 latency (ms)", "latency_p95_s", p95),
        ):
            lines.append("| " + " | ".join([label, *(fmt(agent57["overall"].get(v, {}).get(key)) for v in score_variants)]) + " |")
        lines.append("")
        lines += ["Correct scores are exact matches where a visible score is annotated. Correct abstentions are null responses where no visible score is available.", ""]
    lines += ["## Conclusion", ""]
    if gameplay is not None:
        lines.append(f"- Best gameplay configuration: **{gameplay['decision']['winner'] or 'N/A'}**")
        if gameplay["decision"].get("winner"):
            lines.append("- Gameplay winner criterion: highest appropriate-action rate; ties use vision quality, validity, fewer ineffective repetitions, then P95 latency.")
    if agent57 is not None:
        lines.append(f"- Best Agent57 score-reading configuration: **{agent57['decision']['winner'] or 'N/A'}**")
        if agent57["decision"].get("winner"):
            lines.append("- Agent57 winner criterion: highest correct-score rate; ties use correct-abstention rate, then validity and P95 latency.")
    lines += ["", "Gameplay action quality is assessed by the configured vision judge. Agent57 score-reading accuracy is deterministic against the visually reviewed annotations; its adaptive strategy performance remains part of live gameplay benchmarks.",
              "", "Raw requests, responses, and per-scenario results are retained in this run directory."]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _run_gameplay_stage(
    scenarios: list[dict[str, Any]], variants: list[str], dataset: Path, out: Path,
    *, endpoint: str, model: str, timeout_s: float, repetitions: int,
    response_format: str, prompt_template: Path | None, schema_path: Path | None,
    reasoning: str | None, temperature: float | None, max_tokens: int | None,
    judge_endpoint: str | None, judge_model: str, judge_backend: str, judge_effort: str,
    judge_cfg: dict[str, Any], judge_client: Any,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with (out / "requests.jsonl").open("a", encoding="utf-8") as requests:
        for scenario in scenarios:
            for variant_name in variants:
                variant = load_variant(variant_name)
                if prompt_template:
                    variant["prompt_template"] = prompt_template.read_text(encoding="utf-8")
                if schema_path:
                    variant["schema"] = json.loads(schema_path.read_text(encoding="utf-8"))
                if reasoning:
                    variant["reasoning"] = reasoning
                if temperature is not None:
                    variant["temperature"] = temperature
                if max_tokens is not None:
                    variant["max_tokens"] = max_tokens
                messages = build_messages(scenario, variant, dataset)
                schema = variant["schema"] if schema_path else schema_for_scenario(variant, scenario)
                for repetition in range(1, repetitions + 1):
                    row: dict[str, Any] = {
                        "stage": "llm", "scenario_id": scenario["id"], "game_id": scenario["game_id"],
                        "variant": variant_name, "repetition": repetition, "model": model,
                        "expected_intention": scenario["expected_intention"],
                    }
                    raw_response: dict[str, Any] | None = None
                    raw_text = ""
                    try:
                        raw_response, latency = request_completion(
                            endpoint=endpoint, model=model, messages=messages, schema=schema,
                            temperature=float(variant["temperature"]), max_tokens=int(variant["max_tokens"]),
                            reasoning=str(variant["reasoning"]), timeout_s=timeout_s,
                            response_format=response_format,
                        )
                        raw_text = response_text(raw_response)
                        checks = validate_response(raw_text, variant, scenario["allowed_keys"],
                                                   mouse_enabled=scenario["mouse_enabled"], schema=schema)
                        action_checks = assess_action(checks["parsed_action"], variant, scenario)
                        row.update({"status": "completed", "latency_s": latency, **checks, **action_checks,
                                    "raw_text": raw_text, "raw_response": raw_response})
                        try:
                            judgment, judge_latency, judge_raw = assess_with_vision_model(
                                scenario, checks["parsed_action"], dataset, endpoint=judge_endpoint or endpoint,
                                model=judge_model, system_prompt=judge_cfg["system_prompt"], timeout_s=timeout_s,
                                backend=judge_backend, effort=judge_effort, client=judge_client,
                            )
                            row.update({"vision_assessment": judgment, "vision_assessment_latency_s": judge_latency,
                                        "vision_assessment_raw_response": judge_raw})
                        except Exception as exc:
                            row["vision_assessment_error"] = f"{type(exc).__name__}: {exc}"
                    except Exception as exc:
                        row.update({"status": "failed", "latency_s": None, "schema_valid": False,
                                    "control_valid": False, "intention_aligned": False,
                                    "repeats_ineffective_action": False,
                                    "error": f"{type(exc).__name__}: {exc}", "raw_text": raw_text,
                                    "raw_response": raw_response})
                    requests.write(json.dumps({
                        "stage": "llm", "scenario_id": scenario["id"], "variant": variant_name,
                        "repetition": repetition, "model": model, "endpoint": endpoint,
                        "temperature": variant["temperature"], "max_tokens": variant["max_tokens"],
                        "reasoning": variant["reasoning"], "prompt_snapshot": _request_snapshot(messages, scenario),
                        "response_schema": schema,
                    }, ensure_ascii=False) + "\n")
                    requests.flush()
                    response_file = out / "responses" / f"llm_{_safe_slug(scenario['id'])}_{variant_name}_r{repetition:02d}.json"
                    response_file.write_text(json.dumps(row, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    row["response_artifact"] = response_file.relative_to(out).as_posix()
                    rows.append(row)
    return rows


def _run_agent57_stage(
    scenarios: list[dict[str, Any]], variants: list[str], dataset: Path, out: Path,
    *, endpoint: str, model: str, timeout_s: float, repetitions: int,
    response_format: str, reasoning: str | None, temperature: float | None, max_tokens: int | None,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with (out / "requests.jsonl").open("a", encoding="utf-8") as requests:
        for scenario in scenarios:
            for variant_name in variants:
                variant = load_score_variant(variant_name)
                if reasoning:
                    variant["reasoning"] = reasoning
                if temperature is not None:
                    variant["temperature"] = temperature
                if max_tokens is not None:
                    variant["max_tokens"] = max_tokens
                messages = build_score_messages(scenario, variant, dataset)
                schema = score_schema(variant)
                for repetition in range(1, repetitions + 1):
                    row: dict[str, Any] = {
                        "stage": "agent57", "scenario_id": scenario["id"], "game_id": scenario["game_id"],
                        "variant": variant_name, "repetition": repetition, "model": model,
                        "expected_visible_score": scenario["expected_visible_score"],
                        "expected_score_label": scenario["expected_score_label"],
                    }
                    raw_response: dict[str, Any] | None = None
                    raw_text = ""
                    try:
                        raw_response, latency = request_completion(
                            endpoint=endpoint, model=model, messages=messages, schema=schema,
                            temperature=float(variant["temperature"]), max_tokens=int(variant["max_tokens"]),
                            reasoning=str(variant["reasoning"]), timeout_s=timeout_s,
                            response_format=response_format,
                        )
                        raw_text = response_text(raw_response)
                        row.update({"status": "completed", "latency_s": latency,
                                    **assess_score_response(raw_text, scenario), "raw_text": raw_text,
                                    "raw_response": raw_response})
                    except Exception as exc:
                        row.update({"status": "failed", "latency_s": None, "schema_valid": False,
                                    "score_correct": False if scenario["expected_visible_score"] is not None else None,
                                    "correct_abstention": False if scenario["expected_visible_score"] is None else None,
                                    "validation_errors": [], "error": f"{type(exc).__name__}: {exc}",
                                    "raw_text": raw_text, "raw_response": raw_response})
                    requests.write(json.dumps({
                        "stage": "agent57", "scenario_id": scenario["id"], "variant": variant_name,
                        "repetition": repetition, "model": model, "endpoint": endpoint,
                        "temperature": variant["temperature"], "max_tokens": variant["max_tokens"],
                        "reasoning": variant["reasoning"], "messages": [
                            {"role": m["role"], "content": m["content"] if isinstance(m["content"], str) else
                             [item.get("text", "[image]") for item in m["content"]]}
                            for m in messages
                        ], "image_assets": [scenario["screenshot"]], "response_schema": schema,
                    }, ensure_ascii=False) + "\n")
                    requests.flush()
                    response_file = out / "responses" / f"agent57_{_safe_slug(scenario['id'])}_{variant_name}_r{repetition:02d}.json"
                    response_file.write_text(json.dumps(row, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    row["response_artifact"] = response_file.relative_to(out).as_posix()
                    rows.append(row)
    return rows


def _run_strategic_cpu_stage(
    scenarios: list[dict[str, Any]], dataset: Path, out: Path, *, timeout_s: float,
    inference_client: Any, judge_client: Any, debug: bool,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    request_path = out / "requests.jsonl"
    with request_path.open("a", encoding="utf-8") as requests:
        for scenario in scenarios:
            prompt = build_strategic_prompt(scenario)
            image_paths = [dataset / image["path"] for image in scenario["screenshots"]]
            schema = exploration_schema(scenario)
            row: dict[str, Any] = {
                "stage": "strategic_cpu", "scenario_id": scenario["id"],
                "game_id": scenario["game_id"], "model": STRATEGIC_MODEL,
                "provider": STRATEGIC_PROVIDER, "reasoning_effort": STRATEGIC_EFFORT,
                "source": scenario["source"], "screenshot_count": len(image_paths),
            }
            raw_response: dict[str, Any] | None = None
            try:
                inference_client.start_episode(system_prompt=STRATEGIC_SYSTEM_PROMPT)
                raw_response, inference_latency = inference_client.run_structured(
                    prompt=prompt, image_paths=image_paths, schema=schema)
                raw_text = str(raw_response.get("text") or json.dumps(raw_response.get("parsed"), ensure_ascii=False))
                candidate = raw_response.get("parsed")
                if candidate is None:
                    candidate = raw_text
                validation = validate_exploration_response(candidate, scenario)
                judge_prompt = build_judge_prompt(scenario, validation)
                judge_result: dict[str, Any] | None = None
                judge_latency: float | None = None
                judge_raw: dict[str, Any] | None = None
                judge_error: str | None = None
                try:
                    judge_client.start_episode(system_prompt=(
                        "You are a vision judge evaluating strategic game guidance. "
                        "Return only the requested JSON assessment."))
                    judge_raw, judge_latency = judge_client.run_structured(
                        prompt=judge_prompt, image_paths=image_paths, schema=STRATEGIC_JUDGE_SCHEMA)
                    judge_result = judge_raw.get("parsed")
                    if not isinstance(judge_result, dict):
                        judge_result = json.loads(str(judge_raw.get("text") or ""))
                    from jsonschema import Draft202012Validator
                    Draft202012Validator(STRATEGIC_JUDGE_SCHEMA).validate(judge_result)
                except Exception as exc:
                    judge_error = f"{type(exc).__name__}: {exc}"
                row.update({
                    "status": "completed", "inference_latency_s": inference_latency,
                    "raw_response": raw_response, "raw_text": raw_text,
                    "schema_valid": validation["schema_valid"],
                    "cpu_compatible": validation["cpu_compatible"],
                    "validation_errors": validation["validation_errors"],
                    "parsed_configuration": validation["parsed_configuration"],
                    "cpu_arms": [cpu_arm_to_json(arm) for arm in validation["cpu_arms"]],
                    "executable_actions": validation["cpu_actions"],
                    "vision_judge": judge_result, "vision_judge_latency_s": judge_latency,
                    "vision_judge_error": judge_error, "vision_judge_raw": judge_raw,
                })
                if debug:
                    (out / "debug").mkdir(exist_ok=True)
                    (out / "debug" / f"{scenario['id']}_strategic_request.json").write_text(
                        json.dumps(copy_debug_request(out, scenario, prompt, dataset),
                                   ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    judge_request = copy_debug_request(out, scenario, judge_prompt, dataset)
                    judge_request["system_prompt"] = "You are a vision judge evaluating strategic game guidance. Return only the requested JSON assessment."
                    (out / "debug" / f"{scenario['id']}_judge_request.json").write_text(
                        json.dumps(judge_request, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            except Exception as exc:
                row.update({"status": "failed", "inference_latency_s": None,
                            "raw_response": raw_response,
                            "error": f"{type(exc).__name__}: {exc}",
                            "schema_valid": False, "cpu_compatible": False,
                            "validation_errors": [f"{type(exc).__name__}: {exc}"],
                            "vision_judge": None, "vision_judge_latency_s": None})
            row["quality"] = (row.get("vision_judge") or {}).get("quality")
            rows.append(row)
            requests.write(json.dumps({
                "stage": "strategic_cpu", "scenario_id": scenario["id"],
                "game_id": scenario["game_id"], "model": STRATEGIC_MODEL,
                "provider": STRATEGIC_PROVIDER, "reasoning_effort": STRATEGIC_EFFORT,
                "image_count": len(image_paths), "response_schema": schema,
                "debug_request": f"debug/{scenario['id']}_strategic_request.json" if debug else None,
            }, ensure_ascii=False) + "\n")
            requests.flush()
    return rows


def _write_strategic_summary(rows: list[dict[str, Any]], path: Path) -> dict[str, Any]:
    by_game: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        by_game.setdefault(row["game_id"], []).append(row)
    games = {}
    for game_id, game_rows in sorted(by_game.items()):
        scores = [row["quality"] for row in game_rows if isinstance(row.get("quality"), int)]
        games[game_id] = {
            "scenario_count": len(game_rows),
            "schema_valid_count": sum(bool(row.get("schema_valid")) for row in game_rows),
            "cpu_compatible_count": sum(bool(row.get("cpu_compatible")) for row in game_rows),
            "judge_quality_mean": sum(scores) / len(scores) if scores else None,
            "scenarios": [row["scenario_id"] for row in game_rows],
        }
    quality = [row["quality"] for row in rows if isinstance(row.get("quality"), int)]
    summary = {"scenario_count": len(rows), "games": games,
               "schema_valid_count": sum(bool(row.get("schema_valid")) for row in rows),
               "cpu_compatible_count": sum(bool(row.get("cpu_compatible")) for row in rows),
               "judge_quality_mean": sum(quality) / len(quality) if quality else None,
               "scenarios": [{k: row.get(k) for k in ("scenario_id", "game_id", "status",
                     "schema_valid", "cpu_compatible", "quality", "inference_latency_s",
                     "vision_judge_latency_s", "error", "validation_errors")} for row in rows]}
    lines = ["# Strategic CPU Offline Evaluation", "",
             f"- Model: {STRATEGIC_MODEL} ({STRATEGIC_EFFORT}, {STRATEGIC_PROVIDER})",
             "- Window: 30 seconds; screenshots sampled every 2 seconds.",
             f"- Scenarios: {len(rows)}; schema valid: {summary['schema_valid_count']}; "
             f"CPU compatible: {summary['cpu_compatible_count']}; "
             f"mean judge quality: {summary['judge_quality_mean']:.2f}/3" if quality else
             f"- Scenarios: {len(rows)}; schema valid: {summary['schema_valid_count']}; CPU compatible: {summary['cpu_compatible_count']}; mean judge quality: N/A/3",
             "", "| Game | Scenarios | Schema valid | CPU compatible | Mean quality /3 |", "|---|---:|---:|---:|---:|"]
    for game_id, game in sorted(games.items()):
        mean = game["judge_quality_mean"]
        lines.append(f"| {game_id} | {game['scenario_count']} | {game['schema_valid_count']} | "
                     f"{game['cpu_compatible_count']} | {'N/A' if mean is None else f'{mean:.2f}'} |")
    lines += ["", "| Scenario | Status | Schema valid | CPU compatible | Quality /3 | Inference s |", "|---|---|---:|---:|---:|---:|"]
    for row in rows:
        lines.append(f"| {row['scenario_id']} | {row.get('status')} | {row.get('schema_valid')} | "
                     f"{row.get('cpu_compatible')} | {row.get('quality', 'N/A')} | "
                     f"{'N/A' if row.get('inference_latency_s') is None else f'{row['inference_latency_s']:.2f}'} |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return summary


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    stages = parser.add_mutually_exclusive_group()
    stages.add_argument("--llm", dest="stage", action="store_const", const="llm",
                        help="Evaluate gameplay prompts and action quality")
    stages.add_argument("--agent57", dest="stage", action="store_const", const="agent57",
                        help="Evaluate visible score-reading prompts and accuracy")
    stages.add_argument("--all", dest="stage", action="store_const", const="all",
                        help="Run gameplay evaluation followed by Agent57 score reading")
    stages.add_argument("--strategic-cpu", dest="stage", action="store_const", const="strategic_cpu",
                        help="Evaluate offline LLM recommendations for NotebookExplorer CPU arms")
    parser.set_defaults(stage="llm")
    parser.add_argument("--dataset", type=Path, default=DATASET_ROOT)
    parser.add_argument("--strategic-dataset", type=Path, default=STRATEGIC_DATASET_ROOT,
                        help="Recorded 8-scenario dataset used by --strategic-cpu")
    parser.add_argument("--endpoint", default=os.getenv("GCA_LLM_EVAL_ENDPOINT", "http://127.0.0.1:8000/v1"))
    parser.add_argument("--model", default=os.getenv("GCA_LLM_EVAL_MODEL", "Qwen/Qwen3.5-0.8B"))
    parser.add_argument("--variants", nargs="+", choices=["A", "B", "C", "D", "E", "F", "G"], default=["A", "B", "C", "D", "E"])
    parser.add_argument("--agent57-variants", nargs="+", choices=["A", "B", "C", "D", "E"], default=["A", "B", "C"])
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
    parser.add_argument("--debug", action="store_true",
                        help="Retain complete strategic and judge requests with copied screenshots")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.repetitions < 1:
        raise SystemExit("--repetitions must be at least 1")
    if args.max_tokens is not None and args.max_tokens < 1:
        raise SystemExit("--max-tokens must be positive")
    if not args.variants or not args.agent57_variants:
        raise SystemExit("Each selected stage requires at least one prompt variant")
    dataset = args.strategic_dataset if args.stage == "strategic_cpu" else args.dataset
    scenarios = load_strategic_dataset(dataset) if args.stage == "strategic_cpu" else load_dataset(dataset)
    scenarios = select_scenarios(scenarios, games=_csv_or_repeated(args.game), scenario_ids=_csv_or_repeated(args.scenario))
    if not scenarios:
        raise SystemExit("No scenarios matched the selected filters")
    if args.list_scenarios:
        for scenario in scenarios:
            print(f"{scenario['id']}\t{scenario['game_name']}\t"
                  f"{scenario.get('category', 'strategic_cpu')}")
        return 0

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = args.output or ROOT / "data" / "experiments" / "GCA-Starter" / "offline-eval" / TOOL_VERSION / timestamp
    out.mkdir(parents=True, exist_ok=True)
    dataset_meta = json.loads((dataset / "scenarios.json").read_text(encoding="utf-8"))
    run_config = {
        "tool_version": TOOL_VERSION,
        "stage": args.stage,
        "dataset_id": dataset_meta.get("dataset_id"),
        "dataset_path": str(dataset),
        "scenario_ids": [scenario["id"] for scenario in scenarios],
        "variants": args.variants if args.stage in {"llm", "all"} else args.agent57_variants,
        "gameplay_variants": args.variants if args.stage in {"llm", "all"} else [],
        "agent57_variants": args.agent57_variants if args.stage in {"agent57", "all"} else [],
        "model": STRATEGIC_MODEL if args.stage == "strategic_cpu" else args.model,
        "endpoint": args.endpoint,
        "response_format": args.response_format,
        "reasoning_override": args.reasoning,
        "temperature_override": args.temperature,
        "max_tokens_override": args.max_tokens,
        "repetitions": args.repetitions,
        "judge_backend": args.judge_backend if args.stage in {"llm", "all"} else None,
        "judge_model": args.judge_model if args.stage in {"llm", "all"} else None,
        "judge_effort": args.judge_effort if args.stage in {"llm", "all"} else None,
        "judge_endpoint": (args.judge_endpoint or args.endpoint)
        if args.stage in {"llm", "all"} and args.judge_backend == "openai_compatible" else None,
        "prompt_template_override": str(args.prompt_template) if args.prompt_template else None,
        "schema_override": str(args.schema) if args.schema else None,
        "debug": args.debug,
        "strategic_model": STRATEGIC_MODEL if args.stage == "strategic_cpu" else None,
        "strategic_reasoning_effort": STRATEGIC_EFFORT if args.stage == "strategic_cpu" else None,
        "strategic_provider": STRATEGIC_PROVIDER if args.stage == "strategic_cpu" else None,
    }
    (out / "run_config.json").write_text(json.dumps(run_config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    judge_cfg = json.loads(args.judge_prompt.read_text(encoding="utf-8")) if args.judge_prompt else json.loads(
        (Path(__file__).resolve().parent / "_gcastarter_eval/configs/vision_judge.json").read_text(encoding="utf-8")
    )
    judge_client = None
    inference_client = None
    if args.stage in {"llm", "all"} and args.judge_backend == "codex_app_server":
        from agents.codex_app_server import CodexAppServerBackend

        judge_client = CodexAppServerBackend(model=args.judge_model, effort=args.judge_effort, timeout_s=args.timeout_s)
        atexit.register(judge_client.close)
    rows: list[dict[str, Any]] = []
    request_path = out / "requests.jsonl"
    request_path.write_text("", encoding="utf-8")
    response_dir = out / "responses"
    response_dir.mkdir(exist_ok=True)
    gameplay_summary = None
    score_summary = None
    if args.stage in {"llm", "all"}:
        gameplay_rows = _run_gameplay_stage(
            scenarios, args.variants, dataset, out, endpoint=args.endpoint, model=args.model,
            timeout_s=args.timeout_s, repetitions=args.repetitions, response_format=args.response_format,
            prompt_template=args.prompt_template, schema_path=args.schema, reasoning=args.reasoning,
            temperature=args.temperature, max_tokens=args.max_tokens, judge_endpoint=args.judge_endpoint,
            judge_model=args.judge_model, judge_backend=args.judge_backend, judge_effort=args.judge_effort,
            judge_cfg=judge_cfg, judge_client=judge_client,
        )
        rows.extend(gameplay_rows)
        gameplay_summary = summarize_results(gameplay_rows)
    if args.stage in {"agent57", "all"}:
        score_rows = _run_agent57_stage(
            scenarios, args.agent57_variants, dataset, out, endpoint=args.endpoint, model=args.model,
            timeout_s=args.timeout_s, repetitions=args.repetitions, response_format=args.response_format,
            reasoning=args.reasoning, temperature=args.temperature, max_tokens=args.max_tokens,
        )
        rows.extend(score_rows)
        score_summary = summarize_score_results(score_rows)
    if args.stage == "strategic_cpu":
        from agents.codex_app_server import CodexAppServerBackend

        inference_client = CodexAppServerBackend(
            model=STRATEGIC_MODEL, effort=STRATEGIC_EFFORT, timeout_s=args.timeout_s)
        judge_client = CodexAppServerBackend(
            model=STRATEGIC_MODEL, effort=STRATEGIC_EFFORT, timeout_s=args.timeout_s)
        atexit.register(inference_client.close)
        atexit.register(judge_client.close)
        rows.extend(_run_strategic_cpu_stage(
            scenarios, dataset, out, timeout_s=args.timeout_s,
            inference_client=inference_client, judge_client=judge_client, debug=args.debug))
        score_summary = _write_strategic_summary(rows, out / "summary.md")

    with (out / "results.jsonl").open("w", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")
    summary = {"gameplay": gameplay_summary, "agent57": score_summary if args.stage != "strategic_cpu" else None,
               "strategic_cpu": score_summary if args.stage == "strategic_cpu" else None}
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.stage != "strategic_cpu":
        _write_combined_summary(gameplay_summary, score_summary, args.variants, args.agent57_variants,
                                run_config, out / "summary.md")
    if judge_client is not None:
        judge_client.close()
    if inference_client is not None:
        inference_client.close()
    print(f"gcastarter_llm_eval={TOOL_VERSION} results={out}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("interrupted", file=sys.stderr)
        raise SystemExit(130)

