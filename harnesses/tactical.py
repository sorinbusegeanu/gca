"""Compact, asynchronous tactical VLM for immediate action recommendations.

The worker is deliberately separate from the strategic VLM. It owns no input
executor and can only recommend an action from the immutable candidate snapshot
attached to a source observation.
"""
from __future__ import annotations

import asyncio
import atexit
import base64
import contextlib
import json
from collections import deque
from dataclasses import dataclass, replace
from io import BytesIO
import re
import os
import time
import uuid
from types import MappingProxyType
from typing import Any, Callable, Mapping
from urllib.parse import urlsplit
from urllib.request import urlopen
from pathlib import Path

import requests
from PIL import Image


TACTICAL_SYSTEM_PROMPT = (
    "Choose the best next game action using the screenshot, current goal and recent action results.\n"
    "Advance the goal, avoid threats and continue actions that work. Change approach when an action is ineffective.\n"
    "Return only one available action ID. Return 0 if no action is clearly useful."
)


@dataclass(frozen=True, slots=True)
class TacticalConfig:
    enabled: bool = False
    model: str = "Qwen/Qwen3.5-0.8B"
    endpoint: str = "http://127.0.0.1:30001/v1"
    timeout_s: float = 2.5
    recommendation_ttl_s: float = 2.0
    max_image_size: tuple[int, int] = (384, 384)
    max_output_tokens: int = 16
    max_candidates: int = 12
    max_recent_actions: int = 5
    max_mechanics: int = 3
    temperature: float = 0.0
    constrained_decoding: bool = True

    def __post_init__(self) -> None:
        if not self.model.strip() or not self.endpoint.strip():
            raise ValueError("tactical model and endpoint must be non-empty")
        if self.timeout_s <= 0 or self.recommendation_ttl_s <= 0:
            raise ValueError("tactical timeout and recommendation TTL must be positive")
        if any(value < 1 or value > 384 for value in self.max_image_size):
            raise ValueError("tactical image dimensions must be in 1..384")
        if not 1 <= self.max_output_tokens <= 16 or not 1 <= self.max_candidates <= 12:
            raise ValueError("tactical output and candidate limits exceed supported budgets")
        if not 0 <= self.max_recent_actions <= 5 or not 0 <= self.max_mechanics <= 3:
            raise ValueError("tactical recent actions/mechanics exceed prompt limits")
        if self.temperature != 0:
            raise ValueError("tactical inference uses deterministic temperature 0")


@dataclass(frozen=True, slots=True)
class TacticalRecommendation:
    request_id: str
    episode_id: str
    frame_id: int
    source_capture_s: float
    scene_id: str
    objective_id: str
    candidate_id: str | None
    action: Mapping[str, Any] | None
    selected_alias: int
    expires_at_s: float
    completed_at_s: float
    latency_s: float
    usage: dict[str, Any]
    candidate_mapping: tuple[tuple[int, str], ...]


def describe_action(action: dict[str, Any]) -> str:
    """Short, effect-oriented action description suitable for a small model."""
    kind = str(action.get("action", "action"))
    key = str(action.get("key", ""))
    keys = action.get("keys") or action.get("key") or ()
    if isinstance(keys, str):
        keys = (keys,)
    key_text = "+".join(str(item) for item in keys if item)
    if kind in {"press_key", "set_keys", "press_keys"}:
        return f"move/interact {key_text or key or 'with controls'}"
    if kind in {"click", "click_hold"}:
        x, y = action.get("x"), action.get("y")
        return f"interact at {x:.2f},{y:.2f}" if isinstance(x, (float, int)) and isinstance(y, (float, int)) else "interact with target"
    if kind in {"wait", "noop"}:
        return "wait"
    return f"{kind.replace('_', ' ')} {key_text or key}".strip()


