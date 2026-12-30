"""Shared console aggregation for GCA benchmark runs."""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Mapping


_V4_CONSOLE_METRIC_ROWS = (
    ("raw_score", "Raw gameplay score", "number"),
    ("normalized_score", "Normalized score", "normalized"),
    ("player_localization_rate", "Player localization rate (%)", "percent"),
    ("obsolete_strategic_responses", "Obsolete strategic responses (%)", "percent"),
    ("applied_numerical_score_measurements", "Applied numerical score measurements", "count"),
    ("confirmed_objective_achievements", "Confirmed objective achievements", "count"),
    ("movement_away_outcomes", "Movement-away outcomes", "count"),
)

_STEP3_OPERATION_ROWS = (
    ("P01", "Screenshot decoding", "screenshot_decode_ms"),
    ("P02", "Camera motion estimation", "camera_motion_ms"),
    ("P03", "Descriptor-based detection", "descriptor_detection_ms"),
    ("P04", "Motion-based detection", "motion_detection_ms"),
    ("P05", "Component merging", "component_merge_ms"),
    ("P06", "Candidate association", "candidate_association_ms"),
    ("P07", "Player localization", "player_localization_ms"),
    ("P08", "Object deduplication", "object_deduplication_ms"),
    ("P09", "Spatial analysis", "spatial_analysis_ms"),
    ("P10", "Behaviour evaluation", "behaviour_evaluation_ms"),
)


def _percentile(values: list[float], fraction: float) -> float:
    ordered = sorted(values)
    position = (len(ordered) - 1) * fraction
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return ordered[lower]
    weight = position - lower
    return ordered[lower] * (1.0 - weight) + ordered[upper] * weight


def write_step3_operation_timing_report(
        output: Path, *, game_ids: list[str] | tuple[str, ...] | None = None,
        game_titles: Mapping[str, str] | None = None) -> Path | None:
    """Write per-game Step 3 operation averages and p50/p95 from V4 debug events."""
    output = Path(output)
    event_root = output / "gcav4_debug"
    operation_values: dict[str, dict[str, list[float]]] = {}
    for event_path in sorted(event_root.rglob("events.jsonl")) if event_root.is_dir() else ():
        try:
            with event_path.open(encoding="utf-8") as handle:
                for line in handle:
                    if not line.strip():
                        continue
                    try:
                        event = json.loads(line)
                    except (json.JSONDecodeError, TypeError):
                        continue
                    if (not isinstance(event, Mapping) or
                            event.get("event_type") != "gcav4.step3_operation_timings"):
                        continue
                    payload = event.get("payload")
                    if not isinstance(payload, Mapping):
                        continue
                    episode_id = str(event.get("episode_id") or "")
                    game_id = episode_id.rsplit(":", 1)[-1] if episode_id else ""
                    if not game_id:
                        continue
                    values = operation_values.setdefault(game_id, {})
                    for _step_id, _label, field in _STEP3_OPERATION_ROWS:
                        value = payload.get(field)
                        if (isinstance(value, (int, float)) and
                                not isinstance(value, bool) and math.isfinite(float(value))):
                            values.setdefault(field, []).append(float(value))
        except (OSError, UnicodeError):
            continue

    if not operation_values:
        return None
    ordered_game_ids = list(game_ids or ())
    ordered_game_ids.extend(game_id for game_id in sorted(operation_values)
        if game_id not in ordered_game_ids)
    ordered_game_ids = [game_id for game_id in ordered_game_ids
        if game_id in operation_values]

    lines = [
        "# Step 3 Operation Timings",
        "",
        "Durations are in milliseconds. Repeated episodes of the same game are pooled.",
        "",
    ]
    for game_id in ordered_game_ids:
        lines.extend([
            f"## {(game_titles or {}).get(game_id, game_id)}",
            "",
            "| Step | Operation | P50 (ms) | P95 (ms) | Average (ms) |",
            "|---|---|---:|---:|---:|",
        ])
        game_values = operation_values[game_id]
        for step_id, label, field in _STEP3_OPERATION_ROWS:
            samples = game_values.get(field)
            if not samples:
                continue
            lines.append(
                f"| {step_id} | {label} | {_percentile(samples, .50):.3f} | "
                f"{_percentile(samples, .95):.3f} | "
                f"{sum(samples) / len(samples):.3f} |")
        lines.append("")
    report_path = output / "step3-operation-timings.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path


