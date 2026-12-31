"""Run GCA Starter through the official GGA runtime and evaluator."""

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
import re
import signal
import socket
import sys
import shutil
import statistics
import subprocess
import time
import urllib.error
import urllib.request

from gca.gga import OFFICIAL_GAME_ORDER, aggregate_gga_scores
from gca.gga_official_benchmark import run_gcastarter_benchmark
from agents._gcastarter.config import (DebugSettings, EvaluationSettings,
    GcaStarterConfig, ScriptExecutionSettings, StrategicModelSettings,
    StrategicPromptSettings)


ROOT = Path(__file__).resolve().parents[1]
VERSION = "V3.8.0"
BENCHMARK_VERSION = "V3.8.0-GCA-Starter"
HTML_PORT = 8089
HTML_BIND_HOST = "0.0.0.0"
HTML_PUBLIC_HOST = "192.168.0.51"
PROC_ROOT = Path("/proc")
FASTEVAL_GAME_ORDER = ("asteroid_capitalist", "off_line")
FASTEVAL3_GAME_ORDER = OFFICIAL_GAME_ORDER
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
    parser.add_argument("--wait-llm-call", "--llm-delay", dest="wait_llm_call",
        type=_non_negative_seconds, default=10.0, metavar="SECONDS",
        help="initial delay before the first strategic LLM request (default: 10)")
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
    parser.add_argument("--html", action="store_true",
        help="save debug screenshots, build a standalone screen/LLM history page, and publish the latest page over HTTP")
    parser.add_argument("--ppocr-off", action="store_true",
        help="disable PP-OCR worker processing for this run")
    parser.add_argument("--no-postmortem", action="store_true",
        help="after gameplay, skip post-game analysis and report scores and model response times")
    parser.add_argument("--strategic-prompt", choices=("v1", "v2", "v3", "v4", "v5", "v6", "v7"), default="v1",
        help="Strategic prompt variant (default: v1)")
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


async def _run_training_games(config: GcaStarterConfig,
                              game_order: tuple[str, ...], output: Path,
                              stdout_lines: list[str]) -> int:
    """Play training games sequentially without accumulating transferable memory."""
    from agents._gcastarter.strategic_memory import DEFAULT_MEMORY_PATH
    training_rows = []
    training_root = Path(output) / "training"
    for index, game_id in enumerate(game_order, start=1):
        game_output = training_root / f"{index:02d}-{game_id}"
        evaluation = EvaluationSettings(game_ids=(game_id,),
            duration_s=config.evaluation.duration_s, repetitions=1,
            seed=config.evaluation.seed,
            benchmark_version=config.evaluation.benchmark_version,
            run_id=f"{config.evaluation.run_id}-train-{index:02d}-{game_id}",
            output=game_output, artifact_profile=config.evaluation.artifact_profile,
            no_postmortem=True)
        one_game = GcaStarterConfig(evaluation=evaluation,
            strategic_model=config.strategic_model,
            strategic_prompt=config.strategic_prompt,
            script_execution=config.script_execution, debug=config.debug)
        print(f"training_game={index}/{len(game_order)} game={game_id}", flush=True)
        status = await run_gcastarter_benchmark(one_game)
        if status != 0:
            raise RuntimeError(f"training gameplay failed for {game_id} with status {status}")
        row = {"game_id": game_id, "gameplay_status": "complete",
            "memory_consolidation": {"status": "disabled"}}
        training_rows.append(row)
        print(f"training_memory=disabled game={game_id}", flush=True)
    manifest = {"version": VERSION, "agent": "same GCA Starter V3 gameplay policy",
        "training_games": training_rows, "memory_path": str(DEFAULT_MEMORY_PATH),
        "memory_accumulation_enabled": False}
    training_root.mkdir(parents=True, exist_ok=True)
    (training_root / "training-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    stdout_lines.append(f"training_complete games={len(training_rows)} "
        f"memory_accumulation=disabled memory={DEFAULT_MEMORY_PATH}")
    return 0


def _history_game_id(debug_dir: Path) -> str:
    events_path = debug_dir / "events.jsonl"
    if events_path.is_file():
        for line in events_path.read_text(encoding="utf-8").splitlines():
            try:
                episode_id = json.loads(line).get("episode_id")
            except (json.JSONDecodeError, AttributeError):
                continue
            if isinstance(episode_id, str) and episode_id:
                return episode_id.rsplit(":", 1)[-1]
    return debug_dir.name


def _http_port_is_open(host: str, port: int) -> bool:
    try:
        with socket.create_connection((host, port), timeout=0.4):
            return True
    except OSError:
        return False


