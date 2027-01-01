"""ABTI-compatible benchmark orchestration through the official Kaggle GGA runner."""

from __future__ import annotations

import json
import asyncio
import math
import os
import signal
import shutil
import statistics
import stat
import subprocess
import sys
import tempfile
import concurrent.futures
import hashlib
import threading
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

from tools.gga_runtime import discover_official_gga_runtime
from .gga import OFFICIAL_GAME_ORDER, load_ds01_games, load_practice_games


def _mean_run_aggregate_score(runs: list[Mapping[str, Any]]) -> float | None:
    """Average comparable run-level aggregates without collapsing repeated game IDs."""
    values = [float(run["aggregate_score"]) for run in runs
        if isinstance(run.get("aggregate_score"), (int, float)) and
        not isinstance(run.get("aggregate_score"), bool) and
        math.isfinite(float(run["aggregate_score"]))]
    return sum(values) / len(values) if values else None


def _start_restart_eval_events(output: Path, run_id: str) -> list[dict[str, Any]]:
    """Read only the independently generated lifecycle evaluation events for one episode."""
    from tools.trace.writer import read_trace_jsonl
    events: list[dict[str, Any]] = []
    for path in sorted((output / "episodes").rglob("trace.jsonl")):
        try:
            header, rows = read_trace_jsonl(path)
        except (OSError, ValueError):
            continue
        if str(header.get("run_id") or "") == run_id:
            events.extend(row for row in rows
                if row.get("event_type") == "gcastarter.start_restart_eval")
    return events


def start_restart_eval_limit_reached(events: list[Mapping[str, Any]]) -> bool:
    return any(event.get("event_type") == "gcastarter.start_restart_eval" and
        isinstance(event.get("payload"), Mapping) and
        event["payload"].get("phase") == "evaluation_complete" for event in events)


def summarize_start_restart_evaluation(events: list[Mapping[str, Any]], *,
                                        duration_s: float) -> dict[str, Any]:
    outcomes = []
    open_opportunities: dict[str, dict[str, Any]] = {}
    false_activations = 0
    for event in events:
        payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
        phase = payload.get("phase")
        opportunity_id = str(payload.get("opportunity_id") or "")
        if phase == "opportunity_started" and opportunity_id:
            open_opportunities[opportunity_id] = dict(payload)
        elif phase == "opportunity_evaluated":
            outcomes.append(dict(payload))
            open_opportunities.pop(opportunity_id, None)
        elif phase == "false_activation":
            false_activations += 1
    for pending in open_opportunities.values():
        started_at = pending.get("started_at_s")
        started_at = (float(started_at) if isinstance(started_at, (int, float)) and
            math.isfinite(float(started_at)) else 0.0)
        outcomes.append({**pending, "phase": "opportunity_evaluated", "success": False,
            "duration_s": max(0.0, float(duration_s) - started_at),
            "reason": "episode ended before recovery was verified",
            "result_observation_id": None, "result_screenshot_path": None})
    durations = sorted(float(row["duration_s"]) for row in outcomes
        if isinstance(row.get("duration_s"), (int, float)) and
        math.isfinite(float(row["duration_s"])))
    successes = sum(bool(row.get("success")) for row in outcomes)
    p95 = (durations[min(len(durations) - 1, math.ceil(len(durations) * .95) - 1)]
        if durations else None)
    return {"evaluated_opportunities": len(outcomes),
        "successes": successes,
        "success_rate": successes / len(outcomes) if outcomes else None,
        "mean_recovery_duration_s": (sum(durations) / len(durations) if durations else None),
        "p95_recovery_duration_s": p95,
        "false_recovery_activations": false_activations,
        "duration_limit_s": float(duration_s),
        "opportunities": outcomes,
        "evaluation_events": [dict(event) for event in events]}


def render_start_restart_evaluation_report(games: list[Mapping[str, Any]], *,
                                           duration_s: float,
                                           opportunity_limit: int = 5) -> str:
    lines = ["# Start_Restart evaluation", "",
        f"Duration limit: {duration_s:g}s per game; opportunity target: {opportunity_limit}.", "",
        "| Game | Evaluated | Success rate | Mean duration | P95 duration | False activations |",
        "|---|---:|---:|---:|---:|---:|"]
    for row in games:
        summary = row.get("start_restart_evaluation", {})
        rate = summary.get("success_rate")
        mean = summary.get("mean_recovery_duration_s")
        p95 = summary.get("p95_recovery_duration_s")
        lines.append(f"| {row.get('title', row['game_id'])} | "
            f"{summary.get('evaluated_opportunities', 0)} | "
            f"{'N/A' if rate is None else f'{rate:.1%}'} | "
            f"{'N/A' if mean is None else f'{mean:.2f}s'} | "
            f"{'N/A' if p95 is None else f'{p95:.2f}s'} | "
            f"{summary.get('false_recovery_activations', 0)} |")
    for row in games:
        summary = row.get("start_restart_evaluation", {})
        if not summary.get("opportunities"):
            continue
        lines += ["", f"## {row.get('title', row['game_id'])} evidence", ""]
        for item in summary["opportunities"]:
            outcome = "success" if item.get("success") else "failure"
            lines.append(f"- {item.get('opportunity_id')}: {outcome}, "
                f"{float(item.get('duration_s', 0)):.2f}s; "
                f"reason: {item.get('reason')}; screenshots: "
                f"{item.get('source_screenshot_path') or item.get('source_observation_id')} -> "
                f"{item.get('result_screenshot_path') or item.get('result_observation_id') or 'not observed'}; "
                f"recognition: {item.get('recognition_text', '')!r} -> "
                f"{item.get('result_recognition_text', '')!r}; attempts: "
                f"{json.dumps(item.get('attempts', []), separators=(',', ':'))}")
    return "\n".join(lines) + "\n"


class _Progress:
    def __init__(self, total: int, titles: Mapping[str, str]):
        self.start = time.monotonic()
        self.titles = titles
        self.lock = threading.RLock()

    def line(self, text: str) -> None:
        elapsed = int(time.monotonic() - self.start)
        stamp = f"{elapsed // 60:02d}:{elapsed % 60:02d}"
        with self.lock:
            print(f"{stamp} | {text}", flush=True)

    def started(self, index: int, worker: int, game: str) -> None:
        self.line(f"starting {self.titles[game]}")

    def finished(self, index: int, worker: int, game: str,
                 row: Mapping[str, Any] | None, error: str | None = None) -> None:
        return

def _patch_worker_cleanup(package: Path) -> None:
    """Add a graceful close command to the copied worker runtime."""
    worker = package / "agent_worker.py"
    source = worker.read_text(encoding="utf-8")
    if 'AGENT_CLOSE_COMMAND = "__gga_close_agent__"' in source:
        return
    source = source.replace(
        "TRACEBACK_CHARS = 4000\n",
        'TRACEBACK_CHARS = 4000\nAGENT_CLOSE_COMMAND = "__gga_close_agent__"\n', 1)
    source = source.replace(
        """        while True:
            obs, tools = connection.recv()
            try:
                reply = _action_reply(agent.step(obs, tools))
""",
        """        while True:
            request = connection.recv()
            if request == AGENT_CLOSE_COMMAND:
                try:
                    close = getattr(agent, "close", None)
                    if close is not None:
                        close()
                    connection.send_bytes(b'{\"closed\": true}')
                except Exception as exc:
                    connection.send_bytes(_error_reply(exc).encode())
                return
            obs, tools = request
            try:
                reply = _action_reply(agent.step(obs, tools))
""", 1)
    old_close = """        self._closed = True
        self._inflight = None
        self._signal_group(signal.SIGTERM)
"""
    new_close = """        self._closed = True
        # Give an outstanding decision a bounded chance to return before using
        # the existing process-group kill path.
        if self._inflight is not None:
            try:
                self._inflight.get(timeout=2.0)
                self._exchange_thread.join(timeout=0.25)
            except queue.Empty:
                pass
            self._inflight = None
        exchange_idle = (self._exchange_thread is None or
                         not self._exchange_thread.is_alive())
        if self._process.is_alive() and exchange_idle:
            result = self._exchange(AGENT_CLOSE_COMMAND)
            try:
                # The GCA adapter allows 30 seconds for harness shutdown.
                body, error = result.get(timeout=40.0)
                if error is None:
                    reply = json.loads(body)
                    if "error" in reply:
                        print(f"Agent cleanup failed: {reply['error_class']}: {reply['error']}",
                              file=sys.stderr, flush=True)
            except queue.Empty:
                pass
            self._exchange_thread.join(timeout=0.25)
        self._signal_group(signal.SIGTERM)
"""
    if "AGENT_CLOSE_COMMAND" not in source:
        raise RuntimeError("Could not add graceful cleanup to the pinned GGA worker")
    if ("if request == AGENT_CLOSE_COMMAND:" not in source or
            "request = connection.recv()" not in source or old_close not in source):
        raise RuntimeError("Pinned GGA worker source changed; cleanup patch did not apply")
    source = source.replace(old_close, new_close, 1)
    worker.write_text(source, encoding="utf-8")


