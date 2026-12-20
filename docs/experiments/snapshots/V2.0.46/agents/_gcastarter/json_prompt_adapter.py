"""Runtime adapter for the offline evaluator's six-step JSON gameplay prompt."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator

from agents._gamescaling.action import Action, KEY_VOCAB, parse_action
from agents._gamescaling.keymaps import PLAYWRIGHT_TO_TOKEN, TO_PLAYWRIGHT


PROFILE_DIR = Path(__file__).resolve().parent / "prompt_profiles"


def load_gameplay_profile(name: str) -> dict[str, Any]:
    profile = json.loads((PROFILE_DIR / f"gameplay_{name.upper()}.json").read_text(encoding="utf-8"))
    profile["schema"] = json.loads((PROFILE_DIR / profile["schema_file"]).read_text(encoding="utf-8"))
    return profile


def build_gameplay_prompt(
    name: str, *, game_name: str, game_rules: str, controls: str,
) -> str:
    template = str(load_gameplay_profile(name)["prompt_template"])
    return (template.replace("{game_name}", game_name)
            .replace("{game_rules}", game_rules).replace("{controls}", controls))


def schema_for_controls(name: str, allowed_keys: set[str], *, allow_mouse: bool) -> dict[str, Any]:
    schema = deepcopy(load_gameplay_profile(name)["schema"])
    if "steps" in schema["properties"]:
        action_schema = schema["properties"]["steps"]["items"]["properties"]
    else:
        action_schema = schema["properties"]
    key_schema = action_schema["keys"]["items"]
    key_schema["enum"] = sorted(allowed_keys)
    if not allow_mouse:
        schema["properties"].update({"mouse_dx": {"const": 0},
            "mouse_dy": {"const": 0}, "scroll": {"const": 0}})
        action_schema["mouse_buttons"] = {"type": "array", "maxItems": 0}
    return schema


def _key_token(key: str) -> str:
    raw = str(key)
    canonical = PLAYWRIGHT_TO_TOKEN.get(raw, raw)
    if canonical in KEY_VOCAB:
        return canonical
    return next((token for token, value in TO_PLAYWRIGHT.items()
                 if value.casefold() == raw.casefold()), canonical)


def parse_json_action(
    value: Mapping[str, Any], *, allowed_keys: set[str], allow_mouse: bool,
    viewport: tuple[int, int], schema: dict[str, Any] | None = None,
) -> Action:
    """Validate a configured gameplay action and convert it to the shared native chunk."""
    if not isinstance(value, Mapping):
        raise ValueError("JSON action must be an object")
    if schema is None:
        schema = schema_for_controls("D", allowed_keys, allow_mouse=allow_mouse)
    errors = list(Draft202012Validator(schema).iter_errors(value))
    if errors:
        raise ValueError("invalid JSON action: " + "; ".join(error.message for error in errors[:4]))
    width, height = max(1, int(viewport[0])), max(1, int(viewport[1]))
    mouse = (
        float(value.get("mouse_dx", 0)) * 1000.0 / width,
        float(value.get("mouse_dy", 0)) * 1000.0 / height,
        float(value.get("scroll", 0)),
    )
    source_steps = value.get("steps")
    if source_steps is None:
        source_steps = [{"keys": value["keys"], "mouse_buttons": value["mouse_buttons"]}] * 6
    groups: list[list[str]] = []
    for step in source_steps:
        keys = [_key_token(key) for key in step["keys"]]
        buttons = [{"left": "LB", "right": "RB", "middle": "MB"}[button]
                   for button in step["mouse_buttons"]]
        unsupported = [key for key in keys if key not in KEY_VOCAB]
        if unsupported:
            raise ValueError(f"unsupported action keys: {unsupported}")
        groups.append((keys + buttons)[:4])
    x, y, scroll = (int(round(part)) for part in mouse)
    body = f"{x} {y} {scroll} ; " + " ; ".join(" ".join(group) for group in groups)
    return Action(mouse=mouse, steps=groups, parsed=True, body=body)


def history_action_json(action_text: str, *, viewport: tuple[int, int],
                        variant: str = "D") -> str:
    """Represent a confirmed native history chunk in Variant D's JSON protocol."""
    action = parse_action(action_text)
    if not action.parsed:
        return json.dumps({"steps": [{"keys": [], "mouse_buttons": []} for _ in range(6)],
                           "mouse_dx": 0, "mouse_dy": 0, "scroll": 0}, separators=(",", ":"))
    width, height = max(1, int(viewport[0])), max(1, int(viewport[1]))
    buttons = {"LB": "left", "RB": "right", "MB": "middle"}
    steps = [
            {"keys": [TO_PLAYWRIGHT.get(key, key) for key in group if key not in buttons],
             "mouse_buttons": [buttons[key] for key in group if key in buttons]}
            for group in action.steps[:6]
        ]
    value = {
        "steps": steps,
        "mouse_dx": int(round(action.mouse[0] * width / 1000.0)),
        "mouse_dy": int(round(action.mouse[1] * height / 1000.0)),
        "scroll": int(round(action.mouse[2])),
    }
    if str(variant).upper() == "A":
        value = {"keys": list(dict.fromkeys(key for step in steps for key in step["keys"])),
            "mouse_dx": value["mouse_dx"], "mouse_dy": value["mouse_dy"],
            "mouse_buttons": list(dict.fromkeys(button for step in steps
                                                for button in step["mouse_buttons"])),
            "scroll": value["scroll"]}
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
