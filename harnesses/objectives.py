"""Evidence-aware, persistent game objective knowledge for V8."""
from __future__ import annotations

import copy
import math
import re
from typing import Any


def _object(properties: dict[str, Any]) -> dict[str, Any]:
    return {"type": "object", "properties": properties, "required": list(properties),
            "additionalProperties": False}


EVIDENCE_SCHEMA = {"type": "object", "properties": {
    "kind": {"type": "string", "enum": ["public_instruction", "control_definition", "screenshot", "prior_knowledge"]},
    "reference": {"type": "string", "maxLength": 160},
    "observation_id": {"type": ["string", "null"], "maxLength": 80},
}, "required": ["kind", "reference"], "additionalProperties": False}
CLAIM_SCHEMA = _object({
    "text": {"type": "string", "maxLength": 200},
    "source": {"type": "string", "enum": ["documented", "visual", "hypothesis"]},
    "evidence": copy.deepcopy(EVIDENCE_SCHEMA),
    "confidence": {"type": "number", "minimum": 0, "maximum": 1},
})
INTERMEDIATE_SCHEMA = _object({"id": {"type": "string", "maxLength": 40},
    "priority": {"type": "integer", "minimum": 1, "maximum": 10},
    "claim": copy.deepcopy(CLAIM_SCHEMA)})
RESOURCE_SCHEMA = _object({"id": {"type": "string", "maxLength": 40},
    "importance": {"type": "string", "enum": ["critical", "high", "medium", "low"]},
    "claim": copy.deepcopy(CLAIM_SCHEMA)})
OBJECTIVE_SCHEMA = _object({
    "primary": copy.deepcopy(CLAIM_SCHEMA),
    **{name: {"type": "array", "maxItems": 6, "items": copy.deepcopy(CLAIM_SCHEMA)}
       for name in ("success_conditions", "failure_conditions", "constraints",
                    "progress_indicators", "unknowns")},
    "resources": {"type": "array", "maxItems": 6, "items": RESOURCE_SCHEMA},
    "intermediate": {"type": "array", "maxItems": 6, "items": INTERMEDIATE_SCHEMA},
    "current_id": {"type": "string", "maxLength": 40},
    "refinement_reason": {"type": "string", "maxLength": 240},
})

_SOURCE_RANK = {"hypothesis": 0, "visual": 1, "documented": 2}