def build_tactical_context(*, objective: str, guidance: str = "",
                           mechanics: tuple[str, ...] = (), player: str | None = None,
                           targets: tuple[str, ...] = (), threats: tuple[str, ...] = (),
                           recent: tuple[str, ...] = (),
                           candidates: tuple[tuple[int, dict[str, Any]], ...]) -> str:
    lines = [f"Goal: {objective[:120] or 'make useful progress'}."]
    if guidance:
        lines.append(f"Tactic: {guidance[:150]}.")
    lines.extend(f"Mechanic: {item[:90]}" for item in mechanics[:3])
    if player:
        lines.append(f"Player: {player[:60]}.")
    lines.extend(f"Target: {item[:70]}." for item in targets[:3])
    lines.extend(f"Threat: {item[:70]}." for item in threats[:3])
    lines.extend(f"Recent: {item[:90]}" for item in recent[:5])
    lines.append("Actions:")
    lines.extend(f"{alias} {describe_action(action)}" for alias, action in candidates)
    lines.append("0 abstain")
    return "\n".join(lines)


def encode_tactical_image(image: Image.Image, *, max_size: tuple[int, int] = (384, 384)) -> tuple[str, tuple[int, int]]:
    rgb = image.convert("RGB")
    rgb.thumbnail(max_size, Image.Resampling.LANCZOS)
    output = BytesIO()
    rgb.save(output, format="JPEG", quality=80, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(output.getvalue()).decode("ascii"), rgb.size


def parse_tactical_alias(text: str, candidate_count: int) -> int:
    value = text.strip()
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)", value):
        raise ValueError("tactical response must contain exactly one numeric action ID")
    alias = int(value)
    if alias > candidate_count:
        raise ValueError("tactical response selected an unavailable action ID")
    return alias


class TacticalHTTPClient:
    """Persistent OpenAI-compatible HTTP client; request runs off the event loop."""
    def __init__(self, config: TacticalConfig, *, post: Callable[..., Any] | None = None):
        self.config = config
        self._session = requests.Session()
        self._post_override = post

    def request(self, *, text: str, image_data_url: str, candidate_count: int) -> tuple[str, dict[str, Any]]:
        aliases = "|".join(str(value) for value in range(candidate_count + 1))
        payload = {
            "model": self.config.model,
            "messages": [
                {"role": "system", "content": TACTICAL_SYSTEM_PROMPT},
                {"role": "user", "content": [
                    {"type": "text", "text": text},
                    {"type": "image_url", "image_url": {"url": image_data_url}},
                ]},
            ],
            "temperature": 0,
            "max_tokens": self.config.max_output_tokens,
            "chat_template_kwargs": {"enable_thinking": False},
        }
        if self.config.constrained_decoding:
            payload["regex"] = rf"^(?:{aliases})$"
        url = self.config.endpoint.rstrip("/") + "/chat/completions"
        response = (self._post_override or self._session.post)(url, json=payload,
            timeout=self.config.timeout_s)
        response.raise_for_status()
        data = response.json()
        content = data["choices"][0]["message"]["content"]
        if not isinstance(content, str):
            raise ValueError("tactical response content is not text")
        return content, dict(data.get("usage") or {})

    def health_check(self, timeout_s: float = 1.0) -> bool:
        try:
            response = self._session.get(self.config.endpoint.rstrip("/") + "/models",
                                         timeout=timeout_s)
            if not 200 <= int(response.status_code) < 300:
                return False
            data = response.json()
            rows = data.get("data", []) if isinstance(data, dict) else []
            served = {str(row.get("id", "")) for row in rows if isinstance(row, dict)}
            expected = self.config.model.casefold().rstrip("/")
            return any(model.casefold().rstrip("/") == expected for model in served)
        except Exception:
            return False

    def close(self) -> None:
        self._session.close()


