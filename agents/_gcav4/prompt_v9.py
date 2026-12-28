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
    return {"anyOf": [{"type": "number"}, {"type": "null"}]}


TARGET_PROPERTIES = {"candidate": _text(80), "colour": {"enum": [*COLOURS, None]},
    "shape": {"enum": [*SHAPES, None]}, "size": {"enum": [*SIZES, None]},
    "bbox": {"type": "array", "items": {"type": "number", "minimum": 0,
        "maximum": 1}, "minItems": 4, "maxItems": 4},
    "fixed_anchor": {"type": "array", "items": {"type": "number", "minimum": 0,
        "maximum": 1}, "minItems": 2, "maxItems": 2}}
OBJECT = _object({"id": _text(80), **TARGET_PROPERTIES,
    "behaviour": {"enum": ["approach", "collect", "avoid", "attack", "interact"]},
    "priority": {"type": "number", "minimum": 0, "maximum": 1},
    "effect": {"type": "object", "additionalProperties": {
        "enum": ["increase", "decrease", "maintain"]}},
    "remove": {"type": "boolean"}}, required=("id",))
PLAYER = _object(TARGET_PROPERTIES, additional=False)
SCHEMA = _object({"player": PLAYER,
    "objects": {"type": "array", "items": OBJECT, "maxItems": 48},
    "measurements": {"type": "object", "additionalProperties": _value_schema()},
    "memory": {"type": "array", "items": _text(1200), "maxItems": 32}},
    required=("measurements",))

SYSTEM = """You are the strategic planner of a generalist gaming agent.
Maximize game score.

Identify the player and relevant gameplay objects.
Assign behaviours and priorities to object classes.
Associate expected effects with measurable indicators.

Use candidate IDs only from the visual candidates supplied with this request.
When no candidates are supplied, discover objects using visual descriptors
or normalized bounding boxes [left, top, right, bottom].
Associate every candidate ID and bounding box with the newest attached screenshot.

Evaluate execution feedback and objective changes.
Revise ineffective behaviours and retain productive ones.

Report numeric objective measurements from the newest screenshot.
Use null for unreadable values.

Provide only new strategic knowledge that improves gameplay.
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
                schema.get("maxItems", float("inf")) and
                ("items" not in schema or all(_matches(item, schema["items"]) for item in value)))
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
    if (not isinstance(answer, dict) or
            set(answer) - {"player", "objects", "measurements", "memory"} or
            "measurements" not in answer or not isinstance(answer["measurements"], dict)):
        raise ValueError("V9 response fields or values do not match the contract")
    def valid_box(box):
        return (isinstance(box, (list, tuple)) and len(box) == 4 and
            all(type(value) in {int, float} and isfinite(value) and 0 <= value <= 1
                for value in box) and box[2] > box[0] and box[3] > box[1])

    properties = TARGET_PROPERTIES
    def clean_descriptor(raw):
        if not isinstance(raw, dict):
            return None
        cleaned = {}
        for key, value in raw.items():
            if key == "bbox":
                if valid_box(value):
                    cleaned[key] = list(value)
            elif key == "fixed_anchor":
                if (isinstance(value, (list, tuple)) and len(value) == 2 and
                        all(type(part) in {int, float} and isfinite(part) and 0 <= part <= 1
                            for part in value)):
                    cleaned[key] = list(value)
            elif key in properties and key != "bbox" and _matches(value, properties[key]):
                cleaned[key] = value
        return cleaned or None

    player = clean_descriptor(answer.get("player"))
    if player is not None and not any(key in player for key in
            ("candidate", "colour", "shape", "bbox", "fixed_anchor")):
        player = None
    objects = []
    for raw in answer.get("objects", ()) if isinstance(answer.get("objects", ()), list) else ():
        if not isinstance(raw, dict) or not isinstance(raw.get("id"), str) or not raw["id"].strip():
            continue
        row = {"id": raw["id"][:80]}
        descriptor = clean_descriptor(raw)
        if descriptor:
            row.update(descriptor)
        candidate = raw.get("candidate")
        if isinstance(candidate, str) and len(candidate) <= 80:
            row["candidate"] = candidate
        if raw.get("behaviour") in {"approach", "collect", "avoid", "attack", "interact"}:
            row["behaviour"] = raw["behaviour"]
        priority = raw.get("priority")
        if type(priority) in {int, float} and isfinite(priority) and 0 <= priority <= 1:
            row["priority"] = float(priority)
        effect = raw.get("effect")
        if isinstance(effect, dict):
            valid_effect = {str(name)[:80]: change for name, change in effect.items()
                if isinstance(name, str) and name.strip() and isinstance(change, str) and change in {
                    "increase", "decrease", "maintain"}}
            if valid_effect:
                row["effect"] = valid_effect
        if type(raw.get("remove")) is bool:
            row["remove"] = raw["remove"]
        objects.append(row)
    measurements = {name: value for name, value in answer["measurements"].items()
        if isinstance(name, str) and
        (value is None or type(value) in {int, float} and isfinite(value))}
    memory = []
    words = 0
    for note in answer.get("memory", ()) if isinstance(answer.get("memory", ()), list) else ():
        if not isinstance(note, str):
            continue
        available = max(0, int(max_words) - words)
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
    if sum(len(note.split()) for note in result.get("memory", ())) > max_words:
        raise ValueError(f"V9 memory exceeds {max_words} words")
    return result
