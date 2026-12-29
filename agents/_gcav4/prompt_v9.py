"""V9 strategic prompt and minimal incremental response contract."""
from copy import deepcopy
from math import isfinite
import re

from .perception import COLOURS, SHAPES, SIZES


def _object(properties, *, required=(), additional=False):
    return {"type": "object", "properties": properties, "required": list(required),
            "additionalProperties": additional}


def _text(limit):
    return {"type": "string", "maxLength": limit}


def _value_schema():
    return {"anyOf": [{"type": "number"}, {"type": "null"}]}


TARGET_PROPERTIES = {"colour": {"enum": [*COLOURS, None]},
    "shape": {"enum": [*SHAPES, None]}, "size": {"enum": [*SIZES, None]},
    }
OBJECT = _object({"id": _text(80), **TARGET_PROPERTIES,
    "behaviour": {"enum": ["approach", "collect", "avoid", "attack", "interact"]},
    "priority": {"type": "number", "minimum": 0, "maximum": 1},
    "effect": {"type": "object", "additionalProperties": {
        "enum": ["increase", "decrease", "maintain"]}},
    "remove": {"type": "boolean"}}, required=("id",))
FAILURE = _object({"description": _text(180), "observed": {"type": "boolean"}},
    required=("description", "observed"))
PLAYER = _object(TARGET_PROPERTIES, additional=False)
SCHEMA = _object({"player": PLAYER,
    "objects": {"type": "array", "items": OBJECT, "maxItems": 48},
    "measurements": {"type": "object", "additionalProperties": _value_schema()},
    "memory": {"type": "array", "items": _text(1200), "maxItems": 32},
    "gameplay_failures": {"type": "array", "items": FAILURE, "maxItems": 8}},
    required=("measurements",))

SYSTEM = """You are the strategic planner of a generalist gaming agent.
Maximize game score.

Identify the controlled player using visual appearance and
movement across screenshots. Keep player descriptors consistent
with strategic memory and correct them when CPU localization
feedback shows a mismatch.

Define each new gameplay object class with a unique ID,
colour, shape, size, behaviour and priority. Use supported
visual descriptor values. Existing classes may be updated by ID.

Associate expected effects with measurable indicators,
for example: "effect": {{"score": "increase"}}.

Evaluate CPU detection results, execution feedback and
objective changes. Correct unsuccessful descriptors and
behaviours. Retain productive strategies.

Report current values for all requested objective indicators
from the newest screenshot. Use null for unreadable values.
Report visible gameplay failures as structured observations.

Return complete definitions for new classes and changed
attributes for existing classes. Preserve omitted attributes
and unchanged definitions. `remove: true` deletes a strategic
class definition. Collected or temporarily invisible instances
do not make their class obsolete.

Store only new, reusable gameplay mechanics and strategic
findings. Keep current scores, health and transient observations
in measurements and execution feedback.

Limit new knowledge to {max_words} words."""

EPISODE_BOOTSTRAP = """Game: {game_name}

Rules:
{game_rules}

Controls:
{available_controls}"""

USER = """Current strategy:
{current_strategy}

Recent measurements:
{measurements}

Execution feedback:
{gameplay_feedback}

Memory:
{memory}

Screenshots are chronological, newest last."""


def _finite_number(value):
    if type(value) not in {int, float}:
        return False
    try:
        return isfinite(value)
    except OverflowError:
        return False


