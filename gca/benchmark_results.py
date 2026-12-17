"""Shared metric summaries and cumulative project benchmark table writer."""

from __future__ import annotations

import math
from pathlib import Path
from typing import Any


RESULTS_TABLE = Path(__file__).resolve().parents[1] / "docs" / "benchmark-results.md"


def metric_summary(samples: list[float]) -> dict[str, float | int | None]:
    values = sorted(float(value) for value in samples if math.isfinite(float(value)))
    if not values:
        return {"count": 0, "mean": None, "p95": None}
    return {
        "count": len(values),
        "mean": round(sum(values) / len(values), 6),
        "p95": round(values[math.ceil(len(values) * 0.95) - 1], 6),
    }


def aggregate_gga_metrics(runs: list[dict[str, Any]]) -> dict[str, Any]:
    rows = [row for run in runs for row in run.get("games", [])]
    names = {
        "screenshot_capture_s": "screenshot_capture_latency_s",
        "browser_capture_s": "browser_capture_latency_s",
        "observation_delivery_s": "official_observation_delivery_latency_s",
        "adapter_observation_materialization_s": "adapter_observation_materialization_latency_s",
        "browser_frame_age_s": "browser_frame_age_s",
        "image_preparation_s": "lumine_image_preparation_latency_s",
        "screenshot_persistence_s": "screenshot_persistence_latency_s",
        "decision_s": "decision_latency_s",
        "observation_to_action_s": "observation_to_action_latency_s",
        "action_dispatch_s": "action_dispatch_latency_s",
    }
    latency = {
        name: metric_summary([
            float(sample)
            for row in rows
            for sample in (row.get("latency_samples") or {}).get(sample_key, [])
        ])
        for sample_key, name in names.items()
    }
    scored = sum(row.get("raw_score") is not None for row in rows)
    duration = sum(float(row.get("duration_s") or 0.0) for row in rows)
    actions = sum(int(row.get("effective_actions") or 0) for row in rows)
    tokens = {}
    for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
        values = []
        available = True
        for row in rows:
            token_metrics = row.get("tokens")
            value = token_metrics.get(key) if isinstance(token_metrics, dict) else None
            if value is None and int(row.get("model_calls") or 0) == 0:
                value = 0
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                available = False
                break
            values.append(int(value))
        tokens[key] = sum(values) if available else None
    return {
        "scoring_coverage": {"scored": scored, "total": len(rows)},
        "latency_s": latency,
        "effective_actions": actions,
        "effective_actions_per_s": round(actions / duration, 6) if duration else None,
        "model_calls": sum(int(row.get("model_calls") or 0) for row in rows),
        "tokens": tokens,
        "execution_errors": sum(
            int(row.get("execution_errors", row.get("action_failures", 0)) or 0)
            for row in rows
        ),
        "decision_timeouts": sum(int(row.get("decision_timeouts") or 0) for row in rows),
        "unscored_episodes": sum(row.get("raw_score") is None for row in rows),
        "episodes": len(rows),
        "duration_s": round(duration, 3),
    }


def _mean(values: list[float]) -> float | None:
    return sum(values) / len(values) if values else None


def _fmt(value: float | None, places: int = 6) -> str:
    return "N/A" if value is None else f"{value:.{places}f}"


def _score_cell(rows: list[dict[str, Any]], game_id: str) -> str:
    game_rows = [row for row in rows if row.get("game_id") == game_id]
    raw = [float(row["raw_score"]) for row in game_rows if row.get("raw_score") is not None]
    norm = [float(row.get("normalized_score") or 0.0) for row in game_rows]
    raw_text = _fmt(_mean(raw), 3)
    norm_text = _fmt(_mean(norm), 6) if game_rows else "N/A"
    return f"{raw_text} / {norm_text}"


