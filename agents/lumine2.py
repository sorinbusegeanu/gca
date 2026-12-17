"""Standalone Lumine 2 policy and official request/action protocol adapter."""

from __future__ import annotations

import base64
import cv2
import json
import math
import numpy as np
import re
import time
import asyncio
import threading
import uuid
from io import BytesIO
from pathlib import Path
from typing import Mapping
from types import SimpleNamespace
from urllib.parse import urlsplit

import requests

from agents.lumine2_prompt import build_lumine_prompt, compose_lumine_prompt


OBS_FPS = 5
ACTION_FPS = 30
NUM_CHUNK = ACTION_FPS // OBS_FPS
_START, _SEP, _END = "<|action_start|>", "<|action_sep|>", "<|action_end|>"
_INTEGER = re.compile(r"[+-]?[0-9]+\Z")

_KEYS = {
    "LB": "LMB", "RB": "RMB", "MB": "MMB",
    "Zero": "0", "One": "1", "Two": "2", "Three": "3", "Four": "4",
    "Five": "5", "Six": "6", "Seven": "7", "Eight": "8", "Nine": "9",
    **{letter: letter.lower() for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"},
    **{f"F{i}": f"F{i}".lower() for i in range(1, 13)},
    "Caps": "capslock", "Esc": "esc", "Escape": "esc", "Alt": "alt",
    "Ctrl": "ctrl", "Shift": "shift", "LALT": "alt", "LCTRL": "ctrl",
    "LSHIFT": "shift", "RAlt": "altright",
    "RShift": "shiftright", "Space": "space", "Tab": "tab",
    "RCtrl": "ControlRight",
    "Backspace": "backspace", "Enter": "enter", "PrintScreen": "printscreen",
    "Insert": "insert", "Delete": "delete", "PageUp": "pageup",
    "PageDown": "pagedown", "End": "end", "Home": "home", "Left": "left",
    "Up": "up", "Right": "right", "Down": "down", ";": ";", "=": "=",
    ",": ",", "-": "-", ".": ".", "/": "/", "`": "`", "[": "[",
    "\\": "\\", "]": "]", "'": "'",
}
_KEY_NAMES = {key.casefold(): value for key, value in _KEYS.items()}
_KEY_NAMES.update({value.casefold(): value for value in _KEYS.values()})
_KEY_NAMES["ctrlright"] = "ControlRight"


def _split_evenly(total: int, count: int) -> list[int]:
    base, remainder = divmod(abs(total), count)
    sign = 1 if total >= 0 else -1
    return [sign * (base + (index < remainder)) for index in range(count)]


def _canonical_key(name: str) -> str:
    try:
        return _KEY_NAMES[str(name).casefold()]
    except KeyError as exc:
        raise ValueError(f"Unsupported Lumine key: {name!r}") from exc


def _strip_qwen_thinking(text: str) -> str:
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    if "<think>" in text:
        text = text.rsplit("<think>", 1)[0]
    return text.replace("</think>", "")


def prepare_lumine_image(image_bytes: bytes, *, source_size: tuple[int, int] | None = None,
                         max_width: int = 1280, max_height: int = 720
                         ) -> tuple[str, tuple[int, int], bool, float]:
    """Base64 a JPEG unchanged when it fits; decode and resize only when needed."""
    started = time.perf_counter()
    if source_size is None:
        from PIL import Image
        with Image.open(BytesIO(image_bytes)) as source:
            source_size = source.size
            is_jpeg = source.format == "JPEG"
    else:
        is_jpeg = image_bytes.startswith(b"\xff\xd8")
    width, height = source_size
    if width <= 0 or height <= 0:
        raise ValueError("Screenshot dimensions must be positive")
    if is_jpeg and width <= max_width and height <= max_height:
        return (base64.b64encode(image_bytes).decode("ascii"), source_size, True,
                time.perf_counter() - started)

    frame = cv2.imdecode(np.frombuffer(image_bytes, dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    if frame is None:
        raise ValueError("Cannot decode screenshot image")
    if frame.dtype != np.uint8:
        frame = np.asarray(np.clip(frame, 0, 255), dtype=np.uint8)
    height, width = frame.shape[:2]
    scale = min(1.0, max_width / max(width, 1), max_height / max(height, 1))
    if scale < 1.0:
        target = (max(32, int(round(width * scale))), max(32, int(round(height * scale))))
        frame = cv2.resize(frame, target, interpolation=cv2.INTER_LINEAR)
    if frame.ndim == 2:
        frame = cv2.cvtColor(frame, cv2.COLOR_GRAY2BGR)
    elif frame.shape[2] == 4:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
    ok, jpeg = cv2.imencode(".jpg", frame)
    if not ok:
        raise RuntimeError("Failed to JPEG-encode Lumine screenshot")
    output_size = (int(frame.shape[1]), int(frame.shape[0]))
    return (base64.b64encode(jpeg).decode("ascii"), output_size, False,
            time.perf_counter() - started)


def encode_lumine_image(image_bytes: bytes) -> str:
    """Compatibility wrapper for callers that only need Lumine's base64 image."""
    return prepare_lumine_image(image_bytes)[0]


def parse_lumine_output(raw: str) -> tuple[str, list[tuple[tuple[int, int, int], list[str]]]]:
    """Parse the official Lumine action block into six 33 ms slices."""
    if not isinstance(raw, str) or raw.count(_START) != 1 or raw.count(_END) != 1:
        raise ValueError("Lumine output must contain exactly one action block")
    thought, _, remainder = raw.partition(_START)
    body, marker, trailing = remainder.partition(_END)
    if not marker or trailing.strip():
        raise ValueError("Lumine action block has trailing or missing content")
    parts = body.split(_SEP)
    if not 2 <= len(parts) <= NUM_CHUNK + 1:
        raise ValueError(f"Lumine action block must contain 1 to {NUM_CHUNK} slices")
    mouse = parts[0].split()
    if len(mouse) != 3 or any(_INTEGER.fullmatch(item) is None for item in mouse):
        raise ValueError("Lumine mouse action must contain dx dy wheel integers")
    dx, dy, wheel = (int(item) for item in mouse)
    if abs(dx) > 10_000 or abs(dy) > 10_000 or abs(wheel) > 120:
        raise ValueError("Lumine mouse action exceeds protocol bounds")
    slice_count = len(parts) - 1
    dx_parts, dy_parts = _split_evenly(dx, NUM_CHUNK), _split_evenly(dy, NUM_CHUNK)
    wheel_parts = _split_evenly(wheel, slice_count) + [0] * (NUM_CHUNK - slice_count)
    actions = []
    for index, keyboard in enumerate(parts[1:]):
        actions.append(((dx_parts[index], dy_parts[index], wheel_parts[index]),
                        [_canonical_key(item) for item in keyboard.split()]))
    actions.extend((((dx_parts[index], dy_parts[index], wheel_parts[index]), [])
                    for index in range(slice_count, NUM_CHUNK)))
    thought = _strip_qwen_thinking(thought).replace("<|im_start|>", "")
    thought = re.sub(r"<\|thought_start\|>|<\|thought_end\|>", "", thought).strip()
    return thought, actions


def translate_lumine_actions(actions, *, pointer: tuple[int, int] | None,
                             width: int, height: int,
                             controls: str | None = None,
                             screenshot_size: tuple[int, int] | None = None) -> dict:
    """Convert six Lumine slices to a validated GGA-native chunk action."""
    if len(actions) != NUM_CHUNK:
        raise ValueError("Lumine actions must contain six slices")
    x, y = pointer if pointer is not None else (width // 2, height // 2)
    steps = []
    image_width, image_height = screenshot_size or (width, height)
    if image_width <= 0 or image_height <= 0 or width <= 0 or height <= 0:
        raise ValueError("Lumine screenshot and viewport dimensions must be positive")
    for (dx, dy, wheel), keys in actions:
        x = max(0, min(width - 1, x + round(int(dx) * width / image_width)))
        y = max(0, min(height - 1, y + round(int(dy) * height / image_height)))
        buttons = []
        translated = []
        for key in keys:
            if key == "LMB":
                buttons.append("left")
            elif key == "RMB":
                buttons.append("right")
            elif key == "MMB":
                buttons.append("middle")
            else:
                translated.append(key)
        steps.append({"keys": translated, "buttons": buttons, "x": x, "y": y,
                      "duration_ms": 33, "wheel": int(wheel)})
    return {"action": "lumine_chunk", "steps": steps, "release_at_end": False,
            "mouse_endpoint": (x, y)}


def encode_lumine_execution_action(actions, *, held_state=None, accepted=True,
                                   continued=False, viewport=None,
                                   screenshot_size=None) -> str:
    """Encode confirmed GGA input as Lumine's complete six-slice action block."""
    actions = [dict(item) for item in (actions or ()) if isinstance(item, dict)]
    held_state = held_state if isinstance(held_state, dict) else {}
    width, height = viewport or (1280, 720)
    image_width, image_height = screenshot_size or (width, height)
    if min(width, height, image_width, image_height) <= 0:
        raise ValueError("Execution-history image dimensions must be positive")
    slices = [[[], [], 0, 0] for _ in range(NUM_CHUNK)]
    pointer = held_state.get("pointer")
    px, py = tuple(pointer) if isinstance(pointer, (list, tuple)) and len(pointer) == 2 else (width // 2, height // 2)
    total_dx = total_dy = total_wheel = 0

    def key_name(value):
        raw = str(value)
        folded = raw.casefold()
        arrow_aliases = {"arrowleft": "Left", "arrowright": "Right",
                         "arrowup": "Up", "arrowdown": "Down"}
        if folded in arrow_aliases:
            return arrow_aliases[folded]
        return next((key for key in _KEYS if key.casefold() == folded), raw)

    def apply_state(keys, buttons, start, count):
        for offset in range(max(0, start), min(NUM_CHUNK, start + count)):
            slices[offset][0] = [key_name(key) for key in keys]
            slices[offset][1] = [({"left": "LB", "right": "RB", "middle": "MB"}.get(
                str(button).casefold(), str(button))) for button in buttons]

    if continued:
        apply_state(held_state.get("keys", ()), held_state.get("buttons", ()), 0, NUM_CHUNK)
    elif accepted:
        cursor_x, cursor_y = int(px or 0), int(py or 0)
        cursor_index = 0
        for action in actions:
            kind = str(action.get("action") or "")
            if kind == "wait" and not action.get("release_inputs", False):
                apply_state(held_state.get("keys", ()), held_state.get("buttons", ()),
                            cursor_index, NUM_CHUNK - cursor_index)
                cursor_index = NUM_CHUNK
                continue
            if kind == "lumine_chunk":
                steps = list(action.get("steps", ()))
                start_pointer = (px, py)
                for index, step in enumerate(steps[:NUM_CHUNK]):
                    apply_state(step.get("keys", ()), step.get("buttons", ()), index, 1)
                    slices[index][3] = int(step.get("wheel", 0))
                endpoint = action.get("mouse_endpoint")
                if isinstance(endpoint, (list, tuple)) and len(endpoint) == 2:
                    total_dx += round((float(endpoint[0]) - float(start_pointer[0] or 0)) * image_width / width)
                    total_dy += round((float(endpoint[1]) - float(start_pointer[1] or 0)) * image_height / height)
                continue
            if kind in {"press_key", "key_down"}:
                keys = [action.get("key")] if action.get("key") else []
            else:
                raw_keys = action.get("keys", ())
                keys = [raw_keys] if isinstance(raw_keys, str) else list(raw_keys or ())
            raw_buttons = action.get("buttons", ())
            buttons = [raw_buttons] if isinstance(raw_buttons, str) else list(raw_buttons or ())
            if kind in {"click", "click_hold", "drag", "right_click"}:
                buttons = [action.get("button") or ("right" if kind == "right_click" else "left")]
            duration = action.get("duration_ms")
            if duration is None:
                duration = round(float(action.get("duration", action.get("duration_s", .2))) * 1000)
            count = (1 if kind in {"click", "right_click"} else
                     max(1, min(NUM_CHUNK, math.ceil(max(0, float(duration)) / 33))) if keys or buttons else 0)
            apply_state(keys, buttons, cursor_index, count)
            cursor_index += count
            if kind in {"mouse_move", "move"}:
                target_x = action.get("x")
                target_y = action.get("y")
                if target_x is not None and target_y is not None:
                    if action.get("coordinate_space") == "normalized":
                        tx, ty = int(float(target_x) * width), int(float(target_y) * height)
                    else:
                        tx, ty = int(target_x), int(target_y)
                    total_dx += round((tx - cursor_x) * image_width / width)
                    total_dy += round((ty - cursor_y) * image_height / height)
                    cursor_x, cursor_y = tx, ty
            if kind == "scroll":
                total_wheel += round(-float(action.get("dy", action.get("delta_y", 0))))
    if not continued and not accepted:
        apply_state(held_state.get("keys", ()), held_state.get("buttons", ()), 0, NUM_CHUNK)

    dx_slices = _split_evenly(max(-10_000, min(10_000, total_dx)), NUM_CHUNK)
    dy_slices = _split_evenly(max(-10_000, min(10_000, total_dy)), NUM_CHUNK)
    wheel_slices = _split_evenly(max(-120, min(120, total_wheel)), NUM_CHUNK)
    chunks = []
    for index, (keys, buttons, _, wheel) in enumerate(slices):
        slices[index][2] = wheel_slices[index] if total_wheel else wheel
        chunks.append(" ".join([*keys, *buttons]))
    mouse = f"{sum(dx_slices)} {sum(dy_slices)} {sum(s[2] for s in slices)}"
    return "<|action_start|>" + mouse + "<|action_sep|>" + "<|action_sep|>".join(chunks) + "<|action_end|>"


class Lumine2Client:
    """Small GCA-owned client implementing Lumine 2's official API contract."""

    def __init__(self, api_url: str, model: str = "Lumine2", *, api_key: str | None = None,
                 max_tokens: int = 512, timeout: float = 60.0,
                 reset_wait_timeout: float = 60.0):
        self.api_url = self._normalize(api_url)
        self.model = model
        self.api_key = api_key
        self.max_tokens = max_tokens
        self.timeout = timeout
        self.reset_wait_timeout = max(0.0, float(reset_wait_timeout))
        self.session = requests.Session()
        self.server_reasoning: bool | None = None
        self.reasoning_history_rounds: int | None = None
        self.last_request_metrics: dict[str, object] = {}
        self._request_lock = threading.Lock()

    @staticmethod
    def _normalize(value: str) -> str:
        value = str(value).rstrip("/")
        if value.endswith("/chat/completions"):
            return value
        if value.endswith("/v1"):
            return value + "/chat/completions"
        return value + "/v1/chat/completions"

    def _route(self, suffix: str) -> str:
        parts = urlsplit(self.api_url)
        mount = parts.path.removesuffix("/chat/completions").removesuffix("/v1")
        return parts._replace(path=mount + suffix).geturl()

    def _headers(self) -> dict[str, str]:
        result = {"Content-Type": "application/json", "X-Evaluation-Request-Id": uuid.uuid4().hex}
        if self.api_key:
            result["Authorization"] = f"Bearer {self.api_key}"
        return result

    def check_server_config(self) -> dict:
        response = self.session.get(self._route("/health"), headers=self._headers(), timeout=self.timeout)
        response.raise_for_status()
        health = response.json()
        if not isinstance(health, dict) or type(health.get("reasoning")) is not bool:
            raise RuntimeError("Lumine /health must expose boolean reasoning")
        required = ("force_thinking_steps", "action_window_frames", "max_len")
        if health["reasoning"]:
            required += ("reasoning_history_rounds",)
        missing = [key for key in required if key not in health]
        if missing:
            raise RuntimeError(f"Lumine /health is missing {', '.join(missing)}")
        self.server_reasoning = health["reasoning"]
        self.reasoning_history_rounds = health.get("reasoning_history_rounds")
        return health

    @property
    def mode(self) -> str:
        return "reasoning" if self.server_reasoning else "instant"

    def reset(self) -> None:
        self.last_request_metrics = {}
        deadline = time.monotonic() + self.reset_wait_timeout
        while True:
            response = self.session.post(self._route("/reset"), headers=self._headers(), timeout=10)
            if int(getattr(response, "status_code", 0) or 0) != 409:
                response.raise_for_status()
                break
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                detail = ""
                try:
                    detail = str(response.json().get("detail") or "")
                except (AttributeError, ValueError, TypeError):
                    pass
                raise RuntimeError(
                    "Lumine /reset remained busy for "
                    f"{self.reset_wait_timeout:.1f}s" + (f": {detail}" if detail else ""))
            time.sleep(min(0.1, remaining))
        self.last_request_metrics = {}

    def complete(self, messages: list[dict], *, observation_index: int | None = None,
                 execution_history: list[dict] | None = None,
                 timeout_s: float | None = None,
                 request_id: str | None = None) -> str:
        started = time.perf_counter()
        payload = {"model": self.model, "messages": messages, "max_tokens": self.max_tokens,
                   "stream": False}
        if execution_history:
            payload["execution_history"] = execution_history
        if observation_index is not None:
            payload["messages"] = [dict(message) for message in messages]
            payload["messages"][-1]["observation_index"] = observation_index
        if self.server_reasoning:
            payload["include_reasoning_context"] = True
        else:
            payload["action_only"] = True
        encoded_payload = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        history_indices = sorted({int(item["observation_index"]) for item in
            (execution_history or ()) if isinstance(item, dict) and
            type(item.get("observation_index")) is int and
            isinstance(item.get("executed_action"), str)})
        self.last_request_metrics = {
            "observation_index": observation_index,
            "request_execution_indices": history_indices,
            "request_observation_indices": ([observation_index]
                if type(observation_index) is int else []),
        }
        with self._request_lock:
            headers = self._headers()
            if request_id:
                headers["X-Evaluation-Request-Id"] = str(request_id)
            response = self.session.post(self.api_url, data=encoded_payload,
                                         headers=headers,
                                         timeout=(self.timeout if timeout_s is None else
                                             max(.001, float(timeout_s))))
        self.last_request_metrics = {
            "http_request_latency_s": time.perf_counter() - started,
            "status_code": getattr(response, "status_code", None),
            "observation_index": observation_index,
            "request_execution_indices": history_indices,
            "request_observation_indices": ([observation_index]
                if type(observation_index) is int else []),
        }
        if 200 <= int(getattr(response, "status_code", 0) or 0) < 300:
            # SASH reconciles execution_history before producing this response.
            # Its successful response is the receipt; failed HTTP requests must
            # never advance the caller's acknowledgement watermark.
            confirmed_observations = set(history_indices)
            if type(observation_index) is int:
                confirmed_observations.add(observation_index)
            self.last_request_metrics.update({
                "server_confirmed_execution_indices": history_indices,
                "server_confirmed_observation_indices": sorted(confirmed_observations),
            })
        else:
            try:
                error_body = response.json()
                if isinstance(error_body, dict) and isinstance(error_body.get("detail"), str):
                    self.last_request_metrics["server_error_detail"] = error_body["detail"][:500]
            except (ValueError, TypeError, AttributeError):
                pass
        response.raise_for_status()
        body = response.json()
        try:
            content = body["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ValueError("Lumine response lacks choices[0].message.content") from exc
        if isinstance(content, list):
            content = "".join(part.get("text", "") for part in content if isinstance(part, dict))
        if not isinstance(content, str) or not content.strip():
            raise ValueError("Lumine response contains an empty message")
        confirmed_observations = set(self.last_request_metrics.get(
            "server_confirmed_observation_indices", ()))
        if self.server_reasoning:
            context = body.get("reasoning_context")
            if not isinstance(context, dict) or not isinstance(context.get("history"), list):
                raise ValueError("Lumine reasoning response lacks reasoning_context.history")
            self.last_request_metrics["reasoning_context_rounds"] = len(context["history"])
            for round_messages in context["history"]:
                for message in round_messages if isinstance(round_messages, list) else ():
                    if (isinstance(message, dict) and message.get("role") == "user" and
                            type(message.get("observation_index")) is int):
                        confirmed_observations.add(message["observation_index"])
            self.last_request_metrics["server_confirmed_observation_indices"] = sorted(
                confirmed_observations)
        return content

    def close(self) -> None:
        self.session.close()


class Lumine2Policy:
    controller_id = "lumine2"

    def __init__(self, *, client: Lumine2Client, instruction: str | None = None):
        self.client = client
        self.instruction = instruction
        self.last_trace = {}
        self.metrics = {"model_calls": 0, "inference_attempts": 0,
                        "tokens": None, "inference_events": [],
                        "prompt_compositions": []}
        self._episode_prompt: str | None = None
        self._observation_index = 0
        self._server_seen_observation_indices: set[int] = set()
        self._server_confirmed_execution_indices: set[int] = set()
        self._deferred_checkpoint_corrections: set[int] = set()
        self._last_server_inference_observation_index: int | None = None

    async def activate(self, context) -> None:
        self.client.check_server_config()
        self.client.reset()
        self._episode_prompt = None
        self._observation_index = 0
        self._server_seen_observation_indices.clear()
        self._server_confirmed_execution_indices.clear()
        self._deferred_checkpoint_corrections.clear()
        self._last_server_inference_observation_index = None

    async def finish_episode(self) -> None:
        self.client.reset()
        self._episode_prompt = None
        self._server_seen_observation_indices.clear()
        self._server_confirmed_execution_indices.clear()
        self._deferred_checkpoint_corrections.clear()
        self._last_server_inference_observation_index = None

    async def close(self) -> None:
        self.client.close()

    def _build_episode_prompt(self, observation, public: dict) -> None:
        game_id = str(public.get("game_id") or "unknown-game")
        try:
            prompt, evidence = compose_lumine_prompt(
                game_id=game_id,
                public_info=public,
                instruction=self.instruction,
                reasoning=getattr(self.client, "server_reasoning", False) is True,
                history_rounds=getattr(self.client, "reasoning_history_rounds", None),
            )
            event = evidence
            self._episode_prompt = prompt
        except Exception as exc:
            event = {"game_id": game_id, "state": "failed",
                     "error_type": type(exc).__name__, "error": str(exc)[:500]}
            self._record_prompt_composition(event, observation)
            raise
        self._record_prompt_composition(event, observation)

    def _record_prompt_composition(self, event: dict, observation) -> None:
        self.metrics["prompt_compositions"].append(dict(event))
        writer = getattr(self, "trace_writer", None)
        if writer is not None:
            observation_id = getattr(observation, "observation_id", None)
            writer.emit("lumine.prompt_composition", dict(event),
                correlations={"observation_id": observation_id} if observation_id else {},
                critical=True)

    def _emit_inference_attempt(self, attempt: Mapping[str, Any], observation) -> None:
        """Emit terminal inference state even when async CPU owns the adapter call."""
        writer = getattr(self, "trace_writer", None)
        if writer is None:
            return
        observation_id = getattr(observation, "observation_id", None)
        writer.emit("lumine.inference_attempt", dict(attempt),
            correlations={"observation_id": observation_id} if observation_id else {},
            critical=True)

    def _record_server_history_receipt(self, current_index: int | None, *,
                                       fallback_execution_indices=(),
                                       successful_response=False) -> dict[str, list[int]]:
        metrics = getattr(self.client, "last_request_metrics", {}) or {}
        if "server_confirmed_execution_indices" in metrics:
            execution_indices = metrics.get("server_confirmed_execution_indices", ())
            observation_indices = metrics.get("server_confirmed_observation_indices", ())
        elif successful_response:
            # Simple client doubles and older compatible servers confirm the
            # request indices on a successful complete() return.
            execution_indices = fallback_execution_indices
            observation_indices = (current_index,) if current_index is not None else ()
        else:
            execution_indices, observation_indices = (), ()
        execution_indices = sorted({int(index) for index in execution_indices
                                    if type(index) is int})
        observation_indices = sorted({int(index) for index in observation_indices
                                      if type(index) is int})
        self._server_confirmed_execution_indices.update(execution_indices)
        self._server_seen_observation_indices.update(observation_indices)
        return {"lumine_server_confirmed_execution_indices": execution_indices,
                "lumine_server_confirmed_observation_indices": observation_indices,
                # Adapter polling is observation-cadenced while inference may
                # finish between polls. Keep an episode-cumulative receipt so
                # a later response cannot hide an earlier acknowledgement.
                "lumine_server_acknowledged_execution_indices": sorted(
                    self._server_confirmed_execution_indices)}

    async def decide(self, observation, *, request_timeout_s: float | None = None,
                     request_id: str | None = None):
        public = observation.public_info or {}
        if self._episode_prompt is None:
            self._build_episode_prompt(observation, public)
        started = time.perf_counter()
        attempt = {"observation_id": observation.observation_id, "state": "started",
                   "stage": "screenshot_preparation", "raw_output": None,
                   "elapsed_gameplay_s": getattr(observation, "t", None)}
        if request_id:
            attempt["request_id"] = str(request_id)
        supplied_index = getattr(observation, "observation_index", None)
        observation_index = (int(supplied_index) if isinstance(supplied_index, int)
                             else self._observation_index)
        self._observation_index = max(self._observation_index, observation_index + 1)
        attempt["observation_index"] = observation_index
        self.metrics["inference_attempts"] += 1
        self.metrics["inference_events"].append(attempt)
        try:
            image_bytes = getattr(observation, "image_bytes", None)
            if image_bytes is None:
                image_bytes = Path(observation.screenshot_path).read_bytes()
            public = observation.public_info or {}
            source_size = (int(public["width"]), int(public["height"])) \
                if public.get("width") and public.get("height") else None
            image, screenshot_size, original_reused, preparation_latency = prepare_lumine_image(
                image_bytes, source_size=source_size)
            attempt.update({"image_preparation_latency_s": preparation_latency,
                            "image_original_jpeg_reused": original_reused,
                            "image_width": screenshot_size[0], "image_height": screenshot_size[1],
                            "image_source": "observation.image" if getattr(
                                observation, "image_bytes", None) is not None else "screenshot_path"})
            attempt["stage"] = "http_inference"
            messages = [
            {"role": "system", "content": self._episode_prompt},
            {"role": "user", "content": [{"type": "image_url",
                "image_url": "data:image/jpeg;base64," + image}]},
            ]
            history = []
            for item in (getattr(observation, "execution_history", ()) or ()):
                if (not isinstance(item, dict) or
                        type(item.get("observation_index")) is not int or
                        item["observation_index"] >= observation_index or
                        item["observation_index"] in self._server_confirmed_execution_indices or
                        item["observation_index"] in self._deferred_checkpoint_corrections or
                        item["observation_index"] == self._last_server_inference_observation_index or
                        not isinstance(item.get("executed_action"), str)):
                    continue
                entry = dict(item)
                historical_image = entry.pop("image_bytes", None)
                if item["observation_index"] not in self._server_seen_observation_indices:
                    if historical_image is not None:
                        encoded, _, _, _ = prepare_lumine_image(historical_image)
                        entry["image"] = "data:image/jpeg;base64," + encoded
                else:
                    entry.pop("image", None)
                history.append(entry)
            attempt["execution_history_indices"] = [item["observation_index"] for item in history]
            self.metrics["model_calls"] += 1
            if request_timeout_s is None:
                raw = await asyncio.to_thread(self.client.complete, messages,
                    observation_index=observation_index, execution_history=history)
            else:
                raw = await asyncio.to_thread(self.client.complete, messages,
                    observation_index=observation_index, execution_history=history,
                    timeout_s=max(.001, float(request_timeout_s)), request_id=request_id)
            receipt = self._record_server_history_receipt(observation_index,
                fallback_execution_indices=attempt["execution_history_indices"],
                successful_response=True)
            receipt["lumine_server_episode_id"] = getattr(observation, "episode_id", None)
            if type(observation_index) is int:
                self._deferred_checkpoint_corrections = {
                    index for index in self._deferred_checkpoint_corrections
                    if index >= observation_index
                }
                self._last_server_inference_observation_index = observation_index
            attempt.update(receipt)
            attempt["raw_output"] = raw[:4000]
            attempt["stage"] = "response_parsing"
            thought, actions = parse_lumine_output(raw)
            attempt["stage"] = "action_translation"
            pointer = (observation.held_state or {}).get("pointer")
            pointer = tuple(pointer) if isinstance(pointer, (list, tuple)) and len(pointer) == 2 else None
            chunk = translate_lumine_actions(actions, pointer=pointer,
                width=int(public["width"]), height=int(public["height"]),
                controls=str(public.get("controls") or ""), screenshot_size=screenshot_size)
            attempt["state"] = ("completed_empty" if not any(
                dx or dy or wheel or keys for (dx, dy, wheel), keys in actions) else "completed")
            attempt["valid_empty_action"] = attempt["state"] == "completed_empty"
            request_metrics = dict(getattr(self.client, "last_request_metrics", {}) or {})
            http_latency = request_metrics.get("http_request_latency_s")
            total_latency = time.perf_counter() - started
            attempt.update({**request_metrics, "latency_s": total_latency,
                            "reasoning_emitted": bool(thought)})
            self._emit_inference_attempt(attempt, observation)
            self.last_trace = {"lumine_thought": thought,
                "lumine_observation_id": getattr(observation, "observation_id", None),
                "lumine_mode": self.client.mode,
                "lumine_raw_output": raw[:4000], "lumine_action": chunk,
                "lumine_http_latency_s": http_latency, "lumine_total_latency_s": total_latency,
                "lumine_valid_empty_action": attempt["valid_empty_action"],
                "lumine_image_preparation_latency_s": preparation_latency,
                "lumine_image_original_jpeg_reused": original_reused, **receipt}
            decision = SimpleNamespace(plan=SimpleNamespace(actions=[chunk]), note=thought,
                inference_latency_s=total_latency, provider_metadata={
                    "lumine_mode": self.client.mode, "lumine_http_latency_s": http_latency,
                    "lumine_total_latency_s": total_latency, "lumine_raw_output": raw[:4000],
                    "lumine_valid_empty_action": attempt["valid_empty_action"],
                    "lumine_image_preparation_latency_s": preparation_latency,
                    "lumine_image_original_jpeg_reused": original_reused})
            return SimpleNamespace(decision=decision, controller_id=self.controller_id)
        except Exception as exc:
            state = ("timeout" if isinstance(exc, requests.Timeout) else
                     "connection_failed" if isinstance(exc, requests.ConnectionError) else
                     "parsing_failed" if attempt.get("stage") == "response_parsing" or isinstance(exc, ValueError) else
                     "translation_failed" if attempt.get("stage") == "action_translation" else
                     "failed")
            attempt.update(state=state,
                           error_type=type(exc).__name__, error=str(exc)[:1000],
                           latency_s=time.perf_counter() - started)
            attempt.update(dict(getattr(self.client, "last_request_metrics", {}) or {}))
            self._emit_inference_attempt(attempt, observation)
            error_detail = str(attempt.get("server_error_detail") or "")
            latest_index = self._last_server_inference_observation_index
            if ("Action correction checkpoint has expired" in error_detail and
                    type(latest_index) is int and
                    latest_index in attempt.get("execution_history_indices", ())):
                # Let the next indexed observation advance server state. Then
                # this still-pending action is older than the server's latest
                # observation and can be reconciled as a screenshot/action pair.
                self._deferred_checkpoint_corrections.add(latest_index)
            receipt = self._record_server_history_receipt(None)
            receipt["lumine_server_episode_id"] = getattr(observation, "episode_id", None)
            attempt.update(receipt)
            self.last_trace = {"lumine_mode": self.client.mode, "lumine_total_latency_s": attempt["latency_s"]}
            self.last_trace.update(receipt)
            raise

    async def decide_with_deadline(self, observation, *, timeout_s: float,
                                   request_id: str | None = None):
        """Run one native Lumine request with its source proposal deadline."""
        return await self.decide(observation, request_timeout_s=timeout_s,
            request_id=request_id)


def make_lumine2_policy(config: dict) -> Lumine2Policy:
    endpoint = config.get("lumine2_api_url") or config.get("model_endpoint")
    import os
    endpoint = endpoint or os.environ.get("MODEL_API_URL") or os.environ.get("MODEL_BASE_URL") or "http://localhost:8000"
    configured_instruction = (config.get("lumine2_instruction") or
                              os.environ.get("LUMINE2_INSTRUCTION"))
    return Lumine2Policy(client=Lumine2Client(
        endpoint,
        str(config.get("lumine2_model") or os.environ.get("MODEL_NAME") or "Lumine2"),
        api_key=config.get("lumine2_api_key") or os.environ.get("MODEL_API_KEY"),
        max_tokens=int(config.get("lumine2_max_tokens") or os.environ.get("MODEL_MAX_TOKENS", "512")),
        timeout=float(config.get("lumine2_timeout_s") or os.environ.get("MODEL_TIMEOUT", "60")),
    ), instruction=str(configured_instruction) if configured_instruction else None)


__all__ = ["Lumine2Client", "Lumine2Policy", "build_lumine_prompt", "make_lumine2_policy",
           "encode_lumine_image", "parse_lumine_output", "translate_lumine_actions"]
