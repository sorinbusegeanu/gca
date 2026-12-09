"""Evidence tracking for sustained programs and mechanics experiments."""
from __future__ import annotations

from dataclasses import dataclass, field
from collections import deque
import math
import time
from typing import Any


def validate_outcome_condition(value: Any, *, name: str = "condition") -> dict[str, Any]:
    if not isinstance(value, dict) or not value:
        if value in ({}, None):
            return {}
        raise ValueError(f"{name} must be an object")
    # Codex strict schemas represent optional fields as required nullable keys.
    value = {key: item for key, item in value.items() if item is not None}
    if not value:
        return {}
    kind = value.get("kind")
    if kind == "indicator":
        if set(value) != {"kind", "indicator_id", "operator", "value"} or not value.get("indicator_id") or value.get("operator") not in {"eq", "gte", "lte"}:
            raise ValueError(f"{name} indicator predicate is invalid")
    elif kind == "lifecycle":
        if set(value) != {"kind", "state"} or value.get("state") not in {"active", "title", "loading", "overlay", "failure", "success", "recovery"}:
            raise ValueError(f"{name} lifecycle predicate is invalid")
    elif kind in {"entity_present", "entity_absent"}:
        if set(value) != {"kind", "entity_type"} or not isinstance(value.get("entity_type"), str) or not value["entity_type"]:
            raise ValueError(f"{name} entity predicate is invalid")
    else:
        raise ValueError(f"{name} predicate kind is unsupported")
    return dict(value)


def validate_program_definition(value: Any) -> dict[str, Any]:
    required = {"objective", "expected_progress", "applicability",
                "completion_condition", "failure_condition"}
    if not isinstance(value, dict) or set(value) != required:
        raise ValueError("program_definition does not match the V8.4 contract")
    if not isinstance(value["objective"], str) or not value["objective"].strip() or len(value["objective"]) > 160:
        raise ValueError("program_definition objective must be concise nonempty text")
    progress = value["expected_progress"]
    if not isinstance(progress, list) or len(progress) > 4 or any(
            not isinstance(item, str) or not item.strip() or len(item) > 120 for item in progress):
        raise ValueError("expected_progress must contain at most four concise outcomes")
    applicability = value["applicability"]
    allowed = {"scene_ids", "lifecycle_states", "entity_type", "objective_id"}
    if not isinstance(applicability, dict) or set(applicability) - allowed:
        raise ValueError("program applicability has unsupported fields")
    applicability = {key: item for key, item in applicability.items() if item is not None}
    for field_name in ("scene_ids", "lifecycle_states"):
        items = applicability.get(field_name, [])
        if not isinstance(items, list) or len(items) > 8 or any(not isinstance(item, str) for item in items):
            raise ValueError(f"program applicability {field_name} must be a short string list")
    for field_name in ("entity_type", "objective_id"):
        item = applicability.get(field_name)
        if item is not None and (not isinstance(item, str) or not item):
            raise ValueError(f"program applicability {field_name} must be null or nonempty text")
    return {"objective": value["objective"], "expected_progress": list(progress),
        "applicability": dict(applicability),
        "completion_condition": validate_outcome_condition(value["completion_condition"], name="completion_condition"),
        "failure_condition": validate_outcome_condition(value["failure_condition"], name="failure_condition")}


@dataclass(slots=True)
class ProgramOutcome:
    execution_id: str
    execution_type: str
    objective: str
    expected_progress: tuple[str, ...]
    applicability: dict[str, Any]
    started_at_s: float
    last_progress: float | None = None
    progress_observations: int = 0
    stagnant_windows: int = 0
    negative_progress_windows: int = 0
    positive_rewards: float = 0.0
    negative_rewards: float = 0.0
    attributed_actions: list[str] = field(default_factory=list)
    reward_event_ids: set[str] = field(default_factory=set)
    terminal_state: str = "active"
    terminal_reason: str | None = None
    completion_condition: dict[str, Any] = field(default_factory=dict)
    failure_condition: dict[str, Any] = field(default_factory=dict)
    max_repetitions: int = 0
    repetition_count: int = 0
    duration_budget_s: float = 0.0
    duration_consumed_s: float = 0.0
    recommended_window_s: float = 1.0
    last_progress_timestamp_s: float | None = None
    last_progress_measurement_id: str | None = None
    verification_until_s: float | None = None
    decision: str = "continue"

    def to_dict(self) -> dict[str, Any]:
        """Return JSON-compatible program metrics without losing event IDs."""
        from dataclasses import asdict
        result = asdict(self)
        result["reward_event_ids"] = sorted(self.reward_event_ids)
        return result


