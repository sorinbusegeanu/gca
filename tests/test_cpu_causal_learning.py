from __future__ import annotations

import math
import time

from harnesses.cpu import AdaptiveExplorer, ExplorerConfig
from harnesses.vlm.temporal_memory import ActionEffectRelationshipMemory
from harnesses.vlm.temporal_memory import TemporalVisualMemory
from harnesses.base import ActionOutcome, HarnessObservation
from harnesses.runtime import AssessmentSignal
from PIL import Image


def _reward(explorer, event, candidate, value):
    return explorer.apply_objective_reward(event_id=event, candidate_id=candidate,
        context_key="scene|goal", reward=value, confidence=.9,
        source_observation_id=event, trial_ids=(f"trial:{event}",),
        physical_dispatch_ids=(f"dispatch:{event}",))


def test_objective_progress_outranks_regression_even_without_visual_trials():
    explorer = AdaptiveExplorer(ExplorerConfig(objective_reward_enabled=True, seed=1))
    explorer.candidates = [{"_candidate_key": "move:left", "action": "press_key", "key": "ArrowLeft"},
                           {"_candidate_key": "move:right", "action": "press_key", "key": "ArrowRight"}]
    left, right = [explorer._action_id(i, action) for i, action in enumerate(explorer.candidates)]
    assert _reward(explorer, "bad", left, -.1)
    # Max novelty, control and advice cannot compensate for a confirmed regression.
    key = ("scene|goal", left)
    explorer.exploration_reward_sums[key] = 100
    explorer.exploration_reward_counts[key] = 1
    explorer.controllability_reward_sums[key] = 100
    explorer.controllability_reward_counts[key] = 1
    assert _reward(explorer, "good", right, .1)
    assert explorer._trial_stat("scene|goal", left)[1] == 0
    assert explorer._trial_stat("scene|goal", right)[1] == 0
    selected, _ = explorer._select("scene|goal", force_explore=False)
    assert selected == 1
    assert all(math.isfinite(row["final_score"]) for row in explorer.last_selection_scores)


def test_unknown_objective_and_outcome_counts_are_explicit_and_deduplicated():
    explorer = AdaptiveExplorer(ExplorerConfig(objective_reward_enabled=True))
    assert explorer.objective_evidence_state == "unknown"
    assert explorer.record_objective_outcome("none-1", "uncertain", context_key="scene")
    assert explorer.objective_outcome_counts["unknown"]["scene"] == 1
    for label in ("beneficial", "detrimental", "neutral"):
        assert explorer.record_objective_outcome(label, label, context_key="scene")
    assert explorer.objective_outcome_counts["positive"]["scene"] == 1
    assert explorer.objective_outcome_counts["negative"]["scene"] == 1
    assert explorer.objective_outcome_counts["neutral"]["scene"] == 1
    assert not explorer.record_objective_outcome("none-1", "uncertain", context_key="scene")


def test_unverified_objective_outcome_never_becomes_persistence_evidence():
    explorer = AdaptiveExplorer(ExplorerConfig())
    prior_outcome = (explorer._last_outcome_label, explorer._last_outcome_at_s)
    explorer.record_objective_outcome("weak", "beneficial", context_key="scene",
        candidate_id="action-a", trial_ids=("trial-a",), learning_eligible=False,
        attribution_confidence=.99)
    assert "action-a" not in explorer._recent_objective_by_candidate
    assert (explorer._last_outcome_label, explorer._last_outcome_at_s) == prior_outcome
    assert explorer.unverified_objective_outcomes[-1]["reason"] == "not_learning_eligible"
    explorer.record_objective_outcome("eligible-low-confidence", "beneficial",
        context_key="scene", candidate_id="action-a", trial_ids=("trial-a",),
        learning_eligible=True, attribution_confidence=.2)
    assert "action-a" not in explorer._recent_objective_by_candidate
    explorer.record_objective_outcome("verified", "beneficial", context_key="scene",
        candidate_id="action-a", trial_ids=("trial-a",), learning_eligible=True,
        attribution_confidence=.95)
    assert explorer._recent_objective_by_candidate["action-a"]["trial_ids"] == ("trial-a",)


