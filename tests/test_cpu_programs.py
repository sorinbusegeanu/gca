from harnesses.cpu.programs import (ExecutionProgressTracker, MechanicsHypothesis,
                                    MechanicsMemory)


def test_execution_progress_tracks_goals_rewards_and_terminal_state():
    tracker = ExecutionProgressTracker()
    record = tracker.start("macro-1", execution_type="macro", objective="collect",
        expected_progress=("resource count rises",), applicability={"scene": "mine"}, timestamp_s=1)
    assert tracker.observe_progress("macro-1", .2, confidence=.9, timestamp_s=2) == "baseline"
    assert tracker.observe_progress("macro-1", .4, confidence=.9, timestamp_s=3) == "continue"
    assert tracker.observe_reward("macro-1", reward=.5, confidence=.9, physical_dispatch_id="d1")
    assert record.positive_rewards == .5 and record.attributed_actions == ["d1"]
    assert tracker.finish("macro-1", state="completed", reason="objective reached").terminal_state == "completed"
    assert not tracker.observe_reward("macro-1", reward=.5, confidence=.9)


def test_mechanics_memory_requires_actual_execution_and_ranks_uncertainty():
    memory = MechanicsMemory()
    hypothesis = MechanicsHypothesis("dig", "cave", ("click target",), "tile disappears", .9)
    memory.register(hypothesis)
    assert not memory.observe("dig", actual_input=False, outcome_matches=True,
                              execution_id="e", observation_id="o1", confidence=.9)
    assert memory.observe("dig", actual_input=True, outcome_matches=True,
                          execution_id="e", observation_id="o2", confidence=.9)
    assert hypothesis.confirmations == 1 and hypothesis.confidence > .5
    assert memory.prioritize(context="cave")[0] is hypothesis
