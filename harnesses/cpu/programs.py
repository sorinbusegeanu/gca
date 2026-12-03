"""Evidence tracking for sustained programs and mechanics experiments."""
from __future__ import annotations

from dataclasses import dataclass, field
import math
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


class ExecutionProgressTracker:
    """Reconcile program goals with observed progress and attributed reward."""
    def __init__(self, *, max_records: int = 128, max_stagnant_windows: int = 3):
        self.max_records = max_records
        self.max_stagnant_windows = max_stagnant_windows
        self.records: dict[str, ProgramOutcome] = {}

    def start(self, execution_id: str, *, execution_type: str, objective: str,
              expected_progress=(), applicability=None, timestamp_s: float) -> ProgramOutcome:
        record = ProgramOutcome(execution_id, execution_type, objective,
            tuple(expected_progress), dict(applicability or {}), timestamp_s)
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
        if record is None or record.terminal_state != "active":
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
        else:
            record.negative_rewards += min(1.0, -weighted_reward)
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
        return record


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


class MechanicsMemory:
    """Prioritize uncertain mechanics and update only from observed physical actions."""
    def __init__(self, *, max_hypotheses: int = 128):
        self.max_hypotheses = max_hypotheses
        self.hypotheses: dict[str, MechanicsHypothesis] = {}
        self._seen_evidence: set[tuple[str, str, str]] = set()

    def register(self, hypothesis: MechanicsHypothesis) -> None:
        prior = self.hypotheses.get(hypothesis.hypothesis_id)
        if prior is not None and (prior.context, prior.action_sequence) != (
                hypothesis.context, hypothesis.action_sequence):
            raise ValueError("mechanics hypothesis identity cannot change context or action")
        self.hypotheses[hypothesis.hypothesis_id] = prior or hypothesis
        while len(self.hypotheses) > self.max_hypotheses:
            self.hypotheses.pop(next(iter(self.hypotheses)))

    def prioritize(self, *, context: str | None = None) -> list[MechanicsHypothesis]:
        rows = [item for item in self.hypotheses.values() if context is None or item.context == context]
        return sorted(rows, key=lambda item: item.objective_relevance * (1 - item.confidence), reverse=True)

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