def _history_server_processes(web_root: Path) -> list[int]:
    """Find project-owned Python HTTP servers on the report port."""
    managed: set[int] = set()
    pid_file = Path(web_root) / "server.pid"
    try:
        recorded_pid = int(pid_file.read_text(encoding="ascii").strip())
    except (OSError, ValueError):
        recorded_pid = None
    for process_dir in PROC_ROOT.iterdir():
        if not process_dir.name.isdigit():
            continue
        try:
            args = [item.decode(errors="replace") for item in
                (process_dir / "cmdline").read_bytes().split(b"\0") if item]
        except OSError:
            continue
        module_index = next((index for index, arg in enumerate(args[:-1])
            if arg == "-m" and args[index + 1] == "http.server"), None)
        if module_index is None or len(args) <= module_index + 2:
            continue
        if str(HTML_PORT) not in args[module_index + 2:]:
            continue
        directory = None
        if "--directory" in args:
            directory_index = args.index("--directory")
            if len(args) > directory_index + 1:
                directory = Path(args[directory_index + 1])
        if directory is None:
            try:
                directory = (process_dir / "cwd").resolve()
            except OSError:
                continue
        try:
            is_project_server = directory.resolve().is_relative_to(ROOT.resolve())
        except (OSError, ValueError):
            is_project_server = False
        pid = int(process_dir.name)
        if is_project_server or pid == recorded_pid:
            managed.add(pid)
    return sorted(managed)


def _stop_history_http_servers(web_root: Path) -> str | None:
    """Gracefully stop managed report servers so each --html run restarts the root."""
    pids = _history_server_processes(web_root)
    pid_file = Path(web_root) / "server.pid"
    if not pids:
        pid_file.unlink(missing_ok=True)
        return None
    for pid in pids:
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            continue
        except OSError as exc:
            return f"could not stop managed HTTP server {pid}: {type(exc).__name__}: {exc}"
    deadline = time.monotonic() + 3.0
    while time.monotonic() < deadline:
        running = []
        for pid in pids:
            try:
                os.kill(pid, 0)
                running.append(pid)
            except ProcessLookupError:
                pass
            except OSError:
                running.append(pid)
        if not running and not _http_port_is_open("127.0.0.1", HTML_PORT):
            pid_file.unlink(missing_ok=True)
            return None
        time.sleep(0.05)
    return f"managed HTTP server did not release port {HTML_PORT}"


def _restart_history_http_server(web_root: Path, page_bytes: bytes
        ) -> tuple[str | None, str | None]:
    """Restart the stable report server on port 8089 after publishing a run."""
    url = f"http://{HTML_PUBLIC_HOST}:{HTML_PORT}/screen_prompt_history.html"
    local_url = f"http://127.0.0.1:{HTML_PORT}/screen_prompt_history.html"
    def matches_current_page() -> bool:
        try:
            with urllib.request.urlopen(local_url, timeout=0.7) as response:
                return response.read() == page_bytes
        except (urllib.error.URLError, TimeoutError, OSError):
            return False
    stop_error = _stop_history_http_servers(web_root)
    if stop_error:
        return None, stop_error
    if _http_port_is_open("127.0.0.1", HTML_PORT):
        return None, (f"port {HTML_PORT} is owned by a server outside the GCA project; "
            "that process was left running")
    try:
        server = subprocess.Popen([sys.executable, "-m", "http.server", str(HTML_PORT),
                "--bind", HTML_BIND_HOST, "--directory", str(Path(web_root).resolve())],
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL, start_new_session=True)
    except OSError as exc:
        return None, f"could not start the HTTP server: {type(exc).__name__}: {exc}"
    (Path(web_root) / "server.pid").write_text(str(server.pid), encoding="ascii")
    for _ in range(30):
        if matches_current_page():
            return url, None
        time.sleep(0.1)
    return None, f"HTTP server did not begin serving {local_url}"


