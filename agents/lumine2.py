"""Standalone Lumine 2 policy and official request/action protocol adapter."""

from __future__ import annotations

import base64
import json
import re
import time
import uuid
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlsplit

import requests

from agents.lumine2_prompt import build_official_prompt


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
    "PageDown": "pagedown", "End": "end", "Home": "home", "Left": "ArrowLeft",
    "Up": "ArrowUp", "Right": "ArrowRight", "Down": "ArrowDown", ";": ";", "=": "=",
    ",": ",", "-": "-", ".": ".", "/": "/", "`": "`", "[": "[",
    "\\": "\\", "]": "]", "'": "'",
}
_KEY_NAMES = {key.casefold(): value for key, value in _KEYS.items()}
_KEY_NAMES.update({value.casefold(): value for value in _KEYS.values()})
_ARROW_WASD_ALIASES = {
    "w": "ArrowUp", "a": "ArrowLeft", "s": "ArrowDown", "d": "ArrowRight",
}


def _split_evenly(total: int, count: int) -> list[int]:
    base, remainder = divmod(abs(total), count)
    sign = 1 if total >= 0 else -1
    return [sign * (base + (index < remainder)) for index in range(count)]


def _canonical_key(name: str) -> str:
    try:
        return _KEY_NAMES[str(name).casefold()]
    except KeyError as exc:
        raise ValueError(f"Unsupported Lumine key: {name!r}") from exc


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
    thought = re.sub(r"<\|thought_start\|>|<\|thought_end\|>", "", thought).strip()
    return thought, actions


def build_lumine_prompt(*, title: str, description: str, controls: str,
                        instruction: str, reasoning: bool,
                        history_rounds: int | None = None) -> str:
    return build_official_prompt(
        title=title, description=description, controls=controls,
        instruction=instruction, reasoning=reasoning,
        history_rounds=history_rounds,
    )


