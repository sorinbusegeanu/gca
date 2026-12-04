from harnesses.cpu.programs import (ExecutionProgressTracker, MechanicsHypothesis,
                                    MechanicsMemory)
import pytest
import json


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


def test_program_execution_window_adapts_to_observed_progress():
    tracker = ExecutionProgressTracker()
    record = tracker.start("p", execution_type="macro", objective="progress",
        timestamp_s=0, recommended_window_s=1.0)
    assert tracker.observe_progress("p", .2, confidence=.9, timestamp_s=1) == "baseline"
    assert tracker.observe_progress("p", .4, confidence=.9, timestamp_s=2) == "continue"
    longer = record.recommended_window_s
    assert longer > 1.0
    tracker.observe_reward("p", reward=-.5, confidence=.9)
    assert record.recommended_window_s < longer
    assert tracker.records["p"].last_progress == .4


def test_repeated_program_measurements_do_not_count_as_stagnation_windows():
    tracker = ExecutionProgressTracker()
    record = tracker.start("p", execution_type="macro", objective="collect", timestamp_s=0)
    assert tracker.observe_progress("p", .4, confidence=.9, timestamp_s=1,
        measurement_id="obs-1") == "baseline"
    assert tracker.observe_progress("p", .4, confidence=.9, timestamp_s=1.01,
        measurement_id="obs-1") == "duplicate"
    assert tracker.observe_progress("p", .4, confidence=.9, timestamp_s=1.1,
        measurement_id="obs-2") == "too_soon"
    assert record.stagnant_windows == 0
    assert tracker.observe_progress("p", .4, confidence=.9, timestamp_s=2,
        measurement_id="obs-2") == "continue"
    assert record.stagnant_windows == 1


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


def test_mechanics_experiment_expires_without_physical_dispatch():
    memory = MechanicsMemory()
    hypothesis = MechanicsHypothesis("x", "any|context", ("candidate",), "appears", .5,
        {"kind": "entity_appearance", "entity_type": "target"})
    memory.register(hypothesis)
    experiment = memory.start_experiment(hypothesis, candidate_id="candidate",
        observation_id="o1", timestamp_s=1, baseline={"entity_types": []},
        context="scene|context", window_s=1)
    assert experiment
    assert memory.observe_experiment(experiment.experiment_id, actual_input=False,
        dispatch_ids=(), observation_id="o2", timestamp_s=3,
        entities=[]) == "uncertain"
    assert experiment.terminal and hypothesis.contradictions == 0


def test_mechanics_expected_outcome_confirms_immediately_and_false_waits_until_deadline():
    memory = MechanicsMemory()
    hypothesis = MechanicsHypothesis("x", "any|context", ("candidate",), "score rises", .5,
        {"kind": "indicator_change", "indicator_id": "score", "direction": "increase"})
    memory.register(hypothesis)
    experiment = memory.start_experiment(hypothesis, candidate_id="candidate",
        observation_id="o1", timestamp_s=1, baseline={"indicators": {"score": 2}},
        context="scene|context", window_s=2, trial_id="trial")
    assert experiment
    assert memory.observe_experiment(experiment.experiment_id, actual_input=True,
        dispatch_ids=("dispatch",), observation_id="o2", timestamp_s=1.2,
        indicators={"score": 3}) == "confirmed"
    assert hypothesis.confirmations == 1

    other = MechanicsHypothesis("y", "any|context", ("candidate",), "score rises", .5,
        {"kind": "indicator_change", "indicator_id": "score", "direction": "increase"})
    memory.register(other)
    second = memory.start_experiment(other, candidate_id="candidate",
        observation_id="o3", timestamp_s=2, baseline={"indicators": {"score": 2}},
        context="scene|context", window_s=2)
    assert memory.observe_experiment(second.experiment_id, actual_input=True,
        dispatch_ids=("d2",), observation_id="o4", timestamp_s=2.1,
        indicators={"score": 2}) == "awaiting_evidence"
    assert memory.observe_experiment(second.experiment_id, actual_input=True,
        dispatch_ids=("d2",), observation_id="o5", timestamp_s=5,
        indicators={"score": 2}) == "contradicted"
    assert other.contradictions == 1


