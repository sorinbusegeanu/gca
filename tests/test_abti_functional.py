from __future__ import annotations

from tools.abti import analysis


def event(sequence, event_type, payload, *, game="blarglike", episode="ep-1",
          elapsed=None, **correlations):
    return {
        "event_id": f"event-{sequence}", "event_type": event_type,
        "sequence": sequence, "game_id": game, "episode_id": episode,
        "elapsed_gameplay_s": elapsed if elapsed is not None else sequence / 10,
        "timestamp_monotonic": sequence / 10,
        "payload": payload, "correlations": correlations,
    }


def functional_trace():
    return [
        event(1, "objective.provisional", {"text": "Reach the stairs", "status": "provisional",
            "confidence": .4, "source": "public_instruction", "first_observation_id": "o1"},
            elapsed=0.2, observation_id="o1"),
        event(2, "objective.initialized", {"primary_objective": "Reach the stairs",
            "current_objective_id": "stairs", "latency_s": 12.0}, elapsed=12.2,
            observation_id="o2", request_id="r1"),
        event(3, "strategy.objectives", {"previous": "Reach exit", "current": "Gather and descend",
            "reason": "new visual evidence"}, elapsed=13.0, observation_id="o3"),
        event(4, "lifecycle.evidence", {"previous_state": "title", "state": "active",
            "transition": "title->active", "source_frame_id": 10,
            "confirmation_gates": {"active_confirmation_accepted": True}}, elapsed=13.2,
            observation_id="o3"),
        event(5, "spatial.world_state", {"player_track_id": "player-1",
            "player_identity_confidence": .9, "player_identity_provenance": "motion",
            "entity_count": 3, "provisional_entity_count": 1,
            "navigation_suggestion_available": True, "scene_changed": False,
            "source_capture_monotonic_s": 20.0, "source_observation_id": "o4"},
            elapsed=13.4, observation_id="o4"),
        event(6, "visual.entity_track", {"entity_type": "player", "semantic_role": "player",
            "track_id": "player-1", "state": "tracked", "centroid_viewport_px": [100, 80],
            "source_frame_id": 12}, elapsed=13.4, observation_id="o4"),
        event(7, "visual.entity_track", {"entity_type": "stairs", "semantic_role": "objective",
            "track_id": "stairs-1", "state": "appeared", "centroid_viewport_px": [145, 80],
            "source_frame_id": 12}, elapsed=13.4, observation_id="o4"),
        event(8, "cpu.action_selection", {"candidate_id": "c1", "trial_id": "t1",
            "selected_action": {"action": "press_key", "key": "ArrowRight"},
            "expected_effect": "move toward stairs", "candidate_scores": [
                {"candidate_id": "c1", "score": .8, "action": {"key": "ArrowRight"}},
                {"candidate_id": "c2", "score": .5, "action": {"key": "ArrowLeft"}}]},
            elapsed=13.6, observation_id="o5", candidate_id="c1", trial_id="t1"),
        event(9, "tactical.recommendation_selection", {"selected": True,
            "changed_cpu_decision": True, "candidate_id": "c1", "cpu_candidate_id": "c2"},
            elapsed=13.7, observation_id="o5", candidate_id="c1", request_id="r2"),
        event(10, "agent.decision", {"selected_execution_mode": "tactical",
            "action": {"action": "press_key", "key": "ArrowRight"},
            "candidate_id": "c1", "screenshot_ref": "screenshots/o5.jpg"},
            elapsed=13.8, observation_id="o5", candidate_id="c1"),
        event(11, "input.dispatched", {"execution_id": "x1", "candidate_id": "c1",
            "candidate_trial_id": "t1", "source_observation_id": "o5",
            "action": {"action": "press_key", "key": "ArrowRight"}},
            elapsed=14.0, observation_id="o5", execution_id="x1", candidate_id="c1",
            trial_id="t1"),
        event(12, "action.execution_feedback", {"execution_id": "x1", "candidate_id": "c1",
            "candidate_trial_id": "t1", "state": "completed", "actual_input": True,
            "intended_effect": "move toward stairs"}, elapsed=14.2, execution_id="x1",
            candidate_id="c1", trial_id="t1"),
        event(13, "reward.indicator_measurement", {"indicator_id": "floor", "valid": True,
            "value": 2}, elapsed=14.4, observation_id="o6"),
        event(14, "learning.objective_reward", {"reward": .5, "candidate_id": "c1",
            "attributed_execution_ids": ["x1"], "learning_applied": True}, elapsed=14.5,
            observation_id="o6", execution_id="x1", candidate_id="c1", trial_id="t1"),
        event(15, "learning.mechanics_hypothesis", {"state": "reinforced",
            "hypothesis": "right moves toward stairs", "candidate_id": "c1"},
            elapsed=14.6, candidate_id="c1"),
    ]


