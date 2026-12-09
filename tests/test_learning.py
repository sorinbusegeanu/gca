import json

from harnesses.learning import CorrectiveAdaptationRouter, GameKnowledgeStore


def test_failure_signals_route_to_specific_correction_domains():
    router = CorrectiveAdaptationRouter()

    lifecycle = router.route("lifecycle_recovery_exhausted", {
        "observation_id": "obs-4", "evidence": ["start cue visible"]})
    tracking = router.route("player_track_lost", {
        "observation_id": "obs-5", "evidence": ["confirmed input, no current track"]})

    assert lifecycle.domain == "lifecycle_recognition"
    assert lifecycle.request_type == "lifecycle_recovery"
    assert tracking.domain == "tracking"
    assert tracking.request_type == "entity_discovery"
    assert lifecycle.correction_id != tracking.correction_id


def test_failure_routing_covers_gameplay_failure_domains():
    router = CorrectiveAdaptationRouter()
    expected = {
        "visual_signature_conflict": "perception",
        "camera_compensation_failure": "spatial_reasoning",
        "behavior_execution_stagnation": "behavior_execution",
        "action_selection_repetition": "action_selection",
        "strategy_regression": "strategy",
    }
    for signal, domain in expected.items():
        assert router.route(signal, {"evidence": ["current episode evidence"]}).domain == domain


def test_correction_is_retained_when_effective_and_revised_after_failure():
    router = CorrectiveAdaptationRouter()
    correction = router.route("repeated_action_stagnation", {
        "observation_id": "obs-1", "evidence": ["same action had no progress"]})

    effective = router.evaluate(correction.correction_id, {
        "productive": True, "evidence": ["objective progress observed"]})
    assert effective.status == "effective"
    revised = router.evaluate(correction.correction_id, {
        "productive": False, "evidence": ["same failure persisted"]})

    assert revised.status == "revise"
    assert revised.revision == 1
    assert "alternative" in revised.instruction.lower()


def test_repeated_failure_reuses_the_same_correction_and_accumulates_evidence():
    router = CorrectiveAdaptationRouter()
    first = router.route("lifecycle_recovery_exhausted", {
        "observation_id": "obs-1", "evidence": ["same title screen"]})
    repeated = router.route("lifecycle_recovery_exhausted", {
        "observation_id": "obs-2", "evidence": ["still the same title screen"]})

    assert repeated.correction_id == first.correction_id
    assert repeated.observation_id == "obs-2"
    assert repeated.evidence == ("same title screen", "still the same title screen")


def test_prior_effective_correction_is_reused_for_matching_failure():
    router = CorrectiveAdaptationRouter()
    router.load_prior([{"category": "corrective_adaptations", "content": {
        "domain": "tracking", "failure": "player_track_lost",
        "instruction": "Rebind the prior track using visual and input evidence.",
        "revision": 2}}])

    correction = router.route("player_track_lost", {
        "observation_id": "episode-3:4", "evidence": ["player absent after input"]})

    assert correction.domain == "tracking"
    assert correction.revision == 2
    assert "Rebind the prior track" in correction.instruction


def test_game_knowledge_is_persisted_per_game_and_loaded_as_unverified(tmp_path):
    store = GameKnowledgeStore(tmp_path)
    store.remember("blarglike", "confirmed_mechanics", {
        "claim": "Space attacks", "action": "Space"}, confidence=.9,
        provenance={"source": "observed_action_effect", "observation_id": "old-obs"},
        evidence=["target disappeared after Space"])
    store.remember("blarglike", "entity_definitions", {
        "entity_type": "player", "recognition_method": "color",
        "color_ranges": [{"lower": [200, 20, 20], "upper": [255, 80, 80]}]},
        confidence=.95, provenance={"source": "visual_discovery", "observation_id": "old-obs"},
        evidence=["matched source screenshot"])

    fresh_store = GameKnowledgeStore(tmp_path)
    candidates = fresh_store.load_candidates("blarglike")

    assert {item["category"] for item in candidates} == {
        "confirmed_mechanics", "entity_definitions"}
    assert all(item["revalidation_status"] == "pending" for item in candidates)
    assert all(item["provenance"].get("observation_id") == "old-obs" for item in candidates)


def test_game_knowledge_rejects_evaluator_data_and_requires_fresh_revalidation(tmp_path):
    store = GameKnowledgeStore(tmp_path)
    try:
        store.remember("game", "action_effectiveness", {
            "action": "move", "evaluator_score": 12}, confidence=.9,
            provenance={"source": "agent"}, evidence=["progress"])
    except ValueError as exc:
        assert "evaluator" in str(exc).lower()
    else:
        raise AssertionError("evaluator-derived knowledge must never be persisted")

    record = store.remember("game", "action_effectiveness", {
        "action": "move", "outcome": "productive"}, confidence=.9,
        provenance={"source": "agent_action_effect"}, evidence=["target approached"])
    assert store.revalidate("game", record["knowledge_id"], {
        "observation_id": "new-obs", "episode_id": "episode-2",
        "evidence": ["same action again approached target"]})["revalidation_status"] == "validated"
    loaded = json.loads(store.path_for("game").read_text())
    assert loaded["schema_version"] == 1


