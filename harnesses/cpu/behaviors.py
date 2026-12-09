"""Small reusable closed-loop behavior primitives for CPU controllers."""
from __future__ import annotations

from dataclasses import dataclass
import json
import math
from typing import Sequence
from PIL import Image
from .perception import color_mask, connected_components, connected_component_mask



@dataclass(frozen=True, slots=True)
class FollowPathConfig:
    controls: dict[str, str]
    lookahead_px: float = 48.0
    completion_radius_px: float = 18.0
    max_waypoints: int = 128


@dataclass(frozen=True, slots=True)
class FollowPathResult:
    action: dict | None
    target: tuple[float, float] | None
    complete: bool
    reason: str
    progress_px: float = 0.0
    lateral_deviation_px: float = 0.0


def follow_path_step(player: tuple[float, float] | None,
                     path: Sequence[tuple[float, float]],
                     config: FollowPathConfig, *,
                     previous_progress_px: float = 0.0,
                     forward: str = "increasing",
                     discrete_keys=()) -> FollowPathResult:
    """Steer toward a point ahead on the nearest forward path segment."""
    points = [(float(x), float(y)) for x, y in path[:config.max_waypoints]
              if math.isfinite(float(x)) and math.isfinite(float(y))]
    if player is None or not points:
        return FollowPathResult(None, None, False, "player or path is unavailable")
    if forward not in {"increasing", "decreasing"}:
        return FollowPathResult(None, None, False, "path forward direction is invalid")
    if forward == "decreasing":
        points.reverse()
    if len(points) == 1:
        if math.dist(player, points[0]) <= config.completion_radius_px:
            return FollowPathResult(None, points[0], True, "path endpoint reached")
        target = points[0]
        progress, lateral = 0.0, 0.0
    else:
        lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
        starts = [0.0]
        for length in lengths:
            starts.append(starts[-1] + length)
        candidates = []
        for index, (a, b) in enumerate(zip(points, points[1:])):
            dx, dy = b[0]-a[0], b[1]-a[1]
            denom = dx*dx + dy*dy
            fraction = 0.0 if denom <= 1e-9 else max(0.0, min(1.0,
                ((player[0]-a[0])*dx + (player[1]-a[1])*dy) / denom))
            projected = (a[0]+fraction*dx, a[1]+fraction*dy)
            distance = math.dist(player, projected)
            along = starts[index] + fraction*lengths[index]
            if along + 1e-6 >= previous_progress_px:
                candidates.append((distance, along, index, fraction, projected))
        if not candidates:
            return FollowPathResult(None, None, False, "no forward path segment is applicable")
        lateral, progress, segment, fraction, projected = min(candidates, key=lambda row: (row[0], row[1]))
        progress = max(progress, previous_progress_px)
        target_distance = min(config.lookahead_px, starts[-1] - progress)
        target_along = progress + target_distance
        target = points[-1]
        for index, length in enumerate(lengths):
            if target_along <= starts[index+1] or index == len(lengths)-1:
                ratio = 0.0 if length <= 1e-9 else (target_along-starts[index])/length
                a, b = points[index], points[index+1]
                target = (a[0]+(b[0]-a[0])*ratio, a[1]+(b[1]-a[1])*ratio)
                break
        if (math.dist(player, points[-1]) <= config.completion_radius_px and
                progress >= max(0.0, starts[-1] - max(config.completion_radius_px * 2,
                                                       config.lookahead_px))):
            return FollowPathResult(None, points[-1], True, "path endpoint reached", starts[-1], lateral)
    dx, dy = target[0] - player[0], target[1] - player[1]
    directions = []
    if abs(dx) >= 4:
        directions.append(config.controls.get("right" if dx > 0 else "left"))
    if abs(dy) >= 4:
        directions.append(config.controls.get("down" if dy > 0 else "up"))
    keys = [key for key in directions if key]
    if len(keys) > 1 and set(keys).issubset(set(discrete_keys or ())):
        keys = [keys[0 if abs(dx) >= abs(dy) else 1]]
    if not keys:
        return FollowPathResult(None, target, False, "no applicable movement control")
    action = ({"action": "press_keys", "keys": keys, "duration": .2} if len(keys) > 1 else
              {"action": "press_key", "key": keys[0], "duration": .2})
    return FollowPathResult(action, target, False, "steer toward forward path lookahead",
                            progress, lateral)


