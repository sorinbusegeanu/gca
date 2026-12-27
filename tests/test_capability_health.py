from __future__ import annotations

from tools.abti.capability_health import CAPABILITY_CATALOGUE, build_capability_health
from tools.abti.analysis import _benchmark_report
from harnesses.cpu.spatial import SpatialEntity, SpatialSnapshot, capability_evidence


def _event(kind, game, payload, seq):
    return {"event_type": kind, "game_id": game, "episode_id": f"ep-{game}",
            "event_id": f"{game}-{seq}", "sequence": seq, "payload": payload}


def test_catalogue_covers_runtime_and_forward_spatial_capabilities_independent_of_versions():
    ids = {item.capability_id for item in CAPABILITY_CATALOGUE}
    assert {
        "runtime_initialization", "cpu_exploration_action_execution",
        "visual_capture_processing", "lifecycle_recognition_recovery",
        "strategic_llm_scheduling_guidance", "entity_discovery",
        "async_visual_semantic_observation", "entity_tracking",
        "dynamic_cpu_candidate_generation", "objective_understanding",
        "objective_indicator_extraction", "objective_reward_learning",
        "semantic_learning", "reusable_behaviors", "productive_persistence",
        "mechanics_discovery_experimentation", "tactical_inference",
        "adaptive_tactical_visual_input", "local_evaluator_scoring",
        "player_identification_input_movement", "camera_movement_estimation_compensation",
        "entity_velocity_trajectory_prediction", "predictive_interception_collision_avoidance",
        "spatial_world_model_resource_navigation", "multi_frame_strategic_visual_context",
        "autonomous_cpu_object_discovery", "adaptive_spatial_motion_model",
        "visual_navigation_reconstruction", "short_horizon_spatial_control",
        "lumine_dynamic_prompt_composition",
        "lumine_cpu_visual_monitoring",
        "lumine_cpu_action_arbitration",
        "lumine_cpu_verified_recovery",
        "gamescaling_async_proposals",
        "gcastarter_target_oriented_cpu_navigation",
        "gamescaling_execution_history",
        "gcastarter_qwen_inference", "gcastarter_qwen_arbitration",
        "gcastarter_qwen_execution_history",
        "gcastarter_model_inference", "gcastarter_model_arbitration",
        "gcastarter_model_execution_history",
        "gcastarter_strategic_script_queue",
        "gcastarter_strategic_recovery_assistance",
        "gcastarter_training_memory_consolidation",
        "gcastarter_debug_evidence",
        "gcastarter_ppocr_service",
        "gcastarter_strategic_llm_measurements",
        "gcastarter_objective_indicator_change_logging",
        "gcastarter_objective_reward_learning",
        "gcastarter_gameplay_failure_feedback",
        "gcastarter_gameplay_outcome_assessment",
    } <= ids
    assert "generated_controller_replay_validation" not in ids
    assert "controller_effectiveness_monitoring" not in ids


def test_gcastarter_ppocr_service_is_independent_of_debug_and_correlates_results():
    config = {"agent": "gcastarter", "games": ["off_line"],
        "gcastarter_debug": True, "gcastarter_architecture": "script_v2"}
    trace = {"episode": [
        _event("gcastarter.ppocrv5", "off_line", {
            "state": "started", "source_observation_id": "ep-1:4"}, 1),
        _event("gcastarter.ppocrv5", "off_line", {
            "state": "complete", "source_observation_id": "ep-1:4",
            "inference_device": "gpu:0",
            "regions": [], "capabilities": {}, "tool_results": {
                "GetScore": {"status": "missing"}, "GetHealth": {
                    "status": "found", "measurements": {"indicators": [
                        {"kind": "iron", "value": None},
                        {"kind": "stone", "value": "3"}]}}}}, 2),
        _event("gcastarter.ppocrv5", "off_line", {
            "state": "started", "source_observation_id": "ep-1:5"}, 3),
        _event("gcastarter.ppocrv5", "off_line", {
            "state": "error", "source_observation_id": "ep-1:5"}, 4),
    ]}

    row = next(item for item in build_capability_health(trace, config)["aggregate"]
        if item["capability_id"] == "gcastarter_ppocr_service")
    assert row["enabled"] is True
    assert row["activation_opportunities"] == 2
    assert row["activations"] == 2
    assert row["successful_outputs"] == 1
    assert row["runtime_errors"] == 1

    no_debug = next(item for item in build_capability_health(trace, {
        **config, "gcastarter_debug": False})["aggregate"]
        if item["capability_id"] == "gcastarter_ppocr_service")
    assert no_debug["enabled"] is True
    assert no_debug["successful_outputs"] == 1

    startup_failed = next(item for item in build_capability_health({"episode": [
        _event("gcastarter.ppocrv5", "off_line", {
            "state": "worker_error", "error": "CUDA model initialization failed"}, 0)]}, {
                **config, "gcastarter_debug": False})["aggregate"]
        if item["capability_id"] == "gcastarter_ppocr_service")
    assert startup_failed["enabled"] is True
    assert startup_failed["runtime_errors"] == 1
    assert startup_failed["status"] == "FAIL"

    ppocr_disabled = build_capability_health(trace, {
        **config, "gcastarter_ppocr_enabled": False})["aggregate"]
    assert next(item for item in ppocr_disabled
        if item["capability_id"] == "gcastarter_ppocr_service")["status"] == "DISABLED"
    assert next(item for item in ppocr_disabled
        if item["capability_id"] == "gcastarter_objective_indicator_change_logging")[
            "status"] == "NOT_EXERCISED"
    assert next(item for item in ppocr_disabled
        if item["capability_id"] == "gcastarter_gameplay_failure_feedback")[
            "enabled"] is True
    assert next(item for item in ppocr_disabled
        if item["capability_id"] == "gcastarter_gameplay_failure_feedback")[
            "status"] == "NOT_EXERCISED"


