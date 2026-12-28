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
    guidance=_array(_object(behaviour=_enum(*BEHAVIOURS), target=TARGET, priority=UNIT), 12),
    resource_associations=_array(_object(target=TARGET, resource_indicator=_text(80),
        critical_threshold=NUMBER), 12),
    shoot={"type": "boolean"},
    gameplay_plan=_text(400), strategic_findings=_text(600),
    score=NUMBER,
    objective_indicators=_array(_object(name=_text(80), kind=_enum("score", "resource"),
        bbox_normalized={**_array(UNIT, 4), "minItems": 4}), 12),
    indicator_values=_array(_object(name=_text(80), value=NUMBER, max_value=NUMBER), 12),
    gameplay_failures=_array(_text(180), 8),
)

SYSTEM = """You are the strategic planner of a generalist gaming agent. Your objective is to maximize game score.

Use game rules, controls, screenshots, previous guidance, and gameplay feedback to understand the game,
identify objectives, and improve strategy. Identify the controlled player, useful targets, and threats
by named colours, with optional shapes and sizes. Identify the player localization mode and supported
control bindings. Provide persistent behavioural guidance using collect, avoid, approach, attack,
interact, and shoot. The CPU independently locates objects, navigates, selects actions, and executes
controls using current visual observations. Use navigation feedback (mode, route availability, blocked
transitions, recovery state, and selected-target failures) to reassess ineffective plans; do not provide
movement instructions.

Evaluate progress and revise guidance when the current strategy is ineffective. Assign each behavioural
target a numeric priority from 0 to 1 using the gameplay plan, objective urgency, resource levels, and
gameplay progress; higher values mean that target should guide CPU actions sooner. Keep gameplay_plan
and behavioural guidance focused on the same immediate objective. When battery or another survival
resource is critically low, prioritize guidance that can restore that resource; when resources permit,
prioritize collection objectives that advance the score or plan. Do not assign high priority to targets
that do not support the current immediate objective. For each target whose collection is known to change
resource, add a resource_associations entry pairing the complete visual target descriptor with the exact
objective indicator name and a critical_threshold in that indicator's units. Set the threshold to null
unless rules, screenshots, or measurements support it. The CPU raises that collectible's priority when
the latest measurement is at or below the threshold and restores its stated priority after recovery.
Keep the gameplay plan, numeric priorities, and critical thresholds consistent. If you describe a resource
as critical, its matching collectible must have the highest priority (1.0) among guidance targets that
can be selected, and its critical_threshold must activate at its current measured value: set the threshold
at or above that measurement using a value supported by the observed resource level or game evidence.
Do not call a resource critical while assigning its collectible a lower priority than a non-critical
target, or while setting a threshold that leaves the current measurement below no activation condition.
If the evidence does not support an immediately actionable threshold, describe the resource as at risk
rather than critical. Keep the immediate objective in gameplay_plan aligned with that highest-priority
collectible.
Use an empty list when no association is supported. Reassess every retained finding against the newest
screenshots, measurements, and gameplay feedback. Keep findings that remain supported, update findings
when evidence changes, and omit findings that are contradicted or resolved. Prefer current measurements
over older carried-forward values, and state uncertainty when evidence is insufficient. Explicitly return
strategic_findings within {max_words} words. Report visible score, objective indicators, resource values,
and gameplay failures; use null for unreadable measurements. Keep gameplay_plan within 50 words. Return
valid JSON according to the V8 response schema."""

USER = """Game: {game_name}

Rules:
{game_rules}

Controls:
{controls}

Player:
{player}

Current strategy:
{gameplay_plan}

Behavioural guidance:
{guidance}

Shooting:
{shoot}

Objective indicators:
{objective_indicators}

Current measurements:
{score}
{indicator_values}

Gameplay feedback:
{gameplay_feedback}

Memory:
{memory}

Recent screenshots are attached in chronological order, newest last.

Evaluate gameplay progress and return the complete updated strategy."""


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


def response_schema(max_words=300):
    """Return V8's schema with a word-limit-derived findings text bound."""
    schema = deepcopy(SCHEMA)
    schema["properties"]["strategic_findings"]["maxLength"] = max(0, int(max_words)) * 16
    return schema


def validate(answer, keys, mouse_buttons, *, max_words=300):
    from .strategy import validate_objective_indicators
    if not isinstance(answer, dict) or answer.keys() != SCHEMA["properties"].keys():
        raise ValueError("V8 response fields do not match the contract")
    schema = response_schema(max_words)
    for key, field in schema["properties"].items():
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
    if len(result["strategic_findings"].split()) > max_words:
        raise ValueError(f"strategic findings exceed {max_words} words")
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
