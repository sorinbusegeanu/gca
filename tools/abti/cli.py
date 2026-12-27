"""Run a standard GGA benchmark and concise ABTI analysis."""
from __future__ import annotations

import argparse
from contextlib import redirect_stderr, redirect_stdout
import json
import math
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from .analysis import (DEFAULT_ANALYSIS_MODEL, DEFAULT_ANALYSIS_REASONING,
                       _artifact_exists, _read_json, analyse_artifacts)
from . import staged
from harnesses.capabilities import CAPABILITY_FIELDS
from gca.gga_benchmark import _version_execution_profile, resolve_registered_version
from gca.gga import OFFICIAL_GAME_ORDER, load_practice_games, load_ds01_games

ROOT = Path(__file__).resolve().parents[2]


def _positive_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("duration must be a positive integer number of seconds") from exc
    if parsed <= 0:
        raise argparse.ArgumentTypeError("duration must be a positive integer number of seconds")
    return parsed


def _thread_count(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("threads must be a positive integer") from exc
    if parsed <= 0:
        raise argparse.ArgumentTypeError("threads must be a positive integer")
    return parsed


def _default_run_id(now: datetime | None = None) -> str:
    return (now or datetime.now(timezone.utc)).astimezone(timezone.utc).strftime("%Y%m%d_%H%M")


def _references(version: str | None = None, exclude: Path | None = None,
                duration_s: int | float | None = None) -> list[Path]:
    candidates = []
    target_duration = duration_s
    if target_duration is None and exclude is not None:
        try:
            excluded_config = json.loads((exclude / "config.json").read_text(encoding="utf-8"))
            target_duration = excluded_config.get("duration_s_per_game")
        except (OSError, json.JSONDecodeError):
            pass
    if target_duration is None:
        target_duration = 300
    result_paths = {path.parent / "results.json" for path in
        (ROOT / "data" / "experiments").rglob("results.json*")
        if path.name == "results.json" or path.name.startswith("results.json.gz")}
    for path in result_paths:
        if not _artifact_exists(path):
            continue
        if exclude is not None and path.parent.resolve() == exclude.resolve():
            continue
        if version and path.parent.parent.name == version:
            continue
        result = _read_json(path)
        config = result.get("config") or {}
        if config.get("duration_s_per_game") == target_duration:
            candidates.append((path.parent, result.get("aggregate_score"), path.stat().st_mtime))
    if not candidates:
        return []
    latest = max(candidates, key=lambda item: item[2])[0]
    best = max(candidates, key=lambda item: item[1] if isinstance(item[1], (int, float)) else float("-inf"))[0]
    return list(dict.fromkeys((latest, best)))


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="abti", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    benchmark = sub.add_parser("benchmark", help="run selected official GGA games and analyse the saved artifacts")
    benchmark.add_argument("--version",
                           help="development benchmark version (defaults to the latest registered version for --agent)")
    benchmark.add_argument("--runs", type=int, default=1,
                           help="number of benchmark repetitions (default: 1)")
    benchmark.add_argument("--duration", type=_positive_int, default=300,
                           help="episode duration in seconds (positive integer; default: 300)")
    benchmark.add_argument("--games", "--game", dest="games",
                           help="comma-separated official GGA game IDs; --game selects one")
    benchmark.add_argument("--extended", action="store_true",
                           help="include the four official games and ten validated DS-01 games")
    benchmark.add_argument("--threads", type=_thread_count, default=1,
                           help="maximum concurrent game episodes (default: 1)")
    benchmark.add_argument("--list-games", action="store_true",
                           help="list official GGA game IDs and names, then exit")
    benchmark.add_argument("--artifact-profile", choices=("lean", "diagnostic"), default="lean",
                           help="artifact volume and screenshot retention policy (default: lean)")
    benchmark.add_argument("--debug", action="store_true",
                           help="add chronological G1-G6 diagnostics and retain targeted transition screenshots")
    benchmark.add_argument("--html", action="store_true",
                           help="retain diagnostic HTML timelines for the benchmark")
    benchmark.add_argument("--runtime", choices=("official", "legacy"), default="official",
                           help="game execution runtime (official Kaggle runtime is the default)")
    benchmark.add_argument("--agent", choices=("hybrid", "lumine2", "lumine2-cpu", "gamescaling", "gcastarter"), default="hybrid",
                           help="gameplay agent used for the benchmark (default: hybrid)")
    benchmark.add_argument("--lumine2-model", default="Lumine2",
                           help="Lumine 2 model name")
    benchmark.add_argument("--lumine2-api-url",
                           help="Lumine 2 API base URL; defaults to the client endpoint")
    benchmark.add_argument("--lumine2-max-tokens", type=int, default=512,
                           help="Lumine 2 maximum output tokens")
    benchmark.add_argument("--lumine2-timeout-s", type=float, default=60.0,
                           help="Lumine 2 request timeout in seconds")
    benchmark.add_argument("--lumine2-instruction", default=None,
                           help="override the per-game public objective in the Lumine 2 prompt")
    benchmark.add_argument("--gamescaling-model", default=None)
    benchmark.add_argument("--strategic-prompt", choices=("v8",), default="v8")
    benchmark.add_argument("--qwen4", action="store_true", default=False)
    benchmark.add_argument("--reasoning", choices=("off", "low", "medium", "high", "xhigh"),
                           default="off")
    benchmark.add_argument("--max-words", type=int, default=300)
    benchmark.add_argument("--llm-freq", type=float, default=10.0)
    benchmark.add_argument("--sample-freq", type=float, default=0.6)
    benchmark.add_argument("--llm-img", type=int, default=10)
    benchmark.add_argument("--wait-llm-call", type=float, default=10.0)
    benchmark.add_argument("--gcastarter-backend",
                           choices=("codex_app_server", "gamescaling"),
                           default=None,
                           help="GCA Starter strategic inference backend")
    benchmark.add_argument("--gamescaling-api-url", help="OpenAI-compatible vLLM base URL")
    benchmark.add_argument("--gamescaling-max-tokens", type=int)
    benchmark.add_argument("--gamescaling-timeout-s", type=float)
    benchmark.add_argument("--gamescaling-history-len", type=int, default=5)
    benchmark.add_argument("--run-id", help="artifact directory name; defaults to UTC YYYYMMDD_HHMM")
    benchmark.add_argument("--output", type=Path, help="explicit artifact directory")
    benchmark.add_argument("--hybrid-config", help="execution profile override, if supported by the runner")
    benchmark.add_argument("--objective-reward-mode", choices=("disabled", "observe", "learn", "coach"),
                           default=None, help="objective reward pipeline mode")
    for field in CAPABILITY_FIELDS:
        capability = field.replace("_", "-")
        benchmark.add_argument(f"--{capability}", action=argparse.BooleanOptionalAction,
                               default=None,
                               help=f"enable/disable {capability.replace('-', ' ')}")
    benchmark.add_argument("--tactical-model", help="catalog tactical model profile")
    benchmark.add_argument("--tactical-endpoint", help="external OpenAI-compatible tactical endpoint")
    benchmark.add_argument("--tactical-server-interpreter", help="Python interpreter for managed SGLang")
    benchmark.add_argument("--tactical-precision", choices=("auto", "bfloat16", "float16", "float32"))
    benchmark.add_argument("--tactical-timeout-s", type=float)
    benchmark.add_argument("--tactical-startup-timeout-s", type=float)
    benchmark.add_argument("--tactical-max-image", type=int, choices=(384, 512, 768))
    benchmark.add_argument("--tactical-response-mode", choices=("numeric", "structured"))
    benchmark.add_argument("--tactical-adaptive-visual-input", action=argparse.BooleanOptionalAction, default=None)
    benchmark.add_argument("--tactical-max-visual-crops", type=int)
    benchmark.add_argument("--tactical-max-output-tokens", type=int)
    benchmark.add_argument("--tactical-constrained-decoding", action=argparse.BooleanOptionalAction,
                           default=None)
    benchmark.add_argument("--analysis-model", default=DEFAULT_ANALYSIS_MODEL)
    benchmark.add_argument("--analysis-reasoning", default=DEFAULT_ANALYSIS_REASONING)
    benchmark.add_argument("--analysis-timeout-s", type=int, default=720)
    benchmark.add_argument("--reference", action="append", type=Path, default=[])
    analyze = sub.add_parser("analyse", help="analyse existing benchmark artifacts without replaying gameplay")
    analyze.add_argument("artifacts", type=Path)
    analyze.add_argument("--model", default=DEFAULT_ANALYSIS_MODEL)
    analyze.add_argument("--reasoning", default=DEFAULT_ANALYSIS_REASONING)
    analyze.add_argument("--timeout-s", type=int, default=720)
    analyze.add_argument("--reference", action="append", type=Path, default=[])
    for command in (benchmark, analyze):
        command.add_argument('--total-investigation-budget-s', type=int, default=staged.DEFAULT_TOTAL_INVESTIGATION_BUDGET_S)
        command.add_argument('--issue-timeout-s', type=int, default=staged.DEFAULT_ISSUE_TIMEOUT_S,
                             help='wall-clock limit for each independent issue investigation')
        command.add_argument('--max-issues', type=int, default=4)
        command.add_argument('--refresh-classification', action='store_true')
        command.add_argument('--rerun-issue', action='append', default=[])
        command.add_argument('--report-label', help='write a separate report and investigation directory')
        command.add_argument('--threshold', action='append', default=[], metavar='CHECK=VALUE',
                             help='override a deterministic check threshold')
    return parser


def _analyse_with_log(artifacts: Path, *, references: list[Path], model: str,
                      reasoning: str, timeout_s: int, log_path: Path, **options):
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("w", encoding="utf-8") as log, redirect_stdout(log), redirect_stderr(log):
        return analyse_artifacts(artifacts, references=references, model=model,
            reasoning=reasoning, timeout_s=timeout_s, **options)


def _analyse_with_sysout_log(artifacts: Path, **options):
    """Run ABTI analysis with wall-clock timing on the caller's stdout."""
    started_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    started = time.perf_counter()
    print(f"ABTI analysis START | {started_at} | {artifacts}", flush=True)
    try:
        return _analyse_with_log(artifacts, **options)
    finally:
        ended_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
        elapsed_s = time.perf_counter() - started
        print(f"ABTI analysis END | {ended_at} | elapsed={elapsed_s:.2f}s", flush=True)


def _merge_extended_results(official: dict, ds01: dict, ds_cases: list[tuple[str, str]],
                            threads: int, duration_s: int) -> dict:
    """Combine official and DS-01 episode rows while retaining their group identities."""
    from catalog.tasks import load_task
    from gca.gga import OFFICIAL_GAME_ORDER

    official_runs = official.get("runs", [])
    ds_rows = ds01.get("tasks", [])
    ds_by_seed: dict[int, dict[tuple[str, str], dict]] = {}
    for row in ds_rows:
        ds_by_seed.setdefault(int(row.get("seed", 67)), {})[(row["game_id"], row["task_id"])] = row
    merged_runs = []
    game_count = len(OFFICIAL_GAME_ORDER) + len(ds_cases)
    for index, official_run in enumerate(official_runs):
        seed = int(official_run.get("seed", 67 + index))
        ds_seed = 67 + index
        game_rows = [dict(row) for row in official_run.get("games", [])]
        for game_id, task_id in ds_cases:
            source = (ds_by_seed.get(ds_seed, {}).get((game_id, task_id)) or
                      ds_by_seed.get(seed, {}).get((game_id, task_id)))
            source = source or {}
            task = load_task(game_id, task_id)
            normalized = source.get("normalized_score")
            game_rows.append({
                "game_id": game_id, "task_id": task_id, "title": game_id,
                "status": "complete" if source.get("execution_status") == "complete" else "error",
                "raw_score": source.get("score"),
                "normalized_score": (float(normalized) / 100.0 if isinstance(normalized, (int, float)) else None),
                "score_estimated": False, "score_source": "registered_task_evaluator",
                "task_completed": source.get("task_completed"), "outcome": source.get("outcome"),
                "duration_s": source.get("duration_s"),
                "model_calls": (source.get("model_metrics") or {}).get("calls", 0),
                "tokens": (source.get("model_metrics") or {}).get("tokens", {}),
                "execution_errors": int(source.get("execution_status") != "complete"),
                "decision_timeouts": 0,
                "normalization": {"start": task.task_start_score_field,
                                  "target": task.task_target_score_field},
                "recording": source.get("recording", {}), "error": source.get("error"),
            })
        run_aggregate = (sum(float(row["normalized_score"])
                             for row in game_rows
                             if isinstance(row.get("normalized_score"), (int, float))
                             and math.isfinite(row["normalized_score"])) / game_count
                         if game_count else None)
        merged_runs.append({**official_run, "games": game_rows, "aggregate_score": run_aggregate})
    games = list(OFFICIAL_GAME_ORDER) + [game_id for game_id, _ in ds_cases]
    group_rows = {"official_four": [], "ds01_ten": [], "all_selected": []}
    for run in merged_runs:
        by_id = {row["game_id"]: row for row in run["games"]}
        group_rows["official_four"].append([by_id[g] for g in OFFICIAL_GAME_ORDER if g in by_id])
        group_rows["ds01_ten"].append([by_id[g] for g, _ in ds_cases if g in by_id])
        group_rows["all_selected"].append([by_id[g] for g in games if g in by_id])
    def group_summary(rows_by_run):
        rows = [row for run in rows_by_run for row in run]
        scored = [row for row in rows if isinstance(row.get("raw_score"), (int, float))
                  and math.isfinite(row["raw_score"])
                  and isinstance(row.get("normalized_score"), (int, float))
                  and math.isfinite(row["normalized_score"])]
        return {"attempted": len(rows), "scored": len(scored),
                "coverage": len(scored) / len(rows) if rows else 0.0,
                "mean_normalized_score": (sum(float(row["normalized_score"])
                    if isinstance(row.get("normalized_score"), (int, float)) and math.isfinite(row["normalized_score"])
                    else 0.0 for row in rows) / len(rows) if rows else None),
                "mean_scored_normalized_score": (sum(row["normalized_score"] for row in scored) / len(scored)
                                                 if scored else None)}
    base_config = dict(official.get("config") or {})
    base_config.update({"benchmark_scope": "extended_14_game", "games": games,
        "threads": threads, "ds01_task_ids": {game: task for game, task in ds_cases},
        "benchmark_groups": {key: group_summary(value) for key, value in group_rows.items()},
        "ds01_normalization": {game: {"task_id": task,
            "start": load_task(game, task).task_start_score_field,
            "target": load_task(game, task).task_target_score_field} for game, task in ds_cases},
        "duration_s_per_game": duration_s, "runs": len(merged_runs),
        "runtime_by_group": {"official_four": "official_gga_runner", "ds01_ten": "registered_task_evaluator"}})
    total_rows = [row for run in merged_runs for row in run["games"]]
    scored_rows = [row for row in total_rows if isinstance(row.get("raw_score"), (int, float))
                   and math.isfinite(row["raw_score"])
                   and isinstance(row.get("normalized_score"), (int, float))
                   and math.isfinite(row["normalized_score"])]
    return {"schema_version": 2, "status": "complete" if all(
            len(run["games"]) == len(games) and all(row.get("status") == "complete" for row in run["games"])
            for run in merged_runs) else "partial",
        "config": base_config, "runs": merged_runs,
        "aggregate_score": (sum(run["aggregate_score"] for run in merged_runs) / len(merged_runs)
                            if merged_runs else None),
        "scoring_coverage": {"scored": len(scored_rows), "total": len(total_rows)},
        "group_aggregates": base_config["benchmark_groups"],
        "metrics": {"model_calls": sum(int(row.get("model_calls", 0) or 0) for row in total_rows),
                    "execution_errors": sum(int(row.get("execution_errors", 0) or 0) for row in total_rows),
                    "decision_timeouts": sum(int(row.get("decision_timeouts", 0) or 0) for row in total_rows)}}


def _extended_markdown(results: dict) -> str:
    lines = ["# Extended 14-game ABTI Benchmark", "",
        f"- Status: `{results['status']}`", f"- Threads: `{results['config']['threads']}`",
        f"- Aggregate score: `{results['aggregate_score']}`", "", "## Group coverage", "",
        "| Group | Scored | Attempted | Coverage | Mean normalized score |", "|---|---:|---:|---:|---:|"]
    for group, values in results["group_aggregates"].items():
        lines.append(f"| {group} | {values['scored']} | {values['attempted']} | {values['coverage']:.3f} | {values['mean_normalized_score']} |")
    lines.extend(["", "## Game scores", "", "| Game | Task | Raw | Normalized | Status |", "|---|---|---:|---:|---|"])
    for run in results["runs"]:
        for row in run["games"]:
            lines.append(f"| {row['game_id']} | {row.get('task_id', '—')} | {row.get('raw_score')} | {row.get('normalized_score')} | {row.get('status')} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command == "benchmark" and args.list_games:
        games = load_practice_games()
        for game_id in OFFICIAL_GAME_ORDER:
            print(f"{game_id}\t{games[game_id].title}")
        return 0
    if args.total_investigation_budget_s <= 0 or args.issue_timeout_s <= 0 or args.max_issues < 0:
        raise ValueError('investigation budgets and issue timeout must be positive; max issues must be nonnegative')
    thresholds = {}
    for entry in args.threshold:
        name, separator, value = entry.partition('=')
        if not separator or not name:
            raise ValueError(f'invalid threshold {entry!r}; expected CHECK=VALUE')
        thresholds[name] = float(value)
    options = dict(thresholds=thresholds or None, issue_timeout_s=args.issue_timeout_s,
                   total_budget_s=args.total_investigation_budget_s, max_issues=args.max_issues,
                   refresh_classification=args.refresh_classification, rerun_issues=tuple(args.rerun_issue),
                   report_label=args.report_label)
    if args.command == "benchmark":
        args.version = resolve_registered_version(args.agent, args.version)
        profile = _version_execution_profile(args.version)
        if args.gamescaling_max_tokens is None:
            args.gamescaling_max_tokens = profile.get("starter_gamescaling_max_tokens", 512)
        if args.gamescaling_timeout_s is None:
            args.gamescaling_timeout_s = profile.get("starter_gamescaling_timeout_s", 30.0)
        if args.extended and args.games:
            raise SystemExit("--games cannot be combined with --extended")
        if args.runs <= 0:
            raise ValueError("--runs must be positive")
        if args.agent in {"lumine2", "lumine2-cpu", "gamescaling", "gcastarter"} and args.extended:
            raise SystemExit(f"--agent {args.agent} supports only the official GGA practice games")
        if args.agent in {"lumine2", "lumine2-cpu", "gamescaling", "gcastarter"} and args.runtime != "official":
            raise SystemExit(f"--agent {args.agent} requires the official GGA runtime")
        if args.lumine2_max_tokens <= 0 or args.lumine2_timeout_s <= 0:
            raise SystemExit("--lumine2-max-tokens and --lumine2-timeout-s must be positive")
        if (args.gamescaling_max_tokens <= 0 or args.gamescaling_timeout_s <= 0 or
                args.gamescaling_history_len < 0):
            raise SystemExit("GameScaling token/timeout values must be positive and history length nonnegative")
        run_id = args.run_id or _default_run_id()
        output = (args.output or ROOT / "data" / "experiments" / args.version / run_id).resolve()
        official_output = output
        reasoning_effort = "low" if args.version == "V8.1e" else "medium"
        starter_architecture = _version_execution_profile(args.version).get(
            "starter_architecture") if args.agent == "gcastarter" else None
        gcastarter_backend = args.gcastarter_backend or (
            "gamescaling" if starter_architecture == "target_v4" else "codex_app_server")
        command = [sys.executable, "-m", "gca.benchmark", "--suite", "gga-practice", "--agent", args.agent,
            "--model", "gpt-6-luna", "--reasoning-effort", reasoning_effort, "--seed", "67", "--runs", str(args.runs),
            "--duration-s", str(args.duration), "--benchmark-version", args.version, "--output", str(official_output),
            "--run-id", run_id, "--artifact-profile", args.artifact_profile,
            "--runtime", args.runtime]
        if args.agent in {"lumine2", "lumine2-cpu"}:
            command.extend(["--lumine2-model", args.lumine2_model,
                "--lumine2-max-tokens", str(args.lumine2_max_tokens),
                "--lumine2-timeout-s", str(args.lumine2_timeout_s)])
            if args.lumine2_instruction is not None:
                command.extend(["--lumine2-instruction", args.lumine2_instruction])
            if args.lumine2_api_url:
                command.extend(["--model-endpoint", args.lumine2_api_url])
        if args.agent in {"gamescaling", "gcastarter"}:
            gamescaling_model = args.gamescaling_model or (
                "gpt-6-luna" if args.agent == "gcastarter" and
                gcastarter_backend == "codex_app_server" else "gamescaling")
            command.extend(["--gamescaling-model", gamescaling_model,
                "--gamescaling-max-tokens", str(args.gamescaling_max_tokens),
                "--gamescaling-timeout-s", str(args.gamescaling_timeout_s),
                "--gamescaling-history-len", str(args.gamescaling_history_len)])
            if args.agent == "gcastarter":
                command.extend(["--gcastarter-backend", gcastarter_backend])
                command.extend(["--strategic-prompt", args.strategic_prompt,
                    "--reasoning", args.reasoning, "--max-words", str(args.max_words),
                    "--llm-freq", str(args.llm_freq), "--sample-freq", str(args.sample_freq),
                    "--llm-img", str(args.llm_img), "--wait-llm-call",
                    str(args.wait_llm_call)])
                if args.qwen4:
                    command.append("--qwen4")
            if args.gamescaling_api_url:
                command.extend(["--gamescaling-api-url", args.gamescaling_api_url])
        if args.extended:
            selected_games = (*OFFICIAL_GAME_ORDER, *load_ds01_games().keys())
            command.extend(["--games", ",".join(selected_games)])
            if args.runtime != "official":
                raise SystemExit("--extended requires the official GGA runtime")
        elif args.games:
            selected_games = tuple(dict.fromkeys(
                value.strip() for value in args.games.split(",") if value.strip()))
            known_games = set(OFFICIAL_GAME_ORDER)
            unknown_games = set(selected_games) - known_games
            if not selected_games:
                raise SystemExit("--games must contain at least one official GGA game ID")
            if unknown_games:
                raise SystemExit(f"Unknown GGA practice games: {', '.join(sorted(unknown_games))}")
            command.extend(["--games", ",".join(selected_games)])
        command.extend(["--workers", str(args.threads)])
        if args.debug:
            command.append("--abti-debug")
        if args.html:
            command.append("--html")
        if args.hybrid_config:
            command.extend(["--hybrid-config", args.hybrid_config])
        if args.objective_reward_mode is not None:
            command.extend(["--objective-reward-mode", args.objective_reward_mode])
        for field in CAPABILITY_FIELDS:
            capability = field.replace("_", "-")
            value = getattr(args, field)
            if value is not None:
                command.append(("--" if value else "--no-") + capability)
        for option, value in (("--tactical-model", args.tactical_model),
                              ("--tactical-endpoint", args.tactical_endpoint),
                              ("--tactical-server-interpreter", args.tactical_server_interpreter),
                              ("--tactical-precision", args.tactical_precision),
                              ("--tactical-timeout-s", args.tactical_timeout_s),
                              ("--tactical-startup-timeout-s", args.tactical_startup_timeout_s),
                              ("--tactical-max-image", args.tactical_max_image),
                              ("--tactical-response-mode", args.tactical_response_mode),
                              ("--tactical-max-visual-crops", args.tactical_max_visual_crops),
                              ("--tactical-max-output-tokens", args.tactical_max_output_tokens)):
            if value is not None:
                command.extend([option, str(value)])
        if args.tactical_adaptive_visual_input is not None:
            command.append("--tactical-adaptive-visual-input" if args.tactical_adaptive_visual_input
                           else "--no-tactical-adaptive-visual-input")
        if args.tactical_constrained_decoding is not None:
            command.append("--tactical-constrained-decoding" if args.tactical_constrained_decoding
                           else "--no-tactical-constrained-decoding")
        progress_lines: list[str] = []
        output.parent.mkdir(parents=True, exist_ok=True)
        with (output.parent / f"{output.name}.benchmark.log").open("w", encoding="utf-8") as process_log:
            process = subprocess.Popen(command, cwd=ROOT, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace",
                bufsize=1)
            assert process.stdout is not None
            for line in process.stdout:
                process_log.write(line)
                process_log.flush()
                if (" | " in line or line.startswith("Benchmark ") or
                        line.startswith("Progress:") or re.match(r"^\[\d+/\d+\]\s", line)):
                    progress_lines.append(line)
                    print(line, end="", flush=True)
            returncode = process.wait()
        done = subprocess.CompletedProcess(command, returncode)
        benchmark_output = (output.parent / f"{output.name}.benchmark.log").read_text(encoding="utf-8")
        if done.returncode:
            failure_log = output.parent / f"{output.name}.benchmark.log"
            failure_log.parent.mkdir(parents=True, exist_ok=True)
            failure_log.write_text(benchmark_output, encoding="utf-8")
            print(f"ABTI benchmark failed (exit {done.returncode}); details: {failure_log}", file=sys.stderr)
            return done.returncode
        config_path = official_output / "config.json"
        if config_path.is_file():
            config = json.loads(config_path.read_text(encoding="utf-8"))
            profile = Path(config.get("model_profile_path") or "")
            if profile.is_file():
                archived = official_output / "abti" / "model_profile.yaml"
                archived.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(profile, archived)
                config["model_profile_artifact"] = str(archived.relative_to(official_output))
                config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
        if args.extended:
            result_path = output / "results.json"
            results = json.loads(result_path.read_text(encoding="utf-8"))
            results["benchmark_scope"] = "extended_14_game"
            results["config"]["benchmark_scope"] = "extended_14_game"
            result_path.write_text(json.dumps(results, indent=2, allow_nan=False) + "\n", encoding="utf-8")
            config_path.write_text(json.dumps(results["config"], indent=2) + "\n", encoding="utf-8")
        refs = args.reference or _references(args.version, duration_s=args.duration)
        (output / "abti").mkdir(parents=True, exist_ok=True)
        (output / "abti" / "benchmark.log").write_text(benchmark_output, encoding="utf-8")
        data = _analyse_with_sysout_log(output, references=refs, model=args.analysis_model,
            reasoning=args.analysis_reasoning, timeout_s=args.analysis_timeout_s,
            log_path=output / "abti" / "investigation.log", **options)
        print(f"ABTI analysis DONE | status={data['investigation']['status']}", flush=True)
    else:
        refs = args.reference or _references(exclude=args.artifacts)
        data = _analyse_with_sysout_log(args.artifacts, references=refs, model=args.model,
            reasoning=args.reasoning, timeout_s=args.timeout_s,
            log_path=args.artifacts / "abti" / "investigation.log", **options)
    print(f"ABTI complete | {data['artifact_directory']} | config {data['configuration_validity']} | "
          f"{len(data['checks'])} checks | investigation {data['investigation']['status']} | "
          "reports: benchmark-report.md, trace-analysis.md, improvements.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
