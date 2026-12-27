"""Strategic script contract, library and small priority queue."""

from __future__ import annotations

from collections import deque
from copy import deepcopy
from dataclasses import dataclass, field
import hashlib
import json
import math
import re
from typing import Any, Mapping

from harnesses.actions import PLAYWRIGHT_KEYS, normalize_key


DEFAULT_STRATEGIC_MAX_SCRIPTS = 30
DEFAULT_STRATEGIC_MAX_WORDS = 300
MAX_STRATEGIC_FINDINGS_WORDS = 300
MAX_GAMEPLAY_PLAN_WORDS = 50
SCRIPT_CAPABILITIES = ("movement", "collection", "combat", "exploration", "avoidance", "recovery")
SCRIPT_TARGET_TYPES = ("resource", "enemy", "exit", "obstacle")
SCRIPT_RISK_LEVELS = ("low", "medium", "high")
_NON_SCORE_INDICATOR_NAME = re.compile(
    r"\b(?:hp|health|lives?|energy|mana|shield|armou?r|ammo|fuel)\b", re.I)


_STEP_SCHEMA = {
    "type": "object",
    "properties": {
        "keys": {"type": "array", "items": {"type": "string", "minLength": 1},
                 "uniqueItems": True},
        "mouse_buttons": {"type": "array", "items": {
            "type": "string", "enum": ["left", "middle", "right"]},
            "uniqueItems": True},
        "mouse_position": {"anyOf": [
            {"type": "null"}, {"type": "array", "items": {"type": "number",
                "minimum": 0, "maximum": 1}, "minItems": 2, "maxItems": 2}]},
        "wheel": {"type": "integer"},
        "duration_ms": {"type": "integer", "minimum": 1, "maximum": 10000},
    },
    "required": ["keys", "mouse_buttons", "mouse_position", "wheel", "duration_ms"],
    "additionalProperties": False,
}

GAMEPLAY_SCRIPT_SCHEMA = {
    "type": "object",
    "properties": {
        "script_id": {"type": "string", "minLength": 1, "maxLength": 128,
                      "pattern": "^[A-Za-z0-9][A-Za-z0-9_.:-]*$"},
        "steps": {"type": "array", "minItems": 1, "maxItems": 200,
                   "items": _STEP_SCHEMA},
        "capabilities": {"type": "array", "items": {"type": "string", "enum": list(SCRIPT_CAPABILITIES)}, "uniqueItems": True},
        "target_types": {"type": "array", "items": {"type": "string", "enum": list(SCRIPT_TARGET_TYPES)}, "uniqueItems": True},
        "risk_level": {"type": "string", "enum": list(SCRIPT_RISK_LEVELS)},
    },
    "required": ["script_id", "steps", "capabilities", "target_types", "risk_level"],
    "additionalProperties": False,
}

_STRATEGIC_NEW_SCRIPT_SCHEMA = {
    **GAMEPLAY_SCRIPT_SCHEMA,
    "properties": {
        **GAMEPLAY_SCRIPT_SCHEMA["properties"],
        "description": {"type": "string", "minLength": 1, "maxLength": 300},
        "steps": {**GAMEPLAY_SCRIPT_SCHEMA["properties"]["steps"], "maxItems": 4},
    },
}

_OBJECTIVE_INDICATOR_SCHEMA = {
    "type": "object",
    "properties": {
        "name": {"type": "string", "minLength": 1, "maxLength": 80},
        "kind": {"type": "string", "enum": ["score", "resource"]},
        "bbox_normalized": {"type": "array", "items": {"type": "number",
            "minimum": 0, "maximum": 1}, "minItems": 4, "maxItems": 4},
        "reward_semantics": {"type": "object", "properties": {
            "direction": {"type": "string", "enum": [
                "increase", "decrease", "maintain", "target_range"]},
            "target_range": {"type": "array", "items": {"type": "number"},
                "minItems": 2, "maxItems": 2},
            "group": {"type": "string", "minLength": 1, "maxLength": 40}},
            "required": ["direction"], "additionalProperties": False},
    },
    "required": ["name", "kind", "bbox_normalized", "reward_semantics"],
    "additionalProperties": False,
}

SCRIPT_LIBRARY_SCHEMA = {
    **GAMEPLAY_SCRIPT_SCHEMA,
    "properties": {**GAMEPLAY_SCRIPT_SCHEMA["properties"],
        "description": {"type": "string", "minLength": 1, "maxLength": 300}},
}

STRATEGIC_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "recommended_script_ids": {"type": "array", "items": {"type": "string",
            "minLength": 1}, "uniqueItems": True, "maxItems": 5},
        "new_scripts": {"type": "array", "items": _STRATEGIC_NEW_SCRIPT_SCHEMA,
                        "maxItems": 30},
        "findings": {"type": "string",
            "pattern": r"^\s*(?:\S+(?:\s+\S+){0,299})?\s*$"},
        "gameplay_plan": {"type": "string", "maxLength": 700},
        "required_capabilities": {"type": "array", "items": {"type": "string", "enum": list(SCRIPT_CAPABILITIES)}, "uniqueItems": True, "maxItems": 6},
        "preferred_target_types": {"type": "array", "items": {"type": "string", "enum": list(SCRIPT_TARGET_TYPES)}, "uniqueItems": True, "maxItems": 4},
        "memory_updates": {"type": "array", "maxItems": 32, "items": {"oneOf": [
            {"type": "object", "properties": {"op": {"type": "string", "enum": ["ADD"]},
                "id": {"type": "string", "minLength": 1, "maxLength": 64},
                "category": {"type": "string", "enum": ["MECHANICS", "TECHNIQUES", "FAILURES", "SPATIAL"]},
                "content": {"type": "string", "minLength": 1, "maxLength": 1200}},
                "required": ["op", "id", "category", "content"], "additionalProperties": False},
            {"type": "object", "properties": {"op": {"type": "string", "enum": ["UPDATE"]},
                "entry_id": {"type": "string", "minLength": 1, "maxLength": 64},
                "category": {"type": "string", "enum": ["MECHANICS", "TECHNIQUES", "FAILURES", "SPATIAL"]},
                "content": {"type": "string", "minLength": 1, "maxLength": 1200}},
                "required": ["op", "entry_id"],
                "anyOf": [{"required": ["category"]}, {"required": ["content"]}],
                "additionalProperties": False},
            {"type": "object", "properties": {"op": {"type": "string", "enum": ["REMOVE"]},
                "entry_id": {"type": "string", "minLength": 1, "maxLength": 64}},
                "required": ["op", "entry_id"], "additionalProperties": False},
            {"type": "object", "properties": {"op": {"type": "string", "enum": ["MERGE"]},
                "entry_ids": {"type": "array", "items": {"type": "string", "minLength": 1}, "minItems": 2, "uniqueItems": True},
                "id": {"type": "string", "minLength": 1, "maxLength": 64},
                "category": {"type": "string", "enum": ["MECHANICS", "TECHNIQUES", "FAILURES", "SPATIAL"]},
                "content": {"type": "string", "minLength": 1, "maxLength": 1200}},
                "required": ["op", "entry_ids", "id", "category", "content"], "additionalProperties": False},
        ]}},
        "objective_indicators": {"type": "array", "items":
            _OBJECTIVE_INDICATOR_SCHEMA, "maxItems": 24},
        "score": {"type": ["number", "null"]},
        "indicator_values": {"type": "array", "maxItems": 24, "items": {
            "type": "object", "properties": {
                "name": {"type": "string", "minLength": 1, "maxLength": 80},
                "value": {"type": ["number", "null"]},
                "max_value": {"type": ["number", "null"]}},
            "required": ["name", "value", "max_value"],
            "additionalProperties": False}},
        "gameplay_failures": {"type": "array", "maxItems": 12,
            "items": {"type": "string", "minLength": 1, "maxLength": 240}},
        "recovery_action": {"oneOf": [
            {"type": "object", "properties": {
                "key": {"type": "string", "minLength": 1}},
             "required": ["key"], "additionalProperties": False},
            {"type": "object", "properties": {
                "click_coordinates": {"type": "array", "items": {
                    "type": "number", "minimum": 0, "maximum": 1},
                    "minItems": 2, "maxItems": 2}},
             "required": ["click_coordinates"], "additionalProperties": False}]},
    },
    "required": ["recommended_script_ids", "new_scripts", "findings",
                 "objective_indicators"],
    "additionalProperties": False,
}

