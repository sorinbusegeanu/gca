import json
from pathlib import Path
from types import SimpleNamespace

import pytest

import tools.abti.analysis as analysis
from gca.gga import OFFICIAL_GAME_ORDER, load_practice_games, normalize_gga_score, aggregate_gga_scores
from tools.abti.checks import CHECKS, run_checks
import tools.abti.cli as abti_cli


def standard_config():
    return {"benchmark_version":"V8","run_id":"sample-run","games":list(OFFICIAL_GAME_ORDER),
        "duration_s_per_game":300,"runs":1,"seed":67,"headless":True,"agent":"hybrid",
        "model":"gpt-6-luna","reasoning_effort":"medium","backend":"codex_cli"}


def standard_results(config=None):
    config=config or standard_config()
    metadata=load_practice_games()
    rows=[]
    for game in OFFICIAL_GAME_ORDER:
        spec=metadata[game]
        raw=spec.floor+(spec.reference-spec.floor)*0.25 if spec.direction=="maximize" else spec.reference*4
        score=normalize_gga_score(raw,spec.reference,spec.direction,spec.floor)
        rows.append({"game_id":game,"status":"complete","raw_score":raw,"normalized_score":score,
            "reference":spec.reference,"reference_floor":spec.floor,"direction":spec.direction,
            "duration_s":300,"model_calls":1,"execution_errors":0,"decision_timeouts":0})
    aggregate=aggregate_gga_scores({r["game_id"]:r["normalized_score"] for r in rows})
    return {"status":"complete","config":config,"aggregate_score":aggregate,
        "scoring_coverage":{"scored":4,"total":4},"metrics":{"model_calls":4,"tokens":{"total_tokens":10},"episodes":4,"duration_s":1200},
        "runs":[{"run_id":config["run_id"]+"_r01","aggregate_score":aggregate,"games":rows}]}


def test_abti_upgrades_legacy_gamescaling_attempts_to_correlated_model_events(tmp_path):
    episode = tmp_path / "episode"
    episode.mkdir()
    rows = [
        {"event_type": "gamescaling.inference_attempt", "event_id": "a1",
         "elapsed_gameplay_s": 1, "payload": {"state": "pending", "observation_id": "o1"}},
        {"event_type": "gamescaling.inference_attempt", "event_id": "a2",
         "elapsed_gameplay_s": 1.4, "payload": {"state": "completed_empty",
         "observation_id": "o1", "http_latency_s": .4}},
    ]
    (episode / "trace.jsonl").write_text("\n".join(json.dumps(row) for row in rows) + "\n")
    events, _ = analysis._load_episode(episode)
    request = next(row for row in events if row["event_type"] == "model.request.created")
    response = next(row for row in events if row["event_type"] == "model.response")
    assert request["payload"]["request_type"] == "gamescaling"
    assert request["payload"]["request_id"] == response["payload"]["request_id"]
    assert response["payload"]["state"] == "completed_empty"


def events(*rows):
    return {"episode": [{"schema_version":1,"sequence":i,"event_id":f"e{i}","event_type":kind,
        "episode_id":"episode","game_id":"off_line","timestamp_monotonic":float(i),"payload":payload}
        for i,(kind,payload) in enumerate(rows,1)]}


def test_summary_does_not_rank_insufficient_evidence_as_a_fix():
    report = analysis._summary_report({
        "artifact_directory": "/tmp/run",
        "configuration_validity": "valid",
        "benchmark": {"status": "complete", "config": {"benchmark_version": "V8.8.5",
            "run_id": "run"}, "aggregate_score": .1, "scoring_coverage": {"scored": 4, "total": 4},
            "metrics": {"model_calls": 12}},
        "checks": [
            {"check_id": "R-09", "status": "INSUFFICIENT_EVIDENCE", "severity": "high",
             "description": "No qualifying starvation gaps", "explanation": "No qualifying gaps."},
            {"check_id": "E-01", "status": "WARNING", "severity": "high",
             "description": "Lifecycle uncertainty", "explanation": "Uncertainty exceeded threshold."},
        ],
    })
    assert "Checklist results" in report
    assert "Warnings, failures and evidence gaps" not in report
    assert "No qualifying gaps" not in report


def test_registry_contains_stable_checks_including_v82_reward_lifecycle():
    assert len(CHECKS)==51
    assert [c.check_id for c in CHECKS]==["B-01","B-02","B-03","B-04","T-01","T-02","T-03","T-04","T-05","T-06",
        "R-01","R-02","R-03","R-04","R-05","R-06","R-07","R-08","R-09","R-10","R-11","R-12","R-13",
        "F2-02","F5-03","F6-03","F7-07","F9-04","F9-05","F6-04","M-05","F2-01","F1-01","E-01","E-02","E-03","E-04","E-05","E-06",
        "S-01","S-02","V82-01","V82-02","V82-03","V82-04","V82-05","V82-06","V82-07","V82-08","V82-09","V82-10"]


def test_v10_spatial_checks_assess_latency_provenance_and_identity_evidence():
    from tools.abti.checks import run_checks
    config = {"benchmark_version": "V10", "capabilities": {"spatial_world_model": True}}
    events = [{"event_type": "spatial.world_state", "episode_id": "e1", "game_id": "blarglike",
        "payload": {"processing_ms": 2.0, "source_observation_id": "e1:2",
            "evaluator_data_used": False, "player_track_id": "p1",
            "player_identity_confidence": .9,
            "player_identity_provenance": "confirmed_input_motion_correlation"}},
        {"event_type": "input.dispatched", "episode_id": "e1", "game_id": "blarglike", "payload": {}}]
    rows = run_checks(events, config=config, results={"runs": []}, references=[])
    checks = {row["check_id"]: row for row in rows}
    assert checks["S-01"]["status"] == "PASS"
    assert checks["S-02"]["status"] == "PASS"


def test_v10_spatial_checks_report_latency_and_missing_identity_evidence():
    from tools.abti.checks import run_checks
    config = {"benchmark_version": "V10", "capabilities": {"spatial_world_model": True}}
    events = [{"event_type": "spatial.world_state", "episode_id": "e1", "game_id": "cavebots",
        "payload": {"processing_ms": 250.0, "source_observation_id": "e1:4",
            "evaluator_data_used": False, "player_track_id": None,
            "player_identity_confidence": 0.0,
            "player_identity_provenance": "insufficient_input_motion_evidence"}},
        {"event_type": "input.dispatched", "episode_id": "e1", "game_id": "cavebots", "payload": {}}]
    rows = run_checks(events, config=config, results={"runs": []}, references=[])
    checks = {row["check_id"]: row for row in rows}
    assert checks["S-01"]["status"] == "FAIL"
    assert checks["S-02"]["status"] == "WARNING"


def test_v10_player_identity_check_accepts_validated_semantic_template_evidence():
    from tools.abti.checks import run_checks

    config = {"benchmark_version": "V10", "capabilities": {"spatial_world_model": True}}
    events = [{"event_type": "spatial.world_state", "episode_id": "e1",
        "game_id": "blarglike", "payload": {
            "processing_ms": 4.0, "source_observation_id": "e1:9",
            "evaluator_data_used": False, "player_track_id": "player-template-1",
            "player_identity_confidence": .91,
            "player_identity_provenance": "validated_semantic_player_identification",
            "identity_diagnostics": {"semantic_claims": {"accepted_count": 1}}}},
        {"event_type": "visual.entity_track", "episode_id": "e1", "game_id": "blarglike",
         "payload": {"track_id": "player-template-1", "semantic_role": "player"}}]

    rows = run_checks(events, config=config, results={"runs": []}, references=[])
    check = next(row for row in rows if row["check_id"] == "S-02")
    assert check["status"] == "PASS"
    assert check["observed"]["semantic_identity_observations"] == 1
    assert check["observed"]["motion_identity_observations"] == 0


@pytest.mark.parametrize(("version", "spatial_enabled"), [("V10-A", False), ("V10-B", True)])
def test_v10_ab_profiles_pass_configuration_check_with_explicit_debug_duration(version, spatial_enabled):
    from gca.gga_benchmark import _version_execution_profile
    from tools.abti.checks import _profile_mismatches

    profile = _version_execution_profile(version)
    config = standard_config() | {
        "benchmark_version": version, "hybrid_config": profile["hybrid_config"],
        "hybrid_response_mode": profile["response_mode"],
        "objective_reward_mode": profile["objective_reward_mode"],
        "model_thinking": profile["model_thinking"], "artifact_profile": profile["artifact_profile"],
        "runtime": {"name": profile["runtime"]}, "capabilities": profile["capabilities"],
        "repeat_seed_policy": "same base seed for every repetition",
        "duration_s_per_game": 30.0, "duration_override_s": 30.0,
    }
    assert config["capabilities"]["spatial_world_model"] is spatial_enabled
    assert _profile_mismatches(config) == []


def test_abti_v102_profile_validation_uses_complete_resolved_capabilities():
    from gca.gga_benchmark import _version_execution_profile
    from tools.abti.checks import _profile_mismatches
    from tools.abti.capability_health import build_capability_health

    profile = _version_execution_profile("V10.2")
    config = standard_config() | {
        "benchmark_version": "V10.2", "hybrid_config": profile["hybrid_config"],
        "hybrid_response_mode": profile["response_mode"],
        "objective_reward_mode": profile["objective_reward_mode"],
        "model_thinking": profile["model_thinking"],
        "artifact_profile": profile["artifact_profile"],
        "runtime": {"name": profile["runtime"]},
        "capabilities": dict(profile["capabilities"]),
        "repeat_seed_policy": "same base seed for every repetition",
        "duration_s_per_game": 300.0,
    }
    assert _profile_mismatches(config) == []
    health = build_capability_health({}, config, {})
    enabled = {row["capability_id"]: row["enabled"] for row in health["aggregate"]}
    for name in (
        "player_identification_input_movement", "autonomous_cpu_object_discovery",
        "adaptive_spatial_motion_model", "visual_navigation_reconstruction",
        "short_horizon_spatial_control",
    ):
        assert enabled[name] is True
    assert "generated_controller_replay_validation" not in enabled
    assert "controller_effectiveness_monitoring" not in enabled


@pytest.mark.parametrize(("states", "expected", "errors"), [
    ((), "NOT_EXERCISED", 0),
    (("selected",), "FAIL", 0),
    (("selected", "unavailable"), "FAIL", 1),
    (("selected", "completed"), "PASS", 0),
])
def test_v4_lifecycle_health_requires_confirmed_handoff(states, expected, errors):
    from tools.abti.capability_health import _assess_rows

    events = [{"event_type": "gcav4.lifecycle_ocr",
        "payload": {"state": "completed", "recognized_state": "start"}}]
    events.extend({"event_type": "gca_v4.lifecycle_recovery", "payload": {"state": state}}
        for state in states)
    row = next(row for row in _assess_rows(events, standard_config())
        if row["capability_id"] == "lifecycle_recognition_recovery")
    assert row["status"] == expected
    assert row["activation_opportunities"] >= 1
    assert row["runtime_errors"] == errors


@pytest.mark.parametrize(("overrides", "expected"), [
    ({}, "PASS"),
    ({"runtime_capabilities": {"gcav4_tesseract_lifecycle": False}}, "DISABLED"),
    ({"gcav4_lifecycle_ocr": "off"}, "DISABLED"),
    ({"gcastarter_architecture": "strategic_scripts"}, "DISABLED"),
])
def test_v4_tesseract_health_supports_older_benchmark_configs(overrides, expected):
    from tools.abti.capability_health import _assess_rows

    config = {"agent": "gcastarter", "gcastarter_architecture": "target_v4",
        "gcastarter_backend": "cpu", **overrides}
    events = [{"event_type": "gcav4.lifecycle_ocr",
        "payload": {"state": "completed", "recognized_state": "start"}}]
    def assess(trace):
        return next(row for row in _assess_rows(trace, config)
            if row["capability_id"] == "gcav4_tesseract_lifecycle")

    assert assess(events)["status"] == expected
    assert assess([])["status"] == ("NOT_EXERCISED" if expected == "PASS" else expected)


def test_abti_v1021_profile_validation_uses_same_resolved_profile():
    from gca.gga_benchmark import _version_execution_profile
    from tools.abti.checks import _profile_mismatches

    profile = _version_execution_profile("V10.2.1")
    config = standard_config() | {
        "benchmark_version": "V10.2.1", "hybrid_config": profile["hybrid_config"],
        "hybrid_response_mode": profile["response_mode"],
        "objective_reward_mode": profile["objective_reward_mode"],
        "model_thinking": profile["model_thinking"],
        "artifact_profile": profile["artifact_profile"],
        "runtime": {"name": profile["runtime"]},
        "capabilities": dict(profile["capabilities"]),
        "repeat_seed_policy": "same base seed for every repetition",
        "duration_s_per_game": 300.0,
    }
    assert _profile_mismatches(config) == []
    config["capabilities"]["controller_effectiveness_monitoring"] = False
    assert any(item["field"] == "capabilities" for item in _profile_mismatches(config))


def test_tactical_abti_checks_distinguish_age_decision_influence_and_attributed_outcomes():
    from tools.abti.checks import run_checks
    from gca.gga import OFFICIAL_GAME_ORDER
    config = standard_config() | {"tactical_vlm": {"enabled": True}}
    config["games"] = list(OFFICIAL_GAME_ORDER)
    results = standard_results(config) | {"hybrid_metrics": {"tactical_vlm": {
        "submitted": 3, "valid": 3, "selected": 2, "dispatched": 1,
        "cpu_agreement": 1, "recommendation_age_s": {"p95": .23, "count": 3},
        "stage_latency_s": {"capture_to_arbitration_s": {"p95": .23, "count": 3}},
        "selection_events": [{"changed_cpu_decision": True},
                             {"changed_cpu_decision": False}],
        "outcome_events": [{"classification": "positive"}],
        "abstention_reasons": {"insufficient_visual_evidence": 1},
        "visual_view_counts": {"overview": 3, "crop": 2}}}}
    found = {row["check_id"]: row for row in run_checks([], config=config,
        results=results, references=[])}
    assert found["T-04"]["status"] == "PASS"
    assert found["T-05"]["status"] == "PASS"
    assert found["T-05"]["observed"]["changed_cpu_decision"] == 1
    assert found["T-05"]["observed"]["cpu_agreement"] == 1


def test_tactical_check_counts_official_confirmed_recommendation_dispatch_events():
    from tools.abti.checks import run_checks
    config = standard_config() | {"tactical_vlm": {"enabled": True}}
    trace = events(
        ("tactical.recommendation_selection", {"request_id": "req-1", "selected": True,
            "changed_cpu_decision": True}),
        ("tactical.recommendation_dispatch", {"request_id": "req-1",
            "execution_id": "exec-1", "candidate_id": "candidate-1"}),
        ("tactical.recommendation_dispatch", {"request_id": "req-1",
            "execution_id": "exec-1", "candidate_id": "candidate-1"}),
    )
    found = {row["check_id"]: row for row in run_checks(
        trace, config=config, results=standard_results(config), references=[])}
    assert found["T-05"]["observed"]["selected"] == 1
    assert found["T-05"]["observed"]["changed_cpu_decision"] == 1
    assert found["T-05"]["observed"]["dispatched"] == 1


def test_runtime_inference_check_accepts_official_request_and_response_events():
    config = standard_config()
    trace = events(
        ("model.request.created", {"request_id": "request-1", "state": "submitted"}),
        ("model.response", {"request_id": "request-1", "state": "completed",
            "validation": {"valid": True}}),
    )
    found = {row["check_id"]: row for row in run_checks(
        trace, config=config, results=standard_results(config), references=[])}
    assert found["R-06"]["status"] == "PASS"
    assert found["R-06"]["observed"]["submitted_requests"] == 1
    assert found["R-06"]["observed"]["completed_requests"] == 1
    assert found["R-06"]["observed"]["successful_responses"] == 1
    assert found["R-06"]["observed"]["valid_empty_requests"] == 0










def test_trace_summary_uses_current_score_not_final_retained_best():
    from tools.abti.analysis import _summarize_trace
    trace = [{"event_id": "score-final", "event_type": "evaluator.score",
        "game_id": "off_line",
        "elapsed_gameplay_s": 60.0, "correlations": {"evaluator_sample_id": "stop-final"},
        "payload": {"score": .4, "best": 100,
            "reading": {"value": 100, "current_value": 20, "best_value": 100}}}]
    _, games = _summarize_trace({"episode_off_line": trace}, [])
    progression = games["off_line"]["score_progression"]
    assert progression[0]["score"] == 20
    assert progression[0]["best_score"] == 100
    assert progression[0]["normalized_score"] == .4


def test_official_decision_lifecycle_summary_counts_in_runtime_evidence():
    from tools.abti.runtime_evidence import episode_runtime
    trace = events(("agent.decision", {"observation_id": "ep:1", "action": {"tool": "press_key"},
        "hybrid": {"lifecycle": {"state": "active", "transition": False},
            "execution_lifecycle_owner": None, "cpu_action": {"action": "press_key"},
            "selected_execution_mode": "cpu"}}))
    trace["episode"][0]["elapsed_gameplay_s"] = 1.0
    trace["episode"].append({"schema_version": 1, "sequence": 2, "event_id": "e2",
        "event_type": "agent.decision", "episode_id": "episode", "game_id": "off_line",
        "elapsed_gameplay_s": 1.2, "payload": {"observation_id": "ep:2",
            "action": {"tool": "press_key"}, "hybrid": {"lifecycle": {
                "state": "active", "transition": False}, "selected_execution_mode": "cpu"}}})
    row = episode_runtime(trace["episode"])
    assert row["lifecycle_samples"] == 2
    assert row["lifecycle_state_seconds"]["active"] == pytest.approx(.2)


