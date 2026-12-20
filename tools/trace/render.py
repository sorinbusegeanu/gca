"""Generate a self-contained diagnostic report and local trace timeline."""
from __future__ import annotations

import html
import base64
import gzip
import json
import statistics
import sys
from collections import Counter
from pathlib import Path
from typing import Any


def _read(path: Path) -> list[dict[str, Any]]:
    rows = []
    if path.exists():
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                value = json.loads(line)
                if isinstance(value, dict):
                    rows.append(value)
            except json.JSONDecodeError:
                continue
    return rows


def _percentile(values: list[float], p: float) -> float | None:
    if not values:
        return None
    values.sort()
    return values[min(len(values) - 1, round((len(values) - 1) * p))]


def _episode_events(episode: Path) -> list[dict[str, Any]]:
    trace = _read(episode / "trace.jsonl")
    if trace and trace[0].get("record_type") == "trace.header":
        header = trace.pop(0)
        for event in trace:
            event.setdefault("schema_version", header.get("schema_version", 1))
            for key in ("run_id", "game_id", "episode_id"):
                if header.get(key) is not None:
                    event.setdefault(key, header[key])
    if trace:
        return sorted(trace, key=lambda e: int(e.get("sequence") or 0))
    legacy = {name: _read(episode / f"{name}.jsonl") for name in
              ("observations", "decisions", "actions", "inputs", "states", "macros", "model_responses", "model_requests")}
    for kind, rows in legacy.items():
        for i, row in enumerate(rows):
            trace.append({"schema_version": 1, "sequence": len(trace) + 1,
                          "event_id": f"legacy-{kind}-{i}", "event_type": f"legacy.{kind}",
                          "timestamp_utc": None, "timestamp_monotonic": None,
                          "elapsed_gameplay_s": row.get("elapsed_s", row.get("t")),
                          "run_id": None, "game_id": None, "episode_id": episode.name,
                          "correlations": {}, "payload": row, "reconstructed": True})
    return trace