def test_functional_diagnostics_builds_correlated_g1_to_g6_summaries_and_timeline():
    assessment = {"issues": [{"decision_assessments": [{
        "game_id": "blarglike", "observation_id": "o5", "component": "tactical_llm",
        "visual_appropriateness": "appropriate", "visual_evidence_basis": "stairs lie right of player",
    }]}]}

    report = analysis._functional_diagnostics({"ep-1": functional_trace()},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation=assessment)

    assert set(report["group_definitions"]) == {"G1", "G2", "G3", "G4", "G5", "G6"}
    game = report["per_game"]["blarglike"]
    assert game["groups"]["G1"]["initial_objective"] == "Reach the stairs"
    assert game["groups"]["G1"]["refinement_count"] == 1
    assert game["groups"]["G2"]["player_identity"]["track_id"] == "player-1"
    assert game["groups"]["G2"]["relevant_entities"]["stairs-1"]["relative_to_player_px"] == [45, 0]
    state_change = next(row for row in report["timeline"] if row["event_type"] == "spatial.world_state")
    assert state_change["details"]["navigation_suggestion_available"] is True
    assert state_change["details"]["scene_changed"] is False
    behavior = game["groups"]["G3"]["behaviour_transitions"][-1]
    assert behavior["intended_effect"] == "move toward stairs"
    assert behavior["strongest_alternative"]["candidate_id"] == "c2"
    assert behavior["visual_appropriateness"] == "appropriate"
    assert game["groups"]["G4"]["confirmed_physical_actions"] == 1
    assert game["groups"]["G5"]["valid_measurements"] == 1
    assert game["groups"]["G5"]["progress_events"][-1]["associated_behaviour"][
        "intended_effect"] == "move toward stairs"
    assert game["groups"]["G6"]["learning_updates"] == 2
    timeline = report["timeline"]
    assert timeline == sorted(timeline, key=lambda row: row["elapsed_s"])
    assert {"event-2", "event-9", "event-11", "event-14", "event-15"} <= {
        reference for row in timeline for reference in row["event_ids"]}


def test_functional_reports_integrate_summary_timeline_and_score_impact_grouping():
    report = analysis._functional_diagnostics({"ep-1": functional_trace()},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={"issues": [{
            "issue_id": "I1", "functions": ["F1", "F7"], "severity": "high",
            "blocks_progression": True, "affected_games": "Blarglike",
        }]})
    data = {"benchmark": {"aggregate_score": 0.0, "scoring_coverage": {"scored": 1, "total": 1}},
        "functional_diagnostics": report}

    summary = analysis._functional_summary_report(data)
    timeline = analysis._functional_timeline_report(report)
    improvements = analysis._improvements_report({"issues": report["prioritized_issues"]})

    assert all(f"G{i}" in summary for i in range(1, 7))
    assert "00:12.20" in timeline or "12.20s" in timeline
    assert "G1" in improvements and "G4" in improvements
    assert "normalized-score impact" in improvements.lower()
    assert "Reach the stairs" in summary
    assert "move toward stairs" in summary
    assert "right moves toward stairs" in summary


def test_context_overflow_evidence_is_assigned_to_capability_group_and_reported():
    context = {"model": "test-model", "context_capacity": 8192,
        "capacity_source": "catalogue", "message_count": 2,
        "text_input_tokens": 7000, "image_input_tokens": 1024,
        "schema_tool_tokens": 200, "completion_tokens": 512,
        "total_input_tokens": 8224, "total_tokens": 8736,
        "utilization": 1.066, "compactions": [{"stage": "overflow_recovery",
            "context_tokens_before": 8736, "context_tokens_after": 6400}],
        "recovery_outcome": "failed"}
    trace = [
        event(1, "model.response", {"state": "failed", "request_type": "indicator_discovery",
            "functional_group": "G5", "request_id": "r1", "latency_s": 1.2,
            "context_management": context}, request_id="r1"),
        event(2, "model.response", {"state": "completed", "request_type": "minimal_coaching",
            "functional_group": "G3", "request_id": "r2", "latency_s": .3,
            "context_management": {**context, "recovery_outcome": "recovered"}}, request_id="r2"),
    ]
    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={})
    game = report["per_game"]["blarglike"]
    assert game["groups"]["G5"]["context_management_failures"][0]["request_id"] == "r1"
    assert game["groups"]["G3"]["context_compaction_count"] == 1
    assert any(row["group_id"] == "G5" and row["finding_id"].endswith("context_overflow_or_recovery_failure")
               for row in game["findings"])
    summary = analysis._functional_summary_report({"benchmark": {},
        "functional_diagnostics": report})
    assert "context recovery failed 1 time(s)" in summary


def test_abti_benchmark_debug_flag_is_available():
    from tools.abti.cli import _parser
    from gca.benchmark import parser as benchmark_parser

    parsed = _parser().parse_args(["benchmark", "--debug", "--duration", "30"])
    runtime = benchmark_parser().parse_args(["--suite", "gga-practice", "--abti-debug", "--dry-run"])

    assert parsed.debug is True
    assert runtime.abti_debug is True