_V7_TARGET_SCHEMA = {"type": "object", "properties": {
    "target_id": {"type": "string", "minLength": 1, "maxLength": 128},
    "target_description": {"type": "string", "minLength": 1, "maxLength": 300},
    "target_type": {"type": "string", "minLength": 1, "maxLength": 64},
    "visual_attributes": {"type": "object", "properties": {
        "colour": {"type": "string", "maxLength": 80},
        "shape": {"type": "string", "maxLength": 80},
        "appearance": {"type": "string", "maxLength": 160}},
        "required": [], "minProperties": 1, "additionalProperties": False},
    "objective": {"type": "string", "minLength": 1, "maxLength": 200},
    "priority": {"type": "number", "minimum": 0, "maximum": 1},
    "rationale": {"type": "string", "minLength": 1, "maxLength": 300}},
    "required": ["target_id", "target_description", "target_type",
        "visual_attributes", "objective", "priority", "rationale"],
    "additionalProperties": False}


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value))


def strategic_response_schema(*, max_scripts: int = DEFAULT_STRATEGIC_MAX_SCRIPTS,
                              max_words: int = DEFAULT_STRATEGIC_MAX_WORDS,
                              require_episode_memory: bool = False,
                              require_gameplay_plan: bool = False,
                              prompt_variant: str | None = None) -> dict[str, Any]:
    """Return a response schema bounded by the active CLI output limits."""
    if (not isinstance(max_scripts, int) or isinstance(max_scripts, bool) or max_scripts < 0 or
            not isinstance(max_words, int) or isinstance(max_words, bool) or max_words < 0 or
            max_words > MAX_STRATEGIC_FINDINGS_WORDS):
        raise ValueError("strategic response limits must be non-negative integers with findings <= 300")
    schema = deepcopy(STRATEGIC_RESPONSE_SCHEMA)
    schema["properties"]["new_scripts"]["maxItems"] = max_scripts
    schema["properties"]["findings"]["pattern"] = (
        r"^\s*$" if max_words == 0 else
        rf"^\s*(?:\S+(?:\s+\S+){{0,{max_words - 1}}})?\s*$")
    if require_episode_memory:
        schema["required"].append("memory_updates")
    if require_gameplay_plan:
        schema["required"].append("gameplay_plan")
    if str(prompt_variant or "").lower() == "v6":
        if require_episode_memory:
            raise ValueError("V6 response schema stores episode knowledge in findings")
        v6_fields = ("recommended_script_ids", "new_scripts", "gameplay_plan",
                     "findings", "objective_indicators", "score",
                     "indicator_values", "gameplay_failures")
        schema["properties"] = {key: schema["properties"][key] for key in v6_fields}
        schema["required"] = list(v6_fields)
        schema["properties"]["gameplay_plan"]["pattern"] = (
            r"^\s*(?:\S+(?:\s+\S+){0,49})?\s*$")
    if str(prompt_variant or "").lower() == "v7":
        v7_fields = ("target", "gameplay_plan",
                     "findings", "objective_indicators", "score",
                     "indicator_values", "gameplay_failures")
        v7_properties = {key: schema["properties"][key] for key in v7_fields
            if key != "target"}
        v7_properties["target"] = {"oneOf": [{"type": "null"}, _V7_TARGET_SCHEMA]}
        schema["properties"] = v7_properties
        schema["properties"]["gameplay_plan"]["pattern"] = (
            r"^\s*(?:\S+(?:\s+\S+){0,49})?\s*$")
        schema["required"] = [key for key in v7_fields if key != "gameplay_plan"]
    return schema


def retain_gameplay_plan(current: str, proposed: str) -> str:
    """Keep the current plan when a response omits it; accept bounded revisions."""
    current = current if isinstance(current, str) else ""
    if not isinstance(proposed, str) or not proposed.strip():
        return current
    if len(proposed) > 700 or len(proposed.split()) > MAX_GAMEPLAY_PLAN_WORDS:
        raise ValueError("gameplay_plan must be a string of at most 50 words")
    return proposed.strip()


def gameplay_plan_focus(value: Any) -> tuple[str, str]:
    """Extract objective and strategy text from the compact V7 plan."""
    text = str(value or "").strip()
    if not text:
        return "", ""
    sections: dict[str, list[str]] = {"objective": [], "strategy": []}
    labels = list(re.finditer(
        r"\b(OBJECTIVE|GOAL|STRATEGY|PLAN|PROGRESS)\s*:\s*", text, flags=re.I))
    if not labels:
        return text, ""
    if text[:labels[0].start()].strip():
        sections["objective"].append(text[:labels[0].start()].strip())
    for index, label in enumerate(labels):
        heading = label.group(1).casefold()
        end = labels[index + 1].start() if index + 1 < len(labels) else len(text)
        value = text[label.end():end].strip(" \t\r\n;")
        if heading in {"objective", "goal"} and value:
            sections["objective"].append(value)
        elif heading in {"strategy", "plan"} and value:
            sections["strategy"].append(value)
    objective = " ".join(sections["objective"]).strip()
    strategy = " ".join(sections["strategy"]).strip()
    if not objective and not strategy:
        return text, ""
    return objective, strategy


def is_complete_gameplay_plan(value: Any) -> bool:
    """Check the V5 replacement-plan headings and their non-empty sections."""
    if not isinstance(value, str) or not value.strip():
        return False
    headings = list(re.finditer(r"\b(OBJECTIVE|PLAN|PROGRESS)\s*:\s*", value,
        flags=re.IGNORECASE))
    if [match.group(1).upper() for match in headings] != [
            "OBJECTIVE", "PLAN", "PROGRESS"]:
        return False
    return all(value[match.end():headings[index + 1].start() if index + 1 < len(headings)
        else len(value)].strip() for index, match in enumerate(headings))


def describe_script_steps(steps: list[dict[str, Any]]) -> str:
    """Build compact executable notation from normalized timed steps."""
    descriptions: list[str] = []
    button_names = {"left": "LMB", "middle": "MMB", "right": "RMB"}
    for step in steps:
        parts = []
        keys = list(step["keys"])
        if keys:
            parts.extend(keys)
        buttons = list(step["mouse_buttons"])
        position = step["mouse_position"]
        if buttons:
            button_text = "+".join(button_names[button] for button in buttons)
            if position is not None:
                button_text += f"({position[0]:g},{position[1]:g})"
            parts.append(button_text)
        elif position is not None:
            parts.append(f"move({position[0]:g},{position[1]:g})")
        if step["wheel"]:
            parts.append(f"wheel({step['wheel']:+d})")
        action = "+".join(parts) if parts else "idle"
        descriptions.append(f"{action} {step['duration_ms']}ms")
    return "; ".join(descriptions)


def script_has_spatial_target(script: Mapping[str, Any]) -> bool:
    """A script depends on coordinates only when it uses them to activate a target."""
    steps = script.get("steps", ()) if isinstance(script, Mapping) else ()
    has_target_action = any(isinstance(step, Mapping) and
        (bool(step.get("mouse_buttons")) or int(step.get("wheel", 0) or 0) != 0)
        for step in steps)
    has_coordinates = any(isinstance(step, Mapping) and
        step.get("mouse_position") is not None for step in steps)
    return bool(has_target_action and has_coordinates)


