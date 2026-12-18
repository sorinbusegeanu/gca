"""Qwen JSON inference adapter used exclusively by GCA Starter."""

from __future__ import annotations

import asyncio
import base64
import io
import json
import time
import uuid
from collections.abc import Mapping
from typing import Any

import requests
from PIL import Image

from harnesses.actions import ActionPlan, KEY_ALIASES, normalize_key
from harnesses.base import Decision


SYSTEM_PROMPT = """You are playing {game_name}.

Objective: maximize the game score.

Game rules:
{game_rules}

Available controls:
{controls}

Examine the current screenshot and previous actions.

- Start or restart gameplay using the visible buttons or instructions when necessary.
- Follow on-screen instructions and contextual hints.
- Choose actions that advance the game objective.
- Use visual feedback to determine whether previous actions succeeded.
- Change direction or interaction when previous actions are ineffective.
- Target visible objects and buttons using relative mouse movements.

Return only JSON:
{{"keys": [], "mouse_dx": 0, "mouse_dy": 0, "mouse_buttons": [], "scroll": 0}}

Mouse movements are relative to the current cursor position. Positive mouse_dx moves right; negative moves left. Positive mouse_dy moves down; negative moves up. Zero preserves the current position. Move the cursor toward the intended target using the current screenshot and visual feedback from previous actions.

The action will be executed for 200 milliseconds."""

ACTION_SCHEMA: dict[str, Any] = {
    "type": "object", "properties": {
        "keys": {"type": "array", "items": {"type": "string"}},
        "mouse_dx": {"type": "integer", "minimum": -10000, "maximum": 10000},
        "mouse_dy": {"type": "integer", "minimum": -10000, "maximum": 10000},
        "mouse_buttons": {"type": "array", "items": {"type": "string",
            "enum": ["left", "right", "middle"]}},
        "scroll": {"type": "integer", "minimum": -10000, "maximum": 10000},
    }, "required": ["keys", "mouse_dx", "mouse_dy", "mouse_buttons", "scroll"],
    "additionalProperties": False,
}


def game_rules_from_context(context: Any) -> str:
    """Return the authoritative public rules carried by the game definition."""
    game = getattr(context, "game", None)
    return str(getattr(game, "game_rules", None) or getattr(game, "description", "") or "")


def supported_control_keys(controls: Any) -> set[str]:
    """Return canonical gameplay and lifecycle keys from the game control profile."""
    result = set()
    configured = list(getattr(controls, "allowed_keys", ()) or ())
    configured.extend(getattr(controls, "lifecycle_keys", ()) or ())
    for key in configured:
        normalized = normalize_key(key)
        if normalized:
            result.add(normalized)
    return result


def _schema_key_spellings(allowed_keys: set[str]) -> list[str]:
    spellings = set(allowed_keys)
    # Accept common model spellings while keeping validation and execution on the
    # shared canonical key vocabulary.
    spellings.update(alias for alias, canonical in KEY_ALIASES.items()
                     if canonical in allowed_keys)
    for spelling, canonical in (("Left", "ArrowLeft"), ("Right", "ArrowRight"),
            ("Up", "ArrowUp"), ("Down", "ArrowDown")):
        if canonical in allowed_keys:
            spellings.add(spelling)
    spellings.update(key.upper() for key in allowed_keys if len(key) == 1)
    if "Space" in allowed_keys:
        spellings.add("Spacebar")
    if "Enter" in allowed_keys:
        spellings.add("Return")
    if "Escape" in allowed_keys:
        spellings.add("Esc")
    return sorted(spellings)


def action_schema_for_controls(allowed_keys: set[str], *, allow_mouse: bool) -> dict[str, Any]:
    """Build a strict response schema grounded in the active game's controls."""
    schema = {**ACTION_SCHEMA, "properties": {**ACTION_SCHEMA["properties"],
        "keys": {"type": "array", "items": {"type": "string",
            **({"enum": _schema_key_spellings(allowed_keys)} if allowed_keys else {})}}}}
    if not allow_mouse:
        schema["properties"].update({
            "mouse_dx": {"type": "integer", "enum": [0]},
            "mouse_dy": {"type": "integer", "enum": [0]},
            "mouse_buttons": {"type": "array", "maxItems": 0},
            "scroll": {"type": "integer", "enum": [0]},
        })
    return schema


