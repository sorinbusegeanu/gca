"""Deterministic action-language compiler and bounded macro execution."""

from __future__ import annotations

import asyncio
import ast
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
        self.horizon_reached = False
        self.started_at_monotonic_s: float | None = None
        self.terminated_at_monotonic_s: float | None = None
        self.termination_reason: str | None = None

    async def run(
        self,
        program: CompiledActionProgram,
        execute_step: Callable[[dict[str, Any]], Awaitable[None]] | None = None,
    ) -> None:
        if self.active:
            raise RuntimeError("macro executor already has an active program")
        self.active = True
        self.horizon_reached = False
        self.started_at_monotonic_s = asyncio.get_running_loop().time()
        self.terminated_at_monotonic_s = None
        self.termination_reason = None
        self._task = asyncio.current_task()
        try:
            budget = asyncio.timeout(self.max_horizon_s)
            try:
                async with budget:
                    for action in program.actions:
                        if execute_step is None:
                            await self.authority.execute_actions([action])
                        else:
                            await execute_step(action)
            except TimeoutError:
                if not budget.expired():
                    raise
                # Reaching the configured macro budget is an expected terminal
                # condition. Treating the timer as an execution error caused
                # exact-horizon programs to be reported as failures after the
                # next 200 ms observation boundary collected the task result.
                self.horizon_reached = True
                self.termination_reason = "horizon_reached"
        finally:
            try:
                await self.authority.release_all_inputs()
            finally:
                if self.termination_reason is None:
                    self.termination_reason = "interrupted" if asyncio.current_task().cancelling() else "completed"
                self.terminated_at_monotonic_s = asyncio.get_running_loop().time()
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


