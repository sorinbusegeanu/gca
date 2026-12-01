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
                    scores.append({"elapsed_s": event.get("elapsed_gameplay_s"), "score": value, "best": p.get("best"), "event_id": event.get("event_id"), "visibility":"evaluator_only"})
            elif kind == "action.execution":
                action = p.get("action") if isinstance(p.get("action"),dict) else {}
                key = str(action.get("action",p.get("action_type","unknown")))
                actions[key] = actions.get(key,0)+1
                if isinstance(action.get("duration"),(int,float)): durations.append(float(action["duration"]))
            elif kind == "model.inference_lifecycle":
                inference.append({"state":p.get("state"),"latency_s":p.get("latency_s")})
        games[game] = {"episode_id":episode,"events":len(events),"score_progression":scores,"action_distribution":actions,
            "action_duration_mean_s":statistics.fmean(durations) if durations else None,"inference_lifecycle":inference}
    return {"episodes":len(events_by_episode),"events":total,"malformed_lines":malformed}, games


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


def _investigate(data: dict[str, Any], model: str, reasoning: str, timeout_s: int) -> dict[str, Any]:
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
    investigation_context = {"artifact_directory": data["artifact_directory"], "configuration_validity": data["configuration_validity"],
        "benchmark": compact_benchmark, "checks": [{k: row.get(k) for k in ("check_id","status","severity","description","expected","observed","explanation","evidence")}
            for row in data["checks"]], "references": data["references"], "trace_summary": data["trace_summary"], "per_game": compact_games}
    prompt = f"""Read-only investigation of a completed GCA benchmark. Do not modify source or artifacts, and do not run gameplay.
Benchmark configuration, deterministic checks, compact per-game score/action/inference summaries and references: {json.dumps(investigation_context,ensure_ascii=False)}
Reference design: docs/design/GCA-reference-design-v0.2.md
F1-F9 capability map: docs/design/functional-mapping.md

Inspect the full artifact directory directly: all four game traces, screenshots, recordings, model prompts/responses, actual actions/inputs, evaluator-side score progression, and relevant source code. Use direct bounded shell/image reads against the original artifacts; there is no prepared evidence package. Investigate all four games. Treat evaluator values as diagnostic-only and never as agent observations. Honor configuration validity: preserve scores as recorded but do not call an invalid run a controlled comparison. Use F1-F9 to organize coverage and prioritize observed implementation defects, regressions, ineffective strategies, and high-value opportunities. Clearly separate confirmed findings from hypotheses. For each recommendation provide supporting artifact/event/time, source file/function if established, root cause or uncertainty, concrete code change, regression test, and measurable acceptance criteria. Be concise and specific.

Return markdown strings for: trace_analysis (confirmed facts and hypotheses in distinct sections), improvements (priority-ordered implementation recommendations with files/functions/tests/acceptance criteria), and quality_notes (brief report quality and remaining evidence limits)."""
    schema={"type":"object","properties":{"trace_analysis":{"type":"string"},"improvements":{"type":"string"},"quality_notes":{"type":"string"}},"required":["trace_analysis","improvements","quality_notes"],"additionalProperties":False}
    with tempfile.TemporaryDirectory(prefix="abti-codex-") as temp:
        log=Path(temp)/"codex.jsonl"
        session=CodexSession(root=ROOT,run_dir=Path(temp),model=model,reasoning_effort=reasoning,
            turn_timeout_s=timeout_s,record_events=True,wait_for_usage_limit=False)
        start=time.monotonic()
        try:
            response=session.turn(prompt,schema,sandbox="read-only")
            blocked = _investigation_was_limited(response.get("quality_notes", ""))
            return {"status":"limited" if blocked else "complete","duration_s":round(time.monotonic()-start,3),"token_usage":logged_usage(log),**response}
        except Exception as exc:
            return {"status":"failed","duration_s":round(time.monotonic()-start,3),"token_usage":logged_usage(log),
                "error":f"{type(exc).__name__}: {exc}","quality_notes":"Codex failed; deterministic results remain available."}


def _investigation_was_limited(quality_notes: str) -> bool:
    notes = quality_notes.lower()
    return any(marker in notes for marker in (
        "shell reads failed", "not readable", "could not be performed", "couldn't inspect",
        "could not inspect", "could not directly inspect", "failed before any file access",
        "does not satisfy the requested direct artifact", "does not satisfy the requested direct inspection",
    ))


def _archive_prior_reports(directory: Path) -> None:
    for name in ("benchmark-report.md","trace-analysis.md","improvements.md","abti-summary.md"):
        original=directory/name
        archived=directory/"legacy"/name
        if original.is_file() and not archived.exists():
            archived.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(original,archived)


def _write_reports(root: Path, data: dict[str, Any], investigation: dict[str, Any]) -> None:
    out=root/"abti"
    run_id=str(data["benchmark"]["config"].get("run_id") or root.name)
    mirrors=(out,ROOT/"abti"/run_id)
    for directory in mirrors: _archive_prior_reports(directory)
    benchmark=_benchmark_report(data)
    trace=_deterministic_report(data["checks"])
    if investigation.get("status") in {"complete", "limited"}:
        trace += "\n## Codex Investigation\n\n"+investigation["trace_analysis"].rstrip()+"\n"
        if investigation.get("status") == "limited":
            trace += "\n## Investigation status: Limited\n\nCodex could not directly inspect some original artifacts or source files in this environment; treat its game-specific leads and root-cause statements as unverified.\n"
        if investigation.get("quality_notes"): trace += "\n## Analysis quality and limits\n\n"+investigation["quality_notes"].strip()+"\n"
        improvements=investigation["improvements"].rstrip()+"\n"
    else:
        trace += "\nCodex investigation failed: "+str(investigation.get("error","not run"))+"\n"
        improvements="# Improvements\n\nCodex investigation did not produce recommendations; review deterministic findings in `trace-analysis.md`.\n"
    for directory in mirrors:
        directory.mkdir(parents=True,exist_ok=True)
        (directory/"benchmark-report.md").write_text(benchmark,encoding="utf-8")
        (directory/"trace-analysis.md").write_text(trace,encoding="utf-8")
        (directory/"improvements.md").write_text(improvements,encoding="utf-8")
        (directory/"abti-summary.md").unlink(missing_ok=True)
    data["investigation"]={key:investigation.get(key) for key in ("status","duration_s","token_usage","error","quality_notes") if key in investigation}
    (out/"analysis.json").write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    # Retire only superseded ABTI analysis products for this reanalysed run.
    for name in ("evidence-index.json","evidence-packages.json","investigation-queue.json","improvements.json","investigation.json"):
        (out/name).unlink(missing_ok=True)
    shutil.rmtree(out/"investigator",ignore_errors=True)


def analyse_artifacts(root: Path, *, references: list[Path] | None=None, model: str="gpt-6-luna",
                      reasoning: str="medium", timeout_s: int=720, thresholds: dict[str,float] | None=None) -> dict[str,Any]:
    root=root.resolve()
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
    investigation=_investigate(data,model,reasoning,timeout_s)
    _write_reports(root,data,investigation)
    return data