def render_episode(episode: Path, *, run_root: Path | None = None) -> tuple[Path, Path]:
    episode = Path(episode)
    trace = _episode_events(episode)
    legacy = {name: _read(episode / f"{name}.jsonl") for name in
              ("observations", "decisions", "actions", "inputs", "states", "macros", "model_responses", "model_requests")}
    types = Counter(str(e.get("event_type", "unknown")) for e in trace)
    responses = legacy["model_responses"] or [event.get("payload") or {} for event in trace
        if event.get("event_type") in {"model.response", "artifact.model_responses"}]
    latencies = [float(x["latency_s"]) for x in responses if isinstance(x.get("latency_s"), (int, float))]
    valid = [x for x in responses if x.get("structured_response") is not None or x.get("actions")]
    errors = [e for e in trace if "error" in str(e.get("event_type", "")).lower()
              or e.get("payload", {}).get("error")]
    score_rows = legacy["states"]
    token_totals: Counter[str] = Counter()
    for response in responses:
        for key, value in (response.get("usage") or {}).items():
            if isinstance(value, (int, float)):
                token_totals[key] += int(value)
    truncations = sum(str(x.get("finish_reason", "")).lower() in {"length", "max_tokens"}
                      for x in responses)
    rejection_reasons: Counter[str] = Counter()
    for event in trace:
        if "proposal" in str(event.get("event_type", "")).lower():
            payload = event.get("payload") or {}
            state = str(payload.get("state", ""))
            if any(word in state.lower() for word in ("reject", "expire", "invalid", "suppress")):
                rejection_reasons[str(payload.get("reason") or state or "unspecified")] += 1
    owner_inputs: Counter[str] = Counter()
    for event in trace:
        if event.get("event_type") == "input.dispatched":
            payload = event.get("payload") or {}
            owner_inputs[str(payload.get("controller_id") or payload.get("owner") or "unknown")] += 1
    scores = []
    for row in score_rows:
        raw = row.get("score")
        if isinstance(raw, (int, float)):
            scores.append(float(raw))
    if not scores:
        for event in trace:
            if event.get("event_type") == "evaluator.score":
                raw = (event.get("payload") or {}).get("score")
                if isinstance(raw, (int, float)):
                    scores.append(float(raw))
    score_samples_by_owner: Counter[str] = Counter()
    current_owner = "unknown"
    for event in sorted(trace, key=lambda e: float(e.get("timestamp_monotonic") or 0.0)):
        payload = event.get("payload") or {}
        if event.get("event_type") == "input.dispatched":
            current_owner = str(payload.get("controller_id") or payload.get("owner") or current_owner)
        elif event.get("event_type") == "evaluator.score" and isinstance(payload.get("score"), (int, float)):
            score_samples_by_owner[current_owner] += 1
    strategy_events = [event for event in trace
                       if str(event.get("event_type", "")).startswith("strategy.")]
    strategy_states = Counter(str((event.get("payload") or {}).get("status", "unknown"))
                              for event in strategy_events
                              if event.get("event_type") in {"strategy.lifecycle", "strategy.assessment"})
    strategy_triggers = Counter(str((event.get("payload") or {}).get("kind", "unknown"))
                                for event in strategy_events if event.get("event_type") == "strategy.event")
    guidance_changes = sum(bool(((event.get("payload") or {}).get("hybrid") or {}).get("guidance_influenced_cpu"))
                           for event in trace if event.get("event_type") == "agent.decision")
    lines = [f"# Benchmark trace report: {episode.name}", "",
             f"Events: {len(trace)} ({'native trace' if (episode / 'trace.jsonl').exists() else 'reconstructed from legacy artifacts'}).",
             f"Model responses: {len(responses)}; responses with parsed actions or structured output: {len(valid)}.",
             f"Model latency (s): mean={statistics.mean(latencies):.3f}, p95={_percentile(latencies.copy(), .95):.3f}." if latencies else "Model latency: unavailable.",
             f"Truncated model responses: {truncations}; reported token totals: `{dict(token_totals)}`.",
             f"Proposal rejections by logged reason: `{dict(rejection_reasons)}`.",
             f"Actual input events by recorded owner: `{dict(owner_inputs)}`.",
             (f"Evaluator score samples: {len(scores)}; first={scores[0]}, last={scores[-1]}, "
              f"min={min(scores)}, max={max(scores)}. These are time correlations, not causal contributions."
              if scores else "Evaluator score progression: unavailable in this artifact."),
             f"Score samples by most recently observed input owner: `{dict(score_samples_by_owner)}` (temporal correlation only).",
             f"Strategic events: `{dict(strategy_triggers)}`; strategy lifecycle/assessment statuses: `{dict(strategy_states)}`; "
             f"CPU decisions marked as guidance-influenced: {guidance_changes}.",
             f"Recorded error events: {len(errors)}.", "", "## Event counts", ""]
    lines += [f"- `{name}`: {count}" for name, count in sorted(types.items())]
    lines += ["", "## F1–F9 evidence", "",
              "This report lists logged artifacts as evidence of capability; event presence does not prove causal gameplay improvement.", "",
              "- F1/F5: model requests, responses, parsed strategic proposals and objectives when recorded.",
              "- F2/F3: screenshot and observation references, history context and transitions when recorded.",
              "- F4/F6/F7: decisions, proposals, execution ownership, macros/controllers and actual inputs.",
              "- F8/F9: action effects, progress assessments and evaluator state samples where available.",
              "- Score changes are correlated with the active execution owner; this is not causal attribution.", "",
              "## Limitations", "",
              "Historical runs may lack request-attempt records, monotonic timestamps, screenshot manifests or explicit owner intervals. Reconstructed entries are marked in `timeline.html` and must not be treated as original telemetry.", ""]
    report = episode / "trace-report.md"
    report.write_text("\n".join(lines), encoding="utf-8")
    serialized = _packed_json(trace)
    viewer = episode / "timeline.html"
    viewer.write_text(_HTML.replace("__EVENTS__", serialized), encoding="utf-8")
    return report, viewer


