"""Run reproducible GCA browser-game benchmarks."""

from __future__ import annotations

import argparse
import asyncio
import json
import math
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import yaml

from catalog import list_tasks
from harnesses.capabilities import CAPABILITY_FIELDS
from tools.session_runner import SessionConfig, SessionRunner


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_GAMES = ("105_memory-match", "107_simon-sequence")
DEFAULT_MODEL = "gpt-6-luna"
DEFAULT_EFFORT = "medium"
DEFAULT_SEED = 67
DEFAULT_MAX_STEPS = 100
DEFAULT_HISTORY_STEPS = 50
DEFAULT_HISTORY_IMAGES = 6
DEFAULT_WALL_CLOCK_S = 3600.0
BASELINE_CONFIG = ROOT / "benchmark" / "v0" / "evaluation.yaml"


def load_baseline_config() -> dict[str, Any]:
    raw = yaml.safe_load(BASELINE_CONFIG.read_text(encoding="utf-8"))
    return dict(raw or {})


def _slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "-", value).strip("-.") or "run"


def _model_profile(model: str, effort: str) -> Path:
    """Write a non-secret Codex profile into the ignored project cache."""
    profile_dir = ROOT / ".cache" / "model_profiles"
    profile_dir.mkdir(parents=True, exist_ok=True)
    profile = profile_dir / f"{_slug(model)}-{effort}.yaml"
    raw = yaml.safe_load((ROOT / "catalog" / "models" / "codex-player.yaml").read_text(encoding="utf-8"))
    raw["model_name"] = f"gca-{_slug(model)}-{effort}"
    raw["model"] = model
    raw["thinking"] = {effort: {"effort": effort}}
    profile.write_text(yaml.safe_dump(raw, sort_keys=False), encoding="utf-8")
    return profile


def select_cases(games: Iterable[str], task_filter: Iterable[str] = ()) -> list[tuple[str, str]]:
    """Return selected (game, task) pairs in catalog order."""
    filters = {value.strip() for value in task_filter if value.strip()}
    cases: list[tuple[str, str]] = []
    matched: set[str] = set()
    for game_id in games:
        known = list_tasks(game_id)
        if not known:
            raise ValueError(f"No catalog tasks found for game {game_id!r}.")
        selected = [task for task in known if not filters or task in filters or task.rsplit("_", 1)[-1] in filters]
        cases.extend((game_id, task) for task in selected)
        for task in selected:
            matched.add(task)
            matched.add(task.rsplit("_", 1)[-1])
    unknown = filters - matched
    if unknown:
        raise ValueError(f"Unknown tasks in selection: {', '.join(sorted(unknown))}")
    if not cases:
        raise ValueError("The benchmark selection contains no tasks.")
    return cases


def select_validated_ds01_cases(manifest_path: Path | None = None,
                                games: Iterable[str] | None = None) -> list[tuple[str, str]]:
    """Resolve registered DS-01 games to the task IDs in their validation records."""
    path = manifest_path or ROOT / "datasets" / "browser_games_v1" / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    records = [row for row in manifest.get("games", [])
               if row.get("status") == "validated"]
    by_id = {str(row.get("candidate_id")): row for row in records}
    requested = tuple(games) if games is not None else tuple(by_id)
    if not requested:
        raise ValueError("The validated DS-01 manifest contains no games.")
    unknown = set(requested) - by_id.keys()
    if unknown:
        raise ValueError(f"Unknown validated DS-01 games: {', '.join(sorted(unknown))}")
    cases: list[tuple[str, str]] = []
    for game_id in requested:
        validation = by_id[game_id].get("validation")
        task_id = validation.get("task_id") if isinstance(validation, dict) else None
        if not isinstance(task_id, str) or not task_id.strip():
            raise ValueError(f"Validated DS-01 game {game_id!r} has no validation task_id.")
        if task_id not in list_tasks(game_id):
            raise ValueError(f"Validated DS-01 task {game_id}/{task_id} is missing from the task catalog.")
        cases.append((game_id, task_id))
    return cases


def _numbers(value: Any) -> dict[str, float]:
    values: dict[str, float] = defaultdict(float)

    def visit(obj: Any, prefix: str = "") -> None:
        if isinstance(obj, dict):
            for key, child in obj.items():
                visit(child, f"{prefix}{key}.")
        elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
            values[prefix[:-1]] += float(obj)

    visit(value)
    return dict(values)


