"""The canonical action vocabulary and the one configurable agent output contract.

Everything that describes an action -- its optional parameters, what an omitted
duration means, key names -- is defined here once; prompts, decoders, the executor
and the training data builder all read it from this module.
"""

from __future__ import annotations

import re
import math
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from typing import Any, Literal


Action = dict[str, Any]
DurationPolicy = Literal["default", "optional", "required"]
MAX_ACTION_DURATION_S = 10.0

# What a press or click with no duration lasts. An action that names no duration is a
# tap -- the game reads that the input happened, not how long it was held -- so it only
# has to outlast a frame for the game to see it at all.
TAP_DURATION_S = 0.05
# A wait, mouse hold or drag with no duration lasts the game's `hold_duration`; this is
# the value when the catalog sets none.
DEFAULT_ACTION_DURATION = 0.2

# Optional parameters of each action besides what it acts on (keys, text,
# coordinates). Decoders pass them through unchanged, so a parameter a prompt offers
# cannot be dropped on the way to the executor.
ACTION_OPTIONS: dict[str, tuple[str, ...]] = {
    "click": ("button", "duration"),
    "click_hold": ("button", "duration"),
    "mouse_move": ("duration",),
    "drag": ("button", "duration", "steps"),
    "scroll": (),
    "type": ("press_enter",),
    "press_key": ("duration",),
    "press_keys": ("duration",),
    "set_keys": ("duration",),
    "key_chunk": ("release_after",),
    "wait": ("duration",),
}
CANONICAL_ACTIONS = frozenset(ACTION_OPTIONS)
KEY_ACTIONS = frozenset({"press_key", "press_keys", "set_keys", "key_chunk"})
MOUSE_ACTIONS = frozenset({"click", "click_hold", "mouse_move", "drag", "scroll"})
MOUSE_BUTTONS = frozenset({"left", "right", "middle"})

KEY_SPLIT_PATTERN = re.compile(r"[,+\s]+")
KEY_ALIASES = {
    "arrowleft": "ArrowLeft",
    "left": "ArrowLeft",
    "arrowright": "ArrowRight",
    "right": "ArrowRight",
    "arrowup": "ArrowUp",
    "up": "ArrowUp",
    "arrowdown": "ArrowDown",
    "down": "ArrowDown",
    "space": "Space",
    "spacebar": "Space",
    "enter": "Enter",
    "return": "Enter",
    "esc": "Escape",
    "escape": "Escape",
    "tab": "Tab",
    "backspace": "Backspace",
    "delete": "Delete",
    "del": "Delete",
    "shift": "Shift",
    "shiftleft": "Shift",
    "shiftright": "ShiftRight",
    "control": "Control",
    "ctrl": "Control",
    "controlleft": "Control",
    "controlright": "ControlRight",
    "alt": "Alt",
    "altleft": "Alt",
    "altright": "AltRight",
    "slash": "/",
    "period": ".",
    "comma": ",",
    "quote": "'",
    "apostrophe": "'",
    "semicolon": ";",
    "backslash": "\\",
    "bracketleft": "[",
    "bracketright": "]",
    "minus": "-",
    "equal": "=",
}
# Every name Playwright's US keyboard layout accepts; keyboard.down/up raise
# "Unknown key" on anything else.
PLAYWRIGHT_KEYS = frozenset(
    [chr(code) for code in range(0x20, 0x7F)]
    + ["\n", "\r"]
    + [f"F{index}" for index in range(1, 13)]
    + [f"Digit{index}" for index in range(10)]
    + [f"Numpad{index}" for index in range(10)]
    + [f"Key{chr(code)}" for code in range(ord("A"), ord("Z") + 1)]
    + """Alt AltGraph AltLeft AltRight ArrowDown ArrowLeft ArrowRight ArrowUp Backquote
    Backslash Backspace BracketLeft BracketRight CapsLock Clear Comma ContextMenu Control
    ControlLeft ControlOrMeta ControlRight Delete End Enter Equal Escape Home Insert Meta
    MetaLeft MetaRight Minus NumLock NumpadAdd NumpadDecimal NumpadDivide NumpadEnter
    NumpadMultiply NumpadSubtract PageDown PageUp Pause Period PrintScreen Quote ScrollLock
    Semicolon Shift ShiftLeft ShiftRight Slash Space Tab""".split()
)