def test_tactical_age_check_extracts_processing_stages_from_trace_events():
    from tools.abti.checks import run_checks

    config = standard_config() | {"tactical_vlm": {"enabled": True}}
    trace = {"episode": [
        {"episode_id": "ep", "game_id": "asteroid_capitalist",
         "event_type": "tactical.response", "payload": {
             "request_id": "r1", "state": "completed", "queued_at_s": 10.0,
                 "validation": "valid",
             "inference_submitted_at_s": 10.1, "preprocessing_started_at_s": 10.11,
             "preprocessing_completed_at_s": 10.13, "inference_started_at_s": 10.14,
             "inference_completed_at_s": 10.34, "source_capture_s": 10.0}},
        {"episode_id": "ep", "game_id": "asteroid_capitalist",
         "event_type": "tactical.recommendation", "payload": {
             "request_id": "r1", "recommendation_age_s": 0.42,
             "arbitrated_at_monotonic_s": 10.42}},
    ]}

    checks = {row["check_id"]: row for row in run_checks(
        trace, config=config, results=standard_results(config), references=[])}

    result = checks["T-04"]
    assert result["status"] == "PASS"
    assert result["observed"]["successful"] == 1
    assert result["observed"]["stage_latency_s"]["capture_to_arbitration_s"]["p95"] == .42
    assert result["observed"]["stage_latency_s"]["inference_s"]["p95"] == pytest.approx(.2)


def test_tactical_check_warns_when_trace_has_an_inference_failure():
    config = standard_config() | {"tactical_vlm": {"enabled": True}}
    trace = {"episode": [
        {"episode_id": "ep", "game_id": "asteroid_capitalist",
         "event_type": "tactical.response", "payload": {
             "request_id": "good", "state": "completed", "validation": "valid",
             "queued_at_s": 1.0, "inference_submitted_at_s": 1.01,
             "preprocessing_started_at_s": 1.02, "preprocessing_completed_at_s": 1.03,
             "inference_started_at_s": 1.04, "inference_completed_at_s": 1.2}},
        {"episode_id": "ep", "game_id": "asteroid_capitalist",
         "event_type": "tactical.response", "payload": {
             "request_id": "bad", "state": "failed", "validation": "error",
             "queued_at_s": 1.1, "inference_submitted_at_s": 1.11}},
        {"episode_id": "ep", "game_id": "asteroid_capitalist",
         "event_type": "tactical.recommendation", "payload": {
             "request_id": "good", "recommendation_age_s": .2}},
    ]}
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=config, results=standard_results(config), references=[])}
    assert checks["T-04"]["status"] == "WARNING"
    assert checks["T-04"]["observed"]["successful"] == 1
    assert checks["T-04"]["observed"]["submitted"] == 2


def test_episode_boundary_requests_are_not_classified_as_inference_failures():
    config = standard_config()
    config["games"] = ["asteroid_capitalist"]
    results = standard_results(config)
    results["runs"][0]["games"] = [{"game_id": "asteroid_capitalist", "status": "complete",
        "raw_score": 1, "normalized_score": .1, "duration_s": 300.0}]
    trace = {"episode": [{"episode_id": "ep", "game_id": "asteroid_capitalist",
        "elapsed_gameplay_s": 299.4, "event_type": "model.request.created",
        "correlations": {"request_id": "late-request"}, "payload": {}}]}
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=config, results=results, references=[])}
    assert checks["R-07"]["status"] == "PASS"
    assert checks["R-07"]["observed"]["unmatched"] == 0
    assert checks["R-07"]["observed"]["expected_episode_end_pending"] == 1


def test_official_complete_episode_teardown_reconciles_final_held_input():
    config = standard_config() | {"runtime": {"name": "official-kaggle-gga"}}
    config["games"] = ["asteroid_capitalist"]
    results = standard_results(config)
    results["runs"][0]["games"] = [{"game_id": "asteroid_capitalist", "status": "complete",
        "raw_score": 1, "normalized_score": .1}]
    trace = {"episode": [{"episode_id": "ep", "game_id": "asteroid_capitalist",
        "event_type": "input.dispatched", "payload": {"execution_id": "x",
            "controller_id": "cpu", "event": "keydown", "key": "ArrowRight"}}]}
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=config, results=results, references=[])}
    assert checks["R-08"]["status"] == "PASS"
    assert checks["R-08"]["observed"]["held_at_end"] == {}
    assert len(checks["R-08"]["observed"]["official_executor_teardown"]) == 1


def test_action_accounting_does_not_compare_macro_programs_to_all_actions():
    from tools.abti.checks import run_checks

    config = standard_config()
    config["games"] = ["asteroid_capitalist"]
    results = standard_results(config)
    results["runs"][0]["games"] = [{"game_id": "asteroid_capitalist",
        "status": "complete", "raw_score": 1, "normalized_score": .1,
        "effective_actions": 2}]
    trace = {"episode": [
        {"episode_id": "ep", "game_id": "asteroid_capitalist", "elapsed_gameplay_s": 0.2,
         "event_type": "agent.decision", "payload": {"action": {"tool": "press_key"}}},
        {"episode_id": "ep", "game_id": "asteroid_capitalist", "elapsed_gameplay_s": 0.4,
         "event_type": "agent.decision", "payload": {"action": {"tool": "press_key"}}},
        {"episode_id": "ep", "game_id": "asteroid_capitalist", "elapsed_gameplay_s": 0.6,
         "event_type": "agent.decision", "payload": {"action": {"tool": "skip"}}},
        {"episode_id": "ep", "game_id": "asteroid_capitalist", "elapsed_gameplay_s": 0.4,
         "event_type": "action.execution", "payload": {"state": "completed", "execution_id": "macro-1"}},
        {"episode_id": "ep", "game_id": "asteroid_capitalist", "elapsed_gameplay_s": 0.4,
         "event_type": "action.execution_feedback", "payload": {"state": "completed", "execution_id": "a1"}},
        {"episode_id": "ep", "game_id": "asteroid_capitalist", "elapsed_gameplay_s": 0.6,
         "event_type": "action.execution_feedback", "payload": {"state": "completed", "execution_id": "a2"}},
    ]}

    checks = {row["check_id"]: row for row in run_checks(
        trace, config=config, results=results, references=[])}

    result = checks["R-12"]
    assert result["status"] == "PASS"
    accounting = result["observed"]["asteroid_capitalist"]
    assert accounting["completed_programs"] == 1
    assert accounting["completed_actions"] == 2
    assert accounting["effective_actions"] == 2
    assert accounting["selected_action_decisions"] == 2


def test_trace_read_errors_are_not_reported_as_malformed_trace_lines(tmp_path):
    from tools.abti.analysis import _load_episode

    (tmp_path / "trace.jsonl").write_text(
        json.dumps({"schema_version": 1, "event_id": "e1", "event_type": "x",
                    "sequence": 1, "payload": {}}) + "\n")
    errors = []

    _events, malformed = _load_episode(tmp_path, errors=errors)

    assert malformed == []
    assert any("trace_metrics.json" in error and "missing artifact" in error for error in errors)


def test_required_artifact_gap_is_distinct_from_trace_schema_failure():
    error = "trace_metrics.json: ArtifactReadError: missing artifact: trace_metrics.json"
    checks = {row["check_id"]: row for row in run_checks(
        [], config=standard_config(), results=standard_results(), references=[],
        malformed=[], artifact_read_errors=[error])}
    assert checks["T-01"]["status"] == "INSUFFICIENT_EVIDENCE"
    assert checks["T-06"]["status"] == "FAIL"
    assert "trace_metrics.json" in checks["T-06"]["observed"]["errors"][0]


@pytest.mark.parametrize(("capture_to_arbitration_p95", "expected_status"), [
    (.999, "PASS"),
    (1.0, "FAIL"),
])
def test_tactical_age_check_uses_one_second_capture_to_arbitration_limit(
        capture_to_arbitration_p95, expected_status):
    from tools.abti.checks import run_checks
    config = standard_config() | {"tactical_vlm": {"enabled": True}}
    results = standard_results(config) | {"hybrid_metrics": {"tactical_vlm": {
        "submitted": 1, "valid": 1, "recommendation_age_s": {
            "p95": capture_to_arbitration_p95, "count": 1},
        "stage_latency_s": {"capture_to_arbitration_s": {
            "p95": capture_to_arbitration_p95, "count": 1}}}}}
    found = {row["check_id"]: row for row in run_checks([], config=config,
        results=results, references=[])}
    assert found["T-04"]["status"] == expected_status


def test_abti_uses_full_trace_for_opportunities_tactical_influence_and_cancellations():
    from tools.abti.runtime_evidence import episode_runtime
    trace = events(
        ("agent.decision", {"action": {"action": "set_keys", "keys": ["ArrowRight"]},
            "proposal_valid": True, "hybrid": {"lifecycle": {"state": "uncertain"}}}),
        ("action.execution", {"state": "cancelled", "cancellation_reason": "replacement"}),
        ("tactical.recommendation", {"kind": "candidate", "request_id": "t1"}),
        ("tactical.recommendation_selection", {"changed_cpu_decision": True}),
    )
    trace["episode"][0]["elapsed_gameplay_s"] = 0.2
    runtime = episode_runtime(trace["episode"])
    assert runtime["cpu_opportunities"] == 1
    assert runtime["cancelled_actions"] == 1

    config = standard_config() | {"tactical_vlm": {"enabled": True}}
    report = standard_results(config) | {"hybrid_metrics": {"tactical_vlm": {
        "submitted": 1, "valid": 1, "stage_latency_s": {
            "capture_to_arbitration_s": {"p95": .1, "count": 1}}}}}
    checks = {row["check_id"]: row for row in run_checks(trace, config=config,
        results=report, references=[])}
    assert checks["T-05"]["observed"]["changed_cpu_decision"] == 1
    assert checks["T-05"]["observed"]["recommendations"] == 1
    assert checks["R-13"]["status"] == "PASS"  # One cancellation is not a persistence failure.


def test_abti_flags_high_cancellation_rate_with_full_trace():
    trace = events(*[("action.execution", {"state": "cancelled"}) for _ in range(25)])
    checks = {row["check_id"]: row for row in run_checks(trace, config=standard_config(),
        results=standard_results(), references=[])}
    assert checks["R-13"]["status"] == "FAIL"
    assert checks["R-13"]["observed"]["cancelled_fraction"] == 1


def test_matched_tactical_ablation_profiles_compare_only_when_enabled_backend_operated(tmp_path):
    import json
    from tools.abti.analysis import _reference_info
    games = list(OFFICIAL_GAME_ORDER)
    base_caps = {name: True for name in ("entity_discovery", "entity_tracking",
        "dynamic_cpu_candidates", "semantic_learning", "reusable_behaviors",
        "productive_persistence", "mechanics_experiments", "continuous_capture")}
    def config(version, enabled, mode, size, adaptive):
        return {"benchmark_version": version, "run_id": version, "games": games,
            "duration_s_per_game": 300, "runs": 1, "seed": 67, "headless": True,
            "model": "gpt-6-luna", "agent": "hybrid", "hybrid_config": "V8.1",
            "hybrid_response_mode": "v8.1b-coaching",
            "response_contract_version": "gca-v8.1b-minimal-v1", "objective_reward_mode": "coach",
            "backend": "codex_cli", "reasoning_effort": "medium", "model_thinking": "medium",
            "repeat_seed_policy": "same base seed for every repetition", "artifact_profile": "lean",
            "capabilities": base_caps | {"tactical_vlm": enabled},
            "tactical_vlm": {"enabled": enabled, "model": "Qwen/Qwen3.5-0.8B",
                "precision": "bfloat16", "thinking": "off", "response_mode": mode,
                "adaptive_visual_input": adaptive, "max_image_size": [size,size],
                **({"max_output_tokens": 128} if adaptive else {})}}
    def results():
        rows = [{"game_id": game, "status": "complete", "raw_score": 1,
                 "normalized_score": .1} for game in games]
        return {"status": "complete", "aggregate_score": .1,
                "runs": [{"run_id": "run", "games": rows}]}
    refs = []
    for version, enabled, mode, size, adaptive, operational in (
        ("V8.8.8-A", False, "numeric", 384, False, False),
        ("V8.8.8-B", True, "numeric", 384, False, True),
        ("V8.8.8-C", True, "structured", 768, True, True)):
        path = tmp_path / version
        path.mkdir()
        cfg = config(version, enabled, mode, size, adaptive)
        cfg["tactical_vlm"]["server_ownership"] = "disabled" if not enabled else "managed_local"
        cfg["tactical_vlm"]["warmup"] = {"status": "disabled" if not enabled else "ready"}
        (path / "config.json").write_text(json.dumps(cfg))
        payload = results() | {"hybrid_metrics": {"tactical_vlm": {
            "submitted": 1 if operational else 0, "requests": 1 if operational else 0,
            "valid": 1 if operational else 0}}}
        (path / "results.json").write_text(json.dumps(payload))
        refs.append((path, cfg, operational))
    metrics = {"tactical_vlm": {"submitted": 1, "requests": 1, "valid": 1}}
    current = results() | {"config": refs[1][1], "hybrid_metrics": metrics}
    comparisons = _reference_info(current, refs[1][1], [refs[0][0], refs[2][0]])
    assert all(row["compatible"] for row in comparisons)
    # A fallback run with tactical enabled is not a valid tactical treatment.
    failed = current | {"hybrid_metrics": {"tactical_vlm": {"submitted": 0, "valid": 0}}}
    assert not _reference_info(failed, refs[1][1], [refs[0][0]])[0]["compatible"]


def test_f9_05_checks_learning_retention_context_reuse_and_trial_lifecycle():
    trace = events(
        ("learning.scene_transition", {"learning_preserved": True}),
        ("learning.context_reused", {"requested_context": "new", "source_context": "general",
            "similarity_confidence": .64}),
        ("learning.context_invalidated", {"candidate_id": "move", "reward_event_id": "r2",
            "reason": "contradictory attributed evidence"}),
        ("learning.action_trial", {"event": "ended", "interruption_reason": "threat",
            "actual_duration_s": .4}),
    )
    checks = {row["check_id"]: row for row in run_checks(trace, config=standard_config(),
        results=standard_results(), references=[])}
    assert checks["F9-05"]["status"] == "PASS"
    assert checks["F9-05"]["observed"]["events"] == 4


def test_v82_checks_reconcile_indicator_reward_dispatch_and_learning():
    config = standard_config() | {"objective_reward_mode": "learn"}
    result = standard_results(config)
    reward = {"reward_event_id": "r-1", "indicator_id": "score", "objective_id": "primary",
        "classification": "beneficial", "reward": .35, "source_observation_id": "obs-2",
        "previous_observation_id": "obs-1", "attributed_execution_ids": ["exec-1"],
        "candidate_id": "candidate-1", "applied_to_learning": True}
    trace = events(
        ("reward.indicators_discovered", {"source_observation_id": "obs-1", "indicators": [
            {"objective_id": "primary", "region": [0, 0, 1, .1], "source_observation_id": "obs-1"}]}),
        ("reward.indicator_measurement", {"indicator_id": "score", "observation_id": "obs-2",
            "confidence": .9, "source_region": [0, 0, 10, 10], "captured_at_monotonic_s": 2.0}),
        ("input.dispatched", {"execution_id": "exec-1", "event_id": "dispatch-1"}),
        ("reward.objective_event", reward),
        ("learning.objective_reward", reward),
        ("agent.decision", {"hybrid": {"objective_reward_metrics": {"processing_latency_s": [.003, .004]}}}),
    )
    checks = {row["check_id"]: row for row in run_checks(trace, config=config,
        results=result, references=[])}
    for ident in ("V82-01", "V82-02", "V82-03", "V82-04", "V82-05", "V82-06", "V82-07", "V82-08", "V82-09"):
        assert checks[ident]["status"] == "PASS", (ident, checks[ident])
    assert checks["V82-10"]["status"] == "INSUFFICIENT_EVIDENCE"


def test_v82_checks_are_not_applicable_when_capability_is_disabled():
    result = standard_results()
    checks = {row["check_id"]: row for row in run_checks({}, config=standard_config(),
        results=result, references=[])}
    assert all(checks[f"V82-{i:02d}"]["status"] == "NOT_APPLICABLE" for i in range(1, 11))


def test_v82_offline_alignment_uses_evaluator_only_score_samples():
    episode = "sample_r01_off_line"
    trace = [
        {"event_type": "observation.available", "episode_id": episode,
         "payload": {"observation_id": "o1", "elapsed_s": 1}},
        {"event_type": "observation.available", "episode_id": episode,
         "payload": {"observation_id": "o2", "elapsed_s": 3}},
        {"event_type": "observation.available", "episode_id": episode,
         "payload": {"observation_id": "o3", "elapsed_s": 5}},
        *[{"event_type": "evaluator.score", "episode_id": episode,
           "elapsed_gameplay_s": t, "payload": {"reading": {"value": score}}}
          for t, score in ((0, 0), (2, 2), (4, 1), (6, 3))],
        *[{"event_type": "reward.objective_event", "episode_id": episode,
           "payload": {"source_observation_id": oid, "classification": kind, "reward": value}}
          for oid, kind, value in (("o1", "beneficial", .4), ("o2", "detrimental", -.3),
                                   ("o3", "beneficial", .5))],
    ]
    config = standard_config() | {"objective_reward_mode": "observe"}
    rows = run_checks(trace, config=config, results=standard_results(config), references=[])
    check = next(row for row in rows if row["check_id"] == "V82-10")
    assert check["status"] == "PASS"
    assert check["observed"]["pairs"] == 3
    assert check["observed"]["directional_agreement"] == 1.0