def test_functional_timeline_keeps_episode_chronology_and_aggregates_repetition():
    repeated = [event(i + 1, "cpu.action_selection", {
        "candidate_id": "walk", "trial_id": f"trial-{i}",
        "selected_action": {"action": "press_key", "key": "ArrowRight"},
        "expected_effect": "approach exit", "selection_rationale": "exit is visible",
    }, elapsed=i / 100, observation_id=f"obs-{i}") for i in range(380)]
    repeated.extend(event(381 + i, "objective.revised", {
        "previous": f"objective {i}", "current": f"objective {i + 1}",
        "reason": "new objective evidence"}, elapsed=3.81 + i / 100,
        observation_id=f"revision-{i}") for i in range(320))
    repeated.extend([
        event(701, "reward.objective_event", {"outcome": "floor_advanced",
            "attributed_execution_ids": ["exec-701"]}, elapsed=7.01),
        event(702, "learning.mechanics_hypothesis", {"state": "reinforced",
            "hypothesis": "right advances floor"}, elapsed=7.02),
    ])
    second_episode = [event(1, "objective.initialized", {
        "primary_objective": "Find the key", "latency_s": 1.0,
    }, episode="ep-2", elapsed=.5, observation_id="same-observation")]

    report = analysis._functional_diagnostics({"ep-1": repeated, "ep-2": second_episode},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})

    assert "ep-1" in report["timelines_by_episode"]
    assert "ep-2" in report["timelines_by_episode"]
    assert report["timelines_by_episode"]["ep-1"] == sorted(
        report["timelines_by_episode"]["ep-1"], key=lambda row: row["elapsed_s"])
    assert len(report["timeline"]) > 300
    assert len([row for row in report["timeline"] if row["event_type"] == "cpu.action_selection"]) == 1
    assert {"event-700", "event-701", "event-702"} <= {
        ref for row in report["timeline"] for ref in row["event_ids"]}
    assert report["timelines_by_episode"]["ep-1"][-1]["episode_id"] == "ep-1"


def test_timeline_aggregates_minor_entity_motion_but_keeps_major_changes_and_trace_refs():
    trace = [event(100 + i, "spatial.world_state", {
        "player_track_id": "player-1", "player_identity_confidence": .9,
        "player_x": 100 + i * 2, "player_y": 80, "entity_count": 2,
        "entities": [{"track_id": "enemy-1", "role": "enemy", "state": "tracked",
            "position": [200 + i * 2, 80]}],
    }, elapsed=i / 10) for i in range(20)]
    trace.extend(event(i + 1, "visual.entity_track", {
        "track_id": "enemy-1", "semantic_role": "enemy",
        "state": "tracked" if i == 0 else "moved",
        "centroid_viewport_px": [100 + i * 2, 80], "source_frame_id": i + 1,
    }, elapsed=i / 10) for i in range(20))
    trace.extend([
        event(21, "visual.entity_track", {"track_id": "enemy-1", "semantic_role": "enemy",
            "state": "attacking", "threat_level": "high", "centroid_viewport_px": [180, 80]}, elapsed=2.1),
        event(22, "objective.revised", {"previous": "Find exit", "current": "Defeat enemy",
            "reason": "enemy blocks exit"}, elapsed=2.2),
    ])

    report = analysis._functional_diagnostics({"ep-1": trace}, component_trace_windows=[],
        objective_reward_pipeline={}, lifecycle_confirmation_gates={})
    timeline = report["timelines_by_episode"]["ep-1"]
    motion = [row for row in timeline if row["event_type"] == "visual.entity_track"
        and row["details"].get("state") in {"tracked", "moved"}]

    assert len(motion) == 3  # appearance, tracked-to-moving transition, aggregate of minor motion
    aggregate = next(row for row in motion if row.get("repeat_count", 1) > 1)
    assert aggregate["repeat_count"] > 1
    assert aggregate["evidence_event_ids"][0] == "event-5"
    assert aggregate["evidence_event_ids"][-1] == "event-18"
    assert len(aggregate["evidence_event_ids"]) == aggregate["repeat_count"]
    spatial = [row for row in timeline if row["event_type"] == "spatial.world_state"]
    assert len(spatial) == 1
    assert spatial[0]["repeat_count"] > 1
    assert len(spatial[0]["evidence_event_ids"]) == spatial[0]["repeat_count"]
    assert "+" in analysis._functional_timeline_report(report) and "trace refs" in analysis._functional_timeline_report(report)
    assert any(row["details"].get("state") == "attacking" for row in timeline)
    assert any(row["event_type"] == "objective.revised" for row in timeline)