def format_execution_history(history: list[Mapping[str, Any]], *,
        script_library: Mapping[str, Any] | None = None,
        objective_changes: list[Mapping[str, Any]] | None = None,
        feedback: list[Mapping[str, Any]] | None = None) -> str:
    """Aggregate physical invocation outcomes by script without implying reward causality."""
    by_script: dict[str, list[dict[str, Any]]] = {}
    invocations: dict[tuple[str, str], list[Mapping[str, Any]]] = {}
    for index, row in enumerate(history):
        sid = str(row.get("script_id") or "unknown")
        by_script.setdefault(sid, [])
        execution_id = row.get("script_execution_id") or row.get("execution_id")
        # Missing IDs cannot safely merge records into one invocation.
        identity = str(execution_id) if execution_id else f"untracked-row-{index}"
        invocations.setdefault((sid, identity), []).append(row)
    for (sid, _identity), rows in invocations.items():
        expected_steps = None
        script = (script_library or {}).get(sid)
        if isinstance(script, Mapping) and isinstance(script.get("steps"), (list, tuple)):
            expected_steps = set(range(len(script["steps"])))
        step_status: dict[int, str] = {}
        statuses = [str(row.get("physical_execution_status") or "unverified").casefold()
                    for row in rows]
        declared_states = [str(row.get("invocation_state") or row.get("invocation_status") or
            "").casefold().replace("-", "_") for row in rows]
        declared_states = [state for state in declared_states if state]
        interrupted = any(status in {"interrupted", "cancelled", "canceled"}
                          for status in statuses)
        for row, status in zip(rows, statuses):
            step = row.get("step_index")
            if isinstance(step, int) and not isinstance(step, bool) and status in {
                    "completed", "complete"}:
                step_status[step] = "completed"
            elif isinstance(step, int) and step not in step_status and status in {
                    "failed", "partial", "mismatch", "unverified"}:
                step_status[step] = status
        complete = (not interrupted and bool(expected_steps) and
            all(step_status.get(step) == "completed" for step in expected_steps))
        explicit = declared_states[-1] if declared_states else ""
        if explicit in {"in_progress", "partially_observed", "completed", "failed", "interrupted"}:
            status = explicit
        elif interrupted:
            status = "interrupted"
        elif complete:
            status = "completed"
        elif any(item in {"failed", "mismatch", "error", "timeout"} for item in statuses):
            status = "failed"
        elif any(item in {"pending", "running", "in_progress"} for item in statuses):
            status = "in_progress"
        elif any(item in {"partial", "unverified", "unknown"} for item in statuses):
            status = "partially_observed"
        elif expected_steps and any(value == "completed" for value in step_status.values()):
            status = "in_progress"
        else:
            status = "partially_observed"
        by_script[sid].append({"status": status, "partial": status == "partially_observed"
                or (status == "failed" and not any(item in {"failed", "mismatch", "error",
                    "timeout"} for item in statuses)),
            "unverified": any(item in {"unverified", "unknown"} for item in statuses),
            "rows": rows})
    rendered = []
    for sid, calls in by_script.items():
        completed = sum(item["status"] == "completed" for item in calls)
        failed = sum(item["status"] == "failed" for item in calls)
        interrupted = sum(item["status"] == "interrupted" for item in calls)
        in_progress = sum(item["status"] == "in_progress" for item in calls)
        partially_observed = sum(item["status"] == "partially_observed" for item in calls)
        partial_failed = sum(item["status"] == "failed" and item["partial"] for item in calls)
        detail = []
        if any(item["partial"] for item in calls): detail.append("partial execution included")
        if any(item["unverified"] for item in calls): detail.append("unverified evidence included")
        failed_text = f"{failed} failed" + (" (partial)" if failed and partial_failed == failed else "")
        line = (f"{sid}: {len(calls)} invocations, {completed} completed, {failed_text}, "
            f"{interrupted} interrupted.")
        if in_progress or partially_observed:
            line = line[:-1] + f", {in_progress} in progress, {partially_observed} partially observed."
        if detail: line += " " + "; ".join(detail) + "."
        timing_ranges = []
        for call in calls:
            starts = [float(row.get("started_at_s", row.get("t"))) for row in call["rows"]
                if isinstance(row.get("started_at_s", row.get("t")), (int, float)) and
                math.isfinite(float(row.get("started_at_s", row.get("t"))))]
            ends = [float(row.get("completed_at_s", row.get("t"))) for row in call["rows"]
                if isinstance(row.get("completed_at_s", row.get("t")), (int, float)) and
                math.isfinite(float(row.get("completed_at_s", row.get("t"))))]
            if starts or ends:
                timing_ranges.append((min(starts or ends), max(ends or starts)))
        if timing_ranges:
            line += " Execution timing (game seconds): " + ", ".join(
                f"{start:g}-{end:g}" for start, end in timing_ranges[:8]) + "."
        rendered.append(line)
    for change in objective_changes or ():
        if not isinstance(change, Mapping): continue
        name = str(change.get("indicator_name") or change.get("name") or "Objective")
        delta = change.get("delta", change.get("score_delta"))
        if not _is_number(delta) or float(delta) == 0.0: continue
        attribution = str(change.get("progress_attribution") or
                          change.get("attribution_status") or "uncertain").casefold()
        executions = change.get("executions") or ()
        ids = {str(row.get("execution_id")) for row in executions if isinstance(row, Mapping)
               and row.get("execution_id")}
        ids.update(str(value) for value in change.get("execution_ids", ()) if value)
        sids = {str(row.get("script_id")) for row in history if isinstance(row, Mapping)
                and str(row.get("script_execution_id") or row.get("execution_id") or "") in ids
                and row.get("script_id")}
        suffix = ""
        if attribution in {"action-associated", "uniquely-attributed", "unique"} and len(sids) == 1:
            label = "Objective changes: "
            suffix = f" (attributed to {next(iter(sids))})"
        else:
            label = "Unattributed objective changes: "
            suffix = " (attribution uncertain)"
        rendered.append(f"{label}{name} {float(delta):+g}{suffix}.")
    messages = [str(message) for row in feedback or () if isinstance(row, Mapping)
                for message in row.get("messages", ()) if str(message).strip()]
    if messages:
        rendered.append("Feedback: " + "; ".join(dict.fromkeys(
            message.rstrip(".") for message in messages)) + ".")
    return "\n".join(rendered)


def format_strategic_prompt_evidence(history: list[Mapping[str, Any]],
        objective_changes: list[Mapping[str, Any]],
        feedback: list[Mapping[str, Any]]) -> str:
    """Render only progress and feedback that can change the next decision."""
    execution_by_id: dict[str, set[str]] = {}
    for row in history:
        if not isinstance(row, Mapping):
            continue
        execution_id = row.get("script_execution_id") or row.get("execution_id")
        script_id = row.get("script_id")
        if execution_id and script_id:
            execution_by_id.setdefault(str(execution_id), set()).add(str(script_id))

    rendered: list[str] = []
    for change in objective_changes:
        if not isinstance(change, Mapping):
            continue
        delta = change.get("delta", change.get("score_delta"))
        if not _is_number(delta) or float(delta) == 0.0:
            continue
        name = str(change.get("indicator_name") or change.get("name") or "Objective")
        attribution = str(change.get("progress_attribution") or
            change.get("attribution_status") or "uncertain").casefold()
        execution_ids = {str(row.get("execution_id")) for row in
            (change.get("executions") or ()) if isinstance(row, Mapping) and
            row.get("execution_id")}
        execution_ids.update(str(value) for value in change.get("execution_ids", ()) if value)
        scripts = {script for execution_id in execution_ids
            for script in execution_by_id.get(execution_id, ())}
        if attribution in {"action-associated", "uniquely-attributed", "unique"} and len(scripts) == 1:
            rendered.append(f"Objective change: {name} {float(delta):+g} "
                f"(attributed to {next(iter(scripts))}).")
        else:
            rendered.append(f"Objective change: {name} {float(delta):+g} "
                "(attribution uncertain).")

    messages = [str(message).strip().rstrip(".") for row in feedback
        if isinstance(row, Mapping)
        for message in ([row.get("message")] if row.get("message") else
            row.get("messages", ())) if str(message).strip()]
    if messages:
        rendered.append("Feedback: " + "; ".join(dict.fromkeys(messages)) + ".")
    return "\n".join(rendered)


def format_compact_progress_feedback(history: list[Mapping[str, Any]],
        objective_changes: list[Mapping[str, Any]],
        feedback: list[Mapping[str, Any]]) -> str:
    """Summarize progress and stagnation without rendering an execution-history section."""
    invocations: set[tuple[str, str]] = set()
    for index, row in enumerate(history or ()):
        if not isinstance(row, Mapping):
            continue
        script_id = str(row.get("script_id") or "gameplay")
        execution_id = row.get("script_execution_id") or row.get("execution_id")
        invocations.add((script_id, str(execution_id) if execution_id else f"row-{index}"))
    changed = [row for row in objective_changes or ()
        if isinstance(row, Mapping) and _is_number(
            row.get("delta", row.get("score_delta"))) and
        abs(float(row.get("delta", row.get("score_delta")))) > 1e-12][-8:]
    rendered: list[str] = []
    if invocations:
        outcome = ("measurable score or indicator changes were observed"
            if changed else "no measurable score or indicator change was observed")
        rendered.append(f"Since the prior review, {len(invocations)} gameplay "
            f"invocation(s) completed or were observed; {outcome}.")
    detail = format_strategic_prompt_evidence(history, changed, feedback)
    if detail:
        rendered.append(detail)
    return "\n".join(rendered)[:3000]


