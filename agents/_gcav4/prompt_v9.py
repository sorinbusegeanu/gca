"""V9 strategic prompt and minimal incremental response contract."""
from copy import deepcopy
from math import isfinite

from .perception import COLOURS, SHAPES, SIZES


def _object(properties, *, required=(), additional=False):
    return {"type": "object", "properties": properties, "required": list(required),
            "additionalProperties": additional}


def _text(limit):
    return {"type": "string", "maxLength": limit}


def _value_schema():
    return {"anyOf": [{"type": "number"}, {"type": "integer"},
        {"type": "string", "maxLength": 300}, {"type": "boolean"},
        {"type": "null"}]}


TARGET_PROPERTIES = {"candidate": _text(80), "colour": {"enum": [*COLOURS, None]},
    "shape": {"enum": [*SHAPES, None]}, "size": {"enum": [*SIZES, None]},
    "bbox": {"type": "array", "items": {"type": "number", "minimum": 0,
        "maximum": 1}, "minItems": 4, "maxItems": 4},
    "fixed_anchor": {"type": "array", "items": {"type": "number", "minimum": 0,
        "maximum": 1}, "minItems": 2, "maxItems": 2}}
OBJECT = _object({"id": _text(80), **TARGET_PROPERTIES,
    "behaviour": {"enum": ["approach", "collect", "avoid", "attack", "interact"]},
    "priority": {"type": "number", "minimum": 0, "maximum": 1},
    "effect": _text(120), "remove": {"type": "boolean"}}, required=("id",))
PLAYER = _object(TARGET_PROPERTIES, additional=False)
SCHEMA = _object({"player": PLAYER,
    "objects": {"type": "array", "items": OBJECT, "maxItems": 48},
    "measurements": {"type": "object", "additionalProperties": _value_schema()},
    "memory": {"type": "array", "items": _text(1200), "maxItems": 32}},
    required=("measurements",))

SYSTEM = """You are the strategic planner of a generalist gaming agent.
Maximize game score.

Identify the player and relevant gameplay objects.
Assign behaviours and priorities to those objects.

Evaluate execution feedback and objective changes.
Revise ineffective behaviours and retain productive ones.

Report visible objective measurements.
Provide new knowledge that improves future gameplay.

Return current measurements and necessary strategic updates.
Omit unchanged information.

Limit new knowledge to {max_words} words."""

EPISODE_BOOTSTRAP = """Game: {game_name}

Rules:
{game_rules}

Controls:
{available_controls}"""

USER = """Current strategy:
{current_strategy}

Visual candidates:
{visual_candidates}

Recent measurements:
{measurements}

Execution feedback:
{gameplay_feedback}

Memory:
{memory}

Screenshots are chronological, newest last."""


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
                schema["maxItems"] and all(_matches(item, schema["items"]) for item in value))
    if kind in {"number", "integer"}:
        return (type(value) in ({int} if kind == "integer" else {int, float}) and
                isfinite(value) and schema.get("minimum", float("-inf")) <= value <=
                schema.get("maximum", float("inf")))
    if kind == "string":
        return isinstance(value, str) and len(value) <= schema.get("maxLength", 256)
    if kind == "boolean":
        return type(value) is bool
    return kind == "null" and value is None


def response_schema(max_words=300):
    """Return the stable V9 four-field response schema."""
    schema = deepcopy(SCHEMA)
    schema["properties"]["memory"]["items"]["maxLength"] = max(0, int(max_words)) * 16
    return schema


def validate(answer, keys=(), mouse_buttons=(), *, max_words=300, previous_player=None):
    del keys, mouse_buttons, previous_player
    schema = response_schema(max_words)
    if not _matches(answer, schema):
        raise ValueError("V9 response fields or values do not match the contract")
    result = deepcopy(answer)
    player = result.get("player")
    if player is not None and not any(key in player for key in
            ("candidate", "colour", "shape", "bbox", "fixed_anchor")):
        raise ValueError("V9 player requires a visual descriptor")
    for row in result.get("objects", ()):
        if not row["id"].strip():
            raise ValueError("V9 object IDs must be nonempty")
    if sum(len(note.split()) for note in result.get("memory", ())) > max_words:
        raise ValueError(f"V9 memory exceeds {max_words} words")
    return result
