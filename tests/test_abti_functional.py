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
    behavior = game["groups"]["G3"]["behaviour_transitions"][-1]
    assert behavior["intended_effect"] == "move toward stairs"
    assert behavior["strongest_alternative"]["candidate_id"] == "c2"
    assert behavior["visual_appropriateness"] == "appropriate"
    assert game["groups"]["G4"]["confirmed_physical_actions"] == 1
    assert game["groups"]["G5"]["valid_measurements"] == 1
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


def test_abti_benchmark_debug_flag_is_available():
    from tools.abti.cli import _parser
    from gca.benchmark import parser as benchmark_parser

    parsed = _parser().parse_args(["benchmark", "--debug", "--duration", "30"])
    runtime = benchmark_parser().parse_args(["--suite", "gga-practice", "--abti-debug", "--dry-run"])

    assert parsed.debug is True
    assert runtime.abti_debug is True