def test_v6_strategic_measurement_health_uses_source_correlated_outputs_and_errors():
    config = {"agent": "gcastarter", "games": ["off_line"],
        "gcastarter_architecture": "strategic_scripts",
        "gcastarter_strategic_prompt_variant": "v6", "cpu_only": False}
    trace = {"episode": [
        _event("gcastarter.strategic_measurement", "off_line", {
            "state": "completed", "source_observation_id": "ep:2",
            "source_timestamp_s": 2.0, "score_present": True,
            "indicator_value_count": 1, "gameplay_failure_count": 0}, 1),
        _event("model.response", "off_line", {
            "request_type": "strategic_scripts", "strategic_prompt_variant": "v6",
            "status": "invalid"}, 2),
    ]}
    row = next(item for item in build_capability_health(trace, config)["aggregate"]
        if item["capability_id"] == "gcastarter_strategic_llm_measurements")
    assert row["enabled"] is True
    assert row["activation_opportunities"] == 1
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1
    assert row["runtime_errors"] == 1

    disabled = next(item for item in build_capability_health(trace, {
        **config, "gcastarter_strategic_prompt_variant": "v5"})["aggregate"]
        if item["capability_id"] == "gcastarter_strategic_llm_measurements")
    assert disabled["status"] == "DISABLED"


def test_gcastarter_indicator_logging_uses_strategic_measurements_and_correlated_change():
    config = {"agent": "gcastarter", "games": ["cavebots"],
        "gcastarter_debug": True, "gcastarter_architecture": "script_v2"}
    trace = {"episode": [
        _event("gcastarter.strategic_measurement", "cavebots", {
            "state": "completed", "source_observation_id": "ep:2",
            "source_timestamp_s": 2.0, "score_present": False,
            "indicator_value_count": 1, "gameplay_failure_count": 0}, 0),
        _event("gcastarter.objective_indicator_baseline", "cavebots", {
            "indicator_name": "Stone", "current_value": 4,
            "source_observation_id": "ep:1"}, 1),
        _event("gcastarter.objective_indicator_change", "cavebots", {
            "indicator_name": "Stone", "previous_value": 4, "current_value": 6,
            "direction": "positive", "source_observation_id": "ep:2",
            "executions": [{"script_id": "mine", "execution_id": "exec-1"}]}, 2),
    ]}
    row = next(item for item in build_capability_health(trace, config)["aggregate"]
        if item["capability_id"] == "gcastarter_objective_indicator_change_logging")
    assert row["enabled"] is True
    assert row["activation_opportunities"] == 1
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1


def test_gcastarter_objective_reward_learning_requires_attributed_reward():
    config = {"agent": "gcastarter", "games": ["cavebots"],
        "gcastarter_architecture": "script_v2"}
    trace = {"episode": [
        _event("gcastarter.objective_reward_calculated", "cavebots", {
            "state": "completed", "learning_eligible": True,
            "objective_component": 0.4, "objective_weight": 0.35,
            "applied_reward": 0.14, "credited_script_ids": ["mine"]}, 1),
        _event("gcastarter.objective_reward_calculated", "cavebots", {
            "state": "measured_zero", "learning_eligible": True,
            "objective_component": 0.0, "objective_weight": 0.35,
            "applied_reward": 0.0, "credited_script_ids": ["idle"]}, 2),
        _event("gcastarter.cpu_reward_update", "cavebots", {
            "script_id": "idle", "execution_id": "exec-3",
            "learned_reward": 0.0, "learning_updated": True,
            "reward_update_count": 2}, 3),
    ]}
    row = next(item for item in build_capability_health(trace, config)["aggregate"]
        if item["capability_id"] == "gcastarter_objective_reward_learning")
    assert row["enabled"] is True
    assert row["activation_opportunities"] == 3
    assert row["activations"] == 3
    assert row["successful_outputs"] == 3


def test_gcastarter_failure_feedback_requires_visible_message_and_applied_cpu_penalty():
    config = {"agent": "gcastarter", "games": ["cavebots"],
        "gcastarter_debug": True, "gcastarter_architecture": "script_v2"}
    trace = {"episode": [
        _event("gcastarter.strategic_measurement", "cavebots", {
            "state": "completed", "source_observation_id": "o1",
            "source_timestamp_s": 1.0, "score_present": False,
            "indicator_value_count": 0, "gameplay_failure_count": 1}, 1),
        _event("gcastarter.cpu_failure_feedback", "cavebots", {
            "source_observation_id": "o1", "message": "Cannot reach that block",
            "penalty_applied": False, "penalty_allocations": []}, 2),
        _event("gcastarter.cpu_failure_feedback", "cavebots", {
            "source_observation_id": "o1", "message": "Cannot reach that block",
            "penalty_applied": True,
            "penalty_allocations": [{"script_id": "mine", "execution_id": "e1",
                "penalty": -1.0}]}, 3),
    ]}
    row = next(item for item in build_capability_health(trace, config)["aggregate"]
        if item["capability_id"] == "gcastarter_gameplay_failure_feedback")
    assert row["enabled"] is True
    assert row["activation_opportunities"] == 1
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1


def test_gcastarter_outcome_assessment_requires_executed_and_grounded_response():
    config = {"agent": "gcastarter", "games": ["off_line"],
        "gcastarter_debug": True, "gcastarter_architecture": "script_v2",
        "cpu_only": False}
    trace = {"episode": [
        _event("gcastarter.gameplay_execution_evidence", "off_line", {
            "script_id": "fire", "execution_id": "inv-1",
            "physical_execution_status": "completed"}, 1),
        _event("gcastarter.gameplay_outcome_assessment", "off_line", {
            "script_id": "fire", "execution_id": "inv-1", "outcome": "effective",
            "supporting_observation_ids": ["obs-2"]}, 2),
    ]}
    row = next(item for item in build_capability_health(trace, config)["aggregate"]
        if item["capability_id"] == "gcastarter_gameplay_outcome_assessment")
    assert row["enabled"] is True
    assert row["activation_opportunities"] == 1
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1