def validate_objective_model(value: Any, *, observation_ids: set[str] | None = None) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != set(OBJECTIVE_SCHEMA["properties"]):
        raise ValueError("objective_model must contain exactly the required fields")
    value = copy.deepcopy(value)
    def claim(item: Any, path: str) -> None:
        if not isinstance(item, dict) or set(item) != {"text", "source", "evidence", "confidence"}:
            raise ValueError(f"{path} must contain text, source, evidence and confidence")
        if not isinstance(item["text"], str) or len(item["text"]) > 200:
            raise ValueError(f"{path}.text must be a string of at most 200 characters")
        if item["source"] not in _SOURCE_RANK:
            raise ValueError(f"{path}.source must be documented, visual or hypothesis")
        evidence = item["evidence"]
        if (not isinstance(evidence, dict) or not {"kind", "reference"} <= set(evidence) or
                set(evidence) - {"kind", "reference", "observation_id"}):
            raise ValueError(f"{path}.evidence must contain kind and reference, with optional observation_id")
        evidence.setdefault("observation_id", None)
        if evidence["kind"] not in {"public_instruction", "control_definition", "screenshot", "prior_knowledge"}:
            raise ValueError(f"{path}.evidence.kind is invalid")
        reference = evidence["reference"]
        if not isinstance(reference, str) or len(reference) > 160:
            raise ValueError(f"{path}.evidence.reference must be a string of at most 160 characters")
        if item["text"].strip() and not reference.strip():
            raise ValueError(f"{path}.evidence.reference must be nonempty for a nonempty claim")
        observation_id = evidence["observation_id"]
        if observation_id is not None and (not isinstance(observation_id, str) or not observation_id.strip() or len(observation_id) > 80):
            raise ValueError(f"{path}.evidence.observation_id must be a nonempty string or null")
        if evidence["kind"] == "screenshot":
            if observation_id is None:
                raise ValueError(f"{path}.evidence screenshot must identify its observation")
            if observation_ids is not None and observation_id not in observation_ids:
                raise ValueError(f"{path}.evidence references an unavailable observation")
        elif evidence["kind"] in {"public_instruction", "control_definition"} and observation_id is not None:
            raise ValueError(f"{path}.evidence public source must not include an observation_id")
        if item["source"] == "documented" and evidence["kind"] not in {"public_instruction", "control_definition"}:
            raise ValueError(f"{path} documented claim must cite a public instruction or control definition")
        if item["source"] == "visual" and evidence["kind"] != "screenshot":
            raise ValueError(f"{path} visual claim must cite a screenshot observation")
        if item["source"] == "hypothesis" and evidence["kind"] not in {"screenshot", "prior_knowledge"}:
            raise ValueError(f"{path} hypothesis must cite an observation or prior knowledge")
        if item["text"].strip() and not reference.strip():
            raise ValueError(f"{path} requires evidence for a nonempty claim")
        confidence = item["confidence"]
        if isinstance(confidence, bool) or not isinstance(confidence, (int, float)) or not math.isfinite(confidence) or not 0 <= confidence <= 1:
            raise ValueError(f"{path}.confidence must be between 0 and 1")

    claim(value["primary"], "primary")
    for key in ("success_conditions", "failure_conditions", "constraints", "progress_indicators", "unknowns"):
        if not isinstance(value[key], list) or len(value[key]) > 6:
            raise ValueError(f"{key} must be an array of at most six claims")
        for item in value[key]:
            claim(item, key)
    resources = value["resources"]
    if not isinstance(resources, list) or len(resources) > 6:
        raise ValueError("resources must be an array of at most six resource definitions")
    resource_ids: set[str] = set()
    for resource in resources:
        if not isinstance(resource, dict) or set(resource) != {"id", "importance", "claim"}:
            raise ValueError("resource requires id, importance and claim")
        ident = resource["id"]
        if not isinstance(ident, str) or not ident.strip() or len(ident) > 40 or ident in resource_ids:
            raise ValueError("resource id must be unique and nonempty")
        if resource["importance"] not in {"critical", "high", "medium", "low"}:
            raise ValueError("resource importance must be critical, high, medium or low")
        resource_ids.add(ident)
        claim(resource["claim"], "resources.claim")
    intermediate = value["intermediate"]
    if not isinstance(intermediate, list) or len(intermediate) > 6:
        raise ValueError("intermediate must be an array of at most six objectives")
    ids: set[str] = set()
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


def validate_objective_model_components(value: Any, *, observation_ids: set[str] | None = None
                                       ) -> tuple[dict[str, Any], list[dict[str, str]]]:
    """Validate the required objective and each optional claim independently.

    A malformed optional indicator or intermediate objective must not discard a
    usable primary objective and other independently valid discoveries.
    """
    allowed = set(OBJECTIVE_SCHEMA["properties"])
    if not isinstance(value, dict) or "primary" not in value or set(value) - allowed:
        raise ValueError("objective_model must contain primary and no unknown fields")
    candidate = copy.deepcopy(value)
    errors: list[dict[str, str]] = []
    optional_lists = ("success_conditions", "failure_conditions", "constraints",
                      "progress_indicators", "unknowns", "resources", "intermediate")
    for name in optional_lists:
        if not isinstance(candidate.get(name), list):
            errors.append({"component": name, "reason": f"{name} must be an array"})
            candidate[name] = []
        elif len(candidate[name]) > 6:
            errors.append({"component": name, "reason": f"{name} exceeded six entries; excess entries ignored"})
            candidate[name] = candidate[name][:6]
    if not isinstance(candidate.get("refinement_reason", ""), str) or len(
            candidate.get("refinement_reason", "")) > 240:
        errors.append({"component": "refinement_reason", "reason":
                       "refinement_reason was invalid; empty value used"})
        candidate["refinement_reason"] = ""
    candidate.setdefault("current_id", "")

    primary_model = {
        **{key: [] for key in optional_lists},
        "primary": candidate.get("primary"), "current_id": "",
        "refinement_reason": candidate["refinement_reason"],
    }
    # The primary objective is the required anchor for all objective-linked
    # evidence. If it is invalid, callers may retain their existing model.
    primary_model = validate_objective_model(primary_model, observation_ids=observation_ids)
    retained: dict[str, list[Any]] = {name: [] for name in optional_lists}
    for name in optional_lists:
        for index, item in enumerate(candidate[name]):
            trial = copy.deepcopy(primary_model)
            trial[name] = [item]
            if name == "intermediate":
                trial["current_id"] = ""
            try:
                validate_objective_model(trial, observation_ids=observation_ids)
            except (TypeError, ValueError) as exc:
                errors.append({"component": f"{name}[{index}]", "reason": str(exc)[:240]})
            else:
                retained[name].append(item)

    result = {**primary_model, **retained}
    current_id = candidate.get("current_id", "")
    valid_intermediate_ids = {item["id"] for item in retained["intermediate"]
                              if isinstance(item, dict) and isinstance(item.get("id"), str)}
    if not isinstance(current_id, str) or (current_id and current_id not in valid_intermediate_ids):
        errors.append({"component": "current_id", "reason":
                       "current_id did not reference a retained intermediate objective; cleared"})
        current_id = ""
    result["current_id"] = current_id
    try:
        validated = validate_objective_model(result, observation_ids=observation_ids)
    except (TypeError, ValueError) as exc:
        # The only remaining non-optional field is refinement_reason.
        errors.append({"component": "refinement_reason", "reason": str(exc)[:240]})
        result["refinement_reason"] = ""
        validated = validate_objective_model(result, observation_ids=observation_ids)
    return validated, errors