def test_v82_offline_alignment_separates_uncertain_indicator_events_from_rewards():
    from tools.abti.checks import _reward_score_alignment
    trace = [{"event_type": "reward.objective_event", "episode_id": "ep",
        "payload": {"classification": "uncertain", "reward": 0.0,
            "learning_eligible": False, "attributed_execution_ids": []}}
        for _ in range(3)]
    result = _reward_score_alignment(trace, min_pairs=1, horizon_s=10)
    assert result["objective_events_total"] == 3
    assert result["reward_events"] == 0
    assert result["uncertain_measurements"] == 3
    assert result["attributed_reward_events"] == 0
    assert result["learning_eligible_reward_events"] == 0


def test_v82_abti_accepts_minimum_repetitions_and_shared_validation_seed():
    config = standard_config() | {"benchmark_version": "V8.2b-seed73", "runs": 4,
        "seed": 73, "objective_reward_mode": "learn", "hybrid_config": "V8.1",
        "hybrid_response_mode": "v8.1b-coaching",
        "response_contract_version": "gca-v8.1b-minimal-v1",
        "repeat_seed_policy": "same base seed for every repetition"}
    result = standard_results(config)
    checks = {row["check_id"]: row for row in run_checks([], config=config,
        results=result, references=[])}
    assert checks["B-01"]["status"] == "PASS"


def test_v81b_repeat_reference_is_accepted_as_three_run_control():
    config = standard_config() | {"benchmark_version": "V8.1b-repeat", "runs": 3,
        "hybrid_config": "V8.1", "hybrid_response_mode": "v8.1b-coaching",
        "response_contract_version": "gca-v8.1b-minimal-v1",
        "objective_reward_mode": "disabled",
        "repeat_seed_policy": "same base seed for every repetition"}
    checks = {row["check_id"]: row for row in run_checks([], config=config,
        results=standard_results(config), references=[])}
    assert checks["B-01"]["status"] == "PASS"


def _investigation_fixture(tmp_path, monkeypatch):
    monkeypatch.setattr(analysis, "ROOT", tmp_path.resolve())
    for relative in ("AGENTS.md", "docs/design/GCA-reference-design-v0.2.md",
                     "docs/design/functional-mapping.md", "tools/abti/analysis.py",
                     "gca/gga_benchmark.py", "harnesses/hybrid.py"):
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("source", encoding="utf-8")
    root = tmp_path / "data/experiments/V8/sample-run"
    root.mkdir(parents=True)
    (root / "config.json").write_text("{}", encoding="utf-8")
    (root / "results.json").write_text("{}", encoding="utf-8")
    traces = {}
    for game in OFFICIAL_GAME_ORDER:
        episode = root / "episodes" / f"sample_r01_{game}"
        (episode / "screenshots").mkdir(parents=True)
        (episode / "screenshots/observation.png").write_bytes(b"png")
        event_id = f"event-{game}"
        (episode / "trace.jsonl").write_text(json.dumps({"event_id": event_id})+"\n", encoding="utf-8")
        for name in ("observations.jsonl", "inputs.jsonl", "model_requests.jsonl",
                     "model_responses.jsonl", "video.webm"):
            (episode / name).write_bytes(b"evidence")
        traces[game] = episode / "trace.jsonl"
    data = {
        "artifact_directory": str(root), "configuration_validity": "valid",
        "benchmark": {"config": standard_config(), "status": "complete", "aggregate_score": 0.1,
            "scoring_coverage": {"scored": 4, "total": 4}, "metrics": {}, "games": {}},
        "checks": [], "references": [], "trace_summary": {"episodes": 4, "events": 4},
        "per_game": {game: {"episode_id": f"sample_r01_{game}", "score_progression": [],
            "action_distribution": {}, "benchmark_metrics": {}} for game in OFFICIAL_GAME_ORDER},
    }
    response = {"status": "complete", "inspected_games": list(OFFICIAL_GAME_ORDER),
        "evidence_limitations": [], "failure_reason": None,
        "evidence_references": [{"game_id": game, "artifact_path": str(path),
            "event_id": f"event-{game}", "evidence": "trace event inspected"}
            for game, path in traces.items()],
        "trace_analysis": "confirmed event-linked findings", "improvements": "testable fixes",
        "quality_notes": "All games inspected with event references."}
    return root, data, response


def test_codex_investigation_complete_requires_verified_artifacts(tmp_path, monkeypatch):
    root, data, response = _investigation_fixture(tmp_path, monkeypatch)
    assert analysis._investigation_access(root, [], list(OFFICIAL_GAME_ORDER))["status"] == "available"
    result = analysis._investigation_result(response,
        access={"status": "available", "sandbox": {"status": "available"}},
        duration_s=2.0, token_usage={"input_tokens": 10}, artifact_root=root,
        reference_roots=[], games=list(OFFICIAL_GAME_ORDER))
    assert result["status"] == "complete"
    assert result["inspected_games"] == list(OFFICIAL_GAME_ORDER)
    assert len(result["evidence_references"]) == 4


def test_codex_investigate_runs_readonly_with_absolute_context_and_structured_result(tmp_path, monkeypatch):
    root, data, response = _investigation_fixture(tmp_path, monkeypatch)
    data["references"] = [{"compatible": True, "classification": "controlled_comparison"}]
    calls = []

    class SuccessfulSession:
        def __init__(self, **kwargs):
            calls.append(("init", kwargs))
        def readonly_sandbox_preflight(self):
            return {"status": "available", "read_only": True, "network_isolated": True}
        def turn(self, prompt, schema, *, sandbox):
            calls.append(("turn", prompt, schema, sandbox))
            return response

    monkeypatch.setattr(analysis, "CodexSession", SuccessfulSession)
    monkeypatch.setattr(analysis, "logged_usage", lambda _: {"input_tokens": 12, "output_tokens": 8})
    result = analysis._investigate(data, "gpt-6-luna", "medium", 30,
                                   artifact_root=root, references=[])
    turn = next(item for item in calls if item[0] == "turn")
    assert result["status"] == "complete"
    assert result["artifact_access"]["sandbox"]["read_only"] is True
    assert result["duration_s"] >= 0
    assert result["token_usage"]["input_tokens"] == 12
    assert str(root.resolve()) in turn[1]
    assert "compatible reference is a controlled comparison" in turn[1]
    assert turn[3] == "read-only"


def test_codex_investigation_sandbox_failure_is_explicit_and_skips_model(tmp_path, monkeypatch):
    root, data, _ = _investigation_fixture(tmp_path, monkeypatch)
    class BlockedSession:
        def __init__(self, **kwargs): pass
        def readonly_sandbox_preflight(self):
            return {"status": "unavailable", "error": "bwrap: loopback: Failed RTM_NEWADDR"}
        def turn(self, *args, **kwargs):
            raise AssertionError("Codex must not start after a failed access probe")
    monkeypatch.setattr(analysis, "CodexSession", BlockedSession)
    result = analysis._investigate(data, "gpt-6-luna", "medium", 10,
                                   artifact_root=root, references=[])
    assert result["status"] == "failed"
    assert result["artifact_access"]["status"] == "blocked"
    assert "RTM_NEWADDR" in result["failure_reason"]
    assert result["inspected_games"] == []
    assert result["token_usage"] is None


def test_codex_investigation_partial_status_records_coverage_and_limits(tmp_path, monkeypatch):
    root, _, response = _investigation_fixture(tmp_path, monkeypatch)
    response["status"] = "limited"
    response["inspected_games"] = [OFFICIAL_GAME_ORDER[0]]
    response["evidence_references"] = response["evidence_references"][:1]
    response["evidence_limitations"] = ["Only one game trace was inspected."]
    result = analysis._investigation_result(response,
        access={"status": "available", "sandbox": {"status": "available"}},
        duration_s=3.0, token_usage={"output_tokens": 5}, artifact_root=root,
        reference_roots=[], games=list(OFFICIAL_GAME_ORDER))
    assert result["status"] == "limited"
    assert result["inspected_games"] == [OFFICIAL_GAME_ORDER[0]]
    assert result["evidence_limitations"]
    assert len(result["evidence_references"]) == 1


def test_standard_configuration_and_scores_pass():
    result=standard_results()
    rows=run_checks({},config=result["config"],results=result,references=[],malformed=[])
    assert len(rows)==51
    assert {r["check_id"]:r["status"] for r in rows}["B-01"]=="PASS"
    assert {r["check_id"]:r["status"] for r in rows}["B-02"]=="PASS"
    assert {r["check_id"]:r["status"] for r in rows}["B-03"]=="PASS"


def test_strategic_startup_and_guidance_progress_checks():
    from tools.abti.checks import _strategic_effectiveness_checks, DEFAULT_THRESHOLDS
    def event(seq, kind, t, payload=None):
        return {"sequence": seq, "event_type": kind, "timestamp_monotonic": t,
            "elapsed_gameplay_s": t - 100, "game_id": "asteroid_capitalist",
            "episode_id": "ep-1", "event_id": f"e{seq}",
            "correlations": {"request_id": "req-1"}, "payload": payload or {}}
    events = [
        event(1, "observation.available", 100.0, {"observation_id": "obs-0"}),
        event(2, "objective.provisional", 100.01, {"available_before_decision": True,
            "first_observation_id": "obs-0"}),
        event(3, "capability.request_routed", 100.2, {"request_type": "objective_understanding"}),
        event(4, "agent.decision", 100.3),
        event(5, "objective.initialized", 110.0, {"latency_s": 10.0}),
        event(6, "strategy.state_modified", 115.0, {"component": "tactical_guidance"}),
        event(7, "strategy.guidance_influence", 115.0, {"applicable": True,
            "candidate_scores_modified": True}),
        event(8, "learning.objective_reward", 120.0, {"classification": "beneficial",
            "attributed_execution_ids": ["dispatch-1"]}),
    ]
    result = {row["check_id"]: row for row in
        _strategic_effectiveness_checks(events, DEFAULT_THRESHOLDS)}
    assert result["E-05"]["status"] == "PASS"
    assert result["E-06"]["status"] == "PASS"
    assert "no causal claim" in result["E-06"]["observed"]["interpretation"]


def test_e05_reports_correlated_initialization_stages_and_late_objective():
    from tools.abti.checks import _strategic_effectiveness_checks, DEFAULT_THRESHOLDS

    def event(seq, kind, t, payload=None, request_id="req-1"):
        return {"sequence": seq, "event_type": kind, "timestamp_monotonic": t,
            "elapsed_gameplay_s": t - 100, "game_id": "blarglike", "episode_id": "ep-1",
            "event_id": f"e{seq}", "correlations": {"request_id": request_id},
            "payload": payload or {}}

    rows = [
        event(1, "observation.available", 100.0, {"observation_id": "obs-0"}),
        event(2, "objective.provisional", 100.01, {"available_before_decision": True,
            "first_observation_id": "obs-0"}),
        event(3, "capability.request_routed", 100.4, {"request_type": "objective_understanding",
            "eligible_wait_s": 9.6}),
        event(4, "model.request.created", 100.41, {"context_assembly_s": 0.001}),
        event(5, "model.response", 125.61, {"request_type": "objective_understanding",
            "latency_s": 25.2}),
        event(6, "capability.objective_validation_completed", 125.68,
            {"valid_objective": True, "validation_latency_s": 0.07,
             "validation_completed_at_monotonic_s": 125.68}),
        event(7, "objective.initialized", 125.69, {"latency_s": 25.69,
            "stage_timings_s": {"scheduling_s": 0.4, "inference_s": 25.2,
                "validation_s": 0.07, "commit_s": 0.01}}),
    ]

    result = {row["check_id"]: row for row in _strategic_effectiveness_checks(
        rows, DEFAULT_THRESHOLDS)}["E-05"]

    episode = result["observed"]["episodes"]["ep-1"]
    assert result["status"] == "WARNING"
    assert episode["initialization_outcome"] == "late"
    assert episode["stage_timings_s"]["scheduling_s"] == 0.4
    assert episode["stage_timings_s"]["inference_s"] == 25.2
    assert episode["stage_timings_s"]["validation_s"] == 0.07
    assert episode["stage_timings_s"]["commit_s"] == 0.01


@pytest.mark.parametrize(("tail", "expected"), [
    ([], "missing_request"),
    (["failed"], "failed"),
    (["rejected"], "rejected"),
    (["incomplete"], "incomplete"),
])
def test_e05_classifies_missing_failed_rejected_and_incomplete_objectives(tail, expected):
    from tools.abti.checks import _strategic_effectiveness_checks, DEFAULT_THRESHOLDS

    rows = [{"sequence": 1, "event_type": "observation.available",
        "timestamp_monotonic": 100.0, "episode_id": "ep-1", "game_id": "blarglike",
        "event_id": "obs", "payload": {"observation_id": "obs-0"}}]
    rows.append({"sequence": 2, "event_type": "objective.provisional",
        "timestamp_monotonic": 100.01, "episode_id": "ep-1", "game_id": "blarglike",
        "event_id": "provisional", "payload": {"available_before_decision": True}})
    events_by_kind = {
        "failed": [("capability.request_routed", {"request_type": "objective_understanding"}),
                   ("model.response", {"request_type": "objective_understanding",
                       "state": "failed", "error": "provider unavailable"})],
        "rejected": [("capability.request_routed", {"request_type": "objective_understanding"}),
                     ("model.response", {"request_type": "objective_understanding",
                         "state": "completed"}),
                     ("capability.validation_failed", {"capability": "objective_model",
                         "reason": "missing primary objective"})],
        "incomplete": [("capability.request_routed", {"request_type": "objective_understanding"}),
                       ("model.response", {"request_type": "objective_understanding",
                           "state": "completed"})],
    }
    for index, (kind, payload) in enumerate(events_by_kind.get(tail[0], ()), 3) if tail else ():
        rows.append({"sequence": index, "event_type": kind, "timestamp_monotonic": 100 + index,
            "episode_id": "ep-1", "game_id": "blarglike", "event_id": f"e{index}",
            "correlations": {"request_id": "req-1"}, "payload": payload})

    result = {row["check_id"]: row for row in _strategic_effectiveness_checks(
        rows, DEFAULT_THRESHOLDS)}["E-05"]

    assert result["observed"]["episodes"]["ep-1"]["initialization_outcome"] == expected
    assert result["status"] == "WARNING"


def test_strategic_startup_groups_runtime_and_evaluator_episode_ids_by_artifact():
    from tools.abti.checks import (_all_events, _strategic_effectiveness_checks,
        DEFAULT_THRESHOLDS)

    artifact_episode = "run_r01_01_off_line"
    runtime_episode = "gga-1:off_line"
    events_by_artifact = {artifact_episode: [
        {"sequence": 1, "event_type": "observation.available",
         "episode_id": runtime_episode, "timestamp_monotonic": 100.0,
         "payload": {"observation_id": "obs-1"}},
        {"sequence": 2, "event_type": "objective.provisional",
         "episode_id": runtime_episode, "timestamp_monotonic": 100.1,
         "payload": {"available_before_decision": True,
                     "first_observation_id": "obs-1"}},
        {"sequence": 3, "event_type": "agent.decision",
         "episode_id": runtime_episode, "timestamp_monotonic": 100.2,
         "payload": {}},
        {"sequence": 4, "event_type": "evaluator.score",
         "episode_id": artifact_episode, "timestamp_monotonic": 100.3,
         "payload": {"score": 1}},
    ]}

    flat = _all_events(events_by_artifact)
    result = {row["check_id"]: row for row in
        _strategic_effectiveness_checks(flat, DEFAULT_THRESHOLDS)}
    episodes = result["E-05"]["observed"]["episodes"]
    assert list(episodes) == [artifact_episode]
    assert episodes[artifact_episode]["first_observation_id"] == "obs-1"


@pytest.mark.parametrize("duration", [600, 137])
def test_abti_accepts_recorded_positive_duration_override(duration):
    config = standard_config() | {"duration_s_per_game": duration,
        "duration_override_s": duration}
    checks = run_checks([], config=config, results=standard_results(config),
        references=[], malformed=[])
    assert next(row for row in checks if row["check_id"] == "B-01")["status"] == "PASS"


def test_abti_rejects_unrecorded_nonstandard_duration():
    config = standard_config() | {"duration_s_per_game": 137}
    checks = run_checks([], config=config, results=standard_results(config),
        references=[], malformed=[])
    check = next(row for row in checks if row["check_id"] == "B-01")
    assert check["status"] == "FAIL"
    assert any(row["field"] == "duration_s_per_game" for row in check["observed"])


def test_reference_comparison_records_and_distinguishes_duration(tmp_path):
    current_config = standard_config() | {"duration_s_per_game": 600,
        "duration_override_s": 600}
    current_results = standard_results(current_config)
    reference = tmp_path / "V8.4" / "old-run"
    reference.mkdir(parents=True)
    old = standard_results(standard_config() | {"benchmark_version": "V8.4"})
    (reference / "results.json").write_text(json.dumps(old), encoding="utf-8")
    rows = analysis._reference_info(current_results, current_config, [reference])
    assert rows[0]["current_duration_s_per_game"] == 600
    assert rows[0]["reference_duration_s_per_game"] == 300
    assert rows[0]["compatible"] is False
    assert rows[0]["classification"] == "historical_context"


def test_v71_profile_mismatch_remains_configuration_invalid():
    config=standard_config() | {"benchmark_version":"V7.1","hybrid_config":"V7.1",
        "hybrid_response_mode":"strategic","response_contract_version":None,"model_thinking":"medium"}
    result=standard_results(config)
    row=next(r for r in run_checks({},config=config,results=result,references=[],malformed=[]) if r["check_id"]=="B-01")
    assert row["status"]=="FAIL"
    assert any(m["field"]=="hybrid_response_mode" for m in row["observed"])