class TacticalServerManager:
    """Start the catalogued local SGLang endpoint when none is already available."""
    def __init__(self, *, profile_name: str, endpoint: str, precision: str = "bfloat16",
                 startup_timeout_s: float = 600.0, log_path: Path | None = None,
                 interpreter: str | None = None,
                 expected_model: str | None = None,
                 probe: Callable[[str], Any] | None = None,
                 spawn: Callable[..., Any] | None = None):
        if precision not in {"auto", "bfloat16", "float16", "float32"}:
            raise ValueError("unsupported tactical precision")
        if startup_timeout_s <= 0:
            raise ValueError("tactical startup timeout must be positive")
        self.profile_name = profile_name
        self.endpoint = endpoint.rstrip("/")
        self.precision = precision
        self.startup_timeout_s = startup_timeout_s
        self.log_path = log_path
        self.interpreter = str(interpreter or __import__("sys").executable)
        self.expected_model = str(expected_model or {
            "qwen3.5-0.8b-tactical": "Qwen/Qwen3.5-0.8B"}.get(profile_name, profile_name))
        self.command: tuple[str, ...] = ()
        self._probe_override = probe
        self._spawn_override = spawn
        self.process: Any | None = None
        self.log_handle: Any | None = None
        self.ownership = "not_started"
        self._exit_callback = self._terminate_on_exit
        atexit.register(self._exit_callback)

    def _terminate_on_exit(self) -> None:
        if self.process is not None and getattr(self.process, "returncode", None) is None:
            with contextlib.suppress(Exception):
                self.process.kill()

    def _probe(self, endpoint: str) -> bool:
        try:
            if self._probe_override is not None:
                advertised = self._probe_override(endpoint)
                if isinstance(advertised, bool):
                    return False
            else:
                with urlopen(endpoint + "/models", timeout=1.0) as response:
                    if not 200 <= int(response.status) < 300:
                        return False
                    advertised = json.loads(response.read().decode("utf-8"))
            rows = advertised.get("data", []) if isinstance(advertised, dict) else advertised
            served = {str(row.get("id", "")).casefold().rstrip("/")
                      for row in rows if isinstance(row, dict)}
            return self.expected_model.casefold().rstrip("/") in served
        except Exception:
            return False

    async def ensure_ready(self) -> str:
        if await asyncio.to_thread(self._probe, self.endpoint):
            self.ownership = "preexisting_endpoint"
            return self.ownership
        parsed = urlsplit(self.endpoint)
        host, port = parsed.hostname or "127.0.0.1", parsed.port or (443 if parsed.scheme == "https" else 80)
        command = ["-m", "tools.serve_model", "--model", self.profile_name,
                   "--host", host, "--port", str(port), "--dtype", self.precision]
        self.command = (self.interpreter, *command)
        if self.log_path is not None:
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            self.log_handle = self.log_path.open("ab")
        spawn = self._spawn_override or asyncio.create_subprocess_exec
        kwargs = {"stdout": self.log_handle or asyncio.subprocess.DEVNULL,
                  "stderr": self.log_handle or asyncio.subprocess.STDOUT}
        # SGLang and JIT helpers (notably ninja) are installed beside the
        # selected isolated interpreter.  Keep them discoverable even when the
        # benchmark itself runs from a different Python environment.
        env = dict(os.environ)
        # Preserve the configured venv path even when its python executable is
        # a symlink to a system interpreter outside that venv.
        interpreter_bin = os.path.dirname(os.path.abspath(os.path.expanduser(self.interpreter)))
        env["PATH"] = interpreter_bin + os.pathsep + env.get("PATH", "")
        # This profile is explicitly local inference. Hugging Face resolution
        # must use the existing cache and fail locally when files are absent;
        # it must never turn a benchmark inference into a Hub request.
        env.update({"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
                    "HF_DATASETS_OFFLINE": "1", "HF_HUB_DISABLE_TELEMETRY": "1"})
        kwargs["env"] = env
        self.process = await spawn(self.interpreter, *command, **kwargs)
        self.ownership = "managed_local"
        deadline = time.monotonic() + self.startup_timeout_s
        while time.monotonic() < deadline:
            if getattr(self.process, "returncode", None) is not None:
                raise RuntimeError(f"tactical SGLang server exited during startup ({self.process.returncode})")
            if await asyncio.to_thread(self._probe, self.endpoint):
                return self.ownership
            await asyncio.sleep(.5)
        await self.close()
        raise TimeoutError(f"tactical SGLang server did not become ready in {self.startup_timeout_s:g}s")

    async def close(self) -> None:
        with contextlib.suppress(Exception):
            atexit.unregister(self._exit_callback)
        process, self.process = self.process, None
        if process is not None and getattr(process, "returncode", None) is None:
            process.terminate()
            try:
                await asyncio.wait_for(process.wait(), timeout=5.0)
            except TimeoutError:
                process.kill()
                await process.wait()
        if self.log_handle is not None:
            self.log_handle.close()
            self.log_handle = None