def v4_trace_metrics(trace_path: Path) -> dict[str, float | int | None] | None:
    """Aggregate V4 console evidence from persisted, implementation-neutral trace events."""
    behaviour_events = []
    strategy_events = []
    applied_scores = 0
    achievement_count = 0
    movement_away_count = 0
    try:
        with Path(trace_path).open(encoding="utf-8") as handle:
            for line in handle:
                if not line.strip():
                    continue
                event = json.loads(line)
                payload = event.get("payload")
                if not isinstance(payload, Mapping):
                    continue
                event_type = event.get("event_type")
                if event_type == "gca_v4.behaviour":
                    behaviour_events.append(payload)
                    outcomes = payload.get("outcomes")
                    if isinstance(outcomes, list):
                        achievement_count += sum(
                            isinstance(row, Mapping) and
                            row.get("achievement_confirmed") is True for row in outcomes)
                        movement_away_count += sum(
                            isinstance(row, Mapping) and
                            str(row.get("outcome") or "").casefold() == "movement_away"
                            for row in outcomes)
                    elif payload.get("achievement_confirmed") is True:
                        achievement_count += 1
                elif event_type == "gca_v4.strategy":
                    strategy_events.append(payload)
                elif (event_type == "gca_v4.measurement" and
                        isinstance(payload.get("score"), (int, float)) and
                        not isinstance(payload.get("score"), bool) and
                        math.isfinite(float(payload["score"]))):
                    applied_scores += 1
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError, ValueError):
        return None

    localization_observations: dict[str, tuple[bool, bool | None]] = {}
    for row in behaviour_events:
        if str(row.get("state") or "").casefold() not in {"exploring", "guided"}:
            continue
        observation_id = row.get("source_observation_id")
        eligible = row.get("localization_eligible")
        if (not isinstance(observation_id, str) or not observation_id or
                not isinstance(eligible, bool)):
            continue
        located = row.get("player_located")
        localization_observations[observation_id] = (
            eligible, located if isinstance(located, bool) else None)
    localization_samples = [located for eligible, located in
        localization_observations.values() if eligible and isinstance(located, bool)]
    completed_responses = [row for row in strategy_events
        if str(row.get("state") or "").casefold() == "completed"]
    return {
        "player_localization_rate": (round(100.0 * sum(localization_samples) /
            len(localization_samples), 6) if localization_samples else None),
        "obsolete_strategic_responses": (round(100.0 * sum(
            row.get("obsolete") is True for row in completed_responses) /
            len(completed_responses), 6) if completed_responses else None),
        "applied_numerical_score_measurements": applied_scores,
        "confirmed_objective_achievements": achievement_count,
        "movement_away_outcomes": movement_away_count,
    }


def _average_available(values: list[Any]) -> float | None:
    finite = [float(value) for value in values
        if isinstance(value, (int, float)) and not isinstance(value, bool) and
        math.isfinite(float(value))]
    return sum(finite) / len(finite) if finite else None


def _format_v4_metric_value(value: Any, kind: str) -> str:
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(float(value)):
        return "N/A"
    numeric = float(value)
    if kind == "percent":
        return f"{numeric:.1f}%"
    if kind == "normalized":
        return f"{numeric:.3f}"
    if numeric.is_integer():
        return str(int(numeric))
    return f"{numeric:.3f}".rstrip("0").rstrip(".")


def format_v4_console_table(runs: list[Mapping[str, Any]], game_ids: list[str]) -> str:
    """Render one dynamic per-game summary and an unweighted available-game mean."""
    per_game: dict[str, dict[str, float | None]] = {}
    for game_id in game_ids:
        episodes = [row for run in runs for row in run.get("games", ())
            if isinstance(row, Mapping) and row.get("game_id") == game_id]
        metrics: dict[str, float | None] = {}
        for key, _label, _kind in _V4_CONSOLE_METRIC_ROWS:
            values = []
            for episode in episodes:
                if key in {"raw_score", "normalized_score"}:
                    value = episode.get(key)
                else:
                    trace_metrics = episode.get("v4_console_metrics")
                    value = (trace_metrics.get(key) if isinstance(trace_metrics, Mapping)
                        else None)
                if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value)):
                    values.append(value)
            metrics[key] = _average_available(values)
        per_game[game_id] = metrics

    headers = ["Metric", *game_ids, "Average"]
    lines = ["| " + " | ".join(headers) + " |",
        "|" + "|".join(["---"] * len(headers)) + "|"]
    for key, label, kind in _V4_CONSOLE_METRIC_ROWS:
        values = [per_game[game_id][key] for game_id in game_ids]
        average = _average_available(values)
        rendered = [_format_v4_metric_value(value, kind) for value in values]
        lines.append("| " + " | ".join([label, *rendered,
            _format_v4_metric_value(average, kind)]) + " |")
    return "\n".join(lines)


def print_v4_console_summary(runs: list[Mapping[str, Any]], game_ids: list[str]) -> None:
    """Emit the canonical seven-metric V4 table for any execution runtime."""
    print(format_v4_console_table(runs, game_ids), flush=True)


__all__ = [
    "format_v4_console_table", "print_v4_console_summary",
    "v4_trace_metrics", "write_step3_operation_timing_report",
]
