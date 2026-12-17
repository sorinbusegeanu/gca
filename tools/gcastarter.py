"""Run the four-game notebook-derived GCA Starter baseline."""

from __future__ import annotations

import argparse
import asyncio
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timezone
import io
import json
from pathlib import Path
import sys

from gca.benchmark import parser as benchmark_parser
from gca.gga import OFFICIAL_GAME_ORDER
from gca.gga_benchmark import run_gga_benchmark


ROOT = Path(__file__).resolve().parents[1]
VERSION = "V10.2.115-gcastarter-model-select"
MODEL_NAMES = {
    "gamescaling": "gamescaling",
    "qwen3.5-0.8B": "Qwen/Qwen3.5-0.8B",
}


def score_line(row: dict) -> str:
    raw = row.get("raw_score")
    normalized = row.get("normalized_score")
    raw_text = "N/A" if raw is None else str(raw)
    normalized_text = "N/A" if normalized is None else f"{float(normalized):.6f}"
    return f"{row['game_id']} raw={raw_text} normalized={normalized_text}"


def _argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=tuple(MODEL_NAMES), default="gamescaling",
        help="served vision model (default: gamescaling)")
    return parser


def main(argv: list[str] | None = None) -> int:
    cli = _argument_parser().parse_args(argv)
    run_id = datetime.now(timezone.utc).strftime("gcastarter-%Y%m%dT%H%M%SZ")
    output = ROOT / "data" / "experiments" / VERSION / run_id
    args = benchmark_parser().parse_args([
        "--suite", "gga-practice", "--runtime", "official", "--agent", "gcastarter",
        "--games", ",".join(OFFICIAL_GAME_ORDER), "--duration-s", "300", "--seed", "67",
        "--runs", "1", "--benchmark-version", VERSION, "--artifact-profile", "lean",
        "--gamescaling-model", MODEL_NAMES[cli.model],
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
    for game_id in OFFICIAL_GAME_ORDER:
        row = by_id.get(game_id)
        if row is None:
            row = {"game_id": game_id, "raw_score": None, "normalized_score": None}
        print(score_line(row), flush=True)
        if row.get("status") == "error" or row.get("error"):
            print(f"{game_id}: {row.get('error') or row.get('status')}", file=sys.stderr)
    error_status = any(by_id.get(game_id, {}).get("status") == "error"
                       for game_id in OFFICIAL_GAME_ORDER)
    return 1 if error_status or status != 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