def _movement_toward(player, target, controls, *, away=False, duration=.2,
                     discrete_keys=()):
    if player is None or target is None:
        return None
    dx, dy = target[0]-player[0], target[1]-player[1]
    if away: dx, dy = -dx, -dy
    keys = []
    if abs(dx) > 4: keys.append(controls.get("right" if dx > 0 else "left"))
    if abs(dy) > 4: keys.append(controls.get("down" if dy > 0 else "up"))
    keys = [key for key in keys if isinstance(key, str) and key]
    discrete = set(discrete_keys or ())
    if len(keys) > 1 and set(keys).issubset(discrete):
        # A simultaneous keydown is not a valid single step when both controls
        # are explicitly discrete. Choose the axis with more remaining
        # displacement and reevaluate against the next observation.
        keys = [keys[0 if abs(dx) >= abs(dy) else 1]]
    if len(keys) > 1: return {"action": "press_keys", "keys": keys, "duration": duration}
    if keys: return {"action": "press_key", "key": keys[0], "duration": duration}
    return {"action": "wait", "duration": duration}


def follow_target(player, target, *, controls, duration=.2, discrete_keys=()):
    """Parameterized action for approaching a fresh recognized target."""
    return _movement_toward(player, target, controls, duration=duration,
                            discrete_keys=discrete_keys)


def avoid_threat(player, threat, *, controls, duration=.2, obstacles=(),
                 velocity=(0.0, 0.0), threat_velocity=(0.0, 0.0), viewport=None):
    """Choose a short safe movement that avoids both a threat and obstacles."""
    if player is None or threat is None:
        return None
    threat_rows = [(tuple(map(float, threat)), tuple(map(float, threat_velocity)))]
    threat_rows.extend((tuple(map(float, position)), tuple(map(float, speed)))
        for position, speed in obstacles)
    bounds = ((0.0, 0.0, float(viewport[0] - 1), float(viewport[1] - 1))
        if viewport and len(viewport) == 2 else None)
    plan = plan_spatial_action(player, velocity, None, threat_rows,
        controls=controls, horizon_s=.6, step_s=.2, collision_radius_px=24.0,
        bounds=bounds)
    if plan and isinstance(plan.get("action"), dict):
        action = dict(plan["action"])
        if action.get("action") == "wait":
            return {"action": "wait", "duration": duration}
        action["duration"] = duration
        action["_predicted_threat_clearance_px"] = plan.get("minimum_threat_distance_px")
        return action
    return _movement_toward(player, threat, controls, away=True, duration=duration)


def intercept_target(player, target, velocity, *, controls, lookahead_s=.35, duration=.2,
                     discrete_keys=()):
    """Predict a bounded target position and approach it."""
    if player is None or target is None or velocity is None:
        return None
    horizon = max(0.0, min(1.5, float(lookahead_s)))
    predicted = (target[0]+velocity[0]*horizon, target[1]+velocity[1]*horizon)
    return _movement_toward(player, predicted, controls, duration=duration,
                            discrete_keys=discrete_keys)


def rotational_steering(position, heading, target, *, accelerate, reverse,
                        turn_left, turn_right, turn_deadband=.14,
                        reverse_threshold=-.5):
    """Choose thrust and turn inputs from observed heading and target bearing."""
    if position is None or heading is None or target is None:
        return []
    hx, hy = map(float, heading)
    dx, dy = float(target[0]) - float(position[0]), float(target[1]) - float(position[1])
    hlen, dlen = math.hypot(hx, hy), math.hypot(dx, dy)
    if hlen < 1e-6 or dlen < 1e-6:
        return [accelerate] if accelerate else []
    hx, hy, dx, dy = hx / hlen, hy / hlen, dx / dlen, dy / dlen
    cross, dot = hx * dy - hy * dx, hx * dx + hy * dy
    turn = turn_right if cross > turn_deadband else (
        turn_left if cross < -turn_deadband else None)
    thrust = (reverse if dot < reverse_threshold else accelerate)
    return [key for key in (thrust, turn) if isinstance(key, str) and key]


def plan_spatial_action(position, velocity, target, threats, *, controls,
                        max_speed_px_s=160.0, acceleration_px_s2=500.0,
                        inertia_s=.25, response_delay_s=0.0,
                        horizon_s=.6, step_s=.2, collision_radius_px=24.0,
                        bounds=None):
    """Shared bounded planner used by CPU exploration and native behavior plans."""
    from .spatial import MotionParameters, plan_short_horizon
    result = plan_short_horizon(position, velocity, target, threats,
        controls=controls, model=MotionParameters(float(max_speed_px_s),
            float(acceleration_px_s2), float(inertia_s), float(response_delay_s)),
        horizon_s=float(horizon_s), step_s=float(step_s),
        collision_radius_px=float(collision_radius_px), bounds=bounds)
    return result


def maintain_position(player, desired, *, controls, tolerance_px=12.0, duration=.2,
                      discrete_keys=()):
    """Correct drift from a desired point and otherwise hold position."""
    if player is None or desired is None:
        return None
    if math.dist(player, desired) <= max(0.0, float(tolerance_px)):
        return {"action": "wait", "duration": duration}
    return _movement_toward(player, desired, controls, duration=duration,
                            discrete_keys=discrete_keys)


