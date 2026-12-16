"""Small public boundary between automated agents and the game runtime."""

# Modified by GCA: adds the sanitized player-facing task context and inference timing.
# Original Game2Player code remains under Apache-2.0; see THIRD_PARTY_NOTICES.md.

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal, Protocol

from .actions import ActionContract, ActionPlan


ObservationMode = Literal["state", "screenshot"]


@dataclass(frozen=True, slots=True)
class ObservationFrame:
    """A visual frame and its game-clock and host-clock timestamps."""

    t: float
    screenshot_path: Path
    captured_at_monotonic_s: float | None = None
    frame_number: int | None = None
    capture_completed_monotonic_s: float | None = None
    capture_timestamp_uncertain: bool = False


@dataclass(frozen=True, slots=True)
class ActionOutcome:
    """Player-visible result of the last action program; evaluator data is excluded."""

    actions: tuple[dict[str, Any], ...] = ()
    completed: bool = True
    errors: tuple[str, ...] = ()
    program_status: str | None = None
    program_reason: str | None = None
    input_events: tuple[dict[str, Any], ...] = ()
    execution_events: tuple[dict[str, Any], ...] = ()

    @classmethod
    def from_result(cls, result: dict[str, Any] | None) -> ActionOutcome | None:
        if not result:
            return None
        actions = result.get("actions") or ()
        errors = result.get("errors") or ()
        macro_event = result.get("macro_event") if isinstance(result.get("macro_event"), dict) else {}
        return cls(
            actions=tuple(dict(action) for action in actions if isinstance(action, dict)),
            completed=not errors and macro_event.get("status") not in {"interrupted", "failed", "cancelled"},
            errors=tuple(
                str(error.get("reason", error)) if isinstance(error, dict) else str(error)
                for error in errors
            ),
            program_status=str(macro_event.get("status")) if macro_event.get("status") else None,
            program_reason=str(macro_event.get("reason")) if macro_event.get("reason") else None,
            input_events=tuple(dict(item) for item in result.get("actual_inputs", ())
                               if isinstance(item, dict)),
            execution_events=tuple(dict(item) for item in result.get("execution_events", ())
                                   if isinstance(item, dict)),
        )


@dataclass(frozen=True, slots=True)
class KnowledgeFact:
    """A small, agent-visible claim grounded in an observation."""

    key: str
    value: str
    confidence: float = 1.0
    source_observation_id: str | None = None


@dataclass(frozen=True, slots=True)
class GameKnowledge:
    """Structured agent-side world knowledge, separate from evaluator state."""

    facts: tuple[KnowledgeFact, ...] = ()
    updated_at_monotonic_s: float | None = None


@dataclass(frozen=True, slots=True)
class HarnessContext:
    game_id: str
    game: Any
    task: Any | None
    action_contract: ActionContract
    # The episode's random seed (game instance), for harnesses that seed sampling with it.
    seed: int | None = None


@dataclass(frozen=True, slots=True)
class PublicTaskInstructions:
    """Task fields permitted in a screenshot-based agent's context."""

    task_prompt: str


@dataclass(frozen=True, slots=True)
class HarnessObservation:
    step_index: int
    t: float
    policy_state: dict[str, Any] | None = None
    screenshot_path: Path | None = None
    previous_result: dict[str, Any] | None = None
    # Optional real-time benchmark fields. These are public observation metadata;
    # evaluator state remains outside the harness interface.
    remaining_s: float | None = None
    frame_history: tuple[tuple[float, Path], ...] = ()
    # Public, GGA-style real-time state. Evaluator data must never be placed here.
    public_info: dict[str, Any] | None = None
    held_state: dict[str, Any] | None = None
    program_left_s: float | None = None
    last_action: dict[str, Any] | None = None
    frame_number: int | None = None
    # Optional V1.1 metadata. `t` remains the episode/game clock for compatibility.
    episode_id: str | None = None
    observation_id: str | None = None
    captured_at_monotonic_s: float | None = None
    capture_completed_monotonic_s: float | None = None
    capture_timestamp_uncertain: bool = False
    recent_observations: tuple[ObservationFrame, ...] = ()
    action_outcome: ActionOutcome | None = None
    game_knowledge: GameKnowledge | None = None
    # Incremented by the visual controller when a significant scene transition occurs.
    scene_id: str | None = None
    # Bounded, episode-local model context selected by a memory-owning harness.
    memory_context: tuple[Any, ...] = ()
    # Benchmark-owned persistent copy, for memory that outlives VLM scratch cleanup.
    screenshot_archive_path: Path | None = None
    # Shared immutable dual-resolution pixels produced by the capture worker.
    visual_frame: Any | None = None
    visual_results: dict[str, Any] = field(default_factory=dict)
    # Official GGA JPEG, retained in memory for adapters that consume it directly.
    image_bytes: bytes | None = None
    runtime_timings: dict[str, float] = field(default_factory=dict)
    # Official Lumine feedback uses a stable index for every GGA screenshot,
    # including screenshots observed while another controller owns gameplay.
    observation_index: int | None = None
    execution_history: tuple[dict[str, Any], ...] = ()


@dataclass(slots=True)
class Decision:
    plan: ActionPlan = field(default_factory=ActionPlan.empty)
    thinking: str | None = None
    note: str | None = None
    model_output: str | None = None
    # Why the model stopped generating (e.g. "length" when the output budget ran out).
    finish_reason: str | None = None
    # The agent's statement that the game itself is broken; ends the episode.
    report: str | None = None
    # The provider's token usage for this decision, as it reported it.
    usage: dict[str, Any] | None = None
    # Dedicated structured provider response, kept separate from explanatory notes.
    structured_response: dict[str, Any] | None = None
    # Exact serialized backend request captured for reproducibility/audit; callers
    # should redact embedded image bytes before persisting it.
    model_request: str | None = None
    model_raw_response: str | None = None
    provider_metadata: dict[str, Any] | None = None
    model_screenshot_references: list[dict[str, Any]] | None = None
    # GCA addition: wall-clock time spent obtaining this agent decision.
    inference_latency_s: float | None = None
    stop: bool = False
    counts_as_step: bool = True


class AgentHarness(Protocol):
    """A stateful agent that turns observations into canonical action plans."""

    observation_mode: ObservationMode
    step_interval_s: float
    actor_metadata: dict[str, Any]
    action_contract: ActionContract
    page_init_scripts: tuple[str, ...]

    async def reset(self, context: HarnessContext) -> None: ...

    async def step(self, observation: HarnessObservation) -> Decision: ...

    async def close(self) -> None: ...


__all__ = [
    "ActionOutcome",
    "AgentHarness",
    "Decision",
    "GameKnowledge",
    "HarnessContext",
    "HarnessObservation",
    "KnowledgeFact",
    "ObservationFrame",
    "ObservationMode",
    "PublicTaskInstructions",
]