def test_gcastarter_start_restart_events_provide_lifecycle_capability_evidence():
    config = {"agent": "gcastarter", "games": ["example"]}
    trace = {"episode": [
        _event("gcastarter.start_restart", "example", {
            "phase": "recovery_started", "kind": "start"}, 1),
        _event("gcastarter.start_restart", "example", {
            "phase": "recovery_action_selected", "kind": "start",
            "input_kind": "keyboard"}, 2),
        _event("gcastarter.start_restart", "example", {
            "phase": "recovery_succeeded", "kind": "start", "duration_s": 1.2}, 3),
    ]}
    health = build_capability_health(trace, config)
    row = next(item for item in health["aggregate"]
               if item["capability_id"] == "lifecycle_recognition_recovery")
    assert row["activation_opportunities"] == 1
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1


def test_gcastarter_strategic_recovery_assistance_requires_grounded_start_restart_selection():
    config = {"agent": "gcastarter", "games": ["example"],
        "gcastarter_architecture": "script_v2", "gcastarter_backend": "gamescaling"}
    trace = {"episode": [
        _event("model.request.created", "example", {
            "request_type": "strategic_recovery", "request_id": "request-1"}, 1),
        _event("model.response", "example", {
            "request_type": "strategic_recovery", "request_id": "request-1",
            "status": "valid", "recovery_action": {"key": "Space"}}, 2),
        _event("gcastarter.start_restart", "example", {
            "phase": "recovery_action_selected", "attempt_id": "attempt-1",
            "recovery_action_source": "strategic_llm"}, 3),
    ]}
    row = next(item for item in build_capability_health(trace, config)["aggregate"]
        if item["capability_id"] == "gcastarter_strategic_recovery_assistance")

    assert row["enabled"] is True
    assert row["activation_opportunities"] == 1
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1


def test_lumine_dynamic_prompt_health_requires_successful_composition_evidence():
    config = {"agent": "lumine2", "games": ["unseen_game"]}
    trace = {"episode": [
        _event("lumine.prompt_composition", "unseen_game", {
            "state": "completed", "metadata_fields_present": ["title", "controls"],
            "objective_source": "visual_fallback", "prompt_sha256": "abc123"}, 1),
        _event("lumine.prompt_composition", "unseen_game", {
            "state": "failed", "error_type": "ValueError"}, 2),
    ]}

    health = build_capability_health(trace, config)
    row = next(item for item in health["aggregate"]
               if item["capability_id"] == "lumine_dynamic_prompt_composition")

    assert row["enabled"] is True
    assert row["activation_opportunities"] == 2
    assert row["activations"] == 2
    assert row["successful_outputs"] == 1
    assert row["runtime_errors"] == 1

    no_evidence = build_capability_health({}, config)["aggregate"]
    row = next(item for item in no_evidence
               if item["capability_id"] == "lumine_dynamic_prompt_composition")
    assert row["status"] == "NOT_EXERCISED"
    assert row["successful_outputs"] == 0


def test_async_visual_semantics_health_requires_track_or_resource_output():
    config = {"agent":"gamescaling", "games":["blarglike"],
        "capabilities":{"entity_discovery":True}}
    trace = {"episode":[
        _event("visual.semantic_observation", "blarglike", {"state":"started"}, 1),
        _event("visual.semantic_observation", "blarglike", {
            "state":"completed", "source_observation_id":"obs-1",
            "matched_track_count":2, "resource_reading_count":0}, 2),
        _event("visual.semantic_observation", "blarglike", {
            "state":"completed", "matched_track_count":0,
            "resource_reading_count":0}, 3),
    ]}
    row = next(row for row in build_capability_health(trace, config)["aggregate"]
        if row["capability_id"] == "async_visual_semantic_observation")
    assert row["enabled"] is True
    assert row["activation_opportunities"] == 3
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1


def test_effective_capability_flags_override_agent_family_defaults():
    trace = {"episode": [_event("lumine.inference_attempt", "blarglike",
        {"state":"completed"}, 1)]}
    health = build_capability_health(trace, {"agent":"lumine2", "games":["blarglike"],
        "capabilities":{"lumine2":False}}, {})
    inference = next(row for row in health["aggregate"]
        if row["capability_id"] == "standalone_lumine_inference")
    assert inference["enabled"] is False
    assert inference["status"] == "DISABLED"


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


def test_spatial_capability_success_requires_concrete_trace_outputs():
    config = {"games": ["asteroid_capitalist"], "capabilities": {"spatial_world_model": True}}
    trace = {"episode": [
        _event("observation.available", "asteroid_capitalist", {}, 1),
        _event("spatial.world_state", "asteroid_capitalist", {
            "player_track_id": "player-1", "player_identity_confidence": .9,
            "player_identity_provenance": "confirmed_input_motion_correlation",
            "camera_displacement": [2, 0], "camera_confidence": .8,
            "entity_count": 2, "kinematic_entity_count": 1,
            "predicted_entity_count": 1, "prediction_action_count": 2,
            "navigation_suggestion_available": True,
            "navigation_target_role": "frontier", "navigation_path_cells": 3,
            "movement_cost_sample_count": 3,
        }, 2),
    ]}
    rows = {row["capability_id"]: row for row in
            build_capability_health(trace, config)["aggregate"]}
    assert rows["entity_velocity_trajectory_prediction"]["successful_outputs"] == 1
    assert rows["predictive_interception_collision_avoidance"]["successful_outputs"] == 1
    assert rows["spatial_world_model_resource_navigation"]["successful_outputs"] == 1


