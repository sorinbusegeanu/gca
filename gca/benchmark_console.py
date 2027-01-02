"""Shared console aggregation for GCA benchmark runs."""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Mapping


_V4_CONSOLE_METRIC_ROWS = (
    ("raw_score", "Raw gameplay score", "number"),
    ("normalized_score", "Normalized score", "normalized"),
    ("p00_cpu_pipeline_latency_mean_ms", "P00 CPU pipeline latency mean (ms)", "number"),
    ("p00_cpu_pipeline_latency_p50_ms", "P00 CPU pipeline latency p50 (ms)", "number"),
    ("p00_cpu_pipeline_latency_p95_ms", "P00 CPU pipeline latency p95 (ms)", "number"),
    ("llm_response_latency_mean_s", "LLM response latency mean (s)", "number"),
    ("llm_response_latency_p50_s", "LLM response latency p50 (s)", "number"),
    ("llm_response_latency_p95_s", "LLM response latency p95 (s)", "number"),
    ("player_localization_rate", "Player localization rate (%)", "percent"),
    ("obsolete_strategic_responses", "Obsolete strategic responses (%)", "percent"),
    ("applied_numerical_score_measurements", "Applied numerical score measurements", "count"),
    ("confirmed_objective_achievements", "Confirmed objective achievements", "count"),
    ("movement_away_outcomes", "Movement-away outcomes", "count"),
)

