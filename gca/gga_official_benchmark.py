"""ABTI-compatible benchmark orchestration through the official Kaggle GGA runner."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Mapping

from tools.gga_runtime import discover_official_gga_runtime


def run_official_gga_benchmark(
    *, args: Any, config: dict[str, Any], agent_config: Mapping[str, Any],
    output: Path, run_id: str, run_count: int, base_seed: int,
    duration_s: float, selected_ids: tuple[str, ...], repeat_same_seed: bool,
) -> int:
    """Run the pinned competition runner and translate its artifacts for ABTI.

    The official CLI selects complete splits only. A standard four-game run is
    one official ``--games public`` session, so one Agent instance persists
    across the games as it does in the competition service. Custom subsets use
    the legacy comparison runner until the official runtime exposes a public
    per-game list selector.
    """
    runtime = discover_official_gga_runtime().activate()
    if selected_ids != ("asteroid_capitalist", "blarglike", "cavebots", "off_line"):
        raise ValueError("official GGA mode currently requires the complete ordered public split")
    output.mkdir(parents=True, exist_ok=True)
    official_root = output / "official_runtime"
    official_root.mkdir(parents=True, exist_ok=True)
    agent_config_path = output / "official_agent_config.json"
    agent_config_path.write_text(json.dumps(dict(agent_config), indent=2) + "\n", encoding="utf-8")
    config["runtime"] = {**runtime.identity, "execution": "official local runner"}
    config["runtime_artifact_directory"] = "official_runtime/"
    (output / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")

    all_runs: list[dict[str, Any]] = []
    adapter_path = Path(__file__).resolve().parents[1] / "agents" / "gga_adapter.py"
    for index in range(run_count):
        seed = base_seed if repeat_same_seed else base_seed + index
        current_run_id = f"{run_id}_r{index + 1:02d}"
        runner_output = official_root / current_run_id
        env = dict(os.environ)
        env.update({
            "GCA_GGA_RUNTIME_PATH": str(runtime.root),
            "GCA_GGA_AGENT_CONFIG": str(agent_config_path),
            "GCA_GGA_TRACE_ROOT": str(output),
            "GCA_GGA_RUN_ID": current_run_id,
            "GCA_GGA_ARTIFACT_PROFILE": str(config.get("artifact_profile", "lean")),
            "GGA_HEADLESS": "1",
            "GGA_SEED": str(seed),
            "PYTHONPATH": os.pathsep.join((str(runtime.root), str(adapter_path.parents[1]),
                                           env.get("PYTHONPATH", ""))).rstrip(os.pathsep),
        })
        command = [sys.executable, "-m", "gga.runner", "--games", "public",
                   "--agent", str(adapter_path), "--minutes", str(duration_s / 60),
                   "--out", str(runner_output)]
        log_path = output / f"{current_run_id}.official-runner.log"
        runner_output.mkdir(parents=True, exist_ok=True)
        with log_path.open("w", encoding="utf-8") as log:
            process = subprocess.Popen(command, cwd=runtime.root, env=env,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                encoding="utf-8", errors="replace", bufsize=1)
            assert process.stdout is not None
            for line in process.stdout:
                log.write(line)
                log.flush()
                print(line, end="", flush=True)
            return_code = process.wait()
        if return_code != 0:
            print(f"Official GGA runner failed with exit {return_code}; see {log_path}",
                  file=sys.stderr, flush=True)
            return return_code
        all_runs.append(_read_official_run(
            runtime=runtime, runner_output=runner_output, output=output,
            run_id=current_run_id, seed=seed, game_ids=selected_ids))

    from .gga import aggregate_gga_scores
    from .benchmark_results import aggregate_gga_metrics, append_gga_run_result_row

    scores = {row["game_id"]: row.get("normalized_score")
              for run in all_runs for row in run["games"]}
    results = {
        "schema_version": 2,
        "status": "complete" if len(all_runs) == run_count and all(
            len(run["games"]) == len(selected_ids) and
            all(row.get("status") == "complete" and row.get("raw_score") is not None
                for row in run["games"]) for run in all_runs) else "partial",
        "duration_s_per_game": duration_s,
        "artifact_profile": config.get("artifact_profile", "lean"),
        "config": config,
        "runs": all_runs,
        "aggregate_score": aggregate_gga_scores(scores),
        "metrics": aggregate_gga_metrics(all_runs),
    }
    results["scoring_coverage"] = results["metrics"]["scoring_coverage"]
    (output / "results.json").write_text(json.dumps(results, indent=2, allow_nan=False) + "\n",
                                        encoding="utf-8")
    report = ["# Official GGA Benchmark Results", "", f"- Status: `{results['status']}`",
              f"- Runtime: `{runtime.harness_describe}` (protocol API {runtime.protocol_api_version})",
              f"- Aggregate normalized score: `{results['aggregate_score']}`", "",
              "| Game | Status | Raw | Normalized | Steps | Actions |", "|---|---|---:|---:|---:|---:|"]
    for run in all_runs:
        for row in run["games"]:
            report.append(f"| {row['game_id']} | {row['status']} | {row.get('raw_score')} | "
                          f"{row.get('normalized_score')} | {row.get('steps')} | "
                          f"{row.get('effective_actions')} |")
    report.append("")
    (output / "results.md").write_text("\n".join(report), encoding="utf-8")
    if config.get("benchmark_version") and results["status"] == "complete":
        append_gga_run_result_row(results, str(config["benchmark_version"]),
                                  protocol="300s" if duration_s == 300 else
                                  "600s" if duration_s == 600 else "")
    print(json.dumps({"status": results["status"], "aggregate_score": results["aggregate_score"],
                      "output": str(output)}, indent=2), flush=True)
    return 0 if results["status"] == "complete" else 2


def _read_official_run(*, runtime, runner_output: Path, output: Path,
                       run_id: str, seed: int, game_ids: tuple[str, ...]) -> dict[str, Any]:
    scorer = runtime.import_module("gga.scoring")
    summary, _means = scorer.summarize_run(runner_output)
    score_by_game = {row["game"]: row for row in summary}
    game_rows: list[dict[str, Any]] = []
    for game_id in game_ids:
        source_dir = runner_output / game_id
        meta_path = source_dir / "episode.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
        score = score_by_game.get(game_id, {})
        episode_id = f"{run_id}_{game_id}"
        evidence_dir = output / "episodes" / episode_id
        evidence_dir.mkdir(parents=True, exist_ok=True)
        if meta_path.is_file():
            (evidence_dir / "official_episode.json").write_bytes(meta_path.read_bytes())
        steps_path = source_dir / "steps.jsonl"
        if steps_path.is_file():
            (evidence_dir / "official_steps.jsonl").write_bytes(steps_path.read_bytes())
        steps = _read_jsonl(steps_path)
        timing = {"screenshot_capture_s": [], "decision_s": [],
                  "observation_to_action_s": [], "action_dispatch_s": []}
        usage = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        model_calls = 0
        for step in steps:
            spans = step.get("timings_s") or {}
            if isinstance(spans.get("observation"), (int, float)):
                timing["screenshot_capture_s"].append(float(spans["observation"]))
            if isinstance(spans.get("agent"), (int, float)):
                timing["decision_s"].append(float(spans["agent"]))
                timing["observation_to_action_s"].append(
                    float(spans.get("observation", 0)) + float(spans["agent"]))
            if isinstance(spans.get("action"), (int, float)):
                timing["action_dispatch_s"].append(float(spans["action"]))
            model_usage = (step.get("meta") or {}).get("model_usage")
            if isinstance(model_usage, Mapping):
                model_calls += 1
                for field in usage:
                    usage[field] += int(model_usage.get(field) or 0)
        trace_path = evidence_dir / "trace.jsonl"
        trace_events = _read_jsonl(trace_path)
        completed_programs = sum(
            1 for event in trace_events
            if event.get("event_type") == "action.execution" and
            (event.get("payload") or {}).get("state") == "completed")
        )
        effective_actions = completed_programs or sum(
            bool(step.get("ok")) and step.get("tool") not in {"skip"} for step in steps)
        raw_score = meta.get("raw_best")
        status = "complete" if meta.get("status") == "ok" else str(meta.get("status") or "missing")
        game_rows.append({
            "game_id": game_id,
            "title": game_id,
            "status": status,
            "raw_score": raw_score,
            "normalized_score": score.get("score"),
            "duration_s": float(meta.get("elapsed_s") or 0),
            "steps": int(meta.get("steps") or len(steps)),
            "effective_actions": int(effective_actions),
            "model_calls": model_calls,
            "tokens": usage,
            "execution_errors": int(meta.get("action_errors") or 0),
            "decision_timeouts": sum(
                1 for event in trace_events if event.get("event_type") == "runtime.decision_timeout"),
            "latency_samples": timing,
            "official_runtime_episode": str((source_dir / "episode.json").relative_to(output)),
        })
    return {"run_id": run_id, "seed": seed,
            "aggregate_score": sum(float(row.get("normalized_score") or 0) for row in game_rows) /
                max(1, len(game_ids)),
            "games": game_rows}


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    if not path.is_file():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            rows.append(value)
    return rows


__all__ = ["run_official_gga_benchmark"]
