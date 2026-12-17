from __future__ import annotations

from tools.abti.effectiveness import analyze_component_effectiveness


def _event(sequence, kind, payload, *, t=0.0, obs=None, request=None, **correlations):
    refs = dict(correlations)
    if obs:
        refs["observation_id"] = obs
    if request:
        refs["request_id"] = request
    return {
        "event_id": f"e{sequence}", "sequence": sequence, "event_type": kind,
        "elapsed_gameplay_s": t, "timestamp_monotonic": 100.0 + t,
        "game_id": "test_game", "episode_id": "episode-1",
        "correlations": refs, "payload": payload,
    }


def test_effectiveness_correlates_decisions_recommendations_and_outcomes():
    events = [
        _event(1, "evaluator.score", {"reading": {"value": 0}, "best": 0}, t=0),
        _event(2, "observation.available", {"observation_id": "o1", "frame_id": 1,
               "screenshot": "screenshots/1.jpg"}, t=1, obs="o1"),
        _event(3, "cpu.dynamic_candidate_evaluation", {"candidates": [
               {"candidate_id": "cpu-a", "action": {"key": "right"},
                "score": 0.7, "expected_effect": "reach target"}]}, t=1, obs="o1"),
        _event(4, "learning.action_trial", {"event": "started", "trial_id": "trial-cpu",
               "candidate_id": "cpu-a", "expected_effect": "reach target"}, t=1,
               obs="o1", trial_id="trial-cpu", candidate_id="cpu-a"),
        _event(5, "agent.decision", {"selected_execution_mode": "cpu", "candidate_id": "cpu-a",
               "hybrid": {"selected_trial_id": "trial-cpu"}}, t=1, obs="o1"),
        _event(6, "action.execution_feedback", {"execution_id": "exec-cpu", "trial_id": "trial-cpu",
               "candidate_id": "cpu-a", "owner": "cpu", "actual_input": True,
               "state": "completed"}, t=1.2, trial_id="trial-cpu", candidate_id="cpu-a",
               execution_id="exec-cpu"),
        _event(7, "learning.action_trial", {"event": "completed", "trial_id": "trial-cpu",
               "candidate_id": "cpu-a", "observed_effect": "objective_progress",
               "termination_reason": "expected_effect_achieved"}, t=4,
               trial_id="trial-cpu", candidate_id="cpu-a"),
        _event(8, "reward.objective_event", {"classification": "beneficial", "reward": 0.4,
               "candidate_id": "cpu-a", "attributed_trial_ids": ["trial-cpu"],
               "attributed_execution_ids": ["exec-cpu"]}, t=4,
               trial_id="trial-cpu", candidate_id="cpu-a", execution_id="exec-cpu"),
        _event(9, "evaluator.score", {"reading": {"value": 5}, "best": 5}, t=5),
        _event(10, "tactical.request", {"state": "submitted", "request_id": "tac-1"},
               t=6, obs="o2", request="tac-1"),
        _event(11, "tactical.response", {"state": "completed", "request_id": "tac-1",
               "latency_s": 0.4, "validation": "valid", "usage": {"total_tokens": 20}},
               t=6.4, obs="o2", request="tac-1"),
        _event(12, "tactical.recommendation", {"request_id": "tac-1", "candidate_id": "tac-a"},
               t=6.4, obs="o2", request="tac-1", candidate_id="tac-a"),
        _event(13, "tactical.recommendation_selection", {"request_id": "tac-1",
               "candidate_id": "tac-a", "selected": True, "changed_cpu_decision": True,
               "final_owner": "tactical"}, t=6.5, obs="o2", request="tac-1", candidate_id="tac-a"),
        _event(14, "tactical.recommendation_dispatch", {"request_id": "tac-1",
               "candidate_id": "tac-a", "trial_id": "trial-tac", "execution_id": "exec-tac",
               "changed_cpu_decision": True}, t=6.6, obs="o2", request="tac-1",
               trial_id="trial-tac", candidate_id="tac-a", execution_id="exec-tac"),
        _event(15, "learning.action_trial", {"event": "completed", "trial_id": "trial-tac",
               "candidate_id": "tac-a", "observed_effect": "no_progress"}, t=10,
               trial_id="trial-tac", candidate_id="tac-a"),
        _event(16, "model.request", {"request_id": "strat-1", "request_type": "minimal_coaching",
               "submitted_at_monotonic_s": 106.0}, t=6, obs="o2", request="strat-1"),
        _event(17, "model.response", {"request_id": "strat-1", "request_type": "minimal_coaching",
               "state": "completed", "latency_s": 0.8, "structured_response": {"goal": "reach target"}},
               t=6.8, obs="o2", request="strat-1"),
        _event(18, "strategy.guidance_influence", {"request_id": "strat-1", "accepted": True,
               "applicable": True, "candidate_scores_modified": True,
               "action_selection_changed": True, "selected_action_id": "strat-a",
               "counterfactual_action_id": "cpu-a"}, t=7, obs="o2", request="strat-1"),
        _event(19, "capability.validation_failed", {"request_id": "bad-1", "reason": "bad field"},
               t=20, obs="o3", request="bad-1"),
        _event(20, "model.response", {"request_id": "bad-1", "request_type": "minimal_coaching",
               "state": "completed", "latency_s": 0.3}, t=20.3, obs="o3", request="bad-1"),
    ]

    report = analyze_component_effectiveness({"episode-1": events})
    game = report["per_game"]["test_game"]
    assert game["score_progression"][-1]["delta"] == 5
    assert len(game["timeline_30s"]) == 1
    assert game["timeline_30s"][0]["evaluator_score_delta"] == 5
    assert game["decisions"][0]["classification"] == "effective"
    assert game["decisions"][0]["evidence"][0]["event_id"] == "e8"

    cpu = game["components"]["cpu"]
    assert cpu["invocation_count"] == 1
    assert cpu["actions_executed"] == 1
    assert cpu["quality"]["effective"] == 1
    assert cpu["quality"]["percentages"]["effective"] == 100
    tactical = game["components"]["tactical_llm"]
    assert tactical["invocation_count"] == 1
    assert tactical["valid_outputs"] == 1
    assert tactical["decisions_changed"] == 1
    assert tactical["quality"]["ineffective"] == 1
    strategic = game["components"]["strategic_llm"]
    assert strategic["invocation_count"] == 2
    assert strategic["invalid_outputs"] == 1
    assert strategic["decisions_changed"] == 1
    assert strategic["quality"]["erroneous"] == 1


