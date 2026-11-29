"""Pluggable automated game-playing harnesses."""

from .actions import ActionContract, ActionContractError, ActionPlan
from .base import (
    ActionOutcome,
    AgentHarness,
    Decision,
    GameKnowledge,
    HarnessContext,
    HarnessObservation,
    KnowledgeFact,
    ObservationFrame,
)
from .runtime import (
    ActionAuthority,
    AsyncStrategicReasoner,
    AssessmentSignal,
    ControllerFeedback,
    ControllerProposal,
    ControllerSelector,
    GameplayController,
    PerformanceAssessor,
    StrategicProposal,
    StrategicRequest,
    StrategicGuidance,
)

__all__ = [
    "ActionContract",
    "ActionContractError",
    "ActionAuthority",
    "ActionOutcome",
    "ActionPlan",
    "AsyncStrategicReasoner",
    "AssessmentSignal",
    "AgentHarness",
    "Decision",
    "ControllerFeedback",
    "ControllerProposal",
    "ControllerSelector",
    "GameplayController",
    "GameKnowledge",
    "HarnessContext",
    "HarnessObservation",
    "KnowledgeFact",
    "ObservationFrame",
    "PerformanceAssessor",
    "StrategicProposal",
    "StrategicRequest",
    "StrategicGuidance",
]