def test_collision_avoidance_success_requires_risk_adjusted_grounded_selection():
    config = {"agent":"gamescaling", "games":["blarglike"],
        "capabilities":{"spatial_world_model":True}}
    opportunity = _event("gamescaling.arbitration", "blarglike", {
        "selected":False, "grounded":True, "predicted_collision_penalty":.4,
        "observation_id":"obs-1"}, 1)
    selected = _event("lumine_cpu.arbitration", "blarglike", {
        "selected":True, "grounded":True, "predicted_collision_penalty":.2,
        "observation_id":"obs-2"}, 2)
    row = next(row for row in build_capability_health(
        {"episode":[opportunity, selected]}, config)["aggregate"]
        if row["capability_id"] == "predictive_interception_collision_avoidance")
    assert row["activation_opportunities"] == 2
    assert row["successful_outputs"] == 1


def test_frontier_exploration_health_requires_a_grounded_route_output():
    config = {"games": ["blarglike"], "capabilities": {"spatial_world_model": True}}
    trace = {"episode": [
        _event("spatial.world_state", "blarglike", {
            "player_position_available": True,
            "navigation_semantic_target_count": 0,
            "navigation_suggestion_available": False,
        }, 1),
        _event("spatial.world_state", "blarglike", {
            "player_position_available": True,
            "navigation_semantic_target_count": 0,
            "navigation_suggestion_available": True,
            "navigation_target_role": "frontier",
            "navigation_exploration_step": True,
            "navigation_path_cells": 3,
        }, 2),
        _event("lumine_cpu.navigation_arbitration", "blarglike", {
            "navigation_target_role": "frontier", "navigation_path_cells": 3,
            "route_action_selected": False, "state": "unmatched",
        }, 3),
        _event("lumine_cpu.navigation_arbitration", "blarglike", {
            "navigation_target_role": "frontier", "navigation_path_cells": 3,
            "route_action_selected": True, "state": "selected",
        }, 4),
    ]}

    row = next(row for row in build_capability_health(trace, config)["aggregate"]
               if row["capability_id"] == "spatial_frontier_exploration")

    assert row["enabled"] is True
    assert row["activation_opportunities"] == 2
    assert row["activations"] == 2
    assert row["successful_outputs"] == 1
    assert row["runtime_errors"] == 1


def test_gamescaling_frontier_arbitration_is_included_in_health_evidence():
    trace = {"episode": [
        _event("spatial.world_state", "blarglike", {
            "player_position_available": True,
            "navigation_semantic_target_count": 0,
        }, 1),
        _event("gamescaling.navigation_arbitration", "blarglike", {
            "navigation_target_role": "frontier", "navigation_path_cells": 3,
            "route_action_selected": True, "state": "selected",
        }, 2)]}

    row = next(row for row in build_capability_health(trace,
        {"agent":"gamescaling", "games":["blarglike"]})["aggregate"]
        if row["capability_id"] == "spatial_frontier_exploration")

    assert row["enabled"] is True
    assert row["activation_opportunities"] == 1
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1


def test_verified_route_feedback_requires_a_correlated_physical_outcome():
    trace = {"episode":[
        _event("gamescaling.navigation_arbitration", "blarglike", {
            "route_action_selected":True, "route_step_tracking_started":True,
            "navigation_target_role":"frontier", "navigation_path_cells":2,
        }, 1),
        _event("spatial.route_progress", "blarglike", {
            "state":"blocked", "verified":True,
            "source_observation_id":"o1", "result_observation_id":"o2",
        }, 2),
    ]}
    row = next(row for row in build_capability_health(trace,
        {"agent":"gamescaling", "games":["blarglike"]})["aggregate"]
        if row["capability_id"] == "verified_route_step_feedback")
    assert row["enabled"] is True
    assert row["activation_opportunities"] == 1
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1


def test_resource_navigation_requires_fresh_visual_budget_provenance():
    trace = {"episode": [
        _event("spatial.world_state", "blarglike", {
            "resource_reading_count":1, "resource_budgets":{"energy":4.0},
            "resource_budget_source_observation_id":"obs-current",
        }, 1)]}
    row = next(row for row in build_capability_health(trace,
        {"agent":"gamescaling", "games":["blarglike"]})["aggregate"]
        if row["capability_id"] == "spatial_world_model_resource_navigation")
    assert row["successful_outputs"] == 1


def test_persistent_action_memory_reports_save_and_revalidation():
    trace = {"episode": [
        _event("learning.persistent_memory", "blarglike", {
            "state":"saved", "knowledge_id":"memory-1",
            "semantic_action_id":"action:right", "evaluator_data_used":False,
        }, 1),
        _event("learning.persistent_memory", "blarglike", {
            "state":"revalidated", "knowledge_id":"memory-1",
            "semantic_action_id":"action:right", "observation_id":"current",
            "evaluator_data_used":False,
        }, 2)]}
    row = next(row for row in build_capability_health(trace,
        {"agent":"gamescaling", "games":["blarglike"]})["aggregate"]
        if row["capability_id"] == "productive_persistence")
    assert row["enabled"] is True
    assert row["activation_opportunities"] == 2
    assert row["successful_outputs"] == 2


