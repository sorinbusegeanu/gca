"""V2 strategic script contract, library and small priority queue."""

from __future__ import annotations

from collections import deque
from copy import deepcopy
from dataclasses import dataclass
import hashlib
import json
import math
import re
from typing import Any, Mapping

from harnesses.actions import PLAYWRIGHT_KEYS, normalize_key


DEFAULT_STRATEGIC_MAX_SCRIPTS = 30
DEFAULT_STRATEGIC_MAX_WORDS = 50


_STEP_SCHEMA = {
    "type": "object",
    "properties": {
        "keys": {"type": "array", "items": {"type": "string", "minLength": 1},
                 "uniqueItems": True},
        "mouse_buttons": {"type": "array", "items": {
            "type": "string", "enum": ["left", "middle", "right"]},
            "uniqueItems": True},
        "mouse_position": {"anyOf": [
            {"type": "null"}, {"type": "array", "items": {"type": "number",
                "minimum": 0, "maximum": 1}, "minItems": 2, "maxItems": 2}]},
        "wheel": {"type": "integer"},
        "duration_ms": {"type": "integer", "minimum": 1, "maximum": 10000},
    },
    "required": ["keys", "mouse_buttons", "mouse_position", "wheel", "duration_ms"],
    "additionalProperties": False,
}

GAMEPLAY_SCRIPT_SCHEMA = {
    "type": "object",
    "properties": {
        "script_id": {"type": "string", "minLength": 1, "maxLength": 128,
                      "pattern": "^[A-Za-z0-9][A-Za-z0-9_.:-]*$"},
        "steps": {"type": "array", "minItems": 1, "maxItems": 200,
                   "items": _STEP_SCHEMA},
    },
    "required": ["script_id", "steps"],
    "additionalProperties": False,
}

_STRATEGIC_NEW_SCRIPT_SCHEMA = {
    **GAMEPLAY_SCRIPT_SCHEMA,
    "properties": {
        **GAMEPLAY_SCRIPT_SCHEMA["properties"],
        "steps": {**GAMEPLAY_SCRIPT_SCHEMA["properties"]["steps"], "maxItems": 4},
    },
}

SCRIPT_LIBRARY_SCHEMA = {
    **GAMEPLAY_SCRIPT_SCHEMA,
    "properties": {**GAMEPLAY_SCRIPT_SCHEMA["properties"],
        "description": {"type": "string", "minLength": 1}},
}

STRATEGIC_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "recommended_script_ids": {"type": "array", "items": {"type": "string",
            "minLength": 1}, "uniqueItems": True, "maxItems": 5},
        "lifecycle_recommendations": {"type": "object", "properties": {
            "start": {"type": "array", "items": {"type": "string", "minLength": 1},
                      "uniqueItems": True, "maxItems": 2},
            "restart": {"type": "array", "items": {"type": "string", "minLength": 1},
                        "uniqueItems": True, "maxItems": 2}}, "required": ["start", "restart"],
            "additionalProperties": False},
        "new_scripts": {"type": "array", "items": _STRATEGIC_NEW_SCRIPT_SCHEMA,
                        "maxItems": 30},
        "findings": {"type": "string",
            "pattern": r"^\s*(?:\S+(?:\s+\S+){0,49})?\s*$"},
    },
    "required": ["recommended_script_ids", "lifecycle_recommendations",
                 "new_scripts", "findings"],
    "additionalProperties": False,
}


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value))


def strategic_response_schema(*, max_scripts: int = DEFAULT_STRATEGIC_MAX_SCRIPTS,
                              max_words: int = DEFAULT_STRATEGIC_MAX_WORDS) -> dict[str, Any]:
    """Return a response schema bounded by the active CLI output limits."""
    if (not isinstance(max_scripts, int) or isinstance(max_scripts, bool) or max_scripts < 0 or
            not isinstance(max_words, int) or isinstance(max_words, bool) or max_words < 0):
        raise ValueError("strategic response limits must be non-negative integers")
    schema = deepcopy(STRATEGIC_RESPONSE_SCHEMA)
    schema["properties"]["new_scripts"]["maxItems"] = max_scripts
    schema["properties"]["findings"]["pattern"] = (
        r"^\s*$" if max_words == 0 else
        rf"^\s*(?:\S+(?:\s+\S+){{0,{max_words - 1}}})?\s*$")
    return schema


