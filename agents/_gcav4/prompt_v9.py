"""V9 strategic prompt and minimal incremental response contract."""
from copy import deepcopy
from math import isfinite
import re

from . import prompt_v8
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
    "effect": {"type": "object", "propertyNames": _text(80),
        "additionalProperties": {"enum": ["increase", "decrease", "maintain"]}},
    "action_name": _text(48),
    "resource_indicator": _text(80),
    "critical_threshold": {"type": "number"},
    "remove": {"type": "boolean"}}, required=("id",))
FAILURE = _object({"description": _text(180), "observed": {"type": "boolean"}},
    required=("description", "observed"))
PLAYER = _object(TARGET_PROPERTIES, additional=False)
CONTROL_PROPERTIES = {
    **prompt_v8.SCHEMA["properties"]["controls"]["properties"],
    "actions": {"type": "array", "maxItems": 12, "items": _object({
        "name": _text(48), **prompt_v8.BINDING["properties"]},
        required=("name", "key", "mouse_button"))}}
CONTROLS = _object(CONTROL_PROPERTIES)
CONDITION = deepcopy(prompt_v8.CONDITION)
CONDITION["properties"]["class_id"] = _text(80)
STAGE = _object({
    **prompt_v8.BEHAVIOUR_STAGE["properties"],
    "behaviour": {"enum": [*prompt_v8.BEHAVIOURS, "action", "wait", "shoot"]},
    "target": {"anyOf": [prompt_v8.TARGET, {"type": "null"}]},
    "class_id": _text(80),
    **{field: {"type": "array", "items": CONDITION, "maxItems": 8}
        for field in ("start_conditions", "success_conditions", "interrupt_conditions")},
    "action_name": _text(48),
    "priority": {"type": "number", "minimum": 0, "maximum": 1},
    "duration_ms": {"type": "integer", "minimum": 30, "maximum": 1000}},
    required=("id", "behaviour"))
POLICY_FIELDS = {"controls": CONTROLS, "gameplay_policy": _text(400),
    "behaviour_sequence": {"type": "array", "items": STAGE, "maxItems": 12}}
INDICATOR = _object({"name": _text(80),
    "direction": {"enum": ["increase", "decrease", "maintain", "target_range"]},
    "target_range": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2},
    "group": _text(40)}, required=("name", "direction"))
SCHEMA = _object({**POLICY_FIELDS, "player": PLAYER,
    "objective_indicators": {"type": "array", "items": INDICATOR, "maxItems": 24},
    "objects": {"type": "array", "items": OBJECT, "maxItems": 48},
    "measurements": {"type": "object", "additionalProperties": _value_schema()},
    "memory": {"type": "array", "items": _text(1200), "maxItems": 32},
    "gameplay_failures": {"type": "array", "items": FAILURE, "maxItems": 8}},
    required=("measurements",))

