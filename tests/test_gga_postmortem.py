from __future__ import annotations

import json

from tools.gga_postmortem import (_evidence_references, _repeated_actions,
    _script_execution_metrics, _strategic_metrics,
    calculate_recommendation_freshness_metrics, compare_score_repetitions,
    render_postmortem, run_postmortem)


def _event(kind, elapsed, payload=None, *, observation_id=None, request_id=None,
           script_execution_id=None, event_id=None):
    correlations = {key: value for key, value in {
        "observation_id": observation_id, "request_id": request_id,
        "script_execution_id": script_execution_id}.items() if value is not None}
    return {"event_id": event_id or f"{kind}-{elapsed}", "event_type": kind,
        "elapsed_gameplay_s": elapsed, "timestamp_monotonic": 1000.0 + elapsed,
        "correlations": correlations, "payload": payload or {}}


def _write_trace(root, game, run, events):
    episode_id = f"{run}-{game}"
    episode = root / "episodes" / episode_id
    episode.mkdir(parents=True)
    path = episode / "trace.jsonl"
    path.write_text("\n".join(json.dumps({**event, "run_id": run,
        "game_id": game, "episode_id": episode_id}) for event in events) + "\n",
        encoding="utf-8")
    return episode_id


def test_postmortem_is_deterministic_and_reports_trace_score_progression(tmp_path):
    events = [
        _event("observation.available", 0.5, {"screenshot": "screenshots/f-1.jpg"},
            observation_id="obs-1"),
        _event("evaluator.score", 0.5, {"raw_score": 2, "normalized_score": 0.1}),
        _event("evaluator.score", 2.0, {"raw_score": 8, "normalized_score": 0.4}),
        _event("gcastarter.current_game_state", 0.5, {"score": {"value": 6},
            "source_observation_id": "obs-1",
            "source_timestamp_s": 0.5, "health_resources": [{"name": "Energy",
                "value": 10, "source_observation_id": "obs-1", "source_timestamp_s": 0.5}]}),
        _event("gcastarter.current_game_state", 2.0, {"score": {"value": 9},
            "source_observation_id": "obs-2",
            "source_timestamp_s": 2.0, "health_resources": [{"name": "Energy",
                "value": 7, "source_observation_id": "obs-2", "source_timestamp_s": 2.0}]}),
        _event("gcastarter.start_restart", 0.7, {"phase": "recovery_started",
            "kind": "restart", "recovery_id": "recovery-1"}),
        _event("gcastarter.start_restart", 1.3, {"phase": "recovery_succeeded",
            "kind": "restart", "recovery_id": "recovery-1"}, observation_id="obs-2"),
        _event("gcastarter.ppocrv5", 2.0, {"source_observation_id": "obs-2",
            "game_timestamp_s": 2.0, "regions": [{"text": "Unreachable block",
                "bbox": [10, 20, 90, 40], "confidence": 0.9}]}, observation_id="obs-2"),
    ]
    _write_trace(tmp_path, "cavebots", "run-1", events)

    result = run_postmortem(tmp_path)
    saved = json.loads((tmp_path / "postmortem" / "postmortem.json").read_text())
    episode = saved["episodes"][0]
    game = saved["games"][0]

    assert result["status"] == "complete"
    assert saved["schema_version"] == 5
    assert episode["benchmark_score"]["raw_score"] == 8
    assert episode["benchmark_score"]["normalized_score"] == 0.4
    assert episode["benchmark_score"]["progression"][0]["elapsed_s"] == 0.5
    assert episode["benchmark_score"]["peak_gameplay_score"] == 9
    assert episode["benchmark_score"]["final_gameplay_score"] == 9
    assert "trace_metrics" not in episode
    assert "objective_indicator_metrics" not in episode
    assert "current_state_metrics" not in episode
    assert "runtime_score_reward_metrics" not in episode
    assert game["benchmark_score"]["raw_score"]["mean"] == 8
    assert game["benchmark_score"]["raw_score"]["standard_deviation"] == 0
    assert episode["indicator_progression"]["Energy"]["initial_value"] == 10
    assert episode["indicator_progression"]["Energy"]["final_value"] == 7
    assert episode["start_restart_metrics"]["restart_count"] == 1
    assert episode["start_restart_metrics"]["confirmed_count"] == 1
    assert round(episode["start_restart_metrics"]["opportunities"][0]["duration_s"], 6) == 0.6
    assert episode["ocr_messages"]["messages"][0]["message"] == "Unreachable block"
    markdown = (tmp_path / "postmortem" / "postmortem.md").read_text()
    assert "### Script execution" in markdown
    assert "### Repeated physical actions" in markdown
    assert "### OCR messages" in markdown
    assert "### Evidence references" not in markdown
    assert "Raw trace:" not in markdown
    assert "evidence_references" in episode
    first_json = (tmp_path / "postmortem" / "postmortem.json").read_bytes()
    first_markdown = (tmp_path / "postmortem" / "postmortem.md").read_bytes()
    run_postmortem(tmp_path)
    assert (tmp_path / "postmortem" / "postmortem.json").read_bytes() == first_json
    assert (tmp_path / "postmortem" / "postmortem.md").read_bytes() == first_markdown
    assert "game_assessments" not in result
    assert "cross_game_assessment" not in result
    assert not (tmp_path / "postmortem" / "script_consolidation.md").exists()


