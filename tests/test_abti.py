import json
from datetime import datetime, timezone
import pytest

from tools.abti.analysis import (analyse_artifacts, regenerate_reports, _validate_investigation,
                                 _behaviour_summary, _compare, _configuration_mismatches)
from tools.abti.checks import CHECKS, run_checks
from gca.benchmark_results import append_gga_result_row
from tools.trace.dashboard import create_app
from fastapi.testclient import TestClient
import tools.abti.analysis as abti_analysis
from tools.abti.cli import _default_run_id


@pytest.fixture(autouse=True)
def isolate_abti_repository_outputs(tmp_path, monkeypatch):
    monkeypatch.setattr(abti_analysis, "ROOT", tmp_path / "repository")
    monkeypatch.setattr(abti_analysis, "REGISTRY_DIR", tmp_path / "registry")


def test_default_run_id_uses_utc_year_month_day_hour_minute():
    now = datetime(2026, 12, 1, 14, 30, 59, tzinfo=timezone.utc)
    assert _default_run_id(now) == "20261201_1430"


def test_registry_has_one_hundred_stable_checks():
    assert len(CHECKS) == 100
    assert len({check.check_id for check in CHECKS}) == 100
    assert CHECKS[0].check_id == "F1-01"
    assert CHECKS[-1].check_id == "B-06"


def test_every_registered_check_returns_a_defined_status():
    rows = run_checks([])
    assert len(rows) == 100
    assert {row.check_id for row in rows} == {check.check_id for check in CHECKS}
    assert {row.status for row in rows} == {"INSUFFICIENT_EVIDENCE"}


def test_integrity_check_detects_duplicate_event_id():
    events = [
        {"schema_version": 1, "event_id": "same", "event_type": "x", "sequence": 1, "payload": {}},
        {"schema_version": 1, "event_id": "same", "event_type": "x", "sequence": 2, "payload": {}},
    ]
    result = next(row for row in run_checks(events, selected={"T-02"}) if row.check_id == "T-02")
    assert result.status == "FAIL"
    assert result.occurrence_count == 1


def test_latency_threshold_is_configurable_and_protocol_check_validates_config():
    events = [{"schema_version": 1, "sequence": 1, "event_id": "obs", "event_type": "observation.available",
        "elapsed_gameplay_s": 1.0, "payload": {"screenshot_capture_latency_s": 0.2}},
        {"schema_version": 1, "sequence": 2, "event_id": "obs2", "event_type": "observation.available",
        "elapsed_gameplay_s": 2.0, "payload": {"screenshot_capture_latency_s": 0.8}}]
    warning = next(row for row in run_checks(events, selected={"F7-03"}) if row.check_id == "F7-03")
    assert warning.status == "WARNING"
    passed = next(row for row in run_checks([], selected={"B-01"}, config={
        "benchmark_version": "V8-300s", "duration_s_per_game": 300, "seed": 67,
        "runs": 1, "headless": True}) if row.check_id == "B-01")
    assert passed.status == "PASS"


def test_model_failure_check_ignores_unrelated_cancelled_lifecycle():
    events = [
        {"event_id": "proposal", "event_type": "proposal.lifecycle", "payload": {"state": "cancelled"}},
        {"event_id": "model", "event_type": "model.inference_lifecycle", "payload": {
            "request_id": "request-1", "state": "cancelled", "reason": "user requested cancellation"}},
    ]
    row = next(row for row in run_checks(events, selected={"M-04"}) if row.check_id == "M-04")
    assert row.status == "WARNING"
    assert row.occurrence_count == 1


def test_episode_end_inference_cancellation_is_expected_and_deduplicated():
    events = [
        {"event_type": "model.inference_lifecycle", "event_id": "schedule", "payload": {
            "request_id": "r1", "state": "submitted"}},
        {"event_type": "model.response", "event_id": "response", "payload": {
            "request_id": "r1", "state": "cancelled"}},
        {"event_type": "model.inference_lifecycle", "event_id": "cancel", "payload": {
            "request_id": "r1", "state": "cancelled", "reason": "request cancelled by episode lifecycle"}},
    ]
    row = next(row for row in run_checks(events, selected={"M-04"}) if row.check_id == "M-04")
    assert row.status == "PASS"
    assert row.observed_value["unique_requests"] == 1


