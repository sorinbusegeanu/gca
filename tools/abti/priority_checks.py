"""Evidence rules for the restored ABTI checks."""
import json
import math
from collections import defaultdict
from pathlib import Path

from harnesses.lifecycle import _dispatch_matches
from harnesses.macros import MAX_MACRO_HORIZON_S


def _number(value):
    return type(value) in (float, int) and math.isfinite(value)


def priority_evidence(events):
    """Yield check IDs with evidence scored as valid, invalid, or unavailable."""
    observations = {}
    dispatches = defaultdict(list)
    for event in events:
        row = event.get("payload") or {}
        episode = event.get("episode_id")
        if event.get("event_type") == "observation.available":
            for key in ("observation_id", "step"):
                if row.get(key) is not None:
                    observations[episode, key, row[key]] = row
        if event.get("event_type") == "input.dispatched":
            for ident in {row.get("execution_id"), row.get("parent_execution_id")} - {None}:
                dispatches[episode, ident].append(row)

    seen_rejections = set()
    for event in events:
        row = event.get("payload") or {}
        episode = event.get("episode_id")
        kind = event.get("event_type")
        if kind == "agent.decision" and row.get("decision_started_monotonic_s") is not None:
            obs = observations.get((episode, "observation_id", row.get("observation_id")))
            if obs is None and row.get("step") is not None:
                obs = observations.get((episode, "step", row["step"]))
            capture = (obs or {}).get("capture_completed_monotonic_s")
            start = row["decision_started_monotonic_s"]
            yield "F2-02", event, (0 <= start - capture <= 0.2 + 1e-6
                                   if _number(start) and _number(capture) else None)
            for rejection in (row.get("hybrid") or {}).get("action_rejections", ()):
                key = (episode, *(rejection.get(k) for k in ("execution_id", "observation_id", "cue_id")))
                if key in seen_rejections:
                    continue
                seen_rejections.add(key)
                matching = dispatches[episode, rejection.get("execution_id")]
                source = observations.get((episode, "observation_id", rejection.get("observation_id")), {})
                capture = source.get("capture_started_monotonic_s")
                causal_inputs = [item for item in matching
                                 if _number(item.get("input_dispatch_monotonic_s"))]
                certainty = rejection.get("certainty")
                yield "F9-04", event, (rejection.get("confirmed") is True and _number(certainty)
                    and 0.75 <= certainty <= 1 and any(
                        0 <= capture - item["input_dispatch_monotonic_s"] <= 2
                        and (not item.get("source_scene_id") or
                             item["source_scene_id"] == rejection.get("scene_id"))
                        and (not rejection.get("candidate_id") or
                             item.get("candidate_id") == rejection["candidate_id"])
                        for item in causal_inputs)
                    if _number(capture) and causal_inputs else None)
        if kind == "macro.lifecycle" and row.get("status") == "started":
            duration = row.get("duration_s")
            limit = row.get("max_horizon_s", MAX_MACRO_HORIZON_S)
            actions = row.get("actions")
            steps = [step for action in actions
                     for step in (action.get("steps", ()) if action.get("action") == "key_chunk"
                                  else [action]) if isinstance(step, dict)] if isinstance(actions, list) and all(
                                      isinstance(action, dict) for action in actions) else []
            durations = [step.get("duration", 0) for step in steps]
            yield "F6-03", event, (0 <= duration <= limit + 1e-6
                and all(_number(value) and value >= 0 for value in durations)
                and abs(sum(durations) - duration) <= 1e-6
                if _number(duration) and _number(limit) and steps else None)
        if kind in {"proposal.lifecycle", "macro.lifecycle", "controller.lifecycle"}:
            state = row.get("state", row.get("status"))
            expected_state = {"proposal.lifecycle": "accepted", "macro.lifecycle": "started",
                              "controller.lifecycle": "activated"}[kind]
            if state == expected_state:
                age, limit = row.get("age_s"), row.get("max_age_s")
                yield "F5-03", event, (0 <= age <= limit
                                       if _number(age) and _number(limit) else None)
        if kind == "action.execution" and row.get("state") == "completed":
            action = row.get("action") or {}
            if isinstance(action, dict) and action.get("action") in {
                "press_key", "press_keys", "click", "click_hold", "mouse_move",
            }:
                inputs = dispatches[episode, row.get("execution_id")]
                yield "F7-07", event, (any(_dispatch_matches(action, item) for item in inputs)
                                       if inputs else None)


# Exact mappings describe the original requirement. Partial mappings expose
# related evidence without claiming the broader requirement was verified.
COVERED = {
    "F1-01": "F1-01", "F2-01": "F2-01", "M-05": "M-05",
    "B-01": "B-01", "B-02": "B-02", "B-03": "B-01", "B-04": "B-03", "B-06": "B-04",
    "T-01": "T-01", "T-02": "T-02", "T-03": "T-02", "T-06": "R-07",
    "F7-02": "R-04", "F7-03": "R-01", "F7-04": "R-02", "F7-05": "R-03",
}
PARTIAL = {
    "F6-04": "F6-04",
    "B-05": "B-03", "T-07": "T-03", "T-08": "R-12", "M-01": "R-07",
    "M-02": "R-06", "M-04": "R-06", "F2-02": "F2-02", "F5-03": "F5-03",
    "F6-03": "F6-03", "F6-05": "R-07", "F7-01": "R-04", "F7-06": "R-08",
    "F7-07": "F7-07", "F7-08": "R-07", "F7-09": "R-08", "F9-04": "F9-04",
}


def original_coverage(checks):
    definitions = json.loads(Path(__file__).with_name("original_checklist.json").read_text())
    outcomes = {row["check_id"]: row["status"] for row in checks}
    rows = []
    for ident, description in definitions.items():
        mapped = COVERED.get(ident) or PARTIAL.get(ident)
        outcome = outcomes.get(mapped)
        if outcome == "INSUFFICIENT_EVIDENCE":
            coverage = "Missing evidence"
        elif outcome == "NOT_APPLICABLE":
            coverage = "Not applicable"
        elif outcome is None:
            coverage = "Unimplemented"
        else:
            coverage = "Covered" if ident in COVERED else "Partial"
        rows.append(dict(check_id=ident, description=description, coverage=coverage,
                         mapped_check=mapped, result=outcome))
    return rows
