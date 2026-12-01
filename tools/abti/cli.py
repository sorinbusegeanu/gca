"""Command line interface for benchmark, deterministic analysis, and ABTI reports."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .analysis import analyse_artifacts, regenerate_reports
from .checks import CHECKS

ROOT = Path(__file__).resolve().parents[2]


def _default_run_id(now: datetime | None = None) -> str:
    """Return a compact UTC run ID, e.g. 20261201_1430."""
    return (now or datetime.now(timezone.utc)).astimezone(timezone.utc).strftime("%Y%m%d_%H%M")


def _find_references(version: str | None) -> list[Path]:
    base = ROOT / "data" / "experiments"
    candidates = []
    for result_path in base.rglob("results.json"):
        path = result_path.parent
        if version and path.parent.name == version:
            continue
        try:
            result = json.loads(result_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        duration = (result.get("config") or {}).get("duration_s_per_game")
        if duration == 300 or duration == 300.0:
            score = result.get("aggregate_score")
            candidates.append((path, float(score) if isinstance(score, (int, float)) else None,
                               result.get("config", {}).get("benchmark_version"), path.stat().st_mtime))
    found: list[Path] = []
    if candidates:
        latest = max(candidates, key=lambda item: item[3])
        best = max(candidates, key=lambda item: item[1] if item[1] is not None else float("-inf"))
        for path in (latest[0], best[0]):
            if path not in found:
                found.append(path)
    baseline = base / "V7-300s"
    if baseline.is_dir():
        for path in sorted(baseline.iterdir(), key=lambda p: p.stat().st_mtime, reverse=True):
            if (path / "results.json").is_file() and path not in found and (not version or path.parent.name != version):
                found.append(path)
                break
    for path in sorted((base / "V7").glob("*"), key=lambda p: p.stat().st_mtime, reverse=True):
        if (path / "results.json").is_file() and path not in found:
            found.append(path)
            break
    for path in sorted((base / "V3").glob("*"), reverse=True):
        if (path / "results.json").is_file() and path not in found:
            found.append(path)
            break
    return found


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="abti", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    benchmark = sub.add_parser("benchmark", help="run GGA then analyse the saved artifacts")
    benchmark.add_argument("--version", required=True, help="development version label")
    benchmark.add_argument("--agent", choices=("hybrid", "vlm", "cpu-explorer"), default="hybrid")
    benchmark.add_argument("--hybrid-config")
    benchmark.add_argument("--model", default="gpt-6-luna")
    benchmark.add_argument("--reasoning-effort", default="medium")
    benchmark.add_argument("--response-mode", choices=("strategic", "macro-first", "v5-structured", "v5.1-structured", "v6-structured", "native-qwen", "compact-structured", "v7-coaching", "v7.1-coaching"))
    benchmark.add_argument("--seed", type=int, default=67)
    benchmark.add_argument("--duration-s", type=float, default=300)
    benchmark.add_argument("--output", type=Path)
    benchmark.add_argument("--run-id")
    benchmark.add_argument("--analysis-model", default="gpt-6-luna")
    benchmark.add_argument("--analysis-reasoning", default="medium")
    benchmark.add_argument("--analysis-budget", type=int, default=12)
    benchmark.add_argument("--deterministic-only", action="store_true")
    benchmark.add_argument("--reference", action="append", type=Path, default=[])
    benchmark.add_argument("--checks", help="comma-separated check IDs or functional categories")
    analyze = sub.add_parser("analyse", help="analyse an existing run directory")
    analyze.add_argument("artifacts", type=Path)
    analyze.add_argument("--deterministic-only", action="store_true")
    analyze.add_argument("--model", default="gpt-6-luna")
    analyze.add_argument("--reasoning", default="medium")
    analyze.add_argument("--budget", type=int, default=12)
    analyze.add_argument("--reference", action="append", type=Path, default=[])
    analyze.add_argument("--checks", help="comma-separated check IDs or functional categories")
    reports = sub.add_parser("reports", help="regenerate reports from prior analysis data")
    reports.add_argument("artifacts", type=Path)
    reports.add_argument("--deterministic-only", action="store_true")
    reports.add_argument("--model", default="gpt-6-luna")
    reports.add_argument("--reasoning", default="medium")
    reports.add_argument("--budget", type=int, default=12)
    return parser


def _selection(raw: str | None) -> set[str] | None:
    if not raw:
        return None
    values = {value.strip() for value in raw.split(",") if value.strip()}
    categories = {check.functional_category for check in CHECKS}
    selected = {check.check_id for check in CHECKS if check.check_id in values or check.functional_category in values}
    unknown = values - categories - {c.check_id for c in CHECKS}
    if unknown:
        raise ValueError(f"unknown check IDs/categories: {', '.join(sorted(unknown))}")
    return selected


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command == "benchmark":
        run_id = args.run_id or _default_run_id()
        output = args.output or ROOT / "data" / "experiments" / args.version / run_id
        command = [sys.executable, "-m", "gca.benchmark", "--suite", "gga-practice", "--agent", args.agent,
            "--model", args.model, "--reasoning-effort", args.reasoning_effort, "--seed", str(args.seed),
            "--runs", "1", "--duration-s", str(args.duration_s), "--benchmark-version", args.version,
            "--output", str(output), "--run-id", run_id]
        if args.agent == "hybrid" and args.hybrid_config:
            command.extend(["--hybrid-config", args.hybrid_config])
        if args.response_mode:
            command.extend(["--hybrid-response-mode", args.response_mode])
        run = subprocess.run(command, cwd=ROOT, check=False)
        if run.returncode:
            return run.returncode
        config_path = output / "config.json"
        if config_path.is_file():
            config = json.loads(config_path.read_text(encoding="utf-8"))
            profile_path = Path(config.get("model_profile_path") or "")
            if profile_path.is_file():
                archived_profile = output / "abti" / "model_profile.yaml"
                archived_profile.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(profile_path, archived_profile)
                config["model_profile_artifact"] = str(archived_profile.relative_to(output))
                config["model_profile_sha256"] = hashlib.sha256(archived_profile.read_bytes()).hexdigest()
                config_path.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        references = args.reference or _find_references(args.version)
        data = analyse_artifacts(output, selected=_selection(args.checks), investigate=not args.deterministic_only,
            model=args.analysis_model, reasoning=args.analysis_reasoning, budget=args.analysis_budget, references=references)
    elif args.command == "analyse":
        references = args.reference or _find_references(None)
        data = analyse_artifacts(args.artifacts, selected=_selection(args.checks), investigate=not args.deterministic_only,
            model=args.model, reasoning=args.reasoning, budget=args.budget, references=references)
    else:
        data = regenerate_reports(args.artifacts)
    print(json.dumps({"artifact_directory": data["artifact_directory"], "checks": len(data["checks"]),
        "findings": sum(row["status"] in {"FAIL", "WARNING"} for row in data["checks"]),
        "investigation": data.get("investigation", {}).get("status", "pending")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