def repeat_interaction(action: dict, *, allowed_keys=(), allow_mouse=True):
    """Return a validated copy of one documented interaction action."""
    if not isinstance(action, dict) or action.get("action") not in {
            "press_key", "press_keys", "click", "click_hold"}:
        return None
    kind = action["action"]
    if kind == "press_key":
        if (set(action) - {"action", "key", "duration"} or
                not isinstance(action.get("key"), str) or
                action["key"] not in set(allowed_keys)):
            return None
    elif kind == "press_keys":
        keys = action.get("keys")
        if (set(action) - {"action", "keys", "duration"} or
                not isinstance(keys, (list, tuple)) or not keys or
                any(not isinstance(key, str) for key in keys) or
                len(set(keys)) != len(keys) or not set(keys).issubset(set(allowed_keys))):
            return None
    else:
        if not allow_mouse or set(action) - {"action", "x", "y", "button", "duration", "coordinate_space"}:
            return None
        x, y = action.get("x"), action.get("y")
        if (isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x < 0 or
                isinstance(y, bool) or not isinstance(y, (int, float)) or not math.isfinite(y) or y < 0 or
                action.get("button", "left") not in {"left", "right", "middle"}):
            return None
    if "duration" in action and (isinstance(action["duration"], bool) or
            not isinstance(action["duration"], (int, float)) or
            not math.isfinite(action["duration"]) or not .05 <= action["duration"] <= .2):
        return None
    result = dict(action)
    if kind in {"click", "click_hold"}:
        result.setdefault("coordinate_space", "normalized" if max(result["x"], result["y"]) <= 1 else "pixels")
    return result


BEHAVIOR_TYPES = {"follow_target", "avoid_threat", "intercept_target",
                  "maintain_position", "repeat_interaction", "follow_path"}

SPATIAL_MEASURES = {
    "distance_px", "horizontal_offset_px", "vertical_offset_px",
    "relative_direction_x", "relative_direction_y", "relative_direction",
    "alignment_x_px", "alignment_y_px", "relative_velocity_x_px_s",
    "relative_velocity_y_px_s", "relative_speed_px_s",
}


def _validate_behavior_condition(condition: object, *, label: str) -> dict:
    if not isinstance(condition, dict):
        raise ValueError(f"{label} must be a predicate object")
    if not condition:
        return {}
    kind = condition.get("kind")
    allowed_fields = {
        "indicator": {"kind", "indicator_id", "operator", "value"},
        "lifecycle": {"kind", "state"},
        "entity_present": {"kind", "entity_type"},
        "entity_absent": {"kind", "entity_type"},
        "spatial": {"kind", "entity_type", "reference_entity_type", "measure",
                    "operator", "value", "threshold_px"},
        "always": {"kind"},
    }
    if kind not in allowed_fields or set(condition) - allowed_fields[kind]:
        raise ValueError(f"{label} has an unsupported predicate")
    if kind in {"entity_present", "entity_absent"} and not (
            isinstance(condition.get("entity_type"), str) and condition["entity_type"].strip()):
        raise ValueError(f"{label} entity predicate requires entity_type")
    if kind == "lifecycle" and not (
            isinstance(condition.get("state"), str) and condition["state"].strip()):
        raise ValueError(f"{label} lifecycle predicate requires state")
    if kind == "indicator":
        missing = {"indicator_id", "operator", "value"} - set(condition)
        if missing:
            raise ValueError(f"{label} indicator predicate requires {sorted(missing)[0]}")
        if (not isinstance(condition.get("indicator_id"), str) or not condition["indicator_id"] or
                condition.get("operator") not in {"eq", "ne", "gt", "gte", "lt", "lte"} or
                not isinstance(condition.get("value"), (bool, str, int, float)) or
                (isinstance(condition.get("value"), float) and
                 not math.isfinite(condition["value"]))):
            raise ValueError(f"{label} indicator predicate has invalid operator or scalar value")
    if kind == "spatial":
        if not isinstance(condition.get("entity_type"), str) or not condition["entity_type"].strip():
            raise ValueError(f"{label} spatial predicate requires entity_type")
        measure = condition.get("measure")
        if measure not in SPATIAL_MEASURES:
            raise ValueError(f"{label} spatial predicate has an unsupported measure")
        categorical = measure in {"relative_direction_x", "relative_direction_y", "relative_direction"}
        operators = {"eq", "ne"} if categorical else {"eq", "ne", "gt", "gte", "lt", "lte"}
        expected = condition.get("value")
        if condition.get("operator") not in operators:
            raise ValueError(f"{label} spatial predicate has an invalid comparison operator")
        if categorical:
            values = ({"left", "right", "aligned"} if measure == "relative_direction_x" else
                      {"above", "below", "aligned"} if measure == "relative_direction_y" else
                      {"left", "right", "up", "down", "up-left", "up-right",
                       "down-left", "down-right", "aligned-x", "aligned-y"})
            if not isinstance(expected, str) or expected not in values:
                raise ValueError(f"{label} spatial direction value is invalid")
        elif isinstance(expected, bool) or not isinstance(expected, (int, float)) or not math.isfinite(expected):
            raise ValueError(f"{label} spatial threshold must be finite numeric")
        threshold = condition.get("threshold_px", 8)
        if (isinstance(threshold, bool) or not isinstance(threshold, (int, float)) or
                not math.isfinite(threshold) or not 0 <= threshold <= 512):
            raise ValueError(f"{label} direction threshold must be between 0 and 512 pixels")
        reference = condition.get("reference_entity_type")
        if reference is not None and (not isinstance(reference, str) or not reference.strip()):
            raise ValueError(f"{label} reference_entity_type must be a nonempty string")
    return dict(condition)