def extract_execution_history_text(prompt: str) -> str:
    """Return the execution history section as it appears in a final compacted prompt."""
    match = re.search(r"(?im)^#{1,6}\s*Execution history(?:\s*\([^\n]*\))?\s*:?\s*$",
        str(prompt or ""))
    if not match:
        match = re.search(r"(?im)^Execution history(?:\s*\([^\n]*\))?\s*:?\s*$",
            str(prompt or ""))
    if not match:
        return ""
    tail = str(prompt)[match.end():]
    next_section = re.search(r"(?im)^(?:#{1,6}\s+.+|(?:Game|Gameplay plan|Gameplay feedback|"
        r"Available scripts|Compatible script catalogue|Transferable knowledge|"
        r"Transferable strategic memory|Previous findings|Episode memory|Memory updates|"
        r"Objective indicators|Current objective values))\s*$", tail)
    return tail[:next_section.start() if next_section else len(tail)].strip()


def limit_findings_words(text: str, max_words: int = 50) -> str:
    """Bound findings without flattening their labeled Markdown fields."""
    value = str(text or "").strip()
    words = list(re.finditer(r"\S+", value))
    if len(words) <= max_words:
        return value
    if max_words <= 0:
        return ""
    end = words[max_words - 2].end() if max_words > 1 else 0
    prefix = value[:end].rstrip()
    return (prefix + "\n…") if prefix else "…"


def _limit_findings_preserving_spatial_records(text: str, max_words: int) -> str:
    """Apply the findings limit without cutting a structured spatial record."""
    lines = str(text or "").splitlines()
    blocks: list[tuple[bool, list[str]]] = []
    current: list[str] = []
    current_spatial = False
    for line in lines:
        label = re.match(r"^\s*([A-Za-z_]+):", line)
        if label:
            if current:
                blocks.append((current_spatial, current))
            current_spatial = label.group(1).casefold() == "spatial"
            current = [line]
        elif current:
            current.append(line)
        else:
            blocks.append((False, [line]))
    if current:
        blocks.append((current_spatial, current))
    remaining = max(0, int(max_words))
    kept: list[str] = []
    for spatial, block in blocks:
        count = len(" ".join(block).split())
        if count <= remaining:
            kept.extend(block)
            remaining -= count
            continue
        if spatial or remaining <= 0:
            continue
        ordinary = " ".join(block).split()[:remaining]
        if ordinary:
            kept.append(" ".join(ordinary))
            remaining = 0
    return "\n".join(kept).strip()


def expire_temporary_spatial_findings(text: str, max_words: int = 300) -> str:
    """Remove only the explicitly temporary SPATIAL field from strategic memory."""
    memory = str(text or "")
    labels = ("MECHANICS", "EFFECTIVE", "INEFFECTIVE", "OBJECTIVE",
              "OBSERVED", "HYPOTHESIS", "UNRESOLVED", "SPATIAL")
    heading = re.compile(rf"(?im)^\s*({'|'.join(labels)})\s*:")
    matches = list(heading.finditer(memory))
    if not matches:
        return limit_findings_words(memory, max_words)
    kept = []
    if memory[:matches[0].start()].strip():
        kept.append(memory[:matches[0].start()].strip())
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(memory)
        if match.group(1).upper() != "SPATIAL":
            section = memory[match.start():end].strip()
            if section:
                kept.append(section)
    return limit_findings_words("\n".join(kept), max_words)


# Kept as a compatibility name for existing call sites and downstream tools.
expire_position_specific_findings = expire_temporary_spatial_findings


def select_strategic_script_catalogue(
        scripts: Mapping[str, Mapping[str, Any]], *,
        recently_executed_ids: list[str] | tuple[str, ...] = (),
        recommended_ids: list[str] | tuple[str, ...] = (),
        newly_registered_ids: list[str] | tuple[str, ...] = (),
        limit: int = 30) -> list[dict[str, str]]:
    """Select a bounded catalogue, preserving high-value context before diverse seeds."""
    if limit <= 0:
        return []
    selected: list[str] = []
    seen: set[str] = set()
    def add(script_id: Any) -> None:
        value = str(script_id)
        if value in scripts and value not in seen and len(selected) < limit:
            selected.append(value)
            seen.add(value)

    category_budgets = (round(limit * 0.20), round(limit * 0.20),
                        round(limit * 0.20))
    for group, budget in zip((recently_executed_ids, recommended_ids,
                              newly_registered_ids), category_budgets):
        accepted = 0
        for script_id in group:
            before = len(selected)
            add(script_id)
            if len(selected) > before:
                accepted += 1
            if accepted >= max(1, budget):
                break

    remaining = [(str(script_id), script) for script_id, script in scripts.items()
                 if str(script_id) not in seen]

    def signature(script: Mapping[str, Any]) -> tuple[Any, ...]:
        steps = script.get("steps") or []
        if not steps:
            return ("empty",)
        step = steps[0]
        position = step.get("mouse_position")
        region = (tuple(round(float(value), 1) for value in position)
                  if position is not None else None)
        duration_band = int(step.get("duration_ms", 0)) // 250
        return (tuple(step.get("keys") or ()), tuple(step.get("mouse_buttons") or ()),
            region, bool(step.get("wheel")), duration_band)

    signatures = set()
    for script_id, script in remaining:
        action_signature = signature(script)
        if action_signature not in signatures:
            add(script_id)
            signatures.add(action_signature)
    for script_id, _script in remaining:
        add(script_id)

    return [{key: value for key, value in {
                "script_id": script_id,
                "description": (
                    f"{scripts[script_id]['description']} | "
                    f"{describe_script_steps(scripts[script_id]['steps'])}"
                    if scripts[script_id].get("description") and
                    scripts[script_id]["description"] != describe_script_steps(
                        scripts[script_id]["steps"])
                    else describe_script_steps(scripts[script_id]["steps"])),
                "capabilities": scripts[script_id].get("capabilities"),
                "target_types": scripts[script_id].get("target_types"),
                "risk_level": scripts[script_id].get("risk_level"),
            }.items() if value is not None} for script_id in selected]