def test_postmortem_preserves_unavailable_scores_as_null(tmp_path):
    _write_trace(tmp_path, "cavebots", "run-1", [
        _event("observation.available", 1.0, observation_id="obs-1")])

    run_postmortem(tmp_path)
    report = json.loads((tmp_path / "postmortem" / "postmortem.json").read_text())

    assert report["episodes"][0]["benchmark_score"]["raw_score"] is None
    assert report["episodes"][0]["benchmark_score"]["normalized_score"] is None
    assert report["games"][0]["benchmark_score"]["raw_score"]["mean"] is None
    assert report["games"][0]["benchmark_score"]["raw_score"]["count"] == 0


def test_benchmark_raw_score_uses_evaluator_best_not_final_current_score(tmp_path):
    _write_trace(tmp_path, "cavebots", "run-1", [
        _event("evaluator.score", 299.0, {"score": 0.25,
            "reading": {"value": 150, "current_value": 139, "best_value": 150},
            "current_score": 139, "best": 150, "normalized_score": 0.25}),
    ])

    run_postmortem(tmp_path)
    report = json.loads((tmp_path / "postmortem" / "postmortem.json").read_text())
    assert report["episodes"][0]["benchmark_score"]["raw_score"] == 150
    assert report["episodes"][0]["benchmark_score"]["normalized_score"] == 0.25


def test_postmortem_correlates_strategic_request_recommendation_and_execution(tmp_path):
    events = [
        _event("observation.available", 0.5, {"screenshot": "screenshots/f-1.jpg"},
            observation_id="obs-1"),
        _event("model.request.created", 1.0, {"request_type": "strategic_scripts",
            "source_observation_id": "obs-1"}, request_id="req-1", event_id="req-event-1"),
        _event("model.response", 2.0, {"request_type": "strategic_scripts", "status": "valid",
            "latency_s": 1.0, "parsed": {"recommended_script_ids": ["script-a"],
                "new_scripts": []}}, request_id="req-1", event_id="resp-event-1"),
        _event("gcastarter.strategic_scripts", 2.1, {"registered_script_ids": ["script-a"]},
            request_id="req-1"),
        _event("gcastarter.script_arbitration", 3.0, {"selected_source":
            "gcastarter_strategic_script", "script_provenance": "strategic_llm",
            "strategic_recommendation_influence": True, "script_id": "script-a",
            "request_id": "req-1", "script_execution_id": "invocation-1",
            "execution_observation_id": "obs-2"}, request_id="req-1",
            script_execution_id="invocation-1", observation_id="obs-2"),
        _event("gcastarter.gameplay_execution_evidence", 3.1, {"request_id": "req-1",
            "script_id": "script-a", "execution_id": "invocation-1",
            "physical_execution_status": "completed", "physical_execution_verified": True,
                "step_index": 0, "required_step_count": 1,
            "physical_execution_record": {"confirmed": True},
            "execution_observation_id": "obs-2", "before_observation_id": "obs-1",
            "after_observation_id": "obs-2"}, request_id="req-1",
            script_execution_id="invocation-1", observation_id="obs-2"),
        _event("model.request.created", 4.0, {"request_type": "strategic_scripts",
            "source_observation_id": "obs-2"}, request_id="req-2", event_id="req-event-2"),
        _event("model.response", 5.0, {"request_type": "strategic_scripts", "status": "failed",
            "latency_s": 1.0}, request_id="req-2", event_id="resp-event-2"),
    ]
    _write_trace(tmp_path, "cavebots", "run-1", events)

    run_postmortem(tmp_path)
    report = json.loads((tmp_path / "postmortem" / "postmortem.json").read_text())
    strategic = report["episodes"][0]["strategic_metrics"]

    assert strategic["submitted_count"] == 2
    assert strategic["completed_count"] == 1
    assert strategic["failed_count"] == 1
    assert strategic["pending_count"] == 0
    assert strategic["recommended_script_count"] == 1
    assert strategic["registered_script_count"] == 1
    assert strategic["executed_script_count"] == 1
    assert strategic["strategic_llm_script_execution_count"] == 1
    assert strategic["direct_recommendation_influence_count"] == 1
    assert strategic["recommended_scripts_executed_percent"] == 100
    assert strategic["request_interval_s"]["p50"] == 3
    assert strategic["latency_s"]["p50"] == 1
    assert strategic["requests"][0]["response_id"] == "resp-event-1"
    assert strategic["requests"][0]["execution_ids"] == ["invocation-1"]


