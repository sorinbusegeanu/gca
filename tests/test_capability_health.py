from __future__ import annotations

from tools.abti.capability_health import CAPABILITY_CATALOGUE, build_capability_health
from tools.abti.analysis import _benchmark_report
from harnesses.cpu.spatial import SpatialEntity, SpatialSnapshot, capability_evidence


def _event(kind, game, payload, seq):
    return {"event_type": kind, "game_id": game, "episode_id": f"ep-{game}",
            "event_id": f"{game}-{seq}", "sequence": seq, "payload": payload}
























def test_effective_capability_flags_override_agent_family_defaults():
    trace = {"episode": [_event("lumine.inference_attempt", "blarglike",
        {"state":"completed"}, 1)]}
    health = build_capability_health(trace, {"agent":"lumine2", "games":["blarglike"],
        "capabilities":{"lumine2":False}}, {})
    inference = next(row for row in health["aggregate"]
        if row["capability_id"] == "standalone_lumine_inference")
    assert inference["enabled"] is False
    assert inference["status"] == "DISABLED"


def test_gcastarter_v4_navigation_health_requires_confirmed_movement():
    events = [
        _event("gcastarter.target_navigation", "blarglike", {
            "state": "target_available", "navigation_mode": "astar"}, 0),
        _event("gcastarter.target_navigation", "blarglike", {
            "state": "move", "movement_selected": True,
            "navigation_mode": "astar", "planned_control_keys": ["ArrowUp"]}, 1),
        _event("gcastarter.target_navigation", "blarglike", {
            "state": "transition_confirmed", "movement_confirmed": True,
            "movement_status": "moved"}, 2),
    ]
    config = {"agent": "gcastarter", "games": ["blarglike"],
        "gcastarter_architecture": "target_v4", "gcastarter_backend": "cpu"}

    report = build_capability_health({"episode": events}, config, {})

    navigation = next(row for row in report["aggregate"]
        if row["capability_id"] == "gcastarter_target_oriented_cpu_navigation")
    assert navigation["enabled"] is True
    assert navigation["activation_opportunities"] == 1
    assert navigation["activations"] == 1
    assert navigation["successful_outputs"] == 1
    assert navigation["status"] == "PASS"

    unconfirmed = build_capability_health({"episode": events[:2]}, config, {})
    unconfirmed_navigation = next(row for row in unconfirmed["aggregate"]
        if row["capability_id"] == "gcastarter_target_oriented_cpu_navigation")
    assert unconfirmed_navigation["status"] != "PASS"


def test_v4_semantic_visual_grounding_requires_learned_template_trace_evidence():
    events = [
        _event("gca_v4.semantic_grounding", "blarglike", {
            "state": "opportunity", "candidate_count": 2,
            "source_observation_id": "obs-1"}, 0),
        _event("gca_v4.semantic_grounding", "blarglike", {
            "state": "applied", "identified_object_count": 1}, 1),
        _event("gca_v4.semantic_grounding", "blarglike", {
            "state": "completed", "identified_object_count": 1,
            "learned_template_count": 1, "source_observation_id": "obs-1"}, 2),
    ]
    config = {"agent": "gcastarter", "games": ["blarglike"],
        "gcastarter_architecture": "target_v4", "gcastarter_backend": "gamescaling",
        "gcav4_strategic_prompt": "v8"}

    report = build_capability_health({"episode": events}, config, {})
    grounding = next(row for row in report["aggregate"]
        if row["capability_id"] == "gcastarter_semantic_visual_grounding")
    assert grounding["enabled"] is True
    assert grounding["activation_opportunities"] == 1
    assert grounding["activations"] == 1
    assert grounding["successful_outputs"] == 1
    assert grounding["status"] == "PASS"

    no_template = build_capability_health({"episode": events[:2]}, config, {})
    incomplete = next(row for row in no_template["aggregate"]
        if row["capability_id"] == "gcastarter_semantic_visual_grounding")
    assert incomplete["status"] != "PASS"


def test_health_distinguishes_disabled_not_exercised_pass_and_failed_capabilities_per_game():
    config = {
        "games": ["asteroid_capitalist", "cavebots"],
        "capabilities": {"entity_discovery": False, "entity_tracking": True, "slow_llm": True},
        "objective_reward_mode": "coach",
        "score_source": "local_evaluator",
    }
    traces = {
        "a": [
            _event("episode.started", "asteroid_capitalist", {}, 1),
            _event("observation.available", "asteroid_capitalist", {}, 9),
            _event("agent.decision", "asteroid_capitalist", {}, 2),
            _event("learning.action_trial", "asteroid_capitalist",
                   {"event": "started", "trial_id": "t1"}, 3),
            _event("action.execution", "asteroid_capitalist",
                   {"state": "completed", "execution_id": "x1"}, 4),
            _event("lifecycle.source_recognition", "asteroid_capitalist",
                   {"state": "active"}, 5),
            _event("visual.entity_track", "asteroid_capitalist",
                   {"track_id": "player-1", "confidence": .9}, 6),
            _event("runtime.entity_tracking_error", "asteroid_capitalist", {"reason": "bad frame"}, 7),
            _event("evaluator.score", "asteroid_capitalist", {"score": 0.5}, 8),
        ],
        "c": [
            _event("observation.available", "cavebots", {}, 1),
            _event("agent.decision", "cavebots", {}, 2),
            _event("capability.request_routed", "cavebots",
                   {"request_type": "objective_understanding"}, 3),
            _event("model.request", "cavebots",
                   {"request_id": "r1", "request_type": "objective_understanding"}, 4),
            _event("capability.request_outcome", "cavebots",
                   {"request_type": "objective_understanding", "outcome": "rejected"}, 5),
        ],
    }
    health = build_capability_health(traces, config, {})
    asteroid = {row["capability_id"]: row for row in health["games"]["asteroid_capitalist"]}
    cavebots = {row["capability_id"]: row for row in health["games"]["cavebots"]}
    overall = {row["capability_id"]: row for row in health["aggregate"]}

    assert asteroid["runtime_initialization"]["status"] == "PASS"
    assert asteroid["cpu_exploration_action_execution"]["successful_outputs"] == 1
    assert asteroid["lifecycle_recognition_recovery"]["status"] == "PASS"
    assert asteroid["entity_discovery"]["status"] == "DISABLED"
    assert asteroid["entity_tracking"]["status"] == "PASS"
    assert asteroid["entity_tracking"]["runtime_errors"] == 1
    assert asteroid["local_evaluator_scoring"]["status"] == "PASS"
    assert cavebots["objective_understanding"]["status"] == "FAIL"
    assert cavebots["tactical_inference"]["status"] == "DISABLED"
    assert overall["objective_understanding"]["activation_opportunities"] >= 1
    assert overall["objective_understanding"]["activations"] == 1