def test_corrected_v80_alias_profile_is_valid():
    config = standard_config() | {"benchmark_version": "V8.0-corrected",
        "hybrid_config": "V8.0", "hybrid_response_mode": "v8.0-coaching",
        "response_contract_version": "gca-v8.0-objectives-v2",
        "model_thinking": "medium"}
    checks = run_checks([], config=config, results=standard_results(config), references=[], malformed=[])
    assert next(check for check in checks if check["check_id"] == "B-01")["status"] == "PASS"


def test_coverage_and_normalization_mismatch_are_failures():
    result=standard_results()
    result["runs"][0]["games"][0]["normalized_score"]=0.8
    result["runs"][0]["games"]=result["runs"][0]["games"][:-1]
    rows=run_checks({},config=result["config"],results=result,references=[],malformed=[])
    assert next(r for r in rows if r["check_id"]=="B-02")["status"]=="FAIL"
    assert next(r for r in rows if r["check_id"]=="B-03")["status"]=="FAIL"


def test_reference_incompatibility_is_not_misclassified_as_failure():
    refs=[{"reference_label":"old","compatible":False,"expected_compatible":False,"classification":"historical_context"}]
    rows=run_checks({},config=standard_config(),results=standard_results(),references=refs,malformed=[])
    assert next(r for r in rows if r["check_id"]=="B-04")["status"]=="PASS"


def test_trace_schema_uniqueness_sequence_and_persistence():
    trace=events(("episode.started",{}),("runtime.trace_metrics",{"dropped":1,"write_errors":0,"writer_terminated":True}))
    rows=run_checks(trace,config=standard_config(),results=standard_results(),references=[],malformed=[])
    assert next(r for r in rows if r["check_id"]=="T-01")["status"]=="PASS"
    assert next(r for r in rows if r["check_id"]=="T-02")["status"]=="PASS"
    assert next(r for r in rows if r["check_id"]=="T-03")["status"]=="FAIL"
    partial = events(("runtime.trace_metrics", {"persistence_status": "in_progress",
        "finalized": False, "flush_complete": False, "dropped": 0,
        "write_errors": 0, "writer_terminated": False}))
    partial_rows = run_checks(partial, config=standard_config(),
        results=standard_results(), references=[], malformed=[])
    assert next(r for r in partial_rows if r["check_id"] == "T-03")["status"] == "WARNING"
    assert next(r for r in partial_rows if r["check_id"] == "T-03")["observed"]["incomplete_count"] == 1
    partial["episode"][0]["payload"]["dropped"] = 1
    dropped_rows = run_checks(partial, config=standard_config(),
        results=standard_results(), references=[], malformed=[])
    assert next(r for r in dropped_rows if r["check_id"] == "T-03")["status"] == "FAIL"
    rows=run_checks({"bad":[{"event_id":"x","sequence":1,"event_type":"x","payload":{}}]},
        config=standard_config(),results=standard_results(),references=[],malformed=["bad:1"])
    assert next(r for r in rows if r["check_id"]=="T-01")["status"]=="FAIL"


def test_runtime_latency_thresholds_and_expected_expiry():
    trace=events(("observation.available",{"screenshot_capture_latency_s":0.8}),
        ("agent.decision",{"decision_latency_s":0.04}),
        ("action.execution",{"observation_to_action_latency_s":0.1}),
        ("episode.ended",{"reason":"duration_expired"}))
    rows=run_checks(trace,config=standard_config(),results=standard_results(),references=[],malformed=[])
    assert next(r for r in rows if r["check_id"]=="R-01")["status"]=="WARNING"
    assert next(r for r in rows if r["check_id"]=="R-02")["status"]=="PASS"
    assert next(r for r in rows if r["check_id"]=="R-03")["status"]=="PASS"
    assert next(r for r in rows if r["check_id"]=="R-05")["status"]=="PASS"


def test_missed_boundaries_action_errors_and_model_parse_failures():
    trace=events(("runtime.missed_decision_boundaries",{"missed":3}),
        ("action.error",{"message":"failed"}),
        ("model.inference_lifecycle",{"request_id":"r1","state":"parsing_failed","reason":"invalid JSON"}))
    rows=run_checks(trace,config=standard_config(),results=standard_results(),references=[],malformed=[])
    status={r["check_id"]:r["status"] for r in rows}
    assert status["R-04"]=="WARNING" and status["R-05"]=="FAIL" and status["R-06"]=="WARNING"
    inference = next(row for row in rows if row["check_id"] == "R-06")
    assert inference["observed"] == {"failed_requests": 0, "parse_failures": 1,
        "submitted_requests": 0, "completed_requests": 0,
        "pending_requests": 0, "actual_timeouts": 0,
        "successful_responses": 0, "valid_empty_requests": 0,
        "valid_empty_actions": 0,
        "in_episode_parse_failures": 1, "post_episode_parse_failures": 0}


def test_missed_boundary_check_exposes_measured_phase_attribution():
    trace = {"episode": [
        {"episode_id": "episode", "game_id": "cavebots", "event_type": "agent.decision",
         "payload": {"observation_id": "episode:1", "decision_started_monotonic_s": 1.0,
             "decision_completed_monotonic_s": 1.4, "hybrid": {"decision_phase_monotonic_s": {
                 "cpu": [1.0, 1.2], "recognition": [1.2, 1.4]}}}},
        {"episode_id": "episode", "game_id": "cavebots", "event_type": "runtime.missed_decision_boundaries",
         "payload": {"missed": 2, "observation_id": "episode:1",
             "scheduled_boundary_monotonic_s": 1.4,
             "first_skipped_deadline_monotonic_s": 1.1}},
    ]}
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=standard_config(), results=standard_results(), references=[])}
    observed = checks["R-04"]["observed"]
    assert observed["attributed_boundaries"] == 2
    assert observed["phase_boundary_overlaps"] == {"cpu": 1, "recognition": 1}


def test_inference_parse_failures_after_episode_duration_are_reported_separately():
    trace = events(("model.response", {"request_id": "late", "state": "completed",
            "latency_s": 8.0}),
        ("model.inference_lifecycle", {"request_id": "late", "state": "parsing_failed",
            "reason": "invalid situation"}))
    # Mark the lifecycle error as post-duration while preserving its request
    # identity and completed transport response.
    trace["episode"][-1]["elapsed_gameplay_s"] = 301.6
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=standard_config(), results=standard_results(), references=[])}
    result = checks["R-06"]
    assert result["status"] == "WARNING"
    assert result["observed"]["in_episode_parse_failures"] == 0
    assert result["observed"]["post_episode_parse_failures"] == 1
    assert "after the configured episode duration" in result["explanation"]


def test_lifecycle_reconciliation_and_input_release():
    trace=events(("proposal.created",{"proposal_id":"p1"}),
        ("proposal.lifecycle",{"proposal_id":"p1","state":"rejected"}),
        ("input.dispatched",{"execution_id":"x1","controller_id":"cpu","event":"keydown","key":"Space"}),
        ("input.dispatched",{"execution_id":"x1","controller_id":"cpu","event":"keyup","key":"Space"}),
        ("runtime.input_cleanup",{"released_keys":["Space"]}))
    rows=run_checks(trace,config=standard_config(),results=standard_results(),references=[],malformed=[])
    assert next(r for r in rows if r["check_id"]=="R-07")["status"]=="PASS"
    assert next(r for r in rows if r["check_id"]=="R-08")["status"]=="PASS"


def test_trace_ingestion_summary_and_report_mirroring(tmp_path, monkeypatch):
    monkeypatch.setattr(analysis,"ROOT",tmp_path)
    root=tmp_path/"data"/"experiments"/"V8"/"sample-run"
    episode=root/"episodes"/"sample-run_r01_off_line"
    episode.mkdir(parents=True)
    result=standard_results()
    (root/"results.json").write_text(json.dumps(result))
    rows=[{"schema_version":1,"sequence":1,"event_id":"s1","event_type":"evaluator.score","game_id":"off_line","episode_id":episode.name,"elapsed_gameplay_s":10,"payload":{"reading":{"value":5},"best":5}},
        {"schema_version":1,"sequence":2,"event_id":"c1","event_type":"cpu.action_selection","game_id":"off_line","episode_id":episode.name,"elapsed_gameplay_s":10.5,"correlations":{"observation_id":"o1","candidate_id":"cpu-a","trial_id":"trial-a"},"payload":{"observation_id":"o1","candidate_id":"cpu-a","trial_id":"trial-a","selected_action":{"action":"press_key","key":"ArrowRight"},"expected_effect":"move toward objective","candidate_scores":[{"candidate_id":"cpu-a","score":0.8}]}},
        {"schema_version":1,"sequence":3,"event_id":"a1","event_type":"action.execution","game_id":"off_line","episode_id":episode.name,"elapsed_gameplay_s":11,"payload":{"action":{"action":"press_key","duration":0.2}}}]
    (episode/"trace.jsonl").write_text("\n".join(json.dumps(r) for r in rows)+"\n")
    calls=[]
    def fake_investigate(data,*args,**kwargs):
        calls.append(kwargs)
        return {"status":"complete","duration_s":2.5,"token_usage":{"input_tokens":20,"output_tokens":4},
            "trace_analysis":"# Trace Analysis\nconfirmed evidence","improvements":"# Improvements\n1. Fix with test.","quality_notes":"Actionable.",
            "classification_freshness":"current","decision_assessments":[]}
    monkeypatch.setattr(analysis.staged,"run",fake_investigate)
    data=analysis.analyse_artifacts(root,references=[])
    assert len(calls)==1 and data["configuration_validity"]=="valid"
    assert data["per_game"]["off_line"]["score_progression"][0]["visibility"]=="evaluator_only"
    for directory in (root/"abti",tmp_path/"abti"/"sample-run"):
        assert {p.name for p in directory.glob("*.md")}=={"abti-summary.md","benchmark-report.md","trace-analysis.md","improvements.md"}
    for name in ("abti-summary.md","benchmark-report.md","trace-analysis.md","improvements.md"):
        assert (root/"abti"/name).read_bytes()==(tmp_path/"abti"/"sample-run"/name).read_bytes()
    summary=(root/"abti"/"abti-summary.md").read_text()
    assert "Effective checklist coverage" in summary and "Aggregate normalized score" in summary
    structured=json.loads((root/"abti"/"analysis.json").read_text())
    assert structured["investigation"]["duration_s"]==2.5
    assert structured["investigation"]["token_usage"]["input_tokens"]==20
    assert structured["investigation"]["classification_freshness"] == "current"
    assert structured["investigation"]["decision_assessments"] == []
    assert structured["component_effectiveness"]["overall"]["components"]["cpu"]["invocation_count"] == 1
    assert structured["component_trace_windows"] == []
    assert set(structured["functional_diagnostics"]["group_definitions"]) == {
        "G1", "G2", "G3", "G4", "G5", "G6"}
    report = (root/"abti"/"trace-analysis.md").read_text()
    assert "confirmed evidence" in report
    assert "Original 100-check coverage" in report
    assert "Component Contribution and Decision Effectiveness" in report
    assert "CPU" in report and "30-second timeline" in report
    assert "Chronological G1-G6 functional evolution" in report
    assert "Functional diagnostics (G1-G6)" in summary
    assert len(structured["original_checklist_coverage"]) == 100
    assert any(row["check_id"] == "F2-02" for row in structured["checks"])
    # Older saved analyses persist structured issue findings without the
    # narrative fields returned by current staged investigations.
    analysis._write_reports(root, data, {"status": "complete", "issues": [{
        "issue_id": "legacy", "summary": "saved finding"}], "issue_count": 1,
        "actionable_improvement_count": 1}, report_label="legacy-investigation")
    legacy_trace = (root / "abti" / "legacy-investigation" / "trace-analysis.md").read_text()
    assert "no narrative trace analysis" in legacy_trace


def test_report_publication_mirrors_markdown_and_raw_evidence(tmp_path, monkeypatch):
    monkeypatch.setattr(analysis, "ROOT", tmp_path / "repository")
    root = tmp_path / "data" / "experiments" / "V8.8.3" / "raw-run"
    root.mkdir(parents=True)
    source_files = {"config.json": b'{"precision":0.123456789}\n',
        "results.json": b'{"score":0.123456789012345}\n'}
    for name, content in source_files.items():
        (root / name).write_bytes(content)
    episode_payloads = {}
    for episode_id in ("raw-run_r01_asteroid", "raw-run_r01_off_line"):
        episode = root / "episodes" / episode_id
        episode.mkdir(parents=True)
        episode_payloads[episode_id] = {
            "trace.jsonl": (f'{{"event_id":"{episode_id}:evt","sequence":1}}\n').encode(),
            "trace_metrics.json": b'{"enqueue_s":0.000123456789}\n'}
        for name, content in episode_payloads[episode_id].items():
            (episode / name).write_bytes(content)

    def report_data():
        return {"benchmark": {"config": {"run_id": "raw-run", "benchmark_version": "V8.8.3",
                "games": [], "duration_s_per_game": 300, "runs": 1, "seed": 67},
            "games": {}, "metrics": {}, "aggregate_score": None, "scoring_coverage": None},
            "configuration_validity": "valid", "checks": [], "trace_summary": {},
            "per_game": {}, "references": [], "score_distributions": {}}

    investigation = {"status": "failed", "failure_reason": "test fixture", "issues": []}
    historical_reports = tmp_path / "repository" / "abti" / "raw-run"
    historical_reports.mkdir(parents=True)
    (historical_reports / "benchmark-report.md").write_text("historical default report")
    (historical_reports / "proposed-issue-register-updates.json").write_text("historical proposal")
    analysis._write_reports(root, report_data(), investigation, report_label="revision-a")
    published = tmp_path / "repository" / "abti" / "raw-run"
    for name, content in source_files.items():
        assert (root / name).read_bytes() == content
    for episode_id, files in episode_payloads.items():
        for name, content in files.items():
            assert (root / "episodes" / episode_id / name).read_bytes() == content
    assert (published / "benchmark-report.md").read_text() == "historical default report"
    assert (published / "revision-a" / "benchmark-report.md").is_file()
    assert (published / "config.json").read_bytes() == source_files["config.json"]
    assert (published / "results.json").read_bytes() == source_files["results.json"]
    manifest = json.loads((published / "raw-evidence-manifest.json").read_text())
    assert manifest["status"] == "complete"
    for episode_id, files in episode_payloads.items():
        for name, content in files.items():
            assert (published / "episodes" / episode_id / name).read_bytes() == content
    assert (published / "proposed-issue-register-updates.json").read_text() == "historical proposal"
    assert (published / "revision-a" / "proposed-issue-register-updates.json").is_file()
    analysis._write_reports(root, report_data(), investigation, report_label="revision-b")
    assert json.loads((published / "raw-evidence-manifest.json").read_text())["status"] == "complete"
    assert (published / "episodes" / "raw-run_r01_off_line" / "trace.jsonl").is_file()
    assert (published / "revision-b" / "benchmark-report.md").exists()


def test_raw_evidence_reports_missing_files_and_blocks_sensitive_content(tmp_path):
    source = tmp_path / "sensitive.json"
    source.write_text(json.dumps({"provider": {"api_key": "hf_" + "x" * 32}}))
    result = analysis._publish_raw_file(source, tmp_path / "published", Path("config.json"))
    assert result["status"] == "blocked_sensitive_content"
    assert result["findings"][0]["kind"] == "credential_field_value"
    assert "x" * 20 not in json.dumps(result)
    assert not (tmp_path / "published" / "config.json").exists()

    run = tmp_path / "run"
    (run / "episodes" / "episode-1").mkdir(parents=True)
    (run / "config.json").write_text("{}")
    (run / "results.json").write_text("{}")
    manifest = analysis._publish_raw_evidence(run, "run", tmp_path / "published-run")
    assert manifest["status"] == "incomplete"
    missing = {row["source"] for row in manifest["missing_evidence"]}
    assert "episodes/episode-1/trace.jsonl" in missing
    assert "episodes/episode-1/trace_metrics.json" in missing


def test_sensitive_scanner_accepts_flags_and_redactions_but_finds_nested_values():
    safe = {"api_key": "", "password": None, "access_token": False,
        "private_key": "<redacted>", "credentials": {"token": "${MODEL_TOKEN}"}}
    assert analysis._scan_sensitive_value(safe) == []
    secret = "never-print-this-secret"
    findings = analysis._scan_sensitive_value({"auth": {"credential": {"value": secret}},
        "notes": f"Bearer {'x' * 28}; api_key={secret}"})
    assert {row["location"] for row in findings} == {"$.auth.credential.value", "$.notes"}
    assert {row["kind"] for row in findings} == {
        "credential_field_value", "credential_pattern", "credential_text_assignment"}
    assert secret not in json.dumps(findings)