def test_functional_effectiveness_classifications_include_reasons_and_dependencies():
    assessment = {"decision_assessments": [{"game_id": "blarglike", "episode_id": "ep-1",
        "observation_id": "o5", "visual_appropriateness": "appropriate"}]}
    report = analysis._functional_diagnostics({"ep-1": functional_trace()},
        component_trace_windows=[], objective_reward_pipeline={"blarglike": {
            "objective_learning_enabled": True, "objective_learning_updates": 1}},
        lifecycle_confirmation_gates={}, investigation=assessment)
    groups = report["per_game"]["blarglike"]["episode_summaries"]["ep-1"]["groups"]

    assert {group["effectiveness"]["classification"] for group in groups.values()} <= {
        "Effective", "Degraded", "Ineffective", "Blocked", "Unproven"}
    assert groups["G1"]["effectiveness"]["classification"] == "Effective"
    assert groups["G2"]["effectiveness"]["classification"] == "Effective"
    assert groups["G3"]["effectiveness"]["classification"] == "Effective"
    assert groups["G4"]["effectiveness"]["classification"] == "Effective"
    assert groups["G5"]["effectiveness"]["classification"] == "Effective"
    assert groups["G6"]["effectiveness"]["classification"] == "Degraded"
    assert all(group["effectiveness"]["justification"] for group in groups.values())

    report_text = analysis._functional_summary_report({"benchmark": {},
        "functional_diagnostics": report})
    assert "G1 — Objective understanding (Effective)" in report_text
    assert "G6 — Learning and adaptation (Degraded)" in report_text
    assert "because" in report_text


def test_functional_effectiveness_marks_objective_progress_blocked_by_missing_prerequisites():
    report = analysis._functional_diagnostics({"ep-1": [
        event(1, "agent.started", {"agent": "gca"}, elapsed=.1)]},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={})
    groups = report["per_game"]["blarglike"]["episode_summaries"]["ep-1"]["groups"]
    status = groups["G5"]["effectiveness"]

    assert status["classification"] == "Blocked"
    assert set(status["upstream_dependencies"]) == {"G1", "G2"}
    assert "objective" in status["justification"].lower()


def test_g4_effectiveness_reports_runtime_interruptions_after_confirmed_actions():
    trace = functional_trace() + [event(16, "runtime.action_starvation", {
        "duration_s": 2.0, "reason": "controller yielded without input"}, elapsed=14.7)]
    report = analysis._functional_diagnostics({"ep-1": trace}, component_trace_windows=[],
        objective_reward_pipeline={}, lifecycle_confirmation_gates={})
    g4 = report["per_game"]["blarglike"]["episode_summaries"]["ep-1"]["groups"]["G4"]["effectiveness"]

    assert g4["classification"] == "Degraded"
    assert "1 physical action" in g4["justification"]
    assert "runtime interruption" in g4["justification"]


def test_g3_effectiveness_does_not_generalize_one_visual_assessment_to_all_decisions():
    trace = functional_trace() + [event(16, "cpu.action_selection", {
        "candidate_id": "c2", "selected_action": {"key": "ArrowLeft"},
        "expected_effect": "avoid hazard"}, elapsed=15.0, observation_id="o7")]
    assessment = {"decision_assessments": [{"game_id": "blarglike", "episode_id": "ep-1",
        "observation_id": "o5", "visual_appropriateness": "appropriate"}]}
    report = analysis._functional_diagnostics({"ep-1": trace}, component_trace_windows=[],
        objective_reward_pipeline={}, lifecycle_confirmation_gates={}, investigation=assessment)
    g3 = report["per_game"]["blarglike"]["episode_summaries"]["ep-1"]["groups"]["G3"]["effectiveness"]

    assert g3["classification"] == "Degraded"
    assert "lack independent assessment" in g3["justification"]


def test_repeated_observation_ids_do_not_cross_associate_visual_assessments():
    first = [row for row in functional_trace() if row["event_type"] in {
        "cpu.action_selection", "agent.decision"}]
    second = [dict(row, event_id="second-" + row["event_id"], episode_id="ep-2")
        for row in first]
    assessments = {"decision_assessments": [
        {"game_id": "blarglike", "episode_id": "ep-1", "observation_id": "o5",
         "visual_appropriateness": "appropriate"},
        {"game_id": "blarglike", "episode_id": "ep-2", "observation_id": "o5",
         "visual_appropriateness": "inappropriate"},
    ]}

    report = analysis._functional_diagnostics({"ep-1": first, "ep-2": second},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation=assessments)

    by_episode = {episode_id: game["groups"]["G3"]["behaviour_transitions"]
        for episode_id, game in report["per_game"]["blarglike"]["episode_summaries"].items()}
    assert by_episode["ep-1"][0]["visual_appropriateness"] == "appropriate"
    assert by_episode["ep-2"][0]["visual_appropriateness"] == "inappropriate"


