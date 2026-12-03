"""Episode-local event detection and strategic trial bookkeeping for V7."""

from __future__ import annotations

import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Iterable


@dataclass(frozen=True, slots=True)
class StrategicEvent:
    event_id: str
    kind: str
    priority: int
    observation_id: str
    scene_id: str
    monotonic_s: float
    evidence: tuple[str, ...] = ()


@dataclass(slots=True)
class StrategyTrial:
    strategy_id: str
    version: int
    objective: str
    decision: str
    expected_outcomes: tuple[str, ...]
    reassessment_conditions: tuple[str, ...]
    started_at_monotonic_s: float
    source_observation_id: str
    status: str = "active"
    observations: list[dict[str, Any]] = field(default_factory=list)
    objective_id: str | None = None


class StrategicEventDetector:
    """Prioritized, deduplicated event queue with inference coalescing."""

    PRIORITY = {
        "episode_start": 100, "controller_failure": 95, "death_or_restart": 90,
        "controller_handoff": 88,
        "scene_change": 85, "strategy_failure": 80, "visible_progress": 75,
        "strategy_success": 70, "mechanic_candidate": 60, "action_loop": 55,
        "action_rejection": 65, "entity_discovered": 62,
        "objective_unexplained_change": 61, "action_effect_uncertain": 58,
        "stagnation": 50, "periodic_review": 10,
    }

    def __init__(self, *, cooldown_s: float = 10.0, periodic_s: float = 60.0,
                 dedupe_s: float = 10.0, max_pending: int = 32):
        if cooldown_s < 0 or periodic_s <= 0 or dedupe_s < 0 or max_pending < 1:
            raise ValueError("invalid strategic event detector limits")
        self.cooldown_s, self.periodic_s = cooldown_s, periodic_s
        self.dedupe_s, self.max_pending = dedupe_s, max_pending
        self.pending: list[StrategicEvent] = []
        self._last_by_key: dict[tuple[str, str], float] = {}
        self._last_request_s: float | None = None
        self._last_periodic_s: float | None = None

    def reset(self) -> None:
        self.pending.clear()
        self._last_by_key.clear()
        self._last_request_s = self._last_periodic_s = None

    def emit(self, kind: str, *, observation_id: str, scene_id: str,
             evidence: Iterable[str] = (), now: float | None = None) -> StrategicEvent | None:
        now = time.monotonic() if now is None else now
        key = (kind, scene_id)
        previous = self._last_by_key.get(key)
        if previous is not None and now - previous < self.dedupe_s:
            return None
        self._last_by_key[key] = now
        event = StrategicEvent(uuid.uuid4().hex, kind, self.PRIORITY.get(kind, 1),
                               observation_id, scene_id, now, tuple(evidence)[:12])
        if len(self.pending) >= self.max_pending:
            lowest = min(range(len(self.pending)), key=lambda i: self.pending[i].priority)
            if self.pending[lowest].priority >= event.priority:
                return event
            self.pending.pop(lowest)
        self.pending.append(event)
        self.pending.sort(key=lambda item: (-item.priority, item.monotonic_s))
        return event

    def observe(self, *, observation_id: str, scene_id: str, elapsed_s: float,
                evidence: Iterable[str] = (), stagnant: bool = False,
                action_loop: bool = False, controller_failure: bool = False,
                controller_handoff: bool = False, death_or_restart: bool = False,
                visible_progress: bool = False, mechanic_candidate: bool = False,
                now: float | None = None) -> list[StrategicEvent]:
        now = time.monotonic() if now is None else now
        emitted: list[StrategicEvent] = []
        if self._last_request_s is None and not self.pending:
            event = self.emit("episode_start", observation_id=observation_id,
                              scene_id=scene_id, evidence=("episode initialization",), now=now)
            if event:
                emitted.append(event)
        evidence = tuple(evidence)
        text = " ".join(map(str, evidence)).lower()
        death_or_restart = death_or_restart or any(word in text for word in ("death", "restart", "game over"))
        controller_handoff = controller_handoff or any(word in text for word in ("handoff", "handed off"))
        for enabled, kind in ((controller_failure, "controller_failure"),
                              (controller_handoff, "controller_handoff"),
                              (death_or_restart, "death_or_restart"),
                              ("scene_change" in set(evidence), "scene_change"),
                              (action_loop, "action_loop"), (stagnant, "stagnation"),
                              (visible_progress, "visible_progress"),
                              (mechanic_candidate, "mechanic_candidate")):
            if enabled:
                event = self.emit(kind, observation_id=observation_id, scene_id=scene_id,
                                  evidence=evidence, now=now)
                if event:
                    emitted.append(event)
        if self._last_periodic_s is None:
            self._last_periodic_s = elapsed_s
        elif elapsed_s - self._last_periodic_s >= self.periodic_s:
            event = self.emit("periodic_review", observation_id=observation_id,
                              scene_id=scene_id, evidence=("periodic reassessment",), now=now)
            if event:
                emitted.append(event)
            self._last_periodic_s = elapsed_s
        return emitted

    def can_request(self, now: float | None = None) -> bool:
        now = time.monotonic() if now is None else now
        urgent_lifecycle = any(item.kind == "controller_failure" and
                                "lifecycle_recovery_failed" in item.evidence
                                for item in self.pending)
        return bool(self.pending and (urgent_lifecycle or self._last_request_s is None or
                                      now - self._last_request_s >= self.cooldown_s))

    def take_for_request(self, now: float | None = None, *, limit: int = 8) -> tuple[StrategicEvent, ...]:
        now = time.monotonic() if now is None else now
        if not self.can_request(now):
            return ()
        selected = tuple(self.pending[:limit])
        del self.pending[:limit]
        self._last_request_s = now
        return selected


def assess_trial_outcome(trial: StrategyTrial, *, visual_change: float | None,
                         stagnant: bool | None, actual_input: bool,
                         objective_progress: bool = False) -> str:
    """Conservative assessment: activity alone cannot establish objective success."""
    if trial.status != "active":
        return trial.status
    if not actual_input:
        return "inconclusive"
    if objective_progress:
        trial.status = "successful"
    trial.observations.append({"visual_change": visual_change, "stagnant": stagnant,
                               "actual_input": actual_input,
                               "objective_progress": objective_progress})
    if (not objective_progress and len(trial.observations) >= 3 and
            sum(item["stagnant"] is True for item in trial.observations[-3:]) >= 3):
        trial.status = "ineffective"
    elif trial.status == "active" and visual_change is not None and visual_change > 0.08:
        trial.status = "active"
    return trial.status