def normalize_endpoint(value: str) -> str:
    url = str(value).rstrip("/")
    if url.endswith("/chat/completions"):
        return url
    return url + "/chat/completions" if url.endswith("/v1") else url + "/v1/chat/completions"


def image_url(image_bytes: bytes) -> str:
    with Image.open(io.BytesIO(image_bytes)) as source:
        image = source.convert("RGB")
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def validate_qwen_action(action: Any, allowed_keys: set[str], *, allow_mouse: bool) -> bool:
    if not isinstance(action, Mapping) or set(action) != set(ACTION_SCHEMA["required"]):
        return False
    keys, buttons = action.get("keys"), action.get("mouse_buttons")
    if (not isinstance(keys, list) or any(not isinstance(k, str) for k in keys) or
            len(keys) != len(set(keys)) or
            (allowed_keys and not {_canonical_key(key, allowed_keys) for key in keys} <= allowed_keys)):
        return False
    if (not isinstance(buttons, list) or len(buttons) != len(set(buttons)) or
            any(b not in {"left", "right", "middle"} for b in buttons)):
        return False
    if not allow_mouse and (buttons or action.get("mouse_dx") or
            action.get("mouse_dy") or action.get("scroll")):
        return False
    for name in ("mouse_dx", "mouse_dy"):
        value = action.get(name)
        if not isinstance(value, int) or isinstance(value, bool) or abs(value) > 10000:
            return False
    value = action.get("scroll")
    if not isinstance(value, int) or isinstance(value, bool) or abs(value) > 10000:
        return False
    if action["scroll"] and (keys or buttons or action["mouse_dx"] or action["mouse_dy"]):
        return False
    return True


def _canonical_key(key: str, allowed_keys: set[str]) -> str:
    candidate = normalize_key(key) or key
    if candidate in allowed_keys or not allowed_keys:
        return candidate
    return candidate


def _viewport_position(value: int, screenshot_extent: int, viewport_extent: int) -> int:
    screenshot_pixel = float(value) * max(0, screenshot_extent - 1) / 1000.0
    if screenshot_extent <= 1:
        return 0
    return max(0, min(viewport_extent - 1, int(round(
        screenshot_pixel * max(0, viewport_extent - 1) / (screenshot_extent - 1)))))


def image_size(image_bytes: bytes) -> tuple[int, int]:
    with Image.open(io.BytesIO(image_bytes)) as image:
        return image.size


def action_to_gca(action: Mapping[str, Any], public_info: Mapping[str, Any], *,
                   pointer: tuple[float, float] | None, allowed_keys: set[str],
                   allow_mouse: bool = True,
                   screenshot_size: tuple[int, int] | None = None) -> dict[str, Any] | None:
    if not validate_qwen_action(action, allowed_keys, allow_mouse=allow_mouse):
        return None
    keys = [_canonical_key(key, allowed_keys) for key in action["keys"]]
    buttons = list(action["mouse_buttons"])
    dx, dy, scroll = action["mouse_dx"], action["mouse_dy"], action["scroll"]
    if not keys and not buttons and dx == 0 and dy == 0 and scroll == 0:
        return None
    width, height = int(public_info.get("width") or 1280), int(public_info.get("height") or 720)
    try:
        px, py = ((float(pointer[0]), float(pointer[1])) if pointer is not None
                  else (width / 2, height / 2))
    except (TypeError, ValueError, IndexError):
        px, py = width / 2, height / 2
    x = max(0, min(width - 1, int(round(px + dx))))
    y = max(0, min(height - 1, int(round(py + dy))))
    has_mouse_input = bool(dx or dy or buttons)
    coordinates = ({"x": x, "y": y} if allow_mouse and has_mouse_input else {})
    steps = []
    if buttons and (dx or dy) and coordinates:
        steps.append({"keys": [], "buttons": [], **coordinates,
            "duration_ms": 0, "wheel": 0})
    steps.extend({"keys": keys.copy(), "buttons": buttons.copy(), **coordinates,
                  "duration_ms": 33, "wheel": scroll if index == 0 else 0}
                 for index in range(6))
    return {"action": "gamescaling_chunk", "steps": steps,
        **({"mouse_endpoint": (coordinates["x"], coordinates["y"])} if coordinates else {}),
        "release_at_end": False, "gamescaling_native": True,
        "qwen_action": dict(action)}


