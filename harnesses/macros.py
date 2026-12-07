"""Deterministic action-language compiler and bounded macro execution."""

from __future__ import annotations

import asyncio
import ast
import json
import logging
import math
import re
import shlex
from dataclasses import dataclass
from typing import Any, Awaitable, Callable, Literal, Protocol, TypeAlias, TypedDict

from .actions import (CompiledActionProgram, PLAYWRIGHT_KEYS, TAP_DURATION_S,
                      normalize_key, validate_competition_actions)

LOGGER = logging.getLogger(__name__)


MAX_MACRO_HORIZON_S = 5.0
MAX_PROGRAM_CHARS = 4096
MAX_PROGRAM_COMMANDS = 64
MAX_TAP_COUNT = 100
MAX_EXPANDED_ACTIONS = 256
MAX_SIMULTANEOUS_KEYS = 8
MIN_TAP_INTERVAL_MS = round(TAP_DURATION_S * 1000)
COORDINATE_REGION_MAX_DISTANCE = 0.02
MACRO_TERMINAL_STATES = frozenset({
    "completed", "horizon_exhausted", "interrupted", "execution_failed",
    "rejected", "expired", "validation_failed", "compilation_failed",
})
MACRO_TERMINAL_COUNTERS = {
    "completed": "macros_completed",
    "horizon_exhausted": "macro_horizon_completions",
    "interrupted": "macros_interrupted",
    "execution_failed": "macros_interrupted",
    "rejected": "macros_rejected",
    "expired": "macros_expired",
    "validation_failed": "macros_rejected",
    "compilation_failed": "macros_rejected",
}
_DURATION = re.compile(r"^[0-9]+$")
# Codex strict structured output rejected a literal quote enum value. Conservatively
# omit quote, backslash and control characters from the shared schema's key vocabulary.
SCHEMA_SAFE_PLAYWRIGHT_KEYS = frozenset(
    key for key in PLAYWRIGHT_KEYS if not any(char in key for char in '\\"\n\r\t')
)


class ActionProgramError(ValueError):
    """Raised for malformed, incompatible, or over-budget action programs."""


class TapCommand(TypedDict):
    command: Literal["tap"]
    key: str
    count: int
    interval_ms: int


class HoldCommand(TypedDict):
    command: Literal["hold"]
    keys: list[str]
    duration_ms: int


class ClickCommand(TypedDict):
    command: Literal["click"]
    x: float
    y: float
    button: Literal["left", "middle", "right"]


class MoveCommand(TypedDict):
    command: Literal["move"]
    x: float
    y: float


class DragCommand(TypedDict):
    command: Literal["drag"]
    x1: float
    y1: float
    x2: float
    y2: float
    duration_ms: int
    button: Literal["left", "middle", "right"]


class WaitCommand(TypedDict):
    command: Literal["wait"]
    duration_ms: int


MacroCommand: TypeAlias = (TapCommand | HoldCommand | ClickCommand | MoveCommand |
                           DragCommand | WaitCommand)


@dataclass(frozen=True, slots=True)
class MacroRuntimeConstraints:
    """Public runtime limits used by the V7.1 schema, validator, and compiler."""

    allowed_keys: frozenset[str] = SCHEMA_SAFE_PLAYWRIGHT_KEYS
    allow_mouse: bool = True
    viewport: tuple[int, int] = (1280, 720)
    max_horizon_ms: int = round(MAX_MACRO_HORIZON_S * 1000)
    max_commands: int = MAX_PROGRAM_COMMANDS
    max_expanded_actions: int = MAX_EXPANDED_ACTIONS
    max_simultaneous_keys: int = MAX_SIMULTANEOUS_KEYS
    tap_min_interval_ms: int = MIN_TAP_INTERVAL_MS
    max_tap_count: int = MAX_TAP_COUNT

    def __post_init__(self) -> None:
        if self.max_horizon_ms <= 0 or self.max_horizon_ms > 5000:
            raise ValueError("macro horizon must be in 1..5000 ms")
        if self.max_commands <= 0 or self.max_expanded_actions <= 0:
            raise ValueError("macro command and expanded action limits must be positive")
        if self.tap_min_interval_ms < MIN_TAP_INTERVAL_MS:
            raise ValueError("tap interval cannot be shorter than the key-down duration")
        if self.max_tap_count <= 0 or self.max_simultaneous_keys <= 0:
            raise ValueError("macro keyboard limits must be positive")
        if self.allowed_keys - SCHEMA_SAFE_PLAYWRIGHT_KEYS:
            raise ValueError("runtime macro keys cannot be represented by the shared structured schema")
        width, height = self.viewport
        if width <= 0 or height <= 0:
            raise ValueError("macro viewport must be positive")