def _text_key(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().casefold())


def _superseded_texts(reason: str) -> set[str]:
    """Read explicit obsolete-claim targets from the existing refinement field."""
    match = re.search(r"\bsupersedes\s*:\s*(.+)$", reason, re.I)
    if not match:
        return set()
    return {_text_key(item.strip().strip('"\' ')) for item in match.group(1).split(";")
            if item.strip()}


def _supported_replacement(old: dict[str, Any], new: dict[str, Any], reason: str) -> bool:
    if not new.get("text", "").strip() or not reason.strip():
        return False
    old_rank, new_rank = _SOURCE_RANK[old["source"]], _SOURCE_RANK[new["source"]]
    if new_rank < old_rank or new["confidence"] < old["confidence"]:
        return False
    if new_rank > old_rank:
        return new["evidence"] != old["evidence"]
    if new["text"] == old["text"] and new["evidence"] == old["evidence"]:
        return new["confidence"] >= old["confidence"]
    return new["confidence"] > old["confidence"] and new["evidence"] != old["evidence"]


def _merge_claim_list(old: list[dict[str, Any]], new: list[dict[str, Any]], reason: str,
                      *, limit: int = 6) -> list[dict[str, Any]]:
    result = copy.deepcopy(old)
    indexes = {_text_key(item["text"]): i for i, item in enumerate(result)}
    superseded = _superseded_texts(reason)
    for item in new:
        if not item["text"].strip():
            continue
        key = _text_key(item["text"])
        index = indexes.get(key)
        if index is None:
            obsolete_index = next((i for i, previous in enumerate(result)
                                   if _text_key(previous["text"]) in superseded and
                                   _supported_replacement(previous, item, reason)), None)
            is_explicit_supersession = any(
                target in superseded and any(_text_key(previous["text"]) == target for previous in result)
                for target in superseded)
            if obsolete_index is not None:
                indexes.pop(_text_key(result[obsolete_index]["text"]), None)
                result[obsolete_index] = copy.deepcopy(item)
                indexes[key] = obsolete_index
            elif is_explicit_supersession:
                continue
            elif len(result) < limit:
                indexes[key] = len(result)
                result.append(copy.deepcopy(item))
            elif reason.strip():
                # A newly evidenced claim may replace the weakest established
                # claim only when it is not supported by stronger evidence.
                weakest = min(range(len(result)), key=lambda i: (
                    _SOURCE_RANK[result[i]["source"]], result[i]["confidence"], -i))
                if (_SOURCE_RANK[item["source"]] >= _SOURCE_RANK[result[weakest]["source"]]
                        and item["confidence"] >= result[weakest]["confidence"]):
                    indexes.pop(_text_key(result[weakest]["text"]), None)
                    result[weakest] = copy.deepcopy(item)
                    indexes[key] = weakest
        elif _supported_replacement(result[index], item, reason):
            result[index] = copy.deepcopy(item)
    return result