def _fresh_spatial_entity(row: dict) -> bool:
    try:
        x, y = row.get("centroid", row.get("position"))
        freshness = float(row["freshness_s"])
        confidence = float(row.get("confidence", 0.0))
        missed = int(row.get("missed_observations", 0))
    except (TypeError, ValueError, KeyError):
        return False
    return (math.isfinite(float(x)) and math.isfinite(float(y)) and
        math.isfinite(freshness) and 0 <= freshness <= .6 and
        math.isfinite(confidence) and confidence >= .45 and missed == 0)


def spatial_condition_value(condition: dict, entities: list[dict]) -> float | str | None:
    """Read one fresh pairwise relation using the shared spatial relation model."""
    targets = [row for row in entities if row.get("entity_type") == condition.get("entity_type")
        and _fresh_spatial_entity(row)]
    reference_type = condition.get("reference_entity_type")
    if reference_type:
        sources = [row for row in entities if row.get("entity_type") == reference_type
            and _fresh_spatial_entity(row)]
    else:
        sources = [row for row in entities
            if str(row.get("semantic_role", "")).casefold() in {"player", "avatar"}
            and _fresh_spatial_entity(row)]
    if not sources or not targets:
        return None
    from .spatial import spatial_relation
    source = max(sources, key=lambda row: float(row.get("confidence", 0)))
    relations = []
    for target in targets:
        try:
            relations.append((spatial_relation(source, target,
                horizontal_tolerance_px=float(condition.get("threshold_px", 8)),
                vertical_tolerance_px=float(condition.get("threshold_px", 8))), target))
        except (TypeError, ValueError):
            continue
    if not relations:
        return None
    relation, _target = min(relations, key=lambda pair: pair[0].distance_px)
    dx, dy = relation.delta
    vx, vy = relation.relative_velocity
    return {
        "distance_px": relation.distance_px,
        "horizontal_offset_px": dx,
        "vertical_offset_px": dy,
        "relative_direction_x": ("left" if dx < -float(condition.get("threshold_px", 8)) else
            "right" if dx > float(condition.get("threshold_px", 8)) else "aligned"),
        "relative_direction_y": ("above" if dy < -float(condition.get("threshold_px", 8)) else
            "below" if dy > float(condition.get("threshold_px", 8)) else "aligned"),
        "relative_direction": relation.direction,
        "alignment_x_px": abs(dx), "alignment_y_px": abs(dy),
        "relative_velocity_x_px_s": vx, "relative_velocity_y_px_s": vy,
        "relative_speed_px_s": math.hypot(vx, vy),
    }[condition["measure"]]


def spatial_condition_matches(condition: dict, entities: list[dict]) -> bool:
    """Evaluate a validated spatial comparison; unavailable tracks never match."""
    actual = spatial_condition_value(condition, entities)
    if actual is None:
        return False
    expected, operator = condition["value"], condition["operator"]
    if isinstance(actual, str):
        return actual == expected if operator == "eq" else actual != expected
    expected = float(expected)
    return {"eq": math.isclose(actual, expected, abs_tol=.01),
        "ne": not math.isclose(actual, expected, abs_tol=.01),
        "gt": actual > expected, "gte": actual >= expected,
        "lt": actual < expected, "lte": actual <= expected}[operator]


