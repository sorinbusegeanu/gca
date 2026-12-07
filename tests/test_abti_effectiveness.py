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