class ExecutionProgressTracker:
    """Reconcile program goals with observed progress and attributed reward."""
    def __init__(self, *, max_records: int = 128, max_stagnant_windows: int = 3,
                 verification_window_s: float = 5.0):
        self.max_records = max_records
        self.max_stagnant_windows = max_stagnant_windows
        self.verification_window_s = verification_window_s
        self.records: dict[str, ProgramOutcome] = {}

    def start(self, execution_id: str, *, execution_type: str, objective: str,
              expected_progress=(), applicability=None, timestamp_s: float,
              completion_condition=None, failure_condition=None,
              max_repetitions: int = 0, duration_budget_s: float = 0.0,
              repetition_count: int = 0, recommended_window_s: float = 1.0) -> ProgramOutcome:
        record = ProgramOutcome(execution_id, execution_type, objective,
            tuple(expected_progress), dict(applicability or {}), timestamp_s,
            completion_condition=dict(completion_condition or {}),
            failure_condition=dict(failure_condition or {}),
            max_repetitions=max(0, int(max_repetitions)),
            repetition_count=max(0, int(repetition_count)),
            duration_budget_s=max(0.0, float(duration_budget_s)),
            recommended_window_s=max(.2, min(5.0, float(recommended_window_s))))
        self.records[execution_id] = record
        while len(self.records) > self.max_records:
            oldest = next(iter(self.records))
            self.records.pop(oldest)
        return record

    def observe_progress(self, execution_id: str, value: float | None, *,
                         confidence: float, timestamp_s: float,
                         measurement_id: str | None = None,
                         minimum_interval_s: float = .5) -> str:
        record = self.records.get(execution_id)
        if record is None or record.terminal_state != "active":
            return "unknown_execution"
        if value is None or not math.isfinite(value) or not 0 <= confidence <= 1:
            return "uncertain"
        previous = record.last_progress
        if confidence < .5:
            return "uncertain"
        if measurement_id and measurement_id == record.last_progress_measurement_id:
            return "duplicate"
        if record.last_progress_timestamp_s is not None:
            elapsed = timestamp_s - record.last_progress_timestamp_s
            if elapsed <= 0 or elapsed < max(0.0, minimum_interval_s):
                return "duplicate" if elapsed <= 0 else "too_soon"
        record.last_progress = value
        record.last_progress_timestamp_s = timestamp_s
        record.last_progress_measurement_id = measurement_id
        record.progress_observations += 1
        if previous is None:
            return "baseline"
        if value > previous + 1e-3:
            record.stagnant_windows = 0
            record.negative_progress_windows = 0
            record.recommended_window_s = min(5.0, record.recommended_window_s * 1.2)
            return "continue"
        record.stagnant_windows += 1
        if value < previous - 1e-3:
            record.negative_progress_windows += 1
            record.recommended_window_s = max(.2, record.recommended_window_s * .5)
            return ("interrupt" if record.negative_progress_windows >= self.max_stagnant_windows
                    else "reconsider")
        record.recommended_window_s = max(.2, record.recommended_window_s * .8)
        return ("reconsider" if record.stagnant_windows >= self.max_stagnant_windows
                else "continue")

    def observe_reward(self, execution_id: str, *, reward: float, confidence: float | None = None,
                       measurement_confidence: float | None = None,
                       semantic_confidence: float | None = None,
                       objective_relevance: float | None = None,
                       attribution_confidence: float | None = None,
                       reward_event_id: str | None = None,
                       physical_dispatch_id: str | None = None,
                       thresholds: tuple[float, float, float, float] = (.45, .5, .5, .7)) -> bool:
        record = self.records.get(execution_id)
        if record is None or (record.terminal_state != "active" and
                (record.verification_until_s is None or
                 time.monotonic() > record.verification_until_s)):
            return False
        if not math.isfinite(reward) or reward == 0:
            return False
        dimensions = (measurement_confidence, semantic_confidence,
                      objective_relevance, attribution_confidence)
        if any(value is not None for value in dimensions):
            if any(value is None or not math.isfinite(value) or value < threshold
                   for value, threshold in zip(dimensions, thresholds)):
                return False
            weight = math.prod(max(0.0, min(1.0, float(value))) for value in dimensions)
        else:
            # Backward-compatible callers supply one already-combined confidence.
            weight = max(0.0, min(1.0, float(confidence or 0.0)))
            if weight < max(thresholds):
                return False
        if reward_event_id:
            if reward_event_id in record.reward_event_ids:
                return False
            record.reward_event_ids.add(reward_event_id)
        weighted_reward = max(-1.0, min(1.0, reward)) * weight
        if reward > 0:
            record.positive_rewards += min(1.0, weighted_reward)
            record.decision = "continue"
            record.recommended_window_s = min(5.0, record.recommended_window_s * 1.15)
        else:
            record.negative_rewards += min(1.0, -weighted_reward)
            record.decision = "interrupt" if record.negative_progress_windows else "reconsider"
            record.recommended_window_s = max(.2, record.recommended_window_s * .5)
        if physical_dispatch_id and physical_dispatch_id not in record.attributed_actions:
            record.attributed_actions.append(physical_dispatch_id)
        return True

    def finish(self, execution_id: str, *, state: str, reason: str) -> ProgramOutcome | None:
        record = self.records.get(execution_id)
        if record is None:
            return None
        if record.terminal_state != "active":
            return record
        record.terminal_state = state
        record.terminal_reason = reason
        record.duration_consumed_s += max(0.0, time.monotonic() - record.started_at_s)
        record.verification_until_s = time.monotonic() + self.verification_window_s
        if state == "completed":
            record.decision = "complete"
        elif state in {"interrupted", "execution_failed", "failed"}:
            record.decision = "interrupt"
        return record

    @staticmethod
    def condition_met(condition: dict[str, Any], *, indicators=None, entities=None,
                      lifecycle_state: str | None = None) -> bool | None:
        """Evaluate a small machine-readable outcome predicate; None means unavailable."""
        if not condition:
            return None
        kind = condition.get("kind")
        if kind == "indicator":
            values = indicators or {}
            ident = condition.get("indicator_id")
            if ident not in values:
                return None
            value, expected = values[ident], condition.get("value")
            operator = condition.get("operator", "eq")
            if isinstance(value, bool) or isinstance(expected, bool):
                return (value == expected if operator == "eq" else
                    value != expected if operator == "ne" else None)
            try:
                actual, expected = float(value), float(expected)
                return {"eq": actual == expected, "ne": actual != expected,
                    "gt": actual > expected, "gte": actual >= expected,
                    "lt": actual < expected, "lte": actual <= expected}.get(operator)
            except (KeyError, TypeError, ValueError):
                return None
        if kind == "lifecycle":
            return None if lifecycle_state is None else lifecycle_state == condition.get("state")
        if kind == "spatial":
            from .behaviors import spatial_condition_value
            actual = spatial_condition_value(condition, list(entities or ()))
            if actual is None:
                return None
            expected, operator = condition.get("value"), condition.get("operator", "eq")
            if isinstance(actual, str):
                return actual == expected if operator == "eq" else actual != expected
            try:
                expected = float(expected)
            except (TypeError, ValueError, OverflowError):
                return None
            import math
            return {"eq": math.isclose(actual, expected, abs_tol=.01),
                "ne": not math.isclose(actual, expected, abs_tol=.01),
                "gt": actual > expected, "gte": actual >= expected,
                "lt": actual < expected, "lte": actual <= expected}.get(operator)
        if kind in {"entity_present", "entity_absent"}:
            exists = any(row.get("entity_type") == condition.get("entity_type")
                         for row in (entities or ()))
            return exists if kind == "entity_present" else not exists
        return None

    def repetition_policy(self, execution_id: str, *, applicable: bool,
                          completion_met: bool | None = None,
                          remaining_budget_s: float | None = None) -> str:
        record = self.records.get(execution_id)
        if record is None:
            return "reconsider"
        if not applicable:
            record.decision = "interrupt"
        elif completion_met is True:
            record.decision = "complete"
        elif record.negative_progress_windows or record.negative_rewards > record.positive_rewards:
            record.decision = "reconsider"
        elif remaining_budget_s is not None and remaining_budget_s <= 0:
            record.decision = "interrupt"
        elif (record.terminal_state == "completed" and record.positive_rewards > 0 and
              record.repetition_count < record.max_repetitions):
            record.decision = "repeat_productive"
        else:
            record.decision = "continue" if record.terminal_state == "active" else "reconsider"
        return record.decision