def test_enabled_capability_without_activation_is_not_exercised_and_report_renders_summary():
    health = build_capability_health(
        {"episode": [_event("agent.decision", "off_line", {}, 1)]},
        {"games": ["off_line"], "capabilities": {"entity_tracking": True}}, {})
    row = next(row for row in health["games"]["off_line"]
               if row["capability_id"] == "entity_tracking")
    assert row["enabled"] is True
    assert row["activation_opportunities"] >= 1
    assert row["activations"] == 0
    assert row["status"] == "NOT_EXERCISED"

    report = _benchmark_report({
        "configuration_validity": "valid",
        "benchmark": {"config": {"games": ["off_line"], "duration_s_per_game": 60,
                    "runs": 1}, "games": {}, "metrics": {}},
        "per_game": {}, "capability_health": health,
        "references": [],
    })
    assert "## Capability Health Summary" in report
    assert "NOT_EXERCISED" in report
    assert "Activation opportunities" in report


















def test_runtime_errors_are_not_broadcast_to_unrelated_capabilities():
    health = build_capability_health({"episode": [
        _event("runtime.execution_error", "cavebots", {"reason": "input failed", "error": "dispatch error"}, 1),
        _event("visual.detector_error", "cavebots", {"reason": "detector failed"}, 2),
    ]}, {"games": ["cavebots"], "capabilities": {"entity_tracking": True}}, {})
    rows = {row["capability_id"]: row for row in health["aggregate"]}
    assert rows["cpu_exploration_action_execution"]["runtime_errors"] == 1
    assert rows["entity_tracking"]["runtime_errors"] == 1
    assert rows["strategic_llm_scheduling_guidance"]["runtime_errors"] == 0


def test_episode_prefixed_game_identity_is_included_once_in_per_game_and_aggregate_rows():
    trace = {"run_r01_asteroid_capitalist": [
        {"event_type": "episode.started", "game_id": "gga-1:asteroid_capitalist",
         "event_id": "start", "payload": {}},
    ]}
    health = build_capability_health(trace,
        {"games": ["asteroid_capitalist"], "capabilities": {}}, {})
    assert health["trace_events"] == 1
    assert next(row for row in health["games"]["asteroid_capitalist"]
                if row["capability_id"] == "runtime_initialization")["activations"] == 1




def test_local_evaluator_only_score_source_enables_local_scoring_assessment():
    row = next(item for item in build_capability_health({"ep": [
        _event("evaluator.score", "cavebots", {"score": 0.0}, 1),
    ]}, {"games": ["cavebots"],
        "score_source": "local evaluator-only state readers; official game readers withheld"}, {})[
        "aggregate"] if item["capability_id"] == "local_evaluator_scoring")
    assert row["enabled"] is True
    assert row["status"] == "PASS"


def test_visual_processing_requires_a_distinct_source_bound_assessment():
    config = {"games": ["off_line"], "capabilities": {}}
    events = [
        _event("observation.available", "off_line", {"observation_id": "o1"}, 1),
        _event("cpu.visual_assessment", "off_line", {"state": "unavailable",
            "new_evidence": False, "source_observation_id": "o1"}, 2),
        _event("cpu.visual_assessment", "off_line", {"state": "assessed",
            "new_evidence": True, "source_frame_id": 3,
            "source_observation_id": "o2"}, 3),
    ]
    row = next(item for item in build_capability_health({"ep": events}, config)["aggregate"]
               if item["capability_id"] == "visual_capture_processing")
    assert row["activation_opportunities"] == 1
    assert row["successful_outputs"] == 1
    assert row["status"] == "PASS"


def test_lifecycle_handoff_needs_stable_completion_to_pass_capability_health():
    from tools.abti.capability_health import _opportunity, _successful

    handoff = {"event_type": "gca_v4.lifecycle_recovery", "payload": {"state": "handoff"}}
    stable = {"event_type": "gca_v4.lifecycle_recovery",
        "payload": {"state": "completed", "active_confirmation": "ocr"}}
    capability = "lifecycle_recognition_recovery"
    assert _opportunity(handoff, capability, set())
    assert not _successful(handoff, capability)
    assert _successful(stable, capability)
