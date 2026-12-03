"""Deterministic benchmark analysis with staged, resumable Codex investigation."""
from __future__ import annotations

import json
import gzip
import hashlib
import math
import os
import re
import shutil
import statistics
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any

from gca.gga import OFFICIAL_GAME_ORDER
from tools.codex_session import CodexSession, logged_usage
from .checks import run_checks, _profile_mismatches
from .priority_checks import original_coverage
from .runtime_evidence import episode_runtime
from . import staged

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_ANALYSIS_MODEL = "gpt-6-luna"
DEFAULT_ANALYSIS_REASONING = "medium"
GITHUB_FILE_LIMIT_BYTES = 100 * 1024 * 1024
PUBLISHED_FILE_CHUNK_BYTES = 90 * 1024 * 1024
_SENSITIVE_KEY = re.compile(
    r"(?:api[_-]?key|authorization|password|passwd|client[_-]?secret|"
    r"access[_-]?token|refresh[_-]?token|hf[_-]?token|github[_-]?token|"
    r"private[_-]?key|credential)", re.I)
_SENSITIVE_VALUE = re.compile(
    r"(?i)(?:\bBearer\s+[A-Za-z0-9._~+/-]{12,}|"
    r"\b(?:hf_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,}|"
    r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"xox[baprs]-[A-Za-z0-9-]{20,})|"
    r"https?://[^/@\s:]+:[^/@\s]+@|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)")


def _scan_sensitive_value(value: Any, *, location: str = "$") -> list[dict[str, str]]:
    findings: list[dict[str, str]] = []
    if isinstance(value, dict):
        for key, child in value.items():
            key_text = str(key)
            child_location = f"{location}.{key_text}"
            if _SENSITIVE_KEY.search(key_text):
                findings.append({"location": child_location, "kind": "sensitive_field_name"})
            findings.extend(_scan_sensitive_value(child, location=child_location))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            findings.extend(_scan_sensitive_value(child, location=f"{location}[{index}]"))
    elif isinstance(value, str):
        if _SENSITIVE_VALUE.search(value):
            findings.append({"location": location, "kind": "credential_pattern"})
    return findings


def _scan_raw_file(path: Path) -> list[dict[str, Any]]:
    """Scan JSON/JSONL raw evidence without placing secret values in diagnostics."""
    findings: list[dict[str, Any]] = []
    suffix = path.name
    if suffix.endswith(".json"):
        try:
            findings.extend({"line": 1, **item} for item in
                            _scan_sensitive_value(json.loads(path.read_text(encoding="utf-8"))))
            return findings
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            pass
    with path.open("rb") as stream:
        for line_number, raw in enumerate(stream, 1):
            text = raw.decode("utf-8", errors="replace")
            try:
                parsed = json.loads(text)
            except json.JSONDecodeError:
                parsed = text
            findings.extend({"line": line_number, **item} for item in _scan_sensitive_value(parsed))
    return findings


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _copy_atomic(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destination.parent, prefix=".raw-", delete=False) as out:
        temporary = Path(out.name)
        try:
            with source.open("rb") as incoming:
                shutil.copyfileobj(incoming, out, length=1024 * 1024)
            out.flush()
            os.fsync(out.fileno())
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    os.replace(temporary, destination)