def test_v71_configuration_profile_detects_recorded_strategic_run():
    config = json.loads((
        __import__("pathlib").Path("data/experiments/V7.1/20261201_1331/config.json")
    ).read_text())
    mismatches = _configuration_mismatches(config)
    assert {item["field"] for item in mismatches} >= {
        "hybrid_config", "hybrid_response_mode", "response_contract_version"}
    events = [{"schema_version": 1, "event_id": "config", "event_type": "episode.started",
        "sequence": 1, "payload": {}}]
    row = next(row for row in run_checks(events, selected={"B-01"}, config=config)
               if row.check_id == "B-01")
    assert row.status == "FAIL"


def test_score_progression_uses_evaluator_current_and_best_values(tmp_path):
    root = tmp_path / "run"
    root.mkdir()
    summary = _behaviour_summary({root: [
        {"event_id": "score1", "event_type": "evaluator.score", "elapsed_gameplay_s": 1,
         "payload": {"reading": {"value": 3}, "best": 3}},
        {"event_id": "score2", "event_type": "evaluator.score", "elapsed_gameplay_s": 2,
         "payload": {"reading": {"value": 2}, "best": 3}},
    ]}, root)
    assert summary["run"]["score_progression"] == [
        {"elapsed_s": 1, "current_score": 3, "best_score": 3,
         "source": "evaluator_only", "event_id": "score1"},
        {"elapsed_s": 2, "current_score": 2, "best_score": 3,
         "source": "evaluator_only", "event_id": "score2"},
    ]


def test_reference_comparison_preserves_exact_labels_and_flags_invalid_version(tmp_path):
    current = {"config": {"benchmark_version": "V7.1", "duration_s_per_game": 300,
        "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"],
        "runs": 1, "seed": 67, "agent": "hybrid", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "hybrid_config": None,
        "hybrid_response_mode": "strategic", "headless": True,
        "enabled_capabilities": {}}, "benchmark": {"aggregate_score": 0.1},
        "behaviour_by_game": {}}
    reference = tmp_path / "V7" / "ref"
    reference.mkdir(parents=True)
    (reference / "results.json").write_text(json.dumps({"aggregate_score": 0.2,
        "config": {"benchmark_version": "V7", "duration_s_per_game": 300,
            "games": current["config"]["games"], "runs": 1, "seed": 67,
            "agent": "hybrid", "model": "game2player-4b", "reasoning_effort": "medium",
            "hybrid_config": "V7", "hybrid_response_mode": "v7-coaching"}, "runs": []}))
    comparison = _compare(current, [reference])[0]
    assert comparison["reference_label"] == "V7"
    assert comparison["classification"] == "invalid_current_configuration"
    assert comparison["compatible"] is False


def test_missing_trace_produces_explicit_evidence_gap(tmp_path):
    (tmp_path / "config.json").write_text("{}")
    data = analyse_artifacts(tmp_path, selected={"F1-01"})
    assert [row["check_id"] for row in data["checks"]] == ["F1-01"]
    assert data["checks"][0]["status"] == "NOT_APPLICABLE"
    assert (tmp_path / "abti" / "trace-analysis.md").is_file()


def test_legacy_trace_reconstruction_and_report_generation(tmp_path):
    episode = tmp_path / "episodes" / "old_game"
    episode.mkdir(parents=True)
    (episode / "decisions.jsonl").write_text(json.dumps({"elapsed_s": 1.0, "game_id": "sample"}) + "\n")
    (tmp_path / "results.json").write_text(json.dumps({"aggregate_score": 0.5, "runs": []}))
    data = analyse_artifacts(tmp_path, selected={"F7-04"})
    assert data["trace_summary"]["events"] == 1
    assert data["checks"][0]["status"] == "INSUFFICIENT_EVIDENCE"
    assert (tmp_path / "abti" / "benchmark-report.md").is_file()


