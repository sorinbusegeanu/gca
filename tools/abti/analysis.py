"""Artifact ingestion, comparison, and reproducible ABTI report generation."""
from __future__ import annotations

import json
import hashlib
import math
import subprocess
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .checks import CHECKS, CheckResult, run_checks

ROOT = Path(__file__).resolve().parents[2]
REGISTRY_DIR = ROOT / "docs" / "trace-analysis"


def _read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def _read_jsonl(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    rows, malformed = [], []
    if not path.is_file():
        return rows, malformed
    with path.open(encoding="utf-8", errors="replace") as stream:
        for line_no, line in enumerate(stream, 1):
            try:
                row = json.loads(line)
                if isinstance(row, dict):
                    rows.append(row)
                else:
                    malformed.append(str(line_no))
            except json.JSONDecodeError:
                malformed.append(str(line_no))
    return rows, malformed


def _episodes(root: Path) -> list[Path]:
    direct = root / "episodes"
    if direct.is_dir():
        return sorted(p for p in direct.iterdir() if p.is_dir())
    if (root / "trace.jsonl").is_file() or any(root.glob("*.jsonl")):
        return [root]
    return sorted(p.parent for p in root.rglob("trace.jsonl"))


def _load_trace(episode: Path) -> tuple[list[dict[str, Any]], list[str]]:
    events, malformed = _read_jsonl(episode / "trace.jsonl")
    metrics = _read_json(episode / "trace_metrics.json")
    if metrics:
        events.append({"schema_version": 1, "event_id": "trace-metrics", "event_type": "runtime.trace_metrics",
                       "sequence": max((int(e.get("sequence") or 0) for e in events), default=0) + 1,
                       "episode_id": episode.name, "payload": metrics})
    if events:
        # Native traces already contain correlated decisions, inputs, model responses,
        # macro lifecycle and evaluator events. Avoid reparsing their much larger
        # compatibility sidecars; investigation can retrieve those files by reference.
        for line_no in malformed:
            events.append({"event_type": "trace.malformed_line", "sequence": max((int(e.get("sequence") or 0) for e in events), default=0) + 1,
                           "payload": {"line": line_no}})
        return events, malformed
    # Reconstruct historical V3-V7 episodes from the same files used by the viewer.
    for name in ("observations", "decisions", "actions", "inputs", "states", "macros", "model_requests", "model_responses"):
        rows, bad = _read_jsonl(episode / f"{name}.jsonl")
        malformed.extend(f"{name}:{line}" for line in bad)
        for row in rows:
            events.append({"schema_version": 1, "sequence": len(events) + 1,
                "event_id": f"legacy-{name}-{len(events) + 1}", "event_type": f"legacy.{name}",
                "elapsed_gameplay_s": row.get("elapsed_s", row.get("t")),
                "episode_id": episode.name, "payload": row, "reconstructed": True})
    if metrics:
        events.append({"schema_version": 1, "sequence": len(events) + 1,
                       "event_id": "trace-metrics", "event_type": "runtime.trace_metrics",
                       "episode_id": episode.name, "payload": metrics})
    for line_no in malformed:
        events.append({"event_type": "trace.malformed_line", "sequence": len(events) + 1,
                       "payload": {"line": line_no}})
    return events, malformed


def _git_revision() -> str | None:
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
            text=True, timeout=3, check=True).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


def _benchmark_summary(results: dict[str, Any]) -> dict[str, Any]:
    """Keep reports compact; raw evaluator and run artifacts remain beside them."""
    config = results.get("config") if isinstance(results.get("config"), dict) else {}
    rows = [row for run in results.get("runs", []) if isinstance(run, dict)
            for row in run.get("games", []) if isinstance(row, dict)]
    games = {}
    for row in rows:
        games[row.get("game_id", "unknown")] = {key: row.get(key) for key in (
            "game_id", "status", "raw_score", "normalized_score", "duration_s", "seed",
            "model_calls", "effective_actions", "effective_actions_per_s", "execution_errors",
            "decision_timeouts", "latency_s", "hybrid") if key in row}
        hybrid = games[row.get("game_id", "unknown")].get("hybrid")
        if isinstance(hybrid, dict):
            # These aggregates support analysis without embedding per-decision payloads.
            games[row.get("game_id", "unknown")]["hybrid"] = {key: hybrid.get(key) for key in (
                "macro_generated", "macro_accepted", "macro_completed", "controller_generated",
                "controller_activated", "controller_failures", "strategy_assessments",
                "strategic_event_counts", "guidance_influenced_decisions", "inference_errors") if key in hybrid}
    return {"status": results.get("status"), "aggregate_score": results.get("aggregate_score"),
        "scoring_coverage": results.get("scoring_coverage"), "aggregate_metrics": results.get("metrics"),
        "config": {key: config.get(key) for key in ("suite", "run_id", "games", "duration_s_per_game",
            "runs", "seed", "agent", "model", "backend", "hybrid_config", "hybrid_response_mode",
            "response_contract_version",
            "reasoning_effort", "model_thinking", "model_profile_path", "model_endpoint", "benchmark_version",
            "source_revision", "enabled_capabilities", "headless") if key in config}, "games": games}


_EXECUTION_PROFILES = {
    "V7.1": {"agent": "hybrid", "hybrid_config": "V7.1",
        "hybrid_response_mode": "v7.1-coaching", "model": "gpt-6-luna",
        "response_contract_version": "gca-v7.1-coaching-v1",
        "backend": "codex_cli", "reasoning_effort": "medium", "model_thinking": "medium",
        "duration_s_per_game": 300.0,
        "runs": 1, "seed": 67, "headless": True,
        "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"],
        "required_capabilities": {"macro_execution": True,
            "controller_generation": False, "strategic_response_mode": "v7.1-coaching"}},
}


def _configuration_mismatches(config: dict[str, Any]) -> list[dict[str, Any]]:
    version = str(config.get("benchmark_version") or "")
    profile = _EXECUTION_PROFILES.get(version)
    if profile is None:
        mismatches = []
        if config.get("duration_s_per_game") not in {300, 300.0, 600, 600.0}:
            mismatches.append({"field": "duration_s_per_game", "actual": config.get("duration_s_per_game"),
                               "expected": "300 or 600 seconds per game"})
        if config.get("seed") != 67 or config.get("runs") != 1 or config.get("headless") is not True:
            mismatches.append({"field": "benchmark_protocol", "actual": {
                "seed": config.get("seed"), "runs": config.get("runs"), "headless": config.get("headless")},
                "expected": {"seed": 67, "runs": 1, "headless": True}})
        return mismatches
    mismatches = []
    for field in ("agent", "hybrid_config", "hybrid_response_mode", "response_contract_version", "model",
                  "backend", "reasoning_effort", "model_thinking", "duration_s_per_game", "runs", "seed", "headless"):
        expected, actual = profile[field], config.get(field)
        if actual != expected:
            mismatches.append({"field": field, "actual": actual, "expected": expected})
    capabilities = config.get("enabled_capabilities") or {}
    for field, expected in profile["required_capabilities"].items():
        actual = capabilities.get(field)
        if actual != expected:
            mismatches.append({"field": f"enabled_capabilities.{field}",
                               "actual": actual, "expected": expected})
    if sorted(config.get("games") or []) != sorted(profile["games"]):
        mismatches.append({"field": "games", "actual": config.get("games"),
                           "expected": profile["games"]})
    resolved = config.get("resolved_inference_configuration") or {}
    for field, expected in (("response_mode", profile["hybrid_response_mode"]),
                            ("response_contract_version", profile["response_contract_version"]),
                            ("model", profile["model"])):
        if resolved.get(field) != expected:
            mismatches.append({"field": f"resolved_inference_configuration.{field}",
                               "actual": resolved.get(field), "expected": expected})
    return mismatches