def _matches(value, schema):
    if "anyOf" in schema:
        return any(_matches(value, option) for option in schema["anyOf"])
    if "enum" in schema:
        return any(type(value) is type(option) and value == option for option in schema["enum"])
    kind = schema["type"]
    if kind == "object":
        props = schema.get("properties", {})
        return (isinstance(value, dict) and set(schema.get("required", ())) <= value.keys() and
                (schema.get("additionalProperties", True) or value.keys() <= props.keys()) and
                all(_matches(item, props[key]) for key, item in value.items() if key in props) and
                all(_matches(item, schema["additionalProperties"]) for key, item in value.items()
                    if key not in props and isinstance(schema.get("additionalProperties"), dict)))
    if kind == "array":
        return (isinstance(value, list) and schema.get("minItems", 0) <= len(value) <=
                schema.get("maxItems", float("inf")) and
                ("items" not in schema or all(_matches(item, schema["items"]) for item in value)))
    if kind in {"number", "integer"}:
        return (type(value) in ({int} if kind == "integer" else {int, float}) and
                _finite_number(value) and schema.get("minimum", float("-inf")) <= value <=
                schema.get("maximum", float("inf")))
    if kind == "string":
        return isinstance(value, str) and len(value) <= schema.get("maxLength", 256)
    if kind == "boolean":
        return type(value) is bool
    return kind == "null" and value is None


OBJECT_CLASS_LIMIT = 48


def response_schema(max_words=300):
    """Return the stable V9 four-field response schema."""
    schema = deepcopy(SCHEMA)
    schema["properties"]["objects"]["maxItems"] = OBJECT_CLASS_LIMIT
    schema["properties"]["memory"]["items"]["maxLength"] = max(0, int(max_words)) * 16
    return schema


