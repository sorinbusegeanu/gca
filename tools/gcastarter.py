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

from gca.benchmark import parser as benchmark_parser
from gca.gga import OFFICIAL_GAME_ORDER
from gca.gga_benchmark import run_gga_benchmark


ROOT = Path(__file__).resolve().parents[1]
VERSION = "V1.1.1"
BENCHMARK_VERSION = "V1.1.1-GCA-Starter"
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


def _argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=tuple(MODEL_NAMES), default="gamescaling",
        help="inference backend/model: gamescaling, qwen3.5-0.8B, or codex (GPT-6-Luna medium)")
    return parser


def main(argv: list[str] | None = None) -> int:
    cli = _argument_parser().parse_args(argv)
    run_id = datetime.now(timezone.utc).strftime("gcastarter-%Y%m%dT%H%M%SZ")
    output = ROOT / "data" / "experiments" / "GCA-Starter" / VERSION / run_id
    args = benchmark_parser().parse_args([
        "--suite", "gga-practice", "--runtime", "official", "--agent", "gcastarter",
        "--games", ",".join(OFFICIAL_GAME_ORDER), "--duration-s", "300", "--seed", "67",
        "--runs", "1", "--benchmark-version", BENCHMARK_VERSION, "--artifact-profile", "lean",
        "--gamescaling-model", MODEL_NAMES[cli.model],
        "--gcastarter-backend", "codex_app_server" if cli.model == "codex" else "gamescaling",
        "--run-id", run_id, "--output", str(output),
    ])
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
    response_latencies = [value for row in games
        for value in (row.get("model_response_latency_s") or ())]
    for game_id in OFFICIAL_GAME_ORDER:
        row = by_id.get(game_id)
        if row is None:
            row = {"game_id": game_id, "raw_score": None, "normalized_score": None}
        print(score_line(row), flush=True)
        if row.get("status") == "error" or row.get("error"):
            print(f"{game_id}: {row.get('error') or row.get('status')}", file=sys.stderr)
    p99 = response_time_p99(response_latencies)
    print("model_response_time_p99=N/A" if p99 is None else
        f"model_response_time_p99={p99:.6f}s", flush=True)
    error_status = any(by_id.get(game_id, {}).get("status") == "error"
                       for game_id in OFFICIAL_GAME_ORDER)
    return 1 if error_status or status != 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
