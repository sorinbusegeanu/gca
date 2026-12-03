"""Evidence tracking for sustained programs and mechanics experiments."""
from __future__ import annotations

from dataclasses import dataclass, field
import math
import time
from typing import Any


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
    verification_until_s: float | None = None
    decision: str = "continue"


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
              repetition_count: int = 0) -> ProgramOutcome:
        record = ProgramOutcome(execution_id, execution_type, objective,
            tuple(expected_progress), dict(applicability or {}), timestamp_s,
            completion_condition=dict(completion_condition or {}),
            failure_condition=dict(failure_condition or {}),
            max_repetitions=max(0, int(max_repetitions)),
            repetition_count=max(0, int(repetition_count)),
            duration_budget_s=max(0.0, float(duration_budget_s)))
        self.records[execution_id] = record
        while len(self.records) > self.max_records:
            oldest = next(iter(self.records))
            self.records.pop(oldest)
        return record

    def observe_progress(self, execution_id: str, value: float | None, *,
                         confidence: float, timestamp_s: float) -> str:
        record = self.records.get(execution_id)
        if record is None or record.terminal_state != "active":
            return "unknown_execution"
        if value is None or not math.isfinite(value) or not 0 <= confidence <= 1:
            return "uncertain"
        previous = record.last_progress
        if confidence < .5:
            return "uncertain"
        record.last_progress = value
        record.progress_observations += 1
        if previous is None:
            return "baseline"
        if value > previous + 1e-3:
            record.stagnant_windows = 0
            record.negative_progress_windows = 0
            return "continue"
        record.stagnant_windows += 1
        if value < previous - 1e-3:
            record.negative_progress_windows += 1
            return ("interrupt" if record.negative_progress_windows >= self.max_stagnant_windows
                    else "reconsider")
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
        else:
            record.negative_rewards += min(1.0, -weighted_reward)
            record.decision = "interrupt" if record.negative_progress_windows else "reconsider"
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
            try:
                return {"eq": lambda: value == expected,
                    "gte": lambda: float(value) >= float(expected),
                    "lte": lambda: float(value) <= float(expected)}[operator]()
            except (KeyError, TypeError, ValueError):
                return None
        if kind == "lifecycle":
            return None if lifecycle_state is None else lifecycle_state == condition.get("state")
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
        return sorted(rows, key=lambda item: item.objective_relevance * (1 - item.confidence), reverse=True)

    def start_experiment(self, hypothesis: MechanicsHypothesis, *, candidate_id: str,
                         observation_id: str, timestamp_s: float,
                         baseline: dict[str, Any], context: str,
                         window_s: float = 3.0) -> MechanicsExperiment | None:
        if hypothesis.hypothesis_id not in self.hypotheses or candidate_id not in hypothesis.action_sequence:
            return None
        expected_scene, _, expected_context = hypothesis.context.partition("|")
        current_scene, _, current_context = context.partition("|")
        if expected_scene not in {"any", current_scene}:
            return None
        expected_terms = {term for term in expected_context.lower().replace("_", " ").split()
                          if len(term) > 3 and term not in {"active", "scene", "gameplay"}}
        actual_terms = {term for term in current_context.lower().replace("_", " ").split()
                        if len(term) > 3}
        if expected_terms and not expected_terms.intersection(actual_terms):
            return None
        active = next((item for item in self.pending.values() if not item.terminal), None)
        if active:
            return None
        ident = f"experiment:{hypothesis.hypothesis_id}:{observation_id}"
        experiment = MechanicsExperiment(ident, hypothesis.hypothesis_id, candidate_id,
            observation_id, timestamp_s, timestamp_s + max(.2, min(10.0, window_s)), dict(baseline))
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
            return "awaiting_dispatch"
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
        if outcome is None and timestamp_s < experiment.deadline_s:
            return "awaiting_evidence"
        experiment.terminal = True
        if outcome is None:
            return "uncertain"
        self.observe(hypothesis.hypothesis_id, actual_input=True,
            outcome_matches=outcome, execution_id=experiment.experiment_id,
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