def test_g3_behavior_transition_detects_effect_and_rationale_change_with_same_action():
    trace = [
        event(1, "cpu.action_selection", {"candidate_id": "c1",
            "selected_action": {"action": "press_key", "key": "ArrowRight"},
            "expected_effect": "approach the door", "selection_rationale": "door is objective"},
            elapsed=1.0, observation_id="o1"),
        event(2, "cpu.action_selection", {"candidate_id": "c1",
            "selected_action": {"action": "press_key", "key": "ArrowRight"},
            "expected_effect": "evade the enemy", "selection_rationale": "enemy is closing"},
            elapsed=2.0, observation_id="o2"),
    ]

    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})

    transitions = report["per_game"]["blarglike"]["episode_summaries"]["ep-1"][
        "groups"]["G3"]["behaviour_transitions"]
    assert len(transitions) == 2
    assert transitions[1]["selected_action"] == transitions[0]["selected_action"]
    assert {"intended_effect", "selection_rationale"} <= set(transitions[1]["changed_fields"])


def test_g2_tracks_player_and_relevant_entity_state_changes():
    trace = [
        event(1, "visual.entity_track", {"track_id": "player-1", "entity_type": "player",
            "semantic_role": "player", "state": "tracked", "centroid_viewport_px": [10, 10]},
            elapsed=1.0),
        event(2, "visual.entity_track", {"track_id": "enemy-1", "entity_type": "enemy",
            "semantic_role": "threat", "state": "appeared", "centroid_viewport_px": [40, 10]},
            elapsed=1.0),
        event(3, "visual.entity_track", {"track_id": "player-1", "entity_type": "player",
            "semantic_role": "player", "state": "moved", "centroid_viewport_px": [20, 10]},
            elapsed=2.0),
        event(4, "visual.entity_track", {"track_id": "enemy-1", "entity_type": "enemy",
            "semantic_role": "threat", "state": "moved", "centroid_viewport_px": [30, 10]},
            elapsed=2.0),
    ]

    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})

    episode = report["per_game"]["blarglike"]["episode_summaries"]["ep-1"]
    transitions = episode["groups"]["G2"]["state_transitions"]
    assert any(row["details"].get("track_id") == "player-1" and
        row["details"].get("state") == "moved" for row in transitions)
    assert any(row["details"].get("track_id") == "enemy-1" and
        row["details"].get("role") == "threat" for row in transitions)
    assert episode["groups"]["G2"]["perception_weaknesses"]


def test_g4_summary_names_execution_failure_and_interruption():
    trace = [
        event(1, "action.execution_feedback", {"execution_id": "x1", "state": "failed",
            "reason": "browser rejected key event"}, elapsed=1.0),
        event(2, "runtime.action_starvation", {"reason": "decision deadline exceeded",
            "owner": "cpu"}, elapsed=2.0),
    ]
    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})

    episode = report["per_game"]["blarglike"]["episode_summaries"]["ep-1"]
    compact = analysis._functional_group_compact("G4", episode["groups"]["G4"])
    assert "failed" in compact
    assert "browser rejected key event" in compact


def test_g2_does_not_compute_relations_from_a_lost_player_position():
    trace = [
        event(1, "visual.entity_track", {"track_id": "player-1", "entity_type": "player",
            "semantic_role": "player", "state": "tracked", "centroid_viewport_px": [10, 10]},
            elapsed=1.0),
        event(2, "visual.entity_track", {"track_id": "player-1", "entity_type": "player",
            "semantic_role": "player", "state": "lost"}, elapsed=2.0),
        event(3, "visual.entity_track", {"track_id": "enemy-1", "entity_type": "enemy",
            "semantic_role": "threat", "state": "tracked", "centroid_viewport_px": [40, 10]},
            elapsed=3.0),
    ]
    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})

    enemy_transition = next(row for row in report["timelines_by_episode"]["ep-1"]
        if (row.get("details") or {}).get("track_id") == "enemy-1")
    assert enemy_transition["details"]["relative_to_player"] is None


def test_g6_exposes_actual_behavior_adaptation_after_learning():
    trace = [
        event(1, "cpu.action_selection", {"candidate_id": "left",
            "selected_action": {"key": "ArrowLeft"}, "expected_effect": "move left"},
            elapsed=1.0, observation_id="o1"),
        event(2, "learning.mechanics_hypothesis", {"state": "reinforced",
            "hypothesis": "right avoids the enemy", "candidate_id": "right"},
            elapsed=2.0, candidate_id="right"),
        event(3, "cpu.action_selection", {"candidate_id": "right",
            "selected_action": {"key": "ArrowRight"}, "expected_effect": "evade enemy"},
            elapsed=3.0, observation_id="o2"),
    ]
    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})

    group = report["per_game"]["blarglike"]["episode_summaries"]["ep-1"]["groups"]["G6"]
    assert group["behavioural_adaptations"]
    assert group["behavioural_adaptations"][0]["behaviour_changed"] is True
    summary = analysis._functional_group_compact("G6", group)
    assert "right avoids the enemy" in summary
    assert "later behaviour change" in summary