def _runtime_overlay(runtime, root: Path) -> Path:
    """Build a writable, per-run game registry over the pinned runtime sources."""
    overlay = root / "official-runtime-overlay"
    package = overlay / "gga"
    if package.is_dir():
        try:
            registered = json.loads((overlay / "games.json").read_text(encoding="utf-8"))["games"]
            readers = json.loads((overlay / "ds01-readers.json").read_text(encoding="utf-8"))
            worker_source = (package / "agent_worker.py").read_text(encoding="utf-8")
            puzzle_id = "15076798_puzzlepuzzle_e4d53e36"
            register_id = "710414_the-register-a-paper-campaign_099e8ef4"
            os_id = "7308302_you-re-the-os_6e4b8ed6"
            if ((overlay / "dataset_provenance.json").is_file() and len(readers) == 10 and
                    len(registered) >= 14 and "__unityBridge" in readers.get(puzzle_id, {}).get("code", "") and
                    "gameAPI?.init" in readers.get(register_id, {}).get("code", "") and
                    registered.get("cavebots", {}).get("start_policy") and
                    registered.get(os_id, {}).get("start_policy") and
                    'AGENT_CLOSE_COMMAND = "__gga_close_agent__"' in worker_source):
                return overlay
        except (OSError, KeyError, json.JSONDecodeError):
            pass
        shutil.rmtree(overlay)
    overlay.mkdir(parents=True, exist_ok=True)
    shutil.copytree(runtime.root / "gga", package, symlinks=True)
    _patch_worker_cleanup(package)
    shutil.copy2(runtime.root / "dataset_provenance.json", overlay / "dataset_provenance.json")
    spec_source = package / "spec.py"
    spec_text = spec_source.read_text(encoding="utf-8")
    if spec_text.count("return ASSETS / self.entry") != 1:
        raise RuntimeError("pinned GGA spec entry path changed; cannot add DS-01 query support")
    spec_source.write_text(spec_text.replace(
        "return ASSETS / self.entry", "return ASSETS / self.entry.split('?', 1)[0]"), encoding="utf-8")
    browser_source = package / "browser.py"
    browser_text = browser_source.read_text(encoding="utf-8")
    if browser_text.count("quote(self.spec.entry)") != 1:
        raise RuntimeError("pinned GGA browser URL builder changed; cannot add DS-01 query support")
    browser_source.write_text(browser_text.replace(
        "quote(self.spec.entry)", "quote(self.spec.entry, safe='/?:=&')"), encoding="utf-8")
    assets = overlay / "assets"
    assets.mkdir()
    for child in (runtime.root / "assets").iterdir():
        (assets / child.name).symlink_to(child, target_is_directory=child.is_dir())
    ds_games = load_ds01_games()
    manifest = json.loads((Path(__file__).resolve().parents[1] / "datasets" / "browser_games_v1" / "manifest.json").read_text())
    manifest_rows = {str(row["candidate_id"]): row for row in manifest.get("games", [])
                     if row.get("status") == "validated"}
    registry_path = overlay / "games.json"
    shutil.copy2(runtime.root / "games.json", registry_path)
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    # These games have explicit, deterministic boot gestures. Cavebots' PLAY
    # location is retained and regression-tested in test_cavebots.py. PyGBag
    # waits for a trusted page gesture before starting its Python event loop.
    registry["games"]["cavebots"]["start_policy"] = [
        {"tool": "click", "params": {"x": 800, "y": 335, "button": "left"}},
    ]
    for game_id, game in ds_games.items():
        target = assets / "ds01" / game_id
        target.parent.mkdir(parents=True, exist_ok=True)
        target.symlink_to(game.directory, target_is_directory=True)
        validation = manifest_rows[game_id].get("validation", {})
        task_id = validation.get("task_id")
        import yaml
        task = yaml.safe_load((Path(__file__).resolve().parents[1] / "catalog" / "tasks" /
                               game_id / f"{task_id}.yaml").read_text(encoding="utf-8"))
        api = game.directory / "game_api.js"
        digest = hashlib.sha256(api.read_bytes()).hexdigest()
        entry = f"ds01/{game_id}/index.html{task.get('game_url_suffix', '')}"
        row = {"title": game.title, "genre": game.genre or "browser game",
               "description": game.description, "entry": entry,
               "viewport": [game.width, game.height], "controls": game.controls,
               "minutes": 10, "start_policy": [], "scoring": {
                   "metric": "score", "direction": "maximize", "reference": game.reference,
                   "floor": game.floor}, "split": "unassigned", "published": False}
        if game_id == "7308302_you-re-the-os_6e4b8ed6":
            row["start_policy"] = [
                {"tool": "click", "params": {"x": 640, "y": 360, "button": "left"}},
            ]
        registry["games"][game_id] = row
        # game_api.js is shipped with and loaded by the validated bundle. Pin it
        # for this run and expose its evaluator-only engine reading to GGA.
        evaluator = task.get("evaluator_config") or {}
        fields = evaluator.get("aggregate_score_fields") or [evaluator.get("score_field")]
        fields = [field for field in fields if isinstance(field, str) and field]
        if not fields:
            raise ValueError(f"{game_id}/{task_id}: validated task has no direct score field")
        paths = json.dumps([field.split(".") for field in fields], separators=(",", ":"))
        reader_code = ""
        if game_id == "15076798_puzzlepuzzle_e4d53e36":
            # The pinned evaluator delegates to the existing Unity adapter. Install
            # its established WASM bridge before the loader script runs, configure
            # the matching profile, then let the adapter initialize the task.
            from tools.unity_webgl.profile import load_profile_for_game
            from tools.unity_webgl.runtime import bridge_script, configure_script

            profile = load_profile_for_game(game_id)
            if profile is None:
                raise RuntimeError(f"Missing validated Unity profile for {game_id}")
            reader_code = (bridge_script() + "\n" + configure_script(profile) +
                           "\nwindow.gameAPI.init();\n")
        elif game_id == "710414_the-register-a-paper-campaign_099e8ef4":
            # init() waits for the native map to mount, starts the URL-pinned
            # scenario, and verifies its seed before the evaluator begins.
            reader_code = ("Promise.resolve().then(()=>window.gameAPI?.init?.())"
                           ".catch(error=>console.error('GGA task initialization failed',error));\n")
        reader_code += ("globalThis.__ggaGroundTruthRead=()=>{const s=globalThis.gameAPI?.getState?.();"
                       "if(!s)return null;const paths=" + paths + ";"
                       "const vals=paths.map(p=>p.reduce((v,k)=>v==null?undefined:v[k],s));"
                       "if(vals.some(v=>!Number.isFinite(v)))return null;const value=vals.reduce((a,v)=>a+v,0);"
                       "const t=s.terminal?.isTerminal;const playing=s.status==='playing'||s.status==='running';"
                       "return {state:t?'terminal':playing?'playing':s.status==='ready'?'menu':'loading',"
                       "value,details:{source:'validated gameAPI engine score',gameId:s.gameId,fields:paths}}};")
        reader_path = overlay / "ds01-readers.json"
        reader_path.parent.mkdir(exist_ok=True)
        generated = json.loads(reader_path.read_text()) if reader_path.exists() else {}
        generated[game_id] = {"game": game_id, "hook": f"ds01/{game_id}/game_api.js",
                              "sha256": digest, "code": reader_code,
                              "reference": game.reference, "floor": game.floor}
        reader_path.write_text(json.dumps(generated, indent=2) + "\n", encoding="utf-8")
    registry_path.write_text(json.dumps(registry, indent=2) + "\n", encoding="utf-8")
    return overlay


