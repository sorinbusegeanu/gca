from __future__ import annotations

import json

from tools.gga_postmortem import run_postmortem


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
    assert episode["benchmark_score"]["raw_score"] == 8
    assert episode["benchmark_score"]["normalized_score"] == 0.4
    assert episode["benchmark_score"]["progression"][0]["elapsed_s"] == 0.5
    assert episode["benchmark_score"]["peak_gameplay_score"] == 9
    assert episode["benchmark_score"]["final_gameplay_score"] == 9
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
    assert "Raw trace:" in markdown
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
            "gcastarter_strategic_script", "script_id": "script-a",
            "request_id": "req-1", "script_execution_id": "invocation-1",
            "execution_observation_id": "obs-2"}, request_id="req-1",
            script_execution_id="invocation-1", observation_id="obs-2"),
        _event("gcastarter.gameplay_execution_evidence", 3.1, {"request_id": "req-1",
            "script_id": "script-a", "execution_id": "invocation-1",
            "physical_execution_status": "completed", "physical_execution_verified": True,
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
    assert strategic["recommended_scripts_executed_percent"] == 100
    assert strategic["request_interval_s"]["p50"] == 3
    assert strategic["latency_s"]["p50"] == 1
    assert strategic["requests"][0]["response_id"] == "resp-event-1"
    assert strategic["requests"][0]["execution_ids"] == ["invocation-1"]