def test_g5_measurement_failure_blocks_learning_assessment_without_false_g6_failure():
    trace = [
        event(1, "objective.initialized", {"primary_objective": "Reach the stairs"}, elapsed=1.0),
        event(5, "cpu.action_selection", {"candidate_id": "walk-left", "selected_action": {"key": "left"}}, elapsed=1.5),
        event(2, "reward.indicator_measurement", {"indicator_id": "stairs-distance",
            "valid": False, "reason": "anchor_missing"}, elapsed=2.0),
        event(6, "learning.rejection_penalty_applied", {"candidate_id": "walk-left",
            "learning_applied": True}, elapsed=2.5),
        event(3, "reward.indicator_measurement", {"indicator_id": "stairs-distance",
            "valid": False, "reason": "anchor_missing"}, elapsed=3.0),
        event(7, "cpu.action_selection", {"candidate_id": "walk-right", "selected_action": {"key": "right"}}, elapsed=3.5),
        event(4, "learning.action_trial", {"event": "completed", "outcome": "repeated_stagnation",
            "candidate_id": "walk-right", "trial_id": "trial-4"}, elapsed=4.0),
    ]
    pipeline = {"blarglike": {"objective_pipeline_observed": True,
        "indicator_definitions_registered": 1, "measurements": 2,
        "objective_learning_enabled": True,
        "valid_measurements": 0, "measurement_skips": 2, "evidence_event_ids": [
            "event-2", "event-3"], "stop_stage": "measurement_applicability_or_extraction"}}

    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline=pipeline,
        lifecycle_confirmation_gates={}, investigation={})

    game = report["per_game"]["blarglike"]
    g5 = next(row for row in game["findings"]
        if row["finding_id"].endswith("no_valid_objective_measurements"))
    assert g5["priority"] == "high"
    assert not any(row["finding_id"].endswith("objective_learning_not_adapting")
        for row in game["findings"])
    assert game["groups"]["G6"]["objective_learning_status"] == "blocked_by_g5_evidence"
    assert any(row["behaviour_changed"] for row in game["groups"]["G6"]["behavioural_adaptations"])
    assert g5["finding_id"] in game["groups"]["G5"]["finding_ids"]
    summary = analysis._functional_summary_report({"benchmark": {},
        "functional_diagnostics": report})
    assert g5["finding_id"] in summary
    group_summary = analysis._functional_group_compact("G6", game["groups"]["G6"])
    assert "objective learning 0 applied updates" in group_summary
    assert "action-selection changes after learning events" in group_summary


def test_g6_finding_requires_attributed_objective_reward_without_learning_update():
    report = analysis._functional_diagnostics({"ep-1": [
        event(1, "objective.initialized", {"primary_objective": "Reach the stairs"}, elapsed=1.0),
        event(2, "reward.indicator_measurement", {"indicator_id": "steps", "valid": True,
            "value": 3}, elapsed=2.0),
        event(3, "reward.objective_event", {"reward_event_id": "reward-1",
            "attributed_execution_ids": ["execution-1"]}, elapsed=2.5),
    ]}, component_trace_windows=[], objective_reward_pipeline={"blarglike": {
        "objective_pipeline_observed": True, "objective_learning_enabled": True,
        "indicator_definitions_registered": 1, "measurements": 1,
        "valid_measurements": 1, "objective_rewards": 1,
        "attributed_rewards": 1, "objective_learning_updates": 0,
        "measurement_attempts": 1, "stop_stage": "learning_eligibility_or_application",
        "evidence_event_ids": ["reward-1"]}},
        lifecycle_confirmation_gates={}, investigation={})

    findings = report["per_game"]["blarglike"]["findings"]
    assert any(row["finding_id"].endswith("objective_learning_not_adapting")
        for row in findings)


def test_g5_does_not_claim_zero_valid_measurements_when_no_attempt_was_recorded():
    report = analysis._functional_diagnostics({"ep-1": [
        event(1, "objective.initialized", {"primary_objective": "Reach the stairs"}, elapsed=1.0)]},
        component_trace_windows=[], objective_reward_pipeline={"blarglike": {
            "objective_pipeline_observed": True, "measurements": 0, "valid_measurements": 0,
            "measurement_skips": 0, "evidence_event_ids": []}},
        lifecycle_confirmation_gates={}, investigation={})

    group = report["per_game"]["blarglike"]["groups"]["G5"]
    assert group["finding_ids"] == []
    assert not any(row["group_id"] == "G5" for row in
        report["per_game"]["blarglike"]["findings"])