def _aggregate_check_rows(results: list[CheckResult], selected: set[str] | None = None) -> list[dict[str, Any]]:
    grouped: dict[str, list[CheckResult]] = defaultdict(list)
    for result in results:
        grouped[result.check_id].append(result)
    output = []
    order = {"FAIL": 5, "WARNING": 4, "PASS": 3, "INSUFFICIENT_EVIDENCE": 2, "NOT_APPLICABLE": 1}
    for check in CHECKS:
        if selected is not None and check.check_id not in selected:
            continue
        rows = grouped.get(check.check_id, [])
        status = max((r.status for r in rows), key=lambda s: order.get(s, 0), default="NOT_APPLICABLE")
        output.append({"check_id": check.check_id, "functional_category": check.functional_category,
            "description": check.description, "expected_behaviour": check.expected,
            "status": status, "severity": check.severity,
            "finding_class": next((r.finding_class for r in rows if r.status in {"WARNING", "FAIL"}), "evidence_coverage"),
            "explanation": "; ".join(dict.fromkeys(r.explanation for r in rows if r.explanation)),
            "affected_games": sorted({g for row in rows for g in row.affected_games}),
            "affected_episodes": sorted({e for row in rows for e in row.affected_episodes}),
            "occurrence_count": (len({r.explanation for r in rows if r.status in {"FAIL", "WARNING"}})
                if check.check_id == "B-01" else sum(r.occurrence_count for r in rows)),
            "evidence": [r.__dict__ for r in rows if r.status in {"WARNING", "FAIL"}]})
    return output


def _compare(current: dict[str, Any], references: list[Path]) -> list[dict[str, Any]]:
    current_results = current.get("benchmark", {})
    current_agg = current_results.get("aggregate_score")
    current_games = current_results.get("games") if isinstance(current_results.get("games"), dict) else {
        r.get("game_id"): r for run in current_results.get("runs", []) for r in run.get("games", [])}
    comparisons = []
    for path in references:
        if not path.exists():
            continue
        result = _read_json(path / "results.json")
        reference_config = result.get("config") if isinstance(result.get("config"), dict) else _read_json(path / "config.json")
        games = {r.get("game_id"): r for run in result.get("runs", []) for r in run.get("games", [])}
        score = result.get("aggregate_score")
        current_config = current.get("config") or {}
        comparison_fields = ("benchmark_version", "duration_s_per_game", "games", "runs", "seed",
            "agent", "model", "reasoning_effort", "model_thinking", "backend", "hybrid_config", "hybrid_response_mode",
            "response_contract_version", "enabled_capabilities", "score_source")
        differences = {field: {"current": current_config.get(field), "reference": reference_config.get(field)}
            for field in comparison_fields if current_config.get(field) != reference_config.get(field)}
        current_invalid = bool(_configuration_mismatches(current_config))
        reference_invalid = bool(_configuration_mismatches(reference_config))
        protocol_fields = ("duration_s_per_game", "games", "runs", "seed", "score_source")
        same_protocol = all(current_config.get(field) == reference_config.get(field)
                            for field in protocol_fields)
        same_model = all(current_config.get(field) == reference_config.get(field)
                         for field in ("agent", "model", "reasoning_effort", "backend"))
        compatible = same_protocol and not current_invalid and not reference_invalid
        classification = ("invalid_current_configuration" if current_invalid else
            "invalid_reference_configuration" if reference_invalid else
            "controlled_version_comparison" if same_protocol and same_model else
            "model_configuration_comparison" if same_protocol else "historical_context")
        reference_events = {episode: _load_trace(episode)[0] for episode in _episodes(path)}
        reference_behaviour = _behaviour_summary(reference_events, path)
        current_behaviour = current.get("behaviour_by_game", {})
        comparisons.append({"reference": str(path), "reference_label": str(reference_config.get("benchmark_version") or path.parent.name),
            "classification": classification, "compatible": compatible,
            "compatible_duration": current_config.get("duration_s_per_game") == reference_config.get("duration_s_per_game"),
            "configuration_differences": differences,
            "aggregate_score": score, "aggregate_delta": (current_agg - score if isinstance(current_agg, (int, float)) and isinstance(score, (int, float)) else None),
            "behaviour_by_game": {game: {"current": current_behaviour.get(game), "reference": reference_behaviour.get(game)}
                for game in set(current_behaviour) | set(reference_behaviour)},
            "games": {game: {"current": now.get("normalized_score"), "reference": games.get(game, {}).get("normalized_score"),
                "delta": (now.get("normalized_score") - games[game].get("normalized_score")
                    if game in games and isinstance(now.get("normalized_score"), (int, float)) and isinstance(games[game].get("normalized_score"), (int, float)) else None)}
                for game, now in current_games.items()}})
    return comparisons