def test_lumine_external_candidate_uses_verified_explorer_action_effect_learning():
    explorer = AdaptiveExplorer(ExplorerConfig(seed=3))
    features = type("Features", (), {"difference": .08, "novelty": .7,
        "scene_change": False, "perceptual_hash": "stable", "changed_fraction": .1})()
    class Assessor:
        extractor = type("Extractor", (), {"_hash_distance": staticmethod(lambda *_args: 1.0)})()
        last_features = features
        async def assess(self, _previous, _current):
            self.last_features = features
            return AssessmentSignal(observation_id="ep:2", measured_at_monotonic_s=10.2,
                visual_change=.08, stagnated=False, new_evidence=True)
    explorer.assessor = Assessor()
    context = explorer._context_key(features)
    score = explorer.score_external_candidate({"action":"press_key", "key":"A",
        "_candidate_key":"lumine-native:move-a"}, context)
    candidate_id = score["candidate_id"]
    explorer.register_external_selection(candidate_id, "lumine-trial", context)
    assert explorer.confirm_physical_dispatch(candidate_id, "lumine-trial", 10.05)
    outcome = ActionOutcome(
        input_events=({"execution_id":"exec-lumine", "physical_dispatch_id":"dispatch-lumine",
            "input_dispatch_monotonic_s":10.05},),
        execution_events=({"execution_id":"exec-lumine", "controller_id":"lumine2",
            "candidate_id":candidate_id, "candidate_trial_id":"lumine-trial",
            "pre_action_observation_id":"ep:1", "observed_at_monotonic_s":10.1,
            "state":"completed", "actual_input":True},))
    observation = HarnessObservation(step_index=2, t=.4, episode_id="ep",
        observation_id="ep:2", captured_at_monotonic_s=10.2, scene_id="scene",
        action_outcome=outcome)

    import asyncio
    asyncio.run(explorer.decide(observation, select_action=False))

    assert explorer.last_reward_updates[-1]["candidate_id"] == candidate_id
    assert explorer.last_reward_updates[-1]["execution_verified"] is True
    assert explorer._trial_stat(context, candidate_id)[1] == 1


def test_candidate_identity_preserves_order_duration_direction_and_execution_parameters():
    explorer = AdaptiveExplorer(ExplorerConfig())
    base = {"action": "lumine_chunk", "_candidate_key": "same-intent",
        "steps": [
            {"keys": ["ArrowLeft"], "buttons": [], "dx": -8, "dy": 0,
             "wheel": 0, "duration_ms": 33},
            {"keys": [], "buttons": ["left"], "dx": 0, "dy": 4,
             "wheel": 0, "duration_ms": 66},
        ]}
    identity = lambda action: explorer._action_id(0, action)

    reordered = {**base, "steps": list(reversed(base["steps"]))}
    longer = {**base, "steps": [dict(base["steps"][0], duration_ms=99), base["steps"][1]]}
    opposite = {**base, "steps": [dict(base["steps"][0], dx=8), base["steps"][1]]}
    different_button = {**base, "steps": [base["steps"][0],
        dict(base["steps"][1], buttons=["right"])]}

    assert len({identity(base), identity(reordered), identity(longer),
                identity(opposite), identity(different_button)}) == 5