@dataclass(frozen=True, slots=True)
class _MacroField:
    name: str
    kind: Literal["key", "keys", "button", "coordinate", "integer"]
    description: str


@dataclass(frozen=True, slots=True)
class _MacroCommandSpec:
    name: str
    fields: tuple[_MacroField, ...]
    semantics: str


# This table is the authoritative field, bound, and explanatory-text definition.
# The typed union above gives static callers a discriminated command type; schema,
# validation, and prompt references are generated from these specs.
MACRO_COMMAND_SPECS: tuple[_MacroCommandSpec, ...] = (
    _MacroCommandSpec("tap", (
        _MacroField("key", "key", "one documented key"),
        _MacroField("count", "integer", "number of discrete presses"),
        _MacroField("interval_ms", "integer", "time between consecutive key-down events"),
    ), "Each press lasts the runtime key-down duration, then releases before the next press."),
    _MacroCommandSpec("hold", (
        _MacroField("keys", "keys", "simultaneous documented keys"),
        _MacroField("duration_ms", "integer", "hold duration"),
    ), "Keys are held together and released when this command finishes."),
    _MacroCommandSpec("click", (
        _MacroField("x", "coordinate", "viewport x coordinate"),
        _MacroField("y", "coordinate", "viewport y coordinate"),
        _MacroField("button", "button", "mouse button"),
    ), "Clicks once and releases the button."),
    _MacroCommandSpec("move", (
        _MacroField("x", "coordinate", "viewport x coordinate"),
        _MacroField("y", "coordinate", "viewport y coordinate"),
    ), "Moves the pointer without pressing a button."),
    _MacroCommandSpec("drag", (
        _MacroField("x1", "coordinate", "viewport start x coordinate"),
        _MacroField("y1", "coordinate", "viewport start y coordinate"),
        _MacroField("x2", "coordinate", "viewport end x coordinate"),
        _MacroField("y2", "coordinate", "viewport end y coordinate"),
        _MacroField("duration_ms", "integer", "drag duration"),
        _MacroField("button", "button", "mouse button"),
    ), "Releases the mouse button when the drag finishes."),
    _MacroCommandSpec("wait", (
        _MacroField("duration_ms", "integer", "wait duration"),
    ), "Waits without changing inputs."),
)


def _canonical_allowed_keys(constraints: MacroRuntimeConstraints) -> list[str]:
    return sorted({key for raw in constraints.allowed_keys
                   if (key := normalize_key(raw)) in constraints.allowed_keys
                   and key in SCHEMA_SAFE_PLAYWRIGHT_KEYS})


def _field_schema(field: _MacroField, constraints: MacroRuntimeConstraints) -> dict[str, Any]:
    allowed = _canonical_allowed_keys(constraints)
    if field.kind == "key":
        return {"type": "string", "enum": allowed}
    if field.kind == "keys":
        return {"type": "array", "items": {"type": "string", "enum": allowed},
                "minItems": 1, "maxItems": constraints.max_simultaneous_keys,
                "uniqueItems": True}
    if field.kind == "button":
        return {"type": "string", "enum": ["left", "middle", "right"]}
    if field.kind == "coordinate":
        width, height = constraints.viewport
        maximum = width if field.name.startswith("x") else height
        return {"type": "number", "minimum": 0, "exclusiveMaximum": maximum}
    if field.name == "count":
        return {"type": "integer", "minimum": 1, "maximum": constraints.max_tap_count}
    if field.name == "interval_ms":
        return {"type": "integer", "minimum": constraints.tap_min_interval_ms,
                "maximum": constraints.max_horizon_ms}
    return {"type": "integer", "minimum": 1, "maximum": constraints.max_horizon_ms}


def macro_command_schema(constraints: MacroRuntimeConstraints) -> dict[str, Any]:
    """Build an OpenAI/SGLang-compatible discriminated JSON Schema for commands."""
    variants = []
    for spec in MACRO_COMMAND_SPECS:
        if spec.name in {"tap", "hold"} and not constraints.allowed_keys:
            continue
        if spec.name in {"click", "move", "drag"} and not constraints.allow_mouse:
            continue
        properties = {"command": {"type": "string", "enum": [spec.name]}}
        properties.update({field.name: _field_schema(field, constraints) for field in spec.fields})
        variants.append({"type": "object", "properties": properties,
                         "required": ["command", *(field.name for field in spec.fields)],
                         "additionalProperties": False})
    return {"anyOf": variants}