def describe_script_steps(steps: list[dict[str, Any]]) -> str:
    """Build compact executable notation from normalized timed steps."""
    descriptions: list[str] = []
    button_names = {"left": "LMB", "middle": "MMB", "right": "RMB"}
    for step in steps:
        parts = []
        keys = list(step["keys"])
        if keys:
            parts.extend(keys)
        buttons = list(step["mouse_buttons"])
        position = step["mouse_position"]
        if buttons:
            button_text = "+".join(button_names[button] for button in buttons)
            if position is not None:
                button_text += f"({position[0]:g},{position[1]:g})"
            parts.append(button_text)
        elif position is not None:
            parts.append(f"move({position[0]:g},{position[1]:g})")
        if step["wheel"]:
            parts.append(f"wheel({step['wheel']:+d})")
        action = "+".join(parts) if parts else "idle"
        descriptions.append(f"{action} {step['duration_ms']}ms")
    return "; ".join(descriptions)


def format_execution_history(history: list[Mapping[str, Any]]) -> str:
    """Group adjacent runs of the same script while keeping per-run evidence compact."""
    groups: list[list[Mapping[str, Any]]] = []
    for row in history:
        script_id = str(row.get("script_id") or "unknown")
        if groups and str(groups[-1][-1].get("script_id") or "unknown") == script_id:
            groups[-1].append(row)
        else:
            groups.append([row])
    rendered = []
    for group in groups:
        times = ",".join(str(float(row.get("t", 0.0))) for row in group)
        accepted = ",".join("Y" if row.get("accepted") is True else "N" for row in group)
        physical = ",".join(str(row.get("physical_execution_status") or "unverified")
                            for row in group)
        changes = ",".join(
            f"{float(row['visual_response']):g}" if _is_number(row.get("visual_response")) else "-"
            for row in group)
        rendered.append(f"{group[0].get('script_id') or 'unknown'} n={len(group)} "
            f"t={times} accepted={accepted} physical={physical} pixel_change={changes}")
    return "\n".join(rendered) if rendered else "None"


def limit_findings_words(text: str, max_words: int = 50) -> str:
    """Keep prior findings bounded, marking truncation inside the word budget."""
    words = str(text or "").split()
    if len(words) <= max_words:
        return " ".join(words)
    if max_words <= 0:
        return ""
    return " ".join([*words[:max_words - 1], "…"])


def expire_position_specific_findings(text: str, max_words: int = 50) -> str:
    """Drop stale spatial statements while retaining durable gameplay knowledge."""
    location_terms = re.compile(
        r"\b(?:coordinates?|(?:x|y)\s*=\s*\d+|"
        r"(?:at|near|toward|towards|target(?:ing)?)\s+(?:the\s+)?"
        r"(?:(?:upper|lower)-)?(?:left|right|top|bottom|center|centre|corner)|"
        r"(?:upper|lower)-(?:left|right))\b",
        re.IGNORECASE)
    durable = []
    memory = str(text or "")
    headings = r"(?:OBSERVED|HYPOTHESIS|UNRESOLVED|MECHANICS|EFFECTIVE|INEFFECTIVE|OBJECTIVE)"
    has_sections = re.search(rf"\b{headings}:", memory, re.IGNORECASE) is not None
    sections = (re.split(rf"(?=\b{headings}:)", memory, flags=re.IGNORECASE)
        if has_sections else re.split(r"(?<=[.!?])\s+", memory))
    for line in sections:
        if not line.strip() or location_terms.search(line):
            continue
        durable.append(line.strip())
    return limit_findings_words(" ".join(durable), max_words)