def test_lumine_and_cpu_equivalent_key_actions_share_effectiveness_evidence():
    explorer = AdaptiveExplorer(ExplorerConfig(seed=3))
    features = type("Features", (), {"difference": .08, "novelty": .7,
        "scene_change": False, "perceptual_hash": "stable", "changed_fraction": .1})()

    class Assessor:
        extractor = type("Extractor", (), {"_hash_distance": staticmethod(lambda *_args: 1.0)})()
        last_features = features
        async def assess(self, _previous, _current):
            self.last_features = features
            return AssessmentSignal(observation_id="ep:2", measured_at_monotonic_s=10.2,
                visual_change=.08, stagnated=False, new_evidence=True)

    explorer.assessor = Assessor()
    context = explorer._context_key(features)
    lumine_action = {"action": "lumine_chunk", "steps":[
        {"keys":["ArrowLeft"],"buttons":[],"dx":0,"dy":0,"wheel":0,
         "duration_ms":33} for _ in range(6)]}
    score = explorer.score_external_candidate(lumine_action, context)
    candidate_id = score["candidate_id"]
    explorer.register_external_selection(candidate_id, "lumine-trial", context)
    assert explorer.confirm_physical_dispatch(candidate_id, "lumine-trial", 10.05)
    outcome = ActionOutcome(
        input_events=({"execution_id":"exec-lumine", "physical_dispatch_id":"dispatch-lumine",
            "input_dispatch_monotonic_s":10.05},),
        execution_events=({"execution_id":"exec-lumine", "controller_id":"lumine2",
            "candidate_id":candidate_id, "candidate_trial_id":"lumine-trial",
            "pre_action_observation_id":"ep:1", "observed_at_monotonic_s":10.1,
            "state":"completed", "actual_input":True},))
    observation = HarnessObservation(step_index=2, t=.4, episode_id="ep",
        observation_id="ep:2", captured_at_monotonic_s=10.2, scene_id="scene",
        action_outcome=outcome)

    import asyncio
    asyncio.run(explorer.decide(observation, select_action=False))
    cpu_equivalent = {"action":"press_key", "key":"ArrowLeft", "duration_ms":200}
    cpu_score = explorer.score_external_candidate(cpu_equivalent, context)

    assert score["semantic_candidate_id"] == cpu_score["semantic_candidate_id"]
    assert cpu_score["trial_count"] == 1


def test_shared_candidate_scoring_penalizes_fresh_predicted_collisions_only():
    explorer = AdaptiveExplorer(ExplorerConfig(seed=5))
    explorer._dynamic_scene = {"timestamp_s":time.monotonic(), "player":(100.0, 100.0),
        "player_velocity":(0.0, 0.0), "threats":(((145.0, 100.0), (-20.0, 0.0)),)}
    context = "scene|active"
    toward = explorer.score_external_candidate(
        {"action":"press_key", "key":"ArrowRight"}, context)
    away = explorer.score_external_candidate(
        {"action":"press_key", "key":"ArrowLeft"}, context)
    assert toward["predicted_collision_penalty"] > 0
    assert toward["eligible"] is False
    assert toward["final_score"] < away["final_score"]
    assert toward["predicted_minimum_clearance_px"] < away["predicted_minimum_clearance_px"]

    explorer._dynamic_scene["timestamp_s"] = time.monotonic() - 1.0
    stale = explorer.score_external_candidate(
        {"action":"press_key", "key":"ArrowRight"}, context)
    assert stale["predicted_collision_penalty"] == 0

    explorer._dynamic_scene["timestamp_s"] = time.monotonic()
    explorer.candidates = [{"action":"press_key", "key":"ArrowRight"},
        {"action":"press_key", "key":"ArrowLeft"}]
    selected, _ = explorer._select(context, force_explore=False)
    assert explorer.candidates[selected]["key"] == "ArrowLeft"
    risky_id = explorer._action_id(0, explorer.candidates[0])
    assert next(row for row in explorer.last_selection_scores
        if row["candidate_id"] == risky_id)["eligible"] is False


def test_collision_prediction_preserves_ordered_sequence_path():
    explorer = AdaptiveExplorer(ExplorerConfig(seed=5))
    explorer._dynamic_scene = {"timestamp_s":time.monotonic(), "player":(100.0, 100.0),
        "player_velocity":(0.0, 0.0), "threats":(((135.0, 110.0), (0.0, 0.0)),)}
    sequence = {"action":"sequence", "steps":[
        {"keys":["ArrowRight"], "duration_ms":500},
        {"keys":["ArrowDown"], "duration_ms":500},
    ]}
    penalty, clearance = explorer._predicted_collision_risk(sequence)
    assert penalty > 0
    assert clearance is not None and clearance < 24