def macro_command_reference(constraints: MacroRuntimeConstraints, *,
                            include_allowed_keys: bool = True,
                            compact: bool = False) -> str:
    """Render command syntax and bounds from the same source as schema generation."""
    lines = (["Typed macro JSON commands; durations are integer milliseconds."] if compact else
             ["Macro commands are JSON objects with a command discriminator. Durations are integer milliseconds."])
    for spec in MACRO_COMMAND_SPECS:
        if spec.name in {"tap", "hold"} and not constraints.allowed_keys:
            continue
        if spec.name in {"click", "move", "drag"} and not constraints.allow_mouse:
            continue
        fields = ", ".join(
            f"{field.name} {_field_reference(field, constraints, include_allowed_keys)}"
            for field in spec.fields)
        lines.append((f"{spec.name}({fields}): {spec.semantics}" if compact else
                      f"- {spec.name}({fields}): {spec.semantics}"))
    if include_allowed_keys:
        lines.append(f"Keys: {', '.join(_canonical_allowed_keys(constraints)) or '(none)' }.")
    if compact:
        lines.extend((
            f"Viewport {constraints.viewport[0]}x{constraints.viewport[1]} px; coordinates zero-based, inside viewport.",
            f"tap interval_ms is between key-downs; minimum {constraints.tap_min_interval_ms} ms.",
            f"Combined horizon <= {constraints.max_horizon_ms} ms; <= {constraints.max_commands} commands, <= {constraints.max_expanded_actions} actions.",
        ))
        return " ".join(lines)
    lines.extend((
        f"Viewport: {constraints.viewport[0]}x{constraints.viewport[1]} pixels; coordinates are zero-based and must be inside it.",
        f"Tap interval_ms is the time from one key-down event to the next and must be at least {constraints.tap_min_interval_ms}.",
        f"Durations are 1..{constraints.max_horizon_ms} ms; the combined execution horizon is at most {constraints.max_horizon_ms} ms.",
        f"Use at most {constraints.max_commands} commands and {constraints.max_expanded_actions} expanded actions.",
    ))
    return "\n".join(lines)


def _field_reference(field: _MacroField, constraints: MacroRuntimeConstraints,
                     include_allowed_keys: bool) -> str:
    if field.kind == "key":
        return (f"one of [{', '.join(sorted(constraints.allowed_keys))}]"
                if include_allowed_keys else "one documented key from runtime limits")
    if field.kind == "keys":
        return f"array of 1..{constraints.max_simultaneous_keys} documented keys"
    if field.kind == "button":
        return "left, middle, or right"
    if field.kind == "coordinate":
        maximum = constraints.viewport[0] if field.name.startswith("x") else constraints.viewport[1]
        return f"number in [0, {maximum})"
    if field.name == "count":
        return f"integer in 1..{constraints.max_tap_count}"
    if field.name == "interval_ms":
        return f"integer in {constraints.tap_min_interval_ms}..{constraints.max_horizon_ms} ms"
    return f"integer in 1..{constraints.max_horizon_ms} ms"