def validate_script(script: Any, *, allowed_keys: set[str], allow_mouse: bool) -> dict[str, Any]:
    if not isinstance(script, Mapping):
        raise ValueError("script must be an object")
    base = {"script_id", "steps"}
    metadata = {"capabilities", "target_types", "risk_level"}
    if not base <= set(script) or set(script) - base - metadata - {"description"}:
        raise ValueError("script must contain script_id and steps, with optional description and capability metadata")
    if (set(script) & metadata) and not metadata <= set(script):
        raise ValueError("script capability metadata must include capabilities, target_types and risk_level")
    if "description" in script and (not isinstance(script["description"], str) or
            not script["description"].strip() or len(script["description"]) > 300):
        raise ValueError("description must be a non-empty string of at most 300 characters")
    script_id = script["script_id"]
    if (not isinstance(script_id, str) or not script_id or len(script_id) > 128 or
            not script_id[0].isalnum() or any(not (c.isalnum() or c in "_.:-") for c in script_id)):
        raise ValueError("invalid script_id")
    steps = script["steps"]
    if not isinstance(steps, list) or not 1 <= len(steps) <= 200:
        raise ValueError("steps must contain 1 to 200 input actions")
    clean_steps = []
    for index, step in enumerate(steps):
        if not isinstance(step, Mapping) or set(step) != {
                "keys", "mouse_buttons", "mouse_position", "wheel", "duration_ms"}:
            raise ValueError(f"step {index} must contain exactly keys, mouse_buttons, mouse_position, wheel and duration_ms")
        keys, buttons = step["keys"], step["mouse_buttons"]
        if (not isinstance(keys, list) or any(not isinstance(key, str) for key in keys) or
                len(set(keys)) != len(keys)):
            raise ValueError(f"invalid keys in step {index}")
        normalized = [normalize_key(key) for key in keys]
        if len(set(normalized)) != len(normalized):
            raise ValueError(f"duplicate physical keys in step {index}")
        if any(key not in PLAYWRIGHT_KEYS for key in normalized):
            bad = next(key for key in normalized if key not in PLAYWRIGHT_KEYS)
            raise ValueError(f"unsupported key: {bad}")
        if any(key not in allowed_keys for key in normalized):
            bad = next(key for key in normalized if key not in allowed_keys)
            raise ValueError(f"unsupported key: {bad}")
        if (not isinstance(buttons, list) or any(button not in {"left", "middle", "right"}
                                                   for button in buttons) or
                len(set(buttons)) != len(buttons)):
            raise ValueError(f"invalid mouse_buttons in step {index}")
        if buttons and not allow_mouse:
            raise ValueError("mouse buttons are not supported by this game")
        position = step["mouse_position"]
        if position is not None and (not isinstance(position, list) or len(position) != 2 or
                any(not _is_number(value) or not 0 <= float(value) <= 1 for value in position)):
            raise ValueError(f"invalid normalized mouse_position in step {index}")
        if position is not None and not allow_mouse:
            raise ValueError("mouse movement is not supported by this game")
        wheel = step["wheel"]
        if not isinstance(wheel, int) or isinstance(wheel, bool):
            raise ValueError(f"wheel must be an integer in step {index}")
        if wheel and not allow_mouse:
            raise ValueError("scrolling is not supported by this game")
        if wheel and (normalized or buttons):
            raise ValueError("GGA cannot combine scrolling with held keyboard or mouse buttons")
        duration = step["duration_ms"]
        if not isinstance(duration, int) or isinstance(duration, bool) or not 1 <= duration <= 10000:
            raise ValueError(f"duration_ms must be an integer from 1 to 10000 in step {index}")
        clean_steps.append({"keys": normalized, "mouse_buttons": list(buttons),
            "mouse_position": (None if position is None else [float(position[0]), float(position[1])]),
            "wheel": wheel, "duration_ms": duration})
    result = {"script_id": script_id,
            "description": script.get("description", "").strip() or describe_script_steps(clean_steps),
            "steps": clean_steps}
    if metadata <= set(script):
        for key, allowed in (("capabilities", SCRIPT_CAPABILITIES), ("target_types", SCRIPT_TARGET_TYPES)):
            value = script[key]
            if (not isinstance(value, list) or
                    any(not isinstance(item, str) or item not in allowed for item in value) or
                    len(value) != len(set(value))):
                raise ValueError(f"{key} must contain unique supported values")
            result[key] = list(value)
        if script["risk_level"] not in SCRIPT_RISK_LEVELS:
            raise ValueError("risk_level must be low, medium or high")
        result["risk_level"] = script["risk_level"]
    return result


@dataclass
class ResponseValidation:
    recommended_script_ids: list[str]
    registered_scripts: list[dict[str, Any]]
    rejected_scripts: dict[str, str]
    rejected_recommendations: list[str]
    findings: str
    objective_indicators: list[dict[str, Any]]
    score: int | float | None = None
    indicator_values: list[dict[str, Any]] = field(default_factory=list)
    gameplay_failures: list[str] = field(default_factory=list)
    rejected_measurement_fields: list[dict[str, Any]] = field(default_factory=list)
    recovery_action: dict[str, Any] | None = None
    renamed_script_ids: dict[str, str] = field(default_factory=dict)
    deduplicated_script_ids: dict[str, str] = field(default_factory=dict)
    gameplay_plan: str = ""
    required_capabilities: list[str] = field(default_factory=list)
    preferred_target_types: list[str] = field(default_factory=list)
    memory_updates: Any = field(default_factory=list)
    rejected_memory_updates: list[dict[str, Any]] = field(default_factory=list)
    ignored_response_fields: list[str] = field(default_factory=list)
    ignored_response_field_count: int = 0
    target: dict[str, Any] | None = None


class ScriptLibrary:
    def __init__(self, *, allowed_keys: set[str], allow_mouse: bool):
        self.allowed_keys = set(allowed_keys)
        self.allow_mouse = bool(allow_mouse)
        self.scripts: dict[str, dict[str, Any]] = {}

    def register(self, script: Any) -> dict[str, Any]:
        valid = validate_script(script, allowed_keys=self.allowed_keys,
                                allow_mouse=self.allow_mouse)
        if valid["script_id"] in self.scripts:
            raise ValueError(f"script_id already exists: {valid['script_id']}")
        self.scripts[valid["script_id"]] = valid
        return valid

    def register_cpu_script(self, script: Any) -> dict[str, Any]:
        """Store deterministic entries, enriching missing metadata without replacing steps."""
        valid = validate_script(script, allowed_keys=self.allowed_keys,
                                allow_mouse=self.allow_mouse)
        existing = self.scripts.get(valid["script_id"])
        if existing is not None:
            existing_steps_description = describe_script_steps(existing.get("steps", []))
            supplied_description = (script.get("description")
                if isinstance(script, Mapping) else None)
            if (isinstance(supplied_description, str) and supplied_description.strip() and
                    existing.get("description", existing_steps_description) ==
                        existing_steps_description):
                existing["description"] = valid["description"]
            for key in ("capabilities", "target_types", "risk_level"):
                if key not in existing and key in valid:
                    existing[key] = valid[key]
            return existing
        self.scripts[valid["script_id"]] = valid
        return valid

    def validate_response(self, response: Any, *,
                          max_new_scripts: int = DEFAULT_STRATEGIC_MAX_SCRIPTS,
                          max_findings_words: int = DEFAULT_STRATEGIC_MAX_WORDS,
                          require_episode_memory: bool = False,
                          require_gameplay_plan: bool = False,
                          forbidden_keys: set[str] | frozenset[str] = frozenset()
                          ) -> ResponseValidation:
        return validate_response(response, self, max_new_scripts=max_new_scripts,
                                 max_findings_words=max_findings_words,
                                 require_episode_memory=require_episode_memory,
                                 require_gameplay_plan=require_gameplay_plan,
                                 forbidden_keys=forbidden_keys)


def _same_executable_steps(left: list[dict[str, Any]],
                           right: list[dict[str, Any]]) -> bool:
    """Compare steps while treating simultaneous key/button order as irrelevant."""
    if len(left) != len(right):
        return False
    for left_step, right_step in zip(left, right):
        left_normalized = {**left_step,
            "keys": sorted(left_step["keys"]),
            "mouse_buttons": sorted(left_step["mouse_buttons"])}
        right_normalized = {**right_step,
            "keys": sorted(right_step["keys"]),
            "mouse_buttons": sorted(right_step["mouse_buttons"])}
        if left_normalized != right_normalized:
            return False
    return True


_PLAN_DIRECTION_WORDS = re.compile(r"\b(?:move|head|go|navigate|travel)\s+(?:toward\s+)?"
    r"((?:up|down|left|right)(?:(?:[-+/]+|,\s*then\s+|,\s*|"
    r"\s+and\s+then\s+|\s+(?:and|then)\s+|\s+)"
    r"(?:up|down|left|right))*)", re.I)
_DIRECTION_KEY_WORDS = {
    "arrowup": "up", "arrowdown": "down",
    "arrowleft": "left", "arrowright": "right",
}
_DIRECTION_ORDER = ("up", "down", "left", "right")


def _planned_direction_sequence(plan: str) -> list[str]:
    """Read an explicit direction from the currently active numbered plan step."""
    if not isinstance(plan, str):
        return []
    sections = re.search(r"\bPLAN\s*:\s*(.*?)\bPROGRESS\s*:", plan,
                         flags=re.I | re.S)
    if not sections:
        return []
    steps = re.findall(r"(?:^|\s)(\d+)\s*[.)]\s*(.*?)(?=\s+\d+\s*[.)]\s*|$)",
                       sections.group(1).strip(), flags=re.S)
    if not steps:
        return []
    progress = re.search(r"\bPROGRESS\s*:\s*(.*)$", plan, flags=re.I | re.S)
    active_match = re.search(r"\bStep\s+(\d+)\b", progress.group(1), flags=re.I) \
        if progress else None
    active_index = (int(active_match.group(1)) - 1) if active_match else 0
    if active_index < 0 or active_index >= len(steps):
        return []
    match = _PLAN_DIRECTION_WORDS.search(steps[active_index][1])
    if not match:
        return []
    return [word.lower() for word in re.findall(
        r"up|down|left|right", match.group(1), flags=re.I)]


def _script_direction_sequence(script: Mapping[str, Any]) -> list[str]:
    directions: list[str] = []
    for step in script.get("steps", []):
        keys = {str(key).lower() for key in step.get("keys", [])}
        directions.extend(direction for direction in _DIRECTION_ORDER
            if any(_DIRECTION_KEY_WORDS.get(key) == direction for key in keys))
    return directions