def read_decision_metrics(inputs_path: Path) -> dict[str, Any]:
    """Summarize model usage and measured agent-turn latency from recorded decisions."""
    usage: dict[str, float] = defaultdict(float)
    latencies: list[float] = []
    observation_latencies: list[float] = []
    action_latencies: list[float] = []
    observation_to_action_latencies: list[float] = []
    calls = 0
    if inputs_path.is_file():
        with inputs_path.open(encoding="utf-8") as lines:
            for line in lines:
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if event.get("type") == "decision_timing":
                    for field, values in (
                        ("observation_latency_s", observation_latencies),
                        ("action_latency_s", action_latencies),
                        ("observation_to_action_latency_s", observation_to_action_latencies),
                    ):
                        value = event.get(field)
                        if isinstance(value, (int, float)) and math.isfinite(value):
                            values.append(float(value))
                    continue
                if event.get("type") != "agent_decision":
                    continue
                calls += 1
                for key, value in _numbers(event.get("usage") or {}).items():
                    usage[key] += value
                latency = event.get("inference_latency_s")
                if isinstance(latency, (int, float)) and math.isfinite(latency):
                    latencies.append(float(latency))
    latencies.sort()
    return {
        "calls": calls,
        "tokens": {key: int(value) for key, value in sorted(usage.items())},
        "inference_latency_s": _latency_summary(latencies),
        "observation_latency_s": _latency_summary(observation_latencies),
        "action_latency_s": _latency_summary(action_latencies),
        "observation_to_action_latency_s": _latency_summary(observation_to_action_latencies),
    }


def _latency_summary(values: list[float]) -> dict[str, Any]:
    values.sort()
    return {
        "count": len(values),
        "mean": round(sum(values) / len(values), 6) if values else None,
        "p95": round(values[min(len(values) - 1, math.ceil(len(values) * 0.95) - 1)], 6)
        if values else None,
        "total": round(sum(values), 6) if values else None,
    }


def _progress(summary: dict[str, Any] | None) -> float | None:
    if not summary:
        return None
    result = summary.get("result") if isinstance(summary.get("result"), dict) else {}
    metrics = result.get("metrics") if isinstance(result.get("metrics"), dict) else {}
    value = metrics.get("progress_best", metrics.get("progress_current", result.get("progress")))
    if not isinstance(value, (int, float)) or not math.isfinite(value):
        return None
    return round(min(1.0, max(0.0, float(value))) * 100, 3)


def build_results(config: dict[str, Any], task_results: list[dict[str, Any]]) -> dict[str, Any]:
    """Build deterministic task, game, and equal-game-weighted aggregate summaries."""
    by_game: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in task_results:
        by_game[row["game_id"]].append(row)
    games: dict[str, Any] = {}
    game_scores: list[float] = []
    for game_id, rows in sorted(by_game.items()):
        scores = [row["normalized_score"] for row in rows if row["normalized_score"] is not None]
        score = round(sum(scores) / len(scores), 3) if scores else None
        if score is not None:
            game_scores.append(score)
        games[game_id] = {
            "tasks": len(rows),
            "scored_tasks": len(scores),
            "normalized_score": score,
            "success_rate": round(sum(row["task_completed"] is True for row in rows) / len(rows), 4),
            "outcomes": dict(sorted(_count(row.get("outcome", "execution_error") for row in rows).items())),
        }
    total_usage: dict[str, int] = defaultdict(int)
    total_calls = 0
    all_latency_count = 0
    all_latency_total = 0.0
    timing_counts = {"observation_latency_s": 0, "action_latency_s": 0,
                     "observation_to_action_latency_s": 0}
    timing_totals = {key: 0.0 for key in timing_counts}
    for row in task_results:
        metrics = row.get("model_metrics") or {}
        total_calls += int(metrics.get("calls") or 0)
        for key, value in (metrics.get("tokens") or {}).items():
            total_usage[key] += int(value)
        latency = metrics.get("inference_latency_s") or {}
        if latency.get("total") is not None:
            all_latency_count += int(latency.get("count") or 0)
            all_latency_total += float(latency["total"])
        for key in timing_counts:
            stat = metrics.get(key) or {}
            if stat.get("total") is not None:
                timing_counts[key] += int(stat.get("count") or 0)
                timing_totals[key] += float(stat["total"])
    aggregate_latency = {
        "count": all_latency_count,
        "mean": round(all_latency_total / all_latency_count, 6) if all_latency_count else None,
        "total": round(all_latency_total, 6) if all_latency_count else None,
    }
    return {
        "schema_version": 1,
        "experiment": config.get("experiment", "V0"),
        "status": "complete" if all(row.get("execution_status") == "complete" for row in task_results) else "partial",
        "config": config,
        "games": games,
        "aggregate": {
            "normalized_score": round(sum(game_scores) / len(game_scores), 3) if game_scores else None,
            "scored_games": len(game_scores),
            "games": len(games),
            "success_rate": round(sum(row["task_completed"] is True for row in task_results) / len(task_results), 4),
            "model_calls": total_calls,
            "tokens": dict(sorted(total_usage.items())),
            "inference_latency_s": aggregate_latency,
            **{key: {"count": timing_counts[key],
                     "mean": round(timing_totals[key] / timing_counts[key], 6) if timing_counts[key] else None,
                     "total": round(timing_totals[key], 6) if timing_counts[key] else None}
               for key in timing_counts},
        },
        "tasks": task_results,
    }