def test_markdown_reports_are_mirrored_and_regeneration_updates_both_copies(tmp_path, monkeypatch):
    repository = tmp_path / "repo"
    run = repository / "data" / "experiments" / "V8" / "run-123"
    run.mkdir(parents=True)
    registry = tmp_path / "registry"
    monkeypatch.setattr(abti_analysis, "ROOT", repository)
    monkeypatch.setattr(abti_analysis, "REGISTRY_DIR", registry)
    (run / "results.json").write_text(json.dumps({
        "aggregate_score": 0.25, "runs": []
    }))

    analyse_artifacts(run, selected={"F1-01"})
    artifact_reports = run / "abti"
    git_reports = repository / "abti" / "run-123"
    names = ("abti-summary.md", "benchmark-report.md", "trace-analysis.md", "improvements.md")
    assert git_reports.is_dir()
    assert all((artifact_reports / name).read_bytes() == (git_reports / name).read_bytes()
               for name in names)

    saved_analysis = json.loads((artifact_reports / "analysis.json").read_text())
    saved_analysis["benchmark"]["aggregate_score"] = 0.75
    (artifact_reports / "analysis.json").write_text(json.dumps(saved_analysis))
    regenerate_reports(run)
    assert all((artifact_reports / name).read_bytes() == (git_reports / name).read_bytes()
               for name in names)
    assert "0.75" in (git_reports / "benchmark-report.md").read_text()


def test_dashboard_serves_completed_abti_analysis(tmp_path):
    episode = tmp_path / "V7-300s" / "run" / "episodes" / "run_r01_off_line"
    episode.mkdir(parents=True)
    (episode / "trace.jsonl").write_text(json.dumps({"schema_version": 1, "sequence": 1,
        "event_id": "evt1", "event_type": "episode.started", "game_id": "off_line", "payload": {}}) + "\n")
    run = episode.parent.parent
    (run / "abti").mkdir()
    (run / "abti" / "analysis.json").write_text(json.dumps({"checks": [{"check_id": "T-01", "status": "PASS"}]}))
    with TestClient(create_app(tmp_path)) as client:
        result = client.get("/api/runs/V7-300s/run").json()
    assert result["abti"]["checks"][0]["check_id"] == "T-01"


def test_300_second_results_are_appended_in_separate_section(tmp_path):
    path = tmp_path / "benchmark-results.md"
    path.write_text("# Results\n\n## Historical 600-second results\n\n| Version | Example |\n|---|---|\n| V7 | preserved |\n")
    result = {"config": {"agent": "cpu-explorer", "games": []}, "runs": [{"games": []}],
        "aggregate_score": 0.0}
    append_gga_result_row(result, "V8", path, protocol="300s")
    text = path.read_text()
    assert "| V7 | preserved |" in text
    assert "## 300-second results" in text
    assert "| V8 |" in text


def test_investigation_response_validation_rejects_malformed_findings():
    with pytest.raises(ValueError, match="confidence"):
        _validate_investigation({"findings": [{"classification": "confirmed_defect", "title": "x",
            "recommendation": "fix", "root_cause_assessment": "root cause", "minimal_correction": "change it",
            "priority": "high", "files": ["tools/abti/checks.py"], "functions": ["run_checks"],
            "related_checks": ["M-04"],
            "tests": ["tests/test_abti.py"], "acceptance_criteria": ["passes"],
            "evidence": ["trace.jsonl"], "reproduction": ["run the analyser"], "confidence": 3}]})


def test_issue_recurrence_keeps_stable_id_and_updates_versions(tmp_path, monkeypatch):
    registry = tmp_path / "registry"
    monkeypatch.setattr(abti_analysis, "REGISTRY_DIR", registry)
    run = tmp_path / "run"
    episode = run / "episodes" / "sample_game"
    episode.mkdir(parents=True)
    events = [
        {"schema_version": 1, "sequence": 1, "event_id": "duplicate", "event_type": "x", "payload": {}},
        {"schema_version": 1, "sequence": 2, "event_id": "duplicate", "event_type": "x", "payload": {}},
    ]
    (episode / "trace.jsonl").write_text("\n".join(json.dumps(x) for x in events) + "\n")
    config = {"benchmark_version": "V8-300s", "duration_s_per_game": 300, "seed": 67, "runs": 1, "headless": True}
    (run / "config.json").write_text(json.dumps(config))
    analyse_artifacts(run, selected={"T-02"})
    config["benchmark_version"] = "V9-300s"
    (run / "config.json").write_text(json.dumps(config))
    analyse_artifacts(run, selected={"T-02"})
    rows = [line for line in (registry / "issue-registry.md").read_text().splitlines() if line.startswith("| ABTI-")]
    assert len(rows) == 1
    assert "V8-300s / V9-300s" in rows[0]
    assert "| 2 |" in rows[0]

