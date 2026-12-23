"""Run GCA Starter V2 through the official GGA runtime and evaluator."""

from __future__ import annotations

import argparse
import asyncio
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timezone
import io
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import shutil
import statistics
import urllib.error
import urllib.request

from gca.gga import OFFICIAL_GAME_ORDER, aggregate_gga_scores
from gca.gga_official_benchmark import run_gcastarter_v2_benchmark
from agents._gcastarter.config import (DebugSettings, EvaluationSettings,
    GcaStarterV2Config, ScriptExecutionSettings, StrategicModelSettings,
    StrategicPromptSettings)


ROOT = Path(__file__).resolve().parents[1]
VERSION = "V3.3.56"
BENCHMARK_VERSION = "V3.3.56-GCA-Starter"
FASTEVAL_GAME_ORDER = ("asteroid_capitalist", "off_line")
MODEL_NAMES = {
    "codex": "gpt-6-luna",
    "qwen3.8": "qwen3.8-27b-iq3-s",
    "qwen4": "qwen4-35b-a3b-compact",
    "glimmer": "glimmer-nvfp4",
}
QWEN38_ENDPOINT = "http://127.0.0.1:30002/v1"
QWEN4_ENDPOINT = "http://127.0.0.1:8080/v1"
GLIMMER_ENDPOINT = QWEN4_ENDPOINT


def score_line(row: dict) -> str:
    raw = row.get("raw_score")
    normalized = row.get("normalized_score")
    raw_text = "N/A" if raw is None else str(raw)
    normalized_text = "N/A" if normalized is None else f"{float(normalized):.6f}"
    return f"{row['game_id']} raw={raw_text} normalized={normalized_text}"


def _make_run_id(now: datetime | None = None) -> str:
    timestamp = (now or datetime.now(timezone.utc)).strftime("%Y%m%d_%H%M%S")
    version_token = "v" + VERSION.removeprefix("V").replace(".", "").lower()
    return f"{version_token}-{timestamp}-gcastarter"


def _average_score_rows(runs: list[dict], game_order: tuple[str, ...], *,
                        expected_runs: int = 5) -> list[dict]:
    """Average only complete game repetitions; incomplete samples never form an average."""
    rows = []
    for game_id in game_order:
        matches = [[game for game in (run.get("games") or [])
                    if isinstance(game, dict) and game.get("game_id") == game_id]
                   for run in runs]
        samples = [games[0] for games in matches if len(games) == 1 and
            games[0].get("status") == "complete" and
            all(isinstance(games[0].get(key), (int, float)) and
                not isinstance(games[0].get(key), bool) and
                math.isfinite(float(games[0][key]))
                for key in ("raw_score", "normalized_score"))]
        averaged: dict[str, Any] = {"game_id": game_id, "status": "complete",
            "sample_count": 0}
        for key in ("raw_score", "normalized_score"):
            values = [float(game[key]) for game in samples]
            averaged[key] = (sum(values) / len(values)
                if values and len(samples) == expected_runs else None)
            if key == "normalized_score":
                averaged["sample_count"] = len(values)
        if len(samples) != expected_runs:
            averaged["status"] = "error"
            averaged["error"] = (f"only {len(samples)}/{expected_runs} successful repetitions; "
                "all runs must contain one complete result with finite raw and normalized scores")
        rows.append(averaged)
    return rows


def response_time_p95(latencies: list[float]) -> float | None:
    """Return nearest-rank P95 for successful model response round-trip samples."""
    values = sorted(float(value) for value in latencies
        if isinstance(value, (int, float)) and math.isfinite(value) and value >= 0)
    if not values:
        return None
    return values[min(len(values) - 1, math.ceil(len(values) * 0.95) - 1)]


def response_time_p50(latencies: list[float]) -> float | None:
    """Return median successful model response round-trip latency."""
    values = [float(value) for value in latencies
        if isinstance(value, (int, float)) and not isinstance(value, bool) and
        math.isfinite(float(value)) and value >= 0]
    return statistics.median(values) if values else None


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


def _positive_frequency_seconds(value: str) -> float:
    try:
        seconds = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("LLM frequency must be a positive number of seconds") from exc
    if not math.isfinite(seconds) or seconds <= 0:
        raise argparse.ArgumentTypeError("LLM frequency must be a positive number of seconds")
    return seconds