def _count(values: Iterable[str]) -> dict[str, int]:
    counts: dict[str, int] = defaultdict(int)
    for value in values:
        counts[value] += 1
    return dict(counts)


def _inference_mode_for_suite(suite: str, configured: str | None) -> str:
    if configured is not None:
        return configured
    # Browser-dataset episodes model the competition's continuously advancing game
    # clock. Keep the established V0 paused-inference default for reproducibility.
    return "realtime" if suite == "browser-dataset" else "paused"


async def _run_case(
    *, game_id: str, task_id: str, seed: int, max_steps: int, wall_clock_s: float,
    profile_path: Path, output_root: Path, port: int, control_port: int,
    history_steps: int, history_images: int, video_backend: str, video_fps: int,
    duration_s: float | None = None, action_interval_s: float | None = None,
    inference_mode: str = "paused",
) -> dict[str, Any]:
    episode_id = f"{game_id}_{task_id}_s{seed}"
    config = SessionConfig(
        game_id=game_id,
        task_id=task_id,
        actor="vlm",
        model_id=str(profile_path),
        actor_config={"history_steps": history_steps, "images_max": history_images},
        inference_mode=inference_mode,
        output_root=output_root,
        episode_id=episode_id,
        port=port,
        control_port=control_port,
        headless=True,
        max_steps=max_steps,
        wall_clock_s=wall_clock_s,
        duration_s=duration_s,
        action_interval_s=action_interval_s,
        video_backend=video_backend,
        video_fps=video_fps,
        random_seed=seed,
        run_plan={"name": "GCA V0", "seed": seed, "max_steps": max_steps},
    )
    try:
        result = await SessionRunner(config).run()
        summary = json.loads(result.summary_path.read_text(encoding="utf-8")) if result.summary_path else {}
        episode = result.episode_dir
        model_metrics = read_decision_metrics(episode / "inputs.jsonl") if episode else {
            "calls": 0, "tokens": {}, "inference_latency_s": {"count": 0, "mean": None, "p95": None, "total": None}
        }
        result_data = summary.get("result") if isinstance(summary.get("result"), dict) else {}
        return {
            "game_id": game_id,
            "task_id": task_id,
            "seed": seed,
            "execution_status": "complete",
            "outcome": result_data.get("outcome", result.outcome),
            "stop_reason": result_data.get("stop_reason", result.stop_reason),
            "task_completed": result_data.get("task_completed"),
            "score": result_data.get("score"),
            "normalized_score": _progress(summary),
            "steps": result.steps,
            "duration_s": (summary.get("timing") or {}).get("duration_s"),
            "model_metrics": model_metrics,
            "recording": {
                "summary": str(result.summary_path.relative_to(output_root)) if result.summary_path else None,
                "video": str((episode / "video.webm").relative_to(output_root)) if episode and (episode / "video.webm").exists() else None,
                "inputs": str((episode / "inputs.jsonl").relative_to(output_root)) if episode and (episode / "inputs.jsonl").exists() else None,
                "states": str((episode / "states.jsonl").relative_to(output_root)) if episode and (episode / "states.jsonl").exists() else None,
            },
            "error": summary.get("error"),
        }
    except Exception as exc:  # preserve per-task failures and continue the benchmark
        return {
            "game_id": game_id, "task_id": task_id, "seed": seed,
            "execution_status": "error", "outcome": "execution_error",
            "task_completed": None, "score": None, "normalized_score": None,
            "steps": 0,
            "model_metrics": {"calls": 0, "tokens": {}, "inference_latency_s": {"count": 0, "mean": None, "p95": None, "total": None}},
            "recording": {},
            "error": f"{type(exc).__name__}: {exc}",
        }


