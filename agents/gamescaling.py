"""GameScaling's six-slice model adapter and continuous CPU proposal policy."""

from __future__ import annotations

import asyncio
import base64
import io
import json
import math
import os
from pathlib import Path
import re
import time
import uuid
from types import SimpleNamespace
from typing import Any, Mapping

import requests
from PIL import Image

from agents._gamescaling.action import Action as GameScalingAction, KEY_VOCAB
from agents._gamescaling.action import ACTION_END, THINK_OPEN, parse_action, split_reasoning
from agents._gamescaling.keymaps import MOUSE_BUTTONS, TO_PLAYWRIGHT, PLAYWRIGHT_TO_TOKEN
from agents._gamescaling.prompt import USER_TURN_TEXT, build_system_prompt, translate_controls
from harnesses.actions import ActionPlan
from harnesses.base import Decision
from harnesses.cpu.spatial import (ResourceLedger, RouteProgressTracker,
    SpatialUpdateWorker, SpatialWorldModel, merge_current_semantic_entities)
from harnesses.cpu.semantic_observer import AsyncVisualSemanticObserver
from harnesses.cpu.tracking import AutonomousObjectTracker
from harnesses.cpu.spatial_controller import SpatialController


def _normalize_endpoint(value: str) -> str:
    url = str(value).rstrip("/")
    if url.endswith("/chat/completions"):
        return url
    return url + "/chat/completions" if url.endswith("/v1") else url + "/v1/chat/completions"


def _image_url(image_bytes: bytes) -> str:
    with Image.open(io.BytesIO(image_bytes)) as source:
        image = source.convert("RGB")
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def _user_turn(image_url: str, reasoning_memory: str | None = None) -> dict[str, Any]:
    current_screen = USER_TURN_TEXT
    if reasoning_memory:
        current_screen = f"{reasoning_memory}\n\n{USER_TURN_TEXT}"
    return {"role": "user", "content": [
        {"type": "text", "text": current_screen},
        {"type": "image_url", "image_url": {"url": image_url}},
    ]}


def _finalize_reply(text: str, finish_reason: str | None, reasoning: bool) -> str:
    prefill = THINK_OPEN if reasoning else "<think>\n\n</think>"
    text = text or ""
    if not text.lstrip().startswith(THINK_OPEN):
        text = prefill + text
    _, tail, closed = split_reasoning(text)
    if closed and "<|action_start|>" not in tail:
        body = tail.strip()
        if re.match(r"^-?\d", body) and ";" in body:
            text = text[:len(text) - len(tail)] + "<|action_start|>" + body
    if (finish_reason == "stop" and "<|action_start|>" in text and
            ACTION_END not in text[text.rfind("<|action_start|>"):]):
        text += ACTION_END
    return text


class IncompleteStructuredResponse(ValueError):
    """An API response ended before a complete structured value was generated."""

    def __init__(self, raw_text: str, finish_reason: str):
        self.raw_text = raw_text
        self.finish_reason = finish_reason
        super().__init__(f"structured response incomplete (finish_reason={finish_reason})")


