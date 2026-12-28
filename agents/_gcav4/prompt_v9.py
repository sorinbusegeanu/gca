"""V9 strategic prompt and structured response validation."""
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
PLAYER = {"anyOf": [
    _object(mode=_enum("visual"), identity=TARGET,
            anchor={"anyOf": [ANCHOR, {"type": "null"}]}),
    _object(mode=_enum("fixed"), identity={"anyOf": [TARGET, {"type": "null"}]},
            anchor=ANCHOR),
    _object(mode=_enum("cursor"), identity={"anyOf": [TARGET, {"type": "null"}]},
            anchor={"anyOf": [ANCHOR, {"type": "null"}]}),
    _object(mode=_enum("unknown"), identity={"type": "null"}, anchor={"type": "null"}),
]}
CONDITION = _object(kind=_enum("resource", "distance", "relative_position", "threat",
        "action_outcome", "objective_progress"),
    target={"anyOf": [TARGET, {"type": "null"}]},
    indicator={"type": ["string", "null"], "maxLength": 80},
    operator=_enum("eq", "ne", "lt", "le", "gt", "ge"), value=NUMBER,
    relation=_enum(None, "left", "right", "above", "below", "near", "far"),
    outcome=_enum(None, "input_execution_confirmed", "visual_effect_observed",
        "achievement_confirmed", "effect_inconclusive", "gameplay_failure_confirmed"))
ACTION = _object(name=_text(48), key={"type": ["string", "null"]},
                 mouse_button=_enum(None, "left", "middle", "right"))