def _spatial_recommendation_events():
    return [
        _event("observation.available", 0.5, observation_id="obs-1"),
        _event("observation.available", 12.0, observation_id="obs-2"),
        _event("model.request.created", 1.0, {"request_type": "strategic_scripts",
            "source_observation_id": "obs-1"}, request_id="req-1"),
        _event("model.response", 2.0, {"request_type": "strategic_scripts",
            "status": "valid", "parsed": {"new_scripts": [
                {"script_id": "spatial-script"}]}}, request_id="req-1"),
        _event("gcastarter.script_arbitration", 11.5, {"selected_source":
            "gcastarter_strategic_script", "script_id": "spatial-script",
            "request_id": "req-1", "script_execution_id": "invocation-1",
            "spatial_recommendation": True,
            "recommendation_source_observation_id": "obs-1",
            "recommendation_screenshot_observation_ids": ["obs-1"],
            "execution_observation_id": "obs-2"}, request_id="req-1",
            script_execution_id="invocation-1", observation_id="obs-2"),
        _event("gcastarter.gameplay_execution_evidence", 11.6,
            {"request_id": "req-1", "script_id": "spatial-script",
                "execution_id": "invocation-1", "physical_execution_status": "completed",
                "physical_execution_verified": True,
                "physical_execution_record": {"confirmed": True}},
            request_id="req-1", script_execution_id="invocation-1",
            observation_id="obs-2"),
    ]


def test_recommendation_freshness_classifies_spatial_execution_beyond_ten_seconds():
    events = _spatial_recommendation_events()

    result = calculate_recommendation_freshness_metrics(events)

    assert len(result["measurements"]) == 1
    assert result["measurements"][0]["spatial_information_status"] == "stale"


def test_postmortem_uses_configured_strategic_interval_for_freshness(tmp_path):
    _write_trace(tmp_path, "cavebots", "run-1", _spatial_recommendation_events())
    (tmp_path / "config.json").write_text(json.dumps({"strategic_prompt": {
        "call_interval_s": 15}}), encoding="utf-8")

    run_postmortem(tmp_path)
    report = json.loads((tmp_path / "postmortem" / "postmortem.json").read_text())
    metrics = report["episodes"][0]["strategic_metrics"]["recommendation_freshness"]

    assert metrics["measurements"][0]["source_to_execution_s"] > 10
    assert metrics["measurements"][0]["spatial_information_status"] == "uncertain"


def test_script_invocations_require_all_confirmed_steps_and_aggregate_by_script():
    steps = [
        {"script_id": "same-script", "script_execution_id": "incomplete", "step_index": 0,
            "status": "completed", "requested_inputs": {"keys": ["A"]},
            "confirmed_physical_inputs": {"keys": ["A"]}},
        {"script_id": "same-script", "script_execution_id": "complete", "step_index": 0,
            "status": "completed", "requested_inputs": {"keys": ["A"]},
            "confirmed_physical_inputs": {"keys": ["A"]}},
        {"script_id": "same-script", "script_execution_id": "complete", "step_index": 1,
            "status": "completed", "requested_inputs": {"keys": ["B"]},
            "confirmed_physical_inputs": {"keys": ["B"]}},
        {"script_id": "failed-script", "script_execution_id": "failed", "step_index": 0,
            "status": "failed", "requested_inputs": {}, "confirmed_physical_inputs": None},
        {"script_id": "interrupted-script", "script_execution_id": "interrupted", "step_index": 0,
            "status": "interrupted", "requested_inputs": {}, "confirmed_physical_inputs": None},
        {"script_id": "unknown-script", "script_execution_id": "unknown", "step_index": 0,
            "status": "completed", "requested_inputs": {}, "confirmed_physical_inputs": {}},
    ]
    events = [
        _event("gcastarter.script_arbitration", 1, {"script_execution_id": "incomplete",
            "script_id": "same-script", "step_count": 2}),
        _event("gcastarter.script_arbitration", 1, {"script_execution_id": "complete",
            "script_id": "same-script", "step_count": 2}),
        _event("gcastarter.script_invocation", 2, {"script_execution_id": "failed",
            "script_id": "failed-script", "state": "failed", "verified": True}),
        _event("gcastarter.script_invocation", 2, {"script_execution_id": "interrupted",
            "script_id": "interrupted-script", "state": "interrupted", "verified": True}),
        _event("gcastarter.script_invocation", 3, {"script_execution_id": "terminal",
            "script_id": "terminal-script", "state": "completed", "verified": True}),
        _event("gcastarter.script_invocation", 3, {"script_execution_id": "unverified-terminal",
            "script_id": "unknown-script", "state": "completed", "verified": False}),
        _event("gcastarter.script_arbitration", 1, {"script_execution_id": "unknown",
            "script_id": "unknown-script"}),
        _event("gcastarter.script_invocation", 3, {"script_execution_id": "unknown",
            "script_id": "unknown-script", "state": "completed", "verified": False}),
        _event("gcastarter.script_arbitration", 1, {"script_execution_id": "terminal",
            "script_id": "terminal-script", "step_count": 3}),
    ]
    metrics = _script_execution_metrics(events, steps, {})

    assert len(metrics["invocations"]) == 7
    by_id = {row["execution_id"]: row for row in metrics["invocations"]}
    assert by_id["incomplete"]["status"] == "partial"
    assert by_id["complete"]["status"] == "completed"
    assert by_id["failed"]["status"] == "failed"
    assert by_id["interrupted"]["status"] == "interrupted"
    assert by_id["terminal"]["status"] == "completed"
    assert by_id["unknown"]["status"] == "partial"
    assert by_id["unverified-terminal"]["status"] == "incomplete"
    aggregate = {row["script_id"]: row for row in metrics["scripts"]}
    assert aggregate["same-script"]["invocation_count"] == 2
    assert aggregate["same-script"]["completed_count"] == 1
    assert aggregate["same-script"]["partial_count"] == 1
    assert aggregate["same-script"]["requested_step_count"] == 4
    assert aggregate["same-script"]["confirmed_step_count"] == 3
    markdown = render_postmortem({"episodes": [{"game_id": "cavebots", "episode_id": "e1",
        "benchmark_score": {}, "script_execution_metrics": metrics, "repeated_actions": []}]})
    assert "4 / 3" in markdown
    assert "| Incomplete |" in markdown