class GameScalingProposalClient:
    """OpenAI-compatible vLLM client that only learns from GCA execution history."""

    controller_id = "gamescaling"
    supports_episode_text_context = True

    def __init__(self, *, base_url: str = "http://127.0.0.1:8000/v1",
                 model: str = "gamescaling", api_key: str | None = None,
                 max_tokens: int = 512, timeout_s: float = 30.0,
                 history_len: int = 5, reasoning: bool = True,
                 json_action_prompt_variant: str | None = None,
                 reasoning_effort: str | None = None,
                 strata_prefix_cache: bool = False):
        if max_tokens <= 0 or timeout_s <= 0 or history_len < 0:
            raise ValueError("GameScaling token, timeout and history settings are invalid")
        self.url = _normalize_endpoint(base_url)
        self.model = str(model)
        self.api_key = api_key
        self.max_tokens = int(max_tokens)
        self.timeout_s = float(timeout_s)
        self.history_len = int(history_len)
        self.reasoning = bool(reasoning)
        self.reasoning_effort = (str(reasoning_effort).lower()
                                 if reasoning_effort is not None else None)
        self.strata_prefix_cache = bool(strata_prefix_cache)
        self.json_action_prompt_variant = (str(json_action_prompt_variant).upper()
                                           if json_action_prompt_variant else None)
        self.json_action_schema: dict[str, Any] | None = None
        self.json_allowed_keys: set[str] = set()
        self.json_allow_mouse = True
        self.session = requests.Session()
        self._semantic_session = requests.Session()
        self.system_prompt = ""
        self.reasoning_memory = ""
        self.metrics: dict[str, Any] = {}
        self.last_trace: dict[str, Any] = {}
        self.trace_writer = None
        self.debug_writer = None
        self._request_generation = 0
        self.async_transport = None

    def invalidate_pending(self) -> None:
        """Prevent already-running blocking HTTP workers from publishing stale results."""
        self._request_generation += 1

    def _headers(self) -> dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    def _emit_attempt(self, state: str, observation, **details) -> None:
        writer = self.trace_writer
        if writer is None:
            return
        payload = {"state": state, "model": self.model,
            "observation_id": getattr(observation, "observation_id", None),
            "observation_index": getattr(observation, "observation_index", None),
            **details}
        writer.emit("gamescaling.inference_attempt", payload,
            elapsed_s=getattr(observation, "t", None),
            correlations=({"observation_id": payload["observation_id"]}
                if payload["observation_id"] else {}), critical=False)

    async def activate(self, context, *, system_prompt: str | None = None) -> None:
        if system_prompt is not None:
            self.system_prompt = str(system_prompt)
            return
        game = getattr(context, "game", None)
        name = str(getattr(game, "game_name", None) or getattr(game, "game_id", None) or
                   getattr(game, "title", None) or "the game")
        player = getattr(game, "player", None)
        game_context = getattr(player, "context", None)
        controls = str(getattr(game_context, "control_notes", "") or "")
        description = str(getattr(game, "description", "") or "")
        game_rules = str(getattr(game, "game_rules", None) or description)
        rule_text = "\n".join(part for part in (description, f"Controls: {controls}" if controls else "")
                              if part)
        control_spec = getattr(player, "controls", None)
        allowed = sorted({str(key) for key in (
            *(getattr(control_spec, "allowed_keys", ()) or ()),
            *(getattr(control_spec, "lifecycle_keys", ()) or ()),
        )})
        if self.json_action_prompt_variant:
            from agents._gcastarter.json_prompt_adapter import build_gameplay_prompt, schema_for_controls

            self.json_allowed_keys = set(allowed)
            self.json_allow_mouse = bool(getattr(control_spec, "allow_clicks", True))
            self.json_action_schema = schema_for_controls(
                self.json_action_prompt_variant, self.json_allowed_keys,
                allow_mouse=self.json_allow_mouse)
            self.system_prompt = build_gameplay_prompt(
                self.json_action_prompt_variant, game_name=name, game_rules=game_rules,
                controls=controls)
            return
        bindings = [(PLAYWRIGHT_TO_TOKEN.get(key, key), "Available gameplay control")
                    for key in allowed]
        self.system_prompt = build_system_prompt(name, rules=translate_controls(rule_text),
            key_bindings=bindings or None,
            mouse_aim=bool(getattr(getattr(player, "controls", None), "allow_clicks", True)))

    async def run_structured(self, *, prompt: str, image_paths, schema,
                             system_prompt: str | None = None,
                             text_context_messages=None):
        """Issue a cancellable structured HTTP request for V4 strategy."""
        import httpx
        messages = []
        active_system_prompt = system_prompt if system_prompt is not None else self.system_prompt
        if active_system_prompt:
            messages.append({"role": "system", "content": active_system_prompt})
        for item in text_context_messages or ():
            if (isinstance(item, Mapping) and item.get("role") in {"user", "assistant"}
                    and isinstance(item.get("content"), str)):
                messages.append({"role": item["role"], "content": item["content"]})
        content = [{"type": "text", "text": str(prompt)}]
        for path in image_paths:
            content.append({"type": "image_url", "image_url": {
                "url": _image_url(Path(path).read_bytes())}})
        messages.append({"role": "user", "content": content})
        body = {"model": self.model, "messages": messages, "temperature": 0.2,
            "max_tokens": self.max_tokens, "response_format": {"type": "json_schema",
                "json_schema": {"name": "gcastarter_strategic_scripts", "strict": True,
                    "schema": schema}}}
        if self.reasoning_effort is not None:
            body["reasoning_effort"] = self.reasoning_effort
        if (self.strata_prefix_cache and text_context_messages and len(messages) >= 3 and
                messages[0].get("role") == "system" and messages[1].get("role") == "user"):
            body["strata_prefix"] = {"messages": 2}
        started = time.perf_counter()
        self.metrics["http_requests"] = int(self.metrics.get("http_requests", 0)) + 1
        self.metrics["model_calls"] = int(self.metrics.get("model_calls", 0)) + 1
        try:
            async with httpx.AsyncClient(timeout=self.timeout_s,
                    transport=self.async_transport) as client:
                response = await client.post(self.url, json=body, headers=self._headers())
                response.raise_for_status()
                received_at = time.perf_counter()
                return self._parse_structured_payload(response.json(), started, received_at)
        except Exception:
            self.metrics["inference_failures"] = int(
                self.metrics.get("inference_failures", 0)) + 1
            raise

    def _run_structured(self, prompt: str, image_paths, schema, system_prompt=None,
                        text_context_messages=None):
        messages = []
        active_system_prompt = system_prompt if system_prompt is not None else self.system_prompt
        if active_system_prompt:
            messages.append({"role": "system", "content": active_system_prompt})
        for item in text_context_messages or ():
            if (not isinstance(item, Mapping) or item.get("role") not in {
                    "user", "assistant"} or not isinstance(item.get("content"), str)):
                continue
            messages.append({"role": item["role"], "content": item["content"]})
        content = [{"type": "text", "text": str(prompt)}]
        for path in image_paths:
            content.append({"type": "image_url", "image_url": {
                "url": _image_url(Path(path).read_bytes())}})
        messages.append({"role": "user", "content": content})
        body = {"model": self.model, "messages": messages, "temperature": 0.2,
            "max_tokens": self.max_tokens, "response_format": {"type": "json_schema",
                "json_schema": {"name": "gcastarter_strategic_scripts", "strict": True,
                                "schema": schema}}}
        if self.reasoning_effort is not None:
            body["reasoning_effort"] = self.reasoning_effort
        # Strata can pin a stable request prefix in its server-side KV cache.
        # The system prompt and episode bootstrap are invariant within an episode;
        # later text and current images remain request-specific after this boundary.
        if (self.strata_prefix_cache and text_context_messages and len(messages) >= 3 and
                messages[0].get("role") == "system" and
                messages[1].get("role") == "user"):
            body["strata_prefix"] = {"messages": 2}
        started = time.perf_counter()
        self.metrics["http_requests"] = int(self.metrics.get("http_requests", 0)) + 1
        self.metrics["model_calls"] = int(self.metrics.get("model_calls", 0)) + 1
        try:
            response = self.session.post(self.url, json=body, headers=self._headers(),
                                         timeout=self.timeout_s)
            response.raise_for_status()
            received_at = time.perf_counter()
            return self._parse_structured_payload(response.json(), started, received_at)
        except Exception:
            self.metrics["inference_failures"] = int(
                self.metrics.get("inference_failures", 0)) + 1
            raise

    def _parse_structured_payload(self, payload, started, received_at=None):
        latency = max(0.0, (received_at or time.perf_counter()) - started)
        self.metrics.setdefault("model_response_latency_s", []).append(round(latency, 6))
        usage = payload.get("usage") if isinstance(payload, Mapping) else None
        if isinstance(usage, Mapping):
            for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
                if isinstance(usage.get(key), (int, float)) and not isinstance(usage.get(key), bool):
                    self.metrics[key] = int(self.metrics.get(key, 0)) + max(0, int(usage[key]))
            details = usage.get("prompt_tokens_details")
            cached = details.get("cached_tokens") if isinstance(details, Mapping) else usage.get("cached_tokens")
            if isinstance(cached, (int, float)) and not isinstance(cached, bool):
                self.metrics["cached_prompt_tokens"] = int(
                    self.metrics.get("cached_prompt_tokens", 0)) + max(0, int(cached))
        choice = (payload.get("choices") or [{}])[0]
        finish_reason = choice.get("finish_reason")
        message = choice.get("message") or {}
        text = message.get("content") or ""
        if isinstance(text, list):
            text = "".join(str(part.get("text") or "") for part in text
                if isinstance(part, Mapping))
        if not isinstance(text, str):
            raise ValueError("structured model response content was not text")
        if finish_reason == "length":
            error = IncompleteStructuredResponse(text, str(finish_reason))
            error.usage, error.latency_s = usage or {}, latency
            raise error
        try:
            parsed = json.loads(text)
        except (TypeError, ValueError) as error:
            error.raw_text = text
            error.usage = usage or {}
            error.latency_s = latency
            raise
        return {"text": text, "parsed": parsed, "usage": usage or {},
            "finish_reason": finish_reason}, latency

    async def finish_episode(self) -> None:
        # Context is constructed from each observation's physically confirmed history.
        return None

    async def close(self) -> None:
        self.session.close()
        self._semantic_session.close()

    def analyze_visual_scene(self, image_bytes: bytes, instructions: str,
                             observation_id: str | None = None) -> str:
        """Return bounded JSON visual labels for the asynchronous spatial worker."""
        request_id = uuid.uuid4().hex
        started = time.monotonic()
        metrics = getattr(self, "metrics", None)
        if isinstance(metrics, dict):
            metrics["semantic_http_requests"] = int(metrics.get("semantic_http_requests", 0)) + 1
        image = _image_url(bytes(image_bytes))
        prompt = ("Inspect this game screenshot using only visible evidence. "
            "Return JSON only with schema {\"entities\":[{\"bbox\":[left,top,right,bottom],"
            "\"role\":\"player|target|resource|objective|interactable|threat|enemy|hazard|"
            "environment|obstacle|wall\",\"name\":string,\"confidence\":number,"
            "visual_attributes\":{\"colour\":string,\"shape\":string,\"appearance\":string}}],"
            "\"resources\":[{\"name\":string,\"value\":number,\"capacity\":number|null,"
            "\"confidence\":number,\"replenishment_visible\":boolean}]}. Bounding boxes are "
            "normalized to 0..1. Include only clearly visible entities/resources. Do not infer "
            "hidden state or game score. For each entity, report visible colour, shape and "
            "appearance in visual_attributes, using empty strings when unclear. Game instructions: " +
            str(instructions or "")[:1200])
        self._emit_model_event("model.request.created", {"request_id":request_id,
            "observation_id":observation_id, "request_type":"visual_semantic_observation",
            "model_id":self.model, "state":"submitted",
            "request_started_monotonic_s":started}, request_id=request_id,
            observation_id=observation_id)
        try:
            response = self._semantic_session.post(self.url, headers=self._headers(), timeout=self.timeout_s,
                json={"model":self.model, "messages":[
                    {"role":"system", "content":"You are a screenshot-only visual annotation service. Output valid JSON."},
                    {"role":"user", "content":[{"type":"text", "text":prompt},
                        {"type":"image_url", "image_url":{"url":image}}]}],
                    "temperature":0, "max_tokens":512})
            response.raise_for_status()
            body = response.json()
            choices = body.get("choices", ()) if isinstance(body, Mapping) else ()
            message = choices[0].get("message", {}) if choices else {}
            content = message.get("content", "") if isinstance(message, Mapping) else ""
            if isinstance(content, list):
                content = "".join(str(part.get("text", "")) for part in content
                    if isinstance(part, Mapping))
            if not isinstance(content, str):
                raise ValueError("visual semantics response content was not text")
            usage = body.get("usage", {}) if isinstance(body, Mapping) else {}
            if isinstance(metrics, dict) and isinstance(usage, Mapping):
                for key in ("prompt_tokens", "completion_tokens", "total_tokens"):
                    if isinstance(usage.get(key), (int, float)):
                        metrics[f"semantic_{key}"] = int(metrics.get(f"semantic_{key}", 0)) + max(
                            0, int(usage[key]))
            self._emit_model_event("model.response", {"request_id":request_id,
                "observation_id":observation_id, "request_type":"visual_semantic_observation",
                "model_id":self.model, "state":"completed",
                "latency_s":max(0.0, time.monotonic()-started), **dict(usage)},
                request_id=request_id, observation_id=observation_id)
            return content
        except Exception as exc:
            self._emit_model_event("model.response", {"request_id":request_id,
                "observation_id":observation_id, "request_type":"visual_semantic_observation",
                "model_id":self.model, "state":"failed", "error_type":type(exc).__name__,
                "latency_s":max(0.0, time.monotonic()-started)}, request_id=request_id,
                observation_id=observation_id)
            raise

    def _observation_image(self, observation) -> bytes:
        image = getattr(observation, "image_bytes", None)
        if image is not None:
            return bytes(image)
        path = getattr(observation, "screenshot_path", None)
        if path:
            from pathlib import Path
            return Path(path).read_bytes()
        raise ValueError("GameScaling requires the current screenshot")

    def _request_messages(self, observation, *, reasoning_memory: str | None = None) -> list[dict[str, Any]]:
        current_image = _image_url(self._observation_image(observation))
        memory = self.reasoning_memory if reasoning_memory is None else reasoning_memory
        messages: list[dict[str, Any]] = []
        if self.system_prompt:
            messages.append({"role": "system", "content": self.system_prompt})
        history = [item for item in (getattr(observation, "execution_history", ()) or ())
                   if isinstance(item, Mapping) and isinstance(item.get("executed_action"), str)
                   and item.get("confirmed", True) is True
                   and isinstance(item.get("image_bytes"), (bytes, bytearray))]
        if self.history_len:
            history = history[-self.history_len:]
        else:
            history = []
        if self.json_action_prompt_variant:
            from agents._gcastarter.json_prompt_adapter import history_action_json

            public = getattr(observation, "public_info", {}) or {}
            viewport = (int(public.get("width") or 1280), int(public.get("height") or 720))
        for item in history:
            messages.append(_user_turn(_image_url(bytes(item["image_bytes"]))))
            executed_action = item["executed_action"]
            if self.json_action_prompt_variant:
                executed_action = history_action_json(executed_action, viewport=viewport,
                    variant=self.json_action_prompt_variant)
            messages.append({"role": "assistant", "content": executed_action})
        messages.append(_user_turn(current_image, memory))
        return messages

    async def decide(self, observation, *, request_id: str | None = None,
                     reasoning_memory: str | None = None):
        memory = self.reasoning_memory if reasoning_memory is None else reasoning_memory
        if self.debug_writer is None:
            return await asyncio.to_thread(self._infer, observation, request_id=request_id,
                reasoning_memory=memory)
        inference = asyncio.create_task(asyncio.to_thread(self._infer, observation,
            request_id=request_id, reasoning_memory=memory))
        try:
            return await asyncio.shield(inference)
        except asyncio.CancelledError:
            if self.debug_writer is not None:
                try:
                    await inference
                except Exception:
                    pass
            raise

    async def decide_with_deadline(self, observation, *, timeout_s: float,
                                   request_id: str | None = None,
                                   reasoning_memory: str | None = None):
        """Run inference with a request timeout; proposal freshness is checked separately."""
        memory = self.reasoning_memory if reasoning_memory is None else reasoning_memory
        return await asyncio.to_thread(self._infer, observation,
            min(self.timeout_s, max(0.01, float(timeout_s))), request_id=request_id,
            reasoning_memory=memory)

    def _emit_model_event(self, kind: str, payload: dict[str, Any], *,
                          request_id: str, observation_id: str | None) -> None:
        if self.trace_writer is None:
            return
        correlations = {"request_id": request_id}
        if observation_id:
            correlations["observation_id"] = observation_id
        self.trace_writer.emit(kind, payload, correlations=correlations, critical=True)

    def _record_response_latency(self, elapsed_s: float) -> None:
        self.metrics.setdefault("model_response_latency_s", []).append(
            round(max(0.0, float(elapsed_s)), 6))

    @staticmethod
    def _canonical_usage(raw: Any) -> dict[str, int]:
        raw = raw if isinstance(raw, Mapping) else {}
        result = {}
        for target, aliases in (("prompt_tokens", ("prompt_tokens", "input_tokens")),
                                ("completion_tokens", ("completion_tokens", "output_tokens")),
                                ("total_tokens", ("total_tokens",))):
            value = next((raw.get(key) for key in aliases if raw.get(key) is not None), None)
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                result[target] = max(0, int(value))
        if "total_tokens" not in result and {"prompt_tokens", "completion_tokens"} <= result.keys():
            result["total_tokens"] = result["prompt_tokens"] + result["completion_tokens"]
        return result

    def _infer(self, observation, request_timeout_s: float | None = None,
               *, request_id: str | None = None, reasoning_memory: str | None = None):
        request_id = str(request_id or uuid.uuid4().hex)
        observation_id = getattr(observation, "observation_id", None)
        request_generation = self._request_generation
        messages = self._request_messages(observation, reasoning_memory=reasoning_memory)
        if self.json_action_prompt_variant:
            from agents._gcastarter.json_prompt_adapter import load_gameplay_profile

            profile = load_gameplay_profile(self.json_action_prompt_variant)
            body = {"model": self.model, "messages": messages,
                "temperature": float(profile.get("temperature", 0)),
                "max_tokens": min(self.max_tokens, int(profile.get("max_tokens", 256))),
                "chat_template_kwargs": {"enable_thinking":
                    str(profile.get("reasoning", "off")).lower() == "on"},
                "response_format": {"type": "json_schema", "json_schema": {
                    "name": f"gcastarter_action_{self.json_action_prompt_variant.lower()}",
                    "strict": True, "schema": self.json_action_schema}}}
        else:
            body = {"model": self.model, "messages": messages,
                "temperature": 1.0, "max_tokens": self.max_tokens,
                "skip_special_tokens": False,
                "stop": [ACTION_END],
                "continue_final_message": True, "add_generation_prompt": False}
            body["messages"].append({"role": "assistant", "content": THINK_OPEN if self.reasoning
                else "<think>\n\n</think>"})
        sent_history = [item for item in (getattr(observation, "execution_history", ()) or ())
            if isinstance(item, Mapping) and isinstance(item.get("executed_action"), str)
            and item.get("confirmed", True) is True
            and isinstance(item.get("image_bytes"), (bytes, bytearray))]
        sent_history = sent_history[-self.history_len:] if self.history_len else []
        screenshot_observation_ids = [
            str(item.get("observation_id") or
                f"{getattr(observation, 'episode_id', 'episode')}:{item.get('observation_index')}")
            for item in sent_history]
        screenshot_observation_ids.append(str(observation_id or ""))
        pending_trace = {"gamescaling_model": self.model,
            "gamescaling_history_observation_indices": [item.get("observation_index")
                for item in sent_history],
            "gamescaling_observation_id": getattr(observation, "observation_id", None),
            "gamescaling_inference_state": "pending"}
        if request_generation == self._request_generation:
            self.last_trace = pending_trace
            self._emit_attempt("pending", observation,
                request_id=request_id,
                history_observation_indices=pending_trace["gamescaling_history_observation_indices"])
        self.metrics["inference_attempts"] = int(self.metrics.get("inference_attempts", 0)) + 1
        self.metrics.setdefault("model_response_latency_s", [])
        # Count when the HTTP client is invoked, including requests that fail
        # or time out before receiving a response.
        self.metrics["http_requests"] = int(self.metrics.get("http_requests", 0)) + 1
        self.metrics["model_calls"] = int(self.metrics.get("model_calls", 0)) + 1
        request_started = time.monotonic()
        request_started_perf = time.perf_counter()
        self._emit_model_event("model.request.created", {
            "request_id": request_id, "observation_id": observation_id,
            "request_type": "gamescaling", "model_id": self.model,
            "state": "submitted", "request_started_monotonic_s": request_started,
            "source_observation_index": getattr(observation, "observation_index", None),
        }, request_id=request_id, observation_id=observation_id)
        response = None
        response_latency_s = None
        response_arrived_monotonic = None
        try:
            response = self.session.post(self.url, json=body,
                                         timeout=request_timeout_s or self.timeout_s,
                                         headers=self._headers())
            response_latency_s = max(0.0, time.perf_counter() - request_started_perf)
            response_arrived_monotonic = time.monotonic()
            status_code = getattr(response, "status_code", 200)
            if isinstance(status_code, int) and 200 <= status_code < 300:
                self._record_response_latency(response_latency_s)
            response.raise_for_status()
            payload = response.json()
        except Exception as exc:
            self.metrics["inference_failures"] = int(self.metrics.get("inference_failures", 0)) + 1
            elapsed = max(0.0, time.perf_counter() - request_started_perf)
            received_successful_http_response = (
                response_latency_s is not None and isinstance(status_code, int)
                and 200 <= status_code < 300)
            state = "timeout" if isinstance(exc, (requests.Timeout, TimeoutError)) else "failed"
            if self.debug_writer is not None:
                self.debug_writer.submit(body, None, metadata={
                    "episode_id": getattr(observation, "episode_id", None),
                    "observation_id": observation_id, "request_id": request_id,
                    "elapsed_s": getattr(observation, "t", None),
                    "request_started_monotonic": request_started,
                    "response_arrived_monotonic": response_arrived_monotonic if received_successful_http_response else None,
                    "response_elapsed_s": (float(getattr(observation, "t", 0.0)) + response_latency_s
                        if received_successful_http_response else None),
                    "request_elapsed_s": elapsed,
                    "model_response_received": received_successful_http_response,
                    "request_type": "gameplay", "model": self.model,
                    "screenshot_observation_ids": screenshot_observation_ids,
                    "status": state, "error": f"{type(exc).__name__}: {exc}"[:300]})
            self._emit_model_event("model.response", {
                "request_id": request_id, "observation_id": observation_id,
                "request_type": "gamescaling", "state": state,
                "latency_s": response_latency_s if received_successful_http_response else elapsed,
                "inference_latency_s": response_latency_s if received_successful_http_response else elapsed,
                "response_latency_s": response_latency_s if received_successful_http_response else None,
                "request_elapsed_s": elapsed, "model_response_received": received_successful_http_response,
                "response_arrived_monotonic_s": response_arrived_monotonic,
                "error": f"{type(exc).__name__}: {exc}"[:300], "usage": {},
                "proposal_disposition": "invalidated" if request_generation != self._request_generation else "unavailable",
            }, request_id=request_id, observation_id=observation_id)
            if request_generation == self._request_generation:
                self.last_trace = {**pending_trace, "gamescaling_inference_state": "failed",
                    "gamescaling_error": f"{type(exc).__name__}: {exc}"[:300]}
                self._emit_attempt("failed", observation,
                    error=f"{type(exc).__name__}: {exc}"[:300])
            self._emit_attempt(state, observation, request_id=request_id,
                error=f"{type(exc).__name__}: {exc}"[:300], latency_s=elapsed)
            raise
        try:
            choice = (payload.get("choices") or [{}])[0]
            message = choice.get("message") or {}
            text = message.get("content") or ""
            finish = choice.get("finish_reason")
            if self.json_action_prompt_variant:
                from agents._gcastarter.json_prompt_adapter import parse_json_action

                parsed_json = json.loads(text)
                public = getattr(observation, "public_info", {}) or {}
                parsed = parse_json_action(parsed_json,
                    allowed_keys=self.json_allowed_keys, allow_mouse=self.json_allow_mouse,
                    viewport=(int(public.get("width") or 1280), int(public.get("height") or 720)),
                    schema=self.json_action_schema)
                finalized = text
            else:
                finalized = _finalize_reply(text, finish, self.reasoning)
                parsed = parse_action(finalized)
            native = gamescaling_action_to_gca(parsed, observation) if parsed.parsed else None
        except Exception as exc:
            self.metrics["inference_failures"] = int(self.metrics.get("inference_failures", 0)) + 1
            elapsed = max(0.0, time.perf_counter() - request_started_perf)
            if self.debug_writer is not None:
                self.debug_writer.submit(body, payload, metadata={
                    "episode_id": getattr(observation, "episode_id", None),
                    "observation_id": observation_id, "request_id": request_id,
                    "elapsed_s": getattr(observation, "t", None),
                    "request_started_monotonic": request_started,
                    "response_arrived_monotonic": response_arrived_monotonic,
                    "response_elapsed_s": float(getattr(observation, "t", 0.0)) + response_latency_s,
                    "request_type": "gameplay", "model": self.model,
                    "screenshot_observation_ids": screenshot_observation_ids,
                    "status": "invalid", "parsed": False,
                    "validation": False, "error": f"{type(exc).__name__}: {exc}"[:300]})
            self._emit_model_event("model.response", {
                "request_id": request_id, "observation_id": observation_id,
                "request_type": "gamescaling", "state": "failed",
                "latency_s": response_latency_s, "inference_latency_s": response_latency_s,
                "response_latency_s": response_latency_s, "request_elapsed_s": elapsed,
                "response_processing_latency_s": max(0.0, elapsed - response_latency_s),
                "model_response_received": True,
                "error": f"response_parse_or_translation:{type(exc).__name__}: {exc}"[:300],
                "usage": self._canonical_usage(payload.get("usage")),
                "proposal_disposition": "invalidated" if request_generation != self._request_generation else "invalid",
                "response_arrived_monotonic_s": response_arrived_monotonic,
            }, request_id=request_id, observation_id=observation_id)
            self._emit_attempt("failed", observation, request_id=request_id,
                error=f"response_parse_or_translation:{type(exc).__name__}: {exc}"[:300],
                latency_s=elapsed)
            raise
        elapsed = max(0.0, time.perf_counter() - request_started_perf)
        response_latency_s = float(response_latency_s or 0.0)
        processing_latency_s = max(0.0, elapsed - response_latency_s)
        usage_raw = payload.get("usage") or {}
        usage = self._canonical_usage(usage_raw)
        self.metrics["tokens"] = int(self.metrics.get("tokens", 0) or 0) + usage.get("total_tokens", 0)
        self.metrics["prompt_tokens"] = int(self.metrics.get("prompt_tokens", 0) or 0) + usage.get("prompt_tokens", 0)
        self.metrics["completion_tokens"] = int(self.metrics.get("completion_tokens", 0) or 0) + usage.get("completion_tokens", 0)
        decision = Decision(plan=ActionPlan(actions=[native] if native else []),
            thinking=split_reasoning(finalized)[0], note="GameScaling proposal",
            model_output=finalized, finish_reason=finish,
            usage={key: value for key, value in usage.items()
                   if isinstance(value, (str, int, float))},
            provider_metadata={"gamescaling_request_id": request_id,
                "gamescaling_parsed": parsed.parsed,
                "gamescaling_executable": native is not None,
                "gamescaling_dropped_tokens": list(parsed.dropped),
                "gamescaling_empty_or_unsupported": native is None},
            inference_latency_s=response_latency_s)
        if self.debug_writer is not None:
            self.debug_writer.submit(body, payload, metadata={
                "episode_id": getattr(observation, "episode_id", None),
                "observation_id": observation_id, "request_id": request_id,
                "elapsed_s": getattr(observation, "t", None),
                "request_started_monotonic": request_started,
                "response_arrived_monotonic": response_arrived_monotonic,
                "response_elapsed_s": float(getattr(observation, "t", 0.0)) + response_latency_s,
                "request_type": "gameplay", "model": self.model,
                "screenshot_observation_ids": screenshot_observation_ids,
                "status": "valid" if native is not None else
                    "empty" if parsed.parsed and parsed.is_noop else "invalid",
                "raw_text": text, "parsed": parsed.parsed,
                "validation": bool(native is not None or (parsed.parsed and parsed.is_noop)),
                "action_id": request_id})
        self.metrics["inference_calls"] = int(self.metrics.get("inference_calls", 0)) + 1
        response_state = "completed" if native else "completed_empty"
        self._emit_model_event("model.response", {
            "request_id": request_id, "observation_id": observation_id,
            "request_type": "gamescaling", "model_id": self.model,
            "state": response_state, "latency_s": response_latency_s,
            "inference_latency_s": response_latency_s, "response_latency_s": response_latency_s,
            "request_elapsed_s": elapsed, "response_processing_latency_s": processing_latency_s,
            "model_response_received": True, "usage": usage,
            "provider_usage": {key: value for key, value in usage_raw.items()
                if isinstance(value, (str, int, float))},
            "proposal_valid": native is not None, "proposal_empty": native is None,
            "proposal_disposition": "available" if request_generation == self._request_generation else "invalidated",
            "response_arrived_monotonic_s": response_arrived_monotonic,
        }, request_id=request_id, observation_id=observation_id)
        if request_generation == self._request_generation:
            self.last_trace = {**pending_trace, "gamescaling_inference_state": "completed",
            "gamescaling_action_parsed": parsed.parsed,
            "gamescaling_action_executable": native is not None,
            "gamescaling_http_latency_s": response_latency_s,
            "gamescaling_completion_tokens": usage.get("completion_tokens")}
            self._emit_attempt("completed" if native else "completed_empty", observation,
                action_parsed=parsed.parsed, action_executable=native is not None,
                completion_tokens=usage.get("completion_tokens"),
                request_id=request_id, history_observation_indices=pending_trace[
                    "gamescaling_history_observation_indices"], http_latency_s=elapsed)
        return type("GameScalingProposal", (), {"controller_id": "gamescaling",
            "decision": decision, "observation_id": getattr(observation, "observation_id", None),
            "episode_id": getattr(observation, "episode_id", None),
            "request_id": request_id})()