def _validate_macro_command(command: Any, constraints: MacroRuntimeConstraints,
                            index: int) -> tuple[MacroCommand, int, int, bool]:
    """Return a canonical typed command, occupied time, expanded count and mouse use."""
    if not isinstance(command, dict) or not isinstance(command.get("command"), str):
        raise ActionProgramError(f"macro command {index} must be an object with a command discriminator")
    if any(not isinstance(key, str) for key in command):
        raise ActionProgramError(f"macro command {index} field names must be strings")
    spec = next((item for item in MACRO_COMMAND_SPECS if item.name == command["command"]), None)
    if spec is None:
        raise ActionProgramError(f"macro command {index} has unsupported command: {command['command']}")
    required = {"command", *(field.name for field in spec.fields)}
    if set(command) != required:
        missing = sorted(required - set(command))
        extra = sorted(set(command) - required)
        detail = f"missing {', '.join(missing)}" if missing else f"unsupported fields {', '.join(extra)}"
        raise ActionProgramError(f"macro {spec.name} command {index}: {detail}")
    normalized: dict[str, Any] = {"command": spec.name}
    width, height = constraints.viewport
    duration_ms = 0
    expanded = 1
    uses_mouse = spec.name in {"click", "move", "drag"}
    if uses_mouse and not constraints.allow_mouse:
        raise ActionProgramError(f"macro {spec.name} command {index}: mouse actions are not permitted")
    for field in spec.fields:
        value = command[field.name]
        if field.kind == "key":
            if not isinstance(value, str):
                raise ActionProgramError(f"macro {spec.name} command {index}: {field.name} must be a string")
            key = normalize_key(value)
            if value != key:
                raise ActionProgramError(f"macro {spec.name} command {index}: {field.name} must use canonical key spelling")
            if key not in PLAYWRIGHT_KEYS:
                raise ActionProgramError(f"macro tap command {index}: unsupported keyboard key: {value}")
            if key not in constraints.allowed_keys:
                raise ActionProgramError(f"macro tap command {index}: key is not listed in the game's controls: {value}")
            normalized[field.name] = key
        elif field.kind == "keys":
            if not isinstance(value, list) or not 1 <= len(value) <= constraints.max_simultaneous_keys:
                raise ActionProgramError(f"macro hold command {index}: keys must contain 1..{constraints.max_simultaneous_keys} keys")
            keys = []
            for raw_key in value:
                if not isinstance(raw_key, str):
                    raise ActionProgramError(f"macro hold command {index}: each key must be a string")
                key = normalize_key(raw_key)
                if raw_key != key:
                    raise ActionProgramError(f"macro hold command {index}: keys must use canonical key spelling")
                if key not in PLAYWRIGHT_KEYS:
                    raise ActionProgramError(f"macro hold command {index}: unsupported keyboard key: {raw_key}")
                if key not in constraints.allowed_keys:
                    raise ActionProgramError(f"macro hold command {index}: key is not listed in the game's controls: {raw_key}")
                if key in keys:
                    raise ActionProgramError(f"macro hold command {index}: duplicate key: {key}")
                keys.append(key)
            normalized[field.name] = keys
        elif field.kind == "button":
            if not isinstance(value, str):
                raise ActionProgramError(f"macro {spec.name} command {index}: button must be a string")
            if value not in {"left", "middle", "right"}:
                raise ActionProgramError(f"macro {spec.name} command {index}: unsupported mouse button: {value}")
            normalized[field.name] = value
        elif field.kind == "coordinate":
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
                raise ActionProgramError(f"macro {spec.name} command {index}: {field.name} must be finite numeric")
            limit = width if field.name.startswith("x") else height
            if not 0 <= float(value) < limit:
                raise ActionProgramError(f"macro {spec.name} command {index}: {field.name} outside viewport")
            normalized[field.name] = float(value)
        elif field.kind == "integer":
            if isinstance(value, bool) or not isinstance(value, int):
                raise ActionProgramError(f"macro {spec.name} command {index}: {field.name} must be an integer")
            if field.name == "count":
                if not 1 <= value <= constraints.max_tap_count:
                    raise ActionProgramError(f"macro tap count must be in 1..{constraints.max_tap_count}")
                normalized[field.name] = value
            elif field.name == "interval_ms":
                if not constraints.tap_min_interval_ms <= value <= constraints.max_horizon_ms:
                    raise ActionProgramError(
                        f"tap interval must be in {constraints.tap_min_interval_ms}..{constraints.max_horizon_ms} ms")
                normalized[field.name] = value
            else:
                if not 1 <= value <= constraints.max_horizon_ms:
                    raise ActionProgramError(f"macro duration must be in 1..{constraints.max_horizon_ms} ms")
                duration_ms = value
                normalized[field.name] = value
    if spec.name == "tap":
        duration_ms = MIN_TAP_INTERVAL_MS + (normalized["count"] - 1) * normalized["interval_ms"]
        expanded = normalized["count"] + (normalized["count"] - 1 if normalized["interval_ms"] > MIN_TAP_INTERVAL_MS else 0)
    elif spec.name == "click":
        duration_ms = MIN_TAP_INTERVAL_MS
    return normalized, duration_ms, expanded, uses_mouse


def validate_typed_macro(commands: Any, constraints: MacroRuntimeConstraints) -> tuple[MacroCommand, ...]:
    """Validate a typed macro independently so invalid actions do not discard coaching."""
    if not isinstance(commands, list) or not 1 <= len(commands) <= constraints.max_commands:
        raise ActionProgramError(f"macro must contain 1..{constraints.max_commands} command objects")
    total_ms = 0
    expanded_actions = 0
    validated: list[MacroCommand] = []
    for index, command in enumerate(commands):
        normalized, duration_ms, expanded, _ = _validate_macro_command(command, constraints, index)
        total_ms += duration_ms
        expanded_actions += expanded
        if total_ms > constraints.max_horizon_ms:
            raise ActionProgramError(f"macro duration exceeds configured {constraints.max_horizon_ms} ms horizon")
        if expanded_actions > constraints.max_expanded_actions:
            raise ActionProgramError(f"macro expands to more than {constraints.max_expanded_actions} actions")
        validated.append(normalized)  # type: ignore[arg-type]
    return tuple(validated)


