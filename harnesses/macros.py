"""Deterministic action-language compiler and bounded macro execution."""

from __future__ import annotations

import asyncio
import math
import re
import shlex
from typing import Any, Awaitable, Callable, Protocol

from .actions import CompiledActionProgram, PLAYWRIGHT_KEYS, TAP_DURATION_S, normalize_key


MAX_MACRO_HORIZON_S = 5.0
MAX_PROGRAM_CHARS = 4096
MAX_PROGRAM_COMMANDS = 64
MAX_TAP_COUNT = 100
_DURATION = re.compile(r"^[0-9]+$")


class ActionProgramError(ValueError):
    """Raised for malformed, incompatible, or over-budget action programs."""


class _ActionAuthority(Protocol):
    async def execute_actions(self, actions: list[dict[str, Any]]) -> None: ...
    async def release_all_inputs(self) -> None: ...


class MacroExecutor:
    """Execute a compiled program sequentially through the shared input authority."""

    def __init__(self, authority: _ActionAuthority, *, max_horizon_s: float = MAX_MACRO_HORIZON_S):
        if not 0 < max_horizon_s <= MAX_MACRO_HORIZON_S:
            raise ValueError("macro executor horizon must be in (0, 5]")
        self.authority = authority
        self.max_horizon_s = max_horizon_s
        self._task: asyncio.Task | None = None
        self.active = False

    async def run(
        self,
        program: CompiledActionProgram,
        execute_step: Callable[[dict[str, Any]], Awaitable[None]] | None = None,
    ) -> None:
        if self.active:
            raise RuntimeError("macro executor already has an active program")
        self.active = True
        self._task = asyncio.current_task()
        try:
            async with asyncio.timeout(self.max_horizon_s):
                for action in program.actions:
                    if execute_step is None:
                        await self.authority.execute_actions([action])
                    else:
                        await execute_step(action)
        finally:
            try:
                await self.authority.release_all_inputs()
            finally:
                self.active = False
                self._task = None

    async def interrupt(self) -> None:
        task = self._task
        if task is not None and task is not asyncio.current_task() and not task.done():
            task.cancel()
            try:
                await task
            except (asyncio.CancelledError, Exception):
                pass
        await self.authority.release_all_inputs()


def _parse_duration(token: str, command: str) -> int:
    if not _DURATION.fullmatch(token):
        raise ActionProgramError(f"{command}: duration must be an integer number of milliseconds")
    value = int(token)
    if value <= 0 or value > int(MAX_MACRO_HORIZON_S * 1000):
        raise ActionProgramError(f"{command}: duration must be in 1..5000 ms")
    return value


def _coordinates(tokens: list[str], command: str, width: int, height: int) -> tuple[float, float]:
    try:
        x, y = float(tokens[0]), float(tokens[1])
    except (ValueError, IndexError) as exc:
        raise ActionProgramError(f"{command}: expected numeric x and y coordinates") from exc
    if not math.isfinite(x) or not math.isfinite(y) or not (0 <= x < width and 0 <= y < height):
        raise ActionProgramError(f"{command}: coordinates must be within {width}x{height} screen bounds")
    return x, y


def _keys(token: str, *, allowed_keys: set[str] | None, max_keys: int) -> list[str]:
    parts = [item for item in re.split(r"[+,]", token) if item]
    if not parts or len(parts) > max_keys:
        raise ActionProgramError(f"hold: expected 1..{max_keys} simultaneous keys")
    result: list[str] = []
    for part in parts:
        key = normalize_key(part)
        if key not in PLAYWRIGHT_KEYS:
            raise ActionProgramError(f"unsupported keyboard key: {part}")
        if allowed_keys and key not in allowed_keys:
            raise ActionProgramError(f"key is not listed in the game's controls: {part}")
        if key not in result:
            result.append(key)
    return result