def _step_values(total: float, count: int = 6) -> list[float]:
    share = float(total) / count
    return [share] * count


def _native_key(key: str) -> str:
    reverse = {value.casefold(): token for token, value in TO_PLAYWRIGHT.items()}
    token = reverse.get(str(key).casefold())
    if token is not None:
        return token
    if str(key).casefold() in {item.casefold() for item in TO_PLAYWRIGHT}:
        return next(item for item in TO_PLAYWRIGHT if item.casefold() == str(key).casefold())
    return str(key)


def gamescaling_action_to_gca(action: GameScalingAction, observation: Any) -> dict[str, Any] | None:
    """Translate a parsed GameScaling 200 ms chunk to GCA's native chunk."""
    if not action.parsed or action.truncated or action.is_noop:
        return None
    public = getattr(observation, "public_info", {}) or {}
    width, height = int(public.get("width") or 1280), int(public.get("height") or 720)
    held = getattr(observation, "held_state", {}) or {}
    pointer = held.get("pointer") if isinstance(held, Mapping) else None
    try:
        x, y = ((float(pointer[0]), float(pointer[1])) if pointer is not None
                else (width / 2.0, height / 2.0))
    except (TypeError, ValueError, IndexError):
        x, y = width / 2.0, height / 2.0
    dx = float(action.mouse[0]) * width / 1000.0
    dy = float(action.mouse[1]) * height / 1000.0
    wheel = int(round(action.mouse[2]))
    if wheel and any(group for group in action.steps):
        # Official GGA exposes scroll as its own tool and cannot dispatch it
        # alongside held keys or mouse buttons in one call.
        return None
    x_parts, y_parts = _step_values(dx), _step_values(dy)
    wheel_steps = [0] * 6
    if wheel:
        wheel_steps[0] = wheel
    steps = []
    for index, group in enumerate(action.steps[:6]):
        x += x_parts[index]
        y += y_parts[index]
        buttons = [MOUSE_BUTTONS[key] for key in group if key in MOUSE_BUTTONS]
        keys = [TO_PLAYWRIGHT.get(key, key) for key in group if key not in MOUSE_BUTTONS]
        steps.append({"keys": keys, "buttons": buttons,
            "x": int(round(max(0, min(width - 1, x)))),
            "y": int(round(max(0, min(height - 1, y)))),
            "duration_ms": 33, "wheel": wheel_steps[index]})
    return {"action": "gamescaling_chunk", "steps": steps,
        "mouse_endpoint": (steps[-1]["x"], steps[-1]["y"]),
        "release_at_end": False, "gamescaling_native": True}


