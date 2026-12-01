"""Evidence-based, game-independent objective interpretation for V8."""
from __future__ import annotations

import copy
import math
from typing import Any


def _object(properties: dict[str, Any]) -> dict[str, Any]:
    return {"type": "object", "properties": properties, "required": list(properties),
            "additionalProperties": False}


CLAIM_SCHEMA = _object({
    "text": {"type": "string", "maxLength": 200},
    "source": {"type": "string", "enum": ["documented", "visual", "hypothesis"]},
    "evidence": {"type": "string", "maxLength": 240},
    "confidence": {"type": "number", "minimum": 0, "maximum": 1},
})
INTERMEDIATE_SCHEMA = _object({"id": {"type": "string", "maxLength": 40},
    "priority": {"type": "integer", "minimum": 1, "maximum": 10},
    "claim": copy.deepcopy(CLAIM_SCHEMA)})
OBJECTIVE_SCHEMA = _object({
    "primary": copy.deepcopy(CLAIM_SCHEMA),
    **{name: {"type": "array", "maxItems": 6, "items": copy.deepcopy(CLAIM_SCHEMA)}
       for name in ("success_conditions", "failure_conditions", "resources", "constraints",
                    "progress_indicators", "unknowns")},
    "intermediate": {"type": "array", "maxItems": 6, "items": INTERMEDIATE_SCHEMA},
    "current_id": {"type": "string", "maxLength": 40},
    "refinement_reason": {"type": "string", "maxLength": 240},
})


def validate_objective_model(value: Any) -> dict[str, Any]:
    def claim(item: Any, path: str) -> None:
        if not isinstance(item, dict) or set(item) != {"text", "source", "evidence", "confidence"}:
            raise ValueError(f"{path} must contain text, source, evidence and confidence")
        if not isinstance(item["text"], str) or len(item["text"]) > 200:
            raise ValueError(f"{path}.text must be a string of at most 200 characters")
        if item["source"] not in ("documented", "visual", "hypothesis"):
            raise ValueError(f"{path}.source must be documented, visual or hypothesis")
        if not isinstance(item["evidence"], str) or len(item["evidence"]) > 240:
            raise ValueError(f"{path}.evidence must be a string of at most 240 characters")
        if item["text"].strip() and not item["evidence"].strip():
            raise ValueError(f"{path} requires evidence for a nonempty claim")
        c = item["confidence"]
        if isinstance(c, bool) or not isinstance(c, (int, float)) or not math.isfinite(c) or not 0 <= c <= 1:
            raise ValueError(f"{path}.confidence must be between 0 and 1")
    if not isinstance(value, dict) or set(value) != set(OBJECTIVE_SCHEMA["properties"]):
        raise ValueError("objective_model must contain exactly the required fields")
    claim(value["primary"], "primary")
    for key in ("success_conditions", "failure_conditions", "resources", "constraints", "progress_indicators", "unknowns"):
        if not isinstance(value[key], list) or len(value[key]) > 6:
            raise ValueError(f"{key} must be an array of at most six claims")
        for item in value[key]:
            claim(item, key)
    intermediate = value["intermediate"]
    if not isinstance(intermediate, list) or len(intermediate) > 6:
        raise ValueError("intermediate must be an array of at most six objectives")
    ids = set()
    for item in intermediate:
        if not isinstance(item, dict) or set(item) != {"id", "priority", "claim"}:
            raise ValueError("intermediate objective requires id, priority and claim")
        ident, priority = item["id"], item["priority"]
        if not isinstance(ident, str) or not ident.strip() or len(ident) > 40 or ident in ids:
            raise ValueError("intermediate objective id must be unique and nonempty")
        if isinstance(priority, bool) or not isinstance(priority, int) or not 1 <= priority <= 10:
            raise ValueError("intermediate priority must be an integer from 1 to 10")
        ids.add(ident)
        claim(item["claim"], "intermediate.claim")
    if not isinstance(value["current_id"], str) or len(value["current_id"]) > 40 or (value["current_id"] and value["current_id"] not in ids):
        raise ValueError("current_id must reference an intermediate objective or be empty")
    if not isinstance(value["refinement_reason"], str) or len(value["refinement_reason"]) > 240:
        raise ValueError("refinement_reason must be a string of at most 240 characters")
    result = copy.deepcopy(value)
    result["intermediate"].sort(key=lambda item: (item["priority"], item["id"]))
    return result


def merge_objectives(previous: dict[str, Any] | None, proposed: dict[str, Any]) -> dict[str, Any]:
    result = validate_objective_model(proposed)
    if previous:
        old, new = previous["primary"], result["primary"]
        if old["text"] and (not new["text"] or (new["text"] != old["text"] and
                (not result["refinement_reason"].strip() or new["confidence"] < old["confidence"]))):
            result["primary"] = copy.deepcopy(old)
    return result