def test_rejection_filter_covers_normal_and_stagnation_selection():
    explorer = AdaptiveExplorer(ExplorerConfig(seed=4))
    explorer.candidates = [{"action": "press_key", "key": "a"},
                           {"action": "press_key", "key": "d"}]
    rejected = explorer._action_id(0, explorer.candidates[0])
    explorer.set_action_penalties({rejected: 1.1})
    for force in (False, True):
        for _ in range(8):
            selected, _ = explorer._select("scene", force_explore=force)
            assert explorer._action_id(selected, explorer.candidates[selected]) != rejected
    assert next(row for row in explorer.last_selection_scores
                if row["candidate_id"] == rejected)["eligible"] is False


def test_causal_relationship_requires_repeated_actual_displacement():
    memory = ActionEffectRelationshipMemory()
    before = {"p": {"track_id": "p", "semantic_role": "player", "centroid": [10, 10]}}
    after = {"p": {"track_id": "p", "semantic_role": "player", "centroid": [20, 10]}}
    assert memory.observe(previous=before, current=after, dispatches=[],
                          scene_id="scene")[1] == "environmental"
    dispatch = [{"candidate_id": "move-right", "trial_id": "t1",
                 "physical_dispatch_id": "d1", "action": "ArrowRight"}]
    assert memory.observe(previous=before, current=after, dispatches=dispatch,
                          scene_id="scene")[1] == "action_attributed"
    assert not memory.preferences("scene")
    dispatch2 = [{**dispatch[0], "trial_id": "t2", "physical_dispatch_id": "d2"}]
    memory.observe(previous=before, current=after, dispatches=dispatch2, scene_id="scene")
    assert memory.preferences("scene")["move-right"] > 0


def test_overlapping_or_uncertain_dispatches_do_not_confirm_relationships():
    memory = ActionEffectRelationshipMemory()
    before = {"p": {"track_id": "p", "semantic_role": "player", "centroid": [1, 1]}}
    after = {"p": {"track_id": "p", "semantic_role": "player", "centroid": [8, 1]}}
    dispatches = [{"candidate_id": "left", "trial_id": "t1"},
                  {"candidate_id": "right", "trial_id": "t2"}]
    _, status, confidence = memory.observe(previous=before, current=after,
        dispatches=dispatches, scene_id="scene")
    assert status == "uncertain" and confidence == 0
    _, status, _ = memory.observe(previous=before, current=after,
        dispatches=dispatches[:1], scene_id="scene", timestamp_uncertain=True)
    assert status == "uncertain"
    assert not memory.relationships


def test_temporal_memory_learns_player_displacement_from_actual_dispatch(tmp_path):
    image = tmp_path / "frame.png"
    Image.new("RGB", (24, 24), "black").save(image)
    memory = TemporalVisualMemory()

    def obs(index, x, outcome=None, uncertain=False):
        return HarnessObservation(index, index * .2, screenshot_path=image,
            episode_id="ep", observation_id=f"o{index}",
            captured_at_monotonic_s=10 + index * .2,
            capture_timestamp_uncertain=uncertain, scene_id="scene",
            action_outcome=outcome)

    def entity(x):
        return [{"track_id": "player-1", "entity_type": "player", "semantic_role": "player",
                 "centroid": [x, 10], "confidence": .95, "missed_observations": 0}]

    memory.observe(obs(0, 10), entities=entity(10))
    for index, x in ((1, 20), (2, 30)):
        trial = f"trial-{index}"
        execution = f"exec-{index}"
        outcome = ActionOutcome(
            input_events=({"event_id": f"{execution}:dispatch", "execution_id": execution,
                           "physical_dispatch_id": f"physical-{index}",
                           "input_dispatch_monotonic_s": 10 + index * .2 - .05},),
            execution_events=({"execution_id": execution, "candidate_id": "move-right",
                               "trial_id": trial, "state": "running"},))
        memory.observe(obs(index, x, outcome), entities=entity(x))
    assert memory.action_effect_relationships.preferences("scene")["move-right"] > 0
    effect = next(item for item in memory.last_batch_effects if item.actual_input)
    assert effect.causal_status == "action_attributed"
    assert effect.physical_dispatch_ids
    assert effect.pre_entities[0]["centroid"] == [20, 10]
    assert effect.post_entities[0]["centroid"] == [30, 10]
