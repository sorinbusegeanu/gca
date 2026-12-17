"""Deterministic, trace-backed attribution of GCA component contributions.

This module deliberately treats unlinked outcomes as inconclusive. Evaluator
score samples are summarized for analysis but are never considered agent input.
"""

from __future__ import annotations

import math
import statistics
from collections import Counter, defaultdict
from typing import Any


COMPONENTS = ("cpu", "tactical_llm", "strategic_llm")
QUALITY = ("effective", "ineffective", "erroneous", "inconclusive")
POSITIVE_EFFECTS = {
    "objective_progress", "progress", "beneficial", "effective",
    "expected_effect_achieved", "target_reached", "success",
}
NEGATIVE_EFFECTS = {
    "no_progress", "stagnant", "ineffective", "rejection", "rejected",
    "stagnation", "sustained_stagnation", "negative_progress", "failed",
    "invalid", "error",
}

ERRONEOUS_REJECTION_MARKERS = (
    "invalid", "not_found", "unknown_candidate", "stale", "expired",
    "inapplicable", "coordinate_validation_failed", "validation_failed",
)


def _payload(event: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(event, dict):
        return {}
    value = event.get("payload")
    return value if isinstance(value, dict) else {}


def _correlations(event: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(event, dict):
        return {}
    value = event.get("correlations")
    return value if isinstance(value, dict) else {}


def _id(event: dict[str, Any], payload_key: str, correlation_key: str | None = None) -> str | None:
    value = _payload(event).get(payload_key)
    if value is None:
        value = _correlations(event).get(correlation_key or payload_key)
    return str(value) if value not in (None, "") else None


def _time(event: dict[str, Any]) -> float | None:
    value = event.get("elapsed_gameplay_s")
    if value is None:
        value = _payload(event).get("elapsed_s")
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) and number >= 0 else None


def _ref(event: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(event, dict):
        return {}
    return {key: event.get(key) for key in (
        "event_id", "sequence", "event_type", "elapsed_gameplay_s")
        if event.get(key) is not None}


def _p95(values: list[float]) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    return ordered[max(0, math.ceil(.95 * len(ordered)) - 1)]


def _latency_summary(values: list[float]) -> dict[str, Any]:
    return {"n": len(values), "mean_s": statistics.fmean(values) if values else None,
            "p95_s": _p95(values)}


def _quality_summary(records: list[dict[str, Any]]) -> dict[str, Any]:
    counts = Counter(row.get("classification", "inconclusive") for row in records)
    total = len(records)
    return {**{label: counts.get(label, 0) for label in QUALITY},
            "total": total,
            "percentages": {label: round(100 * counts.get(label, 0) / total, 2) if total else None
                            for label in QUALITY}}


def _effect_classification(trial: dict[str, Any] | None,
                           rewards: list[dict[str, Any]],
                           execution_errors: list[dict[str, Any]],
                           observed_effects: list[dict[str, Any]] | None = None
                           ) -> tuple[str, str, list[dict[str, Any]]]:
    observed_effects = observed_effects or []
    evidence = [_ref(event) for event in (*rewards, *execution_errors, *observed_effects)]
    if execution_errors:
        return "erroneous", "execution or input dispatch explicitly failed", evidence
    for reward in rewards:
        payload = _payload(reward)
        classification = str(payload.get("classification", "")).casefold()
        amount = payload.get("reward")
        if classification in {"beneficial", "positive", "progress"} or (
                isinstance(amount, (int, float)) and amount > 0):
            return "effective", "positive objective reward is explicitly attributed", evidence
        if classification in {"detrimental", "negative", "regression"} or (
                isinstance(amount, (int, float)) and amount < 0):
            return "ineffective", "negative objective reward is explicitly attributed", evidence
    for effect in observed_effects:
        payload = _payload(effect)
        classification = str(payload.get("classification") or payload.get("effect") or
                              payload.get("observed_effect") or "").casefold()
        if classification in POSITIVE_EFFECTS or classification in {"positive", "beneficial"}:
            return "effective", f"observed action effect records `{classification}`", evidence
        if classification in NEGATIVE_EFFECTS or classification in {"negative", "detrimental"}:
            return "ineffective", f"observed action effect records `{classification}`", evidence
        if classification in {"invalid_action", "constraint_violation", "dispatch_error"}:
            return "erroneous", f"observed action effect records `{classification}`", evidence
    if trial is not None:
        payload = _payload(trial)
        effect = str(payload.get("observed_effect") or "").casefold()
        reason = str(payload.get("termination_reason") or payload.get("completion_reason") or "").casefold()
        evidence.append(_ref(trial))
        if effect in POSITIVE_EFFECTS or reason in POSITIVE_EFFECTS:
            return "effective", f"action trial records observed effect `{effect or reason}`", evidence
        if effect in NEGATIVE_EFFECTS or reason in NEGATIVE_EFFECTS:
            return "ineffective", f"action trial records observed effect `{effect or reason}`", evidence
        if effect in {"invalid_action", "constraint_violation", "dispatch_error"} or reason in {
                "invalid_action", "constraint_violation", "dispatch_error"}:
            return "erroneous", f"action trial records `{effect or reason}`", evidence
    return "inconclusive", "no attributable action-effect or objective-progress evidence", evidence


def _episode_analysis(episode_id: str, events: list[dict[str, Any]]) -> dict[str, Any]:
    events = sorted(events, key=lambda row: (row.get("sequence", 0), _time(row) or 0.0))
    game_id = next((str(row.get("game_id")) for row in events if row.get("game_id")), "unknown")
    types = [str(row.get("event_type", "")) for row in events]
    duration = max((_time(row) or 0.0 for row in events), default=0.0)
    by_request: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_observation: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_trial: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_candidate: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for event in events:
        for key in ("request_id", "observation_id", "trial_id", "candidate_id"):
            value = _id(event, key)
            if value:
                {"request_id": by_request, "observation_id": by_observation,
                 "trial_id": by_trial, "candidate_id": by_candidate}[key][value].append(event)

    score_rows = []
    for event in events:
        if event.get("event_type") != "evaluator.score":
            continue
        payload = _payload(event)
        reading = payload.get("reading") if isinstance(payload.get("reading"), dict) else {}
        value = reading.get("current_value", reading.get("value", payload.get("current_score", payload.get("score"))))
        best = reading.get("best_value", payload.get("best", value))
        if isinstance(value, (int, float)) and math.isfinite(float(value)):
            score_rows.append({"time_s": _time(event), "score": value,
                               "best_score": best, "normalized_score": payload.get("normalized_score", payload.get("score")),
                               "event_id": event.get("event_id"),
                               "sequence": event.get("sequence"),
                               "source": "evaluator_only"})
    score_rows.sort(key=lambda row: (row["time_s"] if row["time_s"] is not None else -1,
                                     row["sequence"] or 0))
    previous = None
    for row in score_rows:
        row["delta"] = None if previous is None else row["score"] - previous
        previous = row["score"]

    trial_terminals: dict[str, dict[str, Any]] = {}
    for event in events:
        if event.get("event_type") != "learning.action_trial":
            continue
        payload = _payload(event)
        trial_id = _id(event, "trial_id")
        if trial_id and payload.get("event") in {"completed", "ended", "interrupted", "failed"}:
            trial_terminals[trial_id] = event

    validation_failures: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for event in events:
        if event.get("event_type") not in {"capability.validation_failed", "capability.component_validation_failed"}:
            continue
        request_id = _id(event, "request_id")
        if request_id:
            validation_failures[request_id].append(event)

    execution_events: dict[str, dict[str, Any]] = {}
    for event in events:
        if event.get("event_type") in {"action.execution_feedback", "action.execution"}:
            execution_id = _id(event, "execution_id")
            if execution_id:
                prior = execution_events.get(execution_id)
                if prior is None or event.get("event_type") == "action.execution_feedback":
                    execution_events[execution_id] = event

    reward_events = [event for event in events if event.get("event_type") in {
        "reward.objective_event", "learning.objective_reward"}]
    observed_effect_events = []
    for decision_event in events:
        payload = _payload(decision_event)
        hybrid = payload.get("hybrid") if isinstance(payload.get("hybrid"), dict) else {}
        effects = hybrid.get("action_effects")
        if not isinstance(effects, list):
            continue
        for index, effect in enumerate(effects):
            if not isinstance(effect, dict):
                continue
            observed_effect_events.append({
                "event_id": str(effect.get("effect_id") or
                    f"{decision_event.get('event_id')}:action-effect:{index}"),
                "sequence": decision_event.get("sequence"),
                "event_type": "action.effect_observed",
                "elapsed_gameplay_s": _time(decision_event),
                "payload": effect,
                "correlations": {key: effect.get(key) for key in
                    ("candidate_id", "trial_id", "execution_id") if effect.get(key)},
            })
    decisions: list[dict[str, Any]] = []
    cpu_records: list[dict[str, Any]] = []
    tactical_records: list[dict[str, Any]] = []
    strategic_records: list[dict[str, Any]] = []

    def linked_outcome(candidate_id: str | None, trial_id: str | None,
                       event_time: float | None) -> tuple[str, str, list[dict[str, Any]]]:
        trial = trial_terminals.get(trial_id or "")
        if trial is None and candidate_id:
            possible = [row for row in by_candidate.get(candidate_id, [])
                        if row.get("event_type") == "learning.action_trial"
                        and _payload(row).get("event") in {"completed", "ended", "interrupted", "failed"}
                        and (event_time is None or (_time(row) or 0) >= event_time)]
            trial = possible[0] if len(possible) == 1 else None
        rewards = []
        observed_effects = []
        ids = {trial_id, candidate_id}
        if trial is not None:
            ids.add(_id(trial, "execution_id"))
        for reward in reward_events:
            payload = _payload(reward)
            attributed = set(str(item) for item in payload.get("attributed_trial_ids", ())
                             if item is not None)
            attributed.update(str(item) for item in payload.get("attributed_execution_ids", ())
                              if item is not None)
            attributed.update(str(item) for item in (payload.get("trial_id"), payload.get("execution_id"),
                                                        payload.get("candidate_id")) if item is not None)
            if ids.intersection(attributed):
                rewards.append(reward)
        for effect in observed_effect_events:
            payload = _payload(effect)
            effect_ids = {str(payload[key]) for key in ("trial_id", "execution_id", "candidate_id")
                          if payload.get(key) is not None}
            if ids.intersection(effect_ids):
                observed_effects.append(effect)
        errors = []
        if trial_id:
            for event in by_trial.get(trial_id, []):
                if event.get("event_type") == "action.execution_feedback":
                    state = str(_payload(event).get("state", "")).casefold()
                    if state in {"failed", "error", "rejected", "invalid"}:
                        errors.append(event)
        classification, reason, refs = _effect_classification(trial, rewards, errors, observed_effects)
        return classification, reason, refs

    # CPU/controller action decisions: judge behavior only when a trial or an
    # explicit execution/reward outcome is causally linked to that decision.
    for event in events:
        if event.get("event_type") != "agent.decision":
            continue
        payload = _payload(event)
        hybrid = payload.get("hybrid") if isinstance(payload.get("hybrid"), dict) else {}
        observation_id = _id(event, "observation_id")
        mode = str(payload.get("selected_execution_mode") or hybrid.get("selected_execution_mode") or "unknown")
        candidate_id = str(hybrid.get("selected_candidate_id") or payload.get("candidate_id") or "") or None
        trial_id = str(hybrid.get("selected_trial_id") or payload.get("trial_id") or "") or None
        record = {"component": "cpu", "classification": "inconclusive",
            "reason": "no attributable action-effect or objective-progress evidence",
            "decision_event": _ref(event), "observation_id": observation_id,
            "candidate_id": candidate_id, "trial_id": trial_id, "execution_mode": mode,
            "screenshot_ref": None, "lifecycle_state": None, "objective": None, "evidence": []}
        if observation_id:
            observation = next((item for item in by_observation.get(observation_id, [])
                                if item.get("event_type") == "observation.available"), None)
            if observation:
                record["screenshot_ref"] = _payload(observation).get("screenshot")
                record["evidence"].append(_ref(observation))
        lifecycle = hybrid.get("lifecycle") if isinstance(hybrid.get("lifecycle"), dict) else {}
        record["lifecycle_state"] = lifecycle.get("state")
        record["objective"] = hybrid.get("current_objective") or hybrid.get("objective")
        classification, reason, evidence = linked_outcome(candidate_id, trial_id, _time(event))
        record.update(classification=classification, reason=reason, evidence=evidence or record["evidence"])
        decisions.append(record)
        cpu_candidate_id = str(hybrid.get("cpu_candidate_id") or
            (candidate_id if mode.casefold() in {"cpu", "cpu_explorer", "cpu-explorer"} else "")) or None
        cpu_action = hybrid.get("cpu_action") or (
            hybrid.get("selected_action") if mode.casefold() in {"cpu", "cpu_explorer", "cpu-explorer"}
            else None)
        cpu_trial_id = (trial_id if cpu_candidate_id and cpu_candidate_id == candidate_id and
            mode.casefold() in {"cpu", "cpu_explorer", "cpu-explorer"} else None)
        cpu_classification, cpu_reason, cpu_evidence = linked_outcome(
            cpu_candidate_id, cpu_trial_id, _time(event))
        if cpu_action is not None or cpu_candidate_id:
            cpu_records.append({"component": "cpu", "classification": cpu_classification,
                "reason": cpu_reason, "decision_event": _ref(event),
                "observation_id": observation_id, "candidate_id": cpu_candidate_id,
                "trial_id": cpu_trial_id, "execution_mode": mode,
                "selected_action": cpu_action, "candidate_scores": None,
                "expected_effect": None,
                "accepted": mode.casefold() in {"cpu", "cpu_explorer", "cpu-explorer"},
                "arbitration_resolved": True,
                "evidence": cpu_evidence or record["evidence"]})

    legacy_cpu_records = cpu_records
    # CPU proposal quality is evaluated at its own selection point, before
    # tactical/strategic arbitration. This retains counterfactual CPU decisions.
    cpu_records = []
    final_decisions = {}
    for decision_event in events:
        if decision_event.get("event_type") != "agent.decision":
            continue
        decision_payload = _payload(decision_event)
        hybrid = decision_payload.get("hybrid") if isinstance(decision_payload.get("hybrid"), dict) else {}
        observation_id = _id(decision_event, "observation_id")
        if observation_id:
            final_decisions[observation_id] = {
                "candidate_id": hybrid.get("selected_candidate_id") or decision_payload.get("candidate_id"),
                "mode": decision_payload.get("selected_execution_mode") or hybrid.get("selected_execution_mode"),
            }
    for event in events:
        if event.get("event_type") != "cpu.action_selection":
            continue
        payload = _payload(event)
        candidate_id = str(payload.get("candidate_id") or "") or None
        trial_id = str(payload.get("trial_id") or "") or None
        classification, reason, evidence = linked_outcome(candidate_id, trial_id, _time(event))
        final = final_decisions.get(_id(event, "observation_id"))
        arbitration_resolved = final is not None
        accepted = bool(final and candidate_id and
            str(final.get("candidate_id") or "") == candidate_id and
            str(final.get("mode") or "").casefold() in {"cpu", "cpu_explorer", "cpu-explorer"})
        cpu_records.append({"component": "cpu", "classification": classification,
            "reason": reason, "decision_event": _ref(event),
            "observation_id": _id(event, "observation_id"), "candidate_id": candidate_id,
            "trial_id": trial_id, "selected_action": payload.get("selected_action"),
            "candidate_scores": payload.get("candidate_scores", []),
            "expected_effect": payload.get("expected_effect"),
            "accepted": accepted, "arbitration_resolved": arbitration_resolved,
            "objective": payload.get("objective"), "evidence": evidence or [_ref(event)]})
    if not cpu_records:
        cpu_records = legacy_cpu_records

    # Tactical recommendations are separate decisions from the CPU action
    # they advise. A rejected arbitration is recorded as rejected, not erroneous.
    tactical_requests: dict[str, dict[str, Any]] = {}
    for event in events:
        if event.get("event_type") != "tactical.request":
            continue
        request_id = _id(event, "request_id")
        if request_id and _payload(event).get("state") == "submitted":
            tactical_requests.setdefault(request_id, event)
    tactical_responses = {(_id(event, "request_id") or str(event.get("event_id"))): event
        for event in events if event.get("event_type") == "tactical.response"}
    tactical_recommendations = [event for event in events if event.get("event_type") == "tactical.recommendation"]
    tactical_selections = [event for event in events if event.get("event_type") == "tactical.recommendation_selection"]
    tactical_dispatches = [event for event in events if event.get("event_type") == "tactical.recommendation_dispatch"]
    for recommendation in tactical_recommendations:
        payload = _payload(recommendation)
        request_id = _id(recommendation, "request_id")
        candidate_id = str(payload.get("resolved_candidate_id") or payload.get("candidate_id") or "") or None
        observation_id = _id(recommendation, "observation_id")
        selection = next((row for row in tactical_selections
            if _id(row, "request_id") == request_id and
            _id(row, "candidate_id") == candidate_id and
            _id(row, "observation_id") == observation_id), None)
        dispatch = next((row for row in tactical_dispatches
            if _id(row, "request_id") == request_id and _id(row, "candidate_id") == candidate_id), None)
        trial_id = _id(dispatch, "trial_id") if dispatch else None
        classification, reason, evidence = linked_outcome(candidate_id, trial_id, _time(recommendation))
        response = tactical_responses.get(request_id or "")
        if response is not None:
            validation = _payload(response).get("validation")
            invalid = (validation is False or str(validation).casefold() in {"invalid", "failed"}
                       or bool(validation_failures.get(request_id or "")))
            if invalid:
                classification, reason, evidence = "erroneous", "tactical response failed validation", [
                    _ref(row) for row in validation_failures.get(request_id or "", [response])]
        rejection_reason = ""
        rejection_event = None
        if selection is not None and not bool(_payload(selection).get("selected")):
            rejection_event = selection
            rejected_payload = _payload(selection)
            rejection_reason = str(rejected_payload.get("rejection_reason") or
                rejected_payload.get("arbitration_reason") or rejected_payload.get("reason") or "").strip()
            normalized_rejection = rejection_reason.casefold().replace(" ", "_")
            if any(marker in normalized_rejection for marker in ERRONEOUS_REJECTION_MARKERS):
                classification = "erroneous"
                reason = f"recommendation rejected: {rejection_reason or normalized_rejection}"
                evidence = [_ref(selection), _ref(recommendation)]
            elif classification == "inconclusive":
                # Rejection is an assessment opportunity even without a
                # physical execution. It does not prove the recommendation
                # itself was bad unless arbitration supplies a concrete defect.
                reason = (f"recommendation rejected ({rejection_reason}); not executed, "
                          "so gameplay effectiveness is unobserved" if rejection_reason else
                          "recommendation rejected without an execution outcome")
                evidence = [_ref(selection), _ref(recommendation)]
        tactical_records.append({"component": "tactical_llm", "classification": classification,
            "reason": reason, "request_id": request_id, "observation_id": observation_id,
            "decision_event": _ref(recommendation),
            "candidate_id": candidate_id, "trial_id": trial_id,
            "selected": bool(_payload(selection).get("selected")) if selection else False,
            "decision_changed": bool(_payload(selection).get("changed_cpu_decision")) if selection else False,
            "influenced": bool((_payload(selection).get("changed_cpu_decision") if selection else False)
                or _payload(dispatch).get("changed_cpu_decision")),
            "accepted": bool(dispatch) or bool(selection and _payload(selection).get("selected")),
            "recommendation_assessed_independently": bool(selection and
                not _payload(selection).get("selected")),
            "assessment_confidence": (0.95 if classification == "erroneous" and rejection_event
                else 0.35 if rejection_event else 0.0),
            "rejection_reason": rejection_reason or None,
            "evidence": evidence or [_ref(recommendation)]})

    # Strategic requests and their accepted guidance form a contribution record.
    strategic_requests: dict[str, dict[str, Any]] = {}
    for event in events:
        if event.get("event_type") != "model.request":
            continue
        payload = _payload(event)
        request_id = _id(event, "request_id")
        request_type = str(payload.get("request_type") or "unknown")
        if request_id and "tactical" not in request_type.casefold():
            strategic_requests.setdefault(request_id, event)
    for event in events:
        if event.get("event_type") not in {"model.response", "model.request.created"}:
            continue
        request_id = _id(event, "request_id")
        request_type = str(_payload(event).get("request_type") or "unknown")
        if request_id and "tactical" not in request_type.casefold():
            strategic_requests.setdefault(request_id, event)
    strategic_responses = {(_id(event, "request_id") or str(event.get("event_id"))): event
        for event in events if event.get("event_type") == "model.response"
        and "tactical" not in str(_payload(event).get("request_type", "")).casefold()}
    guidance_events = [event for event in events if event.get("event_type") == "strategy.guidance_influence"]
    for request_id, request in strategic_requests.items():
        response = strategic_responses.get(request_id)
        failures = validation_failures.get(request_id, [])
        guidance = [event for event in guidance_events if _id(event, "request_id") == request_id]
        request_type = str(_payload(request).get("request_type") or "")
        gamescaling = request_type.casefold() == "gamescaling"
        gs_arbitration = [event for event in events
            if event.get("event_type") == "gamescaling.arbitration" and
            _id(event, "request_id") == request_id]
        gs_execution = [event for event in events
            if event.get("event_type") in {"action.execution_feedback", "action.execution"} and
            _id(event, "request_id") == request_id]
        confirmed_gs_execution = [event for event in gs_execution
            if str(_payload(event).get("state") or "").casefold() == "completed"]
        latency = _payload(response).get("latency_s") if response else None
        state = str(_payload(response).get("state") or "missing") if response else "missing"
        influence = None
        if gamescaling and confirmed_gs_execution:
            execution = confirmed_gs_execution[-1]
            candidate_id = str(_payload(execution).get("candidate_id") or "") or None
            classification, reason, evidence = linked_outcome(candidate_id, None, _time(execution))
            if classification == "inconclusive":
                reason = "GameScaling proposal was selected and physically completed; no attributed effect outcome is available"
            evidence = [_ref(response)] if response else [_ref(request)]
            evidence.extend(_ref(row) for row in gs_arbitration[-1:])
            evidence.extend(_ref(row) for row in confirmed_gs_execution[-1:])
        elif gamescaling and gs_arbitration:
            selected_rows = [row for row in gs_arbitration if _payload(row).get("selected") is True]
            if selected_rows:
                classification, reason = "inconclusive", "GameScaling proposal selected; physical completion evidence is absent"
            else:
                classification, reason = "inconclusive", "GameScaling proposal was not selected for execution"
            evidence = [_ref(response)] if response else [_ref(request)]
            evidence.extend(_ref(row) for row in gs_arbitration)
        elif failures or state in {"failed", "error", "invalid"}:
            classification, reason = "erroneous", "strategic response failed parsing or validation"
            evidence = [_ref(event) for event in failures] or ([_ref(response)] if response else [_ref(request)])
        else:
            influence = next((row for row in reversed(guidance)
                if _payload(row).get("action_selection_changed")), None)
            if influence is None:
                influence = next((row for row in reversed(guidance)
                    if _payload(row).get("applicable") or _payload(row).get("accepted")), None)
            if influence:
                obs_id = _id(influence, "observation_id")
                candidate_id = str(_payload(influence).get("selected_action_id") or "") or None
                classification, reason, evidence = linked_outcome(candidate_id, None, _time(influence))
                if classification == "inconclusive":
                    reason = "valid guidance was accepted/influential but no attributed action outcome is available"
                evidence = [_ref(influence), *evidence]
            else:
                rejected = [row for row in guidance if
                    _payload(row).get("accepted") is False or
                    _payload(row).get("applicable") is False]
                rejection_reasons = [str(_payload(row).get("arbitration_reason") or
                    _payload(row).get("response_reason") or "") for row in rejected]
                concrete_reason = next((value for value in rejection_reasons if value and
                    any(marker in value.casefold().replace(" ", "_")
                        for marker in ERRONEOUS_REJECTION_MARKERS)), None)
                if concrete_reason:
                    classification, reason = "erroneous", f"guidance rejected: {concrete_reason}"
                    evidence = [_ref(row) for row in rejected]
                else:
                    classification, reason = "inconclusive", "no accepted, applicable guidance influence record"
                    evidence = [_ref(row) for row in rejected] or ([_ref(response)] if response else [_ref(request)])
        selected_candidate = (str(_payload(influence).get("selected_action_id") or "")
                              if influence else None)
        if gamescaling and not selected_candidate:
            selected_candidate = next((str(_payload(row).get("candidate_id"))
                for row in reversed(confirmed_gs_execution) if _payload(row).get("candidate_id")), None)
        strategic_records.append({"component": "strategic_llm", "classification": classification,
            "reason": reason, "request_id": request_id,
            "decision_event": _ref(influence if influence else response or request),
            "observation_id": _id(request, "observation_id") or _id(response, "observation_id"),
            "request_type": _payload(request).get("request_type"), "response_state": state,
            "candidate_id": selected_candidate or None,
            "latency_s": latency if isinstance(latency, (int, float)) else None,
            "accepted": any(bool(_payload(row).get("accepted")) for row in guidance) or
                any(bool(_payload(row).get("selected")) for row in gs_arbitration),
            "applicable": any(bool(_payload(row).get("applicable")) for row in guidance),
            "influenced": any(bool(_payload(row).get("selected")) for row in gs_arbitration) or
                any(bool(_payload(row).get("candidate_scores_modified") or
                _payload(row).get("action_selection_changed") or
                _payload(row).get("trial_duration_changed")) for row in guidance),
            "arbitration_reasons": list(dict.fromkeys(str(_payload(row).get("arbitration_reason"))
                for row in guidance if _payload(row).get("arbitration_reason"))),
            "proposal_arbitration": [{"reason": _payload(row).get("reason"),
                "selected": _payload(row).get("selected"),
                "proposal_id": _payload(row).get("proposal_id")} for row in gs_arbitration],
            "confirmed_execution_ids": [str(_payload(row).get("execution_id"))
                for row in confirmed_gs_execution if _payload(row).get("execution_id")],
            "decision_changed": any(bool(_payload(row).get("action_selection_changed")) for row in guidance),
            "recommendation_assessed_independently": bool(guidance and not any(
                bool(_payload(row).get("accepted")) or bool(_payload(row).get("applicable"))
                for row in guidance)),
            "assessment_confidence": .95 if classification == "erroneous" and not any(
                bool(_payload(row).get("accepted")) for row in guidance) else 0.0,
            "evidence": evidence})

    # Explicitly attributable physical completions, with ownership kept apart
    # from recommendations that merely influenced CPU arbitration.
    executions = []
    for event in execution_events.values():
        if event.get("event_type") != "action.execution_feedback":
            continue
        payload = _payload(event)
        if not payload.get("actual_input"):
            continue
        execution_id = _id(event, "execution_id")
        owner = str(payload.get("owner") or payload.get("controller_id") or "unknown")
        started, completed = payload.get("started_at_monotonic_s"), payload.get("completed_at_monotonic_s")
        duration_s = (float(completed) - float(started)
            if isinstance(started, (int, float)) and isinstance(completed, (int, float))
            and completed >= started else None)
        executions.append({"execution_id": execution_id, "owner": owner,
                           "candidate_id": _id(event, "candidate_id"),
                           "trial_id": _id(event, "candidate_trial_id") or _id(event, "trial_id"),
                           "duration_s": duration_s, "state": payload.get("state"),
                           "event": event})

    component_records = {
        "cpu": cpu_records,
        "tactical_llm": tactical_records,
        "strategic_llm": strategic_records,
    }
    event_by_id = {str(event.get("event_id")): event for event in events if event.get("event_id")}
    for records in component_records.values():
        for record in records:
            if record.get("confidence") is not None:
                continue
            if record.get("classification") == "inconclusive":
                record["confidence"] = 0.0
                continue
            supporting = [event_by_id.get(str(ref.get("event_id")))
                          for ref in record.get("evidence", []) if ref.get("event_id")]
            supporting = [event for event in supporting if event]
            types = {event.get("event_type") for event in supporting}
            if "learning.action_trial" in types:
                record["confidence"] = .9
            elif types & {"learning.objective_reward", "reward.objective_event"}:
                reward_confidence = [value for event in supporting
                    if event.get("event_type") in {"learning.objective_reward", "reward.objective_event"}
                    for value in (_payload(event).get("attribution_confidence"),
                                  _payload(event).get("confidence"))
                    if isinstance(value, (int, float)) and math.isfinite(float(value))]
                record["confidence"] = min(1.0, max(0.0,
                    min(reward_confidence, default=.85)))
            elif types & {"action.execution_feedback", "capability.validation_failed",
                          "capability.component_validation_failed"}:
                record["confidence"] = .95
            elif "action.effect_observed" in types:
                record["confidence"] = .75
            else:
                record["confidence"] = .5
    comp = {}
    duration_minutes = duration / 60.0
    for name, records in component_records.items():
        if name == "cpu":
            invocations = sum(1 for event in events if event.get("event_type") == "cpu.action_selection")
            if not invocations:
                invocations = sum(1 for event in events if event.get("event_type") == "agent.decision")
            latencies = [float(_payload(event)["cpu_processing_latency_s"]) for event in events
                         if event.get("event_type") == "cpu.action_selection" and
                         isinstance(_payload(event).get("cpu_processing_latency_s"), (int, float))]
            if not latencies:
                latencies = [float(_payload(event)["decision_latency_s"]) for event in events
                    if event.get("event_type") == "agent.decision" and
                    isinstance(_payload(event).get("decision_latency_s"), (int, float))]
            valid_outputs = sum(bool(row.get("candidate_id") and row.get("selected_action"))
                                for row in records)
            invalid_outputs = max(0, len(records) - valid_outputs)
            recommendations_accepted = sum(bool(row.get("accepted")) for row in records)
            recommendations_rejected = sum(bool(row.get("arbitration_resolved") and
                not row.get("accepted")) for row in records)
            changed = 0
        elif name == "tactical_llm":
            invocations = len(tactical_requests)
            latencies = [float(_payload(row).get("latency_s")) for row in tactical_responses.values()
                         if isinstance(_payload(row).get("latency_s"), (int, float))]
            valid_outputs = sum(1 for row in tactical_responses.values()
                if _payload(row).get("validation") is True or
                str(_payload(row).get("validation", "")).casefold() == "valid")
            invalid_outputs = sum(1 for request_id, response in tactical_responses.items()
                if validation_failures.get(request_id) or
                _payload(response).get("validation") is False or
                str(_payload(response).get("validation", "")).casefold() in {"invalid", "failed"} or
                str(_payload(response).get("state", "")).casefold() in {"failed", "error", "invalid"})
            recommendations_accepted = sum(bool(row["accepted"]) for row in tactical_records)
            recommendations_rejected = max(0, len(tactical_records) - recommendations_accepted)
            changed = sum(bool(row["decision_changed"]) for row in tactical_records)
        else:
            invocations = len(strategic_requests)
            latencies = [float(row["latency_s"]) for row in strategic_records
                         if isinstance(row.get("latency_s"), (int, float))]
            valid_outputs = sum(1 for row in strategic_records if row.get("response_state") == "completed"
                                and row.get("classification") != "erroneous")
            invalid_outputs = sum(1 for row in strategic_records if row.get("classification") == "erroneous")
            recommendations_accepted = sum(bool(row["accepted"]) for row in strategic_records)
            recommendations_rejected = sum(1 for row in strategic_records
                if row.get("response_state") in {"failed", "error", "invalid"} or
                any(reason in {"stale_or_inapplicable", "proposal_without_guidance"}
                    for reason in row.get("arbitration_reasons", [])))
            changed = sum(bool(row["decision_changed"]) for row in strategic_records)
        direct_executions = []
        for execution in executions:
            owner = execution["owner"].casefold()
            if name == "cpu" and "cpu" in owner:
                direct_executions.append(execution)
            elif name == "tactical_llm" and any(
                    _id(row, "execution_id") == execution["execution_id"]
                    for row in tactical_dispatches):
                direct_executions.append(execution)
            elif name == "strategic_llm" and "strategic_llm" in owner:
                direct_executions.append(execution)
        record_candidates = {str(row.get("candidate_id")) for row in records if row.get("candidate_id")}
        record_trials = {str(row.get("trial_id")) for row in records if row.get("trial_id")}
        attributed_reward_ids = set()
        for reward in reward_events:
            payload = _payload(reward)
            ids = {str(item) for key in ("attributed_trial_ids", "attributed_execution_ids")
                   for item in payload.get(key, []) if item is not None}
            ids.update(str(payload[key]) for key in ("trial_id", "execution_id", "candidate_id")
                       if payload.get(key) is not None)
            amount = payload.get("reward")
            positive = (payload.get("classification") in {"beneficial", "positive", "progress"} or
                        isinstance(amount, (int, float)) and amount > 0)
            if ids & (record_candidates | record_trials) and positive:
                attributed_reward_ids.add(str(reward.get("event_id")))
        quality = _quality_summary(records)
        execution_durations = [row["duration_s"] for row in direct_executions
                               if row.get("duration_s") is not None]
        comp[name] = {
            "invocation_count": invocations,
            "invocations_per_minute": round(invocations / duration_minutes, 3) if duration_minutes else None,
            "mean_latency_s": statistics.fmean(latencies) if latencies else None,
            "p95_latency_s": _p95(latencies), "latency_sample_count": len(latencies),
            "valid_outputs": valid_outputs, "invalid_outputs": invalid_outputs,
            "recommendations_accepted": recommendations_accepted,
            "recommendations_rejected": recommendations_rejected,
            "decisions_influenced": sum(bool(row.get("influenced", row.get("accepted"))) for row in records),
            "decisions_changed": changed,
            "actions_executed": len({row.get("execution_id") for row in direct_executions
                                      if row.get("execution_id")}),
            "execution_duration_mean_s": statistics.fmean(execution_durations) if execution_durations else None,
            "execution_duration_p95_s": _p95(execution_durations),
            "execution_duration_samples_s": execution_durations,
            "execution_completed": sum(row.get("state") == "completed" for row in direct_executions),
            "execution_failed": sum(row.get("state") in {"failed", "error", "rejected"}
                                     for row in direct_executions),
            "objective_progress_events": len(attributed_reward_ids),
            "recommendations_independently_assessed": sum(
                bool(row.get("recommendation_assessed_independently")) for row in records),
            "high_confidence_recommendation_assessments": sum(
                bool(row.get("recommendation_assessed_independently")) and
                float(row.get("assessment_confidence") or 0.0) >= .8 for row in records),
            "latency_samples_s": latencies,
            "quality": quality, "decision_records": records,
        }

    failures: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for event in events:
        kind = str(event.get("event_type") or "")
        payload = _payload(event)
        state = str(payload.get("state") or "").casefold()
        if kind.startswith("visual.") or kind.startswith("perception."):
            if state in {"failed", "error", "unavailable", "rejected"} or payload.get("error"):
                failures["perception_errors"].append(event)
        if kind.startswith("lifecycle.") and (
                "exhausted" in str(payload.get("state", "")).casefold() or payload.get("recovery_failed")):
            failures["lifecycle_errors"].append(event)
        if kind in {"capability.validation_failed", "capability.component_validation_failed"}:
            failures["invalid_recommendations"].append(event)
            if "objective" in str(payload.get("capability", "")).casefold():
                failures["objective_misalignment"].append(event)
        if (kind in {"tactical.outcome", "strategy.guidance_influence"} and
                (payload.get("arbitration_error") is True or
                 str(payload.get("classification", payload.get("state", ""))).casefold()
                    in {"arbitration_error", "invalid_arbitration"})):
            failures["arbitration_errors"].append(event)
        if kind == "model.response" and state in {"expired", "stale", "cancelled"}:
            failures["stale_guidance"].append(event)
        if kind == "learning.action_trial":
            effect = str(payload.get("observed_effect") or "").casefold()
            if effect in {"stagnant", "no_progress", "ineffective"}:
                failures["ineffective_action_effects"].append(event)
            reason = str(payload.get("termination_reason") or payload.get("completion_reason") or "").casefold()
            if reason in {"invalid_action", "constraint_violation", "dispatch_error", "planning_error"}:
                failures["planning_errors"].append(event)
        if kind == "reward.objective_event" and payload.get("applied_to_learning") is False:
            failures["learning_failures"].append(event)
        if kind == "learning.objective_reward" and (
                payload.get("attributed_execution_ids") == [] or
                payload.get("attribution_status") in {"unattributed", "ambiguous"}):
            failures["learning_failures"].append(event)
    terminal_trials = [event for event in events if event.get("event_type") == "learning.action_trial"
                       and _payload(event).get("event") in {"completed", "ended"}
                       and str(_payload(event).get("observed_effect", "")).casefold() in NEGATIVE_EFFECTS]
    candidate_failures = Counter(str(_id(event, "candidate_id") or "unknown") for event in terminal_trials)
    for candidate_id, count in candidate_failures.items():
        if count > 1:
            failures["repetitive_actions"].extend(
                event for event in terminal_trials if _id(event, "candidate_id") == candidate_id)
    failure_patterns = [{"category": category, "count": len(rows),
                         "confidence": "trace_explicit_signal",
                         "evidence": [_ref(row) for row in rows[:8]]}
                        for category, rows in sorted(failures.items())]

    action_sequence_assessments = []
    for event in events:
        if event.get("event_type") != "learning.action_sequence":
            continue
        payload = _payload(event)
        trial_ids = [str(item) for item in payload.get("trial_ids", ()) if item]
        outcome = str(payload.get("outcome") or "").casefold()
        if outcome in {"repeated_stagnation", "repeated_ineffective", "no_progress"}:
            classification = "ineffective"
            reason = f"action sequence recorded {outcome}"
        elif outcome in {"invalid", "constraint_violation", "dispatch_error"}:
            classification = "erroneous"
            reason = f"action sequence recorded {outcome}"
        elif outcome in {"objective_progress", "beneficial", "productive", "success"}:
            classification = "effective"
            reason = f"action sequence recorded {outcome}"
        else:
            classification = "inconclusive"
            reason = f"sequence outcome {outcome or 'missing'} is not independently interpretable"
        linked_trials = [row for trial_id in trial_ids for row in by_trial.get(trial_id, [])
            if row.get("event_type") == "learning.action_trial"]
        candidate_ids = list(dict.fromkeys(str(_id(row, "candidate_id")) for row in linked_trials
            if _id(row, "candidate_id")))
        action_sequence_assessments.append({
            "component": "cpu", "classification": classification, "reason": reason,
            "sequence_outcome": outcome or None, "trial_ids": trial_ids,
            "candidate_ids": candidate_ids, "decision_event": _ref(event),
            "confidence": .9 if outcome in {"repeated_stagnation", "repeated_ineffective",
                "no_progress", "invalid", "constraint_violation", "dispatch_error",
                "objective_progress", "beneficial", "productive", "success"} else .25,
            "evidence": [_ref(event), *[_ref(row) for row in linked_trials[:8]]],
        })

    # The last sample exactly at the episode boundary belongs to the final
    # covered interval, avoiding a spurious empty 60-90s bucket.
    n_intervals = max(1, math.ceil(duration / 30.0))
    timeline: list[dict[str, Any]] = []
    for index in range(n_intervals):
        start, end = index * 30.0, min((index + 1) * 30.0, duration)
        bucket_events = [event for event in events if _time(event) is not None and
                         (start <= _time(event) < end or
                          (index == n_intervals - 1 and _time(event) == duration))]
        if index == n_intervals - 1 and duration == start:
            bucket_events = [event for event in events if _time(event) == duration]
        bucket_scores = [row for row in score_rows if row.get("time_s") is not None and
                         start <= row["time_s"] <= end]
        bucket_component_records = {"cpu": cpu_records,
            "tactical_llm": tactical_records, "strategic_llm": strategic_records}
        bucket_component_records = {name: [row for row in records
            if (row.get("decision_event") or {}).get("elapsed_gameplay_s") is not None and
            start <= row["decision_event"]["elapsed_gameplay_s"] <= end]
            for name, records in bucket_component_records.items()}
        count_types = Counter(row.get("event_type") for row in bucket_events)
        delta = sum(float(row["delta"]) for row in bucket_scores if isinstance(row.get("delta"), (int, float)))
        timeline.append({"interval_start_s": start, "interval_end_s": end,
            "decision_count": count_types.get("agent.decision", 0),
            "component_decisions": {name: len(bucket_component_records[name]) for name in COMPONENTS},
            "model_requests": {"tactical": count_types.get("tactical.request", 0),
                               "strategic": count_types.get("model.request", 0)},
            "tactical_recommendations": count_types.get("tactical.recommendation", 0),
            "tactical_decisions_changed": sum(bool(_payload(row).get("changed_cpu_decision"))
                for row in bucket_events if row.get("event_type") == "tactical.recommendation_selection"),
            "strategic_decisions_changed": sum(bool(_payload(row).get("action_selection_changed"))
                for row in bucket_events if row.get("event_type") == "strategy.guidance_influence"),
            "physical_input_dispatches": count_types.get("input.dispatched", 0),
            "completed_executions": sum(1 for row in bucket_events if row.get("event_type") == "action.execution_feedback"
                and _payload(row).get("actual_input") and _payload(row).get("state") == "completed"),
            "evaluator_score_start": bucket_scores[0]["score"] if bucket_scores else None,
            "evaluator_score_end": bucket_scores[-1]["score"] if bucket_scores else None,
            "evaluator_score_delta": delta if bucket_scores else None,
            "objective_progress_events": sum(1 for row in bucket_events if row.get("event_type") == "learning.objective_reward"
                and isinstance(_payload(row).get("reward"), (int, float)) and _payload(row).get("reward", 0) > 0),
            "decision_quality": {name: _quality_summary(bucket_component_records[name])
                                 for name in COMPONENTS},
            "evidence": [_ref(row) for row in bucket_events[:8] if _ref(row)]})

    for name, records in component_records.items():
        counts = Counter()
        for record in records:
            text = (str(record.get("reason", "")) + " " + str(record.get("classification", ""))).casefold()
            if record.get("classification") == "erroneous":
                counts["invalid_or_erroneous_recommendation"] += 1
            if "stale" in text or "expired" in text:
                counts["stale_guidance"] += 1
            if "no attributable" in text or record.get("classification") == "inconclusive":
                counts["insufficient_outcome_evidence"] += 1
            if "ineffective" in text or record.get("classification") == "ineffective":
                counts["ineffective_decision"] += 1
        comp[name]["recurring_failure_categories"] = dict(sorted(counts.items()))

    execution_owner_counts = Counter(row["owner"] for row in executions)
    return {"episode_id": episode_id, "game_id": game_id, "duration_s": duration,
        "decision_count": len(decisions), "decisions": decisions,
        "action_sequence_assessments": action_sequence_assessments,
        "components": comp, "score_progression": score_rows, "timeline_30s": timeline,
        "failure_patterns": failure_patterns,
        "physical_dispatch_count": sum(1 for event in events if event.get("event_type") == "input.dispatched"),
        "execution_owner_counts": dict(sorted(execution_owner_counts.items())),
        "event_count": len(events)}


def _merge_component(left: dict[str, Any], right: dict[str, Any]) -> dict[str, Any]:
    merged = dict(left)
    additive = ("invocation_count", "valid_outputs", "invalid_outputs", "recommendations_accepted",
                "recommendations_rejected", "decisions_influenced", "decisions_changed",
                "actions_executed", "execution_completed", "execution_failed",
                "objective_progress_events", "recommendations_independently_assessed",
                "high_confidence_recommendation_assessments")
    for key in additive:
        merged[key] = int(left.get(key, 0)) + int(right.get(key, 0))
    records = list(left.get("decision_records", [])) + list(right.get("decision_records", []))
    merged["decision_records"] = records
    merged["quality"] = _quality_summary(records)
    latencies = list(left.get("latency_samples_s", [])) + list(right.get("latency_samples_s", []))
    merged["latency_samples_s"] = latencies
    merged["mean_latency_s"] = statistics.fmean(latencies) if latencies else None
    merged["p95_latency_s"] = _p95(latencies)
    merged["latency_sample_count"] = len(latencies)
    durations = list(left.get("execution_duration_samples_s", [])) + list(right.get("execution_duration_samples_s", []))
    merged["execution_duration_samples_s"] = durations
    merged["execution_duration_mean_s"] = statistics.fmean(durations) if durations else None
    merged["execution_duration_p95_s"] = _p95(durations)
    failures = Counter(left.get("recurring_failure_categories", {}))
    failures.update(right.get("recurring_failure_categories", {}))
    merged["recurring_failure_categories"] = dict(sorted(failures.items()))
    return merged


def analyze_component_effectiveness(events_by_episode: dict[str, list[dict[str, Any]]]) -> dict[str, Any]:
    """Analyze every decision and recommendation, retaining trace-level evidence refs."""
    episodes = [_episode_analysis(episode_id, events)
                for episode_id, events in sorted(events_by_episode.items())]
    per_game: dict[str, dict[str, Any]] = {}
    for episode in episodes:
        game = episode["game_id"]
        aggregate = per_game.setdefault(game, {"game_id": game, "episodes": [], "duration_s": 0.0,
            "decision_count": 0, "decisions": [], "components": {}, "score_progression": [],
            "timeline_30s": [], "failure_patterns": [], "action_sequence_assessments": [],
            "physical_dispatch_count": 0,
            "execution_owner_counts": {}, "event_count": 0})
        aggregate["episodes"].append(episode["episode_id"])
        aggregate["duration_s"] += episode["duration_s"]
        aggregate["decision_count"] += episode["decision_count"]
        aggregate["decisions"].extend(episode["decisions"])
        aggregate["action_sequence_assessments"].extend(
            episode.get("action_sequence_assessments", []))
        aggregate["score_progression"].extend(episode["score_progression"])
        aggregate["timeline_30s"].extend({**row, "episode_id": episode["episode_id"]}
                                         for row in episode["timeline_30s"])
        aggregate["failure_patterns"].extend({**row, "episode_id": episode["episode_id"]}
                                             for row in episode["failure_patterns"])
        aggregate["physical_dispatch_count"] += episode["physical_dispatch_count"]
        owner_counts = Counter(aggregate["execution_owner_counts"])
        owner_counts.update(episode["execution_owner_counts"])
        aggregate["execution_owner_counts"] = dict(sorted(owner_counts.items()))
        aggregate["event_count"] += episode["event_count"]
        for name, component in episode["components"].items():
            if name not in aggregate["components"]:
                aggregate["components"][name] = component
            else:
                aggregate["components"][name] = _merge_component(
                    aggregate["components"][name], component)
    for aggregate in per_game.values():
        for component in aggregate["components"].values():
            duration_minutes = aggregate["duration_s"] / 60.0
            component["invocations_per_minute"] = round(
                component["invocation_count"] / duration_minutes, 3) if duration_minutes else None
    total_duration_s = sum(row["duration_s"] for row in episodes)
    overall_components = {}
    for name in COMPONENTS:
        records = [record for episode in episodes
                   for record in episode["components"][name]["decision_records"]]
        invocations = sum(episode["components"][name]["invocation_count"] for episode in episodes)
        latencies = [value for episode in episodes
                     for value in episode["components"][name].get("latency_samples_s", [])]
        execution_durations = [value for episode in episodes
            for value in episode["components"][name].get("execution_duration_samples_s", [])]
        overall_components[name] = {
            "invocation_count": invocations,
            "invocations_per_minute": round(invocations / (total_duration_s / 60), 3)
                if total_duration_s else None,
            "mean_latency_s": statistics.fmean(latencies) if latencies else None,
            "p95_latency_s": _p95(latencies), "latency_sample_count": len(latencies),
            "valid_outputs": sum(episode["components"][name]["valid_outputs"] for episode in episodes),
            "invalid_outputs": sum(episode["components"][name]["invalid_outputs"] for episode in episodes),
            "recommendations_accepted": sum(episode["components"][name]["recommendations_accepted"] for episode in episodes),
            "recommendations_rejected": sum(episode["components"][name]["recommendations_rejected"] for episode in episodes),
            "decisions_influenced": sum(episode["components"][name]["decisions_influenced"] for episode in episodes),
            "decisions_changed": sum(episode["components"][name]["decisions_changed"] for episode in episodes),
            "actions_executed": sum(episode["components"][name]["actions_executed"] for episode in episodes),
            "execution_completed": sum(episode["components"][name].get("execution_completed", 0) for episode in episodes),
            "execution_failed": sum(episode["components"][name].get("execution_failed", 0) for episode in episodes),
            "execution_duration_mean_s": statistics.fmean(execution_durations) if execution_durations else None,
            "execution_duration_p95_s": _p95(execution_durations),
            "objective_progress_events": sum(episode["components"][name]["objective_progress_events"] for episode in episodes),
            "recommendations_independently_assessed": sum(
                episode["components"][name].get("recommendations_independently_assessed", 0)
                for episode in episodes),
            "high_confidence_recommendation_assessments": sum(
                episode["components"][name].get("high_confidence_recommendation_assessments", 0)
                for episode in episodes),
            "quality": _quality_summary(records),
            "recurring_failure_categories": dict(sorted(
                Counter(category for episode in episodes for category, count in
                    episode["components"][name].get("recurring_failure_categories", {}).items()
                    for _ in range(count)).items())),
        }
    overall_failures: dict[str, int] = Counter()
    overall_owners: Counter[str] = Counter()
    for episode in episodes:
        overall_owners.update(episode.get("execution_owner_counts", {}))
        for row in episode["failure_patterns"]:
            overall_failures[row["category"]] += row["count"]
    return {"schema_version": 1, "episodes": episodes, "per_game": per_game,
            "overall": {"duration_s": total_duration_s, "decision_count": sum(row["decision_count"] for row in episodes),
                "event_count": sum(row["event_count"] for row in episodes),
                "physical_dispatch_count": sum(row["physical_dispatch_count"] for row in episodes),
                "execution_owner_counts": dict(sorted(overall_owners.items())),
                "components": overall_components,
                "failure_pattern_counts": dict(sorted(overall_failures.items()))}}