def format_gga_result_row(version: str, results: dict[str, Any]) -> str:
    """Format an aggregate GGA result for docs/benchmark-results.md."""
    config = results["config"]
    runs = results.get("runs", [])
    rows = [row for run in runs for row in run.get("games", [])]
    metrics = aggregate_gga_metrics(runs)
    games = config.get("games", [])
    coverage = metrics["scoring_coverage"]
    model = (
        "CPU-only adaptive explorer"
        if config.get("agent") == "cpu-explorer"
        else f"notebook generic explorer + {config.get('model', 'N/A')}"
        if config.get("agent") == "gcastarter"
        else f"hybrid CPU explorer + {config.get('model', 'N/A')} / "
             f"{config.get('reasoning_effort') or config.get('model_thinking') or 'profile default'}"
        if config.get("agent") == "hybrid"
        else f"{config.get('model', 'N/A')} / {config.get('reasoning_effort', 'N/A')}"
    )

    def latency(label: str, multiplier: float = 1.0, digits: int = 3) -> str:
        summary = metrics["latency_s"][label]
        return f"{_fmt(summary['mean'] * multiplier if summary['mean'] is not None else None, digits)} / " \
            f"{_fmt(summary['p95'] * multiplier if summary['p95'] is not None else None, digits)}"

    score_cells = [_score_cell(rows, game_id) for game_id in (
        "asteroid_capitalist", "blarglike", "cavebots", "off_line"
    )]
    aggregate = results.get("aggregate_score")
    comparable_scores = [
        float(row["normalized_score"])
        for row in rows
        if row.get("raw_score") is not None
        and row.get("normalized_score") is not None
        and math.isfinite(float(row["raw_score"]))
        and math.isfinite(float(row["normalized_score"]))
    ]
    comparable_aggregate = sum(comparable_scores) / len(comparable_scores) if comparable_scores else None
    actions_rate = metrics.get("effective_actions_per_s")
    errors = metrics["execution_errors"]
    timeouts = metrics["decision_timeouts"]
    unscored = metrics["unscored_episodes"]
    error_text = f"{errors} errors / {timeouts} timeouts"
    if unscored:
        error_text += f"; {unscored} unscored"
    fields = [
        version, model, *score_cells, _fmt(aggregate), _fmt(comparable_aggregate),
        f"{coverage['scored']}/{coverage['total']}",
        latency("screenshot_capture_latency_s", 1000),
        latency("decision_latency_s"),
        latency("observation_to_action_latency_s"),
        _fmt(actions_rate, 4),
        str(metrics["model_calls"]),
        _fmt(metrics["tokens"]["total_tokens"], 0),
        error_text,
    ]
    return "| " + " | ".join(fields) + " |"


def append_gga_result_row(
    results: dict[str, Any], version: str, path: Path = RESULTS_TABLE, *, protocol: str = "600s"
) -> None:
    """Append one version row, refusing duplicates so history is never overwritten."""
    if not version.strip():
        raise ValueError("benchmark version must be non-empty")
    if not path.is_file():
        raise FileNotFoundError(f"benchmark results table is missing: {path}")
    lines = path.read_text(encoding="utf-8").splitlines()
    if protocol not in {"600s", "300s"}:
        raise ValueError(f"unsupported benchmark results protocol: {protocol}")
    if protocol == "300s":
        marker = "## 300-second results"
        if marker not in lines:
            lines.extend(["", marker, "", "This section records the ABTI development protocol: four official games, 300 seconds each, seed 67, one run, headless. Historical 600-second results above are retained unchanged.", ""])
            lines.extend(lines[next(i for i, line in enumerate(lines) if line.startswith("| Version |")):][:2])
        section = lines.index(marker)
        header = next((i for i in range(section + 1, len(lines)) if lines[i].startswith("| Version |")), None)
    else:
        header = next((i for i, line in enumerate(lines) if line.startswith("| Version |")), None)
    if header is None or header + 1 >= len(lines) or not lines[header + 1].startswith("|---"):
        raise ValueError("benchmark results table has no recognized header")
    end = header + 2
    versions: set[str] = set()
    while end < len(lines) and lines[end].startswith("|"):
        versions.add(lines[end].split("|", 2)[1].strip())
        end += 1
    if version in versions:
        raise ValueError(f"benchmark version {version!r} already exists in {path}")
    lines.insert(end, format_gga_result_row(version, results))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def append_gga_run_result_row(
    results: dict[str, Any], version: str, path: Path = RESULTS_TABLE, *, protocol: str = "600s"
) -> str:
    """Append a benchmark run without replacing an existing version row.

    The first run uses the version as its label. Later runs get a run-ID suffix,
    preserving both records while keeping the version-level duplicate guard intact.
    """
    try:
        append_gga_result_row(results, version, path, protocol=protocol)
        return version
    except ValueError as exc:
        if "already exists" not in str(exc):
            raise
    config = results.get("config") or {}
    run_id = config.get("run_id")
    if not run_id:
        run_id = next((run.get("run_id") for run in results.get("runs", [])
                       if isinstance(run, dict) and run.get("run_id")), None)
    if not run_id:
        raise ValueError("a run ID is required to append a repeated benchmark version")
    run_label = f"{version} (run {run_id})"
    try:
        append_gga_result_row(results, run_label, path, protocol=protocol)
    except ValueError as exc:
        if "already exists" not in str(exc):
            raise
    return run_label


__all__ = ["RESULTS_TABLE", "aggregate_gga_metrics", "append_gga_result_row",
           "append_gga_run_result_row", "format_gga_result_row", "metric_summary"]