def _behaviour_summary(episode_events: dict[Path, list[dict[str, Any]]], root: Path) -> dict[str, Any]:
    output: dict[str, Any] = {}
    for episode, events in episode_events.items():
        game = next((str(e.get("game_id")) for e in events if e.get("game_id")), episode.name.rsplit("_", 1)[-1])
        scores, actions, dispatched, holds, owners = [], Counter(), Counter(), [], Counter()
        strategy = Counter(); lifecycle = Counter(); reward_values = []
        reward_updates = []
        agent_progress, action_effects, inference = [], [], []
        screenshot_refs: list[dict[str, Any]] = []
        startup_capture: float | None = None
        steady_capture: list[float] = []
        missed_boundaries = 0
        for event in events:
            kind, payload = str(event.get("event_type", "")), event.get("payload") or {}
            elapsed = event.get("elapsed_gameplay_s")
            if kind == "evaluator.score":
                reading = payload.get("reading") if isinstance(payload.get("reading"), dict) else {}
                value, best = reading.get("value"), payload.get("best")
                if isinstance(value, (int, float)) or isinstance(best, (int, float)):
                    scores.append({"elapsed_s": elapsed if elapsed is not None else payload.get("t"),
                        "current_score": value, "best_score": best,
                        "source": "evaluator_only", "event_id": event.get("event_id")})
            action_value = payload.get("action")
            action = action_value if isinstance(action_value, dict) else {}
            if kind == "action.execution":
                actions[str(action.get("action", payload.get("action_type", "unknown")))] += 1
                duration = action.get("duration", payload.get("duration_s"))
                if isinstance(duration, (int, float)):
                    holds.append(float(duration))
            if kind == "input.dispatched":
                dispatched[str(action_value if isinstance(action_value, str) else payload.get("event", "unknown"))] += 1
                owner = payload.get("execution_owner") or payload.get("controller_id") or payload.get("owner") or "unknown"
                owners[str(owner)] += 1
            if kind.startswith("strategy.") or kind == "strategy.event":
                strategy[str(payload.get("kind", payload.get("status", kind)))] += 1
            if kind in {"macro.lifecycle", "controller.lifecycle", "model.inference_lifecycle"}:
                lifecycle[kind + ":" + str(payload.get("state", payload.get("status", "event")))] += 1
            reward = payload.get("reward")
            if isinstance(reward, (int, float)):
                reward_values.append(float(reward))
            if kind == "observation.available":
                latency = payload.get("screenshot_capture_latency_s")
                if isinstance(latency, (int, float)):
                    if startup_capture is None:
                        startup_capture = float(latency)
                    else:
                        steady_capture.append(float(latency))
                screenshot = payload.get("screenshot")
                if isinstance(screenshot, str):
                    screenshot_path = episode / screenshot
                    screenshot_refs.append({"elapsed_s": elapsed, "path": str(screenshot_path.relative_to(root)),
                        "exists": screenshot_path.is_file()})
            if kind == "runtime.missed_decision_boundaries":
                missed_boundaries += int(payload.get("missed", 0) or 0)
            if kind == "agent.decision":
                assessment = payload.get("assessment")
                if isinstance(assessment, dict):
                    agent_progress.append({"elapsed_s": elapsed, "step": payload.get("step"),
                        "visual_change": assessment.get("visual_change"),
                        "stagnated": assessment.get("stagnated"),
                        "source": "agent_visible_visual_assessment"})
                hybrid = payload.get("hybrid") if isinstance(payload.get("hybrid"), dict) else {}
                effects = (hybrid.get("temporal_memory") or {}).get("effects", [])
                for effect in effects if isinstance(effects, list) else []:
                    action_effects.append({"elapsed_s": elapsed, **effect})
                explorer = payload.get("explorer") if isinstance(payload.get("explorer"), dict) else {}
                updates = explorer.get("internal_reward_updates", [])
                for update in updates if isinstance(updates, list) else []:
                    if isinstance(update, dict):
                        reward_updates.append({"elapsed_s": elapsed, **update,
                            "source": "agent_internal_reward; not evaluator score"})
                        value = update.get("reward")
                        if isinstance(value, (int, float)):
                            reward_values.append(float(value))
            if kind == "model.inference_lifecycle":
                inference.append({"request_id": payload.get("request_id"),
                    "state": payload.get("state"), "latency_s": payload.get("latency_s"),
                    "reason": payload.get("reason"), "event_id": event.get("event_id")})
        guidance = {"accepted": 0, "used": 0, "influenced": 0}
        for event in events:
            if event.get("event_type") != "proposal.lifecycle":
                continue
            state = (event.get("payload") or {}).get("state")
            if state == "accepted":
                guidance["accepted"] += 1
        for event in events:
            if event.get("event_type") != "agent.decision":
                continue
            hybrid = (event.get("payload") or {}).get("hybrid") or {}
            if hybrid.get("guidance_valid"):
                guidance["used"] += 1
            if hybrid.get("guidance_influenced_cpu") or hybrid.get("immediate_proposal_used"):
                guidance["influenced"] += 1
        durations = [float(x) for x in steady_capture]
        output[game] = {"source_episode": str(episode.relative_to(root)), "score_progression": scores[:2000],
            "action_distribution": dict(actions), "action_duration_mean_s": sum(holds) / len(holds) if holds else None,
            "dispatched_input_events": dict(dispatched),
            "execution_owners": dict(owners), "strategy_events": dict(strategy),
            "controller_macro_lifecycle": dict(lifecycle), "reward_samples": len(reward_values),
            "internal_cpu_reward_total": sum(reward_values) if reward_values else None,
            "internal_cpu_reward_samples": len(reward_values),
            "internal_cpu_rewards": {"available": bool(reward_values),
                "scope": "internal agent reward; never exposed as evaluator score",
                "missing_reason": None if reward_values else
                    "no per-action reward field was persisted in this historical trace"},
            "internal_reward_updates": reward_updates[:2000],
            "evaluator_score_source": "evaluator.score payload.reading.value and payload.best; evaluator-only",
            "agent_visible_progress": agent_progress[:2000], "action_effect_history": action_effects[:2000],
            "screenshot_references": screenshot_refs[:120],
            "screenshot_reference_coverage": {"present": sum(x["exists"] for x in screenshot_refs),
                "referenced": len(screenshot_refs)},
            "strategic_guidance": guidance, "inference_lifecycle": inference,
            "startup_screenshot_latency_s": startup_capture,
            "steady_state_screenshot_latency_s": {"count": len(durations),
                "mean_s": sum(durations) / len(durations) if durations else None,
                "max_s": max(durations) if durations else None},
            "missed_decision_boundaries": missed_boundaries}
    return output


def _event_index(root: Path, episode_events: dict[Path, list[dict[str, Any]]]) -> dict[str, Any]:
    """Create a bounded event/correlation index for investigators and dashboards."""
    result: dict[str, Any] = {"schema_version": 1, "episodes": {}}
    notable = ("evaluator.score", "strategy.", "model.request", "model.response", "macro.",
               "controller.", "runtime.error", "action.execution", "input.dispatched")
    for episode, events in episode_events.items():
        counts: Counter[str] = Counter()
        correlations: dict[str, list[str]] = defaultdict(list)
        selected = []
        for event in events:
            kind = str(event.get("event_type", "unknown"))
            counts[kind] += 1
            for key, value in (event.get("correlations") or {}).items():
                if value is not None and len(correlations[f"{key}:{value}"]) < 12:
                    correlations[f"{key}:{value}"].append(str(event.get("event_id", "")))
            if any(token in kind for token in notable) and len(selected) < 400:
                payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
                selected.append({"event_id": event.get("event_id"), "sequence": event.get("sequence"),
                    "event_type": kind, "elapsed_gameplay_s": event.get("elapsed_gameplay_s"),
                    "correlations": event.get("correlations", {}),
                    "screenshot_references": (payload.get("screenshot_references") or
                        ([payload.get("screenshot")] if isinstance(payload.get("screenshot"), dict) else [])),
                    "payload_summary": {k: v for k, v in payload.items() if k in {
                        "state", "status", "score", "objective", "strategy_id", "request_id",
                        "proposal_id", "execution_id", "controller_id", "macro_id", "error", "finish_reason"}}})
        result["episodes"][str(episode.relative_to(root))] = {"event_count": len(events),
            "event_type_counts": dict(counts), "correlations": correlations, "notable_events": selected,
            "artifact_paths": {name: str((episode / name).relative_to(root)) for name in
                ("trace.jsonl", "observations.jsonl", "inputs.jsonl", "states.jsonl",
                 "model_requests.jsonl", "model_responses.jsonl", "video.webm") if (episode / name).exists()}}
    return result