def _conflicts_with_plan(script: Mapping[str, Any], planned: list[str]) -> bool:
    if not planned:
        return False
    actual = _script_direction_sequence(script)
    if not actual:
        return False
    return actual[:len(planned)] != planned[:len(actual)]


def validate_response(response: Any, library: ScriptLibrary, *,
                      max_new_scripts: int = DEFAULT_STRATEGIC_MAX_SCRIPTS,
                      max_findings_words: int = DEFAULT_STRATEGIC_MAX_WORDS,
                      require_episode_memory: bool = False,
                      require_gameplay_plan: bool = False,
                      forbidden_keys: set[str] | frozenset[str] = frozenset()
                      ) -> ResponseValidation:
    target_mode = isinstance(response, Mapping) and "target" in response
    base_fields = {"findings"} if target_mode else {
        "recommended_script_ids", "new_scripts", "findings"}
    optional_fields = {"objective_indicators", "recovery_action", "gameplay_plan",
        "required_capabilities", "preferred_target_types",
        "memory_updates", "score", "indicator_values", "gameplay_failures", "target"}
    if not isinstance(response, Mapping) or not frozenset(base_fields) <= frozenset(response):
        raise ValueError("strategic response must contain the script fields and optional objective_indicators")
    allowed_fields = base_fields | optional_fields
    ignored_response_fields = []
    ignored_response_field_count = 0
    for key in response:
        if key in allowed_fields:
            continue
        ignored_response_field_count += 1
        if len(ignored_response_fields) < 20:
            field_name = str(key)
            if len(field_name) > 128:
                field_name = field_name[:125] + "..."
            ignored_response_fields.append(field_name)
    # Models sometimes add analysis or auxiliary fields outside the declared
    # response contract. Ignore those fields while retaining strict validation
    # for every supported field and action proposal below.
    response = {key: value for key, value in response.items() if key in allowed_fields}
    if require_episode_memory and "memory_updates" not in response:
        raise ValueError("strategic response must contain memory_updates")
    if require_gameplay_plan and "gameplay_plan" not in response:
        raise ValueError("strategic response must contain gameplay_plan")
    recommendations = response.get("recommended_script_ids", [])
    new_scripts = response.get("new_scripts", [])
    findings = response["findings"]
    objective_indicators = validate_objective_indicators(
        response.get("objective_indicators", []))
    rejected_measurement_fields: list[dict[str, Any]] = []
    score = response.get("score")
    if score is not None and not _is_number(score):
        rejected_measurement_fields.append({"field": "score", "item": "value",
            "reason": "expected a finite number or null"})
        score = None

    raw_indicator_values = response.get("indicator_values", [])
    indicator_values: list[dict[str, Any]] = []
    if not isinstance(raw_indicator_values, list):
        rejected_measurement_fields.append({"field": "indicator_values", "item": "all",
            "reason": "expected an array"})
    else:
        seen_indicator_names: set[str] = set()
        for index, item in enumerate(raw_indicator_values[:24]):
            if not isinstance(item, Mapping):
                rejected_measurement_fields.append({"field": "indicator_values",
                    "item": index, "reason": "expected an object"})
                continue
            name, value, maximum = item.get("name"), item.get("value"), item.get("max_value")
            if not isinstance(name, str) or not name.strip() or len(name) > 80:
                rejected_measurement_fields.append({"field": "indicator_values",
                    "item": index, "reason": "name must be a non-empty string of at most 80 characters"})
                continue
            if ((value is not None and not _is_number(value)) or
                    (maximum is not None and not _is_number(maximum))):
                rejected_measurement_fields.append({"field": "indicator_values",
                    "item": index, "reason": "value and max_value must be finite numbers or null"})
                continue
            key = name.strip().casefold()
            if key in seen_indicator_names:
                rejected_measurement_fields.append({"field": "indicator_values",
                    "item": index, "reason": "duplicate indicator name"})
                continue
            seen_indicator_names.add(key)
            indicator_values.append({"name": name.strip(), "value": value,
                "max_value": maximum})
        if len(raw_indicator_values) > 24:
            rejected_measurement_fields.append({"field": "indicator_values",
                "item": "tail", "reason": "indicator_values may contain at most 24 entries"})

    raw_gameplay_failures = response.get("gameplay_failures", [])
    gameplay_failures: list[str] = []
    if not isinstance(raw_gameplay_failures, list):
        rejected_measurement_fields.append({"field": "gameplay_failures", "item": "all",
            "reason": "expected an array"})
    else:
        for index, item in enumerate(raw_gameplay_failures[:12]):
            if not isinstance(item, str) or not item.strip():
                rejected_measurement_fields.append({"field": "gameplay_failures",
                    "item": index, "reason": "expected a non-empty string"})
                continue
            gameplay_failures.append(item.strip()[:240])
        if len(raw_gameplay_failures) > 12:
            rejected_measurement_fields.append({"field": "gameplay_failures",
                "item": "tail", "reason": "gameplay_failures may contain at most 12 entries"})
    gameplay_plan = response.get("gameplay_plan", "")
    if (not isinstance(gameplay_plan, str) or len(gameplay_plan) > 700 or
            len(gameplay_plan.split()) > MAX_GAMEPLAY_PLAN_WORDS):
        raise ValueError("gameplay_plan must be a string of at most 50 words")
    required_capabilities = _validate_plan_categories(
        response.get("required_capabilities", []), SCRIPT_CAPABILITIES,
        "required_capabilities")
    preferred_target_types = _validate_plan_categories(
        response.get("preferred_target_types", []), SCRIPT_TARGET_TYPES,
        "preferred_target_types")
    # Memory is committed by the response coordinator independently of action
    # validation. Keep the raw value there so a malformed memory batch cannot
    # reject otherwise valid script proposals here.
    raw_memory_updates = response.get("memory_updates", [])
    memory_updates, rejected_memory_updates = _isolate_memory_updates(raw_memory_updates)
    recovery_action = validate_recovery_action(response.get("recovery_action"))
    target = validate_target_contract(response.get("target")) if target_mode else None
    if (not isinstance(recommendations, list) or any(not isinstance(item, str) or not item
            for item in recommendations) or len(set(recommendations)) != len(recommendations)):
        raise ValueError("recommended_script_ids must be unique non-empty strings")
    if not isinstance(new_scripts, list) or not isinstance(findings, str):
        raise ValueError("new_scripts must be an array and findings must be a string")
    if len(recommendations) > 5:
        raise ValueError("recommended_script_ids may contain at most 5 existing gameplay scripts")
    if (not isinstance(max_new_scripts, int) or isinstance(max_new_scripts, bool) or
            max_new_scripts < 0 or not isinstance(max_findings_words, int) or
            isinstance(max_findings_words, bool) or max_findings_words < 0 or
            max_findings_words > MAX_STRATEGIC_FINDINGS_WORDS):
        raise ValueError("strategic response limits must be non-negative integers with findings <= 300")
    if len(new_scripts) > max_new_scripts:
        raise ValueError(f"new_scripts may contain at most {max_new_scripts} new scripts")
    if len(findings.split()) > max_findings_words:
        has_structured_spatial = re.search(
            r"(?im)^\s*SPATIAL:\s*target=[^;]+;\s*coordinates=\([^\n]+\);\s*"
            r"persistence=(?:moving|persistent);\s*evidence=\S.*$", findings)
        if has_structured_spatial:
            findings = _limit_findings_preserving_spatial_records(findings,
                max_findings_words)
        else:
            raise ValueError(f"findings may contain at most {max_findings_words} words")
    registered, rejected = [], {}
    renamed_script_ids: dict[str, str] = {}
    deduplicated_script_ids: dict[str, str] = {}
    normalized_forbidden = {normalize_key(str(key)) for key in forbidden_keys}
    response_ids: set[str] = set()
    for index, candidate in enumerate(new_scripts):
        candidate_id = (str(candidate.get("script_id", f"<item-{index}>"))
                        if isinstance(candidate, Mapping) else f"<item-{index}>")
        try:
            if isinstance(candidate, Mapping) and isinstance(candidate.get("steps"), list) and len(
                    candidate["steps"]) > 4:
                raise ValueError("script may contain at most 4 steps")
            valid = validate_script(candidate, allowed_keys=library.allowed_keys,
                                    allow_mouse=library.allow_mouse)
            candidate_id = valid["script_id"]
            planned_directions = _planned_direction_sequence(gameplay_plan)
            if _conflicts_with_plan(valid, planned_directions):
                raise ValueError("script conflicts with explicit gameplay-plan direction")
            if normalized_forbidden and any(
                    normalize_key(str(key)) in normalized_forbidden
                    for step in valid["steps"] for key in step["keys"]):
                raise ValueError("gameplay script uses an engine-declared lifecycle key")
            if candidate_id in response_ids:
                raise ValueError(f"duplicate script_id in response: {candidate_id}")
            response_ids.add(candidate_id)
            equivalent_id = next((script_id for script_id, stored in library.scripts.items()
                if _same_executable_steps(stored.get("steps", []), valid["steps"])), None)
            if equivalent_id is not None and equivalent_id != candidate_id:
                deduplicated_script_ids[candidate_id] = equivalent_id
                continue
            if candidate_id in library.scripts:
                # Some models put an existing script under new_scripts instead
                # of recommended_script_ids. Treat an exact replay of the
                # stored executable steps as a recommendation. If a model
                # reuses an existing ID for different valid steps, preserve the
                # original and assign the new variant a stable content ID.
                if _same_executable_steps(library.scripts[candidate_id].get("steps", []),
                                          valid["steps"]):
                    continue
                digest = hashlib.sha256(json.dumps(valid["steps"], sort_keys=True,
                    separators=(",", ":")).encode("utf-8")).hexdigest()
                variant_id = None
                for digest_length in (10, 16, 24, 32, 64):
                    suffix = f"-{digest[:digest_length]}"
                    candidate_variant_id = f"{candidate_id[:128 - len(suffix)]}{suffix}"
                    existing_variant = library.scripts.get(candidate_variant_id)
                    if existing_variant is None:
                        variant_id = candidate_variant_id
                        break
                    if _same_executable_steps(existing_variant.get("steps", []),
                                              valid["steps"]):
                        variant_id = candidate_variant_id
                        break
                if variant_id is None:
                    raise ValueError(f"could not assign a unique script_id for {candidate_id}")
                renamed_script_ids[candidate_id] = variant_id
                candidate_id = variant_id
                valid["script_id"] = variant_id
                if candidate_id in library.scripts:
                    continue
            library.scripts[candidate_id] = valid
            registered.append(valid)
        except (ValueError, TypeError) as exc:
            rejected[candidate_id] = str(exc)
    recommendation_aliases = {**deduplicated_script_ids, **renamed_script_ids}
    valid_recommendations = []
    rejected_recommendations = []
    planned_directions = _planned_direction_sequence(gameplay_plan)
    for requested_id in recommendations:
        resolved_id = recommendation_aliases.get(requested_id, requested_id)
        if resolved_id in library.scripts and not _conflicts_with_plan(
                library.scripts[resolved_id], planned_directions):
            if resolved_id not in valid_recommendations:
                valid_recommendations.append(resolved_id)
        else:
            rejected_recommendations.append(requested_id)
    return ResponseValidation(valid_recommendations, registered, rejected,
        rejected_recommendations, findings, objective_indicators,
        score=score, indicator_values=indicator_values,
        gameplay_failures=gameplay_failures,
        rejected_measurement_fields=rejected_measurement_fields,
        recovery_action=recovery_action, renamed_script_ids=renamed_script_ids,
        deduplicated_script_ids=deduplicated_script_ids, gameplay_plan=gameplay_plan,
        required_capabilities=required_capabilities,
        preferred_target_types=preferred_target_types,
        memory_updates=memory_updates, rejected_memory_updates=rejected_memory_updates,
        ignored_response_fields=ignored_response_fields,
        ignored_response_field_count=ignored_response_field_count, target=target)