def render_tree(root: Path) -> list[tuple[Path, Path]]:
    root = Path(root)
    episodes = [p for p in root.rglob("*") if p.is_dir() and (
        (p / "trace.jsonl").exists() or any(
            (p / f"{n}.jsonl").exists()
            for n in ("observations", "inputs", "decisions", "model_responses")))]
    outputs = [render_episode(p, run_root=root) for p in episodes]
    merged: list[dict[str, Any]] = []
    reports: list[str] = []
    for episode in episodes:
        prefix = str(episode.relative_to(root))
        for event in _episode_events(episode):
            event = dict(event)
            payload = dict(event.get("payload") or {})
            refs = payload.get("screenshot_references")
            if isinstance(refs, list):
                payload["screenshot_references"] = [
                    {**ref, "path": f"{prefix}/{ref['path']}"}
                    if isinstance(ref, dict) and ref.get("path") and not Path(str(ref["path"])).is_absolute()
                    else ref for ref in refs]
            if payload.get("screenshot") and not Path(str(payload["screenshot"])).is_absolute():
                payload["screenshot"] = f"{prefix}/{payload['screenshot']}"
            if (event.get("event_type") == "evidence.screenshot_retained" and
                    payload.get("path") and not Path(str(payload["path"])).is_absolute()):
                payload["path"] = f"{prefix}/{payload['path']}"
            event["payload"] = payload
            merged.append(event)
        report = episode / "trace-report.md"
        if report.exists():
            reports.append(f"## {episode.name}\n\n" + report.read_text(encoding="utf-8"))
    if merged:
        merged.sort(key=lambda e: (str(e.get("game_id")), str(e.get("episode_id")),
                                   float(e.get("timestamp_monotonic") or 0.0),
                                   int(e.get("sequence") or 0)))
        serialized = _packed_json(merged)
        (root / "timeline.html").write_text(_HTML.replace("__EVENTS__", serialized), encoding="utf-8")
        (root / "trace-report.md").write_text("# Benchmark trace report\n\n" +
            f"Episodes: {len(episodes)}. Unified events: {len(merged)}.\n\n" +
            "Per-episode diagnostics follow.\n\n" + "\n\n".join(reports), encoding="utf-8")
    return outputs


def _packed_json(events: list[dict[str, Any]]) -> str:
    raw = json.dumps(events, ensure_ascii=False, default=str).replace("</", "<\\/").encode("utf-8")
    return base64.b64encode(gzip.compress(raw, compresslevel=6)).decode("ascii")