def _lumine_image_only_overlay(overlay: Path) -> Path:
    """Add an opt-in, API-compatible current-image-only observation query."""
    protocol = overlay / "gga" / "protocol.py"
    protocol_text = protocol.read_text(encoding="utf-8")
    field = "    image_captured_elapsed_s: float | None = None\n"
    if field not in protocol_text:
        marker = "    history: list[tuple[float, bytes]] = field(default_factory=list)\n"
        if protocol_text.count(marker) != 1:
            raise RuntimeError("pinned GGA Observation fields changed; cannot add image timing")
        protocol.write_text(protocol_text.replace(marker, marker + field), encoding="utf-8")
    acquisition_field = "    browser_capture_latency_s: float | None = None\n"
    protocol_text = protocol.read_text(encoding="utf-8")
    if acquisition_field not in protocol_text:
        marker = field
        if protocol_text.count(marker) != 1:
            raise RuntimeError("pinned GGA Observation timing fields changed; cannot add capture latency")
        protocol.write_text(protocol_text.replace(marker, marker + acquisition_field), encoding="utf-8")

    browser = overlay / "gga" / "browser.py"
    browser_text = browser.read_text(encoding="utf-8")
    browser_changes = (
        ("        self._pictures: dict[int, bytes] = {}   # episode frame number -> its picture\n",
         "        self._pictures: dict[int, bytes] = {}   # episode frame number -> its picture\n"
         "        self._picture_acquisition_latency_s: dict[int, float] = {}\n"),
        ("        fresh = await self._shots_after(ended, quiet=False, wait_s=self._picture_wait(frame))\n",
         "        fresh = await self._shots_after(ended, quiet=False, wait_s=self._picture_wait(frame))\n"
         "        self._picture_acquisition_latency_s[frame] = time.monotonic() - started\n"),
        ("            self._ended.pop(old, None)\n",
         "            self._ended.pop(old, None)\n"
         "            self._picture_acquisition_latency_s.pop(old, None)\n"),
    )
    for old, new in browser_changes:
        if new not in browser_text:
            if browser_text.count(old) != 1:
                raise RuntimeError("pinned GGA CDP capture code changed; cannot measure frame acquisition")
            browser_text = browser_text.replace(old, new)
    browser.write_text(browser_text, encoding="utf-8")

    gateway = overlay / "gga" / "gateway.py"
    gateway_text = gateway.read_text(encoding="utf-8")
    route_old = "    @app.get(\"/observation\")\n    def observation():\n"
    route_new = ("    @app.get(\"/observation\")\n"
                 "    def observation(current_image_only: bool = False):\n")
    if route_new not in gateway_text:
        if gateway_text.count(route_old) != 1:
            raise RuntimeError("pinned GGA observation route changed; cannot add image-only mode")
        gateway_text = gateway_text.replace(route_old, route_new)
    response_old = ('        return {"image_b64": b64(obs.image), "elapsed_s": obs.elapsed_s, "info": obs.info,\n'
                    '                "frames": strip(obs.frames), "history": strip(obs.history), "held": obs.held,\n'
                    '                "program_left_s": obs.program_left_s, "last_action": obs.last_action,\n'
                    '                "frame": obs.frame, "program": obs.program}\n')
    response_new = ('        capture_elapsed = (obs.image_captured_elapsed_s\n'
                    '                           if obs.image_captured_elapsed_s is not None\n'
                    '                           else (obs.frames[-1][0] if obs.frames else obs.elapsed_s))\n'
                    '        return {"image_b64": b64(obs.image), "elapsed_s": obs.elapsed_s, "info": obs.info,\n'
                    '                "image_captured_elapsed_s": capture_elapsed,\n'
                    '                "browser_capture_latency_s": obs.browser_capture_latency_s,\n'
                    '                "frames": [] if current_image_only else strip(obs.frames),\n'
                    '                "history": [] if current_image_only else strip(obs.history), "held": obs.held,\n'
                    '                "program_left_s": obs.program_left_s, "last_action": obs.last_action,\n'
                    '                "frame": obs.frame, "program": obs.program}\n')
    if response_new not in gateway_text:
        if gateway_text.count(response_old) != 1:
            raise RuntimeError("pinned GGA observation serialization changed; cannot omit frame history")
        gateway_text = gateway_text.replace(response_old, response_new)
    gateway.write_text(gateway_text, encoding="utf-8")

    client = overlay / "gga" / "client.py"
    client_text = client.read_text(encoding="utf-8")
    if "import os\n" not in client_text:
        client_text = client_text.replace("import json\n", "import json\nimport os\n", 1)
    client_old = '        raw = self._request("/observation")\n'
    client_new = ('        image_only = os.environ.get("GCA_GGA_CURRENT_IMAGE_ONLY") == "1"\n'
                  '        path = "/observation?current_image_only=1" if image_only else "/observation"\n'
                  '        raw = self._request(path)\n')
    if client_new not in client_text:
        if client_text.count(client_old) != 1:
            raise RuntimeError("pinned GGA client observation call changed; cannot request image-only mode")
        client_text = client_text.replace(client_old, client_new)
    client_old = '                           program=raw.get("program") or [], history=strip("history"))\n'
    client_new = ('                           program=raw.get("program") or [], history=strip("history"),\n'
                  '                           image_captured_elapsed_s=raw.get("image_captured_elapsed_s"),\n'
                  '                           browser_capture_latency_s=raw.get("browser_capture_latency_s"))\n')
    if client_new not in client_text:
        if client_text.count(client_old) != 1:
            raise RuntimeError("pinned GGA Observation constructor changed; cannot pass image timing")
        client_text = client_text.replace(client_old, client_new)
    client.write_text(client_text, encoding="utf-8")

    game = overlay / "gga" / "game.py"
    game_text = game.read_text(encoding="utf-8")
    publish_old = '''        pictures = b.frame_pictures(n, upto=state["frame"])
        image = pictures[-1][2] if pictures else (b.last_frame() or (0, b""))[1]
        # the frames since the observation handed out last, before these: the kept ones, spread
        first, last = seen + 1, state["episode_frame"] - n
        kept = b.frame_pictures(last - seen, upto=state["frame"] - n) if last >= first else []
        history = pick_history(kept, first, last)
        obs = Observation(image, round(state["elapsed"], 2), self._info(state["remaining"]),
                          [(round(t, 3), jpeg) for _, t, jpeg in pictures], state["held"],
                          round(state["program_left"], 2), state["last_action"],
                          state["episode_frame"], state["program"],
                          [(round(t, 3), jpeg) for _, t, jpeg in history])
'''
    publish_new = '''        image_only = os.environ.get("GCA_GGA_CURRENT_IMAGE_ONLY") == "1"
        pictures = b.frame_pictures(1 if image_only else n, upto=state["frame"])
        latest = pictures[-1] if pictures else None
        fallback = b.last_frame()
        image = latest[2] if latest else (fallback or (0, b""))[1]
        capture_elapsed = latest[1] if latest else (fallback[0] if fallback else state["elapsed"])
        capture_latency = b._picture_acquisition_latency_s.get(state["frame"])
        if image_only:
            history = []
            frames = []
        else:
            # the frames since the observation handed out last, before these: the kept ones, spread
            first, last = seen + 1, state["episode_frame"] - n
            kept = b.frame_pictures(last - seen, upto=state["frame"] - n) if last >= first else []
            history = pick_history(kept, first, last)
            frames = [(round(t, 3), jpeg) for _, t, jpeg in pictures]
        obs = Observation(image, round(state["elapsed"], 2), self._info(state["remaining"]),
                          frames, state["held"], round(state["program_left"], 2),
                          state["last_action"], state["episode_frame"], state["program"],
                          [(round(t, 3), jpeg) for _, t, jpeg in history],
                          image_captured_elapsed_s=capture_elapsed,
                          browser_capture_latency_s=capture_latency)
'''
    if publish_new not in game_text:
        if game_text.count(publish_old) != 1:
            raise RuntimeError("pinned GGA game observation assembly changed; cannot skip frame history")
        game_text = game_text.replace(publish_old, publish_new)
    if "import os\n" not in game_text:
        if "import logging\n" not in game_text:
            raise RuntimeError("pinned GGA game imports changed; cannot gate image-only assembly")
        game_text = game_text.replace("import logging\n", "import logging\nimport os\n", 1)
    game.write_text(game_text, encoding="utf-8")
    return overlay