def test_g3_behavior_links_dispatches_by_execution_and_preserves_behavior_fields():
    trace = [
        event(1, "cpu.action_selection", {"candidate_id": "walk-right", "trial_id": "trial-1",
            "selected_action": {"key": "ArrowRight"}, "expected_effect": "approach stairs",
            "selection_rationale": "stairs are east", "target": {"track_id": "stairs-1"}},
            elapsed=1.0, observation_id="obs-1"),
        event(2, "agent.decision", {"candidate_id": "walk-right", "selected_execution_mode": "cpu",
            "execution_id": "exec-1", "action": {"key": "ArrowRight"}}, elapsed=1.1,
            observation_id="obs-1"),
        event(3, "input.dispatched", {"candidate_id": "walk-right", "candidate_trial_id": "trial-1",
            "execution_id": "exec-1", "action": {"key": "ArrowRight"}, "intended_effect": "approach stairs"},
            elapsed=1.2, observation_id="obs-1"),
        event(4, "action.execution_feedback", {"state": "completed", "candidate_id": "walk-right",
            "candidate_trial_id": "trial-1", "execution_id": "exec-1", "observed_effect": "moved east"},
            elapsed=2.0, observation_id="obs-2"),
    ]

    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})

    behavior = report["per_game"]["blarglike"]["groups"]["G3"]["behaviour_transitions"][0]
    assert behavior["target"] == {"track_id": "stairs-1"}
    assert behavior["selection_rationale"] == "stairs are east"
    assert behavior["expected_effect"] == "approach stairs"
    assert behavior["physical_action_event_ids"] == ["event-3"]
    assert behavior["outcome_event_ids"] == ["event-4"]
    assert behavior["observed_outcome"] == "moved east"


def test_g3_reports_behavior_target_and_final_physical_action_without_inflating_tactical_influence():
    trace = [
        event(1, "cpu.action_selection", {"candidate_id": "cpu-1", "trial_id": "trial-1",
            "selected_action": {"action": "press_key", "key": "ArrowDown"},
            "behavior": "move", "target_id": "floor_1",
            "expected_effect": "reach floor_1", "selection_rationale": "target is below"},
            elapsed=10.0, observation_id="obs-1"),
        event(2, "tactical.recommendation_selection", {"selected": True,
            "changed_cpu_decision": False, "candidate_id": "cpu-1",
            "behavior": "collect", "target_id": "floor_1",
            "expected_effect": "collect nutrient"}, elapsed=10.1, observation_id="obs-1"),
        event(3, "agent.decision", {"selected_execution_mode": "cpu",
            "action": {"action": "press_key", "key": "ArrowDown"},
            "candidate_id": "cpu-1"}, elapsed=10.2, observation_id="obs-1"),
    ]

    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})
    behavior = report["per_game"]["blarglike"]["groups"]["G3"]["behaviour_transitions"][0]
    compact = analysis._functional_group_compact("G3", {
        "behavior_summary": [behavior], "behaviour_transitions": [behavior]})

    assert behavior["behavior"] == "move"
    assert behavior["target_id"] == "floor_1"
    assert behavior["final_action"]["key"] == "ArrowDown"
    assert behavior["tactical_recommendation"]["behavior"] == "collect"
    assert behavior["tactical_changed_decision"] is False
    assert "move" in compact and "ArrowDown" in compact and "floor_1" in compact


def test_g3_does_not_render_trial_termination_as_observed_gameplay_effect():
    trace = [
        event(1, "cpu.action_selection", {"candidate_id": "c1", "trial_id": "t1",
            "selected_action": {"action": "press_key", "key": "ArrowUp"},
            "behavior": "move", "expected_effect": "reach stairs"}, elapsed=1.0,
            observation_id="o1"),
        event(2, "agent.decision", {"selected_execution_mode": "cpu", "candidate_id": "c1",
            "action": {"tool": "press_key", "params": {"key": "ArrowUp", "hold_ms": 50}}},
            elapsed=1.1, observation_id="o1"),
        event(3, "learning.action_trial", {"event": "completed", "trial_id": "t1",
            "candidate_id": "c1", "outcome": "maximum_duration",
            "observed_effect": "maximum_duration", "termination_reason": "maximum_duration",
            "completion_reason": "maximum_duration"}, elapsed=2.0,
            observation_id="o1", trial_id="t1", candidate_id="c1"),
    ]

    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})
    behavior = report["per_game"]["blarglike"]["groups"]["G3"]["behaviour_transitions"][0]
    compact = analysis._functional_group_compact("G3", {"behavior_summary": [behavior]})

    assert behavior["trial_outcome"] == "maximum_duration"
    assert behavior["observed_outcome"] is None
    assert "maximum_duration" not in compact
    assert "press_key ArrowUp" in compact


def test_g6_objective_learning_is_not_effective_from_unrelated_behavior_changes():
    groups = {
        "G5": {"effectiveness": {"classification": "Unproven"}},
        "G6": {"objective_learning_enabled": True, "objective_learning_updates": 0,
            "learning_updates": 1, "behavioural_adaptations": [{"behaviour_changed": True,
                "causal_status": "temporally_associated_not_proven"}],
            "objective_learning_status": "no_attributed_reward_to_learn_from"},
    }
    effectiveness = analysis._functional_effectiveness("G6", groups["G6"], groups)

    assert effectiveness["classification"] != "Effective"
    assert "objective" in effectiveness["justification"].lower()


def test_timeline_aggregates_repeated_action_trial_ids_without_dropping_evidence_refs():
    trace = [event(index, "learning.action_trial", {"event": "completed",
        "trial_id": f"trial-{index}", "candidate_id": "same-action", "outcome": "ineffective"},
        elapsed=index / 10) for index in range(1, 9)]
    report = analysis._functional_diagnostics({"ep-1": trace},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={}, investigation={})

    trials = [row for row in report["timelines_by_episode"]["ep-1"]
        if row["event_type"] == "learning.action_trial"]
    assert len(trials) == 1
    assert trials[0]["repeat_count"] == 8
    assert len(trials[0]["evidence_event_ids"]) == 8