def test_running_invocation_with_verified_intermediate_step_remains_in_progress():
    from tools.gga_postmortem import _strategic_metrics

    events = [
        _event("gcastarter.script_arbitration", 1, {
            "script_execution_id": "running", "script_id": "multi",
            "selected_source": "gcastarter_cpu_script", "dispatched_ms": 100,
            "step_count": 3}),
        _event("gcastarter.gameplay_execution_evidence", 2, {
            "script_execution_id": "running", "script_id": "multi",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 0, "required_step_count": 3, "invocation_state": "in_progress"}),
    ]

    result = _strategic_metrics(events, {})

    assert result["in_progress_script_count"] == 1
    assert result["partial_script_count"] == 0


def test_registered_scripts_require_registration_event_and_proposals_are_separate():
    events = [
        _event("model.request.created", 1, {"request_type": "strategic_scripts"}, request_id="r1"),
        _event("model.response", 2, {"request_type": "strategic_scripts", "status": "valid",
            "parsed": {"new_scripts": [{"script_id": "proposed"}] }}, request_id="r1"),
        _event("gcastarter.strategic_scripts", 2.1, {"registered_script_ids": ["registered"]},
            request_id="r1"),
    ]
    metrics = _strategic_metrics(events, {})

    assert metrics["registered_script_count"] == 1
    assert metrics["proposed_new_script_count"] == 1
    assert metrics["requests"][0]["registered_script_ids"] == ["registered"]
    assert metrics["requests"][0]["proposed_script_ids"] == ["proposed"]


def test_strategic_provenance_and_recommendation_influence_are_counted_separately():
    events = [
        _event("model.request.created", .5, {"request_type": "strategic_scripts"},
            request_id="req"),
        _event("model.response", .6, {"request_type": "strategic_scripts", "status": "valid",
            "parsed": {"recommended_script_ids": ["cpu-script"]}}, request_id="req"),
        _event("gcastarter.script_arbitration", 1, {
            "script_id": "cpu-script", "script_execution_id": "cpu-invocation",
            "selected_source": "notebook_script_explorer", "dispatched_ms": 100,
            "script_provenance": "cpu_generated",
            "strategic_recommendation_influence": True}, request_id="req"),
        _event("gcastarter.script_arbitration", 2, {
            "script_id": "llm-script", "script_execution_id": "llm-invocation",
            "selected_source": "gcastarter_strategic_script", "dispatched_ms": 0,
            "script_provenance": "strategic_llm",
            "strategic_recommendation_influence": False}, request_id="req"),
        _event("gcastarter.gameplay_execution_evidence", 1.5, {
            "request_id": "req", "script_id": "cpu-script",
            "script_execution_id": "cpu-invocation",
            "execution_id": "cpu-invocation",
            "physical_execution_status": "completed",
            "physical_execution_verified": True, "step_index": 0,
            "required_step_count": 1}, request_id="req"),
    ]

    metrics = _strategic_metrics(events, {})

    assert metrics["cpu_generated_script_execution_count"] == 1
    assert metrics["strategic_llm_script_execution_count"] == 0
    assert metrics["direct_recommendation_influence_count"] == 1


def test_lifecycle_recovery_execution_is_separate_from_gameplay_invocations():
    events = [
        _event("gcastarter.script_arbitration", 1, {
            "script_id": "restart-space", "script_execution_id": "recovery",
            "selected_source": "gcastarter_lifecycle_script", "dispatched_ms": 100,
            "script_provenance": "lifecycle_recovery", "execution_kind": "lifecycle_recovery"}),
        _event("gcastarter.gameplay_execution_evidence", 1.1, {
            "script_id": "restart-space", "script_execution_id": "recovery",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 0, "required_step_count": 1}),
        _event("gcastarter.script_arbitration", 2, {
            "script_id": "move", "script_execution_id": "gameplay",
            "selected_source": "gcastarter_cpu_script", "dispatched_ms": 100,
            "script_provenance": "cpu_generated", "execution_kind": "gameplay"}),
        _event("gcastarter.gameplay_execution_evidence", 2.1, {
            "script_id": "move", "script_execution_id": "gameplay",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 0, "required_step_count": 1}),
    ]

    metrics = _strategic_metrics(events, {})

    assert metrics["completed_script_count"] == 2
    assert metrics["completed_gameplay_script_count"] == 1
    assert metrics["completed_lifecycle_recovery_script_count"] == 1
    assert metrics["cpu_generated_script_execution_count"] == 1
    assert metrics["executed_script_count"] == 1