def normalize_provider_program(source: str, *, max_horizon_s: float = MAX_MACRO_HORIZON_S) -> str:
    """Lower common model-emitted call syntax to the bounded action DSL.

    This is a deterministic compatibility adapter, not an evaluator or Python
    execution path. Only literal arguments and a small explicit command set are
    accepted. Existing DSL is returned unchanged.
    """
    natural = []
    changed = False
    for segment in source.split(";"):
        key_command = re.fullmatch(
            r"\s*(set_keys|press_keys)\s+(.+?)\s*", segment, flags=re.IGNORECASE)
        if key_command:
            name, body = key_command.groups()
            duration_ms = 200
            duration_match = re.search(
                r"\s+duration(?:\s*=|\s+)\s*([0-9]+(?:\.[0-9]+)?)\s*(ms|s)?\s*$",
                body, flags=re.IGNORECASE)
            if duration_match:
                amount, unit = duration_match.groups()
                duration = float(amount)
                duration_ms = round(duration if unit and unit.lower() == "ms" else duration * 1000)
                body = body[:duration_match.start()].strip()
            keys = body.strip().strip("[](){}").replace(",", "+").replace(" ", "+")
            keys = re.sub(r"\++", "+", keys).strip("+")
            if not keys or any(not part for part in keys.split("+")):
                raise ActionProgramError("provider key action has no valid key list")
            if duration_ms <= 0 or duration_ms > round(max_horizon_s * 1000):
                raise ActionProgramError("provider key action duration is outside the macro horizon")
            natural.append(f"hold {keys} {duration_ms}")
            changed = True
            continue
        shorthand = re.fullmatch(
            r"\s*([A-Za-z][A-Za-z0-9]*)"
            r"(?:\s+([0-9]+(?:\.[0-9]+)?)\s*(ms|s)?)?\s*",
            segment, flags=re.IGNORECASE)
        if shorthand:
            raw_key, amount, unit = shorthand.groups()
            key = normalize_key(raw_key)
            if key in PLAYWRIGHT_KEYS:
                if amount is None:
                    natural.append(f"tap {key}")
                else:
                    duration = float(amount) / 1000.0 if unit and unit.lower() == "ms" else float(amount)
                    if not math.isfinite(duration) or duration <= 0 or duration > max_horizon_s:
                        raise ActionProgramError("provider key duration is outside the macro horizon")
                    natural.append(f"hold {key} {max(1, round(duration * 1000))}")
                changed = True
                continue
        match = re.fullmatch(
            r"\s*press\s+([A-Za-z][A-Za-z0-9]*)"
            r"(?:\s+(?:for\s+)?([0-9]+(?:\.[0-9]+)?)\s*(ms|s)?)?\s*",
            segment, flags=re.IGNORECASE,
        )
        if match:
            key, amount, unit = match.groups()
            if amount is None:
                natural.append(f"tap {key}")
            else:
                seconds = float(amount) / 1000.0 if unit and unit.lower() == "ms" else float(amount)
                if not math.isfinite(seconds) or seconds <= 0 or seconds > max_horizon_s:
                    raise ActionProgramError("provider press duration is outside the macro horizon")
                natural.append(f"hold {key} {max(1, round(seconds * 1000))}")
            changed = True
        else:
            natural.append(segment.strip())
    if changed:
        return "; ".join(natural)
    try:
        segments = [ast.parse(part.strip(), mode="eval").body for part in source.split(";")]
    except SyntaxError:
        return source
    if not segments or not all(isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                               for node in segments):
        return source

    def literal(node: ast.AST) -> Any:
        if isinstance(node, ast.Name):
            return node.id
        return ast.literal_eval(node)

    commands: list[list[str]] = []
    duration_slots: list[tuple[int, int, float]] = []
    pointer: tuple[float, float] | None = None
    for node in segments:
        name = node.func.id
        args = [literal(arg) for arg in node.args]
        if name in {"click", "move_mouse"} and len(args) >= 2:
            x, y = float(args[0]), float(args[1])
            pointer = (x, y)
            if name == "click":
                command = ["click", str(args[0]), str(args[1]), str(args[2]) if len(args) > 2 else "left"]
                commands.append(command)
                duration_slots.append((len(commands)-1, -1, 0.05))
            else:
                commands.append(["move", str(args[0]), str(args[1])])
        elif name in {"hold_key", "hold_keys", "hold"} and len(args) == 2:
            keys = str(args[0]).replace("+", "+")
            seconds = float(args[1])
            if not math.isfinite(seconds) or seconds <= 0:
                raise ActionProgramError("provider hold duration must be positive seconds")
            command = ["hold", keys, str(round(seconds * 1000))]
            commands.append(command)
            duration_slots.append((len(commands)-1, 2, seconds))
        elif name in {"hold_mouse", "mouse_hold"} and len(args) in (1, 2):
            if pointer is None:
                raise ActionProgramError("provider mouse hold needs a preceding move_mouse(x, y)")
            button = str(args[0])
            seconds = float(args[1]) if len(args) == 2 else 0.05
            if not math.isfinite(seconds) or seconds <= 0:
                raise ActionProgramError("provider mouse hold duration must be positive seconds")
            x, y = pointer
            command = ["drag", str(x), str(y), str(x), str(y), str(round(seconds*1000)), button]
            commands.append(command)
            duration_slots.append((len(commands)-1, 5, seconds))
        elif name in {"tap", "press_key"} and len(args) >= 1:
            command = ["tap", str(args[0])]
            if len(args) >= 2:
                command.append(str(int(args[1])))
            commands.append(command)
        elif name == "wait" and len(args) == 1:
            # Provider call format uses seconds; DSL uses milliseconds.
            seconds = float(args[0])
            commands.append(["wait", str(round(seconds * 1000))])
            duration_slots.append((len(commands)-1, 1, seconds))
        else:
            raise ActionProgramError(f"unsupported provider action form: {name}")

    fixed = sum(duration for _, slot, duration in duration_slots if slot == -1)
    adjustable = [(index, slot, duration) for index, slot, duration in duration_slots if slot >= 0]
    budget = max(0.0, max_horizon_s - fixed)
    total = sum(duration for _, _, duration in adjustable)
    scale = min(1.0, budget / total) if total else 1.0
    for command_index, duration_slot, duration in adjustable:
        commands[command_index][duration_slot] = str(max(1, round(duration * scale * 1000)))
    return "; ".join(" ".join(command) for command in commands)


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