def test_spatial_runtime_evidence_reports_only_measured_outputs():
    stationary = SpatialEntity("s", "target", (10, 10), (10, 10), (0, 0), (0, 0),
        (0, 0), ((10, 10),), .9, 0, "obs-1", 1.0)
    moving = SpatialEntity("m", "resource", (20, 20), (20, 20), (3, 0), (0, 0),
        (1, 0), ((21, 20),), .9, 0, "obs-1", 1.0, previous_position=(17, 20))
    snapshot = SpatialSnapshot("ep", "scene", "obs-1", 1.0, (0, 0), .8,
        {"s": stationary, "m": moving}, None, 0.0,
        "insufficient_input_motion_evidence", False, 1.0)
    evidence = capability_evidence(snapshot,
        navigation_suggestion={"path": [(0, 0), (1, 0)], "target_track_id": "m"},
        movement_cost_samples={"right": 2})
    assert evidence["kinematic_entity_count"] == 1
    assert evidence["predicted_entity_count"] == 1
    assert evidence["camera_estimate_available"] is True
    assert evidence["navigation_suggestion_available"] is True
    assert evidence["navigation_path_cells"] == 2
    assert evidence["movement_cost_sample_count"] == 2

    player = SpatialEntity("p", "player", (31, 42), (31, 42), (0, 0), (0, 0),
        (0, 0), (), .9, .1, "obs-player", 1.0)
    identified = SpatialSnapshot("ep", "scene", "obs-player", 1.1, (0, 0), .8,
        {"p": player}, "p", .9, "validated_semantic_player_identification", False, 1.0)
    identity_evidence = capability_evidence(identified)
    assert identity_evidence["player_position_available"] is True
    assert identity_evidence["player_position"] == (31, 42)
    assert identity_evidence["player_position_source_observation_id"] == "obs-player"
    assert identity_evidence["player_identity_provenance"] == "validated_semantic_player_identification"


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


def test_semantic_learning_requires_a_dispatched_trial_with_semantic_context():
    events = [
        _event("learning.action_trial", "blarglike", {"event": "action_trial_started",
            "context_key": "ctx|roles=player,resource", "dispatch_confirmed": False}, 1),
        _event("learning.action_trial", "blarglike", {"event": "completed",
            "context_key": "ctx|roles=player,resource", "dispatch_confirmed": True}, 2),
    ]
    row = next(item for item in build_capability_health({"ep": events},
        {"games": ["blarglike"], "capabilities": {"semantic_learning": True}}, {})[
        "aggregate"] if item["capability_id"] == "semantic_learning")
    assert row["activations"] == 1
    assert row["successful_outputs"] == 1
    assert row["status"] == "PASS"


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


def test_aggregate_indicator_opportunities_do_not_leak_between_games():
    trace = {
        "ep-asteroid": [
            _event("reward.indicators_discovered", "asteroid_capitalist", {
                "registration": {"registered_count": 1, "indicator_ids": ["score"]}}, 1),
            _event("observation.available", "asteroid_capitalist", {}, 2),
        ],
        "ep-blarglike": [_event("observation.available", "blarglike", {}, 3)],
    }
    health = build_capability_health(trace, {
        "games": ["asteroid_capitalist", "blarglike"], "objective_reward_mode": "coach",
    })
    row = next(item for item in health["aggregate"]
               if item["capability_id"] == "objective_reward_learning")
    assert row["activation_opportunities"] == 1
    assert row["activation_opportunities"] == sum(
        next(item for item in rows if item["capability_id"] == "objective_reward_learning")[
            "activation_opportunities"] for rows in health["games"].values())


def test_v102_capability_health_requires_and_recognizes_runtime_evidence():
    capabilities = {
        "autonomous_object_discovery": True,
        "robust_spatial_correlation": True,
        "visual_navigation_reconstruction": True,
        "spatial_control_primitives": True,
    }
    config = {"games": ["asteroid_capitalist"], "capabilities": capabilities}
    events = [
        _event("observation.available", "asteroid_capitalist", {}, 1),
        _event("spatial.world_state", "asteroid_capitalist", {
            "provisional_entity_count": 2,
            "motion_profile_count": 1,
            "camera_following": True,
            "navigation_grid": {"geometry_confidence": .8, "width": 8, "height": 6},
        }, 2),
        _event("cpu.dynamic_candidate_evaluation", "asteroid_capitalist", {
            "spatial_control_candidate_count": 3,
        }, 3),
    ]
    health = build_capability_health({"episode": events}, config, {})
    rows = {row["capability_id"]: row for row in health["aggregate"]}
    for capability_id in (
        "autonomous_cpu_object_discovery",
        "adaptive_spatial_motion_model",
        "visual_navigation_reconstruction",
        "short_horizon_spatial_control",
    ):
        assert rows[capability_id]["successful_outputs"] == 1
        assert rows[capability_id]["status"] == "PASS"


def test_v102_capability_health_does_not_pass_without_measured_outputs():
    health = build_capability_health({"episode": [
        _event("observation.available", "asteroid_capitalist", {}, 1),
    ]}, {"games": ["asteroid_capitalist"], "capabilities": {
        "autonomous_object_discovery": True,
        "robust_spatial_correlation": True,
        "visual_navigation_reconstruction": True,
        "spatial_control_primitives": True,
    }}, {})
    rows = {row["capability_id"]: row for row in health["aggregate"]}
    for capability_id in (
        "autonomous_cpu_object_discovery",
        "adaptive_spatial_motion_model",
        "visual_navigation_reconstruction",
        "short_horizon_spatial_control",
    ):
        assert rows[capability_id]["successful_outputs"] == 0


def test_adaptive_motion_health_accepts_confirmed_action_effect_evidence():
    config = {"games": ["blarglike"], "capabilities": {
        "robust_spatial_correlation": True}}
    effect = {"outcome": "displacement_confirmed", "direction": "right",
        "displacement_px": 24.0, "source_observation_id": "obs-2"}
    event = _event("spatial.world_state", "blarglike", {
        "movement_effect": effect, "motion_profile_count": 0,
        "camera_following": False}, 2)

    health = build_capability_health({"episode": [event]}, config, {})
    row = next(item for item in health["aggregate"]
        if item["capability_id"] == "adaptive_spatial_motion_model")

    assert row["activation_opportunities"] > 0
    assert row["successful_outputs"] == 1
    assert row["status"] == "PASS"