def _non_negative_seconds(value: str) -> float:
    try:
        seconds = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("initial wait must be a non-negative number of seconds") from exc
    if not math.isfinite(seconds) or seconds < 0:
        raise argparse.ArgumentTypeError("initial wait must be a non-negative number of seconds")
    return seconds


def _non_negative_integer(value: str) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError) as exc:
        raise argparse.ArgumentTypeError("value must be a non-negative integer") from exc
    if number < 0:
        raise argparse.ArgumentTypeError("value must be a non-negative integer")
    return number


def _positive_integer(value: str) -> int:
    number = _non_negative_integer(value)
    if number < 1:
        raise argparse.ArgumentTypeError("value must be a positive integer")
    return number


def _models_endpoint(base_url: str | None = None) -> str:
    base = (base_url or os.environ.get("GAMESCALING_API_URL") or
        os.environ.get("MODEL_API_URL") or os.environ.get("MODEL_BASE_URL") or
        "http://127.0.0.1:8000/v1").rstrip("/")
    if base.endswith("/chat/completions"):
        base = base[:-len("/chat/completions")]
    return base + "/models" if base.endswith("/v1") else base + "/v1/models"


def _fetch_endpoint_models(base_url: str | None = None) -> tuple[list[str] | None, str | None]:
    """Return model IDs advertised by an OpenAI-compatible endpoint."""
    request = urllib.request.Request(_models_endpoint(base_url), method="GET")
    api_key = os.environ.get("GAMESCALING_API_KEY") or os.environ.get("MODEL_API_KEY")
    if api_key:
        request.add_header("Authorization", f"Bearer {api_key}")
    try:
        with urllib.request.urlopen(request, timeout=5.0) as response:
            body = json.loads(response.read())
    except urllib.error.HTTPError as exc:
        return None, f"model endpoint preflight failed: HTTP {exc.code} from /v1/models"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return None, f"model endpoint preflight failed: {type(exc).__name__}"
    except (json.JSONDecodeError, TypeError, ValueError) as exc:
        return None, f"model endpoint preflight failed: invalid /v1/models response ({type(exc).__name__})"
    if not isinstance(body, dict):
        return None, "model endpoint preflight failed: invalid /v1/models response (object required)"
    entries = body.get("data")
    if not isinstance(entries, list):
        return None, "model endpoint preflight failed: invalid /v1/models response (data list required)"
    available = [item.get("id") for item in entries
                 if isinstance(item, dict) and isinstance(item.get("id"), str)]
    return available, None


def _preflight_available_model(base_url: str | None = None) -> tuple[str | None, str | None]:
    """Resolve the endpoint's first advertised model for flexible local backends."""
    available, error = _fetch_endpoint_models(base_url)
    if error:
        return None, error
    if not available:
        return None, "model endpoint advertises no available models"
    return available[0], None


def _preflight_model(model: str, base_url: str | None = None) -> tuple[bool, str | None]:
    """Verify the endpoint is up and advertises a specific configured model."""
    available, error = _fetch_endpoint_models(base_url)
    if error:
        return False, error
    if model not in available:
        offered = ", ".join(available) if available else "none"
        return False, f"model endpoint does not advertise requested model {model!r}; available: {offered}"
    return True, None