def test_strategic_requests_reconcile_invalidated_failed_completed_and_pending():
    events = [
        _event("model.request.created", .1, {"request_type": "strategic_scripts"},
            request_id="done"),
        _event("model.response", .2, {"request_type": "strategic_scripts", "status": "valid"}, request_id="done"),
        _event("model.request.created", .3, {"request_type": "strategic_scripts"},
            request_id="failed"),
        _event("model.response", .4, {"request_type": "strategic_scripts", "status": "invalid"}, request_id="failed"),
        _event("model.request.created", .5, {"request_type": "strategic_scripts"},
            request_id="stale"),
        _event("model.response", .6, {"request_type": "strategic_scripts", "status": "invalidated"}, request_id="stale"),
        _event("model.request.created", .7, {"request_type": "strategic_scripts"},
            request_id="pending"),
    ]

    metrics = _strategic_metrics(events, {})

    assert (metrics["submitted_count"], metrics["completed_count"],
        metrics["failed_count"], metrics["invalidated_count"],
        metrics["pending_count"]) == (4, 1, 1, 1, 1)


def test_script_contribution_counts_require_complete_verified_invocations():
    events = [
        _event("model.request.created", .5, {"request_type": "strategic_scripts"},
            request_id="req"),
        _event("model.response", .6, {"request_type": "strategic_scripts", "status": "valid",
            "parsed": {"recommended_script_ids": ["cpu"]}}, request_id="req"),
        _event("gcastarter.script_arbitration", 1, {"script_execution_id": "cpu-done",
            "script_id": "cpu", "selected_source": "notebook_script_explorer",
            "dispatched_ms": 100, "script_provenance": "cpu_generated",
            "strategic_recommendation_influence": True, "step_count": 2}, request_id="req"),
        _event("gcastarter.gameplay_execution_evidence", 1.1, {
            "script_execution_id": "cpu-done", "script_id": "cpu",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 0, "required_step_count": 2}),
        _event("gcastarter.gameplay_execution_evidence", 1.2, {
            "script_execution_id": "cpu-done", "script_id": "cpu",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 1, "required_step_count": 2}),
        _event("gcastarter.script_arbitration", 2, {"script_execution_id": "partial",
            "script_id": "llm", "selected_source": "gcastarter_strategic_script",
            "dispatched_ms": 100, "script_provenance": "strategic_llm",
            "step_count": 2}),
        _event("gcastarter.gameplay_execution_evidence", 2.1, {
            "script_execution_id": "partial", "script_id": "llm",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 0, "required_step_count": 2}),
        _event("gcastarter.script_arbitration", 3, {"selected_source": "none",
            "script_id": None, "script_execution_id": None}),
    ]

    metrics = _strategic_metrics(events, {})

    assert metrics["selected_script_count"] == 2
    assert metrics["dispatched_script_count"] == 2
    assert metrics["completed_script_count"] == 1
    assert metrics["partial_script_count"] == 1
    assert metrics["completed_cpu_generated_script_count"] == 1
    assert metrics["completed_strategic_generated_script_count"] == 0
    assert metrics["completed_recommendation_influenced_script_count"] == 1
    assert metrics["selected_action_count"] == 2
    assert metrics["dispatched_action_count"] == 2
    assert metrics["completed_action_count"] == 1


def test_recommendation_influence_uses_recommendation_request_provenance():
    from tools.gga_postmortem import _strategic_metrics

    events = [
        _event("model.request.created", 1.0, {"request_type": "strategic_scripts"},
            request_id="created"),
        _event("model.response", 1.1, {"request_type": "strategic_scripts", "status": "valid",
            "parsed": {"new_scripts": [{"script_id": "script-a"}],
                "recommended_script_ids": []}}, request_id="created"),
        _event("model.request.created", 2.0, {"request_type": "strategic_scripts"},
            request_id="recommended"),
        _event("model.response", 2.1, {"request_type": "strategic_scripts", "status": "valid",
            "parsed": {"recommended_script_ids": ["script-a"], "new_scripts": []}},
            request_id="recommended"),
        _event("gcastarter.script_arbitration", 3.0, {"selected_source":
            "gcastarter_strategic_script", "script_id": "script-a",
            "script_execution_id": "invocation", "request_id": "created",
            "script_origin_request_id": "created",
            "recommendation_request_id": "recommended",
            "applicability_request_id": "recommended",
            "strategic_recommendation_influence": True, "dispatched_ms": 200},
            request_id="created", script_execution_id="invocation"),
        _event("gcastarter.gameplay_execution_evidence", 3.1, {
            "script_execution_id": "invocation", "physical_execution_status": "completed",
            "physical_execution_verified": True, "required_step_count": 1,
            "step_index": 0, "invocation_terminal": True,
            "invocation_status": "completed", "execution_kind": "gameplay",
            "script_provenance": "strategic_llm"}),
    ]
    metrics = _strategic_metrics(events, {})
    assert metrics["completed_recommendation_influenced_script_count"] == 1
    assert metrics["recommended_scripts_executed_percent"] == 100.0