def encode_gamescaling_execution_action(actions: list[Mapping[str, Any]], *,
        held_state: Mapping[str, Any] | None, accepted: bool, continued: bool,
        viewport: tuple[int, int]) -> str:
    """Encode the physically confirmed GGA input as GameScaling action text."""
    width, height = viewport
    if width <= 0 or height <= 0:
        raise ValueError("execution-history viewport dimensions must be positive")
    held = held_state if isinstance(held_state, Mapping) else {}
    keys_now = list(held.get("keys", ()) or ())
    buttons_now = [str(item).casefold() for item in held.get("buttons", ()) or ()]
    native_buttons = {value: token for token, value in MOUSE_BUTTONS.items()}
    groups: list[list[str]] = [[] for _ in range(6)]
    dx = dy = wheel = 0.0
    cursor = 0
    pointer = held.get("pointer")
    try:
        pointer_x, pointer_y = (float(pointer[0]), float(pointer[1]))
    except (TypeError, ValueError, IndexError):
        pointer_x, pointer_y = width / 2.0, height / 2.0

    def tokenized(keys: Any, buttons: Any) -> list[str]:
        raw_keys = [keys] if isinstance(keys, str) else list(keys or ())
        raw_buttons = [buttons] if isinstance(buttons, str) else list(buttons or ())
        tokens = [_native_key(str(key)) for key in raw_keys]
        tokens.extend(native_buttons.get(str(button).casefold(), str(button))
                      for button in raw_buttons)
        # Preserve the portion of physically confirmed input that this model
        # can represent. The adapter retains the complete native execution
        # record separately, so dropping an unknown token cannot fabricate a
        # neutral action or interrupt inference.
        return [token for token in tokens if token in KEY_VOCAB]

    if (not accepted or continued) and not (continued and actions):
        state = tokenized(keys_now, buttons_now)
        if (keys_now or buttons_now) and not state:
            raise ValueError("confirmed held controls are not representable by GameScaling")
        groups = [list(state) for _ in range(6)]
    else:
        for action in actions:
            kind = str(action.get("action") or "").casefold()
            if kind == "gamescaling_chunk":
                steps = list(action.get("steps", ()) or ())[:6]
                for index, step in enumerate(steps):
                    target_index = cursor + index
                    if target_index >= len(groups):
                        groups.extend([[] for _ in range(target_index - len(groups) + 1)])
                    groups[target_index] = tokenized(step.get("keys", ()), step.get("buttons", ()))
                    if isinstance(step.get("dx"), (int, float)):
                        dx += float(step["dx"])
                        dy += float(step.get("dy", 0) or 0)
                    elif all(isinstance(step.get(name), (int, float)) for name in ("x", "y")):
                        target_x, target_y = float(step["x"]), float(step["y"])
                        dx += target_x - pointer_x
                        dy += target_y - pointer_y
                        pointer_x, pointer_y = target_x, target_y
                    wheel += float(step.get("wheel", 0) or 0)
                endpoint = action.get("mouse_endpoint")
                if not steps and isinstance(endpoint, (list, tuple)) and len(endpoint) == 2:
                    dx += float(endpoint[0]) - pointer_x
                    dy += float(endpoint[1]) - pointer_y
                    pointer_x, pointer_y = float(endpoint[0]), float(endpoint[1])
                cursor += len(steps)
                continue
            raw_keys = ([action.get("key")] if kind in {"press_key", "key_down"}
                        else action.get("keys", ()))
            default_button = "right" if kind == "right_click" else "left"
            raw_buttons = ([action.get("button") or default_button] if kind in {
                "click", "click_hold", "right_click", "drag"} else action.get("buttons", ()))
            state = tokenized(raw_keys, raw_buttons)
            duration = action.get("duration_ms")
            if not isinstance(duration, (int, float)):
                duration = float(action.get("duration", .2) or 0) * 1000
            count = max(0, int(math.ceil(max(0.0, float(duration)) / 33.0)))
            if cursor + count > len(groups):
                groups.extend([[] for _ in range(cursor + count - len(groups))])
            for index in range(cursor, cursor + count):
                groups[index] = list(state)
            cursor += count
            if kind in {"mouse_move", "move"}:
                if isinstance(action.get("dx"), (int, float)):
                    dx += float(action["dx"])
                    dy += float(action.get("dy", 0) or 0)
                elif all(isinstance(action.get(name), (int, float)) for name in ("x", "y")):
                    target_x, target_y = float(action["x"]), float(action["y"])
                    dx += target_x - pointer_x
                    dy += target_y - pointer_y
                    pointer_x, pointer_y = target_x, target_y
            elif kind in {"click", "click_hold", "right_click", "drag"} and all(
                    isinstance(action.get(name), (int, float)) for name in ("x", "y")):
                target_x, target_y = float(action["x"]), float(action["y"])
                dx += target_x - pointer_x
                dy += target_y - pointer_y
                pointer_x, pointer_y = target_x, target_y
            if kind == "scroll":
                wheel -= float(action.get("dy", action.get("delta_y", 0)) or 0)
        if not any(groups) and (keys_now or buttons_now):
            groups = [tokenized(keys_now, buttons_now) for _ in range(6)]

    if len(groups) > 6:
        # The public helper historically returned one chunk. Retain all input
        # state for callers of the helper by saturating each vocabulary-safe
        # action over a complete six-slice window; adapter history uses the
        # windowed helper below for exact segmentation.
        groups = (groups + [[] for _ in range((-len(groups)) % 6)])[:6]
    native = GameScalingAction(mouse=(dx * 1000.0 / width,
        dy * 1000.0 / height, wheel), steps=groups, parsed=True)
    if (accepted and not continued and actions and
            not any(any(group) for group in groups) and not dx and not dy and not wheel and
            any(str(item.get("action", "")).casefold() in {
                "press_key", "key_down", "set_keys", "press_keys", "click", "click_hold",
                "right_click", "drag"} for item in actions if isinstance(item, Mapping))):
        raise ValueError("confirmed execution contains no controls representable by GameScaling")
    return native.to_text()


def encode_gamescaling_execution_windows(actions: list[Mapping[str, Any]], *,
        held_state: Mapping[str, Any] | None, accepted: bool, continued: bool,
        viewport: tuple[int, int]) -> list[str | None]:
    """Encode actual execution into ordered 200 ms GameScaling history windows."""
    width, height = viewport
    if width <= 0 or height <= 0:
        raise ValueError("execution-history viewport dimensions must be positive")
    held = held_state if isinstance(held_state, Mapping) else {}
    if (not accepted or continued) and not (continued and actions):
        return [encode_gamescaling_execution_action([], held_state=held,
            accepted=False, continued=True, viewport=viewport)]
    windows: list[str | None] = []
    pending: list[Mapping[str, Any]] = []
    pending_slices = 0

    def encode_window(items: list[Mapping[str, Any]]) -> str | None:
        try:
            return encode_gamescaling_execution_action(items, held_state=held,
                accepted=True, continued=False, viewport=viewport)
        except ValueError as exc:
            if "no controls representable" in str(exc):
                return None
            raise

    # Pack native durations in six 33 ms slices. Split actions at a window
    # boundary instead of clipping them, preserving both ordering and holds.
    for action in actions:
        if not isinstance(action, Mapping):
            continue
        duration = action.get("duration_ms")
        if not isinstance(duration, (int, float)):
            duration = float(action.get("duration", .2) or 0) * 1000
        total_slices = max(1, int(math.ceil(max(0.0, float(duration)) / 33.0)))
        consumed = 0
        while consumed < total_slices:
            take = min(6 - pending_slices, total_slices - consumed)
            copy = dict(action)
            copy["duration_ms"] = take * 33.0
            kind = str(copy.get("action") or "").casefold()
            if kind == "gamescaling_chunk":
                source_steps = list(copy.get("steps", ()) or ())
                if source_steps:
                    offset = consumed % len(source_steps)
                    copy["steps"] = [source_steps[(offset + index) % len(source_steps)]
                        for index in range(take)]
            elif kind in {"mouse_move", "move"} and isinstance(copy.get("dx"), (int, float)):
                copy["dx"] = float(copy["dx"]) * take / total_slices
                copy["dy"] = float(copy.get("dy", 0) or 0) * take / total_slices
            elif kind in {"mouse_move", "move", "click", "click_hold", "right_click"} and consumed:
                # The cursor reaches this absolute destination in the first
                # slice; subsequent windows retain held buttons without
                # reporting the same physical displacement again.
                copy.pop("x", None)
                copy.pop("y", None)
            elif kind in {"scroll", "wheel"} and consumed:
                copy["dy"] = 0
                copy["delta_y"] = 0
            elif kind == "drag":
                button = copy.get("button") or "left"
                start_x, start_y = float(copy.get("x1", 0) or 0), float(copy.get("y1", 0) or 0)
                end_x, end_y = float(copy.get("x2", start_x) or start_x), float(
                    copy.get("y2", start_y) or start_y)
                copy = {"action":"mouse_move", "buttons":[button],
                    "dx":(end_x - start_x) * take / total_slices,
                    "dy":(end_y - start_y) * take / total_slices,
                    "duration_ms":take * 33.0}
            pending.append(copy)
            pending_slices += take
            consumed += take
            if pending_slices == 6:
                windows.append(encode_window(pending))
                pending, pending_slices = [], 0
    if pending or not windows:
        windows.append(encode_window(pending))
    return windows