def encode_confirmed_action(action: Mapping[str, Any] | None, held_state: Mapping[str, Any],
                            allowed_keys: set[str], allow_mouse: bool,
                            viewport: tuple[int, int] = (1280, 720)) -> str:
    """Encode confirmed physical inputs as the Qwen action JSON used in history."""
    keys = list(held_state.get("keys", ()) or ())
    raw_buttons = {str(button).casefold() for button in (held_state.get("buttons", ()) or ())}
    buttons = [button for button in ("left", "right", "middle") if button in raw_buttons]
    dx = dy = 0
    scroll = 0
    pointer = held_state.get("pointer")
    try:
        pointer_x, pointer_y = ((float(pointer[0]), float(pointer[1]))
            if pointer is not None else (viewport[0] / 2, viewport[1] / 2))
    except (TypeError, ValueError, IndexError):
        pointer_x, pointer_y = viewport[0] / 2, viewport[1] / 2
    if action:
        if isinstance(action.get("qwen_action"), Mapping):
            return json.dumps(dict(action["qwen_action"]), separators=(",", ":"))
        kind = action.get("action")
        steps = action.get("steps", ())
        if kind == "gamescaling_chunk" and steps:
            step = steps[-1]
            keys = list(step.get("keys", ()) or keys)
            buttons = list(step.get("buttons", ()) or buttons)
            if "x" in step and "y" in step:
                dx, dy = int(round(step["x"] - pointer_x)), int(round(step["y"] - pointer_y))
            scroll = int(sum(int(part.get("wheel", 0)) for part in steps))
        elif kind in {"press_key", "press_keys", "key_chunk", "set_keys"}:
            keys = [action["key"]] if kind == "press_key" else list(action.get("keys", ()) or ())
        elif kind in {"click", "click_hold", "drag"}:
            buttons = [str(action.get("button") or "left")]
            ax, ay = action.get("x2", action.get("x")), action.get("y2", action.get("y"))
            if ax is not None and ay is not None:
                if ax is not None and ay is not None:
                    dx, dy = int(round(ax - pointer_x)), int(round(ay - pointer_y))
        elif kind == "scroll":
            scroll = int(action.get("delta_y", 0))
        elif kind == "mouse_move":
            ax, ay = action.get("x"), action.get("y")
            if ax is not None and ay is not None:
                if ax is not None and ay is not None:
                    dx, dy = int(round(ax - pointer_x)), int(round(ay - pointer_y))
    keys = [str(key) for key in keys if not allowed_keys or str(key) in allowed_keys]
    buttons = [str(button).casefold() for button in buttons if str(button).casefold() in
        {"left", "right", "middle"}] if allow_mouse else []
    encoded = {"keys": keys, "mouse_dx": dx, "mouse_dy": dy,
        "mouse_buttons": buttons, "scroll": scroll}
    return json.dumps(encoded, separators=(",", ":"))


def _normalized_pointer(x: int | float, y: int | float,
                        viewport: tuple[int, int]) -> tuple[int, int]:
    width, height = viewport
    nx = int(round(max(0, min(width - 1, float(x))) * 1000 / max(1, width - 1)))
    ny = int(round(max(0, min(height - 1, float(y))) * 1000 / max(1, height - 1)))
    return nx, ny