SYSTEM = """You are the strategic planner of a generalist gaming agent.
Maximize game score.

STRATEGIC PRINCIPLES
- Establish the scoring objective from the rules and observed score changes before optimizing activity.
- Treat accepted actions and visual changes as execution evidence, not proof of score improvement; compare outcomes with the objective.
- Change one behaviour at a time and retain tactics only after repeated outcomes or a clear causal link.
- After major state changes, reassess threats, opportunities and the objective; discard position-specific assumptions when the scene changes.

Use public rules, screenshots and execution outcomes to formulate tactics.
Set gameplay_policy to the current tactical objective. Use controls to describe
movement directions, motion (discrete or continuous), aim, attack, interact,
shoot and named actions. Bind only available keys and mouse buttons.
Express the executable tactic as an ordered behaviour_sequence. Each stage has
an id and a behaviour, with optional target class_id, action_name, priority, duration_ms,
start_conditions, success_conditions, interrupt_conditions and max_attempts.
Use action for a named input (a mouse action needs a target), and wait for a
deliberate delay. Omitted policy fields preserve the current policy. An empty
behaviour_sequence clears it. Use short, observable conditions.
Use approach, collect or avoid for player-relative movement. Add action_name
when reaching the target should trigger a named input. Use attack, shoot or
interact with class_id when the input should aim at a visible target.

Identify the controlled player using visual appearance and
movement across screenshots. Keep player descriptors consistent
with strategic memory and correct them when CPU localization
feedback shows a mismatch.

Define each new gameplay object class with a unique ID. Different gameplay
roles may share a visual descriptor. For each new class provide
colour, shape, size, behaviour and priority. Use supported
visual descriptor values. Existing classes may be updated by ID.
An object may specify an action_name, or a resource_indicator and critical_threshold
when collecting that class replenishes a measurable resource.

Associate expected effects with measurable indicators,
for example: "effect": {{"score": "increase"}}.

Evaluate CPU detection results, execution feedback and
objective changes. Correct unsuccessful descriptors and
behaviours.

Discover measurable objectives from public rules and screenshots. Add relevant
numeric indicators with objective_indicators, supplying a name and desired
direction. Preserve health, manage ammunition and resources, and interpret
time or progress according to the actual game rules. Supply target_range only
for direction "target_range", where it must contain two ordered values.
Choose the desired objective direction. A resource being spent during play
does not establish depletion as the objective. Current strategy reports
semantic status and purpose for review.
Report values for registered and newly declared indicators from the newest
screenshot. Use null when a value is unreadable.
Report visible gameplay failures as structured observations.
Distinguish observed score and indicator changes from verified action outcomes.
Treat a causal explanation as a hypothesis unless execution and observation
evidence support it. An increase in score alone does not establish its cause.

If Current strategy has omitted_stage_count or stage_conditions_omitted,
its behaviour_sequence is an excerpt. Omit behaviour_sequence to keep the active policy, or supply a
complete replacement when deliberately revising it.
If omitted_action_count is present, the shown action registry is an excerpt.
Omit controls.actions to preserve the full registry.
Correct individual rejected fields using the valid references in execution
feedback. A mouse action requires a target on its stage.

If Current strategy includes lifecycle_recovery, describe visible recovery
obstacles in gameplay_failures using observed=true. Return measurements as an
empty object and omit all other fields. The CPU owns start and restart actions.
Available keys describe gameplay inputs and exclude lifecycle-only controls.

If execution feedback contains stagnation, reassess the affected tactic using
the attempted actions and measured consequences. A completed input only
confirms execution. Null feedback values mean the measurement is unknown.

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

USER = """Current strategy: authoritative source of strategic guidance.
{current_strategy}

Recent measurements:
{measurements}

Execution feedback:
{gameplay_feedback}

Memory:
{memory}