def test_score_change_alone_does_not_claim_a_decision_was_effective():
    trace = [
        _event(1, "agent.decision", {"selected_execution_mode": "cpu", "candidate_id": "c1"},
               t=1, obs="o1"),
        _event(2, "evaluator.score", {"reading": {"value": 0}}, t=1),
        _event(3, "evaluator.score", {"reading": {"value": 10}}, t=2),
    ]
    result = analyze_component_effectiveness({"episode-1": trace})
    decision = result["per_game"]["test_game"]["decisions"][0]
    assert decision["classification"] == "inconclusive"
    assert decision["reason"] == "no attributable action-effect or objective-progress evidence"


def test_gamescaling_request_is_linked_to_arbitration_and_confirmed_execution():
    events = [
        _event(1, "model.request.created", {"request_id": "gs-1", "request_type": "gamescaling",
            "observation_id": "o1", "state": "submitted"}, t=1, obs="o1", request="gs-1"),
        _event(2, "model.response", {"request_id": "gs-1", "request_type": "gamescaling",
            "observation_id": "o1", "state": "completed", "latency_s": .4},
            t=1.4, obs="o1", request="gs-1"),
        _event(3, "gamescaling.arbitration", {"request_id": "gs-1", "proposal_id": "p1",
            "selected": True, "reason": "selected_direct_fresh_proposal"},
            t=1.5, obs="o1", request="gs-1", proposal_id="p1"),
        _event(4, "action.execution_feedback", {"request_id": "gs-1", "proposal_id": "p1",
            "execution_id": "x1", "candidate_id": "c1", "controller_id": "gamescaling",
            "state": "completed", "actual_input": True},
            t=1.8, obs="o1", request="gs-1", proposal_id="p1", execution_id="x1"),
    ]
    report = analyze_component_effectiveness({"episode-1": events})
    invocation = report["per_game"]["test_game"]["components"]["strategic_llm"]["decision_records"][0]
    assert invocation["request_id"] == "gs-1"
    assert invocation["response_state"] == "completed"
    assert invocation["accepted"] is True
    assert invocation["confirmed_execution_ids"] == ["x1"]