def select_strategic_script_catalogue(
        scripts: Mapping[str, Mapping[str, Any]], *,
        lifecycle_ids: list[str] | set[str] | tuple[str, ...] = (),
        recently_executed_ids: list[str] | tuple[str, ...] = (),
        recommended_ids: list[str] | tuple[str, ...] = (),
        newly_registered_ids: list[str] | tuple[str, ...] = (),
        limit: int = 30) -> list[dict[str, str]]:
    """Select a bounded catalogue, preserving high-value context before diverse seeds."""
    if limit <= 0:
        return []
    selected: list[str] = []
    seen: set[str] = set()
    lifecycle_values = (sorted(lifecycle_ids) if isinstance(lifecycle_ids, set)
                        else lifecycle_ids)
    lifecycle = list(dict.fromkeys(str(value) for value in lifecycle_values))

    def add(script_id: Any) -> None:
        value = str(script_id)
        if value in scripts and value not in seen and len(selected) < limit:
            selected.append(value)
            seen.add(value)

    category_budgets = (round(limit * 0.27), round(limit * 0.20),
                        round(limit * 0.20), round(limit * 0.20))
    for group, budget in zip((lifecycle, recently_executed_ids,
                              recommended_ids, newly_registered_ids), category_budgets):
        accepted = 0
        for script_id in group:
            before = len(selected)
            add(script_id)
            if len(selected) > before:
                accepted += 1
            if accepted >= max(1, budget):
                break

    lifecycle_set = set(lifecycle)
    remaining = [(str(script_id), script) for script_id, script in scripts.items()
                 if str(script_id) not in seen and str(script_id) not in lifecycle_set]

    def signature(script: Mapping[str, Any]) -> tuple[Any, ...]:
        steps = script.get("steps") or []
        if not steps:
            return ("empty",)
        step = steps[0]
        position = step.get("mouse_position")
        region = (tuple(round(float(value), 1) for value in position)
                  if position is not None else None)
        duration_band = int(step.get("duration_ms", 0)) // 250
        return (tuple(step.get("keys") or ()), tuple(step.get("mouse_buttons") or ()),
            region, bool(step.get("wheel")), duration_band)

    signatures = set()
    for script_id, script in remaining:
        action_signature = signature(script)
        if action_signature not in signatures:
            add(script_id)
            signatures.add(action_signature)
    for script_id, _script in remaining:
        add(script_id)

    return [{"script_id": script_id,
             "description": describe_script_steps(scripts[script_id]["steps"])}
            for script_id in selected]


