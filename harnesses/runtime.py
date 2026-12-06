"""Optional V1.1 contracts for controllers and asynchronous strategic reasoning.

These interfaces describe proposals only. Browser input remains the responsibility
of the episode orchestrator and its single ActionExecutor.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol

from .actions import ActionPlan, CompiledActionProgram
from .base import Decision, HarnessContext, HarnessObservation


@dataclass(frozen=True, slots=True)
class ControllerProposal:
    """A controller decision tied to the episode and observation that produced it."""

    controller_id: str
    decision: Decision
    episode_id: str | None
    observation_id: str | None
    source_observation_monotonic_s: float | None
    created_at_monotonic_s: float
    valid_until_monotonic_s: float
    priority: int = 0
    max_observation_age_s: float = 1.0
    macro_proposal: "StrategicProposal | None" = None
    # Stable candidate identity selected by a CPU controller. This is copied into
    # executor events so visual outcomes can be attributed only to dispatched input.
    candidate_id: str | None = None
    candidate_trial_id: str | None = None
    candidate_context_key: str | None = None
    candidate_scene_id: str | None = None
    release_inputs: bool = False

    def is_valid_for(self, observation: HarnessObservation, now_monotonic_s: float) -> bool:
        """Reject expired, future-dated, cross-episode, or stale observations."""
        if self.valid_until_monotonic_s < now_monotonic_s:
            return False
        if self.created_at_monotonic_s > now_monotonic_s:
            return False
        if self.episode_id is not None and observation.episode_id is not None:
            if self.episode_id != observation.episode_id:
                return False
        if self.source_observation_monotonic_s is not None:
            age = now_monotonic_s - self.source_observation_monotonic_s
            if age < 0 or age > self.max_observation_age_s:
                return False
        return True


@dataclass(frozen=True, slots=True)
class StrategicRequest:
    """Immutable provenance and deadline for one background model request."""

    request_id: str
    episode_id: str
    observation_id: str
    observation_monotonic_s: float
    deadline_monotonic_s: float
    objective: str
    source_scene_hash: str | None = None
    source_scene_id: str | None = None
    source_frame_id: int | str | None = None
    source_capture_timestamp_monotonic_s: float | None = None
    source_capture_timestamp_uncertain: bool = False
    candidate_ids: tuple[str, ...] = ()
    # Host-only provenance path; never serialized to model/controller context.
    source_screenshot_path: str | None = None
    # Original viewport pointer position for the screenshot that produced this
    # request. This survives request-observation compaction for source-grounded
    # cursor/entity disambiguation.
    source_pointer_normalized: tuple[float, float] | None = None
    # Snapshot of the active generated controller targeted by a strategic directive.
    target_controller_id: str | None = None
    target_controller_version: str | None = None
    triggering_events: tuple[dict[str, Any], ...] = ()
    lifecycle_state: str | None = None
    lifecycle_evidence_key: tuple[Any, ...] | None = None
    request_type: str = "minimal_coaching"


@dataclass(frozen=True, slots=True)
class StrategicProposal:
    """A model proposal that must be freshness-checked before arbitration."""

    request: StrategicRequest
    plan: ActionPlan
    created_at_monotonic_s: float
    usage: dict[str, Any] = field(default_factory=dict)
    rationale: str | None = None
    max_observation_age_s: float = 1.0
    guidance: "StrategicGuidance | None" = None
    immediate_action: dict[str, Any] | None = None
    guidance_max_age_s: float = 30.0
    action_program: CompiledActionProgram | None = None
    response_mode: str = "strategic"
    response_reason: str | None = None
    program_applicability: str | None = None
    proposal_id: str = ""
    macro_id: str | None = None
    staged_strategic_update: dict[str, Any] | None = None
    applicability_conditions: dict[str, Any] = field(default_factory=dict)
    context_fingerprint: str | None = None
    guidance_candidate_ids: tuple[str, ...] = ()
    generated_controller: Any | None = None
    generated_runtime: Any | None = None
    controller_id: str | None = None
    controller_decision: str = "continue"
    repetition_count: int = 0
    program_budget_s: float = 15.0

    def is_valid_for(self, observation: HarnessObservation, now_monotonic_s: float) -> bool:
        if now_monotonic_s > self.request.deadline_monotonic_s:
            return False
        if self.created_at_monotonic_s > now_monotonic_s:
            return False
        if observation.episode_id != self.request.episode_id:
            return False
        age = now_monotonic_s - self.request.observation_monotonic_s
        if age < 0 or age > self.max_observation_age_s:
            return False
        return True

    def is_guidance_valid_for(self, observation: HarnessObservation, now_monotonic_s: float,
                              *, scene_changed: bool = False,
                              scene_id: str | None = None) -> bool:
        """Strategic context can outlive its source frame, but never its episode/deadline."""
        if self.guidance is None or scene_changed or now_monotonic_s > self.request.deadline_monotonic_s:
            return False
        if self.created_at_monotonic_s > now_monotonic_s:
            return False
        if observation.episode_id != self.request.episode_id:
            return False
        age = now_monotonic_s - self.request.observation_monotonic_s
        if age < 0 or age > self.guidance_max_age_s:
            return False
        if (self.guidance.scene_dependent and scene_id is not None and
                self.request.source_scene_id is not None and
                scene_id != self.request.source_scene_id):
            return False
        return True

    def is_action_program_valid_for(
        self, observation: HarnessObservation, now_monotonic_s: float,
        *, scene_id: str | None = None,
    ) -> bool:
        """Check program provenance at actual arbitration/execution time."""
        return not self.action_program_provenance_failures(
            observation, now_monotonic_s, scene_id=scene_id)

    def action_program_provenance_failures(
        self, observation: HarnessObservation, now_monotonic_s: float,
        *, scene_id: str | None = None,
    ) -> tuple[str, ...]:
        """Return precise program age, episode, scene and deadline failures."""
        program = self.action_program
        failures = []
        if program is None:
            return ("program_missing",)
        if now_monotonic_s > self.request.deadline_monotonic_s:
            failures.append("request_deadline_expired")
        if self.created_at_monotonic_s > now_monotonic_s:
            failures.append("proposal_created_in_future")
        if observation.episode_id != self.request.episode_id:
            failures.append("episode_mismatch")
        age = now_monotonic_s - self.request.observation_monotonic_s
        if age < 0:
            failures.append("source_observation_in_future")
        elif age > program.max_observation_age_s:
            failures.append("source_observation_too_old")
        if (program.scene_dependent and scene_id is not None and
                self.request.source_scene_id is not None and
                scene_id != self.request.source_scene_id):
            failures.append("scene_mismatch")
        return tuple(failures)


@dataclass(frozen=True, slots=True)
class StrategicGuidance:
    """Normalized model-independent strategy produced from public observations."""

    scene_interpretation: str
    immediate_objective: str
    discovered_mechanics: tuple[str, ...] = ()
    preferred_actions: tuple[str, ...] = ()
    ineffective_actions: tuple[str, ...] = ()
    recommended_trial_duration_s: float | None = None
    rationale: str = ""
    scene_dependent: bool = True
    decision: str = "continue"
    expected_outcomes: tuple[str, ...] = ()
    reassessment_conditions: tuple[str, ...] = ()
    confidence: float = 0.5
    objective_id: str | None = None


@dataclass(frozen=True, slots=True)
class AssessmentSignal:
    """Agent-visible progress evidence; trusted evaluator scores are not represented."""

    observation_id: str
    measured_at_monotonic_s: float
    progress: float | None = None
    visual_change: float | None = None
    stagnated: bool | None = None
    evidence: tuple[str, ...] = ()
    confidence: float = 1.0
    source_frame_id: int | None = None
    new_evidence: bool = True


@dataclass(frozen=True, slots=True)
class ControllerFeedback:
    """A per-episode learning signal derived from permitted assessment evidence."""

    episode_id: str
    controller_id: str
    assessment: AssessmentSignal
    context_features: dict[str, float] = field(default_factory=dict)


class PerformanceAssessor(Protocol):
    """Compare public observations and action outcomes for progress/stagnation."""

    async def assess(
        self,
        previous: HarnessObservation | None,
        current: HarnessObservation,
    ) -> AssessmentSignal: ...


class ControllerSelector(Protocol):
    """Future UCB/contextual-bandit boundary; not active in V0/V1/V1.1."""

    def select(self, context_features: dict[str, float], controller_ids: tuple[str, ...]) -> str: ...

    def update(self, feedback: ControllerFeedback) -> None: ...


class GameplayController(Protocol):
    """Common lifecycle for CPU explorers, VLMs, macros and closed-loop code."""

    controller_id: str

    async def activate(self, context: HarnessContext) -> None: ...

    async def decide(self, observation: HarnessObservation) -> ControllerProposal: ...

    async def interrupt(self, reason: str) -> None: ...

    async def close(self) -> None: ...


class AsyncStrategicReasoner(Protocol):
    """Provider-neutral background reasoning interface; implementations own transport."""

    async def propose(
        self, request: StrategicRequest, observation: HarnessObservation
    ) -> StrategicProposal: ...

    async def cancel(self, request_id: str) -> None: ...


class ActionAuthority(Protocol):
    """The sole runtime capability permitted to mutate browser input state."""

    async def execute_actions(self, actions: list[dict[str, Any]]) -> None: ...

    async def release_all_inputs(self) -> None: ...


__all__ = [
    "ActionAuthority",
    "AsyncStrategicReasoner",
    "AssessmentSignal",
    "ControllerFeedback",
    "ControllerProposal",
    "ControllerSelector",
    "GameplayController",
    "PerformanceAssessor",
    "StrategicProposal",
    "StrategicRequest",
    "StrategicGuidance",
]
