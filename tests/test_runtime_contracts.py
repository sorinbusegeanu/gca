from __future__ import annotations

import asyncio
from pathlib import Path
from types import SimpleNamespace

from env.action_executor import ActionExecutor
from harnesses.base import ActionOutcome, Decision, GameKnowledge, HarnessObservation, KnowledgeFact, ObservationFrame
from harnesses.runtime import (
    AssessmentSignal,
    ControllerFeedback,
    ControllerProposal,
    StrategicProposal,
    StrategicRequest,
)


def test_observation_contract_keeps_legacy_constructor_and_adds_optional_context() -> None:
    legacy = HarnessObservation(step_index=2, t=1.0, screenshot_path=Path("frame.png"))
    assert legacy.observation_id is None
    assert legacy.action_outcome is None

    observation = HarnessObservation(
        step_index=3,
        t=1.2,
        screenshot_path=Path("new.png"),
        episode_id="episode-1",
        observation_id="episode-1:3",
        captured_at_monotonic_s=12.0,
        recent_observations=(ObservationFrame(1.0, Path("old.png"), 11.8, 20),),
        action_outcome=ActionOutcome.from_result({
            "actions": [{"action": "press_key", "key": "Space"}],
            "errors": [],
        }),
        game_knowledge=GameKnowledge((KnowledgeFact("door", "open", 0.9, "episode-1:2"),)),
    )
    assert observation.action_outcome is not None
    assert observation.action_outcome.completed
    assert observation.game_knowledge is not None
    assert observation.game_knowledge.facts[0].value == "open"


def test_controller_proposals_are_episode_bound_and_expire() -> None:
    observation = HarnessObservation(
        step_index=4,
        t=0.8,
        episode_id="run-a",
        observation_id="run-a:4",
        captured_at_monotonic_s=20.0,
    )
    proposal = ControllerProposal(
        controller_id="cpu-explorer",
        decision=Decision(),
        episode_id="run-a",
        observation_id="run-a:4",
        source_observation_monotonic_s=20.0,
        created_at_monotonic_s=20.01,
        valid_until_monotonic_s=20.2,
    )
    assert proposal.is_valid_for(observation, 20.1)
    assert not proposal.is_valid_for(observation, 20.21)
    other_episode = HarnessObservation(step_index=0, t=0, episode_id="run-b")
    assert not proposal.is_valid_for(other_episode, 20.1)


def test_async_strategy_proposal_requires_fresh_observation_and_deadline() -> None:
    request = StrategicRequest(
        request_id="req-1",
        episode_id="run-a",
        observation_id="run-a:4",
        observation_monotonic_s=20.0,
        deadline_monotonic_s=21.0,
        objective="reach the exit",
    )
    proposal = StrategicProposal(request, Decision().plan, created_at_monotonic_s=20.4)
    current = HarnessObservation(
        step_index=5,
        t=1.0,
        episode_id="run-a",
        observation_id="run-a:5",
        captured_at_monotonic_s=20.5,
    )
    assert proposal.is_valid_for(current, 20.6)
    stale = HarnessObservation(
        step_index=8,
        t=2.0,
        episode_id="run-a",
        captured_at_monotonic_s=22.0,
    )
    assert not proposal.is_valid_for(stale, 22.0)


def test_action_outcome_rejects_empty_results_and_records_failures() -> None:
    assert ActionOutcome.from_result(None) is None
    outcome = ActionOutcome.from_result({"actions": [], "errors": [{"reason": "blocked"}]})
    assert outcome is not None
    assert not outcome.completed
    assert outcome.errors == ("blocked",)


def test_performance_feedback_contract_contains_agent_evidence_only() -> None:
    signal = AssessmentSignal(
        observation_id="run-a:5",
        measured_at_monotonic_s=20.5,
        progress=0.25,
        visual_change=0.1,
        stagnated=False,
        evidence=("player moved closer to visible exit",),
    )
    feedback = ControllerFeedback("run-a", "cpu-explorer", signal, {"game_speed": 1.0})
    assert feedback.assessment.progress == 0.25
    assert not hasattr(feedback.assessment, "evaluator_score")


def test_action_executor_releases_held_keyboard_and_mouse_inputs() -> None:
    class Keyboard:
        def __init__(self) -> None:
            self.released: list[str] = []

        async def up(self, key: str) -> None:
            self.released.append(key)

    class Mouse:
        def __init__(self) -> None:
            self.released: list[str] = []

        async def up(self, *, button: str) -> None:
            self.released.append(button)

    keyboard, mouse = Keyboard(), Mouse()
    executor = ActionExecutor(SimpleNamespace(keyboard=keyboard, mouse=mouse), None)
    executor._pressed_keys = {"ArrowLeft"}
    executor._pressed_mouse_buttons = {"left"}
    result = asyncio.run(executor.release_all_inputs())
    assert keyboard.released == ["ArrowLeft"]
    assert mouse.released == ["left"]
    assert not executor._pressed_keys
    assert not executor._pressed_mouse_buttons
    assert result["success"]
    assert all(item["success"] for item in result["released"])


def test_action_executor_preserves_and_reports_failed_input_release() -> None:
    class Keyboard:
        async def up(self, _key: str) -> None:
            raise RuntimeError("synthetic release failure")

    events = []
    executor = ActionExecutor(SimpleNamespace(keyboard=Keyboard(),
        mouse=SimpleNamespace(up=lambda **_kwargs: None)), None, on_input=events.append)
    executor._pressed_keys = {"ArrowLeft"}
    result = asyncio.run(executor.release_all_inputs())
    assert not result["success"]
    assert result["remaining_keys"] == ["ArrowLeft"]
    assert events[0]["event"] == "input_release"
    assert events[0]["success"] is False