def test_timeline_keeps_exact_30_second_boundaries_and_event_references():
    trace = [
        _event(1, "agent.decision", {"selected_execution_mode": "cpu", "candidate_id": "a"},
               t=29.9, obs="o1"),
        _event(2, "agent.decision", {"selected_execution_mode": "cpu", "candidate_id": "b"},
               t=30.0, obs="o2"),
        _event(3, "agent.decision", {"selected_execution_mode": "cpu", "candidate_id": "c"},
               t=60.0, obs="o3"),
    ]
    result = analyze_component_effectiveness({"episode-1": trace})
    timeline = result["per_game"]["test_game"]["timeline_30s"]
    assert [row["interval_start_s"] for row in timeline] == [0.0, 30.0]
    assert [row["decision_count"] for row in timeline] == [1, 2]
    assert timeline[1]["evidence"][0]["event_id"] == "e2"


def test_component_analysis_uses_counterfactual_cpu_records_and_preserves_score_provenance():
    trace = [
        _event(1, "evaluator.score", {"score": .4, "current_score": 8,
            "best": 11, "reading": {"value": 11, "current_value": 8, "best_value": 11}}, t=0),
        _event(2, "agent.decision", {"selected_execution_mode": "cpu",
            "hybrid": {"selected_candidate_id": "cpu-a"}}, t=1, obs="o1"),
        _event(3, "cpu.action_selection", {"candidate_id": "cpu-a", "trial_id": "trial-a",
            "selected_action": {"action": "press_key", "key": "ArrowRight"},
            "expected_effect": "move toward exit", "counterfactual_candidate_id": "cpu-b",
            "candidate_scores": [{"candidate_id": "cpu-a", "score": .8}]}, t=1, obs="o1",
            candidate_id="cpu-a", trial_id="trial-a"),
        _event(4, "learning.action_trial", {"event": "completed", "trial_id": "trial-a",
            "candidate_id": "cpu-a", "observed_effect": "no_progress"}, t=2,
            candidate_id="cpu-a", trial_id="trial-a"),
    ]
    report = analyze_component_effectiveness({"episode-1": trace})
    game = report["per_game"]["test_game"]
    cpu = game["components"]["cpu"]
    assert game["score_progression"][0]["score"] == 8
    assert game["score_progression"][0]["best_score"] == 11
    assert cpu["invocation_count"] == 1
    assert cpu["recommendations_accepted"] == 1
    assert cpu["decision_records"][0]["candidate_scores"] == [{"candidate_id": "cpu-a", "score": .8}]
    assert cpu["quality"]["ineffective"] == 1


def test_codex_evidence_windows_include_exact_correlated_response_and_source_refs():
    from tools.abti.analysis import _component_trace_windows

    trace = [
        _event(1, "model.request", {"request_id": "r1", "request_type": "coaching"},
            t=1, obs="o1", request="r1"),
        _event(2, "model.response", {"request_id": "r1", "state": "failed", "raw_text": "invalid"},
            t=2, obs="o1", request="r1"),
        _event(3, "agent.decision", {"selected_execution_mode": "cpu"}, t=3, obs="o1"),
    ]
    report = analyze_component_effectiveness({"episode-1": trace})
    windows = _component_trace_windows({"episode-1": trace}, report)
    assert windows
    assert windows[0]["game_id"] == "test_game"
    assert windows[0]["observation_id"] == "o1"
    assert {row["event_type"] for row in windows[0]["events"]} >= {"model.request", "model.response"}