def test_artifact_reader_supports_gzip_multipart_and_reports_corruption(tmp_path):
    import gzip

    source = tmp_path / "source.jsonl"
    payload = b'{"event_id":"a"}\n{"event_id":"b"}\n'
    source.write_bytes(payload)
    single_root = tmp_path / "single"
    single = analysis._publish_raw_file(source, single_root, Path("trace.jsonl"),
        compress_threshold_bytes=0)
    manifest = {"status": "complete", "files": [single]}
    (single_root / "raw-evidence-manifest.json").write_text(json.dumps(manifest))
    rows, bad = analysis._read_jsonl(single_root / "trace.jsonl")
    assert [row["event_id"] for row in rows] == ["a", "b"] and bad == []

    multipart_root = tmp_path / "multipart"
    multipart = analysis._publish_raw_file(source, multipart_root, Path("trace.jsonl"),
        max_file_bytes=10, compress_threshold_bytes=0)
    assert len(multipart["published_files"]) > 1
    (multipart_root / "raw-evidence-manifest.json").write_text(
        json.dumps({"status": "complete", "files": [multipart]}))
    rows, bad = analysis._read_jsonl(multipart_root / "trace.jsonl")
    assert [row["event_id"] for row in rows] == ["a", "b"] and bad == []

    part_path = multipart_root / multipart["published_files"][0]
    part_path.write_bytes(b"corrupt")
    rows, bad = analysis._read_jsonl(multipart_root / "trace.jsonl")
    assert rows == [] and bad and "corrupt" in bad[0]


def test_compressed_evidence_is_shared_by_investigation_access_and_references(tmp_path, monkeypatch):
    repository = tmp_path / "repo"
    monkeypatch.setattr(analysis, "ROOT", repository)
    for name in ("AGENTS.md", "docs/design/GCA-reference-design-v0.2.md",
                 "docs/design/functional-mapping.md", "tools/abti/analysis.py",
                 "gca/gga_benchmark.py", "harnesses/hybrid.py"):
        path = repository / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("fixture")
    root = repository / "abti" / "compressed-run"
    root.mkdir(parents=True)
    files = []
    for name, payload in (("config.json", json.dumps({"artifact_profile": "lean"}).encode()),
                          ("results.json", b'{"aggregate_score":0.4}')):
        source = tmp_path / name
        source.write_bytes(payload)
        files.append(analysis._publish_raw_file(source, root, Path(name), compress_threshold_bytes=0))
    event_id = "compressed-event"
    trace_source = tmp_path / "trace.jsonl"
    trace_source.write_text(json.dumps({"event_id": event_id, "sequence": 1}) + "\n")
    metric_source = tmp_path / "trace_metrics.json"
    metric_source.write_text('{"ok":true}')
    trace_refs = []
    for game in ("asteroid_capitalist", "blarglike", "cavebots", "off_line"):
        episode_id = f"compressed-run_r01_{game}"
        trace_rel = Path("episodes") / episode_id / "trace.jsonl"
        metric_rel = Path("episodes") / episode_id / "trace_metrics.json"
        files.extend((analysis._publish_raw_file(trace_source, root, trace_rel, compress_threshold_bytes=0),
                      analysis._publish_raw_file(metric_source, root, metric_rel, compress_threshold_bytes=0)))
        if game == "off_line":
            trace_refs.append({"game_id": game,
                "artifact_path": str((root / trace_rel).resolve()), "event_id": event_id,
                "evidence": "compressed trace fixture"})
    (root / "raw-evidence-manifest.json").write_text(json.dumps({"status": "complete", "files": files}))

    access = analysis._investigation_access(root, [], list(OFFICIAL_GAME_ORDER))
    verified = analysis._verified_evidence_references(trace_refs, artifact_root=root,
        reference_roots=[], games=list(OFFICIAL_GAME_ORDER))

    assert access["status"] == "available"
    assert len(verified) == 1 and verified[0]["event_id"] == event_id


def _write_publish_run(root, *, benchmark_status="partial", trace_suffix="a"):
    root.mkdir(parents=True, exist_ok=True)
    (root / "config.json").write_text(json.dumps({"run_id": root.name,
        "benchmark_version": "V8.8.5", "games": ["off_line"]}))
    (root / "results.json").write_text(json.dumps({"status": benchmark_status,
        "config": {"run_id": root.name, "benchmark_version": "V8.8.5"}}))
    episode = root / "episodes" / f"{root.name}_r01_off_line"
    episode.mkdir(parents=True, exist_ok=True)
    (episode / "trace.jsonl").write_text(json.dumps({"event_id": trace_suffix}) + "\n")
    (episode / "trace_metrics.json").write_text(json.dumps({"flush": trace_suffix}))


def test_publication_is_atomic_and_partial_run_can_become_complete(tmp_path, monkeypatch):
    repository = tmp_path / "repo"
    monkeypatch.setattr(analysis, "ROOT", repository)
    root = repository / "data" / "experiments" / "V8.8.5" / "atomic-run"
    destination = repository / "abti" / "atomic-run"
    _write_publish_run(root, benchmark_status="partial", trace_suffix="before")
    first = analysis._publish_raw_evidence(root, "atomic-run", destination)
    assert first["status"] == "complete"
    assert first["benchmark_completeness"] == "partial"
    old_manifest = (destination / "raw-evidence-manifest.json").read_bytes()
    old_result = (destination / "results.json").read_bytes()

    _write_publish_run(root, benchmark_status="partial", trace_suffix="interrupted")
    original = analysis._publish_raw_file
    def interrupt(source, stage, relative, **kwargs):
        if relative.name == "results.json":
            raise OSError("simulated interruption")
        return original(source, stage, relative, **kwargs)
    monkeypatch.setattr(analysis, "_publish_raw_file", interrupt)
    failed = analysis._publish_raw_evidence(root, "atomic-run", destination)
    assert failed["status"] == "incomplete"
    assert failed["publication_error"]
    assert (destination / "raw-evidence-manifest.json").read_bytes() == old_manifest
    assert (destination / "results.json").read_bytes() == old_result

    monkeypatch.setattr(analysis, "_publish_raw_file", original)
    _write_publish_run(root, benchmark_status="complete", trace_suffix="after")
    updated = analysis._publish_raw_evidence(root, "atomic-run", destination)
    assert updated["status"] == "complete"
    assert updated["benchmark_completeness"] == "complete"
    assert (destination / "episodes" / f"{root.name}_r01_off_line" / "trace.jsonl.gz").exists() is False
    trace_path = destination / "episodes" / f"{root.name}_r01_off_line" / "trace.jsonl"
    assert json.loads(trace_path.read_text()) == {"event_id": "after"}
    assert any(row["sha256"] == analysis._sha256_file(root / "episodes" / f"{root.name}_r01_off_line" / "trace.jsonl")
        for row in updated["files"] if row["source"].endswith("trace.jsonl"))


def test_interrupted_publication_transaction_restores_previous_set(tmp_path):
    destination = tmp_path / "abti" / "run"
    destination.mkdir(parents=True)
    original = b'{"score":1}\n'
    (destination / "results.json").write_bytes(original)
    (destination / "raw-evidence-manifest.json").write_text('{"status":"old"}\n')
    transaction = tmp_path / "abti" / ".run.transaction-interrupted"
    (transaction / "backup").mkdir(parents=True)
    (transaction / "backup" / "results.json").write_bytes(original)
    (transaction / "backup" / "raw-evidence-manifest.json").write_bytes(
        (destination / "raw-evidence-manifest.json").read_bytes())
    (transaction / "journal.json").write_text(json.dumps({
        "touched_paths": ["results.json", "raw-evidence-manifest.json"],
        "existing_paths": ["results.json", "raw-evidence-manifest.json"],
        "new_manifest_sha256": "not-the-current-manifest"}))
    (destination / "results.json").write_bytes(b'{"score":2}\n')

    analysis._recover_publications(destination)

    assert (destination / "results.json").read_bytes() == original
    assert json.loads((destination / "raw-evidence-manifest.json").read_text()) == {"status": "old"}
    assert not transaction.exists()


def test_incomplete_run_publication_is_reported_and_duplicate_run_ids_are_separated(tmp_path, monkeypatch):
    repository = tmp_path / "repo"
    monkeypatch.setattr(analysis, "ROOT", repository)
    first = repository / "data" / "V8.6" / "same-id"
    second = repository / "data" / "V8.6.1" / "same-id"
    for source, version in ((first, "V8.6"), (second, "V8.6.1")):
        source.mkdir(parents=True)
        (source / "config.json").write_text(json.dumps({"run_id": "same-id", "benchmark_version": version}))
        (source / "results.json").write_text("{}")
    first_dir = analysis._git_run_directory("same-id", first, json.loads((first / "config.json").read_text()))
    assert first_dir == repository / "abti" / "same-id"
    analysis._publish_raw_evidence(first, "same-id", first_dir)
    second_dir = analysis._git_run_directory("same-id", second, json.loads((second / "config.json").read_text()))
    assert second_dir == repository / "abti" / "same-id--V8.6.1"

    # Incomplete attempts still publish whatever is present and enumerate missing evidence.
    manifest = analysis._publish_raw_evidence(second, "same-id", second_dir)
    assert manifest["status"] == "incomplete"
    assert (second_dir / "config.json").is_file()
    assert (second_dir / "results.json").is_file()
    assert {row["source"] for row in manifest["missing_evidence"]} == {"episodes/"}
    data = {"benchmark": {"config": json.loads((second / "config.json").read_text()),
            "games": {}, "metrics": {}, "aggregate_score": None, "scoring_coverage": None},
        "configuration_validity": "invalid", "checks": [], "trace_summary": {},
        "per_game": {}, "references": [], "score_distributions": {}}
    analysis._write_reports(second, data, {"status": "failed", "failure_reason": "incomplete", "issues": []})
    report = (second_dir / "benchmark-report.md").read_text()
    assert "Raw evidence publication: `incomplete`" in report
    assert json.loads((second_dir / "raw-evidence-manifest.json").read_text())["status"] == "incomplete"


def test_oversized_raw_evidence_is_losslessly_compressed_or_chunked(tmp_path):
    source = tmp_path / "trace.jsonl"
    source.write_bytes((b'{"event":"repeat"}\n' * 2000) + bytes(range(256)) * 4)
    destination = tmp_path / "published"
    result = analysis._publish_raw_file(source, destination, Path("trace.jsonl"),
        max_file_bytes=256)
    assert result["status"] == "published"
    parts = [destination / name for name in result["published_files"]]
    assert parts and all(part.stat().st_size <= 256 for part in parts)
    recovered = tmp_path / "recovered"
    import gzip
    compressed = tmp_path / "joined.gz"
    with compressed.open("wb") as output:
        for part in parts:
            output.write(part.read_bytes())
    with gzip.open(compressed, "rb") as stream, recovered.open("wb") as output:
        output.write(stream.read())
    assert recovered.read_bytes() == source.read_bytes()


def test_abti_score_distributions_preserve_per_game_repetition_statistics():
    result = standard_results()
    second = json.loads(json.dumps(result["runs"][0]))
    second["aggregate_score"] = .35
    for game in second["games"]:
        game["normalized_score"] = min(1.0, game["normalized_score"] + .1)
        game["raw_score"] += 10
    result["runs"].append(second)
    distribution = analysis._score_distributions(result)
    assert distribution["Aggregate"]["normalized"] == {
        "n": 2, "mean": (result["runs"][0]["aggregate_score"] + .35) / 2,
            "median": (result["runs"][0]["aggregate_score"] + .35) / 2,
        "min": min(result["runs"][0]["aggregate_score"], .35), "max": .35,
            "stdev": abs(.35 - result["runs"][0]["aggregate_score"]) / 2**.5}
    assert distribution["off_line"]["normalized_score"]["n"] == 2


def test_b03_accepts_historical_six_decimal_aggregate_only():
    result = standard_results()
    result["aggregate_score"] = round(result["aggregate_score"], 6)
    rows = run_checks({}, config=result["config"], results=result, references=[])
    assert next(row for row in rows if row["check_id"] == "B-03")["status"] == "PASS"
    result["aggregate_score"] += 0.000002
    rows = run_checks({}, config=result["config"], results=result, references=[])
    assert next(row for row in rows if row["check_id"] == "B-03")["status"] == "FAIL"


def test_f1_objective_check_applies_to_v81b_when_reward_mode_is_coach():
    config = standard_config() | {"hybrid_response_mode": "v8.1b-coaching",
        "objective_reward_mode": "coach"}
    result = standard_results(config)
    checks = {row["check_id"]: row for row in run_checks(events(
        ("agent.decision", {"observation_id": "episode:0"})), config=config,
        results=result, references=[])}
    assert checks["F1-01"]["status"] == "FAIL"


def test_abti_benchmark_report_includes_artifacts_tactical_and_request_counts():
    data = {"configuration_validity": "valid", "references": [], "score_distributions": {},
        "per_game": {"off_line": {"strategic_request_types": {"objective_understanding": 1},
            "strategic_request_outcomes": {"objective_understanding": {"completed": 1}}}},
        "benchmark": {"config": {"benchmark_version": "V8.8.3", "tactical_vlm": {
                "enabled": True, "server_ownership": "managed_local",
                "warmup": {"status": "complete"}, "model": "Qwen/Qwen3.5-0.8B",
                "backend": "http_chat", "precision": "bfloat16", "thinking": "off",
                "timeout_s": 2.5, "recommendation_ttl_s": 2.0, "response_mode": "structured"}},
            "games": {}, "metrics": {}, "aggregate_score": .1, "scoring_coverage": .25,
            "hybrid_metrics": {"tactical_vlm": {"requests": 1, "valid": 1, "latency_s": {},
                "recommendation_age_s": {}, "accepted": 1, "selected": 1,
                "dispatched": 1, "cpu_agreement": 1,
                "abstention_reasons": {"insufficient_evidence": 1},
                "visual_view_counts": {"overview": 1, "crop": 2},
                "recommendation_events": [{"kind": "action"}],
                "selection_events": [{"changed_cpu_decision": True}],
                "outcome_events": [{"classification": "positive"}],
                "stage_latency_s": {"capture_to_arbitration_s": {
                    "mean": .12, "p95": .18, "p99": .19}}}},
            "artifact_storage": {"total_bytes": 100, "total_mib": .001,
                "bytes_by_category": {"trace": 100}, "instrumentation_overhead_s": .01,
                "instrumentation_overhead_mean_ms_per_decision": .1}}}
    data["benchmark"]["episodes"] = [{"run_id": "run-1", "game_id": "off_line",
        "visual_processing": {
        "capture_fps_mean": 19.4, "preprocessing_throughput_hz_mean": 20.1,
        "visual_worker_throughput_hz": {"entities": 8.2}, "frame_age_mean_s": .03,
        "dropped_frames": 2, "visual_worker_dropped_frames": {}},
        "inference_frequency_hz": {"all_model_requests": .4,
            "strategic_requests": .2, "tactical_submitted": .2, "tactical_successful": .1}}]
    report = analysis._benchmark_report(data)
    for term in ("Qwen/Qwen3.5-0.8B", "Tactical inference", "http_chat", "bfloat16",
                 "timeout=2.5s", "TTL=2.0s", "structured", "objective_understanding", "0.001 MiB", "0.01 s",
                 "19.4", "20.1", "entities", "0.1", "CPU decisions changed",
                 "insufficient_evidence", "capture_to_arbitration_s", "positive"):
        assert term in report


def test_abti_benchmark_report_accepts_legacy_string_warmup_status():
    data = {"configuration_validity": "valid", "references": [], "score_distributions": {},
        "per_game": {}, "benchmark": {"config": {"benchmark_version": "V8.8.8-A",
            "tactical_vlm": {"enabled": False, "server_ownership": "disabled",
                "warmup": "disabled", "model": "Qwen/Qwen3.5-0.8B"}},
            "games": {}, "metrics": {}, "aggregate_score": 0.0, "scoring_coverage": 1.0,
            "hybrid_metrics": {"tactical_vlm": {"requests": 0, "valid": 0,
                "recommendation_events": [], "selection_events": [], "outcome_events": []}}}}
    report = analysis._benchmark_report(data)
    assert "warm-up `disabled`" in report


def test_abti_benchmark_report_uses_full_trace_for_tactical_influence(tmp_path):
    episode = tmp_path / "episodes" / "episode-1"
    episode.mkdir(parents=True)
    (episode / "trace.jsonl").write_text("\n".join((
        json.dumps({"event_type": "tactical.recommendation_selection",
                    "payload": {"changed_cpu_decision": True}}),
        json.dumps({"event_type": "tactical.recommendation_selection",
                    "payload": {"changed_cpu_decision": False}}),
    )) + "\n", encoding="utf-8")
    data = {"artifact_directory": str(tmp_path), "configuration_validity": "valid",
        "references": [], "score_distributions": {}, "per_game": {},
        "benchmark": {"config": {"benchmark_version": "V8.8.8-B", "run_id": "run"},
            "games": {}, "metrics": {}, "aggregate_score": .1,
            "scoring_coverage": 1.0,
            "hybrid_metrics": {"tactical_vlm": {
                "requests": 2, "recommendation_events": [],
                "selection_events": [], "outcome_events": []}}}}
    report = analysis._benchmark_report(data)
    assert "CPU decisions changed by tactical input `1` / `2`" in report


def test_incomplete_reference_is_not_classified_as_controlled_comparison(tmp_path):
    capabilities = {name: True for name in ("entity_discovery", "entity_tracking",
        "dynamic_cpu_candidates", "semantic_learning", "reusable_behaviors",
        "productive_persistence", "mechanics_experiments", "continuous_capture",
        "tactical_vlm")}
    config = {"benchmark_version": "V8.8.3", "run_id": "current", "games": list(OFFICIAL_GAME_ORDER),
        "duration_s_per_game": 300, "runs": 1, "seed": 67, "headless": True,
        "model": "gpt-6-luna", "agent": "hybrid", "hybrid_config": "V8.1",
        "hybrid_response_mode": "v8.1b-coaching",
        "response_contract_version": "gca-v8.1b-minimal-v1",
        "objective_reward_mode": "coach", "backend": "codex_cli",
        "reasoning_effort": "medium", "model_thinking": "medium",
        "repeat_seed_policy": "same base seed for every repetition",
        "capabilities": capabilities, "artifact_profile": "lean",
        "tactical_vlm": {"enabled": True, "warmup": {"status": "complete"}}}
    complete = standard_results(config)
    reference = tmp_path / "reference"
    reference.mkdir()
    incomplete = json.loads(json.dumps(complete))
    incomplete["status"] = "partial"
    incomplete["runs"][0]["games"].pop()
    (reference / "results.json").write_text(json.dumps(incomplete))
    comparison = analysis._reference_info(complete, config, [reference])[0]
    assert not comparison["compatible"]
    assert comparison["classification"] == "incomplete_reference"