class QwenProposalClient:
    controller_id = "qwen"

    def __init__(self, *, base_url: str = "http://127.0.0.1:8000/v1",
                 model: str = "Qwen/Qwen3.5-0.8B", api_key: str | None = None,
                 max_tokens: int = 128, timeout_s: float = 30.0, history_len: int = 5):
        self.url, self.model, self.api_key = normalize_endpoint(base_url), str(model), api_key
        self.max_tokens, self.timeout_s, self.history_len = int(max_tokens), float(timeout_s), int(history_len)
        self.session = requests.Session()
        self.metrics: dict[str, Any] = {}
        self.last_trace: dict[str, Any] = {}
        self.trace_writer = self.debug_writer = None
        self._request_generation = 0
        self.system_prompt = SYSTEM_PROMPT.format(game_name="the game", game_rules="", controls="")
        self.allowed_keys: set[str] = set()
        self.allow_mouse = True

    def invalidate_pending(self):
        self._request_generation += 1

    def _headers(self):
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    async def activate(self, context):
        game = getattr(context, "game", None)
        player = getattr(game, "player", None)
        game_context = getattr(player, "context", None)
        controls = getattr(player, "controls", None)
        self.allowed_keys = supported_control_keys(controls)
        self.allow_mouse = bool(getattr(controls, "allow_clicks", True))
        name = str(getattr(game, "game_name", None) or getattr(game, "game_id", None) or "the game")
        rules = game_rules_from_context(context)
        control_text = str(getattr(game_context, "control_notes", "") or "")
        self.system_prompt = SYSTEM_PROMPT.format(game_name=name, game_rules=rules, controls=control_text)

    async def close(self):
        self.session.close()

    def _request_messages(self, observation, *, reasoning_memory: str | None = None):
        messages = [{"role": "system", "content": self.system_prompt}]
        history = [row for row in (getattr(observation, "execution_history", ()) or ())
            if isinstance(row, Mapping) and isinstance(row.get("executed_action"), str) and
            row.get("confirmed", True) is True and isinstance(row.get("image_bytes"), (bytes, bytearray))]
        for row in history[-self.history_len:] if self.history_len else []:
            messages.append({"role": "user", "content": [{"type": "text", "text": "current game screen"},
                {"type": "image_url", "image_url": {"url": image_url(bytes(row["image_bytes"]))}}]})
            messages.append({"role": "assistant", "content": row["executed_action"]})
        image = getattr(observation, "image_bytes", None)
        if image is None and getattr(observation, "screenshot_path", None):
            from pathlib import Path
            image = Path(observation.screenshot_path).read_bytes()
        text = "current game screen"
        if reasoning_memory:
            text = f"{reasoning_memory}\n\n{text}"
        messages.append({"role": "user", "content": [{"type": "text", "text": text},
            {"type": "image_url", "image_url": {"url": image_url(bytes(image))}}]})
        return messages

    def _infer(self, observation, *, reasoning_memory: str | None = None, request_id: str | None = None):
        request_id = request_id or uuid.uuid4().hex
        started = time.monotonic()
        generation = self._request_generation
        schema = action_schema_for_controls(self.allowed_keys, allow_mouse=self.allow_mouse)
        body = {"model": self.model, "messages": self._request_messages(observation,
                reasoning_memory=reasoning_memory), "temperature": 0, "max_tokens": self.max_tokens,
            "chat_template_kwargs": {"enable_thinking": False},
            "response_format": {"type": "json_schema", "json_schema": {
                "name": "gcastarter_action", "strict": True, "schema": schema}}}
        observation_id = getattr(observation, "observation_id", None)
        history_indices = [item.get("observation_index") for item in
            (getattr(observation, "execution_history", ()) or ()) if isinstance(item, Mapping) and
            item.get("confirmed", True) is True and isinstance(item.get("executed_action"), str)]
        self.metrics["model_calls"] = int(self.metrics.get("model_calls", 0)) + 1
        if self.trace_writer is not None:
            self.trace_writer.emit("model.request.created", {"request_id": request_id,
                "observation_id": observation_id, "request_type": "gcastarter_qwen",
                "model_id": self.model, "state": "submitted", "request_started_monotonic_s": started},
                correlations={"request_id": request_id,
                    **({"observation_id": observation_id} if observation_id else {})}, critical=True)
        payload = None
        try:
            response = self.session.post(self.url, json=body, timeout=self.timeout_s, headers=self._headers())
            response.raise_for_status()
            payload = response.json()
            choice = payload["choices"][0]
            text = choice["message"]["content"]
            decoded = json.loads(text)
            public = getattr(observation, "public_info", {}) or {}
            held = getattr(observation, "held_state", {}) or {}
            pointer = held.get("pointer") if isinstance(held, Mapping) else None
            valid = validate_qwen_action(decoded, self.allowed_keys, allow_mouse=self.allow_mouse)
            image_bytes = getattr(observation, "image_bytes", None)
            if image_bytes is None and getattr(observation, "screenshot_path", None):
                from pathlib import Path
                image_bytes = Path(observation.screenshot_path).read_bytes()
            native = action_to_gca(decoded, public, pointer=pointer,
                allowed_keys=self.allowed_keys, allow_mouse=self.allow_mouse,
                screenshot_size=image_size(bytes(image_bytes))) if valid else None
            elapsed = max(0.0, time.monotonic() - started)
            self.metrics.setdefault("model_response_latency_s", []).append(elapsed)
            usage = payload.get("usage", {}) or {}
            self.metrics["tokens"] = int(self.metrics.get("tokens", 0)) + int(usage.get("total_tokens", 0) or 0)
            decision = Decision(plan=ActionPlan(actions=[native] if native else []), thinking="",
                note="Qwen JSON proposal", model_output=text,
                usage={key: value for key, value in usage.items() if isinstance(value, (int, float, str))},
                provider_metadata={"qwen_parsed": True, "qwen_valid": valid, "request_id": request_id},
                inference_latency_s=elapsed)
            if self.debug_writer is not None:
                self.debug_writer.submit(body, payload, metadata={"request_id": request_id,
                    "observation_id": observation_id, "elapsed_s": getattr(observation, "t", None),
                    "response_elapsed_s": float(getattr(observation, "t", 0.0)) + elapsed,
                    "request_type": "gameplay", "model": self.model,
                    "status": "valid" if native else "empty" if valid else "invalid",
                    "raw_text": text, "parsed": True, "validation": valid})
            if self.trace_writer is not None:
                self.trace_writer.emit("model.response", {"request_id": request_id,
                    "observation_id": observation_id, "request_type": "gcastarter_qwen",
                    "model_id": self.model, "state": "completed" if valid else "invalid",
                    "latency_s": elapsed, "usage": usage, "parsed": True,
                    "validation": valid, "proposal_disposition": "invalid" if not valid else "available"},
                    correlations={"request_id": request_id, **({"observation_id": observation_id} if observation_id else {})},
                    critical=True)
                self.trace_writer.emit("gcastarter.qwen.inference", {"request_id": request_id,
                    "state": "completed" if valid else "invalid", "action_count": int(native is not None),
                    "history_observation_indices": history_indices},
                    correlations={"request_id": request_id,
                        **({"observation_id": observation_id} if observation_id else {})}, critical=False)
            self.metrics["inference_calls"] = int(self.metrics.get("inference_calls", 0)) + 1
            return type("QwenProposal", (), {"controller_id": "qwen", "decision": decision,
                "request_id": request_id, "observation_id": observation_id,
                "episode_id": getattr(observation, "episode_id", None)})()
        except Exception:
            elapsed = max(0.0, time.monotonic() - started)
            self.metrics.setdefault("model_response_latency_s", []).append(elapsed)
            if self.debug_writer is not None:
                self.debug_writer.submit(body, payload, metadata={"request_id": request_id,
                    "observation_id": observation_id, "elapsed_s": getattr(observation, "t", None),
                    "response_elapsed_s": float(getattr(observation, "t", 0.0)) + elapsed,
                    "request_type": "gameplay", "model": self.model, "status": "failed"})
            if self.trace_writer is not None:
                self.trace_writer.emit("model.response", {"request_id": request_id,
                    "observation_id": observation_id, "request_type": "gcastarter_qwen",
                    "model_id": self.model, "state": "failed", "latency_s": elapsed,
                    "proposal_disposition": "invalid"}, correlations={"request_id": request_id,
                    **({"observation_id": observation_id} if observation_id else {})}, critical=True)
                self.trace_writer.emit("gcastarter.qwen.inference", {"request_id": request_id,
                    "state": "failed", "action_count": 0,
                    "history_observation_indices": history_indices},
                    correlations={"request_id": request_id,
                        **({"observation_id": observation_id} if observation_id else {})}, critical=False)
            raise

    async def decide(self, observation, *, reasoning_memory: str | None = None, request_id: str | None = None):
        return await asyncio.to_thread(self._infer, observation,
            reasoning_memory=reasoning_memory, request_id=request_id)


__all__ = ["ACTION_SCHEMA", "QwenProposalClient", "SYSTEM_PROMPT", "action_schema_for_controls", "action_to_gca",
           "encode_confirmed_action", "image_url", "normalize_endpoint", "validate_qwen_action"]
