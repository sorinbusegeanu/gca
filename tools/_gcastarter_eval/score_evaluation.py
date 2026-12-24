from __future__ import annotations

import json
import math
import statistics
from collections import defaultdict
from typing import Any

from jsonschema import Draft202012Validator


SCORE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "score": {"type": ["number", "null"]},
        "confidence": {"type": "number", "minimum": 0, "maximum": 1},
        "visible_text": {"type": "string"},
    },
    "required": ["score", "confidence", "visible_text"],
    "additionalProperties": False,
}


def assess_score_response(raw_text: str, scenario: dict[str, Any]) -> dict[str, Any]:
    result: dict[str, Any] = {
        "schema_valid": False, "parsed_score": None, "score_correct": None,
        "score_value_correct": None, "score_label_correct": None,
        "correct_abstention": None, "validation_errors": [],
    }
    try:
        parsed = json.loads(raw_text, parse_constant=lambda value: (_ for _ in ()).throw(
            ValueError(f"non-finite JSON number: {value}")))
    except (TypeError, ValueError, json.JSONDecodeError) as exc:
        result["validation_errors"].append(f"invalid_json: {exc}")
        return result
    errors = list(Draft202012Validator(SCORE_SCHEMA).iter_errors(parsed))
    if isinstance(parsed, dict):
        for name in ("score", "confidence"):
            value = parsed.get(name)
            if isinstance(value, (int, float)) and not isinstance(value, bool) and not math.isfinite(float(value)):
                result["validation_errors"].append(f"{name} must be finite")
                errors.append(ValueError(f"{name} must be finite"))
    result["schema_valid"] = not errors
    result["validation_errors"].extend(error.message for error in errors)
    if not isinstance(parsed, dict):
        return result
    result["parsed_response"] = parsed
    score = parsed.get("score")
    result["parsed_score"] = score
    expected = scenario.get("expected_visible_score")
    if not result["schema_valid"]:
        return result
    if expected is None:
        result["correct_abstention"] = score is None
    else:
        result["score_value_correct"] = (
            isinstance(score, (int, float)) and not isinstance(score, bool) and score == expected
        )
        expected_label = scenario.get("expected_score_label")
        visible_text = parsed["visible_text"].casefold()
        result["score_label_correct"] = bool(expected_label) and str(expected_label).casefold() in visible_text
        result["score_correct"] = result["score_value_correct"] and result["score_label_correct"]
    return result


def summarize_score_results(rows: list[dict[str, Any]]) -> dict[str, Any]:
    by_variant: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        by_variant[str(row.get("variant", "unknown"))].append(row)
    overall: dict[str, dict[str, Any]] = {}
    for variant, items in sorted(by_variant.items()):
        latencies = [float(row["latency_s"]) for row in items if isinstance(row.get("latency_s"), (int, float))]
        valid = [row["schema_valid"] for row in items if isinstance(row.get("schema_valid"), bool)]
        score_scenarios = [row for row in items if "expected_visible_score" in row and
            row.get("expected_visible_score") is not None]
        abstention_scenarios = [row for row in items if "expected_visible_score" in row and
            row.get("expected_visible_score") is None]
        score_checks = ([row.get("score_correct") is True for row in score_scenarios]
            if score_scenarios else [row["score_correct"] for row in items
                if isinstance(row.get("score_correct"), bool)])
        abstention_checks = ([row.get("correct_abstention") is True
            for row in abstention_scenarios] if abstention_scenarios else
            [row["correct_abstention"] for row in items
                if isinstance(row.get("correct_abstention"), bool)])
        overall[variant] = {
            "count": len(items),
            "failed_response_count": sum(row.get("status") == "failed" for row in items),
            "valid_response_rate": sum(valid) / len(valid) if valid else None,
            "score_correct_rate": sum(score_checks) / len(score_checks) if score_checks else None,
            "correct_abstention_rate": sum(abstention_checks) / len(abstention_checks) if abstention_checks else None,
            "latency_mean_s": statistics.fmean(latencies) if latencies else None,
            "latency_p95_s": _percentile(latencies, .95),
        }
    candidates = {}
    for variant, row in overall.items():
        if row["count"] and (row["score_correct_rate"] is not None or row["correct_abstention_rate"] is not None):
            candidates[variant] = row
    winner = max(candidates, key=lambda key: (
        candidates[key]["score_correct_rate"] if candidates[key]["score_correct_rate"] is not None else -1.0,
        candidates[key]["correct_abstention_rate"] if candidates[key]["correct_abstention_rate"] is not None else -1.0,
        candidates[key]["valid_response_rate"] if candidates[key]["valid_response_rate"] is not None else -1.0,
        -(candidates[key]["latency_p95_s"] if candidates[key]["latency_p95_s"] is not None else float("inf")),
    )) if candidates else None
    return {
        "overall": overall,
        "decision": {
            "winner": winner,
            "basis": "Highest exact-score accuracy; ties use correct-abstention rate, validity, then P95 latency.",
        },
    }


def _percentile(values: list[float], percentile: float) -> float | None:
    if not values:
        return None
    values.sort()
    index = max(0, min(len(values) - 1, int(__import__("math").ceil(percentile * len(values))) - 1))
    return values[index]
