"""Compact benchmark artifact analysis and one Codex investigation pass."""
from __future__ import annotations

import json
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

ROOT = Path(__file__).resolve().parents[2]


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


def _metrics(results: dict[str, Any]) -> dict[str, Any]:
    metrics = results.get("metrics")
    if isinstance(metrics, dict) and metrics: return metrics
    rows = list(_result_games(results).values())
    return {"model_calls": sum(int(r.get("model_calls", 0) or 0) for r in rows),
        "execution_errors": sum(int(r.get("execution_errors", r.get("action_failures", 0)) or 0) for r in rows),
        "decision_timeouts": sum(int(r.get("decision_timeouts", 0) or 0) for r in rows),
        "episodes": len(rows), "duration_s": sum(float(r.get("duration_s", 0) or 0) for r in rows)}


def _reference_info(results: dict[str, Any], config: dict[str, Any], references: list[Path]) -> list[dict[str, Any]]:
    current_protocol = (config.get("duration_s_per_game"), tuple(config.get("games") or []), config.get("runs"), config.get("seed"))
    current_invalid = bool(_profile_mismatches(config))
    current_games = _result_games(results)
    output = []
    for path in references:
        old = _read_results(path)
        old_config = old.get("config") or _read_json(path / "config.json")
        old_protocol = (old_config.get("duration_s_per_game"), tuple(old_config.get("games") or []), old_config.get("runs"), old_config.get("seed"))
        protocol_same = current_protocol == old_protocol
        expected = protocol_same and not current_invalid and not _profile_mismatches(old_config)
        old_games = _result_games(old)
        output.append({"path": str(path), "reference_label": old_config.get("benchmark_version") or path.parent.name,
            "compatible": expected, "expected_compatible": expected,
            "classification": "controlled_comparison" if expected else "invalid_current_configuration" if current_invalid else "historical_context",
            "aggregate_score": old.get("aggregate_score"),
            "aggregate_delta": results.get("aggregate_score") - old["aggregate_score"] if isinstance(results.get("aggregate_score"),(int,float)) and isinstance(old.get("aggregate_score"),(int,float)) else None,
            "games": {game: {"current": current_games.get(game, {}).get("normalized_score"), "reference": old_games.get(game, {}).get("normalized_score")} for game in OFFICIAL_GAME_ORDER}})
    return output