def run_official_gga_benchmark(
    *, args: Any, config: dict[str, Any], agent_config: Mapping[str, Any],
    output: Path, run_id: str, run_count: int, base_seed: int,
    duration_s: float, selected_ids: tuple[str, ...], repeat_same_seed: bool,
) -> int:
    """Run every selected game through the pinned GGA runner and shared adapter."""
    from .benchmark_console import (
        print_v4_console_summary, v4_trace_metrics,
        write_step3_operation_timing_report)

    runtime = discover_official_gga_runtime().activate()
    ds_games = load_ds01_games()
    output.mkdir(parents=True, exist_ok=True)
    official_root = output / "official_runtime"
    official_root.mkdir(parents=True, exist_ok=True)
    image_only_observations = agent_config.get("agent_kind") in {"lumine2", "lumine2-cpu"}
    overlay = (_runtime_overlay(runtime, official_root)
               if image_only_observations or any(game in ds_games or game == "cavebots" for game in selected_ids)
               else runtime.root)
    if image_only_observations:
        overlay = _lumine_image_only_overlay(overlay)
    workers = max(1, int(getattr(args, "workers", 1)))
    browser_source = runtime.root / "kit" / "browsers"
    browser_root = official_root / "playwright-browsers"
    if browser_source.is_dir() and not browser_root.is_dir():
        # The Kaggle input mount clears executable bits. Match the starter
        # notebook's copy-and-chmod setup without changing the pinned checkout.
        shutil.copytree(browser_source, browser_root)
        for directory, _subdirs, filenames in os.walk(browser_root):
            path = Path(directory)
            path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
            for filename in filenames:
                child = path / filename
                child.chmod(child.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    python_packages = official_root / "python-packages"
    _install_official_playwright(runtime, python_packages)
    evaluator_bootstrap = Path(__file__).resolve().parents[1] / "tools" / "gga_local_evaluator" / "bootstrap"
    agent_config_path = output / "official_agent_config.json"
    agent_config_path.write_text(json.dumps(dict(agent_config), indent=2) + "\n", encoding="utf-8")
    ds_reader_config = overlay / "ds01-readers.json"
    config["runtime"] = {**runtime.identity, "execution": "official local runner",
                          "score_source": "locally evaluated with SHA-pinned GGA Reader hooks",
                          "score_label": "local evaluation; not official Kaggle score readers",
                          "game_registry_overlay": ("official_runtime/official-runtime-overlay/"
                                                    if overlay != runtime.root else None),
                          "observation_payload": ("current_image_only" if image_only_observations
                                                  else "official_default"),
                          "local_runtime_extension": (
                              "API-compatible current-image-only observation query in per-run overlay"
                              if image_only_observations else None),
                          "worker_count": workers}
    config["runtime_artifact_directory"] = "official_runtime/"
    (output / "config.json").write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")

    titles = {**{game_id: game.title for game_id, game in load_practice_games().items()},
              **{game_id: game.title for game_id, game in ds_games.items()}}
    progress = _Progress(len(selected_ids) * run_count, titles)
    print(f"Benchmark {config.get('benchmark_version', 'custom')} | run {run_id} | "
          f"{len(selected_ids)} games | {duration_s:g}s/episode | workers={workers} | "
          f"inference={config.get('model', 'configured agent')} / {config.get('reasoning_effort', 'configured')} ", flush=True)
    all_runs: list[dict[str, Any]] = []
    adapter_path = Path(__file__).resolve().parents[1] / "agents" / "gga_adapter.py"
    for index in range(run_count):
        seed = base_seed if repeat_same_seed else base_seed + index
        current_run_id = f"{run_id}_r{index + 1:02d}"
        game_rows: list[dict[str, Any]] = []
        worker_lock = threading.Lock()
        def execute(indexed_game: tuple[int, str]) -> tuple[str, dict[str, Any] | None, str | None]:
            index_in_run, game_id = indexed_game
            worker = threading.get_ident()
            with worker_lock:
                worker_number = worker_ids.setdefault(worker, len(worker_ids) + 1)
            global_index = index * len(selected_ids) + index_in_run + 1
            _notify_gcastarter_game_started(args, config, titles.get(game_id, game_id))
            progress.started(global_index, worker_number, game_id)
            job_id = f"{current_run_id}_{index_in_run + 1:02d}_{game_id}"
            runner_output = official_root / job_id
            runner_output.mkdir(parents=True, exist_ok=True)
            env = dict(os.environ)
            env.update({
                "GCA_GGA_RUNTIME_PATH": str(overlay),
                "GCA_GGA_AGENT_CONFIG": str(agent_config_path),
                "GCA_GGA_TRACE_ROOT": str(output), "GCA_GGA_RUN_ID": job_id,
                "GCA_GGA_ARTIFACT_PROFILE": str(config.get("artifact_profile", "lean")),
                "GGA_HEADLESS": "1", "GGA_SEED": str(seed),
                "__EGL_VENDOR_LIBRARY_FILENAMES": "/usr/share/glvnd/egl_vendor.d/10_nvidia.json",
                "PYTHONPATH": os.pathsep.join((str(evaluator_bootstrap), str(python_packages), str(overlay),
                    str(adapter_path.parents[1]), env.get("PYTHONPATH", ""))).rstrip(os.pathsep),
            })
            if image_only_observations:
                env["GCA_GGA_CURRENT_IMAGE_ONLY"] = "1"
            if ds_reader_config.is_file():
                env["GCA_GGA_DS01_READER_CONFIG"] = str(ds_reader_config)
            if browser_root.is_dir():
                env["PLAYWRIGHT_BROWSERS_PATH"] = str(browser_root)
            command = [sys.executable, "-m", "gga.runner", "--game", game_id,
                       "--agent", str(adapter_path), "--minutes", str(duration_s / 60),
                       "--out", str(runner_output)]
            log_path = output / f"{job_id}.official-runner.log"
            try:
                with log_path.open("w", encoding="utf-8") as log:
                    process = subprocess.Popen(command, cwd=overlay, env=env, stdout=subprocess.PIPE,
                        stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace", bufsize=1)
                    assert process.stdout is not None
                    reached_opportunity_limit = threading.Event()
                    stop_watch = threading.Event()
                    eval_mode = config.get("evaluation_mode") == "start_restart"
                    def watch_recovery_evaluation() -> None:
                        while not stop_watch.wait(0.2):
                            events = _start_restart_eval_events(output, job_id)
                            if start_restart_eval_limit_reached(events):
                                reached_opportunity_limit.set()
                                try:
                                    process.send_signal(signal.SIGINT)
                                except (OSError, ProcessLookupError):
                                    pass
                                return
                            if process.poll() is not None:
                                return
                    watcher = (threading.Thread(target=watch_recovery_evaluation,
                        name=f"start-restart-eval-{game_id}", daemon=True)
                        if eval_mode else None)
                    if watcher is not None:
                        watcher.start()
                    for line in process.stdout:
                        log.write(line); log.flush()
                    return_code = process.wait()
                    stop_watch.set()
                    if watcher is not None:
                        watcher.join(timeout=2.0)
                if eval_mode:
                    if return_code and not reached_opportunity_limit.is_set():
                        raise RuntimeError(f"runner exit {return_code}; log={log_path}")
                    events = _start_restart_eval_events(output, job_id)
                    summary = summarize_start_restart_evaluation(events, duration_s=duration_s)
                    summary["stopped_at_opportunity_limit"] = reached_opportunity_limit.is_set()
                    summary["run_id"] = job_id
                    row = {"game_id": game_id, "title": titles[game_id],
                        "status": "complete", "raw_score": None,
                        "normalized_score": None, "steps": 0,
                        "start_restart_evaluation": summary}
                    progress.finished(global_index, worker_number, game_id, row)
                    return game_id, row, None
                if return_code:
                    raise RuntimeError(f"runner exit {return_code}; log={log_path}")
                run = _read_official_run(runtime=runtime, runner_output=runner_output, output=output,
                    run_id=job_id, seed=seed, game_ids=(game_id,),
                    include_v4_console_metrics=(
                        agent_config.get("gcastarter_architecture") == "target_v4"),
                    v4_trace_metrics=v4_trace_metrics)
                row = run["games"][0]
                row["title"] = titles[game_id]
                progress.finished(global_index, worker_number, game_id, row)
                return game_id, row, None
            except Exception as exc:
                failure = {"game_id": game_id, "title": titles[game_id], "status": "failed",
                           "raw_score": None, "normalized_score": None, "steps": 0,
                           "error": f"{type(exc).__name__}: {exc}"}
                progress.finished(global_index, worker_number, game_id, None, failure["error"])
                return game_id, failure, failure["error"]

        worker_ids: dict[int, int] = {}
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers,
                                                    thread_name_prefix="gga-game") as pool:
            futures = [pool.submit(execute, (game_index, game_id))
                       for game_index, game_id in enumerate(selected_ids)]
            for future in concurrent.futures.as_completed(futures):
                _game_id, row, _error = future.result()
                if row is not None:
                    game_rows.append(row)
        game_rows.sort(key=lambda row: selected_ids.index(row["game_id"]))
        all_runs.append({"run_id": current_run_id, "seed": seed, "games": game_rows,
                         "aggregate_score": sum(float(row.get("normalized_score") or 0)
                             for row in game_rows) / max(1, len(selected_ids))})

    from .benchmark_results import aggregate_gga_metrics, append_gga_run_result_row

    if config.get("evaluation_mode") == "start_restart":
        games = [row for run in all_runs for row in run.get("games", [])]
        completed = all(row.get("status") == "complete" for row in games)
        results = {"schema_version": 1,
            "status": "complete" if completed else "incomplete",
            "evaluation_mode": "start_restart",
            "duration_s_per_game": duration_s,
            "start_restart_opportunity_limit": int(config.get(
                "start_restart_opportunity_limit", 5)),
            "config": config, "runs": all_runs, "games": games,
            "postmortem_analysis": {"status": "skipped", "reason":
                "Start_Restart evaluation mode disables strategic post-game analysis"}}
        (output / "results.json").write_text(json.dumps(results, indent=2,
            allow_nan=False) + "\n", encoding="utf-8")
        report = render_start_restart_evaluation_report(games, duration_s=duration_s,
            opportunity_limit=int(config.get("start_restart_opportunity_limit", 5)))
        report_path = output / "start_restart_eval.md"
        report_path.write_text(report, encoding="utf-8")
        (output / "results.md").write_text(report, encoding="utf-8")
        print(json.dumps({"status": results["status"], "mode": "start_restart",
            "output": str(output)}, indent=2), flush=True)
        return 0 if completed else 2

    execution_status = _execution_status(all_runs, run_count, selected_ids)
    metrics = aggregate_gga_metrics(all_runs)
    scored = metrics["scoring_coverage"]["scored"]
    score_status = ("unavailable" if scored == 0 else
                    "complete" if scored == metrics["scoring_coverage"]["total"] else "partial")
    results = {
        "schema_version": 2,
        # Execution completion is independent of evaluator score availability.
        # The participant checkout intentionally ships no score readers; scores
        # are supplied only by the evaluator gateway.
        "status": execution_status,
        "execution_status": execution_status,
        "scoring_status": score_status,
        "duration_s_per_game": duration_s,
        "artifact_profile": config.get("artifact_profile", "lean"),
        "score_source": "local_gga_reader",
        "score_label": "locally evaluated; not official Kaggle score readers",
        "config": config,
        "runs": all_runs,
        "aggregate_score": _mean_run_aggregate_score(all_runs),
        "metrics": metrics,
    }
    if set(OFFICIAL_GAME_ORDER).issubset(selected_ids) and set(ds_games).issubset(selected_ids):
        results["group_aggregates"] = {}
        for group, member_ids in (("official_four", set(OFFICIAL_GAME_ORDER)),
                                  ("ds01_ten", set(ds_games))):
            rows = [row for run in all_runs for row in run["games"]
                    if row["game_id"] in member_ids]
            scored_group = [row for row in rows if row.get("raw_score") is not None and
                            isinstance(row.get("normalized_score"), (int, float))]
            results["group_aggregates"][group] = {
                "scored": len(scored_group), "attempted": len(member_ids) * run_count,
                "coverage": len(scored_group) / (len(member_ids) * run_count),
                "mean_normalized_score": sum(float(row.get("normalized_score") or 0)
                    for row in rows) / (len(member_ids) * run_count),
            }
    results["scoring_coverage"] = results["metrics"]["scoring_coverage"]
    model_response_samples = [latency for run in all_runs for row in run["games"]
                              for latency in row.get("model_response_latency_s", [])]
    results["metrics"]["model_response_latency_s"] = \
        _model_response_latency_summary(model_response_samples)
    inference_samples = [latency for run in all_runs for row in run["games"]
                         for latency in row.get("inference_latency_samples_s", [])]
    results["metrics"]["inference_latency_s"] = _summary(inference_samples)
    postmortem = _run_postmortem_if_enabled(output, bool(config.get("no_postmortem")))
    results["postmortem_analysis"] = postmortem
    (output / "results.json").write_text(json.dumps(results, indent=2, allow_nan=False) + "\n",
                                        encoding="utf-8")
    step3_timing_report = write_step3_operation_timing_report(
        output, game_ids=selected_ids, game_titles=titles)
    report = ["# Official GGA Benchmark Results", "", f"- Execution status: `{results['status']}`",
              f"- Runtime: `{runtime.harness_describe}` (protocol API {runtime.protocol_api_version})",
              f"- Scoring status: `{score_status}`",
              f"- Scoring coverage: `{scored}/{metrics['scoring_coverage']['total']}`",
              f"- Aggregate normalized score: `{results['aggregate_score']}`", "",
              "| Game | Status | Raw | Normalized | Steps | Actions |", "|---|---|---:|---:|---:|---:|"]
    for run in all_runs:
        for row in run["games"]:
            report.append(f"| {row.get('title', row['game_id'])} | {row['status']} | {row.get('raw_score')} | "
                          f"{row.get('normalized_score')} | {row.get('steps')} | "
                          f"{row.get('effective_actions')} |")
    report.append("")
    if postmortem["status"] == "skipped":
        report.append("Post-game analysis skipped by request.")
    else:
        report.append(f"Post-mortem analysis: `{postmortem['status']}`; report: `{postmortem['report']}`.")
    if step3_timing_report is not None:
        report.append(f"Step 3 operation timings: `{step3_timing_report.name}`.")
    report.append("")
    (output / "results.md").write_text("\n".join(report), encoding="utf-8")
    if step3_timing_report is not None:
        print(f"Step 3 operation timing report: {step3_timing_report}", flush=True)
    if _should_publish_standard_result(config, results, selected_ids, duration_s):
        append_gga_run_result_row(results, str(config["benchmark_version"]),
                                  protocol="300s" if duration_s == 300 else "600s")
    if agent_config.get("gcastarter_architecture") == "target_v4":
        print_v4_console_summary(all_runs, list(selected_ids))
    else:
        print("Scores", flush=True)
        for run in all_runs:
            for row in run["games"]:
                raw = row.get("raw_score")
                normalized = row.get("normalized_score")
                normalized_text = ("N/A" if not isinstance(normalized, (int, float)) else
                                   f"{normalized:.6f}")
                print(f"{row['game_id']} raw={'N/A' if raw is None else raw} "
                      f"normalized={normalized_text}", flush=True)
        average = results["aggregate_score"]
        print("average normalized score across games=" +
              ("N/A" if not isinstance(average, (int, float)) else f"{average:.6f}"), flush=True)
        print(_format_model_response_latency(
            results["metrics"]["model_response_latency_s"]), flush=True)
    debug_config = config.get("debug")
    debug_enabled = (isinstance(debug_config, Mapping) and debug_config.get("enabled"))
    v4_debug_enabled = bool(agent_config.get("gcav4_debug"))
    if v4_debug_enabled or (debug_enabled and not agent_config.get("gcastarter_debug")):
        for archive in _write_html_history_archives(output):
            print(f"html_download={archive}", flush=True)
    return 0 if results["status"] == "complete" else 2


def _write_html_history_archives(output: Path) -> list[Path]:
    """Publish the newest GCA or V4 debug traces and restart the HTML server."""
    from tools.gcastarter import _publish_screen_history

    _publish_screen_history(output)
    return sorted((output / "html").glob("*/screen_prompt_history.zip"))


def _run_postmortem_if_enabled(output: Path, skip: bool) -> dict[str, Any]:
    """Run all post-game analysis only when it was not explicitly disabled."""
    if skip:
        return {"status": "skipped", "reason": "disabled by --no-postmortem"}
    try:
        from tools.gga_postmortem import run_postmortem
        return run_postmortem(output)
    except Exception as exc:
        return {"status": "failed", "report": "postmortem/postmortem.md",
            "episodes": 0, "visual_review_failures": 0,
            "last_error": f"{type(exc).__name__}: {exc}"[:500]}


def _should_publish_standard_result(config: Mapping[str, Any], results: Mapping[str, Any],
                                    selected_ids: tuple[str, ...], duration_s: float) -> bool:
    """Only standard-duration, full-suite completed runs update cumulative results."""
    return bool(config.get("benchmark_version") and not config.get("gcav4_learning_ablation")
                and not config.get("gcav4_architecture_variant")
        and results.get("status") == "complete" and selected_ids == OFFICIAL_GAME_ORDER and duration_s in {300, 600})


def _execution_status(all_runs: list[dict[str, Any]], run_count: int,
                      selected_ids: tuple[str, ...]) -> str:
    """Report whether every requested episode ran, independent of score access."""
    if len(all_runs) != run_count:
        return "partial"
    for run in all_runs:
        games = run.get("games", [])
        if len(games) != len(selected_ids):
            return "partial"
        by_id = {row.get("game_id"): row for row in games}
        if set(by_id) != set(selected_ids):
            return "partial"
        if any(by_id[game_id].get("status") != "complete" for game_id in selected_ids):
            return "partial"
    return "complete"


def _install_official_playwright(runtime, target: Path) -> None:
    """Use the browser-matched Playwright wheel shipped with the Kaggle runtime.

    The project's own Playwright version is intentionally untouched. The
    official runner subprocess gets this isolated target first on PYTHONPATH,
    matching the starter notebook's offline wheel installation.
    """
    wheel_dir = runtime.root / "kit" / "wheels"
    expected_wheels = ("playwright-1.60.0-py3-none-manylinux1_x86_64.whl",
                       "pyee-13.0.1-py3-none-any.whl")
    missing = [name for name in expected_wheels if not (wheel_dir / name).is_file()]
    if missing:
        raise FileNotFoundError(
            "official GGA wheelhouse is missing required runtime packages: " + ", ".join(missing))
    if target.is_dir():
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="gga-python-packages-", dir=target.parent) as temp:
        staged = Path(temp) / "site-packages"
        command = [sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
                   "--no-index", "--no-deps", "--find-links", str(wheel_dir),
                   "--target", str(staged), "playwright==1.60.0", "pyee==13.0.1"]
        completed = subprocess.run(command, capture_output=True, text=True, timeout=120)
        if completed.returncode:
            details = (completed.stderr or completed.stdout).strip()[-3000:]
            raise RuntimeError(f"cannot install official GGA Python wheels: {details}")
        staged.replace(target)