def test_invalid_llm_guidance_does_not_make_the_cpu_fallback_decision_erroneous():
    trace = [
        _event(1, "agent.decision", {"selected_execution_mode": "cpu", "candidate_id": "cpu-a"},
            t=1, obs="o1"),
        _event(2, "model.request", {"request_id": "r1", "request_type": "coaching"},
            t=1, obs="o1", request="r1"),
        _event(3, "capability.validation_failed", {"request_id": "r1", "reason": "unknown candidate"},
            t=1.1, obs="o1", request="r1"),
        _event(4, "model.response", {"request_id": "r1", "request_type": "coaching",
            "state": "completed"}, t=1.1, obs="o1", request="r1"),
    ]
    result = analyze_component_effectiveness({"episode-1": trace})
    game = result["per_game"]["test_game"]
    assert game["decisions"][0]["classification"] == "inconclusive"
    assert game["components"]["strategic_llm"]["quality"]["erroneous"] == 1


def test_pending_strategic_request_is_reported_without_crashing_or_inventing_failure():
    trace = [_event(1, "model.request", {"request_id": "pending", "request_type": "coaching"},
        t=1, obs="o1", request="pending")]
    result = analyze_component_effectiveness({"episode-1": trace})
    strategic = result["per_game"]["test_game"]["components"]["strategic_llm"]
    assert strategic["invocation_count"] == 1
    assert strategic["quality"]["inconclusive"] == 1


def test_observed_action_effect_is_correlated_to_the_actual_decision_trial():
    trace = [
        _event(1, "agent.decision", {"selected_execution_mode": "cpu",
            "hybrid": {"selected_trial_id": "t1", "selected_candidate_id": "c1",
                "action_effects": [{"trial_id": "t1", "candidate_id": "c1",
                    "classification": "positive", "effect_id": "fx1"}]}},
            t=1, obs="o1"),
        _event(2, "cpu.action_selection", {"candidate_id": "c1", "trial_id": "t1",
            "selected_action": {"action": "press_key", "key": "ArrowRight"}},
            t=1, obs="o1", candidate_id="c1", trial_id="t1"),
    ]
    report = analyze_component_effectiveness({"episode-1": trace})
    game = report["per_game"]["test_game"]
    assert game["decisions"][0]["classification"] == "effective"
    assert game["decisions"][0]["evidence"][0]["event_id"] == "fx1"


def test_sustained_stagnation_is_an_ineffective_action_outcome():
    trace = [
        _event(1, "cpu.action_selection", {"candidate_id": "move-right", "trial_id": "trial-1",
            "selected_action": {"action": "press_key", "key": "ArrowRight"},
            "expected_effect": "move toward target"}, t=2, obs="o1",
            candidate_id="move-right", trial_id="trial-1"),
        _event(2, "learning.action_trial", {"event": "ended", "candidate_id": "move-right",
            "trial_id": "trial-1", "observed_effect": "stagnation",
            "termination_reason": "sustained_stagnation"}, t=5,
            candidate_id="move-right", trial_id="trial-1"),
    ]

    report = analyze_component_effectiveness({"episode-1": trace})

    record = report["per_game"]["test_game"]["components"]["cpu"]["decision_records"][0]
    assert record["classification"] == "ineffective"
    assert record["confidence"] >= .8
    assert record["evidence"][0]["event_id"] == "e2"


def test_rejected_tactical_recommendation_is_assessed_without_execution():
    trace = [
        _event(1, "tactical.request", {"state": "submitted", "request_id": "req-1"},
            t=1, obs="o1", request="req-1"),
        _event(2, "tactical.response", {"state": "completed", "request_id": "req-1",
            "validation": "valid", "latency_s": .2}, t=1.2, obs="o1", request="req-1"),
        _event(3, "tactical.recommendation", {"request_id": "req-1", "candidate_id": "missing-candidate"},
            t=1.2, obs="o1", request="req-1", candidate_id="missing-candidate"),
        _event(4, "tactical.recommendation_selection", {"request_id": "req-1",
            "candidate_id": "missing-candidate", "selected": False,
            "rejection_reason": "candidate_not_found"}, t=1.3, obs="o1", request="req-1",
            candidate_id="missing-candidate"),
    ]

    report = analyze_component_effectiveness({"episode-1": trace})

    tactical = report["per_game"]["test_game"]["components"]["tactical_llm"]
    assert len(tactical["decision_records"]) == 1
    record = tactical["decision_records"][0]
    assert record["classification"] == "erroneous"
    assert record["reason"] == "recommendation rejected: candidate_not_found"
    assert [ref["event_id"] for ref in record["evidence"]] == ["e4", "e3"]
    assert tactical["actions_executed"] == 0
    assert tactical["recommendations_independently_assessed"] == 1
    assert tactical["high_confidence_recommendation_assessments"] == 1


