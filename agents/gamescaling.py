"""GameScaling's six-slice model adapter and continuous CPU proposal policy."""

from __future__ import annotations

import asyncio
import base64
import io
import math
import os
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


def _user_turn(image_url: str) -> dict[str, Any]:
    return {"role": "user", "content": [
        {"type": "text", "text": USER_TURN_TEXT},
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


class GameScalingProposalClient:
    """OpenAI-compatible vLLM client that only learns from GCA execution history."""

    controller_id = "gamescaling"

    def __init__(self, *, base_url: str = "http://127.0.0.1:8000/v1",
                 model: str = "gamescaling", api_key: str | None = None,
                 max_tokens: int = 512, timeout_s: float = 30.0,
                 history_len: int = 5, reasoning: bool = True):
        if max_tokens <= 0 or timeout_s <= 0 or history_len < 0:
            raise ValueError("GameScaling token, timeout and history settings are invalid")
        self.url = _normalize_endpoint(base_url)
        self.model = str(model)
        self.api_key = api_key
        self.max_tokens = int(max_tokens)
        self.timeout_s = float(timeout_s)
        self.history_len = int(history_len)
        self.reasoning = bool(reasoning)
        self.session = requests.Session()
        self.system_prompt = ""
        self.metrics: dict[str, Any] = {}
        self.last_trace: dict[str, Any] = {}
        self.trace_writer = None
        self._request_generation = 0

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

    async def activate(self, context) -> None:
        game = getattr(context, "game", None)
        name = str(getattr(game, "game_name", None) or getattr(game, "game_id", None) or
                   getattr(game, "title", None) or "the game")
        player = getattr(game, "player", None)
        game_context = getattr(player, "context", None)
        controls = str(getattr(game_context, "control_notes", "") or "")
        description = str(getattr(game, "description", "") or "")
        rule_text = "\n".join(part for part in (description, f"Controls: {controls}" if controls else "")
                              if part)
        control_spec = getattr(player, "controls", None)
        allowed = sorted(str(key) for key in getattr(control_spec, "allowed_keys", ()) or ())
        bindings = [(PLAYWRIGHT_TO_TOKEN.get(key, key), "Available gameplay control")
                    for key in allowed]
        self.system_prompt = build_system_prompt(name, rules=translate_controls(rule_text),
            key_bindings=bindings or None,
            mouse_aim=bool(getattr(getattr(player, "controls", None), "allow_clicks", True)))

    async def finish_episode(self) -> None:
        # Context is constructed from each observation's physically confirmed history.
        return None

    async def close(self) -> None:
        self.session.close()

    def _observation_image(self, observation) -> bytes:
        image = getattr(observation, "image_bytes", None)
        if image is not None:
            return bytes(image)
        path = getattr(observation, "screenshot_path", None)
        if path:
            from pathlib import Path
            return Path(path).read_bytes()
        raise ValueError("GameScaling requires the current screenshot")

    def _request_messages(self, observation) -> list[dict[str, Any]]:
        current_image = _image_url(self._observation_image(observation))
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
        for item in history:
            messages.append(_user_turn(_image_url(bytes(item["image_bytes"]))))
            messages.append({"role": "assistant", "content": item["executed_action"]})
        messages.append(_user_turn(current_image))
        return messages

    async def decide(self, observation):
        return await asyncio.to_thread(self._infer, observation)

    async def decide_with_deadline(self, observation, *, timeout_s: float):
        """Bound network work to the life of its gameplay proposal."""
        return await asyncio.to_thread(self._infer, observation,
            min(self.timeout_s, max(0.01, float(timeout_s))))

    def _infer(self, observation, request_timeout_s: float | None = None):
        started = time.perf_counter()
        request_generation = self._request_generation
        messages = self._request_messages(observation)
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
        pending_trace = {"gamescaling_model": self.model,
            "gamescaling_history_observation_indices": [item.get("observation_index")
                for item in sent_history],
            "gamescaling_observation_id": getattr(observation, "observation_id", None),
            "gamescaling_inference_state": "pending"}
        if request_generation == self._request_generation:
            self.last_trace = pending_trace
            self._emit_attempt("pending", observation,
                history_observation_indices=pending_trace["gamescaling_history_observation_indices"])
        self.metrics["inference_attempts"] = int(self.metrics.get("inference_attempts", 0)) + 1
        try:
            response = self.session.post(self.url, json=body,
                                         timeout=request_timeout_s or self.timeout_s,
                                         headers=self._headers())
            response.raise_for_status()
            payload = response.json()
        except Exception as exc:
            self.metrics["inference_failures"] = int(self.metrics.get("inference_failures", 0)) + 1
            if request_generation == self._request_generation:
                self.last_trace = {**pending_trace, "gamescaling_inference_state": "failed",
                    "gamescaling_error": f"{type(exc).__name__}: {exc}"[:300]}
                self._emit_attempt("failed", observation,
                    error=f"{type(exc).__name__}: {exc}"[:300])
            raise
        choice = (payload.get("choices") or [{}])[0]
        message = choice.get("message") or {}
        text = message.get("content") or ""
        finish = choice.get("finish_reason")
        finalized = _finalize_reply(text, finish, self.reasoning)
        parsed = parse_action(finalized)
        native = gamescaling_action_to_gca(parsed, observation) if parsed.parsed else None
        elapsed = time.perf_counter() - started
        usage = payload.get("usage") or {}
        decision = Decision(plan=ActionPlan(actions=[native] if native else []),
            thinking=split_reasoning(finalized)[0], note="GameScaling proposal",
            model_output=finalized, finish_reason=finish,
            usage={key: value for key, value in usage.items()
                   if isinstance(value, (str, int, float))},
            provider_metadata={"gamescaling_parsed": parsed.parsed,
                "gamescaling_executable": native is not None,
                "gamescaling_dropped_tokens": list(parsed.dropped),
                "gamescaling_empty_or_unsupported": native is None},
            inference_latency_s=elapsed)
        self.metrics["inference_calls"] = int(self.metrics.get("inference_calls", 0)) + 1
        if request_generation == self._request_generation:
            self.last_trace = {**pending_trace, "gamescaling_inference_state": "completed",
            "gamescaling_action_parsed": parsed.parsed,
            "gamescaling_action_executable": native is not None,
            "gamescaling_http_latency_s": elapsed,
            "gamescaling_completion_tokens": usage.get("completion_tokens")}
            self._emit_attempt("completed" if native else "completed_empty", observation,
                action_parsed=parsed.parsed, action_executable=native is not None,
                completion_tokens=usage.get("completion_tokens"),
                history_observation_indices=pending_trace[
                    "gamescaling_history_observation_indices"], http_latency_s=elapsed)
        return type("GameScalingProposal", (), {"controller_id": "gamescaling",
            "decision": decision, "observation_id": getattr(observation, "observation_id", None),
            "episode_id": getattr(observation, "episode_id", None)})()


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

    def __init__(self, *, client: GameScalingProposalClient, explorer, lifecycle):
        self.client, self.explorer, self.lifecycle = client, explorer, lifecycle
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

    def _invalidate_proposals(self) -> None:
        """Detach pending work and invalidate proposals from an old context."""
        self._request_generation += 1
        invalidate = getattr(self.client, "invalidate_pending", None)
        if callable(invalidate):
            invalidate()
        if self._task is not None and not self._task.done():
            self._task.cancel()
        self._task = None
        self._task_meta = None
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
        await self.client.activate(context)
        if hasattr(self.client, "last_trace"):
            self.client.last_trace = {}
        await self.explorer.activate(context)
        self.lifecycle.reset()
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
        self.lifecycle.reset()

    async def close(self) -> None:
        self._invalidate_proposals()
        await self.client.close()
        close = getattr(self.explorer, "close", None)
        if callable(close):
            await close()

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

    @staticmethod
    def _proposal(controller: str, actions: list[dict[str, Any]], note: str,
                  *, source=None, release_inputs=False):
        return SimpleNamespace(controller_id=controller,
            decision=Decision(plan=ActionPlan(actions=actions), note=note),
            release_inputs=release_inputs,
            candidate_id=getattr(source, "candidate_id", None),
            candidate_trial_id=getattr(source, "candidate_trial_id", None),
            candidate_context_key=getattr(source, "candidate_context_key", None))

    async def _submit_if_due(self, observation, now: float) -> None:
        oid = getattr(observation, "observation_id", None)
        if (self._task is not None or oid is None or oid == self._last_submitted_observation_id):
            return
        capture = getattr(observation, "captured_at_monotonic_s", None)
        if not isinstance(capture, (int, float)):
            capture = now
        # Request validity is bounded by both this gameplay observation's
        # age and the current episode's remaining time when available.
        max_age = self._proposal_max_age(observation)
        deadline = (float(capture) + max_age if isinstance(capture, (int, float))
            else now + max_age)
        remaining = self._remaining_gameplay_s(observation)
        if remaining is not None:
            deadline = min(deadline, now + max(0.0, remaining))
        if deadline <= now:
            self._last_submitted_observation_id = oid
            return
        self._last_submitted_observation_id = oid
        self._task_meta = {"observation_id": oid,
            "episode_id": getattr(observation, "episode_id", None),
            "scene_id": getattr(observation, "scene_id", None),
            "capture_s": capture, "deadline_s": deadline,
            "generation": self._request_generation,
            "source_context_key": self._context_key()}
        decide_with_deadline = getattr(self.client, "decide_with_deadline", None)
        if callable(decide_with_deadline):
            self._task = asyncio.create_task(decide_with_deadline(observation,
                timeout_s=deadline - now))
        else:
            self._task = asyncio.create_task(self.client.decide(observation))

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
        await self.explorer.decide(observation, select_action=False)
        features = getattr(getattr(self.explorer, "assessor", None), "last_features", None)
        lifecycle = self.lifecycle.observe(observation, features=features,
            public_instructions=self._public_instructions,
            allowed_keys=self._allowed_keys, lifecycle_keys=self._lifecycle_keys,
            allow_mouse=self._allow_mouse)
        if lifecycle.state != "active" or getattr(lifecycle, "transition", None):
            self._invalidate_proposals()
        self._last_trace = {"gamescaling_lifecycle_state": lifecycle.state,
            "execution_lifecycle_owner": self._owner,
            "gamescaling_arbitration_outcomes": []}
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
        if submit_gamescaling:
            await self._submit_if_due(observation, time.monotonic())
        if self._task is not None and self._task.done():
            task, meta = self._task, dict(self._task_meta or {})
            self._task = self._task_meta = None
            try:
                proposal = task.result()
                actions = list(getattr(getattr(getattr(proposal, "decision", None),
                    "plan", None), "actions", ()) or ())
                if (actions and meta.get("generation") == self._request_generation and
                        time.monotonic() <= float(meta.get("deadline_s", 0.0))):
                    meta.update({"proposal_id": uuid.uuid4().hex,
                        "completed_s": time.monotonic()})
                    self._cached_proposals.append((proposal, meta))
                    self._cached_proposals = self._cached_proposals[-8:]
                    self.metrics["gamescaling_proposals"] += 1
                else:
                    self._emit("gamescaling.arbitration", {"reason": "empty_action",
                        "proposal_observation_id": meta.get("observation_id")}, observation)
            except Exception as exc:
                self._emit("gamescaling.arbitration", {"reason": "inference_failed",
                    "error": f"{type(exc).__name__}: {exc}"[:300]}, observation)
        self._sync_client_metrics()
        # Keep inference cadence independent of the winner.
        if submit_gamescaling:
            await self._submit_if_due(observation, time.monotonic())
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
                    "reason": "expired" if not fresh else "grounding_failure", "selected": False})
                continue
            candidate = dict(actions[0])
            scorer = getattr(self.explorer, "score_external_candidate", None)
            try:
                score_row = scorer(candidate, self._context_key()) if callable(scorer) else {}
            except Exception as exc:
                score_row = {"score_error": f"{type(exc).__name__}: {exc}"[:240]}
            score_row = score_row if isinstance(score_row, Mapping) else {}
            try:
                score = float(score_row.get("final_score", 0.0) or 0.0)
                if not math.isfinite(score):
                    score = 0.0
            except (TypeError, ValueError, OverflowError):
                score = 0.0
            kept.append((model_proposal, meta, candidate, score_row, score))
        # A hard-valid model proposal is executable at this boundary regardless
        # of learned ranking or the CPU score. If several are still fresh, use
        # the one grounded in the newest source screenshot.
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
                "reason": "selected_direct_fresh_proposal" if is_selected else
                    superseded_reason,
                "selected": is_selected,
                "proposal_source_capture_s": row[1].get("capture_s"),
                **({"score_error": row[3]["score_error"]}
                    if row[3].get("score_error") else {}),
                "gamescaling_candidate_score": row[4], "cpu_candidate_score": cpu_score})
        model_wins = selected is not None
        self._last_trace["gamescaling_arbitration_outcomes"] = outcomes
        for outcome in outcomes:
            self._emit("gamescaling.arbitration", outcome, observation)
        if model_wins:
            proposal, meta, action, score_row, _score = selected
            candidate_id = str((score_row or {}).get("candidate_id") or uuid.uuid4().hex)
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
                    candidate_trial_id=trial_id, candidate_context_key=context))
        if cpu_grounded and cpu_eligible:
            self._last_trace.update({"selected_execution_mode": "cpu",
                "cpu_candidate_id": getattr(cpu, "candidate_id", None)})
            return self._proposal("gamescaling-cpu-arbitration", cpu_actions,
                "continuous_cpu_ranked_candidate", source=cpu)
        fallback = self._exploration_fallback(observation, cpu)
        if fallback:
            self._last_trace.update({"selected_execution_mode": "cpu_exploration_fallback"})
            return self._proposal("gamescaling-cpu-exploration", fallback,
                "grounded_exploration_fallback", source=cpu)
        return self._proposal("gamescaling-cpu-idle", [{"action": "wait", "duration": 0.2}],
            "no_grounded_candidate", release_inputs=True)

    def _sync_client_metrics(self) -> None:
        source = self.client.metrics if isinstance(getattr(self.client, "metrics", None), Mapping) else {}
        for name in ("inference_attempts", "inference_failures", "inference_calls"):
            self._metrics[name] = int(source.get(name, 0) or 0)
            self._metrics[f"gamescaling_{name}"] = self._metrics[name]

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
            if isinstance(candidate, dict) and self._native_action_grounded(candidate, observation):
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
        return [dict(actions[0])] if actions and self._native_action_grounded(actions[0], observation) else []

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