BEHAVIOUR_STAGE = _object(optional=("action_name",), id=_text(48),
    behaviour=_enum(*BEHAVIOURS), target=TARGET,
    action_name={"type": ["string", "null"], "maxLength": 48},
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
    player=PLAYER,
    controls=_object(optional=("actions",),
        movement=_array(_object(key=_text(24), direction=_enum("left", "right", "up", "down")), 12),
        motion=_enum("discrete", "continuous"), aim=_enum("cursor", "movement", "none"),
        attack=BINDING, interact=BINDING, shoot=BINDING,
        actions=_array(ACTION, 24)),
    guidance=_array(_object(optional=("action_name",),
        behaviour=_enum(*BEHAVIOURS), target=TARGET, priority=UNIT,
        action_name={"type": ["string", "null"], "maxLength": 48}), 12),
    semantic_objects=_array(_object(optional=("action_name",),
        candidate_id={"type": ["string", "null"],
            "maxLength": 16}, object_type=_text(80), gameplay_role=_text(120),
        behaviour={"anyOf": [_enum(*BEHAVIOURS), {"type": "null"}]},
        target={"anyOf": [TARGET, {"type": "null"}]}, priority=UNIT,
        action_name={"type": ["string", "null"], "maxLength": 48},
        bbox_normalized={"anyOf": [{**_array(UNIT, 4), "minItems": 4},
            {"type": "null"}]}), 48),
    resource_associations=_array(_object(target=TARGET, resource_indicator=_text(80),
        critical_threshold=NUMBER), 12),
    shoot={"type": "boolean"},
    gameplay_plan=_text(400), strategic_findings=_text(600),
    outcome_associations=_array(_object(behaviour=_text(32), target=TARGET,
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

SYSTEM = """You are the strategic planner of a generalist gaming agent. Maximize game score using game rules, controls, screenshots, objective measurements, memory and execution feedback.

Perception: Identify the controlled player, useful objects, threats and obstacles. Select the appropriate player localization mode. Visual localization requires a valid identity; fixed localization requires an anchor. Preserve previously validated identity information when supported by current evidence.

Identify objects using numbered candidates in the newest annotated screenshot. Return their semantic type, gameplay role, visual descriptor and relevant behaviour. For missed objects, provide a normalized bounding box and visual descriptor. Candidate identifiers refer exclusively to the newest annotated screenshot.

Controls and behaviour: Identify supported controls and gameplay actions, including named actions mapped to supported keys or mouse buttons. Provide persistent, prioritized behavioural guidance. The CPU locates objects, evaluates spatial relationships, navigates, selects actions and executes controls using current observations.

Use conditional behaviour sequences when an objective requires coordinated actions. Define stages, activation conditions, success conditions, interruption conditions and bounded attempts. A stage may reference a named supported action.

Objectives and priorities: Keep the gameplay plan and behavioural priorities aligned with score improvement and survival. Assign ordinary priorities between 0 and 1. Associate resource-restoring objects with their objective indicators and evidence-supported critical thresholds. The CPU applies temporary survival urgency separately from ordinary priorities.

Feedback and adaptation: Evaluate confirmed action outcomes, objective changes, navigation failures and target failures. Identify the likely cause of insufficient progress and revise ineffective guidance. Retain productive behaviours. Associate expected interaction outcomes with measurable indicators where supported. Treat ambiguous visual effects as inconclusive.

Memory: Retain validated mechanics, successful techniques, relevant spatial information and useful failure findings. Update or consolidate existing knowledge when new evidence becomes available. Use memory_updates for evidence-supported changes.

Response: Return the complete updated strategy according to the response schema. Report visible score, resource measurements, objective indicator regions and gameplay failures. Use null for unreadable measurements and empty lists where information is unavailable.

Keep gameplay_plan within 50 words and strategic_findings within {max_words} words. Express guidance through validated objects, controls, behaviours and conditions. Return valid JSON."""

EPISODE_BOOTSTRAP = """Episode bootstrap

Game: {game_name}

Game rules:
{game_rules}

Available controls:
{available_controls}"""

USER = """Current strategy:
{current_strategy}

Visual candidates:
{visual_candidates}

Objective indicators and latest measurements:
{measurements}

Execution and gameplay feedback:
{gameplay_feedback}

Relevant memory:
{memory}

Screenshots are chronological, newest last. Visual candidate identifiers correspond to the newest annotated screenshot.

Evaluate progress, identify the main cause of insufficient score improvement, and return the complete updated strategy."""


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
    """Return V9's schema with a word-limit-derived findings text bound."""
    schema = deepcopy(SCHEMA)
    schema["properties"]["strategic_findings"]["maxLength"] = max(0, int(max_words)) * 16
    return schema


def _valid_localization(player):
    return isinstance(player, dict) and _matches(player, PLAYER)


def validate(answer, keys, mouse_buttons, *, max_words=300, previous_player=None):
    from .strategy import validate_objective_indicators
    if (not isinstance(answer, dict) or
            not set(SCHEMA["required"]) <= answer.keys() <= SCHEMA["properties"].keys()):
        raise ValueError("V9 response fields do not match the contract")
    answer = deepcopy(answer)
    player = answer.get("player")
    if (not _valid_localization(player) or player.get("mode") == "unknown"):
        if (_valid_localization(previous_player) and
                previous_player.get("mode") != "unknown"):
            answer["player"] = deepcopy(previous_player)
        else:
            answer["player"] = {"mode": "unknown", "identity": None, "anchor": None}
    answer["controls"].setdefault("actions", [])
    schema = response_schema(max_words)
    for key, field in schema["properties"].items():
        if key not in answer and key not in {"outcome_associations",
                "behaviour_sequence", "memory_updates", "semantic_objects"}:
            raise ValueError(f"missing V9 {key}")
        if key in answer and not _matches(answer[key], field):
            raise ValueError(f"invalid V9 {key}")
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
        if row["candidate_id"] is None and row["behaviour"] is not None and target is not None:
            identity = (row["behaviour"], target["colour"], target["shape"], target["size"])
            if identity not in guidance_keys:
                if len(result["guidance"]) >= 12:
                    raise ValueError("semantic object guidance exceeds 12 targets")
                result["guidance"].append({"behaviour": row["behaviour"],
                    "target": deepcopy(target), "priority": row["priority"],
                    "action_name": row.get("action_name")})
                guidance_keys.add(identity)
    for name in ("attack", "interact", "shoot"):
        binding = controls[name]
        if binding["key"] is not None and binding["key"] not in keys:
            raise ValueError(f"unsupported {name} key")
        if binding["mouse_button"] is not None and binding["mouse_button"] not in mouse_buttons:
            raise ValueError(f"unsupported {name} mouse button")
    action_names = set()
    for action in controls["actions"]:
        name = action["name"].strip()
        if not name or name in action_names:
            raise ValueError("dynamic action names must be nonempty and unique")
        if action["key"] is None and action["mouse_button"] is None:
            raise ValueError(f"dynamic action {name} has no executable input")
        action_names.add(name)
        if action["key"] is not None and action["key"] not in keys:
            raise ValueError(f"unsupported action key for {name}")
        if action["mouse_button"] is not None and action["mouse_button"] not in mouse_buttons:
            raise ValueError(f"unsupported action mouse button for {name}")
    for row in result["guidance"]:
        if row.get("action_name") is not None and row["action_name"] not in action_names:
            raise ValueError("guidance references an unsupported action")
    for row in result["behaviour_sequence"]:
        if row.get("action_name") is not None and row["action_name"] not in action_names:
            raise ValueError("behaviour stage references an unsupported action")
    for row in result["semantic_objects"]:
        if row.get("action_name") is not None and row["action_name"] not in action_names:
            raise ValueError("semantic object references an unsupported action")
    if any(value is not None and not isfinite(value) for value in
           [result["score"], *(row[key] for row in result["indicator_values"]
                                for key in ("value", "max_value"))]):
        raise ValueError("nonfinite measurement")
    result["objective_indicators"] = validate_objective_indicators(result["objective_indicators"])
    valid_indicator_names = {row["name"].casefold()
        for row in result["objective_indicators"] if isinstance(row.get("name"), str)}
    valid_associations = []
    for association in result["outcome_associations"]:
        identity = (association["behaviour"], association["target"]["colour"],
            association["target"]["shape"], association["target"]["size"])
        indicators = association["indicators"]
        if (identity not in guidance_keys or not indicators or
                len({name.casefold() for name in indicators}) != len(indicators) or
                any(name.casefold() not in valid_indicator_names for name in indicators)):
            continue
        valid_associations.append(association)
    result["outcome_associations"] = valid_associations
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
    """Keep valid optional memory operations without rejecting the strategy."""
    normalized = []
    for row in updates[:32]:
        if not isinstance(row, dict):
            continue
        op = row.get("op")
        try:
            if op == "ADD":
                if not row.get("id") or row.get("category") is None or not row.get("content"):
                    continue
                normalized.append({"op": op, "id": row["id"], "category": row["category"],
                    "content": row["content"]})
            elif op == "UPDATE":
                if not row.get("entry_id") or not row.get("content"):
                    continue
                update = {"op": op, "entry_id": row["entry_id"], "content": row["content"]}
                if row.get("category") is not None:
                    update["category"] = row["category"]
                normalized.append(update)
            elif op == "REMOVE":
                if row.get("entry_id"):
                    normalized.append({"op": op, "entry_id": row["entry_id"]})
            elif op == "MERGE":
                if (row.get("id") and row.get("entry_ids") and
                        row.get("category") is not None and row.get("content")):
                    normalized.append({"op": op, "entry_ids": row["entry_ids"],
                        "id": row["id"], "category": row["category"],
                        "content": row["content"]})
        except (KeyError, TypeError, ValueError):
            # Memory is optional strategy context. A malformed memory row must
            # not invalidate otherwise usable controls, guidance, or measurements.
            continue
    return normalized