def test_objective_discovery_request_and_terminal_response_are_counted_once():
    trace = [
        event(1, "model.request", {"request_id": "discover-1",
            "request_type": "indicator_discovery"}, elapsed=1.0),
        event(2, "model.response", {"request_id": "discover-1",
            "request_type": "indicator_discovery", "state": "cancelled"}, elapsed=2.0),
        event(3, "model.response", {"request_id": "discover-2",
            "request_type": "indicator_discovery", "state": "completed"}, elapsed=3.0),
    ]

    report = analysis._objective_reward_pipeline({"ep-1": trace}, {
        "objective_reward_mode": "coach", "capabilities": {"semantic_learning": True}})

    assert report["blarglike"]["discovery_attempts"] == 2
    assert report["blarglike"]["discovery_terminal_states"] == {"cancelled": 1, "completed": 1}


def test_improvement_report_uses_proposed_current_version_classification_and_is_concise():
    text = analysis._improvements_report({"issues": [{
        "issue_id": "G5-1", "title": "No valid measurement", "category": "INVESTIGATION",
        "severity": "high", "updated_classification": {"category": "DEFECT",
            "justification": "Enabled measurement path fails."},
        "functions": ["F8", "F9"], "functional_groups": ["G5", "G6"],
        "root_cause_key": "indicator-read", "evidence": "trace.jsonl event e1",
        "source": "harnesses/rewards.py:ObjectiveRewardEngine.observe()",
        "correction": "Measure the registered indicator.", "test": "Replay fixture t1.",
        "acceptance": "At least one valid measurement from an eligible screenshot.",
        "blocks_progression": True, "investigation_history": [{"details": "x" * 1000}],
    }]})

    assert "## Current-version corrections" in text
    assert "DEFECT" in text
    assert "harnesses/rewards.py:ObjectiveRewardEngine.observe()" in text
    assert "persistent register update still requires approval" in text
    assert "investigation_history" not in text
    assert len(text) < 2200


def test_abti_summary_prioritizes_functional_report_over_repetitive_check_dump():
    data = {"benchmark": {"aggregate_score": 0.0,
        "scoring_coverage": {"scored": 1, "total": 1}, "config": {"run_id": "x"}},
        "checks": [{"check_id": "R-06", "status": "WARNING", "description": "verbose" * 50,
            "explanation": "detail" * 100}],
        "functional_diagnostics": {"per_game": {}, "prioritized_findings": []}}

    summary = analysis._summary_report(data) + analysis._functional_summary_report(data)

    assert "Warnings, failures and evidence gaps" not in summary
    assert len(summary) < 3000


def test_reusable_behavior_pipeline_correlates_candidate_selection_dispatch_and_progress():
    rows = [
        event(1, "behavior.lifecycle", {"state": "candidate_available",
            "candidate_id": "action:semantic:behavior:follow_target:coin:goal:coin-1",
            "behavior_type": "follow_target", "source": "cpu_opportunity"}, observation_id="o1",
            candidate_id="action:semantic:behavior:follow_target:coin:goal:coin-1"),
        event(2, "behavior.lifecycle", {"state": "selected",
            "candidate_id": "action:semantic:behavior:follow_target:coin:goal:coin-1",
            "behavior_type": "follow_target", "trial_id": "t1"}, observation_id="o1",
            candidate_id="action:semantic:behavior:follow_target:coin:goal:coin-1", trial_id="t1"),
        event(3, "action.execution_feedback", {"candidate_id":
            "action:semantic:behavior:follow_target:coin:goal:coin-1", "execution_id": "x1",
            "state": "completed"}, observation_id="o1", candidate_id=
            "action:semantic:behavior:follow_target:coin:goal:coin-1", execution_id="x1"),
        event(4, "input.dispatched", {"execution_id": "x1", "event": "keydown"},
            observation_id="o1", execution_id="x1", trial_id="t1"),
        event(5, "behavior.lifecycle", {"state": "progress", "candidate_id":
            "action:semantic:behavior:follow_target:coin:goal:coin-1", "reward": .5},
            observation_id="o2", candidate_id="action:semantic:behavior:follow_target:coin:goal:coin-1"),
    ]
    result = analysis._functional_diagnostics({"blarglike": rows},
        component_trace_windows=[], objective_reward_pipeline={},
        lifecycle_confirmation_gates={})
    group = result["per_game"]["blarglike"]["groups"]["G3"]["reusable_behavior_pipeline"]
    assert group["candidate_count"] == 1
    assert group["selected_count"] == 1
    assert group["dispatched_candidate_count"] == 1
    assert group["progress_or_completion_count"] == 1
    assert group["source_counts"] == {"cpu_opportunity": 1}