def validate_reusable_behavior(value: object, *, allowed_keys=(), allow_mouse=True) -> dict:
    """Validate the compact, model-produced behavior definition before activation."""
    if not isinstance(value, dict):
        raise ValueError("reusable_behavior must be an object")
    required = {"behavior_type", "objective", "target_entity_type", "target_region",
                "controls", "parameters", "completion_condition", "failure_condition"}
    if set(value) != required:
        raise ValueError("reusable_behavior fields do not match the V8.4 contract")
    kind = value["behavior_type"]
    if kind not in BEHAVIOR_TYPES:
        raise ValueError("unsupported reusable behavior type")
    if not isinstance(value["objective"], str) or not value["objective"].strip() or len(value["objective"]) > 160:
        raise ValueError("behavior objective must be concise nonempty text")
    entity = value["target_entity_type"]
    if entity is not None and (not isinstance(entity, str) or not entity.strip() or len(entity) > 64):
        raise ValueError("target_entity_type must be null or a short entity type")
    region = value["target_region"]
    if region is not None and (not isinstance(region, (list, tuple)) or len(region) != 4 or
            any(isinstance(item, bool) or not isinstance(item, (int, float)) or
                not math.isfinite(item) or not 0 <= item <= 1 for item in region) or
            region[2] <= 0 or region[3] <= 0 or region[0] + region[2] > 1 or region[1] + region[3] > 1):
        raise ValueError("target_region must be a normalized nonempty rectangle")
    if kind in {"follow_target", "intercept_target", "avoid_threat"} and not entity:
        raise ValueError(f"{kind} requires target_entity_type")
    if kind == "maintain_position" and region is None and not entity:
        raise ValueError("maintain_position requires a target_region or target_entity_type")
    if kind == "avoid_threat" and not region and not entity:
        raise ValueError("avoid_threat requires a threat target")
    controls = value["controls"]
    if not isinstance(controls, dict) or set(controls) - {"up", "down", "left", "right"}:
        raise ValueError("behavior controls must map directions to documented keys")
    controls = {direction: key for direction, key in controls.items() if key is not None}
    allowed = set(allowed_keys)
    for key in controls.values():
        if not isinstance(key, str) or key not in allowed:
            raise ValueError("behavior control is not in the documented allowed-key set")
    parameters = value["parameters"]
    if not isinstance(parameters, dict):
        raise ValueError("behavior parameters must be a bounded object")
    parameters = {name: item for name, item in parameters.items() if item is not None}
    if len(parameters) > 8:
        raise ValueError("behavior parameters must be a bounded object")
    interaction = parameters.get("interaction")
    if kind == "repeat_interaction" and interaction is None:
        raise ValueError("repeat_interaction requires a documented interaction action")
    if isinstance(interaction, dict):
        parameters["interaction"] = {name: item for name, item in interaction.items()
                                     if item is not None}
    for name in ("lookahead_s", "lookahead_px", "tolerance_px", "duration_s"):
        if name in parameters and (isinstance(parameters[name], bool) or
                not isinstance(parameters[name], (int, float)) or not math.isfinite(parameters[name])):
            raise ValueError(f"behavior parameter {name} must be finite numeric")
    if parameters.get("alignment", "both") not in {"both", "x", "y"}:
        raise ValueError("behavior alignment must be both, x or y")
    if not .05 <= float(parameters.get("duration_s", .2)) <= .2:
        raise ValueError("behavior duration must fit the 200 ms decision cadence")
    if kind == "follow_path":
        ranges = parameters.get("path_color_ranges")
        if not isinstance(ranges, list) or not 1 <= len(ranges) <= 4:
            raise ValueError("follow_path requires one to four path_color_ranges")
        for color_range in ranges:
            if not isinstance(color_range, dict) or set(color_range) != {"lower", "upper"}:
                raise ValueError("path color range must contain lower and upper bounds")
            lower, upper = color_range["lower"], color_range["upper"]
            if (not isinstance(lower, list) or not isinstance(upper, list) or
                    len(lower) != 3 or len(upper) != 3 or
                    any(isinstance(channel, bool) or not isinstance(channel, int) or
                        not 0 <= channel <= 255 for channel in (*lower, *upper))):
                raise ValueError("path color bounds must contain three channels in 0..255")
        if parameters.get("color_space", "RGB") not in {"RGB", "HSV"}:
            raise ValueError("path color_space must be RGB or HSV")
        if parameters.get("forward", "auto") not in {"auto", "increasing", "decreasing"}:
            raise ValueError("path forward must be auto, increasing or decreasing")
    conditions = {}
    for name in ("completion_condition", "failure_condition"):
        condition = {key: item for key, item in value[name].items() if item is not None} \
            if isinstance(value[name], dict) else value[name]
        if isinstance(condition, dict) and len(condition) > 7:
            raise ValueError(f"{name} must be a bounded predicate object")
        conditions[name] = _validate_behavior_condition(condition, label=name)
    interaction = parameters.get("interaction")
    if interaction is not None and repeat_interaction(interaction,
            allowed_keys=allowed, allow_mouse=allow_mouse) is None:
        raise ValueError("behavior interaction is not a documented valid action")
    return {**value, "target_region": list(region) if region is not None else None,
            "controls": dict(controls), "parameters": dict(parameters),
            "completion_condition": conditions["completion_condition"],
            "failure_condition": conditions["failure_condition"]}