def _read_official_run(*, runtime, runner_output: Path, output: Path,
                       run_id: str, seed: int, game_ids: tuple[str, ...],
                       include_v4_console_metrics: bool = False,
                       v4_trace_metrics: Any = None) -> dict[str, Any]:
    scorer = runtime.import_module("gga.scoring")
    summary, _means = scorer.summarize_run(runner_output)
    score_by_game = {row["game"]: row for row in summary}
    game_rows: list[dict[str, Any]] = []
    for game_id in game_ids:
        source_dir = runner_output / game_id
        meta_path = source_dir / "episode.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
        score = score_by_game.get(game_id, {})
        normalized_score = score.get("score")
        ds_game = load_ds01_games().get(game_id)
        if ds_game is not None:
            normalized_score = None
            raw_value = meta.get("raw_best")
            if isinstance(raw_value, (int, float)):
                normalized_score = meta.get("score")
                if not isinstance(normalized_score, (int, float)):
                    from .gga import normalize_gga_score
                    normalized_score = normalize_gga_score(raw_value, ds_game.reference,
                        ds_game.direction, ds_game.floor)
        episode_id = f"{run_id}_{game_id}"
        evidence_dir = output / "episodes" / episode_id
        evidence_dir.mkdir(parents=True, exist_ok=True)
        if meta_path.is_file():
            (evidence_dir / "official_episode.json").write_bytes(meta_path.read_bytes())
        steps_path = source_dir / "steps.jsonl"
        if steps_path.is_file():
            (evidence_dir / "official_steps.jsonl").write_bytes(steps_path.read_bytes())
        steps = _read_jsonl(steps_path)
        # Stable project-level artifacts retain the official payloads while
        # explicitly labeling their evaluator-only score provenance.
        projected_episode = {**meta, "raw_score": meta.get("raw_best"),
                             "normalized_score": normalized_score,
                             "score_source": "local_gga_reader",
                             "score_label": "locally evaluated; not official Kaggle score readers"}
        (evidence_dir / "episode.json").write_text(
            json.dumps(projected_episode, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        projected_steps = [{**step, "score_source": "local_gga_reader"} for step in steps]
        (evidence_dir / "steps.jsonl").write_text(
            "".join(json.dumps(step, allow_nan=False) + "\n" for step in projected_steps),
            encoding="utf-8")
        # Evaluation readings are copied into the evaluator trace only after the
        # episode ends. They never enter the GGA observation or agent process.
        append_evaluator_score_events(
            steps_path=steps_path, trace_path=evidence_dir / "trace.jsonl",
            game_id=game_id, episode_id=episode_id, run_id=run_id,
            duration_s=float(meta.get("elapsed_s") or 0), final_reading=meta,
        )
        timing = {"screenshot_capture_s": [], "observation_delivery_s": [],
                  "browser_capture_s": [],
                  "adapter_observation_materialization_s": [],
                  "browser_frame_age_s": [], "image_preparation_s": [],
                  "screenshot_persistence_s": [], "decision_s": [],
                  "observation_to_action_s": [], "action_dispatch_s": []}
        usage_totals = {"prompt_tokens": 0, "completion_tokens": 0,
            "total_tokens": 0, "cached_prompt_tokens": 0}
        usage_counts = {key: 0 for key in usage_totals}
        for step in steps:
            spans = step.get("timings_s") or {}
            if isinstance(spans.get("observation"), (int, float)):
                delivery = float(spans["observation"])
                timing["screenshot_capture_s"].append(delivery)  # historical result key
                timing["observation_delivery_s"].append(delivery)
            if isinstance(spans.get("agent"), (int, float)):
                timing["decision_s"].append(float(spans["agent"]))
                timing["observation_to_action_s"].append(
                    float(spans.get("observation", 0)) + float(spans["agent"]))
            if isinstance(spans.get("action"), (int, float)):
                timing["action_dispatch_s"].append(float(spans["action"]))
        trace_path = evidence_dir / "trace.jsonl"
        trace_events = _read_jsonl(trace_path)
        console_metrics = (v4_trace_metrics(trace_path)
            if include_v4_console_metrics and callable(v4_trace_metrics) else None)
        model_response_latencies = _model_response_latency_samples(trace_events)
        metrics_path = evidence_dir / "trace_metrics.json"
        try:
            trace_metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            trace_metrics = {}
        agent_metrics = trace_metrics.get("agent_metrics")
        if not isinstance(agent_metrics, Mapping):
            agent_metrics = {}
        inference_events = agent_metrics.get("inference_events")
        if not isinstance(inference_events, list):
            inference_events = []
        for event in inference_events:
            if isinstance(event, Mapping):
                value = event.get("image_preparation_latency_s")
                if isinstance(value, (int, float)) and value >= 0:
                    timing["image_preparation_s"].append(float(value))
        for event in trace_events:
            payload = event.get("payload") or {}
            if event.get("event_type") == "observation.available":
                value = payload.get("browser_capture_latency_s")
                if isinstance(value, (int, float)) and value >= 0:
                    timing["browser_capture_s"].append(float(value))
                value = payload.get("browser_frame_age_s")
                if isinstance(value, (int, float)) and value >= 0:
                    timing["browser_frame_age_s"].append(float(value))
                value = payload.get("adapter_observation_materialization_s")
                if isinstance(value, (int, float)) and value >= 0:
                    timing["adapter_observation_materialization_s"].append(float(value))
            elif event.get("event_type") == "evidence.screenshot_persisted":
                value = payload.get("persistence_latency_s")
                if isinstance(value, (int, float)) and value >= 0:
                    timing["screenshot_persistence_s"].append(float(value))
        request_ids = set()
        for event in trace_events:
            if event.get("event_type") not in {"model.request.created", "model.request"}:
                continue
            payload = event.get("payload") or {}
            request_id = payload.get("request_id") or (event.get("correlations") or {}).get("request_id")
            if request_id is not None:
                request_ids.add(str(request_id))
        # Older GameScaling traces predate the canonical contract. Their
        # pending attempt is the closest evidence of an actual POST.
        gs_legacy_ids = set()
        for event in trace_events:
            if event.get("event_type") != "gamescaling.inference_attempt":
                continue
            payload = event.get("payload") or {}
            if payload.get("state") != "pending":
                continue
            request_id = payload.get("request_id") or payload.get("observation_id")
            if request_id is not None:
                gs_legacy_ids.add(str(request_id))
        inference_latencies = []
        response_by_id = {}
        response_without_id = []
        for event in trace_events:
            if event.get("event_type") != "model.response":
                continue
            payload = event.get("payload") or {}
            response_id = payload.get("request_id") or (event.get("correlations") or {}).get("request_id")
            if response_id is None:
                response_without_id.append(event)
            else:
                response_by_id[str(response_id)] = event
        unique_responses = list(response_by_id.values()) + response_without_id
        for event in unique_responses:
            payload = event.get("payload") or {}
            model_usage = payload.get("usage")
            if isinstance(model_usage, Mapping):
                token_aliases = {
                    "prompt_tokens": ("prompt_tokens", "input_tokens"),
                    "completion_tokens": ("completion_tokens", "output_tokens"),
                    "total_tokens": ("total_tokens",),
                }
                event_usage = {}
                for field, aliases in token_aliases.items():
                    raw = next((model_usage.get(name) for name in aliases
                                if model_usage.get(name) is not None), None)
                    if isinstance(raw, (int, float)) and not isinstance(raw, bool):
                        event_usage[field] = int(raw)
                if ("total_tokens" not in event_usage and
                        {"prompt_tokens", "completion_tokens"} <= event_usage.keys()):
                    event_usage["total_tokens"] = (
                        event_usage["prompt_tokens"] + event_usage["completion_tokens"])
                prompt_details = model_usage.get("prompt_tokens_details")
                cached_tokens = model_usage.get("cached_prompt_tokens")
                if cached_tokens is None and isinstance(prompt_details, Mapping):
                    cached_tokens = prompt_details.get("cached_tokens")
                if (isinstance(cached_tokens, (int, float)) and
                        not isinstance(cached_tokens, bool)):
                    event_usage["cached_prompt_tokens"] = max(0, int(cached_tokens))
                for field, value in event_usage.items():
                    usage_totals[field] += value
                    usage_counts[field] += 1
            latency = payload.get("latency_s")
            if isinstance(latency, (int, float)):
                inference_latencies.append(float(latency))
        reported_calls = agent_metrics.get("model_calls")
        if isinstance(reported_calls, (int, float)) and not isinstance(reported_calls, bool):
            reported_calls = max(0, int(reported_calls))
        else:
            reported_calls = 0
        agent_kind = str(agent_metrics.get("agent_kind") or "").casefold()
        game_scaling_episode = (agent_kind == "gamescaling" or bool(gs_legacy_ids) or
            any((event.get("payload") or {}).get("request_type") == "gamescaling"
                for event in trace_events if event.get("event_type") == "model.request.created"))
        if request_ids:
            model_calls = len(request_ids)
        elif game_scaling_episode:
            model_calls = max(len(gs_legacy_ids), reported_calls)
        elif agent_kind in {"cpu", "cpu-only", "cpu_only", "gca_cpu"}:
            model_calls = 0
        elif reported_calls > 0:
            model_calls = reported_calls
        else:
            model_calls = max(len(unique_responses), sum(1 for event in inference_events
                if event.get("stage") in {"response_parsing", "action_translation"} or
                   event.get("http_request_latency_s") is not None))
        if not inference_latencies:
            for event in inference_events:
                if not isinstance(event, Mapping):
                    continue
                latency = event.get("http_request_latency_s")
                if not isinstance(latency, (int, float)):
                    latency = event.get("latency_s")
                if isinstance(latency, (int, float)) and latency >= 0:
                    inference_latencies.append(float(latency))
        agent_usage = agent_metrics.get("tokens")
        if isinstance(agent_usage, Mapping):
            for field in usage_totals:
                value = agent_usage.get(field)
                if (usage_counts[field] == 0 and isinstance(value, (int, float))
                        and not isinstance(value, bool)):
                    usage_totals[field] = int(value)
                    usage_counts[field] = model_calls
        for field in usage_totals:
            value = agent_metrics.get(field)
            if (usage_counts[field] == 0 and isinstance(value, (int, float))
                    and not isinstance(value, bool)):
                usage_totals[field] = int(value)
                usage_counts[field] = model_calls
        if model_calls == 0 and not unique_responses and not inference_events:
            # CPU-only episodes have known zero model/token usage.
            usage = {key: 0 for key in usage_totals}
        else:
            usage = {key: usage_totals[key] if usage_counts[key] >= model_calls else None
                     for key in usage_totals}
        completed_execution_ids: set[str] = set()
        for event in trace_events:
            if event.get("event_type") not in {
                    "action.execution", "action.execution_feedback"}:
                continue
            payload = event.get("payload")
            if not isinstance(payload, Mapping) or payload.get("state") != "completed":
                continue
            correlations = event.get("correlations")
            correlations = correlations if isinstance(correlations, Mapping) else {}
            # The trace contract keeps native IDs in correlations. Some older
            # adapters also copied them into payloads; accept either shape and
            # deduplicate the paired completion and feedback events.
            execution_id = payload.get("execution_id") or correlations.get("execution_id")
            if execution_id is not None and str(execution_id).strip():
                completed_execution_ids.add(str(execution_id))
        completed_programs = len(completed_execution_ids)
        accepted_atomic_actions = sum(bool(step.get("ok")) and step.get("tool") not in
                                      {"skip", "sequence"} for step in steps)
        # The official runner's successful atomic steps realize a high-level
        # execution; adding both populations double-counts the same command.
        # Prefer authoritative GGA execution completions and retain the runner
        # step count only for older episodes without execution trace records.
        effective_actions = (completed_programs if completed_execution_ids
                             else accepted_atomic_actions)
        raw_score = meta.get("raw_best")
        status = "complete" if meta.get("status") == "ok" else str(meta.get("status") or "missing")
        game_rows.append({
            "game_id": game_id,
            "title": game_id,
            "status": status,
            "raw_score": raw_score,
            "normalized_score": normalized_score,
            "score_source": "local_gga_reader" if raw_score is not None else None,
            "duration_s": float(meta.get("elapsed_s") or 0),
            "steps": int(meta.get("steps") or len(steps)),
            "effective_actions": int(effective_actions),
            "model_calls": model_calls,
            "model_response_latency_s": model_response_latencies,
            "tokens": usage,
            "execution_errors": int(meta.get("action_errors") or 0),
            "decision_timeouts": sum(
                1 for event in trace_events if event.get("event_type") == "runtime.decision_timeout"),
            "latency_samples": timing,
            "inference_latency_samples_s": inference_latencies,
            "official_runtime_episode": str((source_dir / "episode.json").relative_to(output)),
            **({"v4_console_metrics": console_metrics}
                if include_v4_console_metrics else {}),
        })
    return {"run_id": run_id, "seed": seed,
            "aggregate_score": sum(float(row.get("normalized_score") or 0) for row in game_rows) /
                max(1, len(game_ids)),
            "games": game_rows}


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
    if not path.is_file():
        return rows
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(value, dict):
            rows.append(value)
    return rows


def append_evaluator_score_events(*, steps_path: Path, trace_path: Path, game_id: str,
                                  episode_id: str, run_id: str, duration_s: float,
                                  final_reading: Mapping[str, Any]) -> int:
    """Project gateway health and stop readings into evaluator-only trace events.

    The official runner's steps already contain periodic `/health` score and
    reader values. `/stop` contributes the retained episode best. This runs
    after the agent has exited and only writes the evaluator artifact trace.
    """
    records: list[tuple[float, dict[str, Any], str]] = []
    for step in _read_jsonl(steps_path):
        value, normalized = step.get("value"), step.get("score")
        state = step.get("state")
        if not isinstance(value, (int, float)) or not isinstance(normalized, (int, float)):
            continue
        elapsed = step.get("elapsed_s")
        if not isinstance(elapsed, (int, float)):
            frame = step.get("effect_frame", step.get("frame"))
            elapsed = float(frame) / 20 if isinstance(frame, (int, float)) else 0.0
        reading = {"state": state, "value": value}
        records.append((max(0.0, float(elapsed)), {
            "score": float(normalized), "reading": reading,
            "evaluation_source": "local_gga_reader", "sampling": "gateway_health",
        }, f"health-step-{step.get('step', len(records) + 1)}"))

    raw_best = final_reading.get("raw_best")
    normalized_best = final_reading.get("score")
    raw_reading = final_reading.get("reading")
    if (isinstance(raw_best, (int, float)) and isinstance(normalized_best, (int, float))
            and isinstance(raw_reading, Mapping)):
        retained = dict(raw_reading)
        current = retained.get("value")
        retained["current_value"] = current
        retained["value"] = raw_best
        retained["best_value"] = raw_best
        records.append((max(0.0, float(final_reading.get("elapsed_s") or duration_s)), {
            "score": float(normalized_best), "reading": retained, "best": raw_best,
            "evaluation_source": "local_gga_reader", "sampling": "gateway_stop",
        }, "stop-final"))
    if not records:
        return 0

    records.sort(key=lambda row: row[0])
    previous_raw = previous_normalized = None
    best_raw = None
    for _, payload, _ in records:
        reading = payload.get("reading")
        reading = dict(reading) if isinstance(reading, Mapping) else {}
        current_raw = reading.get("current_value", reading.get("value"))
        normalized = payload.get("score")
        if isinstance(current_raw, (int, float)):
            best_raw = current_raw if best_raw is None else max(best_raw, current_raw)
            reading["current_value"] = current_raw
            reading["best_value"] = best_raw
            payload["current_score"] = current_raw
            payload["best"] = best_raw
            payload["score_delta"] = (None if previous_raw is None else current_raw - previous_raw)
            previous_raw = current_raw
        if isinstance(normalized, (int, float)):
            payload["normalized_score"] = normalized
            payload["normalized_score_delta"] = (
                None if previous_normalized is None else normalized - previous_normalized)
            previous_normalized = normalized
        payload["reading"] = reading

    existing = _read_jsonl(trace_path)
    already_recorded = {str((event.get("correlations") or {}).get("evaluator_sample_id"))
                        for event in existing if event.get("event_type") == "evaluator.score"}
    records = [record for record in records if record[2] not in already_recorded]
    if not records:
        return 0
    next_sequence = max((int(event.get("sequence") or 0) for event in existing), default=0) + 1
    last_monotonic = max((float(event.get("timestamp_monotonic") or 0) for event in existing), default=0.0)
    events = []
    for elapsed, payload, source_id in records:
        now = max(time.monotonic(), last_monotonic + 1e-9)
        last_monotonic = now
        events.append({
            "schema_version": 1, "sequence": next_sequence, "event_id": uuid.uuid4().hex,
            "event_type": "evaluator.score",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "timestamp_monotonic": now, "elapsed_gameplay_s": max(0.0, elapsed),
            "run_id": run_id, "game_id": game_id, "episode_id": episode_id,
            "correlations": {"evaluator_sample_id": source_id}, "payload": payload,
        })
        next_sequence += 1
    trace_path.parent.mkdir(parents=True, exist_ok=True)
    with trace_path.open("a", encoding="utf-8") as stream:
        for event in events:
            stream.write(json.dumps(event, allow_nan=False) + "\n")
    return len(events)


def _summary(samples: list[float]) -> dict[str, Any]:
    ordered = sorted(value for value in samples if value >= 0)
    if not ordered:
        return {"count": 0, "mean": None, "p95": None}
    index = max(0, min(len(ordered) - 1, int(len(ordered) * .95 + .999999) - 1))
    return {"count": len(ordered), "mean": sum(ordered) / len(ordered),
            "p95": ordered[index]}


def _model_response_latency_summary(samples: list[float]) -> dict[str, Any]:
    """Summarize complete strategic model response latencies for stdout and results."""
    ordered = sorted(float(value) for value in samples
        if isinstance(value, (int, float)) and not isinstance(value, bool) and
        math.isfinite(float(value)) and float(value) >= 0)
    return {"count": len(ordered),
        "p50": round(statistics.median(ordered), 6) if ordered else None,
        "p95": ordered[max(0, math.ceil(.95 * len(ordered)) - 1)] if ordered else None}


def _format_model_response_latency(summary: Mapping[str, Any]) -> str:
    def fmt(value: Any) -> str:
        return (f"{float(value):.6f}s" if isinstance(value, (int, float)) and
            not isinstance(value, bool) and math.isfinite(float(value)) else "N/A")

    return (f"model_response_time_p50={fmt(summary.get('p50'))}\n"
            f"model_response_time_p95={fmt(summary.get('p95'))}")


def _model_response_latency_samples(trace_events: list[Mapping[str, Any]]) -> list[float]:
    """Return successful model call-to-complete-response-body latency samples.

    New events explicitly identify received model responses. For historical traces,
    completed responses and GameScaling parser failures (which occur after HTTP 2xx)
    are retained; transport, timeout and HTTP failures are excluded.
    """
    samples = []
    for event in trace_events:
        payload = event.get("payload") or {}
        if event.get("event_type") == "model.response":
            if payload.get("request_type") not in {
                    "gamescaling", "gcastarter_qwen", "strategic_scripts", "strategic_v8",
                    "strategic_v9"}:
                continue
            if payload.get("model_response_received") is False:
                continue
            if payload.get("model_response_received") is not True:
                state = payload.get("state", payload.get("status"))
                received_parse_failure = (
                    state in {"failed", "invalid"} and str(payload.get("error", "")).startswith(
                        "response_parse_or_translation:")
                )
                if state not in {"completed", "completed_empty", "valid", "empty", "invalid"} and not received_parse_failure:
                    continue
        elif event.get("event_type") == "gcastarter.codex.inference":
            if payload.get("model_response_received") is False:
                continue
            if payload.get("model_response_received") is not True and payload.get("state") != "completed":
                continue
        else:
            continue
        latency = payload.get("response_latency_s", payload.get("latency_s"))
        if isinstance(latency, (int, float)) and not isinstance(latency, bool) and latency >= 0:
            samples.append(float(latency))
    return samples


def _notify_gcastarter_game_started(args: Any, config: Mapping[str, Any], title: str) -> None:
    callback = getattr(args, "gcastarter_game_started_callback", None)
    if config.get("agent") == "gcastarter" and callable(callback):
        callback(title)


async def run_gcastarter_benchmark(starter_config, *, game_started=None) -> int:
    """Execute GCA Starter through the shared official runtime and evaluator.

    This is the explicit GCA Starter-to-official-GGA boundary. It does not parse or
    construct the generic benchmark CLI namespace, and its persisted
        configuration contains only evaluation, strategic, script and debug
    settings.
    """
    from types import SimpleNamespace
    evaluation = starter_config.evaluation
    model = starter_config.strategic_model
    prompt = starter_config.strategic_prompt
    output = Path(evaluation.output)
    config: dict[str, Any] = {
        "suite": "GGA public practice",
        "run_id": evaluation.run_id,
        "benchmark_version": evaluation.benchmark_version,
        "games": list(evaluation.game_ids),
        "duration_s_per_game": float(evaluation.duration_s),
        "evaluation_mode": ("start_restart" if evaluation.eval_start_restart else "score"),
        "start_restart_opportunity_limit": int(evaluation.start_restart_opportunity_limit),
        "no_postmortem": bool(evaluation.no_postmortem),
        "runs": int(evaluation.repetitions),
        "seed": int(evaluation.seed),
        "artifact_profile": evaluation.artifact_profile,
        "evaluation": {"scope": ("standard_four_game" if
            tuple(evaluation.game_ids) == OFFICIAL_GAME_ORDER else "selected_games"),
            "repeat_seed_policy": "increment base seed per repetition"},
        "strategic_model": (None if model is None else {
            "backend": model.backend, "model_id": model.model_id,
            "endpoint": model.endpoint, "reasoning_effort": model.reasoning_effort,
            "max_tokens": model.max_tokens, "timeout_s": model.timeout_s,
            "strata_prefix_cache": model.strata_prefix_cache}),
        "strategic_prompt": (None if prompt is None else {
            "variant": prompt.variant, "call_interval_s": prompt.call_interval_s,
            "initial_wait_s": prompt.initial_wait_s,
            "screenshot_interval_s": prompt.screenshot_interval_s,
            "max_scripts": prompt.max_scripts, "max_words": prompt.max_words,
            "max_images": prompt.max_images}),
        "script_execution": {"explorer_seed": starter_config.script_execution.explorer_seed},
        "debug": {"enabled": starter_config.debug.enabled},
        "ppocr_enabled": bool(starter_config.ppocr_enabled),
        "agent": "gcastarter",
        "model": "CPU explorer" if model is None else model.model_id,
        "reasoning_effort": None if model is None else model.reasoning_effort,
    }
    agent_config: dict[str, Any] = {
        "agent_kind": "gcastarter",
        "seed": int(starter_config.script_execution.explorer_seed),
        "gcastarter_architecture": "strategic_scripts",
        "gcastarter_cpu_only": model is None,
        "gcastarter_explorer_seed": int(starter_config.script_execution.explorer_seed),
        "gcastarter_debug": bool(starter_config.debug.enabled),
        "gcastarter_ppocr_enabled": bool(starter_config.ppocr_enabled),
        "gcastarter_eval_start_restart": bool(evaluation.eval_start_restart),
        "gcastarter_eval_start_restart_limit": int(evaluation.start_restart_opportunity_limit),
    }
    if model is not None and prompt is not None:
        agent_config.update({
            "gcastarter_strategic_backend": model.backend,
            "gamescaling_model": model.model_id,
            "gamescaling_api_url": model.endpoint,
            "gamescaling_max_tokens": model.max_tokens,
            "gamescaling_timeout_s": model.timeout_s,
            "gamescaling_reasoning_effort": model.reasoning_effort,
            "gcastarter_strata_prefix_cache": model.strata_prefix_cache,
            "gcastarter_codex_effort": model.reasoning_effort,
            "gcastarter_codex_timeout_s": model.timeout_s,
            "gcastarter_strategic_prompt_variant": prompt.variant,
            "gcastarter_llm_frequency_s": prompt.call_interval_s,
            "gcastarter_initial_wait_s": prompt.initial_wait_s,
            "gcastarter_screenshot_frequency_s": prompt.screenshot_interval_s,
            "gcastarter_max_images": prompt.max_images,
            "gcastarter_max_scripts": prompt.max_scripts,
            "gcastarter_max_words": prompt.max_words,
        })
    runtime_args = SimpleNamespace(workers=1,
        gcastarter_game_started_callback=game_started)
    return await asyncio.to_thread(run_official_gga_benchmark,
        args=runtime_args, config=config, agent_config=agent_config, output=output,
        run_id=evaluation.run_id, run_count=int(evaluation.repetitions),
        base_seed=int(evaluation.seed), duration_s=float(evaluation.duration_s),
        selected_ids=tuple(evaluation.game_ids), repeat_same_seed=False)


__all__ = ["run_gcastarter_benchmark", "run_official_gga_benchmark"]