def test_player_identity_health_requires_fresh_usable_position_for_any_validated_basis():
    config = {"games": ["blarglike"], "capabilities": {"spatial_world_model": True}}
    base = {"player_track_id": "avatar", "player_identity_confidence": .9,
        "player_identity_provenance": "validated_semantic_player_identification",
        "player_position_available": True, "player_position": [31, 42],
        "player_position_freshness_s": .1,
        "player_position_source_observation_id": "obs-2", "observation_id": "obs-2"}
    good = build_capability_health({"ep": [
        _event("spatial.world_state", "blarglike", base, 1)]}, config)["aggregate"]
    capability = next(row for row in good if row["capability_id"] ==
        "player_identification_input_movement")
    assert capability["successful_outputs"] == 1
    stale = {**base, "player_position_freshness_s": .8}
    health = build_capability_health({"ep": [
        _event("spatial.world_state", "blarglike", stale, 1)]}, config)["aggregate"]
    capability = next(row for row in health if row["capability_id"] ==
        "player_identification_input_movement")
    assert capability["successful_outputs"] == 0


def test_standalone_lumine_health_counts_empty_output_as_success_and_failures():
    config = {"agent": "lumine2", "games": ["blarglike"]}
    trace = {"episode": [
        _event("lumine.inference_attempt", "blarglike", {
            "observation_id": "obs-1", "state": "completed_empty", "valid_empty_action": True}, 1),
        _event("lumine.inference_attempt", "blarglike", {
            "observation_id": "obs-2", "state": "connection_failed", "error": "offline"}, 2),
    ]}
    rows = {row["capability_id"]: row for row in
        build_capability_health(trace, config)["aggregate"]}
    inference = rows["standalone_lumine_inference"]
    assert inference["activation_opportunities"] == 2
    assert inference["successful_outputs"] == 1
    assert inference["runtime_errors"] == 1


def test_lumine_visual_capture_health_uses_retained_screenshot_reference():
    health = build_capability_health({"ep": [
        _event("observation.available", "blarglike", {
            "observation_id": "obs-1", "screenshot": "screenshots/frame.jpg"}, 1)]},
        {"agent": "lumine2", "games": ["blarglike"]})
    rows = {row["capability_id"]: row for row in health["aggregate"]}
    assert rows["visual_capture_processing"]["successful_outputs"] == 1
    assert rows["cpu_exploration_action_execution"]["enabled"] is True


def test_lumine_cpu_mode_enables_only_applicable_capabilities_and_requires_trace_success():
    config = {"agent": "lumine2-cpu", "games": ["blarglike"]}
    trace = {"episode": [
        _event("lumine_cpu.assessment", "blarglike", {
            "state": "assessed", "source_observation_id": "obs-1",
            "new_evidence": True, "owner": "lumine2"}, 1),
        _event("lifecycle.source_recognition", "blarglike", {
            "state": "active", "source": "visual", "observation_id": "obs-1"}, 2),
        _event("agent.decision", "blarglike", {"controller_id": "lumine2",
            "action": {"tool": "press_key", "params": {}}}, 3),
        _event("input.dispatched", "blarglike", {
            "controller_id": "lumine2-cpu-lifecycle", "key": "Enter"}, 4),
        _event("lumine_cpu.arbitration", "blarglike", {
            "selected": "lumine2", "reason": "normal_gameplay"}, 5),
        _event("lumine_cpu.arbitration", "blarglike", {
            "candidate_source": "cpu", "candidate_id": "cpu-low",
            "selected": False, "selected_source": "lumine2",
            "reason": "ranking_rejection"}, 5.5),
        _event("lumine_cpu.assessment", "blarglike", {
            "state": "recovery_action_selected", "stagnated": True,
            "takeover_requires_failed_lumine_action": True,
            "lumine_failure_observations": 3, "cpu_action_grounded": True}, 6),
    ]}
    rows = {row["capability_id"]: row for row in
        build_capability_health(trace, config)["aggregate"]}
    cpu_monitor = rows["lumine_cpu_visual_monitoring"]
    assert cpu_monitor["enabled"] is True
    assert cpu_monitor["successful_outputs"] == 1
    assert rows["lifecycle_recognition_recovery"]["successful_outputs"] == 1
    assert rows["cpu_exploration_action_execution"]["enabled"] is True
    assert rows["cpu_exploration_action_execution"]["successful_outputs"] == 1
    assert rows["lumine_cpu_visual_monitoring"]["status"] == "PASS"
    assert rows["lumine_cpu_action_arbitration"]["successful_outputs"] == 1
    assert rows["lumine_cpu_verified_recovery"]["successful_outputs"] == 1

    no_trace = {row["capability_id"]: row for row in
        build_capability_health({}, config)["aggregate"]}
    assert no_trace["lumine_cpu_visual_monitoring"]["status"] == "NOT_EXERCISED"
    assert no_trace["standalone_lumine_inference"]["enabled"] is True


def test_standalone_lumine_lifecycle_profile_assesses_its_cpu_recovery_path():
    config = {"agent": "lumine2", "games": ["asteroid_capitalist"]}
    trace = {"episode": [
        _event("lumine_cpu.assessment", "asteroid_capitalist", {
            "state": "recovery_action_selected", "source_observation_id": "obs-2",
            "recovery_trigger": "prolonged_unproductive_inactivity",
            "unproductive_duration_s": 12.0, "takeover_requires_failed_lumine_action": True,
            "lumine_failure_observations": 0, "cpu_action_grounded": True}, 1),
        _event("lumine_cpu.arbitration", "asteroid_capitalist", {
            "selected": "cpu", "reason": "prolonged_unproductive_inactivity"}, 2),
    ]}
    rows = {row["capability_id"]: row for row in
        build_capability_health(trace, config)["aggregate"]}
    assert rows["lumine_cpu_verified_recovery"]["enabled"] is True
    assert rows["lumine_cpu_verified_recovery"]["successful_outputs"] == 1
    assert rows["lumine_cpu_verified_recovery"]["status"] == "PASS"