class TacticalWorker:
    """One in-flight request and a latest-only replaceable pending request."""
    def __init__(self, config: TacticalConfig, client: TacticalHTTPClient | None = None):
        self.config = config
        self.client = client or TacticalHTTPClient(config)
        self.recommendation: TacticalRecommendation | None = None
        self.metrics: dict[str, Any] = {
            "requests": 0, "valid": 0, "invalid": 0, "expired": 0,
            "abstained": 0, "errors": 0, "latency_s": [],
            "submitted": 0, "skipped": 0, "health_checks": 0, "recoveries": 0,
            "text_input_tokens": 0, "image_tokens": 0, "image_tokens_available": False,
            "output_tokens": 0, "recommendation_age_s": [],
            "reported_input_tokens": 0,
            "cpu_agreement": 0, "accepted": 0, "selected": 0, "dispatched": 0, "events": [],
            "recommendation_event_count": 0, "selection_event_count": 0,
            "dispatch_event_count": 0,
        }
        self._task: asyncio.Task | None = None
        self._latest_pending: tuple[Any, ...] | None = None
        self._closed = False
        self._generation = 0
        self._consumed: set[str] = set()
        self._last_frame_encoded: tuple[str, int, str] | None = None
        self.available = bool(config.enabled)
        self.unavailable_reason: str | None = None
        self._health_check_after_s = 0.0
        self._recorded_request_ids: set[str] = set()
        self._recorded_response_ids: set[str] = set()
        self.event_sink: Callable[[str, dict[str, Any]], Any] | None = None

    def _emit_event(self, kind: str, record: dict[str, Any]) -> None:
        if self.event_sink is None:
            return
        try:
            self.event_sink(kind, dict(record))
        except Exception:
            # Instrumentation must not interrupt autonomous CPU gameplay.
            return

    def set_available(self, available: bool, reason: str | None = None) -> None:
        self.available = bool(available)
        self.unavailable_reason = None if available else (reason or "endpoint unavailable")
        self._health_check_after_s = time.monotonic() + (0.0 if available else 0.25)

    async def warmup(self) -> dict[str, Any]:
        """Warm the already-running local/external endpoint before timed gameplay."""
        started = time.monotonic()
        image_data_url, _ = await asyncio.to_thread(encode_tactical_image,
            Image.new("RGB", (32, 32), "black"), max_size=self.config.max_image_size)
        text, _ = await asyncio.to_thread(self.client.request, text="Actions:\n0 abstain",
            image_data_url=image_data_url,
            candidate_count=0)
        parse_tactical_alias(text, 0)
        return {"latency_s": time.monotonic() - started, "response": text.strip()}

    def reset_episode(self, episode_id: str | None = None) -> None:
        if self._task is not None and not self._task.done():
            raise RuntimeError("finish tactical episode before resetting its worker")
        self._generation += 1
        self._latest_pending = None
        self.recommendation = None
        self._consumed.clear()
        self._last_frame_encoded = None
        self._recorded_request_ids.clear()
        self._recorded_response_ids.clear()
        # Endpoint availability is process-level state and must survive the
        # harness's sequential per-game episode resets.
        self.metrics = {
            "requests": 0, "valid": 0, "invalid": 0, "expired": 0,
            "abstained": 0, "errors": 0, "latency_s": [],
            "submitted": 0, "skipped": 0, "health_checks": 0, "recoveries": 0,
            "text_input_tokens": 0, "image_tokens": 0, "image_tokens_available": False,
            "output_tokens": 0, "recommendation_age_s": [],
            "reported_input_tokens": 0,
            "cpu_agreement": 0, "accepted": 0, "selected": 0, "dispatched": 0,
            "events": [],
            "recommendation_event_count": 0, "selection_event_count": 0,
            "dispatch_event_count": 0,
        }

    def submit(self, observation: Any, *, objective: str, objective_id: str | None = None,
               guidance: str = "",
               mechanics: tuple[str, ...] = (), player: str | None = None,
               targets: tuple[str, ...] = (), threats: tuple[str, ...] = (),
               recent: tuple[str, ...] = (),
               candidates: tuple[tuple[str, dict[str, Any]], ...],
               cpu_candidate_id: str | None = None, scene_id: str = "") -> None:
        if self._closed or not self.config.enabled or observation.visual_frame is None or not candidates:
            return
        limited = candidates[:self.config.max_candidates]
        aliases = tuple((index + 1, str(item[0])) for index, item in enumerate(limited))
        actions = tuple((index + 1, MappingProxyType(dict(item[1])))
                        for index, item in enumerate(limited))
        text = build_tactical_context(objective=objective, guidance=guidance,
            mechanics=mechanics[:self.config.max_mechanics], player=player,
            targets=targets, threats=threats, recent=recent[:self.config.max_recent_actions],
            candidates=actions)
        frame = observation.visual_frame
        request_id = uuid.uuid4().hex
        self._latest_pending = (self._generation, request_id, observation.episode_id,
            observation.observation_id, frame.frame_id, frame.captured_at_monotonic_s,
            bool(frame.timestamp_uncertain), str(scene_id), str(objective_id or objective), text,
            tuple((alias, candidate_id, action) for (alias, candidate_id), (_, action)
                  in zip(aliases, actions)), frame, cpu_candidate_id)
        if self._task is None or self._task.done():
            self._task = asyncio.create_task(self._run_pending())

    async def _run_pending(self) -> None:
        while self._latest_pending is not None and not self._closed:
            item = self._latest_pending
            self._latest_pending = None
            (generation, request_id, episode_id, observation_id, frame_id, capture_s,
             timestamp_uncertain, scene_id, objective, text, mapping, frame, cpu_id) = item
            started = time.monotonic()
            recovery_pending = False
            http_task: asyncio.Task | None = None
            event_record = {
                "request_id": request_id, "state": "sent", "episode_id": episode_id,
                "observation_id": observation_id, "source_frame_id": frame_id,
                "source_capture_s": capture_s, "scene_id": scene_id,
                # The static prompt is defined once by the tactical protocol;
                # traces retain its version rather than copying it per request.
                "objective_id": objective, "prompt_version": "tactical-v1",
                "user_prompt": text,
                "candidate_mapping": [{"alias": alias, "candidate_id": candidate_id,
                    "action": dict(action)} for alias, candidate_id, action in mapping],
            }
            try:
                if not self.available:
                    if time.monotonic() < self._health_check_after_s:
                        self.metrics["skipped"] += 1
                        self._emit_event("tactical.request.skipped", {
                            **event_record, "state": "skipped",
                            "reason": self.unavailable_reason or "health_check_cooldown"})
                        continue
                    health_check = getattr(self.client, "health_check", None)
                    health_started = time.monotonic()
                    self.metrics["health_checks"] += 1
                    healthy = (await asyncio.to_thread(health_check, 1.0)
                               if callable(health_check) else False)
                    self._health_check_after_s = time.monotonic() + 1.0
                    self._emit_event("tactical.health_check", {
                        "episode_id": episode_id, "request_id": request_id,
                        "state": "healthy" if healthy else "unavailable",
                        "latency_s": time.monotonic() - health_started})
                    if not healthy:
                        self.metrics["skipped"] += 1
                        self._emit_event("tactical.request.skipped", {
                            **event_record, "state": "skipped",
                            "reason": self.unavailable_reason or "endpoint_unavailable"})
                        continue
                    recovery_pending = True
                    self.set_available(True)
                cached = self._last_frame_encoded
                if cached is None or cached[0] != episode_id or cached[1] != frame_id:
                    def prepare_image() -> tuple[str, tuple[int, int]]:
                        return encode_tactical_image(frame.rgb_image(),
                            max_size=self.config.max_image_size)
                    data_url, size = await asyncio.to_thread(prepare_image)
                    self._last_frame_encoded = (episode_id, frame_id, data_url)
                else:
                    data_url = cached[2]
                if request_id not in self._recorded_request_ids:
                    self._recorded_request_ids.add(request_id)
                    event_record["state"] = "submitted"
                    self.metrics["submitted"] += 1
                    self.metrics["events"].append(event_record)
                    if len(self.metrics["events"]) > 64:
                        del self.metrics["events"][:-64]
                    self._emit_event("tactical.request", event_record)
                http_task = asyncio.create_task(asyncio.to_thread(
                    self.client.request, text=text, image_data_url=data_url,
                    candidate_count=len(mapping)))
                try:
                    response, usage = await asyncio.wait_for(asyncio.shield(http_task),
                        timeout=self.config.timeout_s + .25)
                except TimeoutError:
                    # Keep the one-request invariant until the bounded HTTP call
                    # itself has returned, even though the asyncio wait timed out.
                    with contextlib.suppress(Exception):
                        await http_task
                    raise
                alias = parse_tactical_alias(response, len(mapping))
                completed = time.monotonic()
                if generation != self._generation:
                    continue
                if recovery_pending:
                    self.metrics["recoveries"] += 1
                    self._emit_event("tactical.endpoint_recovered", {
                        "episode_id": episode_id, "request_id": request_id,
                        "state": "inference_succeeded"})
                candidate_id = next((candidate_id for candidate_alias, candidate_id, _ in mapping
                                     if candidate_alias == alias), None)
                action = next((dict(candidate_action) for candidate_alias, _, candidate_action in mapping
                               if candidate_alias == alias), None)
                if alias == 0:
                    self.metrics["abstained"] += 1
                if alias and timestamp_uncertain:
                    # Recommendation can still be considered for immediate control, but causal
                    # learning must not claim a precise source/action interval.
                    pass
                details = usage.get("prompt_tokens_details") or usage.get("input_tokens_details") or {}
                image_tokens = details.get("image_tokens")
                self.metrics["requests"] += 1
                self.metrics["valid"] += 1
                self.metrics["latency_s"].append(completed - started)
                input_tokens = int(usage.get("prompt_tokens", usage.get("input_tokens", 0)) or 0)
                if image_tokens is not None:
                    self.metrics["text_input_tokens"] += max(0, input_tokens - int(image_tokens))
                self.metrics.setdefault("reported_input_tokens", 0)
                self.metrics["reported_input_tokens"] += input_tokens
                self.metrics["output_tokens"] += int(usage.get("completion_tokens", usage.get("output_tokens", 0)) or 0)
                if image_tokens is not None:
                    self.metrics["image_tokens"] += int(image_tokens)
                    self.metrics["image_tokens_available"] = True
                self.recommendation = TacticalRecommendation(request_id, str(episode_id),
                    int(frame_id), float(capture_s), str(scene_id), str(objective),
                    candidate_id, action, alias,
                    float(capture_s) + self.config.recommendation_ttl_s, completed,
                    completed - started, dict(usage), tuple((a, cid) for a, cid, _ in mapping))
                if candidate_id and candidate_id == cpu_id:
                    self.metrics["cpu_agreement"] += 1
                event_record.update({
                    "state": "completed", "response": response, "selected_alias": alias,
                    "candidate_id": candidate_id, "latency_s": completed - started,
                    "usage": usage, "validation": "valid",
                    "image_tokens": image_tokens,
                })
                if request_id not in self._recorded_response_ids:
                    self._recorded_response_ids.add(request_id)
                    event_record["state"] = "completed"
                    self._emit_event("tactical.response", event_record)
            except asyncio.CancelledError:
                if http_task is not None and not http_task.done():
                    with contextlib.suppress(Exception, asyncio.CancelledError):
                        await asyncio.shield(http_task)
                if request_id in self._recorded_request_ids and request_id not in self._recorded_response_ids:
                    self._recorded_response_ids.add(request_id)
                    self._emit_event("tactical.response", {**event_record, "state": "cancelled",
                        "error": "tactical worker cancelled"})
                return
            except Exception as exc:
                if generation != self._generation:
                    continue
                self.set_available(False, f"{type(exc).__name__}: {exc}"[:300])
                self.metrics["requests"] += 1
                self.metrics["errors"] += 1
                self.metrics["invalid"] += 1
                self.metrics.setdefault("error_details", []).append({
                    "request_id": request_id, "error": f"{type(exc).__name__}: {exc}"[:300]})
                event_record.update({"state": "failed",
                    "error": f"{type(exc).__name__}: {exc}"[:300],
                    "latency_s": time.monotonic() - started})
                if request_id in self._recorded_request_ids and request_id not in self._recorded_response_ids:
                    self._recorded_response_ids.add(request_id)
                    self._emit_event("tactical.response", event_record)
                elif request_id not in self._recorded_request_ids:
                    self.metrics["skipped"] += 1
                    self._emit_event("tactical.request.skipped", {**event_record,
                        "state": "skipped", "reason": "image_preparation_failed"})

    def take_valid(self, observation: Any, *, scene_id: str, objective: str,
                   current_candidates: tuple[dict[str, Any], ...],
                   now_s: float | None = None) -> TacticalRecommendation | None:
        rec = self.recommendation
        now = time.monotonic() if now_s is None else now_s
        if rec is None or rec.request_id in self._consumed:
            return None
        age = now - rec.source_capture_s
        self.metrics["recommendation_age_s"].append(age)
        if age < 0 or now > rec.expires_at_s:
            self.metrics["expired"] += 1
            self._consumed.add(rec.request_id)
            return None
        if (rec.episode_id != observation.episode_id or rec.frame_id is None or
                rec.scene_id != str(scene_id) or rec.objective_id != str(objective) or
                observation.visual_frame is None):
            self.metrics["invalid"] += 1
            self._consumed.add(rec.request_id)
            return None
        if rec.candidate_id is None:
            self._consumed.add(rec.request_id)
            return None
        current = next((item for item in current_candidates if item.get("id") == rec.candidate_id), None)
        if current is None:
            self.metrics["invalid"] += 1
            self._consumed.add(rec.request_id)
            return None
        self._consumed.add(rec.request_id)
        self.metrics["accepted"] += 1
        return replace(rec, action=MappingProxyType(dict(current["action"])))

    async def finish_episode(self) -> None:
        """Drain the in-flight HTTP request before its trace sink can be replaced."""
        pending, self._latest_pending = self._latest_pending, None
        if pending is not None:
            _generation, request_id, episode_id, observation_id, frame_id, capture_s, *_ = pending
            self.metrics["skipped"] += 1
            self._emit_event("tactical.request.skipped", {
                "request_id": request_id, "episode_id": episode_id,
                "observation_id": observation_id, "source_frame_id": frame_id,
                "source_capture_s": capture_s, "state": "skipped",
                "reason": "episode_finished_before_submission"})
        if self._task is not None and not self._task.done():
            try:
                await asyncio.wait_for(asyncio.shield(self._task),
                    timeout=self.config.timeout_s + 2.0)
            except TimeoutError:
                # The HTTP client has its own bounded socket timeout. Keep the task
                # owned by this episode until its worker thread returns.
                await asyncio.shield(self._task)
        self._generation += 1
        self._task = None

    async def close(self) -> None:
        self._closed = True
        await self.finish_episode()
        self.client.close()