def normalize_key(key: Any) -> str | None:
    """The canonical spelling of a key name: one character lower-cased, known aliases
    resolved, anything else kept as written (the executor decides if it can press it)."""
    if not isinstance(key, str) or not key.strip():
        return None
    text = key.strip()
    if len(text) == 1:
        return text.lower()
    return KEY_ALIASES.get(text.lower(), text)


def split_keys(raw_keys: str) -> list[str]:
    return [part for part in KEY_SPLIT_PATTERN.split(raw_keys.strip()) if part]


# Not an input: a player's report of a suspected environment problem. It ends the
# episode; the Builder checks the observation before it becomes an environment verdict.
REPORT_ACTION = "report_broken"
REPORT_RULE = (
    f"Use {REPORT_ACTION} to report a suspected environment problem. Describe only "
    "what you observed, not a conclusion that the game is broken or the task impossible: "
    "a control the game guide describes that, used as the guide "
    "says, still does not do what the guide says after several tries (name the control, "
    "what you did, what you expected and what happened); a game drawn into only part of "
    "the screen, or things the task needs too small to read; or an error message, a "
    "screen that ignores every input, or a blank page. Losing, being stuck or not knowing "
    "what to do is not a reason to report. A blocked move, locked door, missed click "
    "or unmet prerequisite can be normal gameplay. When unsure, keep playing within "
    "the episode budget. A report ends the episode; it does not decide whether the "
    "environment is valid."
)

NOTE_RULE = (
    "In `note`, write one short sentence on why you chose this action; your later "
    "steps show it."
)
NOTES_MAX_WORDS = 150
NOTES_RULE = (
    "On a step marked as a review, also rewrite your notes in `notes` (at most "
    f"{NOTES_MAX_WORDS} words): progress toward the goal, what works, what failed, and the "
    "plan. Keep a point unless new evidence contradicts it. Leave `notes` out on other "
    "steps; your latest notes are shown before the current screen."
)

OMITTED_DURATION = (
    f"press_key, press_keys and click are {TAP_DURATION_S:g}-second taps, and wait, "
    "click_hold and drag last the game's default time."
)


class ActionContractError(ValueError):
    """Raised when a harness response violates its configured action contract."""


