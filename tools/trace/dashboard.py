"""Local, read-only live and historical benchmark trace dashboard."""
from __future__ import annotations

import argparse
import asyncio
import csv
import heapq
import io
import json
import os
import re
import threading
import time
from collections import OrderedDict
from pathlib import Path
from typing import Any, Iterator
from urllib.parse import quote

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse, Response, StreamingResponse

from .render import _episode_events

_PAGE = r'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>GCA benchmark dashboard</title><style>
body{font:14px system-ui,sans-serif;margin:0;background:#090909;color:#f1f1f1}header,section{padding:12px 18px;background:#171717;border-bottom:1px solid #444}header{position:sticky;top:0;z-index:2}h1{font-size:19px;margin:0 0 8px}h2{font-size:15px;margin:0 0 8px}main{display:grid;grid-template-columns:minmax(300px,1fr) minmax(360px,1.3fr);gap:10px;padding:10px}.wide{grid-column:1/-1}.row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}select,input,button{padding:6px;border:1px solid #666;border-radius:3px;background:#242424;color:#f1f1f1}pre{white-space:pre-wrap;overflow:auto;max-height:45vh;background:#222;color:#eee;padding:8px}img{max-width:100%;max-height:55vh}.event{padding:6px;border-bottom:1px solid #444;cursor:pointer}.event:hover{background:#292929}.muted{color:#bbb}.timeline{height:180px;overflow:auto}.track{height:22px;position:relative;border-bottom:1px solid #383838}.mark{position:absolute;height:14px;top:3px;background:#aaa;min-width:3px}.cards{display:flex;gap:16px;flex-wrap:wrap}.card{min-width:130px}.hide{display:none}@media(max-width:850px){main{grid-template-columns:1fr}.wide{grid-column:auto}}</style></head><body>
<header><h1>GCA benchmark observability</h1><div class="row"><label>Run <select id="run"></select></label><label>Game <select id="episode"></select></label><span id="state" class="muted">Connecting…</span></div></header>
<main><section class="wide"><h2>Run overview</h2><div id="overview" class="cards"></div><div id="game-scores" class="cards"></div><div id="hostmetrics" class="cards"></div><svg id="score-chart" viewBox="0 0 900 110" style="width:100%;height:110px" role="img" aria-label="Score progression"></svg><pre id="config">Select a run</pre></section>
<section><h2>Gameplay observation</h2><div class="row"><button id="live">Live</button><button id="back">◀</button><button id="forward">▶</button><span id="shot-label" class="muted"></span></div><img id="shot" alt="No screenshot available"><pre id="game-state"></pre></section>
<section><h2>Inference inspector</h2><div class="row"><select id="request"><option value="">Select model request / response</option></select></div><pre id="inspector">Select an inference event to inspect request and response payloads.</pre></section>
<section class="wide"><h2>ABTI analysis</h2><div id="abti-summary" class="cards"></div><pre id="abti-findings">No ABTI analysis is attached to this run.</pre></section>
<section class="wide"><h2>Execution and performance timeline</h2><div class="row"><label>Type <select id="filter-type"><option value="">All</option></select></label><label>Owner <select id="filter-owner"><option value="">All</option></select></label><label>Status <select id="filter-status"><option value="">All</option></select></label><label>Request ID <input id="filter-request"></label><label>Search <input id="search"></label><label>From s <input id="from" type="number"></label><label>To s <input id="to" type="number"></label><button id="apply">Filter</button><label>Replay <input id="speed" type="number" min="0.25" max="8" step="0.25" value="1">×</label><button id="play">Play</button><button id="pause">Pause</button><input id="seek" type="range" min="0" max="0" value="0"></div><div id="timeline" class="timeline"></div><div id="events"></div><button id="more">Load next 250</button></section></main>
<script>
const $=s=>document.querySelector(s),run=$('#run'),episode=$('#episode');let selectedRun='',selectedEpisode='',runInfo={},events=[],lastSeq=0,streamOffset=0,source=null,offset=0,page=250,shotList=[],shotIndex=-1,timer=null,replay=false;
const label=(k,v)=>`<div class="card"><b>${k}</b><br>${v??'N/A'}</div>`;
async function get(url){let r=await fetch(url);if(!r.ok)throw Error(await r.text());return r.json()}
async function discover(){let data=await get('/api/runs');let prior=run.value;run.replaceChildren();for(const x of data){let o=new Option(`${x.run_id}${x.active?' · LIVE':''}`,x.key);run.add(o)}if(prior&&data.some(x=>x.key===prior))run.value=prior;if(run.value&&selectedRun!==run.value)await chooseRun()}
async function chooseRun(){selectedRun=run.value;runInfo=await get(`/api/runs/${encodeURIComponent(selectedRun)}`);$('#config').textContent=JSON.stringify({config:runInfo.results?.config||runInfo.config||{},resolved_configuration:(runInfo.results?.config||runInfo.config||{}).resolved_inference_configuration||{},status:runInfo.results?.status||'active / result pending'},null,2);let abti=runInfo.abti;if(abti){let rows=abti.checks||[],counts=rows.reduce((a,x)=>(a[x.status]=(a[x.status]||0)+1,a),{});$('#abti-summary').innerHTML=Object.entries(counts).map(([k,v])=>label(k,v)).join('');$('#abti-findings').textContent=rows.filter(x=>['FAIL','WARNING'].includes(x.status)).map(x=>`${x.check_id} ${x.status} (${x.severity}) · ${x.description}\nGames: ${(x.affected_games||[]).join(', ')} · Occurrences: ${x.occurrence_count}\n${JSON.stringify(x.evidence||[])}`).join('\n\n')||'No deterministic warnings or failures.'}else{$('#abti-summary').replaceChildren();$('#abti-findings').textContent='No ABTI analysis is attached to this run.'}let list=runInfo.episodes||[];episode.replaceChildren();for(const x of list)episode.add(new Option(`${x.game_id} · ${x.episode_id}${x.reconstructed?' · reconstructed':''}`,x.key));if(episode.options.length){await chooseEpisode()}}
async function chooseEpisode(){selectedEpisode=episode.value;events=[];lastSeq=0;offset=0;page=250;shotIndex=-1;if(source)source.close();let r=await get(`/api/episodes/${encodeURIComponent(selectedEpisode)}/events?limit=5000`);events=r.events||[];streamOffset=Number(r.cursor_offset)||0;lastSeq=Math.max(0,...events.map(x=>Number(x.sequence)||0));const types=[...new Set(events.map(x=>x.event_type))].sort();$('#filter-type').replaceChildren(new Option('All',''));types.forEach(x=>$('#filter-type').add(new Option(x,x)));const owners=[...new Set(events.map(ownerOf).filter(Boolean))].sort();$('#filter-owner').replaceChildren(new Option('All',''));owners.forEach(x=>$('#filter-owner').add(new Option(x,x)));const statuses=[...new Set(events.map(e=>e.payload?.state||e.payload?.status).filter(Boolean))].sort();$('#filter-status').replaceChildren(new Option('All',''));statuses.forEach(x=>$('#filter-status').add(new Option(x,x)));buildRequests();render();updateShots();connect();if(events.length)inspect(lastSeq)}
function ownerOf(e){let p=e.payload||{};return p.execution_owner||p.controller_id||p.owner||''}
function buildRequests(){let s=$('#request');s.replaceChildren(new Option('Select inference event',''));events.filter(e=>/model\.(request|response)/.test(e.event_type)).forEach(e=>{let id=e.correlations?.request_id||e.payload?.request_id||e.event_id;s.add(new Option(`${e.event_type} · ${id}`,String(e.sequence)))})}
function connect(){source=new EventSource(`/api/episodes/${encodeURIComponent(selectedEpisode)}/stream?after=${lastSeq}&offset=${streamOffset}`);source.onmessage=e=>{try{let v=JSON.parse(e.data);if(!events.some(x=>x.event_id===v.event_id)){events.push(v);events.sort((a,b)=>(a.sequence||0)-(b.sequence||0));lastSeq=Math.max(lastSeq,Number(v.sequence)||0);$('#state').textContent='Live · sequence '+lastSeq;buildRequests();render();updateShots()}}catch{}};source.onerror=()=>$('#state').textContent='Reconnecting · last sequence '+lastSeq}
function spanWidth(e,max){let p=e.payload||{},d=Number(p.decision_latency_s??p.inference_latency_s??p.completion_latency_s??p.duration_s??0);if(!d&&/^model\.request/.test(e.event_type)){let id=e.correlations?.request_id||p.request_id;let response=events.find(x=>x.event_type==='model.response'&&(x.correlations?.request_id||x.payload?.request_id)===id);d=Number(response?.payload?.latency_s||0)}return d>0?Math.max(.35,Math.min(95,d/max*95)):.35}
function scoreChart(){let svg=$('#score-chart'),ns='http://www.w3.org/2000/svg',rows=events.filter(e=>e.event_type==='evaluator.score'&&typeof e.payload?.score==='number'&&Number.isFinite(e.payload.score));svg.replaceChildren();if(!rows.length){let t=document.createElementNS(ns,'text');t.setAttribute('x','8');t.setAttribute('y','24');t.textContent='Score progression unavailable';svg.append(t);return}let xs=rows.map(e=>Number(e.elapsed_gameplay_s)||0),ys=rows.map(e=>Number(e.payload.score)),xmin=Math.min(...xs),xspan=Math.max(.001,Math.max(...xs)-xmin),ymin=Math.min(...ys),yspan=Math.max(.001,Math.max(...ys)-ymin),points=rows.map((e,i)=>`${10+(xs[i]-xmin)/xspan*880},${95-(ys[i]-ymin)/yspan*80}`).join(' '),line=document.createElementNS(ns,'polyline');line.setAttribute('points',points);line.setAttribute('fill','none');line.setAttribute('stroke','#555');line.setAttribute('stroke-width','2');svg.append(line);for(let i=0;i<rows.length;i++){let c=document.createElementNS(ns,'circle');c.setAttribute('cx',String(10+(xs[i]-xmin)/xspan*880));c.setAttribute('cy',String(95-(ys[i]-ymin)/yspan*80));c.setAttribute('r','2');c.setAttribute('fill','#333');let title=document.createElementNS(ns,'title');title.textContent=`${xs[i].toFixed(1)}s · score ${ys[i]}`;c.append(title);svg.append(c)}}
function render(){scoreChart();let rows=events.filter(e=>(!$('#filter-type').value||e.event_type===$('#filter-type').value)&&(!$('#filter-owner').value||ownerOf(e)===$('#filter-owner').value)&&(!$('#filter-status').value||(e.payload?.state||e.payload?.status)===$('#filter-status').value)&&(!$('#filter-request').value||JSON.stringify(e.correlations||{}).includes($('#filter-request').value)||JSON.stringify(e.payload||{}).includes($('#filter-request').value))&&(!$('#search').value||JSON.stringify(e).toLowerCase().includes($('#search').value.toLowerCase()))&&(!$('#from').value||Number(e.elapsed_gameplay_s)>=Number($('#from').value))&&(!$('#to').value||Number(e.elapsed_gameplay_s)<=Number($('#to').value)));let calls=events.filter(e=>e.event_type==='model.response'),validations=calls.filter(e=>typeof e.payload?.validation?.valid==='boolean'),usage=calls.map(e=>e.payload?.usage||{}),tokens=usage.reduce((a,u)=>a+Number(u.total_tokens??(Number(u.prompt_tokens||u.input_tokens||0)+Number(u.completion_tokens||u.output_tokens||0))),0);let cap=e=>Number(e.payload?.screenshot_capture_latency_s??e.payload?.capture_latency_s),dec=e=>Number(e.payload?.decision_latency_s??e.payload?.inference_latency_s??e.payload?.latency_s),mean=a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:Number.NaN,p95=a=>a.length?[...a].sort((x,y)=>x-y)[Math.ceil(a.length*.95)-1]:null,fmt=(x,d=3)=>x==null||!Number.isFinite(x)?'N/A':x.toFixed(d);let captures=events.map(cap).filter(Number.isFinite),decisions=events.filter(e=>/decision/.test(e.event_type)).map(dec).filter(Number.isFinite),latencies=calls.map(dec).filter(Number.isFinite);let result=runInfo.results||{};tokens=result.metrics?.tokens?.total_tokens??tokens;calls=result.metrics?.model_calls??calls;let captureSummary=result.metrics?.latency_s?.screenshot_capture_latency_s,decisionSummary=result.metrics?.latency_s?.decision_latency_s;let conf=result.config||runInfo.config||{},gamerows=(result.runs||[]).flatMap(r=>r.games||[]),comparable=gamerows.filter(g=>g.raw_score!=null&&g.normalized_score!=null&&Number.isFinite(Number(g.raw_score))&&Number.isFinite(Number(g.normalized_score))),game=gamerows.find(x=>x.game_id===(events[0]?.game_id||'')),currentScore=game?.raw_score??events.filter(e=>/score/.test(e.event_type)).at(-1)?.payload?.score,ctx=conf.resolved_inference_configuration?.context_capacity??conf.model_max_tokens;$('#game-scores').innerHTML=gamerows.map(g=>label(g.game_id,`${g.raw_score??'N/A'} / ${g.normalized_score??'N/A'}`)).join('');let current=rows.at(-1),duration=Number(conf.duration_s_per_game||conf.duration_s||0),elapsed=Number(current?.elapsed_gameplay_s||0),remaining=duration?Math.max(0,duration-elapsed):null;let model=conf.model||conf.resolved_inference_configuration?.model||conf.backend||'N/A';$('#overview').innerHTML=label('Version',conf.benchmark_version||conf.version||'N/A')+label('Model / provider',`${model} · ${conf.provider||conf.backend||'N/A'}`)+label('Run status',result.status|| (runInfo.active?'active':'completed / historical'))+label('Active game',current?.game_id||events[0]?.game_id||'N/A')+label('Execution owner',ownerOf(current||{})||'N/A')+label('Elapsed / remaining',`${fmt(elapsed,1)} / ${remaining==null?'N/A':fmt(remaining,1)} s`)+label('Raw / normalized score',game?`${game.raw_score??'N/A'} / ${game.normalized_score??'N/A'}`:currentScore??'N/A')+label('Official aggregate',result.runs?.at(-1)?.aggregate_score??result.aggregate_score??'N/A')+label('Comparable aggregate (scored)',comparable.length?comparable.reduce((a,g)=>a+Number(g.normalized_score),0)/comparable.length:'N/A')+label('Screenshot mean / p95',`${fmt(captureSummary?.mean!=null?captureSummary.mean*1000:mean(captures)*1000)} / ${fmt(captureSummary?.p95!=null?captureSummary.p95*1000:p95(captures)*1000)} ms`)+label('Decision mean / p95',`${fmt(decisionSummary?.mean??mean(decisions))} / ${fmt(decisionSummary?.p95??p95(decisions))} s`)+label('Inference mean / p95',`${fmt(mean(latencies))} / ${fmt(p95(latencies))} s`)+label('Context capacity',ctx??'N/A')+label('Model calls',calls.length)+label('Response validity',validations.length?`${validations.filter(e=>e.payload.validation.valid).length}/${validations.length}`:'N/A')+label('Observed tokens',tokens||'N/A')+label('Events / missed boundaries',events.length+` / ${events.filter(e=>e.event_type==='runtime.missed_decision_boundaries').reduce((a,e)=>a+Number(e.payload?.missed||0),0)}`);$('#config').dataset.resolved=JSON.stringify(conf.resolved_inference_configuration||{});let max=Math.max(1,...rows.map(e=>Number(e.elapsed_gameplay_s)||0));$('#seek').max=String(Math.max(0,rows.length-1));let tracks=['Observation','Model inference','CPU explorer','Strategic guidance','Native behavior','Macro','Score','Errors'];$('#timeline').innerHTML=tracks.map(t=>`<div class="track"><small>${t}</small>${rows.filter(e=>trackOf(e)===t).map(e=>`<span class="mark" title="${esc(e.event_type)} · ${esc(String(e.elapsed_gameplay_s??''))}s" style="left:${Math.min(98,Math.max(2,(Number(e.elapsed_gameplay_s)||0)/max*95))}%;width:${spanWidth(e,max)}%" data-seq="${e.sequence}"></span>`).join('')}</div>`).join('');let visible=rows.slice(0,page);$('#events').innerHTML=visible.map(e=>`<div class="event" data-seq="${e.sequence}"><b>${esc(String(e.elapsed_gameplay_s??'?'))}s · ${esc(e.event_type)}</b> <span class="muted">#${e.sequence} ${esc(ownerOf(e))}</span></div>`).join('');document.querySelectorAll('.event,.mark').forEach(x=>x.onclick=()=>inspect(Number(x.dataset.seq)))}
function trackOf(e){let s=(e.event_type+' '+ownerOf(e)).toLowerCase();if(/error|timeout|missed/.test(s))return'Errors';if(/score/.test(s))return'Score';if(/observation/.test(s))return'Observation';if(/model\./.test(s))return'Model inference';if(/macro/.test(s))return'Macro';if(/behavior/.test(s))return'Native behavior';if(/strategy|strategic|proposal/.test(s))return'Strategic guidance';return'CPU explorer'}
function esc(x){return String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
async function inspect(seq){let e=events.find(x=>Number(x.sequence)===seq);if(!e)return;try{let detail=await get(`/api/episodes/${encodeURIComponent(selectedEpisode)}/events/${seq}/detail`);$('#inspector').textContent=JSON.stringify(detail,null,2)}catch{$('#inspector').textContent=JSON.stringify(e,null,2)}let prior=events.filter(x=>Number(x.sequence)<=seq),last=fn=>[...prior].reverse().find(fn),decision=last(x=>/decision/.test(x.event_type)),action=last(x=>/input\.dispatched|action\.execution/.test(x.event_type)),ctl=last(x=>/macro|controller/.test(x.event_type)),p=e.payload||{},d=decision?.payload||{},a=action?.payload||{},objectives=d.objectives||d.explorer?.objectives;$('#game-state').textContent=JSON.stringify({objective:p.objective||p.current_objective||p.strategy||d.objective||objectives,strategic_state:p.strategic_guidance||p.guidance||d.hybrid,owner:ownerOf(action||e)||ownerOf(decision||{}),keys:a.keys||a.key||a.action?.keys||a.action?.key||d.action?.keys,mouse:a.mouse||a.coordinate||a.action?.coordinate,macro:p.macro||p.macro_id||ctl?.payload?.macro_id,controller:p.controller_id||ctl?.payload?.controller_id,action_effect:p.action_effect||p.effect||a.effect||d.previous_action_result,assessment:p.assessment||d.assessment,proposal:p.proposal||p.strategic_proposal||d.proposal},null,2)}
function updateShots(){shotList=[];for(const e of events){let refs=e.payload?.screenshot_references||[];if(e.payload?.screenshot)refs=[{path:e.payload.screenshot}];for(const r of refs)if(r.path)shotList.push({seq:e.sequence,path:r.path})}if(shotIndex<0||shotIndex>=shotList.length)shotIndex=shotList.length-1;showShot()}
function showShot(){let x=shotList[shotIndex];$('#shot').src=x?`/api/episodes/${encodeURIComponent(selectedEpisode)}/screenshot?path=${encodeURIComponent(x.path)}`:'';$('#shot-label').textContent=x?`${shotIndex+1}/${shotList.length} · event ${x.seq}`:'No archived screenshots';}
async function refreshTelemetry(){if(!selectedRun)return;try{let x=await get(`/api/runs/${encodeURIComponent(selectedRun)}/telemetry`);$('#hostmetrics').innerHTML=label('GPU utilization',x.gpu?.gpu_utilization_pct==null?'N/A':x.gpu.gpu_utilization_pct+'%')+label('VRAM',x.gpu?.memory_used_mb==null?'N/A':`${x.gpu.memory_used_mb} / ${x.gpu.memory_total_mb} MB`)+label('Host CPU',x.cpu_percent==null?'N/A':x.cpu_percent.toFixed(1)+'%')}catch{}}
run.onchange=chooseRun;episode.onchange=chooseEpisode;$('#live').onclick=()=>{shotIndex=shotList.length-1;showShot()};$('#back').onclick=()=>{shotIndex=Math.max(0,shotIndex-1);showShot()};$('#forward').onclick=()=>{shotIndex=Math.min(shotList.length-1,shotIndex+1);showShot()};$('#apply').onclick=render;$('#more').onclick=async()=>{page+=250;if(events.length<page){let cursor=Number(events.at(-1)?.sequence)||0;let r=await get(`/api/episodes/${encodeURIComponent(selectedEpisode)}/events?after=${cursor}&limit=1000`);for(let e of r.events)if(!events.some(x=>x.event_id===e.event_id))events.push(e);events.sort((a,b)=>(a.sequence||0)-(b.sequence||0));buildRequests()}render()};$('#request').onchange=()=>inspect(Number($('#request').value));$('#play').onclick=()=>{if(timer)clearInterval(timer);replay=true;timer=setInterval(()=>{let i=Number($('#seek').value)+1;if(i>=events.length){clearInterval(timer);return}$('#seek').value=i;inspect(Number(events[i].sequence));let idx=shotList.findIndex(s=>s.seq===events[i].sequence);if(idx>=0){shotIndex=idx;showShot()}},1000/Math.max(.25,Number($('#speed').value)||1))};$('#pause').onclick=()=>{replay=false;clearInterval(timer)};$('#seek').oninput=()=>{let e=events[Number($('#seek').value)];if(e)inspect(Number(e.sequence))};setInterval(()=>{if(selectedRun)discover().catch(()=>{})},5000);setInterval(refreshTelemetry,1000);discover().catch(e=>$('#state').textContent=e.message);
</script></body></html>'''

_MAX_EVENT_BYTES = 16 * 1024 * 1024


class HostCpuSampler:
    """Read host CPU utilization from procfs without extra runtime dependencies."""
    def __init__(self):
        self.previous: tuple[int, int] | None = None
        self.value: float | None = None
        self.lock = threading.Lock()

    def sample(self) -> float | None:
        try:
            fields = Path("/proc/stat").read_text(encoding="ascii").splitlines()[0].split()[1:]
            values = [int(value) for value in fields]
            total = sum(values)
            idle = values[3] + (values[4] if len(values) > 4 else 0)
        except (OSError, ValueError, IndexError):
            return None
        with self.lock:
            if self.previous:
                delta_total, delta_idle = total - self.previous[0], idle - self.previous[1]
                self.value = 100.0 * (1.0 - delta_idle / delta_total) if delta_total > 0 else self.value
            self.previous = (total, idle)
            return self.value


def _jsonl(path: Path) -> Iterator[dict[str, Any]]:
    """Yield complete records only; a trailing partial line is ignored."""
    if not path.exists():
        return
    with path.open("rb") as f:
        for raw in f:
            if not raw.endswith(b"\n"):
                break
            try:
                obj = json.loads(raw)
            except (UnicodeDecodeError, json.JSONDecodeError):
                continue
            if isinstance(obj, dict):
                yield obj


class TraceTail:
    """Incremental JSONL tail with event-ID dedupe and bounded replay buffer."""

    def __init__(self, path: Path, *, capacity: int = 10000, byte_capacity: int = 32 * 1024 * 1024):
        self.path = path
        self.capacity = max(64, capacity)
        self.byte_capacity = max(1024 * 1024, byte_capacity)
        self.offset = 0
        self.pending = b""
        self.events: OrderedDict[str, dict[str, Any]] = OrderedDict()
        self.event_sizes: dict[str, int] = {}
        self.positions: dict[str, int] = {}
        self.buffer_bytes = 0
        self.lock = threading.Lock()

    def poll(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        with self.lock:
            size = self.path.stat().st_size
            if size < self.offset:
                self.offset, self.pending = 0, b""
                self.events.clear()
                self.event_sizes.clear()
                self.positions.clear()
                self.buffer_bytes = 0
            read_start = self.offset
            with self.path.open("rb") as f:
                f.seek(self.offset)
                chunk = f.read(1024 * 1024)
                self.offset = f.tell()
            old_pending = self.pending
            pos = read_start - len(old_pending)
            parts = (old_pending + chunk).split(b"\n")
            self.pending = parts.pop()
            added = []
            for raw in parts:
                pos += len(raw) + 1
                if len(raw) > _MAX_EVENT_BYTES:
                    continue
                try:
                    event = json.loads(raw)
                except (UnicodeDecodeError, json.JSONDecodeError):
                    continue
                if not isinstance(event, dict):
                    continue
                event_id = str(event.get("event_id") or f"seq-{event.get('sequence', '')}")
                self.positions[event_id] = pos
                if event_id not in self.events:
                    self.events[event_id] = event
                    size = len(raw)
                    self.event_sizes[event_id] = size
                    self.buffer_bytes += size
                    added.append(event)
                    while len(self.events) > self.capacity or self.buffer_bytes > self.byte_capacity and len(self.events) > 1:
                        removed_id, _ = self.events.popitem(last=False)
                        self.buffer_bytes -= self.event_sizes.pop(removed_id, 0)
                        self.positions.pop(removed_id, None)
            if len(self.pending) > _MAX_EVENT_BYTES:
                self.pending = b""
            return added

    @property
    def safe_offset(self) -> int:
        return max(0, self.offset - len(self.pending))

    def position_for(self, event: dict[str, Any]) -> int:
        event_id = str(event.get("event_id") or f"seq-{event.get('sequence', '')}")
        return self.positions.get(event_id, self.safe_offset)

    def after(self, sequence: int = 0, *, limit: int = 1000) -> list[dict[str, Any]]:
        self.poll()
        with self.lock:
            ordered = sorted(self.events.values(), key=lambda e: (int(e.get("sequence") or 0), str(e.get("event_id") or "")))
            bounded = max(1, min(limit, 10000))
            if ordered and sequence < int(ordered[0].get("sequence") or 0) - 1:
                return self._scan_after(sequence, bounded)
            return [e for e in ordered if int(e.get("sequence") or 0) > sequence][:bounded]

    def _scan_after(self, sequence: int, limit: int) -> list[dict[str, Any]]:
        # Recovery after a client falls behind the bounded in-memory window.
        found: list[tuple[int, str, dict[str, Any]]] = []
        for event in _jsonl(self.path):
            seq = int(event.get("sequence") or 0)
            if seq <= sequence:
                continue
            item = (-seq, str(event.get("event_id") or ""), event)
            if len(found) < limit:
                heapq.heappush(found, item)
            elif item > found[0]:
                heapq.heapreplace(found, item)
        result = [row for _seq, _id, row in found]
        return sorted(result, key=lambda e: (int(e.get("sequence") or 0), str(e.get("event_id") or "")))

    def after_event_id(self, event_id: str, *, limit: int = 1000) -> list[dict[str, Any]]:
        """Replay appended records after an SSE cursor in physical file order."""
        found_cursor = False
        result = []
        for event in _jsonl(self.path):
            if found_cursor:
                result.append(event)
                if len(result) >= max(1, min(limit, 10000)):
                    break
            elif str(event.get("event_id") or f"seq-{event.get('sequence', '')}") == event_id:
                found_cursor = True
        return result if found_cursor else []


class TraceFileCursor:
    """Independent byte-offset reader for one SSE connection."""
    def __init__(self, path: Path, offset: int = 0):
        self.path = path
        self.offset = max(0, offset)
        self.pending = b""

    def poll(self, max_bytes: int = 1024 * 1024) -> list[tuple[dict[str, Any], int]]:
        if not self.path.exists():
            return []
        size = self.path.stat().st_size
        if size < self.offset:
            self.offset, self.pending = 0, b""
        start = self.offset
        with self.path.open("rb") as stream:
            stream.seek(start)
            chunk = stream.read(max_bytes)
            self.offset = stream.tell()
        old_pending = self.pending
        position = start - len(old_pending)
        parts = (old_pending + chunk).split(b"\n")
        self.pending = parts.pop()
        events = []
        for raw in parts:
            position += len(raw) + 1
            if len(raw) > _MAX_EVENT_BYTES:
                continue
            try:
                event = json.loads(raw)
            except (UnicodeDecodeError, json.JSONDecodeError):
                continue
            if isinstance(event, dict):
                if event.get("record_type") == "trace.header":
                    continue
                events.append((event, position))
        if len(self.pending) > _MAX_EVENT_BYTES:
            self.pending = b""
        return events


class DashboardData:
    def __init__(self, root: Path, *, capacity: int = 10000):
        self.root = root.resolve()
        self.capacity = capacity
        self._tails: OrderedDict[str, TraceTail] = OrderedDict()
        self._episode_cache: list[dict[str, Any]] | None = None
        self._episode_cache_until = 0.0

    def episodes(self) -> list[dict[str, Any]]:
        now = time.monotonic()
        if self._episode_cache is not None and now < self._episode_cache_until:
            return list(self._episode_cache)
        found = []
        if not self.root.exists():
            return found
        legacy_names = {f"{name}.jsonl" for name in ("observations", "decisions", "inputs", "model_responses")}
        root_depth = len(self.root.parts)
        for directory, names, files in os.walk(self.root, followlinks=False):
            depth = len(Path(directory).parts) - root_depth
            names[:] = [] if depth >= 4 else [name for name in names if name not in {".git", "assets", "screenshots", "video_tmp", "__pycache__"}]
            ep = Path(directory)
            if "trace.jsonl" in files:
                key = ep.relative_to(self.root).as_posix()
                found.append(self._episode_meta(ep, key, reconstructed=False))
            elif legacy_names.intersection(files):
                key = ep.relative_to(self.root).as_posix()
                found.append(self._episode_meta(ep, key, reconstructed=True))
        self._episode_cache = sorted(found, key=lambda x: (x["run_id"], x["game_id"], x["episode_id"]))
        self._episode_cache_until = now + 5.0
        return list(self._episode_cache)

    @staticmethod
    def _episode_meta(ep: Path, key: str, *, reconstructed: bool) -> dict[str, Any]:
        config = {}
        for candidate in (ep.parent.parent / "config.json", ep.parent / "config.json"):
            if candidate.exists():
                try:
                    config = json.loads(candidate.read_text(encoding="utf-8"))
                    break
                except (OSError, json.JSONDecodeError):
                    pass
        run_path = ep.parent.parent if ep.parent.name == "episodes" else ep.parent
        match = re.search(r"_r\d+_(.+)$", ep.name)
        game_id = match.group(1) if match else ep.name.rsplit("_", 1)[-1]
        try:
            first = next(_jsonl(ep / "trace.jsonl"), {})
            game_id = str(first.get("game_id") or game_id)
        except (OSError, StopIteration):
            pass
        run_root = run_path
        completed = (run_root / "results.json").exists()
        candidates = [ep / "trace.jsonl"] if (ep / "trace.jsonl").exists() else [ep / f"{name}.jsonl" for name in ("observations", "decisions", "inputs", "model_responses")]
        latest = max((p.stat().st_mtime for p in candidates if p.exists()), default=0.0)
        active = not completed and latest > 0 and time.time() - latest < 20
        return {"key": key, "episode_id": ep.name, "game_id": game_id,
                "run_id": run_path.name,
                "path": ep, "reconstructed": reconstructed,
                "active": active,
                "config": config}

    def runs(self) -> list[dict[str, Any]]:
        groups: dict[str, list[dict[str, Any]]] = {}
        for ep in self.episodes():
            run_path = ep["path"].parent.parent if ep["path"].parent.name == "episodes" else ep["path"].parent
            key = run_path.relative_to(self.root).as_posix()
            groups.setdefault(key, []).append(ep)
        return [{"key": name, "run_id": eps[0]["run_id"], "active": any(x["active"] for x in eps),
                 "episodes": [{k: x[k] for k in ("key", "episode_id", "game_id", "active", "reconstructed")} for x in eps]}
                for name, eps in sorted(groups.items())]

    def run(self, key: str) -> dict[str, Any] | None:
        episodes = []
        for x in self.episodes():
            run_path = x["path"].parent.parent if x["path"].parent.name == "episodes" else x["path"].parent
            if run_path.relative_to(self.root).as_posix() == key:
                episodes.append(x)
        if not episodes:
            return None
        path = episodes[0]["path"].parent.parent if episodes[0]["path"].parent.name == "episodes" else episodes[0]["path"].parent
        result = {}
        for name in ("config.json", "results.json"):
            file = path / name
            if file.exists():
                try:
                    result[name[:-5]] = json.loads(file.read_text(encoding="utf-8"))
                except (OSError, json.JSONDecodeError):
                    pass
        full_results = result.get("results") or {}
        result["results"] = {
            "status": full_results.get("status"),
            "aggregate_score": full_results.get("aggregate_score"),
            "metrics": {key: full_results.get("metrics", {}).get(key) for key in
                        ("model_calls", "tokens", "latency_s", "effective_actions_per_s",
                         "execution_errors", "decision_timeouts")},
            "runs": [{"aggregate_score": run.get("aggregate_score"),
                      "games": [{key: game.get(key) for key in
                                ("game_id", "raw_score", "normalized_score", "status", "duration_s")}
                                for game in run.get("games", [])]}
                     for run in full_results.get("runs", [])],
        }
        result["run_id"] = key
        result["active"] = any(x["active"] for x in episodes)
        result["episodes"] = [{k: x[k] for k in ("key", "episode_id", "game_id", "active", "reconstructed")} for x in episodes]
        return result

    def episode(self, key: str) -> dict[str, Any] | None:
        for item in self.episodes():
            if item["key"] == key:
                return item
        return None

    def telemetry(self, run_key: str, cpu_percent: float | None) -> dict[str, Any]:
        entries = []
        for item in self.episodes():
            run_path = item["path"].parent.parent if item["path"].parent.name == "episodes" else item["path"].parent
            if run_path.relative_to(self.root).as_posix() == run_key:
                entries.append(run_path)
        gpu = None
        if entries:
            path = entries[0] / "gpu_telemetry.csv"
            try:
                with path.open("rb") as stream:
                    header = stream.readline().decode("utf-8", errors="replace").strip()
                    stream.seek(0, os.SEEK_END)
                    size = stream.tell()
                    stream.seek(max(0, size - 8192))
                    text = stream.read().decode("utf-8", errors="replace")
                lines = text.splitlines()
                if size > 8192 and lines:
                    lines = lines[1:]
                if lines:
                    rows = list(csv.DictReader(io.StringIO(header + "\n" + "\n".join(lines))))
                    gpu = rows[-1] if rows else None
            except OSError:
                pass
        if gpu:
            for name in ("gpu_index", "memory_used_mb", "memory_total_mb", "gpu_utilization_pct", "memory_utilization_pct"):
                if gpu.get(name) not in (None, ""):
                    try:
                        gpu[name] = float(gpu[name])
                    except ValueError:
                        pass
        return {"gpu": gpu, "cpu_percent": cpu_percent}

    def events(self, item: dict[str, Any], *, after: int = 0, limit: int = 1000) -> list[dict[str, Any]]:
        trace = item["path"] / "trace.jsonl"
        if trace.exists():
            tail = self._tails.get(item["key"])
            if tail is None:
                tail = TraceTail(trace, capacity=self.capacity)
                self._tails[item["key"]] = tail
                while len(self._tails) > 8:
                    self._tails.popitem(last=False)
            else:
                self._tails.move_to_end(item["key"])
            return tail.after(after, limit=limit)
        return _legacy_page(item["path"], after=after, limit=limit)

    def stream_offset(self, item: dict[str, Any]) -> int:
        trace = item["path"] / "trace.jsonl"
        if not trace.exists():
            return 0
        tail = self._tails.get(item["key"])
        if tail is None:
            tail = TraceTail(trace, capacity=self.capacity)
            self._tails[item["key"]] = tail
            while len(self._tails) > 8:
                self._tails.popitem(last=False)
        else:
            self._tails.move_to_end(item["key"])
        return tail.safe_offset

    def event_details(self, item: dict[str, Any], sequence: int) -> dict[str, Any] | None:
        trace = item["path"] / "trace.jsonl"
        if not trace.exists():
            return next(iter(_legacy_page(item["path"], after=sequence - 1, limit=1)), None)
        selected = None
        for event in _jsonl(trace):
            if int(event.get("sequence") or 0) == sequence:
                selected = event
                break
        if selected is None:
            return None
        corr = selected.get("correlations") or {}
        request_id = corr.get("request_id") or (selected.get("payload") or {}).get("request_id")
        observation_id = corr.get("observation_id") or (selected.get("payload") or {}).get("observation_id")
        related = []
        if request_id or observation_id:
            for event in _jsonl(trace):
                other = event.get("correlations") or {}
                payload = event.get("payload") or {}
                if ((request_id and (other.get("request_id") or payload.get("request_id")) == request_id)
                        or (observation_id and (other.get("observation_id") or payload.get("observation_id")) == observation_id)):
                    related.append(event)
                    if len(related) >= 200:
                        break
        return {"selected": selected, "correlated_events": related}

    def live_events(self, item: dict[str, Any]) -> list[dict[str, Any]]:
        trace = item["path"] / "trace.jsonl"
        if not trace.exists():
            return []
        tail = self._tails.get(item["key"])
        if tail is None:
            tail = TraceTail(trace, capacity=self.capacity)
            self._tails[item["key"]] = tail
            while len(self._tails) > 8:
                self._tails.popitem(last=False)
        else:
            self._tails.move_to_end(item["key"])
        return tail.poll()

    def events_after_id(self, item: dict[str, Any], event_id: str, *, limit: int = 1000) -> list[dict[str, Any]]:
        tail = self._tails.get(item["key"])
        if tail is None:
            return []
        return tail.after_event_id(event_id, limit=limit)


def create_app(root: Path = Path("data/experiments"), *, buffer_capacity: int = 10000) -> FastAPI:
    data = DashboardData(root, capacity=buffer_capacity)
    cpu = HostCpuSampler()
    app = FastAPI(title="GCA benchmark dashboard", docs_url=None, redoc_url=None)
    app.state.dashboard_data = data

    @app.get("/", response_class=HTMLResponse)
    async def index() -> str:
        return _PAGE

    @app.get("/api/runs")
    async def list_runs() -> list[dict[str, Any]]:
        return data.runs()

    @app.get("/api/runs/{run_key:path}/telemetry")
    async def get_telemetry(run_key: str) -> dict[str, Any]:
        if data.run(run_key) is None:
            raise HTTPException(404, "benchmark run not found")
        return data.telemetry(run_key, cpu.sample())

    @app.get("/api/runs/{run_key:path}")
    async def get_run(run_key: str) -> dict[str, Any]:
        value = data.run(run_key)
        if value is None:
            raise HTTPException(404, "benchmark run not found")
        run_root = data.root / run_key
        analysis = run_root / "abti" / "analysis.json"
        if analysis.is_file():
            try:
                value["abti"] = json.loads(analysis.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                value["abti"] = {"error": "ABTI analysis artifact is unreadable"}
        return value

    @app.get("/api/episodes/{episode_key:path}/events")
    async def get_events(episode_key: str, after: int = 0, limit: int = Query(1000, ge=1, le=10000)) -> dict[str, Any]:
        item = data.episode(episode_key)
        if item is None:
            raise HTTPException(404, "episode not found")
        events = data.events(item, after=after, limit=limit)
        return {"events": [_event_summary(x) for x in events], "cursor_offset": data.stream_offset(item),
                "reconstructed": item["reconstructed"]}

    @app.get("/api/episodes/{episode_key:path}/events/{sequence}/detail")
    async def get_event_detail(episode_key: str, sequence: int):
        item = data.episode(episode_key)
        if item is None:
            raise HTTPException(404, "episode not found")
        value = data.event_details(item, sequence)
        if value is None:
            raise HTTPException(404, "event not found")
        return value

    @app.get("/api/episodes/{episode_key:path}/stream")
    async def stream_events(request: Request, episode_key: str, after: int = 0,
                            offset: int | None = None):
        item = data.episode(episode_key)
        if item is None:
            raise HTTPException(404, "episode not found")
        native_trace = (item["path"] / "trace.jsonl").exists()
        last_event_id = request.headers.get("last-event-id", "")
        if native_trace:
            initial = [] if last_event_id or offset is not None else data.events(item, after=after, limit=1000)
        else:
            try:
                legacy_after = int(last_event_id) if last_event_id else after
            except ValueError:
                legacy_after = after
            initial = data.events(item, after=legacy_after, limit=1000)
        try:
            start_offset = int(last_event_id) if last_event_id else (
                offset if offset is not None else data.stream_offset(item))
        except ValueError:
            start_offset = data.stream_offset(item)
        cursor = TraceFileCursor(item["path"] / "trace.jsonl", start_offset)
        tail = data._tails.get(item["key"])

        async def generate():
            sent: OrderedDict[str, None] = OrderedDict()
            def format_event(event: dict[str, Any], event_cursor: int) -> str:
                body = json.dumps(_event_summary(event), ensure_ascii=False, default=str, separators=(",", ":"))
                return f"id: {event_cursor}\ndata: {body}\n\n"

            def mark_seen(event_id: str) -> bool:
                if event_id in sent:
                    return False
                sent[event_id] = None
                if len(sent) > 2048:
                    sent.popitem(last=False)
                return True

            if (not last_event_id or not native_trace) and (offset is None or not native_trace):
                for event in initial:
                    event_id = str(event.get("event_id") or f"seq-{event.get('sequence', '')}")
                    mark_seen(event_id)
                    event_cursor = tail.position_for(event) if native_trace and tail is not None else int(event.get("sequence") or 0)
                    yield format_event(event, event_cursor)
            while not await request.is_disconnected():
                batch = cursor.poll() if cursor.path.exists() else []
                for event, event_cursor in batch:
                    event_id = str(event.get("event_id") or f"seq-{event.get('sequence', '')}")
                    if mark_seen(event_id):
                        yield format_event(event, event_cursor)
                if not batch:
                    yield ": heartbeat\n\n"
                await asyncio.sleep(1)
        return StreamingResponse(generate(), media_type="text/event-stream", headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})

    @app.get("/api/episodes/{episode_key:path}/screenshot")
    async def screenshot(episode_key: str, path: str):
        item = data.episode(episode_key)
        if item is None:
            raise HTTPException(404, "episode not found")
        candidate = (item["path"] / path).resolve()
        try:
            candidate.relative_to(item["path"].resolve())
        except ValueError:
            raise HTTPException(400, "screenshot path is outside episode directory") from None
        if not candidate.is_file():
            raise HTTPException(404, "screenshot not found")
        media = "image/png" if candidate.suffix.lower() == ".png" else "image/jpeg" if candidate.suffix.lower() in {".jpg", ".jpeg"} else "application/octet-stream"
        return Response(candidate.read_bytes(), media_type=media, headers={"Cache-Control": "public, max-age=30"})

    return app


_LEGACY_NAMES = ("observations", "decisions", "actions", "inputs", "states", "macros",
                 "model_responses", "model_requests")
_LARGE_PAYLOAD_KEYS = {"request_payload", "request_payload_audit", "raw_text", "raw_response",
                       "parsed_response", "structured_response", "controller_source", "source_code",
                       "system_prompt", "user_prompt"}


def _event_summary(event: dict[str, Any]) -> dict[str, Any]:
    value = dict(event)
    payload = dict(event.get("payload") or {})
    large = [key for key in payload if key in _LARGE_PAYLOAD_KEYS]
    for key in large:
        payload.pop(key, None)
    if large:
        payload["detail_available"] = True
        payload["deferred_fields"] = large
    value["payload"] = payload
    return value


def _legacy_page(episode: Path, *, after: int, limit: int) -> list[dict[str, Any]]:
    """Reconstruct one bounded historical page without retaining a full trace."""
    rows = []
    sequence = 0
    for kind in _LEGACY_NAMES:
        for payload in _jsonl(episode / f"{kind}.jsonl"):
            sequence += 1
            if sequence <= after:
                continue
            rows.append({"schema_version": 1, "sequence": sequence,
                         "event_id": f"legacy-{kind}-{sequence}", "event_type": f"legacy.{kind}",
                         "timestamp_utc": None, "timestamp_monotonic": None,
                         "elapsed_gameplay_s": payload.get("elapsed_s", payload.get("t")),
                         "run_id": None, "game_id": payload.get("game_id"),
                         "episode_id": episode.name, "correlations": {}, "payload": payload,
                         "reconstructed": True})
            if len(rows) >= max(1, min(limit, 10000)):
                return rows
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Serve live and historical GCA benchmark traces")
    parser.add_argument("--root", type=Path, default=Path("data/experiments"))
    parser.add_argument("--host", default="127.0.0.1", help="bind address (localhost by default)")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--buffer-capacity", type=int, default=10000)
    args = parser.parse_args(argv)
    if args.buffer_capacity < 64:
        parser.error("--buffer-capacity must be at least 64")
    import uvicorn
    uvicorn.run(create_app(args.root, buffer_capacity=args.buffer_capacity), host=args.host, port=args.port, access_log=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