def validate_script(script: Any, *, allowed_keys: set[str], allow_mouse: bool) -> dict[str, Any]:
    if (not isinstance(script, Mapping) or
            set(script) not in ({"script_id", "steps"}, {"script_id", "description", "steps"})):
        raise ValueError("script must contain script_id and steps, with optional description")
    if "description" in script and (not isinstance(script["description"], str) or
            not script["description"].strip()):
        raise ValueError("description must be a non-empty string")
    script_id = script["script_id"]
    if (not isinstance(script_id, str) or not script_id or len(script_id) > 128 or
            not script_id[0].isalnum() or any(not (c.isalnum() or c in "_.:-") for c in script_id)):
        raise ValueError("invalid script_id")
    steps = script["steps"]
    if not isinstance(steps, list) or not 1 <= len(steps) <= 200:
        raise ValueError("steps must contain 1 to 200 input actions")
    clean_steps = []
    for index, step in enumerate(steps):
        if not isinstance(step, Mapping) or set(step) != {
                "keys", "mouse_buttons", "mouse_position", "wheel", "duration_ms"}:
            raise ValueError(f"step {index} must contain exactly keys, mouse_buttons, mouse_position, wheel and duration_ms")
        keys, buttons = step["keys"], step["mouse_buttons"]
        if (not isinstance(keys, list) or any(not isinstance(key, str) for key in keys) or
                len(set(keys)) != len(keys)):
            raise ValueError(f"invalid keys in step {index}")
        normalized = [normalize_key(key) for key in keys]
        if any(key not in PLAYWRIGHT_KEYS for key in normalized):
            bad = next(key for key in normalized if key not in PLAYWRIGHT_KEYS)
            raise ValueError(f"unsupported key: {bad}")
        if any(key not in allowed_keys for key in normalized):
            bad = next(key for key in normalized if key not in allowed_keys)
            raise ValueError(f"unsupported key: {bad}")
        if (not isinstance(buttons, list) or any(button not in {"left", "middle", "right"}
                                                   for button in buttons) or
                len(set(buttons)) != len(buttons)):
            raise ValueError(f"invalid mouse_buttons in step {index}")
        if buttons and not allow_mouse:
            raise ValueError("mouse buttons are not supported by this game")
        position = step["mouse_position"]
        if position is not None and (not isinstance(position, list) or len(position) != 2 or
                any(not _is_number(value) or not 0 <= float(value) <= 1 for value in position)):
            raise ValueError(f"invalid normalized mouse_position in step {index}")
        if position is not None and not allow_mouse:
            raise ValueError("mouse movement is not supported by this game")
        wheel = step["wheel"]
        if not isinstance(wheel, int) or isinstance(wheel, bool):
            raise ValueError(f"wheel must be an integer in step {index}")
        if wheel and not allow_mouse:
            raise ValueError("scrolling is not supported by this game")
        if wheel and (normalized or buttons):
            raise ValueError("GGA cannot combine scrolling with held keyboard or mouse buttons")
        duration = step["duration_ms"]
        if not isinstance(duration, int) or isinstance(duration, bool) or not 1 <= duration <= 10000:
            raise ValueError(f"duration_ms must be an integer from 1 to 10000 in step {index}")
        clean_steps.append({"keys": normalized, "mouse_buttons": list(buttons),
            "mouse_position": (None if position is None else [float(position[0]), float(position[1])]),
            "wheel": wheel, "duration_ms": duration})
    # Always derive catalogue text from the normalized executable steps. A supplied
    # description is metadata only and is replaced if it no longer matches them.
    return {"script_id": script_id, "description": describe_script_steps(clean_steps),
            "steps": clean_steps}


@dataclass
class ResponseValidation:
    recommended_script_ids: list[str]
    lifecycle_recommendations: dict[str, list[str]]
    registered_scripts: list[dict[str, Any]]
    rejected_scripts: dict[str, str]
    rejected_recommendations: list[str]
    findings: str


class ScriptLibrary:
    def __init__(self, *, allowed_keys: set[str], allow_mouse: bool):
        self.allowed_keys = set(allowed_keys)
        self.allow_mouse = bool(allow_mouse)
        self.scripts: dict[str, dict[str, Any]] = {}

    def register(self, script: Any) -> dict[str, Any]:
        valid = validate_script(script, allowed_keys=self.allowed_keys,
                                allow_mouse=self.allow_mouse)
        if valid["script_id"] in self.scripts:
            raise ValueError(f"script_id already exists: {valid['script_id']}")
        self.scripts[valid["script_id"]] = valid
        return valid

    def register_cpu_script(self, script: Any) -> dict[str, Any]:
        """Store deterministic CPU/library entries idempotently."""
        valid = validate_script(script, allowed_keys=self.allowed_keys,
                                allow_mouse=self.allow_mouse)
        existing = self.scripts.get(valid["script_id"])
        if existing is not None:
            return existing
        self.scripts[valid["script_id"]] = valid
        return valid

    def validate_response(self, response: Any, *,
                          max_new_scripts: int = DEFAULT_STRATEGIC_MAX_SCRIPTS,
                          max_findings_words: int = DEFAULT_STRATEGIC_MAX_WORDS
                          ) -> ResponseValidation:
        return validate_response(response, self, max_new_scripts=max_new_scripts,
                                 max_findings_words=max_findings_words)


