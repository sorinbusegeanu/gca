"""V8 visual strategy contract and validation."""
from copy import deepcopy
from math import isfinite

from .perception import COLOURS, SHAPES, SIZES


def _object(**properties):
    return {"type": "object", "properties": properties, "required": list(properties),
            "additionalProperties": False}


def _array(items, limit):
    return {"type": "array", "items": items, "maxItems": limit}


def _enum(*values):
    return {"enum": list(values)}


def _text(limit):
    return {"type": "string", "maxLength": limit}


NUMBER = {"type": ["number", "null"]}
UNIT = {"type": "number", "minimum": 0, "maximum": 1}
ANCHOR = {**_array(UNIT, 2), "minItems": 2}
TARGET = _object(colour=_enum(*COLOURS), shape=_enum(None, *SHAPES),
                 size=_enum(None, *SIZES))
BINDING = _object(key={"type": ["string", "null"]},
                  mouse_button=_enum(None, "left", "middle", "right"))
BEHAVIOURS = ("collect", "avoid", "approach", "attack", "interact")
SCHEMA = _object(
    player=_object(mode=_enum("visual", "fixed", "cursor"),
                   identity={"anyOf": [TARGET, {"type": "null"}]},
                   anchor={"anyOf": [ANCHOR, {"type": "null"}]}),
    controls=_object(
        movement=_array(_object(key=_text(24), direction=_enum("left", "right", "up", "down")), 12),
        motion=_enum("discrete", "continuous"), aim=_enum("cursor", "movement", "none"),
        attack=BINDING, interact=BINDING, shoot=BINDING),
    guidance=_array(_object(behaviour=_enum(*BEHAVIOURS), target=TARGET), 12),
    shoot={"type": "boolean"},
    gameplay_plan=_text(400), strategic_findings=_text(600),
    score=NUMBER,
    objective_indicators=_array(_object(name=_text(80), kind=_enum("score", "resource"),
        bbox_normalized={**_array(UNIT, 4), "minItems": 4}), 12),
    indicator_values=_array(_object(name=_text(80), value=NUMBER, max_value=NUMBER), 12),
    gameplay_failures=_array(_text(180), 8),
)

SYSTEM = """You provide strategy for a CPU-controlled game agent. Use the public rules and screenshots.
Describe the controlled player and visible targets by named colour, optional shape and size.
Describe the brightest distinctive sprite colour (including outlines). Omit uncertain shape
or size. Look for the sprite that changes position across frames. Reconsider prior identity when
CPU reports the player is unlocated. Visual means a moving visible
sprite, fixed means a screen anchor [x,y] in 0..1, cursor means the controlled mouse position.
Report only supported input bindings. Use null for unavailable bindings and attributes.
Keep useful guidance across requests, including both collectibles and threats when present.
Collect means moving into contact. Interact requires activation nearby. Attack requires aiming
and using an attack input. Set shoot only for an independent repeated firing instruction.
Account for recent behaviour outcomes. Report visible score, HUD regions and readings, and visible
failure messages. Use null for unreadable values. Keep the plan within 50 words and findings brief. Return JSON."""

USER = """Public rules and controls:
{rules}
Allowed keys: {keys}
Mouse buttons: {buttons}
Previous guidance and observations: {feedback}
The attached screenshots are chronological, with the newest last. Return the complete V8 strategy."""


def _matches(value, schema):
    if "anyOf" in schema:
        return any(_matches(value, option) for option in schema["anyOf"])
    if "enum" in schema:
        return any(type(value) is type(option) and value == option for option in schema["enum"])
    kind = schema["type"]
    if kind == "object":
        properties = schema["properties"]
        return (isinstance(value, dict) and value.keys() == properties.keys() and
                all(_matches(value[key], field) for key, field in properties.items()))
    if kind == "array":
        return (isinstance(value, list) and schema.get("minItems", 0) <= len(value) <=
                schema["maxItems"] and all(_matches(item, schema["items"]) for item in value))
    if isinstance(kind, list):
        return any(_matches(value, {**schema, "type": option}) for option in kind)
    if kind == "null" or value is None:
        return value is None and kind == "null"
    if kind == "string":
        return isinstance(value, str) and len(value) <= schema.get("maxLength", 256)
    if kind == "boolean":
        return type(value) is bool
    return (type(value) in {int, float} and isfinite(value) and
            schema.get("minimum", float("-inf")) <= value <= schema.get("maximum", float("inf")))


def validate(answer, keys, mouse_buttons):
    from .strategy import validate_objective_indicators
    if not isinstance(answer, dict) or answer.keys() != SCHEMA["properties"].keys():
        raise ValueError("V8 response fields do not match the contract")
    for key, field in SCHEMA["properties"].items():
        if not _matches(answer[key], field):
            raise ValueError(f"invalid V8 {key}")
    result = deepcopy(answer)
    player = result["player"]
    if player["mode"] == "visual" and not player["identity"]:
        raise ValueError("visual localization requires an identity")
    if player["mode"] == "fixed" and not player["anchor"]:
        raise ValueError("fixed localization requires an anchor")
    if any(not isfinite(value) for value in player["anchor"] or ()):
        raise ValueError("nonfinite anchor")
    controls = result["controls"]
    movement = controls["movement"]
    if any(row["key"] not in keys for row in movement):
        raise ValueError("unsupported movement key")
    if len({row["key"] for row in movement}) != len(movement):
        raise ValueError("duplicate movement binding")
    if not mouse_buttons and (player["mode"] == "cursor" or controls["aim"] == "cursor"):
        raise ValueError("cursor control is unavailable")
    if len(result["gameplay_plan"].split()) > 50:
        raise ValueError("gameplay plan exceeds 50 words")
    for name in ("attack", "interact", "shoot"):
        binding = controls[name]
        if binding["key"] is not None and binding["key"] not in keys:
            raise ValueError(f"unsupported {name} key")
        if binding["mouse_button"] is not None and binding["mouse_button"] not in mouse_buttons:
            raise ValueError(f"unsupported {name} mouse button")
    if any(value is not None and not isfinite(value) for value in
           [result["score"], *(row[key] for row in result["indicator_values"]
                                for key in ("value", "max_value"))]):
        raise ValueError("nonfinite measurement")
    result["objective_indicators"] = validate_objective_indicators(result["objective_indicators"])
    return result