async def _run(args: argparse.Namespace) -> int:
    if args.suite == "cpu-smoke":
        from .gga_benchmark import run_dataset_cpu_smoke

        return await run_dataset_cpu_smoke(args)
    if args.suite == "gga-practice":
        from .gga_benchmark import run_gga_benchmark

        requested = tuple(value.strip() for value in (args.games or "").split(",") if value.strip())
        ds_ids = set()
        if requested:
            ds_ids = set(requested).intersection(
                str(row.get("candidate_id")) for row in
                json.loads((ROOT / "datasets" / "browser_games_v1" / "manifest.json").read_text()).get("games", [])
                if row.get("status") == "validated")
        if ds_ids:
            if args.runtime != "official":
                raise SystemExit("validated DS-01 games require --runtime official")
            selected = {game for game, _task in select_validated_ds01_cases(games=sorted(ds_ids))}
            if selected != ds_ids:
                raise SystemExit("the official GGA DS-01 selection did not validate completely")

        return await run_gga_benchmark(args)
    if args.benchmark_version:
        raise SystemExit("--benchmark-version is only supported for --suite gga-practice")
    baseline = load_baseline_config()
    dataset_suite = args.suite == "browser-dataset"
    if dataset_suite:
        games = tuple(value.strip() for value in (args.games or "").split(",") if value.strip())
        selected_cases = select_validated_ds01_cases(games=games or None)
        games = tuple(game_id for game_id, _task_id in selected_cases)
        cases = [(game_id, task_id, run_index)
                 for game_id, task_id in selected_cases for run_index in range(args.runs)]
    else:
        configured_games = tuple(
            game for members in baseline.get("games", {}).values() for game in members
        )
        games = tuple(
            value.strip()
            for value in (args.games or ",".join(configured_games or DEFAULT_GAMES)).split(",")
            if value.strip()
        )
        task_filters = tuple(value.strip() for value in (args.tasks or "").split(",") if value.strip())
        cases = [(game_id, task_id, 0) for game_id, task_id in select_cases(games, task_filters)]
    run_id = _slug(args.run_id) if args.run_id else (
        f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-"
        f"{_slug(args.model)}-{args.reasoning_effort}-s{args.seed}-n{args.max_steps}"
    )
    experiment = "DS-01" if dataset_suite else "V0"
    duration_s = args.duration_s if args.duration_s is not None else (600.0 if dataset_suite else None)
    action_interval_s = (args.action_interval_s if args.action_interval_s is not None
                         else 0.2 if dataset_suite else None)
    inference_mode = _inference_mode_for_suite(args.suite, args.inference_mode)
    output_root = (args.output or ROOT / "data" / "experiments" / experiment / run_id).resolve()
    if output_root.exists() and any(output_root.iterdir()):
        raise SystemExit(f"Output directory already contains a run: {output_root}; choose another --run-id or --output.")
    if args.dry_run:
        print(json.dumps({"run_id": run_id, "suite": args.suite, "games": games, "tasks": cases, "model": args.model,
                          "reasoning_effort": args.reasoning_effort, "seed": args.seed,
                          "max_steps": None if dataset_suite else args.max_steps,
                          "duration_s": duration_s, "action_interval_s": action_interval_s,
                          "inference_mode": inference_mode,
                          "output": str(output_root)}, indent=2))
        return 0
    output_root.mkdir(parents=True, exist_ok=True)
    profile_path = _model_profile(args.model, args.reasoning_effort)
    config = {
        "run_id": run_id, "experiment": experiment, "suite": args.suite,
        "games": list(games),
        "tasks": [task_id for _, task_id, _run_index in cases],
        "model": args.model,
        "backend": "authenticated Codex CLI",
        "reasoning_effort": args.reasoning_effort,
        "harness": "Game2Player VLM Player",
        "history_steps": args.history_steps,
        "history_images": args.history_images,
        "inference_mode": inference_mode,
        "seed": args.seed,
        "max_steps": None if dataset_suite else args.max_steps,
        "duration_s": duration_s,
        "action_interval_s": action_interval_s,
        "wall_clock_s": args.wall_clock_s,
        "workers": args.workers,
        "video_backend": args.video_backend,
        "video_fps": args.video_fps,
    }
    (output_root / "config.json").write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    semaphore = asyncio.Semaphore(args.workers)

    async def run_one(index: int, game_id: str, task_id: str, run_index: int) -> dict[str, Any]:
        async with semaphore:
            case_seed = args.seed + run_index if dataset_suite else args.seed
            print(f"[{index + 1}/{len(cases)}] {game_id}/{task_id} seed={case_seed}", flush=True)
            return await _run_case(
                game_id=game_id, task_id=task_id, seed=case_seed,
                max_steps=1_000_000 if dataset_suite else args.max_steps,
                wall_clock_s=args.wall_clock_s,
                profile_path=profile_path, output_root=output_root,
                port=8110 + index * 4, control_port=8770 + index * 4,
                history_steps=args.history_steps, history_images=args.history_images,
                video_backend=args.video_backend, video_fps=args.video_fps,
                duration_s=duration_s,
                action_interval_s=action_interval_s,
                inference_mode=inference_mode,
            )

    task_results = await asyncio.gather(*(run_one(index, *case) for index, case in enumerate(cases)))
    results = build_results(config, list(task_results))
    (output_root / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    _write_markdown(output_root / "results.md", results)
    from tools.trace.render import render_tree
    render_tree(output_root)
    print(json.dumps({"status": results["status"], "aggregate": results["aggregate"], "output": str(output_root)}, indent=2))
    return 0 if results["status"] == "complete" else 2


def _write_markdown(path: Path, results: dict[str, Any]) -> None:
    aggregate = results["aggregate"]
    lines = [
        f"# GCA {results['experiment']} Benchmark Results", "",
        f"- Status: `{results['status']}`",
        f"- Model: `{results['config']['model']}` via authenticated Codex CLI ({results['config']['reasoning_effort']} reasoning)",
        f"- Seed / step limit: `{results['config']['seed']}` / `{results['config']['max_steps']}`",
        f"- Equal-game-weighted normalized score: `{aggregate['normalized_score']}` (0–100)",
        f"- Success rate: `{aggregate['success_rate']}`",
        f"- Mean latencies (observation / inference / action / observation-to-action): `{aggregate['observation_latency_s']['mean']}` / `{aggregate['inference_latency_s']['mean']}` / `{aggregate['action_latency_s']['mean']}` / `{aggregate['observation_to_action_latency_s']['mean']}` seconds",
        f"- Model calls / tokens: `{aggregate['model_calls']}` / `{aggregate['tokens']}`", "",
        "## Games", "", "| Game | Tasks | Scored | Normalized score | Success rate | Outcomes |", "|---|---:|---:|---:|---:|---|",
    ]
    for game_id, values in results["games"].items():
        lines.append(f"| {game_id} | {values['tasks']} | {values['scored_tasks']} | {values['normalized_score']} | {values['success_rate']} | {values['outcomes']} |")
    lines += ["", "## Tasks", "", "| Game / task | Outcome | Progress | Completed | Steps | Calls | Inference mean (s) | Recording | Error |", "|---|---|---:|---|---:|---:|---:|---|---|"]
    for row in results["tasks"]:
        model = row["model_metrics"]
        latency = model["inference_latency_s"]["mean"]
        recording = row.get("recording", {}).get("video") or "—"
        error = (row.get("error") or "").replace("|", "\\|")
        lines.append(f"| {row['game_id']}/{row['task_id']} | {row.get('outcome')} | {row.get('normalized_score')} | {row.get('task_completed')} | {row.get('steps')} | {model.get('calls')} | {latency} | `{recording}` | {error} |")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def parser() -> argparse.ArgumentParser:
    baseline = load_baseline_config()
    harness = baseline.get("harness", {})
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--suite", choices=("v0", "gga-practice", "browser-dataset", "cpu-smoke"), default="gga-practice", help="benchmark suite (default: gga-practice)")
    result.add_argument("--agent", choices=("vlm", "cpu-explorer", "hybrid", "lumine2", "lumine2-cpu", "gamescaling", "gcastarter"), default="gcastarter",
                        help="GGA agent implementation (only applies to --suite gga-practice)")
    result.add_argument("--runtime", choices=("official", "legacy"), default="official",
                        help="GGA execution runtime; official Kaggle runtime is the default")
    result.add_argument("--hybrid-config", choices=("V3-A", "V3-B", "V3-C", "V5.1", "V6", "V6.3-4B", "V6.3-4B-Native", "V6.4-4B-Native", "V6.4-4B-Structured", "V6.4-4B-Native-64K", "V6.4-4B-Structured-64K", "V7", "V7.1", "V8.0", "V8.1"),
                        help="named hybrid experiment profile; V6.3-4B-Native uses the native Qwen action format")
    result.add_argument("--games", "--game", dest="games",
                        help="comma-separated game ids; --game selects one game")
    result.add_argument("--tasks", help="comma-separated exact task ids or numeric suffixes; defaults to all")
    result.add_argument("--model", default=baseline.get("model", DEFAULT_MODEL), help="model id/profile used by the selected agent")
    result.add_argument("--reasoning-effort", choices=("low", "medium", "high", "xhigh"), default=baseline.get("reasoning_effort", DEFAULT_EFFORT))
    result.add_argument("--model-thinking", choices=("off", "on", "low", "medium", "high"),
                        help="profile-supported thinking level for hybrid local models")
    result.add_argument("--model-endpoint", help="OpenAI-compatible local model base URL for a hybrid profile")
    result.add_argument("--model-max-tokens", type=int,
                        help="run-specific maximum model output tokens for hybrid profiles")
    result.add_argument("--lumine2-model", default="Lumine2",
                        help="Lumine 2 model name for --agent lumine2 or lumine2-cpu")
    result.add_argument("--lumine2-max-tokens", type=int, default=512,
                        help="Lumine 2 maximum output tokens")
    result.add_argument("--lumine2-timeout-s", type=float, default=60.0,
                        help="Lumine 2 request timeout in seconds")
    result.add_argument("--lumine2-instruction", default=None,
                        help="override the per-game public objective in the Lumine 2 prompt")
    result.add_argument("--gamescaling-model", default="gamescaling",
                        help="vLLM served model name for --agent gamescaling")
    result.add_argument("--gcastarter-backend", choices=("gamescaling", "codex_app_server", "cpu"),
                        default="gamescaling", help="inference backend used by GCA Starter")
    result.add_argument("--use-agent57", action="store_true", default=False,
                        help="enable GCA Starter's optional score-driven adaptive strategy controller")
    result.add_argument("--gamescaling-api-url", default=None,
                        help="OpenAI-compatible vLLM base URL for GameScaling")
    result.add_argument("--gamescaling-api-key", default=None,
                        help="optional vLLM API key; defaults to GAMESCALING_API_KEY")
    result.add_argument("--gamescaling-max-tokens", type=int, default=None,
                        help="maximum Gamescaling output tokens (profile default: 4096 for V4 GCA Starter)")
    result.add_argument("--gamescaling-timeout-s", type=float, default=30.0)
    result.add_argument("--gamescaling-history-len", type=int, default=5)
    result.add_argument("--gamescaling-reasoning", action=argparse.BooleanOptionalAction, default=True)
    result.add_argument("--strategic-prompt", choices=("v8", "v9"), default="v9",
                        help="V4 strategic prompt contract (default: v9)")
    result.add_argument("--qwen4", action="store_true", default=False,
                        help="select qwen4-35b-a3b-compact for V4 strategic inference")
    result.add_argument("--reasoning", choices=("off", "low", "medium", "high", "xhigh"),
                        default="off", help="V4 strategic inference reasoning (default: off)")
    result.add_argument("--max-words", type=int, default=300,
                        help="maximum strategic findings words; gameplay plan remains 50 words")
    result.add_argument("--llm-freq", type=float, default=10.0,
                        help="seconds between V4 strategic requests (default: 10)")
    result.add_argument("--sample-freq", type=float, default=0.6,
                        help="seconds between V4 screenshot samples (default: 0.6)")
    result.add_argument("--llm-img", type=int, default=4,
                        help="V4 maximum screenshots per strategic request (default: 4)")
    result.add_argument("--wait-llm-call", type=float, default=10.0,
                        help="seconds to wait after confirmed gameplay handoff before the first V4 strategic request (default: 10)")
    result.add_argument("--v4-architecture-variant", choices=("E01", "E02", "E03"),
        help="Compare V4 Full (E01), Lightweight (E02) and Reactive (E03).")
    result.add_argument("--v4-ablation", choices=[f"E{index:02d}" for index in range(1, 10)],
                        help="select the V4 learning mechanism experiment")
    result.add_argument("--v4-memory-snapshot", type=Path,
                        help="frozen persistent memory input for E08 or E09")
    result.add_argument("--html", action="store_true",
                        help="retain diagnostic HTML timelines for the benchmark")
    result.add_argument("--hybrid-guidance-max-age-s", type=float, default=30.0,
                        help="maximum source-observation age for strategic guidance")
    result.add_argument("--hybrid-immediate-max-age-s", type=float, default=1.0,
                        help="maximum source-observation age for one-step model action overrides")
    result.add_argument("--macro-horizon-s", type=float, default=5.0,
                        help="maximum V4 action-program runtime, capped at five seconds")
    result.add_argument("--strategic-event-cooldown-s", type=float, default=10.0,
                        help="minimum time between V7 event-triggered model requests")
    result.add_argument("--strategic-periodic-s", type=float, default=60.0,
                        help="V7 periodic strategic reassessment interval")
    result.add_argument("--strategic-context-token-budget", type=int, default=32768,
                        help="approximate V7 prompt context budget including image/output allowance")
    result.add_argument("--hybrid-response-mode", choices=("strategic", "macro-first", "v5-structured", "v5.1-structured", "v6-structured", "native-qwen", "compact-structured", "v7-coaching", "v7.1-coaching", "v8.0-coaching", "v8.1-coaching", "v8.1b-coaching", "v8.1c-coaching"), default=None,
                        help="versioned hybrid response contract; v5-structured uses a dedicated schema tool response")
    result.add_argument("--objective-reward-mode", choices=("disabled", "observe", "learn", "coach"),
                        default=None, help="V8.2 objective reward capability mode")
    result.add_argument("--objective-reward-weight", type=float, default=.35)
    result.add_argument("--exploration-reward-weight", type=float, default=.40)
    result.add_argument("--controllability-reward-weight", type=float, default=.25)
    for field in CAPABILITY_FIELDS:
        capability = field.replace("_", "-")
        result.add_argument(f"--{capability}", action=argparse.BooleanOptionalAction,
                            default=None,
                            help=f"enable or disable {capability.replace('-', ' ')} capability")
    result.add_argument("--tactical-model", default="qwen3.5-0.8b-tactical",
                        help="catalog profile for the fast tactical VLM")
    result.add_argument("--tactical-endpoint", help="OpenAI-compatible tactical endpoint; overrides profile/environment")
    result.add_argument("--tactical-server-interpreter", default=None,
                        help="Python interpreter used for benchmark-managed SGLang; defaults to the current interpreter")
    result.add_argument("--tactical-precision", choices=("auto", "bfloat16", "float16", "float32"),
                        default="bfloat16", help="dtype for a benchmark-managed tactical SGLang server")
    result.add_argument("--tactical-startup-timeout-s", type=float, default=600.0)
    result.add_argument("--tactical-timeout-s", type=float, default=2.5)
    result.add_argument("--tactical-max-image", type=int, choices=(384, 512, 768), default=None)
    result.add_argument("--tactical-response-mode", choices=("numeric", "structured"), default=None)
    result.add_argument("--tactical-adaptive-visual-input", action=argparse.BooleanOptionalAction, default=None)
    result.add_argument("--tactical-max-visual-crops", type=int, default=None)
    result.add_argument("--tactical-ttl-s", type=float, default=2.0)
    result.add_argument("--tactical-max-candidates", type=int, default=12)
    result.add_argument("--tactical-max-recent-actions", type=int, default=5)
    result.add_argument("--tactical-max-mechanics", type=int, default=3)
    result.add_argument("--tactical-max-output-tokens", type=int, default=None)
    result.add_argument("--tactical-constrained-decoding", action=argparse.BooleanOptionalAction,
                        default=True, help="use SGLang regex decoding when supported by the endpoint")
    for feature in ("temporal-memory", "strategic-context", "action-effect-adaptation",
                    "strategic-guidance", "macro-execution"):
        result.add_argument(f"--v51-{feature}", action=argparse.BooleanOptionalAction, default=True,
                            help=f"enable V5.1 {feature.replace('-', ' ')}")
    result.add_argument("--v81-lifecycle", action=argparse.BooleanOptionalAction, default=None,
                        help="enable or disable V8.1 visual lifecycle management (profile default: enabled)")
    result.add_argument("--v81-action-rejection", action=argparse.BooleanOptionalAction, default=None,
                        help="enable or disable V8.1 visual action rejection feedback (profile default: enabled)")
    result.add_argument("--discrete-key-interval-ms", type=int, default=200,
                        help="key-down to next key-down cadence for repeated discrete presses")
    result.add_argument("--seed", type=int, default=(baseline.get("seeds") or [DEFAULT_SEED])[0])
    result.add_argument("--runs", type=int, default=1, help="number of sequential benchmark runs (GGA practice suite)")
    result.add_argument("--duration-s", "--duration", dest="duration_s", type=float,
                        help="per-game real-time duration; GGA default is ten minutes")
    result.add_argument("--artifact-profile", choices=("lean", "diagnostic"), default="lean",
                        help="benchmark evidence volume (default: lean)")
    result.add_argument("--abti-debug", "--debug", dest="abti_debug", action="store_true",
                        help="retain ABTI functional transitions and targeted screenshots for official GGA episodes")
    result.add_argument("--action-interval-s", type=float,
                        help="delay between agent action plans; browser-dataset defaults to 0.2 seconds")
    result.add_argument("--inference-mode", choices=("realtime", "paused"),
                        help="whether gameplay continues during model inference; browser-dataset defaults to realtime, V0 defaults to paused")
    result.add_argument("--max-steps", type=int, default=baseline.get("max_steps", DEFAULT_MAX_STEPS))
    result.add_argument("--wall-clock-s", type=float, default=baseline.get("wall_clock_s", DEFAULT_WALL_CLOCK_S))
    result.add_argument("--workers", type=int, default=baseline.get("workers", 1),
                        help="maximum concurrent game episodes (default: 1; official GGA uses isolated runners)")
    result.add_argument("--history-steps", type=int, default=baseline.get("history_steps", DEFAULT_HISTORY_STEPS))
    result.add_argument("--history-images", type=int, default=baseline.get("history_images", DEFAULT_HISTORY_IMAGES))
    result.add_argument("--video-backend", choices=("playwright",), default=baseline.get("video_backend", "playwright"))
    result.add_argument("--video-fps", type=int, default=baseline.get("video_fps", 30))
    result.add_argument("--run-id", help="stable run directory name; defaults to a timestamped ID")
    result.add_argument("--benchmark-version", help="append a completed GGA run to docs/benchmark-results.md with this version label")
    result.add_argument("--output", type=Path, help="explicit output directory")
    result.add_argument("--dry-run", action="store_true", help="list selected cases/configuration without running games")
    return result


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    if args.max_steps <= 0 or args.wall_clock_s <= 0 or args.workers <= 0 or args.runs <= 0:
        raise SystemExit("--max-steps, --wall-clock-s, --workers, and --runs must be positive")
    if args.duration_s is not None and args.duration_s <= 0:
        raise SystemExit("--duration-s must be positive")
    if args.model_max_tokens is not None and args.model_max_tokens <= 0:
        raise SystemExit("--model-max-tokens must be positive")
    reward_weights = (args.objective_reward_weight, args.exploration_reward_weight,
                      args.controllability_reward_weight)
    if (any(not 0 <= value <= 1 for value in reward_weights) or
            abs(sum(reward_weights) - 1.0) > 1e-9):
        raise SystemExit("objective, exploration, and controllability reward weights must be in [0,1] and sum to 1")
    if args.action_interval_s is not None and args.action_interval_s <= 0:
        raise SystemExit("--action-interval-s must be positive")
    if args.hybrid_guidance_max_age_s <= 0 or args.hybrid_immediate_max_age_s <= 0:
        raise SystemExit("hybrid proposal age limits must be positive")
    if args.strategic_event_cooldown_s < 0 or args.strategic_periodic_s <= 0 or args.strategic_context_token_budget <= 0:
        raise SystemExit("V7 event and context budget limits must be positive")
    if not 0 < args.macro_horizon_s <= 5.0:
        raise SystemExit("--macro-horizon-s must be in (0, 5]")
    if args.discrete_key_interval_ms < 50 or args.discrete_key_interval_ms > 1000:
        raise SystemExit("--discrete-key-interval-ms must be in 50..1000")
    if args.agent == "hybrid" and args.suite != "gga-practice":
        raise SystemExit("--agent hybrid is supported only with --suite gga-practice")
    if args.agent == "cpu-explorer" and args.suite not in {"gga-practice", "cpu-smoke"}:
        raise SystemExit("--agent cpu-explorer is supported with --suite gga-practice or cpu-smoke")
    if args.agent in {"lumine2", "lumine2-cpu"} and args.suite != "gga-practice":
        raise SystemExit(f"--agent {args.agent} is supported only with --suite gga-practice")
    if args.agent in {"lumine2", "lumine2-cpu"} and args.runtime != "official":
        raise SystemExit(f"--agent {args.agent} requires the official GGA runtime")
    if args.lumine2_max_tokens <= 0 or args.lumine2_timeout_s <= 0:
        raise SystemExit("Lumine 2 token and timeout settings must be positive")
    if args.hybrid_config and args.agent != "hybrid":
        raise SystemExit("--hybrid-config requires --agent hybrid")
    try:
        return asyncio.run(_run(args))
    except KeyboardInterrupt:
        print("Benchmark interrupted; completed episode recordings remain in the output directory.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