def test_lumine_cpu_recovery_health_accepts_grounded_inactivity_takeover():
    trace = {"episode": [_event("lumine_cpu.assessment", "blarglike", {
        "state": "recovery_action_selected",
        "recovery_trigger": "prolonged_unproductive_inactivity",
        "unproductive_duration_s": 12.0,
        "takeover_requires_failed_lumine_action": True,
        "lumine_failure_observations": 0,
        "cpu_action_grounded": True}, 1)]}
    rows = {row["capability_id"]: row for row in build_capability_health(
        trace, {"agent": "lumine2-cpu", "games": ["blarglike"]})["aggregate"]}
    recovery = rows["lumine_cpu_verified_recovery"]
    assert recovery["activation_opportunities"] == 1
    assert recovery["successful_outputs"] == 1
    assert recovery["status"] == "PASS"


def test_gamescaling_capability_requires_successful_inference_trace():
    config = {"agent": "gamescaling", "games": ["blarglike"]}
    trace = {"episode": [
        _event("gamescaling.inference_attempt", "blarglike", {"state": "pending"}, 1),
        _event("gamescaling.inference_attempt", "blarglike", {"state": "failed"}, 2),
        _event("gamescaling.inference_attempt", "blarglike", {"state": "completed"}, 3),
    ]}
    rows = {row["capability_id"]: row for row in
        build_capability_health(trace, config)["aggregate"]}
    proposal = rows["gamescaling_async_proposals"]
    assert proposal["enabled"] is True
    assert proposal["activation_opportunities"] == 3
    assert proposal["successful_outputs"] == 1
    assert proposal["runtime_errors"] == 1
    assert proposal["status"] == "PASS"


def test_gamescaling_execution_history_requires_a_confirmed_pair_in_successful_request():
    config = {"agent": "gamescaling", "games": ["blarglike"]}
    trace = {"episode": [
        _event("gamescaling.inference_attempt", "blarglike", {
            "state":"completed", "history_observation_indices":[]}, 1),
        _event("gamescaling.inference_attempt", "blarglike", {
            "state":"completed", "history_observation_indices":[4,5]}, 2),
    ]}
    rows = {row["capability_id"]: row for row in
        build_capability_health(trace, config)["aggregate"]}
    assert rows["gamescaling_execution_history"]["status"] == "PASS"
    assert rows["gamescaling_execution_history"]["successful_outputs"] == 1


def test_gamescaling_cpu_health_is_independent_of_lumine_recovery():
    trace = {"episode": [
        _event("gamescaling.arbitration", "blarglike", {
            "selected": True, "reason": "selected"}, 1),
    ]}
    rows = {row["capability_id"]: row for row in build_capability_health(
        trace, {"agent": "gamescaling", "games": ["blarglike"]})["aggregate"]}
    assert rows["gamescaling_cpu_arbitration"]["status"] == "PASS"
    assert rows["lumine_cpu_visual_monitoring"]["enabled"] is False
    assert rows["lumine_cpu_action_arbitration"]["enabled"] is False


def test_gcastarter_does_not_claim_the_gamescaling_lifecycle_arbitration_path():
    trace = {"episode": [_event("gamescaling.arbitration", "blarglike",
        {"selected": True, "candidate_source": "gcastarter_cpu"}, 1)]}
    rows = {row["capability_id"]: row for row in build_capability_health(
        trace, {"agent": "gcastarter", "games": ["blarglike"]})["aggregate"]}

    assert rows["gamescaling_cpu_arbitration"]["enabled"] is False
    assert rows["gamescaling_cpu_arbitration"]["status"] == "DISABLED"
    assert rows["gamescaling_async_proposals"]["enabled"] is False
    assert rows["gcastarter_model_inference"]["enabled"] is True
    assert rows["gcastarter_model_arbitration"]["enabled"] is True


def test_gcastarter_strategic_script_selection_requires_selected_script_evidence():
    config = {"agent": "gcastarter", "gcastarter_architecture": "strategic_scripts",
              "gcastarter_backend": "codex_app_server", "games": ["off_line"]}
    trace = {"episode": [
        _event("model.request.created", "off_line", {
            "request_type": "strategic_scripts", "request_id": "r1"}, 1),
        _event("model.response", "off_line", {
            "request_type": "strategic_scripts", "status": "valid", "request_id": "r1"}, 2),
        _event("gcastarter.strategic_scripts", "off_line", {
            "status": "valid", "queue": ["cpu-forward", "generated-forward"],
            "registered_script_ids": ["generated-forward"]}, 3),
        _event("gcastarter.script_arbitration", "off_line", {
            "selected_source": "gcastarter_strategic_script",
            "script_id": "generated-forward"}, 3.5),
        _event("model.request.created", "off_line", {
            "request_type": "strategic_scripts", "request_id": "r2"}, 4),
        _event("model.response", "off_line", {
            "request_type": "strategic_scripts", "status": "invalid", "request_id": "r2"}, 5),
    ]}

    rows = {row["capability_id"]: row for row in
        build_capability_health(trace, config)["aggregate"]}

    assert rows["gcastarter_strategic_script_queue"]["enabled"] is True
    assert rows["gcastarter_strategic_script_queue"]["activation_opportunities"] == 3
    assert rows["gcastarter_strategic_script_queue"]["successful_outputs"] == 1
    assert rows["gcastarter_strategic_script_queue"]["runtime_errors"] == 1
    assert rows["gcastarter_strategic_script_queue"]["status"] == "PASS"