def _argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    backend = parser.add_mutually_exclusive_group()
    backend.add_argument("--model", choices=("codex",), default="codex",
        help="strategic model: GPT-6-Luna through Codex App Server (default)")
    backend.add_argument("--qwen3.8", dest="qwen3_8", action="store_true",
        help="use qwen3.8-27b-iq3-s through http://127.0.0.1:30002/v1")
    backend.add_argument("--qwen4", action="store_true",
        help="use qwen4-35b-a3b-compact through Strata at http://127.0.0.1:8080/v1")
    backend.add_argument("--glimmer", action="store_true",
        help="use Meta Muse-Glimmer 1.5 30B (glimmer-nvfp4) through Strata at http://127.0.0.1:8080/v1")
    parser.add_argument("--cpu", action="store_true",
        help="run CPU script selection only; strategic model settings are inactive")
    parser.add_argument("--reasoning", choices=("off", "low", "medium", "high", "xhigh"),
        default=None, help="reasoning effort (Qwen4: off/low/high/xhigh; Qwen3.8 and Codex: low/medium/high)")
    parser.add_argument("--llm-freq", type=_positive_frequency_seconds, default=10.0,
        metavar="SECONDS", help="seconds between strategic LLM requests (default: 10)")
    parser.add_argument("--wait-llm-call", type=_non_negative_seconds, default=10.0,
        metavar="SECONDS", help="initial delay before the first strategic LLM request (default: 10)")
    parser.add_argument("--max-scripts", type=_non_negative_integer, default=30,
        metavar="COUNT", help="maximum new scripts per strategic response (default: 30)")
    parser.add_argument("--max-words", type=_non_negative_integer, default=300,
        metavar="COUNT", help="maximum cumulative findings words per strategic response (default: 300)")
    parser.add_argument("--train", action="store_true",
        help="train cross-game strategic memory after each game using the same gameplay agent")
    parser.add_argument("--sample-freq", type=_positive_frequency_seconds, default=0.6,
        metavar="SECONDS", help="seconds between strategic screenshots (default: 0.6)")
    parser.add_argument("--llm-img", type=_positive_integer, default=10,
        metavar="COUNT", help="maximum screenshots attached to each strategic LLM request (default: 10)")
    parser.add_argument("--debug", action="store_true",
        help="asynchronously save raw LLM evidence locally and publish summary Markdown to abti")
    parser.add_argument("--ocr-comparison", action="store_true",
        help="run the additional Tesseract comparison workload (requires --debug)")
    parser.add_argument("--ppocr-off", action="store_true",
        help="disable PP-OCR worker processing for this run")
    parser.add_argument("--no-postmortem", action="store_true",
        help="after gameplay, skip post-game analysis and report scores and model response times")
    parser.add_argument("--strategic-prompt", choices=("v1", "v2", "v3", "v4"), default="v1",
        help="V2 strategic prompt variant (default: v1)")
    fast_modes = parser.add_mutually_exclusive_group()
    fast_modes.add_argument("--fasteval", action="store_true",
        help="run Asteroid Capitalist and Off Line once for 100 seconds each (unless --duration overrides)")
    fast_modes.add_argument("--fasteval3", action="store_true",
        help="run the fast-eval games three times and report average scores")
    fast_modes.add_argument("--fasteval5", action="store_true",
        help="run the fast-eval games five times and report average scores")
    fast_modes.add_argument("--eval-start-restart", action="store_true",
        help="run CPU start/restart evaluation on the official game selection; stop after five evaluated recovery opportunities per game or --duration")
    parser.add_argument("--duration", type=_positive_seconds, default=None, metavar="SECONDS",
        help="gameplay duration for each game, in seconds (default: 300; --fasteval: 100)")
    parser.add_argument("--game", choices=OFFICIAL_GAME_ORDER, default=None,
        help="run only one official practice game (overrides the selected suite)")
    return parser