class GameScalingCPUAdapter:
    """Standalone CPU gameplay loop with GameScaling as an async proposal source."""

    controller_id = "gamescaling"
    cpu_lifecycle_enabled = True
    cpu_owner_active = True
    _MAX_PROPOSAL_AGE_S = 1.5

    def __init__(self, *, client: GameScalingProposalClient, explorer, lifecycle,
                 spatial_worker=None, visual_tracker=None):
        self.client, self.explorer, self.lifecycle = client, explorer, lifecycle
        self.spatial_worker = spatial_worker or SpatialUpdateWorker(SpatialWorldModel(
            minimum_identity_observations=3, camera_static_masking=True,
            reconstruct_visual_grid=True, smooth_motion=True))
        self.visual_tracker = visual_tracker or AutonomousObjectTracker(max_objects=24)
        self.resource_ledger = ResourceLedger()
        self.route_progress = RouteProgressTracker()
        self.semantic_observer = AsyncVisualSemanticObserver(interval_s=8.0,
            max_label_age_s=4.0)
        self._spatial_input_history: list[dict[str, Any]] = []
        self.spatial_controller = SpatialController(self.explorer, self.route_progress)
        self.spatial_controller.input_history = self._spatial_input_history
        self._spatial_result = None
        self._spatial_generation = 0
        self._spatial_context_key: tuple[str | None, str | None] | None = None
        self.resource_ledger.reset()
        self.route_progress.reset()
        self._metrics: dict[str, Any] = {"cpu_visual_assessments": 0,
            "owner_transitions": [], "gamescaling_proposals": 0}
        self._trace_writer = None
        self._task: asyncio.Task | None = None
        self._task_meta: dict[str, Any] | None = None
        self._cached_proposals: list[tuple[Any, dict[str, Any]]] = []
        self._last_submitted_observation_id = None
        self._allowed_keys: set[str] = set()
        self._lifecycle_keys: set[str] = set()
        self._allow_mouse = True
        self._public_instructions = ""
        self._owner = "cpu-lifecycle"
        self._last_trace: dict[str, Any] = {}
        self._request_generation = 0
        self._proposal_generation = 0
        self._last_lifecycle_state: str | None = None
        self._last_lifecycle_transition_key: str | None = None
        self._latest_observation = None
        self._inference_enabled = False

    def _invalidate_proposals(self) -> None:
        """Detach pending work and invalidate proposals from an old context."""
        self._inference_enabled = False
        self._request_generation += 1
        for _proposal, meta in self._cached_proposals:
            self._emit("gamescaling.arbitration", {
                "request_id": meta.get("request_id"),
                "proposal_id": meta.get("proposal_id"),
                "proposal_observation_id": meta.get("observation_id"),
                "reason": "invalidated_episode", "selected": False},
                self._latest_observation)
        if self._task_meta is not None:
            self._emit("gamescaling.arbitration", {
                "request_id": self._task_meta.get("request_id"),
                "proposal_observation_id": self._task_meta.get("observation_id"),
                "reason": "inference_invalidated_episode", "selected": False},
                self._latest_observation)
        invalidate = getattr(self.client, "invalidate_pending", None)
        if callable(invalidate):
            invalidate()
        if self._task is not None and not self._task.done():
            self._task.cancel()
        self._task = None
        self._task_meta = None
        self._cached_proposals.clear()

    def _invalidate_lifecycle_proposals(self) -> None:
        """Invalidate action candidates without cancelling their HTTP request."""
        self._proposal_generation += 1
        for _proposal, meta in self._cached_proposals:
            self._emit("gamescaling.arbitration", {
                "request_id": meta.get("request_id"),
                "proposal_id": meta.get("proposal_id"),
                "proposal_observation_id": meta.get("observation_id"),
                "reason": "invalidated_lifecycle", "selected": False},
                self._latest_observation)
        self._cached_proposals.clear()

    @property
    def trace_writer(self):
        return self._trace_writer

    @property
    def metrics(self):
        self._sync_client_metrics()
        return self._metrics

    @trace_writer.setter
    def trace_writer(self, writer):
        self._trace_writer = writer
        self.client.trace_writer = writer

    @property
    def last_trace(self):
        trace = dict(self.client.last_trace or {})
        trace.update(self._last_trace)
        return trace

    async def activate(self, context) -> None:
        self._invalidate_proposals()
        self._proposal_generation += 1
        self._last_lifecycle_state = None
        self._last_lifecycle_transition_key = None
        self._latest_observation = None
        self.semantic_observer.reset()
        if isinstance(getattr(self.client, "metrics", None), dict):
            self.client.metrics.clear()
        await self.client.activate(context)
        self._inference_enabled = True
        if hasattr(self.client, "last_trace"):
            self.client.last_trace = {}
        await self.explorer.activate(context)
        self.spatial_worker.reset(episode_id=None)
        self.spatial_controller.reset()
        self._spatial_result = None
        self._spatial_context_key = None
        self.resource_ledger.reset()
        self.route_progress.reset()
        self._spatial_generation = 0
        self.lifecycle.reset()
        self.semantic_observer.reset()
        game = getattr(context, "game", None)
        player = getattr(game, "player", None)
        controls = getattr(player, "controls", None)
        self._allowed_keys = set(getattr(controls, "allowed_keys", ()) or ())
        self._lifecycle_keys = set(getattr(controls, "lifecycle_keys", ()) or ())
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        game_context = getattr(player, "context", None)
        self._public_instructions = "\n".join(filter(None, (
            str(getattr(game, "description", "") or ""),
            str(getattr(game_context, "control_notes", "") or ""))))
        self._last_submitted_observation_id = None
        self._owner = "cpu-lifecycle"
        self._last_trace = {}

    async def finish_episode(self) -> None:
        self._invalidate_proposals()
        finish = getattr(self.explorer, "finish_episode", None)
        if callable(finish):
            await finish()
        await asyncio.to_thread(self.spatial_worker.reset, episode_id=None)
        self.spatial_controller.reset()
        self._spatial_result = None
        self._spatial_context_key = None
        self.resource_ledger.reset()
        self.route_progress.reset()
        self.lifecycle.reset()
        self.semantic_observer.reset()

    async def close(self) -> None:
        self._invalidate_proposals()
        self.semantic_observer.reset()
        await self.client.close()
        close = getattr(self.explorer, "close", None)
        if callable(close):
            await close()
        await asyncio.to_thread(self.spatial_worker.close)

    @staticmethod
    def _spatial_image(observation):
        frame = getattr(observation, "visual_frame", None)
        factory = getattr(frame, "rgb_image", None)
        if callable(factory):
            return factory()
        image_bytes = getattr(observation, "image_bytes", None)
        if image_bytes:
            try:
                with Image.open(io.BytesIO(image_bytes)) as image:
                    return image.convert("RGB")
            except (OSError, ValueError):
                return None
        path = getattr(observation, "screenshot_path", None)
        if path:
            with Image.open(path) as image:
                return image.convert("RGB")
        return None

    def _invalidate_spatial_result(self, reason: str, observation=None) -> None:
        result = self._spatial_result
        self.spatial_controller.reset()
        self.route_progress.reset()
        if result is None:
            return
        snapshot = getattr(result, "snapshot", None)
        self._emit("spatial.navigation_invalidated", {
            "reason": reason,
            "source_observation_id": getattr(snapshot, "observation_id", None),
            "source_episode_id": getattr(snapshot, "episode_id", None),
            "source_scene_id": getattr(snapshot, "scene_id", None)},
            observation or self._latest_observation)
        self._spatial_result = None

    def _spatial_result_is_fresh(self, observation) -> bool:
        result = self._spatial_result
        snapshot = getattr(result, "snapshot", None) if result is not None else None
        if snapshot is None:
            return False
        episode_id = getattr(observation, "episode_id", None)
        scene_id = getattr(observation, "scene_id", None)
        captured = getattr(observation, "captured_at_monotonic_s", None)
        now = float(captured) if isinstance(captured, (int, float)) and math.isfinite(float(captured)) else time.monotonic()
        age = now - float(getattr(snapshot, "timestamp_s", float("nan")))
        if (getattr(snapshot, "episode_id", None) != episode_id or
                getattr(snapshot, "scene_id", None) != scene_id or
                not math.isfinite(age) or age < -.001 or age > .6):
            self._invalidate_spatial_result("stale_or_context_changed", observation)
            return False
        return True

    def _update_shared_spatial_state(self, observation) -> None:
        """Feed screenshot-grounded tracks and confirmed inputs to shared planning."""
        episode_id = getattr(observation, "episode_id", None)
        observation_id = getattr(observation, "observation_id", None)
        scene_id = getattr(observation, "scene_id", None)
        context_key = (str(episode_id) if episode_id is not None else None,
            str(scene_id) if scene_id is not None else None)
        if self._spatial_context_key is not None and context_key != self._spatial_context_key:
            self._invalidate_spatial_result("episode_or_scene_changed", observation)
        self._spatial_context_key = context_key
        image = self._spatial_image(observation)
        if self._spatial_result is not None:
            self._spatial_result_is_fresh(observation)
        if image is None or not episode_id or not observation_id:
            return
        captured = getattr(observation, "captured_at_monotonic_s", None)
        timestamp = (float(captured) if isinstance(captured, (int, float)) and
            math.isfinite(float(captured)) else time.monotonic())
        tracks = self.visual_tracker.update(image, observation_id=str(observation_id),
            episode_id=str(episode_id), scene_id=str(scene_id) if scene_id is not None else None,
            timestamp_s=timestamp)
        track_quality = {}
        for track in tracks:
            track_id = str(getattr(track, "track_id", ""))
            last_timestamp = getattr(track, "last_timestamp_s", timestamp)
            try:
                tracking_freshness = max(0.0, timestamp - float(last_timestamp))
            except (TypeError, ValueError, OverflowError):
                tracking_freshness = .601
            track_quality[track_id] = {
                "tracking_confidence": getattr(track, "confidence", None),
                "tracking_freshness_s": tracking_freshness,
                "missed_observations": int(getattr(track, "missed_observations", 0) or 0),
            }
        entities = [{"track_id": row.track_id, "semantic_role": "unknown",
            "centroid": row.centroid, "velocity": row.velocity,
            "confidence": row.confidence, "bbox": row.bbox,
            "source_observation_id": getattr(row, "source_observation_id",
                getattr(row, "last_observation_id", None)),
            "timestamp_s": getattr(row, "timestamp_s", row.last_timestamp_s),
            "episode_id": str(episode_id),
            "scene_id": scene_id} for row in tracks]
        visual_results = getattr(observation, "visual_results", None)
        if not isinstance(visual_results, dict):
            visual_results = {}
            observation.visual_results = visual_results
        semantic_result = self.semantic_observer.poll(observation_id=str(observation_id),
            episode_id=str(episode_id), scene_id=str(scene_id) if scene_id is not None else None,
            timestamp_s=timestamp, entities=entities, width=image.width, height=image.height)
        if semantic_result.get("state") not in {"pending", "cancelled"}:
            self._emit("visual.semantic_observation", {key:value for key,value in semantic_result.items()
                if key not in {"semantic_entities", "resource_indicators"}}, observation)
        if semantic_result.get("state") == "completed":
            visual_results["semantic_entities"] = [
                *(visual_results.get("semantic_entities", ()) or ()),
                *semantic_result.get("semantic_entities", ())]
            visual_results["resource_indicators"] = [
                *(visual_results.get("resource_indicators", ()) or ()),
                *semantic_result.get("resource_indicators", ())]
        image_bytes = None
        try:
            image_bytes = self.client._observation_image(observation)
        except (OSError, ValueError, TypeError, AttributeError):
            pass
        infer_semantics = getattr(self.client, "analyze_visual_scene", None)
        if callable(infer_semantics) and image_bytes:
            started = self.semantic_observer.submit(infer_semantics,
                image_bytes=image_bytes, instructions=self._public_instructions,
                observation_id=str(observation_id), episode_id=str(episode_id),
                scene_id=str(scene_id) if scene_id is not None else None,
                timestamp_s=timestamp, game_time_s=float(getattr(observation, "t", 0.0)),
                entities=entities, width=image.width, height=image.height)
            if started:
                self._emit("visual.semantic_observation", {"state":"started",
                    "source_observation_id":str(observation_id),
                    "episode_id":str(episode_id), "scene_id":scene_id}, observation)
        entities = merge_current_semantic_entities(entities,
            visual_results,
            observation_id=str(observation_id), episode_id=str(episode_id),
            scene_id=str(scene_id) if scene_id is not None else None,
            timestamp_s=timestamp)
        outcome = getattr(observation, "action_outcome", None)
        confirmed_action_id = None
        confirmed_action_time_s = None
        confirmed_action = None
        for event in reversed(getattr(outcome, "input_events", ()) or ()):
            if isinstance(event, Mapping) and event.get("input_dispatch_monotonic_s") is not None:
                confirmed_action_id = str(event.get("execution_id") or event.get("event_id") or "") or None
                confirmed_action_time_s = event.get("input_dispatch_monotonic_s")
                confirmed_action = event.get("action") if isinstance(event.get("action"), Mapping) else None
                break
        for event in getattr(outcome, "input_events", ()) or ():
            if not isinstance(event, Mapping) or event.get("input_dispatch_monotonic_s") is None:
                continue
            identity = (event.get("event_id"), event.get("execution_id"),
                event.get("action_index"), event.get("input_dispatch_monotonic_s"))
            if not any((row.get("event_id"), row.get("execution_id"),
                    row.get("action_index"), row.get("input_dispatch_monotonic_s")) == identity
                    for row in self._spatial_input_history):
                self._spatial_input_history.append(dict(event))
        del self._spatial_input_history[:-64]
        resource_result = self.resource_ledger.observe_visual_results(
            getattr(observation, "visual_results", None), observation_id=str(observation_id),
            timestamp_s=timestamp, confirmed_action_id=confirmed_action_id,
            confirmed_action_time_s=confirmed_action_time_s,
            confirmed_action=confirmed_action)
        persist_costs = getattr(self.explorer, "persist_confirmed_resource_costs", None)
        if callable(persist_costs):
            persist_costs(resource_result["changes"], observation)
        resource_budgets = self.resource_ledger.available_budgets(timestamp)
        directional_resource_use = self.resource_ledger.directional_costs()
        resource_sources = self.resource_ledger.source_observation_ids()
        result, generation = self.spatial_worker.submit(image,
            observation_id=str(observation_id), episode_id=str(episode_id),
            scene_id=str(scene_id) if scene_id is not None else None,
            timestamp_s=timestamp, entities=entities,
            input_events=self._spatial_input_history,
            held_state=getattr(observation, "held_state", None) or {},
            elapsed_gameplay_s=float(getattr(observation, "t", 0.0)),
            resource_budgets=resource_budgets,
            directional_resource_use=directional_resource_use)
        if result is None or generation == self._spatial_generation:
            return
        snapshot = result.snapshot
        age = timestamp - float(snapshot.timestamp_s)
        if (snapshot.episode_id != episode_id or snapshot.scene_id != scene_id or
                age < -.001 or age > .6):
            return
        self._spatial_result, self._spatial_generation = result, generation
        player_id = getattr(snapshot, "player_track_id", None)
        player = (snapshot.entities.get(player_id) if player_id else None)
        outcome, movement_effect = self.spatial_controller.observe(snapshot,
            timestamp_s=timestamp, input_events=getattr(getattr(observation, "action_outcome", None),
                "input_events", ()) or (), observation=observation)
        if outcome is not None:
            self._emit("spatial.route_progress", outcome, observation)
        player_position = player_velocity = None
        spatial_control = bool(player is not None and
            snapshot.player_identity_confidence >= .6 and
            player.source_observation_id == snapshot.observation_id)
        if spatial_control:
            player_position = tuple(player.viewport_position)
            player_velocity = tuple(player.velocity)
        valid_roles = {"player", "avatar", "target", "resource", "objective",
            "interactable", "threat", "enemy", "hazard", "environment", "obstacle"}
        rows = []
        for entity in (getattr(snapshot, "entities", {}) or {}).values():
            semantic_role = str(getattr(entity, "semantic_role", "unknown") or "unknown").casefold()
            if spatial_control and str(entity.track_id) == str(player_id):
                semantic_role = "player"
            if semantic_role not in valid_roles:
                semantic_role = "unknown"
            tracking = track_quality.get(str(entity.track_id), {})
            freshness = max(0.0, float(tracking.get("tracking_freshness_s",
                getattr(entity, "freshness_s", timestamp - float(entity.source_timestamp_s)))))
            rows.append({"track_id": str(entity.track_id),
                "semantic_role": semantic_role,
                "centroid": entity.viewport_position, "velocity": entity.velocity,
                "confidence": entity.confidence, "captured_at_monotonic_s": entity.source_timestamp_s,
                "tracking_confidence": tracking.get("tracking_confidence", entity.confidence),
                "timestamp_s": entity.source_timestamp_s,
                "freshness_s": freshness, "tracking_freshness_s": freshness,
                "source_observation_id": entity.source_observation_id,
                "episode_id": snapshot.episode_id, "scene_id": snapshot.scene_id,
                "missed_observations": int(tracking.get("missed_observations", 0) or 0)})
        update = getattr(self.explorer, "update_visual_candidates", None)
        navigation = getattr(result, "navigation", {})
        if callable(update):
            update(rows, player_position=player_position, player_velocity=player_velocity,
                lifecycle_state="active", timestamp_s=timestamp, generate_candidates=True,
                semantic_learning=True, gameplay_context={"controls": sorted(self._allowed_keys),
                    "scene_id": scene_id}, scene_id=scene_id, episode_id=episode_id,
                visual_frame=getattr(observation, "visual_frame", None),
                navigation_direction=(navigation.get("direction")
                    if isinstance(navigation, Mapping) else None),
                spatial_control=spatial_control)
        self._emit("spatial.world_state", {
            "player_track_id": player_id,
            "player_identity_confidence": snapshot.player_identity_confidence,
            "player_identity_provenance": snapshot.player_identity_provenance,
            "player_position_available": player_position is not None,
            "player_position": player_position,
            "player_position_freshness_s": max(0.0, age),
            "player_position_source_observation_id": snapshot.observation_id,
            "camera_estimate_available": getattr(snapshot, "camera_motion", None) is not None,
            "camera_displacement": getattr(snapshot, "camera_motion", None),
            "camera_confidence": getattr(snapshot, "camera_confidence", 0.0),
            "camera_following": getattr(snapshot, "camera_following", False),
            "entity_count": len(snapshot.entities),
            "predicted_entity_count": sum(bool(getattr(entity, "predicted_positions", ()))
                for entity in snapshot.entities.values()),
            "motion_profile_count": sum(getattr(entity, "estimated_speed_px_s", 0) > 0
                for entity in snapshot.entities.values()),
            "navigation_grid": {key: getattr(result, "grid", {}).get(key) for key in
                ("width", "height", "cell_size_px", "geometry_confidence")},
            "navigation_suggestion_available": bool(navigation),
            "navigation_target_role": navigation.get("target_role")
                if isinstance(navigation, Mapping) else None,
            "navigation_path_cells": len(navigation.get("path", ()) or ())
                if isinstance(navigation, Mapping) else 0,
            "navigation_semantic_target_count": (0 if not isinstance(navigation, Mapping)
                or navigation.get("target_role") == "frontier" else 1),
            "navigation_exploration_step": isinstance(navigation, Mapping)
                and navigation.get("target_role") == "frontier",
            "movement_cost_sample_count": sum(result.movement_cost_samples.values()),
            "movement_effect": movement_effect,
            "resource_reading_count": resource_result["accepted"],
            "resource_rejected_count": resource_result["rejected"],
            "resource_change_count": len(resource_result["changes"]),
            "resource_budgets": resource_budgets,
            "directional_resource_costs": directional_resource_use,
            "resource_budget_source_observation_id": (next(iter(set(resource_sources.values())))
                if resource_sources and len(set(resource_sources.values())) == 1 else None),
            "resource_budget_source_observation_ids": resource_sources,
            "provisional_entity_count": len(entities),
            "evaluator_data_used": False}, observation)

    def _emit(self, event: str, payload: dict[str, Any], observation) -> None:
        if self.trace_writer is not None:
            self.trace_writer.emit(event, payload, elapsed_s=getattr(observation, "t", None),
                correlations={"observation_id": getattr(observation, "observation_id", None)},
                critical=event.endswith("owner_transition"))

    def _set_owner(self, owner: str, observation, reason: str) -> None:
        previous = self._owner
        self._owner = owner
        if previous != owner:
            transition = {"from": previous, "to": owner, "reason": reason,
                "observation_id": getattr(observation, "observation_id", None)}
            self.metrics["owner_transitions"].append(transition)
            del self.metrics["owner_transitions"][:-64]
            self._emit("gamescaling.owner_transition", transition, observation)

    def _emit_navigation_arbitration(self, observation, action, *, candidate_id=None) -> None:
        if not self._spatial_result_is_fresh(observation):
            return
        result = self._spatial_result
        navigation = getattr(result, "navigation", None)
        if not isinstance(navigation, Mapping):
            return
        keys: set[str] = set()
        if isinstance(action, Mapping):
            if isinstance(action.get("key"), str):
                keys.add(action["key"])
            keys.update(str(key) for key in action.get("keys", ()) or ())
            for step in action.get("steps", ()) or ():
                if isinstance(step, Mapping):
                    keys.update(str(key) for key in step.get("keys", ()) or ())
        direction = navigation.get("direction")
        route_vectors = {"left": (-1, 0), "right": (1, 0),
            "up": (0, -1), "down": (0, 1)}
        route_action_selected = (direction in route_vectors and
            self.spatial_controller.direction(action) == route_vectors[direction])
        route_started = False
        snapshot = getattr(result, "snapshot", None)
        player_id = getattr(snapshot, "player_track_id", None)
        player = getattr(snapshot, "entities", {}).get(player_id) if player_id else None
        if route_action_selected and player is not None:
            route_started = self.spatial_controller.start_route_action(navigation,
                snapshot, observation, action,
                candidate_id=candidate_id or (action.get("candidate_id")
                    if isinstance(action, Mapping) else None),
                cell_size_px=float(getattr(result, "grid", {}).get("cell_size_px", 32)))
        self._emit("gamescaling.navigation_arbitration", {
            "navigation_target_role": navigation.get("target_role"),
            "navigation_path_cells": len(navigation.get("path", ()) or ()),
            "navigation_direction": direction,
            "route_action_selected": route_action_selected,
            "route_step_tracking_started": route_started,
            "selected_action_keys": sorted(keys)[:8],
            "source_observation_id": navigation.get("source_observation_id")}, observation)

    @staticmethod
    def _proposal(controller: str, actions: list[dict[str, Any]], note: str,
                  *, source=None, release_inputs=False):
        return SimpleNamespace(controller_id=controller,
            decision=Decision(plan=ActionPlan(actions=actions), note=note),
            release_inputs=release_inputs,
            candidate_id=getattr(source, "candidate_id", None),
            candidate_trial_id=getattr(source, "candidate_trial_id", None),
            candidate_context_key=getattr(source, "candidate_context_key", None),
            request_id=getattr(source, "request_id", None),
            proposal_id=getattr(source, "proposal_id", None))

    async def _submit_if_due(self, observation, now: float, *, force: bool = False) -> None:
        oid = getattr(observation, "observation_id", None)
        if (self._task is not None or oid is None or
                (not force and oid == self._last_submitted_observation_id)):
            return
        capture = getattr(observation, "captured_at_monotonic_s", None)
        if not isinstance(capture, (int, float)):
            capture = now
        # Proposal validity is bounded by observation age and episode time;
        # the HTTP request itself uses the configured client timeout.
        max_age = self._proposal_max_age(observation)
        deadline = (float(capture) + max_age if isinstance(capture, (int, float))
            else now + max_age)
        remaining = self._remaining_gameplay_s(observation)
        if remaining is not None:
            deadline = min(deadline, now + max(0.0, remaining))
        source_age = max(0.0, float(now) - float(capture))
        if ((remaining is not None and remaining <= 0) or deadline <= float(now) or
                source_age > max_age):
            self._emit("gamescaling.inference_submission_skipped", {
                "reason": "gameplay_deadline_expired" if remaining is not None and remaining <= 0
                    else "proposal_deadline_expired",
                "source_observation_id": oid, "source_capture_s": capture,
                "source_age_s": source_age, "proposal_deadline_s": deadline,
                "remaining_gameplay_s": remaining}, observation)
            return
        self._last_submitted_observation_id = oid
        effective_timeout = min(float(getattr(self.client, "timeout_s", 30.0)),
            max(0.001, deadline - float(now)))
        self._task_meta = {"observation_id": oid,
            "request_id": uuid.uuid4().hex,
            "episode_id": getattr(observation, "episode_id", None),
            "scene_id": getattr(observation, "scene_id", None),
            "capture_s": capture, "deadline_s": deadline,
            "effective_timeout_s": effective_timeout,
            "generation": self._request_generation,
            "proposal_generation": self._proposal_generation,
            "source_context_key": self._context_key()}
        decide_with_deadline = getattr(self.client, "decide_with_deadline", None)
        if callable(decide_with_deadline):
            request_coro = decide_with_deadline(observation,
                timeout_s=effective_timeout, request_id=self._task_meta["request_id"])
        else:
            request_coro = self.client.decide(observation)
        request_task = asyncio.create_task(request_coro)
        self._task = asyncio.create_task(asyncio.wait_for(request_task,
            timeout=effective_timeout))
        self._task.add_done_callback(self._inference_request_completed)

    def _inference_request_completed(self, task: asyncio.Task) -> None:
        """Release a finished request and immediately continue with the newest context."""
        if self._task is not task:
            return
        meta = dict(self._task_meta or {})
        self._task = self._task_meta = None
        try:
            proposal = task.result()
            actions = list(getattr(getattr(getattr(proposal, "decision", None),
                "plan", None), "actions", ()) or ())
            observation = self._latest_observation
            completed_s = time.monotonic()
            generations_match = (meta.get("generation") == self._request_generation and
                meta.get("proposal_generation") == self._proposal_generation)
            response_fresh = (observation is not None and
                self._proposal_is_fresh(meta, observation, completed_s))
            if (actions and self._last_lifecycle_state == "active" and response_fresh and
                    generations_match):
                meta.update({"proposal_id": uuid.uuid4().hex,
                    "completed_s": completed_s})
                try:
                    proposal.request_id = meta["request_id"]
                    proposal.proposal_id = meta["proposal_id"]
                except Exception:
                    pass
                if len(self._cached_proposals) >= 8:
                    _evicted_proposal, evicted_meta = self._cached_proposals.pop(0)
                    self._emit("gamescaling.arbitration", {
                        "reason": "proposal_cache_capacity_eviction",
                        "request_id": evicted_meta.get("request_id"),
                        "proposal_id": evicted_meta.get("proposal_id"),
                        "proposal_observation_id": evicted_meta.get("observation_id"),
                        "evicted_candidate_source": "gamescaling",
                        "selected": False}, observation)
                self._cached_proposals.append((proposal, meta))
                self.metrics["gamescaling_proposals"] += 1
            else:
                reason = ("empty_action" if not actions else "invalidated"
                    if not generations_match else "lifecycle_inactive"
                    if self._last_lifecycle_state != "active" else
                    "expired_or_context_changed")
                self._emit("gamescaling.arbitration", {"reason": reason,
                    "request_id": meta.get("request_id"),
                    "proposal_observation_id": meta.get("observation_id")}, observation)
        except asyncio.CancelledError:
            pass
        except asyncio.TimeoutError:
            self._metrics["gamescaling_deadline_timeouts"] = int(
                self._metrics.get("gamescaling_deadline_timeouts", 0)) + 1
            self._emit("gamescaling.arbitration", {"reason": "inference_deadline_timeout",
                "request_id": meta.get("request_id"),
                "proposal_observation_id": meta.get("observation_id"),
                "deadline_s": meta.get("deadline_s")}, self._latest_observation)
        except Exception as exc:
            self._emit("gamescaling.arbitration", {"reason": "inference_failed",
                "request_id": meta.get("request_id"),
                "error": f"{type(exc).__name__}: {exc}"[:300]}, self._latest_observation)
        self._sync_client_metrics()
        latest = self._latest_observation
        if self._inference_enabled and latest is not None:
            # Continue even if the newest screenshot is unchanged; the response
            # that just completed has released the serialized request slot.
            asyncio.create_task(self._submit_if_due(latest, time.monotonic(), force=True))

    @staticmethod
    def _remaining_gameplay_s(observation) -> float | None:
        public = getattr(observation, "public_info", {}) or {}
        for name in ("remaining_time_s", "time_remaining_s", "remaining_seconds"):
            try:
                value = float(public.get(name))
                if math.isfinite(value):
                    return max(0.0, value)
            except (TypeError, ValueError, AttributeError):
                pass
        return None

    @classmethod
    def _proposal_max_age(cls, observation) -> float:
        remaining = cls._remaining_gameplay_s(observation)
        return min(cls._MAX_PROPOSAL_AGE_S, remaining) if remaining is not None else cls._MAX_PROPOSAL_AGE_S

    def _proposal_is_fresh(self, meta: Mapping[str, Any], observation,
                           now_monotonic_s: float | None = None) -> bool:
        now = time.monotonic() if now_monotonic_s is None else float(now_monotonic_s)
        capture = getattr(observation, "captured_at_monotonic_s", None)
        if not isinstance(capture, (int, float)):
            capture = now
        source_capture = meta.get("capture_s")
        age = (float(capture) - float(source_capture)
            if isinstance(capture, (int, float)) and isinstance(source_capture, (int, float))
            else None)
        return bool(age is not None and -0.01 <= age <= self._proposal_max_age(observation)
            and now <= float(meta.get("deadline_s", float("inf")))
            and meta.get("generation") == self._request_generation
            and meta.get("proposal_generation", self._proposal_generation) == self._proposal_generation
            and meta.get("episode_id") == getattr(observation, "episode_id", None)
            and meta.get("scene_id") == getattr(observation, "scene_id", None)
            and self._contexts_compatible(str(meta.get("source_context_key") or ""),
                self._context_key()))

    @staticmethod
    def _context_dimensions(context: str) -> dict[str, str]:
        if not context.startswith("ctx|"):
            return {"context": context}
        return {part.split("=", 1)[0]: part.split("=", 1)[1]
            for part in context.split("|")[1:] if "=" in part}

    def _contexts_compatible(self, source: str, current: str) -> bool:
        if source == current:
            return True
        source_dims, current_dims = self._context_dimensions(source), self._context_dimensions(current)
        if "context" in source_dims or "context" in current_dims:
            return False
        # Target, movement and threat summaries can change while an action is
        # in flight; grounding is checked again on the current screenshot.
        # Reject only objective/lifecycle changes that invalidate the proposal
        # at the gameplay level.
        for dimension in ("objective", "lifecycle"):
            old, new = source_dims.get(dimension), current_dims.get(dimension)
            if old is not None and new is not None and old != new and "unknown" not in {old, new}:
                return False
        return bool(source_dims and current_dims)

    @staticmethod
    def _candidate_is_eligible(score: Any) -> bool:
        return (isinstance(score, Mapping) and score.get("eligible") is True and
            isinstance(score.get("final_score"), (int, float)) and
            math.isfinite(float(score["final_score"])))

    async def decide(self, observation, *, submit_gamescaling: bool = True):
        # Keep this parameter for callers from older adapter versions. CPU-only
        # selection and execution must not pause the inference observation stream.
        self._inference_enabled = True
        self._latest_observation = observation
        self._update_shared_spatial_state(observation)
        await self.explorer.decide(observation, select_action=False)
        drain_learning = getattr(self.explorer, "drain_learning_events", None)
        if callable(drain_learning):
            for event in drain_learning():
                if event.get("kind") == "persistent_resource_cost_revalidated":
                    self.resource_ledger.restore_directional_cost(
                        event.get("direction"), event.get("resource_id"),
                        mean=event.get("mean_cost"), samples=event.get("sample_count", 1))
                self._emit("learning.persistent_memory", event, observation)
        features = getattr(getattr(self.explorer, "assessor", None), "last_features", None)
        lifecycle = self.lifecycle.observe(observation, features=features,
            public_instructions=self._public_instructions,
            allowed_keys=self._allowed_keys, lifecycle_keys=self._lifecycle_keys,
            allow_mouse=self._allow_mouse)
        lifecycle_state = str(lifecycle.state)
        transition = getattr(lifecycle, "transition", None)
        transition_key = repr(transition) if transition else None
        if ((self._last_lifecycle_state is not None and
                lifecycle_state != self._last_lifecycle_state) or
                (transition_key is not None and
                 transition_key != self._last_lifecycle_transition_key)):
            self._invalidate_lifecycle_proposals()
        self._last_lifecycle_state = lifecycle_state
        self._last_lifecycle_transition_key = transition_key
        self._last_trace = {"gamescaling_lifecycle_state": lifecycle.state,
            "execution_lifecycle_owner": self._owner,
            "gamescaling_arbitration_outcomes": []}
        self._sync_client_metrics()
        await self._submit_if_due(observation, time.monotonic())
        if lifecycle.state != "active":
            self._set_owner("cpu-lifecycle", observation, f"lifecycle_{lifecycle.state}")
            self._last_trace["execution_lifecycle_owner"] = self._owner
            actions = [dict(lifecycle.action)] if lifecycle.action else [
                {"action": "wait", "duration": 0.2}]
            return self._proposal("gamescaling-cpu-lifecycle", actions,
                "; ".join(lifecycle.evidence) or f"lifecycle {lifecycle.state}",
                release_inputs=True)
        self._set_owner("cpu-selection", observation, "continuous_cpu_gameplay")
        self._last_trace["execution_lifecycle_owner"] = self._owner
        cpu = self.explorer.select_from_assessment(observation)
        cpu_actions = list(getattr(getattr(getattr(cpu, "decision", None),
            "plan", None), "actions", ()) or ())
        cpu_action = cpu_actions[0] if cpu_actions else None
        cpu_grounded = bool(cpu_action and self._native_action_grounded(cpu_action, observation))
        scores = getattr(self.explorer, "last_selection_scores", ()) or ()
        cpu_score_row = next((row for row in scores if isinstance(row, dict) and
            row.get("candidate_id") == getattr(cpu, "candidate_id", None)), {})
        cpu_score = float(cpu_score_row.get("final_score", 0.0) or 0.0)
        cpu_eligible = bool(cpu_grounded and self._candidate_is_eligible(cpu_score_row))
        kept = []
        outcomes = []
        for model_proposal, meta in self._cached_proposals:
            actions = list(getattr(getattr(getattr(model_proposal, "decision", None),
                "plan", None), "actions", ()) or ())
            fresh = self._proposal_is_fresh(meta, observation)
            grounded = fresh and len(actions) == 1 and self._gamescaling_action_grounded(
                actions[0], observation)
            if not grounded:
                outcomes.append({"candidate_source": "gamescaling", "proposal_id": meta.get("proposal_id"),
                    "request_id": meta.get("request_id"),
                    "reason": "expired" if not fresh else "grounding_failure", "selected": False})
                continue
            candidate = dict(actions[0])
            scorer = getattr(self.explorer, "score_external_candidate", None)
            try:
                score_row = scorer(candidate, self._context_key()) if callable(scorer) else {}
            except Exception as exc:
                score_row = {"score_error": f"{type(exc).__name__}: {exc}"[:240]}
            score_row = score_row if isinstance(score_row, Mapping) else {}
            if "predicted_collision_penalty" not in score_row:
                risk_estimator = getattr(self.explorer, "_predicted_collision_risk", None)
                if callable(risk_estimator):
                    try:
                        risk, clearance = risk_estimator(candidate)
                        score_row = {**score_row, "predicted_collision_penalty":risk,
                            "predicted_minimum_clearance_px":clearance}
                    except Exception:
                        score_row = {**score_row, "predicted_collision_penalty":1.0}
            try:
                score = float(score_row.get("final_score", 0.0) or 0.0)
                if not math.isfinite(score):
                    score = 0.0
            except (TypeError, ValueError, OverflowError):
                score = 0.0
            risk = float(score_row.get("predicted_collision_penalty", 0.0) or 0.0)
            risk_threshold = float(getattr(self.explorer, "collision_risk_threshold", .45))
            if not math.isfinite(risk) or risk >= risk_threshold:
                outcomes.append({"candidate_source":"gamescaling",
                    "proposal_id":meta.get("proposal_id"), "request_id":meta.get("request_id"),
                    "reason":"predicted_collision_risk", "selected":False,
                    "grounded":True, "observation_id":getattr(observation, "observation_id", None),
                    "predicted_collision_penalty":risk,
                    "predicted_minimum_clearance_px":score_row.get(
                        "predicted_minimum_clearance_px")})
                continue
            kept.append((model_proposal, meta, candidate, score_row, score))
        # Fresh grounded proposals with a predicted near-term collision yield to
        # the shared CPU candidate pool; otherwise the newest screenshot wins.
        selected = max(enumerate(kept), key=lambda indexed: (
            float(indexed[1][1].get("capture_s", float("-inf"))),
            float(indexed[1][1].get("completed_s", 0.0)), indexed[0]),
            default=(None, None))[1]
        self._cached_proposals.clear()
        for row in kept:
            is_selected = row is selected
            superseded_reason = ("superseded_by_newer_source_screenshot"
                if selected is not None and float(row[1].get("capture_s", 0.0)) <
                    float(selected[1].get("capture_s", 0.0)) else
                "superseded_by_later_proposal_same_source_screenshot")
            outcomes.append({"candidate_source": "gamescaling",
                "proposal_id": row[1].get("proposal_id"),
                "request_id": row[1].get("request_id"),
                "reason": "selected_direct_fresh_proposal" if is_selected else
                    superseded_reason,
                "selected": is_selected, "grounded": True,
                "observation_id": getattr(observation, "observation_id", None),
                "proposal_source_capture_s": row[1].get("capture_s"),
                **({"score_error": row[3]["score_error"]}
                    if row[3].get("score_error") else {}),
                "gamescaling_candidate_score": row[4], "cpu_candidate_score": cpu_score,
                "predicted_collision_penalty": row[3].get("predicted_collision_penalty", 0.0),
                "predicted_minimum_clearance_px": row[3].get("predicted_minimum_clearance_px")})
        model_wins = selected is not None
        self._last_trace["gamescaling_arbitration_outcomes"] = outcomes
        for outcome in outcomes:
            self._emit("gamescaling.arbitration", outcome, observation)
        if model_wins:
            proposal, meta, action, score_row, _score = selected
            candidate_id = str((score_row or {}).get("candidate_id") or uuid.uuid4().hex)
            self._emit_navigation_arbitration(observation, action, candidate_id=candidate_id)
            trial_id = uuid.uuid4().hex
            context = self._context_key()
            discard = getattr(self.explorer, "discard_pending_outcome", None)
            if callable(discard):
                discard()
            register = getattr(self.explorer, "register_external_selection", None)
            if callable(register):
                register(candidate_id, trial_id, context,
                    float(getattr(features, "difference", 0.0) or 0.0))
            self._last_trace.update({"selected_execution_mode": "gamescaling",
                "gamescaling_selected_candidate_id": candidate_id})
            return self._proposal("gamescaling", [action], "direct_fresh_gamescaling_proposal",
                source=SimpleNamespace(candidate_id=candidate_id,
                    candidate_trial_id=trial_id, candidate_context_key=context,
                    request_id=meta.get("request_id"), proposal_id=meta.get("proposal_id")))
        if cpu_grounded and cpu_eligible:
            self._emit_navigation_arbitration(observation, cpu_action,
                candidate_id=getattr(cpu, "candidate_id", None))
            self._last_trace.update({"selected_execution_mode": "cpu",
                "cpu_candidate_id": getattr(cpu, "candidate_id", None)})
            return self._proposal("gamescaling-cpu-arbitration", cpu_actions,
                "continuous_cpu_ranked_candidate", source=cpu)
        fallback = self._exploration_fallback(observation, cpu)
        if fallback:
            self._emit_navigation_arbitration(observation, fallback[0],
                candidate_id=getattr(cpu, "candidate_id", None))
            self._last_trace.update({"selected_execution_mode": "cpu_exploration_fallback"})
            return self._proposal("gamescaling-cpu-exploration", fallback,
                "grounded_exploration_fallback", source=cpu)
        return self._proposal("gamescaling-cpu-idle", [{"action": "wait", "duration": 0.2}],
            "no_grounded_candidate", release_inputs=True)

    def _sync_client_metrics(self) -> None:
        source = self.client.metrics if isinstance(getattr(self.client, "metrics", None), Mapping) else {}
        for name in ("inference_attempts", "inference_failures", "inference_calls",
                     "http_requests", "tokens", "prompt_tokens", "completion_tokens",
                     "semantic_http_requests", "semantic_prompt_tokens",
                     "semantic_completion_tokens", "semantic_total_tokens"):
            self._metrics[name] = int(source.get(name, 0) or 0)
            self._metrics[f"gamescaling_{name}"] = self._metrics[name]
        for target, source_key in (("tokens", "semantic_total_tokens"),
                                   ("prompt_tokens", "semantic_prompt_tokens"),
                                   ("completion_tokens", "semantic_completion_tokens")):
            self._metrics[target] += int(source.get(source_key, 0) or 0)
        self._metrics["model_calls"] = (int(source.get("model_calls",
            source.get("http_requests", 0)) or 0) +
            int(source.get("semantic_http_requests", 0) or 0))

    def _exploration_fallback(self, observation, selected) -> list[dict[str, Any]]:
        """Reuse CPU exploration scoring and return the best currently grounded action."""
        candidates = list(getattr(self.explorer, "candidates", ()) or ())
        ranked = list(getattr(self.explorer, "last_selection_scores", ()) or ())
        action_id = getattr(self.explorer, "_action_id", None)
        grounded_rows = []
        for row in ranked:
            if not isinstance(row, Mapping):
                continue
            candidate = next((item for index, item in enumerate(candidates)
                if callable(action_id) and str(action_id(index, item)) ==
                    str(row.get("candidate_id", ""))), None)
            if (isinstance(candidate, dict) and self._native_action_grounded(candidate, observation) and
                    float(row.get("predicted_collision_penalty", 0.0) or 0.0) <
                        float(getattr(self.explorer, "collision_risk_threshold", .45))):
                grounded_rows.append((row, float(row.get("final_score", 0.0) or 0.0), candidate))
        eligible = [item for item in grounded_rows if self._candidate_is_eligible(item[0])]
        if not eligible and grounded_rows:
            minimum = min(float(item[0].get("rejection_penalty", 0.0) or 0.0)
                for item in grounded_rows)
            eligible = [item for item in grounded_rows if math.isclose(
                float(item[0].get("rejection_penalty", 0.0) or 0.0), minimum)]
        if eligible:
            return [dict(max(eligible, key=lambda item: item[1])[2])]
        actions = list(getattr(getattr(getattr(selected, "decision", None),
            "plan", None), "actions", ()) or ())
        score_row = next((row for row in ranked if isinstance(row, Mapping) and
            row.get("candidate_id") == getattr(selected, "candidate_id", None)), {})
        return [dict(actions[0])] if (actions and self._native_action_grounded(actions[0], observation)
            and float(score_row.get("predicted_collision_penalty", 0.0) or 0.0) <
                float(getattr(self.explorer, "collision_risk_threshold", .45))) else []

    async def decide_cpu_while_model_pending(self, observation):
        return await self.decide(observation, submit_gamescaling=False)

    def _context_key(self) -> str:
        builder = getattr(self.explorer, "_context_key", None)
        return str(builder(getattr(self.explorer, "_last_features", None))
            if callable(builder) else "context|active")

    def _native_action_grounded(self, action: Mapping[str, Any], observation) -> bool:
        if action.get("action") in {"gamescaling_chunk", "gamescaling_native"}:
            return self._gamescaling_action_grounded(action, observation)
        kind = str(action.get("action", "")).casefold()
        if kind in {"press_key", "set_keys", "press_keys"}:
            raw = action.get("key") if kind == "press_key" else action.get("keys", ())
            keys = {str(raw)} if isinstance(raw, str) else {str(key) for key in raw or ()}
            return bool(keys and (not self._allowed_keys or keys <= self._allowed_keys) and
                not keys.intersection(self._lifecycle_keys))
        public = getattr(observation, "public_info", {}) or {}
        controls = " ".join(str(public.get(key) or "") for key in
            ("controls", "control_notes", "game_rules")).casefold()
        if kind in {"click", "click_hold", "right_click", "drag"}:
            button = str(action.get("button") or ("right" if kind == "right_click" else "left")).casefold()
            button_terms = {"right": ("right click", "right-click", "right mouse"),
                "middle": ("middle click", "middle-click", "middle mouse"),
                "left": ("click", "left mouse", "left-click", "fire", "shoot", "attack", "drag")}
            if not self._allow_mouse or not any(term in controls for term in button_terms.get(button, ())):
                return False
            target = ({"x": action.get("x2"), "y": action.get("y2")}
                if kind == "drag" else action)
            return self._has_current_target(target, observation)
        if kind in {"mouse_move", "move"}:
            if not self._allow_mouse or not any(term in controls for term in
                    ("mouse", "aim", "cursor", "target")):
                return False
            point = action
            if not all(isinstance(action.get(key), (int, float)) for key in ("x", "y")):
                if not all(isinstance(action.get(key), (int, float)) for key in ("dx", "dy")):
                    return False
                held = getattr(observation, "held_state", {}) or {}
                pointer = held.get("pointer") if isinstance(held, Mapping) else None
                try:
                    point = {"x": float(pointer[0]) + float(action["dx"]),
                        "y": float(pointer[1]) + float(action["dy"])}
                except (TypeError, ValueError, IndexError):
                    return False
            return self._has_current_target(point, observation)
        if kind in {"scroll", "wheel"}:
            permitted = (float(action.get("dy", action.get("delta_y", 0)) or 0) and
                any(term in controls for term in ("scroll", "wheel")))
            targets = (getattr(observation, "visual_results", {}) or {}).get("targets", ())
            grounded = (self._has_current_target(action, observation)
                if all(isinstance(action.get(key), (int, float)) for key in ("x", "y")) else
                self._has_current_target({"x": (getattr(observation, "held_state", {}) or {}).get(
                    "pointer", [None, None])[0], "y": (getattr(observation, "held_state", {}) or {}).get(
                    "pointer", [None, None])[1]}, observation))
            return bool(permitted and grounded)
        return False

    def _gamescaling_action_grounded(self, action: Mapping[str, Any], observation) -> bool:
        steps = action.get("steps")
        if action.get("action") != "gamescaling_chunk" or not isinstance(steps, list) or len(steps) != 6:
            return False
        public = getattr(observation, "public_info", {}) or {}
        width, height = int(public.get("width") or 1280), int(public.get("height") or 720)
        controls = str(public.get("controls") or "").casefold()
        held = getattr(observation, "held_state", {}) or {}
        pointer = held.get("pointer") if isinstance(held, Mapping) else None
        try:
            previous = (float(pointer[0]), float(pointer[1]))
        except (TypeError, ValueError, IndexError):
            previous = (width / 2.0, height / 2.0)
        moved, endpoint, has_input = False, previous, False
        has_mouse_control = any(term in controls for term in ("mouse", "aim", "cursor", "target"))
        for step in steps:
            if not isinstance(step, Mapping):
                return False
            keys = {str(key) for key in step.get("keys", ()) or ()}
            if keys and ((self._allowed_keys and not keys <= self._allowed_keys) or
                    keys.intersection(self._lifecycle_keys)):
                return False
            buttons = {str(button).casefold() for button in step.get("buttons", ()) or ()}
            wheel = float(step.get("wheel", 0) or 0)
            if any(button not in {"left", "right", "middle"} for button in buttons):
                return False
            button_terms = {"left": ("click", "left mouse", "left-click", "fire", "shoot", "attack"),
                "right": ("right click", "right-click", "right mouse"),
                "middle": ("middle click", "middle-click", "middle mouse")}
            for button in buttons:
                if not self._allow_mouse or not any(term in controls for term in button_terms[button]):
                    return False
            if wheel and (not self._allow_mouse or not any(term in controls for term in ("scroll", "wheel"))):
                return False
            has_input |= bool(keys or buttons or wheel)
            if buttons:
                if not self._allow_mouse or any(button not in {"left", "right", "middle"} for button in buttons):
                    return False
                for button in buttons:
                    terms = (("left", ("click", "left mouse", "left-click", "fire", "shoot", "attack")),
                        ("right", ("right click", "right-click", "right mouse")),
                        ("middle", ("middle click", "middle-click", "middle mouse")))
                    valid = next((phrases for name, phrases in terms if name == button), ())
                    if not any(term in controls for term in valid):
                        return False
            if wheel and (not self._allow_mouse or not any(term in controls for term in ("scroll", "wheel"))):
                return False
            try:
                endpoint = (float(step["x"]), float(step["y"]))
            except (KeyError, TypeError, ValueError):
                return False
            if not (0 <= endpoint[0] < width and 0 <= endpoint[1] < height):
                return False
            moved |= math.hypot(endpoint[0] - previous[0], endpoint[1] - previous[1]) >= 1.0
            previous = endpoint
        if moved:
            if not self._allow_mouse or not has_mouse_control:
                return False
            if not self._has_current_target({"x": endpoint[0], "y": endpoint[1]}, observation):
                return False
        if any((step.get("buttons") or step.get("wheel")) for step in steps) and not self._has_current_target(
                {"x": endpoint[0], "y": endpoint[1]}, observation):
            return False
        return bool(has_input or moved)

    def _gamescaling_proposal_grounded(self, proposal, observation) -> bool:
        actions = list(getattr(getattr(getattr(proposal, "decision", None),
            "plan", None), "actions", ()) or ())
        return len(actions) == 1 and isinstance(actions[0], Mapping) and \
            self._gamescaling_action_grounded(actions[0], observation)

    @staticmethod
    def _has_current_target(action: Mapping[str, Any], observation) -> bool:
        targets = (getattr(observation, "visual_results", {}) or {}).get("targets", ())
        try:
            x, y = float(action["x"]), float(action["y"])
            if action.get("coordinate_space") == "normalized":
                public = getattr(observation, "public_info", {}) or {}
                x *= float(public.get("width") or 1280)
                y *= float(public.get("height") or 720)
        except (KeyError, TypeError, ValueError, OverflowError):
            return False
        for target in targets:
            if not isinstance(target, Mapping) or target.get("visible") is not True or \
                    target.get("observation_id") != getattr(observation, "observation_id", None):
                continue
            try:
                if math.hypot(x - float(target["x"]),
                        y - float(target["y"])) <= max(12.0,
                            float(target.get("radius", target.get("size", 24)) or 24)):
                    return True
            except (KeyError, TypeError, ValueError):
                continue
        return False

