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
            "reasoning_effort", "model_thinking", "model_profile_path", "model_endpoint", "benchmark_version",
            "source_revision", "enabled_capabilities", "headless") if key in config}, "games": games}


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
            "affected_games": sorted({g for row in rows for g in row.affected_games}),
            "affected_episodes": sorted({e for row in rows for e in row.affected_episodes}),
            "occurrence_count": sum(r.occurrence_count for r in rows),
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
        games = {r.get("game_id"): r for run in result.get("runs", []) for r in run.get("games", [])}
        score = result.get("aggregate_score")
        compatible = result.get("config", {}).get("duration_s_per_game") == current.get("config", {}).get("duration_s_per_game")
        reference_events = {episode: _load_trace(episode)[0] for episode in _episodes(path)}
        reference_behaviour = _behaviour_summary(reference_events, path)
        current_behaviour = current.get("behaviour_by_game", {})
        comparisons.append({"reference": str(path), "compatible_duration": compatible,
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
        for event in events:
            kind, payload = str(event.get("event_type", "")), event.get("payload") or {}
            elapsed = event.get("elapsed_gameplay_s")
            if kind == "evaluator.score" and isinstance(payload.get("score"), (int, float)):
                scores.append({"elapsed_s": elapsed, "score": payload["score"], "event_id": event.get("event_id")})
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
        output[game] = {"source_episode": str(episode.relative_to(root)), "score_progression": scores[:2000],
            "action_distribution": dict(actions), "action_duration_mean_s": sum(holds) / len(holds) if holds else None,
            "dispatched_input_events": dict(dispatched),
            "execution_owners": dict(owners), "strategy_events": dict(strategy),
            "controller_macro_lifecycle": dict(lifecycle), "reward_samples": len(reward_values),
            "reward_mean": sum(reward_values) / len(reward_values) if reward_values else None}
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
    source_map = {"F6-04": [("harnesses/macros.py", "def compile_typed_macro"),
                            ("harnesses/macros.py", "def _validate_macro_command")],
                  "F7-02": [("gca/gga_benchmark.py", "runtime.missed_decision_boundaries")],
                  "M-03": [("harnesses/vlm/harness.py", "finish_reason = trace.get")],
                  "M-04": [("gca/gga_benchmark.py", "model.inference_lifecycle")]}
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
        for relative, needle in source_map.get(check["check_id"], []):
            source_path = ROOT / relative
            if not source_path.is_file():
                continue
            source_lines = source_path.read_text(encoding="utf-8", errors="replace").splitlines()
            line = next((i for i, text in enumerate(source_lines) if needle in text), None)
            if line is not None:
                start, end = max(0, line - 10), min(len(source_lines), line + 22)
                excerpt = {"file": relative, "line_start": start + 1,
                    "lines": "\n".join(source_lines[start:end])}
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
        for field in ("classification", "title", "recommendation"):
            if not isinstance(finding.get(field), str) or not finding[field].strip():
                raise ValueError(f"investigation finding {index} is missing {field}")
        for field in ("evidence", "reproduction"):
            if not isinstance(finding.get(field), list) or not all(isinstance(x, str) for x in finding[field]):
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
            prompt = ("Inspect this GCA benchmark as a gameplay-systems investigator. Use the event-level "
                "evidence packages included below directly; workspace shell tools may be unavailable. "
                "read-only artifacts and separate observations from hypotheses. Check deterministic critical findings, "
                "major score regressions and improvements, score-stagnant periods, repeated actions/strategies, "
                "deaths/restarts/recovery, contradictory assessments, accepted-but-ineffective guidance, rejected "
                "macros/controllers, ownership changes, reward/learning alignment, latency/resource outliers, and "
                "representative successful and unsuccessful intervals. Give correlation IDs, event times, screenshot "
                "references, actual input sequences, request/response artifacts, evaluator scores, and reproduction steps. "
                "Classify each finding as confirmed defect, suspected defect, architectural weakness, gameplay intelligence "
                "gap, performance regression, optimization opportunity, or telemetry deficiency. Follow correlation IDs "
                "through adjacent events already included in each bounded package. Return JSON matching the schema.\n"
                + json.dumps({"benchmark": benchmark, "comparisons": data.get("comparisons"),
                    "behaviour_by_game": data.get("behaviour_by_game"), "deterministic_findings": fails,
                    "trace_summary": data["trace_summary"], "evidence_files": evidence_files[:64],
                    "bounded_event_index": str((out / "evidence-index.json").relative_to(ROOT)),
                    "focused_evidence_packages": evidence_packages,
                    "budget_hint": budget}, ensure_ascii=False))
            session = CodexSession(root=ROOT, run_dir=out / "investigator", model=model,
                reasoning_effort=reasoning, turn_timeout_s=max(60, budget * 30), record_events=True)
            investigations = _validate_investigation(session.turn(prompt, {"type": "object", "properties": {
                "findings": {"type": "array", "items": {"type": "object", "properties": {
                    "classification": {"type": "string"}, "title": {"type": "string"},
                    "evidence": {"type": "array", "items": {"type": "string"}},
                    "confidence": {"type": "number"}, "reproduction": {"type": "array", "items": {"type": "string"}},
                    "recommendation": {"type": "string"}}, "required": ["classification", "title", "evidence", "confidence", "reproduction", "recommendation"], "additionalProperties": False}},
                "summary": {"type": "string"}}, "required": ["findings", "summary"], "additionalProperties": False}, sandbox="read-only"))
            investigations["status"] = "complete"
        except Exception as exc:  # keep benchmark/check artifacts resumable
            investigations = {"status": "failed", "error": f"{type(exc).__name__}: {exc}", "findings": []}
        (out / "investigation.json").write_text(json.dumps(investigations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    data["investigation"] = investigations
    imp = []
    for row in fails:
        source_by_check = {"M-03": "harnesses/vlm/", "M-04": "catalog/models/ and harnesses/vlm/",
                           "F5-06": "harnesses/hybrid.py", "F7-02": "gca/gga_benchmark.py",
                           "F7-03": "gca/gga_benchmark.py", "F7-04": "gca/gga_benchmark.py",
                           "F7-05": "gca/gga_benchmark.py", "F6-04": "harnesses/macros.py",
                           "T-01": "tools/trace/writer.py", "T-02": "tools/trace/writer.py",
                           "T-03": "tools/trace/writer.py", "T-04": "tools/trace/writer.py",
                           "T-07": "tools/trace/writer.py"}
        proposal_text = f"Inspect {source_by_check.get(row['check_id'], 'the relevant F1-F9 harness subsystem')} and implement a focused correction for {row['check_id']}; add a regression test that reproduces the evidence."
        proposal = {"related_checks": [row["check_id"]],
            "problem": row.get("explanation", row["description"]), "evidence": row.get("evidence", []),
            "root_cause_hypothesis": "Validate during implementation; deterministic evidence alone does not establish root cause.",
            "proposed_change": proposal_text, "relevant_files": [source_by_check.get(row["check_id"], "harnesses/")],
            "affected_functions": [row.get("functional_category")], "expected_benefit": "Improve measured trace correctness or expose the missing evidence without changing gameplay policy semantics.",
            "effort": "small" if row["check_id"].startswith("T-") else "medium",
            "dependencies": [], "regression_risks": ["Changes to event lifecycle or timing can alter trace interpretation."],
            "required_tests": [f"Add a synthetic trace regression test for {row['check_id']}.", "Run the focused benchmark and trace test suites."],
            "validation_experiment": "Reanalyse the affected historical episode, then compare a controlled four-game run.",
            "acceptance_criteria": [f"The reproduced {row['check_id']} finding is resolved or accurately classified as insufficient evidence.", "No trace drops or benchmark scoring regressions."],
            "priority": "high" if row["status"] == "FAIL" else "medium", "confidence": 0.5,
            "improvement_type": "immediate_bug_fix" if row["status"] == "FAIL" else "functional_capability"}
        stable = json.dumps([proposal["related_checks"], proposal["problem"], proposal["proposed_change"]], sort_keys=True)
        proposal["improvement_id"] = "IMP-" + hashlib.sha256(stable.encode("utf-8")).hexdigest()[:10].upper()
        imp.append(proposal)
    for finding in investigations.get("findings", []):
        proposal = {"related_checks": [], **finding}
        proposal.update({"improvement_type": finding.get("classification", "optimization_opportunity"),
            "problem": finding.get("title"), "proposed_change": finding.get("recommendation"),
            "relevant_files": finding.get("files", []), "affected_functions": finding.get("functions", []),
            "expected_benefit": finding.get("expected_benefit", "Improve gameplay or reliability as validated by the proposed experiment."),
            "effort": finding.get("effort", "medium"), "dependencies": finding.get("dependencies", []),
            "regression_risks": finding.get("risks", []), "required_tests": finding.get("tests", []),
            "validation_experiment": finding.get("experiment", "Compare against the compatible previous benchmark."),
            "acceptance_criteria": finding.get("acceptance_criteria", []),
            "priority": finding.get("priority", "review")})
        stable = json.dumps([proposal["related_checks"], proposal.get("title"), proposal.get("recommendation")], sort_keys=True)
        proposal["improvement_id"] = "IMP-" + hashlib.sha256(stable.encode("utf-8")).hexdigest()[:10].upper()
        imp.append(proposal)
    (out / "improvements.json").write_text(json.dumps(imp, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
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
    summary = ["# ABTI Summary", "", f"- Benchmark status: `{benchmark.get('status', 'historical/unknown')}`",
        f"- Aggregate normalized score: `{benchmark.get('aggregate_score', 'N/A')}`",
        f"- Checks: {dict(coverage)}", f"- Deterministic findings: {len(fails)}",
        f"- Investigation: `{investigations.get('status')}`", "", "## F1–F9 capability assessment", "",
        *capability_rows, "", "## Recommended next activities", "",
        *(f"- {i.get('proposed_change', i.get('recommendation', 'Review finding'))}" for i in imp[:10]),
        "", "## Evidence limits", "", "Semantic gameplay correctness is not inferred by deterministic checks when required evidence is absent."]
    (out / "abti-summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    (out / "benchmark-report.md").write_text("# Benchmark Report\n\n```json\n" + json.dumps(benchmark, indent=2) + "\n```\n\n## Comparisons\n\n```json\n" + json.dumps(data.get("comparisons", []), indent=2) + "\n```\n", encoding="utf-8")
    (out / "trace-analysis.md").write_text("# Trace Analysis\n\n" + "\n".join(
        f"- **{r['check_id']} {r['status']} ({r['severity']}, {r['finding_class']})** — {r['description']}; "
        f"occurrences={r['occurrence_count']}; games={','.join(r['affected_games']) or 'N/A'}"
        for r in data["checks"]) + "\n\n## Intelligent investigation\n\n" + json.dumps(investigations, indent=2) + "\n", encoding="utf-8")
    (out / "improvements.md").write_text("# Improvements\n\n" + "\n".join(
        f"## {i['improvement_id']} — {i.get('title', i.get('proposed_change', i.get('recommendation', 'Review finding')))}\n\n"
        f"Priority: {i.get('priority', 'review')} · Confidence: {i.get('confidence', 'N/A')} · Effort: {i.get('effort', 'N/A')}\n\n"
        f"Problem: {i.get('problem', '')}\n\nRoot cause hypothesis: {i.get('root_cause_hypothesis', 'Investigate from cited evidence.')}\n\n"
        f"Implementation: {i.get('proposed_change', i.get('recommendation', 'Review finding'))}\n\n"
        f"Files: {', '.join(i.get('relevant_files', []))}\n\nTests: {json.dumps(i.get('required_tests', []), ensure_ascii=False)}\n\n"
        f"Experiment: {i.get('validation_experiment', 'N/A')}\n\nAcceptance: {json.dumps(i.get('acceptance_criteria', []), ensure_ascii=False)}\n\n"
        f"Codex instruction: Inspect {', '.join(i.get('relevant_files', []))}; reproduce the cited behavior, implement only the proposed correction, add the required regression tests, and report the measured acceptance criteria.\n\n"
        f"Evidence: {json.dumps(i.get('evidence', []), ensure_ascii=False)}\n" for i in imp) + "\n", encoding="utf-8")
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
            selected=selected, config=config))
    checks = _aggregate_check_rows(episode_checks, selected)
    benchmark = _benchmark_summary(results)
    behaviour_by_game = _behaviour_summary(episode_event_sets, root)
    evidence_packages = _evidence_packages(root, checks, episode_event_sets)
    data = {"schema_version": 1, "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_revision": _git_revision(), "artifact_directory": str(root), "config": config,
        "benchmark": benchmark, "checks": checks, "trace_summary": {"episodes": len(_episodes(root)),
            "events": event_count, "malformed_lines": malformed},
        "behaviour_by_game": behaviour_by_game,
        "comparisons": _compare({"benchmark": results, "config": config,
            "behaviour_by_game": behaviour_by_game}, references or [])}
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