def validate_behavior_plan(value: object, *, allowed_keys=(), allow_mouse=True,
                           max_steps: int = 6) -> list[dict]:
    """Validate a bounded declarative composition of existing behavior primitives."""
    if (not isinstance(value, dict) or set(value) - {"mode", "steps"} or
            "steps" not in value):
        raise ValueError("behavior_plan requires steps and optional mode")
    mode = value.get("mode", "priority")
    if mode not in {"priority", "sequence"}:
        raise ValueError("behavior_plan mode must be priority or sequence")
    steps = value["steps"]
    if not isinstance(steps, list) or not 1 <= len(steps) <= max_steps:
        raise ValueError(f"behavior_plan must contain 1..{max_steps} steps")
    normalized, seen = [], set()
    for index, row in enumerate(steps):
        if not isinstance(row, dict) or set(row) != {"id", "priority", "condition", "behavior"}:
            raise ValueError(f"behavior_plan step {index} has invalid fields")
        step_id, priority = row["id"], row["priority"]
        if not isinstance(step_id, str) or not step_id or len(step_id) > 64 or step_id in seen:
            raise ValueError("behavior_plan step IDs must be unique nonempty strings")
        if (isinstance(priority, bool) or not isinstance(priority, (int, float)) or
                not math.isfinite(priority) or not -100 <= priority <= 100):
            raise ValueError("behavior_plan priority must be finite and between -100 and 100")
        condition = row["condition"]
        if not isinstance(condition, dict) or not condition:
            raise ValueError("behavior_plan conditions must be nonempty predicates")
        condition = _validate_behavior_condition(condition,
            label=f"behavior_plan step {step_id} condition")
        behavior = validate_reusable_behavior(row["behavior"],
            allowed_keys=allowed_keys, allow_mouse=allow_mouse)
        if mode == "sequence" and not (behavior["completion_condition"] or
                                        behavior["failure_condition"]):
            raise ValueError(f"sequential step {step_id} requires completion or failure condition")
        seen.add(step_id)
        normalized.append({"id": step_id, "priority": float(priority),
            "condition": dict(condition), "behavior": behavior, "sequence": index,
            "_plan_mode": mode})
    return normalized


def select_behavior_plan_step(plan: list[dict], *, entities: list[dict],
                              lifecycle_state: str | None = None,
                              indicator_states: dict | None = None,
                              completed_steps=(), plan_state: dict | None = None) -> dict | None:
    """Select priority plans or advance a resumable sequential behavior plan."""
    if not plan:
        return None
    mode = plan[0].get("_plan_mode", "priority")
    indicators = indicator_states or {}
    state = plan_state if plan_state is not None else {}
    signature = json.dumps([(step["id"], step["priority"], step["condition"],
        step["behavior"]) for step in plan], sort_keys=True, default=str,
        separators=(",", ":"))
    if state.get("signature") != signature or state.get("mode") != mode:
        state.clear()
        state.update(signature=signature, mode=mode, cursor=0,
            completed_steps=[], failed_steps=[], active_step_id=None,
            sequence_failed=False)
    completed = set(completed_steps) | set(state.get("completed_steps", ()))
    failed = set(state.get("failed_steps", ()))

    def matches(condition: dict) -> bool:
        if not condition:
            return False
        kind = condition["kind"]
        if kind == "always":
            return True
        if kind in {"entity_present", "entity_absent"}:
            present = any(row.get("entity_type") == condition["entity_type"] and
                row.get("confidence", 0) >= .45 and row.get("missed_observations", 0) == 0
                for row in entities)
            return present if kind == "entity_present" else not present
        if kind == "lifecycle":
            return lifecycle_state == condition["state"]
        if kind == "spatial":
            return spatial_condition_matches(condition, entities)
        current = indicators.get(condition["indicator_id"])
        if current is None:
            return False
        operator, expected = condition["operator"], condition["value"]
        try:
            actual, expected = float(current), float(expected)
        except (TypeError, ValueError):
            return current == expected if operator == "eq" else current != expected if operator == "ne" else False
        return {"eq": actual == expected, "ne": actual != expected,
            "gt": actual > expected, "gte": actual >= expected,
            "lt": actual < expected, "lte": actual <= expected}.get(operator, False)

    by_id = {step["id"]: step for step in plan}
    active_id = state.get("active_step_id")
    if active_id in by_id and active_id not in completed and active_id not in failed:
        active = by_id[active_id]
        behavior = active["behavior"]
        failed_now = matches(behavior["failure_condition"])
        completed_now = matches(behavior["completion_condition"])
        if failed_now:
            failed.add(active_id)
            state["failed_steps"] = [step["id"] for step in plan if step["id"] in failed]
            if mode == "sequence" and active.get("sequence") == state.get("cursor"):
                state["sequence_failed"] = True
            state["active_step_id"] = None
        elif completed_now:
            completed.add(active_id)
            state["completed_steps"] = [step["id"] for step in plan if step["id"] in completed]
            state["active_step_id"] = None
            if mode == "sequence" and active.get("sequence") == state.get("cursor"):
                cursor = int(state.get("cursor", 0)) + 1
                while cursor < len(plan) and plan[cursor]["id"] in completed | failed:
                    cursor += 1
                state["cursor"] = cursor
        elif not matches(active["condition"]):
            # Pause the step but keep the sequence cursor so it can resume.
            state["active_step_id"] = None

    if mode == "sequence" and state.get("sequence_failed"):
        return None
    eligible = [step for step in plan if step["id"] not in completed and
        step["id"] not in failed and matches(step["condition"])]
    if not eligible:
        state["active_step_id"] = None
        return None
    if mode == "sequence":
        cursor = int(state.get("cursor", 0))
        while cursor < len(plan) and plan[cursor]["id"] in completed | failed:
            cursor += 1
        state["cursor"] = cursor
        current = plan[cursor] if cursor < len(plan) else None
        if current is None:
            state["active_step_id"] = None
            return None
        interrupts = [step for step in eligible if step["id"] != current["id"] and
            step["priority"] > current["priority"]]
        selected = max(interrupts, key=lambda step: (step["priority"], -step["sequence"]),
            default=current if current in eligible else None)
    else:
        selected = max(eligible, key=lambda step: (step["priority"], -step["sequence"]))
    if selected is None:
        state["active_step_id"] = None
        return None
    state["active_step_id"] = selected["id"]
    return selected


