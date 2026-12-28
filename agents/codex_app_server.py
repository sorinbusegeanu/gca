"""Persistent Codex app-server transport for screenshot-driven gameplay."""

from __future__ import annotations

import asyncio
import json
import queue
import subprocess
import tempfile
import threading
import time
import uuid
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Mapping

from PIL import Image

from agents.codex_cli import _codex
from agents.codecs import canonical_tool
from agents.types import ModelTurn, Observation
from harnesses.actions import ActionContract


class CodexAppServerBackend:
    """One long-lived app-server process; each game gets its own ephemeral thread."""

    # Separate instances have separate processes, RPC queues, locks and threads,
    # so independent postmortem stages may run concurrently using fresh instances.
    supports_parallel_sessions = True

    def __init__(self, *, model: str = "gpt-6-luna", effort: str = "medium",
                 timeout_s: float = 120.0):
        self.model = model
        self.effort = effort
        self.timeout_s = float(timeout_s)
        self._temp = tempfile.TemporaryDirectory(prefix="gcastarter-codex-")
        self._cwd = Path(self._temp.name)
        self._proc: subprocess.Popen | None = None
        self._lines: queue.Queue[str | None] = queue.Queue()
        self._stderr_lines: queue.Queue[str | None] = queue.Queue()
        self._rpc_lock = threading.RLock()
        self._write_lock = threading.Lock()
        self._next_id = 0
        self._backlog: list[dict[str, Any]] = []
        self._thread_id: str | None = None
        self.debug_writer = None
        self._system_prompt = ""
        self._active_turn_id: str | None = None
        self.metrics: dict[str, Any] = {"model_calls": 0, "codex_app_server_calls": 0,
            "model_response_latency_s": []}
        self.last_trace: dict[str, Any] = {}

    def _start(self) -> None:
        if self._proc is not None and self._proc.poll() is None:
            return
        command = [_codex(), "app-server", "--stdio"]
        for feature in ("shell_tool", "multi_agent", "plugins", "apps",
                        "computer_use", "browser_use", "image_generation", "goals", "hooks"):
            command.extend(["--disable", feature])
        self._proc = subprocess.Popen(command, cwd=self._cwd, stdin=subprocess.PIPE,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8",
            bufsize=1)
        threading.Thread(target=self._read_stream, args=(self._proc.stdout, self._lines),
                         daemon=True, name="gcastarter-codex-app-server-out").start()
        threading.Thread(target=self._read_stream, args=(self._proc.stderr, self._stderr_lines),
                         daemon=True, name="gcastarter-codex-app-server-err").start()
        self._rpc("initialize", {"clientInfo": {"name": "gcastarter", "title": "GCA Starter",
            "version": "1"}, "capabilities": {"experimentalApi": False}}, 20.0)
        self._notify("initialized", {})

    @staticmethod
    def _read_stream(stream, target: queue.Queue[str | None]) -> None:
        try:
            for line in iter(stream.readline, ""):
                target.put(line)
        finally:
            target.put(None)

    def _next_message(self, timeout: float) -> dict[str, Any]:
        try:
            line = self._lines.get(timeout=max(0.01, timeout))
        except queue.Empty as exc:
            if self._proc is not None and self._proc.poll() is not None:
                detail = self._drain_stderr()
                raise RuntimeError(f"Codex app-server exited ({self._proc.returncode}): {detail}") from exc
            raise TimeoutError("Codex app-server response timed out") from exc
        if line is None:
            raise RuntimeError("Codex app-server closed its output")
        try:
            value = json.loads(line)
        except json.JSONDecodeError as exc:
            raise RuntimeError("Codex app-server emitted invalid JSONL") from exc
        if not isinstance(value, dict):
            raise RuntimeError("Codex app-server emitted a non-object message")
        return value

    def _drain_stderr(self) -> str:
        rows = []
        while True:
            try:
                line = self._stderr_lines.get_nowait()
            except queue.Empty:
                break
            if line:
                rows.append(line.rstrip())
        return "\n".join(rows)[-1000:]

    def _rpc(self, method: str, params: Mapping[str, Any], timeout_s: float | None = None):
        with self._rpc_lock:
            if self._proc is None:
                raise RuntimeError("Codex app-server is not running")
            self._next_id += 1
            request_id = self._next_id
            payload = {"jsonrpc": "2.0", "id": request_id, "method": method,
                       "params": dict(params)}
            self._proc.stdin.write(json.dumps(payload, separators=(",", ":")) + "\n")
            self._proc.stdin.flush()
            deadline = time.monotonic() + (self.timeout_s if timeout_s is None else timeout_s)
            while True:
                message = self._next_message(deadline - time.monotonic())
                if message.get("id") == request_id:
                    if "error" in message:
                        error = message["error"]
                        raise RuntimeError(f"Codex app-server {method} failed: {error}")
                    return message.get("result") or {}
                self._backlog.append(message)

    def _notify(self, method: str, params: Mapping[str, Any]) -> None:
        if self._proc is None or self._proc.stdin is None:
            raise RuntimeError("Codex app-server is not running")
        self._proc.stdin.write(json.dumps({"jsonrpc": "2.0", "method": method,
            "params": dict(params)}, separators=(",", ":")) + "\n")
        self._proc.stdin.flush()

    def start_episode(self, *, system_prompt: str) -> None:
        with self._rpc_lock:
            self._system_prompt = system_prompt
            self._start()
            result = self._rpc("thread/start", {"model": self.model, "cwd": str(self._cwd),
                "approvalPolicy": "never", "sandbox": "read-only", "ephemeral": True,
                "baseInstructions": system_prompt}, 30.0)
            thread = result.get("thread") or {}
            self._thread_id = thread.get("id")
            if not self._thread_id:
                raise RuntimeError("Codex app-server did not return an episode thread id")

    def run(self, observation: Observation, *, prompt: str,
            contract: ActionContract) -> ModelTurn:
        with self._rpc_lock:
            return self._run_locked(observation, prompt=prompt, contract=contract)

    def run_structured(self, *, prompt: str, image_paths: list[str | Path],
                       schema: dict[str, Any], system_prompt: str | None = None,
                       text_context_messages=None
                       ) -> tuple[dict[str, Any], float]:
        """Run a structured multimodal turn without gameplay action normalization."""
        with self._rpc_lock:
            if not self._thread_id:
                raise RuntimeError("Codex app-server episode has not been started")
            from agents.codex_cli import strict_schema

            params = {
                "threadId": self._thread_id,
                "effort": self.effort,
                "serviceTierForTurn": "default",
                "input": [
                    *([{"type": "text", "text": system_prompt}]
                      if system_prompt else []),
                    *[{"type": "text", "text": str(item["content"])}
                      for item in (text_context_messages or ())
                      if isinstance(item, Mapping) and isinstance(item.get("content"), str)],
                    {"type": "text", "text": prompt},
                    *[{
                        "type": "localImage", "path": str(Path(path).resolve()), "detail": "auto",
                    } for path in image_paths],
                ],
                "outputSchema": strict_schema(schema),
            }
            started = time.perf_counter()
            self.metrics["model_calls"] = int(self.metrics.get("model_calls", 0)) + 1
            self.metrics["codex_app_server_calls"] = int(
                self.metrics.get("codex_app_server_calls", 0)) + 1
            try:
                result = self._rpc("turn/start", params)
                turn_id = (result.get("turn") or {}).get("id")
                if not turn_id:
                    raise RuntimeError("Codex app-server did not return a turn id")
                self._active_turn_id = turn_id
                events, deadline = list(self._backlog), time.monotonic() + self.timeout_s
                self._backlog = []
                items: list[dict[str, Any]] = []
                while True:
                    message = events.pop(0) if events else self._next_message(
                        deadline - time.monotonic())
                    method, message_params = message.get("method"), message.get("params") or {}
                    if message_params.get("threadId") not in (None, self._thread_id):
                        continue
                    if method == "item/completed" and message_params.get("turnId") == turn_id:
                        item = message_params.get("item")
                        if isinstance(item, dict):
                            items.append(item)
                    elif method == "turn/completed":
                        turn = message_params.get("turn") or {}
                        if turn.get("id") != turn_id:
                            continue
                        if turn.get("status") not in (None, "completed"):
                            detail = turn.get("error") or turn.get("failure") or turn
                            raise RuntimeError(
                                f"Codex app-server structured turn ended: {turn['status']}: "
                                f"{json.dumps(detail, ensure_ascii=False)}")
                        break
                text = next((str(item.get("text") or "") for item in reversed(items)
                             if item.get("type") == "agentMessage"), "")
                try:
                    parsed = json.loads(text)
                except json.JSONDecodeError as exc:
                    raise RuntimeError("Codex app-server returned invalid structured JSON") from exc
                latency = time.perf_counter() - started
                self.metrics.setdefault("model_response_latency_s", []).append(round(latency, 6))
                return {"text": text, "parsed": parsed, "turn": turn, "items": items}, latency
            except BaseException:
                self.metrics["errors"] = int(self.metrics.get("errors", 0)) + 1
                raise
            finally:
                self._active_turn_id = None

    def _run_locked(self, observation: Observation, *, prompt: str,
                    contract: ActionContract) -> ModelTurn:
        if not self._thread_id:
            raise RuntimeError("Codex app-server episode has not been started")
        schema = canonical_tool(chat_format=True, width=observation.width,
            height=observation.height, contract=contract)["function"]["parameters"]
        from agents.codex_cli import strict_schema
        schema = strict_schema(schema)
        thread_id = self._thread_id
        request_params = {"threadId": thread_id,
            "effort": self.effort, "serviceTierForTurn": "default", "input": [
                {"type": "text", "text": prompt},
                {"type": "localImage", "path": str(observation.screenshot_path), "detail": "auto"},
            ], "outputSchema": schema}
        request_started_monotonic = time.monotonic()
        result = self._rpc("turn/start", request_params)
        turn_id = (result.get("turn") or {}).get("id")
        if not turn_id:
            raise RuntimeError("Codex app-server did not return a turn id")
        self._active_turn_id = turn_id
        events, deadline = list(self._backlog), time.monotonic() + self.timeout_s
        self._backlog = []
        items: list[dict[str, Any]] = []
        debug_events: list[dict[str, Any]] = []
        while True:
            message = events.pop(0) if events else self._next_message(deadline-time.monotonic())
            method, params = message.get("method"), message.get("params") or {}
            if params.get("threadId") not in (None, self._thread_id):
                continue
            message_turn_id = params.get("turnId") or (params.get("turn") or {}).get("id")
            if message_turn_id == turn_id:
                debug_events.append(message)
            if method == "item/completed" and params.get("turnId") == turn_id:
                item = params.get("item")
                if isinstance(item, dict):
                    items.append(item)
            elif method == "turn/completed":
                turn = params.get("turn") or {}
                if turn.get("id") != turn_id:
                    continue
                status = turn.get("status")
                self._active_turn_id = None
                if status not in (None, "completed"):
                    raise RuntimeError(f"Codex app-server turn ended: {status}")
                break
        final_text = next((str(item.get("text") or "") for item in reversed(items)
                           if item.get("type") == "agentMessage"), "")
        try:
            action_data = json.loads(final_text)
        except json.JSONDecodeError as exc:
            raise RuntimeError("Codex app-server returned invalid structured action JSON") from exc
        actions = contract.normalize(action_data).actions
        self.metrics["codex_app_server_calls"] += 1
        self.metrics["model_calls"] += 1
        response = {"turn": turn, "items": items}
        if self.debug_writer is not None:
            self.debug_writer.submit({"baseInstructions": self._system_prompt,
                "turn/start": request_params}, {"turn/start": result,
                    "events": debug_events}, metadata={
                "episode_id": getattr(observation, "episode_id", None),
                "observation_id": getattr(observation, "observation_id", None),
                "request_id": turn_id, "elapsed_s": getattr(observation, "t", None),
                "request_started_monotonic": request_started_monotonic,
                "response_arrived_monotonic": time.monotonic(),
                "response_elapsed_s": getattr(observation, "t", 0.0) +
                    time.monotonic() - request_started_monotonic,
                "request_type": "gameplay", "model": self.model,
                "status": "valid" if actions else "empty", "raw_text": final_text,
                "parsed": True, "validation": bool(actions), "action_id": turn_id})
        return ModelTurn(actions=actions, response=response,
            thinking="\n".join(str(item.get("text") or "") for item in items
                                 if item.get("type") == "reasoning"),
            request={"thread_id": thread_id, "turn_id": turn_id,
                     "effort": self.effort},
            finish_reason=str(turn.get("status") or "completed"),
            error=None,)

    def close(self) -> None:
        process = self._proc
        self._proc = None
        if process is not None and process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=3)
        self._temp.cleanup()

    def interrupt_current(self) -> None:
        """Interrupt a pending model turn without waiting for its response lock."""
        process = self._proc
        thread_id, turn_id = self._thread_id, self._active_turn_id
        if process is None or process.poll() is not None or not thread_id or not turn_id:
            return
        with self._write_lock:
            self._next_id += 1
            request = {"jsonrpc": "2.0", "id": self._next_id,
                "method": "turn/interrupt", "params": {"threadId": thread_id, "turnId": turn_id}}
            try:
                process.stdin.write(json.dumps(request, separators=(",", ":")) + "\n")
                process.stdin.flush()
            except (BrokenPipeError, OSError, AttributeError):
                return