def _evidence_packages(root: Path, checks: list[dict[str, Any]],
                       episode_events: dict[Path, list[dict[str, Any]]]) -> list[dict[str, Any]]:
    """Assemble event-level evidence so model investigation needs no shell tools."""
    by_name = {episode.name: events for episode, events in episode_events.items()}
    packages, budget_chars = [], 120_000
    source_map = {"B-01": [("gca/gga_benchmark.py", "async def run_gga_benchmark"),
                            ("tools/abti/cli.py", "if args.agent == \"hybrid\" and args.hybrid_config")],
                  "F6-04": [("harnesses/macros.py", "def compile_typed_macro"),
                            ("harnesses/macros.py", "def _validate_macro_command")],
                  "F7-02": [("gca/gga_benchmark.py", "runtime.missed_decision_boundaries")],
                  "M-03": [("harnesses/vlm/harness.py", "finish_reason = trace.get")],
                  "M-04": [("gca/gga_benchmark.py", "model.inference_lifecycle")],
                  "F7-03": [("gca/gga_benchmark.py", "capture_screenshot")],
                  "F7-05": [("gca/gga_benchmark.py", "observation_to_action_s")],
                  "F8-01": [("harnesses/cpu/visual.py", "class VisualPerformanceAssessor")],
                  "F9-02": [("harnesses/cpu/adaptive_explorer.py", "def _penalize_ineffective")],
                  "M-01": [("harnesses/vlm/harness.py", "async def step")],
                  "T-01": [("tools/trace/writer.py", "class TraceWriter")]}
    source_revision = _read_json(root / "config.json").get("source_revision")
    source_tree_dirty = bool(_read_json(root / "config.json").get("source_tree_dirty"))
    for check in checks:
        if check["status"] not in {"WARNING", "FAIL"} or budget_chars <= 0:
            continue
        episode_packages = []
        for group in check.get("evidence", []):
            for episode_name in group.get("affected_episodes", []):
                events = by_name.get(episode_name, [])
                if not events:
                    continue
                target_ids = group.get("event_ids", [])
                positions = [i for i, event in enumerate(events) if event.get("event_id") in target_ids]
                # Use representative incidents from long repeated failures, plus context.
                positions = positions[:3] + (positions[-1:] if len(positions) > 3 else [])
                selected: set[int] = set()
                correlations: set[tuple[str, str]] = set()
                for pos in positions:
                    selected.update(range(max(0, pos - 2), min(len(events), pos + 3)))
                    for key, value in (events[pos].get("correlations") or {}).items():
                        if value is not None:
                            correlations.add((key, str(value)))
                for i, event in enumerate(events):
                    if any((key, str(value)) in correlations for key, value in (event.get("correlations") or {}).items() if value is not None):
                        selected.add(i)
                score_indices = [i for i, event in enumerate(events) if event.get("event_type") == "evaluator.score"]
                if score_indices:
                    stride = max(1, len(score_indices) // 12)
                    selected.update(score_indices[::stride][:12])
                rows = []
                for i in sorted(selected):
                    event = events[i]
                    # Large controller source blobs are linked by their artifact path.
                    payload = dict(event.get("payload") or {})
                    for key in ("controller_source", "source_code"):
                        payload.pop(key, None)
                    row = {k: event.get(k) for k in ("event_id", "sequence", "event_type", "elapsed_gameplay_s", "correlations")}
                    row["payload"] = payload
                    encoded = json.dumps(row, ensure_ascii=False, default=str)
                    if len(encoded) > budget_chars:
                        break
                    budget_chars -= len(encoded)
                    rows.append(row)
                episode_packages.append({"episode_id": episode_name, "events": rows,
                    "artifact_references": group.get("artifact_references", [])})
        source_excerpts = []
        candidates = source_map.get(check["check_id"], [])
        if not candidates:
            category = str(check.get("functional_category", ""))
            candidates = ([ ("harnesses/hybrid.py", "class HybridHarness") ] if category in {
                "Objective understanding", "World modelling", "Strategic planning", "Mechanics discovery"}
                else [("gca/gga_benchmark.py", "async def run_gga_benchmark")])
        for relative, needle in candidates:
            source_text = None
            if source_revision:
                try:
                    historical = subprocess.run(["git", "show", f"{source_revision}:{relative}"],
                        cwd=ROOT, capture_output=True, text=True, timeout=3, check=True)
                    source_text = historical.stdout
                except (OSError, subprocess.SubprocessError):
                    source_text = None
            source_path = ROOT / relative
            if source_text is None and source_path.is_file():
                source_text = source_path.read_text(encoding="utf-8", errors="replace")
            if source_text is None:
                continue
            source_lines = source_text.splitlines()
            line = next((i for i, text in enumerate(source_lines) if needle in text), None)
            if line is not None:
                start, end = max(0, line - 10), min(len(source_lines), line + 22)
                excerpt = {"file": relative, "line_start": start + 1,
                    "lines": "\n".join(source_lines[start:end]),
                    "source_revision": source_revision,
                    "source_tree_dirty": source_tree_dirty,
                    "historical_patch_available": not source_tree_dirty}
                source_excerpts.append(excerpt)
        packages.append({"check_id": check["check_id"], "description": check["description"],
            "status": check["status"], "finding_class": check.get("finding_class"),
            "evidence": check.get("evidence", []), "episodes": episode_packages,
            "source_excerpts": source_excerpts})
    return packages


def _validate_investigation(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or not isinstance(value.get("findings"), list):
        raise ValueError("investigation response must contain a findings array")
    for index, finding in enumerate(value["findings"]):
        if not isinstance(finding, dict):
            raise ValueError(f"investigation finding {index} must be an object")
        for field in ("classification", "title", "recommendation", "root_cause_assessment",
                      "minimal_correction", "priority"):
            if not isinstance(finding.get(field), str) or not finding[field].strip():
                raise ValueError(f"investigation finding {index} is missing {field}")
        for field in ("evidence", "reproduction", "files", "functions", "related_checks", "tests", "acceptance_criteria"):
            if (not isinstance(finding.get(field), list) or not finding[field] or
                    not all(isinstance(x, str) and x.strip() for x in finding[field])):
                raise ValueError(f"investigation finding {index} has invalid {field}")
        confidence = finding.get("confidence")
        if not isinstance(confidence, (int, float)) or not 0 <= confidence <= 1:
            raise ValueError(f"investigation finding {index} confidence must be between zero and one")
    return value


def _update_issue_registry(report_dir: Path, findings: list[dict[str, Any]], improvements: list[dict[str, Any]], version: str) -> None:
    REGISTRY_DIR.mkdir(parents=True, exist_ok=True)
    registry = REGISTRY_DIR / "issue-registry.md"
    old = registry.read_text(encoding="utf-8") if registry.exists() else "# ABTI Issue Registry\n\n"
    raw_lines = old.splitlines()
    lines: list[str] = ["# ABTI Issue Registry", ""]
    header_seen = False
    for line in raw_lines:
        if line.startswith("| Issue ID |"):
            if not header_seen:
                lines.extend(["| Issue ID | Check | First/last version | Games | Occurrences | Severity | Related findings | Improvements | Status | Implemented correction | Verification results | Finding |",
                              "|---|---|---|---:|---:|---|---|---|---|---|---|---|"])
                header_seen = True
            continue
        if line.startswith("|---"):
            continue
        if line.startswith("| ABTI-"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) == 7:
                cells = cells[:4] + ["1", cells[4], cells[1], "Not recorded", cells[5], "Not recorded", "Not verified", cells[6]]
            elif len(cells) == 9:
                cells = cells[:4] + ["1", cells[4], cells[1], "Not recorded"] + cells[5:]
            lines.append("| " + " | ".join(cells) + " |")
        elif line.strip() and line != "# ABTI Issue Registry":
            lines.append(line)
    if not header_seen:
        lines.extend(["| Issue ID | Check | First/last version | Games | Occurrences | Severity | Related findings | Improvements | Status | Implemented correction | Verification results | Finding |",
                      "|---|---|---|---:|---:|---|---|---|---|---|---|---|"])
    known = {line.split("|", 2)[1].strip() for line in lines if line.startswith("| ABTI-")}
    added = []
    for i, finding in enumerate(findings, 1):
        key = f"{finding['check_id']}:{finding.get('explanation', '')}"
        ident = "ABTI-" + hashlib.sha256(key.encode("utf-8")).hexdigest()[:10].upper()
        if ident in known:
            for line_index, line in enumerate(lines):
                if line.startswith(f"| {ident} |"):
                    cells = [cell.strip() for cell in line.strip("|").split("|")]
                    previous_first_last = cells[2]
                    previous_first = previous_first_last.split("/")[0].strip()
                    previous_last = previous_first_last.split("/")[-1].strip()
                    cells[2] = f"{previous_first} / {version}"
                    games = {value.strip() for value in cells[3].split(",") if value.strip()} | set(finding.get("affected_games", []))
                    cells[3] = ", ".join(sorted(games))
                    if previous_last != version:
                        cells[4] = str(int(cells[4]) + int(finding.get("occurrence_count", 0) or 0))
                    else:
                        # Reanalysis of one version is idempotent and can correct a
                        # previously overbroad predicate; recurrence across versions adds counts.
                        cells[4] = str(int(finding.get("occurrence_count", 0) or 0))
                    cells[6] = finding["check_id"]
                    related = sorted(i["improvement_id"] for i in improvements if finding["check_id"] in i.get("related_checks", []))
                    cells[7] = ", ".join(related) or cells[7]
                    cells[11] = finding.get("explanation", "").replace("|", "/")
                    lines[line_index] = "| " + " | ".join(cells) + " |"
                    break
            continue
        related = sorted(i["improvement_id"] for i in improvements if finding["check_id"] in i.get("related_checks", []))
        added.append(f"| {ident} | {finding['check_id']} | {version} | {', '.join(finding.get('affected_games', []))} | {finding.get('occurrence_count', 0)} | {finding['severity']} | {finding['check_id']} | {', '.join(related) or 'N/A'} | Open | Not recorded | Not verified | {finding.get('explanation', '').replace('|', '/')} |")
    lines.extend(added)
    registry.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _validate_improvement(proposal: dict[str, Any]) -> None:
    required_text = ("problem", "root_cause_assessment", "proposed_change", "expected_benefit",
                     "priority", "codex_instruction")
    for key in required_text:
        if not isinstance(proposal.get(key), str) or not proposal[key].strip():
            raise ValueError(f"improvement missing {key}")
    for key in ("related_checks", "evidence", "relevant_files", "affected_functions",
                "required_tests", "acceptance_criteria"):
        if not isinstance(proposal.get(key), list) or not proposal[key]:
            raise ValueError(f"improvement missing non-empty {key}")
    if not all(isinstance(x, str) and x.strip() for x in proposal["relevant_files"]):
        raise ValueError("improvement contains empty source file references")
    if not all(isinstance(x, str) and x.strip() for x in proposal["acceptance_criteria"]):
        raise ValueError("improvement contains empty acceptance criteria")


def _make_config_improvement(finding: dict[str, Any]) -> dict[str, Any]:
    evidence = finding.get("evidence", [])
    mismatches = [item.get("observed_value") for item in evidence]
    problem = "The run is labelled V7.1 but its saved configuration used no V7.1 hybrid profile and the strategic response contract."
    cause = ("Confirmed from config.json and trace evidence: run_gga_benchmark accepted the V7.1 label without deriving the V7.1 hybrid profile; the execution profile was therefore recorded as hybrid_config=null and response_mode=strategic.")
    proposed = ("Resolve V7.1 to hybrid_config=V7.1 and response_mode=v7.1-coaching before profile/model creation; validate model, contract version, enabled V7.1 capabilities, four-game 300-second protocol, seed 67, one run and headless execution before creating the output directory.")
    instruction = ("In gca/gga_benchmark.py::_resolve_version_execution_profile and tools/abti/cli.py::main, derive the V7.1 execution profile from --benchmark-version before gameplay. Reject explicit conflicts with a field-specific SystemExit. Record response_contract_version and validate the same profile in tools/abti/checks.py::_benchmark_config_mismatches. Add tests for automatic resolution, each rejected mismatch, and B-01 detection of the historical null/strategic configuration. Do not edit the historical results.json or scores. Acceptance: a dry-run V7.1 config records V7.1, v7.1-coaching, gca-v7.1-coaching-v1, gpt-6-luna/medium and all protocol values; B-01 fails on the preserved 20261201_1331 run and passes for the resolved profile.")
    proposal = {"improvement_id": "IMP-ABTI-B01-V71-CONFIG", "related_checks": ["B-01"],
        "problem": problem, "root_cause_assessment": cause,
        "evidence": ["data/experiments/V7.1/20261201_1331/config.json: hybrid_config=null, hybrid_response_mode=strategic, response_contract_version absent",
                     "data/experiments/V7.1/20261201_1331/results.json: original per-game scores and aggregate retained"],
        "relevant_files": ["gca/gga_benchmark.py", "tools/abti/cli.py", "tools/abti/checks.py"],
        "affected_functions": ["_resolve_version_execution_profile", "run_gga_benchmark", "_benchmark_config_mismatches"],
        "proposed_change": proposed, "priority": "critical",
        "expected_benefit": "Version labels describe the actual agent, response contract and protocol; invalid historical scores cannot be presented as controlled V7.1 results.",
        "required_tests": ["tests/test_gga.py::test_version_profile_resolves_v71_and_rejects_inconsistent_protocol",
                           "tests/test_abti.py::test_v71_configuration_profile_detects_recorded_strategic_run"],
        "acceptance_criteria": ["Resolved V7.1 configuration matches the declared execution profile before gameplay starts.",
                                "B-01 is FAIL for 20261201_1331 without changing its saved scores.",
                                "B-01 is PASS for a fully matching V7.1 configuration."],
        "root_cause_hypothesis": cause, "codex_instruction": instruction}
    _validate_improvement(proposal)
    return proposal


def _write_reports(root: Path, data: dict[str, Any], *, investigate: bool, model: str,
                   reasoning: str, budget: int, event_index: dict[str, Any],
                   evidence_packages: list[dict[str, Any]]) -> None:
    out = root / "abti"
    out.mkdir(parents=True, exist_ok=True)
    (out / "evidence-index.json").write_text(json.dumps(event_index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "evidence-packages.json").write_text(json.dumps(evidence_packages, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    fails = [r for r in data["checks"] if r["status"] in {"WARNING", "FAIL"}]
    coverage = Counter(r["status"] for r in data["checks"])
    benchmark = data.get("benchmark", {})
    config = data.get("config") or {}
    investigations: dict[str, Any] = data.get("investigation") or {"status": "not_requested", "findings": []}
    if investigate:
        try:
            from tools.codex_session import CodexSession
            evidence_files = []
            for episode in _episodes(root):
                for name in ("trace.jsonl", "decisions.jsonl", "inputs.jsonl", "states.jsonl",
                             "model_requests.jsonl", "model_responses.jsonl", "macros.jsonl", "trace_metrics.json"):
                    candidate = episode / name
                    if candidate.is_file():
                        evidence_files.append(str(candidate.relative_to(ROOT)))
            compact_games = {}
            for game_id, row in data.get("behaviour_by_game", {}).items():
                scores = row.get("score_progression", [])
                if len(scores) > 8:
                    scores = [scores[round(i * (len(scores) - 1) / 7)] for i in range(8)]
                compact_games[game_id] = {"source_episode": row.get("source_episode"),
                    "score_progression_samples": scores,
                    "action_distribution": row.get("action_distribution"),
                    "execution_owners": row.get("execution_owners"),
                    "startup_screenshot_latency_s": row.get("startup_screenshot_latency_s"),
                    "steady_state_screenshot_latency_s": row.get("steady_state_screenshot_latency_s"),
                    "missed_decision_boundaries": row.get("missed_decision_boundaries"),
                    "strategic_guidance": row.get("strategic_guidance"),
                    "inference_lifecycle": row.get("inference_lifecycle", [])[-12:],
                    "screenshot_references": row.get("screenshot_references", [])[:8],
                    "action_effect_history": row.get("action_effect_history", [])[:12]}
            compact_comparisons = [{"reference_label": x.get("reference_label"),
                "classification": x.get("classification"), "compatible": x.get("compatible"),
                "configuration_differences": x.get("configuration_differences"),
                "aggregate_score": x.get("aggregate_score"), "aggregate_delta": x.get("aggregate_delta"),
                "games": x.get("games")} for x in data.get("comparisons", [])]
            def bounded_value(value: Any, depth: int = 0) -> Any:
                if isinstance(value, str):
                    return value[:600]
                if isinstance(value, list):
                    return [bounded_value(item, depth + 1) for item in value[:8]]
                if isinstance(value, dict):
                    if depth >= 3:
                        return "<nested payload omitted>"
                    return {str(key): bounded_value(item, depth + 1)
                            for key, item in list(value.items())[:24]}
                if isinstance(value, (int, float, bool)) or value is None:
                    return value
                return str(value)[:600]
            compact_packages = [{"check_id": x.get("check_id"), "status": x.get("status"),
                "evidence": [{"check_id": e.get("check_id"), "affected_games": e.get("affected_games"),
                    "affected_episodes": e.get("affected_episodes"), "occurrence_count": e.get("occurrence_count"),
                    "observed_value": e.get("observed_value"), "event_ids": e.get("event_ids"),
                    "artifact_references": e.get("artifact_references")} for e in x.get("evidence", [])],
                "episodes": [{"episode_id": ep.get("episode_id"),
                    "artifact_references": ep.get("artifact_references"),
                    "events": [{"event_id": ev.get("event_id"), "sequence": ev.get("sequence"),
                        "event_type": ev.get("event_type"), "elapsed_gameplay_s": ev.get("elapsed_gameplay_s"),
                        "correlations": ev.get("correlations"), "payload": bounded_value(ev.get("payload", {}))}
                        for ev in ep.get("events", [])[:48]]} for ep in x.get("episodes", [])],
                "source_excerpts": x.get("source_excerpts", [])}
                for x in evidence_packages]
            prompt = ("Perform a root-cause investigation of this completed GCA benchmark. This is read-only analysis. "
                "Use only the supplied bounded trace/artifact evidence and source excerpts; do not run gameplay or alter files. "
                "Investigate all four games. Prioritize zero-score games, configuration correctness, critical check failures, "
                "and regressions. For each game inspect representative successful and unsuccessful intervals, nearby screenshots, "
                "evaluator score transitions, inputs, action effects, decisions, and model request/response/proposal correlations. "
                "Follow IDs across observations, requests, responses, proposals, executions and lifecycle events. For each important "
                "finding state observed facts separately from hypotheses, cite repository-relative files and line/function references, "
                "explain the likely cause, and give a minimal correction. If evidence is insufficient, retrieve more evidence from the "
                "provided artifact references before concluding; the focused package includes event windows. Open referenced screenshots "
                "when available. If an artifact path exists but its contents are not included, retrieve that exact file and correlate IDs "
                "before concluding; classify unresolved items as further_investigation and give exact steps. "
                "Do not claim evaluator score is agent-visible. The source tree was dirty for this historical run; source excerpts target "
                "the recorded revision, but its dirty diff was not archived, so identify any source attribution that remains uncertain. "
                "Return concise findings, not a benchmark recap.\n"
                + json.dumps({"benchmark": benchmark, "comparisons": compact_comparisons,
                    "behaviour_by_game": compact_games, "deterministic_findings": fails,
                    "trace_summary": data["trace_summary"], "evidence_files": evidence_files[:64],
                    "bounded_event_index": str((out / "evidence-index.json").relative_to(ROOT)),
                    "focused_evidence_packages": compact_packages,
                    "budget_hint": budget,
                    "required_game_coverage": sorted((benchmark.get("games") or {}).keys()),
                    "source_revision": config.get("source_revision"),
                    "source_tree_dirty": config.get("source_tree_dirty")}, ensure_ascii=False))
            session = CodexSession(root=ROOT, run_dir=out / "investigator", model=model,
                reasoning_effort=reasoning, turn_timeout_s=max(60, budget * 30), record_events=True)
            string_array = {"type": "array", "items": {"type": "string"}, "minItems": 1}
            investigation_schema = {"type": "object", "properties": {
                "findings": {"type": "array", "items": {"type": "object", "properties": {
                    "classification": {"type": "string", "enum": ["confirmed_defect", "suspected_defect",
                        "architectural_weakness", "gameplay_weakness", "performance_anomaly",
                        "optimization_opportunity", "telemetry_deficiency", "further_investigation"]},
                    "title": {"type": "string"}, "evidence": string_array,
                    "confidence": {"type": "number"}, "reproduction": string_array,
                    "recommendation": {"type": "string"}, "root_cause_assessment": {"type": "string"},
                    "files": string_array, "functions": string_array,
                    "related_checks": string_array,
                    "minimal_correction": {"type": "string"}, "tests": string_array,
                    "acceptance_criteria": string_array, "priority": {"type": "string",
                        "enum": ["critical", "high", "medium", "low", "investigate"]}},
                    "required": ["classification", "title", "evidence", "confidence", "reproduction",
                        "recommendation", "root_cause_assessment", "files", "functions", "related_checks", "minimal_correction",
                        "tests", "acceptance_criteria", "priority"], "additionalProperties": False}},
                "summary": {"type": "string"}}, "required": ["findings", "summary"], "additionalProperties": False}
            try:
                investigations = _validate_investigation(session.turn(prompt, investigation_schema,
                    sandbox="read-only"))
            except ValueError as incomplete:
                if budget < 2:
                    raise
                retry = prompt + "\nThe prior structured result was incomplete: " + str(incomplete) + ". Retrieve missing evidence and return a corrected complete result."
                investigations = _validate_investigation(session.turn(retry, investigation_schema,
                    sandbox="read-only"))
            investigations["status"] = "complete"
        except Exception as exc:  # keep benchmark/check artifacts resumable
            investigations = {"status": "failed", "error": f"{type(exc).__name__}: {exc}", "findings": []}
        (out / "investigation.json").write_text(json.dumps(investigations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    data["investigation"] = investigations
    imp = []
    investigation_queue = []
    for row in fails:
        if row["check_id"] == "B-01":
            imp.append(_make_config_improvement(row))
        else:
            investigation_queue.append({"finding_id": row["check_id"],
                "classification": "further_investigation", "problem": row.get("explanation", row["description"]),
                "evidence": row.get("evidence", []),
                "steps": ["Inspect the cited trace interval and adjacent lifecycle events.",
                    "Follow observation, request, proposal, input and execution correlation IDs.",
                    "Inspect the source excerpt for the recorded revision and identify any unarchived dirty-tree uncertainty.",
                    "Classify the outcome as a confirmed defect, performance anomaly, gameplay weakness or missing telemetry before proposing code changes."],
                "priority": "high" if row["status"] == "FAIL" else "medium"})
    for finding in investigations.get("findings", []):
        if finding.get("classification") == "further_investigation":
            investigation_queue.append({"finding_id": finding.get("title"),
                "classification": "further_investigation", "problem": finding.get("title"),
                "evidence": finding.get("evidence", []), "steps": finding.get("reproduction", []),
                "priority": finding.get("priority", "investigate")})
            continue
        proposal = {"improvement_id": "IMP-" + hashlib.sha256(
                json.dumps([finding.get("files"), finding.get("functions"), finding.get("minimal_correction")],
                           sort_keys=True).encode()).hexdigest()[:10].upper(),
            "related_checks": finding["related_checks"], "problem": finding["title"],
            "root_cause_assessment": finding["root_cause_assessment"],
            "evidence": finding["evidence"], "relevant_files": finding["files"],
            "affected_functions": finding["functions"], "proposed_change": finding["minimal_correction"],
            "expected_benefit": finding["recommendation"], "priority": finding["priority"],
            "required_tests": finding["tests"], "acceptance_criteria": finding["acceptance_criteria"],
            "codex_instruction": finding["recommendation"] + " Files: " + ", ".join(finding["files"]) +
                ". Functions: " + ", ".join(finding["functions"]) + ". Regression tests: " +
                "; ".join(finding["tests"]) + ". Acceptance: " + "; ".join(finding["acceptance_criteria"]),
            "improvement_type": finding["classification"], "confidence": finding["confidence"]}
        try:
            _validate_improvement(proposal)
            imp.append(proposal)
        except ValueError as exc:
            investigation_queue.append({"finding_id": finding["title"],
                "classification": "further_investigation", "problem": finding["title"],
                "evidence": finding.get("evidence", []),
                "steps": [f"Complete the missing improvement contract fields: {exc}"],
                "priority": "investigate"})
    score_zero_games = [game_id for game_id, row in (benchmark.get("games") or {}).items()
                        if row.get("normalized_score") == 0]
    for game_id in score_zero_games:
        investigation_queue.append({"finding_id": f"zero-score:{game_id}",
            "classification": "gameplay_weakness_requires_investigation",
            "problem": f"{game_id} completed with normalized score 0.0.",
            "evidence": [f"Evaluator-only benchmark result in {root.name}/results.json",
                f"Trace and screenshot references under episodes/*{game_id}*"],
            "steps": ["Inspect early, middle and final evaluator score samples.",
                "Compare successful and unsuccessful action intervals and screenshots.",
                "Check whether the game was started, controls were effective and score transitions were observed."],
            "priority": "high"})
    unique_improvements: dict[str, dict[str, Any]] = {}
    for proposal in imp:
        key = ",".join(proposal.get("related_checks", [])) or proposal["improvement_id"]
        if key in unique_improvements:
            current = unique_improvements[key]
            current["evidence"] = list(dict.fromkeys([*current["evidence"], *proposal["evidence"]]))
            current["related_checks"] = sorted(set([*current["related_checks"], *proposal["related_checks"]]))
        else:
            unique_improvements[key] = proposal
    imp = list(unique_improvements.values())
    data["improvements"] = imp
    data["investigation_queue"] = investigation_queue
    (out / "improvements.json").write_text(json.dumps(imp, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "investigation-queue.json").write_text(json.dumps(investigation_queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    version = str((data.get("config") or {}).get("benchmark_version") or root.parent.name)
    _update_issue_registry(root, fails, imp, version)
    backlog = REGISTRY_DIR / "improvement-backlog.md"
    backlog_text = backlog.read_text(encoding="utf-8") if backlog.exists() else "# ABTI Improvement Backlog\n\n"
    known_improvements = set(__import__("re").findall(r"IMP-[A-Z0-9]+", backlog_text))
    new_items = [i for i in imp if i["improvement_id"] not in known_improvements]
    if new_items:
        backlog_text += "\n".join(
            f"- **{i['improvement_id']}** ({i.get('priority', 'medium')}): {i.get('proposed_change', i.get('recommendation', 'Review finding'))}"
            for i in new_items) + "\n"
    backlog.write_text(backlog_text, encoding="utf-8")
    (REGISTRY_DIR / "checklist.md").write_text("# ABTI Checklist\n\n" + "\n".join(
        f"- `{r.check_id}` — {r.category}: {r.description}" for r in CHECKS) + "\n", encoding="utf-8")
    capability_rows = []
    for category in (f"F{i}" for i in range(1, 10)):
        group = [row for row in data["checks"] if row["functional_category"] == category]
        statuses = Counter(row["status"] for row in group)
        capability_rows.append(f"- {category}: {dict(statuses) if group else 'N/A'}")
    check_coverage = data.get("check_coverage") or {"registered_checks": len(data.get("checks", [])),
        "effective_checks": sum(coverage.get(status, 0) for status in ("PASS", "WARNING", "FAIL")),
        "applicable_checks": sum(coverage.get(status, 0) for status in
            ("PASS", "WARNING", "FAIL", "INSUFFICIENT_EVIDENCE")), "status_counts": dict(coverage)}
    validity = benchmark.get("configuration_validity", {"valid": None, "classification": "not_checked"})
    summary = ["# ABTI Summary", "", f"- Benchmark status: `{benchmark.get('status', 'historical/unknown')}`",
        f"- Configuration: **{validity.get('classification', 'not_checked')}**; version-comparison eligible: `{validity.get('version_comparison_eligible', 'N/A')}`",
        f"- Aggregate normalized score (preserved recorded result): `{benchmark.get('aggregate_score', 'N/A')}`",
        f"- Checklist coverage: `{check_coverage.get('effective_checks', 0)}/{check_coverage.get('registered_checks', len(CHECKS))}` checks evaluated; `{check_coverage.get('applicable_checks', 0)}` applicable; statuses `{dict(coverage)}`",
        f"- Deterministic findings: `{len(fails)}`", f"- Investigation: `{investigations.get('status')}`",
        "", "## Performance summary", "",
        f"- Episodes: `{(benchmark.get('aggregate_metrics') or {}).get('episodes', 'N/A')}`; duration: `{(benchmark.get('aggregate_metrics') or {}).get('duration_s', 'N/A')} s`",
        f"- Model calls/tokens: `{(benchmark.get('aggregate_metrics') or {}).get('model_calls', 'N/A')}` / `{(benchmark.get('aggregate_metrics') or {}).get('tokens', {}).get('total_tokens', 'N/A')}`",
        f"- Execution errors / decision timeouts: `{(benchmark.get('aggregate_metrics') or {}).get('execution_errors', 'N/A')}` / `{(benchmark.get('aggregate_metrics') or {}).get('decision_timeouts', 'N/A')}`",
        "", "## Critical findings", "",
        *(f"- **{r['check_id']} {r['status']}** — {r.get('explanation', r['description'])}" for r in fails if r.get("severity") == "critical" or r["status"] == "FAIL"),
        "", "## F1–F9 capability assessment", "",
        *capability_rows, "", "## Recommended next activities", "",
        *(f"- {i.get('proposed_change', i.get('recommendation', 'Review finding'))}" for i in imp[:10]),
        *(f"- Investigate: {i['problem']}" for i in investigation_queue[:10]),
        "", "## Evidence limits", "", "Semantic gameplay correctness is not inferred by deterministic checks when required evidence is absent."]
    (out / "abti-summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    config = benchmark.get("config") or {}
    md = ["# Benchmark Report", "", "## Effective configuration", "",
        "| Field | Value |", "|---|---|"]
    for key in ("benchmark_version", "agent", "hybrid_config", "hybrid_response_mode",
                "response_contract_version", "model",
                "reasoning_effort", "backend", "duration_s_per_game", "games", "runs", "seed", "headless"):
        md.append(f"| {key} | {json.dumps(config.get(key, 'N/A'), ensure_ascii=False)} |")
    md.append(f"| Aggregate normalized score | {benchmark.get('aggregate_score', 'N/A')} |")
    md += [f"| Configuration validity | {validity.get('classification')} |", "",
        "## Per-game results", "", "| Game | Status | Raw score | Normalized score | Duration (s) | Model calls | Errors | Decision timeouts |", "|---|---|---:|---:|---:|---:|---:|---:|"]
    for game_id, row in (benchmark.get("games") or {}).items():
        md.append("| " + " | ".join(str(row.get(key, "N/A")) for key in
            ("game_id", "status", "raw_score", "normalized_score", "duration_s", "model_calls", "execution_errors", "decision_timeouts")) + " |")
    aggregate = benchmark.get("aggregate_metrics") or {}
    md += ["", "## Aggregate latency and workload", "",
        "| Metric | Count | Mean (s) | P95 (s) |", "|---|---:|---:|---:|"]
    for key, metric in (aggregate.get("latency_s") or {}).items():
        md.append(f"| {key} | {metric.get('count', 'N/A')} | {metric.get('mean', 'N/A')} | {metric.get('p95', 'N/A')} |")
    md += [f"", f"Model calls: `{aggregate.get('model_calls', 'N/A')}`; token usage: `{json.dumps(aggregate.get('tokens', {}), sort_keys=True)}`.",
        "", "## Historical comparisons", "", "| Reference label | Classification | Compatible protocol | Aggregate score | Delta | Configuration differences |", "|---|---|---:|---:|---:|---|"]
    for comparison in data.get("comparisons", []):
        md.append(f"| {comparison.get('reference_label', 'unknown')} | {comparison.get('classification')} | {comparison.get('compatible')} | {comparison.get('aggregate_score')} | {comparison.get('aggregate_delta')} | `{json.dumps(comparison.get('configuration_differences', {}), ensure_ascii=False)}` |")
    md += ["", "Invalid runs are retained as historical artifacts and scores, but are excluded from controlled version comparisons."]
    (out / "benchmark-report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    package_by_check = {package["check_id"]: package for package in evidence_packages}
    trace_lines = ["# Trace Analysis", "", f"Effective coverage: {check_coverage.get('effective_checks', 0)}/{check_coverage.get('registered_checks', len(CHECKS))} registered checks; {check_coverage.get('applicable_checks', 0)} applicable.", ""]
    for severity in ("critical", "high", "medium", "low"):
        grouped = [r for r in data["checks"] if r["severity"] == severity]
        if not grouped:
            continue
        trace_lines += [f"## {severity.title()} severity", ""]
        for check in grouped:
            trace_lines += [f"### {check['check_id']} — {check['description']} ({check['status']})", "",
                f"Expected: {check['expected_behaviour']}", "",
                f"Finding class: `{check.get('finding_class')}`; occurrences: `{check.get('occurrence_count')}`; games: `{', '.join(check.get('affected_games', [])) or 'N/A'}`.", "",
                f"Explanation: {check.get('explanation', '')}", ""]
            for evidence in check.get("evidence", []):
                trace_lines.append(f"Evidence: `{evidence.get('event_ids', [])}` at `{evidence.get('timestamps', [])}` in `{evidence.get('artifact_references', [])}`; observed `{evidence.get('observed_value')}`.")
                trace_lines.append("")
            excerpts = package_by_check.get(check["check_id"], {}).get("source_excerpts", [])
            for excerpt in excerpts:
                trace_lines.append(f"Source: `{excerpt['file']}:{excerpt['line_start']}` at recorded revision `{excerpt.get('source_revision')}` (dirty source tree: `{excerpt.get('source_tree_dirty')}`).")
                trace_lines.append("")
    trace_lines += ["## Intelligent investigation", "", json.dumps(investigations, indent=2, ensure_ascii=False)]
    (out / "trace-analysis.md").write_text("\n".join(trace_lines) + "\n", encoding="utf-8")
    improvement_lines = ["# Improvements", "", "## Actionable improvements", ""]
    if imp:
        for item in imp:
            improvement_lines += [f"### {item['improvement_id']} — {item['problem']}", "",
                f"Priority: **{item['priority']}**; expected benefit: {item['expected_benefit']}", "",
                f"Related findings: {', '.join(item['related_checks'])}", "",
                f"Root-cause assessment: {item['root_cause_assessment']}", "",
                f"Evidence: {json.dumps(item['evidence'], ensure_ascii=False)}", "",
                f"Files/functions: {', '.join(item['relevant_files'])} — {', '.join(item['affected_functions'])}", "",
                f"Proposed code change: {item['proposed_change']}", "",
                f"Regression tests: {json.dumps(item['required_tests'], ensure_ascii=False)}", "",
                f"Acceptance criteria: {json.dumps(item['acceptance_criteria'], ensure_ascii=False)}", "",
                "Complete Codex instruction:", "", item["codex_instruction"], ""]
    else:
        improvement_lines.append("No finding currently meets the actionable improvement contract.")
    improvement_lines += ["", "## Findings requiring further investigation", ""]
    if investigation_queue:
        improvement_lines += [f"### {item['finding_id']} — {item['problem']}" for item in investigation_queue]
        for item in investigation_queue:
            improvement_lines += ["", f"Classification: `{item['classification']}`; priority: `{item['priority']}`.",
                f"Evidence: {json.dumps(item.get('evidence', []), ensure_ascii=False)}", "",
                "Investigation steps:", "", *[f"- {step}" for step in item.get("steps", [])], ""]
    else:
        improvement_lines.append("No open investigation items.")
    (out / "improvements.md").write_text("\n".join(improvement_lines) + "\n", encoding="utf-8")
    (out / "analysis.json").write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    _copy_git_trackable_reports(root, out)


def _copy_git_trackable_reports(root: Path, report_dir: Path) -> Path:
    """Mirror the four Markdown reports at the repository-level run location."""
    destination = ROOT / "abti" / root.name
    destination.mkdir(parents=True, exist_ok=True)
    for name in ("abti-summary.md", "benchmark-report.md", "trace-analysis.md", "improvements.md"):
        (destination / name).write_bytes((report_dir / name).read_bytes())
    return destination


def analyse_artifacts(root: Path, *, selected: set[str] | None = None, investigate: bool = False,
                      model: str = "gpt-6-luna", reasoning: str = "medium", budget: int = 12,
                      references: list[Path] | None = None) -> dict[str, Any]:
    root = Path(root).resolve()
    config, results = _read_json(root / "config.json"), _read_json(root / "results.json")
    episode_checks: list[CheckResult] = []
    malformed: dict[str, list[str]] = {}
    event_count = 0
    episode_event_sets: dict[Path, list[dict[str, Any]]] = {}
    for episode in _episodes(root):
        events, bad = _load_trace(episode)
        episode_event_sets[episode] = events
        event_count += len(events)
        if bad:
            malformed[episode.name] = bad
        game_id = next((str(e.get("game_id")) for e in events if e.get("game_id")), episode.name.rsplit("_", 1)[-1])
        episode_checks.extend(run_checks(events, game_id=game_id, episode_id=episode.name,
            artifact=str(episode.relative_to(root) / "trace.jsonl") if episode != root else "trace.jsonl",
            selected=selected, config=config, artifact_root=episode,
            benchmark_results=results))
    checks = _aggregate_check_rows(episode_checks, selected)
    status_counts = Counter(row["status"] for row in checks)
    check_coverage = {"registered_checks": len(CHECKS), "effective_checks": sum(
        status_counts.get(status, 0) for status in ("PASS", "WARNING", "FAIL")),
        "applicable_checks": sum(status_counts.get(status, 0) for status in
            ("PASS", "WARNING", "FAIL", "INSUFFICIENT_EVIDENCE")),
        "status_counts": dict(status_counts)}
    benchmark = _benchmark_summary(results)
    configuration_mismatches = _configuration_mismatches(config or results.get("config", {}))
    benchmark["configuration_validity"] = {
        "valid": not configuration_mismatches,
        "classification": "valid" if not configuration_mismatches else "configuration_invalid",
        "mismatches": configuration_mismatches,
        "version_comparison_eligible": not configuration_mismatches,
    }
    behaviour_by_game = _behaviour_summary(episode_event_sets, root)
    evidence_packages = _evidence_packages(root, checks, episode_event_sets)
    references = [Path(p) for p in (references or []) if Path(p).resolve() != root]
    data = {"schema_version": 1, "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_revision": _git_revision(), "artifact_directory": str(root), "config": config,
        "benchmark": benchmark, "checks": checks, "check_coverage": check_coverage,
        "trace_summary": {"episodes": len(_episodes(root)),
            "events": event_count, "malformed_lines": malformed},
        "behaviour_by_game": behaviour_by_game,
        "comparisons": _compare({"benchmark": results, "config": config,
            "behaviour_by_game": behaviour_by_game,
            "configuration_mismatches": configuration_mismatches}, references or [])}
    _write_reports(root, data, investigate=investigate, model=model, reasoning=reasoning,
                   budget=budget, event_index=_event_index(root, episode_event_sets),
                   evidence_packages=evidence_packages)
    return data


def regenerate_reports(root: Path) -> dict[str, Any]:
    """Rebuild Markdown from saved structured analysis without gameplay or inference."""
    root = Path(root).resolve()
    path = root / "abti" / "analysis.json"
    if not path.is_file():
        raise FileNotFoundError(f"saved ABTI analysis is missing: {path}")
    data = _read_json(path)
    index_path = root / "abti" / "evidence-index.json"
    event_index = _read_json(index_path) if index_path.is_file() else {"schema_version": 1, "episodes": {}}
    package_path = root / "abti" / "evidence-packages.json"
    try:
        packages = json.loads(package_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        packages = []
    _write_reports(root, data, investigate=False, model="gpt-6-luna", reasoning="medium",
                   budget=0, event_index=event_index, evidence_packages=packages)
    return data