def _summarize_trace(events_by_episode: dict[str, list[dict[str, Any]]], malformed: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
    total = 0
    games = {}
    all_lifecycle_seconds: dict[str, float] = {}
    total_lifecycle_transitions = total_lifecycle_rejections = total_repeated_rejections = 0
    for episode, events in events_by_episode.items():
        total += len(events)
        game = next((str(e.get("game_id")) for e in events if e.get("game_id")), episode.rsplit("_",1)[-1])
        scores, actions, durations, inference = [], {}, [], []
        lifecycle_seconds: dict[str, float] = {}
        rejection_records: dict[str, dict[str, Any]] = {}
        lifecycle_transitions = 0
        last_lifecycle_state = None
        last_lifecycle_t = None
        for event in events:
            p = event.get("payload") if isinstance(event.get("payload"),dict) else {}
            kind = event.get("event_type")
            if kind == "evaluator.score":
                reading = p.get("reading") if isinstance(p.get("reading"),dict) else {}
                value = reading.get("value", p.get("best"))
                if isinstance(value,(int,float)):
                    scores.append({"elapsed_s": event.get("elapsed_gameplay_s"), "score": value, "best": p.get("best"), "event_id": event.get("event_id"), "visibility":"evaluator_only"})
            elif kind == "action.execution":
                action = p.get("action") if isinstance(p.get("action"),dict) else {}
                key = str(action.get("action",p.get("action_type","unknown")))
                actions[key] = actions.get(key,0)+1
                if isinstance(action.get("duration"),(int,float)): durations.append(float(action["duration"]))
            elif kind == "model.inference_lifecycle":
                inference.append({"state":p.get("state"),"latency_s":p.get("latency_s")})
            elif kind == "agent.decision":
                hybrid = p.get("hybrid") if isinstance(p.get("hybrid"), dict) else {}
                lifecycle = hybrid.get("lifecycle") if isinstance(hybrid.get("lifecycle"), dict) else {}
                state = lifecycle.get("state")
                elapsed = event.get("elapsed_gameplay_s")
                if state and isinstance(elapsed, (int, float)):
                    if lifecycle.get("transition"):
                        lifecycle_transitions += 1
                    if last_lifecycle_state is not None and last_lifecycle_t is not None:
                        delta = max(0.0, float(elapsed) - float(last_lifecycle_t))
                        lifecycle_seconds[last_lifecycle_state] = lifecycle_seconds.get(last_lifecycle_state, 0.0) + delta
                    last_lifecycle_state, last_lifecycle_t = str(state), float(elapsed)
                for rejection in hybrid.get("action_rejections", ()):
                    if not isinstance(rejection, dict):
                        continue
                    ident = "|".join(str(rejection.get(key, "")) for key in
                                     ("observation_id", "candidate_id", "scene_id", "text"))
                    rejection_records[ident] = rejection
        for state, seconds in lifecycle_seconds.items():
            all_lifecycle_seconds[state] = all_lifecycle_seconds.get(state, 0.0) + seconds
        total_lifecycle_transitions += lifecycle_transitions
        total_lifecycle_rejections += len(rejection_records)
        total_repeated_rejections += sum(max(0, int(item.get("count", 1)) - 1)
                                         for item in rejection_records.values())
        games[game] = {"episode_id":episode,"events":len(events),"score_progression":scores,"action_distribution":actions,
            "action_duration_mean_s":statistics.fmean(durations) if durations else None,"inference_lifecycle":inference,
            "lifecycle_state_seconds":lifecycle_seconds,"lifecycle_transitions":lifecycle_transitions,
            "action_rejections":len(rejection_records),
            "repeated_rejected_actions":sum(max(0, int(item.get("count", 1)) - 1)
                                             for item in rejection_records.values())}
    return {"episodes":len(events_by_episode),"events":total,"malformed_lines":malformed,
        "v81_observability":{"lifecycle_state_seconds":all_lifecycle_seconds,
            "lifecycle_transitions":total_lifecycle_transitions,
            "action_rejections":total_lifecycle_rejections,
            "repeated_rejected_actions":total_repeated_rejections}}, games


def _benchmark_report(data: dict[str, Any]) -> str:
    benchmark, config, metrics = data["benchmark"], data["benchmark"]["config"], data["benchmark"]["metrics"]
    lines = ["# Benchmark Report", "", "## Configuration", "", f"- Validity: **{data['configuration_validity']}**",
        f"- Version / run: `{config.get('benchmark_version')}` / `{config.get('run_id')}`",
        f"- Games / duration / runs / seed / headless: `{config.get('games')}` / `{config.get('duration_s_per_game')}s` / `{config.get('runs')}` / `{config.get('seed')}` / `{config.get('headless')}`",
        f"- Execution profile: `{config.get('hybrid_config') or config.get('agent')}` / `{config.get('hybrid_response_mode') or 'N/A'}`",
        f"- Model: `{config.get('model')}` / `{config.get('reasoning_effort') or config.get('model_thinking')}`; backend `{config.get('backend')}`",
        f"- Source revision: `{config.get('source_revision') or 'N/A'}`", "", "## Scores", "",
        "| Game | Status | Raw | Normalized | Duration (s) | Model calls | Errors | Timeouts |", "|---|---|---:|---:|---:|---:|---:|---:|"]
    for game in OFFICIAL_GAME_ORDER:
        row = benchmark["games"].get(game,{})
        lines.append(f"| {game} | {row.get('status','missing')} | {row.get('raw_score','N/A')} | {row.get('normalized_score','N/A')} | {row.get('duration_s','N/A')} | {row.get('model_calls','N/A')} | {row.get('execution_errors',0)} | {row.get('decision_timeouts',0)} |")
    observability = data.get("trace_summary", {}).get("v81_observability", {})
    lines += ["", "## Visual lifecycle and rejection feedback", "",
        f"- Lifecycle state time (decision-sampled): `{json.dumps(observability.get('lifecycle_state_seconds', {}), sort_keys=True)}` s",
        f"- Lifecycle transitions: `{observability.get('lifecycle_transitions', 0)}`",
        f"- Confirmed action rejections: `{observability.get('action_rejections', 0)}`",
        f"- Repeated rejected-target actions: `{observability.get('repeated_rejected_actions', 0)}`"]
    lines += ["", f"Official aggregate: **{benchmark.get('aggregate_score','N/A')}**; scoring coverage `{benchmark.get('scoring_coverage','N/A')}`.", "",
        "## Performance and inference", "", "| Metric | Value |", "|---|---|"]
    for key in ("latency_s","effective_actions","effective_actions_per_s","model_calls","tokens","execution_errors","decision_timeouts","episodes","duration_s"):
        if key in metrics: lines.append(f"| {key} | `{json.dumps(metrics[key],sort_keys=True) if isinstance(metrics[key],(dict,list)) else metrics[key]}` |")
    lines += ["", "## Historical comparisons", "", "| Reference | Classification | Compatible | Aggregate | Delta |", "|---|---|---:|---:|---:|"]
    for ref in data["references"]:
        lines.append(f"| {ref['reference_label']} | {ref['classification']} | {ref['compatible']} | {ref.get('aggregate_score','N/A')} | {ref.get('aggregate_delta','N/A')} |")
    if not data["references"]: lines.append("| None selected | N/A | N/A | N/A | N/A |")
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
    episode_dirs = [path.resolve() for path in (root / "episodes").iterdir()
                    if path.is_dir()] if (root / "episodes").is_dir() else []
    episode_inventory: dict[str, dict[str, Any]] = {}
    for game in games:
        episode = next((path for path in episode_dirs if path.name.endswith(f"_{game}")), None)
        if episode is None:
            current_missing.append(f"{root}/episodes/*_{game}")
            continue
        required = ("trace.jsonl", "observations.jsonl", "inputs.jsonl",
                    "model_requests.jsonl", "model_responses.jsonl", "video.webm")
        available = {name: require(episode / name, current=True) for name in required}
        screenshots = sorted((episode / "screenshots").glob("*.png")) if (episode / "screenshots").is_dir() else []
        screenshot_ok = bool(screenshots) and _path_readable(screenshots[0])
        if not screenshot_ok:
            missing.append(str((episode / "screenshots").resolve()))
            current_missing.append(str((episode / "screenshots").resolve()))
        episode_inventory[game] = {
            "directory": str(episode), "files": available,
            "screenshots": len(screenshots), "screenshot_readable": screenshot_ok,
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
    failure_reason = response.get("failure_reason")
    if status == "failed" and not failure_reason:
        failure_reason = "Codex did not produce verifiable artifact-backed findings."
    return {
        "status": status, "artifact_access": access, "inspected_games": inspected,
        "evidence_references": evidence, "evidence_limitations": list(dict.fromkeys(limitations)),
        "failure_reason": failure_reason if status == "failed" else None,
        "duration_s": round(duration_s, 3), "token_usage": token_usage,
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
                "trace_analysis":{"type":"string"}, "improvements":{"type":"string"},
                "quality_notes":{"type":"string"}},
            "required":["status","inspected_games","evidence_limitations","failure_reason",
                "evidence_references","trace_analysis","improvements","quality_notes"],
            "additionalProperties":False}
        prompt = f"""Read-only investigation of a completed GCA benchmark. Do not modify source/artifacts and do not run gameplay.
Absolute paths and preflight: {json.dumps(investigation_context,ensure_ascii=False)}
Use the repository root as the working directory. Read the artifact directory and every listed historical reference directly using absolute paths. For each game, inspect bounded trace windows, screenshots/recordings, model requests/responses, actual inputs and evaluator-side score progression. Inspect the relevant source functions. Evaluator-side scores are diagnostic only and were not visible to the gameplay agent.

Status rules: `complete` only when all listed games and required evidence classes were inspected and you can cite existing artifact files/events for findings; `limited` when some direct inspection occurred but evidence coverage is incomplete; `failed` when you cannot meaningfully inspect the source/artifacts. List exactly which games you inspected and the evidence limitations. Return an evidence_references entry for each game, using an absolute artifact_path, an actual event_id when citing a JSONL event, and a brief evidence description. Do not claim a file/event was inspected unless you read it.

Interpret benchmark validity and references consistently: trust `configuration_validity` and each deterministic reference `compatible` field. A valid configuration compared with a compatible reference is a controlled comparison; an incompatible reference is contextual only. Preserve scores as recorded. F1-F9 guide investigation, but prioritize observed defects and gameplay impact. Separate confirmed findings from hypotheses. For each recommendation include supporting artifact/event/time, source file/function when established, a concrete code change, regression test, and measurable acceptance criteria. Return structured status, inspected_games, evidence_limitations, failure_reason, evidence_references, trace_analysis, improvements and quality_notes."""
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
    findings = [row for row in checks if row.get("status") == "FAIL" or
                row.get("status") == "WARNING" and row.get("severity") in {"critical", "high"}]
    if not findings:
        findings = [row for row in checks if row.get("status") == "WARNING"][:5]
    lines = ["# ABTI Summary", "", f"- **Run:** `{benchmark.get('config', {}).get('benchmark_version') or 'unknown'}` / `"
             f"{benchmark.get('config', {}).get('run_id') or Path(data.get('artifact_directory', '.')).name}`",
             f"- **Configuration:** {data.get('configuration_validity', 'unknown')}",
             f"- **Benchmark status:** {benchmark.get('status', 'unknown')}",
             f"- **Aggregate normalized score:** {score if score is not None else 'N/A'}",
             f"- **Scoring coverage:** {coverage if coverage is not None else 'N/A'}",
             f"- **Effective checklist coverage:** {len(checks)} / {len(checks)} registered checks evaluated",
             f"- **Checklist results:** {counts['PASS']} pass, {counts['WARNING']} warning, "
             f"{counts['FAIL']} fail, {counts['INSUFFICIENT_EVIDENCE']} insufficient evidence, "
             f"{counts['NOT_APPLICABLE']} not applicable",
             f"- **Model calls:** {metrics.get('model_calls', 'N/A')}", "",
             "## Critical findings", ""]
    if findings:
        for row in findings[:8]:
            lines.append(f"- **{row.get('status')} {row.get('check_id')}:** {row.get('description')} — {row.get('explanation')}")
    else:
        lines.append("- No failing or warning checks were reported.")
    lines.extend(["", "## Prioritized next activities", ""])
    if findings:
        for row in findings[:5]:
            lines.append(f"1. Resolve **{row.get('check_id')}** ({row.get('status')}): {row.get('explanation')}")
    else:
        lines.append("1. Preserve this run as the current validated baseline and review its detailed reports.")
    lines.append("")
    return "\n".join(lines)


def _write_reports(root: Path, data: dict[str, Any], investigation: dict[str, Any]) -> None:
    out=root/"abti"
    run_id=str(data["benchmark"]["config"].get("run_id") or root.name)
    mirrors=(out,ROOT/"abti"/run_id)
    for directory in mirrors: _archive_prior_reports(directory)
    benchmark=_benchmark_report(data)
    summary=_summary_report(data)
    trace=_deterministic_report(data["checks"])
    if investigation.get("status") in {"complete", "limited"}:
        trace += "\n## Codex Investigation\n\n"+investigation["trace_analysis"].rstrip()+"\n"
        if investigation.get("status") == "limited":
            trace += "\n## Investigation status: Limited\n\n" + "\n".join(
                f"- {item}" for item in investigation.get("evidence_limitations", [])) + "\n"
        if investigation.get("quality_notes"): trace += "\n## Analysis quality and limits\n\n"+investigation["quality_notes"].strip()+"\n"
        improvements=investigation["improvements"].rstrip()+"\n"
    else:
        trace += "\n## Codex Investigation: Failed\n\n" + str(
            investigation.get("failure_reason") or "Investigation could not proceed.") + "\n"
        improvements=investigation.get("improvements") or (
            "# Improvements\n\nCodex investigation did not produce recommendations; "
            "review deterministic findings in `trace-analysis.md`.\n")
    for directory in mirrors:
        directory.mkdir(parents=True,exist_ok=True)
        (directory/"abti-summary.md").write_text(summary,encoding="utf-8")
        (directory/"benchmark-report.md").write_text(benchmark,encoding="utf-8")
        (directory/"trace-analysis.md").write_text(trace,encoding="utf-8")
        (directory/"improvements.md").write_text(improvements,encoding="utf-8")
    data["investigation"]={key:investigation.get(key) for key in (
        "status", "artifact_access", "inspected_games", "evidence_references",
        "evidence_limitations", "failure_reason", "duration_s", "token_usage",
        "quality_notes") if key in investigation}
    (out/"analysis.json").write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    # Retire only superseded ABTI analysis products for this reanalysed run.
    for name in ("evidence-index.json","evidence-packages.json","investigation-queue.json","improvements.json","investigation.json"):
        (out/name).unlink(missing_ok=True)
    shutil.rmtree(out/"investigator",ignore_errors=True)


def analyse_artifacts(root: Path, *, references: list[Path] | None=None, model: str="gpt-6-luna",
                      reasoning: str="medium", timeout_s: int=720, thresholds: dict[str,float] | None=None) -> dict[str,Any]:
    root=root.expanduser().resolve()
    references=[path.expanduser().resolve() for path in (references or [])]
    results=_read_results(root)
    config=results.get("config") or _read_json(root/"config.json")
    events_by_episode: dict[str,list[dict[str,Any]]]={}
    malformed=[]
    for episode in _episodes(root):
        events,bad=_load_episode(episode)
        events_by_episode[episode.name]=events
        malformed.extend(f"{episode.name}/{item}" for item in bad)
    refs=_reference_info(results,config,references or [])
    checks=run_checks(events_by_episode,config=config,results=results,references=refs,malformed=malformed,thresholds=thresholds)
    per_game={}
    event_count=0
    for ep,events in events_by_episode.items():
        event_count+=len(events)
        game=next((str(e.get("game_id")) for e in events if e.get("game_id")),ep.rsplit("_",1)[-1])
        from collections import Counter
        scores=[]; actions=Counter(); holds=[]
        for e in events:
            p=e.get("payload") if isinstance(e.get("payload"),dict) else {}
            if e.get("event_type")=="evaluator.score":
                reading=p.get("reading") if isinstance(p.get("reading"),dict) else {}
                val=reading.get("value",p.get("best"))
                if isinstance(val,(int,float)): scores.append({"time_s":e.get("elapsed_gameplay_s"),"score":val,"best":p.get("best"),"event_id":e.get("event_id"),"visibility":"evaluator_only"})
            if e.get("event_type")=="action.execution":
                act=p.get("action") if isinstance(p.get("action"),dict) else {}
                actions[str(act.get("action",p.get("action_type","unknown")))]+=1
                if isinstance(act.get("duration"),(int,float)): holds.append(act["duration"])
        per_game[game]={"episode_id":ep,"score_progression":scores,"action_distribution":dict(actions),"action_duration_mean_s":statistics.fmean(holds) if holds else None}
    games=_result_games(results)
    for game,row in games.items():
        per_game.setdefault(game,{})["benchmark_metrics"]={k:row.get(k) for k in ("latency_s","model_calls","effective_actions","effective_actions_per_s","execution_errors","decision_timeouts")}
    metrics=_metrics(results)
    benchmark={"status":results.get("status"),"aggregate_score":results.get("aggregate_score"),"scoring_coverage":results.get("scoring_coverage") or metrics.get("scoring_coverage"),
        "config":config,"games":games,"metrics":metrics}
    data={"schema_version":2,"generated_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"artifact_directory":str(root),
        "source_revision":config.get("source_revision"),"benchmark":benchmark,"configuration_validity":"invalid" if checks[0]["status"]=="FAIL" else "valid",
        "checks":checks,"references":refs,"trace_summary":{"episodes":len(events_by_episode),"events":event_count,"malformed_lines":malformed},"per_game":per_game}
    investigation=_investigate(data,model,reasoning,timeout_s,
                                artifact_root=root,references=references)
    _write_reports(root,data,investigation)
    return data
