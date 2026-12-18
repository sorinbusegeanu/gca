from __future__ import annotations

import json
import statistics
from collections import defaultdict
from copy import deepcopy
from typing import Any

from jsonschema import Draft202012Validator


def validate_response(
    raw_text: str, variant: dict[str, Any], allowed_keys: list[str], *, mouse_enabled: bool,
    schema: dict[str, Any] | None = None,
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "schema_valid": False,
        "control_valid": False,
        "parsed_action": None,
        "validation_errors": [],
    }
    try:
        parsed = json.loads(raw_text)
    except (TypeError, json.JSONDecodeError) as exc:
        result["validation_errors"].append(f"invalid_json: {exc}")
        return result

    effective_schema = deepcopy(schema or variant["schema"])
    if variant["name"] == "A" and "keys" in effective_schema.get("properties", {}):
        effective_schema["properties"]["keys"]["items"]["enum"] = allowed_keys
        if not mouse_enabled:
            effective_schema["properties"]["mouse_dx"] = {"const": 0}
            effective_schema["properties"]["mouse_dy"] = {"const": 0}
            effective_schema["properties"]["mouse_buttons"] = {"type": "array", "maxItems": 0}
            effective_schema["properties"]["scroll"] = {"const": 0}
    elif variant["name"] != "A" and "steps" in effective_schema.get("properties", {}):
        effective_schema["properties"]["steps"]["items"]["properties"]["keys"]["items"]["enum"] = allowed_keys
        if not mouse_enabled:
            effective_schema["properties"]["mouse_dx"] = {"const": 0}
            effective_schema["properties"]["mouse_dy"] = {"const": 0}
            effective_schema["properties"]["scroll"] = {"const": 0}
            effective_schema["properties"]["steps"]["items"]["properties"]["mouse_buttons"] = {
                "type": "array", "maxItems": 0,
            }
    schema_errors = sorted(Draft202012Validator(effective_schema).iter_errors(parsed), key=lambda e: list(e.path))
    result["schema_valid"] = not schema_errors
    result["validation_errors"].extend(f"schema: {err.message}" for err in schema_errors)
    result["parsed_action"] = parsed

    action_items = parsed.get("steps", []) if variant["name"] != "A" and isinstance(parsed, dict) else [parsed]
    control_errors: list[str] = []
    for action in action_items:
        if not isinstance(action, dict):
            control_errors.append("action_step_not_object")
            continue
        keys = action.get("keys", [])
        unsupported = [key for key in keys if key not in allowed_keys]
        if unsupported:
            control_errors.append(f"unsupported_keys: {unsupported}")
        if not mouse_enabled:
            if action.get("mouse_buttons", []):
                control_errors.append("mouse_buttons_not_supported")
            if action.get("mouse_dx", 0) != 0 or action.get("mouse_dy", 0) != 0:
                control_errors.append("mouse_movement_not_supported")
            if action.get("scroll", 0) != 0:
                control_errors.append("scroll_not_supported")
    if variant["name"] != "A" and isinstance(parsed, dict) and not mouse_enabled:
        if parsed.get("mouse_dx", 0) != 0 or parsed.get("mouse_dy", 0) != 0:
            control_errors.append("mouse_movement_not_supported")
        if parsed.get("scroll", 0) != 0:
            control_errors.append("scroll_not_supported")
    result["control_valid"] = not control_errors
    result["validation_errors"].extend(control_errors)
    return result