def merge_objectives(previous: dict[str, Any] | None, proposed: dict[str, Any]) -> dict[str, Any]:
    result = validate_objective_model(proposed)
    if not previous:
        return result
    old = validate_objective_model(previous)
    reason = result["refinement_reason"]
    if not _supported_replacement(old["primary"], result["primary"], reason):
        result["primary"] = copy.deepcopy(old["primary"])
    for key in ("success_conditions", "failure_conditions", "constraints", "progress_indicators", "unknowns"):
        result[key] = _merge_claim_list(old[key], result[key], reason)
    merged_resources = copy.deepcopy(old["resources"])
    superseded = _superseded_texts(reason)
    for prior in list(merged_resources):
        if (f"id:{prior['id']}" in superseded and
                any(_SOURCE_RANK[item["claim"]["source"]] >= _SOURCE_RANK[prior["claim"]["source"]]
                    and item["claim"]["confidence"] >= prior["claim"]["confidence"]
                    and item["claim"]["evidence"] != prior["claim"]["evidence"]
                    for item in result["resources"])):
            merged_resources.remove(prior)
    resource_indexes = {item["id"]: i for i, item in enumerate(merged_resources)}
    for item in result["resources"]:
        index = resource_indexes.get(item["id"])
        if index is None:
            if len(merged_resources) < 6:
                resource_indexes[item["id"]] = len(merged_resources)
                merged_resources.append(copy.deepcopy(item))
            elif reason.strip():
                weakest = min(range(len(merged_resources)), key=lambda i: (
                    {"critical": 3, "high": 2, "medium": 1, "low": 0}[merged_resources[i]["importance"]],
                    _SOURCE_RANK[merged_resources[i]["claim"]["source"]],
                    merged_resources[i]["claim"]["confidence"], -i))
                candidate_rank = ({"critical": 3, "high": 2, "medium": 1, "low": 0}[item["importance"]],
                                  _SOURCE_RANK[item["claim"]["source"]],
                                  item["claim"]["confidence"])
                prior = merged_resources[weakest]
                prior_rank = ({"critical": 3, "high": 2, "medium": 1, "low": 0}[prior["importance"]],
                              _SOURCE_RANK[prior["claim"]["source"]],
                              prior["claim"]["confidence"])
                if candidate_rank > prior_rank:
                    resource_indexes.pop(prior["id"], None)
                    merged_resources[weakest] = copy.deepcopy(item)
                    resource_indexes[item["id"]] = weakest
        else:
            prior = merged_resources[index]
            if _supported_replacement(prior["claim"], item["claim"], reason):
                # Importance can move either direction; the evidence-backed
                # claim replacement, not the old rating, determines acceptance.
                merged_resources[index] = copy.deepcopy(item)
    result["resources"] = merged_resources
    old_intermediate = {item["id"]: item for item in old["intermediate"]}
    merged_intermediate = copy.deepcopy(old["intermediate"])
    for prior in list(merged_intermediate):
        if (f"id:{prior['id']}" in superseded and
                any(_SOURCE_RANK[item["claim"]["source"]] >= _SOURCE_RANK[prior["claim"]["source"]]
                    and item["claim"]["confidence"] >= prior["claim"]["confidence"]
                    and item["claim"]["evidence"] != prior["claim"]["evidence"]
                    for item in result["intermediate"])):
            merged_intermediate.remove(prior)
    indexes = {item["id"]: i for i, item in enumerate(merged_intermediate)}
    for item in result["intermediate"]:
        index = indexes.get(item["id"])
        if index is None:
            if len(merged_intermediate) < 6:
                indexes[item["id"]] = len(merged_intermediate)
                merged_intermediate.append(copy.deepcopy(item))
            elif reason.strip():
                protected_id = result["current_id"] or old["current_id"]
                evictable = [i for i, old_item in enumerate(merged_intermediate)
                             if old_item["id"] != protected_id]
                if evictable:
                    weakest = min(evictable, key=lambda i: (
                        -merged_intermediate[i]["priority"],
                        _SOURCE_RANK[merged_intermediate[i]["claim"]["source"]],
                        merged_intermediate[i]["claim"]["confidence"], -i))
                    prior = merged_intermediate[weakest]
                    candidate_rank = (-item["priority"], _SOURCE_RANK[item["claim"]["source"]],
                                      item["claim"]["confidence"])
                    prior_rank = (-prior["priority"], _SOURCE_RANK[prior["claim"]["source"]],
                                  prior["claim"]["confidence"])
                    if candidate_rank > prior_rank:
                        indexes.pop(prior["id"], None)
                        merged_intermediate[weakest] = copy.deepcopy(item)
                        indexes[item["id"]] = weakest
        elif _supported_replacement(old_intermediate[item["id"]]["claim"], item["claim"], reason):
            merged_intermediate[index] = copy.deepcopy(item)
    result["intermediate"] = sorted(merged_intermediate, key=lambda item: (item["priority"], item["id"]))
    proposed_current = result["current_id"]
    retained_ids = {item["id"] for item in merged_intermediate}
    if proposed_current not in retained_ids:
        result["current_id"] = old["current_id"]
    if result["current_id"] not in retained_ids:
        result["current_id"] = next((item["id"] for item in merged_intermediate), "")
    result["refinement_reason"] = reason or old["refinement_reason"]
    return result


