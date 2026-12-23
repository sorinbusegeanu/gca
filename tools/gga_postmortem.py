"""Trace-backed, screenshot-reviewed post-mortem reports for GGA evaluations."""

from __future__ import annotations

import json
import hashlib
import math
import re
from difflib import SequenceMatcher
from pathlib import Path
import statistics
import tempfile
from typing import Any, Iterable, Mapping

from jsonschema import Draft202012Validator


MAX_SCREENSHOTS_PER_EPISODE = 24
STRATEGIC_FRESHNESS_WINDOW_S = 10.0
POSTMORTEM_MAX_SERIALIZED_CHARS = 1_048_576
POSTMORTEM_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "state_assessments": {"type": "array", "items": {
            "type": "object", "properties": {
                "screenshot_id": {"type": "string"},
                "state": {"type": "string", "enum": [
                    "start_screen", "menu", "active_gameplay", "death_or_restart", "unknown"]},
                "visible_progress": {"type": "boolean"},
                "action_correlated_change": {"type": "boolean"},
                "summary": {"type": "string"},
            }, "required": ["screenshot_id", "state", "visible_progress",
                "action_correlated_change", "summary"],
            "additionalProperties": False,
        }},
        "execution_assessments": {"type": "array", "items": {
            "type": "object", "properties": {
                "execution_id": {"type": "string", "minLength": 1},
                "script_id": {"type": "string", "minLength": 1},
                "outcome": {"type": "string", "enum": [
                    "effective", "ineffective", "neutral", "uncertain"]},
                "explanation": {"type": "string", "minLength": 1},
                "supporting_observation_ids": {"type": "array", "items": {
                    "type": "string"}, "uniqueItems": True},
                "assessment_source": {"type": "string", "enum": ["gpt", "fallback"]},
                "assessment_failure_reason": {"type": "string"},
            }, "required": ["execution_id", "script_id", "outcome", "explanation",
                "supporting_observation_ids"], "additionalProperties": False,
        }},
        "failure_assessments": {"type": "array", "items": {
            "type": "object", "properties": {
                "observation_id": {"type": "string", "minLength": 1},
                "region_id": {"type": "string", "minLength": 1},
                "message": {"type": "string", "minLength": 1},
                "classification": {"type": "string", "enum": [
                    "explicit_failure", "not_failure", "uncertain"]},
                "message_kind": {"type": "string", "enum": ["gameplay_failure",
                    "gameplay_instruction", "interface_label", "credits", "other"]},
                "relevant_execution_ids": {"type": "array", "items": {"type": "string"},
                    "uniqueItems": True},
                "explanation": {"type": "string"},
                "assessment_source": {"type": "string", "enum": ["gpt", "fallback"]},
                "assessment_failure_reason": {"type": "string"},
                "association_status": {"type": "string", "enum": ["verified", "none", "unverified"]},
                "association_failure_reason": {"type": "string"},
            }, "required": ["observation_id", "message", "classification",
                "relevant_execution_ids", "explanation"], "additionalProperties": False,
        }},
        "strategic_assessments": {"type": "array", "items": {
            "type": "object", "properties": {
                "request_id": {"type": "string", "minLength": 1},
                "script_id": {"type": "string", "minLength": 1},
                "execution_id": {"type": "string", "minLength": 1},
                "spatial_applicability": {"type": "string", "enum": [
                    "applicable", "stale", "uncertain", "not_spatial"]},
                "explanation": {"type": "string"},
                "supporting_observation_ids": {"type": "array", "items": {"type": "string"},
                    "uniqueItems": True},
                "assessment_source": {"type": "string", "enum": ["gpt", "fallback"]},
                "assessment_failure_reason": {"type": "string"},
            }, "required": ["request_id", "script_id", "execution_id",
                "spatial_applicability", "explanation", "supporting_observation_ids"],
            "additionalProperties": False,
        }},
        "problems": {"type": "array", "items": {
            "type": "object", "properties": {
                "category": {"type": "string", "enum": [
                    "start_screen", "death_or_restart", "menus",
                    "repeating_actions_no_visible_result", "no_input_active_gameplay", "other"]},
                "start_s": {"type": "number", "minimum": 0},
                "end_s": {"type": "number", "minimum": 0},
                "duration_s": {"type": "number", "minimum": 0},
                "description": {"type": "string"},
                "screenshot_ids": {"type": "array", "items": {"type": "string"},
                    "uniqueItems": True},
                "execution_ids": {"type": "array", "items": {"type": "string"},
                    "uniqueItems": True},
                "confirmed_cause": {"type": ["string", "null"]},
                "cause_confidence": {"type": "string", "enum": ["confirmed", "likely", "unknown"]},
            }, "required": ["category", "start_s", "end_s", "duration_s", "description",
                "screenshot_ids", "execution_ids", "confirmed_cause", "cause_confidence"],
            "additionalProperties": False,
        }},
        "overall_summary": {"type": "string"},
        "strategic_memory_analysis": {"type": "object", "properties": {
            "useful_discoveries": {"type": "string"},
            "redundant_or_stale_information": {"type": "string"},
            "incorrect_observations": {"type": "string"},
            "useful_knowledge_retained": {"type": "string"},
            "recommended_improvements": {"type": "string"},
        }, "required": ["useful_discoveries", "redundant_or_stale_information",
            "incorrect_observations", "useful_knowledge_retained",
            "recommended_improvements"], "additionalProperties": False},
    }, "required": ["state_assessments", "execution_assessments", "problems", "overall_summary",
        "strategic_memory_analysis"],
    "additionalProperties": False,
}

_SYSTEM_PROMPT = """You are a gameplay post-mortem analyst. Use only the supplied screenshots, public game context, and execution trace excerpts. Analyze visual state changes over time and identify concrete periods of ineffective gameplay. Screenshot-based intervals are approximate and must be bounded by adjacent sample times. Cite only supplied screenshot IDs and execution IDs from the reported interval. Mark a cause confirmed only when visible evidence and executed inputs establish it; otherwise use likely or unknown. Distinguish no input during active gameplay from intentional waiting, menus, pauses, and lifecycle screens. Label a start screen only before the first active gameplay; a title/restart screen after active gameplay is death_or_restart. For each screenshot, mark action_correlated_change true only when the specific inputs executed between this screenshot and its predecessor plausibly caused an objective-relevant change. Score/resource increases, passive accumulation, camera motion, and unrelated animation do not establish that an action was effective. Judge each repeated action against what that action was intended to accomplish. Preserve explicit blocking/failure evidence when unrelated progress occurs; when the causal link or intended outcome is unclear, report uncertainty instead of inferring effectiveness. Assess every eligible gameplay script invocation exactly once, including unverified and partially verified invocations, using its physical execution evidence and available before/after screenshots. Use uncertain when outcome attribution is not supported; do not treat temporal overlap or pixel change alone as proof of effectiveness. Cite only supporting observation IDs supplied for that execution. Return only the required structured JSON."""


POSTMORTEM_EXECUTION_STATUSES = {"completed", "partial", "failed", "interrupted", "unverified", "pending", "mismatch"}
EXECUTION_ASSESSMENT_BATCH_SIZE = 12
EXECUTION_ASSESSMENT_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {"execution_assessments": POSTMORTEM_SCHEMA["properties"][
        "execution_assessments"]},
    "required": ["execution_assessments"],
    "additionalProperties": False,
}

VISUAL_REVIEW_SCHEMA: dict[str, Any] = {"type": "object", "properties": {
    "state_assessments": POSTMORTEM_SCHEMA["properties"]["state_assessments"],
    "problems": POSTMORTEM_SCHEMA["properties"]["problems"],
    "overall_summary": {"type": "string"}},
    "required": ["state_assessments", "problems", "overall_summary"],
    "additionalProperties": False}
FAILURE_ASSESSMENT_SCHEMA: dict[str, Any] = {"type": "object", "properties": {
    "failure_assessments": {**POSTMORTEM_SCHEMA["properties"]["failure_assessments"],
        "items": {**POSTMORTEM_SCHEMA["properties"]["failure_assessments"]["items"],
            "properties": {**POSTMORTEM_SCHEMA["properties"]["failure_assessments"]["items"][
                "properties"], "assessment_source": {"type": "string",
                "enum": ["gpt", "fallback"]}, "assessment_failure_reason": {"type": "string"}},
            "required": list(dict.fromkeys(
                POSTMORTEM_SCHEMA["properties"]["failure_assessments"]["items"]["required"] +
                ["region_id"]))}},
    }, "required": ["failure_assessments"], "additionalProperties": False}
STRATEGIC_ASSESSMENT_SCHEMA: dict[str, Any] = {"type": "object", "properties": {
    "strategic_assessments": {**POSTMORTEM_SCHEMA["properties"]["strategic_assessments"],
        "items": {**POSTMORTEM_SCHEMA["properties"]["strategic_assessments"]["items"],
            "properties": {**POSTMORTEM_SCHEMA["properties"]["strategic_assessments"]["items"][
                "properties"], "assessment_source": {"type": "string",
                "enum": ["gpt", "fallback"]}, "assessment_failure_reason": {"type": "string"}}}},
    }, "required": ["strategic_assessments"], "additionalProperties": False}

GAME_ASSESSMENT_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {**{name: {"type": "object", "properties": {
        "summary": {"type": "string"},
        "evidence_ids": {"type": "array", "items": {"type": "string"},
            "uniqueItems": True}}, "required": ["summary", "evidence_ids"],
        "additionalProperties": False} for name in (
            "gameplay", "recovery", "execution", "strategic_llm", "ocr", "memory")},
        "recommendations": {"type": "array", "items": {"type": "object",
            "properties": {"priority": {"type": "integer", "minimum": 1},
                "recommendation": {"type": "string", "minLength": 1},
                "evidence_ids": {"type": "array", "items": {"type": "string"},
                    "uniqueItems": True}},
            "required": ["priority", "recommendation", "evidence_ids"],
            "additionalProperties": False}}},
    "required": ["gameplay", "recovery", "execution", "strategic_llm", "ocr",
        "memory", "recommendations"], "additionalProperties": False}

CROSS_GAME_ASSESSMENT_SCHEMA: dict[str, Any] = {
    "type": "object", "properties": {
        "common_harness_defects": {"type": "array", "items": {"type": "string"}},
        "game_specific_problems": {"type": "array", "items": {"type": "string"}},
        "transferable_gameplay_knowledge": {"type": "array", "items": {"type": "string"}},
        "script_consolidation_decisions": {"type": "array", "items": {"type": "string"}},
        "prioritized_recommendations": {"type": "array", "items": {"type": "string"}}},
    "required": ["common_harness_defects", "game_specific_problems",
        "transferable_gameplay_knowledge", "script_consolidation_decisions",
        "prioritized_recommendations"], "additionalProperties": False}

AGGREGATE_POSTMORTEM_PROMPT = """You assess completed gameplay runs. The supplied deterministic trace metrics are authoritative counts; screenshots provide visual context. Separate observed facts from hypotheses and cite only supplied evidence IDs. Do not infer causality from pixel changes alone. Distinguish the final evaluator score for this run from any observed score peak or a game's benchmark/high score; never relabel one as another. A benchmark best score is unavailable unless explicitly supplied. Zero recorded A03 outcome assessments means no formal A03 classifications were recorded; it does not establish that runtime score reward attribution or CPU learning was absent. Zero strategically classified OCR regions means no such postmortem classifications were recorded; it does not establish that the runtime controller ignored every OCR message or capability. Return concise structured assessments and prioritize changes likely to improve score."""


