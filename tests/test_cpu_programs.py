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
    assert tracker.observe_reward("macro-1", reward=.5, confidence=.9,
        reward_event_id="delayed")
    assert not tracker.observe_reward("macro-1", reward=.5, confidence=.9,
        reward_event_id="delayed")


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


def test_completed_program_accepts_bounded_delayed_reward_and_repetition_policy():
    tracker = ExecutionProgressTracker(verification_window_s=10)
    record = tracker.start("macro", execution_type="macro", objective="collect",
        timestamp_s=1, max_repetitions=2, duration_budget_s=8)
    tracker.finish("macro", state="completed", reason="input sequence ended")
    assert tracker.observe_reward("macro", reward=.6, measurement_confidence=.9,
        semantic_confidence=.9, objective_relevance=.9, attribution_confidence=.9,
        reward_event_id="late", physical_dispatch_id="d1")
    assert tracker.repetition_policy("macro", applicable=True,
        remaining_budget_s=4) == "repeat_productive"
    assert tracker.repetition_policy("macro", applicable=False) == "interrupt"


def test_mechanics_experiment_requires_dispatch_and_assesses_outcome_once():
    memory = MechanicsMemory()
    hypothesis = MechanicsHypothesis("score", "scene|quiet", ("candidate-a",),
        "score rises", .9, {"kind": "indicator_change", "indicator_id": "score",
                            "direction": "increase"})
    memory.register(hypothesis)
    experiment = memory.start_experiment(hypothesis, candidate_id="candidate-a",
        observation_id="o1", timestamp_s=1, baseline={"indicators": {"score": 4}},
        context="scene|quiet", window_s=2)
    assert experiment is not None
    assert memory.observe_experiment(experiment.experiment_id, actual_input=False,
        dispatch_ids=(), observation_id="o2", timestamp_s=1.2,
        indicators={"score": 5}) == "awaiting_dispatch"
    assert memory.observe_experiment(experiment.experiment_id, actual_input=True,
        dispatch_ids=("dispatch-1",), observation_id="o3", timestamp_s=1.4,
        indicators={"score": 5}) == "confirmed"
    assert hypothesis.confirmations == 1
    assert memory.observe_experiment(experiment.experiment_id, actual_input=True,
        dispatch_ids=("dispatch-1",), observation_id="o4", timestamp_s=1.6,
        indicators={"score": 6}) == "unknown"


def test_mechanics_timeout_without_observation_is_uncertain_not_contradiction():
    memory = MechanicsMemory()
    hypothesis = MechanicsHypothesis("x", "any|context", ("candidate",), "appears", .5,
        {"kind": "entity_appearance", "entity_type": "target"})
    memory.register(hypothesis)
    experiment = memory.start_experiment(hypothesis, candidate_id="candidate",
        observation_id="o1", timestamp_s=1, baseline={"entity_types": []}, context="scene|context")
    assert experiment
    assert memory.observe_experiment(experiment.experiment_id, actual_input=True,
        dispatch_ids=("d",), observation_id="o2", timestamp_s=20,
        entities=None) == "uncertain"
    assert hypothesis.contradictions == 0


def test_machine_evaluable_program_conditions_distinguish_unavailable_evidence():
    assert ExecutionProgressTracker.condition_met({"kind": "indicator", "indicator_id": "x",
        "operator": "gte", "value": 4}, indicators={"x": 5}) is True
    assert ExecutionProgressTracker.condition_met({"kind": "indicator", "indicator_id": "missing",
        "operator": "gte", "value": 4}, indicators={}) is None
    assert ExecutionProgressTracker.condition_met({"kind": "entity_absent", "entity_type": "threat"},
        entities=[]) is True