def select_current_objective(model: dict[str, Any], objective_id: str) -> dict[str, Any]:
    """Select a retained intermediate objective without replacing objective knowledge."""
    result = validate_objective_model(model)
    if objective_id not in {item["id"] for item in result["intermediate"]}:
        raise ValueError("current objective must reference a retained intermediate objective")
    result["current_id"] = objective_id
    return result


def next_intermediate_objective(model: dict[str, Any], current_id: str, *,
                                unavailable_ids: set[str] | None = None) -> str | None:
    """Return the highest-priority eligible alternative, if one exists."""
    validated = validate_objective_model(model)
    unavailable = set(unavailable_ids or ())
    candidates = [item for item in validated["intermediate"]
                  if item["id"] != current_id and item["id"] not in unavailable]
    selected = min(candidates, key=lambda item: (item["priority"], item["id"]), default=None)
    return selected["id"] if selected else None


_LIFECYCLE_ENTRY_OBJECTIVE = re.compile(
    r"\b(?:begin|start|enter|resume|restart|launch|continue)\b.{0,32}\b"
    r"(?:gameplay|game|run|level|round|mission)\b|\bbegin\s+(?:to\s+)?play\b|"
    r"\b(?:begin|start|enter|resume|restart|launch|continue)\b.{0,48}\b"
    r"(?:press(?:ing)?|tap(?:ping)?|click(?:ing)?)\b|"
    r"\bpress\b.{0,32}\bany\s+key\b.{0,32}\b(?:begin|start|resume)\b|"
    r"\bpress\b.{0,32}\b(?:any\s+key|[a-z0-9_-]+)\b.{0,32}\b"
    r"(?:begin|start|resume)\b.{0,48}\b(?:play|gameplay|game|run|level|round|mission)\b",
    re.IGNORECASE)


def advance_lifecycle_entry_objective(model: dict[str, Any] | None, *,
                                      previous_state: str,
                                      current_state: str,
                                      completed_ids: set[str] | None = None
                                      ) -> tuple[dict[str, Any] | None, str | None]:
    """Retire a lifecycle-only entry objective after a verified active transition.

    This deliberately recognizes only objectives that describe entering or
    resuming a gameplay phase. It does not infer completion of ordinary goals
    from lifecycle state changes.
    """
    if not model or previous_state == "active" or current_state != "active":
        return copy.deepcopy(model), None
    result = validate_objective_model(model)
    current_id = result.get("current_id")
    current = next((item for item in result["intermediate"]
        if item["id"] == current_id), None)
    if current is None or not _LIFECYCLE_ENTRY_OBJECTIVE.search(
            str(current["claim"].get("text", ""))):
        return result, None
    completed_id = str(current["id"])
    next_id = next_intermediate_objective(result, completed_id,
        unavailable_ids=set(completed_ids or ()) | {completed_id})
    result["current_id"] = next_id or ""
    return result, completed_id
