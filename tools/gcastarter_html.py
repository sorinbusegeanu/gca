"""Build self-contained screen and inference histories from GCA debug evidence."""

from __future__ import annotations

import base64
import html
import json
from pathlib import Path
import zipfile
from typing import Any, Mapping


def _load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _text(value: Any) -> str:
    if value is None:
        return "Not recorded"
    if isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False, indent=2, default=str)


def _safe(value: Any) -> str:
    return html.escape(_text(value), quote=True)


def _timecode(value: Any, origin: float | None) -> str:
    if not isinstance(value, (int, float)) or isinstance(value, bool) or origin is None:
        return "Not recorded"
    seconds = max(0.0, float(value) - origin)
    milliseconds = round(seconds * 1000)
    hours, remainder = divmod(milliseconds, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    whole_seconds, millis = divmod(remainder, 1000)
    return f"{hours:02d}:{minutes:02d}:{whole_seconds:02d}.{millis:03d}"


def _image_data_uri(debug_dir: Path, screenshot_ref: Any) -> str | None:
    if not isinstance(screenshot_ref, str) or not screenshot_ref:
        return None
    root = debug_dir.resolve()
    candidate = (root / screenshot_ref).resolve()
    try:
        candidate.relative_to(root)
        raw = candidate.read_bytes()
    except (OSError, ValueError):
        return None
    extension = candidate.suffix.casefold()
    mime = "image/png" if extension == ".png" else "image/jpeg"
    encoded = base64.b64encode(raw).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def _screen_image(debug_dir: Path, screenshot_ref: Any, label: str) -> str:
    data_uri = _image_data_uri(debug_dir, screenshot_ref)
    if data_uri is None:
        return '<p class="missing">Screenshot file was not retained.</p>'
    return (f'<img loading="lazy" src="{data_uri}" alt="{_safe(label)}">')


def render_screen_prompt_history(debug_dir: Path, *, title: str | None = None) -> str:
    """Return a single self-contained HTML page for one debug episode directory."""
    debug_dir = Path(debug_dir)
    events_path = debug_dir / "events.jsonl"
    events: list[dict[str, Any]] = []
    if events_path.is_file():
        for line in events_path.read_text(encoding="utf-8").splitlines():
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(row, dict):
                events.append(row)

    # Anchor displayed timestamps to game start (elapsed_s == 0), not to the
    # first debug event. Debug capture can begin several seconds into a game.
    game_start_candidates: list[tuple[float, float]] = []
    for row in events:
        elapsed = row.get("elapsed_s")
        if not isinstance(elapsed, (int, float)) or isinstance(elapsed, bool):
            continue
        payload = row.get("payload") if isinstance(row.get("payload"), dict) else {}
        captured_at = payload.get("captured_at_monotonic")
        if not isinstance(captured_at, (int, float)) or isinstance(captured_at, bool):
            captured_at = row.get("timestamp_monotonic")
        if isinstance(captured_at, (int, float)) and not isinstance(captured_at, bool):
            game_start_candidates.append((float(elapsed), float(captured_at) - float(elapsed)))
    origin = min(game_start_candidates, key=lambda candidate: candidate[0])[1] \
        if game_start_candidates else None
    observations: dict[str, dict[str, Any]] = {}
    ocr_by_observation: dict[str, dict[str, Any]] = {}
    game_state_by_observation: dict[str, dict[str, Any]] = {}
    executions_by_observation: dict[str, list[dict[str, Any]]] = {}
    requests: dict[str, dict[str, Any]] = {}
    responses: dict[str, dict[str, Any]] = {}
    model_responses: dict[str, dict[str, Any]] = {}

    for event in events:
        kind = event.get("event_type")
        observation_id = str(event.get("observation_id") or "")
        request_id = str(event.get("request_id") or "")
        payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
        request_id = request_id or str(payload.get("request_id") or "")
        if kind == "observation.captured" and observation_id:
            observations[observation_id] = event
        elif kind == "gcastarter.ppocrv5" and observation_id:
            ocr_by_observation[observation_id] = event
        elif kind == "gcastarter.current_game_state" and observation_id:
            game_state_by_observation[observation_id] = event
        elif kind == "gcastarter.gameplay_execution_evidence" and observation_id:
            executions_by_observation.setdefault(observation_id, []).append(payload)
        elif kind == "model.request.created" and request_id:
            requests.setdefault(request_id, {**event, "request_id": request_id,
                "payload": {**payload,
                    "request_type": payload.get("request_type", "strategic V8"),
                    "model": payload.get("model") or payload.get("model_id"),
                    "request_started_monotonic": payload.get("request_started_monotonic") or
                        payload.get("request_started_monotonic_s") or payload.get("started_at"),
                    "image_index": payload.get("image_index", [])}})
        elif kind == "vlm.request" and request_id:
            requests[request_id] = event
        elif kind == "model.response" and request_id:
            model_responses[request_id] = event
        elif kind == "vlm.response" and request_id:
            responses[request_id] = event

    for request_id, event in model_responses.items():
        previous = responses.get(request_id, {})
        previous_payload = previous.get("payload") if isinstance(
            previous.get("payload"), dict) else {}
        model_payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
        responses[request_id] = {**previous, **event,
            "payload": {**previous_payload, **model_payload}}

    request_cards: list[str] = []
    for index, (request_id, event) in enumerate(requests.items(), start=1):
        payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
        response = responses.get(request_id, {})
        response_payload = (response.get("payload") if
            isinstance(response.get("payload"), dict) else {})
        prompt = _load_json(debug_dir / str(payload.get("prompt_ref") or "")) or {}
        answer = _load_json(debug_dir / str(payload.get("response_ref") or "")) or {}
        if not isinstance(prompt, dict):
            prompt = {}
        if not isinstance(answer, dict):
            answer = {}
        validation = answer.get("validation") or response_payload.get("validation")
        start = payload.get("request_started_monotonic")
        if start is None:
            start = event.get("timestamp_monotonic")
        end = response_payload.get("response_arrived_monotonic")
        if end is None:
            end = response.get("timestamp_monotonic")
        duration = (float(end) - float(start) if isinstance(start, (int, float)) and
            not isinstance(start, bool) and isinstance(end, (int, float)) and
            not isinstance(end, bool) and float(end) >= float(start) else None)
        attached: list[str] = []
        image_rows = prompt.get("images")
        if not isinstance(image_rows, list):
            image_rows = payload.get("image_index", [])
        for image in (image_rows if isinstance(image_rows, list) else ()):
            if not isinstance(image, Mapping):
                continue
            image_id = str(image.get("observation_id") or "")
            source_event = observations.get(image_id, {})
            screenshot = source_event.get("screenshot_ref")
            label = f"Observation {image_id.rsplit(':', 1)[-1] or image_id}"
            captured_at = source_event.get("timestamp_monotonic")
            if captured_at is not None and origin is not None:
                label += f" · trace { _timecode(captured_at, origin) }"
            attached.append(f'<figure>{_screen_image(debug_dir, screenshot, label)}'
                f'<figcaption>{_safe(label)}</figcaption></figure>')
        response_type = str(payload.get("request_type") or "LLM request")
        model = payload.get("model") or "model unavailable"
        status = (response_payload.get("state") or response_payload.get("status") or
                  payload.get("status") or "unknown")
        prompt_text = prompt.get("prompt")
        if prompt_text is None and payload.get("image_index") is not None:
            prompt_text = "Prompt body was not captured in this run."
        raw_response = answer.get("raw_text") or response_payload.get("error")
        request_cards.append(f'''<article class="card request-card searchable" data-kind="request">
<h3 id="request-{index}">Request {index:02d} · {_safe(response_type)}</h3>
<p class="meta">ID <code>{_safe(request_id)}</code> · {_safe(model)} · status {_safe(status)}</p>
<div class="timing"><span><b>Started:</b> {_safe(_timecode(start, origin))}</span>
<span><b>Ended:</b> {_safe(_timecode(end, origin))}</span>
<span><b>End-to-end:</b> {_safe(_timecode(duration, 0.0))}</span></div>
<div class="request-columns"><div><h4>System prompt</h4><pre>{_safe(prompt.get('system_prompt'))}</pre>
<h4>User prompt</h4><pre>{_safe(prompt_text)}</pre>
<h4>Attached screens ({len(attached)})</h4><div class="request-screens">{''.join(attached) or '<p class="missing">No attached screens recorded.</p>'}</div></div>
<div><h4>Raw response or error</h4><pre>{_safe(raw_response)}</pre>
<h4>Parsed response</h4><pre>{_safe(answer.get('parsed'))}</pre>
<h4>Validation record</h4><pre>{_safe(validation)}</pre></div></div></article>''')

    timeline_cards: list[str] = []
    for index, (observation_id, event) in enumerate(observations.items(), start=1):
        payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
        game_time = event.get("elapsed_s")
        caption = f"Screen {index:03d} · {_timecode(event.get('timestamp_monotonic'), origin)}"
        if isinstance(game_time, (int, float)) and not isinstance(game_time, bool):
            caption += f" · game {float(game_time):.1f}s"
        ocr = ocr_by_observation.get(observation_id, {})
        ocr_payload = ocr.get("payload") if isinstance(ocr.get("payload"), dict) else {}
        capabilities = ocr_payload.get("capabilities") if isinstance(
            ocr_payload.get("capabilities"), dict) else {}
        lifecycle = capabilities.get("StartRestart") if isinstance(
            capabilities.get("StartRestart"), dict) else {}
        ocr_summary = (f"OCR: {ocr_payload.get('status', 'not recorded')} · "
            f"lifecycle {lifecycle.get('state', 'unavailable')}")
        state_event = game_state_by_observation.get(observation_id, {})
        state_payload = state_event.get("payload") if isinstance(
            state_event.get("payload"), dict) else {}
        score_state = state_payload.get("score")
        if isinstance(score_state, Mapping) and score_state.get("value") is not None:
            score_source = score_state.get("source_observation_id") or "unknown source"
            game_state_summary = (f"Last accepted score: {score_state['value']} · "
                f"source {score_source}")
        else:
            game_state_summary = "No accepted strategic score measurement yet"
        resources = state_payload.get("health_resources")
        if isinstance(resources, list):
            resource_values = [f"{row.get('name')}: {row.get('value')}"
                for row in resources if isinstance(row, Mapping) and
                row.get("name") and row.get("value") is not None]
            if resource_values:
                game_state_summary += " · " + ", ".join(resource_values)
        execution_rows = executions_by_observation.get(observation_id, ())
        execution_summary = "; ".join(
            f"{row.get('script_id', 'script')} ({row.get('invocation_state', 'unknown')})"
            for row in execution_rows) or "No execution evidence"
        timeline_cards.append(f'''<article class="card screen-card searchable" data-kind="screen">
<h3 id="screen-{index}">{_safe(caption)}</h3>{_screen_image(debug_dir,
    event.get('screenshot_ref'), caption)}<p class="meta">{_safe(ocr_summary)}</p>
<p class="meta">{_safe(game_state_summary)}</p>
<p class="meta">{_safe(execution_summary)}</p></article>''')

    page_title = title or debug_dir.name
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_safe(page_title)} · GCA screen and LLM history</title>
<style>
:root{{color-scheme:dark;--bg:#10151d;--panel:#1a2430;--line:#344453;--ink:#e7eef5;--muted:#a7b6c4;--accent:#87d3ff}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.48 system-ui,sans-serif}}
header{{padding:22px max(18px,calc((100vw - 1500px)/2));background:#172331;border-bottom:1px solid var(--line)}}
main{{max-width:1500px;margin:0 auto;padding:18px}}h1,h2,h3{{line-height:1.2}}h1{{margin:0 0 8px}}
.meta,.missing,figcaption{{color:var(--muted);font-size:.9rem}}.toolbar{{position:sticky;top:0;z-index:5;background:#111a24;padding:10px;border:1px solid var(--line);border-radius:9px}}
.toolbar input{{width:min(100%,680px);background:#0e141c;color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:9px}}
section{{margin:24px 0}}.cards{{display:grid;gap:14px}}.card{{min-width:0;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px}}
.request-columns{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(360px,.85fr);gap:18px;align-items:start}}
.request-columns>div{{min-width:0}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;max-height:640px;overflow:auto;background:#111a24;padding:12px;border-radius:7px}}
.timing{{display:flex;gap:8px 20px;flex-wrap:wrap;padding:10px;background:#111a24;border-radius:7px;margin:12px 0}}.timing b{{color:var(--accent)}}
.request-screens{{display:grid;grid-template-columns:1fr;gap:14px}}figure{{margin:0;padding:8px;background:#111a24;border:1px solid var(--line);border-radius:8px}}
figure img,.screen-card img{{display:block;width:100%;height:auto;max-height:none;object-fit:contain}}.screen-card img{{max-width:1100px}}
figcaption{{padding:6px 2px}}@media(max-width:900px){{.request-columns{{grid-template-columns:1fr}}}}
</style></head><body><header><h1>{_safe(page_title)} · screen and LLM history</h1>
<p>{len(observations)} screens · {len(requests)} LLM calls · standalone page with embedded screenshots</p>
<p>Times use HH:MM:SS.mmm elapsed from the first recorded trace event.</p></header>
<main><div class="toolbar"><input id="search" type="search" placeholder="Filter screens, prompts, responses, scripts…"></div>
<section><h2>LLM requests and responses</h2><div class="cards">{''.join(request_cards) or '<p class="missing">No LLM request records.</p>'}</div></section>
<section><h2>Screen timeline</h2><div class="cards">{''.join(timeline_cards) or '<p class="missing">No screenshots were recorded.</p>'}</div></section>
</main><script>const input=document.getElementById('search');input.addEventListener('input',()=>{{const q=input.value.toLowerCase();for(const card of document.querySelectorAll('.searchable'))card.hidden=!card.textContent.toLowerCase().includes(q);}});</script>
</body></html>'''
    return page


def write_history_zip(html_path: Path, zip_path: Path) -> Path:
    """Store one self-contained HTML file in a downloadable ZIP archive."""
    html_path, zip_path = Path(html_path), Path(zip_path)
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=6) as archive:
        archive.write(html_path, arcname="screen_prompt_history.html")
    return zip_path