class ActionSequenceMemory:
    """Bounded, episode-local outcome memory for short executed action sequences."""

    def __init__(self, *, max_trials: int = 128, max_sequences: int = 256):
        self.trials: deque[dict[str, Any]] = deque(maxlen=max_trials)
        self.outcomes: dict[tuple[str, str, str, tuple[str, ...]], list[float]] = {}
        self._trial_ids: set[str] = set()
        self._seen_events: set[str] = set()
        self.max_sequences = max_sequences

    def clear(self) -> None:
        self.trials.clear()
        self.outcomes.clear()
        self._trial_ids.clear()
        self._seen_events.clear()

    def record_trial(self, *, trial_id: str, candidate_id: str, scene_id: str,
                     context_key: str, objective_id: str, target_id: str | None = None) -> bool:
        if not trial_id or not candidate_id or trial_id in self._trial_ids:
            return False
        self.trials.append({"trial_id": trial_id, "candidate_id": candidate_id,
            "scene_id": scene_id, "context_key": context_key,
            "objective_id": objective_id, "target_id": target_id})
        self._trial_ids.add(trial_id)
        if len(self._trial_ids) > len(self.trials) + 64:
            retained = {row["trial_id"] for row in self.trials}
            self._trial_ids.intersection_update(retained)
        return True

    def observe_outcome(self, *, event_id: str, trial_ids: tuple[str, ...],
                        reward: float) -> int:
        if not event_id or event_id in self._seen_events or not trial_ids or reward == 0:
            return 0
        self._seen_events.add(event_id)
        rows = list(self.trials)
        attributed = set(trial_ids)
        end = next((index for index in range(len(rows)-1, -1, -1)
                    if rows[index]["trial_id"] in attributed), None)
        if end is None:
            return 0
        anchor = rows[end]
        updated = 0
        for size in range(2, 6):
            start = end - size + 1
            if start < 0:
                continue
            sequence = rows[start:end+1]
            if any((row["scene_id"], row["context_key"], row["objective_id"]) !=
                   (anchor["scene_id"], anchor["context_key"], anchor["objective_id"])
                   for row in sequence):
                continue
            key = (anchor["scene_id"], anchor["context_key"], anchor["objective_id"],
                   tuple(row["candidate_id"] for row in sequence))
            stats = self.outcomes.setdefault(key, [0.0, 0.0, 0.0])
            stats[0 if reward > 0 else 1] += min(1.0, abs(float(reward)))
            stats[2] += 1.0
            updated += 1
        if len(self.outcomes) > self.max_sequences:
            for key in list(self.outcomes)[:len(self.outcomes)-self.max_sequences]:
                del self.outcomes[key]
        return updated

    def action_preferences(self, *, context_key: str, objective_id: str,
                           scene_id: str | None = None) -> dict[str, float]:
        preferences: dict[str, float] = {}
        for (scene, context, objective, sequence), (positive, negative, count) in self.outcomes.items():
            if (context != context_key or objective != objective_id or
                    (scene_id is not None and scene != scene_id) or count <= 0):
                continue
            bias = max(-.35, min(.35, .35 * (positive - negative) / max(1.0, positive + negative)))
            if sequence:
                preferences[sequence[0]] = max(-.35, min(.35,
                    preferences.get(sequence[0], 0.0) + bias / max(1, len(sequence))))
        return preferences

    def summary(self, *, context_key: str, objective_id: str,
                scene_id: str | None = None, limit: int = 4) -> dict[str, list[dict[str, Any]]]:
        rows = []
        for (scene, context, objective, sequence), (positive, negative, count) in self.outcomes.items():
            if (context != context_key or objective != objective_id or
                    (scene_id is not None and scene != scene_id)):
                continue
            rows.append({"scene_id": scene, "actions": list(sequence), "positive_evidence": positive,
                "negative_evidence": negative, "observations": int(count),
                "confidence": min(1.0, count / 3.0),
                "score": (positive-negative) / max(1.0, positive+negative)})
        rows.sort(key=lambda row: (row["score"], row["confidence"]), reverse=True)
        return {"successful_sequences": [row for row in rows if row["score"] > 0][:limit],
                "ineffective_sequences": [row for row in rows if row["score"] < 0][:limit]}