def test_program_metrics_with_reward_ids_are_json_serializable():
    tracker = ExecutionProgressTracker()
    tracker.start("p", execution_type="macro", objective="goal", timestamp_s=1)
    assert tracker.observe_reward("p", reward=.5, confidence=.9, reward_event_id="r-2")
    assert tracker.observe_reward("p", reward=.4, confidence=.9, reward_event_id="r-1")
    payload = json.loads(json.dumps(tracker.records["p"].to_dict()))
    assert payload["reward_event_ids"] == ["r-1", "r-2"]


def test_mechanics_preference_can_select_candidate_before_cpu_trial_starts():
    from harnesses.cpu import AdaptiveExplorer
    explorer = AdaptiveExplorer()
    explorer.candidates = [{"action": "set_keys", "keys": ["ArrowLeft"]},
                           {"action": "set_keys", "keys": ["ArrowRight"]}]
    target = explorer._action_id(1, explorer.candidates[1])
    explorer.set_mechanics_preferences({target: .4})
    index, rationale = explorer._select("scene|context", force_explore=False)
    assert index == 1
    assert "mechanics experiment" in rationale


def test_confirmed_mechanics_reinforces_only_its_applicable_cpu_action():
    from harnesses.cpu import AdaptiveExplorer
    memory = MechanicsMemory()
    hypothesis = MechanicsHypothesis("jump", "scene|platform", ("candidate-right",),
        "player reaches platform", .9,
        {"kind": "target_state", "entity_type": "player", "state": "on_platform"})
    memory.register(hypothesis)
    assert memory.observe("jump", actual_input=True, outcome_matches=True,
        execution_id="experiment-1", observation_id="obs-1", confidence=.9)
    explorer = AdaptiveExplorer()
    explorer.candidates = [{"action": "set_keys", "keys": ["ArrowLeft"]},
                           {"_candidate_key": "candidate-right", "action": "set_keys",
                            "keys": ["ArrowRight"]}]
    candidate = explorer._action_id(1, explorer.candidates[1])
    if MechanicsMemory.applicable(hypothesis, "scene|platform|objective-goal"):
        explorer.set_mechanics_preferences({candidate: min(.5, .5 * hypothesis.confidence)})
    assert explorer._select("ctx", force_explore=False)[0] == 1
    assert not MechanicsMemory.applicable(hypothesis, "other-scene|platform|objective-goal")


def test_action_sequences_learn_success_and_failure_and_dedupe_outcomes():
    from harnesses.cpu.programs import ActionSequenceMemory
    memory = ActionSequenceMemory()
    for trial, candidate in (("t1", "move"), ("t2", "interact"),
                             ("t3", "avoid"), ("t4", "wait")):
        assert memory.record_trial(trial_id=trial, candidate_id=candidate,
            scene_id="scene", context_key="ctx", objective_id="collect", target_id="resource-1")
    assert memory.observe_outcome(event_id="success", trial_ids=("t2",), reward=.8) == 1
    assert memory.observe_outcome(event_id="success", trial_ids=("t2",), reward=.8) == 0
    assert memory.action_preferences(context_key="ctx", objective_id="collect")["move"] > 0
    assert memory.action_preferences(context_key="ctx", objective_id="collect",
        scene_id="other-scene") == {}
    assert memory.observe_outcome(event_id="failure", trial_ids=("t4",), reward=-.8) == 3
    preferences = memory.action_preferences(context_key="ctx", objective_id="collect")
    assert preferences["move"] > 0 and preferences["avoid"] < 0
    summary = memory.summary(context_key="ctx", objective_id="collect")
    assert summary["successful_sequences"][0]["actions"] == ["move", "interact"]
    assert summary["ineffective_sequences"][0]["actions"] == ["avoid", "wait"]
    from harnesses.cpu import AdaptiveExplorer
    explorer = AdaptiveExplorer()
    explorer.candidates = [{"_candidate_key": "move", "action": "press_key", "key": "ArrowUp"},
                           {"_candidate_key": "avoid", "action": "press_key", "key": "ArrowDown"}]
    move_id = explorer._action_id(0, explorer.candidates[0])
    avoid_id = explorer._action_id(1, explorer.candidates[1])
    learned = ActionSequenceMemory()
    learned.record_trial(trial_id="a", candidate_id=move_id, scene_id="s", context_key="c", objective_id="o")
    learned.record_trial(trial_id="b", candidate_id=explorer._action_id(1, {"_candidate_key": "interact"}),
        scene_id="s", context_key="c", objective_id="o")
    learned.observe_outcome(event_id="ok", trial_ids=("b",), reward=1)
    learned.record_trial(trial_id="c", candidate_id=avoid_id, scene_id="s", context_key="c", objective_id="o")
    learned.record_trial(trial_id="d", candidate_id=explorer._action_id(1, {"_candidate_key": "wait"}),
        scene_id="s", context_key="c", objective_id="o")
    learned.observe_outcome(event_id="bad", trial_ids=("d",), reward=-1)
    explorer.set_sequence_preferences(learned.action_preferences(context_key="c", objective_id="o"))
    assert explorer._select("new-scene", force_explore=False)[0] == 0