async def _run_training_games(v2_config: GcaStarterV2Config,
                              game_order: tuple[str, ...], output: Path,
                              stdout_lines: list[str]) -> int:
    """Play training games sequentially and consolidate memory between games."""
    model = v2_config.strategic_model
    if model is None:
        raise ValueError("cross-game memory training requires a strategic model")
    from agents._gcastarter.strategic_memory import DEFAULT_MEMORY_PATH
    training_rows = []
    training_root = Path(output) / "training"
    for index, game_id in enumerate(game_order, start=1):
        game_output = training_root / f"{index:02d}-{game_id}"
        evaluation = EvaluationSettings(game_ids=(game_id,),
            duration_s=v2_config.evaluation.duration_s, repetitions=1,
            seed=v2_config.evaluation.seed,
            benchmark_version=v2_config.evaluation.benchmark_version,
            run_id=f"{v2_config.evaluation.run_id}-train-{index:02d}-{game_id}",
            output=game_output, artifact_profile=v2_config.evaluation.artifact_profile,
            no_postmortem=True)
        one_game = GcaStarterV2Config(evaluation=evaluation,
            strategic_model=v2_config.strategic_model,
            strategic_prompt=v2_config.strategic_prompt,
            script_execution=v2_config.script_execution, debug=v2_config.debug)
        print(f"training_game={index}/{len(game_order)} game={game_id}", flush=True)
        status = await run_gcastarter_v2_benchmark(one_game)
        if status != 0:
            raise RuntimeError(f"training gameplay failed for {game_id} with status {status}")
        traces = sorted((game_output / "episodes").glob("*/trace.jsonl"))
        if len(traces) != 1:
            raise RuntimeError(f"expected one trace for training game {game_id}, found {len(traces)}")
        report_path = game_output / "memory-consolidation.json"
        command = [sys.executable, "-m", "tools.gcastarter_memory_training",
            "--trace", str(traces[0]), "--memory", str(DEFAULT_MEMORY_PATH),
            "--report", str(report_path), "--backend", model.backend,
            "--model", model.model_id, "--reasoning", model.reasoning_effort or "medium",
            "--timeout-s", str(model.timeout_s)]
        if model.endpoint:
            command.extend(("--endpoint", model.endpoint))
        completed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
                                   check=False)
        if completed.returncode != 0:
            raise RuntimeError(f"memory consolidation failed after {game_id}: "
                f"{completed.stderr.strip() or completed.stdout.strip()}")
        consolidation = json.loads(report_path.read_text(encoding="utf-8"))
        row = {"game_id": game_id, "gameplay_status": "complete",
            "memory_consolidation": consolidation}
        training_rows.append(row)
        print(f"training_memory={consolidation.get('status')} game={game_id} "
              f"words={consolidation.get('memory_word_count', 'unchanged')}", flush=True)
    manifest = {"version": VERSION, "agent": "same GCA Starter V3 gameplay policy",
        "training_games": training_rows, "memory_path": str(DEFAULT_MEMORY_PATH)}
    training_root.mkdir(parents=True, exist_ok=True)
    (training_root / "training-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    stdout_lines.append(f"training_complete games={len(training_rows)} "
        f"memory={DEFAULT_MEMORY_PATH}")
    return 0


def _publish_run_artifacts(output: Path, run_id: str, stdout_lines: list[str], *,
                           include_debug_evidence: bool = False) -> None:
    if include_debug_evidence:
        dump_root = output / "gcastarter_debug"
        _import_debug_trace_events(output, dump_root)
        _write_ppocr_shadow_report(output)
    sysout = "\n".join(stdout_lines) + ("\n" if stdout_lines else "")
    sysout_path = output / "sysout.md"
    sysout_path.write_text(sysout, encoding="utf-8")
    abti_root = ROOT / "abti"
    abti_root.mkdir(parents=True, exist_ok=True)
    target = abti_root / run_id
    suffix = 2
    while target.exists() and any(target.iterdir()):
        target = abti_root / f"{run_id}-{suffix}"
        suffix += 1
    target.mkdir(parents=True, exist_ok=True)
    summary_files = {
        path for path in output.glob("*.md")
        if path.name in {"results.md", "sysout.md", "start_restart_eval.md"} or
            path.name == "ppocrv5_shadow.md" or
            "summary" in path.name.casefold()
    }
    for summary_path in sorted(summary_files):
        shutil.copy2(summary_path, target / summary_path.name)
    postmortem = output / "postmortem" / "postmortem.md"
    if postmortem.is_file():
        shutil.copy2(postmortem, target / "postmortem.md")
    consolidation = output / "postmortem" / "script_consolidation.md"
    if consolidation.is_file():
        shutil.copy2(consolidation, target / "script_consolidation.md")