@dataclass(slots=True)
class MechanicsHypothesis:
    hypothesis_id: str
    context: str
    action_sequence: tuple[str, ...]
    expected_outcome: str
    objective_relevance: float
    expected_predicate: dict[str, Any] | None = None
    confidence: float = .5
    confirmations: int = 0
    contradictions: int = 0
    evidence: list[dict[str, Any]] = field(default_factory=list)


@dataclass(slots=True)
class MechanicsExperiment:
    experiment_id: str
    hypothesis_id: str
    candidate_id: str
    source_observation_id: str
    started_at_s: float
    deadline_s: float
    baseline: dict[str, Any]
    physical_dispatch_ids: list[str] = field(default_factory=list)
    terminal: bool = False
    trial_id: str | None = None
    evidence_observations: int = 0
    last_observation_id: str | None = None


class MechanicsMemory:
    """Prioritize uncertain mechanics and update only from observed physical actions."""
    def __init__(self, *, max_hypotheses: int = 128):
        self.max_hypotheses = max_hypotheses
        self.hypotheses: dict[str, MechanicsHypothesis] = {}
        self._seen_evidence: set[tuple[str, str, str]] = set()
        self.pending: dict[str, MechanicsExperiment] = {}

    def register(self, hypothesis: MechanicsHypothesis) -> None:
        prior = self.hypotheses.get(hypothesis.hypothesis_id)
        if prior is not None and (prior.context, prior.action_sequence) != (
                hypothesis.context, hypothesis.action_sequence):
            raise ValueError("mechanics hypothesis identity cannot change context or action")
        self.hypotheses[hypothesis.hypothesis_id] = prior or hypothesis
        while len(self.hypotheses) > self.max_hypotheses:
            self.hypotheses.pop(next(iter(self.hypotheses)))

    def prioritize(self, *, context: str | None = None) -> list[MechanicsHypothesis]:
        rows = [item for item in self.hypotheses.values() if context is None or
                item.context == context or item.context.startswith(f"{context}|") or
                item.context.startswith("any|")]
        return sorted(rows, key=lambda item: (item.objective_relevance * (1 - item.confidence),
            item.objective_relevance, -item.contradictions), reverse=True)

    @staticmethod
    def applicable(hypothesis: MechanicsHypothesis, context: str) -> bool:
        expected_scene, _, expected_context = hypothesis.context.partition("|")
        current_scene, _, current_context = context.partition("|")
        if expected_scene not in {"any", current_scene}:
            return False
        expected_terms = {term for term in expected_context.lower().replace("_", " ")
            .replace("|", " ").split()
            if len(term) > 3 and term not in {"active", "scene", "gameplay"}}
        actual_terms = {term for term in current_context.lower().replace("_", " ")
            .replace("|", " ").split()
            if len(term) > 3}
        return not expected_terms or bool(expected_terms.intersection(actual_terms))

    def start_experiment(self, hypothesis: MechanicsHypothesis, *, candidate_id: str,
                         observation_id: str, timestamp_s: float,
                         baseline: dict[str, Any], context: str,
                         trial_id: str | None = None,
                         window_s: float = 3.0) -> MechanicsExperiment | None:
        if hypothesis.hypothesis_id not in self.hypotheses or candidate_id not in hypothesis.action_sequence:
            return None
        if not self.applicable(hypothesis, context):
            return None
        active = next((item for item in self.pending.values() if not item.terminal), None)
        if active:
            return None
        ident = f"experiment:{hypothesis.hypothesis_id}:{observation_id}"
        experiment = MechanicsExperiment(ident, hypothesis.hypothesis_id, candidate_id,
            observation_id, timestamp_s, timestamp_s + max(.2, min(10.0, window_s)),
            dict(baseline), trial_id=trial_id)
        self.pending[ident] = experiment
        return experiment

    def observe_experiment(self, experiment_id: str, *, actual_input: bool,
                           dispatch_ids: tuple[str, ...], observation_id: str,
                           timestamp_s: float, indicators: dict[str, Any] | None = None,
                           entities: list[dict[str, Any]] | None = None,
                           lifecycle_state: str | None = None,
                           rejection_observed: bool = False,
                           confidence: float = .8) -> str:
        experiment = self.pending.get(experiment_id)
        if experiment is None or experiment.terminal:
            return "unknown"
        if actual_input:
            experiment.physical_dispatch_ids.extend(item for item in dispatch_ids
                if item not in experiment.physical_dispatch_ids)
        if not experiment.physical_dispatch_ids:
            if timestamp_s >= experiment.deadline_s:
                experiment.terminal = True
                return "uncertain"
            return "awaiting_dispatch"
        if observation_id == experiment.last_observation_id:
            return "awaiting_evidence"
        experiment.last_observation_id = observation_id
        hypothesis = self.hypotheses[experiment.hypothesis_id]
        predicate = hypothesis.expected_predicate or {}
        kind = predicate.get("kind")
        baseline = experiment.baseline
        outcome: bool | None = None
        if kind == "indicator_change":
            current = (indicators or {}).get(predicate.get("indicator_id"))
            previous = baseline.get("indicators", {}).get(predicate.get("indicator_id"))
            if current is not None and previous is not None:
                direction = predicate.get("direction")
                outcome = (current > previous if direction == "increase" else
                    current < previous if direction == "decrease" else current != previous)
        elif kind in {"entity_appearance", "entity_disappearance", "target_state"}:
            if entities is None:
                outcome = None
                entities = None
            else:
                entities = entities or []
            if entities is None:
                if timestamp_s >= experiment.deadline_s:
                    experiment.terminal = True
                    return "uncertain"
                return "awaiting_evidence"
            entity_type = predicate.get("entity_type")
            present = any(row.get("entity_type") == entity_type for row in entities)
            old_present = entity_type in baseline.get("entity_types", [])
            if kind == "entity_appearance": outcome = present and not old_present
            elif kind == "entity_disappearance": outcome = old_present and not present
            elif kind == "target_state":
                states = {row.get("entity_type"): row.get("state") for row in (entities or ())}
                outcome = states.get(entity_type) == predicate.get("state") if entity_type in states else None
        elif kind == "entity_movement":
            before = baseline.get("entities", {}).get(predicate.get("entity_type"))
            after = next((row.get("centroid") for row in (entities or ())
                          if row.get("entity_type") == predicate.get("entity_type")), None)
            if before and after:
                import math
                distance = math.dist(before, after)
                outcome = distance >= float(predicate.get("min_distance", 4))
        elif kind == "lifecycle_transition":
            before = baseline.get("lifecycle_state")
            if before is not None and lifecycle_state is not None:
                outcome = before != lifecycle_state and lifecycle_state == predicate.get("state")
        elif kind == "rejection":
            outcome = True if rejection_observed else None
        if outcome is True:
            experiment.terminal = True
            self.observe(hypothesis.hypothesis_id, actual_input=True,
                outcome_matches=True, execution_id=experiment.experiment_id,
                observation_id=observation_id, confidence=confidence)
            return "confirmed"
        experiment.evidence_observations += int(outcome is False)
        if timestamp_s < experiment.deadline_s:
            return "awaiting_evidence"
        experiment.terminal = True
        if outcome is None or experiment.evidence_observations < 1:
            return "uncertain"
        self.observe(hypothesis.hypothesis_id, actual_input=True,
            outcome_matches=False, execution_id=experiment.experiment_id,
            observation_id=observation_id, confidence=confidence)
        return "confirmed" if outcome else "contradicted"

    def reset_episode(self) -> None:
        self.pending.clear()
        self.hypotheses.clear()
        self._seen_evidence.clear()

    def observe(self, hypothesis_id: str, *, actual_input: bool, outcome_matches: bool,
                execution_id: str | None, observation_id: str, confidence: float) -> bool:
        item = self.hypotheses.get(hypothesis_id)
        if item is None or not actual_input or not execution_id or not 0 <= confidence <= 1:
            return False
        if confidence < .5:
            return False
        evidence_key = (hypothesis_id, execution_id, observation_id)
        if evidence_key in self._seen_evidence:
            return False
        self._seen_evidence.add(evidence_key)
        item.evidence.append({"execution_id": execution_id, "observation_id": observation_id,
                              "outcome_matches": outcome_matches, "confidence": confidence})
        if outcome_matches:
            item.confirmations += 1
        else:
            item.contradictions += 1
        total = item.confirmations + item.contradictions
        item.confidence = (item.confirmations + 1) / (total + 2)
        return True