def reusable_behavior_step(definition: dict, *, entities: list[dict], player=None,
                           player_velocity=(0.0, 0.0),
                           controls: dict[str, str], allowed_keys=(), allow_mouse=True,
                           viewport=(1280, 720), state: dict | None = None,
                           discrete_keys=()) -> dict | None:
    """Execute one observation-scoped step of a validated reusable behavior."""
    state = state if state is not None else {}
    kind = definition["behavior_type"]
    params = definition["parameters"]
    entity_type = definition.get("target_entity_type")
    candidates = [item for item in entities if item.get("entity_type") == entity_type and
        (definition.get("_target_track_id") is None or
         str(item.get("track_id")) == str(definition.get("_target_track_id"))) and
        float(item.get("confidence", 0.0)) >= .45 and
        int(item.get("missed_observations", 0)) == 0 and
        float(item.get("freshness_s", 0.0)) <= .6]
    target = max(candidates, key=lambda item: float(item.get("confidence", 0.0)), default=None)
    if kind == "avoid_threat":
        target = min(candidates, key=lambda item: math.dist(player, item["centroid"])) if player and candidates else target
        if target is None:
            return None
        obstacles = [(row["centroid"], (0.0, 0.0)) for row in entities
            if row.get("semantic_role") in {"obstacle", "wall", "blocker"} and
            row.get("centroid") is not None and row is not target and
            float(row.get("confidence", 0.0)) >= .45 and
            int(row.get("missed_observations", 0)) == 0 and
            float(row.get("freshness_s", 0.0)) <= .6]
        return avoid_threat(player, target["centroid"], controls=controls,
            duration=float(params.get("duration_s", .2)), obstacles=obstacles,
            velocity=tuple(player_velocity or (0.0, 0.0)),
            threat_velocity=tuple(target.get("velocity") or (0.0, 0.0)), viewport=viewport)
    if kind in {"follow_target", "intercept_target"}:
        if target is None or player is None:
            return None
        if kind == "intercept_target":
            return intercept_target(player, target["centroid"], target.get("velocity", (0, 0)),
                controls=controls, lookahead_s=float(params.get("lookahead_s", .35)),
                duration=float(params.get("duration_s", .2)),
                discrete_keys=discrete_keys)
        return follow_target(player, target["centroid"], controls=controls,
                             duration=float(params.get("duration_s", .2)),
                             discrete_keys=discrete_keys)
    if kind == "maintain_position":
        region = definition.get("target_region")
        target_entity = target if entity_type else None
        if player is None or (region is None and target_entity is None):
            return None
        if target_entity is not None:
            box = target_entity.get("bbox")
            if not isinstance(box, (list, tuple)) or len(box) != 4:
                return None
            alignment = params.get("alignment", "both")
            if alignment == "x":
                desired = (float(target_entity["centroid"][0]), float(player[1]))
                tolerance = max(float(params.get("tolerance_px", 12)),
                    (float(box[2]) - float(box[0])) / 2)
            elif alignment == "y":
                desired = (float(player[0]), float(target_entity["centroid"][1]))
                tolerance = max(float(params.get("tolerance_px", 12)),
                    (float(box[3]) - float(box[1])) / 2)
            else:
                desired = tuple(map(float, target_entity["centroid"]))
                tolerance = float(params.get("tolerance_px", 12))
        else:
            desired = ((region[0] + region[2] / 2) * viewport[0],
                       (region[1] + region[3] / 2) * viewport[1])
            alignment = params.get("alignment", "both")
            if alignment == "x":
                desired = (desired[0], float(player[1]))
            elif alignment == "y":
                desired = (float(player[0]), desired[1])
            tolerance = float(params.get("tolerance_px", 12))
        return maintain_position(player, desired, controls=controls,
            tolerance_px=tolerance,
            duration=float(params.get("duration_s", .2)),
            discrete_keys=discrete_keys)
    if kind == "repeat_interaction":
        return repeat_interaction(params.get("interaction", {}),
                                  allowed_keys=allowed_keys, allow_mouse=allow_mouse)
    if kind == "follow_path":
        path_points = params.get("_path_points")
        if isinstance(path_points, (list, tuple)):
            try:
                points = [(float(x), float(y)) for x, y in path_points[:128]
                    if math.isfinite(float(x)) and math.isfinite(float(y))]
            except (TypeError, ValueError):
                points = []
            step = follow_path_step(player, points,
                FollowPathConfig(controls, lookahead_px=float(params.get("lookahead_px", 48))),
                previous_progress_px=float(state.get("path_progress_px", 0.0)),
                forward=str(params.get("forward", "increasing")),
                discrete_keys=discrete_keys)
            if step.progress_px > 0:
                state["path_progress_px"] = step.progress_px
            state["complete"] = step.complete
            return step.action
        image = params.get("image")
        ranges = params.get("path_color_ranges")
        if image is None or not ranges or player is None:
            return None
        image_player = (player[0] * image.width / viewport[0],
                        player[1] * image.height / viewport[1])
        points = extract_path_centerline(image, ranges,
            color_space=str(params.get("color_space", "RGB")),
            horizontal=bool(params.get("horizontal", True)), player_xy=image_player,
            forward="increasing")
        if not points:
            return None
        forward = str(params.get("forward", "auto"))
        path_signature = (image.size, tuple((round(x / 8), round(y / 8)) for x, y in
                                           points[::max(1, len(points)//12)]))
        if state.get("path_signature") != path_signature:
            state["path_signature"] = path_signature
            state.pop("path_progress_px", None)
            state.pop("path_direction", None)
        if forward == "auto":
            forward = state.get("path_direction")
            if forward not in {"increasing", "decreasing"}:
                forward = ("increasing" if math.dist(image_player, points[0]) <=
                           math.dist(image_player, points[-1]) else "decreasing")
                state["path_direction"] = forward
        step = follow_path_step(image_player, points,
            FollowPathConfig(controls, lookahead_px=float(params.get("lookahead_px", 48))),
            previous_progress_px=float(state.get("path_progress_px", 0.0)),
            forward=forward, discrete_keys=discrete_keys)
        state["path_progress_px"] = max(float(state.get("path_progress_px", 0.0)), step.progress_px)
        if step.complete:
            state["complete"] = True
        if step.action is None:
            return None
        action = dict(step.action)
        action["duration"] = float(params.get("duration_s", .2))
        return action
    return None


def extract_path_centerline(image: Image.Image, color_ranges: list[dict], *,
                           color_space: str = "RGB", horizontal: bool = True,
                           samples: int = 64, min_pixels: int = 2,
                           player_xy: tuple[float, float] | None = None,
                           forward: str = "auto") -> list[tuple[float, float]]:
    """Extract an ordered centerline from a color-segmented visible corridor."""
    if samples < 2 or min_pixels < 1:
        raise ValueError("samples and min_pixels must be positive")
    if not color_ranges:
        raise ValueError("at least one path color range is required")
    mask = color_mask(image, color_ranges, color_space=color_space)
    width, height = mask.size
    components = connected_components(mask, min_area=min_pixels)
    if not components:
        return []
    component = min(components, key=lambda item: math.dist(item.centroid, player_xy)) if player_xy else max(components, key=lambda item: item.area)
    seed = component.seed or (round(component.centroid[0]), round(component.centroid[1]))
    component_mask = connected_component_mask(mask, seed)
    if component_mask.getbbox() is None:
        return []
    mask = component_mask
    x0,y0,x1,y1 = component.bbox
    # Restrict extraction to the connected component selected near the player;
    # disconnected parallel paths can never pull the centerline between paths.
    pixels = mask.load()
    points = []
    for index in range(samples):
        if horizontal:
            x = round(x0 + index * max(0,x1-x0-1) / (samples-1))
            ys = [y for y in range(y0,y1) if pixels[x, y] > 0]
            if len(ys) >= min_pixels:
                points.append((float(x), sum(ys)/len(ys)))
        else:
            y = round(y0 + index * max(0,y1-y0-1) / (samples-1))
            xs = [x for x in range(x0,x1) if pixels[x, y] > 0]
            if len(xs) >= min_pixels:
                points.append((sum(xs)/len(xs), float(y)))
    if forward not in {"auto", "increasing", "decreasing"}:
        raise ValueError("forward must be auto, increasing, or decreasing")
    return points