def test_gameplay_execution_evidence_counts_during_unknown_lifecycle_state():
    events = [
        _event("gcastarter.script_arbitration", 1, {"script_execution_id": "unknown-run",
            "script_id": "cpu-script", "selected_source": "notebook_script_explorer",
            "dispatched_ms": 100, "script_provenance": "cpu_generated",
            "lifecycle_state": "unknown"}),
        _event("gcastarter.gameplay_execution_evidence", 1.2, {
            "script_execution_id": "unknown-run", "script_id": "cpu-script",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 0, "required_step_count": 1,
            "lifecycle_state": "unknown", "invocation_terminal": True,
            "invocation_status": "completed", "invocation_state": "completed"}),
        _event("gcastarter.script_arbitration", 2, {"script_execution_id": "unknown-partial",
            "script_id": "cpu-partial", "selected_source": "notebook_script_explorer",
            "dispatched_ms": 100, "script_provenance": "cpu_generated",
            "lifecycle_state": "unknown"}),
        _event("gcastarter.gameplay_execution_evidence", 2.2, {
            "script_execution_id": "unknown-partial", "script_id": "cpu-partial",
            "physical_execution_status": "unverified", "physical_execution_verified": False,
            "step_index": 0, "required_step_count": 1, "lifecycle_state": "unknown",
            "invocation_terminal": True, "invocation_status": "partially_observed",
            "invocation_state": "partially_observed"}),
        _event("gcastarter.script_arbitration", 3, {"script_execution_id": "unknown-progress",
            "script_id": "cpu-progress", "selected_source": "notebook_script_explorer",
            "dispatched_ms": 100, "script_provenance": "cpu_generated",
            "lifecycle_state": "unknown"}),
        _event("gcastarter.gameplay_execution_evidence", 3.2, {
            "script_execution_id": "unknown-progress", "script_id": "cpu-progress",
            "physical_execution_status": "pending", "physical_execution_verified": False,
            "step_index": 0, "required_step_count": 1, "lifecycle_state": "unknown",
            "invocation_terminal": False, "invocation_status": None,
            "invocation_state": "in_progress"})]

    metrics = _strategic_metrics(events, {})

    assert metrics["completed_script_count"] == 1
    assert metrics["completed_cpu_generated_script_count"] == 1
    assert metrics["partial_script_count"] == 1
    assert metrics["in_progress_script_count"] == 1


def test_execution_accounting_uses_provenance_without_strategic_arbitration():
    events = [
        _event("gcastarter.gameplay_execution_evidence", 1, {
            "script_execution_id": "cpu-only", "script_id": "cpu-move",
            "execution_kind": "gameplay", "script_provenance": "cpu_generated",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 0, "required_step_count": 1, "invocation_terminal": True,
            "invocation_status": "completed"}),
        _event("gcastarter.gameplay_execution_evidence", 2, {
            "script_execution_id": "strategic-only", "script_id": "llm-move",
            "execution_kind": "gameplay", "script_provenance": "strategic_llm",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 0, "required_step_count": 1, "invocation_terminal": True,
            "invocation_status": "completed"}),
        _event("gcastarter.gameplay_execution_evidence", 3, {
            "script_execution_id": "recovery-only", "script_id": "start-space",
            "execution_kind": "lifecycle_recovery", "script_provenance": "lifecycle_recovery",
            "physical_execution_status": "completed", "physical_execution_verified": True,
            "step_index": 0, "required_step_count": 1, "invocation_terminal": True,
            "invocation_status": "completed"}),
    ]

    metrics = _strategic_metrics(events, {})

    assert metrics["completed_cpu_generated_script_count"] == 1
    assert metrics["completed_strategic_generated_script_count"] == 1
    assert metrics["completed_recommendation_influenced_script_count"] == 0
    assert metrics["completed_lifecycle_recovery_script_count"] == 1
    assert metrics["completed_gameplay_script_count"] == 2


def test_repeated_actions_filters_singletons_and_keeps_renderer_field_names():
    events = [
        _event("action.execution_feedback", 1, {"actual_input": True, "script_id": "a",
            "held_keys": ["W"], "held_buttons": [], "pointer": [10, 20]}),
        _event("action.execution_feedback", 2, {"actual_input": True, "script_id": "b",
            "held_keys": ["A"], "held_buttons": [], "pointer": [1, 2]}),
        _event("action.execution_feedback", 3, {"actual_input": True, "script_id": "b",
            "held_keys": ["A"], "held_buttons": [], "pointer": [1, 2]}),
    ]
    repeated = _repeated_actions(events)
    report = {"episodes": [{"game_id": "x", "episode_id": "y",
        "benchmark_score": {}, "script_execution_metrics": {"scripts": []},
        "repeated_actions": repeated}]}
    markdown = render_postmortem(report)

    assert len(repeated) == 1
    assert repeated[0]["input_controls"]["keys"] == ["A"]
    assert repeated[0]["target_coordinates"] == [1, 2]
    assert "keys=['A']" in markdown and "target=[1, 2]" in markdown