class CodexAppServerClient:
    """GCA Starter-shaped async interface over the persistent Codex app-server."""

    def __init__(self, *, model: str = "gpt-6-luna", effort: str = "medium",
                 timeout_s: float = 120.0):
        self.backend = CodexAppServerBackend(model=model, effort=effort, timeout_s=timeout_s)
        self.metrics = self.backend.metrics
        self.last_trace: dict[str, Any] = {}
        self.trace_writer = None
        self.debug_writer = None
        self._context = None
        self.reasoning_memory = ""

    async def activate(self, context, *, system_prompt: str | None = None) -> None:
        self._context = context
        game = getattr(context, "game", None)
        player = getattr(game, "player", None)
        game_context = getattr(player, "context", None)
        controls = str(getattr(game_context, "control_notes", "") or "")
        description = str(getattr(game, "description", "") or "")
        game_id = str(getattr(game, "game_id", None) or getattr(game, "game_name", None) or "game")
        allowed_keys = sorted(str(key) for key in
            (getattr(getattr(player, "controls", None), "allowed_keys", ()) or ()))
        prompt = (system_prompt or ("You are the gameplay decision maker for an unfamiliar browser game. "
            "Choose exactly one immediate keyboard or mouse action from the current screenshot. "
            "Return only the requested structured action object. Do not use tools, code, shell, "
            "or external information. Use pixel coordinates for mouse actions. Keep actions "
            "short and grounded in the visible screen and game instructions.\n\n"
            f"Game: {game_id}\nDescription: {description}\nControls: {controls}\n"
            f"Allowed keys: {allowed_keys}; mouse allowed: "
            f"{bool(getattr(getattr(player, 'controls', None), 'allow_clicks', True))}"))
        await asyncio.to_thread(self.backend.start_episode, system_prompt=prompt)

    async def run_structured(self, *, prompt: str, image_paths: list[str | Path],
                             schema: dict[str, Any], system_prompt: str | None = None,
                             text_context_messages=None):
        return await asyncio.to_thread(self.backend.run_structured, prompt=prompt,
            image_paths=image_paths, schema=schema, system_prompt=system_prompt,
            text_context_messages=text_context_messages)

    def analyze_visual_scene(self, image_bytes: bytes, instructions: str,
                             observation_id: str | None = None) -> str:
        """Return screenshot grounded entities for the asynchronous CPU tracker."""
        schema = {"type": "object", "properties": {
            "entities": {"type": "array", "maxItems": 32, "items": {
                "type": "object", "properties": {
                    "bbox": {"type": "array", "items": {"type": "number",
                        "minimum": 0, "maximum": 1}, "minItems": 4, "maxItems": 4},
                    "role": {"type": "string", "enum": ["player", "target", "resource",
                        "objective", "interactable", "threat", "enemy", "hazard",
                        "environment", "obstacle", "wall"]},
                    "name": {"type": "string", "maxLength": 96},
                    "confidence": {"type": "number", "minimum": 0, "maximum": 1},
                    "visual_attributes": {"type": "object", "properties": {
                        "colour": {"type": "string", "maxLength": 80},
                        "shape": {"type": "string", "maxLength": 80},
                        "appearance": {"type": "string", "maxLength": 160}},
                        "required": ["colour", "shape", "appearance"],
                        "additionalProperties": False}},
                "required": ["bbox", "role", "name", "confidence", "visual_attributes"],
                "additionalProperties": False}},
            "resources": {"type": "array", "items": {"type": "object",
                "properties": {"name": {"type": "string"},
                    "value": {"type": "number", "minimum": 0},
                    "capacity": {"type": ["number", "null"]},
                    "confidence": {"type": "number", "minimum": 0, "maximum": 1},
                    "replenishment_visible": {"type": "boolean"}},
                "required": ["name", "value", "capacity", "confidence",
                    "replenishment_visible"], "additionalProperties": False}}},
            "required": ["entities", "resources"], "additionalProperties": False}
        prompt = ("Inspect only this current game screenshot. Identify the controllable player "
            "and clearly visible objects matching the target. Give normalized bounding boxes "
            "and visible colour, shape, and appearance. Do not give actions or infer hidden state. "
            "Game and target context: " + str(instructions or "")[:1600] +
            " Observation: " + str(observation_id or ""))
        with tempfile.TemporaryDirectory(prefix="gca-target-visual-") as directory:
            path = Path(directory) / "observation.png"
            path.write_bytes(bytes(image_bytes))
            response, _latency = self.backend.run_structured(prompt=prompt,
                image_paths=[path], schema=schema,
                system_prompt="You annotate visible game entities. Return only schema-valid JSON.")
        return json.dumps(response.get("parsed", {}), ensure_ascii=False)

    async def decide(self, observation, *, reasoning_memory: str | None = None):
        image_path = observation.screenshot_path
        if image_path is None:
            raise RuntimeError("Codex app-server requires a saved screenshot path")
        with Image.open(image_path) as image:
            width, height = image.size
        model_observation = Observation(image_path, width, height, "", "")
        public = dict(observation.public_info or {})
        context_text = (f"Game time: {float(observation.t):.2f}s. "
            f"Remaining time: {observation.remaining_s}. "
            f"Last executed action: {observation.last_action or observation.previous_result or {}}. "
            "Select the next action from this screenshot.")
        memory = self.reasoning_memory if reasoning_memory is None else reasoning_memory
        if memory:
            context_text = f"{memory}\n\ncurrent game screen\n{context_text}"
        contract = ActionContract(max_actions=1, duration_policy="optional")
        writer = self.trace_writer
        trace_base = {"model": self.backend.model, "effort": self.backend.effort,
            "observation_id": getattr(observation, "observation_id", None)}
        correlations = ({"observation_id": trace_base["observation_id"]}
                        if trace_base["observation_id"] else {})
        request_started = time.perf_counter()
        if writer is not None:
            writer.emit("gcastarter.codex.inference", {**trace_base, "state": "started"},
                elapsed_s=observation.t, correlations=correlations)
        try:
            inference = asyncio.to_thread(self.backend.run, model_observation,
                prompt=context_text + f" Viewport: {public.get('width', width)}x{public.get('height', height)}.",
                contract=contract)
            if getattr(self, "debug_writer", None) is None:
                turn = await inference
            else:
                inference_task = asyncio.create_task(inference)
                try:
                    turn = await asyncio.shield(inference_task)
                except asyncio.CancelledError:
                    try:
                        await inference_task
                    except Exception:
                        pass
                    raise
        except Exception as exc:
            elapsed = max(0.0, time.perf_counter() - request_started)
            if getattr(self, "debug_writer", None) is not None:
                self.debug_writer.submit({"system_prompt": self.backend._system_prompt,
                    "prompt": context_text + f" Viewport: {public.get('width', width)}x{public.get('height', height)}.",
                    "screenshot": {"type": "localImage", "path": str(image_path)}}, None,
                    metadata={"episode_id": getattr(observation, "episode_id", None),
                        "observation_id": getattr(observation, "observation_id", None),
                        "request_id": f"codex-{uuid.uuid4().hex}",
                        "elapsed_s": getattr(observation, "t", None),
                        "request_started_monotonic": time.monotonic() - elapsed,
                        "response_arrived_monotonic": None,
                        "response_elapsed_s": None,
                        "request_elapsed_s": elapsed,
                        "model_response_received": False,
                        "request_type": "gameplay", "model": self.backend.model,
                        "status": "failed", "error": f"{type(exc).__name__}: {exc}"[:300]})
            if writer is not None:
                writer.emit("gcastarter.codex.inference", {**trace_base, "state": "failed",
                    "error_type": type(exc).__name__, "latency_s": elapsed,
                    "request_elapsed_s": elapsed, "response_latency_s": None,
                    "model_response_received": False}, elapsed_s=observation.t,
                    correlations=correlations)
            raise
        elapsed = max(0.0, time.perf_counter() - request_started)
        self.metrics.setdefault("model_response_latency_s", []).append(round(elapsed, 6))
        if writer is not None:
            writer.emit("gcastarter.codex.inference", {**trace_base, "state": "completed",
                "action_count": len(turn.actions), "latency_s": elapsed,
                "response_latency_s": elapsed, "request_elapsed_s": elapsed,
                "model_response_received": True}, elapsed_s=observation.t,
                correlations=correlations)
        return SimpleNamespace(decision=SimpleNamespace(plan=SimpleNamespace(actions=turn.actions),
            thinking=turn.thinking, usage=None, inference_latency_s=elapsed), response=turn.response)

    def invalidate_pending(self) -> None:
        # App-server turns are isolated by per-episode thread IDs. The policy's
        # generation check prevents a canceled worker from publishing its result.
        self.backend.interrupt_current()

    async def finish_episode(self) -> None:
        return None

    async def close(self) -> None:
        await asyncio.to_thread(self.backend.close)


__all__ = ["CodexAppServerBackend", "CodexAppServerClient"]