_HTML = r'''<!doctype html><meta charset="utf-8"><title>GCA trace timeline</title>
<style>body{font:14px system-ui;margin:1rem;color:#202124}header{position:sticky;top:0;background:white;padding:.7rem;border-bottom:1px solid #aaa}input,select{margin:.2rem;padding:.35rem}.event{border-left:3px solid #657b83;padding:.5rem;margin:.4rem 0;background:#f7f7f7}.event.error{border-color:#b00020}.muted{color:#666}pre{white-space:pre-wrap;max-height:30rem;overflow:auto}img{max-width:min(70vw,800px);max-height:60vh;display:block}.row{display:grid;grid-template-columns:12rem 1fr;gap:.5rem}a{color:#0645ad}</style>
<header><strong>GCA benchmark timeline</strong><div class="row">
<label>Game / episode</label><select id="episode"></select>
<label>Event type</label><select id="type"><option value="">All</option></select>
<label>Execution owner</label><select id="owner"><option value="">All</option></select>
<label>Request ID</label><select id="request"><option value="">All</option></select>
<label>Text search</label><input id="query"><label>Errors only</label><input id="errors" type="checkbox">
<label>From / to seconds</label><span><input id="from" type="number" placeholder="from"><input id="to" type="number" placeholder="to"></span>
</div><span id="count" class="muted"></span><svg id="lanes" viewBox="0 0 1000 100" style="width:100%;height:100px;border-bottom:1px solid #aaa"></svg></header><main id="events"></main><button id="more">Load 250 more events</button>
<script>
const packed="__EVENTS__";const ep=document.querySelector('#episode'),type=document.querySelector('#type'),owner=document.querySelector('#owner'),request=document.querySelector('#request');
const uniq=a=>[...new Set(a)].filter(x=>x!=null&&x!=='').sort();
async function main(){
 const b=Uint8Array.from(atob(packed),c=>c.charCodeAt(0));
 const stream=new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'));
 const data=JSON.parse(await new Response(stream).text());let page=1;
 for(const x of uniq(data.map(e=>`${e.game_id||'unknown'} / ${e.episode_id||'episode'}`))){let o=document.createElement('option');o.textContent=x;ep.append(o)}
 for(const x of uniq(data.map(e=>e.event_type||'unknown'))){let o=document.createElement('option');o.value=o.textContent=x;type.append(o)}
 for(const x of uniq(data.map(e=>e.payload?.controller_id||e.payload?.owner||e.payload?.execution_owner))){let o=document.createElement('option');o.value=o.textContent=x;owner.append(o)}
 for(const x of uniq(data.map(e=>e.correlations?.request_id||e.payload?.request_id))){let o=document.createElement('option');o.value=o.textContent=x;request.append(o)}
 function draw(reset=true){if(reset)page=1;let q=document.querySelector('#query').value.toLowerCase(),f=parseFloat(document.querySelector('#from').value),t=parseFloat(document.querySelector('#to').value),errors=document.querySelector('#errors').checked;
  let rows=data.filter(e=>(!ep.value||`${e.game_id||'unknown'} / ${e.episode_id||'episode'}`===ep.value)&&(!type.value||e.event_type===type.value)&&(!owner.value||[e.payload?.controller_id,e.payload?.owner,e.payload?.execution_owner].includes(owner.value))&&(!request.value||(e.correlations?.request_id||e.payload?.request_id)===request.value)&&(!errors||/error|fail|timeout/i.test(e.event_type)||e.payload?.error)&&(!q||JSON.stringify([e.correlations,e.payload,e.event_type]).toLowerCase().includes(q))&&(Number.isNaN(f)||e.elapsed_gameplay_s>=f)&&(Number.isNaN(t)||e.elapsed_gameplay_s<=t));
  const limit=page*250;document.querySelector('#count').textContent=`Showing ${Math.min(rows.length,limit)} of ${rows.length} events`;
  const svg=document.querySelector('#lanes');svg.replaceChildren();const ns='http://www.w3.org/2000/svg';
  const times=rows.map(e=>e.timestamp_monotonic).filter(Number.isFinite),lo=times.reduce((a,b)=>Math.min(a,b),Infinity),hi=times.reduce((a,b)=>Math.max(a,b),-Infinity),span=Math.max(.001,hi-lo);
  const label=(text,y)=>{let x=document.createElementNS(ns,'text');x.setAttribute('x','4');x.setAttribute('y',String(y));x.textContent=text;svg.append(x)};
  label('CPU decisions',24);label('VLM inference',56);label('Dispatched inputs',88);
  const xpos=e=>40+940*((e.timestamp_monotonic-lo)/span);
  for(const e of rows){if(e.event_type==='agent.decision'||e.event_type==='cpu.decision'){let x=document.createElementNS(ns,'circle');x.setAttribute('cx',xpos(e));x.setAttribute('cy','20');x.setAttribute('r','2');x.setAttribute('fill','#333');svg.append(x)}if(e.event_type==='input.dispatched'){let x=document.createElementNS(ns,'circle');x.setAttribute('cx',xpos(e));x.setAttribute('cy','84');x.setAttribute('r','2');x.setAttribute('fill','#555');svg.append(x)}}
  const starts=new Map(rows.filter(e=>e.event_type==='model.request.created').map(e=>[e.correlations?.request_id,e]));
  for(const e of rows.filter(e=>e.event_type==='model.response')){let s=starts.get(e.correlations?.request_id);if(s){let x=document.createElementNS(ns,'rect');x.setAttribute('x',xpos(s));x.setAttribute('y','40');x.setAttribute('width',String(Math.max(1,xpos(e)-xpos(s))));x.setAttribute('height','8');x.setAttribute('fill','#777');svg.append(x)}}
  let root=document.querySelector('#events');root.replaceChildren();for(const e of rows.slice(0,limit)){let d=document.createElement('article');d.className='event'+(/error|fail|timeout/i.test(e.event_type)?' error':'');let title=document.createElement('strong');title.textContent=`${e.elapsed_gameplay_s??'?'}s · ${e.event_type} · ${e.event_id}`;d.append(title);
   let refs=e.payload?.screenshot_references||[];if(e.payload?.screenshot)refs=[{path:e.payload.screenshot}];if(e.event_type==='evidence.screenshot_retained'&&e.payload?.path)refs=[{path:e.payload.path,role:e.payload.reason||'retained evidence'}];for(const ref of refs){if(ref.path){let im=document.createElement('img');im.src=ref.path;im.alt=ref.role||'screenshot';d.append(im)}}
   for(const [k,v] of Object.entries(e.correlations||{}).filter(([k])=>/request|proposal|controller|macro|execution/i.test(k))){let a=document.createElement('a');a.href='#';a.textContent=`${k}=${v} `;a.onclick=()=>{request.value=/request/i.test(k)?String(v):'';document.querySelector('#query').value=/request/i.test(k)?'':String(v);draw()};d.append(a)}
   let pre=document.createElement('pre');pre.textContent=JSON.stringify({correlations:e.correlations,payload:e.payload,reconstructed:e.reconstructed||false},null,2);d.append(pre);root.append(d)}
 }
 document.querySelectorAll('select,input').forEach(x=>x.addEventListener('input',()=>draw(true)));
 document.querySelector('#more').addEventListener('click',()=>{page++;draw(false)});draw();
}main();</script>'''


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        print(*render_tree(Path(arg)), sep="\n")