def test_component_report_lists_rejected_recommendation_assessments():
    from tools.abti.analysis import _component_effectiveness_report

    result = analyze_component_effectiveness({"episode-1": [
        _event(1, "tactical.request", {"state": "submitted", "request_id": "req-1"},
            t=1, obs="o1", request="req-1"),
        _event(2, "tactical.response", {"state": "completed", "validation": "valid",
            "latency_s": .2}, t=1.2, obs="o1", request="req-1"),
        _event(3, "tactical.recommendation", {"request_id": "req-1",
            "candidate_id": "missing-candidate"}, t=1.2, obs="o1",
            request="req-1", candidate_id="missing-candidate"),
        _event(4, "tactical.recommendation_selection", {"request_id": "req-1",
            "candidate_id": "missing-candidate", "selected": False,
            "rejection_reason": "candidate_not_found"}, t=1.3, obs="o1",
            request="req-1", candidate_id="missing-candidate"),
    ]})

    report = _component_effectiveness_report(result)

    assert "Rejected LLM recommendations assessed independently" in report
    assert "candidate_not_found" in report
    assert "Independently assessed rejects" in report


def test_component_report_explains_assessment_coverage_gaps():
    from tools.abti.analysis import _component_effectiveness_report

    result = analyze_component_effectiveness({"episode-1": [
        _event(1, "cpu.action_selection", {"candidate_id": "c1", "trial_id": "t1"},
            t=1, obs="o1", candidate_id="c1", trial_id="t1"),
    ]})
    report = _component_effectiveness_report(result)

    assert "Assessment coverage and inconclusive reasons" in report
    assert "no attributable action-effect or objective-progress evidence" in report
    assert "0/1" in report


def test_visual_assessment_report_separates_llm_samples_from_deterministic_counts():
    from tools.abti.analysis import _visual_decision_assessment_report

    report = _visual_decision_assessment_report({"issues": [{
        "issue_id": "EFFECT-1",
        "decision_assessments": [{"game_id": "asteroid_capitalist",
            "event_id": "decision-1", "observation_id": "obs-1",
            "component": "cpu", "classification": "ineffective", "confidence": .82,
            "causal_status": "associated", "reason": "No target movement followed input.",
            "evidence_references": ["trace.jsonl:decision-1"],
            "screenshot_paths": ["screenshots/000000100.jpg"]}],
    }]})

    assert "LLM visual decision assessments (sampled)" in report
    assert "not included in deterministic component totals" in report
    assert "decision-1" in report and "screenshots/000000100.jpg" in report


def test_objective_reward_pipeline_reports_first_zero_reward_stop_stage():
    from tools.abti.analysis import _objective_reward_pipeline

    trace = [
        _event(1, "capability.indicator_discovery", {"proposed_count": 2,
            "accepted_count": 2, "outcome": "accepted"}),
        _event(2, "reward.indicators_discovered", {"indicator_ids": ["score", "lives"]}),
        _event(3, "reward.measurement_skipped", {"indicator_id": "score",
            "reason": "required_visual_anchor_missing"}),
        _event(4, "reward.measurement_skipped", {"indicator_id": "lives",
            "reason": "required_visual_anchor_missing"}),
    ]

    report = _objective_reward_pipeline({"ep-1": trace})["test_game"]

    assert report["indicator_definitions_registered"] == 2
    assert report["measurement_skips"] == 2
    assert report["stop_stage"] == "measurement_applicability_or_extraction"
    assert report["stop_reasons"] == {"required_visual_anchor_missing": 2}