def _write_ppocr_shadow_report(output: Path) -> Path:
    """Write aggregate PP-OCR and paired OCR comparison metrics only."""
    root = output / "gcastarter_debug"
    captured: set[tuple[str, str]] = set()
    results: list[tuple[str, Path, dict]] = []
    comparisons: list[tuple[str, dict]] = []
    comparison_errors: list[dict] = []
    score_readings = 0
    score_credits = 0
    for events_path in sorted(root.glob("*/events.jsonl")):
        for line in events_path.read_text(encoding="utf-8").splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            key = (str(event.get("episode_id") or ""),
                   str(event.get("observation_id") or ""))
            if event.get("event_type") == "observation.captured" and key[1]:
                captured.add(key)
            elif event.get("event_type") == "gcastarter.ppocrv5":
                payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
                results.append((str(payload.get("status") or "unknown"), events_path, payload))
            elif event.get("event_type") == "gcastarter.ocr_comparison_summary":
                payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
                comparisons.append((str(event.get("episode_id") or "episode"), payload))
            elif event.get("event_type") == "gcastarter.ocr_comparison":
                payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
                if payload.get("status") == "comparison_error":
                    comparison_errors.append(payload)
            elif event.get("event_type") == "gcastarter.score_reward_calculated":
                payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
                if isinstance(payload.get("current_score"), (int, float)):
                    score_readings += 1
                    allocations = payload.get("reward_allocations") or ()
                    allocated_positive = sum(1 for row in allocations
                        if isinstance(row, dict) and
                        float(row.get("reward") or 0) > 0)
                    score_credits += (allocated_positive if allocations else int(
                        float(payload.get("applied_reward") or 0) > 0))
    elapsed = [float((payload.get("latency_ms") or {}).get("total"))
        for _status, _path, payload in results
        if isinstance(payload.get("latency_ms"), dict) and
        isinstance(payload["latency_ms"].get("total"), (int, float))]
    report_path = output / "ppocrv5_shadow.md"
    def metric(value):
        return "N/A" if value is None else f"{value:.1f} ms"
    errors = sum(status != "complete" for status, _path, _payload in results)
    lines = ["# PP-OCRv5 Shadow Results", "",
        f"- Processing coverage: {len(results)}/{len(captured)} retained observations",
        f"- Processing errors: {errors}",
        f"- Total processing latency mean / P50 / P95: "
        f"{metric(statistics.mean(elapsed) if elapsed else None)} / "
        f"{metric(response_time_p50(elapsed))} / {metric(response_time_p95(elapsed))}",
        "", "## Tesseract vs PP-OCR", "",
        "Exact transcript agreement is a comparison proxy; ground-truth accuracy is unavailable without labeled text.",
        "Nonempty transcript percentages and token/region counts measure output presence and volume, not transcript completeness.",
        f"Comparison errors: {len(comparison_errors)}; reasons: " +
            (", ".join(sorted({str(item.get('error') or 'unknown')
                for item in comparison_errors})) if comparison_errors else "none") + ".",
        "The lifecycle counts below are hypothetical combinations of independent OCR outputs, not gameplay decisions. The additional Tesseract workload runs only with --ocr-comparison.", ""]
    if comparisons:
        lines.extend([
            "| Episode | Paired frames | Exact agreement | Character similarity | Nonempty transcript Tesseract / PP-OCR | Recognized tokens Tesseract / PP-OCR | PP-OCR regions | Tesseract latency P50 / P95 | PP-OCR latency P50 / P95 | Hypothetical Tesseract-only / PP-only / agree / conflict |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"])
        for episode, item in comparisons:
            pct = lambda value: "N/A" if not isinstance(value, (int, float)) else f"{value:.1f}%"
            coverage = item.get("nonempty_transcript_pct") or {}
            tokens = item.get("recognized_token_counts") or {}
            latency = item.get("latency_ms") or {}
            lifecycle = item.get("hypothetical_lifecycle_decision_counts") or {}
            def pair(name):
                values = latency.get(name) or {}
                return f"{metric(values.get('p50'))} / {metric(values.get('p95'))}"
            lines.append(f"| {episode} | {item.get('paired_observations', 0)} | "
                f"{pct(item.get('exact_text_agreement_pct'))} | "
                f"{pct(item.get('mean_character_similarity_pct'))} | "
                f"{pct(coverage.get('tesseract'))} / {pct(coverage.get('ppocr'))} | "
                f"{tokens.get('tesseract', 0)} / {tokens.get('ppocr', 0)} | "
                f"{item.get('ppocr_region_count', 0)} | "
                f"{pair('tesseract')} | {pair('ppocr')} | "
                f"{lifecycle.get('tesseract_only', 0)} / {lifecycle.get('ppocr_only', 0)} / "
                f"{lifecycle.get('agree', 0)} / {lifecycle.get('conflict', 0)} |")
            attempts = item.get("comparison_attempts") or {}
            eligible = int(attempts.get("eligible_observations", 0) or 0)
            paired = int(item.get("paired_observations", 0) or 0)
            rate = "N/A" if not eligible else f"{100 * paired / eligible:.1f}%"
            lines.append(f"- {episode} pairing: {paired}/{eligible} eligible ({rate}); "
                f"submitted {attempts.get('submitted_observations', 0)}, "
                f"skipped while Tesseract busy {attempts.get('skipped_busy', 0)}, "
                f"comparison errors {attempts.get('comparison_errors', 0)}.")
    else:
        lines.append("No paired same-observation comparison metrics recorded.")
    lines.extend(["", f"- PP-OCR score feedback: {score_readings} valid readings; "
        f"{score_credits} positive reward credits. Tesseract does not supply score readings.",
        "- Ground-truth recognition accuracy: N/A."])
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path