def _publish_screen_history(output: Path) -> tuple[str | None, str | None, str]:
    """Create one portable report per game and publish the latest page at the HTTP root."""
    from tools.gcastarter_html import render_screen_prompt_history, write_history_zip

    debug_roots = [Path(output) / root_name
        for root_name in ("gcastarter_debug", "gcav4_debug")]
    debug_dirs = [path.parent for root in debug_roots
        for path in root.glob("*/events.jsonl")]
    latest_by_game: dict[str, Path] = {}
    for debug_dir in debug_dirs:
        game_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", _history_game_id(debug_dir)).strip(".")
        game_id = game_id or "unknown_game"
        previous = latest_by_game.get(game_id)
        if previous is None or (debug_dir / "events.jsonl").stat().st_mtime_ns > (
                previous / "events.jsonl").stat().st_mtime_ns:
            latest_by_game[game_id] = debug_dir
    if not latest_by_game:
        roots = ", ".join(str(root) for root in debug_roots)
        raise FileNotFoundError(f"no GCA Starter debug event files found under {roots}")

    generated: list[tuple[int, str, Path]] = []
    for game_id, debug_dir in latest_by_game.items():
        title = f"{game_id.replace('_', ' ').title()} · {Path(output).name}"
        page = render_screen_prompt_history(debug_dir, title=title)
        local_page = Path(output) / "html" / game_id / "screen_prompt_history.html"
        local_page.parent.mkdir(parents=True, exist_ok=True)
        local_page.write_text(page, encoding="utf-8")
        episode_match = re.match(
            rf"^{re.escape(Path(output).name)}_(r\d+_\d+)_", debug_dir.name)
        trace_path = None
        if episode_match:
            episode_prefix = (f"{Path(output).name}_{episode_match.group(1)}_"
                f"{game_id}_")
            episode_dirs = [path for path in
                (Path(output) / "episodes").glob(f"{episode_prefix}*")
                if path.is_dir()]
            if len(episode_dirs) == 1:
                trace_path = episode_dirs[0] / "trace.jsonl"
            else:
                print(f"ZIP attachment error: expected one episode for {game_id} "
                      f"({episode_prefix}), found {len(episode_dirs)}", flush=True)
        else:
            print(f"ZIP attachment error: could not identify episode for {game_id} "
                  f"from {debug_dir.name}", flush=True)
        write_history_zip(local_page, local_page.with_suffix(".zip"),
            config_path=Path(output) / "config.json", trace_path=trace_path)
        generated.append(((debug_dir / "events.jsonl").stat().st_mtime_ns,
            game_id, local_page))

    _, latest_game, latest_page = max(generated)
    root_page = Path(output) / "screen_prompt_history.html"
    shutil.copy2(latest_page, root_page)
    web_root = ROOT / ".cache" / "gcastarter-html"
    web_root.mkdir(parents=True, exist_ok=True)
    temporary = web_root / ".screen_prompt_history.html.tmp"
    temporary.write_bytes(latest_page.read_bytes())
    temporary.replace(web_root / "screen_prompt_history.html")
    url, server_error = _restart_history_http_server(web_root,
        (web_root / "screen_prompt_history.html").read_bytes())
    return url, server_error, latest_game