def test_objective_reward_pipeline_distinguishes_unchanged_values_from_failed_confirmation():
    from tools.abti.analysis import _objective_reward_pipeline

    trace = [
        _event(0, "reward.indicators_discovered", {"indicator_ids": ["nutrients", "floor_score"]}),
        _event(1, "reward.indicator_measurement", {"indicator_id": "nutrients",
            "value": 1.0, "valid": True}),
        _event(2, "reward.indicator_measurement", {"indicator_id": "nutrients",
            "value": 1.0, "valid": True}),
        _event(3, "reward.indicator_measurement", {"indicator_id": "floor_score",
            "value": 2.0, "valid": True}),
        _event(4, "reward.indicator_measurement", {"indicator_id": "floor_score",
            "value": 2.0, "valid": True}),
    ]

    report = _objective_reward_pipeline({"ep-1": trace})["test_game"]

    assert report["unchanged_measurements"] == 2
    assert report["measurement_change_observed"] == 0
    assert report["stop_stage"] == "no_objective_change_observed"


def test_objective_reward_pipeline_does_not_infer_failure_without_pipeline_evidence():
    from tools.abti.analysis import _objective_reward_pipeline

    report = _objective_reward_pipeline({"ep-1": [
        _event(1, "agent.decision", {"selected_execution_mode": "cpu"}),
    ]})["test_game"]

    assert report["objective_pipeline_observed"] is False
    assert report["stop_stage"] == "not_exercised_or_not_instrumented"
    assert report["stop_reasons"] == {}


def test_load_episode_uses_recorded_game_id_for_synthetic_trace_metrics(tmp_path):
    import json
    from tools.abti.analysis import _load_episode

    episode = tmp_path / "run_01_asteroid_capitalist"
    episode.mkdir()
    event = _event(1, "agent.decision", {"observation_id": "obs-1"})
    event["game_id"] = "asteroid_capitalist"
    (episode / "trace.jsonl").write_text(json.dumps(event) + "\n", encoding="utf-8")
    (episode / "trace_metrics.json").write_text('{"events_written":1}', encoding="utf-8")

    events, malformed = _load_episode(episode)

    assert malformed == []
    assert events[-1]["event_type"] == "runtime.trace_metrics"
    assert events[-1]["game_id"] == "asteroid_capitalist"


def test_load_legacy_episode_resolves_official_game_id_with_underscores(tmp_path):
    import json
    from tools.abti.analysis import _load_episode

    episode = tmp_path / "run_01_asteroid_capitalist"
    episode.mkdir()
    (episode / "trace.jsonl").write_text("", encoding="utf-8")
    (episode / "observations.jsonl").write_text('{"elapsed_s":1}\n', encoding="utf-8")
    for name in ("decisions", "actions", "inputs", "states", "macros",
                 "model_requests", "model_responses"):
        (episode / f"{name}.jsonl").write_text("", encoding="utf-8")
    (episode / "trace_metrics.json").write_text('{"events_written":1}', encoding="utf-8")

    events, malformed = _load_episode(episode)

    assert malformed == []
    assert {event["game_id"] for event in events} == {"asteroid_capitalist"}


def test_lifecycle_report_marks_historical_missing_gate_diagnostics_unresolved():
    from tools.abti.analysis import _lifecycle_confirmation_gates

    trace = [
        _event(1, "lifecycle.evidence", {"observation_id": "obs-32",
            "state": "uncertain", "source_frame_id": 32,
            "source_timestamp_uncertain": True,
            "evidence": ["no positive gameplay or lifecycle evidence"]}),
        _event(2, "agent.decision", {"hybrid": {"lifecycle": {"state": "uncertain"}}}),
    ]

    report = _lifecycle_confirmation_gates({"ep-1": trace})["test_game"]

    assert report["diagnostic_status"] == "missing_runtime_gate_diagnostics"
    assert report["decision_states"]["uncertain"] == 1
    assert report["gate_samples"][0]["evidence"] == [
        "no positive gameplay or lifecycle evidence"]