@pytest.mark.parametrize("index", [1, 7, 12, 13, 14])
def test_v889_experiment_profile_is_validated_by_abti(index):
    from gca.gga_benchmark import _version_execution_profile
    from tools.abti.checks import _profile_mismatches

    version = f"V8.8.9-E{index:02d}"
    profile = _version_execution_profile(version)
    config = {
        "benchmark_version": version, "games": list(OFFICIAL_GAME_ORDER),
        "duration_s_per_game": 300, "runs": 1, "seed": 67, "headless": True,
        "agent": "hybrid", "model": "gpt-6-luna", "reasoning_effort": "medium",
        "model_thinking": "medium", "backend": "codex_cli", "hybrid_config": "V8.1",
        "hybrid_response_mode": "v8.1b-coaching",
        "response_contract_version": "gca-v8.1b-minimal-v1",
        "objective_reward_mode": profile["objective_reward_mode"],
        "repeat_seed_policy": "same base seed for every repetition", "artifact_profile": "lean",
        "capabilities": profile["capabilities"],
        "tactical_vlm": {
            "enabled": profile["capabilities"]["tactical_vlm"],
            "model": "Qwen/Qwen3.5-0.8B", "precision": "bfloat16", "thinking": "off",
            "response_mode": profile["tactical_response_mode"],
            "adaptive_visual_input": profile["tactical_adaptive_visual_input"],
            "max_image_size": [profile["tactical_max_image"]] * 2,
            "max_visual_crops": profile["tactical_max_visual_crops"],
            "max_output_tokens": profile["tactical_max_output_tokens"],
        },
    }
    assert _profile_mismatches(config) == []
    config["capabilities"] = dict(profile["capabilities"], slow_llm=not profile["capabilities"]["slow_llm"])
    assert any(item["field"] == "capabilities" for item in _profile_mismatches(config))


def test_benchmark_score_check_validates_every_repeated_run_independently():
    config = standard_config() | {"runs": 2}
    result = standard_results(config)
    second = json.loads(json.dumps(result["runs"][0]))
    second["run_id"] = "sample-run_r02"
    result["runs"].append(second)
    rows = run_checks([], config=config, results=result, references=[])
    assert next(row for row in rows if row["check_id"] == "B-03")["status"] == "PASS"
    assert next(row for row in rows if row["check_id"] == "B-02")["status"] == "PASS"
    result["runs"][1]["games"][0]["normalized_score"] += .05
    rows = run_checks([], config=config, results=result, references=[])
    assert next(row for row in rows if row["check_id"] == "B-03")["status"] == "FAIL"


def test_score_distributions_keep_full_precision_and_require_raw_scoring_coverage():
    config = standard_config() | {"runs": 1}
    result = standard_results(config)
    result["status"] = "complete"
    result["runs"] = [{"games": [dict(row, status="complete", score_estimated=False)
        for row in result["runs"][0]["games"]], "aggregate_score": .1234567890123}]
    result["aggregate_score"] = .1234567890123
    distribution = analysis._score_distributions(result)
    assert distribution["Aggregate"]["normalized"]["mean"] == .1234567890123
    assert analysis._results_complete(result, config)
    del result["runs"][0]["games"][0]["raw_score"]
    assert not analysis._results_complete(result, config)


def test_b02_fails_when_one_configured_repetition_is_missing():
    config = standard_config() | {"runs": 2}
    result = standard_results(config)
    checks = {row["check_id"]: row for row in
        run_checks([], config=config, results=result, references=[])}
    assert checks["B-02"]["status"] == "FAIL"
    assert checks["B-02"]["observed"]["missing_runs"] == 1


def test_reference_comparison_uses_all_repeated_episode_scores_and_actual_tactical_operation(tmp_path):
    config = standard_config() | {"runs": 2, "tactical_vlm": {
        "enabled": True, "server_ownership": "external",
        "warmup": {"status": "complete"}}}
    current = standard_results(config)
    second = json.loads(json.dumps(current["runs"][0]))
    second["run_id"] = "current_r02"
    for row in second["games"]:
        row["normalized_score"] = min(1.0, row["normalized_score"] + .1)
    current["runs"].append(second)
    current["hybrid_metrics"] = {"tactical_vlm": {
        "submitted": 3, "requests": 2, "valid": 2, "errors": 1}}
    reference = tmp_path / "reference"
    reference.mkdir()
    old = json.loads(json.dumps(current))
    old["config"] = config | {"benchmark_version": "V8.8.3"}
    old["hybrid_metrics"] = {"tactical_vlm": {
        "submitted": 1, "requests": 1, "valid": 1, "errors": 0}}
    (reference / "results.json").write_text(json.dumps(old))
    comparison = analysis._reference_info(current, config, [reference])[0]
    assert comparison["current_tactical_operational"] is True
    assert comparison["reference_tactical_operational"] is True
    assert comparison["games"]["off_line"]["episode_count_current"] == 2
    assert comparison["games"]["off_line"]["episode_count_reference"] == 2


def test_old_reports_are_archived_before_replacement(tmp_path, monkeypatch):
    monkeypatch.setattr(analysis,"ROOT",tmp_path)
    root=tmp_path/"run"
    out=root/"abti"; out.mkdir(parents=True)
    (out/"abti-summary.md").write_text("old summary")
    (out/"benchmark-report.md").write_text("old benchmark")
    result=standard_results()
    (root/"results.json").write_text(json.dumps(result))
    def fake(data,*args,**kwargs):
        return {"status":"failed","duration_s":1,"token_usage":None,"error":"offline"}
    monkeypatch.setattr(analysis.staged,"run",fake)
    analysis.analyse_artifacts(root,references=[])
    assert (out/"legacy"/"abti-summary.md").read_text()=="old summary"
    assert (out/"legacy"/"benchmark-report.md").read_text()=="old benchmark"
    assert (out/"abti-summary.md").is_file()


def test_g2_compact_summary_reports_player_identity_failure_evidence():
    compact = analysis._functional_group_compact("G2", {
        "player_identity": {"track_id": None},
        "relevant_entities": {},
        "state_transitions": [],
        "player_identity_diagnostics": {
            "observed_snapshots": 20,
            "candidate_observation_count": 12,
            "input_correlated_candidate_count": 9,
            "semantic_claims_accepted": 0,
            "semantic_claims_rejected": 4,
            "semantic_claim_rejection_reasons": {"track_not_present": 3, "scene_mismatch": 1},
        },
    })

    assert "12 candidate samples" in compact
    assert "9 input-correlated" in compact
    assert "0 accepted/4 rejected" in compact
    assert "track_not_present" in compact


def test_benchmark_cli_streams_game_progress_and_captures_logs(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(abti_cli,"ROOT",tmp_path)
    class FakeProcess:
        def __init__(self, command, **kwargs):
            self.stdout = iter(("[1/4] asteroid: completed score=0.1\n",
                                "benchmark diagnostic line\n",
                                "[2/4] blarg: completed score=0.2\n"))
        def wait(self):
            return 0
    def fake_analyse(*args,**kwargs):
        print("Codex progress line\n"*5)
        return {"artifact_directory":str(tmp_path/"data/experiments/V8/smoke"),"configuration_validity":"valid",
            "checks":[{} for _ in range(15)],"investigation":{"status":"complete"}}
    monkeypatch.setattr(abti_cli.subprocess,"Popen",FakeProcess)
    monkeypatch.setattr(abti_cli,"analyse_artifacts",fake_analyse)
    assert abti_cli.main(["benchmark","--version","V8","--run-id","smoke"])==0
    output=capsys.readouterr()
    assert "[1/4] asteroid: completed score=0.1" in output.out
    assert "[2/4] blarg: completed score=0.2" in output.out
    assert "benchmark diagnostic line" not in output.out and "Codex progress line" not in output.out
    assert output.out.count("ABTI complete") == 1
    run=tmp_path/"data/experiments/V8/smoke"
    assert (run/"abti/benchmark.log").read_text().count("[1/4]")==1
    assert "benchmark diagnostic line" in (run/"abti/benchmark.log").read_text()
    assert (run/"abti/investigation.log").read_text().count("Codex progress line")==5


def test_abti_default_and_explicit_current_version_forward_same_single_run_profile(tmp_path, monkeypatch):
    from gca.gga_benchmark import latest_registered_version
    default_version = latest_registered_version("hybrid")
    monkeypatch.setattr(abti_cli, "ROOT", tmp_path)
    commands = []
    class FakeProcess:
        def __init__(self, command, **kwargs):
            commands.append(command)
            self.stdout = iter(())
        def wait(self):
            return 1
    monkeypatch.setattr(abti_cli.subprocess, "Popen", FakeProcess)
    # Exit at the mocked gameplay failure; this test only verifies invocation.
    assert abti_cli.main(["benchmark", "--run-id", "default"]) == 1
    assert abti_cli.main(["benchmark", "--version", default_version, "--runs", "1",
                          "--run-id", "explicit"]) == 1
    def semantic_args(command):
        result = []
        skip = False
        for value in command:
            if skip:
                skip = False
                continue
            if value in {"--output", "--run-id"}:
                skip = True
                continue
            result.append(value)
        return result
    assert semantic_args(commands[0]) == semantic_args(commands[1])
    for command in commands:
        assert command[command.index("--benchmark-version") + 1] == default_version
        assert command[command.index("--runs") + 1] == "1"
        assert command[command.index("--duration-s") + 1] == "300"
        assert command[command.index("--artifact-profile") + 1] == "lean"








def test_abti_gcastarter_defaults_to_codex_backend_and_forwards_explicit_backend(
        tmp_path, monkeypatch):
    monkeypatch.setattr(abti_cli, "ROOT", tmp_path)
    commands = []

    class FakeProcess:
        def __init__(self, command, **kwargs):
            commands.append(command)
            self.stdout = iter(())

        def wait(self):
            return 1

    monkeypatch.setattr(abti_cli.subprocess, "Popen", FakeProcess)
    assert abti_cli.main(["benchmark", "--agent", "gcastarter",
        "--version", "V2.0.14-GCA-Starter", "--games", "off_line",
        "--duration", "60", "--run-id", "gcastarter-backend-smoke"]) == 1

    command = commands[0]
    assert command[command.index("--gcastarter-backend") + 1] == "codex_app_server"
    assert command[command.index("--gamescaling-model") + 1] == "gpt-6-luna"
    assert command[command.index("--games") + 1] == "off_line"
    assert command[command.index("--duration-s") + 1] == "60"


def test_abti_forwards_v4_strategic_cli_settings_to_benchmark(tmp_path, monkeypatch):
    monkeypatch.setattr(abti_cli, "ROOT", tmp_path)
    commands = []

    class FakeProcess:
        def __init__(self, command, **kwargs):
            commands.append(command)
            self.stdout = iter(())
        def wait(self):
            return 1

    monkeypatch.setattr(abti_cli.subprocess, "Popen", FakeProcess)
    assert abti_cli.main(["benchmark", "--agent", "gcastarter",
        "--version", "V4.0.1-GCA-Starter", "--game", "blarglike",
        "--duration", "30", "--debug", "--html", "--qwen4",
        "--strategic-prompt", "v8", "--reasoning", "off", "--max-words", "100",
        "--llm-freq", "6", "--sample-freq", "0.3", "--llm-img", "10",
        "--wait-llm-call", "10", "--run-id", "gcav4-cli-propagation"]) == 1
    command = commands[0]
    assert command[command.index("--gcastarter-backend") + 1] == "gamescaling"
    for option, expected in (("--strategic-prompt", "v8"), ("--reasoning", "off"),
            ("--max-words", "100"), ("--llm-freq", "6.0"),
            ("--sample-freq", "0.3"), ("--llm-img", "10"),
            ("--wait-llm-call", "10.0"), ("--game", "blarglike"),
            ("--duration-s", "30")):
        if option == "--game":
            option = "--games"
        assert command[command.index(option) + 1] == expected
    assert "--qwen4" in command and "--html" in command and "--abti-debug" in command


@pytest.mark.parametrize("artifact_profile", ["lean", "diagnostic"])
def test_abti_artifact_access_accepts_profile_specific_files(tmp_path, monkeypatch, artifact_profile):
    source = tmp_path / "repo"
    monkeypatch.setattr(analysis, "ROOT", source)
    for relative in ("AGENTS.md", "docs/design/GCA-reference-design-v0.2.md",
        "docs/design/functional-mapping.md", "tools/abti/analysis.py",
        "gca/gga_benchmark.py", "harnesses/hybrid.py"):
        path = source / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("source")
    root = tmp_path / "run"
    root.mkdir()
    (root / "config.json").write_text(json.dumps({"artifact_profile": artifact_profile}))
    (root / "results.json").write_text("{}")
    for game in OFFICIAL_GAME_ORDER:
        episode = root / "episodes" / f"run_{game}"
        episode.mkdir(parents=True)
        (episode / "trace.jsonl").write_text("{}\n")
        if artifact_profile == "diagnostic":
            for name in ("observations.jsonl", "inputs.jsonl", "model_requests.jsonl",
                         "model_responses.jsonl", "video.webm"):
                (episode / name).write_text("")
            (episode / "screenshots").mkdir()
            (episode / "screenshots" / "shot.jpg").write_bytes(b"jpeg fixture")
    access = analysis._investigation_access(root, [], list(OFFICIAL_GAME_ORDER))
    assert access["status"] == "available"
    for game in OFFICIAL_GAME_ORDER:
        inventory = access["games"][game]
        assert inventory["artifact_profile"] == artifact_profile
        assert inventory["files"]["trace.jsonl"]
        if artifact_profile == "lean":
            assert inventory["optional_artifacts_omitted"]
            assert inventory["files"] == {"trace.jsonl": True}
        else:
            assert inventory["screenshot_readable"]


def test_abti_explicit_v86_is_forwarded_unchanged(tmp_path, monkeypatch):
    monkeypatch.setattr(abti_cli, "ROOT", tmp_path)
    commands = []
    class FakeProcess:
        def __init__(self, command, **kwargs):
            commands.append(command)
            self.stdout = iter(())
        def wait(self):
            return 1
    monkeypatch.setattr(abti_cli.subprocess, "Popen", FakeProcess)
    assert abti_cli.main(["benchmark", "--version", "V8.6", "--run-id", "legacy-v86"]) == 1
    command = commands[0]
    assert command[command.index("--benchmark-version") + 1] == "V8.6"
    assert command[command.index("--duration-s") + 1] == "300"


def test_abti_forwards_explicit_600_second_duration(tmp_path, monkeypatch):
    from gca.gga_benchmark import latest_registered_version
    monkeypatch.setattr(abti_cli, "ROOT", tmp_path)
    commands = []
    class FakeProcess:
        def __init__(self, command, **kwargs):
            commands.append(command)
            self.stdout = iter(())
        def wait(self):
            return 1
    monkeypatch.setattr(abti_cli.subprocess, "Popen", FakeProcess)
    assert abti_cli.main(["benchmark", "--duration", "600", "--run-id", "long"]
        ) == 1
    assert commands[0][commands[0].index("--duration-s") + 1] == "600"
    assert commands[0][commands[0].index("--benchmark-version") + 1] == latest_registered_version("hybrid")


def test_abti_forwards_selected_game_and_lists_official_games(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(abti_cli, "ROOT", tmp_path)
    commands = []
    class FailedProcess:
        def __init__(self, command, **kwargs):
            commands.append(command)
            self.stdout = iter(())
        def wait(self):
            return 1
    monkeypatch.setattr(abti_cli.subprocess, "Popen", FailedProcess)
    assert abti_cli.main(["benchmark", "--games", "off_line", "--run-id", "one-game"]) == 1
    assert commands[0][commands[0].index("--games") + 1] == "off_line"

    assert abti_cli.main(["benchmark", "--list-games"]) == 0
    listed = capsys.readouterr().out
    assert "off_line\t" in listed and "asteroid_capitalist\t" in listed


def test_abti_rejects_unknown_game_before_launch(tmp_path, monkeypatch):
    monkeypatch.setattr(abti_cli, "ROOT", tmp_path)
    monkeypatch.setattr(abti_cli.subprocess, "Popen",
        lambda *args, **kwargs: pytest.fail("benchmark process must not start"))
    with pytest.raises(SystemExit, match="Unknown GGA practice games"):
        abti_cli.main(["benchmark", "--games", "not-a-game"])


def test_custom_subset_profile_check_uses_only_selected_game_set():
    from tools.abti.checks import _profile_mismatches
    config = standard_config() | {"benchmark_version": "V8.8.5",
        "benchmark_scope": "custom_game_subset", "games": ["off_line"]}
    mismatches = _profile_mismatches(config)
    assert not any(item["field"] == "games" for item in mismatches)
    config["games"] = ["off_line", "off_line"]
    assert any(item["field"] == "games" for item in _profile_mismatches(config))


def test_v4_profile_check_uses_registered_prompt_variant():
    from tools.abti.checks import _profile_mismatches
    config = standard_config() | {"benchmark_version": "V4.5.11-GCA-Starter",
        "agent": "gcastarter", "gcastarter_architecture": "target_v4",
        "gcastarter_strategic_prompt_variant": "v9", "duration_s_per_game": 300.0}
    assert not any(item["field"] == "gcastarter_strategic_prompt_variant"
        for item in _profile_mismatches(config))


def test_abti_cli_duration_requires_positive_integer():
    with pytest.raises(SystemExit):
        abti_cli._parser().parse_args(["benchmark", "--duration", "0"])
    with pytest.raises(SystemExit):
        abti_cli._parser().parse_args(["benchmark", "--duration", "600.0"])
    assert abti_cli._parser().parse_args(["benchmark", "--duration", "600"]).duration == 600


def test_abti_cli_extended_scope_and_thread_defaults():
    defaults = abti_cli._parser().parse_args(["benchmark"])
    assert defaults.extended is False
    assert defaults.threads == 1
    selected = abti_cli._parser().parse_args(["benchmark", "--extended", "--threads", "3"])
    assert selected.extended is True
    assert selected.threads == 3
    with pytest.raises(SystemExit) as error:
        abti_cli._parser().parse_args(["benchmark", "--routing-mode", "submission"])
    assert error.value.code == 2
    with pytest.raises(SystemExit):
        abti_cli._parser().parse_args(["benchmark", "--threads", "0"])
    with pytest.raises(SystemExit):
        abti_cli.main(["benchmark", "--extended", "--games", "off_line"])


def test_extended_results_keep_ds01_scores_and_group_coverage():
    from gca.gga import OFFICIAL_GAME_ORDER
    official = {"config": {"model": "gpt-6-luna"}, "runs": [{"run_id": "r1", "seed": 67,
        "games": [{"game_id": game, "status": "complete", "raw_score": 1,
                   "normalized_score": .5, "score_estimated": False}
                  for game in OFFICIAL_GAME_ORDER]}]}
    ds01 = {"tasks": [{"game_id": "5899365_earth-defender_58cbe54c",
        "task_id": "5899365_01", "seed": 67, "execution_status": "complete",
        "score": 250, "normalized_score": 50.0, "task_completed": False,
        "model_metrics": {"calls": 2}, "recording": {}}]}
    merged = abti_cli._merge_extended_results(official, ds01,
        [("5899365_earth-defender_58cbe54c", "5899365_01")], 2, 30)
    row = merged["runs"][0]["games"][-1]
    assert row["raw_score"] == 250
    assert row["normalized_score"] == .5
    assert row["normalization"] == {"start": 0.0, "target": 500.0}
    assert merged["group_aggregates"]["ds01_ten"]["scored"] == 1
    assert merged["config"]["threads"] == 2


def test_abti_profile_accepts_exact_extended_game_set():
    from gca.benchmark import select_validated_ds01_cases
    from tools.abti.checks import _profile_mismatches
    config = standard_config() | {
        "benchmark_scope": "extended_14_game",
        "games": list(OFFICIAL_GAME_ORDER) + [game for game, _ in select_validated_ds01_cases()],
    }
    mismatches = _profile_mismatches(config)
    assert not any(item["field"] in {"games", "benchmark_scope"} for item in mismatches)


@pytest.mark.parametrize("command", ["benchmark", "analyse"])
@pytest.mark.parametrize("override", [False, True])
def test_abti_cli_passes_investigation_model_and_reasoning(tmp_path, monkeypatch, command, override):
    monkeypatch.setattr(abti_cli, "ROOT", tmp_path)
    captured = {}

    class FakeProcess:
        def __init__(self, argv, **kwargs):
            assert argv[argv.index("--model") + 1] == "gpt-6-luna"
            assert argv[argv.index("--reasoning-effort") + 1] == "medium"
            self.stdout = iter(())

        def wait(self):
            return 0

    def fake_analyse(artifacts, **kwargs):
        captured.update(kwargs)
        return {"artifact_directory": str(artifacts), "configuration_validity": "valid",
                "checks": [], "investigation": {"status": "complete"}}

    monkeypatch.setattr(abti_cli.subprocess, "Popen", FakeProcess)
    monkeypatch.setattr(abti_cli, "analyse_artifacts", fake_analyse)
    output = tmp_path / "run"
    if command == "benchmark":
        argv = [command, "--version", "V8.1", "--output", str(output)]
        prefix = "--analysis-"
    else:
        argv = [command, str(output)]
        prefix = "--"
    if override:
        argv.extend([prefix + "model", "gpt-6-luna", prefix + "reasoning", "high"])
    assert abti_cli.main(argv) == 0
    assert (captured["model"], captured["reasoning"]) == (
        ("gpt-6-luna", "high") if override else ("gpt-6-luna", "medium")
    )


def test_failed_benchmark_cli_reports_log_location_without_dumping_output(tmp_path,monkeypatch,capsys):
    monkeypatch.setattr(abti_cli,"ROOT",tmp_path)
    class FailedProcess:
        def __init__(self, command, **kwargs):
            self.stdout = iter(("verbose failure details\n",))
        def wait(self):
            return 3
    monkeypatch.setattr(abti_cli.subprocess,"Popen",FailedProcess)
    assert abti_cli.main(["benchmark","--version","V8","--run-id","failed"])==3
    output=capsys.readouterr()
    assert "verbose failure details" not in output.out+output.err
    assert "ABTI benchmark failed" in output.err
    assert (tmp_path/"data/experiments/V8/failed.benchmark.log").read_text()=="verbose failure details\n"



def test_lifecycle_starvation_excludes_waiting_and_held_inputs():
    from tools.abti.runtime_evidence import episode_runtime
    events = []
    for step in range(65):
        events.append({"event_type": "agent.decision", "elapsed_gameplay_s": step * .2,
            "episode_id": "example", "game_id": "example", "payload": {"step": step,
                "hybrid": {"lifecycle": {"state": "recovery_exhausted"},
                    "execution_lifecycle_owner": "lifecycle", "cpu_action": {"action": "press_key"}}}})
    evidence = episode_runtime(events)
    assert evidence["starvation_intervals"][0]["duration_s"] == 12.8
    for event in events:
        event["payload"]["turn_ready"] = False
    assert not episode_runtime(events)["starvation_intervals"]
    for event in events:
        event["payload"]["turn_ready"] = True
        event["payload"]["held_state"] = {"keys": ["Space"], "confirmed": True}
    assert not episode_runtime(events)["starvation_intervals"]
    for event in events:
        event["payload"]["held_state"] = {"keys": ["Space"], "confirmed": False}
    assert episode_runtime(events)["starvation_intervals"]


def test_episode_runtime_accepts_official_decision_payload_without_hybrid_block():
    from tools.abti.runtime_evidence import episode_runtime

    events = [{"event_type": "agent.decision", "elapsed_gameplay_s": step * .2,
        "game_id": "asteroid_capitalist", "episode_id": "official-episode",
        "payload": {"observation_id": f"o{step}", "selected_execution_mode": "cpu",
                    "action": {"tool": "press_key", "params": {"key": "Space"}}}}
        for step in range(65)]

    evidence = episode_runtime(events)

    assert evidence["decision_count"] == 65
    assert evidence["starvation_intervals"]
    assert evidence["starvation_intervals"][0]["lifecycle_owned"] is False


@pytest.mark.parametrize("invalid", [False, True])
def test_restored_check_evidence(invalid):
    def event(kind, **payload):
        return {"episode_id": "episode", "event_type": kind, "payload": payload}

    trace = [
        event("observation.available", observation_id="o", capture_started_monotonic_s=10,
              capture_completed_monotonic_s=10.05),
        event("input.dispatched", execution_id="x", event="keydown",
              key="b" if invalid else "a", input_dispatch_monotonic_s=9.9,
              candidate_id="other" if invalid else "candidate"),
        event("agent.decision", observation_id="o",
              decision_started_monotonic_s=11 if invalid else 10.06,
              hybrid={"action_rejections": [{"execution_id": "x", "observation_id": "o",
                  "candidate_id": "candidate", "certainty": 0.9, "confirmed": True}]}),
        event("action.execution", state="completed", execution_id="x",
              action={"action": "press_key", "key": "a"}),
        event("macro.lifecycle", status="started", duration_s=6 if invalid else 1,
              actions=[{"action": "wait", "duration": 1}], age_s=0.5, max_age_s=1),
        event("proposal.lifecycle", state="accepted", age_s=2 if invalid else 0.5, max_age_s=1),
    ]
    from tools.abti.priority_checks import original_coverage

    checks = run_checks(trace, config=standard_config(), results=standard_results(), references=[])
    statuses = {row["check_id"]: row["status"] for row in checks}
    for ident in ("F2-02", "F5-03", "F6-03", "F7-07", "F9-04"):
        assert statuses[ident] == ("FAIL" if invalid else "PASS")
    coverage = {row["check_id"]: row for row in original_coverage(checks)}
    assert len(coverage) == 100
    assert coverage["F5-03"]["coverage"] == "Partial"
    assert coverage["F3-01"]["coverage"] == "Unimplemented"


@pytest.mark.parametrize("invalid", [False, True])
def test_artifact_checks(tmp_path, invalid):
    from PIL import Image

    screenshot = tmp_path / "frame.png"
    if invalid:
        screenshot.write_bytes(b"corrupt")
    else:
        Image.new("RGB", (2, 2)).save(screenshot)

    def event(kind, **payload):
        return {"episode_id": "episode", "game_id": "off_line", "event_type": kind,
                "elapsed_gameplay_s": 4, "payload": payload}

    observation = event("observation.available", screenshot="frame.png")
    response = event("model.response", request_id="r", state="completed", latency_s=4,
                     response_arrived_monotonic_s=24)
    trace = [
        observation, observation,
        event("agent.decision"),
        event("strategy.objectives", current={"primary": {"text": "" if invalid else "Reach exit"}}),
        event("model.request.created", request_id="r", deadline_monotonic_s=23 if invalid else 25),
        response, response,
        event("model.response", request_id="cancelled", state="cancelled", latency_s=80),
        event("macro.lifecycle", state="expired", reason="" if invalid else "source frame expired"),
    ]
    config = {**standard_config(), "hybrid_response_mode": "v8.1-coaching"}
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=config, results=standard_results(), references=[],
        episode_paths={"episode": tmp_path})}
    for ident in ("F6-04", "F2-01", "F1-01"):
        assert checks[ident]["status"] == ("FAIL" if invalid else "PASS")
    assert checks["M-05"]["status"] == ("WARNING" if invalid else "PASS")
    assert checks["M-05"]["observed"]["games"]["off_line"] == {
        "count": 1, "median_s": 4, "p95_s": 4}
    assert checks["F2-01"]["observed"]["inspected"] == 1
    if not invalid:
        assert checks["F1-01"]["observed"]["first_recorded_s_by_episode"] == {"episode": 4}


