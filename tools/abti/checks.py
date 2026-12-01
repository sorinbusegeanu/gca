"""Deterministic ABTI check registry and trace integrity checks.

Checks without reliable evidence deliberately report INSUFFICIENT_EVIDENCE rather
than guessing. Semantic judgments belong to the investigation stage.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass
from typing import Any, Callable


_GROUPS = {
    "F1": ("Objective understanding", "Primary objective initialized|Objective updates preserve provenance|Objective consistency across strategy updates|Intermediate objectives have observable completion criteria|Objective changes have supporting evidence|Completed or obsolete objectives are retired appropriately"),
    "F2": ("Visual perception", "Screenshot availability and integrity|Screenshot freshness at decision time|Repeated or frozen screenshots|Black, blank or loading-screen persistence|Visual feature validity and numerical bounds|Scene-change detection consistency|Visual detection confidence and coverage|Visual processing latency and missed observations"),
    "F3": ("World modelling", "Episode and scene isolation of world state|Observation provenance of stored facts|Stale world-state information|Contradictory structured knowledge|Confidence updates and supporting evidence|Temporal consistency of tracked entities and state|Relevant memory retrieval and context duplication"),
    "F4": ("Mechanics discovery", "Action-effect attribution to actual executed inputs|Input-to-effect temporal consistency|Repeated mechanics experiments without new evidence|Mechanics claims with supporting observations|Contradictory mechanics hypotheses|Predicted versus observed action effects|Utilization of previously confirmed mechanics"),
    "F5": ("Strategic planning", "Strategic request trigger validity|Event deduplication and cooldown effectiveness|Strategic proposal freshness|Strategic proposal applicability|Strategy lifetime and premature replacement|Objective and strategy churn|Guidance references valid action candidates|Expected outcomes are subsequently assessed|Actual influence of strategic guidance|Strategy continuation, replacement and recovery effectiveness"),
    "F6": ("Controller development", "Macro response contract validity|Macro compilation correctness|Macro timing and execution horizon|Macro activation and rejection reasons|Macro completion and interruption consistency|Generated-controller source validation|Generated-controller activation and initialization|Controller action validity and applicability|Controller failure, termination and fallback|Actual controller utilization and gameplay contribution"),
    "F7": ("Real-time execution", "Decision cadence against the 200 ms target|Missed decision boundaries and scheduling gaps|Screenshot capture latency|Decision computation latency|Observation-to-action latency|Exclusive execution ownership|Intended versus dispatched input consistency|Execution completion and cancellation|Key and mouse release correctness|Action duration and repeat timing|Fallback execution after failures|Episode termination and runtime resource cleanup"),
    "F8": ("Performance assessment", "Assessment availability and coverage|Reward validity and numerical bounds|Reward attribution to executed actions|Reward correlation with evaluator-side progress|Positive rewards during objective regression|Negative rewards during objective improvement|Potentially false stagnation assessments|Strategy success and failure evidence|Assessment horizon adequacy|Consistency between expected and observed outcomes"),
    "F9": ("Learning and adaptation", "Learning updates supported by actual execution|Repeated ineffective actions|Repeated unsuccessful strategies|Penalty applicability and contextual consistency|Penalty effectiveness against objective progress|Exploration and exploitation balance|Utilization of successful actions and strategies|Behavioural improvement over the episode"),
    "M": ("Model integration", "Model request and response completeness|Response contract and schema validity|Output truncation|Inference failures, retries and cancellations|Inference latency and latency outliers|Context budget utilization|Redundant prompts, screenshots and history|Useful proposal generation relative to inference workload"),
    "T": ("Trace integrity", "Trace schema and required fields|Event ID uniqueness|Event sequence integrity|Timestamp consistency|Correlation ID and reference integrity|Request, proposal and execution lifecycle reconciliation|Trace drops, persistence errors and completeness|Consistency between traces and reported aggregate metrics"),
    "B": ("Benchmark correctness", "Benchmark configuration matches declared protocol|Game and episode coverage|Gameplay duration and seed correctness|Score validity and normalization|Aggregate score and metric calculation|Historical comparison compatibility"),
}

_GROUP_EVIDENCE = {
    "F1": ("agent.decision.payload.hybrid.guidance", "strategy.lifecycle.payload.objective"),
    "F2": ("observation.available.payload.screenshot", "agent.decision.payload.assessment"),
    "F3": ("agent.decision.payload.hybrid.temporal_memory", "observation.available.correlations"),
    "F4": ("action.execution.payload", "input.dispatched.payload", "agent.decision.payload.hybrid.temporal_memory.effects"),
    "F5": ("model.request.correlations.request_id", "proposal.lifecycle.payload.state", "strategy.lifecycle.payload"),
    "F6": ("macro.lifecycle.payload.state", "controller.lifecycle.payload.state"),
    "F7": ("runtime.scheduling.payload.tick", "observation.available.payload.screenshot_capture_latency_s",
           "agent.decision.payload.decision_latency_s", "action.execution.payload.state", "input.dispatched.payload"),
    "F8": ("agent.decision.payload.assessment", "evaluator.score.payload.reading.value", "evaluator.score.payload.best"),
    "F9": ("agent.decision.payload.explorer", "agent.decision.payload.hybrid.learned_penalty_effect"),
    "M": ("model.request.correlations.request_id", "model.response.payload.state", "model.inference_lifecycle.payload.state"),
    "T": ("event.schema_version", "event.event_id", "event.sequence", "event.timestamp_monotonic", "event.correlations"),
    "B": ("config.json", "results.json", "episode.started.payload.seed", "episode.ended.payload.elapsed_s"),
}


@dataclass(frozen=True)
class Check:
    check_id: str
    category: str
    functional_category: str
    description: str
    expected: str
    required_evidence: tuple[str, ...]
    severity: str = "medium"


@dataclass
class CheckResult:
    check_id: str
    functional_category: str
    status: str
    severity: str
    affected_games: list[str]
    affected_episodes: list[str]
    occurrence_count: int
    observed_value: Any
    expected_behaviour: str
    timestamps: list[Any]
    event_ids: list[str]
    artifact_references: list[str]
    explanation: str
    source_location: str | None = None
    finding_class: str = "evidence_coverage"


def _registry() -> tuple[Check, ...]:
    rows: list[Check] = []
    for prefix, (category, packed) in _GROUPS.items():
        names = packed.split("|")
        for index, name in enumerate(names, 1):
            check_id = f"{prefix}-{index:02d}" if prefix in {"F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9"} else f"{prefix}-{index:02d}"
            func = prefix if prefix.startswith("F") else category
            rows.append(Check(check_id, category, func, name, f"{name} is supported by trace evidence.",
                              _GROUP_EVIDENCE[prefix]))
    return tuple(rows)


CHECKS = _registry()
CHECK_BY_ID = {item.check_id: item for item in CHECKS}


def _benchmark_config_mismatches(config: dict[str, Any]) -> list[dict[str, Any]]:
    """Check declared GCA version labels against an independent profile table."""
    version = str(config.get("benchmark_version") or "")
    mismatches = []
    if (config.get("duration_s_per_game") not in {300, 300.0, 600, 600.0}
            or config.get("runs") != 1 or config.get("seed") != 67
            or config.get("headless") is not True):
        mismatches.append({"field": "benchmark_protocol", "actual": {
            "duration_s_per_game": config.get("duration_s_per_game"), "runs": config.get("runs"),
            "seed": config.get("seed"), "headless": config.get("headless")},
            "expected": "four official games; 300 or 600 seconds per game; one run; seed 67; headless"})
    if version != "V7.1":
        return mismatches
    expected = {"agent": "hybrid", "hybrid_config": "V7.1",
        "hybrid_response_mode": "v7.1-coaching", "model": "gpt-6-luna",
        "response_contract_version": "gca-v7.1-coaching-v1",
        "backend": "codex_cli", "model_thinking": "medium",
        "reasoning_effort": "medium", "duration_s_per_game": 300.0,
        "runs": 1, "seed": 67, "headless": True,
        "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}
    mismatches.extend([{"field": key, "actual": config.get(key), "expected": value}
                  for key, value in expected.items()
                  if (list(config.get(key) or []) != value if key == "games"
                      else config.get(key) != value)])
    capabilities = config.get("enabled_capabilities") or {}
    for key, value in {"agent": "hybrid", "hybrid_config": "V7.1",
                       "macro_execution": True, "controller_generation": False,
                       "strategic_response_mode": "v7.1-coaching"}.items():
        if capabilities.get(key) != value:
            mismatches.append({"field": f"enabled_capabilities.{key}",
                               "actual": capabilities.get(key), "expected": value})
    resolved = config.get("resolved_inference_configuration") or {}
    for key, value in {"response_mode": "v7.1-coaching",
                       "response_contract_version": "gca-v7.1-coaching-v1", "model": "gpt-6-luna",
                       "thinking": "medium"}.items():
        if resolved.get(key) != value:
            mismatches.append({"field": f"resolved_inference_configuration.{key}",
                               "actual": resolved.get(key), "expected": value})
    features = config.get("v51_features") or {}
    for key in ("temporal_memory", "strategic_context", "action_effect_adaptation",
                "strategic_guidance", "macro_execution"):
        if features.get(key) is not True:
            mismatches.append({"field": f"v51_features.{key}", "actual": features.get(key),
                               "expected": True})
    return mismatches


def _event_rows(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    result = []
    for event in events:
        payload = event.get("payload") if isinstance(event.get("payload"), dict) else event
        result.append({"event": event, "payload": payload})
    return result


def _integrity_findings(check: Check, events: list[dict[str, Any]], artifact: str,
                        config: dict[str, Any] | None = None) -> list[tuple[str, dict[str, Any], str]]:
    supported = {"T-01", "T-02", "T-03", "T-04", "T-07", "M-03", "M-04",
                 "F5-06", "F6-04", "F7-02", "F7-03", "F7-04", "F7-05", "F7-11", "F8-01", "B-01"}
    if check.check_id not in supported:
        return []
    found = []
    ids: set[str] = set()
    sequences: set[int] = set()
    previous = -1
    metric_values: list[tuple[float, dict[str, Any]]] = []
    observations: list[dict[str, Any]] = []
    decision_rows: list[dict[str, Any]] = []
    inference_lifecycle_events = [e for e in events if e.get("event_type") == "model.inference_lifecycle"]
    latest_inference_event: dict[str, dict[str, Any]] = {}
    for lifecycle in inference_lifecycle_events:
        payload = lifecycle.get("payload") or {}
        request_id = payload.get("request_id")
        if request_id:
            latest_inference_event[str(request_id)] = lifecycle
    seen_inference_requests: set[str] = set()
    strategy_changes = 0
    strategy_lifecycles = 0
    for event in events:
        eid = event.get("event_id")
        seq = event.get("sequence")
        if check.check_id == "T-02" and eid:
            if eid in ids:
                found.append(("FAIL", event, "duplicate event_id"))
            ids.add(str(eid))
        elif check.check_id == "T-03" and isinstance(seq, int):
            if seq in sequences or seq <= previous:
                found.append(("FAIL", event, f"sequence={seq} is duplicate or out of order"))
            sequences.add(seq)
            previous = seq
        elif check.check_id == "T-01":
            required = ("schema_version", "event_id", "event_type", "payload")
            missing = [key for key in required if key not in event]
            if missing:
                found.append(("FAIL", event, f"missing fields: {', '.join(missing)}"))
        elif check.check_id == "T-04":
            t = event.get("timestamp_monotonic")
            if t is not None and (not isinstance(t, (int, float)) or t < 0 or t < previous):
                found.append(("FAIL", event, f"invalid monotonic timestamp: {t!r}"))
            if isinstance(t, (int, float)):
                previous = float(t)
        elif check.check_id == "M-03" and str((event.get("payload") or {}).get("finish_reason", "")).lower() in {"length", "max_tokens"}:
            found.append(("WARNING", event, "model response ended at output limit"))
        elif check.check_id == "M-04":
            event_type = str(event.get("event_type", ""))
            canonical = (event_type == "model.inference_lifecycle" if inference_lifecycle_events
                         else event_type == "model.response")
            if canonical:
                payload = event.get("payload") or {}
                request_id = str(payload.get("request_id") or
                    (event.get("correlations") or {}).get("request_id") or event.get("event_id"))
                if request_id in seen_inference_requests or (
                        latest_inference_event.get(request_id) is not None and
                        latest_inference_event.get(request_id) is not event):
                    continue
                seen_inference_requests.add(request_id)
                state = str(payload.get("state", "")).lower()
                if state in {"failed", "error", "timeout", "parsing_failed"}:
                    found.append(("WARNING", event,
                        f"request {request_id} inference state={state}; reason={payload.get('reason', payload.get('error', 'not recorded'))}"))
                elif state in {"cancelled", "canceled"}:
                    reason = str(payload.get("reason", "")).lower()
                    if "episode lifecycle" not in reason and "episode end" not in reason:
                        found.append(("WARNING", event,
                            f"request {request_id} unexpected cancellation; reason={reason or 'not recorded'}"))
        elif check.check_id == "F6-04" and "macro" in str(event.get("event_type", "")).lower():
            state = str((event.get("payload") or {}).get("state", (event.get("payload") or {}).get("status", ""))).lower()
            if any(word in state for word in ("reject", "invalid", "fail")):
                found.append(("WARNING", event, state or "macro rejected or failed"))
        elif check.check_id == "F7-11" and "fallback" in str(event.get("event_type", "")).lower():
            found.append(("WARNING", event, "fallback execution recorded"))
        elif check.check_id == "F7-02" and "missed_decision_boundaries" in str(event.get("event_type", "")):
            missed = (event.get("payload") or {}).get("missed", 0)
            if isinstance(missed, (int, float)) and missed > 0:
                found.append(("WARNING", event, f"missed decision boundaries={missed}"))
        elif check.check_id in {"F7-03", "F7-04", "F7-05"}:
            payload = event.get("payload") or {}
            field = {"F7-03": "screenshot_capture_latency_s", "F7-04": "decision_latency_s",
                     "F7-05": "observation_to_action_latency_s"}[check.check_id]
            value = payload.get(field)
            expected_type = {"F7-03": "observation.available", "F7-04": "agent.decision",
                             "F7-05": "action.execution"}[check.check_id]
            if event.get("event_type") == expected_type and isinstance(value, (int, float)) and value >= 0:
                metric_values.append((float(value), event))
        elif check.check_id == "F8-01" and str(event.get("event_type", "")) == "agent.decision":
            decision_rows.append(event)
        elif check.check_id == "F5-06" and "strategy.lifecycle" in str(event.get("event_type", "")):
            strategy_lifecycles += 1
            state = str((event.get("payload") or {}).get("status", "")).lower()
            if state in {"superseded", "replaced", "abandoned"}:
                strategy_changes += 1
        elif check.check_id == "T-07" and any(k in event for k in ("dropped", "write_errors")):
            if event.get("dropped", 0) or event.get("write_errors", 0):
                found.append(("FAIL", event, "trace persistence reported dropped events or write errors"))
        elif check.check_id == "T-07" and str(event.get("event_type", "")) == "runtime.trace_metrics":
            payload = event.get("payload") or {}
            if payload.get("dropped", 0) or payload.get("write_errors", 0) or not payload.get("writer_terminated", True):
                found.append(("FAIL", event, "trace writer reported dropped events, write errors, or a live worker"))
        if check.check_id == "F7-03" and str(event.get("event_type", "")) == "observation.available":
            observations.append(event)

    threshold = float((config or {}).get("thresholds", {}).get(check.check_id, {}).get("warning", {
        "F7-03": 0.5, "F7-04": 2.0, "F7-05": 2.0}.get(check.check_id, float("inf"))))
    if check.check_id in {"F7-03", "F7-04", "F7-05"}:
        if check.check_id == "F7-03" and observations:
            startup_event = observations[0]
            metric_values = [(value, event) for value, event in metric_values if event is not startup_event]
        found.extend(("WARNING", event, f"{check.check_id} latency {value:.3f}s exceeds {threshold:.3f}s")
                     for value, event in metric_values if value > threshold)
    if check.check_id == "F5-06" and strategy_lifecycles >= 4 and strategy_changes / strategy_lifecycles > float((config or {}).get("thresholds", {}).get(check.check_id, {}).get("churn_ratio", 0.5)):
        found.append(("WARNING", next(e for e in events if "strategy.lifecycle" in str(e.get("event_type", ""))),
                      f"strategy replacement ratio={strategy_changes}/{strategy_lifecycles}"))
    if check.check_id == "F8-01" and decision_rows:
        covered = sum(isinstance((e.get("payload") or {}).get("assessment"), dict) for e in decision_rows)
        if covered < len(decision_rows):
            found.append(("WARNING", decision_rows[0], f"assessment coverage={covered}/{len(decision_rows)}"))
    if check.check_id == "B-01" and config and config.get("benchmark_version"):
        for mismatch in _benchmark_config_mismatches(config):
            found.append(("FAIL", {"event_type": "benchmark.configuration",
                "event_id": "benchmark-config", "elapsed_gameplay_s": None,
                "payload": mismatch}, f"{mismatch['field']}: actual={mismatch['actual']!r}; expected={mismatch['expected']!r}"))
    return found


def run_checks(events: list[dict[str, Any]], *, game_id: str = "unknown", episode_id: str = "unknown",
               artifact: str = "trace.jsonl", selected: set[str] | None = None,
               config: dict[str, Any] | None = None, artifact_root: Any = None,
               benchmark_results: dict[str, Any] | None = None) -> list[CheckResult]:
    """Evaluate the registry deterministically over one episode trace."""
    results = []
    metric_fields = {"F7-03": "screenshot_capture_latency_s", "F7-04": "decision_latency_s",
                     "F7-05": "observation_to_action_latency_s"}
    metric_values = []
    metric_event_types = {"F7-03": "observation.available", "F7-04": "agent.decision",
                          "F7-05": "action.execution"}
    for event in events:
        payload = event.get("payload") or {}
        for check_id, field in metric_fields.items():
            value = payload.get(field)
            if (event.get("event_type") == metric_event_types[check_id]
                    and isinstance(value, (int, float)) and value >= 0):
                metric_values.append((check_id, float(value), event))
    strategy_events = [e for e in events if "strategy.lifecycle" in str(e.get("event_type", ""))]
    strategy_changes = sum(str((e.get("payload") or {}).get("status", "")).lower()
                           in {"superseded", "replaced", "abandoned"} for e in strategy_events)
    decision_rows = [e for e in events if e.get("event_type") == "agent.decision"]
    event_types = {str(e.get("event_type", "")) for e in events}
    capability = (config or {}).get("enabled_capabilities") or {}
    inference_lifecycle_events = [e for e in events if e.get("event_type") == "model.inference_lifecycle"]
    for check in CHECKS:
        if selected is not None and check.check_id not in selected:
            continue
        hits = _integrity_findings(check, events, artifact, config)
        if hits:
            status = "FAIL" if any(x[0] == "FAIL" for x in hits) else "WARNING"
            examples = [x[1] for x in hits[:20]]
            explanation = "; ".join(dict.fromkeys(x[2] for x in hits))
            occurrence_count = (sum(int((item[1].get("payload") or {}).get("missed", 0) or 0)
                                    for item in hits) if check.check_id == "F7-02" else len(hits))
            results.append(CheckResult(check.check_id, check.functional_category, status, check.severity,
                [game_id], [episode_id], occurrence_count, explanation, check.expected,
                [x.get("elapsed_gameplay_s") for x in examples], [str(x.get("event_id")) for x in examples],
                [artifact], explanation, None,
                "correctness_violation" if status == "FAIL" or check.check_id in {"M-03", "M-04", "F6-04"}
                else "statistical_anomaly" if check.check_id.startswith("F7-")
                else "behavioural_indicator"))
            continue
        if check.check_id.startswith("F6-"):
            index = int(check.check_id.split("-")[1])
            if index <= 5 and capability.get("macro_execution") is False:
                results.append(CheckResult(check.check_id, check.functional_category, "NOT_APPLICABLE",
                    check.severity, [], [], 0, {"macro_execution": False}, check.expected, [], [], [],
                    "Macro execution is disabled by the saved run configuration.", None,
                    "expected_behavior"))
                continue
            if index >= 6 and capability.get("controller_generation") is False:
                results.append(CheckResult(check.check_id, check.functional_category, "NOT_APPLICABLE",
                    check.severity, [], [], 0, {"controller_generation": False}, check.expected, [], [], [],
                    "Generated-controller capability is disabled by the saved run configuration.", None,
                    "expected_behavior"))
                continue
        if events and check.check_id in {"T-01", "T-02", "T-03", "T-04", "T-07"}:
            event_ids = [e.get("event_id") for e in events]
            sequences = [e.get("sequence") for e in events]
            monotonic = [e.get("timestamp_monotonic") for e in events if e.get("timestamp_monotonic") is not None]
            complete = (
                check.check_id == "T-01" and all(all(k in e for k in ("schema_version", "event_id", "event_type", "payload")) for e in events)
                or check.check_id == "T-02" and all(event_ids) and len(set(event_ids)) == len(event_ids)
                or check.check_id == "T-03" and all(isinstance(s, int) for s in sequences) and sequences == sorted(set(sequences))
                or check.check_id == "T-04" and bool(monotonic) and all(
                    isinstance(x, (int, float)) and x >= 0 for x in monotonic
                ) and monotonic == sorted(monotonic)
                or check.check_id == "T-07" and any(e.get("event_type") == "runtime.trace_metrics" for e in events)
            )
            if complete:
                results.append(CheckResult(check.check_id, check.functional_category, "PASS", check.severity,
                    [game_id], [episode_id], 0, "validated", check.expected, [], [], [artifact],
                    "Required deterministic integrity evidence was present and valid.", None))
                continue
        pass_observed: Any = None
        pass_ready = False
        check_metrics = [(v, e) for cid, v, e in metric_values if cid == check.check_id]
        if check.check_id in metric_fields and check_metrics:
            if check.check_id == "F7-03":
                first_observation = next((e for e in events if e.get("event_type") == "observation.available"), None)
                check_metrics = [(value, event) for value, event in check_metrics if event is not first_observation]
            if check_metrics:
                pass_ready, pass_observed = True, {"count": len(check_metrics), "mean_s": sum(v for v, _ in check_metrics) / len(check_metrics), "max_s": max(v for v, _ in check_metrics)}
        elif check.check_id == "F5-06" and len(strategy_events) >= 4:
            pass_ready, pass_observed = True, {"replacements": strategy_changes, "lifecycle_events": len(strategy_events)}
        elif check.check_id == "F8-01" and decision_rows:
            covered = sum(isinstance((e.get("payload") or {}).get("assessment"), dict) for e in decision_rows)
            pass_ready, pass_observed = covered == len(decision_rows), {"covered": covered, "decisions": len(decision_rows)}
        elif check.check_id == "F7-01" and "runtime.scheduling" in event_types:
            intervals = [float((e.get("payload") or {}).get("decision_interval_s")) for e in events
                         if e.get("event_type") == "runtime.scheduling" and
                         isinstance((e.get("payload") or {}).get("decision_interval_s"), (int, float))]
            pass_ready = bool(intervals) and all(abs(value - 0.2) < 1e-6 for value in intervals)
            pass_observed = {"scheduling_events": len(intervals), "decision_interval_s": sorted(set(intervals))}
        elif check.check_id == "F7-02" and "runtime.scheduling" in event_types:
            missed = sum(int((e.get("payload") or {}).get("missed", 0) or 0) for e in events
                         if e.get("event_type") == "runtime.missed_decision_boundaries")
            pass_ready = missed == 0
            pass_observed = {"scheduling_gap_events": sum(e.get("event_type") == "runtime.missed_decision_boundaries" for e in events),
                             "missed_decision_boundaries": missed}
        elif check.check_id == "F7-06" and "input.dispatched" in event_types:
            owner_ids = {(e.get("payload") or {}).get("controller_id") for e in events
                         if e.get("event_type") == "input.dispatched"}
            owner_ids.discard(None)
            pass_ready, pass_observed = len(owner_ids) <= 1, {"execution_owners": sorted(owner_ids)}
        elif check.check_id == "F7-12" and "episode.ended" in event_types and "runtime.trace_metrics" in event_types:
            metrics_event = next(e for e in events if e.get("event_type") == "runtime.trace_metrics")
            pass_ready = bool((metrics_event.get("payload") or {}).get("writer_terminated"))
            pass_observed = metrics_event.get("payload")
        elif check.check_id == "B-02" and benchmark_results is not None:
            rows = [game for run in benchmark_results.get("runs", []) for game in run.get("games", [])]
            attempted = set((config or {}).get("games") or [])
            actual = {str(row.get("game_id")) for row in rows}
            pass_ready, pass_observed = actual == attempted and bool(attempted), {
                "expected_games": sorted(attempted), "result_games": sorted(actual),
                "scoring_coverage": benchmark_results.get("scoring_coverage")}
        elif check.check_id == "B-03" and benchmark_results is not None:
            rows = [game for run in benchmark_results.get("runs", []) for game in run.get("games", [])]
            expected_duration = (config or {}).get("duration_s_per_game")
            valid = bool(rows) and all(abs(float(row.get("duration_s", -1)) - float(expected_duration)) <= 1.0
                and isinstance(row.get("seed"), int) for row in rows if expected_duration is not None)
            pass_ready, pass_observed = valid, {"duration_s_per_game": expected_duration,
                "rows": [{"game_id": row.get("game_id"), "duration_s": row.get("duration_s"),
                          "seed": row.get("seed")} for row in rows]}
        elif check.check_id == "B-04" and benchmark_results is not None:
            rows = [game for run in benchmark_results.get("runs", []) for game in run.get("games", [])]
            valid = bool(rows) and all(isinstance(row.get("raw_score"), (int, float)) and
                isinstance(row.get("normalized_score"), (int, float)) and
                0 <= float(row["normalized_score"]) <= 1 for row in rows)
            pass_ready, pass_observed = valid, {"scored_games": sum(row.get("normalized_score") is not None for row in rows),
                "attempted_games": len(rows), "normalization_range": [0, 1]}
        elif check.check_id == "B-05" and benchmark_results is not None:
            rows = [game for run in benchmark_results.get("runs", []) for game in run.get("games", [])]
            if rows:
                scores = [float(row.get("normalized_score") or 0.0) for row in rows]
                calculated = sum(scores) / len(rows)
                recorded = benchmark_results.get("aggregate_score")
                pass_ready = isinstance(recorded, (int, float)) and abs(float(recorded) - calculated) < 1e-6
                pass_observed = {"recorded": recorded, "calculated_unweighted": calculated,
                                 "games": len(rows)}
        elif check.check_id == "B-01" and config and config.get("benchmark_version"):
            pass_ready = not _benchmark_config_mismatches(config)
            pass_observed = {"benchmark_version": config.get("benchmark_version"),
                "duration_s_per_game": config.get("duration_s_per_game"),
                "seed": config.get("seed"), "runs": config.get("runs"),
                "hybrid_config": config.get("hybrid_config"),
                "hybrid_response_mode": config.get("hybrid_response_mode")}
        elif check.check_id == "M-04" and inference_lifecycle_events:
            unique = {str((e.get("payload") or {}).get("request_id")): e
                      for e in inference_lifecycle_events if (e.get("payload") or {}).get("request_id")}
            terminal = {"completed", "failed", "error", "timeout", "parsing_failed", "cancelled", "canceled"}
            closed = all(str((e.get("payload") or {}).get("state", "")).lower() in terminal
                         for e in unique.values())
            if unique and closed:
                pass_ready, pass_observed = True, {"unique_requests": len(unique),
                    "terminal_states": dict(Counter(str((e.get("payload") or {}).get("state"))
                        for e in unique.values()))}
        if pass_ready:
            results.append(CheckResult(check.check_id, check.functional_category, "PASS", check.severity,
                [game_id], [episode_id], 0, pass_observed, check.expected, [], [], [artifact],
                "The required evidence was present and within the configured deterministic threshold.", None))
            continue
        required = check.required_evidence
        required_types = set()
        for item in required:
            if item.startswith(("event.", "config.", "results.")):
                continue
            event_type = item.split(".payload", 1)[0].split(".correlations", 1)[0]
            if "." in event_type:
                required_types.add(event_type)
        missing_types = sorted(required_types - event_types)
        observed_types = sorted(required_types & event_types)
        events_for = [e for e in events if e.get("event_type") or e.get("type")]
        results.append(CheckResult(check.check_id, check.functional_category,
            "INSUFFICIENT_EVIDENCE", check.severity,
            [game_id], [episode_id], 0,
            {"observed_event_types": observed_types, "missing_event_types": missing_types},
            check.expected, [], [], [artifact],
            ("Required telemetry is missing: " + ", ".join(missing_types) if missing_types else
             "Relevant events exist, but required field-level evidence is not sufficient to verify this behavior."),
            None, "evidence_coverage"))
    return results


def registry_json() -> list[dict[str, Any]]:
    return [asdict(item) for item in CHECKS]