def validate_response(response: Any, library: ScriptLibrary, *,
                      max_new_scripts: int = DEFAULT_STRATEGIC_MAX_SCRIPTS,
                      max_findings_words: int = DEFAULT_STRATEGIC_MAX_WORDS
                      ) -> ResponseValidation:
    if not isinstance(response, Mapping) or set(response) != {
            "recommended_script_ids", "lifecycle_recommendations", "new_scripts", "findings"}:
        raise ValueError("strategic response must contain exactly recommended_script_ids, lifecycle_recommendations, new_scripts and findings")
    recommendations, new_scripts, findings = (response["recommended_script_ids"],
        response["new_scripts"], response["findings"])
    lifecycle = response["lifecycle_recommendations"]
    if (not isinstance(lifecycle, Mapping) or set(lifecycle) != {"start", "restart"} or
            any(not isinstance(lifecycle[k], list) or
                any(not isinstance(item, str) or not item for item in lifecycle[k]) or
                len(set(lifecycle[k])) != len(lifecycle[k]) for k in ("start", "restart"))):
        raise ValueError("lifecycle_recommendations must contain unique start and restart script ID arrays")
    if (not isinstance(recommendations, list) or any(not isinstance(item, str) or not item
            for item in recommendations) or len(set(recommendations)) != len(recommendations)):
        raise ValueError("recommended_script_ids must be unique non-empty strings")
    if not isinstance(new_scripts, list) or not isinstance(findings, str):
        raise ValueError("new_scripts must be an array and findings must be a string")
    if len(recommendations) > 5:
        raise ValueError("recommended_script_ids may contain at most 5 existing gameplay scripts")
    if len(lifecycle["start"]) > 2:
        raise ValueError("lifecycle_recommendations.start may contain at most 2 start scripts")
    if len(lifecycle["restart"]) > 2:
        raise ValueError("lifecycle_recommendations.restart may contain at most 2 restart scripts")
    if (not isinstance(max_new_scripts, int) or isinstance(max_new_scripts, bool) or
            max_new_scripts < 0 or not isinstance(max_findings_words, int) or
            isinstance(max_findings_words, bool) or max_findings_words < 0):
        raise ValueError("strategic response limits must be non-negative integers")
    if len(new_scripts) > max_new_scripts:
        raise ValueError(f"new_scripts may contain at most {max_new_scripts} new scripts")
    if len(findings.split()) > max_findings_words:
        raise ValueError(f"findings may contain at most {max_findings_words} words")
    for index, candidate in enumerate(new_scripts):
        if isinstance(candidate, Mapping) and isinstance(candidate.get("steps"), list) and len(
                candidate["steps"]) > 4:
            raise ValueError(f"new_scripts item {index} may contain at most 4 steps")
    registered, rejected = [], {}
    response_ids: set[str] = set()
    for index, candidate in enumerate(new_scripts):
        candidate_id = (str(candidate.get("script_id", f"<item-{index}>"))
                        if isinstance(candidate, Mapping) else f"<item-{index}>")
        try:
            valid = validate_script(candidate, allowed_keys=library.allowed_keys,
                                    allow_mouse=library.allow_mouse)
            candidate_id = valid["script_id"]
            if candidate_id in response_ids:
                raise ValueError(f"duplicate script_id in response: {candidate_id}")
            response_ids.add(candidate_id)
            if candidate_id in library.scripts:
                raise ValueError(f"script_id already exists: {candidate_id}")
            library.scripts[candidate_id] = valid
            registered.append(valid)
        except (ValueError, TypeError) as exc:
            rejected[candidate_id] = str(exc)
    valid_recommendations = [item for item in recommendations if item in library.scripts]
    rejected_recommendations = [item for item in recommendations if item not in library.scripts]
    valid_lifecycle = {kind: [item for item in lifecycle[kind] if item in library.scripts]
                       for kind in ("start", "restart")}
    for kind in ("start", "restart"):
        rejected_recommendations.extend(item for item in lifecycle[kind]
                                        if item not in library.scripts)
    return ResponseValidation(valid_recommendations, valid_lifecycle, registered, rejected,
                              rejected_recommendations, findings)