def validate_target_contract(value: Any) -> dict[str, Any] | None:
    """Validate and normalize one V7 visual objective; null clears the target."""
    if value is None:
        return None
    if not isinstance(value, Mapping) or set(value) != {
            "target_id", "target_description", "target_type", "visual_attributes",
            "objective", "priority", "rationale"}:
        raise ValueError("target must be null or contain the complete target contract")
    result = dict(value)
    for key, maximum in (("target_id", 128), ("target_description", 300),
                         ("target_type", 64), ("objective", 200), ("rationale", 300)):
        item = result[key]
        if not isinstance(item, str) or not item.strip() or len(item) > maximum:
            raise ValueError(f"target.{key} must be a non-empty string of at most {maximum} characters")
        result[key] = item.strip()
    priority = result["priority"]
    if not _is_number(priority) or not 0 <= float(priority) <= 1:
        raise ValueError("target.priority must be between 0 and 1")
    attributes = result["visual_attributes"]
    allowed = {"colour", "shape", "appearance"}
    if not isinstance(attributes, Mapping) or set(attributes) - allowed:
        raise ValueError("target.visual_attributes contains unsupported fields")
    normalized = {}
    for key, item in attributes.items():
        maximum = {"colour": 80, "shape": 80, "appearance": 160}[key]
        if not isinstance(item, str) or not item.strip() or len(item) > maximum:
            raise ValueError(f"target.visual_attributes.{key} is invalid")
        normalized[key] = item.strip()
    if not normalized:
        raise ValueError("target.visual_attributes must identify a visible characteristic")
    result["visual_attributes"] = normalized
    result["priority"] = float(priority)
    return result


def _validate_plan_categories(value: Any, allowed: tuple[str, ...], name: str) -> list[str]:
    if (not isinstance(value, list) or len(value) > len(allowed) or
            any(not isinstance(item, str) or item not in allowed for item in value) or
            len(value) != len(set(value))):
        raise ValueError(f"{name} must contain unique supported values")
    return list(value)


