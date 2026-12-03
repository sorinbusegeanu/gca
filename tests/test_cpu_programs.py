from harnesses.cpu.programs import (ExecutionProgressTracker, MechanicsHypothesis,
                                    MechanicsMemory)
import pytest


def test_execution_progress_tracks_goals_rewards_and_terminal_state():
    tracker = ExecutionProgressTracker()
    record = tracker.start("macro-1", execution_type="macro", objective="collect",
        expected_progress=("resource count rises",), applicability={"scene": "mine"}, timestamp_s=1)
    assert tracker.observe_progress("macro-1", .2, confidence=.9, timestamp_s=2) == "baseline"
    assert tracker.observe_progress("macro-1", .4, confidence=.9, timestamp_s=3) == "continue"
    assert tracker.observe_reward("macro-1", reward=.5, confidence=.9, physical_dispatch_id="d1")
    assert record.positive_rewards == .45 and record.attributed_actions == ["d1"]
    assert tracker.finish("macro-1", state="completed", reason="objective reached").terminal_state == "completed"
    assert not tracker.observe_reward("macro-1", reward=.5, confidence=.9)


def test_program_reward_uses_independent_confidences_and_deduplicates_event_ids():
    tracker = ExecutionProgressTracker()
    record = tracker.start("p", execution_type="macro", objective="progress",
        timestamp_s=0)
    args = dict(measurement_confidence=.8, semantic_confidence=.8,
        objective_relevance=.8, attribution_confidence=.8, reward_event_id="r1",
        thresholds=(.45, .5, .5, .7), physical_dispatch_id="dispatch")
    assert tracker.observe_reward("p", reward=.5, **args)
    assert record.positive_rewards == pytest.approx(.5 * (.8 ** 4))
    assert not tracker.observe_reward("p", reward=.5, **args)


def test_low_confidence_progress_does_not_replace_confirmed_baseline():
    tracker = ExecutionProgressTracker()
    tracker.start("p", execution_type="controller", objective="reach", timestamp_s=0)
    assert tracker.observe_progress("p", .4, confidence=.9, timestamp_s=1) == "baseline"
    assert tracker.observe_progress("p", .9, confidence=.2, timestamp_s=2) == "uncertain"
    assert tracker.records["p"].last_progress == .4


def test_mechanics_memory_requires_actual_execution_and_ranks_uncertainty():
    memory = MechanicsMemory()
    hypothesis = MechanicsHypothesis("dig", "cave", ("click target",), "tile disappears", .9)
    memory.register(hypothesis)
    assert not memory.observe("dig", actual_input=False, outcome_matches=True,
                              execution_id="e", observation_id="o1", confidence=.9)
    assert memory.observe("dig", actual_input=True, outcome_matches=True,
                          execution_id="e", observation_id="o2", confidence=.9)
    assert not memory.observe("dig", actual_input=True, outcome_matches=True,
                              execution_id="e", observation_id="o2", confidence=.9)
    assert hypothesis.confirmations == 1 and hypothesis.confidence > .5
    assert memory.prioritize(context="cave")[0] is hypothesis