def calculate_runtime_score_reward_metrics(
        events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize runtime score-reward events independently from A03 assessments."""
    rows = [_payload(event) for event in events
        if event.get("event_type") == "gcastarter.score_reward_calculated"]
    statuses: dict[str, int] = {}
    positive_delta_count = credited_count = 0
    applied_total = 0.0
    for row in rows:
        previous = _finite_number(row.get("previous_score"))
        current = _finite_number(row.get("current_score"))
        if previous is not None and current is not None and current > previous:
            positive_delta_count += 1
        applied = _finite_number(row.get("applied_reward"))
        if applied is not None:
            applied_total += applied
            if applied > 0:
                credited_count += 1
        status = str(row.get("attribution_status") or "unspecified")
        statuses[status] = statuses.get(status, 0) + 1
    return {"calculation_count": len(rows),
        "positive_score_delta_count": positive_delta_count,
        "credited_reward_count": credited_count,
        "applied_reward_total": applied_total,
        "attribution_status_counts": dict(sorted(statuses.items()))}


def _finite_number(value: Any) -> float | None:
    if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value)):
        return float(value)
    return None


def calculate_postmortem_measurement_coverage(
        executions: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Measure evidence availability independently from GPT outcome coverage."""
    # Invocations are the accounting unit. Trace streams can repeat the same
    # completed record (for example, at both dispatch and terminal feedback).
    by_id: dict[str, dict[str, Any]] = {}
    for index, row in enumerate(executions):
        execution_id = str(row.get("execution_id") or "")
        key = execution_id or f"<missing:{index}>"
        if key not in by_id:
            by_id[key] = dict(row)
            continue
        merged = by_id[key]
        merged["physical_execution_confirmed"] = bool(
            merged.get("physical_execution_confirmed") or row.get("physical_execution_confirmed"))
        for field in ("visual_pixel_change", "score_change", "health_changes",
                      "resource_changes", "indicator_changes", "before_screenshot_path",
                      "after_screenshot_path"):
            if merged.get(field) in (None, [], "") and row.get(field) not in (None, [], ""):
                merged[field] = row.get(field)
    rows = list(by_id.values())
    denominator = len(rows)
    result: dict[str, Any] = {"eligible_execution_count": denominator}
    for category in ("physical_execution", "pixel_change", "score_change", "health_change",
                     "resource_change", "before_after_screenshots"):
        def available(row: Mapping[str, Any]) -> bool:
            if category == "physical_execution":
                return bool(row.get("physical_execution_confirmed"))
            if category == "pixel_change":
                return _finite_number(row.get("visual_pixel_change")) is not None
            if category == "score_change":
                return row.get("score_change") is not None
            if category == "health_change":
                return bool(row.get("health_changes")) or any(
                    str(change.get("indicator_kind") or "").casefold() == "health"
                    for change in row.get("indicator_changes", ())
                    if isinstance(change, Mapping))
            if category == "resource_change":
                return bool(row.get("resource_changes")) or any(
                    str(change.get("indicator_kind") or "").casefold() == "resource"
                    for change in row.get("indicator_changes", ())
                    if isinstance(change, Mapping))
            return bool(row.get("before_screenshot_path") and row.get("after_screenshot_path"))
        count = min(denominator, sum(available(row) for row in rows))
        result[category] = {"count": count,
            "percentage": 100.0 * count / denominator if denominator else 0.0}
    return result


def serialized_request_characters(prompt: str, image_paths: Iterable[str | Path],
                                  schema: Mapping[str, Any], *,
                                  system_prompt: str = _SYSTEM_PROMPT) -> int:
    """Conservative size of the app-server request, including inline image cost.

    App-server inputs reference local images, but the backend loads their image
    bytes for the turn. Count base64-equivalent bytes so large screenshots cannot
    bypass the server's character limit just because their paths are short.
    """
    images = 0
    for value in image_paths:
        path = Path(value)
        try:
            images += 4 * ((path.stat().st_size + 2) // 3)
        except OSError:
            # A missing path will fail at submission. Account for its serialized
            # reference here and let the caller report the useful file error.
            images += len(str(path.resolve())) + 64
    return (len(system_prompt) + len(prompt) + len(json.dumps(schema, ensure_ascii=False,
        separators=(",", ":"))) + images + 4096)


def _ocr_region_id(text: str, bbox: Any, region_index: int) -> str:
    normalized = re.sub(r"[^a-z0-9]+", " ", " ".join(str(text).split()).casefold()).strip()
    center = None
    if isinstance(bbox, (list, tuple)) and len(bbox) == 4:
        try:
            x0, y0, x1, y1 = (float(value) for value in bbox)
            center = ((x0 + x1) / 2, (y0 + y1) / 2)
        except (TypeError, ValueError):
            center = None
    region_identity = (f"{round(center[0], 1)},{round(center[1], 1)}"
        if center is not None else f"index:{region_index}")
    return hashlib.sha256((normalized + "|" + region_identity).encode("utf-8")).hexdigest()[:20]


def consolidate_ocr_evidence(observations: Iterable[Mapping[str, Any]]) -> list[dict[str, Any]]:
    """Merge OCR variants repeated in the same screen area into message intervals."""
    failure = re.compile(r"\b(error|failed|failure|can't|cannot|unreachable|blocked|invalid|"
        r"not possible|unable to|game over|died)\b", re.I)
    instruction = re.compile(r"\b(press|use|move|controls?|to start|to begin|wasd|arrow keys)\b", re.I)
    interface = re.compile(r"\b(play|continue|start|restart|settings|menu|resume|exit|ok)\b", re.I)
    credits = re.compile(r"\b(created by|credits?|copyright|thanks to|assets by)\b", re.I)
    groups: list[dict[str, Any]] = []
    active_groups: list[dict[str, Any]] = []
    ordered = sorted((row for row in observations if isinstance(row, Mapping)),
        key=lambda row: (_finite_number(row.get("source_timestamp_s"))
            if _finite_number(row.get("source_timestamp_s")) is not None else float("inf"),
            str(row.get("source_observation_id") or "")))
    for observation in ordered:
        observation_id = str(observation.get("source_observation_id") or "")
        timestamp = _finite_number(observation.get("source_timestamp_s"))
        current_groups: list[dict[str, Any]] = []
        used_groups: set[int] = set()
        for region_index, region in enumerate(observation.get("regions", ()) or ()):
            if not isinstance(region, Mapping):
                continue
            text = " ".join(str(region.get("text") or "").split())
            if not text:
                continue
            normalized = re.sub(r"[^a-z0-9]+", " ", text.casefold()).strip()
            bbox = region.get("bbox")
            center = None
            if isinstance(bbox, (list, tuple)) and len(bbox) == 4:
                try:
                    x0, y0, x1, y1 = (float(value) for value in bbox)
                    center = ((x0 + x1) / 2, (y0 + y1) / 2)
                except (TypeError, ValueError):
                    center = None
            match = next((item for item in active_groups
                if id(item) not in used_groups
                if SequenceMatcher(None, item["normalized_text"], normalized).ratio() >= .90
                and ((center is None and item.get("center") is None and
                        item.get("region_index") == region_index) or
                    (center is not None and item.get("center") is not None and
                        max(abs(center[i] - item["center"][i]) for i in (0, 1)) <= 8.0))), None)
            if match is None:
                kind = ("gameplay_failure" if failure.search(text) else
                    "gameplay_instruction" if instruction.search(text) else
                    "credits" if credits.search(text) else
                    "interface_label" if interface.search(text) else "other")
                region_id = _ocr_region_id(text, bbox, region_index)
                match = {"normalized_text": normalized, "region_id": region_id,
                    "region_index": region_index, "message": text,
                    "kind": kind, "first_observation_id": observation_id,
                    "last_observation_id": observation_id,
                    "first_timestamp_s": timestamp, "last_timestamp_s": timestamp,
                    "bbox": list(bbox) if isinstance(bbox, (list, tuple)) else None,
                    "occurrence_count": 0, "observation_ids": [], "center": center}
                groups.append(match)
            used_groups.add(id(match))
            current_groups.append(match)
            match["occurrence_count"] += 1
            match["last_observation_id"] = observation_id
            match["last_timestamp_s"] = timestamp
            if observation_id and (not match["observation_ids"] or
                    match["observation_ids"][-1] != observation_id):
                match["observation_ids"].append(observation_id)
            if center is not None and match.get("center") is None:
                match["center"] = center
        active_groups = current_groups
    return [{key: value for key, value in item.items() if key != "center"}
        for item in groups]


def _bounded_image(path: str | Path, cache: Path) -> str:
    """Downsample/compress only the GPT review copy when its wire cost is large."""
    source = Path(path)
    try:
        if 4 * ((source.stat().st_size + 2) // 3) < POSTMORTEM_MAX_SERIALIZED_CHARS // 3:
            return str(source)
        from PIL import Image
        cache.mkdir(parents=True, exist_ok=True)
        target = cache / f"{source.stem}.review.jpg"
        with Image.open(source) as opened:
            image = opened.convert("RGB")
            pixels = image.width * image.height
            if pixels > 750_000:
                scale = math.sqrt(750_000 / pixels)
                image = image.resize((max(1, round(image.width * scale)),
                    max(1, round(image.height * scale))), Image.Resampling.LANCZOS)
            image.save(target, "JPEG", quality=82, optimize=True)
        return str(target)
    except (OSError, ValueError):
        return str(source)


def _images_that_fit_request(prompt: str, paths: Iterable[str], schema: Mapping[str, Any],
                             cache: Path, *, system_prompt: str = _SYSTEM_PROMPT) -> list[str]:
    """Prepare image-only review copies small enough for this complete request."""
    images = list(dict.fromkeys(_bounded_image(path, cache) for path in paths))
    if serialized_request_characters(prompt, images, schema,
            system_prompt=system_prompt) <= POSTMORTEM_MAX_SERIALIZED_CHARS:
        return images
    from PIL import Image

    # Shrink every image together so a multi-image request retains a balanced
    # visual timeline. Stop only when the serialized full request fits.
    scale, quality, round_index = .82, 76, 0
    while images and round_index < 8:
        round_index += 1
        rewritten = []
        for index, image_path in enumerate(images):
            source = Path(image_path)
            target = cache / f"{source.stem}.budget-{round_index}-{index}.jpg"
            try:
                with Image.open(source) as opened:
                    image = opened.convert("RGB")
                    image = image.resize((max(1, int(image.width * scale)),
                        max(1, int(image.height * scale))), Image.Resampling.LANCZOS)
                    cache.mkdir(parents=True, exist_ok=True)
                    image.save(target, "JPEG", quality=quality, optimize=True)
                rewritten.append(str(target))
            except (OSError, ValueError):
                rewritten.append(image_path)
        images = rewritten
        if serialized_request_characters(prompt, images, schema,
                system_prompt=system_prompt) <= POSTMORTEM_MAX_SERIALIZED_CHARS:
            return images
        scale = max(.45, scale * .82)
        quality = max(42, quality - 8)
    return images


def _run_checked_structured(client: Any, *, prompt: str, image_paths: list[str],
                            schema: Mapping[str, Any],
                            system_prompt: str = _SYSTEM_PROMPT,
                            before_submit=None):
    size = serialized_request_characters(prompt, image_paths, schema,
        system_prompt=system_prompt)
    if size > POSTMORTEM_MAX_SERIALIZED_CHARS:
        raise ValueError(f"input_too_large: estimated {size} characters; limit is "
            f"{POSTMORTEM_MAX_SERIALIZED_CHARS}")
    if before_submit is not None:
        before_submit()
    return client.run_structured(prompt=prompt, image_paths=image_paths, schema=dict(schema))


def _payload(event: Mapping[str, Any]) -> Mapping[str, Any]:
    value = event.get("payload")
    payload = value if isinstance(value, Mapping) else {}
    correlations = event.get("correlations")
    return {**(correlations if isinstance(correlations, Mapping) else {}), **payload}


def _correlations(event: Mapping[str, Any]) -> Mapping[str, Any]:
    value = event.get("correlations")
    return value if isinstance(value, Mapping) else {}


def _time(event: Mapping[str, Any]) -> float | None:
    for key in ("elapsed_gameplay_s", "elapsed_s"):
        value = event.get(key)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return max(0.0, float(value))
    return None


def _request_id(event: Mapping[str, Any]) -> str | None:
    value = (event.get("request_id") or _payload(event).get("request_id") or
        _correlations(event).get("request_id"))
    return str(value) if value is not None else None


def _is_strategic_request(event: Mapping[str, Any]) -> bool:
    request_type = str(_payload(event).get("request_type") or "").casefold()
    return "strateg" in request_type or request_type in {"agent57_strategy", "gcastarter_coaching"}


def collect_strategic_request_evidence(events: Iterable[Mapping[str, Any]],
        evidence: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Build request→response→recommendation→execution links from canonical IDs."""
    rows = list(events)
    requests: dict[str, dict[str, Any]] = {}
    responses: dict[str, Mapping[str, Any]] = {}
    pending_source_evidence: list[Mapping[str, Any]] = []
    sources = {str(row.get("screenshot_id")): row for row in
        evidence.get("all_screenshots", ()) if isinstance(row, Mapping)}
    sources_by_path = {str(Path(str(row.get("image_path"))).resolve()): row for row in
        sources.values() if row.get("image_path")}
    request_types = {"model.request.created", "model.request", "vlm.request"}
    response_types = {"model.response", "vlm.response", "gcastarter.codex.inference"}
    for event in rows:
        kind = str(event.get("event_type") or "")
        if kind == "gcastarter.strategic_request_evidence":
            pending_source_evidence.append(event)
            continue
        request_id = _request_id(event)
        if not request_id:
            continue
        payload = _payload(event)
        if kind in request_types and _is_strategic_request(event):
            request = requests.setdefault(request_id, {"request_id": request_id,
                "request_type": payload.get("request_type"), "request_elapsed_s": _time(event),
                "request_monotonic": _finite_number(event.get("timestamp_monotonic")),
                "source_observation_ids": [], "source_screenshot_paths": [],
                "execution_history": payload.get("execution_history_submitted"),
                "response_elapsed_s": None, "recommended_script_ids": []})
            source_ids = list(payload.get("screenshot_observation_ids") or [])
            if payload.get("source_observation_id"):
                source_ids = [payload["source_observation_id"], *source_ids]
            screenshot_refs = payload.get("screenshot_refs") or payload.get("screenshots") or []
            for ref in screenshot_refs:
                if isinstance(ref, Mapping):
                    observation_id = ref.get("observation_id") or ref.get("screenshot_id")
                    if observation_id:
                        source_ids.append(observation_id)
                    ref = ref.get("path") or ref.get("screenshot_ref") or ref.get("image_path")
                if ref:
                    source = sources_by_path.get(str(Path(str(ref)).resolve()))
                    if source:
                        source_ids.append(source["screenshot_id"])
            request["source_observation_ids"] = list(dict.fromkeys(
                str(value) for value in source_ids if value))
            for source_id in request["source_observation_ids"]:
                image = sources.get(source_id)
                if image and image.get("image_path"):
                    request["source_screenshot_paths"].append(str(image["image_path"]))
            request["source_screenshot_paths"] = list(dict.fromkeys(
                request["source_screenshot_paths"]))
            if not request["source_observation_ids"] and pending_source_evidence:
                source = pending_source_evidence.pop(0)
                source_payload = _payload(source)
                source_id = source_payload.get("source_observation_id")
                if source_id:
                    request["source_observation_ids"] = [str(source_id)]
                    image = sources.get(str(source_id))
                    if image and image.get("image_path"):
                        request["source_screenshot_paths"] = [str(image["image_path"])]
                request["execution_history"] = source_payload.get("execution_evidence")
            request["unavailable_source_screenshot_ids"] = [source_id for source_id in
                request["source_observation_ids"] if source_id not in sources or
                not sources[source_id].get("image_path")]
        elif kind in response_types and _is_strategic_request(event):
            responses[request_id] = event
        elif kind == "gcastarter.strategic_scripts" and request_id in requests:
            registered = payload.get("registered_script_ids") or []
            generated = [str(value) for value in registered if value]
            requests[request_id]["generated_script_ids"] = list(dict.fromkeys([
                *requests[request_id].get("generated_script_ids", ()), *generated]))

    selected: dict[tuple[str, str, str], dict[str, Any]] = {}
    request_by_invocation: dict[str, tuple[str, str]] = {}
    for event in rows:
        kind = str(event.get("event_type") or "")
        payload = _payload(event)
        request_id = str(payload.get("request_id") or _correlations(event).get("request_id") or "")
        if kind in response_types and request_id in requests:
            request = requests[request_id]
            request["response_elapsed_s"] = _time(event)
            parsed = payload.get("parsed")
            recs = (parsed.get("recommended_script_ids") or
                parsed.get("recommended_existing_script_ids") or []) if isinstance(parsed, Mapping) else []
            recs = [*recs, *(payload.get("recommended_script_ids") or ())]
            generated = (parsed.get("new_scripts") or []) if isinstance(parsed, Mapping) else []
            registered = payload.get("registered_script_ids") or []
            request["recommended_script_ids"] = list(dict.fromkeys(
                str(value) for value in recs if value))
            request["generated_script_ids"] = list(dict.fromkeys([
                *(str(item.get("script_id")) for item in generated
                    if isinstance(item, Mapping) and item.get("script_id")),
                *(str(value) for value in registered if value)]))
        elif kind == "gcastarter.script_arbitration":
            if payload.get("selected_source") != "gcastarter_strategic_script":
                continue
            script_id = str(payload.get("script_id") or "")
            execution_id = str(payload.get("script_execution_id") or "")
            if request_id and script_id and execution_id:
                selected.setdefault((request_id, script_id, execution_id), {
                    "request_id": request_id, "script_id": script_id,
                    "execution_id": execution_id, "selection_elapsed_s": _time(event)})
                request_by_invocation[execution_id] = (request_id, script_id)
        elif kind == "gcastarter.gameplay_execution_evidence":
            execution_id = str(payload.get("execution_id") or payload.get("script_execution_id") or "")
            invocation_id = str(_correlations(event).get("script_execution_id") or
                payload.get("script_execution_id") or execution_id)
            linked = request_by_invocation.get(invocation_id)
            request_id = str(payload.get("request_id") or (linked[0] if linked else ""))
            script_id = str(payload.get("script_id") or "")
            if linked and not script_id:
                script_id = linked[1]
            if request_id and script_id and execution_id:
                identity = (request_id, script_id, execution_id)
                row = selected.setdefault(identity, {"request_id": request_id,
                    "script_id": script_id, "execution_id": execution_id})
                row["physical_status"] = payload.get("physical_execution_status")
                row["execution_elapsed_s"] = _time(event)
                row["execution_observation_id"] = payload.get("execution_observation_id")
    result = []
    for identity, execution in sorted(selected.items()):
        request_id, script_id, execution_id = identity
        request = requests.get(request_id)
        if request is None:
            continue
        response = responses.get(request_id)
        if response is not None:
            request["response_elapsed_s"] = _time(response)
            parsed = _payload(response).get("parsed")
            response_payload = _payload(response)
            recs = (parsed.get("recommended_script_ids") or
                parsed.get("recommended_existing_script_ids") or []) if isinstance(parsed, Mapping) else []
            recs = [*recs, *(response_payload.get("recommended_script_ids") or ())]
            generated = (parsed.get("new_scripts") or []) if isinstance(parsed, Mapping) else []
            registered = response_payload.get("registered_script_ids") or []
            request["recommended_script_ids"] = list(dict.fromkeys(
                str(value) for value in recs if value))
            request["generated_script_ids"] = list(dict.fromkeys([
                *(str(item.get("script_id")) for item in generated
                    if isinstance(item, Mapping) and item.get("script_id")),
                *(str(value) for value in registered if value)]))
        execution["source_observation_ids"] = request["source_observation_ids"]
        execution["source_screenshot_paths"] = request["source_screenshot_paths"]
        execution["request_elapsed_s"] = request["request_elapsed_s"]
        execution["response_elapsed_s"] = request["response_elapsed_s"]
        execution["recommended_script_ids"] = request["recommended_script_ids"]
        execution["generated_script_ids"] = request.get("generated_script_ids", [])
        execution["response_chain_status"] = (
            "recommended" if script_id in request["recommended_script_ids"] else
            "generated" if script_id in request.get("generated_script_ids", []) else
            "not_found_in_response")
        execution["unavailable_source_screenshot_ids"] = request.get(
            "unavailable_source_screenshot_ids", [])
        request.setdefault("execution_ids", []).append(execution_id)
        result.append(execution)
    return result


def _percentile95(values: list[float]) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return ordered[max(0, math.ceil(len(ordered) * 0.95) - 1)]


def _prompt_block(prompt: str, heading: str, next_heading: str) -> str:
    start = prompt.find(heading)
    if start < 0:
        return ""
    start += len(heading)
    end = prompt.find(next_heading, start)
    return prompt[start:end].strip() if end >= 0 else prompt[start:].strip()


def collect_strategic_memory_evidence(events: Iterable[Mapping[str, Any]],
                                      artifact_root: Path, *,
                                      episode_id: str) -> list[dict[str, Any]]:
    """Pair strategic findings with their exact prompt memory and later execution evidence."""
    rows = [dict(event) for event in events]
    requests: dict[str, Mapping[str, Any]] = {}
    responses: dict[str, Mapping[str, Any]] = {}
    strategic_events: dict[str, Mapping[str, Any]] = {}
    for event in rows:
        event_type = str(event.get("event_type") or "")
        request_id = _request_id(event)
        if not request_id:
            continue
        if event_type in {"model.request.created", "model.request", "vlm.request"} and _is_strategic_request(event):
            requests[request_id] = event
        elif event_type in {"model.response", "vlm.response", "gcastarter.codex.inference"} and _is_strategic_request(event):
            responses[request_id] = event
        elif event_type == "gcastarter.strategic_scripts":
            strategic_events[request_id] = event

    root = Path(artifact_root).resolve()
    debug_references: dict[str, tuple[Path, Mapping[str, Any]]] = {}
    debug_root = root / "gcastarter_debug"
    if debug_root.is_dir():
        for event_path in debug_root.glob("*/events.jsonl"):
            for line in event_path.read_text(encoding="utf-8").splitlines():
                try:
                    sidecar_event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if (not isinstance(sidecar_event, Mapping) or
                        sidecar_event.get("episode_id") != episode_id or
                        sidecar_event.get("event_type") not in {"vlm.request", "vlm.response"}):
                    continue
                sidecar_payload = _payload(sidecar_event)
                request_id = sidecar_event.get("request_id") or sidecar_payload.get("request_id")
                if request_id:
                    previous_ref = debug_references.get(str(request_id), (event_path.parent, {}))
                    debug_references[str(request_id)] = (event_path.parent,
                        {**previous_ref[1], **sidecar_payload})

    execution_feedback: dict[str, list[Mapping[str, Any]]] = {}
    for event in rows:
        if event.get("event_type") != "action.execution_feedback":
            continue
        payload = _payload(event)
        observation_id = (payload.get("pre_action_observation_id") or
            payload.get("source_observation_id") or _correlations(event).get("observation_id"))
        if observation_id:
            execution_feedback.setdefault(str(observation_id), []).append(payload)

    result = []
    prior_findings = ""
    responses_in_order = sorted(responses.items(),
        key=lambda item: _time(item[1]) if _time(item[1]) is not None else math.inf)
    for request_id, response_event in responses_in_order:
        response_payload = _payload(response_event)
        debug_directory, debug_payload = debug_references.get(request_id, (None, {}))
        prompt_data: Mapping[str, Any] = {}
        answer_data: Mapping[str, Any] = {}
        if debug_directory is not None:
            prompt_ref = Path(str(debug_payload.get("prompt_ref") or "")).name
            response_ref = Path(str(debug_payload.get("response_ref") or "")).name
            if prompt_ref:
                candidate = debug_directory / prompt_ref
                if candidate.is_file():
                    try:
                        value = json.loads(candidate.read_text(encoding="utf-8"))
                        prompt_data = value if isinstance(value, Mapping) else {}
                    except (json.JSONDecodeError, OSError):
                        pass
            if response_ref:
                candidate = debug_directory / response_ref
                if candidate.is_file():
                    try:
                        value = json.loads(candidate.read_text(encoding="utf-8"))
                        answer_data = value if isinstance(value, Mapping) else {}
                    except (json.JSONDecodeError, OSError):
                        pass

        findings = response_payload.get("findings")
        parsed_answer = answer_data.get("parsed")
        if not isinstance(findings, str) and isinstance(parsed_answer, Mapping):
            findings = parsed_answer.get("findings")
        if not isinstance(findings, str):
            findings = _payload(strategic_events.get(request_id, {})).get("findings")
        if not isinstance(findings, str) or not findings.strip():
            continue
        request_event = requests.get(request_id, {})
        request_payload = _payload(request_event)
        sidecar_prompt = str(prompt_data.get("prompt") or "")
        previous_start = sidecar_prompt.find("Previous findings (max ")
        previous = ""
        if previous_start >= 0:
            previous_start = sidecar_prompt.find("\n", previous_start)
            if previous_start >= 0:
                previous_end = sidecar_prompt.find("\n\n", previous_start + 1)
                previous = sidecar_prompt[previous_start + 1:previous_end if previous_end >= 0 else None].strip()
        if not previous:
            previous = prior_findings or "None yet"
        history_available = request_payload.get("execution_history_available")
        history_value = request_payload.get("execution_history_submitted")
        if isinstance(history_available, bool):
            history_available = history_available and isinstance(history_value, list)
        else:
            # Older traces did not record the structured request field. Keep
            # their execution history explicitly unavailable; never infer it
            # by scraping prompt prose.
            history_available = False
        execution_history = ([dict(item) for item in history_value
            if isinstance(item, Mapping)] if history_available else None)
        strategic_payload = _payload(strategic_events.get(request_id, {}))
        request_screenshots = request_payload.get("screenshot_observation_ids", [])
        if not request_screenshots:
            request_screenshots = [item.get("observation_id") for item in prompt_data.get("images", [])
                                   if isinstance(item, Mapping) and item.get("observation_id")]
        selected_scripts = []
        for arbitration in rows:
            if arbitration.get("event_type") != "gcastarter.script_arbitration":
                continue
            payload = _payload(arbitration)
            arbitration_request_id = (payload.get("request_id") or
                _correlations(arbitration).get("request_id"))
            if (str(arbitration_request_id or "") != str(request_id) or
                    payload.get("selected_source") not in {
                        "gcastarter_strategic_script", "gcastarter_lifecycle_script"}):
                continue
            arbitration_time = _time(arbitration)
            observation_id = (payload.get("observation_id") or
                              _correlations(arbitration).get("observation_id"))
            feedback = execution_feedback.get(str(observation_id), []) if observation_id else []
            confirmed = any(item.get("state") in {"completed", "complete", "succeeded"} and
                item.get("actual_input") is True for item in feedback)
            selected_scripts.append({"script_id": payload.get("script_id"),
                "request_id": arbitration_request_id,
                "script_execution_id": payload.get("script_execution_id"),
                "observation_id": observation_id, "elapsed_s": arbitration_time,
                "physical_execution_confirmed": confirmed})
        result.append({"response_id": response_payload.get("response_id") or request_id,
            "request_id": request_id,
            "source_observation_id": response_payload.get("source_observation_id") or
                request_payload.get("source_observation_id") or _correlations(request_event).get("observation_id"),
            "source_time_s": _time(request_event), "response_time_s": _time(response_event),
            "status": response_payload.get("status") or _payload(debug_references.get(request_id, (None, {}))[1]).get("status"),
            "request_screenshot_ids": request_screenshots,
            "previous_findings": previous[:4000],
            "execution_history_available": history_available,
            "execution_history_submitted": execution_history,
            "current_findings": findings[:6000],
            "recommended_script_ids": response_payload.get("recommended_script_ids") or
                strategic_payload.get("recommended_script_ids") or [],
            "new_script_ids": [item.get("script_id") for item in
                (parsed_answer.get("new_scripts", []) if isinstance(parsed_answer, Mapping) else [])
                if isinstance(item, Mapping) and item.get("script_id")],
            "registered_script_ids": response_payload.get("registered_script_ids") or
                strategic_payload.get("registered_script_ids") or [],
            "strategic_scripts_executed": selected_scripts})
        prior_findings = findings
    return result


def _input_from_action(action: Mapping[str, Any]) -> tuple[set[str], set[str], int]:
    keys: set[str] = set()
    buttons: set[str] = set()
    wheel = 0
    if isinstance(action.get("keys"), list):
        keys.update(str(value) for value in action["keys"])
    if isinstance(action.get("buttons"), list):
        buttons.update(str(value) for value in action["buttons"])
    if isinstance(action.get("mouse_buttons"), list):
        buttons.update(str(value) for value in action["mouse_buttons"])
    if isinstance(action.get("wheel"), (int, float)):
        wheel += int(action["wheel"])
    steps = action.get("steps")
    if isinstance(steps, list):
        for step in steps:
            if isinstance(step, Mapping):
                child_keys, child_buttons, child_wheel = _input_from_action(step)
                keys.update(child_keys)
                buttons.update(child_buttons)
                wheel += child_wheel
    return keys, buttons, wheel


def _execution_inputs(event: Mapping[str, Any]) -> tuple[set[str], set[str], int]:
    keys: set[str] = set()
    buttons: set[str] = set()
    wheel = 0
    for action in _payload(event).get("actions", []):
        if isinstance(action, Mapping):
            action_keys, action_buttons, action_wheel = _input_from_action(action)
            keys.update(action_keys)
            buttons.update(action_buttons)
            wheel += action_wheel
    return keys, buttons, wheel


def _action_description(action: Mapping[str, Any]) -> dict[str, Any]:
    keys, buttons, wheel = _input_from_action(action)
    steps = []
    for step in action.get("steps", []):
        if not isinstance(step, Mapping):
            continue
        step_keys, step_buttons, step_wheel = _input_from_action(step)
        state = {"keys": sorted(step_keys), "buttons": sorted(step_buttons),
            "wheel": step_wheel,
            "mouse_position": step.get("mouse_position", step.get("position")),
            "mouse_delta": step.get("mouse_delta", step.get("mouse_move"))}
        duration_ms = int(step.get("duration_ms") or 0)
        if steps and {key: value for key, value in steps[-1].items() if key != "duration_ms"} == state:
            steps[-1]["repeat_count"] += 1
            steps[-1]["duration_ms"] += duration_ms
        else:
            steps.append({**state, "duration_ms": duration_ms, "repeat_count": 1})
    return {"action": action.get("action"), "keys": sorted(keys),
        "buttons": sorted(buttons), "wheel": wheel,
        "mouse_position": action.get("mouse_position", action.get("position")),
        "mouse_delta": action.get("mouse_delta", action.get("mouse_move")),
        "steps": steps}


def _without_timing(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {key: _without_timing(item) for key, item in value.items()
                if key not in {"duration_ms", "repeat_count"}}
    if isinstance(value, list):
        return [_without_timing(item) for item in value]
    return value


def calculate_trace_metrics(events: Iterable[Mapping[str, Any]], *,
                            duration_s: float | None = None) -> dict[str, Any]:
    """Calculate model and execution metrics without visual/model inference."""
    from agents._gcastarter.execution_verification import verify_trace_script_steps

    rows = [dict(event) for event in events]
    requests: dict[str, Mapping[str, Any]] = {}
    responses: dict[str, Mapping[str, Any]] = {}
    for event in rows:
        event_type = event.get("event_type")
        request_id = _request_id(event)
        if not request_id or not _is_strategic_request(event):
            continue
        if event_type in {"model.request.created", "model.request", "vlm.request"}:
            requests[request_id] = event
        elif event_type in {"model.response", "vlm.response", "gcastarter.codex.inference"}:
            responses[request_id] = event

    findings_by_request: dict[str, str] = {}
    for event in rows:
        if event.get("event_type") not in {
                "model.response", "vlm.response", "gcastarter.codex.inference",
                "gcastarter.strategic_scripts"}:
            continue
        request_id = _request_id(event)
        findings = _payload(event).get("findings")
        if request_id and isinstance(findings, str):
            findings_by_request[str(request_id)] = findings
    findings_word_counts = [len(value.split()) for value in findings_by_request.values()]

    latencies: list[float] = []
    failed: list[dict[str, Any]] = []
    timeouts = invalid = response_count = 0
    cancelled = completed_unharvested = 0
    for request_id, event in responses.items():
        payload = _payload(event)
        status = str(payload.get("status") or payload.get("state") or "").casefold()
        if status == "cancelled":
            cancelled += 1
        elif status == "completed_unharvested":
            completed_unharvested += 1
        if payload.get("model_response_received") is True or status in {
                "valid", "empty", "completed", "completed_empty", "invalid"}:
            response_count += 1
            latency = payload.get("latency_s", payload.get("response_latency_s"))
            if isinstance(latency, (int, float)) and not isinstance(latency, bool) and latency >= 0:
                latencies.append(float(latency))
        if status in {"timeout", "timed_out"}:
            timeouts += 1
            failed.append({"request_id": request_id, "status": status,
                "error": payload.get("error")})
        elif status in {"failed", "error"}:
            failed.append({"request_id": request_id, "status": status,
                "error": payload.get("error")})
        elif status in {"invalid", "rejected"}:
            invalid += 1
            failed.append({"request_id": request_id, "status": status,
                "error": payload.get("error")})
    for request_id in requests.keys() - responses.keys():
        failed.append({"request_id": request_id, "status": "unanswered", "error": None})

    episode_end = (max((_time(event) or 0.0 for event in rows), default=0.0)
                   if duration_s is None else max(0.0, float(duration_s)))
    def _physical_dispatch_time(event: Mapping[str, Any]) -> float | None:
        payload = _payload(event)
        game_time = payload.get("input_dispatch_game_time_s")
        if isinstance(game_time, (int, float)) and not isinstance(game_time, bool):
            return float(game_time)
        frame = payload.get("input_dispatch_frame")
        frame_ms = payload.get("frame_duration_ms")
        if (isinstance(frame, (int, float)) and isinstance(frame_ms, (int, float)) and
                not isinstance(frame, bool) and not isinstance(frame_ms, bool)):
            return float(frame) * float(frame_ms) / 1000.0
        return None

    activity_events = []
    for event in rows:
        kind = event.get("event_type")
        if kind == "input.dispatched":
            physical_time = _physical_dispatch_time(event)
            if physical_time is not None:
                activity_events.append((physical_time, event))
        elif kind == "action.execution_feedback":
            payload = _payload(event)
            has_held_state = "held_keys" in payload or "held_buttons" in payload
            if payload.get("actual_input") is True or has_held_state:
                # Held-state snapshots include authoritative release states even
                # when the release command itself carries no new input event.
                observed_time = _time(event)
                if observed_time is not None:
                    activity_events.append((float(observed_time), event))
    activity_events.sort(key=lambda pair: pair[0])
    held_keys: set[str] = set()
    held_buttons: set[str] = set()
    hold_start: float | None = None
    active_ranges: list[tuple[float, float]] = []
    activity_points: list[float] = []
    for at, event in activity_events:
        at = float(at)
        payload = _payload(event)
        event_type = str(event.get("event_type") or "")
        if event_type == "action.execution_feedback":
            prior_active = bool(held_keys or held_buttons)
            if "held_keys" in payload:
                held_keys = {str(value) for value in payload.get("held_keys", ()) or ()}
            if "held_buttons" in payload:
                held_buttons = {str(value) for value in payload.get("held_buttons", ()) or ()}
            current_active = bool(held_keys or held_buttons)
            if not prior_active and current_active:
                hold_start = at
            elif prior_active and not current_active and hold_start is not None:
                active_ranges.append((hold_start, at))
                hold_start = None
            if not current_active and payload.get("actual_input") is True:
                activity_points.append(at)
            continue
        name = str(payload.get("event") or "").casefold()
        prior_active = bool(held_keys or held_buttons)
        state = payload.get("physical_input_state")
        if isinstance(state, Mapping):
            held_keys = {str(value) for value in state.get("keys", ()) or ()}
            held_buttons = {str(value) for value in state.get(
                "buttons", state.get("mouse_buttons", ())) or ()}
        else:
            if event_type == "action.execution_feedback":
                if "held_keys" in payload:
                    held_keys = {str(value) for value in payload.get("held_keys", ()) or ()}
                if "held_buttons" in payload:
                    held_buttons = {str(value) for value in payload.get("held_buttons", ()) or ()}
            elif name == "keydown" and payload.get("key"):
                held_keys.add(str(payload["key"]))
            elif name == "keyup" and payload.get("key"):
                held_keys.discard(str(payload["key"]))
            elif name == "mousedown":
                held_buttons.add(str(payload.get("button") or "left"))
            elif name == "mouseup":
                held_buttons.discard(str(payload.get("button") or "left"))
        current_active = bool(held_keys or held_buttons)
        if not prior_active and current_active:
            hold_start = at
        elif prior_active and not current_active and hold_start is not None:
            active_ranges.append((hold_start, at))
            hold_start = None
        if event_type == "input.dispatched" and name in {"mousemove", "wheel"}:
            activity_points.append(at)
    if bool(held_keys or held_buttons) and hold_start is not None:
        active_ranges.append((hold_start, episode_end))
    input_times = sorted(set(at for at, event in activity_events
        if event.get("event_type") == "input.dispatched" or
        _payload(event).get("actual_input") is True))
    activity = sorted([*active_ranges, *((point, point) for point in activity_points)])
    merged_activity: list[list[float]] = []
    for start, end in activity:
        if merged_activity and start <= merged_activity[-1][1]:
            merged_activity[-1][1] = max(merged_activity[-1][1], end)
        else:
            merged_activity.append([start, end])
    no_input_intervals = []
    previous_input = 0.0
    for start, end in [*merged_activity, [episode_end, episode_end]]:
        if start - previous_input >= 1.0:
            no_input_intervals.append({"start_s": previous_input, "end_s": start,
                "duration_s": start - previous_input,
                "classification": "visual_review_required_active_state"})
        previous_input = max(previous_input, end)

    repeated_groups: dict[str, list[Mapping[str, Any]]] = {}
    for event in rows:
        if event.get("event_type") != "action.execution" or _payload(event).get("state") != "started":
            continue
        execution_id = _payload(event).get("execution_id") or _correlations(event).get("execution_id")
        signature = [_action_description(action) for action in _payload(event).get("actions", [])
                     if isinstance(action, Mapping)]
        if signature:
            key = json.dumps(_without_timing(signature), sort_keys=True, separators=(",", ":"))
            repeated_groups.setdefault(key, []).append({"execution_id": str(execution_id or ""),
                "elapsed_s": _time(event) or 0.0})
    repeated_action_candidates = []
    for signature, items in repeated_groups.items():
        clusters = []
        current = []
        for item in items:
            if current and item["elapsed_s"] - current[-1]["elapsed_s"] > 5.0:
                clusters.append(current)
                current = []
            current.append(item)
        if current:
            clusters.append(current)
        for cluster in clusters:
            start, end = cluster[0]["elapsed_s"], cluster[-1]["elapsed_s"]
            if len(cluster) < 5 or end - start < 1.0:
                continue
            repeated_action_candidates.append({"start_s": start, "end_s": end,
                "duration_s": end - start, "count": len(cluster),
                "execution_ids": [item["execution_id"] for item in cluster if item["execution_id"]],
                "action_signature": json.loads(signature),
                "visual_result_check_required": True})

    execution_events: dict[str, Mapping[str, Any]] = {}
    native_execution_status: dict[str, str] = {}
    feedback: dict[str, list[Mapping[str, Any]]] = {}
    physical_dispatches: dict[str, list[Mapping[str, Any]]] = {}
    execution_failures: set[str] = set()
    for event in rows:
        event_type = str(event.get("event_type") or "")
        payload = _payload(event)
        execution_id = payload.get("execution_id") or _correlations(event).get("execution_id")
        state = str(payload.get("state") or "").casefold()
        if event_type == "action.execution" and execution_id:
            if state in {"completed", "failed", "interrupted", "cancelled", "error", "timeout"}:
                native_execution_status[str(execution_id)] = state
            if state == "started" or str(execution_id) not in execution_events:
                execution_events[str(execution_id)] = event
            if state in {"failed", "error", "timeout"}:
                execution_failures.add(str(execution_id))
        elif event_type == "action.execution_feedback" and execution_id:
            feedback.setdefault(str(execution_id), []).append(event)
            if state in {"failed", "error", "timeout"}:
                execution_failures.add(str(execution_id))
        elif event_type == "input.dispatched" and execution_id:
            physical_dispatches.setdefault(str(execution_id), []).append(payload)
        elif event_type in {"runtime.action_error", "action.execution_error"}:
            execution_failures.add(str(execution_id or event.get("event_id") or len(execution_failures)))

    discrepancies = []
    for execution_id, event in execution_events.items():
        if _payload(event).get("script_execution_id"):
            continue
        sent_keys, sent_buttons, sent_wheel = _execution_inputs(event)
        physical = physical_dispatches.get(execution_id, [])
        if not physical and not (sent_keys or sent_buttons or sent_wheel):
            continue
        actual_keys = {str(item.get("key")) for item in physical if item.get("event") == "keydown"}
        actual_buttons = {str(item.get("button")) for item in physical if item.get("event") == "mousedown"}
        actual_wheel = sum(int(item.get("delta_y", 0) or 0) for item in physical
                           if item.get("event") == "wheel")
        missing_keys = sorted(sent_keys - actual_keys)
        missing_buttons = sorted(sent_buttons - actual_buttons)
        wheel_mismatch = bool(sent_wheel and sent_wheel != actual_wheel)
        if missing_keys or missing_buttons or wheel_mismatch:
            discrepancies.append({"execution_id": execution_id,
                "elapsed_s": _time(event), "missing_keys": missing_keys,
                "missing_buttons": missing_buttons, "wheel_mismatch": wheel_mismatch,
                "requested_wheel": sent_wheel, "observed_wheel": actual_wheel,
                "actual_input_confirmed": bool(physical),
                "native_execution_status": native_execution_status.get(execution_id, "unverified"),
                "physical_dispatch_ids": [item.get("physical_dispatch_id") for item in physical
                    if item.get("physical_dispatch_id")]})

    rejected_script_ids: set[str] = set()
    for event in responses.values():
        rejected = _payload(event).get("rejected_scripts")
        if isinstance(rejected, Mapping):
            rejected_script_ids.update(str(key) for key in rejected)
    durations = [float(value) for value in latencies]
    verified_script_steps = [record.to_dict() for record in verify_trace_script_steps(rows)]
    return {
        "strategic_llm": {
            "request_count": len(requests), "response_count": response_count,
            "failed_count": sum(item["status"] in {"failed", "error"} for item in failed),
            "timeout_count": timeouts, "invalid_response_count": invalid,
            "cancelled_count": cancelled,
            "completed_unharvested_count": completed_unharvested,
            "terminal_count": len(responses),
            "unanswered_count": sum(item["status"] == "unanswered" for item in failed),
            "findings_count": len(findings_word_counts),
            "average_findings_words": (statistics.fmean(findings_word_counts)
                if findings_word_counts else None),
            "latency_s": {"count": len(durations),
                "mean": statistics.fmean(durations) if durations else None,
                "p95": _percentile95(durations), "max": max(durations) if durations else None},
            "errors": failed,
        },
        "script_execution": {
            "validation_failure_count": len(rejected_script_ids) + invalid,
            "rejected_script_ids": sorted(rejected_script_ids),
            "invalid_response_request_ids": sorted(request_id for request_id, event in responses.items()
                if str(_payload(event).get("status") or _payload(event).get("state") or "").casefold()
                in {"invalid", "rejected"}),
            "execution_failure_count": len(execution_failures),
            "execution_failure_ids": sorted(execution_failures),
            "verified_steps": verified_script_steps,
            "step_status_counts": {status: sum(row["status"] == status
                for row in verified_script_steps)
                for status in ("completed", "partial", "mismatch", "failed", "interrupted", "unverified")},
            "requested_executed_discrepancies": discrepancies,
        },
        "input_activity": {"confirmed_input_observation_count": len(input_times),
            "no_input_intervals_requiring_visual_state_check": no_input_intervals,
            "repeated_action_candidates_requiring_visual_result_check": repeated_action_candidates},
    }


def prepare_visual_evidence(events: Iterable[Mapping[str, Any]], artifact_root: Path, *,
                            game_id: str, duration_s: float,
                            max_screenshots: int = MAX_SCREENSHOTS_PER_EPISODE) -> dict[str, Any]:
    """Pair retained images with nearby dispatched actions for the vision review."""
    rows = [dict(event) for event in events]
    root = Path(artifact_root).resolve()
    lifecycle_by_observation: dict[str, str] = {}
    for event in rows:
        if event.get("event_type") != "gcastarter.current_game_state":
            continue
        payload = _payload(event)
        lifecycle = payload.get("lifecycle")
        observation_id = (lifecycle.get("source_observation_id") if isinstance(lifecycle, Mapping)
            else None) or payload.get("source_observation_id") or _correlations(event).get("observation_id")
        state = lifecycle.get("state") if isinstance(lifecycle, Mapping) else None
        if observation_id and state:
            lifecycle_by_observation[str(observation_id)] = str(state)
    captures = []
    for event in rows:
        if event.get("event_type") not in {"evidence.screenshot_retained", "observation.captured",
                                            "observation.available"}:
            continue
        payload = _payload(event)
        screenshot_id = str(payload.get("observation_id") or _correlations(event).get("observation_id") or "")
        raw_path = payload.get("path") or payload.get("screenshot") or event.get("screenshot_ref")
        if not screenshot_id or not raw_path:
            continue
        path = (root / str(raw_path)).resolve()
        if not path.is_file():
            continue
        captures.append({"screenshot_id": screenshot_id, "elapsed_s": _time(event) or 0.0,
                         "lifecycle_state": lifecycle_by_observation.get(screenshot_id),
                         "image_path": str(path)})
    captures.sort(key=lambda row: row["elapsed_s"])
    all_captures = list(captures)
    screenshot_limit = max(1, int(max_screenshots))
    if len(captures) > screenshot_limit:
        transition_ids = set()
        prior_state = None
        prior_id = None
        for item in captures:
            current_state = item.get("lifecycle_state")
            if current_state and prior_state and current_state != prior_state:
                transition_ids.update((str(prior_id), str(item["screenshot_id"])))
            if current_state:
                prior_state = current_state
                prior_id = item["screenshot_id"]
        if screenshot_limit == 1:
            sampled = [captures[0]]
        else:
            indices = sorted({round(index * (len(captures) - 1) /
                                (screenshot_limit - 1)) for index in range(screenshot_limit)})
            sampled = [captures[index] for index in indices]
        selected_ids = {str(item["screenshot_id"]) for item in sampled} | transition_ids
        captures = [item for item in captures if str(item["screenshot_id"]) in selected_ids]
    for screenshot in captures:
        screenshot.pop("lifecycle_state", None)
    for screenshot in all_captures:
        screenshot.pop("lifecycle_state", None)

    actual_inputs: dict[str, dict[str, Any]] = {}
    for event in rows:
        if event.get("event_type") != "action.execution_feedback":
            continue
        payload = _payload(event)
        if payload.get("actual_input") is not True:
            continue
        execution_id = str(payload.get("execution_id") or _correlations(event).get("execution_id") or "")
        if not execution_id:
            continue
        actual = actual_inputs.setdefault(execution_id, {"confirmed": True,
            "keys": set(), "buttons": set(), "wheel": 0})
        actual["keys"].update(str(value) for value in payload.get("held_keys") or [])
        actual["buttons"].update(str(value) for value in payload.get("held_buttons") or [])
        actual["wheel"] += int(payload.get("wheel", payload.get("scroll_delta", 0)) or 0)

    action_events = []
    for event in rows:
        if event.get("event_type") != "action.execution":
            continue
        payload = _payload(event)
        if payload.get("state") != "started":
            continue
        execution_id = str(payload.get("execution_id") or _correlations(event).get("execution_id") or "")
        if not execution_id:
            continue
        keys, buttons, wheel = _execution_inputs(event)
        observed = actual_inputs.get(execution_id, {"confirmed": False,
            "keys": set(), "buttons": set(), "wheel": 0})
        action_events.append({"execution_id": execution_id,
            "native_execution_id": execution_id,
            "script_execution_id": (_correlations(event).get("script_execution_id") or
                payload.get("script_execution_id")),
            "execution_type": "native_action", "elapsed_s": _time(event) or 0.0,
            "timestamp_monotonic": event.get("timestamp_monotonic"),
            "keys": sorted(keys), "mouse_buttons": sorted(buttons), "wheel": wheel,
            "actions": [_action_description(action) for action in payload.get("actions", [])
                        if isinstance(action, Mapping)],
            "confirmed_actual_input": observed["confirmed"],
            "actual_held_keys": sorted(observed["keys"]),
            "actual_held_buttons": sorted(observed["buttons"]),
            "actual_wheel": observed["wheel"],
            "controller": payload.get("controller_id")})
    action_events.sort(key=lambda row: row["elapsed_s"])
    score_progression = []
    for event in rows:
        if event.get("event_type") != "evaluator.score":
            continue
        payload = _payload(event)
        score = payload.get("current_score", payload.get("score"))
        if isinstance(score, (int, float)) and not isinstance(score, bool) and _time(event) is not None:
            score_progression.append({"elapsed_s": _time(event), "score": float(score),
                "sample_id": _correlations(event).get("evaluator_sample_id")})
    score_progression.sort(key=lambda row: row["elapsed_s"])
    recognized_by_observation: dict[str, dict[str, Any]] = {}
    gameplay_failure_assessments = []
    for event in rows:
        payload = _payload(event)
        if event.get("event_type") in {"gcastarter.gameplay_text_observation", "gcastarter.ppocrv5"}:
            source_id = str(payload.get("source_observation_id") or
                _correlations(event).get("observation_id") or "")
            if source_id:
                record = recognized_by_observation.setdefault(source_id, {
                    "source_observation_id": source_id,
                    "source_timestamp_s": payload.get("source_timestamp_s",
                        payload.get("game_timestamp_s", _time(event))),
                    "regions": [], "executions": [], "ocr_sources": []})
                source_kind = "ppocrv5" if event.get("event_type") == "gcastarter.ppocrv5" else "tesseract"
                record["ocr_sources"].append(source_kind)
                for region in payload.get("regions", ()) or ():
                    if isinstance(region, Mapping) and not any(
                            old.get("text") == region.get("text") and old.get("bbox") == region.get("bbox")
                            for old in record["regions"]):
                        record["regions"].append(dict(region))
                for execution in payload.get("executions", ()) or ():
                    if isinstance(execution, Mapping) and execution not in record["executions"]:
                        record["executions"].append(dict(execution))
        elif event.get("event_type") == "gcastarter.gameplay_failure_assessment":
            gameplay_failure_assessments.append(payload)
    recognized_gameplay_text = sorted(recognized_by_observation.values(),
        key=lambda row: (float(row.get("source_timestamp_s") or 0.0),
            str(row.get("source_observation_id"))))

    timeline = []
    previous_t = 0.0
    for screenshot in captures:
        current_t = screenshot["elapsed_s"]
        window_actions = [row for row in action_events
                          if previous_t < row["elapsed_s"] <= current_t]
        if not timeline and previous_t == 0:
            window_actions = [row for row in action_events if row["elapsed_s"] <= current_t]
        grouped_actions: dict[str, list[dict[str, Any]]] = {}
        for row in window_actions:
            signature = json.dumps(row["actions"], sort_keys=True, separators=(",", ":"))
            grouped_actions.setdefault(signature, []).append(row)
        action_summaries = []
        for signature, group in grouped_actions.items():
            ids = [row["execution_id"] for row in group]
            representative_ids = ids if len(ids) <= 3 else ids[:2] + ids[-1:]
            action_summaries.append({"start_s": group[0]["elapsed_s"],
                "end_s": group[-1]["elapsed_s"], "count": len(group),
                "execution_ids": representative_ids,
                "requested_action_signature": json.loads(signature),
                "confirmed_physical_input": any(row["confirmed_actual_input"] for row in group),
                "observed_held_keys": sorted({key for row in group for key in row["actual_held_keys"]}),
                "observed_held_buttons": sorted({button for row in group
                    for button in row["actual_held_buttons"]}),
                "observed_wheel": sum(row["actual_wheel"] for row in group)})
        action_summaries.sort(key=lambda row: (-row["count"], row["start_s"]))
        omitted_action_group_count = max(0, len(action_summaries) - 2)
        timeline.append({"screenshot_id": screenshot["screenshot_id"],
            "elapsed_s": current_t, "actions_since_previous_screenshot": action_summaries[:2],
            "omitted_action_group_count": omitted_action_group_count})
        previous_t = current_t
    screenshot_by_id = {str(row["screenshot_id"]): row for row in all_captures}
    screenshot_id_set = set(screenshot_by_id)
    execution_events: dict[str, list[tuple[Mapping[str, Any], Mapping[str, Any]]]] = {}
    native_timing: dict[str, dict[str, list[Mapping[str, Any]]]] = {}
    score_changes_by_execution: dict[str, list[dict[str, Any]]] = {}
    indicator_changes_by_execution: dict[str, list[dict[str, Any]]] = {}
    for event in rows:
        if event.get("event_type") == "action.execution":
            native_id = str(_correlations(event).get("execution_id") or "")
            state = str(_payload(event).get("state") or "")
            if native_id and state:
                native_timing.setdefault(native_id, {}).setdefault(state, []).append(event)
        payload = _payload(event)
        if event.get("event_type") == "gcastarter.score_reward_calculated":
            for execution_id in payload.get("candidate_execution_ids", ()) or ():
                score_changes_by_execution.setdefault(str(execution_id), []).append({
                    "previous_score": payload.get("previous_score"),
                    "current_score": payload.get("current_score"),
                    "score_delta": payload.get("score_delta"),
                    "attribution_status": payload.get("attribution_status"),
                    "observation_id": payload.get("source_observation_id")})
        elif event.get("event_type") == "gcastarter.objective_indicator_change":
            for execution in payload.get("executions", ()) or ():
                if isinstance(execution, Mapping) and execution.get("execution_id"):
                    indicator_changes_by_execution.setdefault(
                        str(execution["execution_id"]), []).append({
                            "indicator_name": payload.get("indicator_name"),
                            "indicator_kind": payload.get("indicator_kind"),
                            "delta": payload.get("delta"),
                            "progress_attribution": payload.get("progress_attribution"),
                            "source_observation_id": payload.get("source_observation_id")})
    for event in rows:
        if event.get("event_type") != "gcastarter.gameplay_execution_evidence":
            continue
        payload = _payload(event)
        execution_id = str(payload.get("execution_id") or payload.get("script_execution_id") or "")
        if execution_id and payload.get("script_id"):
            execution_events.setdefault(execution_id, []).append((event, payload))

    canonical_invocations = set()
    for evidence_rows in execution_events.values():
        for _event, payload in evidence_rows:
            if payload.get("script_execution_id"):
                canonical_invocations.add(str(payload["script_execution_id"]))

    # Older V3.2 traces lack the consolidated gameplay_execution_evidence event
    # for some episodes. Reconstruct those script invocations from the recorded
    # arbitration and native execution events, retaining them as eligible even
    # when physical confirmation is absent. A native execution ID is not a
    # script invocation ID, so group by the stable script_execution_id.
    invocation_native: dict[str, list[Mapping[str, Any]]] = {}
    invocation_arbitration: dict[str, Mapping[str, Any]] = {}
    for event in rows:
        kind = str(event.get("event_type") or "")
        correlations = _correlations(event)
        payload = _payload(event)
        invocation_id = correlations.get("script_execution_id") or payload.get(
            "script_execution_id")
        if not invocation_id:
            continue
        invocation_id = str(invocation_id)
        if kind == "gcastarter.script_arbitration":
            invocation_arbitration.setdefault(invocation_id, event)
        elif kind == "action.execution" and payload.get("state") == "started":
            invocation_native.setdefault(invocation_id, []).append(event)
    for invocation_id, native_events in invocation_native.items():
        if invocation_id in execution_events or invocation_id in canonical_invocations:
            continue
        arbitration = invocation_arbitration.get(invocation_id)
        native_ids = [str(_correlations(event).get("execution_id") or
            _payload(event).get("execution_id") or "") for event in native_events]
        native_ids = [value for value in native_ids if value]
        if arbitration is not None:
            arbitration_payload = _payload(arbitration)
            owner = str(arbitration_payload.get("lifecycle_owner") or "").casefold()
            if owner in {"start_restart", "recovery", "lifecycle"}:
                continue
            script_id = str(arbitration_payload.get("script_id") or
                _payload(native_events[0]).get("script_id") or "")
            requested_inputs = arbitration_payload.get("requested_inputs") or {}
            step_index = arbitration_payload.get("step_index")
            request_id = _request_id(arbitration)
            source_id = _correlations(arbitration).get("observation_id")
        else:
            first_payload = _payload(native_events[0])
            script_id = str(first_payload.get("script_id") or "")
            requested_inputs = {}
            step_index = first_payload.get("script_step_index")
            request_id = _request_id(native_events[0])
            source_id = first_payload.get("source_observation_id")
        requested = dict(requested_inputs) if isinstance(requested_inputs, Mapping) else {}
        if not script_id:
            continue
        terminal_states = []
        terminal_by_native: dict[str, str] = {}
        dispatched = []
        dispatched_native_ids = set()
        terminal_events = []
        native_id_set = set(native_ids)
        for event in rows:
            if str(_correlations(event).get("execution_id") or _payload(event).get(
                    "execution_id") or "") not in native_id_set:
                continue
            kind = str(event.get("event_type") or "")
            payload = _payload(event)
            if kind == "action.execution" and payload.get("state") in {
                    "completed", "failed", "interrupted", "cancelled", "error", "timeout"}:
                terminal_states.append(str(payload["state"]))
                terminal_by_native[str(_correlations(event).get("execution_id") or
                    payload.get("execution_id") or "")] = str(payload["state"])
                terminal_events.append(event)
            elif kind == "input.dispatched":
                dispatched.append(payload)
                dispatched_native_ids.add(str(_correlations(event).get("execution_id") or
                    payload.get("execution_id") or ""))
        requested_has_input = bool(requested.get("keys") or requested.get("mouse_buttons") or
            requested.get("buttons") or requested.get("wheel"))
        complete_dispatch = (not requested_has_input or
            all(native_id in dispatched_native_ids for native_id in native_ids))
        all_native_completed = bool(native_ids) and all(
            terminal_by_native.get(native_id) == "completed" for native_id in native_ids)
        status = ("failed" if any(state in {"failed", "error", "timeout"}
            for state in terminal_states) else "interrupted" if any(state in {
                "interrupted", "cancelled"} for state in terminal_states) else
            "completed" if all_native_completed and complete_dispatch else "unverified")
        actual_keys = {str(row.get("key")) for row in dispatched
            if row.get("event") == "keydown" and row.get("key")}
        actual_buttons = {str(row.get("button")) for row in dispatched
            if row.get("event") == "mousedown" and row.get("button")}
        for row in dispatched:
            state = row.get("physical_input_state")
            if isinstance(state, Mapping):
                actual_keys.update(str(value) for value in state.get("keys", ()) or ())
                actual_buttons.update(str(value) for value in state.get(
                    "buttons", state.get("mouse_buttons", ())) or ())
        confirmed = {"keys": sorted(actual_keys),
            "mouse_buttons": sorted(actual_buttons),
            "wheel": sum(int(row.get("delta_y", row.get("wheel", 0)) or 0)
                for row in dispatched if row.get("event") == "wheel")}
        start_s = min((_time(event) for event in native_events if _time(event) is not None),
            default=None)
        completion_s = max((_time(event) for event in terminal_events if _time(event) is not None),
            default=None)
        source_id = str(source_id) if source_id else None
        before_id = source_id
        after_capture = next((item for item in all_captures
            if completion_s is not None and item["elapsed_s"] >= completion_s), None)
        after_id = str(after_capture["screenshot_id"]) if after_capture else None
        support_ids = [value for value in (before_id, after_id) if value and value in screenshot_id_set]
        requested_duration = (_payload(native_events[0]).get("expected_duration_s")
            if native_events else None)
        source_payload = {"execution_id": invocation_id, "script_id": script_id,
            "step_index": step_index, "request_id": request_id,
            "source_observation_id": source_id,
            "before_observation_id": before_id, "after_observation_id": after_id,
            "execution_observation_id": source_id,
            "supporting_observation_ids": support_ids,
            "visual_pixel_change": None,
            "physical_execution_status": status,
            "physical_execution_verified": status == "completed",
            "requested_inputs": requested,
            "physical_execution_record": {"status": status,
                "requested_inputs": requested, "confirmed_physical_inputs": confirmed,
                "native_execution_ids": native_ids,
                "requested_duration_s": requested_duration,
                "actual_duration_ms": ((completion_s - start_s) * 1000.0
                    if start_s is not None and completion_s is not None and
                    completion_s >= start_s else None),
                "confirmed": status == "completed"}}
        execution_events[invocation_id] = [(native_events[0], source_payload)]

    state_by_observation: dict[str, Mapping[str, Any]] = {}
    for event in rows:
        if event.get("event_type") == "gcastarter.current_game_state":
            payload = _payload(event)
            observation_id = str(payload.get("source_observation_id") or
                _correlations(event).get("observation_id") or "")
            if observation_id:
                state_by_observation[observation_id] = payload

    def state_value(observation_id: Any, indicator_name: str | None = None) -> float | None:
        if not observation_id:
            return None
        state = state_by_observation.get(str(observation_id), {})
        score = state.get("score")
        if indicator_name is None and isinstance(score, Mapping):
            value = score.get("value")
            return _finite_number(value)
        for item in state.get("health_resources", ()) or ():
            if isinstance(item, Mapping) and str(item.get("name") or item.get("indicator_name") or "").casefold() == str(indicator_name or "").casefold():
                return _finite_number(item.get("value"))
        return None

    eligible_executions = []
    verified_executions = []
    for execution_id, evidence_events in execution_events.items():
        event, payload = evidence_events[-1]
        script_id = str(payload.get("script_id") or "")
        physical_record = payload.get("physical_execution_record")
        physical_record = dict(physical_record) if isinstance(physical_record, Mapping) else {}
        status = str(payload.get("physical_execution_status") or physical_record.get("status") or "unverified")
        invocation_start_event = next((candidate for candidate, data in evidence_events
            if data.get("physical_execution_status") in {"started", "pending"} or
            data.get("physical_execution_record", {}).get("status") in {"started", "pending"}),
            evidence_events[0][0])
        started_at = _time(invocation_start_event)
        completion_event = next((candidate for candidate, data in reversed(evidence_events)
            if data.get("physical_execution_status") == "completed" or
            (isinstance(data.get("physical_execution_record"), Mapping) and
             data["physical_execution_record"].get("status") == "completed")), None)
        script_invocation_completion_s = (
            _time(completion_event) if completion_event is not None else None)
        completion_s = script_invocation_completion_s
        requested_inputs = (physical_record.get("requested_inputs") or payload.get("requested_inputs") or {})
        confirmed_inputs = physical_record.get("confirmed_physical_inputs")
        native_ids = [str(value) for value in physical_record.get("native_execution_ids", ())]
        native_starts = [item for native_id in native_ids
            for item in native_timing.get(native_id, {}).get("started", ())]
        native_ends = [item for native_id in native_ids
            for state in ("completed", "failed", "interrupted", "cancelled")
            for item in native_timing.get(native_id, {}).get(state, ())]
        support_ids = list(dict.fromkeys(str(value) for value in (
            payload.get("before_observation_id"), payload.get("after_observation_id"),
            payload.get("execution_observation_id"), payload.get("source_observation_id"))
            if value and str(value) in screenshot_id_set))
        pair = ([(str(payload.get("before_observation_id")),
                  str(payload.get("after_observation_id")))]
            if (str(payload.get("before_observation_id") or "") in screenshot_id_set and
                str(payload.get("after_observation_id") or "") in screenshot_id_set) else [])
        visual_change = payload.get("visual_pixel_change")
        before_id = payload.get("before_observation_id")
        after_id = payload.get("after_observation_id")
        before_capture = screenshot_by_id.get(str(before_id)) if before_id else None
        after_capture = screenshot_by_id.get(str(after_id)) if after_id else None
        score_delta = None
        before_score = state_value(before_id)
        after_score = state_value(after_id)
        if before_score is not None and after_score is not None:
            score_delta = after_score - before_score
        elif score_changes_by_execution.get(execution_id):
            score_delta = score_changes_by_execution[execution_id][-1].get("score_delta")
        health_changes = []
        resource_changes = []
        before_state = state_by_observation.get(str(before_id), {}) if before_id else {}
        after_state = state_by_observation.get(str(after_id), {}) if after_id else {}
        def indicator_map(state: Mapping[str, Any]) -> dict[str, tuple[float, str]]:
            out = {}
            for item in state.get("health_resources", ()) or ():
                if isinstance(item, Mapping) and (value := _finite_number(item.get("value"))) is not None:
                    name = str(item.get("name") or item.get("indicator_name") or "")
                    if name:
                        out[name.casefold()] = (value, str(item.get("kind") or item.get("indicator_kind") or "resource"))
            return out
        before_indicators, after_indicators = indicator_map(before_state), indicator_map(after_state)
        for name in sorted(before_indicators.keys() & after_indicators.keys()):
            old, kind = before_indicators[name]
            new, new_kind = after_indicators[name]
            item = {"indicator_name": name, "before": old, "after": new,
                "delta": new - old, "indicator_kind": new_kind or kind}
            if (new_kind or kind).casefold() == "health" or name in {"health", "hp", "lives", "life", "energy", "shield"}:
                health_changes.append(item)
            else:
                resource_changes.append(item)
        start_s = min((_time(item) for item in native_starts if _time(item) is not None),
            default=started_at)
        completion_s = max((_time(item) for item in native_ends if _time(item) is not None),
            default=completion_s)
        native_execution_timing = []
        for native_id in native_ids:
            native_states = native_timing.get(native_id, {})
            start_event = next(iter(native_states.get("started", ())), None)
            terminal_event = next((item for state in (
                "completed", "failed", "interrupted", "cancelled")
                for item in native_states.get(state, ())), None)
            native_execution_timing.append({
                "native_execution_id": native_id,
                "start_elapsed_s": _time(start_event) if start_event is not None else None,
                "completion_elapsed_s": _time(terminal_event)
                    if terminal_event is not None else None,
                "start_monotonic": (start_event.get("timestamp_monotonic")
                    if isinstance(start_event, Mapping) else None),
                "completion_monotonic": (terminal_event.get("timestamp_monotonic")
                    if isinstance(terminal_event, Mapping) else None),
                "status": (_payload(terminal_event).get("state")
                    if terminal_event is not None else "unverified")})
        execution_row = {"execution_id": execution_id,
            "execution_type": "script_invocation", "script_id": script_id,
            "step_index": physical_record.get("step_index", payload.get("step_index")),
            "action_parameters": {"inputs": requested_inputs,
                "requested_duration_ms": physical_record.get("requested_duration_ms"),
                "requested_duration_frames": physical_record.get("requested_duration_frames")},
            "request_id": payload.get("request_id"),
            "source": payload.get("source"),
            "physical_execution_status": status,
            "physical_execution_confirmed": (status == "completed" and
                payload.get("physical_execution_verified") is not False and
                (not physical_record or physical_record.get("confirmed") is not False)),
            "physical_execution_record": dict(physical_record),
            "requested_inputs": requested_inputs,
            "physically_executed_inputs": confirmed_inputs,
            "actual_duration_ms": physical_record.get("actual_duration_ms"),
            "start_s": start_s,
            "completion_s": completion_s,
            "script_invocation_start_s": started_at,
            "script_invocation_completion_s": script_invocation_completion_s,
            "script_invocation_start_monotonic": invocation_start_event.get(
                "timestamp_monotonic") if isinstance(invocation_start_event, Mapping) else None,
            "script_invocation_completion_monotonic": (completion_event.get(
                "timestamp_monotonic") if isinstance(completion_event, Mapping) else None),
            "native_execution_ids": native_ids,
            "native_execution_timing": native_execution_timing,
            "before_observation_id": before_id,
            "after_observation_id": after_id,
            "supporting_observation_ids": support_ids,
            "screenshot_pairs": [{"before_observation_id": before,
                "after_observation_id": after} for before, after in pair],
            "before_screenshot_path": before_capture.get("image_path") if before_capture else None,
            "after_screenshot_path": after_capture.get("image_path") if after_capture else None,
            "visual_pixel_changes": ([{"observation_id": payload.get("after_observation_id"),
                "pixel_change": visual_change}] if isinstance(visual_change, (int, float)) else []),
            "visual_pixel_change": _finite_number(visual_change),
            "score_changes": score_changes_by_execution.get(execution_id, []),
            "score_change": score_delta,
            "health_changes": health_changes,
            "resource_changes": resource_changes,
            "indicator_changes": indicator_changes_by_execution.get(execution_id, [])}
        eligible_executions.append(execution_row)
        if execution_row["physical_execution_confirmed"]:
            verified_executions.append(execution_row)
    eligible_executions.sort(key=lambda row: (row.get("start_s") is None,
        float(row.get("start_s") or 0.0), row["execution_id"]))
    verified_executions.sort(key=lambda row: (row.get("start_s") is None,
        float(row.get("start_s") or 0.0), row["execution_id"]))
    return {"game_id": str(game_id), "duration_s": max(0.0, float(duration_s)),
        "screenshots": captures, "timeline": timeline,
        "all_screenshots": all_captures,
        "eligible_executions": eligible_executions,
        "score_progression": score_progression,
        "recognized_gameplay_text": recognized_gameplay_text,
        "gameplay_failure_assessments": gameplay_failure_assessments,
        "verified_executions": verified_executions,
        "action_ids": sorted({row["execution_id"] for row in action_events} |
            {row["execution_id"] for row in eligible_executions}),
        "action_events": action_events}


def validate_failure_assessments(value: Any, evidence: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Keep only GPT failure classifications grounded in an exact OCR observation."""
    known: dict[tuple[str, str, str], Mapping[str, Any]] = {}
    for observation in evidence.get("recognized_gameplay_text", ()):
        observation_id = str(observation.get("source_observation_id") or "")
        for region_index, region in enumerate(observation.get("regions", ())):
            if isinstance(region, Mapping) and str(region.get("text") or "").strip():
                text = " ".join(str(region["text"]).split())
                known[(observation_id, re.sub(r"[^a-z0-9]+", " ", text.casefold()).strip(),
                    _ocr_region_id(text, region.get("bbox"), region_index))] = observation
    execution_by_id = {str(row.get("execution_id")): row for row in
        evidence.get("eligible_executions", ()) if isinstance(row, Mapping)}
    results = []
    seen = set()
    for item in value if isinstance(value, (list, tuple)) else ():
        if not isinstance(item, Mapping):
            continue
        observation_id = str(item.get("observation_id") or "")
        message = " ".join(str(item.get("message") or "").split())
        normalized = re.sub(r"[^a-z0-9]+", " ", message.casefold()).strip()
        region_id = str(item.get("region_id") or "")
        candidates = [key for key in known if key[:2] == (observation_id, normalized)]
        key = (observation_id, normalized, region_id) if region_id else (
            candidates[0] if len(candidates) == 1 else (observation_id, normalized, ""))
        if not message or key not in known or key in seen:
            continue
        observation = known[key]
        observation_time = _finite_number(observation.get("source_timestamp_s"))
        related = []
        for execution_id in item.get("relevant_execution_ids", ()):
            execution = execution_by_id.get(str(execution_id))
            execution_time = _finite_number(execution.get("start_s")) if execution else None
            if (execution is not None and observation_time is not None and
                    execution_time is not None and execution_time <= observation_time):
                related.append(str(execution_id))
        results.append({"observation_id": observation_id, "region_id": key[2], "message": message,
            "classification": item.get("classification", "uncertain"),
            "relevant_execution_ids": list(dict.fromkeys(related)),
            "explanation": str(item.get("explanation") or ""),
            **{name: item[name] for name in ("assessment_source", "assessment_failure_reason",
                "association_status", "association_failure_reason") if name in item}})
        seen.add(key)
    return results


def validate_strategic_assessments(value: Any,
        evidence: Mapping[str, Any]) -> list[dict[str, Any]]:
    executions = {str(row.get("execution_id")): row for row in evidence.get(
        "eligible_executions", ()) if isinstance(row, Mapping)}
    expected = {(str(row.get("request_id")), str(row.get("script_id")),
        str(row.get("execution_id"))): row for row in evidence.get(
            "strategic_request_evidence", ()) if isinstance(row, Mapping)}
    screenshot_ids = {str(row.get("screenshot_id")) for row in
        evidence.get("all_screenshots", ()) if isinstance(row, Mapping)}
    result = []
    seen = set()
    for item in value if isinstance(value, (list, tuple)) else ():
        if not isinstance(item, Mapping):
            continue
        key = (str(item.get("request_id") or ""), str(item.get("script_id") or ""),
            str(item.get("execution_id") or ""))
        if key not in expected or key in seen:
            continue
        execution = executions.get(key[2], {})
        source_ids = set(expected[key].get("source_observation_ids", ())) | set(
            expected[key].get("execution_observation_ids", ())) | {
                str(value) for value in (execution.get("before_observation_id"),
                    execution.get("execution_observation_id"), execution.get(
                        "after_observation_id"), *execution.get(
                            "supporting_observation_ids", ())) if value}
        eligible_screenshots = sorted((row for row in evidence.get("all_screenshots", ())
            if isinstance(row, Mapping) and _finite_number(row.get("elapsed_s")) is not None),
            key=lambda row: float(row["elapsed_s"]))
        start_s = _finite_number(execution.get("start_s"))
        completion_s = _finite_number(execution.get("completion_s"))
        temporal = [next((str(row.get("screenshot_id")) for row in reversed(eligible_screenshots)
            if start_s is not None and float(row["elapsed_s"]) <= start_s), None),
            next((str(row.get("screenshot_id")) for row in eligible_screenshots
            if completion_s is not None and float(row["elapsed_s"]) >= completion_s), None)]
        source_ids.update(value for value in temporal if value)
        cited = [str(value) for value in item.get("supporting_observation_ids", ())
            if str(value) in screenshot_ids and str(value) in source_ids]
        result.append({**dict(item), "supporting_observation_ids": cited})
        seen.add(key)
    return result


def calculate_postmortem_failure_metrics(recognized: Iterable[Mapping[str, Any]],
        assessments: Iterable[Mapping[str, Any]],
        executions: Iterable[Mapping[str, Any]],
        outcome_assessments: Iterable[Mapping[str, Any]] = ()) -> dict[str, Any]:
    """Aggregate OCR messages and validated GPT classifications without losing OCR evidence."""
    recognized_observations = list(recognized)
    recognized_rows = []
    for observation in recognized_observations:
        for region_index, region in enumerate(observation.get("regions", ()) or ()):
            text = " ".join(str(region.get("text") or "").split()) if isinstance(region, Mapping) else ""
            if text:
                recognized_rows.append({"observation_id": observation.get("source_observation_id"),
                    "timestamp_s": observation.get("source_timestamp_s"), "text": text,
                    "region_id": _ocr_region_id(text, region.get("bbox"), region_index)})
    assessment_rows = list(assessments)
    explicit = [row for row in assessment_rows if row.get("classification") == "explicit_failure"]
    by_key: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
    for row in explicit:
        key = (" ".join(str(row.get("message") or "").split()).casefold(),
            str(row.get("message") or ""), str(row.get("region_id") or ""))
        by_key.setdefault(key, []).append(dict(row))
    persistent = []
    for (_norm, message, region_id), rows in by_key.items():
        rows.sort(key=lambda row: next((_finite_number(item.get("timestamp_s")) for item in recognized_rows
            if item.get("observation_id") == row.get("observation_id")), float("inf")))
        if len(rows) > 1:
            persistent.append({"message": message,
                "region_id": region_id,
                "observation_ids": [row.get("observation_id") for row in rows],
                "persistent_observation_count": len(rows),
                "execution_ids": sorted({execution_id for row in rows
                    for execution_id in row.get("relevant_execution_ids", ())})})
    execution_by_id = {str(row.get("execution_id")): row for row in executions
        if isinstance(row, Mapping)}
    outcome_by_id = {str(row.get("execution_id")): row.get("outcome") for row in outcome_assessments
        if isinstance(row, Mapping)}
    repeats: dict[tuple[str, str, str], set[str]] = {}
    for row in explicit:
        message = str(row.get("message") or "")
        for execution_id in row.get("relevant_execution_ids", ()):
            execution = execution_by_id.get(str(execution_id), {})
            script_id = str(execution.get("script_id") or "unknown")
            inputs = execution.get("requested_inputs") or {}
            coords = None
            if isinstance(inputs, Mapping):
                coords = (inputs.get("mouse_position") or inputs.get("target_coordinates") or
                    inputs.get("coordinates"))
                if coords is None and isinstance(inputs.get("x"), (int, float)) and isinstance(
                        inputs.get("y"), (int, float)):
                    coords = [inputs["x"], inputs["y"]]
            target = "unknown"
            if isinstance(coords, (list, tuple)) and len(coords) == 2:
                target = ",".join(f"{float(value):.3g}" for value in coords
                    if isinstance(value, (int, float)) and not isinstance(value, bool)) or "unknown"
            repeats.setdefault((message, script_id, target), set()).add(str(execution_id))
    repeated = [{"message": message, "script_id": script, "target_coordinates": target,
        "execution_count": len(ids), "execution_ids": sorted(ids)}
        for (message, script, target), ids in sorted(repeats.items()) if len(ids) > 1]
    awaiting = [row for row in recognized_rows if not any(
        item.get("observation_id") == row.get("observation_id") and
        str(item.get("region_id") or "") == str(row.get("region_id") or "") and
        " ".join(str(item.get("message") or "").split()).casefold() == row["text"].casefold()
        for item in assessment_rows)]
    first_seen: dict[tuple[str, str], str] = {}
    new_failure_messages = []
    for row in sorted(recognized_rows, key=lambda item: (
            _finite_number(item.get("timestamp_s"))
            if _finite_number(item.get("timestamp_s")) is not None else float("inf"),
            str(item.get("observation_id")))):
        normalized = " ".join(str(row["text"]).split()).casefold()
        first_seen.setdefault((normalized, str(row.get("region_id") or "")),
            str(row.get("observation_id") or ""))
    for row in explicit:
        normalized = " ".join(str(row.get("message") or "").split()).casefold()
        if first_seen.get((normalized, str(row.get("region_id") or ""))) == str(
                row.get("observation_id") or ""):
            new_failure_messages.append(dict(row))
    observation_order = []
    for row in sorted(recognized_rows, key=lambda item: (
            _finite_number(item.get("timestamp_s"))
            if _finite_number(item.get("timestamp_s")) is not None else float("inf"),
            str(item.get("observation_id")))):
        observation_id = str(row.get("observation_id") or "")
        if observation_id and (not observation_order or observation_order[-1] != observation_id):
            observation_order.append(observation_id)
    order_index = {observation_id: index for index, observation_id in enumerate(observation_order)}
    occurrences: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for row in recognized_rows:
        normalized = " ".join(str(row["text"]).split()).casefold()
        occurrences.setdefault((normalized, str(row.get("region_id") or "")), []).append(row)
    persistent_ocr = []
    for rows in occurrences.values():
        sorted_rows = sorted(rows, key=lambda item: order_index.get(
            str(item.get("observation_id") or ""), -1))
        run = [sorted_rows[0]] if sorted_rows else []
        runs = []
        for row in sorted_rows[1:]:
            prior_index = order_index.get(str(run[-1].get("observation_id") or ""), -1)
            current_index = order_index.get(str(row.get("observation_id") or ""), -1)
            if current_index == prior_index + 1:
                run.append(row)
            else:
                runs.append(run)
                run = [row]
        if run:
            runs.append(run)
        persistent_ocr.extend({"text": str(run[0]["text"]), "region_id": run[0].get("region_id"),
            "observation_ids": [str(row.get("observation_id")) for row in run],
            "timestamps_s": [row.get("timestamp_s") for row in run],
            "persistent_observation_count": len(run)} for run in runs if len(run) > 1)
    message_counts: dict[str, int] = {}
    script_counts: dict[str, int] = {}
    for row in explicit:
        message_counts[str(row.get("message") or "")] = message_counts.get(
            str(row.get("message") or ""), 0) + 1
        for execution_id in row.get("relevant_execution_ids", ()):
            script_id = str(execution_by_id.get(str(execution_id), {}).get("script_id") or "unassociated")
            script_counts[script_id] = script_counts.get(script_id, 0) + 1
    return {"ocr_text_region_count": len(recognized_rows),
        "detected_failure_message_count": len(explicit),
        "ocr_recognized_message_count": len(recognized_rows),
        "strategically_classified_message_count": len(assessment_rows),
        "awaiting_strategic_assessment_count": len(awaiting),
        "failure_counts_by_message": dict(sorted(message_counts.items())),
        "failure_counts_by_script": dict(sorted(script_counts.items())),
        "ocr_recognized_messages": recognized_rows,
        "classified_failure_messages": explicit,
        "new_failure_messages": new_failure_messages,
        "persistent_ocr_messages": persistent_ocr,
        "awaiting_strategic_assessment_messages": awaiting,
        "persistent_failure_messages": persistent,
        "consolidated_ocr_messages": consolidate_ocr_evidence(recognized_observations),
        "repeated_execution_associations": repeated,
        "repeated_ineffective_execution_associations": [{**row,
            "execution_ids": [execution_id for execution_id in row["execution_ids"]
                if outcome_by_id.get(execution_id) == "ineffective"],
            "execution_count": sum(outcome_by_id.get(execution_id) == "ineffective"
                for execution_id in row["execution_ids"])} for row in repeated
            if sum(outcome_by_id.get(execution_id) == "ineffective"
                for execution_id in row["execution_ids"]) > 1],
        "repeated_execution_association_count": sum(row["execution_count"] for row in repeated)}


def analyze_visual_response(value: Any, evidence: Mapping[str, Any]) -> dict[str, Any]:
    if not isinstance(value, Mapping):
        raise ValueError("post-mortem response must be an object")
    value = dict(value)
    # A malformed screenshot row must not discard independently valid execution,
    # OCR, strategic, memory or problem assessments from this same response.
    for field in ("state_assessments", "execution_assessments", "failure_assessments",
                  "strategic_assessments", "problems"):
        if not isinstance(value.get(field), list):
            value[field] = []
    state_item_schema = POSTMORTEM_SCHEMA["properties"]["state_assessments"]["items"]
    valid_states, invalid_state_rows = [], []
    for row in value["state_assessments"]:
        try:
            Draft202012Validator(state_item_schema).validate(row)
            valid_states.append(dict(row))
        except Exception as exc:
            invalid_state_rows.append(f"{type(exc).__name__}: {exc}")
    value["state_assessments"] = valid_states
    # Filter malformed entries in the other arrays individually as well.
    for field in ("execution_assessments", "failure_assessments", "strategic_assessments",
                  "problems"):
        item_schema = POSTMORTEM_SCHEMA["properties"][field]["items"]
        kept = []
        for row in value[field]:
            try:
                Draft202012Validator(item_schema).validate(row)
                kept.append(dict(row))
            except Exception:
                continue
        value[field] = kept
    memory_schema = POSTMORTEM_SCHEMA["properties"]["strategic_memory_analysis"]
    memory = value.get("strategic_memory_analysis")
    try:
        Draft202012Validator(memory_schema).validate(memory)
        memory = dict(memory)
    except Exception:
        memory = {key: "" for key in memory_schema["properties"]}
    screenshot_ids = {str(row["screenshot_id"]) for row in evidence.get("screenshots", [])}
    reviewed_screenshot_ids = {str(row["screenshot_id"]) for row in
        evidence.get("review_screenshots", evidence.get("screenshots", []))}
    action_ids = {str(value) for value in evidence.get("action_ids", [])}
    eligible_execution_by_id = {str(row.get("execution_id")): row
        for row in evidence.get("eligible_executions", evidence.get("verified_executions", ()))
        if isinstance(row, Mapping) and row.get("execution_id") and row.get("script_id")}
    duration = float(evidence.get("duration_s") or 0.0)
    assessments = []
    states: dict[str, str] = {}
    rejected_state_assessments = []
    screenshot_times = {str(row["screenshot_id"]): float(row["elapsed_s"])
                        for row in evidence.get("screenshots", [])}
    for row in value["state_assessments"]:
        screenshot_id = str(row["screenshot_id"])
        if screenshot_id not in screenshot_ids:
            rejected_state_assessments.append({"screenshot_id": screenshot_id,
                "reason": "unknown screenshot reference"})
            continue
        if screenshot_id in states:
            rejected_state_assessments.append({"screenshot_id": screenshot_id,
                "reason": "duplicate screenshot assessment"})
            continue
        states[screenshot_id] = row["state"]
        assessments.append({**row, "elapsed_s": screenshot_times[screenshot_id]})
    for missing_id in sorted(screenshot_ids - set(states)):
        assessments.append({"screenshot_id": missing_id, "state": "unknown",
            "visible_progress": False, "action_correlated_change": False,
            "summary": "No valid screenshot-specific assessment was returned.",
            "elapsed_s": screenshot_times[missing_id]})
        rejected_state_assessments.append({"screenshot_id": missing_id,
            "reason": "missing valid screenshot assessment"})
    execution_assessments = []
    rejected_execution_assessments = []
    seen_execution_ids = set()
    for item in value.get("execution_assessments", ()):
        execution_id = str(item.get("execution_id") or "")
        source = eligible_execution_by_id.get(execution_id)
        observation_ids = [str(value) for value in item.get(
            "supporting_observation_ids", ())]
        reason = None
        if source is None:
            reason = "execution is not in the verified execution evidence"
        elif execution_id in seen_execution_ids:
            reason = "execution was assessed more than once"
        elif str(item.get("script_id") or "") != str(source.get("script_id")):
            reason = "script ID does not match verified execution"
        elif any(value not in reviewed_screenshot_ids or value not in set(
                source.get("supporting_observation_ids", ())) for value in observation_ids):
            reason = "supporting observation is unavailable or not linked to execution"
        elif item.get("outcome") != "uncertain" and not observation_ids:
            reason = "non-uncertain outcome lacks supporting screenshots"
        if reason:
            rejected_execution_assessments.append({"execution_id": execution_id,
                "reason": reason})
            continue
        seen_execution_ids.add(execution_id)
        execution_assessments.append({**dict(item),
            "supporting_observation_ids": observation_ids})
    proposed_problems = []
    action_times = {str(row["execution_id"]): float(row.get("start_s") or 0.0)
                    for row in evidence.get("eligible_executions", ())}
    action_times.update({str(row["execution_id"]): float(row["elapsed_s"])
                    for row in evidence.get("action_events", [])})
    ordered_screenshots = sorted(screenshot_times.items(), key=lambda item: item[1])
    sample_tolerance = (duration / max(1, len(ordered_screenshots) - 1) + 1.0
                        if ordered_screenshots else 0.0)
    rejected_problems = []
    for problem in value["problems"]:
        start, end, reported_duration = (float(problem[key]) for key in
                                         ("start_s", "end_s", "duration_s"))
        if end < start or end > duration + 1.0:
            rejected_problems.append({"category": problem["category"],
                "reason": "problem timestamps are outside the episode"})
            continue
        if abs((end - start) - reported_duration) > 0.5:
            rejected_problems.append({"category": problem["category"],
                "reason": "duration does not match start/end"})
            continue
        supplied_screens = list(dict.fromkeys(str(value) for value in problem["screenshot_ids"]
            if str(value) in reviewed_screenshot_ids))
        supplied_actions = list(dict.fromkeys(str(value) for value in problem["execution_ids"]
            if str(value) in action_ids))
        unknown_screens = set(problem["screenshot_ids"]) - reviewed_screenshot_ids
        unknown_actions = set(problem["execution_ids"]) - action_ids
        if not supplied_screens:
            rejected_problems.append({"category": problem["category"],
                "reason": (f"unknown screenshot {sorted(unknown_screens)[0]} cited"
                    if unknown_screens else "no valid screenshot evidence cited")})
            continue
        cited_times = [screenshot_times[screenshot_id] for screenshot_id in supplied_screens
            if screenshot_id in screenshot_times]
        if not any(start - sample_tolerance <= time_s <= end + sample_tolerance
                   for time_s in cited_times):
            rejected_problems.append({"category": problem["category"],
                "start_s": start, "end_s": end,
                "reason": "cited screenshots do not overlap the problem interval"})
            continue
        bad_execution = None
        for execution_id in supplied_actions:
            execution_t = action_times.get(execution_id)
            if execution_t is not None and not start - 5.0 <= execution_t <= end + 5.0:
                bad_execution = execution_id
                break
        if bad_execution is not None:
            rejected_problems.append({"category": problem["category"],
                "start_s": start, "end_s": end,
                "reason": f"execution {bad_execution} falls outside the problem interval"})
            continue
        safe_problem = dict(problem)
        safe_problem["screenshot_ids"] = supplied_screens
        safe_problem["execution_ids"] = supplied_actions
        if unknown_screens or unknown_actions:
            rejected_problems.append({"category": problem["category"],
                "start_s": start, "end_s": end,
                "reason": "invalid references were removed; valid evidence retained"})
        proposed_problems.append(safe_problem)
    state_durations: dict[str, float] = {}
    assessments.sort(key=lambda row: row["elapsed_s"])
    state_intervals = []
    for index, current in enumerate(assessments):
        next_t = (assessments[index + 1]["elapsed_s"] if index + 1 < len(assessments)
                  else duration)
        if next_t <= current["elapsed_s"]:
            continue
        segment = {"state": current["state"], "start_s": current["elapsed_s"],
            "end_s": min(duration, next_t), "screenshot_ids": [current["screenshot_id"]]}
        if state_intervals and state_intervals[-1]["state"] == segment["state"] and \
                abs(state_intervals[-1]["end_s"] - segment["start_s"]) < 1e-6:
            state_intervals[-1]["end_s"] = segment["end_s"]
            state_intervals[-1]["screenshot_ids"].append(current["screenshot_id"])
        else:
            state_intervals.append(segment)
    state_categories = {"start_screen": "start_screen", "menu": "menus",
                        "death_or_restart": "death_or_restart"}
    problems = []
    for interval in state_intervals:
        state = interval["state"]
        elapsed = interval["end_s"] - interval["start_s"]
        if state != "unknown":
            state_durations[state] = state_durations.get(state, 0.0) + elapsed
        category = state_categories.get(state)
        if category is None or elapsed <= 0:
            continue
        match = next((problem for problem in proposed_problems
            if problem["category"] == category and
            problem["start_s"] <= interval["end_s"] and problem["end_s"] >= interval["start_s"]), None)
        cited_screenshots = list(interval["screenshot_ids"])
        following = next((row for row in assessments
            if abs(row["elapsed_s"] - interval["end_s"]) < 1e-6), None)
        if following is not None:
            cited_screenshots.append(following["screenshot_id"])
        cited_actions = [str(row["execution_id"]) for row in evidence.get("action_events", [])
            if interval["start_s"] <= float(row["elapsed_s"]) <= interval["end_s"]]
        problems.append({"category": category, "start_s": interval["start_s"],
            "end_s": interval["end_s"], "duration_s": elapsed,
            "description": (match["description"] if match else
                f"Sampled screenshots remained in the {state.replace('_', ' ')} state."),
            "screenshot_ids": list(dict.fromkeys(cited_screenshots)),
            "execution_ids": cited_actions[:3] + cited_actions[-2:] if len(cited_actions) > 5
                else cited_actions,
            "confirmed_cause": match["confirmed_cause"] if match else None,
            "cause_confidence": match["cause_confidence"] if match else "unknown"})
    active_intervals = [interval for interval in state_intervals
                        if interval["state"] == "active_gameplay"]
    score_progression = evidence.get("score_progression", [])
    input_activity = evidence.get("input_activity", {})
    repeated_candidates = input_activity.get(
        "repeated_action_candidates_requiring_visual_result_check", [])
    no_input_candidates = input_activity.get(
        "no_input_intervals_requiring_visual_state_check", [])
    for problem in proposed_problems:
        category = problem["category"]
        if category in state_categories.values():
            continue
        if category == "no_input_active_gameplay":
            intersections = [(max(problem["start_s"], gap["start_s"], active["start_s"]),
                              min(problem["end_s"], gap["end_s"], active["end_s"]))
                for gap in no_input_candidates for active in active_intervals]
            intersections = [(start, end) for start, end in intersections if end > start]
            if not intersections:
                continue
            start, end = max(intersections, key=lambda pair: pair[1] - pair[0])
            problem["start_s"], problem["end_s"] = start, end
            problem["duration_s"] = end - start
            nearby_screens = sorted((row for row in evidence.get("screenshots", [])
                if start - sample_tolerance <= float(row["elapsed_s"]) <= end + sample_tolerance),
                key=lambda row: min(abs(float(row["elapsed_s"]) - start),
                                    abs(float(row["elapsed_s"]) - end)))
            if not nearby_screens:
                continue
            problem["screenshot_ids"] = [str(row["screenshot_id"]) for row in nearby_screens[:4]]
            problem["execution_ids"] = [str(row["execution_id"]) for row in
                evidence.get("action_events", []) if start - 5.0 <= float(row["elapsed_s"]) <= end + 5.0]
        elif category == "repeating_actions_no_visible_result":
            relevant_ids = set(problem["execution_ids"])
            cited_assessments = [row for row in execution_assessments
                if str(row.get("execution_id")) in relevant_ids]
            if (relevant_ids and cited_assessments and
                    {str(row.get("execution_id")) for row in cited_assessments} == relevant_ids and
                    all(row.get("outcome") == "effective" for row in cited_assessments)):
                rejected_problems.append({"category": category,
                    "start_s": problem["start_s"], "end_s": problem["end_s"],
                    "reason": "every cited execution was assessed effective for its intended outcome"})
                continue
            relevant_candidates = [candidate for candidate in repeated_candidates
                if candidate["start_s"] <= problem["end_s"] and
                candidate["end_s"] >= problem["start_s"] and
                relevant_ids.intersection(candidate["execution_ids"])]
            if not relevant_candidates:
                continue
        problems.append(problem)
    rejected_causes = []
    for problem in proposed_problems:
        confidence = str(problem.get("cause_confidence") or "unknown")
        cause = problem.get("confirmed_cause")
        if confidence in {"confirmed", "likely"} and (not str(cause or "").strip() or
                str(cause).strip().casefold() in {"not established", "unknown", "none", "n/a"} or
                str(cause).strip().casefold().startswith("unknown ") or
                not (problem.get("screenshot_ids") or problem.get("execution_ids"))):
            rejected_causes.append({"category": problem.get("category"),
                "reason": "cause classification lacks both a concrete cause and evidence references"})
            problem["cause_confidence"] = "unknown"
            problem["confirmed_cause"] = None
        elif confidence == "unknown":
            problem["confirmed_cause"] = None
    failure_assessments = validate_failure_assessments(
        value.get("failure_assessments", ()), evidence)
    strategic_assessments = validate_strategic_assessments(
        value.get("strategic_assessments", ()), evidence)
    outcome_metrics = _postmortem_outcome_metrics(
        list(eligible_execution_by_id.values()), execution_assessments, failure_assessments,
        rejected_execution_assessments)
    failure_metrics = calculate_postmortem_failure_metrics(
        evidence.get("recognized_gameplay_text", ()), failure_assessments,
        evidence.get("eligible_executions", ()), execution_assessments)
    return {"state_assessments": assessments,
        "execution_assessments": execution_assessments,
        "unassessed_execution_ids": sorted(set(eligible_execution_by_id) - seen_execution_ids),
        "rejected_execution_assessments": rejected_execution_assessments,
        "gameplay_outcome_metrics": outcome_metrics,
        "failure_assessments": failure_assessments,
        "gameplay_failure_metrics": failure_metrics,
        "strategic_assessments": strategic_assessments,
        "state_intervals_approx": state_intervals,
        "state_durations_approx_s": state_durations,
        "problems": problems, "rejected_visual_problems": rejected_problems,
        "rejected_causal_assessments": rejected_causes,
        "overall_summary": str(value.get("overall_summary") or ""),
        "strategic_memory_analysis": memory,
        "rejected_state_assessments": rejected_state_assessments,
        "invalid_state_row_count": len(invalid_state_rows)}


def summarize_llm_scripts(events: Iterable[Mapping[str, Any]], artifact_root: Path) -> dict[str, Any]:
    """Summarize registered LLM scripts and their later execution from trace/debug evidence."""
    rows = [dict(event) for event in events]
    definitions: dict[tuple[str, str], Mapping[str, Any]] = {}
    for path in Path(artifact_root).glob("gcastarter_debug/**/answer_*.json"):
        try:
            answer = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        request_id = str((answer.get("validation") or {}).get("request_id") or "")
        parsed = answer.get("parsed") or {}
        for script in parsed.get("new_scripts", []):
            if isinstance(script, Mapping) and script.get("script_id"):
                definitions[(request_id, str(script["script_id"]))] = script

    registered: dict[str, dict[str, Any]] = {}
    proposed_count = rejected_count = 0
    for event in rows:
        if event.get("event_type") != "gcastarter.strategic_scripts":
            continue
        payload = _payload(event)
        rejected_count += len(payload.get("rejected_scripts") or {})
        request_id = str(payload.get("request_id") or _correlations(event).get("request_id") or "")
        proposed_count += max(int(payload.get("proposed_script_count", 0) or 0),
            sum(1 for source_request, _script_id in definitions if source_request == request_id))
        event_definitions = {str(item.get("script_id")): item
            for item in payload.get("registered_scripts", []) if isinstance(item, Mapping)}
        for script_id in payload.get("registered_script_ids") or []:
            key = str(script_id)
            script = event_definitions.get(key) or definitions.get((request_id, key), {})
            registered.setdefault(key, {"script_id": key, "steps": list(script.get("steps") or []),
                "selected_count": 0})

    for event in rows:
        payload = _payload(event)
        if event.get("event_type") == "gcastarter.script_arbitration":
            script_id = str(payload.get("script_id") or "")
            if script_id in registered and payload.get("selected_source") == "gcastarter_strategic_script":
                registered[script_id]["selected_count"] += 1
    return {"proposed_count": proposed_count, "registered_count": len(registered),
        "rejected_count": rejected_count, "scripts": list(registered.values())}


def _action_label(row: Mapping[str, Any]) -> str:
    keys = row.get("actual_held_keys") or row.get("keys") or []
    buttons = row.get("actual_held_buttons") or row.get("mouse_buttons") or []
    parts = ["+".join(str(key) for key in keys)] if keys else []
    parts.extend(f"{button} mouse" for button in buttons)
    wheel = row.get("actual_wheel", row.get("wheel", 0))
    if wheel:
        parts.append(f"scroll {wheel:+g}")
    return " + ".join(parts) if parts else "idle"


def _build_prompt(evidence: Mapping[str, Any], metrics: Mapping[str, Any], *,
                  strategic_memory: list[Mapping[str, Any]] | None = None) -> str:
    prompt_metrics = dict(metrics)
    input_activity = dict(metrics.get("input_activity", {}))
    input_activity["repeated_action_candidates_requiring_visual_result_check"] = [
        {**row, "execution_count": len(row.get("execution_ids", [])),
         "execution_ids": row.get("execution_ids", []) if len(row.get("execution_ids", [])) <= 6
            else row.get("execution_ids", [])[:3] + row.get("execution_ids", [])[-2:]}
        for row in input_activity.get("repeated_action_candidates_requiring_visual_result_check", [])]
    prompt_metrics["input_activity"] = input_activity
    return ("Review this completed gameplay evaluation. Screenshot-based durations are approximate.\n"
        "For every problem, give start/end/duration, cite the screenshot IDs and executed action IDs, "
        "and state a confirmed cause only when directly established by those sources. Include observed "
        "start/title screens, death/restart screens, menus, repetitive actions without visible results, "
        "and input-free intervals only when the screenshots show active gameplay. For each screenshot, "
        "set action_correlated_change true when score, objective, player position, or lifecycle changes "
        "relative to the prior sample in a way plausibly affected by input; ignore ambient animation. "
        "A no-input interval "
        "may be intentional; explain the evidence. Do not classify repeated actions as having no result "
        "when an action-correlated change plausibly caused by those exact executions is visible. Passive score/resource "
        "changes, unrelated camera movement and ambient animation do not invalidate an ineffective-action finding. "
        "When cause or intended outcome is unclear, preserve uncertainty. Use the deterministic "
        "metrics for model latency and execution discrepancies; do not estimate or replace them. Compare requested action signatures "
        "with confirmed physical-input feedback when supplied.\n\n"
        f"Game: {evidence['game_id']}\nEpisode duration: {evidence['duration_s']:.2f} seconds\n"
        "Public gameplay objective and controls (when available):\n" +
        json.dumps(evidence.get("game_context") or {"availability": "not recorded"},
            ensure_ascii=False, separators=(",", ":")) + "\n"
        "Deterministic trace metrics:\n" + json.dumps(prompt_metrics, ensure_ascii=False) +
        "\nTimestamped evaluator score samples:\n" +
        json.dumps(evidence.get("score_progression", []), ensure_ascii=False,
                   separators=(",", ":")) +
        "\nTimestamped screenshots and actions between adjacent samples:\n" +
        json.dumps(evidence["timeline"], ensure_ascii=False, separators=(",", ":")) +
        "\nEligible gameplay script invocations (every invocation exactly once; unverified inputs "
        "must receive an uncertain outcome, not be omitted):\n" +
        json.dumps(evidence.get("eligible_executions", []), ensure_ascii=False,
                   separators=(",", ":")) +
        "\nOCR regions to inspect without keyword prefiltering:\n" +
        json.dumps(evidence.get("recognized_gameplay_text", []), ensure_ascii=False,
                   separators=(",", ":")) +
        "\nStrategic request → response → recommended script → physical execution records, including "
        "the source screenshots available at request time:\n" +
        json.dumps(evidence.get("strategic_request_evidence", []), ensure_ascii=False,
                   separators=(",", ":")) +
        "\nFor every OCR region, classify explicit_failure, not_failure, or uncertain and associate only "
        "relevant preceding executions. Identify persistent versus newly occurring messages. For each "
        "spatial recommendation, judge whether its source information remained applicable at execution. "
        "Cite only supplied observation and execution IDs.\n"
        "\nTrace-derived input gaps and repeated-action candidates that need visual confirmation:\n" +
        json.dumps(input_activity, ensure_ascii=False,
                   separators=(",", ":")) +
        "\nStrategic LLM findings, exact preceding memory and subsequent responses (chronological):\n" +
        json.dumps({"reviewed_screenshot_ids": [row["screenshot_id"]
            for row in evidence.get("review_screenshots", evidence.get("screenshots", []))],
            "responses": strategic_memory or []}, ensure_ascii=False, separators=(",", ":")) +
        "\nAnalyze actual findings against their previous findings, request screenshot IDs, submitted execution "
        "history, available screenshots and later findings. Distinguish supported observations from assumptions. "
        "Identify useful discoveries, redundant or stale memory, incorrect interpretations, and whether useful "
        "knowledge was retained into subsequent responses. Recommend prompt or memory improvements grounded in "
        "these examples. Cite response_id values for concrete claims. Use only available screenshots; if a request "
        "screenshot ID was not among reviewed_screenshot_ids, do not claim to have visually verified it. Use the "
        "deterministic findings count and average above, not an estimate. If no findings were returned, state that.\n\n"
        "Return one execution_assessments item per supplied eligible execution. Use uncertain when evidence does not "
        "support a concrete classification. Return the required states, concrete gameplay problems, execution "
        "assessments, failure_assessments, strategic_assessments and strategic_memory_analysis. Every problem must "
        "cite at least one supplied screenshot ID; cite action IDs when action evidence is relevant.")


def _assess_execution_batches(client: Any, evidence: Mapping[str, Any], *,
                              image_cache: Path | None = None
        ) -> tuple[list[dict[str, Any]], list[str], float]:
    """Ask GPT Luna to assess every eligible invocation in bounded evidence batches."""
    executions = list(evidence.get("eligible_executions", ()))
    screenshot_rows = evidence.get("review_screenshots") or evidence.get("all_screenshots", ())
    screenshots = {str(row.get("screenshot_id")): row for row in screenshot_rows
        if isinstance(row, Mapping) and row.get("screenshot_id")}
    results: list[dict[str, Any]] = []
    errors: list[str] = []
    total_latency_s = 0.0
    start = 0
    batch_size = EXECUTION_ASSESSMENT_BATCH_SIZE
    while start < len(executions):
        batch = executions[start:start + batch_size]
        expected = {str(row.get("execution_id")): row for row in batch}
        accepted: dict[str, dict[str, Any]] = {}
        failure_history: dict[str, list[str]] = {execution_id: [] for execution_id in expected}
        split_batch = False
        for _attempt in range(2):
            pending_rows = [row for execution_id, row in expected.items()
                if execution_id not in accepted]
            if not pending_rows:
                break
            observation_ids = list(dict.fromkeys(str(observation_id)
                for execution in pending_rows
                for observation_id in execution.get("supporting_observation_ids", ())
                if str(observation_id) in screenshots))
            image_paths = list(dict.fromkeys(str(screenshots[observation_id]["image_path"])
                for observation_id in observation_ids
                if screenshots[observation_id].get("image_path")))
            prompt = (
                "Assess only the listed eligible gameplay script invocations against the public objective and "
                "controls. Use requested and physically executed inputs, status, duration, measurements and "
                "paired screenshots. Distinguish passive progress from action-associated outcomes; pixel change "
                "alone is not success. Unclear causality must be uncertain. Return one assessment per supplied "
                "execution ID and exact script ID. Cite only that execution's supporting observation IDs.\n"
                f"Game: {evidence.get('game_id')}\nPublic gameplay objective and controls:\n" +
                json.dumps(evidence.get("game_context") or {"availability": "not recorded"},
                    ensure_ascii=False, separators=(",", ":")) +
                "\nExecution evidence batch:\n" +
                json.dumps(pending_rows, ensure_ascii=False, separators=(",", ":")) +
                "\nScreenshots are identified by observation ID: " +
                json.dumps(observation_ids, ensure_ascii=False))
            image_paths = _images_that_fit_request(prompt, image_paths,
                EXECUTION_ASSESSMENT_SCHEMA, image_cache or
                    Path(tempfile.gettempdir()) / "gca-postmortem-images")
            pending_ids = {str(row.get("execution_id")) for row in pending_rows}
            pending_expected = {key: expected[key] for key in pending_ids}
            attempt_reason = None
            try:
                result, latency = _run_checked_structured(client, prompt=prompt,
                    image_paths=image_paths, schema=EXECUTION_ASSESSMENT_SCHEMA)
                if isinstance(latency, (int, float)) and not isinstance(latency, bool):
                    total_latency_s += max(0.0, float(latency))
                parsed = result.get("parsed") if isinstance(result, Mapping) else result
                # Validate entries separately so one malformed item does not
                # discard other exact, grounded execution assessments.
                if not isinstance(parsed, Mapping) or not isinstance(
                        parsed.get("execution_assessments"), list):
                    raise ValueError("response omitted execution_assessments array")
                seen: set[str] = set()
                invalid: list[str] = []
                for raw_item in parsed["execution_assessments"]:
                    if not isinstance(raw_item, Mapping):
                        invalid.append("non-object execution assessment")
                        continue
                    item = dict(raw_item)
                    execution_id = str(item.get("execution_id") or "")
                    source = pending_expected.get(execution_id)
                    if source is None:
                        invalid.append(f"unknown execution ID {execution_id!r}")
                        continue
                    if execution_id in seen:
                        failure_history[execution_id].append("duplicate execution assessment")
                        continue
                    try:
                        Draft202012Validator(EXECUTION_ASSESSMENT_SCHEMA["properties"][
                            "execution_assessments"]["items"]).validate(item)
                    except Exception as exc:
                        failure_history[execution_id].append(f"invalid schema: {exc}")
                        continue
                    if str(item.get("script_id") or "") != str(source.get("script_id") or ""):
                        failure_history[execution_id].append("script ID mismatch")
                        continue
                    allowed = {str(value) for value in source.get(
                        "supporting_observation_ids", ()) if str(value) in screenshots}
                    cited = [str(value) for value in item.get(
                        "supporting_observation_ids", ())]
                    if any(value not in allowed for value in cited):
                        failure_history[execution_id].append("unsupported observation reference")
                        continue
                    if item.get("outcome") != "uncertain" and not cited:
                        failure_history[execution_id].append("outcome lacks supporting evidence")
                        continue
                    seen.add(execution_id)
                    item["assessment_source"] = "gpt"
                    item.pop("assessment_failure_reason", None)
                    accepted[execution_id] = item
                missing = pending_ids - set(accepted)
                if invalid:
                    attempt_reason = "; ".join(invalid)
                if missing:
                    missing_reason = "assessment missing after this response"
                    for execution_id in missing:
                        failure_history[execution_id].append(missing_reason)
                    attempt_reason = f"{attempt_reason}; {missing_reason}" if attempt_reason else missing_reason
            except Exception as exc:
                attempt_reason = f"{type(exc).__name__}: {exc}"
                for execution_id in pending_ids:
                    failure_history[execution_id].append(attempt_reason)
            if attempt_reason:
                if "input_too_large" in attempt_reason.casefold() and len(batch) > 1:
                    batch_size = max(1, min(batch_size // 2, len(batch) // 2))
                    split_batch = True
                    break
        if split_batch:
            continue
        for execution_id, source in expected.items():
            if execution_id in accepted:
                results.append(accepted[execution_id])
            else:
                full_failure_reason = "; retry history: ".join(dict.fromkeys(
                    failure_history[execution_id])) or \
                    "assessment response omitted eligible execution"
                results.append({"execution_id": execution_id,
                    "script_id": str(source.get("script_id") or "unknown"),
                    "outcome": "uncertain",
                    "explanation": "GPT assessment remained unavailable or invalid after retry.",
                    "supporting_observation_ids": [], "assessment_source": "fallback",
                    "assessment_failure_reason": full_failure_reason})
                errors.append(f"batch at execution {start}: "
                    f"execution {execution_id}: {full_failure_reason}")
        start += len(batch)
    return results, errors, total_latency_s


def _consolidate_visual_problems(candidates: Iterable[Mapping[str, Any]],
        state_rows: Iterable[Mapping[str, Any]], evidence: Mapping[str, Any], *,
        accepted_screenshot_ids: Iterable[str]
        ) -> list[dict[str, Any]]:
    accepted_screens = {str(value) for value in accepted_screenshot_ids}
    screenshot_times = {str(row.get("screenshot_id")): _finite_number(row.get("elapsed_s"))
        for row in evidence.get("review_screenshots", ()) if isinstance(row, Mapping)}
    executions = {str(row.get("execution_id")): row for row in
        evidence.get("eligible_executions", ()) if isinstance(row, Mapping)}
    results: list[dict[str, Any]] = []
    for candidate in candidates:
        try:
            problem = dict(candidate)
            Draft202012Validator(VISUAL_REVIEW_SCHEMA["properties"]["problems"][
                "items"]).validate(problem)
        except Exception:
            continue
        start, end = float(problem["start_s"]), float(problem["end_s"])
        if end < start:
            continue
        cited_screens = [str(value) for value in problem.get("screenshot_ids", ())
            if str(value) in accepted_screens and
                screenshot_times.get(str(value)) is not None and
                start <= float(screenshot_times[str(value)]) <= end]
        if not cited_screens:
            cited_screens = [screen_id for screen_id in accepted_screens
                if screenshot_times.get(screen_id) is not None and
                start <= float(screenshot_times[screen_id]) <= end]
        if not cited_screens:
            continue
        cited_executions = []
        for execution_id in map(str, problem.get("execution_ids", ())):
            execution = executions.get(execution_id)
            if execution is None:
                continue
            execution_start = _finite_number(execution.get("start_s"))
            execution_end = _finite_number(execution.get("completion_s"))
            if ((execution_start is None and execution_end is None) or
                    (execution_start is not None and execution_start <= end and
                        (execution_end is None or execution_end >= start))):
                cited_executions.append(execution_id)
        problem["screenshot_ids"] = list(dict.fromkeys(cited_screens))
        problem["execution_ids"] = list(dict.fromkeys(cited_executions))
        confidence = str(problem.get("cause_confidence") or "unknown")
        cause = str(problem.get("confirmed_cause") or "").strip()
        if confidence in {"confirmed", "likely"} and (not cause or not (
                problem["screenshot_ids"] or problem["execution_ids"])):
            problem["cause_confidence"], problem["confirmed_cause"] = "unknown", None
        elif confidence == "unknown":
            problem["confirmed_cause"] = None
        duplicate = next((row for row in results if row["category"] == problem["category"]
            and max(float(row["start_s"]), start) <= min(float(row["end_s"]), end)
            and (set(row["execution_ids"]).intersection(problem["execution_ids"]) or
                SequenceMatcher(None, row["description"].casefold(),
                    problem["description"].casefold()).ratio() >= .45)), None)
        if duplicate is None:
            results.append(problem)
            continue
        duplicate["start_s"] = min(float(duplicate["start_s"]), start)
        duplicate["end_s"] = max(float(duplicate["end_s"]), end)
        duplicate["duration_s"] = duplicate["end_s"] - duplicate["start_s"]
        duplicate["screenshot_ids"] = list(dict.fromkeys(
            [*duplicate["screenshot_ids"], *problem["screenshot_ids"]]))
        duplicate["execution_ids"] = list(dict.fromkeys(
            [*duplicate["execution_ids"], *problem["execution_ids"]]))
        existing_text, new_text = duplicate["description"], problem["description"]
        if new_text.casefold() not in existing_text.casefold():
            duplicate["description"] = (existing_text if len(existing_text) >= len(new_text)
                else new_text) if SequenceMatcher(None, existing_text.casefold(),
                    new_text.casefold()).ratio() >= .45 else f"{existing_text}; {new_text}"
        old_cause = str(duplicate.get("confirmed_cause") or "").strip()
        new_cause = str(problem.get("confirmed_cause") or "").strip()
        if old_cause and new_cause and old_cause.casefold() != new_cause.casefold():
            duplicate["cause_confidence"], duplicate["confirmed_cause"] = "unknown", None
        elif problem["cause_confidence"] == "confirmed" or (
                duplicate["cause_confidence"] == "unknown" and
                problem["cause_confidence"] == "likely"):
            duplicate["cause_confidence"] = problem["cause_confidence"]
            duplicate["confirmed_cause"] = problem["confirmed_cause"]
    return results


def _review_visual_batches(client: Any, evidence: Mapping[str, Any], *,
                           image_cache: Path) -> tuple[dict[str, Any], list[str], float]:
    screenshots = list(evidence.get("review_screenshots", ()))
    by_id = {str(row.get("screenshot_id")): row for row in screenshots}
    timeline = list(evidence.get("timeline", ()))
    state_rows, problem_candidates, accepted_screenshot_ids = [], [], set()
    errors, summaries = [], []
    latency_total = 0.0
    batches = [screenshots[index:index + 4]
        for index in range(0, len(screenshots), 4)]
    state_item_schema = VISUAL_REVIEW_SCHEMA["properties"]["state_assessments"]["items"]
    problem_item_schema = VISUAL_REVIEW_SCHEMA["properties"]["problems"]["items"]
    while batches:
        batch = batches.pop(0)
        expected = {str(row.get("screenshot_id")): row for row in batch}
        accepted: dict[str, dict[str, Any]] = {}
        batch_summaries: list[str] = []
        reasons: list[str] = []
        split = False
        for _attempt in range(2):
            missing_rows = [row for screenshot_id, row in expected.items()
                if screenshot_id not in accepted]
            if not missing_rows:
                break
            ids = [str(row.get("screenshot_id")) for row in missing_rows]
            times = [float(row.get("elapsed_s", 0)) for row in missing_rows]
            related = [row for row in timeline if any(
                float(row.get("elapsed_s", -1)) == value for value in times)]
            prompt = ("Review only these supplied chronological screenshots for lifecycle state and visible "
                "gameplay problems. A grounded Play or Start control on the initial pre-game screen is a "
                "start screen; after active play a return screen is death/restart unless evidence establishes "
                "an ordinary menu. Do not infer progress from ambient animation. Return one valid state row per "
                "screenshot ID. Cite only supplied IDs.\nGame: " +
                json.dumps(evidence.get("game_context") or {}, ensure_ascii=False) +
                "\nScreenshot IDs and times: " + json.dumps([
                    {"screenshot_id": str(row.get("screenshot_id")),
                     "elapsed_s": row.get("elapsed_s")} for row in missing_rows], separators=(",", ":")) +
                "\nActions between sampled screenshots: " + json.dumps(related,
                    ensure_ascii=False, separators=(",", ":")))
            images = [str(row["image_path"]) for row in missing_rows if row.get("image_path")]
            images = _images_that_fit_request(prompt, images, VISUAL_REVIEW_SCHEMA, image_cache)
            try:
                result, latency = _run_checked_structured(client, prompt=prompt,
                    image_paths=images, schema=VISUAL_REVIEW_SCHEMA)
                if isinstance(latency, (int, float)):
                    latency_total += max(0.0, float(latency))
                parsed = result.get("parsed") if isinstance(result, Mapping) else result
                if not isinstance(parsed, Mapping):
                    raise ValueError("visual response must be an object")
                raw_states = parsed.get("state_assessments")
                if not isinstance(raw_states, list):
                    raise ValueError("visual response omitted state_assessments")
                seen: set[str] = set()
                unknown = duplicate = 0
                for raw in raw_states:
                    if not isinstance(raw, Mapping):
                        reasons.append("visual response included a non-object state row")
                        continue
                    screenshot_id = str(raw.get("screenshot_id") or "")
                    if screenshot_id not in expected:
                        unknown += 1
                        continue
                    if screenshot_id in seen:
                        duplicate += 1
                        continue
                    try:
                        Draft202012Validator(state_item_schema).validate(raw)
                    except Exception as exc:
                        reasons.append(f"{screenshot_id}: invalid assessment: {exc}")
                        continue
                    seen.add(screenshot_id)
                    accepted[screenshot_id] = dict(raw)
                if unknown or duplicate:
                    reasons.append(f"ignored {unknown} unknown and {duplicate} duplicate screenshot rows")
                raw_problems = parsed.get("problems", ())
                if isinstance(raw_problems, list):
                    for raw_problem in raw_problems:
                        try:
                            Draft202012Validator(problem_item_schema).validate(raw_problem)
                            problem_candidates.append(dict(raw_problem))
                        except Exception:
                            continue
                if parsed.get("overall_summary"):
                    batch_summaries.append(str(parsed["overall_summary"]))
                missing_ids = set(ids) - set(accepted)
                if missing_ids:
                    reasons.append("missing or invalid screenshot rows: " + ", ".join(sorted(missing_ids)))
            except Exception as exc:
                message = f"{type(exc).__name__}: {exc}"
                if len(batch) > 1 and ("input_too_large" in message.casefold() or
                        "too large" in message.casefold()):
                    midpoint = len(batch) // 2
                    batches[0:0] = [batch[:midpoint], batch[midpoint:]]
                    split = True
                    break
                reasons.append(message)
        if split:
            continue
        for screenshot_id, row in expected.items():
            if screenshot_id in accepted:
                state_rows.append(accepted[screenshot_id])
                accepted_screenshot_ids.add(screenshot_id)
            else:
                state_rows.append({"screenshot_id": screenshot_id, "state": "unknown",
                    "visible_progress": False, "action_correlated_change": False,
                    "summary": "Screenshot remained unassessed after retry."})
                errors.append(f"screenshot {screenshot_id}: " + "; ".join(reasons or [
                    "missing assessment after retry"]))
        summaries.extend(batch_summaries)
    state_rows.sort(key=lambda row: (float(by_id.get(str(row.get("screenshot_id")), {}).get(
        "elapsed_s", 0)), str(row.get("screenshot_id"))))
    problems = _consolidate_visual_problems(problem_candidates, state_rows, evidence,
        accepted_screenshot_ids=accepted_screenshot_ids)
    return {"state_assessments": state_rows, "problems": problems,
        "overall_summary": " ".join(value for value in summaries if value)}, errors, latency_total


def _assess_ocr_messages(client: Any, evidence: Mapping[str, Any], *, image_cache: Path
        ) -> tuple[list[dict[str, Any]], list[str], float]:
    messages = consolidate_ocr_evidence(evidence.get("recognized_gameplay_text", ()))
    screenshots = {str(row.get("screenshot_id")): row for row in
        evidence.get("review_screenshots", ()) if isinstance(row, Mapping)}
    ordered_screenshots = sorted((row for row in screenshots.values()
        if _finite_number(row.get("elapsed_s")) is not None),
        key=lambda row: float(row["elapsed_s"]))
    executions = list(evidence.get("eligible_executions", ()))
    records = [{"observation_id": row.get("first_observation_id"),
        "region_id": row.get("region_id"),
        "message": row["message"], "kind_hint": row["kind"],
        "timestamp_s": row.get("first_timestamp_s"), "bbox": row.get("bbox"),
        "last_observation_id": row.get("last_observation_id"),
        "last_timestamp_s": row.get("last_timestamp_s"),
        "occurrence_count": row.get("occurrence_count"),
        "representative_observation_ids": list(dict.fromkeys(value for value in (
            row.get("first_observation_id"), row.get("last_observation_id")) if value))}
        for row in messages]
    for record in records:
        observation_id = str(record.get("observation_id") or "")
        timestamp = _finite_number(record.get("timestamp_s"))
        previous_times = [float(screen["elapsed_s"]) for screen in ordered_screenshots
            if timestamp is not None and float(screen["elapsed_s"]) < timestamp]
        previous_time = max(previous_times) if previous_times else None
        relevant = []
        for execution in executions:
            if not isinstance(execution, Mapping):
                continue
            start = _finite_number(execution.get("start_s"))
            end = _finite_number(execution.get("completion_s"))
            source_ids = {str(value) for value in execution.get(
                "supporting_observation_ids", ())}
            source_match = (observation_id in source_ids and timestamp is not None and
                end is not None and end <= timestamp and (start is None or start <= timestamp))
            interval_match = (timestamp is not None and end is not None and end <= timestamp and
                (start is None or start <= timestamp) and
                (previous_time is None or end > previous_time))
            if not (source_match or interval_match):
                continue
            relevant.append({key: execution.get(key) for key in (
                "execution_id", "script_id", "start_s", "completion_s",
                "physical_execution_status", "requested_inputs",
                "physically_executed_inputs", "actual_duration_ms",
                "action_parameters", "physical_execution_record")
                if execution.get(key) is not None})
        record["relevant_execution_evidence"] = relevant
    results, errors = [], []
    latency_total = 0.0
    cursor, batch_size = 0, 20
    while cursor < len(records):
        batch = records[cursor:cursor + batch_size]
        expected = {_ocr_assessment_identity(row): row for row in batch}
        accepted: dict[tuple[str, str, str], dict[str, Any]] = {}
        association_pending: set[tuple[str, str, str]] = set()
        association_failures: dict[tuple[str, str, str], list[str]] = {}
        failure_reasons: list[str] = []
        split_batch = False
        pending = list(batch)
        for attempt in range(2):
            if not pending:
                break
            # Persistent OCR records keep their complete observation ID history,
            # while a few representative frames are enough for classification.
            representative_ids = list(dict.fromkeys(str(value) for row in pending
                for value in row.get("representative_observation_ids", ())
                if str(value) in screenshots))
            paths = list(dict.fromkeys(str(screenshots[value]["image_path"])
                for value in representative_ids if value in screenshots and
                screenshots[value].get("image_path")))
            prompt = ("Classify each OCR message with message_kind as gameplay_failure, "
                "gameplay_instruction, interface_label, credits, or other, and classification as "
                "explicit_failure only for a direct gameplay failure message, not_failure for other "
                "text, or uncertain when unclear. Preserve its supplied first observation ID and "
                "exact OCR message and exact supplied region_id; do not infer failure from a button label. Associate only execution IDs listed in that record's relevant_execution_evidence. Each candidate includes timestamps and executed action details. Never cite an action that occurred after the message. Return an empty list when no supplied execution is relevant. Evidence: " +
                json.dumps(pending, ensure_ascii=False, separators=(",", ":")))
            paths = _images_that_fit_request(prompt, paths, FAILURE_ASSESSMENT_SCHEMA, image_cache)
            try:
                response, latency = _run_checked_structured(client, prompt=prompt,
                    image_paths=paths, schema=FAILURE_ASSESSMENT_SCHEMA)
                if isinstance(latency, (int, float)):
                    latency_total += max(0.0, float(latency))
                parsed = response.get("parsed") if isinstance(response, Mapping) else response
                Draft202012Validator(FAILURE_ASSESSMENT_SCHEMA).validate(parsed)
                seen: set[tuple[str, str, str]] = set()
                unknown_count = duplicate_count = 0
                for raw in parsed["failure_assessments"]:
                    identity = _ocr_assessment_identity(raw)
                    if not identity[2]:
                        matches = [key for key in expected if key[:2] == identity[:2]]
                        if len(matches) == 1:
                            identity = matches[0]
                    if identity not in expected:
                        unknown_count += 1
                    elif identity in seen:
                        duplicate_count += 1
                    else:
                        seen.add(identity)
                        source = expected[identity]
                        allowed = {str(item.get("execution_id"))
                            for item in source.get("relevant_execution_evidence", ())}
                        execution_times = {str(item.get("execution_id")): _finite_number(
                            item.get("start_s")) for item in source.get(
                                "relevant_execution_evidence", ())}
                        returned = list(dict.fromkeys(str(value) for value in
                            raw.get("relevant_execution_ids", ())))
                        message_time = _finite_number(source.get("timestamp_s"))
                        invalid_refs = [value for value in returned if value not in allowed or
                            (message_time is not None and execution_times.get(value) is not None
                                and execution_times[value] > message_time)]
                        valid_refs = [value for value in returned if value in allowed and
                            value not in invalid_refs]
                        previous = accepted.get(identity)
                        item = dict(raw) if previous is None else dict(previous)
                        item["relevant_execution_ids"] = valid_refs
                        item["assessment_source"] = "gpt"
                        if invalid_refs:
                            association_pending.add(identity)
                            reason = "invalid or temporally unsupported execution references: " + \
                                ", ".join(invalid_refs)
                            association_failures.setdefault(identity, []).append(reason)
                            item["association_status"] = "unverified"
                        else:
                            association_pending.discard(identity)
                            item["association_status"] = "verified" if valid_refs else "none"
                            item.pop("association_failure_reason", None)
                        accepted[identity] = item
                if unknown_count or duplicate_count:
                    failure_reasons.append(f"ignored {unknown_count} unknown and "
                        f"{duplicate_count} duplicate OCR classifications")
                pending = [row for row in batch if (
                    _ocr_assessment_identity(row) not in accepted or
                    _ocr_assessment_identity(row) in association_pending)]
                if pending:
                    failure_reasons.append("model omitted OCR identities or left execution associations unresolved: " +
                        ", ".join(f"{key[0]}:{key[1]}" for key in
                            map(_ocr_assessment_identity, pending)))
            except Exception as exc:
                failure = f"{type(exc).__name__}: {exc}"
                if "input_too_large" in failure.casefold() and len(batch) > 1:
                    batch_size = max(1, min(batch_size // 2, len(batch) // 2))
                    split_batch = True
                    break
                failure_reasons.append(failure)
        if split_batch:
            continue
        for reason in failure_reasons:
            if reason.startswith("ignored "):
                errors.append(f"OCR batch at {cursor}: {reason}")
        for row in batch:
            identity = _ocr_assessment_identity(row)
            if identity in accepted:
                result = accepted[identity]
                if identity in association_pending:
                    reason = "; ".join(dict.fromkeys(association_failures.get(identity, ()))) or \
                        "execution association remained unresolved after retry"
                    result["association_status"] = "unverified"
                    result["association_failure_reason"] = reason
                    errors.append(f"OCR record {identity[0]}:{identity[1]}:{identity[2]}: {reason}")
                results.append(result)
            else:
                reason = "; ".join(failure_reasons) or "assessment missing after retry"
                results.append({"observation_id": row.get("observation_id"),
                    "region_id": row.get("region_id"),
                    "message": row["message"], "classification": "uncertain",
                    "message_kind": "other", "relevant_execution_ids": [],
                    "explanation": "OCR classification remained unavailable after retry.",
                    "assessment_source": "fallback", "assessment_failure_reason": reason})
                errors.append(f"OCR record {identity[0]}:{identity[1]}:{identity[2]}: {reason[:240]}")
        cursor += len(batch)
    return results, errors, latency_total


def _ocr_assessment_identity(row: Mapping[str, Any]) -> tuple[str, str, str]:
    observation_id = str(row.get("observation_id") or row.get("first_observation_id") or "")
    normalized = re.sub(r"[^a-z0-9]+", " ", str(row.get("message") or row.get(
        "normalized_text") or "").casefold()).strip()
    region_id = str(row.get("region_id") or "")
    if not region_id and isinstance(row.get("bbox"), (list, tuple)):
        region_id = hashlib.sha256(json.dumps(row["bbox"], separators=(",", ":")).encode(
            "utf-8")).hexdigest()[:20]
    return observation_id, normalized, region_id


def _assess_strategic_batches(client: Any, evidence: Mapping[str, Any], *, image_cache: Path
        ) -> tuple[list[dict[str, Any]], list[str], float]:
    screenshots = {str(row.get("screenshot_id")): row for row in
        evidence.get("all_screenshots", ()) if isinstance(row, Mapping)}
    executions = {str(row.get("execution_id")): row for row in
        evidence.get("eligible_executions", ()) if isinstance(row, Mapping)}
    records = []
    execution_observations: dict[tuple[str, str, str], set[str]] = {}
    for raw in evidence.get("strategic_request_evidence", ()):
        if not isinstance(raw, Mapping):
            continue
        record = dict(raw)
        execution = executions.get(str(record.get("execution_id") or ""), {})
        start_s = _finite_number(execution.get("start_s"))
        end_s = _finite_number(execution.get("completion_s"))
        source_ids = [str(value) for value in record.get("source_observation_ids", ())
            if str(value) in screenshots]
        execution_ids = list(dict.fromkeys([*(str(value) for value in
            record.get("execution_observation_ids", ()) if str(value) in screenshots),
            *(str(value) for value in (
            execution.get("before_observation_id"), execution.get("execution_observation_id"),
            execution.get("after_observation_id"), *execution.get(
                "supporting_observation_ids", ())) if value and str(value) in screenshots)]))
        temporal_ids = []
        if start_s is not None or end_s is not None:
            ordered = sorted((row for row in screenshots.values()
                if _finite_number(row.get("elapsed_s")) is not None),
                key=lambda row: float(row["elapsed_s"]))
            before = next((row for row in reversed(ordered)
                if start_s is not None and float(row["elapsed_s"]) <= start_s), None)
            after = next((row for row in ordered
                if end_s is not None and float(row["elapsed_s"]) >= end_s), None)
            temporal_ids.extend(str(row["screenshot_id"]) for row in (before, after) if row)
        execution_ids = list(dict.fromkeys([*execution_ids, *temporal_ids]))
        identity = _strategic_assessment_identity(record)
        execution_observations[identity] = set(execution_ids)
        record["source_observations"] = [{"observation_id": value,
            "timestamp_s": screenshots[value].get("elapsed_s")} for value in source_ids]
        record["execution_time_observations"] = [{"observation_id": value,
            "timestamp_s": screenshots[value].get("elapsed_s")} for value in execution_ids]
        record["executed_action_evidence"] = {key: execution.get(key) for key in (
            "requested_inputs", "physically_executed_inputs", "physical_execution_status",
            "actual_duration_ms", "start_s", "completion_s", "action_parameters",
            "physical_execution_record") if execution.get(key) is not None}
        record["execution_observation_ids"] = execution_ids
        record["source_observation_ids"] = source_ids
        records.append(record)
    output_by_identity: dict[tuple[str, str, str], dict[str, Any]] = {}
    errors = []
    latency_total = 0.0
    pending_batches = [records[index:index + 8] for index in range(0, len(records), 8)]
    while pending_batches:
        batch = pending_batches.pop(0)
        expected = {_strategic_assessment_identity(row): row for row in batch}
        accepted: dict[tuple[str, str, str], dict[str, Any]] = {}
        failure_reasons: list[str] = []
        split_rows: list[dict[str, Any]] | None = None
        for _attempt in range(2):
            missing_rows = [row for row in batch
                if _strategic_assessment_identity(row) not in accepted]
            if not missing_rows:
                break
            ids = list(dict.fromkeys(str(value) for row in missing_rows for value in (
                *row.get("source_observation_ids", ()), *row.get("execution_observation_ids", ()))
                if str(value) in screenshots))
            retry_prompt = ("Assess only these unresolved strategic recommendations. Use their "
                "source and execution-time screenshots, timestamps and executed-action evidence. "
                "Return uncertain when the execution-state evidence is insufficient. Records: " +
                json.dumps(missing_rows, ensure_ascii=False, separators=(",", ":")))
            retry_paths = list(dict.fromkeys(_bounded_image(
                screenshots[value]["image_path"], image_cache) for value in ids
                if screenshots[value].get("image_path")))
            retry_paths = _images_that_fit_request(retry_prompt, retry_paths,
                STRATEGIC_ASSESSMENT_SCHEMA, image_cache)
            try:
                response, latency = _run_checked_structured(client, prompt=retry_prompt,
                    image_paths=retry_paths, schema=STRATEGIC_ASSESSMENT_SCHEMA)
                if isinstance(latency, (int, float)):
                    latency_total += max(0.0, float(latency))
                parsed = response.get("parsed") if isinstance(response, Mapping) else response
                Draft202012Validator(STRATEGIC_ASSESSMENT_SCHEMA).validate(parsed)
                seen: set[tuple[str, str, str]] = set()
                unknown_count = duplicate_count = 0
                for raw in parsed["strategic_assessments"]:
                    identity = _strategic_assessment_identity(raw)
                    if identity not in expected:
                        unknown_count += 1
                    elif identity in seen:
                        duplicate_count += 1
                    else:
                        source = expected[identity]
                        allowed_refs = set(source.get("source_observation_ids", ())) | \
                            execution_observations.get(identity, set())
                        cited = [str(value) for value in raw.get(
                            "supporting_observation_ids", ())]
                        if any(value not in allowed_refs for value in cited):
                            failure_reasons.append(f"{identity}: unsupported observation reference")
                            continue
                        execution_refs = execution_observations.get(identity, set())
                        applicability = str(raw.get("spatial_applicability") or "uncertain")
                        if (applicability in {"applicable", "stale", "not_spatial"} and
                                (not execution_refs or not execution_refs.intersection(cited))):
                            raw = {**dict(raw), "spatial_applicability": "uncertain",
                                "explanation": str(raw.get("explanation") or "") +
                                    " Execution-time screenshots did not establish applicability."}
                        seen.add(identity)
                        accepted[identity] = {**dict(raw), "assessment_source": "gpt"}
                if unknown_count or duplicate_count:
                    failure_reasons.append(f"ignored {unknown_count} unknown and "
                        f"{duplicate_count} duplicate strategic assessments")
                missing = set(expected) - set(accepted)
                if missing:
                    failure_reasons.append("model omitted strategic identities: " + ", ".join(
                        "/".join(identity) for identity in sorted(missing)))
            except Exception as exc:
                failure = f"{type(exc).__name__}: {exc}"
                if "input_too_large" in failure.casefold() and len(batch) > 1:
                    split_rows = [row for row in batch
                        if _strategic_assessment_identity(row) not in accepted]
                    failure_reasons.append(failure)
                    break
                failure_reasons.append(failure)
        if split_rows and len(split_rows) > 1:
            midpoint = len(split_rows) // 2
            pending_batches[0:0] = [split_rows[:midpoint], split_rows[midpoint:]]
            for identity, assessment in accepted.items():
                output_by_identity[identity] = assessment
            continue
        if split_rows is not None and not split_rows:
            # The oversized request contained no unresolved records; accepted rows
            # remain valid and do not need another model call.
            output_by_identity.update(accepted)
            continue
        for reason in failure_reasons:
            if reason.startswith("ignored "):
                batch_label = "/".join(next(iter(expected))) if expected else "empty"
                errors.append(f"strategic batch {batch_label}: {reason}")
        for identity, source in expected.items():
            if identity in accepted:
                output_by_identity[identity] = accepted[identity]
            else:
                reason = "; ".join(failure_reasons) or "assessment missing after retry"
                output_by_identity[identity] = {"request_id": identity[0], "script_id": identity[1],
                    "execution_id": identity[2], "spatial_applicability": "uncertain",
                    "explanation": "Strategic recommendation remained unassessed after retry.",
                    "supporting_observation_ids": [], "assessment_source": "fallback",
                    "assessment_failure_reason": reason}
                errors.append(f"strategic record {'/'.join(identity)}: {reason[:240]}")
    ordered_output = [output_by_identity[_strategic_assessment_identity(record)]
        for record in records if _strategic_assessment_identity(record) in output_by_identity]
    return ordered_output, errors, latency_total


def _strategic_assessment_identity(row: Mapping[str, Any]) -> tuple[str, str, str]:
    return tuple(str(row.get(key) or "") for key in ("request_id", "script_id", "execution_id"))


def _assess_strategic_memory_batches(client: Any, memory: Iterable[Mapping[str, Any]]
        ) -> tuple[dict[str, str], list[str], float]:
    fields = ("useful_discoveries", "redundant_or_stale_information",
        "incorrect_observations", "useful_knowledge_retained", "recommended_improvements")
    merged = {field: "" for field in fields}
    records = list(memory)
    errors, latencies = [], []
    batch_size, cursor = 8, 0
    schema = POSTMORTEM_SCHEMA["properties"]["strategic_memory_analysis"]
    while cursor < len(records):
        batch = records[cursor:cursor + batch_size]
        prompt = ("Review the strategic LLM findings as cumulative game memory. Compare each "
            "response with its exact previous findings and later recommendations. Distinguish "
            "supported observations from assumptions; use response IDs in examples. Evidence: " +
            json.dumps(batch, ensure_ascii=False, separators=(",", ":")))
        try:
            result, latency = _run_checked_structured(client, prompt=prompt,
                image_paths=[], schema=schema)
            parsed = result.get("parsed") if isinstance(result, Mapping) else result
            Draft202012Validator(schema).validate(parsed)
            for field in fields:
                value = str(parsed.get(field) or "").strip()
                if value:
                    merged[field] = (merged[field] + " " + value).strip()
            if isinstance(latency, (int, float)):
                latencies.append(max(0.0, float(latency)))
            cursor += len(batch)
        except Exception as exc:
            message = f"{type(exc).__name__}: {exc}"
            if "input_too_large" in message.casefold() and batch_size > 1:
                batch_size = max(1, min(batch_size // 2, len(batch) // 2))
                continue
            errors.append(f"memory batch at {cursor}: {message[:240]}")
            cursor += len(batch)
    return merged, errors, sum(latencies)


def _render_episode(report: Mapping[str, Any]) -> str:
    llm = report["trace_metrics"]["strategic_llm"]
    visual = report.get("visual_analysis") or {}
    lines = [f"## {report['game_id']} — {report.get('run_id', '')}", "",
        f"Duration: {report['duration_s']:.2f}s; representative visual assessment: "
        f"`{report.get('assessment_status', 'pending')}`.", "",
        "### Post-mortem analysis checklist", ""]
    score_semantics = report.get("score_semantics") or {}
    if score_semantics:
        final_score = score_semantics.get("final_evaluator_raw_score")
        observed_peak = score_semantics.get("highest_observed_evaluator_raw_score")
        lines += ["### Score terminology", "",
            f"Final evaluator raw score for this run: {final_score if final_score is not None else 'N/A'}; "
            f"highest observed evaluator sample: {observed_peak if observed_peak is not None else 'N/A'}; "
            "benchmark best score: not separately supplied.", ""]
    stages = report.get("analysis_stage_status")
    if isinstance(stages, Mapping) and stages:
        lines.append("Analysis stages: " + "; ".join(
            f"{name}={value.get('status', 'unknown')}" for name, value in stages.items()
            if isinstance(value, Mapping)) + ".")
        lines.append("")
    indicator_metrics = report.get("objective_indicator_metrics")
    lines += ["### Resource indicator changes", ""]
    if isinstance(indicator_metrics, Mapping):
        names = indicator_metrics.get("indicator_names", [])
        count = int(indicator_metrics.get("change_count", 0))
        if count:
            lines.append(f"OCR logged {count} change(s) across "
                f"{', '.join(names) or 'unnamed indicators'}: "
                f"{indicator_metrics.get('positive_change_count', 0)} increased and "
                f"{indicator_metrics.get('negative_change_count', 0)} decreased; "
                f"maximum values changed in {indicator_metrics.get('maximum_changed_count', 0)} "
                f"reading(s); "
                f"{indicator_metrics.get('execution_correlated_change_count', 0)} change(s) "
                "overlap verified script executions. Progress attribution: "
                f"{(indicator_metrics.get('progress_attribution_counts') or {}).get('passive', 0)} passive, "
                f"{(indicator_metrics.get('progress_attribution_counts') or {}).get('action-associated', 0)} "
                f"action-associated, and "
                f"{(indicator_metrics.get('progress_attribution_counts') or {}).get('uncertain', 0)} uncertain. "
                "Positive and negative describe numeric "
                "direction only; resource-specific gameplay benefit is not inferred.")
        else:
            lines.append("No valid resource indicator changes were logged.")
    else:
        lines.append("Resource indicator change logging was unavailable in this trace.")
    lines.append("")
    failure_metrics = report.get("gameplay_failure_metrics")
    lines += ["### Gameplay failure messages", ""]
    if isinstance(failure_metrics, Mapping):
        lines.append(f"Trace-recorded failure-message OCR regions: "
            f"{failure_metrics.get('ocr_text_region_count', 0)}; "
            f"explicit failures identified by GPT Luna: {failure_metrics.get('detected_failure_message_count', failure_metrics.get('ocr_recognized_message_count', 0))}; "
            f"OCR messages awaiting assessment: {failure_metrics.get('awaiting_strategic_assessment_count', 0)}.")
        persistent_ocr = failure_metrics.get("persistent_ocr_messages", ())
        if persistent_ocr:
            lines.append("- **Persistent across consecutive OCR observations:** " + "; ".join(
                f"{row.get('text')} ({row.get('persistent_observation_count')} observations)"
                for row in persistent_ocr) + ".")
        new_messages = failure_metrics.get("new_failure_messages", ())
        if new_messages:
            lines.append("- **Newly occurring explicit failures:** " + "; ".join(
                f"{row.get('message')} at {row.get('observation_id')}" for row in new_messages) + ".")
        for label, counts in (("By message", failure_metrics.get(
                "failure_counts_by_message", {})), ("By script", failure_metrics.get(
                "failure_counts_by_script", {}))):
            if counts:
                rendered = "; ".join(f"{name}: {count}" for name, count in counts.items())
                lines.append(f"- **{label}:** {rendered}.")
            else:
                lines.append(f"- **{label}:** none recorded.")
        repeats = failure_metrics.get("repeated_execution_associations", [])
        if repeats:
            lines.append(f"- **Repeated executions on the same message:** " + "; ".join(
                f"{row['message']} / {row['script_id']}: {row['execution_count']} distinct "
                "executions" for row in repeats) + ".")
        else:
            lines.append("- **Repeated executions on the same message:** none recorded.")
        ineffective_repeats = failure_metrics.get("repeated_ineffective_execution_associations", [])
        if ineffective_repeats:
            lines.append("- **Repeated ineffective executions linked to a message:** " + "; ".join(
                f"{row['message']} / {row['script_id']} at {row['target_coordinates']}: "
                f"{row['execution_count']}" for row in ineffective_repeats) + ".")
    else:
        lines.append("Gameplay failure-message assessment was unavailable in this trace.")
    lines.append("")
    issue_by_category: dict[str, list[Mapping[str, Any]]] = {}
    for issue in visual.get("problems", []):
        issue_by_category.setdefault(issue["category"], []).append(issue)
    categories = [
        ("start_screen", "Time stuck on start screen"),
        ("death_or_restart", "Time stuck on death or restart screen"),
        ("menus", "Time stuck in menus"),
        ("repeating_actions_no_visible_result", "Time repeating actions without visible results"),
        ("no_input_active_gameplay", "Time without input during active gameplay"),
    ]
    for key, label in categories:
        issues = issue_by_category.get(key, [])
        total = sum(float(item["duration_s"]) for item in issues)
        lines.append(f"- **{label}:** ~{total:.1f}s across {len(issues)} interval(s)." if issues
                     else f"- **{label}:** no interval identified." if visual else
                     f"- **{label}:** unavailable (visual review did not complete).")
    state_durations = visual.get("state_durations_approx_s", {})
    if state_durations:
        summary = ", ".join(f"{state} ~{seconds:.1f}s" for state, seconds in
                            sorted(state_durations.items()))
        lines.append(f"- **Approximate state time:** {summary}.")
    lines.append("")
    if visual:
        lines += ["### Detected problems", ""]
        if not visual.get("problems"):
            lines.append("No concrete gameplay problem was identified from the sampled screenshots.")
        for issue in visual.get("problems", []):
            evidence = visual.get("report_evidence", {})
            screenshot_map = evidence.get("screenshots", {})
            action_map = evidence.get("actions", {})
            screenshots = []
            for screenshot_id in issue.get("screenshot_ids", [])[:3]:
                ref = screenshot_map.get(screenshot_id)
                if ref:
                    screenshots.append(f"[{ref['elapsed_s']:.1f}s]({ref['path']})")
            action_counts: dict[str, int] = {}
            for execution_id in issue.get("execution_ids", []):
                ref = action_map.get(execution_id)
                if ref:
                    action_counts[ref["label"]] = action_counts.get(ref["label"], 0) + 1
            action_summary = ", ".join(
                f"{label} ×{count}" if count > 1 else label
                for label, count in action_counts.items()) or "none recorded"
            lines += [f"- **{issue['category']} {issue['start_s']:.1f}–{issue['end_s']:.1f}s "
                f"({issue['duration_s']:.1f}s):** {issue['description']}",
                f"  - Screenshots: {', '.join(screenshots) or 'none'}; actions: {action_summary}.",
                f"  - Cause ({issue['cause_confidence']}): {issue['confirmed_cause'] or 'not established'}."]
        lines += ["", "### Visual summary", "", visual.get("overall_summary", "Unavailable."), ""]
        rejected = visual.get("rejected_visual_problems", [])
        if rejected:
            lines += ["### Visual claims excluded by evidence checks", "",
                "These model claims were omitted because their source references or timestamps did not match the supplied trace:", ""]
            lines.extend(f"- {row['category']}: {row['reason']}" for row in rejected)
            lines.append("")
    else:
        lines += ["", "### Visual summary", "",
            "See the representative per-game assessment above; this report does not request "
            "separate per-screenshot LLM reviews.", ""]
    memory_words = llm.get("average_findings_words")
    memory_word_label = "unavailable" if memory_words is None else f"{memory_words:.1f} words"
    lines += ["### Strategic LLM Memory", "",
        f"- Average findings length: {memory_word_label} across "
        f"{llm.get('findings_count', 0)} response(s)."]
    memory = (visual.get("strategic_memory_analysis") if isinstance(visual, Mapping) else None) or {}
    if memory:
        for key, label in (("useful_discoveries", "Useful discoveries"),
                ("redundant_or_stale_information", "Redundant or stale information"),
                ("incorrect_observations", "Incorrect observations"),
                ("useful_knowledge_retained", "Useful knowledge retained across calls"),
                ("recommended_improvements", "Recommended improvements")):
            lines.append(f"- **{label}:** {memory.get(key, 'Unavailable.')}")
    else:
        lines.append("- Memory quality and retained knowledge are assessed once in the "
            "representative per-game assessment above.")
    lines.append("")
    return "\n".join(lines)


def _run_isolated_codex_stage(stage, *, model: str, effort: str, timeout_s: float):
    """Run one postmortem stage in an isolated app-server process/session."""
    from agents.codex_app_server import CodexAppServerBackend
    backend = CodexAppServerBackend(model=model, effort=effort, timeout_s=timeout_s)
    try:
        backend.start_episode(system_prompt=_SYSTEM_PROMPT)
        return stage(backend)
    finally:
        backend.close()


def calculate_start_restart_metrics(events: list[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize verified lifecycle recovery durations emitted by GCA Starter."""
    durations: dict[str, list[float]] = {"start": [], "restart": []}
    opportunities: dict[str, dict[str, Any]] = {}
    legacy_pending: dict[str, str | None] = {"start": None, "restart": None}
    legacy_counter = 0
    for event in events:
        if str(event.get("event_type") or "") != "gcastarter.start_restart":
            continue
        payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
        kind = str(payload.get("original_kind") or payload.get("kind") or "")
        if payload.get("phase") == "recovery_started":
            if kind not in durations:
                continue
            if payload.get("owns_input") is False:
                continue
            recovery_id = payload.get("recovery_id")
            if recovery_id is None:
                # Older traces lack a stable opportunity ID. Keep repeated
                # start markers for the same unresolved lifecycle state in one
                # opportunity until a terminal event closes it.
                if legacy_pending[kind] is not None:
                    continue
                legacy_counter += 1
                recovery_id = f"legacy-{legacy_counter}"
                legacy_pending[kind] = str(recovery_id)
            recovery_id = str(recovery_id)
            if recovery_id not in opportunities:
                monotonic = _finite_number(event.get("timestamp_monotonic"))
                opportunities[recovery_id] = {"kind": kind, "status": "started",
                    "started_monotonic": monotonic,
                    "started_elapsed_s": _time(event)}
        elif payload.get("phase") == "recovery_succeeded":
            recovery_id = payload.get("recovery_id")
            if recovery_id is None:
                recovery_id = legacy_pending[kind]
            opportunity = opportunities.get(str(recovery_id)) if recovery_id is not None else None
            ended_monotonic = _finite_number(event.get("timestamp_monotonic"))
            ended_elapsed = _time(event)
            if opportunity is not None and opportunity["status"] == "started":
                started_monotonic = opportunity.get("started_monotonic")
                started_elapsed = opportunity.get("started_elapsed_s")
                if started_monotonic is not None and ended_monotonic is not None:
                    value = ended_monotonic - started_monotonic
                elif started_elapsed is not None and ended_elapsed is not None:
                    value = ended_elapsed - started_elapsed
                else:
                    value = None
            else:
                value = None
            if (opportunity is not None and opportunity["status"] == "started" and
                    opportunity["kind"] in durations and isinstance(value, (int, float)) and
                    math.isfinite(float(value)) and value >= 0):
                opportunity["status"] = "confirmed"
                opportunity["duration_s"] = float(value)
                opportunity["ended_monotonic"] = ended_monotonic
                opportunity["ended_elapsed_s"] = ended_elapsed
                durations[opportunity["kind"]].append(float(value))
                if str(recovery_id).startswith("legacy-"):
                    legacy_pending[kind] = None
        elif payload.get("phase") == "recovery_unconfirmed":
            recovery_id = payload.get("recovery_id")
            if recovery_id is None:
                recovery_id = legacy_pending[kind]
            opportunity = opportunities.get(str(recovery_id)) if recovery_id is not None else None
            if opportunity is not None and opportunity["status"] == "started":
                opportunity["status"] = "unconfirmed"
                if str(recovery_id).startswith("legacy-"):
                    legacy_pending[kind] = None
    started = {kind: [opportunity for opportunity in opportunities.values()
        if opportunity["kind"] == kind] for kind in durations}
    all_durations = durations["start"] + durations["restart"]
    confirmed_count = sum(1 for opportunity in opportunities.values()
        if opportunity["status"] == "confirmed")
    return {"start_count": len(durations["start"]),
        "restart_count": len(durations["restart"]),
        "start_average_s": (statistics.mean(durations["start"]) if durations["start"] else None),
        "restart_average_s": (statistics.mean(durations["restart"]) if durations["restart"] else None),
        "average_s": statistics.mean(all_durations) if all_durations else None,
        "start_durations_s": list(durations["start"]),
        "restart_durations_s": list(durations["restart"]),
        "durations_s": list(all_durations),
        "started_count": sum(len(values) for values in started.values()),
        "confirmed_count": confirmed_count,
        "unconfirmed_count": sum(len(values) for values in started.values()) - confirmed_count,
        "opportunities": [{"recovery_id": key, **value}
            for key, value in sorted(opportunities.items())]}


def episode_gameplay_duration(events: Iterable[Mapping[str, Any]]) -> float:
    """Return evaluated gameplay time without including runtime teardown.

    Evaluator samples mark the configured gameplay clock; observations are a
    useful fallback for traces without score events. Cleanup and late runtime
    bookkeeping can occur after the evaluation window and are not gameplay.
    """
    rows = list(events)
    for event_type in ("evaluator.score", "observation.available"):
        times = [_time(event) for event in rows
            if event.get("event_type") == event_type]
        valid = [value for value in times if value is not None]
        if valid:
            return max(valid)
    return max((_time(event) or 0.0 for event in rows), default=0.0)


def calculate_objective_indicator_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize logged OCR resource changes without assigning gameplay value."""
    changes = [_payload(event) for event in events
        if event.get("event_type") == "gcastarter.objective_indicator_change"]
    names = sorted({str(row.get("indicator_name")) for row in changes
        if row.get("indicator_name")})
    attribution_counts = {name: sum(row.get("progress_attribution") == name for row in changes)
        for name in ("passive", "action-associated", "uncertain")}
    return {"change_count": len(changes), "indicator_names": names,
        "positive_change_count": sum(1 for row in changes
            if row.get("direction") == "positive"),
        "negative_change_count": sum(1 for row in changes
            if row.get("direction") == "negative"),
        "maximum_changed_count": sum(1 for row in changes
            if row.get("maximum_delta") is not None and row.get("maximum_delta") != 0),
        "execution_correlated_change_count": sum(1 for row in changes
            if row.get("executions")),
        "progress_attribution_counts": attribution_counts}


def calculate_current_state_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    states = [_payload(event) for event in events
        if event.get("event_type") == "gcastarter.current_game_state"]
    latest = states[-1] if states else {}
    indicators = [item for state in states for item in state.get("health_resources", ())
        if isinstance(item, Mapping)]
    failures = [item for state in states for item in state.get(
        "observed_failure_messages", ()) if isinstance(item, Mapping)]
    return {"record_count": len(states),
        "score_value_count": sum(isinstance(state.get("score"), Mapping) and
            state["score"].get("value") is not None for state in states),
        "indicator_value_count": sum(item.get("value") is not None for item in indicators),
        "failure_message_count": len(failures),
        "failure_messages_with_target_coordinates": sum(bool(item.get("target_coordinates"))
            for item in failures),
        "latest_state": latest}


def calculate_strategic_performance_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize correlated debug performance measurements and delayed requests."""
    events = list(events)
    by_metric: dict[str, list[float]] = {}
    by_observation: dict[str, dict[str, float]] = {}
    by_request: dict[str, dict[str, float]] = {}
    request_observations: dict[str, str] = {}
    request_starts: dict[str, tuple[float | None, float | None, str]] = {}
    for event in events:
        if event.get("event_type") not in {"model.request.created", "model.request", "vlm.request"}:
            continue
        if not _is_strategic_request(event):
            continue
        request_id = _request_id(event)
        source = _payload(event).get("source_observation_id") or \
            _correlations(event).get("observation_id")
        payload = _payload(event)
        clock = _finite_number(event.get("timestamp_monotonic"))
        if clock is None:
            clock = _finite_number(payload.get("request_started_monotonic"))
        game_time = _time(event)
        if request_id and (clock is not None or game_time is not None):
            request_starts.setdefault(request_id, (clock, game_time,
                str(payload.get("request_type") or "strategic_scripts")))
        if request_id and source:
            request_observations[request_id] = str(source)
    # P09 is measured between all actual strategic submissions. Recovery and
    # gameplay requests share the same scheduler, so grouping them by request
    # type invents long gaps that never occurred between HTTP submissions.
    has_complete_monotonic = bool(request_starts) and all(
        values[0] is not None for values in request_starts.values())
    has_complete_elapsed = bool(request_starts) and all(
        values[1] is not None for values in request_starts.values())
    clock_index = 0 if has_complete_monotonic else 1 if has_complete_elapsed else None
    if clock_index is not None:
        ordered_request_starts = sorted(request_starts.items(),
            key=lambda row: float(row[1][clock_index]))
        for prior, current in zip(ordered_request_starts, ordered_request_starts[1:]):
            left, right = prior[1], current[1]
            if (right[clock_index] is not None and left[clock_index] is not None and
                    right[clock_index] >= left[clock_index]):
                interval = float(right[clock_index] - left[clock_index])
                by_metric.setdefault("P09", []).append(interval)
                by_request.setdefault(current[0], {})["P09"] = interval
    for event in events:
        if event.get("event_type") != "gcastarter.performance":
            continue
        payload = _payload(event)
        metric = str(payload.get("metric_id") or "")
        value = payload.get("value")
        if metric == "P07":
            deadline = _finite_number(payload.get("intended_deadline_monotonic"))
            activation = _finite_number(payload.get("scheduler_activation_monotonic"))
            if deadline is None or activation is None or activation < deadline:
                continue
            value = activation - deadline
        elif metric == "P09":
            # Recomputed above from unique request-submission timestamps.
            continue
        if metric == "P07" and value is None:
            continue
        if not metric or not isinstance(value, (int, float)) or isinstance(value, bool):
            continue
        value = float(value)
        by_metric.setdefault(metric, []).append(value)
        process_metric = None
        if metric == "P12" and payload.get("process_role"):
            process_metric = "P12_" + re.sub(r"[^a-z0-9_]+", "_",
                str(payload["process_role"]).casefold())
            by_metric.setdefault(process_metric, []).append(value)
        processing_duration = payload.get("processing_duration_s")
        if metric == "P08" and isinstance(processing_duration, (int, float)):
            by_metric.setdefault("P08_processing_duration", []).append(
                float(processing_duration))
        correlations = _correlations(event)
        observation_id = correlations.get("observation_id")
        request_id = correlations.get("request_id")
        if observation_id:
            by_observation.setdefault(str(observation_id), {})[metric] = value
            if process_metric:
                by_observation[str(observation_id)][process_metric] = value
            if metric == "P08" and isinstance(processing_duration, (int, float)):
                by_observation[str(observation_id)]["P08_processing_duration"] = float(
                    processing_duration)
        if request_id:
            by_request.setdefault(str(request_id), {})[metric] = value
            if process_metric:
                by_request[str(request_id)][process_metric] = value
            if metric == "P08" and isinstance(processing_duration, (int, float)):
                by_request[str(request_id)]["P08_processing_duration"] = float(
                    processing_duration)
    summaries = {}
    for metric, values in sorted(by_metric.items()):
        ordered = sorted(values)
        summaries[metric] = {"count": len(values),
            "median": statistics.median(ordered),
            "p95": ordered[max(0, math.ceil(.95 * len(ordered)) - 1)],
            "maximum": max(ordered), "samples": ordered}
    delayed = []
    for request_id, measurements in by_request.items():
        actual_interval = measurements.get("P09")
        expected_interval = next((float(_payload(event).get("expected_interval_s"))
            for event in events if event.get("event_type") == "gcastarter.performance" and
            _request_id(event) == request_id and isinstance(_payload(event).get(
                "expected_interval_s"), (int, float))), None)
        if actual_interval is None or expected_interval is None or actual_interval <= expected_interval:
            continue
        source_observation = request_observations.get(request_id)
        correlated = dict(measurements)
        if source_observation:
            correlated.update(by_observation.get(source_observation, {}))
        delayed.append({"request_id": request_id,
            "actual_interval_s": actual_interval,
            "expected_interval_s": expected_interval,
            "source_observation_id": source_observation,
            "correlated_measurements": correlated})
    return {"measurements": summaries,
        "delayed_request_count": len(delayed),
        "delayed_requests": sorted(delayed, key=lambda row: row["actual_interval_s"],
            reverse=True)}


def calculate_gameplay_failure_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Separate OCR-recognized messages from strategic classification status."""
    event_rows = list(events)
    assessments = [_payload(event) for event in event_rows
        if event.get("event_type") == "gcastarter.gameplay_failure_assessment"]
    recognized_messages: list[dict[str, Any]] = []
    canonical_regions: set[tuple[str, str, str]] = set()
    for event in event_rows:
        if event.get("event_type") not in {"gcastarter.gameplay_text_observation",
                "gcastarter.ppocrv5"}:
            continue
        payload = _payload(event)
        source_id = str(payload.get("source_observation_id") or
            _correlations(event).get("observation_id") or "")
        for region in payload.get("regions", ()):
            if not isinstance(region, Mapping):
                continue
            text = " ".join(str(region.get("text") or "").split())
            if text:
                region_identity = json.dumps(region.get("bbox"), sort_keys=True,
                    separators=(",", ":"))
                identity = (source_id, text.casefold(), region_identity)
                if identity in canonical_regions:
                    continue
                canonical_regions.add(identity)
                recognized_messages.append({"text": text,
                    "observation_id": source_id or None,
                    "source_timestamp_s": payload.get("source_timestamp_s"),
                    "confidence": region.get("confidence")})
    by_message: dict[str, int] = {}
    by_script: dict[str, int] = {}
    executions_by_message_script: dict[tuple[str, str], set[str]] = {}
    for row in assessments:
        message = str(row.get("identified_failure_message") or "Unspecified message")
        by_message[message] = by_message.get(message, 0) + 1
        executions = row.get("associated_executions", ())
        scripts = set()
        for execution in executions if isinstance(executions, (list, tuple)) else ():
            if not isinstance(execution, Mapping):
                continue
            script_id = str(execution.get("script_id") or "unassociated")
            execution_id = str(execution.get("execution_id") or "")
            scripts.add(script_id)
            if execution_id:
                executions_by_message_script.setdefault((message, script_id), set()).add(
                    execution_id)
        for script_id in scripts or {"unassociated"}:
            by_script[script_id] = by_script.get(script_id, 0) + 1
    repeats = [{"message": message, "script_id": script_id,
        "execution_count": len(execution_ids),
        "repeated_execution_count": max(0, len(execution_ids) - 1)}
        for (message, script_id), execution_ids in sorted(executions_by_message_script.items())
        if len(execution_ids) > 1]
    classified_keys = set()
    for assessment in assessments:
        text = " ".join(str(assessment.get("identified_failure_message") or "").split())
        source_id = str(assessment.get("source_observation_id") or "")
        if text:
            classified_keys.add((source_id, text.casefold()))
    awaiting_messages = [row for row in recognized_messages if not any(
        (not source_id or row.get("observation_id") == source_id) and
        (text in str(row["text"]).casefold() or str(row["text"]).casefold() in text)
        for source_id, text in classified_keys)]
    region_count = len(recognized_messages)
    explicit_assessments = [row for row in assessments
        if (str(row.get("classification") or "") == "explicit_failure" or
            bool(str(row.get("identified_failure_message") or "").strip()))]
    return {"ocr_text_region_count": region_count,
        "detected_failure_message_count": len(explicit_assessments),
        "ocr_recognized_message_count": len(recognized_messages),
        "strategically_classified_message_count": len(assessments),
        "awaiting_strategic_assessment_count": len(awaiting_messages),
        "ocr_recognized_messages": recognized_messages,
        "awaiting_strategic_assessment_messages": awaiting_messages,
        "failure_counts_by_message": dict(sorted(by_message.items())),
        "failure_counts_by_script": dict(sorted(by_script.items())),
        "repeated_execution_associations": repeats,
        "repeated_execution_association_count": sum(
            row["repeated_execution_count"] for row in repeats)}


def _repeated_ineffective_failure_patterns(events: Iterable[Mapping[str, Any]],
        assessed: Mapping[str, Mapping[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[tuple[str, str, str], set[str]] = {}
    for event in events:
        if event.get("event_type") != "gcastarter.gameplay_failure_assessment":
            continue
        payload = _payload(event)
        if payload.get("script_relevance") != "relevant":
            continue
        message = " ".join(str(payload.get("identified_failure_message") or "").split())
        if not message:
            continue
        coordinates_by_execution = {}
        invalid_coordinate_execution_ids = set()
        for target in payload.get("target_coordinates", ()):
            if not isinstance(target, Mapping):
                continue
            coords = target.get("coordinates")
            execution_id = str(target.get("execution_id") or "")
            if isinstance(coords, (list, tuple)) and len(coords) == 2:
                valid_coords = all(isinstance(value, (int, float)) and
                    not isinstance(value, bool) and math.isfinite(float(value))
                    for value in coords)
                if valid_coords:
                    coordinates_by_execution[execution_id] = tuple(
                        round(float(value), 4) for value in coords)
                else:
                    invalid_coordinate_execution_ids.add(execution_id)
        for execution in payload.get("associated_executions", ()):
            if not isinstance(execution, Mapping):
                continue
            execution_id = str(execution.get("execution_id") or "")
            script_id = str(execution.get("script_id") or "")
            assessment = assessed.get(execution_id)
            if (not execution_id or not script_id or not isinstance(assessment, Mapping) or
                    assessment.get("outcome") != "ineffective" or
                    assessment.get("script_id") != script_id):
                continue
            if execution_id in invalid_coordinate_execution_ids:
                continue
            coordinates = coordinates_by_execution.get(execution_id, ())
            coordinate_key = (f"{coordinates[0]:g},{coordinates[1]:g}"
                if len(coordinates) == 2 else "unknown")
            grouped.setdefault((script_id, coordinate_key, message), set()).add(execution_id)
    return [{"script_id": script_id, "target_coordinates": coordinate_key,
        "failure_message": message, "ineffective_execution_count": len(execution_ids),
        "execution_ids": sorted(execution_ids)}
        for (script_id, coordinate_key, message), execution_ids in sorted(grouped.items())
        if len(execution_ids) >= 2]


def calculate_gameplay_outcome_metrics(events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Summarize debug-only assessments once per high-level script invocation."""
    rows = list(events)
    eligible: dict[str, str] = {}
    for event in rows:
        if event.get("event_type") != "gcastarter.gameplay_execution_evidence":
            continue
        payload = _payload(event)
        execution_id = str(payload.get("execution_id") or "")
        script_id = str(payload.get("script_id") or "")
        record = payload.get("physical_execution_record")
        record = record if isinstance(record, Mapping) else {}
        if execution_id and script_id:
            eligible.setdefault(execution_id, script_id)
    assessed: dict[str, dict[str, str]] = {}
    for event in rows:
        if event.get("event_type") != "gcastarter.gameplay_outcome_assessment":
            continue
        payload = _payload(event)
        execution_id = str(payload.get("execution_id") or "")
        script_id = str(payload.get("script_id") or "")
        outcome = str(payload.get("outcome") or "")
        if (execution_id in eligible and eligible[execution_id] == script_id and
                outcome in {"effective", "ineffective", "neutral", "uncertain"}):
            snapshot = payload.get("evidence_snapshot")
            assessed.setdefault(execution_id, {"script_id": script_id, "outcome": outcome,
                "evidence_snapshot": snapshot if isinstance(snapshot, Mapping) else {}})
    classifications = ("effective", "ineffective", "neutral", "uncertain")
    counts = {name: sum(row["outcome"] == name for row in assessed.values())
        for name in classifications}
    assessed_count = len(assessed)
    denominator = len(eligible)
    percentages = {name: (100.0 * count / assessed_count if assessed_count else 0.0)
        for name, count in counts.items()}
    by_script: dict[str, dict[str, int]] = {}
    for row in assessed.values():
        script = by_script.setdefault(row["script_id"], {
            "effective": 0, "ineffective": 0, "neutral": 0, "uncertain": 0})
        script[row["outcome"]] += 1
    evidence_categories = {name: 0 for name in ("physical_execution", "pixel_change",
        "score_change", "health_change", "resource_change", "before_after_screenshots")}
    for row in assessed.values():
        evidence = row.get("evidence_snapshot") or {}
        physical = evidence.get("physical_execution_records", ())
        if any(isinstance(item, Mapping) and (
                isinstance(item.get("confirmed_physical_inputs"), Mapping) or
                item.get("status") == "completed") for item in physical):
            evidence_categories["physical_execution"] += 1
        if evidence.get("visual_pixel_changes"):
            evidence_categories["pixel_change"] += 1
        if evidence.get("score_changes"):
            evidence_categories["score_change"] += 1
        indicators = [item for item in evidence.get("indicator_changes", ())
            if isinstance(item, Mapping)]
        health_names = ("health", "hp", "life", "lives", "energy", "shield")
        if any(str(item.get("indicator_name") or "").casefold() in health_names or
                str(item.get("indicator_kind") or "").casefold() == "health"
                for item in indicators):
            evidence_categories["health_change"] += 1
        if any(str(item.get("indicator_kind") or "").casefold() == "resource" and
                str(item.get("indicator_name") or "").casefold() not in health_names
                for item in indicators):
            evidence_categories["resource_change"] += 1
        if evidence.get("screenshot_pairs"):
            evidence_categories["before_after_screenshots"] += 1
    evidence_coverage = {name: {"count": count,
        "percentage": (100.0 * count / assessed_count if assessed_count else 0.0)}
        for name, count in evidence_categories.items()}
    repeated_patterns = _repeated_ineffective_failure_patterns(rows, assessed)
    reference_status_counts = {"directly_reviewed": sum(
            _payload(event).get("evidence_reference_status") == "directly_reviewed"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_assessment"),
        "inferred_outcome": assessed_count,
        "inferred_without_visual_evidence": sum(
            _payload(event).get("evidence_reference_status") ==
                "inferred_without_visual_evidence"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_assessment"),
        "unreviewed": sum(_payload(event).get("evidence_status") == "unreviewed"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_evidence_status"),
        "invalid": sum(_payload(event).get("reference_status") == "invalid"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_reference_issue"),
        "ambiguous": sum(_payload(event).get("reference_status") == "ambiguous"
            for event in rows if event.get("event_type") ==
                "gcastarter.gameplay_outcome_reference_issue")}
    reference_status_counts["invalid"] = min(denominator,
        reference_status_counts["invalid"])
    reference_status_counts["ambiguous"] = min(denominator,
        reference_status_counts["ambiguous"])
    return {"eligible_execution_count": denominator,
        "assessed_execution_count": assessed_count,
        "assessed_percentage": (100.0 * assessed_count / denominator if denominator else 0.0),
        "outcome_counts": counts, "outcome_percentages": percentages,
        "evidence_coverage": evidence_coverage,
        "eligible_execution_ids": sorted(eligible),
        "assessed_outcomes": {execution_id: {"script_id": row["script_id"],
            "outcome": row["outcome"],
            "evidence_snapshot": row["evidence_snapshot"]}
            for execution_id, row in sorted(assessed.items())},
        "by_script": dict(sorted(by_script.items())),
        "repeated_ineffective_failure_patterns": repeated_patterns,
        "evidence_reference_status_counts": reference_status_counts,
        "runtime_score_reward_metrics": calculate_runtime_score_reward_metrics(rows)}


def _postmortem_outcome_metrics(eligible_executions: list[Mapping[str, Any]],
        assessments: list[Mapping[str, Any]],
        failure_assessments: Iterable[Mapping[str, Any]] = (),
        rejected_assessments: Iterable[Mapping[str, Any]] = ()) -> dict[str, Any]:
    """Use only validated post-game GPT assessments for V2 outcome metrics."""
    synthetic = []
    for execution in eligible_executions:
        synthetic.append({"event_type": "gcastarter.gameplay_execution_evidence",
            "payload": {"execution_id": execution.get("execution_id"),
                "script_id": execution.get("script_id"),
                "physical_execution_status": execution.get("physical_execution_status", "unverified"),
                "physical_execution_verified": execution.get("physical_execution_confirmed", False),
                "physical_execution_record": execution.get(
                    "physical_execution_record", {})}})
    by_id = {str(row.get("execution_id")): row for row in eligible_executions}
    for assessment in assessments:
        execution = by_id.get(str(assessment.get("execution_id")))
        if execution is None:
            continue
        synthetic.append({"event_type": "gcastarter.gameplay_outcome_assessment",
            "payload": {"execution_id": assessment.get("execution_id"),
                "script_id": assessment.get("script_id"),
                "outcome": assessment.get("outcome"),
                "evidence_snapshot": {
                    "physical_execution_records": [execution.get(
                        "physical_execution_record", {})],
                    "visual_pixel_changes": list(execution.get("visual_pixel_changes", ())),
                    "score_changes": list(execution.get("score_changes", ())),
                    "indicator_changes": list(execution.get("indicator_changes", ())),
                    "screenshot_pairs": list(execution.get("screenshot_pairs", ())),
                    "supporting_observation_ids": list(assessment.get(
                        "supporting_observation_ids", ()))}}})
    by_id = {str(row.get("execution_id")): row for row in eligible_executions}
    for failure in failure_assessments:
        if failure.get("classification") != "explicit_failure":
            continue
        associated = []
        targets = []
        for execution_id in failure.get("relevant_execution_ids", ()):
            execution = by_id.get(str(execution_id))
            if execution is None:
                continue
            associated.append({"execution_id": str(execution_id),
                "script_id": execution.get("script_id")})
            inputs = execution.get("requested_inputs") or {}
            coords = inputs.get("mouse_position") if isinstance(inputs, Mapping) else None
            if isinstance(coords, (list, tuple)) and len(coords) == 2 and all(
                    isinstance(item, (int, float)) and not isinstance(item, bool) for item in coords):
                targets.append({"execution_id": str(execution_id),
                    "coordinates": [float(item) for item in coords]})
        synthetic.append({"event_type": "gcastarter.gameplay_failure_assessment",
            "payload": {"identified_failure_message": failure.get("message"),
                "script_relevance": "relevant" if associated else "uncertain",
                "associated_executions": associated, "target_coordinates": targets}})
    metrics = calculate_gameplay_outcome_metrics(synthetic)
    metrics["measurement_coverage"] = calculate_postmortem_measurement_coverage(
        eligible_executions)
    rejected_ids = {str(row.get("execution_id")) for row in rejected_assessments
        if isinstance(row, Mapping) and row.get("execution_id")}
    assessed_by_id = {str(row.get("execution_id")): row for row in assessments
        if isinstance(row, Mapping) and row.get("execution_id")}
    status_by_id = {}
    for execution in eligible_executions:
        execution_id = str(execution.get("execution_id") or "")
        assessment = assessed_by_id.get(execution_id)
        if assessment is None and execution_id in rejected_ids:
            status = "invalid_reference"
        elif assessment is None or assessment.get("assessment_source") not in {"gpt", "fallback"}:
            status = "unreviewed"
        elif assessment.get("assessment_source") == "fallback":
            status = "unavailable"
        elif assessment.get("supporting_observation_ids"):
            status = "directly_reviewed"
        else:
            status = "inferred"
        status_by_id[execution_id] = status
    status_counts = {name: sum(value == name for value in status_by_id.values())
        for name in ("directly_reviewed", "inferred", "unreviewed", "unavailable",
            "invalid_reference")}
    metrics["assessment_status_by_execution"] = status_by_id
    metrics["assessment_status_counts"] = status_counts
    metrics["assessment_status_total"] = sum(status_counts.values())
    gpt_assessments = {key: row for key, row in assessed_by_id.items()
        if row.get("assessment_source") == "gpt"}
    fallback_assessments = {key: row for key, row in assessed_by_id.items()
        if row.get("assessment_source") == "fallback"}
    unassessed_ids = sorted(set(by_id) - set(gpt_assessments) - set(fallback_assessments))
    gpt_outcomes = {name: sum(row.get("outcome") == name
        for row in gpt_assessments.values()) for name in (
            "effective", "ineffective", "neutral", "uncertain")}
    fallback_outcomes = {name: sum(row.get("outcome") == name
        for row in fallback_assessments.values()) for name in (
            "effective", "ineffective", "neutral", "uncertain")}
    metrics.update({
        "gpt_assessed_execution_count": len(gpt_assessments),
        "gpt_assessment_percentage": 100.0 * len(gpt_assessments) / len(by_id)
            if by_id else 0.0,
        "fallback_assessment_count": len(fallback_assessments),
        "fallback_assessment_percentage": 100.0 * len(fallback_assessments) / len(by_id)
            if by_id else 0.0,
        "unassessed_execution_count": len(unassessed_ids),
        "unassessed_execution_percentage": 100.0 * len(unassessed_ids) / len(by_id)
            if by_id else 0.0,
        "gpt_outcome_counts": gpt_outcomes,
        "fallback_outcome_counts": fallback_outcomes,
        "gpt_assessed_outcomes": {key: {"script_id": row.get("script_id"),
            "outcome": row.get("outcome"), "assessment_source": "gpt"}
            for key, row in gpt_assessments.items()},
        "fallback_assessed_outcomes": {key: {"script_id": row.get("script_id"),
            "outcome": row.get("outcome"), "assessment_source": "fallback"}
            for key, row in fallback_assessments.items()},
        "unassessed_execution_ids": unassessed_ids})
    return metrics


def calculate_recommendation_freshness_metrics(
        events: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Correlate strategic recommendation age with verified execution and A03 outcome."""
    rows = list(events)
    observations: dict[str, tuple[float | None, float | None]] = {}
    for event in rows:
        if event.get("event_type") != "observation.available":
            continue
        observation_id = _correlations(event).get("observation_id")
        monotonic = event.get("timestamp_monotonic")
        if observation_id:
            observations[str(observation_id)] = (_time(event),
                float(monotonic) if isinstance(monotonic, (int, float)) and
                    math.isfinite(float(monotonic)) else None)

    requests: dict[str, tuple[float | None, str | None, float | None]] = {}
    responses: dict[str, tuple[float | None, float | None]] = {}
    response_scripts: dict[str, set[str]] = {}
    selections: dict[tuple[str, str, str], dict[str, Any]] = {}
    physical: set[tuple[str, str, str]] = set()
    native_start_times: dict[tuple[str, str, str], tuple[float | None, float | None]] = {}
    outcomes: dict[tuple[str, str, str], str] = {}

    for event in rows:
        kind = event.get("event_type")
        payload = _payload(event)
        timestamp = _time(event)
        monotonic = event.get("timestamp_monotonic")
        monotonic = (float(monotonic) if isinstance(monotonic, (int, float)) and
            math.isfinite(float(monotonic)) else None)
        request_id = str(payload.get("request_id") or "")
        if kind in {"model.request.created", "model.request", "vlm.request"} and request_id:
            if str(payload.get("request_type") or "").casefold() == "strategic_scripts":
                source_id = (payload.get("source_observation_id") or
                    _correlations(event).get("observation_id"))
                source_id = str(source_id) if source_id is not None else None
                source_elapsed, source_monotonic = observations.get(source_id, (None, None))
                requests[request_id] = (source_elapsed if source_elapsed is not None else timestamp,
                    source_id, source_monotonic if source_monotonic is not None else monotonic)
        elif kind in {"model.response", "vlm.response", "gcastarter.codex.inference"} and request_id:
            if (str(payload.get("request_type") or "").casefold() == "strategic_scripts" and
                    payload.get("status") == "valid"):
                responses[request_id] = (timestamp, monotonic)
                parsed = payload.get("parsed") if isinstance(payload.get("parsed"), Mapping) else {}
                script_ids = [*(payload.get("recommended_script_ids") or ()),
                    *(payload.get("registered_script_ids") or ())]
                script_ids.extend(parsed.get("recommended_script_ids") or
                    parsed.get("recommended_existing_script_ids") or ())
                for script in [*(parsed.get("new_scripts") or ()),
                               *(payload.get("registered_scripts") or ())]:
                    if isinstance(script, Mapping) and script.get("script_id"):
                        script_ids.append(script["script_id"])
                response_scripts[request_id] = {str(value) for value in script_ids if value}
        elif kind == "gcastarter.strategic_scripts" and request_id:
            response_scripts.setdefault(request_id, set()).update(
                str(value) for value in payload.get("registered_script_ids", ()) or () if value)
        elif kind == "gcastarter.script_arbitration":
            if payload.get("selected_source") != "gcastarter_strategic_script":
                continue
            script_id = str(payload.get("script_id") or "")
            execution_id = str(payload.get("script_execution_id") or "")
            if request_id and script_id and execution_id and timestamp is not None:
                # Arbitration is emitted again while a multi-step script continues;
                # recommendation-to-execution age starts at its first dispatch.
                selections.setdefault((request_id, script_id, execution_id), {
                    "elapsed_s": timestamp,
                    "monotonic_s": monotonic,
                    "spatial_recommendation": bool(payload.get("spatial_recommendation")),
                    "source_observation_id": payload.get(
                        "recommendation_source_observation_id"),
                    "source_timestamp_s": payload.get(
                        "recommendation_source_timestamp_s"),
                    "source_screenshot_observation_ids": list(payload.get(
                        "recommendation_screenshot_observation_ids", ()) or ()),
                    "execution_observation_id": payload.get("execution_observation_id")})
        elif kind == "gcastarter.gameplay_execution_evidence":
            identity = (str(payload.get("request_id") or ""),
                str(payload.get("script_id") or ""), str(payload.get("execution_id") or ""))
            record = payload.get("physical_execution_record")
            confirmed_inputs = record.get("confirmed_physical_inputs") if isinstance(
                record, Mapping) else None
            verified = (payload.get("physical_execution_verified") is not False and
                (not isinstance(record, Mapping) or record.get("confirmed") is not False))
            if (all(identity) and verified and isinstance(record, Mapping) and (
                    payload.get("physical_execution_status") == "completed" or
                    isinstance(confirmed_inputs, Mapping) and bool(confirmed_inputs))):
                physical.add(identity)
            if all(identity) and (timestamp is not None or monotonic is not None):
                native_start_times.setdefault(identity, (timestamp, monotonic))
        elif kind == "gcastarter.gameplay_outcome_assessment":
            script_id = str(payload.get("script_id") or "")
            execution_id = str(payload.get("execution_id") or "")
            snapshot = payload.get("evidence_snapshot")
            snapshot = snapshot if isinstance(snapshot, Mapping) else {}
            # request_id is the assessment call; use the execution's original request.
            origin_id = str(payload.get("execution_request_id") or
                snapshot.get("request_id") or payload.get("request_id") or "")
            outcome = str(payload.get("outcome") or "")
            if origin_id and script_id and execution_id and outcome in {
                    "effective", "ineffective", "neutral", "uncertain"}:
                outcomes[(origin_id, script_id, execution_id)] = outcome
        elif kind == "action.execution" and str(payload.get("state") or "").casefold() == "started":
            invocation_id = str(_correlations(event).get("script_execution_id") or
                payload.get("script_execution_id") or "")
            if invocation_id and (timestamp is not None or monotonic is not None):
                for identity in selections:
                    if identity[2] == invocation_id:
                        native_start_times[identity] = (timestamp, monotonic)

    measurements = []
    for identity, selection in selections.items():
        request_id, script_id, execution_id = identity
        if (request_id not in requests or request_id not in responses or identity not in physical or
                script_id not in response_scripts.get(request_id, set())):
            continue
        source_elapsed, source_observation_id, source_monotonic = requests[request_id]
        response_elapsed, response_monotonic = responses[request_id]
        execution_elapsed, execution_monotonic = native_start_times.get(identity,
            (selection.get("elapsed_s"), selection.get("monotonic_s")))
        # Observation/gameplay elapsed values and runtime action event elapsed
        # values can have different origins. Prefer a complete monotonic chain.
        monotonic_values = (source_monotonic, response_monotonic, execution_monotonic)
        if all(isinstance(value, (int, float)) and math.isfinite(float(value))
                for value in monotonic_values):
            source_time, response_time, execution_time = (
                float(source_monotonic), float(response_monotonic), float(execution_monotonic))
        else:
            elapsed_values = (source_elapsed, response_elapsed, execution_elapsed)
            if not all(isinstance(value, (int, float)) and math.isfinite(float(value))
                    for value in elapsed_values):
                continue
            source_time, response_time, execution_time = (
                float(source_elapsed), float(response_elapsed), float(execution_elapsed))
        if source_time > response_time or response_time > execution_time:
            continue
        recommendation_age = execution_time - source_time
        source_screenshots = selection.get("source_screenshot_observation_ids", ())
        execution_observation_id = selection.get("execution_observation_id")
        if not selection.get("spatial_recommendation"):
            spatial_status = "not_spatial"
        elif recommendation_age > STRATEGIC_FRESHNESS_WINDOW_S:
            spatial_status = "stale"
        elif (execution_observation_id and execution_observation_id in source_screenshots):
            spatial_status = "applicable_source_frame"
        else:
            spatial_status = "uncertain"
        measurements.append({"request_id": request_id, "script_id": script_id,
            "execution_id": execution_id, "source_observation_id": source_observation_id,
            "outcome": outcomes.get(identity),
            "source_to_response_s": response_time - source_time,
            "response_to_execution_s": execution_time - response_time,
            "source_to_execution_s": recommendation_age,
            "spatial_recommendation": bool(selection.get("spatial_recommendation")),
            "spatial_information_status": spatial_status,
            "execution_observation_id": execution_observation_id,
            "source_screenshot_observation_ids": source_screenshots})

    delay_metrics = {}
    for field in ("source_to_response_s", "response_to_execution_s", "source_to_execution_s"):
        values = [float(row[field]) for row in measurements]
        delay_metrics[field.removesuffix("_s")] = {
            "median": statistics.median(values) if values else None,
            "p95": _percentile95(values)}
    by_outcome = {}
    for outcome in ("effective", "ineffective", "neutral", "uncertain"):
        values = [float(row["source_to_execution_s"]) for row in measurements
            if row.get("outcome") == outcome]
        if values:
            by_outcome[outcome] = {"median": statistics.median(values), "count": len(values)}
    spatial_counts = {status: sum(row.get("spatial_information_status") == status
        for row in measurements) for status in (
            "applicable_source_frame", "stale", "uncertain", "not_spatial")}
    return {"correlated_execution_count": len(measurements), "delay_s": delay_metrics,
        "recommendation_age_by_outcome": by_outcome,
        "spatial_information_status_counts": spatial_counts,
        "measurements": measurements}


def render_postmortem(report: Mapping[str, Any]) -> str:
    lines = ["# Gameplay post-mortem analysis", "",
        f"LLM assessment requests: {report.get('llm_request_count', 0)}/"
        f"{report.get('llm_request_limit', 5)} (including failed requests).",
        "Execution, lifecycle, score, resource and scheduling metrics below are calculated "
        "deterministically from traces; GPT assessments are representative, not per-execution.", "",
        "## Per-game assessments", ""]
    for game_id, record in sorted((report.get("game_assessments") or {}).items()):
        lines += [f"### {game_id}", "", f"**Status:** {record.get('status', 'unavailable')}", ""]
        assessment = record.get("assessment") if isinstance(record, Mapping) else None
        if not isinstance(assessment, Mapping):
            lines += [f"Unavailable: {record.get('error', 'assessment not returned')}", ""]
            continue
        for field, title in (("gameplay", "Gameplay"), ("recovery", "Recovery"),
                ("execution", "Execution"), ("strategic_llm", "Strategic LLM"),
                ("ocr", "OCR"), ("memory", "Memory")):
            section = assessment.get(field) or {}
            lines += [f"#### {title}", "", section.get("summary", "No assessment returned.")]
            ids = section.get("evidence_ids") or []
            if ids:
                lines.append(f"Evidence: {', '.join(str(value) for value in ids)}")
            lines.append("")
        lines += ["#### Prioritized recommendations", ""]
        recommendations = assessment.get("recommendations") or []
        if recommendations:
            lines.extend(f"{item.get('priority')}. {item.get('recommendation')} "
                f"(evidence: {', '.join(item.get('evidence_ids') or []) or 'none'})"
                for item in recommendations)
        else:
            lines.append("No recommendations returned.")
        lines.append("")
    cross = report.get("cross_game_assessment") or {}
    lines += ["## Cross-game assessment", "", f"**Status:** {cross.get('status', 'unavailable')}", ""]
    cross_value = cross.get("assessment") if isinstance(cross, Mapping) else None
    if isinstance(cross_value, Mapping):
        for field, title in (("common_harness_defects", "Common harness defects"),
                ("game_specific_problems", "Game-specific problems"),
                ("transferable_gameplay_knowledge", "Transferable gameplay knowledge"),
                ("script_consolidation_decisions", "Script consolidation decisions"),
                ("prioritized_recommendations", "Prioritized recommendations")):
            lines += [f"### {title}", ""]
            values = cross_value.get(field) or []
            lines.extend(f"- {value}" for value in values) if values else lines.append("- None returned.")
            lines.append("")
    else:
        lines += [f"Unavailable: {cross.get('error', 'assessment not returned')}", ""]
    lines += ["## Deterministic evidence and metrics", ""]
    for episode in report.get("episodes", []):
        lines.append(_render_episode(episode))
    by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("start_restart_metrics") or {})
    lines += ["## Start_Restart timing", "",
        "Average time from recognized lifecycle recovery to visually confirmed active gameplay.", "",
        "| Game | Start average | Restart average | Combined average | Confirmed recoveries | Unconfirmed attempts |",
        "|---|---:|---:|---:|---:|---:|"]
    for game_id, metrics in sorted(by_game.items()):
        def average(field):
            values = [float(value) for row in metrics if isinstance(row, Mapping)
                for value in (row.get(field) or ())
                if isinstance(value, (int, float))]
            return f"{statistics.mean(values):.2f}s" if values else "N/A"
        starts = sum(len(row.get("start_durations_s", ())) for row in metrics if isinstance(row, Mapping))
        restarts = sum(len(row.get("restart_durations_s", ())) for row in metrics if isinstance(row, Mapping))
        confirmed = unconfirmed = 0
        for row in metrics:
            if not isinstance(row, Mapping):
                continue
            row_confirmed = int(row.get("confirmed_count",
                len(row.get("start_durations_s", ())) +
                len(row.get("restart_durations_s", ()))))
            confirmed += row_confirmed
            unconfirmed += int(row.get("unconfirmed_count",
                max(0, int(row.get("started_count", 0)) - row_confirmed)))
        lines.append(f"| {game_id} | {average('start_durations_s')} | "
            f"{average('restart_durations_s')} | {average('durations_s')} | "
            f"{confirmed} | {unconfirmed} |")
    if not by_game:
        lines.append("| No lifecycle timing events | N/A | N/A | N/A | 0 | 0 |")
    lines.append("")
    current_state_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        current_state_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("current_state_metrics") or {})
    lines += ["## Current game state evidence", "",
        "| Game | State records | Records with score | Indicator readings | Failure messages | With target coordinates |",
        "|---|---:|---:|---:|---:|---:|"]
    for game_id, metrics in sorted(current_state_by_game.items()):
        totals = {key: sum(int(row.get(key, 0)) for row in metrics if isinstance(row, Mapping))
            for key in ("record_count", "score_value_count", "indicator_value_count",
                "failure_message_count", "failure_messages_with_target_coordinates")}
        lines.append(f"| {game_id} | {totals['record_count']} | {totals['score_value_count']} | "
            f"{totals['indicator_value_count']} | {totals['failure_message_count']} | "
            f"{totals['failure_messages_with_target_coordinates']} |")
    if not current_state_by_game:
        lines.append("| No game episodes | 0 | 0 | 0 | 0 | 0 |")
    lines.append("")
    outcome_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        outcome_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("gameplay_outcome_metrics") or {})
    lines += ["## Gameplay outcome assessments (recorded A03) and measurement effectiveness", "",
        "Per-execution counts below use assessments already present in the runtime trace, if any; "
        "they are not new per-execution postmortem requests. GPT Luna's execution discussion "
        "is representative at game level. Zero recorded A03 assessments means no formal A03 "
        "classifications were stored; it does not establish that runtime score-reward attribution "
        "or CPU learning was absent.", "",
        "| Game | GPT / eligible (recorded A03) | Fallback | Unreviewed | GPT effective | GPT ineffective | GPT neutral | GPT uncertain | Effective / ineffective by script |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    episodes_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        episodes_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(episode)
    coverage_by_game: dict[str, tuple[int, dict[str, int]]] = {}
    for game_id, game_episodes in sorted(episodes_by_game.items()):
        eligible_keys: set[tuple[str, str]] = set()
        gpt_by_key: dict[tuple[str, str], dict[str, str]] = {}
        fallback_keys: set[tuple[str, str]] = set()
        unassessed_keys: set[tuple[str, str]] = set()
        for episode in game_episodes:
            episode_key = str(episode.get("episode_id") or episode.get("run_id") or "unknown")
            metrics = episode.get("gameplay_outcome_metrics") or {}
            if not isinstance(metrics, Mapping):
                continue
            eligible_keys.update((episode_key, str(value)) for value in
                metrics.get("eligible_execution_ids", ()) if value)
            for execution_id, detail in (metrics.get("gpt_assessed_outcomes") or {}).items():
                if isinstance(detail, Mapping):
                    gpt_by_key[(episode_key, str(execution_id))] = {
                        "script_id": str(detail.get("script_id") or ""),
                        "outcome": str(detail.get("outcome") or "")}
            fallback_keys.update((episode_key, str(execution_id)) for execution_id in
                (metrics.get("fallback_assessed_outcomes") or {}))
            unassessed_keys.update((episode_key, str(execution_id)) for execution_id in
                metrics.get("unassessed_execution_ids", ()))
        eligible = len(eligible_keys)
        gpt_assessed = len(gpt_by_key)
        counts = {name: sum(row["outcome"] == name for row in gpt_by_key.values())
            for name in ("effective", "ineffective", "neutral", "uncertain")}
        def outcome_cell(name: str) -> str:
            percent = 100.0 * counts[name] / gpt_assessed if gpt_assessed else 0.0
            return f"{counts[name]} ({percent:.1f}%)"
        per_script: dict[str, dict[str, int]] = {}
        for row in gpt_by_key.values():
            script_id, outcome = row["script_id"], row["outcome"]
            target = per_script.setdefault(script_id, {"effective": 0, "ineffective": 0})
            if outcome in target:
                target[outcome] += 1
        script_text = "; ".join(f"{script}: {value['effective']}/{value['ineffective']}"
            for script, value in sorted(per_script.items())) or "none"
        coverage = 100.0 * gpt_assessed / eligible if eligible else 0.0
        fallback_count = len(fallback_keys)
        unassessed_count = len(unassessed_keys)
        lines.append(f"| {game_id} | {gpt_assessed}/{eligible} ({coverage:.1f}%) | "
            f"{fallback_count} | {unassessed_count} | " + " | ".join(outcome_cell(name) for name in
                ("effective", "ineffective", "neutral", "uncertain")) + f" | {script_text} |")
        evidence_names = ("physical_execution", "pixel_change", "score_change",
            "health_change", "resource_change", "before_after_screenshots")
        measurement_populations = []
        for episode in game_episodes:
            metrics = episode.get("gameplay_outcome_metrics") or {}
            measurement = metrics.get("measurement_coverage") or metrics.get(
                "evidence_coverage") or {}
            fallback_population = len(metrics.get("eligible_execution_ids", ()))
            population = int(measurement.get("eligible_execution_count", fallback_population))
            measurement_populations.append((max(0, population), measurement))
        measurement_eligible = sum(population for population, _ in measurement_populations)
        evidence_counts = {name: sum(int(measurement.get(name, {}).get("count", 0))
            for _population, measurement in measurement_populations)
            for name in evidence_names}
        coverage_by_game[game_id] = (measurement_eligible, evidence_counts)
    lines += ["", "### Runtime score-reward calculations", "",
        "These deterministic trace events are separate from formal A03 outcome assessments.", "",
        "| Game | Calculations | Positive score deltas | Positive rewards credited | Applied reward total |",
        "|---|---:|---:|---:|---:|"]
    for game_id, game_episodes in sorted(episodes_by_game.items()):
        runtime_rows = [((episode.get("gameplay_outcome_metrics") or {}).get(
            "runtime_score_reward_metrics") or {}) for episode in game_episodes]
        calculations = sum(int(row.get("calculation_count", 0)) for row in runtime_rows)
        positive_deltas = sum(int(row.get("positive_score_delta_count", 0))
            for row in runtime_rows)
        credited = sum(int(row.get("credited_reward_count", 0)) for row in runtime_rows)
        applied = sum(float(row.get("applied_reward_total", 0.0)) for row in runtime_rows)
        lines.append(f"| {game_id} | {calculations} | {positive_deltas} | {credited} | {applied:.3f} |")
    if not episodes_by_game:
        lines.append("| No game episodes | 0 | 0 | 0 | 0.000 |")
    lines += ["", "### Measurement coverage", "",
        "| Game | Physical execution | Pixel change | Score change | Health change | Resource change | Before/after screenshots |",
        "|---|---:|---:|---:|---:|---:|---:|"]
    for game_id, (assessed, evidence_counts) in sorted(coverage_by_game.items()):
        cells = [f"{evidence_counts[name]}/{assessed} ({100.0 * evidence_counts[name] / assessed:.1f}%)"
            if assessed else "0/0 (0.0%)" for name in (
                "physical_execution", "pixel_change", "score_change", "health_change",
                "resource_change", "before_after_screenshots")]
        lines.append(f"| {game_id} | " + " | ".join(cells) + " |")
    lines += ["", "Measurement coverage is computed over all eligible execution IDs and is "
        "independent of GPT assessment coverage. Physical execution confirms whether inputs ran; score changes are the "
        "closest available performance signal when attribution is specific; health/resource "
        "changes show tradeoffs; pixel change only shows visual activity; paired screenshots "
        "provide context. Outcome classifications are model assessments, not causal validation. "
        "Coverage shows whether a measurement was available, not whether it predicts success or "
        "whether one script caused an overlapping score/resource change.", ""]
    if not outcome_by_game:
        lines.append("| No game episodes | 0/0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | none |")
    lines.append("")
    lines += ["### Evidence reference status", "",
        "Each eligible invocation is counted once. Status columns are mutually exclusive and "
        "reconcile to the eligible execution population; invalid references are retained as their "
        "own status.", "",
        "| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | Invalid reference | Reconciled |",
        "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for game_id, game_episodes in sorted(episodes_by_game.items()):
        values = {name: sum(int(((episode.get("gameplay_outcome_metrics") or {}).get(
            "assessment_status_counts") or {}).get(name, 0))
            for episode in game_episodes) for name in (
                "directly_reviewed", "inferred", "unreviewed", "unavailable",
                "invalid_reference")}
        eligible = sum(int((episode.get("gameplay_outcome_metrics") or {}).get(
            "eligible_execution_count", 0)) for episode in game_episodes)
        total = sum(values.values())
        lines.append(f"| {game_id} | {eligible} | {values['directly_reviewed']} | "
            f"{values['inferred']} | {values['unreviewed']} | {values['unavailable']} | "
            f"{values['invalid_reference']} | {total}/{eligible} |")
    if not episodes_by_game:
        lines.append("| No game episodes | 0 | 0 | 0 | 0 | 0 | 0 | 0/0 |")
    lines.append("")
    freshness_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        freshness_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("recommendation_freshness_metrics") or {})
    lines += ["## Strategic recommendation freshness", "",
        "Trace-time delays include evidence/inference, CPU selection and total recommendation age. "
        "Rows require matching request, response, script and physical execution; outcome classification is independent.", "",
        "| Game | Correlated executions | Source → response median / P95 | Response → execution median / P95 | Source → execution median / P95 | Age median by A03 outcome |",
        "|---|---:|---:|---:|---:|---|"]
    for game_id, episode_metrics in sorted(freshness_by_game.items()):
        measurements = [row for metric in episode_metrics if isinstance(metric, Mapping)
            for row in metric.get("measurements", ()) if isinstance(row, Mapping)]
        def delay_cell(field: str) -> str:
            values = [float(row[field]) for row in measurements if isinstance(row.get(field), (int, float))]
            if not values:
                return "N/A"
            return f"{statistics.median(values):.2f}s / {_percentile95(values):.2f}s"
        by_outcome = []
        for outcome in ("effective", "ineffective", "neutral", "uncertain"):
            values = [float(row["source_to_execution_s"]) for row in measurements
                if row.get("outcome") == outcome and isinstance(row.get("source_to_execution_s"), (int, float))]
            if values:
                by_outcome.append(f"{outcome}: {statistics.median(values):.2f}s")
        lines.append(f"| {game_id} | {len(measurements)} | "
            f"{delay_cell('source_to_response_s')} | {delay_cell('response_to_execution_s')} | "
            f"{delay_cell('source_to_execution_s')} | {'; '.join(by_outcome) or 'N/A'} |")
    if not freshness_by_game:
        lines.append("| No game episodes | 0 | N/A | N/A | N/A | N/A |")
    lines += ["", "Spatial recommendation checks", "",
        "| Game | Applicable at source frame | Stale at execution | Uncertain applicability |",
        "|---|---:|---:|---:|"]
    for game_id, episode_metrics in sorted(freshness_by_game.items()):
        measurements = [row for metric in episode_metrics if isinstance(metric, Mapping)
            for row in metric.get("measurements", ()) if isinstance(row, Mapping)]
        spatial_rows = [row for row in measurements if row.get("spatial_recommendation")]
        applicable = sum(row.get("spatial_information_status") == "applicable_source_frame"
            for row in spatial_rows)
        stale = sum(row.get("spatial_information_status") == "stale" for row in spatial_rows)
        uncertain = sum(row.get("spatial_information_status") == "uncertain" for row in spatial_rows)
        lines.append(f"| {game_id} | {applicable} | {stale} | {uncertain} |")
    if not freshness_by_game:
        lines.append("| No game episodes | 0 | 0 | 0 |")
    lines.append("")
    repeated_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        game_id = str(episode.get("game_id") or "unknown")
        metrics = episode.get("gameplay_outcome_metrics") or {}
        repeated_by_game.setdefault(game_id, []).extend(
            row for row in metrics.get("repeated_ineffective_failure_patterns", ())
            if isinstance(row, Mapping))
    lines += ["## Repeated ineffective executions", "",
        "Patterns require an R02 relevant failure message and at least two distinct executions "
        "classified ineffective by A03.", "",
        "| Game | Script | Target coordinates | Failure message | Ineffective executions | Execution IDs |",
        "|---|---|---|---|---:|---|"]
    for game_id, patterns in sorted(repeated_by_game.items()):
        for pattern in patterns:
            ids = ", ".join(str(value) for value in pattern.get("execution_ids", ()))
            lines.append(f"| {game_id} | {pattern.get('script_id', '')} | "
                f"{pattern.get('target_coordinates', 'unknown')} | "
                f"{pattern.get('failure_message', '')} | "
                f"{pattern.get('ineffective_execution_count', 0)} | {ids} |")
    if not any(repeated_by_game.values()):
        lines.append("| No repeated confirmed patterns | N/A | N/A | N/A | 0 | N/A |")
    lines.append("")
    performance_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        performance_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("strategic_performance_metrics") or {})
    lines += ["## Strategic and debug performance", "",
        "Durations are seconds; P12 is process CPU utilization percent. P08 reports queue backlog.", "",
        "| Game | Metric | Median | P95 | Maximum | Samples |",
        "|---|---|---:|---:|---:|---:|"]
    metric_descriptions = {"P01": "Strategic screenshot preparation",
        "P02": "Strategic prompt construction", "P03": "Scheduled to inference submission",
        "P04": "OCR result processing in gameplay callback",
        "P05": "Debug evidence preparation and enqueue",
        "P06": "Gameplay callback duration", "P07": "Event loop scheduling delay",
        "P08": "Debug writer queue backlog", "P08_processing_duration":
            "Debug writer processing duration", "P09": "Strategic request interval",
        "P10": "Strategic inference duration", "P11": "Total strategic request duration",
        "P12": "Agent/OCR worker CPU utilization",
        "P12_agent_process": "Agent process CPU utilization",
        "P12_ppocr_worker_process": "PP-OCR worker process CPU utilization",
        "P12_ppocr_worker_thread": "PP-OCR worker thread CPU utilization"}
    for game_id, episode_metrics in sorted(performance_by_game.items()):
        pooled: dict[str, list[float]] = {}
        delayed: list[Mapping[str, Any]] = []
        for episode_metric in episode_metrics:
            if not isinstance(episode_metric, Mapping):
                continue
            for metric, summary in (episode_metric.get("measurements") or {}).items():
                if isinstance(summary, Mapping):
                    pooled.setdefault(str(metric), []).extend(float(value)
                        for value in summary.get("samples", ()))
            delayed.extend(row for row in episode_metric.get("delayed_requests", ())
                if isinstance(row, Mapping))
        for metric, values in sorted(pooled.items()):
            ordered = sorted(values)
            p95 = ordered[max(0, math.ceil(.95 * len(ordered)) - 1)]
            lines.append(f"| {game_id} | {metric_descriptions.get(metric, metric)} ({metric}) | "
                f"{statistics.median(ordered):.4f} | {p95:.4f} | {max(ordered):.4f} | "
                f"{len(ordered)} |")
        lines.append(f"| {game_id} | Delayed strategic requests | N/A | N/A | "
            f"{len(delayed)} | {len(delayed)} |")
        for delayed_row in delayed:
            correlated = delayed_row.get("correlated_measurements", {})
            evidence = ", ".join(f"{metric}={value:.4f}" for metric, value in sorted(
                correlated.items()) if isinstance(value, (int, float))) or "no correlated measurements"
            lines.append(f"| {game_id} | Delayed `{delayed_row.get('request_id')}`: "
                f"{delayed_row.get('actual_interval_s', 0):.3f}s vs "
                f"{delayed_row.get('expected_interval_s', 0):.3f}s | N/A | N/A | "
                f"{evidence} | 1 |")
    if not performance_by_game:
        lines.append("| No game episodes | N/A | N/A | N/A | 0 | 0 |")
    lines.append("")
    failure_by_game: dict[str, list[Mapping[str, Any]]] = {}
    for episode in report.get("episodes", []):
        failure_by_game.setdefault(str(episode.get("game_id") or "unknown"), []).append(
            episode.get("gameplay_failure_metrics") or {})
    lines += ["## Gameplay failure feedback by game", "",
        "These counts cover OCR failure-message evidence recorded for strategic classification. "
        "Zero recorded or classified regions does not establish that the runtime controller ignored "
        "every OCR message or OCR capability.", "",
        "| Game | OCR-recognized | Strategically classified | Awaiting assessment | Repeated executions |",
        "|---|---:|---:|---:|---:|"]
    for game_id, metrics in sorted(failure_by_game.items()):
        recognized = sum(int(row.get("ocr_recognized_message_count", 0))
            for row in metrics if isinstance(row, Mapping))
        classified = sum(int(row.get("strategically_classified_message_count", 0))
            for row in metrics if isinstance(row, Mapping))
        awaiting = sum(int(row.get("awaiting_strategic_assessment_count", 0))
            for row in metrics if isinstance(row, Mapping))
        repeated = sum(int(row.get("repeated_execution_association_count", 0))
            for row in metrics if isinstance(row, Mapping))
        lines.append(f"| {game_id} | {recognized} | {classified} | {awaiting} | {repeated} |")
    if not failure_by_game:
        lines.append("| No game episodes | 0 | 0 | 0 | 0 |")
    lines.append("")
    return "\n".join(lines)



def _select_representative_rows(rows: Iterable[Mapping[str, Any]], *, limit: int,
                                time_value, priority_value) -> tuple[list[Mapping[str, Any]],
                                list[Mapping[str, Any]]]:
    """Sample the complete timeline, selecting one high-value row from each time band."""
    ordered = sorted((row for row in rows if isinstance(row, Mapping)),
        key=lambda row: (time_value(row) is None, float(time_value(row) or 0)))
    if len(ordered) <= limit:
        return ordered, []
    limit = max(1, int(limit))
    chosen: set[int] = set()
    count = len(ordered)
    for band in range(limit):
        start = (band * count) // limit
        end = max(start + 1, ((band + 1) * count) // limit)
        best = max(range(start, min(end, count)), key=lambda index: (
            priority_value(ordered[index]), float(time_value(ordered[index]) or 0), index))
        chosen.add(best)
    if len(chosen) < limit:
        remaining = [index for index in range(count) if index not in chosen]
        prioritized = sorted(remaining, key=lambda index: (-priority_value(ordered[index]),
            float(time_value(ordered[index]) or 0)))
        chosen.update(prioritized[:limit - len(chosen)])
    selected_indexes = sorted(chosen)
    return ([ordered[index] for index in selected_indexes],
        [row for index, row in enumerate(ordered) if index not in chosen])


def _omission_summary(rows: Iterable[Mapping[str, Any]], *, id_field: str,
                      time_field: str, category_field: str | None = None) -> dict[str, Any]:
    values = list(rows)
    times = [float(row[time_field]) for row in values
        if isinstance(row.get(time_field), (int, float)) and not isinstance(row.get(time_field), bool)]
    categories: dict[str, int] = {}
    if category_field:
        for row in values:
            category = str(row.get(category_field) or "unknown")
            categories[category] = categories.get(category, 0) + 1
    return {"omitted_count": len(values),
        "omitted_time_range_s": ([min(times), max(times)] if times else None),
        "omitted_id_examples": [str(row[id_field]) for row in values[:5] if row.get(id_field)],
        "omitted_categories": categories,
        "reason": "Representative evidence sampling; full trace-derived counts remain in deterministic metrics."}


def _compact_json_value(value: Any, *, string_limit: int = 1500,
                        list_limit: int = 24, path: str = "$") -> tuple[Any, list[dict[str, Any]]]:
    """Bound request data without changing JSON container types; report every omission."""
    omitted: list[dict[str, Any]] = []
    if isinstance(value, str):
        if len(value) <= string_limit:
            return value, omitted
        omitted.append({"path": path, "kind": "text_truncated", "omitted_characters":
            len(value) - string_limit})
        return value[:string_limit], omitted
    if isinstance(value, Mapping):
        result = {}
        for key, child in value.items():
            compacted, child_omissions = _compact_json_value(child,
                string_limit=string_limit, list_limit=list_limit, path=f"{path}.{key}")
            result[key] = compacted
            omitted.extend(child_omissions)
        return result, omitted
    if isinstance(value, list):
        if len(value) <= list_limit:
            chosen = list(range(len(value)))
        elif list_limit == 1:
            chosen = [len(value) - 1]
            omitted.append({"path": path, "kind": "list_items_omitted",
                "omitted_count": len(value) - 1,
                "omitted_indices_sample": list(range(min(8, len(value) - 1)))})
        else:
            chosen = sorted({round(index * (len(value) - 1) / (list_limit - 1))
                for index in range(list_limit)})
            chosen_set = set(chosen)
            omitted.append({"path": path, "kind": "list_items_omitted",
                "omitted_count": len(value) - len(chosen),
                "omitted_indices_sample": [index for index in range(len(value))
                    if index not in chosen_set][:8]})
        result = []
        for index in chosen:
            compacted, child_omissions = _compact_json_value(value[index],
                string_limit=string_limit, list_limit=list_limit,
                path=f"{path}[{index}]")
            result.append(compacted)
            omitted.extend(child_omissions)
        return result, omitted
    return value, omitted


def _representative_screenshots(evidence: Mapping[str, Any], events: Iterable[Mapping[str, Any]], *,
                                limit: int = 8) -> list[dict[str, Any]]:
    """Choose a small timeline around recovery, failure, progress and execution problems."""
    screenshots = list(evidence.get("all_screenshots", ()))
    by_id = {str(row.get("screenshot_id")): row for row in screenshots}
    priority: dict[str, int] = {}
    def add(value: Any, weight: int) -> None:
        if value is not None and str(value) in by_id:
            key = str(value)
            priority[key] = max(priority.get(key, 0), weight)
    rows = list(events)
    for event in rows:
        kind = str(event.get("event_type") or "")
        payload = _payload(event)
        if kind in {"gcastarter.start_restart", "gcastarter.lifecycle"}:
            phase = str(payload.get("phase") or payload.get("status") or "").casefold()
            if any(word in phase for word in ("start", "restart", "fail", "confirm", "recover")):
                add(payload.get("source_observation_id") or payload.get("observation_id") or
                    _correlations(event).get("observation_id"), 5)
        if kind == "gcastarter.current_game_state":
            lifecycle = payload.get("lifecycle")
            state = lifecycle.get("state") if isinstance(lifecycle, Mapping) else payload.get("lifecycle_state")
            if state and str(state).casefold() not in {"active", "active_gameplay", "unknown"}:
                add((lifecycle.get("source_observation_id") if isinstance(lifecycle, Mapping) else None) or
                    payload.get("source_observation_id"), 4)
        if kind == "gcastarter.ocr":
            text = str(payload.get("text") or payload.get("recognized_text") or "").casefold()
            if any(word in text for word in ("fail", "game over", "restart", "dead", "lost")):
                add(payload.get("observation_id") or _correlations(event).get("observation_id"), 10)
    for execution in evidence.get("eligible_executions", ()):
        if (execution.get("physical_execution_status") != "completed" or
                execution.get("score_change") not in (None, 0) or execution.get("health_changes") or
                execution.get("resource_changes")):
            add(execution.get("before_observation_id"), 6)
            add(execution.get("after_observation_id"), 7 if execution.get("score_change") not in (None, 0)
                else 5)
    for item in evidence.get("score_progression", ()):
        add(item.get("observation_id"), 7)
    selected, _omitted = _select_representative_rows(screenshots, limit=limit,
        time_value=lambda row: row.get("elapsed_s"),
        priority_value=lambda row: priority.get(str(row.get("screenshot_id")), 0))
    if len(screenshots) >= 2 and limit >= 2:
        selected_ids = {str(row.get("screenshot_id")) for row in selected}
        anchors = (screenshots[0], screenshots[-1])
        for anchor in anchors:
            anchor_id = str(anchor.get("screenshot_id"))
            if anchor_id in selected_ids:
                continue
            replaceable = [row for row in selected
                if str(row.get("screenshot_id")) not in {
                    str(screenshots[0].get("screenshot_id")),
                    str(screenshots[-1].get("screenshot_id"))}]
            if replaceable:
                victim = min(replaceable, key=lambda row: (
                    priority.get(str(row.get("screenshot_id")), 0),
                    float(row.get("elapsed_s", 0))))
                selected.remove(victim)
                selected_ids.discard(str(victim.get("screenshot_id")))
                selected.append(anchor)
                selected_ids.add(anchor_id)
    return sorted(selected, key=lambda row: (float(row.get("elapsed_s", 0)),
        str(row.get("screenshot_id", ""))))


def _representative_evidence_rows(rows: Iterable[Mapping[str, Any]], *, limit: int,
                                  id_keys: tuple[str, ...], time_keys: tuple[str, ...],
                                  priority_value, category_keys: tuple[str, ...] = ()) -> tuple[
                                      list[dict[str, Any]], dict[str, Any]]:
    normalized = []
    for index, row in enumerate(rows):
        if not isinstance(row, Mapping):
            continue
        timestamp = next((row.get(key) for key in time_keys
            if isinstance(row.get(key), (int, float)) and not isinstance(row.get(key), bool)), None)
        identity = next((row.get(key) for key in id_keys if row.get(key) is not None),
            f"row-{index}")
        category = next((row.get(key) for key in category_keys if row.get(key)), "unknown")
        normalized.append({**row, "_sample_time": timestamp, "_sample_id": str(identity),
            "_sample_category": str(category), "_sample_priority": priority_value(row)})
    selected, omitted = _select_representative_rows(normalized, limit=limit,
        time_value=lambda row: row.get("_sample_time"),
        priority_value=lambda row: float(row.get("_sample_priority", 0)))
    output = [{key: value for key, value in row.items() if not key.startswith("_sample_")}
        for row in selected]
    omission = _omission_summary(omitted, id_field="_sample_id", time_field="_sample_time",
        category_field="_sample_category")
    return output, omission


def _score_semantics(benchmark_score: Mapping[str, Any] | None,
                     progression: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Label end-of-run evaluator score separately from observed score samples."""
    benchmark_score = benchmark_score if isinstance(benchmark_score, Mapping) else {}
    observed = [_finite_number(row.get("score")) for row in progression
        if isinstance(row, Mapping)]
    observed = [value for value in observed if value is not None]
    return {"final_evaluator_raw_score": _finite_number(benchmark_score.get("raw_score")),
        "final_evaluator_normalized_score": _finite_number(
            benchmark_score.get("normalized_score")),
        "highest_observed_evaluator_raw_score": max(observed) if observed else None,
        "benchmark_best_score": None,
        "benchmark_best_score_status": "not supplied as a separate measurement"}


def _compact_game_payload(game_id: str, episodes: list[Mapping[str, Any]],
                          evidence_by_episode: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    """Build deterministic, trace-derived metrics plus bounded correlated examples."""
    metrics_fields = ("trace_metrics", "start_restart_metrics", "objective_indicator_metrics",
        "strategic_performance_metrics", "current_state_metrics", "gameplay_failure_metrics",
        "gameplay_outcome_metrics", "recommendation_freshness_metrics")
    aggregate: dict[str, Any] = {"game_id": game_id, "episode_count": len(episodes),
        "episodes": []}
    for episode in episodes:
        episode_id = str(episode.get("episode_id") or "unknown")
        evidence_key = f"{episode.get('run_id')}/{game_id}/{episode_id}"
        evidence = evidence_by_episode.get(evidence_key, {})
        executions = list(evidence.get("eligible_executions", ()))
        # Keep problematic and objective-changing examples first; deterministic metrics
        # retain full counts for every invocation.
        execution_rows, execution_omission = _representative_evidence_rows(executions,
            limit=40, id_keys=("execution_id",), time_keys=("start_s", "completion_s"),
            priority_value=lambda row: (8 if row.get("physical_execution_status") not in
                {"completed", "complete"} else 0) +
                (5 if row.get("score_change") not in (None, 0) else 0) +
                (3 if row.get("health_changes") or row.get("resource_changes") else 0) +
                (2 if row.get("request_id") else 0), category_keys=("physical_execution_status",))
        ocr_rows, ocr_omission = _representative_evidence_rows(
            evidence.get("recognized_gameplay_text", ()), limit=40,
            id_keys=("region_id", "source_observation_id", "observation_id"),
            time_keys=("source_timestamp_s", "elapsed_s"),
            priority_value=lambda row: 10 if any(term in str(row.get("text", row.get(
                "message", ""))).casefold() for term in ("fail", "game over", "dead", "lost"))
                else 5 if any(term in str(row.get("text", row.get("message", ""))).casefold()
                    for term in ("press", "start", "restart", "continue")) else 0,
            category_keys=("kind", "classification"))
        strategic_rows, strategic_omission = _representative_evidence_rows(
            evidence.get("strategic_request_evidence", ()), limit=30,
            id_keys=("request_id",), time_keys=("response_time_s", "source_time_s"),
            priority_value=lambda row: (8 if str(row.get("status") or "").casefold() not in
                {"valid", "empty", "completed"} else 0) +
                (5 if row.get("strategic_scripts_executed") else 0) +
                (3 if row.get("recommended_script_ids") or row.get("new_script_ids") else 0),
            category_keys=("status",))
        memory_rows, memory_omission = _representative_evidence_rows(
            episode.get("strategic_memory_evidence", ()), limit=30,
            id_keys=("request_id", "response_id"), time_keys=("response_time_s", "source_time_s"),
            priority_value=lambda row: 2 if row.get("current_findings") else 0,
            category_keys=("status",))
        selected_shots = list(evidence.get("selected_screenshots", ()))
        episode_data = {"run_id": episode.get("run_id"), "episode_id": episode_id,
            "duration_s": episode.get("duration_s"),
            "game_context": episode.get("game_context"),
            "benchmark_score": episode.get("benchmark_score"),
            "metrics": {field: episode.get(field) for field in metrics_fields},
            "score_progression": evidence.get("score_progression", []),
            "score_semantics": _score_semantics(episode.get("benchmark_score"),
                evidence.get("score_progression", [])),
            "executions": [{key: row.get(key) for key in (
                "execution_id", "script_id", "request_id", "source", "physical_execution_status",
                "physical_execution_confirmed", "requested_inputs", "physically_executed_inputs",
                "actual_duration_ms", "start_s", "completion_s", "score_change", "health_changes",
                "resource_changes", "before_observation_id", "after_observation_id",
                "supporting_observation_ids")} for row in execution_rows],
            "eligible_execution_count": len(executions),
            "representative_ocr_messages": ocr_rows,
            "strategic_requests": strategic_rows,
            "strategic_memory": memory_rows,
            "evidence_omissions": {"executions": execution_omission, "ocr": ocr_omission,
                "strategic": strategic_omission, "memory": memory_omission},
            "script_changes": episode.get("llm_scripts", {}),
            "representative_screenshots": [{"observation_id": row.get("screenshot_id"),
                "elapsed_s": row.get("elapsed_s"), "lifecycle_state": row.get("lifecycle_state")}
                for row in selected_shots]}
        aggregate["episodes"].append(episode_data)
    return aggregate


class _PostmortemRequestBudget:
    """Count requests at dispatch time and enforce the hard aggregate limit safely."""
    def __init__(self, limit: int = 5) -> None:
        import threading
        self.limit = int(limit)
        self.count = 0
        self._lock = threading.Lock()

    def reserve(self) -> None:
        with self._lock:
            if self.count >= self.limit:
                raise RuntimeError("postmortem LLM request limit reached")
            self.count += 1


def _normalize_unique_schema_arrays(value: Any, schema: Mapping[str, Any]) -> Any:
    """Remove duplicate references from schema-declared unique arrays, preserving order."""
    if schema.get("type") == "object" and isinstance(value, Mapping):
        properties = schema.get("properties", {})
        return {key: _normalize_unique_schema_arrays(item, properties[key])
            if key in properties and isinstance(properties[key], Mapping) else item
            for key, item in value.items()}
    if schema.get("type") == "array" and isinstance(value, list):
        item_schema = schema.get("items", {})
        rows = [_normalize_unique_schema_arrays(item, item_schema)
            if isinstance(item_schema, Mapping) else item for item in value]
        if schema.get("uniqueItems"):
            unique, seen = [], set()
            for item in rows:
                marker = json.dumps(item, sort_keys=True, ensure_ascii=False,
                    separators=(",", ":"))
                if marker not in seen:
                    seen.add(marker)
                    unique.append(item)
            return unique
        return rows
    return value


def _assessment_request(prompt: str, image_paths: list[str], schema: Mapping[str, Any],
                        client: Any, *, request_budget: _PostmortemRequestBudget | None = None
                        ) -> tuple[dict[str, Any], float]:
    response, latency = _run_checked_structured(client, prompt=prompt,
        image_paths=image_paths, schema=schema,
        system_prompt=AGGREGATE_POSTMORTEM_PROMPT,
        before_submit=request_budget.reserve if request_budget else None)
    parsed = response.get("parsed") if isinstance(response, Mapping) else None
    if not isinstance(parsed, Mapping):
        raise ValueError("structured response has no parsed object")
    parsed = _normalize_unique_schema_arrays(parsed, schema)
    errors = list(Draft202012Validator(schema).iter_errors(parsed))
    if errors:
        raise ValueError("invalid structured response: " + "; ".join(
            error.message for error in errors[:4]))
    return dict(parsed), float(latency)


def _run_isolated_aggregate(stage, *, model: str, effort: str, timeout_s: float):
    """Run one aggregate assessment in a fresh, isolated Codex app-server session."""
    from agents.codex_app_server import CodexAppServerBackend
    backend = CodexAppServerBackend(model=model, effort=effort, timeout_s=timeout_s)
    try:
        backend.start_episode(system_prompt=AGGREGATE_POSTMORTEM_PROMPT)
        return stage(backend)
    finally:
        backend.close()


def run_postmortem(output_root: Path, *, client_factory=None) -> dict[str, Any]:
    """Write deterministic trace metrics plus at most four game and one cross-game assessment."""
    root = Path(output_root).resolve()
    trace_paths = sorted((root / "episodes").glob("*/trace.jsonl"))
    grouped: dict[tuple[str, str, str], list[dict[str, Any]]] = {}
    for trace_path in trace_paths:
        from tools.trace.writer import read_trace_jsonl
        _header, events = read_trace_jsonl(trace_path)
        if not events:
            continue
        first = events[0]
        grouped[(str(first.get("run_id") or trace_path.parent.name),
            str(first.get("game_id") or "unknown"),
            str(first.get("episode_id") or trace_path.parent.name))] = events

    reports: list[dict[str, Any]] = []
    evidence_by_episode: dict[str, Mapping[str, Any]] = {}
    image_paths_by_game: dict[str, list[str]] = {}
    evidence_ids_by_game: dict[str, set[str]] = {}
    for (run_id, game_id, episode_id), events in grouped.items():
        duration_s = episode_gameplay_duration(events)
        metrics = calculate_trace_metrics(events, duration_s=duration_s)
        evidence = prepare_visual_evidence(events, root, game_id=game_id, duration_s=duration_s)
        evidence["input_activity"] = metrics["input_activity"]
        evidence["verified_script_steps"] = metrics["script_execution"]["verified_steps"]
        evidence["strategic_request_evidence"] = collect_strategic_request_evidence(events, evidence)
        evidence["eligible_executions"] = list(evidence.get("eligible_executions", ()))
        selected_screens = _representative_screenshots(evidence, events)
        evidence["selected_screenshots"] = selected_screens
        evidence_key = f"{run_id}/{game_id}/{episode_id}"
        evidence_by_episode[evidence_key] = evidence
        image_paths_by_game.setdefault(game_id, []).extend(
            str(row["image_path"]) for row in selected_screens if row.get("image_path"))
        ids = evidence_ids_by_game.setdefault(game_id, set())
        ids.update(str(row.get("screenshot_id")) for row in evidence.get("all_screenshots", ()))
        ids.update(str(row.get("execution_id")) for row in evidence.get("eligible_executions", ()))
        ids.update(str(row.get("request_id")) for row in evidence.get("strategic_request_evidence", ()))
        strategic_memory = collect_strategic_memory_evidence(events, root, episode_id=episode_id)
        evaluator_scores = []
        for event in events:
            if event.get("event_type") != "evaluator.score":
                continue
            payload = _payload(event)
            evaluator_scores.append({"elapsed_s": _time(event),
                "raw_score": payload.get("raw_score", payload.get("current_score",
                    payload.get("score"))),
                "normalized_score": payload.get("normalized_score"),
                "score": payload.get("score")})
        try:
            from gca.gga import load_practice_games
            game = load_practice_games().get(game_id)
        except (OSError, ValueError, KeyError):
            game = None
        base_outcomes = calculate_gameplay_outcome_metrics(events)
        base_outcomes["measurement_coverage"] = calculate_postmortem_measurement_coverage(
            evidence.get("eligible_executions", ()))
        reports.append({"run_id": run_id, "game_id": game_id, "episode_id": episode_id,
            "duration_s": duration_s, "game_context": ({"title": game.title,
                "genre": game.genre, "objective": game.description, "controls": game.controls}
                if game else None), "trace_metrics": metrics,
            "start_restart_metrics": calculate_start_restart_metrics(events),
            "objective_indicator_metrics": calculate_objective_indicator_metrics(events),
            "strategic_performance_metrics": calculate_strategic_performance_metrics(events),
            "current_state_metrics": calculate_current_state_metrics(events),
            "gameplay_failure_metrics": calculate_gameplay_failure_metrics(events),
            "gameplay_outcome_metrics": base_outcomes,
            "benchmark_score": {"scoring_records": evaluator_scores,
                "raw_score": next((row["raw_score"] for row in reversed(evaluator_scores)
                    if isinstance(row.get("raw_score"), (int, float))), None),
                "normalized_score": next((row["normalized_score"] for row in
                    reversed(evaluator_scores) if isinstance(row.get("normalized_score"),
                    (int, float))), None)},
            "score_semantics": _score_semantics({
                "raw_score": next((row["raw_score"] for row in reversed(evaluator_scores)
                    if isinstance(row.get("raw_score"), (int, float))), None),
                "normalized_score": next((row["normalized_score"] for row in
                    reversed(evaluator_scores) if isinstance(row.get("normalized_score"),
                    (int, float))), None)}, evidence.get("score_progression", ())),
            "recommendation_freshness_metrics": calculate_recommendation_freshness_metrics(events),
            "strategic_memory_evidence": strategic_memory,
            "llm_scripts": summarize_llm_scripts(events, root),
            "assessment_status": "pending"})

    by_game: dict[str, list[dict[str, Any]]] = {}
    for row in reports:
        by_game.setdefault(str(row["game_id"]), []).append(row)
    game_ids = sorted(by_game)
    assessed_game_ids = game_ids[:4]
    image_cache = Path(tempfile.mkdtemp(prefix="postmortem-aggregate-"))
    def _pending_game_evidence(game_id: str) -> dict[str, Any]:
        candidates = [row for episode in by_game[game_id]
            for row in evidence_by_episode[
                f"{episode.get('run_id')}/{game_id}/{episode.get('episode_id')}"]
                .get("all_screenshots", ())]
        selected = [row for episode in by_game[game_id]
            for row in evidence_by_episode[
                f"{episode.get('run_id')}/{game_id}/{episode.get('episode_id')}"]
                .get("selected_screenshots", ())]
        selected_ids = list(dict.fromkeys(str(row.get("screenshot_id")) for row in selected))[:8]
        selected_set = set(selected_ids)
        return {"source_observation_ids": selected_ids,
            "screenshot_candidate_count": len(candidates),
            "screenshot_omitted_count": max(0, len(candidates) - len(selected_ids)),
            "screenshot_omitted_id_examples": [str(row.get("screenshot_id")) for row in candidates
                if str(row.get("screenshot_id")) not in selected_set][:8]}
    game_assessments: dict[str, dict[str, Any]] = {game_id: {"status": "pending",
        "request_evidence": _pending_game_evidence(game_id)} for game_id in assessed_game_ids}
    request_limit = 5
    request_budget = _PostmortemRequestBudget(request_limit)
    backend = None
    backend_error = None
    is_isolated_backend = client_factory is None
    use_isolated_sessions = False
    postmortem_model, postmortem_effort, postmortem_timeout_s = "gpt-6-luna", "medium", 180.0
    backend_available = False
    if assessed_game_ids or game_ids:
        try:
            if client_factory is not None:
                backend = client_factory()
                backend.start_episode(system_prompt=AGGREGATE_POSTMORTEM_PROMPT)
                backend_available = True
            else:
                from agents.codex_app_server import CodexAppServerBackend
                use_isolated_sessions = bool(getattr(
                    CodexAppServerBackend, "supports_parallel_sessions", False))
                if not use_isolated_sessions:
                    backend = CodexAppServerBackend(model=postmortem_model,
                        effort=postmortem_effort, timeout_s=postmortem_timeout_s)
                    backend.start_episode(system_prompt=AGGREGATE_POSTMORTEM_PROMPT)
                backend_available = True
            backend_error = None
        except Exception as exc:
            backend_error = f"{type(exc).__name__}: {exc}"[:300]

    def perform_game(game_id: str, target_client: Any) -> tuple[str, dict[str, Any], float, dict[str, Any]]:
        payload = _compact_game_payload(game_id, by_game[game_id], evidence_by_episode)
        raw_paths = list(dict.fromkeys(image_paths_by_game.get(game_id, ())))[:8]
        included_paths = set(raw_paths)
        for episode in payload["episodes"]:
            key = f"{episode.get('run_id')}/{game_id}/{episode.get('episode_id')}"
            available = evidence_by_episode.get(key, {}).get("selected_screenshots", ())
            episode["representative_screenshots"] = [{"observation_id": row.get("screenshot_id"),
                "elapsed_s": row.get("elapsed_s"), "lifecycle_state": row.get("lifecycle_state")}
                for row in available if row.get("image_path") in included_paths]
        def make_prompt() -> str:
            return ("Assess this game using the deterministic trace metrics and correlated evidence. "
                "Cover gameplay problems; start/restart effectiveness; effective and ineffective action "
                "patterns; strategic recommendation quality and contribution; significant instructions "
                "and failure messages; useful and retained memory; and prioritized score-improving "
                "recommendations. Cite supplied IDs in evidence_ids. Unknown conclusions should be stated "
                "as uncertainty.\n\nGAME EVIDENCE JSON:\n" +
                json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
        prompt = make_prompt()
        source_payload = payload
        size_limit_configs = ((4000, 32), (2200, 20), (1200, 12), (650, 5))
        for string_limit, list_limit in size_limit_configs:
            if serialized_request_characters(prompt, [], GAME_ASSESSMENT_SCHEMA,
                    system_prompt=AGGREGATE_POSTMORTEM_PROMPT) <= POSTMORTEM_MAX_SERIALIZED_CHARS:
                break
            compacted, omissions = _compact_json_value(source_payload,
                string_limit=string_limit, list_limit=list_limit)
            compacted["request_compaction_summary"] = {
                "omitted_path_count": len(omissions),
                "omission_details": omissions[:80],
                "omission_details_omitted_count": max(0, len(omissions) - 80),
                "note": "Full deterministic trace metrics remain in postmortem.json; this summary lists evidence omitted from the LLM request."}
            payload = compacted
            prompt = make_prompt()
        images = _images_that_fit_request(prompt, raw_paths,
            GAME_ASSESSMENT_SCHEMA, image_cache / game_id,
            system_prompt=AGGREGATE_POSTMORTEM_PROMPT)
        size = serialized_request_characters(prompt, images, GAME_ASSESSMENT_SCHEMA,
            system_prompt=AGGREGATE_POSTMORTEM_PROMPT)
        if size > POSTMORTEM_MAX_SERIALIZED_CHARS:
            raise ValueError(f"input_too_large: {size} characters after image fitting")
        value, latency = _assessment_request(prompt, images, GAME_ASSESSMENT_SCHEMA,
            target_client, request_budget=request_budget)
        screenshot_ids = [str(row.get("screenshot_id")) for episode in payload["episodes"]
            for row in evidence_by_episode.get(
                f"{episode.get('run_id')}/{game_id}/{episode.get('episode_id')}", {}).get(
                "selected_screenshots", ()) if row.get("image_path") in included_paths]
        candidates = [row for episode in by_game[game_id]
            for row in evidence_by_episode[
                f"{episode.get('run_id')}/{game_id}/{episode.get('episode_id')}"]
                .get("all_screenshots", ())]
        selected_id_set = set(screenshot_ids)
        omitted_screenshots = [row for row in candidates
            if str(row.get("screenshot_id")) not in selected_id_set]
        compaction_summary = payload.get("request_compaction_summary")
        return game_id, value, latency, {"source_observation_ids": screenshot_ids[:8],
            "screenshot_candidate_count": len(candidates),
            "screenshot_omitted_count": len(omitted_screenshots),
            "screenshot_omitted_id_examples": [str(row.get("screenshot_id"))
                for row in omitted_screenshots[:8]],
            "screenshot_count": len(images), "serialized_request_characters": size,
            "compaction_summary": compaction_summary}

    per_game_latencies: dict[str, float] = {}
    if backend_available:
        if use_isolated_sessions:
            from concurrent.futures import ThreadPoolExecutor, as_completed
            def isolated_call(game_id: str):
                return _run_isolated_aggregate(lambda local: perform_game(game_id, local),
                    model=postmortem_model, effort=postmortem_effort,
                    timeout_s=postmortem_timeout_s)
            with ThreadPoolExecutor(max_workers=min(4, len(assessed_game_ids)),
                    thread_name_prefix="gca-postmortem-game") as pool:
                futures = {pool.submit(isolated_call, game_id): game_id
                    for game_id in assessed_game_ids}
                for future in as_completed(futures):
                    game_id = futures[future]
                    try:
                        result_game_id, value, latency, request_evidence = future.result()
                        game_assessments[result_game_id] = {"status": "complete",
                            "assessment": value, "request_evidence": request_evidence}
                        per_game_latencies[result_game_id] = latency
                    except Exception as exc:
                        game_assessments[game_id].update({"status": "unavailable",
                            "error": f"{type(exc).__name__}: {exc}"[:300]}
                        )
        else:
            for game_id in assessed_game_ids:
                try:
                    result_game_id, value, latency, request_evidence = perform_game(game_id, backend)
                    game_assessments[result_game_id] = {"status": "complete",
                        "assessment": value, "request_evidence": request_evidence}
                    per_game_latencies[result_game_id] = latency
                except Exception as exc:
                    game_assessments[game_id].update({"status": "unavailable",
                        "error": f"{type(exc).__name__}: {exc}"[:300]}
                    )
    else:
        for game_id in assessed_game_ids:
            game_assessments[game_id].update({"status": "unavailable", "error": backend_error or
                "postmortem backend unavailable"})

    for game_id in game_ids[4:]:
        game_assessments[game_id] = {"status": "unavailable",
            "error": "per-game assessment request limit is four"}
    for episode in reports:
        episode["assessment_status"] = game_assessments.get(episode["game_id"], {}).get(
            "status", "unavailable")

    cross_assessment: dict[str, Any] = {"status": "unavailable", "error": "not attempted"}
    cross_latency = None
    if game_ids and request_budget.count < request_limit:
        cross_payload = {"benchmark_results": [{"game_id": game_id,
            "episodes": [{"episode_id": episode["episode_id"], "duration_s": episode["duration_s"],
                "score_progression": evidence_by_episode[
                    f"{episode['run_id']}/{game_id}/{episode['episode_id']}"].get(
                    "score_progression", []), "benchmark_score": episode.get("benchmark_score"),
                "score_semantics": _score_semantics(episode.get("benchmark_score"),
                    evidence_by_episode[
                        f"{episode['run_id']}/{game_id}/{episode['episode_id']}"].get(
                        "score_progression", [])),
                "measurement_coverage": episode[
                    "gameplay_outcome_metrics"].get("measurement_coverage")}
                for episode in by_game[game_id]]} for game_id in game_ids],
            "deterministic_game_metrics": {game_id: {"episodes": [{
                "episode_id": episode.get("episode_id"),
                "score_and_resources": episode.get("current_state_metrics"),
                "lifecycle_and_recovery": episode.get("start_restart_metrics"),
                "failure_messages_and_repeated_actions": episode.get("gameplay_failure_metrics"),
                "strategic_latency_and_scheduling": episode.get("strategic_performance_metrics"),
                "strategic_request_counts": (episode.get("trace_metrics") or {}).get(
                    "strategic_llm"),
                "recommendation_freshness": episode.get("recommendation_freshness_metrics"),
                "script_execution_counts": (episode.get("trace_metrics") or {}).get(
                    "script_execution"),
                "script_changes": episode.get("llm_scripts")}
                for episode in by_game[game_id]]} for game_id in game_ids},
            "game_assessments": {game_id: game_assessments.get(game_id, {
                "status": "unavailable", "error": "not attempted within request limit"})
                for game_id in game_ids}}
        cross_prompt = ("Synthesize the per-game assessments and deterministic benchmark evidence. "
            "Identify common harness defects, game-specific problems, transferable gameplay knowledge, "
            "script consolidation decisions, and prioritized score-improvement recommendations. "
            "Avoid restating evidence without a decision.\n\nCROSS-GAME EVIDENCE JSON:\n" +
            json.dumps(cross_payload, ensure_ascii=False, separators=(",", ":")))
        cross_size = serialized_request_characters(cross_prompt, [], CROSS_GAME_ASSESSMENT_SCHEMA,
            system_prompt=AGGREGATE_POSTMORTEM_PROMPT)
        cross_source_payload = cross_payload
        cross_compaction = []
        for string_limit, list_limit in ((4000, 32), (2000, 20), (1000, 12), (500, 5)):
            if cross_size <= POSTMORTEM_MAX_SERIALIZED_CHARS:
                break
            compacted, cross_compaction = _compact_json_value(cross_source_payload,
                string_limit=string_limit, list_limit=list_limit)
            cross_payload = compacted
            cross_payload["compaction_summary"] = {"omitted_path_count": len(cross_compaction),
                "omission_details": cross_compaction[:80],
                "omission_details_omitted_count": max(0, len(cross_compaction) - 80),
                "note": "Trace-derived metrics remain complete in postmortem.json; only request evidence was compacted."}
            cross_prompt = ("Synthesize the per-game assessments and deterministic benchmark evidence. "
                "Identify common harness defects, game-specific problems, transferable gameplay knowledge, "
                "script consolidation decisions, and prioritized score-improvement recommendations. "
                "Avoid restating evidence without a decision.\n\nCROSS-GAME EVIDENCE JSON:\n" +
                json.dumps(cross_payload, ensure_ascii=False, separators=(",", ":")))
            cross_size = serialized_request_characters(cross_prompt, [],
                CROSS_GAME_ASSESSMENT_SCHEMA, system_prompt=AGGREGATE_POSTMORTEM_PROMPT)
        if not backend_available:
            cross_assessment = {"status": "unavailable", "error": backend_error or
                "postmortem backend unavailable"}
        elif cross_size > POSTMORTEM_MAX_SERIALIZED_CHARS:
            cross_assessment = {"status": "unavailable", "error":
                f"input_too_large: {cross_size} characters after compaction"}
        else:
            try:
                if is_isolated_backend:
                    value, cross_latency = _run_isolated_aggregate(
                        lambda local: _assessment_request(cross_prompt, [],
                            CROSS_GAME_ASSESSMENT_SCHEMA, local,
                            request_budget=request_budget), model=postmortem_model,
                        effort=postmortem_effort, timeout_s=postmortem_timeout_s)
                else:
                    value, cross_latency = _assessment_request(cross_prompt, [],
                        CROSS_GAME_ASSESSMENT_SCHEMA, backend, request_budget=request_budget)
                cross_assessment = {"status": "complete", "assessment": value,
                    "latency_s": cross_latency,
                    "request_evidence": {"serialized_request_characters": cross_size,
                        "screenshot_count": 0,
                        "compaction_summary": cross_payload.get("compaction_summary")}}
            except Exception as exc:
                cross_assessment = {"status": "unavailable",
                    "error": f"{type(exc).__name__}: {exc}"[:300]}
    if backend is not None:
        try:
            backend.close()
        except Exception:
            pass

    from tools.gga_script_consolidation import run_script_consolidation
    consolidation_episodes = [{"game_id": game_id, "events": events}
        for (_run_id, game_id, _episode_id), events in grouped.items()]
    try:
        consolidation = run_script_consolidation(consolidation_episodes, root, None,
            postmortems=reports)
    except Exception as exc:
        message = f"{type(exc).__name__}: {exc}"[:300]
        path = root / "postmortem" / "script_consolidation.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Script Consolidation\n\nAnalysis unavailable: " + message + "\n",
            encoding="utf-8")
        consolidation = {"status": "failed", "report": "postmortem/script_consolidation.md",
            "error": message}
    import shutil
    shutil.rmtree(image_cache, ignore_errors=True)
    result = {"schema_version": 2, "provider": "codex_app_server", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "episodes": reports,
        "game_assessments": game_assessments, "cross_game_assessment": cross_assessment,
        "llm_request_count": request_budget.count, "llm_request_limit": request_limit,
        "llm_request_latencies_s": {**per_game_latencies,
            **({"cross_game": cross_latency} if cross_latency is not None else {})},
        "script_consolidation": consolidation}
    report_root = root / "postmortem"
    report_root.mkdir(parents=True, exist_ok=True)
    (report_root / "postmortem.json").write_text(json.dumps(result, ensure_ascii=False,
        indent=2, allow_nan=False) + "\n", encoding="utf-8")
    (report_root / "postmortem.md").write_text(render_postmortem(result), encoding="utf-8")
    failed = sum(value.get("status") != "complete" for value in game_assessments.values()) + int(
        cross_assessment.get("status") != "complete")
    return {"status": "complete" if failed == 0 else "partial",
        "report": "postmortem/postmortem.md", "episodes": len(reports),
        "game_assessments": len(game_assessments), "cross_game_status": cross_assessment["status"],
        "llm_request_count": request_budget.count, "llm_request_limit": request_limit,
        "assessment_failures": failed, "script_consolidation": consolidation,
        "last_error": backend_error}
