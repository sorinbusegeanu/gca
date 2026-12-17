"""Run the four-game notebook-derived GCA Starter baseline."""

from __future__ import annotations

import argparse
import asyncio
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timezone
import io
import json
import math
from pathlib import Path
import sys
import shutil
import zipfile

from gca.benchmark import parser as benchmark_parser
from gca.gga import OFFICIAL_GAME_ORDER, aggregate_gga_scores
from gca.gga_benchmark import run_gga_benchmark


ROOT = Path(__file__).resolve().parents[1]
VERSION = "V1.3.0"
BENCHMARK_VERSION = "V1.3.0-GCA-Starter"
MODEL_NAMES = {
    "gamescaling": "gamescaling",
    "qwen3.5-0.8B": "Qwen/Qwen3.5-0.8B",
    "codex": "gpt-6-luna",
}


def score_line(row: dict) -> str:
    raw = row.get("raw_score")
    normalized = row.get("normalized_score")
    raw_text = "N/A" if raw is None else str(raw)
    normalized_text = "N/A" if normalized is None else f"{float(normalized):.6f}"
    return f"{row['game_id']} raw={raw_text} normalized={normalized_text}"


def response_time_p99(latencies: list[float]) -> float | None:
    """Return nearest-rank P99 for model request round-trip samples."""
    values = sorted(float(value) for value in latencies
        if isinstance(value, (int, float)) and math.isfinite(value) and value >= 0)
    if not values:
        return None
    return values[min(len(values) - 1, math.ceil(len(values) * 0.99) - 1)]


def game_start_line(game_name: str) -> str:
    timestamp = datetime.now().astimezone().strftime("%H:%M:%S")
    return f"{timestamp} starting {game_name}"


def _positive_seconds(value: str) -> float:
    try:
        seconds = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("duration must be a positive number of seconds") from exc
    if not math.isfinite(seconds) or seconds <= 0:
        raise argparse.ArgumentTypeError("duration must be a positive number of seconds")
    return seconds


def _argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=tuple(MODEL_NAMES), default="gamescaling",
        help="inference backend/model: gamescaling, qwen3.5-0.8B, or codex (GPT-6-Luna medium)")
    parser.add_argument("--use-agent57", action="store_true",
        help="enable the optional score-driven adaptive strategy controller")
    parser.add_argument("--debug", action="store_true",
        help="asynchronously collect correlated gameplay evidence and archive it after the run")
    parser.add_argument("--duration", type=_positive_seconds, default=300.0, metavar="SECONDS",
        help="gameplay duration for each game, in seconds (default: 300)")
    return parser


def _publish_debug_artifacts(output: Path, run_id: str, stdout_lines: list[str]) -> None:
    dump_root = output / "gcastarter_debug"
    archive = output / "gcastarter_debug.zip"
    _import_debug_trace_events(output, dump_root)
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zipped:
        for path in sorted(dump_root.rglob("*")) if dump_root.is_dir() else ():
            if path.is_file():
                zipped.write(path, path.relative_to(dump_root))
    sysout = "\n".join(stdout_lines) + ("\n" if stdout_lines else "")
    sysout_path = output / "sysout.md"
    sysout_path.write_text(sysout, encoding="utf-8")
    abti_root = ROOT / "abti"
    abti_root.mkdir(parents=True, exist_ok=True)
    target = abti_root / f"{run_id}--{BENCHMARK_VERSION}"
    suffix = 2
    while target.exists() and any(target.iterdir()):
        target = abti_root / f"{run_id}--{BENCHMARK_VERSION}-{suffix}"
        suffix += 1
    target.mkdir(parents=True, exist_ok=True)
    shutil.copy2(archive, target / archive.name)
    shutil.copy2(sysout_path, target / sysout_path.name)