def validate_competition_actions(
    raw_actions: object, *, allowed_keys: Iterable[str] | None = None,
    lifecycle_keys: Iterable[str] = (), allow_clicks: bool = True,
    viewport: tuple[int, int] = (1280, 720), max_actions: int = 1,
    max_simultaneous_keys: int = 8,
) -> "ActionPlan":
    """Normalize and validate actions at the screenshot/keyboard/mouse boundary.

    This is shared by every controller path; nested key chunks are checked exactly
    like top-level inputs before the single ActionExecutor receives them.
    """
    # Reject overlong/non-finite values before ActionContract's legacy clamping.
    source_items = (raw_actions.actions if isinstance(raw_actions, ActionPlan) else
                    raw_actions.get("actions") if isinstance(raw_actions, Mapping) and "actions" in raw_actions else
                    [raw_actions] if isinstance(raw_actions, Mapping) else raw_actions)
    if isinstance(source_items, (list, tuple)):
        def check_raw(item: Any) -> None:
            if not isinstance(item, Mapping):
                return
            if "duration" in item:
                value = item["duration"]
                if (isinstance(value, bool) or not isinstance(value, (int, float)) or
                        not math.isfinite(float(value)) or not 0 <= float(value) <= MAX_ACTION_DURATION_S):
                    raise ActionContractError(f"duration must be finite and in [0, {MAX_ACTION_DURATION_S:g}]")
            steps = item.get("steps", item.get("chunk", item.get("actions")))
            if item.get("action") == "key_chunk" and isinstance(steps, (list, tuple)):
                for step in steps:
                    check_raw(step)
        for item in source_items:
            check_raw(item)
    plan = ActionContract(max_actions=max_actions, duration_policy="optional").normalize(raw_actions)
    permitted = None
    if allowed_keys is not None:
        permitted = {normalize_key(key) for key in (*allowed_keys, *lifecycle_keys)}
        permitted.discard(None)
    width, height = viewport
    if width <= 0 or height <= 0 or max_simultaneous_keys <= 0:
        raise ActionContractError("viewport and simultaneous-key limit must be positive")

    def validate_one(action: Mapping[str, Any], *, nested: bool = False) -> Action:
        kind = str(action.get("action", "")).lower()
        if kind not in CANONICAL_ACTIONS:
            raise ActionContractError(f"unsupported competition action: {kind or '(missing)'}")
        if kind == "report_broken":
            raise ActionContractError("report_broken is not a competition input")
        if kind == "key_chunk":
            steps = action.get("steps", action.get("chunk", action.get("actions")))
            if not isinstance(steps, (list, tuple)) or not steps:
                raise ActionContractError("key_chunk requires non-empty steps")
            normalized_steps = []
            for step in steps:
                if not isinstance(step, Mapping):
                    raise ActionContractError("key_chunk steps must be action objects")
                keys = step.get("keys", step.get("key", ()))
                if isinstance(keys, str):
                    keys = split_keys(keys)
                if not isinstance(keys, (tuple, list)):
                    raise ActionContractError("key_chunk step keys must be a list")
                normalized_keys = [normalize_key(key) for key in keys]
                check_keys(normalized_keys)
                duration = step.get("duration", DEFAULT_ACTION_DURATION)
                check_duration(duration)
                normalized_steps.append({"keys": normalized_keys, "duration": float(duration)})
            result = dict(action)
            result["steps"] = normalized_steps
            return result
        if kind in MOUSE_ACTIONS and not allow_clicks:
            raise ActionContractError(f"mouse action {kind} is not permitted")
        required_coordinates = {
            "click": ("x", "y"), "click_hold": ("x", "y"),
            "mouse_move": ("x", "y"), "drag": ("x1", "y1", "x2", "y2"),
        }.get(kind, ())
        if any(name not in action for name in required_coordinates):
            raise ActionContractError(f"{kind} requires coordinates {', '.join(required_coordinates)}")
        if kind in {"click", "click_hold", "drag"} and action.get("button", "left") not in MOUSE_BUTTONS:
            raise ActionContractError("mouse button must be left, middle or right")
        if kind in {"press_key", "press_keys", "set_keys"}:
            keys = action.get("keys", ())
            if kind == "press_key":
                keys = [action.get("key")]
            elif isinstance(keys, str):
                keys = split_keys(keys)
            if not isinstance(keys, (list, tuple)):
                raise ActionContractError(f"{kind} keys must be a list")
            normalized_keys = [normalize_key(key) for key in keys]
            check_keys(normalized_keys)
            if kind in {"press_key", "press_keys"} and not normalized_keys:
                raise ActionContractError(f"{kind} requires at least one key")
            if len(set(normalized_keys)) > max_simultaneous_keys:
                raise ActionContractError("action exceeds maximum simultaneous keys")
        if kind == "type":
            text = action.get("text")
            if not isinstance(text, str) or not text:
                raise ActionContractError("type requires non-empty text")
            if permitted is not None and any(normalize_key(char) not in permitted for char in text):
                raise ActionContractError("typed text contains keys outside documented controls")
            if "press_enter" in action and not isinstance(action["press_enter"], bool):
                raise ActionContractError("press_enter must be boolean")
        if kind == "scroll":
            for name in ("delta_x", "delta_y"):
                value = action.get(name, 0)
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
                    raise ActionContractError(f"{name} must be finite")
        for key in ("duration",):
            if key in action:
                check_duration(action[key])
        coordinate_names = ("x", "y", "x1", "y1", "x2", "y2", "from_x", "from_y")
        for coordinate in coordinate_names:
            if coordinate in action:
                value = action[coordinate]
                if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
                    raise ActionContractError(f"{coordinate} must be finite")
                if coordinate.startswith("x") and not 0 <= float(value) < width:
                    raise ActionContractError(f"{coordinate} outside viewport")
                if coordinate.startswith("y") and not 0 <= float(value) < height:
                    raise ActionContractError(f"{coordinate} outside viewport")
        result = dict(action)
        if kind == "press_key":
            result["key"] = normalize_key(action["key"])
        elif kind in {"press_keys", "set_keys"}:
            keys = action.get("keys", ())
            result["keys"] = ([normalize_key(key) for key in split_keys(keys)]
                               if isinstance(keys, str) else [normalize_key(key) for key in keys])
        return result

    def check_keys(keys: Iterable[str | None]) -> None:
        keys = list(keys)
        if any(not key for key in keys):
            raise ActionContractError("keyboard action contains an empty or invalid key")
        normalized = list(keys)
        if any(key not in PLAYWRIGHT_KEYS for key in normalized):
            raise ActionContractError("action contains an unsupported keyboard input")
        if permitted is not None and any(key not in permitted for key in normalized):
            raise ActionContractError("action contains a key outside documented controls")
        if len(set(normalized)) > max_simultaneous_keys:
            raise ActionContractError("action exceeds maximum simultaneous keys")

    def check_duration(value: Any) -> None:
        if (isinstance(value, bool) or not isinstance(value, (int, float)) or
                not math.isfinite(float(value)) or not 0 <= float(value) <= MAX_ACTION_DURATION_S):
            raise ActionContractError(f"duration must be finite and in [0, {MAX_ACTION_DURATION_S:g}]")

    return ActionPlan([validate_one(action) for action in plan.actions])