def test_debug_evidence_is_isolated_by_episode_and_request(tmp_path):
    debug_dir = tmp_path / "gcastarter_debug" / "run_r01_cavebots"
    debug_dir.mkdir(parents=True)
    (debug_dir / "events.jsonl").write_text("\n".join(json.dumps(row) for row in [
        {"event_type": "vlm.request", "episode_id": "episode-a", "request_id": "req-a",
            "payload": {"prompt_ref": "a.json"}},
        {"event_type": "vlm.response", "episode_id": "episode-b", "request_id": "req-b",
            "payload": {"response_ref": "b.json"}},
        {"event_type": "vlm.request", "episode_id": "episode-b", "request_id": "req-a",
            "payload": {"prompt_ref": "wrong.json"}},
    ]) + "\n")
    events = [_event("model.request.created", 1, {"request_type": "strategic_scripts"},
        request_id="req-a")]

    refs = _evidence_references(tmp_path, events, "run", "episode-a", "cavebots")

    assert [row["request_id"] for row in refs["strategic_prompt_responses"]] == ["req-a"]
    assert refs["strategic_prompt_responses"][0]["prompt"]["path"] == (
        "gcastarter_debug/run_r01_cavebots/a.json")


def _score_report(version, values):
    return {"benchmark_version": version, "benchmark_identity": {
        "games": ["cavebots"], "duration_s_per_game": 300.0,
        "runs": len(values), "seed": 67, "evaluation_mode": "score",
        "artifact_profile": "lean", "strategic_model": {"cpu_only": False, "backend": None,
            "model_id": "test", "reasoning_effort": None, "max_tokens": None,
            "timeout_s": None, "endpoint_fingerprint": None},
        "ppocr_enabled": True, "debug_enabled": False,
        "eval_start_restart": False, "start_restart_opportunity_limit": 5,
        "script_execution": {"explorer_seed": None},
        "strategic_prompt": {"call_interval_s": 10.0,
            "initial_wait_s": None,
            "screenshot_interval_s": None, "max_screenshots": None,
            "max_images": None, "max_scripts": None, "max_words": None,
            "variant": None}},
        "episodes": [{"game_id": "cavebots",
        "benchmark_score": {"normalized_score": score}} for score in values]}


def test_score_comparison_reverts_statistically_significant_deterioration():
    result = compare_score_repetitions(_score_report("V2", [0.10, 0.11, 0.12, 0.13, 0.14]), {
        "current_working": {"version": "V1", "report": _score_report(
            "V1", [0.49, 0.50, 0.51, 0.52, 0.53])}})

    comparison = result["comparisons"][0]
    assert result["decision"] == "revert"
    assert comparison["decision"] == "revert"
    assert comparison["candidate_version"] == "V2"
    assert comparison["reference_version"] == "V1"
    assert comparison["candidate_repetition_count"] == 5
    assert comparison["reference_repetition_count"] == 5
    assert comparison["p_value"] < 0.05
    assert comparison["score_difference"] < 0


def test_score_comparison_retains_improvement_and_equal_inconclusive_result():
    improved = compare_score_repetitions(_score_report("V2", [0.7, 0.72, 0.71, 0.73]), {
        "best_performing": {"version": "V1", "report": _score_report(
            "V1", [0.5, 0.52, 0.51, 0.53])}})
    equal = compare_score_repetitions(_score_report("V2", [0.5, 0.5, 0.5]), {
        "best_performing": {"version": "V1", "report": _score_report(
            "V1", [0.5, 0.5, 0.5])}})

    assert improved["decision"] == "retain"
    assert improved["comparisons"][0]["p_value"] >= 0.05
    assert equal["decision"] == "inconclusive"
    assert equal["comparisons"][0]["p_value"] is None
    assert equal["comparisons"][0]["reason"] == "undefined_welch_result"


def test_score_comparison_rejects_different_benchmark_configurations():
    candidate = _score_report("V2", [0.7, 0.72, 0.71, 0.73])
    reference = _score_report("V1", [0.5, 0.52, 0.51, 0.53])
    reference["benchmark_identity"]["strategic_prompt"]["call_interval_s"] = 20.0

    result = compare_score_repetitions(candidate, {
        "current_working": {"version": "V1", "report": reference}})

    assert result["decision"] == "inconclusive"
    assert result["comparisons"][0]["reason"] == (
        "benchmark_configuration_mismatch_or_unavailable")