def _import_debug_trace_events(output: Path, dump_root: Path) -> None:
    """Add authoritative execution and evaluator events to each debug timeline."""
    wanted = {"action.execution", "action.execution_feedback", "evaluator.score",
        "gamescaling.arbitration", "gcastarter.adaptive_strategy", "agent.decision",
        "gcastarter.score_observation", "model.request.created", "model.response"}
    wanted.update({"gcastarter.strategic_scripts", "gcastarter.script_arbitration",
        "gcastarter.start_restart", "gcastarter.start_restart_eval",
        "gcastarter.ocr_comparison_summary", "gcastarter.score_reward_calculated"})
    event_dirs: dict[tuple[str, str], Path] = {}
    known_ids: dict[Path, set[str]] = {}
    for trace_path in sorted((output / "episodes").rglob("trace.jsonl")):
        from tools.trace.writer import read_trace_jsonl
        _header, trace_events = read_trace_jsonl(trace_path)
        for source in trace_events:
            event_type = source.get("event_type")
            if event_type not in wanted:
                continue
            game_id = str(source.get("game_id") or "game")
            run_id = str(source.get("run_id") or "")
            episode_id = str(source.get("episode_id") or "")
            key = (run_id, episode_id)
            episode_dir = event_dirs.get(key)
            if episode_dir is None:
                candidates = [path for path in dump_root.iterdir() if path.is_dir() and
                    (path.name.startswith(f"{run_id}_{game_id}") if run_id else
                     game_id in path.name)] if dump_root.is_dir() else []
                if episode_id:
                    matching = []
                    for candidate in candidates:
                        event_path = candidate / "events.jsonl"
                        if not event_path.is_file():
                            continue
                        for row in event_path.read_text(encoding="utf-8").splitlines():
                            try:
                                if str(json.loads(row).get("episode_id") or "") == episode_id:
                                    matching.append(candidate)
                                    break
                            except json.JSONDecodeError:
                                continue
                    if matching:
                        candidates = matching
                # Older traces may not contain run IDs or debug event manifests.
                # Use that compatibility path only when a single directory is unambiguous.
                episode_dir = candidates[0] if len(candidates) == 1 else None
            if episode_dir is None:
                continue
            event_dirs[key] = episode_dir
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
            payload["source_trace_event_id"] = source.get("event_id")
            event = {"schema_version": 1, "event_id": source.get("event_id") or
                __import__("uuid").uuid4().hex, "event_type": event_type,
                "episode_id": source.get("episode_id"), "game_id": game_id,
                "elapsed_s": source.get("elapsed_gameplay_s", source.get("elapsed_s")),
                "timestamp_monotonic": source.get("timestamp_monotonic"),
                "observation_id": observation_id, "action_id": action_id,
                "request_id": correlations.get("request_id"), "payload": payload}
            events_path = episode_dir / "events.jsonl"
            if events_path not in known_ids:
                known_ids[events_path] = set()
                if events_path.exists():
                    for existing in events_path.read_text(encoding="utf-8").splitlines():
                        try:
                            known_ids[events_path].add(json.loads(existing).get("event_id"))
                        except json.JSONDecodeError:
                            continue
            if event["event_id"] in known_ids[events_path]:
                continue
            with events_path.open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(event, ensure_ascii=False, separators=(",", ":"),
                                        default=str) + "\n")
            known_ids[events_path].add(event["event_id"])


