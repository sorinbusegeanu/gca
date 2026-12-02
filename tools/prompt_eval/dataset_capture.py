"""Capture and validate reproducible GGA gameplay datasets.

Importing this module never starts a game. Gameplay is launched only by the
explicit ``capture`` subcommand; ``plan`` and ``validate`` are read-only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Mapping


ROOT = Path(__file__).resolve().parents[2]
GAME_REGISTRY = ROOT / "games" / "benchmark" / "gga-practice" / "games.json"
DEFAULT_DATASET_ROOT = ROOT / "data" / "prompt-eval" / "dataset_v1"
OFFICIAL_GAMES = ("asteroid_capitalist", "blarglike", "cavebots", "off_line")


class DatasetCaptureError(RuntimeError):
    """Dataset artifacts do not meet the capture contract."""


@dataclass(frozen=True)
class CaptureConfig:
    dataset_root: Path = DEFAULT_DATASET_ROOT
    run_id: str = ""
    games: tuple[str, ...] = OFFICIAL_GAMES
    duration_s: int = 300
    seed: int = 67
    runs: int = 1
    version: str = "V8.1"
    model: str = "gpt-6-luna"
    reasoning_effort: str = "medium"
    cadence_s: float = 0.2

    def resolved_run_id(self) -> str:
        value = self.run_id or datetime.now(timezone.utc).astimezone().strftime("%Y%m%d_%H%M")
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", value):
            raise ValueError(f"Invalid run ID: {value!r}")
        return value

    def validate(self) -> None:
        if self.games != OFFICIAL_GAMES:
            raise ValueError(f"dataset_v1 requires games in this order: {', '.join(OFFICIAL_GAMES)}")
        if self.duration_s != 300 or self.seed != 67 or self.runs != 1:
            raise ValueError("dataset_v1 requires 300 seconds, seed 67, and one run per game")
        if self.version != "V8.1" or self.model != "gpt-6-luna" or self.reasoning_effort != "medium":
            raise ValueError("dataset_v1 requires the V8.1 GPT-6-Luna medium profile")
        if self.cadence_s != 0.2:
            raise ValueError("dataset_v1 requires a 200 ms decision cadence")


def benchmark_command(config: CaptureConfig, *, python: str | None = None) -> list[str]:
    """Build the runner command without a benchmark-version results-table write."""
    config.validate()
    run_id = config.resolved_run_id()
    run_root = config.dataset_root.expanduser().resolve() / "runs" / run_id
    artifact_root = run_root / "benchmark"
    return [
        python or sys.executable, "-m", "gca.benchmark",
        "--suite", "gga-practice", "--agent", "hybrid", "--hybrid-config", config.version,
        "--model", config.model, "--reasoning-effort", config.reasoning_effort,
        "--games", ",".join(config.games), "--duration-s", str(config.duration_s),
        "--seed", str(config.seed), "--runs", str(config.runs), "--run-id", run_id,
        "--output", str(artifact_root),
    ]


class EpisodeRequestJournal:
    """Persist assembled model input before inference, including cancelled calls."""

    def __init__(self, episode_dir: Path, trace_writer: Any):
        self.episode_dir = episode_dir.resolve()
        self.trace_writer = trace_writer

    def record_prepared_request(self, request: Mapping[str, Any]) -> None:
        request_id = str(request.get("request_id") or "")
        observation_id = str(request.get("observation_id") or "")
        if not request_id or not observation_id:
            raise DatasetCaptureError("Prepared model request lacks request and observation IDs")

        refs: list[dict[str, Any]] = []
        context = []
        for entry in request.get("context_entries", []):
            item = dict(entry)
            source = item.get("image_path")
            if source:
                path = Path(source).expanduser().resolve()
                if not path.is_file():
                    raise DatasetCaptureError(f"Model context image is missing: {path}")
                archived = self.trace_writer.archive_screenshot(path)
                item["image_path"] = archived
                refs.append({"path": archived, "role": item.get("field") or "context"})
            context.append(item)

        current = request.get("screenshot_path")
        if current:
            source = Path(current).expanduser().resolve()
            if not source.is_file():
                raise DatasetCaptureError(f"Current model screenshot is missing: {source}")
            archived = self.trace_writer.archive_screenshot(source)
            refs.append({"path": archived, "role": "current",
                         "captured_at_gameplay_s": request.get("elapsed_s")})

        record = {
            "request_id": request_id,
            "episode_id": request.get("episode_id"),
            "game_id": request.get("game_id"),
            "observation_id": observation_id,
            "request_type": request.get("request_type"),
            "state": "prepared",
            "created_at_monotonic_s": request.get("created_at_monotonic_s"),
            "elapsed_gameplay_s": request.get("elapsed_s"),
            "model_configuration": request.get("model_configuration"),
            "system_prompt": request.get("system_prompt") or "",
            "context_entries": context,
            "response_contract": request.get("response_contract"),
            "screenshot_references": refs,
        }
        if not record["system_prompt"]:
            raise DatasetCaptureError(f"Prepared request {request_id} lacks its system prompt")
        self.trace_writer.append_artifact_jsonl("model_requests.jsonl", record)
        self.trace_writer.emit("model.request", record, elapsed_s=record["elapsed_gameplay_s"],
            correlations={"request_id": request_id, "observation_id": observation_id}, critical=True)


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        raise DatasetCaptureError(f"Required artifact is missing: {path}")
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            try:
                value = json.loads(line)
            except json.JSONDecodeError as exc:
                raise DatasetCaptureError(f"Malformed JSONL at {path}:{line_no}: {exc}") from exc
            if not isinstance(value, dict):
                raise DatasetCaptureError(f"Expected JSON object at {path}:{line_no}")
            rows.append(value)
    return rows


def validate_benchmark_run(run_dir: Path, *, require_complete: bool = True) -> dict[str, Any]:
    """Validate a runner output without changing or launching it."""
    run_dir = run_dir.expanduser().resolve()
    try:
        config = json.loads((run_dir / "config.json").read_text(encoding="utf-8"))
        results = json.loads((run_dir / "results.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise DatasetCaptureError(f"Cannot read runner configuration/results in {run_dir}: {exc}") from exc
    if config.get("games") != list(OFFICIAL_GAMES) or config.get("duration_s_per_game") != 300.0:
        raise DatasetCaptureError("Runner output does not match dataset_v1 game/duration protocol")
    if config.get("seed") != 67 or config.get("runs") != 1 or config.get("headless") is not True:
        raise DatasetCaptureError("Runner output does not match dataset_v1 seed/run/headless protocol")
    if config.get("hybrid_config") != "V8.1" or config.get("model") != "gpt-6-luna":
        raise DatasetCaptureError("Runner output does not use the required V8.1 GPT-6-Luna configuration")
    if config.get("reasoning_effort") != "medium":
        raise DatasetCaptureError("Runner output does not use medium reasoning effort")
    if config.get("official_decision_deadline_s") != 0.2:
        raise DatasetCaptureError("Runner output does not use the required 200 ms decision cadence")

    run_rows = results.get("runs", [])
    if not isinstance(run_rows, list) or len(run_rows) != 1:
        raise DatasetCaptureError("Runner results must contain exactly one run")
    game_rows: dict[str, Any] = {}
    episodes: dict[str, Any] = {}
    errors: list[str] = []
    for run in run_rows:
        for row in run.get("games", []):
            game_id = row.get("game_id")
            if game_id in game_rows:
                errors.append(f"{game_id}: duplicate result row")
            game_rows[game_id] = row
    for game_id in OFFICIAL_GAMES:
        result = game_rows.get(game_id)
        if result is None:
            errors.append(f"{game_id}: missing result row")
            continue
        episode_dir = Path(result.get("artifacts", {}).get("directory", ""))
        if not episode_dir.is_absolute():
            episode_dir = (run_dir / episode_dir).resolve()
        if not episode_dir.is_dir():
            errors.append(f"{game_id}: episode directory missing")
            continue
        try:
            observations = _read_jsonl(episode_dir / "observations.jsonl")
            requests = _read_jsonl(episode_dir / "model_requests.jsonl")
            responses = _read_jsonl(episode_dir / "model_responses.jsonl")
            actions = _read_jsonl(episode_dir / "actions.jsonl")
        except DatasetCaptureError as exc:
            errors.append(f"{game_id}: {exc}")
            continue
        request_ids = [str(row.get("request_id") or "") for row in requests]
        response_ids = [str(row.get("request_id") or "") for row in responses]
        duplicate_requests = len(request_ids) - len(set(request_ids))
        duplicate_responses = len(response_ids) - len(set(response_ids))
        observation_ids = [str(row.get("observation_id") or "") for row in observations]
        duplicate_observations = len(observation_ids) - len(set(observation_ids))
        missing_responses = sorted(set(request_ids) - set(response_ids))
        missing_requests = sorted(set(response_ids) - set(request_ids))
        screenshot_errors = 0
        screenshot_dimensions: set[tuple[int, int]] = set()
        previous_step = -1
        previous_time = -1.0
        for row in observations:
            step, elapsed = row.get("step"), row.get("elapsed_s")
            if not isinstance(step, int) or step <= previous_step:
                screenshot_errors += 1
            if not isinstance(elapsed, (int, float)) or elapsed < previous_time:
                screenshot_errors += 1
            previous_step, previous_time = step if isinstance(step, int) else previous_step, float(elapsed) if isinstance(elapsed, (int, float)) else previous_time
            image = (episode_dir / str(row.get("screenshot") or "")).resolve()
            if episode_dir not in image.parents or not image.is_file():
                screenshot_errors += 1
            else:
                try:
                    with image.open("rb") as stream:
                        header = stream.read(24)
                    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
                        screenshot_errors += 1
                    else:
                        width = int.from_bytes(header[16:20], "big")
                        height = int.from_bytes(header[20:24], "big")
                        if width <= 0 or height <= 0:
                            screenshot_errors += 1
                        else:
                            screenshot_dimensions.add((width, height))
                except OSError:
                    screenshot_errors += 1
        prompt_missing = 0
        for row in requests:
            payload = row.get("request_payload")
            legacy_prompt = payload.get("prompt") if isinstance(payload, dict) else None
            if not (row.get("system_prompt") or legacy_prompt):
                prompt_missing += 1
        bad_status = result.get("status") != "complete" or result.get("duration_s") != 300.0
        missing_observations = not observations
        missing_model_requests = not requests
        episode_errors = (duplicate_requests + duplicate_responses + duplicate_observations +
                          len(missing_responses) + len(missing_requests) + screenshot_errors +
                          prompt_missing + int(bad_status) + int(missing_observations) +
                          int(missing_model_requests))
        if episode_errors:
            errors.append(f"{game_id}: {episode_errors} integrity issue(s); duplicate requests={duplicate_requests}, "
                          f"duplicate responses={duplicate_responses}, "
                          f"duplicate observations={duplicate_observations}, "
                          f"unpaired responses={len(missing_responses) + len(missing_requests)}, "
                          f"screenshot/chronology={screenshot_errors}, prompts missing={prompt_missing}, "
                          f"observations missing={missing_observations}, model requests missing={missing_model_requests}, "
                          f"status/duration invalid={bad_status}")
        episodes[game_id] = {
            "episode_id": episode_dir.name,
            "artifact_directory": str(episode_dir),
            "status": result.get("status"),
            "duration_s": result.get("duration_s"),
            "raw_score": result.get("raw_score"),
            "normalized_score": result.get("normalized_score"),
            "observation_count": len(observations),
            "action_count": len(actions),
            "model_request_count": len(requests),
            "model_response_count": len(responses),
            "screenshot_errors": screenshot_errors,
            "screenshot_dimensions": sorted([list(size) for size in screenshot_dimensions]),
            "duplicate_request_ids": duplicate_requests,
            "duplicate_response_ids": duplicate_responses,
            "duplicate_observation_ids": duplicate_observations,
            "unpaired_request_ids": missing_responses,
            "unpaired_response_ids": missing_requests,
            "prompt_records_missing": prompt_missing,
        }
    report = {"valid": not errors, "run_directory": str(run_dir), "episodes": episodes, "errors": errors}
    if require_complete and errors:
        raise DatasetCaptureError("Dataset validation failed: " + "; ".join(errors))
    return report


def _game_metadata() -> dict[str, Any]:
    payload = json.loads(GAME_REGISTRY.read_text(encoding="utf-8"))
    return {"comment": payload.get("comment"), "default_viewport": payload.get("default_viewport"),
            "games": {game_id: payload["games"][game_id] for game_id in OFFICIAL_GAMES}}


def _source_metadata() -> dict[str, Any]:
    def git(*args: str) -> str:
        result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=False)
        return result.stdout.strip() if result.returncode == 0 else ""

    diff = subprocess.run(["git", "diff", "--binary"], cwd=ROOT,
                          capture_output=True, check=False).stdout
    return {"revision": git("rev-parse", "HEAD"), "status": git("status", "--short").splitlines(),
            "dirty": bool(git("status", "--porcelain")),
            "tracked_diff_sha256": hashlib.sha256(diff).hexdigest()}


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + f".{os.getpid()}.tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def _package_capture(config: CaptureConfig, run_root: Path) -> dict[str, Any]:
    runner_output = run_root / "benchmark"
    report = validate_benchmark_run(runner_output)
    _write_json(run_root / "games.json", _game_metadata())
    manifest = {
        "schema_version": 1,
        "dataset_id": "dataset_v1",
        "capture_id": config.resolved_run_id(),
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "complete",
        "recording_configuration": {
            **{**asdict(config), "dataset_root": str(config.dataset_root.expanduser().resolve())},
            "games": list(config.games),
        },
        "source": _source_metadata(),
        "model_profile": {"model": config.model, "reasoning_effort": config.reasoning_effort,
                          "hybrid_config": config.version, "response_mode": "v8.1-coaching"},
        "benchmark_artifact_directory": str(runner_output.resolve()),
        "benchmark_configuration": json.loads((runner_output / "config.json").read_text(encoding="utf-8")),
        "validation": report,
    }
    _write_json(run_root / "manifest.json", manifest)
    return manifest


def capture(config: CaptureConfig, *, dry_run: bool = False) -> int:
    config.validate()
    run_root = config.dataset_root.expanduser().resolve() / "runs" / config.resolved_run_id()
    runner_output = run_root / "benchmark"
    command = benchmark_command(config)
    if dry_run:
        print(json.dumps({"command": command, "run_directory": str(run_root),
                          "benchmark_results_writer": "disabled"}, indent=2))
        return 0
    if run_root.exists() and any(run_root.iterdir()):
        raise DatasetCaptureError(f"Capture path already contains data: {run_root}")
    run_root.mkdir(parents=True, exist_ok=True)
    log_path = run_root / "runner.log"
    environment = dict(os.environ)
    environment["GCA_DATASET_CAPTURE"] = "1"
    with log_path.open("w", encoding="utf-8") as log:
        proc = subprocess.run(command, cwd=ROOT, env=environment, stdout=log, stderr=subprocess.STDOUT,
                              text=True, check=False)
    if proc.returncode:
        _write_json(run_root / "capture-failure.json", {
            "status": "failed", "exit_code": proc.returncode,
            "log": str(log_path), "benchmark_directory": str(runner_output),
        })
        raise DatasetCaptureError(f"Gameplay runner failed ({proc.returncode}); see {log_path}")
    _package_capture(config, run_root)
    return 0


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description=__doc__)
    commands = root.add_subparsers(dest="command", required=True)
    for name in ("plan", "capture"):
        command = commands.add_parser(name)
        command.add_argument("--dataset-root", type=Path, default=DEFAULT_DATASET_ROOT)
        command.add_argument("--run-id", default="")
    validate = commands.add_parser("validate")
    validate.add_argument("run_directory", type=Path)
    validate.add_argument("--allow-incomplete", action="store_true")
    return root


def main(argv: list[str] | None = None) -> int:
    args = parser().parse_args(argv)
    if args.command in {"plan", "capture"}:
        config = CaptureConfig(dataset_root=args.dataset_root, run_id=args.run_id)
        return capture(config, dry_run=args.command == "plan")
    print(json.dumps(validate_benchmark_run(args.run_directory,
        require_complete=not args.allow_incomplete), indent=2))
    return 0


__all__ = ["CaptureConfig", "DatasetCaptureError", "EpisodeRequestJournal", "benchmark_command",
           "capture", "main", "validate_benchmark_run"]


if __name__ == "__main__":
    raise SystemExit(main())