def test_benchmark_identity_fingerprints_endpoint_without_retaining_its_url():
    from tools.gga_postmortem import _benchmark_identity

    config = {"games": ["cavebots"], "duration_s_per_game": 300.0,
        "runs": 1, "seed": 67, "strategic_model": {
            "backend": "gamescaling", "model_id": "model", "endpoint":
                "https://private.example/v1?token=secret", "timeout_s": 30},
        "strategic_prompt": {"call_interval_s": 10}}
    identity = _benchmark_identity(config)

    assert identity is not None
    assert identity["strategic_model"]["endpoint_fingerprint"]
    assert "private.example" not in str(identity)
    assert "secret" not in str(identity)
    assert identity["strategic_model"]["timeout_s"] == 30
    config["strategic_model"]["endpoint"] = (
        "https://private.example/v1?api-version=2026-01&token=other")
    second_identity = _benchmark_identity(config)
    assert second_identity["strategic_model"]["endpoint_fingerprint"] != \
        identity["strategic_model"]["endpoint_fingerprint"]
    assert "api-version" not in str(identity)


def test_score_comparison_is_inconclusive_with_insufficient_samples():
    result = compare_score_repetitions(_score_report("V2", [0.3]), {
        "current_working": {"version": "V1", "report": _score_report("V1", [0.5, 0.6])}})

    assert result["decision"] == "inconclusive"
    assert result["comparisons"][0]["decision"] == "inconclusive"
    assert result["comparisons"][0]["p_value"] is None

    no_shared_game = compare_score_repetitions(_score_report("V2", [0.3]), {
        "current_working": {"version": "V1", "report": {"episodes": [{
            "game_id": "asteroid_capitalist", "benchmark_score": {
                "normalized_score": 0.6}}]}}})
    assert no_shared_game["decision"] == "inconclusive"
    assert no_shared_game["comparisons"][0]["score_difference"] is None


def test_score_comparison_requests_more_repetitions_if_either_reference_is_insufficient():
    candidate = _score_report("V3", [0.7, 0.71, 0.72])
    result = compare_score_repetitions(candidate, {
        "current_working": {"version": "V2", "report": _score_report(
            "V2", [0.5, 0.51, 0.52])},
        "best_performing": {"version": "V1", "report": _score_report("V1", [0.8])}})

    by_role = {row["reference_role"]: row["decision"] for row in result["comparisons"]}
    assert by_role["current_working"] == "retain"
    assert by_role["best_performing"] == "inconclusive"
    assert result["decision"] == "inconclusive"


def test_postmortem_compares_current_and_best_references_and_renders_decision(tmp_path):
    for index, score in enumerate((0.10, 0.11, 0.12, 0.13, 0.14)):
        _write_trace(tmp_path, "cavebots", f"candidate-{index}", [
            _event("evaluator.score", 1, {"raw_score": 10 + index,
                "normalized_score": score})])

    (tmp_path / "config.json").write_text(json.dumps({
        "games": ["cavebots"], "duration_s_per_game": 300.0,
        "runs": 5, "seed": 67, "evaluation_mode": "score",
        "artifact_profile": "lean",
        "strategic_model": {"model_id": "test"},
        "strategic_prompt": {"call_interval_s": 10.0}}), encoding="utf-8")

    best_dir = tmp_path / "best-reference"
    (best_dir / "postmortem").mkdir(parents=True)
    (best_dir / "config.json").write_text(json.dumps({
        "benchmark_version": "V1-GCA-Starter"}), encoding="utf-8")
    best_report = _score_report(None, [0.69, 0.70, 0.71, 0.72, 0.73])
    (best_dir / "postmortem" / "postmortem.json").write_text(
        json.dumps(best_report), encoding="utf-8")

    run_postmortem(tmp_path, candidate_version="V3", reference_postmortems={
        "current_working": {"version": "V2", "report": _score_report(
            "V2", [0.49, 0.50, 0.51, 0.52, 0.53])},
        "best_performing": {"path": best_dir}})

    report = json.loads((tmp_path / "postmortem" / "postmortem.json").read_text())
    markdown = (tmp_path / "postmortem" / "postmortem.md").read_text()
    comparison = report["score_comparison"]
    assert comparison["decision"] == "revert"
    assert {item["reference_role"] for item in comparison["comparisons"]} == {
        "current_working", "best_performing"}
    assert all(item["candidate_version"] == "V3" for item in comparison["comparisons"])
    assert {item["reference_version"] for item in comparison["comparisons"]} == {"V1", "V2"}
    assert "## Reference comparison" in markdown
    assert "Decision: **revert**" in markdown


def test_postmortem_pools_additional_candidate_repetitions(tmp_path):
    _write_trace(tmp_path, "cavebots", "candidate-1", [
        _event("evaluator.score", 1, {"normalized_score": 0.10})])
    extra_path = tmp_path / "extra" / "postmortem.json"
    extra_path.parent.mkdir()
    extra_path.write_text(json.dumps(_score_report("V3", [0.11])), encoding="utf-8")

    run_postmortem(tmp_path, candidate_version="V3",
        candidate_repetition_postmortems=[extra_path], reference_postmortems={
            "current_working": {"version": "V2", "report": _score_report(
                "V2", [0.49, 0.50, 0.51])}})

    report = json.loads((tmp_path / "postmortem" / "postmortem.json").read_text())
    assert report["score_comparison"]["comparisons"][0]["candidate_repetition_count"] == 2