@dataclass(slots=True)
class ActionPlan:
    """One or more canonical actions executed in order."""

    actions: list[Action] = field(default_factory=list)

    @classmethod
    def empty(cls) -> ActionPlan:
        return cls()


@dataclass(frozen=True, slots=True)
class CompiledActionProgram:
    """Validated, bounded sequence of canonical input actions."""

    source: str
    actions: tuple[Action, ...]
    duration_s: float
    coordinate_sensitive: bool
    scene_dependent: bool
    max_observation_age_s: float


@dataclass(frozen=True, slots=True)
class ActionContract:
    """Prompt, schema, and validation constraints for one harness."""

    max_actions: int = 1
    duration_policy: DurationPolicy = "default"
    # Whether the agent may end the episode with REPORT_ACTION.
    report: bool = False
    # Whether `note` is a required one-sentence note kept in history (NOTE_RULE).
    note: bool = False
    # Whether the call carries review `notes` (see NOTES_RULE).
    notes: bool = False
    # Optional provider-neutral structured response schema. When supplied, the model
    # returns this object directly as tool arguments rather than embedding JSON in note.
    structured_schema: Mapping[str, Any] | None = None
    structured_name: str | None = None

    def __post_init__(self) -> None:
        if self.max_actions <= 0:
            raise ValueError("max_actions must be greater than zero")
        if self.duration_policy not in {"default", "optional", "required"}:
            raise ValueError(f"unsupported duration policy: {self.duration_policy}")
        if self.notes and self.max_actions != 1:
            raise ValueError("review notes need a one-action call")

    def normalize(self, raw: object) -> ActionPlan:
        """Normalize one action, an action list, or an ActionPlan."""
        if raw is None:
            return ActionPlan.empty()
        if isinstance(raw, ActionPlan):
            actions = raw.actions
        elif isinstance(raw, Mapping) and "actions" in raw:
            nested = raw.get("actions")
            if not isinstance(nested, (list, tuple)):
                raise ActionContractError("actions must be a list")
            actions = list(nested)
        elif isinstance(raw, Mapping):
            actions = [raw]
        elif isinstance(raw, (list, tuple)):
            actions = list(raw)
        else:
            raise ActionContractError("action output must be an object or list")

        if len(actions) > self.max_actions:
            raise ActionContractError(
                f"expected at most {self.max_actions} actions, received {len(actions)}"
            )

        normalized: list[Action] = []
        for index, item in enumerate(actions):
            if not isinstance(item, Mapping):
                raise ActionContractError(f"action {index} must be an object")
            action = dict(item)
            # Why the model took the action: a note, not part of what is executed, except
            # that a report's note is the report.
            note = action.pop("note", None)
            action_type = str(action.get("action") or "").strip().lower()
            if self.report and action_type == REPORT_ACTION:
                if len(actions) != 1:
                    raise ActionContractError(f"{REPORT_ACTION} must be the only action")
                normalized.append({"action": REPORT_ACTION, "reason": str(note or "").strip()})
                continue
            if action_type not in CANONICAL_ACTIONS:
                raise ActionContractError(
                    f"action {index} has unsupported type: {action_type or '(missing)'}"
                )
            action["action"] = action_type
            if self.duration_policy == "required" and "duration" not in action:
                raise ActionContractError(f"action {index} requires duration")
            if "duration" in action:
                duration = action["duration"]
                if isinstance(duration, bool) or not isinstance(duration, (int, float)):
                    raise ActionContractError(f"action {index} duration must be a number")
                if float(duration) < 0:
                    raise ActionContractError(f"action {index} duration must be non-negative")
                action["duration"] = min(float(duration), MAX_ACTION_DURATION_S)
                if self.duration_policy == "default":
                    action.pop("duration")
            normalized.append(action)
        return ActionPlan(normalized)

    def instructions(self) -> str:
        """Return the model-facing part of this contract."""
        if self.structured_schema is not None:
            return "Return exactly one response matching the required structured response schema."
        cardinality = (
            "Return exactly one action."
            if self.max_actions == 1
            else f"Return a list containing at most {self.max_actions} actions in execution order."
        )
        duration = {
            "default": f"Do not provide duration: {OMITTED_DURATION}",
            "optional": (
                f"Duration is optional, in seconds, at most {MAX_ACTION_DURATION_S:g}. "
                f"Without a duration, {OMITTED_DURATION}"
            ),
            "required": (
                "Every action must include a non-negative duration in seconds, no greater "
                f"than {MAX_ACTION_DURATION_S:g}."
            ),
        }[self.duration_policy]
        report = f"\n{REPORT_RULE}" if self.report else ""
        note = f"\n{NOTE_RULE}" if self.note else ""
        notes = f"\n{NOTES_RULE}" if self.notes else ""
        keyboard = (
            "\npress_keys presses its keys simultaneously, then releases them; repeated key "
            "names do not create repeated taps. set_keys keeps its keys held until another "
            "keyboard action changes them; empty keys releases them. wait advances time "
            "without releasing held keys."
        )
        return f"{cardinality}\n{duration}{keyboard}{report}{note}{notes}"

    def schema(self, action_schema: Mapping[str, Any]) -> dict[str, Any]:
        """Wrap one canonical action schema with this contract's cardinality."""
        if self.structured_schema is not None:
            return _copy_schema(self.structured_schema)
        item_schema = _copy_schema(action_schema)
        properties = item_schema.get("properties")
        if isinstance(properties, dict) and isinstance(properties.get("duration"), dict):
            properties["duration"]["maximum"] = MAX_ACTION_DURATION_S
        if self.duration_policy == "default" and isinstance(properties, dict):
            properties.pop("duration", None)
        if self.report and isinstance(properties, dict) and isinstance(properties.get("action"), dict):
            properties["action"]["enum"] = [*properties["action"].get("enum", []), REPORT_ACTION]
        if self.notes and isinstance(properties, dict):
            properties["notes"] = {"type": "string", "description": "Review steps only: your rewritten notes."}
        required = list(item_schema.get("required") or [])
        if (self.note or self.report) and isinstance(properties, dict):
            meanings = ["One short sentence: why this action."] if self.note else []
            if self.report:
                meanings.append(f"For {REPORT_ACTION}: exactly what you saw - the control or screen "
                                "problem, what you did, what you expected and what happened.")
            properties["note"] = {"type": "string", "description": " ".join(meanings)}
            if self.note and "note" not in required:
                required.append("note")
        if self.duration_policy == "required" and "duration" not in required:
            required.append("duration")
        item_schema["required"] = required

        if self.max_actions == 1:
            return item_schema
        return {
            "type": "object",
            "properties": {
                "actions": {
                    "type": "array",
                    "items": item_schema,
                    "minItems": 1,
                    "maxItems": self.max_actions,
                }
            },
            "required": ["actions"],
            "additionalProperties": False,
        }