_STEP3_OPERATION_ROWS = (
    ("P00", "End-to-end CPU pipeline latency", "cpu_pipeline_latency_ms"),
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
    pipeline_timeouts: dict[str, int] = {}
    internal_names = (
        ("p06_spatial_query_ms", "P06 spatial query"),
        ("p06_graph_construction_ms", "P06 graph construction"),
        ("p06_matrix_construction_ms", "P06 matrix construction"),
        ("p06_hungarian_ms", "P06 Hungarian assignment"),
        ("p06_local_matching_ms", "P06 deterministic local matching"),
        ("p03_colour_segmentation_ms", "P03 colour segmentation"),
        ("p03_component_extraction_ms", "P03 connected-component extraction"),
        ("p03_descriptor_filter_ms", "P03 descriptor filtering"),
        ("p03_shape_size_validation_ms", "P03 shape and size validation"),
        ("p03_appearance_feature_ms", "P03 appearance feature extraction"),
        ("p03_appearance_template_ms", "P03 appearance-template matching"),
        ("p03_template_matching_ms", "P03 full-frame template matching"),
        ("p03_appearance_similarity_ms", "P03 appearance similarity"),
        ("p03_association_ms", "P03 detector association"),
        ("p03_component_identity_matching_ms", "P03 physical component identity matching"),
        ("p03_eligibility_check_ms", "P03 association eligibility checks"),
        ("p03_track_history_lookup_ms", "P03 track-history lookup"),
        ("p03_cost_calculation_ms", "P03 association cost calculation"),
        ("p03_assignment_preparation_ms", "P03 assignment preparation"),
        ("p04_motion_detection_ms", "P04 motion detection"),
        ("p04_diagnostic_payload_ms", "P04 diagnostic construction"),
        ("p02_frame_conversion_ms", "P02 frame conversion"),
        ("p02_phase_correlation_ms", "P02 phase correlation"),
    )
    internal_values: dict[str, dict[str, list[float]]] = {}
    p06_workloads: dict[str, list[dict[str, float]]] = {}
    p03_descriptors: dict[str, dict[str, list[dict[str, float]]]] = {}
    p03_association_workloads: dict[str, list[dict[str, float]]] = {}
    p04_colours: dict[str, dict[str, list[dict[str, float]]]] = {}
    p04_effectiveness: dict[str, dict[str, int]] = {}
    p04_execution: dict[str, dict[tuple[str, str], int]] = {}
    p02_execution: dict[str, dict[str, int]] = {}

    def append_internal(game_id: str, key: str, value: Any) -> None:
        if (isinstance(value, (int, float)) and not isinstance(value, bool) and
                math.isfinite(float(value))):
            internal_values.setdefault(game_id, {}).setdefault(key, []).append(float(value))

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
                    if not isinstance(event, Mapping):
                        continue
                    payload = event.get("payload")
                    if not isinstance(payload, Mapping):
                        continue
                    episode_id = str(event.get("episode_id") or "")
                    game_id = episode_id.rsplit(":", 1)[-1] if episode_id else ""
                    if not game_id:
                        continue
                    if event.get("event_type") == "gcav4.cpu_pipeline_timing":
                        elapsed = payload.get("elapsed_ms")
                        if (isinstance(elapsed, (int, float)) and
                                not isinstance(elapsed, bool) and math.isfinite(float(elapsed))):
                            operation_values.setdefault(game_id, {}).setdefault(
                                "cpu_pipeline_latency_ms", []).append(float(elapsed))
                        if payload.get("timed_out") is True:
                            pipeline_timeouts[game_id] = pipeline_timeouts.get(game_id, 0) + 1
                        continue
                    if event.get("event_type") == "gcav4.step3_operation_timings":
                        values = operation_values.setdefault(game_id, {})
                        for _step_id, _label, field in _STEP3_OPERATION_ROWS:
                            value = payload.get(field)
                            if (isinstance(value, (int, float)) and
                                    not isinstance(value, bool) and math.isfinite(float(value))):
                                values.setdefault(field, []).append(float(value))
                        continue
                    if event.get("event_type") != "gcav4.visual_pipeline_profile":
                        continue

                    p06_calls = payload.get("p06_calls")
                    p03_calls = payload.get("p03_calls")
                    p04 = payload.get("p04")
                    p02 = payload.get("p02")
                    p06_calls = p06_calls if isinstance(p06_calls, list) else []
                    p03_calls = p03_calls if isinstance(p03_calls, list) else []
                    p04 = p04 if isinstance(p04, Mapping) else {}
                    p02 = p02 if isinstance(p02, Mapping) else {}
                    phase_ran = p02.get("phase_correlation_ran")
                    if isinstance(phase_ran, bool):
                        phase_reason = str(p02.get("phase_correlation_skip_reason") or
                            ("phase_correlation_completed" if phase_ran else
                             "phase_correlation_skipped"))
                        reason_counts = p02_execution.setdefault(game_id, {})
                        reason_counts[phase_reason] = reason_counts.get(phase_reason, 0) + 1
                    for field in ("spatial_query_ms", "graph_construction_ms",
                            "matrix_construction_ms", "hungarian_ms",
                            "local_matching_ms"):
                        append_internal(game_id, f"p06_{field}", sum(
                            float(row.get(field, 0.0)) for row in p06_calls
                            if isinstance(row, Mapping)))
                    call_workload = {"candidate_count": sum(float(row.get(
                        "candidate_count", 0.0)) for row in p06_calls
                        if isinstance(row, Mapping)),
                        "track_count": sum(float(row.get("track_count", 0.0))
                            for row in p06_calls if isinstance(row, Mapping)),
                        "eligible_pair_count": sum(float(row.get(
                            "eligible_pair_count", 0.0)) for row in p06_calls
                            if isinstance(row, Mapping)),
                        "association_candidate_count": sum(float(row.get(
                            "association_candidate_count", 0.0)) for row in p06_calls
                            if isinstance(row, Mapping)),
                        "association_reused_candidate_count": sum(float(row.get(
                            "association_reused_candidate_count", 0.0)) for row in p06_calls
                            if isinstance(row, Mapping)),
                        "association_track_count": sum(float(row.get(
                            "association_track_count", 0.0)) for row in p06_calls
                            if isinstance(row, Mapping)),
                        "spatial_query_result_count": sum(float(row.get(
                            "spatial_query_result_count", 0.0)) for row in p06_calls
                            if isinstance(row, Mapping)),
                        "spatial_query_group_count": sum(float(row.get(
                            "spatial_query_group_count", 0.0)) for row in p06_calls
                            if isinstance(row, Mapping)),
                        "local_matching_edge_count": sum(float(row.get(
                            "local_matching_edge_count", 0.0)) for row in p06_calls
                            if isinstance(row, Mapping)),
                        "local_matching_count": sum(float(row.get(
                            "local_matching_count", 0.0)) for row in p06_calls
                            if isinstance(row, Mapping)),
                        "component_count": sum(float(row.get("component_count", 0.0))
                            for row in p06_calls if isinstance(row, Mapping))}
                    for row in p06_calls:
                        if not isinstance(row, Mapping):
                            continue
                        for component in row.get("components", ()):
                            if isinstance(component, Mapping):
                                call_workload["max_component_candidates"] = max(
                                    call_workload.get("max_component_candidates", 0.0),
                                    float(component.get("candidate_count", 0.0)))
                                call_workload["max_component_tracks"] = max(
                                    call_workload.get("max_component_tracks", 0.0),
                                    float(component.get("track_count", 0.0)))
                                call_workload["max_assignment_rows"] = max(
                                    call_workload.get("max_assignment_rows", 0.0),
                                    float(component.get("assignment_matrix_rows", 0.0)))
                                call_workload["max_assignment_columns"] = max(
                                    call_workload.get("max_assignment_columns", 0.0),
                                    float(component.get("assignment_matrix_columns", 0.0)))
                    p06_workloads.setdefault(game_id, []).append(call_workload)

                    p03_fields = ("colour_segmentation_ms", "component_extraction_ms",
                        "descriptor_filter_ms", "shape_size_validation_ms",
                        "appearance_feature_ms", "appearance_template_ms",
                        "template_matching_ms", "appearance_similarity_ms", "association_ms",
                        "component_identity_matching_ms",
                        "eligibility_check_ms", "track_history_lookup_ms",
                        "cost_calculation_ms", "assignment_preparation_ms")
                    for field in p03_fields:
                        append_internal(game_id, f"p03_{field}", sum(
                            float(row.get(field, 0.0)) for row in p03_calls
                            if isinstance(row, Mapping)))
                    for row in p03_calls:
                        if not isinstance(row, Mapping):
                            continue
                        descriptor = json.dumps(row.get("descriptor"),
                            ensure_ascii=False, separators=(",", ":"))
                        p03_descriptors.setdefault(game_id, {}).setdefault(
                            descriptor, []).append({
                                "duration_ms": float(row.get("total_duration_ms", 0.0)),
                                "candidate_count": float(row.get("candidate_count", 0.0))})
                    p03_association_workloads.setdefault(game_id, []).append({
                        field: sum(float(row.get(field, 0.0)) for row in p03_calls
                            if isinstance(row, Mapping))
                        for field in ("candidate_track_comparison_count",
                            "potential_candidate_track_pair_count",
                            "association_reused_candidate_count",
                            "association_candidate_count", "association_track_count",
                            "component_identity_lookup_count",
                            "spatial_query_result_count", "eligibility_check_count",
                            "track_history_lookup_count",
                            "track_history_lookup_avoided_count",
                            "cost_calculation_count")})
                    append_internal(game_id, "p04_motion_detection_ms",
                        p04.get("motion_detection_ms", 0.0))
                    append_internal(game_id, "p04_diagnostic_payload_ms",
                        payload.get("p04_diagnostic_payload_ms", 0.0))
                    append_internal(game_id, "p02_frame_conversion_ms",
                        p02.get("frame_conversion_ms", 0.0))
                    append_internal(game_id, "p02_phase_correlation_ms",
                        p02.get("phase_correlation_ms", 0.0))
                    for row in payload.get("p04_color_calls", ()):
                        if isinstance(row, Mapping):
                            p04_colours.setdefault(game_id, {}).setdefault(
                                str(row.get("colour") or "unknown"), []).append({
                                    "duration_ms": float(row.get("duration_ms", 0.0)),
                                    "candidate_count": float(row.get("candidate_count", 0.0))})
                    effectiveness = p04_effectiveness.setdefault(game_id, {})
                    for field in ("descriptor_localization_succeeded",
                            "motion_candidate_found", "motion_changed_localization",
                            "motion_confirmed_existing_identity",
                            "motion_action_correlated_evidence", "reacquisition_triggered",
                            "reacquisition_completed"):
                        effectiveness[field] = effectiveness.get(field, 0) + int(
                            p04.get(field) is True)
                    run_state = p04.get("motion_detection_ran")
                    reason = str(p04.get("motion_detection_reason") or
                        "not_invoked_for_decision_path")
                    run_label = ("ran" if run_state is True else
                        "not invoked" if reason == "not_invoked_for_decision_path" else
                        "skipped" if run_state is False else "unclassified")
                    reason_counts = p04_execution.setdefault(game_id, {})
                    key = (run_label, reason)
                    reason_counts[key] = reason_counts.get(key, 0) + 1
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
        lines.extend(["| Decision deadline timeouts | Count |", "|---|---:|"])
        lines.append(f"| Timed-out CPU decisions | {pipeline_timeouts.get(game_id, 0)} |")
        lines.append("")
    internal_game_ids = [game_id for game_id in ordered_game_ids
        if game_id in internal_values]
    if internal_game_ids:
        lines.extend(["## Internal visual pipeline measurements", "",
            "Durations are milliseconds per observation. Nested measurements overlap; "
            "P03/P04 detector association is also included in P06.", ""])
        for game_id in internal_game_ids:
            lines.extend([f"### {(game_titles or {}).get(game_id, game_id)}", "",
                "| Operation | Mean (ms) | P50 (ms) | P95 (ms) |",
                "|---|---:|---:|---:|"])
            for key, label in internal_names:
                samples = internal_values.get(game_id, {}).get(key)
                if samples:
                    lines.append(f"| {label} | {sum(samples) / len(samples):.3f} | "
                        f"{_percentile(samples, .50):.3f} | {_percentile(samples, .95):.3f} |")
            lines.append("")
            workloads = p06_workloads.get(game_id, ())
            if workloads:
                sums = {field: sum(row.get(field, 0.0) for row in workloads) /
                    len(workloads) for field in ("candidate_count", "track_count",
                        "spatial_query_result_count", "spatial_query_group_count",
                        "eligible_pair_count", "association_candidate_count",
                        "association_reused_candidate_count", "association_track_count",
                        "component_count")}
                maxima = {field: max((row.get(field, 0.0) for row in workloads),
                    default=0.0) for field in ("max_component_candidates",
                        "max_component_tracks", "max_assignment_rows",
                        "max_assignment_columns")}
                lines.extend(["| P06 workload | Mean per observation | Maximum observed |",
                    "|---|---:|---:|"])
                for field, label in (("candidate_count", "Candidates across detector calls"),
                        ("track_count", "Tracks across detector calls"),
                        ("spatial_query_result_count", "Spatial-query results"),
                        ("spatial_query_group_count", "Spatial-query groups"),
                        ("eligible_pair_count", "Eligible pairs"),
                        ("association_candidate_count", "Candidates requiring association"),
                        ("association_reused_candidate_count", "Candidates reusing association"),
                        ("association_track_count", "Tracks considered for association"),
                        ("component_count", "Connected components")):
                    if field == "component_count" and sums[field] == 0:
                        continue
                    lines.append(f"| {label} | {sums[field]:.2f} | "
                        f"{max((row.get(field, 0.0) for row in workloads), default=0.0):.0f} |")
                    for field, label in (("local_matching_edge_count", "Local eligible edges"),
                            ("local_matching_count", "Local matches")):
                        values = [row.get(field, 0.0) for row in workloads]
                        lines.append(f"| {label} | {sum(values) / len(values):.2f} | "
                            f"{max(values, default=0.0):.0f} |")
                for field, label in (("max_component_candidates", "Candidates in one component"),
                        ("max_component_tracks", "Tracks in one component"),
                        ("max_assignment_rows", "Assignment matrix rows"),
                        ("max_assignment_columns", "Assignment matrix columns")):
                    if maxima[field] == 0:
                        continue
                    lines.append(f"| {label} | N/A | {maxima[field]:.0f} |")
                lines.append("")
            association_rows = p03_association_workloads.get(game_id, ())
            if association_rows:
                association_measures = (
                    ("candidate_track_comparison_count", "Candidate-track comparisons"),
                    ("potential_candidate_track_pair_count", "Potential candidate-track pairs"),
                    ("association_candidate_count", "Candidates requiring association"),
                    ("association_reused_candidate_count", "Candidates reusing association"),
                    ("association_track_count", "Tracks considered for association"),
                    ("component_identity_lookup_count", "Physical component identity lookups"),
                    ("spatial_query_result_count", "Spatial-query results"),
                    ("eligibility_check_count", "Eligibility checks"),
                    ("track_history_lookup_count", "Track-history lookups"),
                    ("track_history_lookup_avoided_count", "Repeated track-history lookups avoided"),
                    ("cost_calculation_count", "Cost calculations"))
                lines.extend(["| P03 association work | Mean per observation | Maximum per observation |",
                    "|---|---:|---:|"])
                for field, label in association_measures:
                    values = [row.get(field, 0.0) for row in association_rows]
                    lines.append(f"| {label} | {sum(values) / len(values):.2f} | "
                        f"{max(values, default=0.0):.0f} |")
                lines.append("")
            descriptors = p03_descriptors.get(game_id, {})
            if descriptors:
                lines.extend(["| P03 descriptor | Calls | Mean candidates | Mean total detector ms | "
                    "P95 total detector ms |", "|---|---:|---:|---:|---:|"])
                for descriptor, rows in sorted(descriptors.items()):
                    durations = [row["duration_ms"] for row in rows]
                    mean_candidates = sum(row["candidate_count"] for row in rows) / len(rows)
                    lines.append(f"| `{descriptor}` | {len(rows)} | {mean_candidates:.2f} | "
                        f"{sum(durations) / len(durations):.3f} | "
                        f"{_percentile(durations, .95):.3f} |")
                lines.append("")
            colours = p04_colours.get(game_id, {})
            if colours:
                lines.extend(["| P04 colour | Calls | Mean candidates | Mean duration (ms) | "
                    "P50 duration (ms) | P95 duration (ms) |",
                    "|---|---:|---:|---:|---:|---:|"])
                for colour, rows in sorted(colours.items()):
                    durations = [row["duration_ms"] for row in rows]
                    mean_candidates = sum(row["candidate_count"] for row in rows) / len(rows)
                    lines.append(f"| {colour} | {len(rows)} | {mean_candidates:.2f} | "
                        f"{sum(durations) / len(durations):.3f} | "
                        f"{_percentile(durations, .50):.3f} | "
                        f"{_percentile(durations, .95):.3f} |")
                lines.append("")
            effectiveness = p04_effectiveness.get(game_id, {})
            if effectiveness:
                lines.extend(["| P04 effectiveness evidence | Observations |",
                    "|---|---:|"])
                for field, label in (("descriptor_localization_succeeded", "Descriptor localized"),
                        ("motion_candidate_found", "Motion candidate found"),
                        ("motion_changed_localization", "Motion changed localization"),
                        ("motion_confirmed_existing_identity", "Motion agreed with descriptor identity"),
                        ("motion_action_correlated_evidence", "Action-correlated motion evidence"),
                        ("reacquisition_triggered", "Reacquisition triggered"),
                        ("reacquisition_completed", "Reacquisition completed")):
                    lines.append(f"| {label} | {effectiveness.get(field, 0)} |")
                lines.append("")
            execution_counts = p04_execution.get(game_id, {})
            if execution_counts:
                lines.extend(["| P04 execution | Reason | Observations |",
                    "|---|---|---:|"])
                for (run_label, reason), count in sorted(execution_counts.items()):
                    lines.append(f"| {run_label} | `{reason}` | {count} |")
                lines.append("")
            camera_counts = p02_execution.get(game_id, {})
            if camera_counts:
                lines.extend(["| P02 phase correlation | Observations |",
                    "|---|---:|"])
                for label, count in sorted(camera_counts.items()):
                    lines.append(f"| `{label}` | {count} |")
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
    confirmed_action_targets: set[tuple[str, str]] = set()
    movement_away_count = 0
    p00_latencies_ms: list[float] = []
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
                if event_type == "gcav4.cpu_pipeline_timing":
                    elapsed_ms = payload.get("elapsed_ms")
                    if (isinstance(elapsed_ms, (int, float)) and
                            not isinstance(elapsed_ms, bool) and
                            math.isfinite(float(elapsed_ms))):
                        p00_latencies_ms.append(float(elapsed_ms))
                elif event_type == "gca_v4.strategy":
                    strategy_events.append(payload)
                elif event_type in {"gca_v4.behaviour", "gca_v4.measurement"}:
                    if event_type == "gca_v4.behaviour":
                        behaviour_events.append(payload)
                        outcomes = payload.get("outcomes")
                        if isinstance(outcomes, list):
                            movement_away_count += sum(
                                isinstance(row, Mapping) and
                                str(row.get("outcome") or "").casefold() == "movement_away"
                                for row in outcomes)
                        else:
                            outcomes = [payload]
                    else:
                        score = payload.get("score")
                        if (isinstance(score, (int, float)) and not isinstance(score, bool)
                                and math.isfinite(float(score))):
                            applied_scores += 1
                        outcomes = payload.get("target_feedback")
                    if not isinstance(outcomes, list):
                        continue
                    for row in outcomes:
                        if not isinstance(row, Mapping) or row.get("achievement_confirmed") is not True:
                            continue
                        action_id = row.get("action_id", payload.get("action_id"))
                        target_id = row.get("target_id")
                        if (type(action_id) in (str, int) and action_id != "" and
                                type(target_id) in (str, int) and target_id != ""):
                            identity = (str(action_id), str(target_id))
                            if identity in confirmed_action_targets:
                                continue
                            confirmed_action_targets.add(identity)
                        achievement_count += 1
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
        "p00_cpu_pipeline_latency_mean_ms": (
            round(sum(p00_latencies_ms) / len(p00_latencies_ms), 6)
            if p00_latencies_ms else None),
        "p00_cpu_pipeline_latency_p50_ms": (
            round(_percentile(p00_latencies_ms, .50), 6) if p00_latencies_ms else None),
        "p00_cpu_pipeline_latency_p95_ms": (
            round(_percentile(p00_latencies_ms, .95), 6) if p00_latencies_ms else None),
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
        model_latencies = sorted(float(value) for episode in episodes
            for value in episode.get("model_response_latency_s", ())
            if isinstance(value, (int, float)) and not isinstance(value, bool)
            and math.isfinite(value) and value >= 0)
        metrics = {
            "llm_response_latency_mean_s": _average_available(model_latencies),
            "llm_response_latency_p50_s": (
                _percentile(model_latencies, .50) if model_latencies else None),
            "llm_response_latency_p95_s": (
                model_latencies[math.ceil(.95 * len(model_latencies)) - 1]
                if model_latencies else None),
        }
        for key, _label, _kind in _V4_CONSOLE_METRIC_ROWS:
            if key in metrics:
                continue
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
    """Emit the canonical V4 metric table for any execution runtime."""
    print(format_v4_console_table(runs, game_ids), flush=True)


__all__ = [
    "format_v4_console_table", "print_v4_console_summary",
    "v4_trace_metrics", "write_step3_operation_timing_report",
]