def _isolate_memory_updates(value: Any) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Drop malformed memory operations without rejecting gameplay proposals."""
    if not isinstance(value, list):
        return [], [{"index": 0, "reason": "memory_updates must be an array"}]
    accepted, rejected = [], []
    allowed = {
        "ADD": {"op", "id", "category", "content"},
        "UPDATE": {"op", "entry_id", "category", "content"},
        "REMOVE": {"op", "entry_id"},
        "MERGE": {"op", "entry_ids", "id", "category", "content"},
    }
    for index, operation in enumerate(value):
        try:
            if not isinstance(operation, Mapping):
                raise ValueError("operation must be an object")
            name = str(operation.get("op", "")).upper()
            if name not in allowed:
                raise ValueError("unsupported memory operation")
            required = {"ADD": allowed["ADD"], "UPDATE": {"op", "entry_id"},
                "REMOVE": allowed["REMOVE"], "MERGE": allowed["MERGE"]}[name]
            if not required <= set(operation) or set(operation) - allowed[name]:
                raise ValueError("operation fields do not match its schema")
            if name == "UPDATE" and not ({"category", "content"} & set(operation)):
                raise ValueError("UPDATE requires category or content")
            if name == "MERGE" and (not isinstance(operation["entry_ids"], list) or
                    not operation["entry_ids"] or any(not isinstance(item, str) or not item
                        for item in operation["entry_ids"])):
                raise ValueError("entry_ids must contain non-empty strings")
            if name in {"ADD", "MERGE"} and any(not isinstance(operation[key], str) or
                    not operation[key].strip() for key in ("id", "category", "content")):
                raise ValueError("id, category and content must be non-empty strings")
            if name == "UPDATE" and (not isinstance(operation["entry_id"], str) or
                    not operation["entry_id"] or not isinstance(operation["content"], str) or
                    ("category" in operation and not isinstance(operation["category"], str))):
                raise ValueError("entry_id and content must be valid strings")
            if name == "REMOVE" and (not isinstance(operation["entry_id"], str) or
                    not operation["entry_id"]):
                raise ValueError("entry_id must be a non-empty string")
            accepted.append(dict(operation, op=name))
        except (TypeError, ValueError) as exc:
            rejected.append({"index": index, "reason": str(exc)[:240]})
    return accepted, rejected


def validate_recovery_action(value: Any) -> dict[str, Any] | None:
    """Validate response shape; StartRestart applies live screen grounding."""
    if value is None:
        return None
    if not isinstance(value, Mapping):
        raise ValueError("recovery_action must be an object")
    if set(value) == {"key"} and isinstance(value["key"], str) and value["key"].strip():
        return {"key": value["key"].strip()}
    coordinates = value.get("click_coordinates")
    if (set(value) == {"click_coordinates"} and isinstance(coordinates, (list, tuple)) and
            len(coordinates) == 2 and all(_is_number(item) and 0 <= float(item) <= 1
                                          for item in coordinates)):
        return {"click_coordinates": [float(coordinates[0]), float(coordinates[1])]}
    raise ValueError("recovery_action must contain one supported key or normalized click_coordinates")


def validate_objective_indicators(value: Any) -> list[dict[str, Any]]:
    """Validate model-proposed normalized HUD regions and keep one per name."""
    if not isinstance(value, list) or len(value) > 24:
        raise ValueError("objective indicators must be an array of at most 24 regions")
    normalized: dict[str, dict[str, Any]] = {}
    for index, region in enumerate(value):
        if (not isinstance(region, Mapping) or
                not {"name", "kind", "bbox_normalized"}.issubset(region) or
                set(region) - {"name", "kind", "bbox_normalized", "reward_semantics"}):
            raise ValueError(f"objective indicator {index} has an invalid shape")
        name = region["name"].strip() if isinstance(region["name"], str) else ""
        kind = region["kind"]
        box = region["bbox_normalized"]
        if (not name or len(name) > 80 or not isinstance(kind, str) or
                kind not in {"score", "resource"} or
                not isinstance(box, (list, tuple)) or len(box) != 4 or
                any(not _is_number(item) or not 0 <= float(item) <= 1 for item in box)):
            raise ValueError(f"objective indicator {index} has an invalid name, kind, or normalized bbox")
        x0, y0, x1, y1 = map(float, box)
        if x1 <= x0 or y1 <= y0:
            raise ValueError(f"objective indicator {index} has a zero-area normalized bbox")
        if kind == "score" and _NON_SCORE_INDICATOR_NAME.search(name):
            # A language model can confuse objective health with score. Keep
            # the region available to health/resource extraction, but never
            # let it become the cumulative score input.
            kind = "resource"
        semantics = region.get("reward_semantics")
        if semantics is None:
            # Existing indicator definitions are upgraded conservatively.
            semantics = {"direction": "increase"}
        if (not isinstance(semantics, Mapping) or
                set(semantics) - {"direction", "target_range", "group"} or
                semantics.get("direction") not in {
                    "increase", "decrease", "maintain", "target_range"}):
            raise ValueError(f"objective indicator {index} has invalid reward semantics")
        direction = semantics["direction"]
        target_range = semantics.get("target_range")
        group = semantics.get("group")
        if direction == "target_range":
            if (not isinstance(target_range, (list, tuple)) or len(target_range) != 2 or
                    not all(_is_number(item) for item in target_range) or
                    float(target_range[0]) > float(target_range[1])):
                raise ValueError(f"objective indicator {index} needs an ordered target_range")
        elif target_range is not None:
            raise ValueError(f"objective indicator {index} target_range requires that direction")
        if group is not None and (not isinstance(group, str) or not group.strip() or len(group) > 40):
            raise ValueError(f"objective indicator {index} has an invalid reward group")
        normalized_semantics = {"direction": direction}
        if target_range is not None:
            normalized_semantics["target_range"] = [float(target_range[0]),
                float(target_range[1])]
        if group is not None:
            normalized_semantics["group"] = group.strip()
        normalized[name.casefold()] = {"name": name, "kind": kind,
            "bbox_normalized": [x0, y0, x1, y1],
            "reward_semantics": normalized_semantics}
    return list(normalized.values())


def merge_objective_indicators(existing: Any, discovered: Any) -> list[dict[str, Any]]:
    """Merge named regions, prefer fresh definitions and stay within the tool limit."""
    merged: dict[str, dict[str, Any]] = {}
    prior = validate_objective_indicators(existing)
    fresh = validate_objective_indicators(discovered)
    fresh_names = {region["name"].casefold() for region in fresh}
    for region in (*prior, *fresh):
        merged[region["name"].casefold()] = region
    # Keep scoring and resource evidence before less useful overflow entries;
    # fresh definitions win among indicators with equal reward semantics.
    priority = {"score": 0, "resource": 1}
    rows = sorted(merged.values(), key=lambda item: (
        priority.get(item["kind"], 2), item["name"].casefold() not in fresh_names))
    return rows[:24]


class ScriptPriorityQueue:
    """FIFO queue for applicable recommendations awaiting an execution opportunity."""

    def __init__(self):
        self._items: deque[str] = deque()

    def replace(self, script_ids: list[str]) -> None:
        self._items = deque(dict.fromkeys(str(script_id) for script_id in script_ids))

    def pop_next(self) -> str | None:
        return self._items.popleft() if self._items else None

    def __bool__(self) -> bool:
        return bool(self._items)

    def __iter__(self):
        return iter(self._items)


def cpu_arm_script_id(arm: tuple[Any, ...]) -> str:
    digest = hashlib.sha1(repr(arm).encode("utf-8")).hexdigest()[:12]
    return f"cpu-{arm[0]}-{digest}"


def cpu_arm_to_script(arm: tuple[Any, ...]) -> dict[str, Any]:
    kind = str(arm[0])
    keys: list[str] = []
    buttons: list[str] = []
    position = None
    if kind == "keys":
        keys = [str(key) for key in arm[1]]
    elif kind in {"click", "fire", "firekey"}:
        position = [float(arm[1][0]), float(arm[1][1])]
        buttons = [str(arm[2])] if len(arm) > 2 else ["left"]
        if kind == "firekey":
            keys = [str(arm[1][2])]
    step = {"keys": keys, "mouse_buttons": buttons, "mouse_position": position,
            "wheel": 0, "duration_ms": 200 if kind != "click" else 50}
    return {"script_id": cpu_arm_script_id(arm), "steps": [step]}


def script_step_to_action(step: Mapping[str, Any], *, viewport: tuple[int, int]) -> dict[str, Any]:
    width, height = viewport
    position = step.get("mouse_position")
    native = {"keys": list(step.get("keys", ())),
        "buttons": list(step.get("mouse_buttons", ())), "wheel": int(step.get("wheel", 0)),
        "duration_ms": int(step["duration_ms"])}
    endpoint = None
    if position is not None:
        endpoint = (min(width - 1, max(0, round(float(position[0]) * width))),
                    min(height - 1, max(0, round(float(position[1]) * height))))
        native.update(x=endpoint[0], y=endpoint[1])
    action = {"action": "gamescaling_chunk", "steps": [native],
        "release_at_end": False, "gamescaling_native": True}
    if endpoint is not None:
        action["mouse_endpoint"] = endpoint
    return action


def action_to_script(action: Mapping[str, Any], *, script_id: str,
                     viewport: tuple[int, int]) -> dict[str, Any] | None:
    """Translate a NotebookExplorer action to the canonical library contract."""
    kind = str(action.get("action", ""))
    if kind == "wait":
        step = {"keys": [], "mouse_buttons": [], "mouse_position": None, "wheel": 0,
                "duration_ms": max(1, round(float(action.get("duration", 0.2)) * 1000))}
    elif kind in {"press_key", "press_keys", "set_keys"}:
        keys = ([action["key"]] if kind == "press_key" else action.get("keys", ()))
        if isinstance(keys, str):
            keys = [keys]
        step = {"keys": list(keys), "mouse_buttons": [], "mouse_position": None, "wheel": 0,
                "duration_ms": max(1, round(float(action.get("duration", 0.2)) * 1000))}
    elif kind in {"click", "click_hold"}:
        width, height = viewport
        step = {"keys": [], "mouse_buttons": [str(action.get("button") or "left")],
            "mouse_position": [float(action.get("x", width / 2)) / max(1, width),
                               float(action.get("y", height / 2)) / max(1, height)],
            "wheel": 0, "duration_ms": max(1, round(float(action.get("duration", 0.05)) * 1000))}
    elif kind == "gamescaling_chunk":
        width, height = viewport
        steps = []
        for item in action.get("steps", ()):
            point = None
            if _is_number(item.get("x")) and _is_number(item.get("y")):
                point = [float(item["x"]) / max(1, width), float(item["y"]) / max(1, height)]
            steps.append({"keys": list(item.get("keys", ())),
                "mouse_buttons": list(item.get("buttons", ())), "mouse_position": point,
                "wheel": int(item.get("wheel", 0)),
                "duration_ms": int(item.get("duration_ms", 33))})
        return {"script_id": script_id, "steps": steps} if steps else None
    else:
        return None
    return {"script_id": script_id, "steps": [step]}