Screenshots are chronological, newest last."""


def serialize_strategy(player, objects):
    """Keep stable player descriptors and complete object-class definitions."""
    if isinstance(player, dict):
        descriptor = player.get("identity")
        if not isinstance(descriptor, dict) and all(key in player
                for key in ("colour", "shape", "size")):
            descriptor = player
        player_descriptor = ({key: descriptor.get(key) for key in TARGET_PROPERTIES}
            if isinstance(descriptor, dict) else None)
    else:
        player_descriptor = None
    definitions = []
    if isinstance(objects, dict):
        source = objects.items()
    elif isinstance(objects, (list, tuple)):
        source = ((row.get("id"), row) for row in objects if isinstance(row, dict))
    else:
        source = ()
    fields = ("id", "colour", "shape", "size", "behaviour", "priority", "effect")
    for class_id, definition in source:
        if not isinstance(definition, dict):
            continue
        row = {key: (class_id if key == "id" and definition.get(key) is None
            else definition.get(key, {} if key == "effect" else None)) for key in fields}
        row.update({key: definition[key] for key in (
            "action_name", "resource_indicator", "critical_threshold") if key in definition})
        definitions.append(row)
    return {"player": player_descriptor, "objects": definitions}


def serialize_measurements(measurements, indicators=()):
    """Flatten current indicator values and retain unavailable indicators as null."""
    measurements = measurements if isinstance(measurements, dict) else {}
    result = {"score": measurements.get("score")}
    for indicator in indicators if isinstance(indicators, (list, tuple)) else ():
        if isinstance(indicator, dict) and isinstance(indicator.get("name"), str):
            result.setdefault(indicator["name"], None)
    values = measurements.get("indicator_values", ())
    if isinstance(values, dict):
        result.update({str(name): value for name, value in values.items()})
    elif isinstance(values, (list, tuple)):
        for row in values:
            if isinstance(row, dict) and isinstance(row.get("name"), str):
                result[row["name"]] = row.get("value")
    direct_values = measurements.get("values")
    if isinstance(direct_values, dict):
        result.update({str(name): value for name, value in direct_values.items()})
    return result


def _normalized_position(value):
    if (not isinstance(value, (list, tuple)) or len(value) != 2 or
            any(not _finite_number(item) for item in value)):
        return None
    return [round(float(value[0]), 3), round(float(value[1]), 3)]


def serialize_execution_feedback(feedback):
    """Reduce native feedback to current localization, class counts and outcomes."""
    feedback = feedback if isinstance(feedback, dict) else {}
    classes = []
    class_lookup = {}
    incomplete = []
    for row in feedback.get("current_matches", ()):
        if not isinstance(row, dict) or not isinstance(row.get("class_id"), str):
            continue
        class_id = row["class_id"]
        descriptor = row.get("descriptor") if isinstance(row.get("descriptor"), dict) else {}
        behaviour = row.get("behaviour")
        class_lookup[(behaviour, tuple(descriptor.get(key) for key in
            ("colour", "shape", "size")))] = class_id
        positions = [_normalized_position(point) for point in
            row.get("target_positions_normalized", ())]
        positions = [point for point in positions if point is not None]
        classes.append({"class_id": class_id,
            "detected_count": row.get("raw_detector_match_count", 0),
            "actionable_count": row.get("actionable_instance_count", 0),
            "actionable_positions": positions})
        if row.get("incomplete"):
            incomplete.append({"class_id": class_id,
                "missing_attributes": list(row.get("missing_attributes", ()))})

    position = _normalized_position(feedback.get("player_position_normalized"))
    confidence = feedback.get("player_localization_confidence", 0.0)
    confidence = round(float(confidence), 2) if _finite_number(confidence) else 0.0
    result = {"player": {"position_normalized": position, "confidence": confidence},
        "object_classes": classes}
    if feedback.get("player_located") is False or feedback.get("player_localization_rejection"):
        result["localization_failures"] = [{
            "reason": feedback.get("player_localization_rejection") or "player_not_located",
            "observation_id": feedback.get("source_observation_id")}]

    if feedback.get("policy_feedback"):
        result["policy_feedback"] = feedback["policy_feedback"]
    if feedback.get("policy_stages"):
        result["policy_stages"] = feedback["policy_stages"]
    if feedback.get("stagnation"):
        result["stagnation"] = feedback["stagnation"]
    attempts = {}
    for row in feedback.get("execution_attempts", ()):
        action = row["action"]
        key = (row.get("policy_id"), row.get("tactic_id"), row["stage_id"], row["class_id"], row["target_id"], row["input_status"],
            row["navigation_outcome"], row["objective_achieved"], tuple(action.get("keys", ())),
            tuple(action.get("buttons", ())), row["failure_reason"])
        previous = attempts.pop(key, None)
        attempts[key] = {**row, "count": previous["count"] + 1 if previous else 1}
    if attempts:
        ordered_attempts = list(reversed(attempts.values()))
        selected_attempts = ordered_attempts[:3]
        unsuccessful = next((row for row in ordered_attempts
            if row.get("input_status") in {"failed", "unavailable", "not_dispatched"} or
            row.get("failure_reason") or row.get("navigation_outcome") in {
                "blocked_movement", "movement_away", "no_progress", "target_lost"} or
            row.get("objective_achieved") is False), None)
        if unsuccessful is not None and not any(
                (row.get("action_id"), row.get("input_status"), row.get("failure_reason")) ==
                (unsuccessful.get("action_id"), unsuccessful.get("input_status"),
                    unsuccessful.get("failure_reason")) for row in selected_attempts):
            selected_attempts = [*selected_attempts[:2], unsuccessful]
        result["execution_attempts"] = selected_attempts
    selected = feedback.get("selected_target")
    if isinstance(selected, dict):
        descriptor = selected.get("target_descriptor")
        descriptor = descriptor if isinstance(descriptor, dict) else {}
        behaviour = selected.get("behaviour")
        class_id = selected.get("class_id") or class_lookup.get((behaviour,
            tuple(descriptor.get(key) for key in ("colour", "shape", "size"))))
        target_position = _normalized_position(selected.get("position_normalized"))
        if isinstance(class_id, str) and target_position is not None:
            result["selected_target"] = {"class_id": class_id,
                "position_normalized": target_position}

    outcomes = []
    for row in feedback.get("behaviour_outcomes", ()):
        if not isinstance(row, dict):
            continue
        descriptor = row.get("target_descriptor", row.get("descriptor"))
        descriptor = descriptor if isinstance(descriptor, dict) else {}
        behaviour = row.get("behaviour")
        class_id = row.get("class_id") or class_lookup.get((behaviour,
            tuple(descriptor.get(key) for key in ("colour", "shape", "size"))))
        outcome = {key: row[key] for key in
            ("behaviour", "outcome", "count", "recent", "movement_status")
            if key in row}
        if isinstance(class_id, str):
            outcome["class_id"] = class_id
        if outcome:
            outcomes.append(outcome)
    if outcomes:
        result["behaviour_outcomes"] = outcomes

    navigation = feedback.get("navigation")
    if isinstance(navigation, dict):
        failures = {}
        for key in ("repeated_blocked_transitions", "selected_target_failure_count"):
            value = navigation.get(key)
            if type(value) is int and value > 0:
                failures[key] = value
        if failures:
            result["navigation_failures"] = failures
    if incomplete:
        result["incomplete_object_definitions"] = incomplete
    rejections = consolidate_policy_rejections(feedback.get("object_update_rejections") or ())
    if rejections:
        result["object_update_rejections"] = rejections
    return result


def consolidate_policy_rejections(rows, previous=()):
    """Keep current rejections and count unresolved repeats across exchanges."""
    def identity(row):
        field = row.get("field", "objects")
        return (field, row.get("stage_id"), row.get("class_id"), row.get("action_name"),
            tuple(sorted(row.get("attributes", ()))), row.get("reason"))

    earlier = {identity(row): row.get("count", 1) for row in previous}
    rejections = {}
    for row in rows:
        key = identity(row)
        count = rejections.pop(key, {}).get("count", earlier.get(key, 0))
        compact = {name: row[name] for name in (
            "stage_id", "class_id", "action_name", "attributes", "reason",
            "validated_direction", "response_request_id") if name in row}
        for name in ("available_actions", "available_classes", "available_keys", "available_mouse_buttons"):
            if name in row:
                compact[name] = row[name][:12]
        rejections[key] = {**compact, "field": key[0], "count": count + row.get("count", 1)}
    return list(rejections.values())[-6:]


def serialize_memory(memory, objects=()):
    """Return reusable notes with verified evidence at the high-priority end."""
    if not isinstance(memory, dict):
        return []
    reusable, failures, verified = [], [], []
    semantic = memory.get("persistent_semantic")
    if isinstance(semantic, str):
        for line in semantic.splitlines():
            destination = failures if line.lstrip("-* ").startswith("FAILURES: ") else reusable
            destination.append(line)
    episode = memory.get("episode", ())
    if isinstance(episode, (list, tuple)):
        for row in episode:
            if (isinstance(row, dict) and row.get("category") != "SPATIAL" and
                    isinstance(row.get("content"), str)):
                destination = (verified if row.get("id") in memory.get("verified_ids", ()) else
                    failures if row.get("category") == "FAILURES" else reusable)
                destination.append(row["content"])
    definitions = list(objects.values()) if isinstance(objects, dict) else list(objects or ())
    descriptor_signatures = [tuple(str(row.get(key)).casefold() for key in
        ("colour", "shape", "size") if row.get(key) not in (None, ""))
        for row in definitions if isinstance(row, dict)]
    from .strategic_memory import _lesson_relevance
    context = (str(memory.get("retrieval_context") or ""),)
    reusable.sort(key=lambda note: _lesson_relevance(note, context))
    failures.sort(key=lambda note: _lesson_relevance(note, context))
    retained = {}
    for entry in (*reusable, *failures, *verified):
        text = " ".join(str(entry).strip().lstrip("-* ").split())
        if not text:
            continue
        folded = text.casefold()
        terms = set(re.findall(r"\w+", folded))
        if any(len(signature) >= 2 and terms == set(signature)
                for signature in descriptor_signatures):
            continue
        if len(text) > 1200:
            text = text[:1197].rstrip() + "..."
        retained.pop(folded, None)
        retained[folded] = text
    return list(retained.values())[-48:]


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
    if isinstance(kind, list):
        return any(_matches(value, {**schema, "type": option}) for option in kind)
    if kind == "object":
        props = schema.get("properties", {})
        return (isinstance(value, dict) and set(schema.get("required", ())) <= value.keys() and
                (schema.get("additionalProperties", True) or value.keys() <= props.keys()) and
                ("propertyNames" not in schema or all(_matches(key, schema["propertyNames"])
                    for key in value)) and
                len(value) <= schema.get("maxProperties", float("inf")) and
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


def _permitted_measurement_names(objective_indicators=()):
    names = {"score"}
    for indicator in objective_indicators or ():
        name = indicator.get("name") if isinstance(indicator, dict) else indicator
        if isinstance(name, str) and name.strip():
            names.add(name)
    return names


def response_schema(max_words=300, objective_indicators=()):
    """Allow numerical readings for indicators defined by the same response."""
    schema = deepcopy(SCHEMA)
    schema["properties"]["objects"]["maxItems"] = OBJECT_CLASS_LIMIT
    schema["properties"]["memory"]["items"]["maxLength"] = max(0, int(max_words)) * 16
    schema["properties"]["measurements"] = {
        "type": "object",
        "properties": {name: _value_schema() for name in
            sorted(_permitted_measurement_names(objective_indicators))},
        "propertyNames": _text(80),
        "maxProperties": 25, "additionalProperties": _value_schema()}
    return schema


def validate(answer, keys=(), mouse_buttons=(), *, max_words=300, previous_player=None,
        existing_objects=None, existing_aliases=None, objective_indicators=()):
    if not isinstance(answer, dict):
        raise ValueError("V9 response must be an object")
    allowed_fields = SCHEMA["properties"]
    if set(answer) - allowed_fields.keys():
        raise ValueError("V9 response fields or values do not match the contract")
    policy = {}
    for field, schema in POLICY_FIELDS.items():
        if field in answer:
            if not _matches(answer[field], schema):
                raise ValueError(f"invalid V9 {field}")
            policy[field] = deepcopy(answer[field])
    controls = policy.get("controls", {})
    movement = [row["key"] for row in controls.get("movement", ())]
    if set(movement) - set(keys) or len(set(movement)) != len(movement):
        raise ValueError("unsupported or duplicate movement key")
    if controls.get("aim") == "cursor" and not mouse_buttons:
        raise ValueError("unsupported cursor control")
    bindings = [controls[field] for field in ("attack", "interact", "shoot")
        if field in controls]
    actions = controls.get("actions", ())
    names = [row["name"] for row in actions]
    if any(not name.strip() or name == "wait" for name in names) or len(set(names)) != len(names):
        raise ValueError("named action names must be distinct and nonempty")
    if any(not row["key"] and not row["mouse_button"] for row in actions):
        raise ValueError("named action requires an input")
    for row in [*bindings, *actions]:
        if ((row["key"] is not None and row["key"] not in keys) or
                (row["mouse_button"] is not None and row["mouse_button"] not in mouse_buttons)):
            raise ValueError("unsupported strategic control")
    stage_ids = set()
    for row in policy.get("behaviour_sequence", ()):
        if not row["id"].strip() or row["id"] in stage_ids:
            raise ValueError("stage IDs must be distinct and nonempty")
        stage_ids.add(row["id"])
        row.setdefault("target", None)
        row.setdefault("priority", 1.0)
        row.setdefault("duration_ms", 200)
        row.setdefault("max_attempts", 1)
        if int(row["max_attempts"]) != row["max_attempts"]:
            raise ValueError("stage max_attempts must be an integer")
        for field in ("start_conditions", "success_conditions", "interrupt_conditions"):
            row.setdefault(field, [])
        for field in ("start_conditions", "success_conditions", "interrupt_conditions"):
            for condition in row[field]:
                if condition.get("class_id") and condition["target"] is None:
                    condition["target"] = {"colour": None, "shape": None, "size": None}
        prompt_v8.validate_stage_conditions(row)
        if row["behaviour"] == "action" and not row.get("action_name"):
            raise ValueError("action stage requires a named binding")
        if row["behaviour"] == "wait":
            if row["target"] is not None or row.get("action_name") or row.get("class_id"):
                raise ValueError("wait stage only accepts timing and conditions")
        elif row["target"] is None and not row.get("class_id") and row["behaviour"] not in {
                "action", "attack", "interact", "shoot"}:
            raise ValueError("spatial stage requires a target")
    if "measurements" not in answer:
        raise ValueError("V9 response fields or values do not match the contract")

    rejections = []
    objective_indicators = tuple(objective_indicators or ())

    def reject(field, reason, *, index=None, attributes=(), class_id=None):
        row = {"class_id": class_id or field, "field": field,
            "attributes": list(attributes), "reason": reason}
        if index is not None:
            row["index"] = index
        rejections.append(row)

    properties = TARGET_PROPERTIES
    player_raw = answer.get("player")
    if "player" in answer and not isinstance(player_raw, dict):
        reject("player", "field container does not match the V9 schema")
        player_raw = None
    prior_descriptor = previous_player.get("identity", {}) if isinstance(
        previous_player, dict) else {}
    prior_descriptor = prior_descriptor if isinstance(prior_descriptor, dict) else {}
    player = None
    if isinstance(player_raw, dict):
        invalid = [key for key, value in player_raw.items()
            if key not in properties or not _matches(value, properties.get(key, {}))]
        if invalid:
            reject("player", "unsupported or invalid supplied attribute",
                attributes=invalid)
        else:
            merged = {**prior_descriptor, **player_raw}
            if all(key in properties and _matches(value, properties[key])
                    for key, value in merged.items()):
                player = merged or None
            else:
                reject("player", "merged player descriptor is invalid",
                    attributes=list(player_raw))

    objects_raw = answer.get("objects", ())
    if "objects" in answer and not isinstance(objects_raw, list):
        reject("objects", "field container does not match the V9 schema")
        objects_raw = ()
    objects = []
    existing_objects = existing_objects if isinstance(existing_objects, dict) else {}
    object_rows = list(objects_raw)
    for index, _raw in enumerate(object_rows[OBJECT_CLASS_LIMIT:], OBJECT_CLASS_LIMIT):
        reject("objects", f"collection exceeds the {OBJECT_CLASS_LIMIT}-item schema limit",
            index=index, attributes=("objects",))
    budget = max(0, int(max_words))
    for index, raw in enumerate(object_rows[:OBJECT_CLASS_LIMIT]):
        rejection_reason = "unsupported or invalid supplied attribute"
        if not isinstance(raw, dict) or not isinstance(raw.get("id"), str) or not raw["id"].strip():
            reject("objects", "class ID must be a non-empty string", index=index,
                attributes=("id",), class_id="unknown")
            continue
        requested_id = raw["id"]
        if len(requested_id) > 80:
            reject("objects", "class ID exceeds the 80-character schema limit",
                index=index, attributes=("id",), class_id="unknown")
            continue
        identifier = requested_id
        invalid = []
        invalid.extend(key for key in raw if key not in OBJECT["properties"])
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
        if "priority" in raw:
            if _matches(raw["priority"], OBJECT["properties"]["priority"]):
                row["priority"] = float(raw["priority"])
            else:
                invalid.append("priority")
        for field in ("action_name", "resource_indicator", "critical_threshold"):
            if field in raw:
                if _matches(raw[field], OBJECT["properties"][field]):
                    row[field] = raw[field]
                else:
                    invalid.append(field)
        if "effect" in raw:
            effect = raw["effect"]
            if isinstance(effect, dict):
                long_names = [name for name in effect if isinstance(name, str) and len(name) > 80]
                if long_names:
                    invalid.append("effect")
                    rejection_reason = "effect indicator name exceeds the 80-character schema limit"
                elif _matches(effect, OBJECT["properties"]["effect"]):
                    row["effect"] = dict(effect)
                else:
                    invalid.append("effect")
                    rejection_reason = "effect definition does not match the V9 schema"
            else:
                invalid.append("effect")
                rejection_reason = "effect definition does not match the V9 schema"
        if "remove" in raw:
            if type(raw["remove"]) is bool:
                row["remove"] = raw["remove"]
            else:
                invalid.append("remove")
        if invalid:
            reject("objects", rejection_reason,
                index=index, attributes=sorted(set(invalid)), class_id=requested_id)
            continue
        if row.get("remove") is not True and identifier not in existing_objects:
            required = ("colour", "shape", "size", "behaviour", "priority")
            missing = [key for key in required if key not in row]
            if missing:
                reject("objects", "new class definition is incomplete", index=index,
                    attributes=missing, class_id=requested_id)
                continue
        objects.append(row)

    from .strategy import merge_objective_indicators, validate_objective_indicators

    discovered = []
    indicator_rows = answer.get("objective_indicators", [])
    if not isinstance(indicator_rows, list) or len(indicator_rows) > 24:
        reject("objective_indicators", "expected at most 24 indicator definitions")
        indicator_rows = []
    for index, row in enumerate(indicator_rows):
        if not _matches(row, INDICATOR):
            reject("objective_indicators", "invalid indicator definition", index=index)
            continue
        name = row["name"].strip().casefold()
        try:
            discovered.extend(validate_objective_indicators([{"name": name,
                "kind": "score" if name == "score" else "resource",
                "reward_semantics": {key: value for key, value in row.items()
                    if key != "name"}}], allow_unlocated=True))
        except ValueError:
            reject("objective_indicators", "invalid indicator semantics", index=index,
                class_id=name)
    prior = [row for row in objective_indicators if isinstance(row, dict)
        and isinstance(row.get("name"), str) and "kind" in row]
    merged = merge_objective_indicators(prior, discovered)
    retained = {row["name"].casefold() for row in merged}
    discovered = list({row["name"]: row for row in discovered
        if row["name"] in retained}.values())
    previously_named = [row for row in objective_indicators if row not in prior]
    objective_indicators = [*previously_named, *merged]
    measurements_raw = answer["measurements"]
    if not isinstance(measurements_raw, dict):
        reject("measurements", "field container does not match the V9 schema")
        measurements_raw = {}
    permitted_names = {name.casefold(): name for name in
        _permitted_measurement_names(objective_indicators)}
    permitted_names["score"] = "score"
    measurements = {}
    invalid_measurement_names = set()
    for name, value in measurements_raw.items():
        canonical_name = permitted_names.get(name.strip().casefold()) if isinstance(name, str) else None
        if canonical_name is None:
            reject("measurements", "measurement name is not permitted",
                attributes=(name,) if isinstance(name, str) else ("name",))
            continue
        name = canonical_name
        if not _matches(value, _value_schema()):
            invalid_measurement_names.add(name)
            reject("measurements", "measurement value does not match the V9 schema",
                attributes=(name,))
            continue
        measurements[name] = value
    for indicator in objective_indicators or ():
        name = indicator.get("name") if isinstance(indicator, dict) else indicator
        if (isinstance(name, str) and name.strip() and
                name not in invalid_measurement_names):
            measurements.setdefault(name, None)

    memory_raw = answer.get("memory", ())
    if "memory" in answer and not isinstance(memory_raw, list):
        reject("memory", "field container does not match the V9 schema")
        memory_raw = ()
    memory = []
    words = 0
    max_memory_length = budget * 16
    memory_rows = list(memory_raw)
    for index, _note in enumerate(memory_rows[32:], 32):
        reject("memory", "collection exceeds the 32-item schema limit", index=index,
            attributes=("memory",))
    for index, note in enumerate(memory_rows[:32]):
        if not isinstance(note, str) or len(note) > max_memory_length:
            reject("memory", "memory entry does not match the V9 schema", index=index,
                attributes=("memory",))
            continue
        available = max(0, budget - words)
        clipped = " ".join(note.split()[:available])
        if clipped:
            memory.append(clipped)
            words += len(clipped.split())
        if words >= budget:
            break

    failures_raw = answer.get("gameplay_failures", ())
    if "gameplay_failures" in answer and not isinstance(failures_raw, list):
        reject("gameplay_failures", "field container does not match the V9 schema")
        failures_raw = ()
    failures = []
    failure_rows = list(failures_raw)
    for index, _row in enumerate(failure_rows[8:], 8):
        reject("gameplay_failures", "collection exceeds the 8-item schema limit",
            index=index, attributes=("gameplay_failures",))
    for index, row in enumerate(failure_rows[:8]):
        if not _matches(row, FAILURE):
            reject("gameplay_failures", "gameplay failure does not match the V9 schema",
                index=index, attributes=("gameplay_failures",))
            continue
        failures.append(dict(row))

    result = {"measurements": measurements, **policy}
    if discovered:
        result["objective_indicators"] = discovered
    if player is not None:
        result["player"] = player
    if objects:
        result["objects"] = objects
    if memory:
        result["memory"] = memory
    if failures:
        result["gameplay_failures"] = failures
    if rejections:
        result["_object_rejections"] = rejections
    if sum(len(note.split()) for note in result.get("memory", ())) > budget:
        raise ValueError(f"V9 memory exceeds {budget} words")
    return result