def test_component_trace_windows_resolve_nearest_retained_pre_and_post_frames(tmp_path):
    from tools.abti.analysis import _component_trace_windows

    episode_dir = tmp_path / "episodes" / "ep-1" / "screenshots"
    episode_dir.mkdir(parents=True)
    (episode_dir / "000000096.jpg").write_bytes(b"pre")
    (episode_dir / "frame-000000108.jpg").write_bytes(b"post")
    event = {"event_id": "decision-1", "event_type": "agent.decision", "sequence": 1,
        "elapsed_gameplay_s": 2.0, "payload": {"source_frame_id": 100}}
    effectiveness = {"episodes": [{"episode_id": "ep-1", "game_id": "game"}],
        "per_game": {"game": {"episodes": ["ep-1"], "components": {"cpu": {
            "decision_records": [{"classification": "ineffective", "reason": "stagnation",
                "observation_id": "obs-1", "screenshot_ref": None,
                "decision_event": {"event_id": "decision-1", "sequence": 1}}]}}}}}

    windows = _component_trace_windows({"ep-1": [event]}, effectiveness, root=tmp_path)

    assert windows[0]["screenshot_context"] == [
        {"path": "episodes/ep-1/screenshots/000000096.jpg", "frame_id": 96, "offset_frames": -4},
        {"path": "episodes/ep-1/screenshots/frame-000000108.jpg", "frame_id": 108, "offset_frames": 8},
    ]


def test_component_trace_windows_pair_actual_action_pre_and_post_observations(tmp_path):
    from tools.abti.analysis import _component_trace_windows

    episode_dir = tmp_path / "episodes" / "ep-1" / "screenshots"
    episode_dir.mkdir(parents=True)
    (episode_dir / "frame-000000100.jpg").write_bytes(b"pre")
    (episode_dir / "frame-000000112.jpg").write_bytes(b"post")
    trace = [
        _event(1, "observation.available", {"observation_id": "obs-before",
            "frame_id": 100, "screenshot": "screenshots/frame-000000100.jpg"},
            obs="obs-before"),
        _event(2, "agent.decision", {"observation_id": "obs-before",
            "source_frame_id": 100}, obs="obs-before"),
        _event(3, "action.execution_feedback", {"execution_id": "exec-1",
            "candidate_trial_id": "trial-1", "pre_action_observation_id": "obs-before",
            "owner": "cpu", "actual_input": True, "state": "completed"},
            obs="obs-before", trial_id="trial-1", execution_id="exec-1"),
        _event(4, "observation.available", {"observation_id": "obs-after",
            "frame_id": 112, "screenshot": "screenshots/frame-000000112.jpg"},
            t=1, obs="obs-after"),
        _event(5, "learning.action_trial", {"event": "completed", "trial_id": "trial-1",
            "observed_effect": "objective_progress"}, t=1,
            obs="obs-after", trial_id="trial-1"),
    ]
    effectiveness = {"episodes": [{"episode_id": "ep-1", "game_id": "game"}],
        "per_game": {"game": {"episodes": ["ep-1"], "components": {"cpu": {
            "decision_records": [{"classification": "ineffective", "reason": "test",
                "observation_id": "obs-before", "trial_id": "trial-1",
                "decision_event": {"event_id": "e2", "sequence": 2}}]}}}}}

    windows = _component_trace_windows({"ep-1": trace}, effectiveness, root=tmp_path)

    assert windows[0]["action_screenshot_pair"] == {
        "pre_action": {"observation_id": "obs-before", "frame_id": 100,
            "path": "episodes/ep-1/screenshots/frame-000000100.jpg"},
        "post_action": {"observation_id": "obs-after", "frame_id": 112,
            "path": "episodes/ep-1/screenshots/frame-000000112.jpg"},
        "execution_ids": ["exec-1"],
        "missing": [],
    }