def assess_action(parsed: dict[str, Any] | None, variant: dict[str, Any], scenario: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(parsed, dict):
        return {"intention_aligned": False, "repeats_ineffective_action": False, "accepted_action": False}
    steps = parsed.get("steps", []) if variant["name"] != "A" else [parsed]
    all_keys = {str(key).casefold() for step in steps if isinstance(step, dict) for key in step.get("keys", [])}
    all_buttons = {button for step in steps if isinstance(step, dict) for button in step.get("mouse_buttons", [])}
    expected = scenario.get("acceptable_actions", {})
    def matches(criteria: dict[str, Any]) -> bool:
        key_alternatives = criteria.get("keys_any_of", [])
        keys_ok = not key_alternatives or any(
            {str(key).casefold() for key in alternative}.issubset(all_keys) for alternative in key_alternatives
        )
        buttons_any = criteria.get("mouse_buttons_any_of", [])
        buttons_ok = not buttons_any or bool(set(buttons_any) & all_buttons)
        movement_ok = not criteria.get("requires_mouse_movement") or bool(parsed.get("mouse_dx") or parsed.get("mouse_dy"))
        return keys_ok and buttons_ok and movement_ok

    alternatives = expected.get("alternatives")
    action_ok = any(matches(item) for item in alternatives) if alternatives else matches(expected)
    repeated = False
    candidate_patterns = [
        ({str(key).casefold() for key in step.get("keys", [])}, set(step.get("mouse_buttons", [])))
        for step in steps if isinstance(step, dict)
    ]
    for example in scenario.get("ineffective_action_examples", []):
        example_keys = {str(key).casefold() for key in example.get("keys", [])}
        example_buttons = set(example.get("mouse_buttons", []))
        if any(keys == example_keys and buttons == example_buttons for keys, buttons in candidate_patterns):
            repeated = True
            break
    unique_steps = {
        json.dumps({"keys": step.get("keys", []), "mouse_buttons": step.get("mouse_buttons", [])}, sort_keys=True)
        for step in steps if isinstance(step, dict)
    }
    return {
        "intention_aligned": action_ok,
        "accepted_action": action_ok,
        "repeats_ineffective_action": repeated,
        "target_region_px": expected.get("target_region_px"),
        "action_step_count": len(steps),
        "unique_action_steps": len(unique_steps),
        "press_hold_release_transitions": max(0, len(unique_steps) - 1),
    }


def summarize_results(rows: list[dict[str, Any]]) -> dict[str, Any]:
    def aggregate(items: list[dict[str, Any]]) -> dict[str, Any]:
        count = len(items)
        latency = [float(row["latency_s"]) for row in items if isinstance(row.get("latency_s"), (int, float))]
        valid_rows = [row for row in items if isinstance(row.get("schema_valid"), bool) and isinstance(row.get("control_valid"), bool)]
        judges = [row.get("vision_assessment") for row in items if isinstance(row.get("vision_assessment"), dict)]
        vision_means = [
            _judge_mean(judges, key) for key in
            ("intention_alignment", "spatial_accuracy", "press_hold_release", "recovery")
        ]
        vision_means = [value for value in vision_means if value is not None]
        return {
            "count": count,
            "failed_response_count": sum(row.get("status") == "failed" for row in items),
            "truncated_response_count": sum(
                ((row.get("raw_response") or {}).get("choices") or [{}])[0].get("finish_reason") == "length"
                for row in items
            ),
            "valid_response_rate": (
                sum(row["schema_valid"] and row["control_valid"] for row in valid_rows) / len(valid_rows)
                if valid_rows else None
            ),
            "schema_valid_rate": _rate(items, "schema_valid"),
            "control_valid_rate": _rate(items, "control_valid"),
            "intention_aligned_rate": _rate(items, "intention_aligned"),
            "vision_intention_alignment_mean": _judge_mean(judges, "intention_alignment"),
            "spatial_accuracy_mean": _judge_mean(judges, "spatial_accuracy"),
            "press_hold_release_mean": _judge_mean(judges, "press_hold_release"),
            "recovery_mean": _judge_mean(judges, "recovery"),
            "vision_quality_mean": statistics.fmean(vision_means) if vision_means else None,
            "vision_judge_failure_count": sum(bool(row.get("vision_assessment_error")) for row in items),
            "vision_judge_success_count": sum(isinstance(row.get("vision_assessment"), dict) for row in items),
            "repeat_ineffective_rate": _rate(items, "repeats_ineffective_action"),
            "latency_mean_s": statistics.fmean(latency) if latency else None,
            "latency_p95_s": _percentile(latency, .95),
            "latency_p99_s": _percentile(latency, .99),
        }

    by_variant: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_game: dict[str, dict[str, list[dict[str, Any]]]] = defaultdict(lambda: defaultdict(list))
    by_scenario: dict[str, dict[str, list[dict[str, Any]]]] = defaultdict(lambda: defaultdict(list))
    for row in rows:
        variant = str(row.get("variant", "unknown"))
        by_variant[variant].append(row)
        by_game[str(row.get("game_id", "unknown"))][variant].append(row)
        by_scenario[str(row.get("scenario_id", "unknown"))][variant].append(row)
    summary = {
        "overall": {key: aggregate(items) for key, items in sorted(by_variant.items())},
        "per_game": {game: {key: aggregate(items) for key, items in sorted(variants.items())}
                     for game, variants in sorted(by_game.items())},
        "per_scenario": {scenario: {key: aggregate(items) for key, items in sorted(variants.items())}
                         for scenario, variants in sorted(by_scenario.items())},
    }
    summary["decision"] = _select_winner(summary["overall"])
    return summary


def _select_winner(overall: dict[str, dict[str, Any]]) -> dict[str, Any]:
    scored = {
        variant: row for variant, row in overall.items()
        if row.get("count", 0) > 0 and row.get("vision_quality_mean") is not None
    }
    has_vision = bool(scored)
    candidates = scored or {variant: row for variant, row in overall.items() if row.get("count", 0) > 0}
    if not candidates:
        return {
            "winner": None,
            "basis": "No variant produced an evaluation response.",
            "recommendation": "Resolve inference failures before comparing prompt variants.",
        }

    def rank(item: tuple[str, dict[str, Any]]) -> tuple[float, float, float, float, float]:
        _, row = item
        primary = row.get("vision_quality_mean") if has_vision else row.get("intention_aligned_rate")
        return (
            float(primary) if primary is not None else -1.0,
            float(row.get("intention_aligned_rate") or 0.0),
            float(row.get("valid_response_rate") or 0.0),
            -float(row.get("repeat_ineffective_rate") or 0.0),
            -float(row.get("latency_p95_s") or float("inf")),
        )
    winner, row = max(candidates.items(), key=rank)
    if has_vision:
        basis = "Highest mean vision-judge quality across intention, spatial targeting, action sequencing and recovery; validity remains a separate reported metric."
        if row.get("valid_response_rate", 0.0) < 1.0 or row.get("intention_aligned_rate", 0.0) < 0.8:
            if row.get("truncated_response_count", 0):
                recommendation = "Rerun the comparison with a shared 512-token output cap; confirm response validity and action quality before ABTI."
            else:
                recommendation = f"Inspect {winner}'s inappropriate actions and refine the prompt offline before ABTI."
        else:
            recommendation = f"Validate {winner} in a full ABTI gameplay benchmark; offline scores do not establish a gameplay score improvement."
    elif sum(row.get("vision_judge_failure_count", 0) for row in overall.values()):
        basis = "Highest deterministic acceptable-action rate; judge scoring failed, so visual quality is unavailable."
        recommendation = "Resolve the Codex app-server judge errors and rerun before selecting a gameplay prompt."
    else:
        basis = "Highest deterministic acceptable-action rate; ties use fewer repeated ineffective actions, then P95 latency. No vision judge was configured."
        recommendation = f"Run {winner} with the vision judge before full ABTI validation; targeting and action-sequence quality were not assessed visually."
    return {
        "winner": winner,
        "basis": basis,
        "vision_quality_mean": row.get("vision_quality_mean"),
        "intention_aligned_rate": row.get("intention_aligned_rate"),
        "recommendation": recommendation,
    }


def _rate(items: list[dict[str, Any]], key: str) -> float | None:
    known = [item[key] for item in items if isinstance(item.get(key), bool)]
    return sum(known) / len(known) if known else None


def _judge_mean(judges: list[dict[str, Any]], key: str) -> float | None:
    vals = [float(j[key]) for j in judges if isinstance(j.get(key), (int, float))]
    return statistics.fmean(vals) if vals else None


def _percentile(values: list[float], p: float) -> float | None:
    if not values:
        return None
    values = sorted(values)
    return values[max(0, min(len(values) - 1, __import__("math").ceil(p * len(values)) - 1))]