def translate_lumine_actions(actions, *, pointer: tuple[int, int] | None,
                             width: int, height: int,
                             controls: str | None = None) -> dict:
    """Convert six Lumine slices to a validated GGA-native chunk action."""
    if len(actions) != NUM_CHUNK:
        raise ValueError("Lumine actions must contain six slices")
    x, y = pointer if pointer is not None else (width // 2, height // 2)
    steps = []
    for (dx, dy, wheel), keys in actions:
        if wheel:
            raise ValueError("GGA sequence cannot represent Lumine wheel input")
        x = max(0, min(width - 1, x + int(dx)))
        y = max(0, min(height - 1, y + int(dy)))
        buttons = []
        translated = []
        arrow_controls = bool(controls and re.search(r"\barrow\s+keys?\b", controls, re.IGNORECASE))
        for key in keys:
            if key == "LMB":
                buttons.append("left")
            elif key == "RMB":
                buttons.append("right")
            elif key == "MMB":
                buttons.append("middle")
            else:
                translated.append(_ARROW_WASD_ALIASES.get(key.casefold(), key)
                                  if arrow_controls else key)
        steps.append({"keys": translated, "buttons": buttons, "x": x, "y": y,
                      "duration_ms": 33})
    return {"action": "lumine_chunk", "steps": steps, "release_at_end": False,
            "mouse_endpoint": (x, y)}


class Lumine2Client:
    """Small GCA-owned client implementing Lumine 2's official API contract."""

    def __init__(self, api_url: str, model: str = "Lumine2", *, api_key: str | None = None,
                 max_tokens: int = 512, timeout: float = 60.0):
        self.api_url = self._normalize(api_url)
        self.model = model
        self.api_key = api_key
        self.max_tokens = max_tokens
        self.timeout = timeout
        self.session = requests.Session()
        self.server_reasoning: bool | None = None
        self.reasoning_history_rounds: int | None = None
        self.last_request_metrics: dict[str, object] = {}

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
        response = self.session.post(self._route("/reset"), headers=self._headers(), timeout=10)
        response.raise_for_status()

    def complete(self, messages: list[dict], *, observation_index: int | None = None) -> str:
        started = time.perf_counter()
        payload = {"model": self.model, "messages": messages, "max_tokens": self.max_tokens,
                   "stream": False}
        if self.server_reasoning:
            payload["include_reasoning_context"] = True
            if observation_index is not None:
                payload["messages"] = [dict(message) for message in messages]
                payload["messages"][-1]["observation_index"] = observation_index
        else:
            payload["action_only"] = True
        encoded_payload = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        response = self.session.post(self.api_url, data=encoded_payload,
                                     headers=self._headers(), timeout=self.timeout)
        self.last_request_metrics = {
            "http_request_latency_s": time.perf_counter() - started,
            "status_code": getattr(response, "status_code", None),
        }
        response.raise_for_status()
        body = response.json()
        try:
            return str(body["choices"][0]["message"]["content"])
        except (KeyError, IndexError, TypeError) as exc:
            raise ValueError("Lumine response lacks choices[0].message.content") from exc

    def close(self) -> None:
        self.session.close()


class Lumine2Policy:
    controller_id = "lumine2"

    def __init__(self, *, client: Lumine2Client, instruction: str =
                 "Start the game immediately, then maximize progress and score."):
        self.client = client
        self.instruction = instruction
        self.last_trace = {}
        self.metrics = {"model_calls": 0, "tokens": None, "inference_events": []}
        self._empty_action_retry_used = False
        self._startup_prompt_attempts = 0

    async def activate(self, context) -> None:
        self.client.check_server_config()
        self.client.reset()
        self._empty_action_retry_used = False
        self._startup_prompt_attempts = 0

    async def finish_episode(self) -> None:
        self.client.reset()
        self._empty_action_retry_used = False
        self._startup_prompt_attempts = 0

    async def close(self) -> None:
        self.client.close()

    async def decide(self, observation):
        public = observation.public_info or {}
        instruction = self.instruction
        if self._startup_prompt_attempts < 3:
            instruction = (
                "Start the game immediately using the documented start control, then "
                + self.instruction
            )
        self._startup_prompt_attempts += 1
        prompt = build_lumine_prompt(
            title=str(public.get("title") or public.get("game_id") or "Current game"),
            description=str(public.get("description") or ""),
            controls=str(public.get("controls") or ""),
            instruction=instruction,
            reasoning=getattr(self.client, "server_reasoning", False) is True,
            history_rounds=getattr(self.client, "reasoning_history_rounds", None),
        )
        image = base64.b64encode(Path(observation.screenshot_path).read_bytes()).decode("ascii")
        started = __import__("time").perf_counter()
        messages = [
            {"role": "system", "content": prompt},
            {"role": "user", "content": [{"type": "image_url",
                "image_url": "data:image/jpeg;base64," + image}]},
        ]
        observation_index = getattr(observation, "frame_number", None)
        raw = self.client.complete(messages, observation_index=observation_index)
        model_calls = 1
        thought, actions = parse_lumine_output(raw)
        if (not self._empty_action_retry_used and
                all(not keys and mouse == (0, 0, 0) for mouse, keys in actions)):
            self._empty_action_retry_used = True
            retry_messages = [dict(message) for message in messages]
            retry_messages[0]["content"] = (
                prompt + "\n\n**Recovery instruction**\n"
                "Your previous action was empty. Re-evaluate the current screenshot and "
                "choose one valid documented keyboard or mouse control now. Do not return "
                "six empty key chunks unless waiting is explicitly required by the game."
            )
            raw = self.client.complete(retry_messages, observation_index=observation_index)
            model_calls += 1
            thought, actions = parse_lumine_output(raw)
        if any(keys or mouse != (0, 0, 0) for mouse, keys in actions):
            self._startup_prompt_attempts = 3
        pointer = (observation.held_state or {}).get("pointer")
        pointer = tuple(pointer) if isinstance(pointer, (list, tuple)) and len(pointer) == 2 else None
        chunk = translate_lumine_actions(actions, pointer=pointer,
                                         width=int(public["width"]), height=int(public["height"]),
                                         controls=str(public.get("controls") or ""))
        self.metrics["model_calls"] += model_calls
        request_metrics = dict(getattr(self.client, "last_request_metrics", {}) or {})
        http_latency = request_metrics.get("http_request_latency_s")
        total_latency = time.perf_counter() - started
        self.metrics["inference_events"].append({"observation_id": observation.observation_id,
            "state": "completed", "latency_s": total_latency,
            "http_request_latency_s": http_latency,
            "reasoning_emitted": bool(thought)})
        self.last_trace = {"lumine_thought": thought, "lumine_mode": self.client.mode,
                           "lumine_raw_output": raw, "lumine_action": chunk,
                           "lumine_http_latency_s": http_latency,
                           "lumine_total_latency_s": total_latency}
        decision = SimpleNamespace(plan=SimpleNamespace(actions=[chunk]), note=thought,
                                   inference_latency_s=total_latency,
                                   provider_metadata={
                                       "lumine_mode": self.client.mode,
                                       "lumine_http_latency_s": http_latency,
                                       "lumine_total_latency_s": total_latency,
                                   })
        return SimpleNamespace(decision=decision, controller_id=self.controller_id)


def make_lumine2_policy(config: dict) -> Lumine2Policy:
    endpoint = config.get("lumine2_api_url") or config.get("model_endpoint")
    import os
    endpoint = endpoint or os.environ.get("MODEL_API_URL") or os.environ.get("MODEL_BASE_URL") or "http://localhost:8000"
    return Lumine2Policy(client=Lumine2Client(
        endpoint,
        str(config.get("lumine2_model") or os.environ.get("MODEL_NAME") or "Lumine2"),
        api_key=config.get("lumine2_api_key") or os.environ.get("MODEL_API_KEY"),
        max_tokens=int(config.get("lumine2_max_tokens") or os.environ.get("MODEL_MAX_TOKENS", "512")),
        timeout=float(config.get("lumine2_timeout_s") or os.environ.get("MODEL_TIMEOUT", "60")),
    ), instruction=str(config.get("lumine2_instruction") or
                       "Start the game immediately, then maximize progress and score."))


__all__ = ["Lumine2Client", "Lumine2Policy", "build_lumine_prompt", "make_lumine2_policy",
           "parse_lumine_output", "translate_lumine_actions"]