def _import_debug_trace_events(output: Path, dump_root: Path) -> None:
    """Copy authoritative post-run execution and evaluator events into each debug episode."""
    wanted = {"action.execution", "action.execution_feedback", "evaluator.score",
        "gamescaling.arbitration", "gcastarter.adaptive_strategy", "agent.decision",
        "gcastarter.score_observation", "model.request.created", "model.response"}
    episode_dirs: dict[str, Path] = {}
    known_ids: dict[Path, set[str]] = {}
    proposal_ids: dict[Path, dict[str, str]] = {}
    for trace_path in sorted((output / "episodes").rglob("trace.jsonl")):
        for line in trace_path.read_text(encoding="utf-8").splitlines():
            try:
                source = json.loads(line)
            except json.JSONDecodeError:
                continue
            event_type = source.get("event_type")
            if event_type not in wanted:
                continue
            game_id = str(source.get("game_id") or "game")
            episode_dir = episode_dirs.get(game_id)
            if episode_dir is None:
                episode_dir = next(iter(sorted(dump_root.glob(f"*_{game_id}"))), None)
            if episode_dir is None:
                continue
            episode_dirs[game_id] = episode_dir
            episode_dir.mkdir(parents=True, exist_ok=True)
            payload = source.get("payload") if isinstance(source.get("payload"), dict) else {}
            correlations = source.get("correlations") if isinstance(source.get("correlations"), dict) else {}
            observation_id = (correlations.get("observation_id") or
                correlations.get("pre_action_observation_id") or payload.get("observation_id") or
                payload.get("pre_action_observation_id"))
            action_id = payload.get("execution_id") or correlations.get("execution_id")
            payload = dict(payload)
            if action_id:
                payload.setdefault("action_id", action_id)
            if observation_id:
                payload.setdefault("observation_id", observation_id)
            if event_type in {"action.execution", "action.execution_feedback"} and observation_id:
                if episode_dir not in proposal_ids:
                    correlated: dict[str, str] = {}
                    proposal_path = episode_dir / "events.jsonl"
                    if proposal_path.exists():
                        for previous_line in proposal_path.read_text(encoding="utf-8").splitlines():
                            try:
                                previous = json.loads(previous_line)
                            except json.JSONDecodeError:
                                continue
                            if previous.get("event_type") == "action.proposed":
                                obs = previous.get("observation_id")
                                aid = previous.get("action_id")
                                if obs and aid:
                                    correlated[str(obs)] = str(aid)
                    proposal_ids[episode_dir] = correlated
                if observation_id in proposal_ids[episode_dir]:
                    payload["proposed_action_id"] = proposal_ids[episode_dir][str(observation_id)]
            payload["source_trace_event_id"] = source.get("event_id")
            event = {"schema_version": 1, "event_id": source.get("event_id") or
                __import__("uuid").uuid4().hex, "event_type": event_type,
                "episode_id": source.get("episode_id"), "game_id": game_id,
                "elapsed_s": source.get("elapsed_gameplay_s"),
                "timestamp_monotonic": source.get("timestamp_monotonic"),
                "observation_id": observation_id, "action_id": action_id,
                "request_id": correlations.get("request_id"), "payload": payload}
            events_path = episode_dir / "events.jsonl"
            if events_path not in known_ids:
                existing_ids = set()
                if events_path.exists():
                    for item in events_path.read_text(encoding="utf-8").splitlines():
                        try:
                            existing_ids.add(json.loads(item).get("event_id"))
                        except json.JSONDecodeError:
                            continue
                known_ids[events_path] = existing_ids
            if event["event_id"] in known_ids[events_path]:
                continue
            with events_path.open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(event, ensure_ascii=False, separators=(",", ":"),
                                        default=str) + "\n")
            known_ids[events_path].add(event["event_id"])
    for manifest_path in dump_root.rglob("manifest.json"):
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            events_path = manifest_path.parent / "events.jsonl"
            if events_path.exists():
                manifest["event_count"] = sum(1 for _ in events_path.open(encoding="utf-8"))
            manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                                     encoding="utf-8")
        except (OSError, json.JSONDecodeError):
            continue


def main(argv: list[str] | None = None) -> int:
    cli = _argument_parser().parse_args(argv)
    run_id = datetime.now(timezone.utc).strftime("gcastarter-%Y%m%dT%H%M%SZ")
    output = ROOT / "data" / "experiments" / "GCA-Starter" / VERSION / run_id
    args = benchmark_parser().parse_args([
        "--suite", "gga-practice", "--runtime", "official", "--agent", "gcastarter",
        "--games", ",".join(OFFICIAL_GAME_ORDER), "--duration-s", str(cli.duration), "--seed", "67",
        "--runs", "1", "--benchmark-version", BENCHMARK_VERSION, "--artifact-profile", "lean",
        "--gamescaling-model", MODEL_NAMES[cli.model],
        "--gcastarter-backend", "codex_app_server" if cli.model == "codex" else "gamescaling",
        "--run-id", run_id, "--output", str(output),
    ])
    args.use_agent57 = cli.use_agent57
    output_stream = sys.stdout
    args.gcastarter_debug = cli.debug
    stdout_lines: list[str] = []
    def emit_stdout(line: str) -> None:
        stdout_lines.append(line)
        print(line, file=output_stream, flush=True)
    args.gcastarter_game_started_callback = lambda game_name: emit_stdout(
        game_start_line(str(game_name)))
    captured_stdout, captured_stderr = io.StringIO(), io.StringIO()
    try:
        with redirect_stdout(captured_stdout), redirect_stderr(captured_stderr):
            status = asyncio.run(run_gga_benchmark(args))
    except KeyboardInterrupt:
        print("GCA Starter run interrupted", file=sys.stderr)
        return 130
    except Exception as exc:
        detail = captured_stderr.getvalue().strip()
        if detail:
            print(detail, file=sys.stderr)
        print(f"{type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

    results_path = output / "results.json"
    try:
        result = json.loads(results_path.read_text(encoding="utf-8"))
        games = result["runs"][0]["games"]
    except (OSError, KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
        print(f"Could not read benchmark scores from {results_path}: {exc}", file=sys.stderr)
        return 1
    by_id = {row.get("game_id"): row for row in games}
    overall_score = result.get("aggregate_score")
    if (not isinstance(overall_score, (int, float)) or isinstance(overall_score, bool) or
            not math.isfinite(float(overall_score))):
        overall_score = aggregate_gga_scores({game_id:
            by_id.get(game_id, {}).get("normalized_score") for game_id in OFFICIAL_GAME_ORDER})
    response_latencies = [value for row in games
        for value in (row.get("model_response_latency_s") or ())]
    for game_id in OFFICIAL_GAME_ORDER:
        row = by_id.get(game_id)
        if row is None:
            row = {"game_id": game_id, "raw_score": None, "normalized_score": None}
        emit_stdout(score_line(row))
        if row.get("status") == "error" or row.get("error"):
            print(f"{game_id}: {row.get('error') or row.get('status')}", file=sys.stderr)
    emit_stdout("overall normalized score=N/A" if overall_score is None else
        f"overall normalized score={float(overall_score):.6f}")
    p99 = response_time_p99(response_latencies)
    emit_stdout("model_response_time_p99=N/A" if p99 is None else
        f"model_response_time_p99={p99:.6f}s")
    if cli.debug:
        try:
            _publish_debug_artifacts(output, run_id, stdout_lines)
        except Exception as exc:
            print(f"Could not publish GCA Starter debug artifacts: {type(exc).__name__}: {exc}",
                  file=sys.stderr)
            return 1
    error_status = any(by_id.get(game_id, {}).get("status") == "error"
                       for game_id in OFFICIAL_GAME_ORDER)
    return 1 if error_status or status != 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
