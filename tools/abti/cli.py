"""Run a standard GGA benchmark and concise ABTI analysis."""
from __future__ import annotations

import argparse
from contextlib import redirect_stderr, redirect_stdout
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from .analysis import (DEFAULT_ANALYSIS_MODEL, DEFAULT_ANALYSIS_REASONING,
                       _artifact_exists, _read_json, analyse_artifacts)
from gca.gga_benchmark import DEFAULT_CURRENT_VERSION
from gca.gga import OFFICIAL_GAME_ORDER, load_practice_games

ROOT = Path(__file__).resolve().parents[2]


def _positive_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("duration must be a positive integer number of seconds") from exc
    if parsed <= 0:
        raise argparse.ArgumentTypeError("duration must be a positive integer number of seconds")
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
    benchmark.add_argument("--version", default=DEFAULT_CURRENT_VERSION,
                           help=f"development benchmark version (default: {DEFAULT_CURRENT_VERSION})")
    benchmark.add_argument("--runs", type=int, default=1,
                           help="number of benchmark repetitions (default: 1)")
    benchmark.add_argument("--duration", type=_positive_int, default=300,
                           help="episode duration in seconds (positive integer; default: 300)")
    benchmark.add_argument("--games", help="comma-separated official GGA game IDs; defaults to all four")
    benchmark.add_argument("--list-games", action="store_true",
                           help="list official GGA game IDs and names, then exit")
    benchmark.add_argument("--artifact-profile", choices=("lean", "diagnostic"), default="lean",
                           help="artifact volume and screenshot retention policy (default: lean)")
    benchmark.add_argument("--runtime", choices=("official", "legacy"), default="official",
                           help="game execution runtime (official Kaggle runtime is the default)")
    benchmark.add_argument("--run-id", help="artifact directory name; defaults to UTC YYYYMMDD_HHMM")
    benchmark.add_argument("--output", type=Path, help="explicit artifact directory")
    benchmark.add_argument("--hybrid-config", help="execution profile override, if supported by the runner")
    benchmark.add_argument("--objective-reward-mode", choices=("disabled", "observe", "learn", "coach"),
                           default=None, help="objective reward pipeline mode")
    for capability in ("entity-discovery", "entity-tracking", "dynamic-cpu-candidates",
                       "semantic-learning", "reusable-behaviors", "productive-persistence",
                       "mechanics-experiments", "continuous-capture", "slow-llm", "tactical-vlm"):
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
        command.add_argument('--total-investigation-budget-s', type=int, default=900)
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


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command == "benchmark" and args.list_games:
        games = load_practice_games()
        for game_id in OFFICIAL_GAME_ORDER:
            print(f"{game_id}\t{games[game_id].title}")
        return 0
    if args.total_investigation_budget_s <= 0 or args.max_issues < 0:
        raise ValueError('investigation budget must be positive and max issues nonnegative')
    thresholds = {}
    for entry in args.threshold:
        name, separator, value = entry.partition('=')
        if not separator or not name:
            raise ValueError(f'invalid threshold {entry!r}; expected CHECK=VALUE')
        thresholds[name] = float(value)
    options = dict(thresholds=thresholds or None, total_budget_s=args.total_investigation_budget_s, max_issues=args.max_issues,
                   refresh_classification=args.refresh_classification, rerun_issues=tuple(args.rerun_issue),
                   report_label=args.report_label)
    if args.command == "benchmark":
        if args.runs <= 0:
            raise ValueError("--runs must be positive")
        run_id = args.run_id or _default_run_id()
        output = (args.output or ROOT / "data" / "experiments" / args.version / run_id).resolve()
        reasoning_effort = "low" if args.version == "V8.1e" else "medium"
        command = [sys.executable, "-m", "gca.benchmark", "--suite", "gga-practice", "--agent", "hybrid",
            "--model", "gpt-6-luna", "--reasoning-effort", reasoning_effort, "--seed", "67", "--runs", str(args.runs),
            "--duration-s", str(args.duration), "--benchmark-version", args.version, "--output", str(output),
            "--run-id", run_id, "--artifact-profile", args.artifact_profile,
            "--runtime", args.runtime]
        if args.games:
            selected_games = tuple(dict.fromkeys(
                value.strip() for value in args.games.split(",") if value.strip()))
            known_games = set(OFFICIAL_GAME_ORDER)
            unknown_games = set(selected_games) - known_games
            if not selected_games:
                raise SystemExit("--games must contain at least one official GGA game ID")
            if unknown_games:
                raise SystemExit(f"Unknown GGA practice games: {', '.join(sorted(unknown_games))}")
            command.extend(["--games", ",".join(selected_games)])
        if args.hybrid_config:
            command.extend(["--hybrid-config", args.hybrid_config])
        if args.objective_reward_mode is not None:
            command.extend(["--objective-reward-mode", args.objective_reward_mode])
        for capability in ("entity-discovery", "entity-tracking", "dynamic-cpu-candidates",
                           "semantic-learning", "reusable-behaviors", "productive-persistence",
                           "mechanics-experiments", "continuous-capture", "slow-llm", "tactical-vlm"):
            value = getattr(args, capability.replace("-", "_"))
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
                if ((line.startswith("[") and "] " in line and ":" in line) or
                        (line.startswith("  ") and "steps=" in line and "score=" in line)):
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
        config_path = output / "config.json"
        if config_path.is_file():
            config = json.loads(config_path.read_text(encoding="utf-8"))
            profile = Path(config.get("model_profile_path") or "")
            if profile.is_file():
                archived = output / "abti" / "model_profile.yaml"
                archived.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(profile, archived)
                config["model_profile_artifact"] = str(archived.relative_to(output))
                config_path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
        refs = args.reference or _references(args.version, duration_s=args.duration)
        (output / "abti").mkdir(parents=True, exist_ok=True)
        (output / "abti" / "benchmark.log").write_text(benchmark_output, encoding="utf-8")
        data = _analyse_with_log(output, references=refs, model=args.analysis_model,
            reasoning=args.analysis_reasoning, timeout_s=args.analysis_timeout_s,
            log_path=output / "abti" / "investigation.log", **options)
    else:
        refs = args.reference or _references(exclude=args.artifacts)
        data = _analyse_with_log(args.artifacts, references=refs, model=args.model,
            reasoning=args.reasoning, timeout_s=args.timeout_s,
            log_path=args.artifacts / "abti" / "investigation.log", **options)
    print(f"ABTI complete | {data['artifact_directory']} | config {data['configuration_validity']} | "
          f"{len(data['checks'])} checks | investigation {data['investigation']['status']} | "
          "reports: benchmark-report.md, trace-analysis.md, improvements.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