def test_component_trace_windows_resolve_runtime_retained_visual_action_pair(tmp_path):
    from tools.abti.analysis import _component_trace_windows

    episode_dir = tmp_path / "episodes" / "ep-1" / "evidence"
    episode_dir.mkdir(parents=True)
    (episode_dir / "pre.jpg").write_bytes(b"pre")
    (episode_dir / "post.jpg").write_bytes(b"post")
    trace = [
        _event(1, "agent.decision", {"observation_id": "obs-before",
            "source_frame_id": 100}, obs="obs-before"),
        _event(2, "evidence.screenshot_retained", {"observation_id": "obs-before",
            "frame_id": 100, "path": "evidence/pre.jpg"}, obs="obs-before"),
        _event(3, "evidence.screenshot_retained", {"observation_id": "obs-after",
            "frame_id": 112, "path": "evidence/post.jpg"}, obs="obs-after"),
        _event(4, "abti.visual_action_pair", {"pair_id": "pair-1",
            "pre_action_observation_id": "obs-before",
            "post_action_observation_id": "obs-after", "execution_ids": ["exec-1"]},
            obs="obs-after"),
    ]
    effectiveness = {"episodes": [{"episode_id": "ep-1", "game_id": "game"}],
        "per_game": {"game": {"episodes": ["ep-1"], "components": {"cpu": {
            "decision_records": [{"classification": "ineffective", "reason": "test",
                "observation_id": "obs-before", "decision_event": {"event_id": "e1",
                    "sequence": 1}}]}}}}}

    windows = _component_trace_windows({"ep-1": trace}, effectiveness, root=tmp_path)

    pair = windows[0]["action_screenshot_pair"]
    assert pair["pre_action"]["path"] == "episodes/ep-1/evidence/pre.jpg"
    assert pair["post_action"]["path"] == "episodes/ep-1/evidence/post.jpg"
    assert pair["execution_ids"] == ["exec-1"]
    assert pair["missing"] == []


def test_codex_windows_prioritize_rejected_llm_recommendations():
    from tools.abti.analysis import _component_trace_windows

    trace = []
    for index in range(10):
        trace.append(_event(index + 1, "cpu.action_selection", {
            "candidate_id": f"cpu-{index}", "trial_id": f"trial-{index}",
            "selected_action": {"action": "press_key", "key": "ArrowRight"}},
            t=index + 1, obs=f"o{index}", candidate_id=f"cpu-{index}",
            trial_id=f"trial-{index}"))
        trace.append(_event(index + 20, "learning.action_trial", {
            "event": "ended", "candidate_id": f"cpu-{index}",
            "trial_id": f"trial-{index}", "observed_effect": "stagnation"},
            t=index + 2, candidate_id=f"cpu-{index}", trial_id=f"trial-{index}"))
    trace.extend([
        _event(50, "tactical.recommendation", {"request_id": "r1",
            "candidate_id": "missing"}, t=20, obs="llm-o", request="r1",
            candidate_id="missing"),
        _event(51, "tactical.recommendation_selection", {"request_id": "r1",
            "candidate_id": "missing", "selected": False,
            "rejection_reason": "candidate_not_found"}, t=20.1, obs="llm-o",
            request="r1", candidate_id="missing"),
    ])
    effectiveness = analyze_component_effectiveness({"episode-1": trace})

    windows = _component_trace_windows({"episode-1": trace}, effectiveness)

    assert any(row["observation_id"] == "llm-o" for row in windows)


def test_repeated_stagnation_action_sequence_is_assessed_from_linked_trials():
    trace = [
        _event(1, "learning.action_trial", {"event": "ended", "trial_id": "t1",
            "candidate_id": "move-a", "observed_effect": "stagnation"}, t=3,
            trial_id="t1", candidate_id="move-a"),
        _event(2, "learning.action_trial", {"event": "ended", "trial_id": "t2",
            "candidate_id": "move-b", "observed_effect": "stagnation"}, t=6,
            trial_id="t2", candidate_id="move-b"),
        _event(3, "learning.action_sequence", {"trial_ids": ["t1", "t2"],
            "outcome": "repeated_stagnation", "sequence_updates": 1}, t=6.1),
    ]

    result = analyze_component_effectiveness({"episode-1": trace})

    assessment = result["episodes"][0]["action_sequence_assessments"][0]
    assert assessment["classification"] == "ineffective"
    assert assessment["trial_ids"] == ["t1", "t2"]
    assert assessment["candidate_ids"] == ["move-a", "move-b"]
    assert assessment["evidence"][0]["event_id"] == "e3"