def _publish_run_artifacts(output: Path, run_id: str, stdout_lines: list[str], *,
                           include_debug_evidence: bool = False,
                           include_html: bool = False) -> None:
    if include_debug_evidence:
        dump_root = output / "gcastarter_debug"
        _import_debug_trace_events(output, dump_root)
        _write_ppocr_service_report(output)
    abti_root = ROOT / "abti"
    abti_root.mkdir(parents=True, exist_ok=True)
    target = abti_root / run_id
    suffix = 2
    while target.exists() and any(target.iterdir()):
        target = abti_root / f"{run_id}-{suffix}"
        suffix += 1
    target.mkdir(parents=True, exist_ok=True)
    if include_html:
        url, server_error, latest_game = _publish_screen_history(output)
        html_lines = []
        for game_zip in sorted((output / "html").glob("*/screen_prompt_history.zip")):
            html_lines.append(f"html_download={game_zip}")
        if url:
            html_lines.append(f"html_url={url} (game={latest_game})")
        else:
            html_lines.append(f"html_url=unavailable ({server_error})")
        stdout_lines.extend(html_lines)
        for line in html_lines:
            print(line, flush=True)
    summary_files = {
        path for path in output.glob("*.md")
        if path.name in {"results.md", "sysout.md", "start_restart_eval.md"} or
            path.name == "ppocrv5_service.md" or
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
    sysout = "\n".join(stdout_lines) + ("\n" if stdout_lines else "")
    sysout_path = output / "sysout.md"
    sysout_path.write_text(sysout, encoding="utf-8")
    shutil.copy2(sysout_path, target / "sysout.md")


def _write_ppocr_service_report(output: Path) -> Path:
    """Write processing coverage and latency for the single PP-OCR service."""
    root = output / "gcastarter_debug"
    captured: set[tuple[str, str]] = set()
    results: list[dict] = []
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
            event_type = event.get("event_type")
            payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
            if event_type == "observation.captured" and key[1]:
                captured.add(key)
            elif event_type == "gcastarter.ppocrv5":
                results.append(payload)
            elif event_type == "gcastarter.score_reward_calculated":
                score_readings += int(payload.get("current_score") is not None)
                allocations = payload.get("reward_allocations") or ()
                score_credits += sum(float(item.get("reward", 0) or 0) > 0
                    for item in allocations if isinstance(item, dict))
                score_credits += int(payload.get("attribution_status") == "credited" and
                    not allocations and float(payload.get("applied_reward", 0) or 0) > 0)
    elapsed = [float(payload["latency_ms"]["total"]) for payload in results
        if isinstance(payload.get("latency_ms"), dict) and
        isinstance(payload["latency_ms"].get("total"), (int, float))]
    successful = sum(payload.get("status") == "complete" for payload in results)
    report_path = output / "ppocrv5_service.md"

    def metric(value):
        return "N/A" if value is None else f"{value:.1f} ms"

    lines = ["# PP-OCRv5 Service", "",
        f"- Processing coverage: {successful}/{len(captured)} retained observations",
        f"- Processing errors: {len(results) - successful}",
        f"- Total processing latency mean / P50 / P95: "
        f"{metric(statistics.mean(elapsed) if elapsed else None)} / "
        f"{metric(response_time_p50(elapsed))} / {metric(response_time_p95(elapsed))}",
        f"- Score feedback: {score_readings} valid readings; "
        f"{score_credits} positive reward credits.",
        "- Ground-truth recognition accuracy: N/A."]
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report_path

def _import_debug_trace_events(output: Path, dump_root: Path) -> None:
    """Add authoritative execution and evaluator events to each debug timeline."""
    wanted = {"action.execution", "action.execution_feedback", "evaluator.score",
        "gamescaling.arbitration", "gcastarter.adaptive_strategy", "agent.decision",
        "gcastarter.score_observation", "model.request.created", "model.response"}
    wanted.update({"gcastarter.strategic_scripts", "gcastarter.script_arbitration",
        "gcastarter.start_restart", "gcastarter.start_restart_eval",
        "gcastarter.score_reward_calculated"})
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
    if cli.html and cli.train:
        parser.error("--html is available for evaluation runs, not --train")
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
        FASTEVAL3_GAME_ORDER if cli.fasteval3 else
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
        strata_prefix_cache=bool(cli.qwen4 or cli.glimmer),
        timeout_s=120.0)
    prompt_settings = None if cli.cpu or eval_start_restart else StrategicPromptSettings(
        variant=cli.strategic_prompt, call_interval_s=cli.llm_freq,
        initial_wait_s=cli.wait_llm_call,
        screenshot_interval_s=cli.sample_freq,
        max_scripts=cli.max_scripts, max_words=cli.max_words,
        max_images=cli.llm_img)
    config = GcaStarterConfig(
        evaluation=EvaluationSettings(game_ids=tuple(game_order), duration_s=duration_s,
            repetitions=run_count, seed=67, benchmark_version=BENCHMARK_VERSION,
            run_id=run_id, output=output, eval_start_restart=eval_start_restart,
            start_restart_opportunity_limit=5, no_postmortem=cli.no_postmortem),
        strategic_model=model_settings, strategic_prompt=prompt_settings,
        script_execution=ScriptExecutionSettings(), debug=DebugSettings(cli.debug or cli.html),
        ppocr_enabled=not cli.ppocr_off)
    output_stream = sys.stdout
    stdout_lines: list[str] = []
    def emit_stdout(line: str) -> None:
        stdout_lines.append(line)
        print(line, file=output_stream, flush=True)
    emit_stdout(f"version={VERSION}")
    if cli.train:
        try:
            return asyncio.run(_run_training_games(config, tuple(game_order), output,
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
            status = asyncio.run(run_gcastarter_benchmark(config,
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
                                   include_debug_evidence=cli.debug or cli.html,
                                   include_html=cli.html or cli.debug)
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
    latency_summary = (result.get("metrics") or {}).get("model_response_latency_s")
    if isinstance(latency_summary, dict):
        latency_p50 = latency_summary.get("p50")
        latency_p95 = latency_summary.get("p95")
        def latency_value(value) -> str:
            return (f"{float(value):.6f}s" if isinstance(value, (int, float)) and
                math.isfinite(float(value)) else "N/A")
        emit_stdout(f"model_response_time_p50={latency_value(latency_p50)}")
        emit_stdout(f"model_response_time_p95={latency_value(latency_p95)}")
    try:
        _publish_run_artifacts(output, run_id, stdout_lines,
                               include_debug_evidence=cli.debug or cli.html,
                               include_html=cli.html or cli.debug)
    except Exception as exc:
        print(f"Could not publish GCA Starter run artifacts: {type(exc).__name__}: {exc}",
              file=sys.stderr)
        return 1
    error_status = any(game.get("status") == "error" or game.get("error")
        for run in result_runs for game in (run.get("games") or []))
    return 1 if error_status or status != 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