def test_game_knowledge_store_bounds_record_size(tmp_path):
    store = GameKnowledgeStore(tmp_path)
    try:
        store.remember("game", "successful_strategies", {"approach": "x" * 17_000},
            confidence=.9, provenance={"source": "agent_strategy"}, evidence=["observed progress"])
    except ValueError as exc:
        assert "16 KiB" in str(exc)
    else:
        raise AssertionError("unbounded episode knowledge must be rejected")


def test_prior_action_effect_is_not_used_until_dispatch_with_observed_effect(tmp_path):
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    row = {"knowledge_id": "prior-action", "category": "action_effectiveness",
        "content": {"context": "quiet", "objective_id": "goal", "actions": ["move:right"],
            "outcome": "productive"}, "confidence": .9, "revalidation_status": "pending"}
    harness._cross_episode_knowledge_candidates = [row]
    assert harness._cross_episode_action_preferences(context_key="quiet",
        objective_id="goal") == {}
    row["revalidation_status"] = "validated"
    assert harness._cross_episode_action_preferences(context_key="quiet",
        objective_id="goal")["move:right"] > 0


def test_cross_episode_and_current_episode_action_preferences_are_combined():
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    merge = harness._merge_action_preferences

    assert merge({"move:right": .2}, {"move:right": .2, "jump": -.1}) == {
        "move:right": .35, "jump": -.1}


def test_terminal_trial_does_not_require_existing_correction_metrics(monkeypatch):
    from types import SimpleNamespace
    from harnesses.hybrid import HybridHarness
    from harnesses.strategy import StrategyTrial

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    monkeypatch.setattr("harnesses.hybrid.assess_trial_outcome",
        lambda *args, **kwargs: "stagnant")
    monkeypatch.setattr(harness.strategic_event_detector, "observe", lambda **kwargs: ())
    correction = harness.corrective_adaptation.route("strategy_regression", {
        "observation_id": "obs-1", "evidence": ["strategy failed"]})
    correction.status = "effective"
    harness._active_corrective_adaptation_id = correction.correction_id
    harness._active_strategy_trial = StrategyTrial(
        strategy_id="strategy-1", version=1, objective="progress",
        decision="continue", expected_outcomes=(), reassessment_conditions=(),
        started_at_monotonic_s=1.0, source_observation_id="obs-0")
    harness.explorer._last_signal = SimpleNamespace(
        evidence=(), progress=None, visual_change=False, stagnated=True,
        scene_changed=False)
    observation = SimpleNamespace(observation_id="obs-2", step_index=2,
        episode_id="episode", t=2.0)

    harness._observe_strategic_events(observation, "gameplay", [])

    assert harness._active_strategy_trial is None


def test_hybrid_persists_only_validated_episode_learning_categories(tmp_path):
    from types import SimpleNamespace
    from harnesses.cpu.programs import MechanicsHypothesis
    from harnesses.hybrid import HybridHarness

    harness = HybridHarness(model_id="catalog/models/game2player-4b.yaml",
        response_mode="v8.1b-coaching")
    harness.knowledge_store = GameKnowledgeStore(tmp_path)
    harness._harness_context = SimpleNamespace(game_id="game-memory")
    harness.mechanics_memory.register(MechanicsHypothesis(
        hypothesis_id="space-hit", context="gameplay|quiet", action_sequence=("fire",),
        expected_outcome="target disappears", objective_relevance=.8,
        confidence=.9, confirmations=3, contradictions=0,
        evidence=[{"observation_id": "obs-3"}]))
    harness.mechanics_memory.register(MechanicsHypothesis(
        hypothesis_id="unconfirmed", context="gameplay|quiet", action_sequence=("jump",),
        expected_outcome="unknown", objective_relevance=.5,
        confidence=.55, confirmations=1, contradictions=0))
    harness.action_sequence_memory.outcomes[("scene-old", "quiet", "goal", ("move:right",))] = [2., 0., 2.]
    harness._strategy_history = [{"status": "completed", "objective_id": "goal",
        "approach": "move toward exit", "mechanism": "behavior", "progress": 1.0}]
    harness.metrics["reusable_behavior_events"] = [{"state": "completed",
        "behavior_type": "follow_target", "objective_id": "goal", "reason": "target reached",
        "behavior": {"behavior_type": "follow_target", "parameters": {"duration_s": .4}}}]
    correction = harness.corrective_adaptation.route("repeated_action_stagnation", {
        "observation_id": "obs-4", "evidence": ["action repeated with no progress"]})
    harness.corrective_adaptation.evaluate(correction.correction_id, {
        "productive": True, "evidence": ["changed candidate produced objective progress"]})

    harness._persist_cross_episode_knowledge()
    records = harness.knowledge_store.load_candidates("game-memory")
    categories = {row["category"] for row in records}

    assert categories == {"confirmed_mechanics", "action_effectiveness",
        "successful_strategies", "behavior_parameters", "corrective_adaptations"}
    assert all(row["content"].get("hypothesis_id") != "unconfirmed" for row in records)