def make_gamescaling_policy(config: dict):
    from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
    from harnesses.lifecycle import VisualLifecycleManager
    client = GameScalingProposalClient(
        base_url=str(config.get("gamescaling_api_url") or config.get("model_endpoint") or
            os.environ.get("GAMESCALING_API_URL") or os.environ.get("MODEL_API_URL") or
            os.environ.get("MODEL_BASE_URL") or "http://127.0.0.1:8000/v1"),
        model=str(config.get("gamescaling_model") or "gamescaling"),
        api_key=config.get("gamescaling_api_key") or os.environ.get("GAMESCALING_API_KEY") or
            os.environ.get("MODEL_API_KEY"),
        max_tokens=int(config.get("gamescaling_max_tokens", 512)),
        timeout_s=float(config.get("gamescaling_timeout_s", 30.0)),
        history_len=int(config.get("gamescaling_history_len", 5)),
        reasoning=bool(config.get("gamescaling_reasoning", True)))
    return GameScalingCPUAdapter(client=client,
        explorer=AdaptiveExplorer(ExplorerConfig(seed=int(config.get("seed", 67)))),
        lifecycle=VisualLifecycleManager(enabled=True))


__all__ = ["gamescaling_action_to_gca", "encode_gamescaling_execution_action",
           "GameScalingProposalClient", "GameScalingCPUAdapter", "make_gamescaling_policy"]
