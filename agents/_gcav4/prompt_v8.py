"""V8 visual strategy contract and validation."""
from copy import deepcopy
from math import isfinite

from .perception import COLOURS, SHAPES, SIZES


def _object(*, optional=(), **properties):
    return {"type": "object", "properties": properties,
            "required": [key for key in properties if key not in set(optional)],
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
CONDITION = _object(kind=_enum("resource", "distance", "relative_position", "threat",
        "action_outcome", "objective_progress"),
    target={"anyOf": [TARGET, {"type": "null"}]},
    indicator={"type": ["string", "null"], "maxLength": 80},
    operator=_enum("eq", "ne", "lt", "le", "gt", "ge"), value=NUMBER,
    relation=_enum(None, "left", "right", "above", "below", "near", "far"),
    outcome=_enum(None, "input_execution_confirmed", "visual_effect_observed",
        "achievement_confirmed", "effect_inconclusive", "gameplay_failure_confirmed"))
BEHAVIOUR_STAGE = _object(id=_text(48), behaviour=_enum(*BEHAVIOURS), target=TARGET,
    start_conditions=_array(CONDITION, 8), success_conditions=_array(CONDITION, 8),
    interrupt_conditions=_array(CONDITION, 8), max_attempts={"type": "number",
        "minimum": 1, "maximum": 3})
MEMORY_UPDATE = _object(op=_enum("ADD", "UPDATE", "REMOVE", "MERGE"),
    id={"type": ["string", "null"], "maxLength": 64},
    entry_id={"type": ["string", "null"], "maxLength": 64},
    entry_ids=_array(_text(64), 16),
    category=_enum(None, "MECHANICS", "TECHNIQUES", "FAILURES", "SPATIAL"),
    content={"type": ["string", "null"], "maxLength": 1200},
    optional=("id", "entry_id", "entry_ids", "category", "content"))
SCHEMA = _object(
    player=_object(mode=_enum("visual", "fixed", "cursor"),
                   identity={"anyOf": [TARGET, {"type": "null"}]},
                   anchor={"anyOf": [ANCHOR, {"type": "null"}]}),
    controls=_object(
        movement=_array(_object(key=_text(24), direction=_enum("left", "right", "up", "down")), 12),
        motion=_enum("discrete", "continuous"), aim=_enum("cursor", "movement", "none"),
        attack=BINDING, interact=BINDING, shoot=BINDING),
    guidance=_array(_object(behaviour=_enum(*BEHAVIOURS), target=TARGET, priority=UNIT), 12),
    semantic_objects=_array(_object(candidate_id={"type": ["string", "null"],
            "maxLength": 16}, object_type=_text(80), gameplay_role=_text(120),
        behaviour={"anyOf": [_enum(*BEHAVIOURS), {"type": "null"}]},
        target={"anyOf": [TARGET, {"type": "null"}]}, priority=UNIT,
        bbox_normalized={"anyOf": [{**_array(UNIT, 4), "minItems": 4},
            {"type": "null"}]}), 48),
    resource_associations=_array(_object(target=TARGET, resource_indicator=_text(80),
        critical_threshold=NUMBER), 12),
    shoot={"type": "boolean"},
    gameplay_plan=_text(400), strategic_findings=_text(600),
    outcome_associations=_array(_object(behaviour=_enum(*BEHAVIOURS), target=TARGET,
        indicators=_array(_text(80), 8), expected_change=_enum("any", "increase", "decrease")), 16),
    behaviour_sequence=_array(BEHAVIOUR_STAGE, 12),
    memory_updates=_array(MEMORY_UPDATE, 32),
    optional=("semantic_objects", "outcome_associations", "behaviour_sequence", "memory_updates"),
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

The newest attached screenshot may contain numbered candidate boxes (C1, C2, ...). Use semantic_objects
to identify candidates by their exact candidate_id, object_type, gameplay_role and relevant behaviour.
For a visible object missed by candidate generation, use candidate_id=null and provide a normalized
[x,y,width,height] bounding box in the newest screenshot. Include a target visual descriptor and
priority when the object is actionable. Candidate IDs are valid only for the newest annotated screenshot.
Do not infer screen coordinates as movement instructions.

Evaluate progress and revise guidance when the current strategy is ineffective. Assign each behavioural
target an ordinary strategic priority from 0 to 1 using the gameplay plan, objective value, resource
levels, and gameplay progress; higher values mean that target should guide CPU actions sooner. This
priority describes normal strategic preference. Temporary survival urgency is represented separately
by resource_associations and its critical_threshold; the CPU applies that urgency while the measured
resource is critical and restores ordinary priority after recovery. Do not encode temporary urgency by
raising the ordinary priority. Keep gameplay_plan
and behavioural guidance focused on the same immediate objective. When battery or another survival
resource is critically low, prioritize guidance that can restore that resource; when resources permit,
prioritize collection objectives that advance the score or plan. Do not assign high priority to targets
that do not support the current immediate objective. For each target whose collection is known to change
resource, add a resource_associations entry pairing the complete visual target descriptor with the exact
objective indicator name and a critical_threshold in that indicator's units. Set the threshold to null
unless rules, screenshots, or measurements support it. When the latest measurement is at or below the
threshold, the CPU applies temporary survival urgency independently of the stated ordinary priority;
after recovery it returns to that priority. Keep the gameplay plan, ordinary priorities, and critical
thresholds consistent. If you describe a resource as critical, its threshold must activate at its current
measured value: set it at or above that measurement using a value supported by evidence. Do not call a
resource critical while setting a threshold that leaves the current measurement above the activation
condition.
If the evidence does not support an immediately actionable threshold, describe the resource as at risk
rather than critical. Keep the immediate objective in gameplay_plan aligned with its ordinary
collectible.
For attack and interaction targets, add outcome_associations only when an exact objective indicator can
verify their effects; set expected_change to increase, decrease, or any according to the visible game
rules and indicator semantics. Target disappearance alone is inconclusive. Use behaviour_sequence for short,
declarative sequences such as approach, align, interact, and verify. Each stage names an existing guidance
target, bounded start, success and interruption conditions, and one to three attempts. Conditions may use
current resource values, target distance or relative position, threat visibility, verified action outcomes,
and objective progress. Do not include coordinates or executable instructions. Use memory_updates only for
evidence-supported mechanics, tactics, failures, or spatial facts, with atomic ADD, UPDATE, REMOVE, or
MERGE operations. Memory is advisory and must not override current screenshots or controls.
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

Visual candidates in the newest annotated screenshot:
{visual_candidates}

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
        return (isinstance(value, dict) and set(schema.get("required", properties)) <=
                value.keys() <= properties.keys() and
                all(_matches(value[key], field) for key, field in properties.items()
                    if key in value))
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
    if (not isinstance(answer, dict) or
            not set(SCHEMA["required"]) <= answer.keys() <= SCHEMA["properties"].keys()):
        raise ValueError("V8 response fields do not match the contract")
    schema = response_schema(max_words)
    for key, field in schema["properties"].items():
        if key not in answer and key not in {"outcome_associations",
                "behaviour_sequence", "memory_updates", "semantic_objects"}:
            raise ValueError(f"missing V8 {key}")
        if key in answer and not _matches(answer[key], field):
            raise ValueError(f"invalid V8 {key}")
    result = deepcopy(answer)
    result.setdefault("outcome_associations", [])
    result.setdefault("behaviour_sequence", [])
    result.setdefault("memory_updates", [])
    result.setdefault("semantic_objects", [])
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
    guidance_keys = {(row["behaviour"], row["target"]["colour"],
        row["target"]["shape"], row["target"]["size"]) for row in result["guidance"]}
    semantic_candidate_ids = set()
    for row in result["semantic_objects"]:
        if (not row["object_type"].strip() or not row["gameplay_role"].strip() or
                row["candidate_id"] is not None and not row["candidate_id"].strip()):
            raise ValueError("semantic objects require nonempty type, role and candidate ID values")
        if row["candidate_id"] is not None:
            if row["candidate_id"] in semantic_candidate_ids:
                raise ValueError("a screenshot candidate can have only one semantic identity")
            semantic_candidate_ids.add(row["candidate_id"])
        if not row["candidate_id"] and row["bbox_normalized"] is None:
            raise ValueError("semantic objects require a candidate ID or bounding box")
        if row["candidate_id"] is None and row["target"] is None:
            raise ValueError("a missed semantic object needs a target descriptor for CPU recognition")
        if row["bbox_normalized"] is not None:
            x, y, width, height = row["bbox_normalized"]
            if width <= 0 or height <= 0 or x + width > 1 or y + height > 1:
                raise ValueError("semantic object bounding box must be inside the screenshot")
        target = row["target"]
        if row["behaviour"] is not None and target is not None:
            identity = (row["behaviour"], target["colour"], target["shape"], target["size"])
            if identity not in guidance_keys:
                if len(result["guidance"]) >= 12:
                    raise ValueError("semantic object guidance exceeds 12 targets")
                result["guidance"].append({"behaviour": row["behaviour"],
                    "target": deepcopy(target), "priority": row["priority"]})
                guidance_keys.add(identity)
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
    for association in result["outcome_associations"]:
        identity = (association["behaviour"], association["target"]["colour"],
            association["target"]["shape"], association["target"]["size"])
        if association["behaviour"] not in {"attack", "interact"} or identity not in guidance_keys:
            raise ValueError("outcome associations must match an attack or interaction guidance target")
        if not association["indicators"] or len({name.casefold() for name in
                association["indicators"]}) != len(association["indicators"]):
            raise ValueError("outcome associations need distinct objective indicators")
    stage_ids = set()
    for stage in result["behaviour_sequence"]:
        if stage["id"] in stage_ids:
            raise ValueError("behaviour sequence stage IDs must be unique")
        stage_ids.add(stage["id"])
        descriptor = stage["target"]
        if (stage["behaviour"], descriptor["colour"], descriptor["shape"],
                descriptor["size"]) not in guidance_keys:
            raise ValueError("behaviour sequence target must appear in guidance")
        if (not isinstance(stage["max_attempts"], (int, float)) or
                int(stage["max_attempts"]) != stage["max_attempts"]):
            raise ValueError("behaviour sequence max_attempts must be an integer")
        if not stage["success_conditions"]:
            raise ValueError("behaviour sequence stages need a success condition")
        for condition in (*stage["start_conditions"], *stage["success_conditions"],
                          *stage["interrupt_conditions"]):
            kind = condition["kind"]
            if kind in {"resource", "objective_progress"} and not condition["indicator"]:
                raise ValueError(f"{kind} condition requires an indicator")
            if kind in {"resource", "distance", "objective_progress"} and \
                    condition["value"] is None:
                raise ValueError(f"{kind} condition requires a comparison value")
            if kind in {"distance", "relative_position", "threat"} and not condition["target"]:
                raise ValueError(f"{kind} condition requires a target descriptor")
            if kind == "relative_position" and condition["relation"] not in {
                    "left", "right", "above", "below", "near", "far"}:
                raise ValueError("relative_position condition requires a relation")
            if kind == "action_outcome" and condition["outcome"] is None:
                raise ValueError("action_outcome condition requires an outcome")
    result["memory_updates"] = _normalize_memory_updates(result["memory_updates"])
    return result


def _normalize_memory_updates(updates):
    """Convert the bounded V8 memory operation envelope to episode_memory operations."""
    normalized = []
    for row in updates:
        op = row["op"]
        if op == "ADD":
            if not row.get("id") or row.get("category") is None or not row.get("content"):
                raise ValueError("ADD memory update requires id, category and content")
            normalized.append({"op": op, "id": row["id"], "category": row["category"],
                "content": row["content"]})
        elif op == "UPDATE":
            if not row.get("entry_id") or not row.get("content"):
                raise ValueError("UPDATE memory update requires entry_id and content")
            update = {"op": op, "entry_id": row["entry_id"], "content": row["content"]}
            if row["category"] is not None:
                update["category"] = row["category"]
            normalized.append(update)
        elif op == "REMOVE":
            if not row.get("entry_id"):
                raise ValueError("REMOVE memory update requires entry_id")
            normalized.append({"op": op, "entry_id": row["entry_id"]})
        else:
            if not row.get("id") or not row.get("entry_ids") or row.get("category") is None or \
                    not row.get("content"):
                raise ValueError("MERGE memory update requires source IDs and new entry")
            normalized.append({"op": op, "entry_ids": row["entry_ids"], "id": row["id"],
                "category": row["category"], "content": row["content"]})
    return normalized