def _gzip_temp(source: Path, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=directory, prefix=".raw-gz-", delete=False) as out:
        temporary = Path(out.name)
    try:
        with source.open("rb") as incoming, temporary.open("wb") as raw_out:
            with gzip.GzipFile(filename="", mode="wb", fileobj=raw_out, mtime=0) as compressed:
                shutil.copyfileobj(incoming, compressed, length=1024 * 1024)
            raw_out.flush()
            os.fsync(raw_out.fileno())
        return temporary
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def _decompressed_sha256(paths: list[Path]) -> str:
    digest = hashlib.sha256()
    with tempfile.NamedTemporaryFile(prefix="abti-raw-gz-", delete=False) as joined:
        combined = Path(joined.name)
        try:
            for path in paths:
                with path.open("rb") as part:
                    shutil.copyfileobj(part, joined, length=1024 * 1024)
            joined.flush()
        finally:
            joined.close()
    try:
        with gzip.open(combined, "rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        return digest.hexdigest()
    finally:
        combined.unlink(missing_ok=True)


def _publish_raw_file(source: Path, destination_root: Path, relative: Path, *,
                      max_file_bytes: int = GITHUB_FILE_LIMIT_BYTES) -> dict[str, Any]:
    scan = _scan_raw_file(source)
    source_hash = _sha256_file(source)
    entry: dict[str, Any] = {"source": str(relative), "size_bytes": source.stat().st_size,
        "sha256": source_hash, "sensitive_scan": "blocked" if scan else "clean",
        "findings": scan, "published_files": [], "status": "blocked_sensitive_content" if scan else "pending"}
    if scan:
        return entry
    target = destination_root / relative
    if source.stat().st_size <= max_file_bytes:
        if target.exists():
            published_hash = _sha256_file(target)
            if published_hash != source_hash:
                entry["status"] = "published_source_mismatch"
                entry["published_files"] = [str(target.relative_to(destination_root))]
                return entry
        else:
            _copy_atomic(source, target)
        entry["published_files"] = [str(target.relative_to(destination_root))]
    else:
        compressed_target = target.with_name(target.name + ".gz")
        existing_parts = sorted(target.parent.glob(target.name + ".gz.part[0-9][0-9][0-9][0-9]"))
        if compressed_target.exists():
            published_paths = [compressed_target]
            published_hash = _decompressed_sha256(published_paths)
        elif existing_parts:
            published_paths = existing_parts
            published_hash = _decompressed_sha256(published_paths)
        else:
            temporary = _gzip_temp(source, target.parent)
            try:
                if temporary.stat().st_size <= max_file_bytes:
                    os.replace(temporary, compressed_target)
                    published_paths = [compressed_target]
                else:
                    published_paths = []
                    chunk_size = min(PUBLISHED_FILE_CHUNK_BYTES, max_file_bytes)
                    with temporary.open("rb") as stream:
                        part = 0
                        while True:
                            block = stream.read(chunk_size)
                            if not block:
                                break
                            part += 1
                            published = target.with_name(target.name + f".gz.part{part:04d}")
                            with tempfile.NamedTemporaryFile(dir=published.parent,
                                    prefix=".raw-part-", delete=False) as out:
                                staged_part = Path(out.name)
                                out.write(block); out.flush(); os.fsync(out.fileno())
                            os.replace(staged_part, published)
                            published_paths.append(published)
            finally:
                temporary.unlink(missing_ok=True)
            published_hash = _decompressed_sha256(published_paths)
        entry["published_files"] = [str(path.relative_to(destination_root)) for path in published_paths]
        if any(path.stat().st_size > max_file_bytes for path in published_paths):
            raise ValueError(f"published raw evidence exceeds file-size limit: {relative}")
        if published_hash != source_hash:
            entry["status"] = "published_source_mismatch"
            return entry
    entry["status"] = "published"
    return entry


def _publish_raw_evidence(root: Path, run_id: str, destination: Path) -> dict[str, Any]:
    expected: list[tuple[Path, Path]] = [(root / "config.json", Path("config.json")),
        (root / "results.json", Path("results.json"))]
    files, missing = [], []
    episode_root = root / "episodes"
    episode_dirs = sorted(path for path in episode_root.iterdir() if path.is_dir()) if episode_root.is_dir() else []
    if not episode_dirs:
        missing.append({"source": "episodes/", "reason": "no episode evidence directories are available"})
    for episode in episode_dirs:
        expected.extend(((episode / "trace.jsonl", Path("episodes") / episode.name / "trace.jsonl"),
                         (episode / "trace_metrics.json", Path("episodes") / episode.name / "trace_metrics.json")))
    for source, relative in expected:
        if not source.is_file():
            missing.append({"source": str(relative), "reason": "source file is missing"})
            continue
        try:
            files.append(_publish_raw_file(source, destination, relative))
        except (OSError, ValueError, gzip.BadGzipFile) as exc:
            missing.append({"source": str(relative), "reason": f"publication failed: {type(exc).__name__}: {exc}"})
    try:
        source_directory = str(root.resolve().relative_to(ROOT.resolve()))
    except ValueError:
        source_directory = root.name
    try:
        destination_directory = str(destination.resolve().relative_to(ROOT.resolve()))
    except ValueError:
        destination_directory = destination.name
    manifest = {"schema_version": 1, "run_id": run_id, "source_directory": source_directory,
        "destination_directory": destination_directory, "file_limit_bytes": GITHUB_FILE_LIMIT_BYTES,
        "lossless_gzip_threshold_bytes": GITHUB_FILE_LIMIT_BYTES,
        "files": files, "missing_evidence": missing,
        "status": "complete" if not missing and all(row["status"] == "published" for row in files) else "incomplete"}
    destination.mkdir(parents=True, exist_ok=True)
    staged.atomic_json(destination / "raw-evidence-manifest.json", manifest)
    return manifest


def _git_run_directory(run_id: str, root: Path, config: dict[str, Any]) -> Path:
    """Keep same timestamp run IDs from different versions in separate folders."""
    base = ROOT / "abti" / run_id
    source = str(root.resolve())
    try:
        source_relative = str(root.resolve().relative_to(ROOT.resolve()))
    except ValueError:
        source_relative = root.name
    existing_manifest = _read_json(base / "raw-evidence-manifest.json") if base.is_dir() else {}
    existing_analysis = _read_json(base / "analysis.json") if base.is_dir() else {}
    existing_source = (existing_manifest.get("source_directory") or
        existing_analysis.get("artifact_directory"))
    if existing_source is None and (base / "config.json").is_file():
        existing_config = _read_json(base / "config.json")
        if existing_config != config:
            existing_source = "different_published_configuration"
    if not base.exists() or existing_source in {None, source, source_relative}:
        return base
    version = re.sub(r"[^A-Za-z0-9._-]+", "_", str(config.get("benchmark_version") or "unknown"))
    candidate = ROOT / "abti" / f"{run_id}--{version}"
    suffix = 2
    while candidate.exists():
        manifest = _read_json(candidate / "raw-evidence-manifest.json")
        if manifest.get("source_directory") in {source, source_relative}:
            return candidate
        candidate = ROOT / "abti" / f"{run_id}--{version}-{suffix}"
        suffix += 1
    return candidate


def _read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def _read_jsonl(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    rows, bad = [], []
    if path.is_file():
        with path.open(encoding="utf-8", errors="replace") as stream:
            for number, line in enumerate(stream, 1):
                try:
                    value = json.loads(line)
                    if isinstance(value, dict): rows.append(value)
                    else: bad.append(f"{path.name}:{number}")
                except json.JSONDecodeError:
                    bad.append(f"{path.name}:{number}")
    return rows, bad


def _episodes(root: Path) -> list[Path]:
    if (root / "episodes").is_dir():
        return sorted(p for p in (root / "episodes").iterdir() if p.is_dir())
    if (root / "trace.jsonl").is_file(): return [root]
    return sorted({p.parent for p in root.rglob("trace.jsonl")})


def _load_episode(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    events, malformed = _read_jsonl(path / "trace.jsonl")
    metrics = _read_json(path / "trace_metrics.json")
    if not events:
        # Legacy V3–V7 episodes only contain compatibility sidecars.
        for name in ("observations", "decisions", "actions", "inputs", "states", "macros", "model_requests", "model_responses"):
            rows, bad = _read_jsonl(path / f"{name}.jsonl")
            malformed.extend(bad)
            for row in rows:
                events.append({"schema_version": 1, "event_id": f"legacy-{name}-{len(events)+1}",
                    "event_type": f"legacy.{name}", "sequence": len(events)+1,
                    "episode_id": path.name, "game_id": path.name.rsplit("_", 1)[-1],
                    "elapsed_gameplay_s": row.get("elapsed_s", row.get("t")), "payload": row})
    for line in malformed:
        events.append({"schema_version": 1, "event_id": f"malformed-{len(events)}", "event_type": "trace.malformed_line",
            "sequence": len(events)+1, "episode_id": path.name, "payload": {"line": line}})
    if metrics:
        events.append({"schema_version": 1, "event_id": "trace-metrics", "event_type": "runtime.trace_metrics",
            "sequence": len(events)+1, "episode_id": path.name, "game_id": path.name.rsplit("_", 1)[-1], "payload": metrics})
    return events, malformed


def _read_results(root: Path) -> dict[str, Any]:
    result = _read_json(root / "results.json")
    return result or {"status": "missing", "config": _read_json(root / "config.json"), "runs": [], "aggregate_score": None}


def _result_games(results: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {str(row.get("game_id")): row for run in results.get("runs", []) if isinstance(run, dict)
            for row in run.get("games", []) if isinstance(row, dict)}


def _result_game_rows(results: dict[str, Any]) -> list[dict[str, Any]]:
    """Return every game episode without collapsing repeated runs by game ID."""
    runs = [run for run in results.get("runs", []) if isinstance(run, dict)]
    if runs:
        return [{**row, "run_id": row.get("run_id") or run.get("run_id"),
                 "run_seed": row.get("run_seed", run.get("seed"))}
                for run in runs for row in run.get("games", []) if isinstance(row, dict)]
    games = results.get("games", {})
    return list(games.values()) if isinstance(games, dict) else [row for row in games if isinstance(row, dict)]


def _results_complete(results: dict[str, Any], config: dict[str, Any]) -> bool:
    runs = [run for run in results.get("runs", []) if isinstance(run, dict)]
    expected_runs = int(config.get("runs", len(runs) or 1))
    expected_games = [str(game) for game in (config.get("games") or OFFICIAL_GAME_ORDER)]
    if results.get("status") != "complete" or len(runs) != expected_runs:
        return False
    for run in runs:
        rows = [row for row in run.get("games", []) if isinstance(row, dict)]
        by_game: dict[str, list[dict[str, Any]]] = {}
        for row in rows:
            by_game.setdefault(str(row.get("game_id")), []).append(row)
        if set(by_game) != set(expected_games):
            return False
        for game in expected_games:
            matching = by_game[game]
            if (len(matching) != 1 or matching[0].get("status") != "complete" or
                    matching[0].get("score_estimated") or
                    not isinstance(matching[0].get("raw_score"), (int, float)) or
                    not math.isfinite(matching[0]["raw_score"]) or
                    not isinstance(matching[0].get("normalized_score"), (int, float)) or
                    not math.isfinite(matching[0]["normalized_score"])):
                return False
    total = expected_runs * len(expected_games)
    scored = sum(1 for row in _result_game_rows(results)
        if row.get("status") == "complete" and not row.get("score_estimated") and
        isinstance(row.get("raw_score"), (int, float)) and math.isfinite(row["raw_score"]) and
        isinstance(row.get("normalized_score"), (int, float)) and math.isfinite(row["normalized_score"]))
    return total > 0 and scored == total


def _metrics(results: dict[str, Any]) -> dict[str, Any]:
    metrics = results.get("metrics")
    if isinstance(metrics, dict) and metrics: return metrics
    rows = _result_game_rows(results)
    return {"model_calls": sum(int(r.get("model_calls", 0) or 0) for r in rows),
        "execution_errors": sum(int(r.get("execution_errors", r.get("action_failures", 0)) or 0) for r in rows),
        "decision_timeouts": sum(int(r.get("decision_timeouts", 0) or 0) for r in rows),
        "episodes": len(rows), "duration_s": sum(float(r.get("duration_s", 0) or 0) for r in rows)}


def _reference_info(results: dict[str, Any], config: dict[str, Any], references: list[Path]) -> list[dict[str, Any]]:
    current_protocol = (config.get("duration_s_per_game"), tuple(config.get("games") or []), config.get("runs"), config.get("seed"))
    current_invalid = bool(_profile_mismatches(config))
    current_games = _result_games(results)
    current_rows = _result_game_rows(results)
    output = []
    for path in references:
        old = _read_results(path)
        old_config = old.get("config") or _read_json(path / "config.json")
        old_protocol = (old_config.get("duration_s_per_game"), tuple(old_config.get("games") or []), old_config.get("runs"), old_config.get("seed"))
        protocol_same = current_protocol == old_protocol
        old_complete = _results_complete(old, old_config)
        current_complete = _results_complete(results, config)
        old_metrics = old.get("hybrid_metrics") or {}
        current_metrics = results.get("hybrid_metrics") or {}
        def tactical_operational(cfg, hybrid):
            tactical_cfg = cfg.get("tactical_vlm") or {}
            tactical_metrics = hybrid.get("tactical_vlm") or {}
            warmup = tactical_cfg.get("warmup") or {}
            ownership_available = tactical_cfg.get("server_ownership") in {
                "managed_local", "preexisting_endpoint", "external"}
            warmup_available = (isinstance(warmup, dict) and
                warmup.get("status") in {"ready", "complete", "success"})
            successful_gameplay = (int(tactical_metrics.get("submitted", 0) or 0) > 0 and
                int(tactical_metrics.get("requests", 0) or 0) > 0 and
                int(tactical_metrics.get("valid", 0) or 0) > 0)
            return bool(tactical_cfg.get("enabled") and ownership_available and
                warmup_available and successful_gameplay)
        capability_compatible = (
            (config.get("capabilities") or {}) == (old_config.get("capabilities") or {}) and
            tactical_operational(config, current_metrics) == tactical_operational(old_config, old_metrics))
        expected = (protocol_same and current_complete and old_complete and capability_compatible and
                    not current_invalid and not _profile_mismatches(old_config))
        old_rows = _result_game_rows(old)
        old_by_game: dict[str, list[dict[str, Any]]] = {}
        current_by_game: dict[str, list[dict[str, Any]]] = {}
        for row in old_rows:
            old_by_game.setdefault(str(row.get("game_id")), []).append(row)
        for row in current_rows:
            current_by_game.setdefault(str(row.get("game_id")), []).append(row)
        comparison_games = {}
        for game in (config.get("games") or OFFICIAL_GAME_ORDER):
            current_scores = [row.get("normalized_score") for row in current_by_game.get(str(game), [])
                if isinstance(row.get("normalized_score"), (int, float)) and math.isfinite(row["normalized_score"])]
            reference_scores = [row.get("normalized_score") for row in old_by_game.get(str(game), [])
                if isinstance(row.get("normalized_score"), (int, float)) and math.isfinite(row["normalized_score"])]
            comparison_games[str(game)] = {
                "current": statistics.fmean(current_scores) if current_scores else None,
                "reference": statistics.fmean(reference_scores) if reference_scores else None,
                "current_episodes": current_scores, "reference_episodes": reference_scores,
                "episode_count_current": len(current_scores),
                "episode_count_reference": len(reference_scores),
            }
        output.append({"path": str(path), "reference_label": old_config.get("benchmark_version") or path.parent.name,
            "current_duration_s_per_game": config.get("duration_s_per_game"),
            "reference_duration_s_per_game": old_config.get("duration_s_per_game"),
            "compatible": expected, "expected_compatible": expected,
            "reference_status": old.get("status", "unknown"),
            "reference_complete": old_complete, "current_complete": current_complete,
            "capability_compatible": capability_compatible,
            "current_tactical_operational": tactical_operational(config, current_metrics),
            "reference_tactical_operational": tactical_operational(old_config, old_metrics),
            "classification": "controlled_comparison" if expected else
                "invalid_current_configuration" if current_invalid else
                "incomplete_reference" if not old_complete else
                "incomplete_current_run" if not current_complete else "historical_context",
            "aggregate_score": old.get("aggregate_score"),
            "aggregate_delta": results.get("aggregate_score") - old["aggregate_score"] if isinstance(results.get("aggregate_score"),(int,float)) and isinstance(old.get("aggregate_score"),(int,float)) else None,
            "games": comparison_games})
    return output


def _summarize_trace(events_by_episode: dict[str, list[dict[str, Any]]], malformed: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
    total = 0
    games = {}
    for episode, events in events_by_episode.items():
        total += len(events)
        game = next((str(e.get("game_id")) for e in events if e.get("game_id")), episode.rsplit("_",1)[-1])
        scores, actions, durations, inference = [], {}, [], []
        for event in events:
            p = event.get("payload") if isinstance(event.get("payload"),dict) else {}
            kind = event.get("event_type")
            if kind == "evaluator.score":
                reading = p.get("reading") if isinstance(p.get("reading"),dict) else {}
                value = reading.get("value", p.get("best"))
                if isinstance(value,(int,float)):
                    scores.append({"time_s": event.get("elapsed_gameplay_s"), "score": value, "best": p.get("best"), "event_id": event.get("event_id"), "visibility":"evaluator_only"})
            elif kind == "action.execution":
                action = p.get("action") if isinstance(p.get("action"),dict) else {}
                key = str(action.get("action",p.get("action_type","unknown")))
                actions[key] = actions.get(key,0)+1
                if isinstance(action.get("duration"),(int,float)): durations.append(float(action["duration"]))
            elif kind == "model.inference_lifecycle":
                inference.append({"state":p.get("state"),"latency_s":p.get("latency_s")})
        request_types = {}
        request_outcomes = {}
        for event in events:
            p = event.get("payload") if isinstance(event.get("payload"), dict) else {}
            if event.get("event_type") == "model.request":
                key = str(p.get("request_type") or "unknown")
                request_types[key] = request_types.get(key, 0) + 1
            elif event.get("event_type") == "model.response":
                key = str(p.get("request_type") or "unknown")
                state = str(p.get("state") or "unknown")
                request_outcomes.setdefault(key, {})[state] = request_outcomes.setdefault(key, {}).get(state, 0) + 1
        runtime = episode_runtime(events)
        runtime.pop("starvation_intervals")
        requests = [event.get("payload") or {} for event in events if event.get("event_type") == "model.request"]
        payload_sizes = [len(json.dumps(row["request_payload"], ensure_ascii=False).encode("utf-8"))
                         for row in requests if row.get("request_payload") is not None]
        runtime["request_payload_bytes_median"] = statistics.median(payload_sizes) if payload_sizes else None
        component_sizes = {}
        for request in requests:
            payload = request.get("request_payload")
            if isinstance(payload, dict):
                for key, value in payload.items():
                    component_sizes.setdefault(key, []).append(len(json.dumps(value, ensure_ascii=False).encode("utf-8")))
        runtime["request_component_bytes_median"] = {key: statistics.median(values)
                                                       for key, values in component_sizes.items()}
        games[game] = {"episode_id": episode, "events": len(events), "score_progression": scores,
            "action_distribution": actions, "action_duration_mean_s": statistics.fmean(durations) if durations else None,
            "inference_lifecycle": inference, "strategic_request_types": request_types,
            "strategic_request_outcomes": request_outcomes, **runtime}
    return {"episodes": len(events_by_episode), "events": total, "malformed_lines": malformed}, games


def _score_distributions(results: dict[str, Any]) -> dict[str, dict[str, dict[str, Any]]]:
    runs = [row for row in results.get("runs", []) if isinstance(row, dict)]
    def summarize(values: list[float]) -> dict[str, Any]:
        if not values:
            return {"n": 0, "mean": None, "median": None, "min": None, "max": None, "stdev": None}
        # Preserve machine-readable precision. Markdown formatting may round for
        # display, but comparisons and downstream tooling use the original values.
        return {"n": len(values), "mean": statistics.fmean(values),
            "median": statistics.median(values), "min": min(values),
            "max": max(values),
            "stdev": statistics.stdev(values) if len(values) > 1 else None}
    result: dict[str, dict[str, dict[str, Any]]] = {"Aggregate": {}}
    aggregate_values = [float(run["aggregate_score"]) for run in runs
        if isinstance(run.get("aggregate_score"), (int, float)) and math.isfinite(run["aggregate_score"])]
    result["Aggregate"]["normalized"] = summarize(aggregate_values)
    for game in OFFICIAL_GAME_ORDER:
        game_runs = [item for run in runs for item in run.get("games", [])
                     if isinstance(item, dict) and item.get("game_id") == game]
        result[game] = {}
        for metric in ("raw_score", "normalized_score"):
            values = [float(item[metric]) for item in game_runs
                if isinstance(item.get(metric), (int, float)) and math.isfinite(item[metric])]
            result[game][metric] = summarize(values)
    return result


def _benchmark_report(data: dict[str, Any]) -> str:
    benchmark, config, metrics = data["benchmark"], data["benchmark"]["config"], data["benchmark"]["metrics"]
    lines = ["# Benchmark Report", "", "## Configuration", "", f"- Validity: **{data['configuration_validity']}**",
        f"- Version / run: `{config.get('benchmark_version')}` / `{config.get('run_id')}`",
        f"- Games / duration / runs / seed / headless: `{config.get('games')}` / `{config.get('duration_s_per_game')}s` / `{config.get('runs')}` / `{config.get('seed')}` / `{config.get('headless')}`",
        f"- Execution profile: `{config.get('hybrid_config') or config.get('agent')}` / `{config.get('hybrid_response_mode') or 'N/A'}`",
        f"- Artifact profile: `{config.get('artifact_profile', 'diagnostic (legacy)')}`",
        f"- Model: `{config.get('model')}` / `{config.get('reasoning_effort') or config.get('model_thinking')}`; backend `{config.get('backend')}`",
        f"- Source revision: `{config.get('source_revision') or 'N/A'}`", "", "## Scores", "",
        "| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |", "|---|---|---:|---:|---:|---:|---:|---:|"]
    for game in OFFICIAL_GAME_ORDER:
        row = benchmark["games"].get(game,{})
        lines.append(f"| {game} | {row.get('status','missing')} | {row.get('raw_score','N/A')} | {row.get('normalized_score','N/A')} | {row.get('duration_s','N/A')} | {row.get('model_calls','N/A')} | {row.get('execution_errors',0)} | {row.get('decision_timeouts',0)} |")
    distributions = data.get("score_distributions") or {}
    if distributions:
        lines += ["", "## Repeated-run score distributions", "",
            "Scores are calculated independently for each run; standard deviation is sample SD and is N/A for one run.", "",
            "| Scope | Metric | n | Mean | Median | Min | Max | Sample SD |", "|---|---|---:|---:|---:|---:|---:|---:|"]
        for scope, metrics_by_name in distributions.items():
            for metric, stats in metrics_by_name.items():
                lines.append(f"| {scope} | {metric} | {stats['n']} | {stats['mean']} | {stats['median']} | {stats['min']} | {stats['max']} | {stats['stdev']} |")
    lines += ["", "## Visual lifecycle and action execution", ""]
    for game, row in data.get("per_game", {}).items():
        lines.append(f"### {game}")
        for key in ("lifecycle_state_seconds", "lifecycle_state_percent", "lifecycle_transitions",
                    "active_gameplay_s", "lifecycle_owned_s", "longest_lifecycle_without_input_s",
                    "cpu_suppressed_by_lifecycle", "recovery", "recognized_signatures", "action_rejections",
                    "time_to_first_active_s", "death_count", "restart_latency_mean_s", "restart_count",
                    "score_reset_count", "score_resets", "score_gained_per_active_second",
                    "objective_rewards_by_execution_type",
                    "physical_inputs", "dispatch_rate_hz", "dispatched_actions", "completed_actions",
                    "request_payload_bytes_median", "request_component_bytes_median"):
            value = row.get(key)
            lines.append(f"- {key}: `{json.dumps(value, sort_keys=True) if value is not None else 'N/A'}`")
        lines.append("")
    lines += ["", f"Official aggregate: **{benchmark.get('aggregate_score','N/A')}**; scoring coverage `{benchmark.get('scoring_coverage','N/A')}`.", "",
        "## Performance and inference", "", "| Metric | Value |", "|---|---|"]
    for key in ("latency_s","effective_actions","effective_actions_per_s","model_calls","tokens","execution_errors","decision_timeouts","episodes","duration_s"):
        if key in metrics: lines.append(f"| {key} | `{json.dumps(metrics[key],sort_keys=True) if isinstance(metrics[key],(dict,list)) else metrics[key]}` |")
    for game, row in data.get("per_game", {}).items():
        if row.get("strategic_request_types") or row.get("strategic_request_outcomes"):
            lines.append(f"| {game} strategic request types | `{json.dumps(row.get('strategic_request_types', {}), sort_keys=True)}` |")
            lines.append(f"| {game} strategic request outcomes | `{json.dumps(row.get('strategic_request_outcomes', {}), sort_keys=True)}` |")
    visual_rows = [(f"{row.get('run_id', 'run')}/{row.get('game_id', 'unknown')}",
                    row.get("visual_processing") or {})
                   for row in benchmark.get("episodes", [])
                   if isinstance(row, dict) and row.get("visual_processing")]
    if visual_rows:
        lines += ["", "## Visual processing throughput", "",
            "| Game | Capture FPS | Preprocessing FPS | Worker FPS | Frame age mean (s) | Preprocess drops | Worker drops |",
            "|---|---:|---:|---|---:|---:|---|"]
        for game, visual in visual_rows:
            lines.append(f"| {game} | {visual.get('capture_fps_mean', 'N/A')} | "
                f"{visual.get('preprocessing_throughput_hz_mean', 'N/A')} | "
                f"`{json.dumps(visual.get('visual_worker_throughput_hz', {}), sort_keys=True)}` | "
                f"{visual.get('frame_age_mean_s', 'N/A')} | {visual.get('dropped_frames', 'N/A')} | "
                f"`{json.dumps(visual.get('visual_worker_dropped_frames', {}), sort_keys=True)}` |")
    frequency_rows = [(f"{row.get('run_id', 'run')}/{row.get('game_id', 'unknown')}",
                       row.get("inference_frequency_hz"))
                      for row in benchmark.get("episodes", [])
                      if isinstance(row, dict) and row.get("inference_frequency_hz")]
    if frequency_rows:
        lines += ["", "## Inference frequency", "",
            "| Game | Model requests Hz | Strategic requests Hz | Tactical submitted Hz | Tactical successful Hz |",
            "|---|---:|---:|---:|---:|"]
        for game, frequencies in frequency_rows:
            lines.append(f"| {game} | {frequencies.get('all_model_requests', 'N/A')} | "
                f"{frequencies.get('strategic_requests', 'N/A')} | "
                f"{frequencies.get('tactical_submitted', 'N/A')} | "
                f"{frequencies.get('tactical_successful', 'N/A')} |")
    tactical = (benchmark.get("hybrid_metrics") or {}).get("tactical_vlm")
    if tactical:
        lines += ["", "## Tactical VLM", "",
            f"Server `{(config.get('tactical_vlm') or {}).get('server_ownership', 'unknown')}`; warm-up `{((config.get('tactical_vlm') or {}).get('warmup') or {}).get('status', 'not recorded')}`; model `{(config.get('tactical_vlm') or {}).get('model', 'N/A')}`; startup error `{(config.get('tactical_vlm') or {}).get('server_error', 'none')}`.",
            f"Requests `{tactical.get('requests')}`; valid / invalid / expired / abstained `{tactical.get('valid')}` / `{tactical.get('invalid')}` / `{tactical.get('expired')}` / `{tactical.get('abstained')}`; errors `{tactical.get('errors')}`.",
            f"Latency mean / p95 / p99 `{(tactical.get('latency_s') or {}).get('mean')}` / `{(tactical.get('latency_s') or {}).get('p95')}` / `{(tactical.get('latency_s') or {}).get('p99')}` seconds; recommendation age mean / p95 `{(tactical.get('recommendation_age_s') or {}).get('mean')}` / `{(tactical.get('recommendation_age_s') or {}).get('p95')}` seconds.",
            f"CPU agreement `{tactical.get('cpu_agreement')}`; accepted / selected / dispatched `{tactical.get('accepted')}` / `{tactical.get('selected')}` / `{tactical.get('dispatched')}`; text / image / output tokens `{tactical.get('text_input_tokens')}` / `{tactical.get('image_tokens')}` / `{tactical.get('output_tokens')}`.",
            f"GPU telemetry available: `{tactical.get('gpu_telemetry_available')}`."]
    storage = benchmark.get("artifact_storage") or {}
    lines += ["", "## Artifact and instrumentation footprint", "",
        f"- Total: `{storage.get('total_mib', 'N/A')} MiB` ({storage.get('total_bytes', 'N/A')} bytes)",
        f"- Bytes by category: `{json.dumps(storage.get('bytes_by_category', {}), sort_keys=True)}`",
        f"- Instrumentation total / mean per decision: `{storage.get('instrumentation_overhead_s', 'N/A')} s` / `{storage.get('instrumentation_overhead_mean_ms_per_decision', 'N/A')} ms/decision`",
        f"- Essential trace events dropped: `{sum(int((row.get('trace_metrics') or {}).get('dropped_essential', 0)) for row in benchmark.get('games', {}).values()) if isinstance(benchmark.get('games'), dict) else 'see episode metrics'}`"]
    lines += ["", "## Historical comparisons", "", "| Reference | Current duration (s) | Reference duration (s) | Classification | Compatible | Aggregate | Delta |", "|---|---:|---:|---|---:|---:|---:|"]
    for ref in data["references"]:
        lines.append(f"| {ref['reference_label']} | {ref.get('current_duration_s_per_game','N/A')} | {ref.get('reference_duration_s_per_game','N/A')} | {ref['classification']} | {ref['compatible']} | {ref.get('aggregate_score','N/A')} | {ref.get('aggregate_delta','N/A')} |")
    if not data["references"]: lines.append("| None selected | N/A | N/A | N/A | N/A | N/A | N/A |")
    if data["configuration_validity"] == "invalid": lines += ["", "This benchmark is preserved as historical diagnostic evidence and excluded from controlled comparisons."]
    return "\n".join(lines)+"\n"


def _deterministic_report(checks: list[dict[str, Any]]) -> str:
    lines = ["# Trace Analysis", "", "## Deterministic checks", ""]
    for row in checks:
        lines += [f"### {row['check_id']} — {row['description']}: {row['status']}", f"Expected: {row['expected']}"]
        if row.get("explanation"): lines.append(f"Observed: {row['explanation']}")
        if row.get("observed") is not None: lines.append("Value: `"+json.dumps(row["observed"],ensure_ascii=False,sort_keys=True)+"`")
        for ev in row.get("evidence",[]): lines.append(f"Evidence: `{ev.get('artifact')}` event `{ev.get('event_id')}` at `{ev.get('elapsed_gameplay_s')}s`.")
        lines.append("")
    return "\n".join(lines)


def _path_readable(path: Path) -> bool:
    try:
        with path.open("rb") as stream:
            stream.read(1)
        return True
    except OSError:
        return False


def _investigation_access(root: Path, references: list[Path], games: list[str]) -> dict[str, Any]:
    """Check all evidence classes before Codex starts; paths are absolute in reports."""
    root = root.expanduser().resolve()
    source_paths = [
        ROOT / "AGENTS.md", ROOT / "docs/design/GCA-reference-design-v0.2.md",
        ROOT / "docs/design/functional-mapping.md", ROOT / "tools/abti/analysis.py",
        ROOT / "gca/gga_benchmark.py", ROOT / "harnesses/hybrid.py",
    ]
    source_missing = [str(path.resolve()) for path in source_paths
                      if not path.is_file() or not _path_readable(path)]
    missing: list[str] = []
    current_missing: list[str] = []

    def require(path: Path, *, current: bool) -> bool:
        resolved = path.resolve()
        if resolved.is_file() and _path_readable(resolved):
            return True
        missing.append(str(resolved))
        if current:
            current_missing.append(str(resolved))
        return False

    for name in ("config.json", "results.json"):
        require(root / name, current=True)
    try:
        run_config = json.loads((root / "config.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        run_config = {}
    artifact_profile = run_config.get("artifact_profile", "diagnostic")
    episode_dirs = [path.resolve() for path in (root / "episodes").iterdir()
                    if path.is_dir()] if (root / "episodes").is_dir() else []
    episode_inventory: dict[str, dict[str, Any]] = {}
    for game in games:
        episode = next((path for path in episode_dirs if path.name.endswith(f"_{game}")), None)
        if episode is None:
            current_missing.append(f"{root}/episodes/*_{game}")
            continue
        required = (("trace.jsonl",) if artifact_profile == "lean" else
                    ("trace.jsonl", "observations.jsonl", "inputs.jsonl",
                     "model_requests.jsonl", "model_responses.jsonl", "video.webm"))
        available = {name: require(episode / name, current=True) for name in required}
        screenshots = [path for folder in ("evidence", "screenshots", "observations")
                       if (episode / folder).is_dir()
                       for pattern in ("*.png", "*.jpg", "*.jpeg")
                       for path in (episode / folder).glob(pattern)]
        screenshot_ok = bool(screenshots) and _path_readable(screenshots[0])
        if not screenshot_ok and artifact_profile != "lean":
            missing.append(str((episode / "screenshots").resolve()))
            current_missing.append(str((episode / "screenshots").resolve()))
        episode_inventory[game] = {
            "directory": str(episode), "artifact_profile": artifact_profile,
            "files": available,
            "screenshots": len(screenshots), "screenshot_readable": screenshot_ok,
            "optional_artifacts_omitted": (["continuous screenshots", "video.webm",
                "observations.jsonl", "inputs.jsonl", "model_requests.jsonl",
                "model_responses.jsonl", "timeline.html"] if artifact_profile == "lean" else []),
        }

    reference_inventory = []
    for reference in references:
        reference = reference.expanduser().resolve()
        ref_missing = [str((reference / name).resolve()) for name in ("config.json", "results.json")
                       if not (reference / name).is_file() or not _path_readable(reference / name)]
        traces = list((reference / "episodes").glob("*/trace.jsonl")) if (reference / "episodes").is_dir() else []
        if not traces:
            ref_missing.append(str((reference / "episodes").resolve()))
        reference_inventory.append({"directory": str(reference),
                                    "status": "available" if not ref_missing else "partial",
                                    "trace_files": len(traces), "missing": ref_missing})
        missing.extend(ref_missing)

    if source_missing:
        current_missing.extend(source_missing)
        missing.extend(source_missing)
    status = "blocked" if current_missing else "partial" if missing else "available"
    return {
        "status": status, "artifact_directory": str(root),
        "source_root": str(ROOT.resolve()), "source_files": [str(p.resolve()) for p in source_paths],
        "source_missing": source_missing, "games": episode_inventory,
        "references": reference_inventory, "missing": missing,
    }


def _verified_evidence_references(
    references: Any, *, artifact_root: Path, reference_roots: list[Path], games: list[str]
) -> list[dict[str, Any]]:
    if not isinstance(references, list):
        return []
    allowed_roots = [artifact_root.resolve(), ROOT.resolve(), *(p.resolve() for p in reference_roots)]
    verified = []
    for item in references:
        if not isinstance(item, dict):
            continue
        raw_path = item.get("artifact_path")
        game = item.get("game_id")
        evidence = item.get("evidence")
        if not isinstance(raw_path, str) or not raw_path.strip() or not isinstance(evidence, str) or not evidence.strip():
            continue
        path = Path(raw_path).expanduser()
        if not path.is_absolute():
            path = artifact_root / path
        path = path.resolve()
        if not path.is_file() or not _path_readable(path):
            continue
        if not any(path.is_relative_to(base) for base in allowed_roots):
            continue
        if game not in games and game != "source":
            continue
        event_id = item.get("event_id")
        if event_id is not None:
            if not isinstance(event_id, str) or not event_id:
                continue
            if path.suffix == ".jsonl":
                found = False
                try:
                    with path.open(encoding="utf-8", errors="replace") as stream:
                        for line in stream:
                            try:
                                if json.loads(line).get("event_id") == event_id:
                                    found = True
                                    break
                            except (json.JSONDecodeError, AttributeError):
                                continue
                except OSError:
                    continue
                if not found:
                    continue
        verified.append({**item, "artifact_path": str(path)})
    return verified


def _investigation_result(
    response: dict[str, Any], *, access: dict[str, Any], duration_s: float,
    token_usage: dict[str, int] | None, artifact_root: Path, reference_roots: list[Path],
    games: list[str],
) -> dict[str, Any]:
    claimed_games = response.get("inspected_games")
    inspected = list(dict.fromkeys(g for g in claimed_games if g in games)) if isinstance(claimed_games, list) else []
    evidence = _verified_evidence_references(
        response.get("evidence_references"), artifact_root=artifact_root,
        reference_roots=reference_roots, games=games)
    limitations = [str(item) for item in response.get("evidence_limitations", [])
                   if isinstance(item, str) and item.strip()] if isinstance(response.get("evidence_limitations"), list) else []
    missing_game_evidence = [game for game in games if not any(item.get("game_id") == game for item in evidence)]
    claimed_status = response.get("status")
    if access.get("status") == "blocked":
        status = "failed"
    elif claimed_status == "failed" or not evidence:
        status = "failed"
    elif (claimed_status == "complete" and access.get("status") == "available"
          and set(inspected) == set(games) and not missing_game_evidence and not limitations):
        status = "complete"
    else:
        status = "limited"
        if missing_game_evidence:
            limitations.append("No verified artifact reference was returned for: " + ", ".join(missing_game_evidence))
        if set(inspected) != set(games):
            limitations.append("Codex did not report inspecting all required games.")
        if access.get("status") != "available":
            limitations.extend(access.get("missing", []))
    issues = {issue["issue_id"]: issue for issue in response.get("issues", [])
              if isinstance(issue, dict) and issue.get("issue_id")}
    failure_reason = response.get("failure_reason")
    if status == "failed" and not failure_reason:
        failure_reason = "Codex did not produce verifiable artifact-backed findings."
    return {
        "status": status, "artifact_access": access, "inspected_games": inspected,
        "evidence_references": evidence, "evidence_limitations": list(dict.fromkeys(limitations)),
        "failure_reason": failure_reason if status == "failed" else None,
        "duration_s": round(duration_s, 3), "token_usage": token_usage,
        "issues": list(issues.values()), "issue_count": len(issues),
        "actionable_improvement_count": sum(bool(issue.get("correction") and issue.get("test")
            and issue.get("acceptance")) for issue in issues.values()),
        "trace_analysis": response.get("trace_analysis", ""),
        "improvements": response.get("improvements", ""),
        "quality_notes": response.get("quality_notes", ""),
    }


def _investigate(data: dict[str, Any], model: str, reasoning: str, timeout_s: int,
                 *, artifact_root: Path, references: list[Path]) -> dict[str, Any]:
    games = list(data["benchmark"]["config"].get("games") or OFFICIAL_GAME_ORDER)
    artifact_root = artifact_root.expanduser().resolve()
    references = [path.expanduser().resolve() for path in references]
    access = _investigation_access(artifact_root, references, games)
    compact_games = {}
    for game, row in data.get("per_game", {}).items():
        scores = row.get("score_progression", [])
        compact_games[game] = {"episode_id": row.get("episode_id"), "score_samples": len(scores),
            "first_score": scores[0] if scores else None, "last_score": scores[-1] if scores else None,
            "best_score": max((x.get("best", x.get("score")) for x in scores if isinstance(x.get("best", x.get("score")), (int,float))), default=None),
            "action_distribution": row.get("action_distribution"), "action_duration_mean_s": row.get("action_duration_mean_s"),
            "benchmark_metrics": row.get("benchmark_metrics")}
    benchmark = data["benchmark"]
    compact_benchmark = {"status": benchmark.get("status"), "aggregate_score": benchmark.get("aggregate_score"),
        "scoring_coverage": benchmark.get("scoring_coverage"), "config": benchmark.get("config"),
        "metrics": {k: benchmark.get("metrics", {}).get(k) for k in ("latency_s", "effective_actions", "effective_actions_per_s", "model_calls", "tokens", "execution_errors", "decision_timeouts", "episodes", "duration_s")},
        "games": {game: {k: row.get(k) for k in ("game_id", "status", "raw_score", "normalized_score", "duration_s", "seed", "model_calls", "effective_actions", "effective_actions_per_s", "execution_errors", "decision_timeouts", "latency_s")}
            for game, row in benchmark.get("games", {}).items()}}
    investigation_context = {"artifact_directory": str(artifact_root),
        "repository_root": str(ROOT.resolve()), "historical_reference_directories": [str(p) for p in references],
        "artifact_access": access, "configuration_validity": data["configuration_validity"],
        "benchmark": compact_benchmark, "checks": [{k: row.get(k) for k in ("check_id","status","severity","description","expected","observed","explanation","evidence")}
            for row in data["checks"]], "references": data["references"], "trace_summary": data["trace_summary"], "per_game": compact_games}
    roadmap_paths = ["AGENTS.md", "docs/roadmap.md", "docs/design/functional-mapping.md",
                     "docs/architecture.md", "docs/abti-issues.md"]
    version = str(benchmark.get("config", {}).get("hybrid_config") or "")
    experiment = next((path for path in (ROOT / "docs/experiments").glob("*.md")
                       if path.stem == version), None)
    if experiment:
        roadmap_paths.append(str(experiment.relative_to(ROOT)))
    investigation_context["roadmap_sources"] = {
        name: (ROOT / name).read_text(encoding="utf-8")
        for name in roadmap_paths if (ROOT / name).is_file()
    }
    start = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="abti-codex-") as temp:
        log=Path(temp)/"codex.jsonl"
        session=CodexSession(root=ROOT.resolve(),run_dir=Path(temp).resolve(),model=model,reasoning_effort=reasoning,
            turn_timeout_s=timeout_s,record_events=True,wait_for_usage_limit=False)
        sandbox_access = session.readonly_sandbox_preflight()
        access["sandbox"] = sandbox_access
        if access["status"] == "blocked" or sandbox_access.get("status") != "available":
            access["status"] = "blocked"
            reason = sandbox_access.get("error") or "Required source or benchmark evidence is not readable."
            return _investigation_result(
                {"status": "failed", "failure_reason": reason,
                 "evidence_limitations": [reason],
                 "trace_analysis": "Codex investigation was not started because the read-only artifact access preflight failed.",
                 "improvements": "# Improvements\n\nNo Codex recommendations were generated because artifact access was unavailable.\n",
                 "quality_notes": reason},
                access=access, duration_s=time.monotonic()-start, token_usage=None,
                artifact_root=artifact_root, reference_roots=references, games=games)
        schema={
            "type":"object", "properties":{
                "status":{"type":"string","enum":["complete","limited","failed"]},
                "inspected_games":{"type":"array","items":{"type":"string","enum":games}},
                "evidence_limitations":{"type":"array","items":{"type":"string"}},
                "failure_reason":{"type":["string","null"]},
                "evidence_references":{"type":"array","items":{"type":"object","properties":{
                    "game_id":{"type":"string","enum":[*games,"source"]},
                    "artifact_path":{"type":"string"}, "event_id":{"type":["string","null"]},
                    "evidence":{"type":"string"}},"required":["game_id","artifact_path","event_id","evidence"],
                    "additionalProperties":False}},
                "issues": {"type": "array", "items": {"type": "object", "additionalProperties": False,
                    "properties": {
                        **{key: {"type": "string"} for key in ("issue_id", "title", "affected_games",
                            "evidence", "source", "root_cause", "correction", "test", "acceptance",
                            "roadmap_milestone", "target_version")},
                        "severity": {"type": "string", "enum": ["critical", "high", "medium", "low"]},
                        "category": {"type": "string", "enum": ["DEFECT", "CAPABILITY_GAP", "ROADMAP",
                            "OPTIMIZATION", "INVESTIGATION"]},
                        "functions": {"type": "array", "items": {"type": "string",
                            "enum": [f"F{i}" for i in range(1, 10)]}},
                        "blocks_progression": {"type": "boolean"},
                    },
                    "required": ["issue_id", "title", "severity", "category", "functions", "affected_games",
                                 "evidence", "source", "root_cause", "correction", "test", "acceptance",
                                 "roadmap_milestone", "target_version", "blocks_progression"]}},
                "trace_analysis":{"type":"string"}, "improvements":{"type":"string"},
                "quality_notes":{"type":"string"}},
            "required":["status","inspected_games","evidence_limitations","failure_reason",
                "evidence_references","issues","trace_analysis","improvements","quality_notes"],
            "additionalProperties":False}
        prompt = f"""Read-only investigation of a completed GCA benchmark. Do not modify source/artifacts and do not run gameplay.
Absolute paths and preflight: {json.dumps(investigation_context,ensure_ascii=False)}
Use the repository root as the working directory. Read the artifact directory and every listed historical reference directly using absolute paths. For each game, inspect bounded trace windows, screenshots/recordings, model requests/responses, actual inputs and evaluator-side score progression. Inspect the relevant source functions. Evaluator-side scores are diagnostic only and were not visible to the gameplay agent.

Status rules: `complete` only when all listed games and required evidence classes were inspected and you can cite existing artifact files/events for findings; `limited` when some direct inspection occurred but evidence coverage is incomplete; `failed` when you cannot meaningfully inspect the source/artifacts. List exactly which games you inspected and the evidence limitations. Return an evidence_references entry for each game, using an absolute artifact_path, an actual event_id when citing a JSONL event, and a brief evidence description. Do not claim a file/event was inspected unless you read it.

Interpret benchmark validity and references consistently: trust `configuration_validity` and each deterministic reference `compatible` field. A valid configuration compared with a compatible reference is a controlled comparison; an incompatible reference is contextual only. Preserve scores as recorded. F1-F9 guide investigation, but prioritize observed defects and gameplay impact. Evaluate every failed or warning check and every material per-game regression. Map each to unique issue IDs or explain why it needs no issue. Consolidate duplicate causes and preserve all supporting evidence. Read roadmap_sources before classifying issues. Use DEFECT for incorrect existing behavior, CAPABILITY_GAP for ineffective existing behavior, ROADMAP for work requiring a future milestone, OPTIMIZATION for potential efficiency improvements, and INVESTIGATION for unresolved causes. Learned rejection recognition belongs to V8.1; comprehensive mechanics discovery belongs to V9. Identify affected F1–F9 capabilities, related implementation and milestone, recommended target version and whether the issue blocks progression. Reuse registered issue IDs for recurring causes and group overlapping evidence under one ID. Propose new stable IDs only for distinct issues. Treat returned issues as proposed register updates; never edit the issue register or mark a fix benchmark-validated without a new qualifying result. For each issue, put the supporting artifact path and exact event IDs, observation IDs, or timestamps directly in its evidence field. In acceptance, specify what to run, what to measure, and the threshold or expected result. For a hypothesis, define what evidence would justify an implementation change. Preserve the concrete code change and regression test in their own fields. Return structured status, inspected_games, evidence_limitations, failure_reason, evidence_references, trace_analysis, improvements and quality_notes."""
        try:
            response=session.turn(prompt,schema,sandbox="read-only")
            return _investigation_result(
                response, access=access, duration_s=time.monotonic()-start,
                token_usage=logged_usage(log), artifact_root=artifact_root,
                reference_roots=references, games=games)
        except Exception as exc:
            reason = f"{type(exc).__name__}: {exc}"
            access["investigation_error"] = reason
            return _investigation_result(
                {"status": "failed", "failure_reason": reason,
                 "evidence_limitations": ["Codex session did not return a valid investigation."],
                 "trace_analysis": "Codex investigation failed; deterministic checks remain available.",
                 "improvements": "# Improvements\n\nNo Codex recommendations were generated; see deterministic findings in `trace-analysis.md`.\n",
                 "quality_notes": reason},
                access=access, duration_s=time.monotonic()-start, token_usage=logged_usage(log),
                artifact_root=artifact_root, reference_roots=references, games=games)


def _archive_prior_reports(directory: Path) -> None:
    for name in ("benchmark-report.md","trace-analysis.md","improvements.md","abti-summary.md"):
        original=directory/name
        archived=directory/"legacy"/name
        if original.is_file() and not archived.exists():
            archived.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(original,archived)


def _summary_report(data: dict[str, Any]) -> str:
    benchmark = data.get("benchmark", {})
    metrics = benchmark.get("metrics", {})
    score = benchmark.get("aggregate_score")
    coverage = benchmark.get("scoring_coverage")
    checks = data.get("checks", [])
    counts = {status: sum(row.get("status") == status for row in checks)
              for status in ("PASS", "WARNING", "FAIL", "INSUFFICIENT_EVIDENCE", "NOT_APPLICABLE")}
    findings = [row for row in checks if row.get("status") in {
        "FAIL", "WARNING", "INSUFFICIENT_EVIDENCE"}]
    severity_rank = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    findings.sort(key=lambda row: (severity_rank.get(row.get("severity"), 4),
                                   {"FAIL": 0, "WARNING": 1, "INSUFFICIENT_EVIDENCE": 2}.get(row.get("status"), 3),
                                   row.get("check_id", "")))
    lines = ["# ABTI Summary", "", f"- **Run:** `{benchmark.get('config', {}).get('benchmark_version') or 'unknown'}` / `"
             f"{benchmark.get('config', {}).get('run_id') or Path(data.get('artifact_directory', '.')).name}`",
             f"- **Configuration:** {data.get('configuration_validity', 'unknown')}",
             f"- **Benchmark status:** {benchmark.get('status', 'unknown')}",
             f"- **Aggregate normalized score:** {score if score is not None else 'N/A'}",
             f"- **Scoring coverage:** {coverage if coverage is not None else 'N/A'}",
             f"- **Effective checklist coverage:** {len(checks) - counts['INSUFFICIENT_EVIDENCE'] - counts['NOT_APPLICABLE']} / {len(checks)} registered checks supported by evidence",
             f"- **Checklist results:** {counts['PASS']} pass, {counts['WARNING']} warning, "
             f"{counts['FAIL']} fail, {counts['INSUFFICIENT_EVIDENCE']} insufficient evidence, "
             f"{counts['NOT_APPLICABLE']} not applicable",
             f"- **Model calls:** {metrics.get('model_calls', 'N/A')}", "",
             "## Warnings, failures and evidence gaps", ""]
    if findings:
        for row in findings:
            lines.append(f"- **{row.get('status')} {row.get('check_id')}:** {row.get('description')} — {row.get('explanation')}")
    else:
        lines.append("- No failing, warning or insufficient-evidence checks were reported.")
    lines.extend(["", "## Prioritized next activities", ""])
    if findings:
        for index, row in enumerate(findings, 1):
            lines.append(f"{index}. Address **{row.get('check_id')}** ({row.get('status')}): {row.get('explanation')}")
    else:
        lines.append("1. Preserve this run as the current validated baseline and review its detailed reports.")
    lines.append("")
    return "\n".join(lines)


def _improvements_report(investigation: dict[str, Any]) -> str:
    """Render the structured issues so their evidence and tests survive summarization."""
    issues = investigation.get("issues") or []
    overview = (investigation.get("improvements") or "").strip()
    if not issues:
        return (overview or "# Improvements\n\nNo actionable proposals were recorded. See `trace-analysis.md`.") + "\n"
    lines = ["# Improvements", ""]
    if overview:
        lines.extend(["## Priorities", "", overview.removeprefix("# Improvements").strip(), ""])
    from collections import Counter

    for field in ("category", "severity", "target_version"):
        counts = Counter(issue.get(field) or "Unclassified" for issue in issues)
        lines.extend([f"**Counts by {field.replace('_', ' ')}**", "",
                      ", ".join(f"{name} ({count})" for name, count in sorted(counts.items())), ""])
    severity_rank = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    issues = sorted(issues, key=lambda issue: (not bool(issue.get("blocks_progression")),
        severity_rank.get(issue.get("severity"), 4), issue.get("issue_id", "")))
    sections = {
        "Current-version corrections": {"DEFECT", "CAPABILITY_GAP"},
        "Future roadmap capabilities": {"ROADMAP"},
        "Optimization opportunities": {"OPTIMIZATION"},
        "Required investigations": {"INVESTIGATION"},
    }
    for section, categories in sections.items():
        lines.extend([f"## {section}", ""])
        current_version = investigation.get("current_version")
        group = []
        for issue in issues:
            category = issue.get("category") or "INVESTIGATION"
            target = issue.get("target_version")
            future = bool(current_version and target and target != current_version)
            if (category in categories and not (section == "Current-version corrections" and future)
                    or section == "Future roadmap capabilities" and future
                    and category in {"DEFECT", "CAPABILITY_GAP"}):
                group.append(issue)
        if not group:
            lines.extend(["No issues recorded.", ""])
        for issue in group:
            lines.extend([f"### {issue['issue_id']} — {issue.get('title') or 'Finding'}", ""])
            for label, key in (
                ("Category", "category"), ("Severity", "severity"), ("Functional areas", "functions"),
                ("Affected games", "affected_games"), ("Evidence", "evidence"), ("Source", "source"),
                ("Roadmap milestone", "roadmap_milestone"), ("Candidate future roadmap associations", "candidate_roadmap_associations"), ("Target version", "target_version"),
                ("Blocks progression", "blocks_progression"), ("Investigation status", "investigation_status"),
                ("Confirmed evidence", "confirmed_evidence"), ("Cause assessment", "root_cause"),
                ("Confidence", "confidence"), ("Updated classification proposal", "updated_classification"),
                ("Remaining uncertainties", "uncertainties"),
                ("Proposed change", "correction"), ("Regression test", "test"),
                ("Acceptance criteria", "acceptance"),
            ):
                value = issue.get(key)
                if isinstance(value, (list, dict)):
                    value = ", ".join(value)
                    if isinstance(issue.get(key), dict):
                        value = json.dumps(issue[key], ensure_ascii=False, sort_keys=True)
                lines.extend([f"**{label}**", "", str(value if value is not None else "Unavailable"), ""])
            for history_key in ("classification_history", "investigation_history"):
                if issue.get(history_key):
                    lines.extend([f"**{history_key.replace('_', ' ').title()}**", "",
                                  "```json", json.dumps(issue[history_key], ensure_ascii=False, indent=2), "```", ""])
    return "\n".join(lines).rstrip() + "\n"


def _write_reports(root: Path, data: dict[str, Any], investigation: dict[str, Any], *, report_label=None) -> None:
    out=root/"abti"
    run_id=str(data["benchmark"]["config"].get("run_id") or root.name)
    git_run_directory = _git_run_directory(run_id, root, data["benchmark"]["config"])
    mirrors=(out, git_run_directory)
    if report_label:
        out = out / report_label
        mirrors = (out, git_run_directory, git_run_directory / report_label)
    for directory in mirrors: _archive_prior_reports(directory)
    raw_manifest = _publish_raw_evidence(root, run_id, git_run_directory)
    benchmark=_benchmark_report(data)
    missing_evidence = raw_manifest.get("missing_evidence", [])
    blocked_files = [row for row in raw_manifest.get("files", [])
                     if row.get("status") != "published"]
    benchmark += "\n## Published raw evidence\n\n"
    benchmark += (f"- Publication status: `{raw_manifest.get('status')}`; "
        f"files: `{sum(row.get('status') == 'published' for row in raw_manifest.get('files', []))}`; "
        f"missing/failed: `{len(missing_evidence) + len(blocked_files)}`.\n")
    if missing_evidence or blocked_files:
        benchmark += "\nRaw evidence requiring attention:\n\n"
        for row in missing_evidence:
            benchmark += f"- `{row.get('source')}` — {row.get('reason')}\n"
        for row in blocked_files:
            kinds = ", ".join(sorted({item.get('kind', 'sensitive') for item in row.get('findings', [])}))
            benchmark += f"- `{row.get('source')}` — {row.get('status')}; findings: {kinds or 'publication issue'}\n"
    summary=_summary_report(data)
    trace=_deterministic_report(data["checks"])
    coverage = data.get("original_checklist_coverage", [])
    if coverage:
        trace += "\n## Original 100-check coverage\n\n"
        trace += "| Original check | Requirement | Coverage | Current check | Result |\n"
        trace += "|---|---|---|---|---|\n"
        for row in coverage:
            trace += (f"| {row['check_id']} | {row['description']} | {row['coverage']} | "
                      f"{row['mapped_check'] or '—'} | {row['result'] or '—'} |\n")
    if investigation.get("investigation_counts") is not None:
        summary += "\nInvestigation statuses: " + json.dumps(investigation["investigation_counts"], sort_keys=True) + "\n"
        summary += "Investigation attempt outcomes: " + json.dumps(
            investigation.get("investigation_attempt_counts", {}), sort_keys=True) + "\n"
        summary += (f"\nClassification freshness: `{investigation.get('classification_freshness', 'unknown')}`; "
                    f"classification duration: `{investigation.get('classification_duration_s', 'N/A')}s`; "
                    f"investigation duration this resume: `{investigation.get('investigation_duration_s', 'N/A')}s`; "
                    f"cumulative investigation duration: `{investigation.get('cumulative_investigation_duration_s', 'N/A')}s`; "
                    f"new calls: `{investigation.get('new_investigation_calls', 'N/A')}`; "
                    f"recorded calls: `{investigation.get('total_recorded_issue_calls', 'N/A')}`; "
                    f"reused results: `{investigation.get('reused_investigations', 'N/A')}`; "
                    f"remaining budget: `{investigation.get('remaining_total_budget_s', 'N/A')}s`.\n")
        summary += "\n| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |\n|---|---|---|---:|---:|---|\n"
        for ident, item in investigation.get("investigation_details", {}).items():
            error = str(item.get("error") or "").replace("|", "\\|").replace("\n", " ")
            summary += f"| {ident} | {item.get('status')} | {item.get('last_attempt_status', 'N/A')} | {item.get('duration_s', 'N/A')} | {item.get('attempts', 0)} | {error} |\n"
    if "issue_count" in investigation:
        summary += (f"\nCodex reported {investigation['issue_count']} distinct issues and "
                    f"{investigation['actionable_improvement_count']} actionable improvements.\n")
    if investigation.get("status") in {"complete", "limited"}:
        trace += "\n## Codex Investigation\n\n"+investigation["trace_analysis"].rstrip()+"\n"
        if investigation.get("status") == "limited":
            trace += "\n## Investigation status: Limited\n\n" + "\n".join(
                f"- {item}" for item in investigation.get("evidence_limitations", [])) + "\n"
        if investigation.get("quality_notes"): trace += "\n## Analysis quality and limits\n\n"+investigation["quality_notes"].strip()+"\n"
    else:
        trace += f"\n## Codex Investigation: {investigation.get('status', 'failed').title()}\n\n" + str(
            investigation.get("failure_reason") or "Investigation could not proceed.") + "\n"
    improvements = _improvements_report(investigation)
    for directory in mirrors:
        directory.mkdir(parents=True,exist_ok=True)
        (directory/"abti-summary.md").write_text(summary,encoding="utf-8")
        (directory/"benchmark-report.md").write_text(benchmark,encoding="utf-8")
        (directory/"trace-analysis.md").write_text(trace,encoding="utf-8")
        (directory/"improvements.md").write_text(improvements,encoding="utf-8")
    data["investigation"]={key:investigation.get(key) for key in (
        "status", "artifact_access", "inspected_games", "evidence_references",
        "evidence_limitations", "failure_reason", "duration_s", "token_usage",
        "quality_notes", "issues", "issue_count", "actionable_improvement_count", "investigation_counts", "investigation_attempt_counts", "investigation_details", "cumulative_investigation_duration_s", "total_recorded_issue_calls", "current_version") if key in investigation}
    data["proposed_issue_register_updates"] = {
        "benchmark": run_id, "issues": investigation.get("issues", []),
    }
    (out/"analysis.json").write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    for directory in mirrors:
        staged.atomic_json(directory/"proposed-issue-register-updates.json",
                           data["proposed_issue_register_updates"])
    staged.atomic_json(git_run_directory / "proposed-issue-register-updates.json",
                       data["proposed_issue_register_updates"])
    # Retire only superseded ABTI analysis products for this reanalysed run.
    for name in ("evidence-index.json","evidence-packages.json","investigation-queue.json","improvements.json","investigation.json"):
        (out/name).unlink(missing_ok=True)
    shutil.rmtree(out/"investigator",ignore_errors=True)


def analyse_artifacts(root: Path, *, references: list[Path] | None=None,
                      model: str=DEFAULT_ANALYSIS_MODEL, reasoning: str=DEFAULT_ANALYSIS_REASONING,
                      timeout_s: int=720, thresholds: dict[str,float] | None=None,
                      report_label: str | None = None, deterministic_only: bool = False,
                      total_budget_s: int = 900, max_issues: int = 4,
                      refresh_classification: bool = False, rerun_issues: tuple[str, ...] = ()) -> dict[str,Any]:
    root=root.expanduser().resolve()
    references=[path.expanduser().resolve() for path in (references or [])]
    results=_read_results(root)
    config=results.get("config") or _read_json(root/"config.json")
    events_by_episode: dict[str,list[dict[str,Any]]]={}
    malformed=[]
    episode_paths = {episode.name: episode for episode in _episodes(root)}
    for episode in episode_paths.values():
        events,bad=_load_episode(episode)
        events_by_episode[episode.name]=events
        malformed.extend(f"{episode.name}/{item}" for item in bad)
    refs=_reference_info(results,config,references or [])
    checks=run_checks(events_by_episode,config=config,results=results,references=refs,malformed=malformed,thresholds=thresholds,episode_paths=episode_paths)
    trace_summary, per_game = _summarize_trace(events_by_episode, malformed)
    games=_result_games(results)
    score_distributions = _score_distributions(results)
    for game,row in games.items():
        summary = per_game.setdefault(game, {})
        hybrid = row.get("hybrid") or {}
        if summary.get("recovery") is None and isinstance(hybrid.get("lifecycle"), dict):
            summary["recovery"] = {key: value for key, value in hybrid["lifecycle"].items()
                if key not in {"states", "state_seconds", "transitions"}}
        if summary.get("recognized_signatures") is None:
            summary["recognized_signatures"] = hybrid.get("visual_signatures_recognized")
        if "action_rejections" in hybrid:
            summary["action_rejections"] = hybrid["action_rejections"]
        summary["benchmark_metrics"]={k:row.get(k) for k in ("latency_s","model_calls","effective_actions","effective_actions_per_s","execution_errors","decision_timeouts")}
    metrics=_metrics(results)
    benchmark={"status":results.get("status"),"aggregate_score":results.get("aggregate_score"),"scoring_coverage":results.get("scoring_coverage") or metrics.get("scoring_coverage"),
        "config":config,"games":games,"episodes":_result_game_rows(results),"metrics":metrics,
        "artifact_storage":results.get("artifact_storage"),
        "hybrid_metrics":results.get("hybrid_metrics")}
    data={"schema_version":2,"generated_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"artifact_directory":str(root),
        "source_revision":config.get("source_revision"),"benchmark":benchmark,"configuration_validity":"invalid" if checks[0]["status"]=="FAIL" else "valid",
        "checks":checks,"original_checklist_coverage":original_coverage(checks),"references":refs,"trace_summary":trace_summary,"per_game":per_game}
    data["score_distributions"] = score_distributions
    # Save deterministic evidence before any external investigation starts.
    evidence_dir = root / "abti"
    if report_label:
        evidence_dir /= report_label
    evidence_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=evidence_dir,
                                     prefix=".evidence-", delete=False) as stream:
        temporary_path = Path(stream.name)
        try:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            temporary_path.unlink(missing_ok=True)
            raise
    os.replace(temporary_path, evidence_dir / "deterministic-evidence.json")
    investigation = ({"status": "skipped", "failure_reason": "Deterministic historical replay."}
                     if deterministic_only else staged.run(data, root, references, model=model, reasoning=reasoning,
                         output=evidence_dir / 'staged-investigation', timeout_s=timeout_s,
                         total_budget_s=total_budget_s, max_issues=max_issues,
                         refresh=refresh_classification, rerun=rerun_issues))
    _write_reports(root, data, investigation, report_label=report_label)
    return data