def test_artifact_check_reports_missing_retained_screenshot_without_crashing(tmp_path):
    from tools.abti.checks import run_checks

    retained = {"episode_id": "episode", "game_id": "off_line",
        "event_type": "evidence.screenshot_retained", "elapsed_gameplay_s": 5,
        "payload": {"frame_id": 12, "path": "evidence/frame_12.jpg"}}
    checks = {row["check_id"]: row for row in run_checks(
        {"episode": [retained]}, config=standard_config(), results=standard_results(),
        references=[], episode_paths={"episode": tmp_path})}
    assert checks["F2-01"]["status"] == "FAIL"
    assert checks["F2-01"]["observed"]["failed_references"] == ["evidence/frame_12.jpg"]


def test_artifact_check_ignores_explicitly_evicted_screenshots(tmp_path):
    from PIL import Image

    episode = tmp_path / "episode"
    evidence = episode / "evidence"
    evidence.mkdir(parents=True)
    Image.new("RGB", (8, 8), "black").save(evidence / "kept.jpg")
    trace = {"episode": [
        {"episode_id": "episode", "event_type": "evidence.screenshot_retained",
         "payload": {"frame_id": 1, "path": "evidence/evicted.jpg"}},
        {"episode_id": "episode", "event_type": "evidence.screenshot_evicted",
         "payload": {"frame_id": 1, "path": "evidence/evicted.jpg"}},
        {"episode_id": "episode", "event_type": "evidence.screenshot_retained",
         "payload": {"frame_id": 2, "path": "evidence/kept.jpg"}},
    ]}
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=standard_config(), results=standard_results(), references=[],
        episode_paths={"episode": episode})}
    assert checks["F2-01"]["status"] == "PASS"
    assert checks["F2-01"]["observed"]["inspected"] == 1
    assert checks["F2-01"]["observed"]["intentionally_evicted"] == 1


def test_cleanup_check_requires_per_input_results_for_new_complete_events():
    trace = events(
        ("input.dispatched", {"execution_id": "x", "controller_id": "cpu",
            "event": "keydown", "key": "ArrowDown"}),
        ("runtime.input_cleanup", {"status": "complete", "released": [
            {"input_type": "keyboard", "key": "ArrowDown", "success": True}],
            "remaining_keys": [], "remaining_buttons": []}))
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=standard_config(), results=standard_results(), references=[])}
    assert checks["R-08"]["status"] == "PASS"
    assert checks["R-08"]["observed"]["held_at_end"] == {}

    legacy = events(("input.dispatched", {"execution_id": "x", "controller_id": "cpu",
        "event": "keydown", "key": "ArrowDown"}),
        ("runtime.input_cleanup", {"status": "complete"}))
    checks = {row["check_id"]: row for row in run_checks(
        legacy, config=standard_config(), results=standard_results(), references=[])}
    assert checks["R-08"]["status"] == "INSUFFICIENT_EVIDENCE"
    assert "unverified" in checks["R-08"]["explanation"]


def test_cleanup_check_accepts_verified_official_gga_executor_teardown():
    trace = events(
        ("input.dispatched", {"execution_id": "x", "controller_id": "cpu",
            "event": "keydown", "key": "ArrowRight"}),
        ("runtime.input_cleanup", {"status": "complete",
            "executor_shutdown_verified": True,
            "source": "official_gga_stop_and_browser_teardown"}))
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=standard_config(), results=standard_results(), references=[])}
    assert checks["R-08"]["status"] == "PASS"
    assert checks["R-08"]["observed"]["held_at_end"] == {}


def test_lifecycle_uncertainty_warning_uses_its_own_threshold_description():
    trace = {"episode": [
        {"episode_id": "episode", "game_id": "off_line", "event_type": "agent.decision",
         "elapsed_gameplay_s": 0.0, "payload": {"hybrid": {"lifecycle": {"state": "uncertain"}}}},
        {"episode_id": "episode", "game_id": "off_line", "event_type": "agent.decision",
         "elapsed_gameplay_s": 10.0, "payload": {"hybrid": {"lifecycle": {"state": "uncertain"}}}},
        {"episode_id": "episode", "game_id": "off_line", "event_type": "agent.decision",
         "elapsed_gameplay_s": 20.0, "payload": {"hybrid": {"lifecycle": {"state": "active"}}}},
    ]}
    checks = {row["check_id"]: row for row in run_checks(
        trace, config=standard_config(), results=standard_results(), references=[],
        thresholds={"E-01": .4})}
    assert checks["E-01"]["status"] == "WARNING"
    assert "uncertainty branch" in checks["E-01"]["explanation"]
    assert "off_line" in checks["E-01"]["explanation"]
    assert "recovery exhaustion" not in checks["E-01"]["explanation"]


@pytest.mark.parametrize(("misses", "capture_end", "expected"), [
    (0, 10.1, {}),
    (1, 10.3, {"startup_capture": 1}),
    (3, 10.45, {"startup_capture": 2, "unresolved": 1}),
])
def test_scheduling_attribution(misses, capture_end, expected):
    from tools.abti.scheduling import scheduling_attribution

    capture = {"episode_id": "episode", "event_type": "observation.available",
               "payload": {"step": 0, "capture_started_monotonic_s": 10.05,
                           "capture_completed_monotonic_s": capture_end}}
    gaps = [{"episode_id": "episode", "payload": {
        "missed": misses, "scheduled_boundary_monotonic_s": 10.2 + misses * 0.2,
    }}] if misses else []
    actual = scheduling_attribution([capture], gaps)
    assert (actual[0]["phase_overlap"] if actual else {}) == expected


def test_roadmap_improvements_group_and_count_classified_issues():
    report = analysis._improvements_report({"issues": [
        {"issue_id": "V81-06", "category": "DEFECT", "severity": "high",
         "title": "Rejection attribution", "roadmap_milestone": "V11",
         "target_version": "V11", "blocks_progression": False},
        {"issue_id": "V9-01", "category": "ROADMAP", "severity": "low",
         "title": "Mechanics discovery", "target_version": "V9", "functions": ["F4"]},
    ], "current_version": "V10.2"})
    assert report.index("Current-version corrections") < report.index("V81-06")
    assert report.index("Future roadmap capabilities") < report.index("V9-01")
    assert report.index("V9-01") < report.index("Optimization opportunities")
    assert "DEFECT (1), ROADMAP (1)" in report
    assert "V11 (1), V9 (1)" in report
    assert "**Blocks progression**\n\nFalse" in report


def test_historical_scheduling_reconstructs_grid_from_paired_dispatch_clocks():
    from tools.abti.scheduling import scheduling_attribution

    capture = {"episode_id": "episode", "event_type": "observation.available",
               "payload": {"step": 0, "capture_started_monotonic_s": 10.2,
                           "capture_completed_monotonic_s": 11.3}}
    dispatches = [{"episode_id": "episode", "event_type": "input.dispatched",
                   "payload": {"t": t, "input_dispatch_monotonic_s": 10 + t}}
                  for t in (1.6, 2.1)]
    gap = {"episode_id": "episode", "payload": {"missed": 5, "current_tick": 7}}
    result = scheduling_attribution([capture, *dispatches], [gap])[0]
    assert result["clock"] == "reconstructed_from_dispatch"
    assert result["phase_overlap"] == {"startup_capture": 5}