def validate(answer, keys=(), mouse_buttons=(), *, max_words=300, previous_player=None,
        existing_objects=None, existing_aliases=None, objective_indicators=()):
    del keys, mouse_buttons
    if (not isinstance(answer, dict) or
            set(answer) - {"player", "objects", "measurements", "memory",
                "gameplay_failures"} or
            "measurements" not in answer or not isinstance(answer["measurements"], dict)):
        raise ValueError("V9 response fields or values do not match the contract")
    properties = TARGET_PROPERTIES
    def clean_descriptor(raw):
        if not isinstance(raw, dict):
            return None
        cleaned = {}
        for key, value in raw.items():
            if key in properties and _matches(value, properties[key]):
                cleaned[key] = value
        return cleaned or None

    rejections = []
    prior_descriptor = previous_player.get("identity", {}) if isinstance(
        previous_player, dict) else {}
    prior_descriptor = prior_descriptor if isinstance(prior_descriptor, dict) else {}
    player_raw = answer.get("player")
    player = None
    if isinstance(player_raw, dict):
        invalid = [key for key, value in player_raw.items()
            if key not in properties or not _matches(value, properties.get(key, {}))]
        if invalid:
            rejections.append({"class_id": "player", "attributes": invalid,
                "reason": "unsupported player descriptor attribute"})
        else:
            merged = {**prior_descriptor, **player_raw}
            if all(key in properties and _matches(value, properties[key])
                    for key, value in merged.items()):
                player = merged or None
            else:
                rejections.append({"class_id": "player",
                    "attributes": list(player_raw),
                    "reason": "merged player descriptor is invalid"})
    objects = []
    existing_objects = existing_objects if isinstance(existing_objects, dict) else {}
    existing_aliases = existing_aliases if isinstance(existing_aliases, dict) else {}
    def canonical(identifier):
        seen = set()
        while identifier in existing_aliases and identifier not in seen:
            seen.add(identifier)
            identifier = existing_aliases[identifier]
        return identifier

    def word_count(value):
        encoded = __import__("json").dumps(value, ensure_ascii=False, separators=(",", ":"))
        return len(re.findall(r"[A-Za-z0-9_]+(?:['-][A-Za-z0-9_]+)*", encoded))

    budget = max(0, int(max_words))
    spent = 0
    if player is not None:
        cost = word_count(player_raw)
        if cost <= budget:
            spent += cost
        else:
            rejections.append({"class_id": "player", "attributes": list(player_raw),
                "reason": "strategic word limit exceeded"})
            player = None
    for raw in answer.get("objects", ()) if isinstance(answer.get("objects", ()), list) else ():
        if not isinstance(raw, dict) or not isinstance(raw.get("id"), str) or not raw["id"].strip():
            rejections.append({"class_id": "unknown", "attributes": ["id"],
                "reason": "class ID must be a non-empty string"})
            continue
        requested_id = raw["id"][:80]
        identifier = canonical(requested_id)
        invalid = []
        allowed = {"id", "colour", "shape", "size", "behaviour", "priority",
            "effect", "remove"}
        invalid.extend(key for key in raw if key not in allowed)
        row = {"id": identifier}
        for key in ("colour", "shape", "size"):
            if key in raw:
                if _matches(raw[key], properties[key]):
                    row[key] = raw[key]
                else:
                    invalid.append(key)
        if "behaviour" in raw:
            if _matches(raw["behaviour"], OBJECT["properties"]["behaviour"]):
                row["behaviour"] = raw["behaviour"]
            else:
                invalid.append("behaviour")
        priority = raw.get("priority")
        if "priority" in raw:
            if _matches(priority, OBJECT["properties"]["priority"]):
                row["priority"] = float(priority)
            else:
                invalid.append("priority")
        effect = raw.get("effect")
        if "effect" in raw:
            if isinstance(effect, dict) and all(isinstance(name, str) and name.strip()
                    and isinstance(change, str) and change in {"increase", "decrease", "maintain"}
                    for name, change in effect.items()):
                row["effect"] = {name[:80]: change for name, change in effect.items()}
            else:
                invalid.append("effect")
        if "remove" in raw:
            if type(raw["remove"]) is bool:
                row["remove"] = raw["remove"]
            else:
                invalid.append("remove")
        if invalid:
            rejections.append({"class_id": requested_id, "attributes": sorted(set(invalid)),
                "reason": "unsupported or invalid supplied attribute"})
            continue
        if row.get("remove") is not True and identifier not in existing_objects:
            required = ("colour", "shape", "size", "behaviour", "priority")
            missing = [key for key in required if key not in row]
            if missing:
                rejections.append({"class_id": requested_id, "attributes": missing,
                    "reason": "new class definition is incomplete"})
                continue
        cost = word_count(row)
        if spent + cost > budget:
            rejections.append({"class_id": requested_id, "attributes": list(row),
                "reason": "strategic word limit exceeded"})
            continue
        spent += cost
        objects.append(row)
    measurements = {name: value for name, value in answer["measurements"].items()
        if isinstance(name, str) and
        (value is None or _finite_number(value))}
    for indicator in objective_indicators or ():
        name = indicator.get("name") if isinstance(indicator, dict) else indicator
        if isinstance(name, str) and name.strip():
            measurements.setdefault(name, None)
    memory = []
    words = 0
    for note in answer.get("memory", ()) if isinstance(answer.get("memory", ()), list) else ():
        if not isinstance(note, str):
            continue
        available = max(0, budget - spent - words)
        note = " ".join(note.split()[:available])
        if note:
            memory.append(note[:max(0, int(max_words)) * 16])
            words += len(note.split())
        if words >= max_words:
            break
    result = {"measurements": measurements}
    if player is not None:
        result["player"] = player
    if objects:
        result["objects"] = objects[:48]
    if memory:
        result["memory"] = memory[:32]
    if rejections:
        result["_object_rejections"] = rejections
    failures = []
    for row in answer.get("gameplay_failures", ()) if isinstance(
            answer.get("gameplay_failures", ()), list) else ():
        if (isinstance(row, dict) and isinstance(row.get("description"), str) and
                row["description"].strip() and type(row.get("observed")) is bool):
            failures.append({"description": row["description"].strip()[:180],
                "observed": row["observed"]})
    if failures:
        result["gameplay_failures"] = failures[:8]
    if sum(len(note.split()) for note in result.get("memory", ())) > max_words:
        raise ValueError(f"V9 memory exceeds {max_words} words")
    return result