def compile_action_program(
    source: str,
    *,
    allowed_keys: set[str] | None = None,
    allow_mouse: bool = True,
    width: int = 1280,
    height: int = 720,
    max_keys: int = 8,
    max_horizon_s: float = MAX_MACRO_HORIZON_S,
    scene_dependent: bool | None = None,
    strategic_max_age_s: float = 30.0,
    coordinate_max_age_s: float = 1.0,
    repeat_interval_ms: int = 0,
) -> CompiledActionProgram:
    """Compile `tap`/`hold`/mouse/wait commands to canonical executor actions."""
    if not isinstance(source, str) or not source.strip():
        raise ActionProgramError("action program must be a non-empty string")
    if len(source) > MAX_PROGRAM_CHARS:
        raise ActionProgramError(f"action program exceeds {MAX_PROGRAM_CHARS} characters")
    if not 0 < max_horizon_s <= MAX_MACRO_HORIZON_S:
        raise ActionProgramError("macro horizon must be in (0, 5] seconds")
    if width <= 0 or height <= 0 or max_keys <= 0:
        raise ActionProgramError("viewport dimensions and max_keys must be positive")

    allowed = {normalize_key(key) for key in allowed_keys or set()}
    actions: list[dict[str, Any]] = []
    duration_s = 0.0
    coordinate_sensitive = False
    command_count = 0
    for segment in source.split(";"):
        segment = segment.strip()
        if not segment:
            raise ActionProgramError("empty commands are not allowed")
        try:
            parts = shlex.split(segment)
        except ValueError as exc:
            raise ActionProgramError(f"invalid command quoting: {exc}") from exc
        command_count += 1
        if command_count > MAX_PROGRAM_COMMANDS:
            raise ActionProgramError(f"action program exceeds {MAX_PROGRAM_COMMANDS} commands")
        command, args = parts[0].lower(), parts[1:]
        if command == "tap":
            if len(args) not in (1, 2, 3):
                raise ActionProgramError("tap syntax: tap KEY [COUNT [INTERVAL_MS]]")
            key = normalize_key(args[0])
            if key not in PLAYWRIGHT_KEYS:
                raise ActionProgramError(f"tap: unsupported keyboard key: {args[0]}")
            if allowed and key not in allowed:
                raise ActionProgramError(f"tap: key is not listed in the game's controls: {args[0]}")
            count = 1
            if len(args) == 2:
                if not _DURATION.fullmatch(args[1]):
                    raise ActionProgramError("tap count must be a positive integer")
                count = int(args[1])
            interval = repeat_interval_ms
            if len(args) == 3:
                if not _DURATION.fullmatch(args[2]):
                    raise ActionProgramError("tap interval must be a positive integer in milliseconds")
                interval = int(args[2])
            if interval and interval < int(TAP_DURATION_S * 1000):
                raise ActionProgramError("tap interval cannot be shorter than the key-down duration")
            if not 1 <= count <= MAX_TAP_COUNT:
                raise ActionProgramError(f"tap count must be in 1..{MAX_TAP_COUNT}")
            for index in range(count):
                actions.append({"action": "press_key", "key": key, "duration": TAP_DURATION_S})
                duration_s += TAP_DURATION_S
                if index + 1 < count and interval:
                    gap = interval / 1000.0 - TAP_DURATION_S
                    actions.append({"action": "wait", "duration": gap})
                    duration_s += gap
        elif command == "hold":
            if len(args) != 2:
                raise ActionProgramError("hold syntax: hold KEYS DURATION_MS")
            duration_ms = _parse_duration(args[1], command)
            actions.append({
                "action": "key_chunk",
                "steps": [{"keys": _keys(args[0], allowed_keys=allowed,
                                         max_keys=max_keys),
                           "duration": duration_ms / 1000.0}],
                "release_after": True,
            })
            duration_s += duration_ms / 1000.0
        elif command == "click":
            if len(args) not in (2, 3):
                raise ActionProgramError("click syntax: click X Y [BUTTON]")
            if not allow_mouse:
                raise ActionProgramError("click: mouse actions are not permitted by game controls")
            x, y = _coordinates(args, command, width, height)
            button = args[2].lower() if len(args) == 3 else "left"
            if button not in {"left", "right", "middle"}:
                raise ActionProgramError(f"click: unsupported mouse button: {button}")
            actions.append({"action": "click", "x": x, "y": y, "button": button,
                            "duration": TAP_DURATION_S})
            duration_s += TAP_DURATION_S
            coordinate_sensitive = True
        elif command == "move":
            if len(args) != 2:
                raise ActionProgramError("move syntax: move X Y")
            if not allow_mouse:
                raise ActionProgramError("move: mouse actions are not permitted by game controls")
            x, y = _coordinates(args, command, width, height)
            actions.append({"action": "mouse_move", "x": x, "y": y, "duration": 0.0})
            coordinate_sensitive = True
        elif command == "drag":
            if len(args) not in (5, 6):
                raise ActionProgramError("drag syntax: drag X1 Y1 X2 Y2 DURATION_MS [BUTTON]")
            if not allow_mouse:
                raise ActionProgramError("drag: mouse actions are not permitted by game controls")
            x1, y1 = _coordinates(args[:2], command, width, height)
            x2, y2 = _coordinates(args[2:4], command, width, height)
            duration_ms = _parse_duration(args[4], command)
            button = args[5].lower() if len(args) == 6 else "left"
            if button not in {"left", "right", "middle"}:
                raise ActionProgramError(f"drag: unsupported mouse button: {button}")
            actions.append({"action": "drag", "x1": x1, "y1": y1, "x2": x2, "y2": y2,
                            "duration": duration_ms / 1000.0, "button": button})
            duration_s += duration_ms / 1000.0
            coordinate_sensitive = True
        elif command == "wait":
            if len(args) != 1:
                raise ActionProgramError("wait syntax: wait DURATION_MS")
            duration_ms = _parse_duration(args[0], command)
            actions.append({"action": "wait", "duration": duration_ms / 1000.0})
            duration_s += duration_ms / 1000.0
        else:
            raise ActionProgramError(f"unsupported action program command: {command}")
        if duration_s > max_horizon_s + 1e-9:
            raise ActionProgramError(f"program duration exceeds configured {max_horizon_s:g} second horizon")

    dependent = coordinate_sensitive if scene_dependent is None else bool(scene_dependent or coordinate_sensitive)
    max_age = coordinate_max_age_s if coordinate_sensitive else strategic_max_age_s
    return CompiledActionProgram(source.strip(), tuple(actions), round(duration_s, 6),
                                 coordinate_sensitive, dependent, max_age)


__all__ = [
    "ActionProgramError", "CompiledActionProgram", "MAX_MACRO_HORIZON_S",
    "MacroExecutor", "compile_action_program",
]