class ScriptPriorityQueue:
    """FIFO queue whose pending contents are replaced by each valid response."""

    def __init__(self):
        self._items: deque[str] = deque()

    def replace(self, script_ids: list[str]) -> None:
        self._items = deque(dict.fromkeys(str(script_id) for script_id in script_ids))

    def pop_next(self) -> str | None:
        return self._items.popleft() if self._items else None

    def __bool__(self) -> bool:
        return bool(self._items)

    def __iter__(self):
        return iter(self._items)


def cpu_arm_script_id(arm: tuple[Any, ...]) -> str:
    digest = hashlib.sha1(repr(arm).encode("utf-8")).hexdigest()[:12]
    return f"cpu-{arm[0]}-{digest}"


def cpu_arm_to_script(arm: tuple[Any, ...]) -> dict[str, Any]:
    kind = str(arm[0])
    keys: list[str] = []
    buttons: list[str] = []
    position = None
    if kind == "keys":
        keys = [str(key) for key in arm[1]]
    elif kind in {"click", "fire", "firekey"}:
        position = [float(arm[1][0]), float(arm[1][1])]
        buttons = ["left"]
        if kind == "firekey":
            keys = [str(arm[1][2])]
    step = {"keys": keys, "mouse_buttons": buttons, "mouse_position": position,
            "wheel": 0, "duration_ms": 200 if kind != "click" else 50}
    return {"script_id": cpu_arm_script_id(arm), "steps": [step]}


def script_step_to_action(step: Mapping[str, Any], *, viewport: tuple[int, int]) -> dict[str, Any]:
    width, height = viewport
    position = step.get("mouse_position")
    native = {"keys": list(step.get("keys", ())),
        "buttons": list(step.get("mouse_buttons", ())), "wheel": int(step.get("wheel", 0)),
        "duration_ms": int(step["duration_ms"])}
    endpoint = None
    if position is not None:
        endpoint = (min(width - 1, max(0, round(float(position[0]) * width))),
                    min(height - 1, max(0, round(float(position[1]) * height))))
        native.update(x=endpoint[0], y=endpoint[1])
    action = {"action": "gamescaling_chunk", "steps": [native],
        "release_at_end": False, "gamescaling_native": True}
    if endpoint is not None:
        action["mouse_endpoint"] = endpoint
    return action


def action_to_script(action: Mapping[str, Any], *, script_id: str,
                     viewport: tuple[int, int]) -> dict[str, Any] | None:
    """Translate a NotebookExplorer action to the canonical library contract."""
    kind = str(action.get("action", ""))
    if kind == "wait":
        step = {"keys": [], "mouse_buttons": [], "mouse_position": None, "wheel": 0,
                "duration_ms": max(1, round(float(action.get("duration", 0.2)) * 1000))}
    elif kind in {"press_key", "press_keys", "set_keys"}:
        keys = ([action["key"]] if kind == "press_key" else action.get("keys", ()))
        if isinstance(keys, str):
            keys = [keys]
        step = {"keys": list(keys), "mouse_buttons": [], "mouse_position": None, "wheel": 0,
                "duration_ms": max(1, round(float(action.get("duration", 0.2)) * 1000))}
    elif kind in {"click", "click_hold"}:
        width, height = viewport
        step = {"keys": [], "mouse_buttons": [str(action.get("button") or "left")],
            "mouse_position": [float(action.get("x", width / 2)) / max(1, width),
                               float(action.get("y", height / 2)) / max(1, height)],
            "wheel": 0, "duration_ms": max(1, round(float(action.get("duration", 0.05)) * 1000))}
    elif kind == "gamescaling_chunk":
        width, height = viewport
        steps = []
        for item in action.get("steps", ()):
            point = None
            if _is_number(item.get("x")) and _is_number(item.get("y")):
                point = [float(item["x"]) / max(1, width), float(item["y"]) / max(1, height)]
            steps.append({"keys": list(item.get("keys", ())),
                "mouse_buttons": list(item.get("buttons", ())), "mouse_position": point,
                "wheel": int(item.get("wheel", 0)),
                "duration_ms": int(item.get("duration_ms", 33))})
        return {"script_id": script_id, "steps": steps} if steps else None
    else:
        return None
    return {"script_id": script_id, "steps": [step]}