def compile_typed_macro(
    commands: Any,
    constraints: MacroRuntimeConstraints,
    *,
    scene_dependent: bool = True,
    strategic_max_age_s: float = 30.0,
    coordinate_max_age_s: float = 1.0,
) -> CompiledActionProgram:
    """Compile V7.1 typed commands into canonical actions for ActionExecutor."""
    validated = validate_typed_macro(commands, constraints)
    actions: list[dict[str, Any]] = []
    duration_ms = 0
    coordinate_sensitive = False
    for command in validated:
        kind = command["command"]
        if kind == "tap":
            for index in range(command["count"]):
                actions.append({"action": "press_key", "key": command["key"],
                                "duration": TAP_DURATION_S})
                duration_ms += MIN_TAP_INTERVAL_MS
                if index + 1 < command["count"]:
                    gap_ms = command["interval_ms"] - MIN_TAP_INTERVAL_MS
                    if gap_ms > 0:
                        actions.append({"action": "wait", "duration": gap_ms / 1000.0})
                        duration_ms += gap_ms
        elif kind == "hold":
            actions.append({"action": "key_chunk", "steps": [{
                "keys": list(command["keys"]), "duration": command["duration_ms"] / 1000.0,
            }], "release_after": True})
            duration_ms += command["duration_ms"]
        elif kind == "click":
            actions.append({"action": "click", "x": command["x"], "y": command["y"],
                            "button": command["button"], "duration": TAP_DURATION_S})
            duration_ms += MIN_TAP_INTERVAL_MS
            coordinate_sensitive = True
        elif kind == "move":
            actions.append({"action": "mouse_move", "x": command["x"], "y": command["y"],
                            "duration": 0.0})
            coordinate_sensitive = True
        elif kind == "drag":
            actions.append({"action": "drag", "x1": command["x1"], "y1": command["y1"],
                            "x2": command["x2"], "y2": command["y2"],
                            "duration": command["duration_ms"] / 1000.0,
                            "button": command["button"]})
            duration_ms += command["duration_ms"]
            coordinate_sensitive = True
        elif kind == "wait":
            actions.append({"action": "wait", "duration": command["duration_ms"] / 1000.0})
            duration_ms += command["duration_ms"]
    # The shared canonical validator is the final gate before the single input authority.
    canonical = validate_competition_actions(
        actions, allowed_keys=constraints.allowed_keys, allow_clicks=constraints.allow_mouse,
        viewport=constraints.viewport, max_actions=constraints.max_expanded_actions,
        max_simultaneous_keys=constraints.max_simultaneous_keys,
    )
    dependent = bool(scene_dependent or coordinate_sensitive)
    source = json.dumps(list(validated), separators=(",", ":"), ensure_ascii=False)
    return CompiledActionProgram(source, tuple(canonical.actions), round(duration_ms / 1000.0, 6),
                                 coordinate_sensitive, dependent,
                                 coordinate_max_age_s if coordinate_sensitive else strategic_max_age_s)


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
        self.completed_action_count = 0
        self.failure_reason: str | None = None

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
        self.completed_action_count = 0
        self.failure_reason = None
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
                        self.completed_action_count += 1
            except TimeoutError:
                if not budget.expired():
                    raise
                # Reaching the configured macro budget is an expected terminal
                # condition. Treating the timer as an execution error caused
                # exact-horizon programs to be reported as failures after the
                # next 200 ms observation boundary collected the task result.
                self.horizon_reached = True
                self.termination_reason = "horizon_reached"
        except asyncio.CancelledError:
            self.termination_reason = "interrupted"
            raise
        except Exception as exc:
            self.termination_reason = "execution_failed"
            self.failure_reason = f"{type(exc).__name__}: {exc}"
            LOGGER.error("Macro execution failed: %s", self.failure_reason, exc_info=True)
            raise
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
            except asyncio.CancelledError:
                pass
            except Exception as exc:
                if self.failure_reason is None:
                    self.failure_reason = f"{type(exc).__name__}: {exc}"
                    LOGGER.error("Macro task failed while being interrupted: %s",
                                 self.failure_reason, exc_info=True)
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
    "ActionProgramError", "CompiledActionProgram", "MAX_EXPANDED_ACTIONS",
    "MAX_MACRO_HORIZON_S", "MACRO_COMMAND_SPECS", "MacroCommand",
    "MacroExecutor", "MacroRuntimeConstraints", "compile_action_program",
    "compile_typed_macro", "macro_command_reference", "macro_command_schema",
    "validate_typed_macro",
]