def test_delayed_mechanics_outcome_confirms_once_and_duplicate_observation_is_ignored():
    memory = MechanicsMemory()
    hypothesis = MechanicsHypothesis("move", "any|", ("candidate",), "score rises", .8,
        {"kind": "indicator_change", "indicator_id": "score", "direction": "increase"})
    memory.register(hypothesis)
    experiment = memory.start_experiment(hypothesis, candidate_id="candidate",
        observation_id="start", timestamp_s=10,
        baseline={"indicators": {"score": 1}}, context="scene|quiet", window_s=2)
    assert memory.observe_experiment(experiment.experiment_id, actual_input=True,
        dispatch_ids=("physical-1",), observation_id="pending", timestamp_s=10.5,
        indicators={"score": 1}) == "awaiting_evidence"
    assert memory.observe_experiment(experiment.experiment_id, actual_input=True,
        dispatch_ids=("physical-1",), observation_id="pending", timestamp_s=10.6,
        indicators={"score": 2}) == "awaiting_evidence"
    assert memory.observe_experiment(experiment.experiment_id, actual_input=True,
        dispatch_ids=("physical-1",), observation_id="later", timestamp_s=11,
        indicators={"score": 2}) == "confirmed"
    assert hypothesis.confirmations == 1


def test_objective_reward_changes_selection_only_in_matching_context():
    from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
    explorer = AdaptiveExplorer(ExplorerConfig(objective_reward_enabled=True))
    explorer.candidates = [{"action": "press_key", "key": "ArrowLeft"},
                           {"action": "press_key", "key": "ArrowRight"}]
    left, right = (explorer._action_id(index, action)
                   for index, action in enumerate(explorer.candidates))
    for action_id in (left, right):
        explorer.stats[("ctx", action_id)] = [0.0, 10.0]
    for index, (action_id, value) in enumerate(((left, .8), (right, -.8))):
        assert explorer.apply_objective_reward(event_id=f"reward-{index}",
            candidate_id=action_id, context_key="ctx", reward=value, confidence=.9,
            source_observation_id=f"obs-{index}", trial_ids=(f"trial-{index}",),
            physical_dispatch_ids=(f"dispatch-{index}",))
    assert explorer._select("ctx", force_explore=False)[0] == 0
    # The same stable action has no objective preference in another context.
    explorer.set_sequence_preferences({})
    assert explorer._trial_stat("unrelated", left)[1] == 0


def test_machine_evaluable_program_conditions_distinguish_unavailable_evidence():
    assert ExecutionProgressTracker.condition_met({"kind": "indicator", "indicator_id": "x",
        "operator": "gte", "value": 4}, indicators={"x": 5}) is True
    assert ExecutionProgressTracker.condition_met({"kind": "indicator", "indicator_id": "missing",
        "operator": "gte", "value": 4}, indicators={}) is None
    assert ExecutionProgressTracker.condition_met({"kind": "entity_absent", "entity_type": "threat"},
        entities=[]) is True