def test_gcastarter_lifecycle_health_uses_script_arbitration_transitions():
    trace = {"episode": [
        _event("gcastarter.script_arbitration", "off_line", {
            "lifecycle_state": "start", "lifecycle_owner": "cpu",
            "selected_source": "gcastarter_lifecycle_script"}, 1),
        _event("gcastarter.script_arbitration", "off_line", {
            "lifecycle_state": "active", "lifecycle_owner": "adaptive",
            "selected_source": "gcastarter_cpu_script"}, 2),
    ]}
    rows = {row["capability_id"]: row for row in build_capability_health(
        trace, {"agent": "gcastarter", "games": ["off_line"],
                "gcastarter_architecture": "script_v2"}, {})["aggregate"]}
    lifecycle = rows["lifecycle_recognition_recovery"]
    assert lifecycle["enabled"] is True
    assert lifecycle["activation_opportunities"] == 2
    assert lifecycle["successful_outputs"] == 1
    assert lifecycle["status"] == "PASS"






def test_gcastarter_debug_health_requires_flushed_screenshot_evidence():
    config = {"agent": "gcastarter", "gcastarter_debug": True, "games": ["blarglike"]}
    trace = {"episode": [
        _event("gcastarter.debug_evidence", "blarglike", {"state": "started"}, 1),
        _event("gcastarter.debug_evidence", "blarglike", {"state": "completed",
            "event_count": 20, "inference_calls": 2, "screenshot_count": 4}, 2),
    ]}
    rows = {row["capability_id"]: row for row in
        build_capability_health(trace, config)["aggregate"]}
    assert rows["gcastarter_debug_evidence"]["enabled"] is True
    assert rows["gcastarter_debug_evidence"]["activation_opportunities"] == 1
    assert rows["gcastarter_debug_evidence"]["successful_outputs"] == 1
    assert rows["gcastarter_debug_evidence"]["status"] == "PASS"




def test_gcastarter_gamescaling_backend_capabilities_use_native_trace_events():
    config = {"agent": "gcastarter", "gcastarter_backend": "gamescaling",
              "games": ["blarglike"]}
    trace = {"episode": [
        _event("gamescaling.inference_attempt", "blarglike", {
            "state": "completed", "action_count": 1,
            "history_observation_indices": [0, 1]}, 1),
        _event("gamescaling.arbitration", "blarglike", {
            "candidate_source": "gamescaling", "selected": True}, 2),
    ]}
    rows = {row["capability_id"]: row for row in
            build_capability_health(trace, config)["aggregate"]}
    assert rows["gcastarter_model_inference"]["successful_outputs"] == 1
    assert rows["gcastarter_model_execution_history"]["successful_outputs"] == 1
    assert rows["gcastarter_model_arbitration"]["successful_outputs"] == 1
    assert rows["gcastarter_model_inference"]["status"] == "PASS"
    assert rows["gcastarter_model_execution_history"]["status"] == "PASS"
    assert rows["gcastarter_model_arbitration"]["status"] == "PASS"
    assert rows["gcastarter_qwen_inference"]["status"] == "DISABLED"


def test_direct_fresh_proposal_events_establish_both_arbitration_capabilities():
    lumine = build_capability_health({"episode":[_event("lumine_cpu.arbitration",
        "blarglike", {"candidate_source":"lumine2", "selected":True,
            "reason":"selected_direct_fresh_proposal"}, 1)]},
        {"agent":"lumine2-cpu", "games":["blarglike"]})
    lumine_row = next(row for row in lumine["aggregate"]
        if row["capability_id"] == "lumine_cpu_action_arbitration")
    assert lumine_row["successful_outputs"] == 1
    assert lumine_row["status"] == "PASS"

    gamescaling = build_capability_health({"episode":[_event("gamescaling.arbitration",
        "blarglike", {"candidate_source":"gamescaling", "selected":True,
            "reason":"selected_direct_fresh_proposal"}, 1)]},
        {"agent":"gamescaling", "games":["blarglike"]})
    gamescaling_row = next(row for row in gamescaling["aggregate"]
        if row["capability_id"] == "gamescaling_cpu_arbitration")
    assert gamescaling_row["successful_outputs"] == 1
    assert gamescaling_row["status"] == "PASS"


def test_gcastarter_training_memory_requires_traced_successful_consolidation():
    config = {"agent": "gcastarter", "games": ["example"],
        "gcastarter_training_memory": True}
    trace = {"episode": [
        _event("gcastarter.strategic_memory", "example", {"status": "review_started"}, 1),
        _event("gcastarter.strategic_memory", "example", {
            "status": "updated", "word_count": 24}, 2),
    ]}

    row = {item["capability_id"]: item for item in
        build_capability_health(trace, config)["aggregate"]}[
            "gcastarter_training_memory_consolidation"]

    assert row["enabled"] is True
    assert row["activation_opportunities"] == 1
    assert row["successful_outputs"] == 1
    assert row["status"] == "PASS"


def test_gcastarter_training_memory_treats_no_new_knowledge_as_successful_review():
    config = {"agent": "gcastarter", "games": ["example"],
        "gcastarter_training_memory": True}
    trace = {"episode": [
        _event("gcastarter.strategic_memory", "example", {"status": "review_started"}, 1),
        _event("gcastarter.strategic_memory", "example", {
            "status": "no_new_knowledge", "word_count": 24, "new_lessons_count": 0}, 2),
    ]}
    row = next(item for item in build_capability_health(trace, config)["aggregate"]
        if item["capability_id"] == "gcastarter_training_memory_consolidation")

    assert row["successful_outputs"] == 1
    assert row["status"] == "PASS"
def test_gcastarter_target_navigation_requires_runtime_movement_evidence():
    events = [_event("gcastarter.target_navigation", "blarglike", {
        "state": "move", "movement_selected": True,
        "source_observation_id": "obs-1"}, 1)]
    health = build_capability_health({"episode": events}, {
        "agent": "gcastarter", "games": ["blarglike"],
        "gcastarter_architecture": "strategic_scripts"}, {})
    row = next(item for item in health["aggregate"]
        if item["capability_id"] == "gcastarter_target_oriented_cpu_navigation")
    assert row["successful_outputs"] == 1
    assert row["status"] == "PASS"