def test_scheduling_uses_standalone_decision_timing_when_phase_events_are_absent():
    from tools.abti.scheduling import scheduling_attribution

    timing = {"episode_id": "ep", "event_type": "runtime.decision_timing",
              "payload": {"observation_id": "ep:4", "decision_started_monotonic_s": 5.0,
                          "decision_completed_monotonic_s": 5.7}}
    gap = {"episode_id": "ep", "event_type": "runtime.missed_decision_boundaries",
           "payload": {"missed": 2, "observation_id": "ep:4",
                       "first_skipped_deadline_monotonic_s": 5.2}}
    result = scheduling_attribution([timing], [gap])[0]
    assert result["phase_overlap"] == {"decision": 2}


def test_scheduling_uses_enclosing_decision_for_gaps_between_named_subphases():
    from tools.abti.scheduling import scheduling_attribution

    timing = {"episode_id": "ep", "event_type": "runtime.decision_timing",
              "payload": {"observation_id": "ep:4", "decision_started_monotonic_s": 5.0,
                          "decision_completed_monotonic_s": 5.8}}
    decision = {"episode_id": "ep", "event_type": "agent.decision",
                "payload": {"observation_id": "ep:4", "decision_started_monotonic_s": 5.0,
                            "decision_completed_monotonic_s": 5.8,
                            "hybrid": {"decision_phase_monotonic_s": {
                                "cpu": [5.1, 5.2], "arbitration": [5.5, 5.6]}}}}
    gap = {"episode_id": "ep", "event_type": "runtime.missed_decision_boundaries",
           "payload": {"missed": 1, "observation_id": "ep:4",
                       "first_skipped_deadline_monotonic_s": 5.4}}
    result = scheduling_attribution([timing, decision], [gap])[0]
    assert result["phase_overlap"] == {"decision": 1}


def test_effectiveness_checks_report_state_denominators_and_missing_evidence():
    episode = [
        {'episode_id': 'ep', 'game_id': 'game', 'event_type': 'agent.decision',
         'elapsed_gameplay_s': t, 'payload': {'hybrid': {'lifecycle': {'state': state}}}}
        for t, state in ((0, 'uncertain'), (10, 'recovery_exhausted'), (20, 'active'))
    ]
    checks = run_checks({'ep': episode}, config=standard_config(), results=standard_results(), references=[],
                        thresholds={'E-01': 0.4, 'E-02': 0.4})
    by_id = {row['check_id']: row for row in checks}
    assert by_id['E-01']['status'] == 'WARNING'
    assert by_id['E-02']['status'] == 'WARNING'
    assert by_id['E-01']['observed']['game'] == {'observed_s': 10, 'lifecycle_s': 20, 'fraction': 0.5}
    assert by_id['E-03']['status'] == 'INSUFFICIENT_EVIDENCE'
    assert by_id['E-04']['status'] == 'INSUFFICIENT_EVIDENCE'


def test_persisted_investigations_regenerate_identical_reports(tmp_path, monkeypatch):
    monkeypatch.setattr(analysis, 'ROOT', tmp_path)
    root = tmp_path/'run'
    root.mkdir()
    result_data = standard_results()
    (root/'results.json').write_text(json.dumps(result_data))
    def fake(data, *args, **kwargs):
        return {'status': 'limited', 'issues': [], 'issue_count': 0,
                'actionable_improvement_count': 0, 'investigation_counts': {'failed': 1},
                'investigation_details': {'V81-05': {'status': 'failed', 'duration_s': 1, 'attempts': 1}},
                'trace_analysis': 'Timed-out issue remains available.', 'evidence_limitations': [],
                'failure_reason': None}
    monkeypatch.setattr(analysis.staged, 'run', fake)
    analysis.analyse_artifacts(root, references=[], report_label='replay')
    report = root/'abti'/'replay'/'abti-summary.md'
    trace = root/'abti'/'replay'/'trace-analysis.md'
    original = report.read_bytes()
    original_trace = trace.read_bytes()
    analysis.analyse_artifacts(root, references=[], report_label='replay')
    assert report.read_bytes() == original
    assert trace.read_bytes() == original_trace
    assert 'V81-05' in trace.read_text()
    assert (root/'abti'/'replay'/'proposed-issue-register-updates.json').exists()
    mirror = tmp_path/'abti'/'sample-run'
    assert (mirror/'replay'/'benchmark-report.md').is_file()
    assert not (mirror/'benchmark-report.md').exists()
    assert (mirror/'raw-evidence-manifest.json').is_file()
    assert (mirror/'results.json').is_file()
    manifest = json.loads((mirror/'raw-evidence-manifest.json').read_text())
    assert manifest['run_id'] == 'sample-run'
    assert manifest['status'] == 'incomplete'
    assert any(item['source'] == 'config.json' for item in manifest['missing_evidence'])


def test_episode_runtime_reports_survival_score_and_reward_diagnostics():
    from tools.abti.runtime_evidence import episode_runtime

    states = ["title", "active", "active", "failure", "active"]
    events = [{"event_type": "agent.decision", "elapsed_gameplay_s": float(index),
        "payload": {"observation_id": f"o{index}", "hybrid": {
            "lifecycle": {"state": state}, "cpu_action": {"action": "press_key"}}}}
        for index, state in enumerate(states)]
    events += [
        {"event_type": "evaluator.score", "elapsed_gameplay_s": 1.0,
         "payload": {"reading": {"value": 3}}},
        {"event_type": "evaluator.score", "elapsed_gameplay_s": 2.0,
         "payload": {"reading": {"value": 0}}},
        {"event_type": "evaluator.score", "elapsed_gameplay_s": 4.0,
         "payload": {"reading": {"value": 4}}},
        {"event_type": "reward.execution_feedback", "elapsed_gameplay_s": 2.5,
         "payload": {"execution_type": "cpu_action", "classification": "beneficial", "reward": .4}},
    ]
    result = episode_runtime(events)
    assert result["time_to_first_active_s"] == 1.0
    assert result["death_count"] == 1
    assert result["restart_latency_mean_s"] == 1.0
    assert result["score_reset_count"] == 1
    assert result["score_gained_per_active_second"] == .5
    assert result["objective_rewards_by_execution_type"]["cpu_action"]["beneficial"] == 1


def test_episode_runtime_reconciles_selection_completion_and_physical_dispatch_ids():
    from tools.abti.runtime_evidence import episode_runtime
    events = [
        {"event_type":"agent.decision", "elapsed_gameplay_s":0.0, "payload":{
            "observation_id":"o1", "execution_id":"x1", "action":{"tool":"press_key"},
            "lifecycle_state":"active", "execution_lifecycle_owner":"cpu-selection"}},
        {"event_type":"action.execution_feedback", "elapsed_gameplay_s":0.2, "payload":{
            "execution_id":"child-x1", "parent_execution_id":"x1", "state":"completed"}},
        {"event_type":"input.dispatched", "elapsed_gameplay_s":0.1, "payload":{
            "execution_id":"x1", "physical_dispatch_id":"x1:0:0", "event":"keydown", "key":"a"}},
        {"event_type":"input.dispatched", "elapsed_gameplay_s":0.15, "payload":{
            "execution_id":"x1", "physical_dispatch_id":"x1:0:1", "event":"mousemove", "x":12, "y":14}},
        {"event_type":"agent.decision", "elapsed_gameplay_s":0.4, "payload":{
            "observation_id":"o2", "execution_id":"x2", "action":{"tool":"press_key"},
            "lifecycle_state":"active", "execution_lifecycle_owner":"cpu-selection"}},
        {"event_type":"action.execution_feedback", "elapsed_gameplay_s":0.6, "payload":{
            "execution_id":"x2", "state":"completed"}},
        {"event_type":"input.dispatched", "elapsed_gameplay_s":0.5, "payload":{
            "execution_id":"x2", "physical_dispatch_id":"x2:0:0", "event":"keydown", "key":"d"}},
    ]
    evidence = episode_runtime(events)
    assert evidence["selected_execution_ids"] == ["x1", "x2"]
    assert evidence["completed_execution_ids"] == ["child-x1", "x2"]
    assert evidence["physical_execution_ids"] == ["x1", "x2"]
    assert evidence["unmatched_completed_execution_ids"] == []
    assert evidence["completed_without_physical_dispatch_ids"] == []
    assert evidence["physical_dispatch_events"] == 3
    assert evidence["physical_action_dispatches"] == 2
    assert evidence["physical_dispatch_interval_mean_s"] == 0.4


def test_episode_runtime_counts_unique_completed_execution_ids_only():
    from tools.abti.runtime_evidence import episode_runtime

    events = [
        {"event_type": "action.execution", "payload": {
            "execution_id": "exec-1", "state": "completed"}},
        {"event_type": "action.execution_feedback", "payload": {
            "execution_id": "exec-1", "state": "completed", "actual_input": True}},
        {"event_type": "action.execution_feedback", "payload": {
            "execution_id": "exec-2", "state": "completed", "actual_input": False}},
        {"event_type": "action.execution_feedback", "payload": {
            "state": "completed", "actual_input": False}},
        {"event_type": "action.execution_feedback", "payload": {
            "execution_id": "exec-3", "state": "cancelled", "actual_input": False}},
        {"event_type": "action.execution_feedback", "correlations": {
            "execution_id": "exec-4"}, "payload": {
            "state": "completed", "actual_input": True}},
    ]

    evidence = episode_runtime(events)

    assert evidence["completed_execution_ids"] == ["exec-1", "exec-2", "exec-4"]
    assert evidence["completed_actions"] == 3
    assert evidence["cancelled_actions"] == 1


def test_unscoped_execution_error_does_not_count_for_core_capabilities():
    from tools.abti.capability_health import _is_error

    event = {"event_type": "action.execution_feedback", "payload": {
        "state": "cancelled", "actual_input": False,
        "error": "decision_deadline_expired"}}

    assert not _is_error(event, "runtime_initialization")
    assert not _is_error(event, "visual_capture_processing")
    assert not _is_error(event, "lifecycle_recognition_recovery")


def test_v4_strategy_requests_activate_model_and_guidance_capabilities():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"],
        "gcastarter_architecture": "target_v4", "gcastarter_backend": "gamescaling",
        "capabilities": {"slow_llm": True}}
    events = [
        {"event_type": "agent.decision", "payload": {"action": {"tool": "wait"}}},
        {"event_type": "model.request.created", "payload": {
            "request_type": "strategic_v9"}},
        {"event_type": "model.response", "payload": {
            "request_type": "strategic_v9", "state": "valid"}},
        {"event_type": "gca_v4.strategy", "payload": {
            "state": "completed", "guidance_count": 2}},
    ]

    rows = {row["capability_id"]: row for row in
        build_capability_health({"test": events}, config)["aggregate"]}

    for capability_id in ("strategic_llm_scheduling_guidance", "gcastarter_model_inference"):
        row = rows[capability_id]
        assert row["activation_opportunities"] == 1
        assert row["activations"] == 1
        assert row["successful_outputs"] == 1
        assert row["status"] == "PASS"


@pytest.mark.parametrize(("payload", "successes", "errors"), [
    ({"state": "completed", "policy_stage_count": 1}, 1, 0),
    ({"state": "completed", "named_action_count": 1}, 1, 0),
    ({"state": "completed", "named_action_count": 1, "policy_output_applied": False}, 0, 0),
    ({"state": "completed", "policy_stage_count": 1, "policy_output_applied": True}, 1, 0),
    ({"state": "completed"}, 0, 0),
    ({"state": "failed"}, 0, 1),
    ({"state": "invalid"}, 0, 1),
    ({"state": "incomplete"}, 0, 1),
    ({"state": "deferred"}, 0, 0),
])
def test_v4_strategy_health_counts_policy_outputs_and_terminal_errors(payload, successes, errors):
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "games": ["test"],
        "gcastarter_architecture": "target_v4", "gcastarter_backend": "gamescaling",
        "capabilities": {"slow_llm": True}}
    trace = [
        {"event_type": "model.request.created", "payload": {"request_type": "strategic_v9"}},
        {"event_type": "gca_v4.strategy", "payload": payload},
    ]

    row = next(row for row in build_capability_health({"test": trace}, config)["aggregate"]
        if row["capability_id"] == "strategic_llm_scheduling_guidance")
    assert row["successful_outputs"] == successes
    assert row["runtime_errors"] == errors


def test_inference_event_without_state_is_not_counted_as_pending():
    config = standard_config() | {"agent":"lumine2", "duration_s_per_game":60}
    trace = events(("lumine.inference_attempt", {"observation_id":"obs-unknown"}))
    found = {row["check_id"]: row for row in run_checks(
        trace, config=config, results=standard_results(config), references=[])}
    assert found["R-06"]["status"] == "INSUFFICIENT_EVIDENCE"
    assert found["R-06"]["observed"]["pending_requests"] == 0




def test_lifecycle_check_accepts_consistent_top_level_state_and_owner_fields():
    trace = {"episode": [
        {"event_type":"agent.decision", "elapsed_gameplay_s":0.0,
         "episode_id":"ep", "game_id":"asteroid_capitalist",
         "payload":{"lifecycle_state":"active", "execution_lifecycle_owner":"cpu-selection"}},
        {"event_type":"agent.decision", "elapsed_gameplay_s":0.2,
         "episode_id":"ep", "game_id":"asteroid_capitalist",
         "payload":{"lifecycle_state":"active", "execution_lifecycle_owner":"cpu-selection"}},
    ]}
    result = {row["check_id"]: row for row in run_checks(
        trace, config=standard_config(), results=standard_results(), references=[])}
    assert result["R-11"]["status"] == "PASS"
    assert result["R-11"]["observed"]["asteroid_capitalist"]["lifecycle_owner_samples"] == 2


def test_physical_dispatch_cadence_ignores_release_events_and_wait_decisions():
    from tools.abti.runtime_evidence import episode_runtime
    events = []
    for step in range(65):
        elapsed = step * .2
        events.append({"event_type":"agent.decision", "elapsed_gameplay_s":elapsed,
            "episode_id":"ep", "payload":{"action":{"tool":"wait"},
                "lifecycle_state":"active", "execution_lifecycle_owner":"cpu-selection"}})
        if step:
            events.append({"event_type":"input.dispatched", "elapsed_gameplay_s":elapsed,
                "episode_id":"ep", "payload":{"execution_id":f"x{step}",
                    "event":"keyup", "key":"a"}})
    result = episode_runtime(events)
    assert result["cpu_opportunities"] == 0
    assert result["physical_dispatch_events"] == 0


def test_abti_analysis_stdout_logs_start_timestamp_and_elapsed_time(tmp_path, monkeypatch, capsys):
    from tools.abti import cli

    monkeypatch.setattr(cli, "_analyse_with_log", lambda *_args, **_kwargs: {"ok":True})
    result = cli._analyse_with_sysout_log(tmp_path, references=[], model="model",
        reasoning="medium", timeout_s=1, log_path=tmp_path / "investigation.log")

    output = capsys.readouterr().out.splitlines()
    assert result == {"ok":True}
    assert output[0].startswith("ABTI analysis START | 20")
    assert str(tmp_path) in output[0]
    assert output[1].startswith("ABTI analysis END | ")
    assert "elapsed=" in output[1] and output[1].endswith("s")


@pytest.mark.parametrize("statuses, expected, errors", [
    ([], "NOT_EXERCISED", 0),
    (["review_started", "failed"], "FAIL", 1),
])
def test_v4_training_memory_health_requires_a_successful_trace_output(
        statuses, expected, errors):
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "gcastarter_architecture": "target_v4",
        "gcastarter_training_memory": True, "games": ["off_line"]}
    events = [{"event_type": "gcastarter.strategic_memory", "payload": {"status": status}}
        for status in statuses]
    health = build_capability_health({"off_line": events}, config)
    row = next(row for row in health["games"]["off_line"]
        if row["capability_id"] == "gcastarter_training_memory_consolidation")
    assert row["status"] == expected
    assert row["runtime_errors"] == errors
    assert row["successful_outputs"] == 0


def test_visual_perception_health_uses_registered_localization_output():
    from tools.abti.capability_health import build_capability_health

    config = {"agent": "gcastarter", "gcastarter_architecture": "target_v4",
        "games": ["off_line"]}
    event = {"event_type": "gcav4.perception_stage_detail", "payload": {
        "source_observation_id": "observation-2", "player_mode": "visual",
        "candidates": [{"candidate_id": 17, "component_id": 17,
            "source_observation_id": "observation-2", "confidence": .64}],
        "selected_candidate": {"candidate_id": 17}, "accepted": True}}

    health = build_capability_health({"off_line": [event]}, config)
    row = next(row for row in health["games"]["off_line"]
        if row["capability_id"] == "visual_behaviour_perception")

    assert row["status"] == "PASS"
    assert row["successful_outputs"] == 1


def test_abti_analysis_stdout_logs_duration_when_analysis_fails(tmp_path, monkeypatch, capsys):
    from tools.abti import cli

    def fail(*_args, **_kwargs):
        raise RuntimeError("investigation failed")
    monkeypatch.setattr(cli, "_analyse_with_log", fail)

    with pytest.raises(RuntimeError, match="investigation failed"):
        cli._analyse_with_sysout_log(tmp_path, references=[], model="model",
            reasoning="medium", timeout_s=1, log_path=tmp_path / "investigation.log")

    output = capsys.readouterr().out.splitlines()
    assert output[0].startswith("ABTI analysis START | 20")
    assert output[1].startswith("ABTI analysis END | ")
    assert "elapsed=" in output[1]