def flatten_action_payload(raw: object) -> list[Action]:
    """Extract raw action objects without applying a contract."""
    if isinstance(raw, Mapping) and isinstance(raw.get("actions"), (list, tuple)):
        return [dict(item) for item in raw["actions"] if isinstance(item, Mapping)]
    if isinstance(raw, Mapping):
        return [dict(raw)]
    if isinstance(raw, Iterable) and not isinstance(raw, (str, bytes, bytearray)):
        return [dict(item) for item in raw if isinstance(item, Mapping)]
    return []


def _copy_schema(value: Mapping[str, Any]) -> dict[str, Any]:
    copied: dict[str, Any] = {}
    for key, item in value.items():
        if isinstance(item, Mapping):
            copied[str(key)] = _copy_schema(item)
        elif isinstance(item, list):
            copied[str(key)] = [
                _copy_schema(element) if isinstance(element, Mapping) else element
                for element in item
            ]
        else:
            copied[str(key)] = item
    return copied


__all__ = [
    "ACTION_OPTIONS",
    "Action",
    "ActionContract",
    "ActionContractError",
    "ActionPlan",
    "CANONICAL_ACTIONS",
    "DEFAULT_ACTION_DURATION",
    "DurationPolicy",
    "KEY_ACTIONS",
    "KEY_ALIASES",
    "MAX_ACTION_DURATION_S",
    "MOUSE_ACTIONS",
    "MOUSE_BUTTONS",
    "PLAYWRIGHT_KEYS",
    "REPORT_ACTION",
    "NOTE_RULE",
    "NOTES_MAX_WORDS",
    "NOTES_RULE",
    "REPORT_RULE",
    "TAP_DURATION_S",
    "flatten_action_payload",
    "normalize_key",
    "split_keys",
]