def main(argv: list[str] | None = None) -> int:
    parser = _argument_parser()
    cli = parser.parse_args(argv)
    if (not cli.eval_start_restart and cli.reasoning in {"off", "xhigh"} and
            not (cli.qwen4 or cli.cpu)):
        parser.error("--reasoning off/xhigh is only supported with --qwen4")
    if not cli.eval_start_restart and not cli.cpu and cli.qwen4 and cli.reasoning == "medium":
        parser.error("Qwen4 does not support --reasoning medium; use off, low, high or xhigh")
    if cli.train and (cli.cpu or cli.eval_start_restart or
                      cli.fasteval or cli.fasteval3 or cli.fasteval5):
        parser.error("--train requires a strategic model and does not combine with evaluation modes")
    model_key = ("glimmer" if cli.glimmer else "qwen4" if cli.qwen4 else
                 "qwen3.8" if cli.qwen3_8 else cli.model)
    model_id = MODEL_NAMES[model_key]
    use_local_model_api = cli.qwen3_8 or cli.qwen4 or cli.glimmer
    endpoint = (GLIMMER_ENDPOINT if cli.glimmer else QWEN4_ENDPOINT if cli.qwen4 else
                QWEN38_ENDPOINT if cli.qwen3_8 else None)
    eval_start_restart = bool(cli.eval_start_restart)
    if cli.ocr_comparison and not cli.debug:
        parser.error("--ocr-comparison requires --debug")
    if (cli.glimmer or cli.qwen4) and not cli.cpu and not eval_start_restart:
        model_id, error = _preflight_available_model(endpoint)
        if model_id is None:
            parser.error(error or "model endpoint preflight failed")
    elif use_local_model_api and not cli.cpu and not eval_start_restart:
        ready, error = _preflight_model(model_id, endpoint)
        if not ready:
            parser.error(error or "model endpoint preflight failed")
    run_id = _make_run_id()
    output = ROOT / "data" / "experiments" / run_id
    is_repeated_eval = cli.fasteval3 or cli.fasteval5
    is_fast_eval = cli.fasteval or is_repeated_eval
    game_order = ((cli.game,) if cli.game else
        FASTEVAL_GAME_ORDER if is_fast_eval else OFFICIAL_GAME_ORDER)
    duration_s = cli.duration if cli.duration is not None else (100.0 if is_fast_eval else 300.0)
    run_count = 3 if cli.fasteval3 else 5 if cli.fasteval5 else 1
    eval_label = ("FastEval3" if cli.fasteval3 else "FastEval5" if cli.fasteval5 else None)
    model_settings = None if cli.cpu or eval_start_restart else StrategicModelSettings(
        backend="gamescaling" if use_local_model_api else "codex_app_server",
        model_id=model_id, endpoint=endpoint,
        reasoning_effort=(cli.reasoning if cli.reasoning is not None else
            "low" if cli.qwen4 else "medium" if not use_local_model_api else None),
        max_tokens=4096 if use_local_model_api else None,
        timeout_s=120.0)
    prompt_settings = None if cli.cpu or eval_start_restart else StrategicPromptSettings(
        variant=cli.strategic_prompt, call_interval_s=cli.llm_freq,
        initial_wait_s=cli.wait_llm_call,
        screenshot_interval_s=cli.sample_freq,
        max_scripts=cli.max_scripts, max_words=cli.max_words,
        max_images=cli.llm_img)
    v2_config = GcaStarterV2Config(
        evaluation=EvaluationSettings(game_ids=tuple(game_order), duration_s=duration_s,
            repetitions=run_count, seed=67, benchmark_version=BENCHMARK_VERSION,
            run_id=run_id, output=output, eval_start_restart=eval_start_restart,
            start_restart_opportunity_limit=5, no_postmortem=cli.no_postmortem),
        strategic_model=model_settings, strategic_prompt=prompt_settings,
        script_execution=ScriptExecutionSettings(), debug=DebugSettings(cli.debug),
        ppocr_enabled=not cli.ppocr_off,
        ocr_comparison_enabled=bool(cli.ocr_comparison))
    output_stream = sys.stdout
    stdout_lines: list[str] = []
    def emit_stdout(line: str) -> None:
        stdout_lines.append(line)
        print(line, file=output_stream, flush=True)
    emit_stdout(f"version={VERSION}")
    if cli.train:
        try:
            return asyncio.run(_run_training_games(v2_config, tuple(game_order), output,
                                                   stdout_lines))
        except KeyboardInterrupt:
            print("GCA Starter training interrupted", file=sys.stderr)
            return 130
        except Exception as exc:
            print(f"{type(exc).__name__}: {exc}", file=sys.stderr)
            return 1
    captured_stdout, captured_stderr = io.StringIO(), io.StringIO()
    try:
        with redirect_stdout(captured_stdout), redirect_stderr(captured_stderr):
            status = asyncio.run(run_gcastarter_v2_benchmark(v2_config,
                game_started=lambda game_name: emit_stdout(game_start_line(str(game_name)))))
    except KeyboardInterrupt:
        print("GCA Starter run interrupted", file=sys.stderr)
        return 130
    except Exception as exc:
        detail = captured_stderr.getvalue().strip()
        if detail:
            print(detail, file=sys.stderr)
        print(f"{type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    if is_repeated_eval and status != 0:
        print(f"{eval_label} incomplete; benchmark runner returned status {status}",
              file=sys.stderr)
        return 1

    if eval_start_restart:
        report_path = output / "start_restart_eval.md"
        if not report_path.is_file():
            print(f"Start_Restart evaluation report missing: {report_path}", file=sys.stderr)
            return 1
        emit_stdout(report_path.read_text(encoding="utf-8").rstrip())
        try:
            _publish_run_artifacts(output, run_id, stdout_lines,
                                   include_debug_evidence=cli.debug)
        except Exception as exc:
            print(f"Could not publish GCA Starter run artifacts: {type(exc).__name__}: {exc}",
                  file=sys.stderr)
            return 1
        return 0

    results_path = output / "results.json"
    try:
        result = json.loads(results_path.read_text(encoding="utf-8"))
        result_runs = result["runs"]
        if not isinstance(result_runs, list) or not result_runs:
            raise ValueError("benchmark results contain no runs")
        games = (_average_score_rows(result_runs, game_order, expected_runs=run_count) if is_repeated_eval
                 else result_runs[0]["games"])
    except (OSError, KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
        print(f"Could not read benchmark scores from {results_path}: {exc}", file=sys.stderr)
        return 1
    by_id = {row.get("game_id"): row for row in games}
    overall_score = (aggregate_gga_scores({game_id:
        next((row.get("normalized_score") for row in games
              if row.get("game_id") == game_id), None)
        for game_id in game_order}) if is_repeated_eval else result.get("aggregate_score"))
    if (not isinstance(overall_score, (int, float)) or isinstance(overall_score, bool) or
            not math.isfinite(float(overall_score))):
        overall_score = aggregate_gga_scores({game_id:
            by_id.get(game_id, {}).get("normalized_score") for game_id in game_order})
    response_latencies = [value for run in result_runs for row in (run.get("games") or [])
        for value in (row.get("model_response_latency_s") or ())]
    for game_id in game_order:
        row = by_id.get(game_id)
        if row is None:
            row = {"game_id": game_id, "raw_score": None, "normalized_score": None}
        if is_repeated_eval:
            raw_average = "N/A" if row.get("raw_score") is None else f"{row['raw_score']:.6f}"
            normalized_average = ("N/A" if row.get("normalized_score") is None else
                f"{row['normalized_score']:.6f}")
            emit_stdout(f"{game_id} average raw={raw_average} normalized={normalized_average} "
                f"({row.get('sample_count', 0)}/{run_count} runs)")
        else:
            emit_stdout(score_line(row))
        if row.get("status") == "error" or row.get("error"):
            print(f"{game_id}: {row.get('error') or row.get('status')}", file=sys.stderr)
    if is_repeated_eval:
        incomplete = [row for row in games if row.get("status") == "error"]
        if incomplete:
            emit_stdout(f"{eval_label} incomplete; averages suppressed")
            for row in incomplete:
                print(f"{row['game_id']}: {row['error']}", file=sys.stderr)
            return 1
        emit_stdout("average normalized score across games=N/A" if overall_score is None else
            f"average normalized score across games={float(overall_score):.6f}")
    else:
        emit_stdout("overall normalized score=N/A" if overall_score is None else
            f"overall normalized score={float(overall_score):.6f}")
    p50 = response_time_p50(response_latencies)
    p95 = response_time_p95(response_latencies)
    emit_stdout("model_response_time_p50=N/A" if p50 is None else
        f"model_response_time_p50={p50:.6f}s")
    emit_stdout("model_response_time_p95=N/A" if p95 is None else
        f"model_response_time_p95={p95:.6f}s")
    try:
        _publish_run_artifacts(output, run_id, stdout_lines,
                               include_debug_evidence=cli.debug)
    except Exception as exc:
        print(f"Could not publish GCA Starter run artifacts: {type(exc).__name__}: {exc}",
              file=sys.stderr)
        return 1
    error_status = any(game.get("status") == "error" or game.get("error")
        for run in result_runs for game in (run.get("games") or []))
    return 1 if error_status or status != 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
