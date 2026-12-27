import json
from pathlib import Path

import pytest

from tools.abti import staged


def test_classification_guidance_keeps_implemented_defects_in_current_version():
    guidance = staged.CLASSIFICATION_GUIDANCE
    assert "implemented capability behaves incorrectly" in guidance
    assert "recommend a correction to the current implementation version" in guidance
    assert "necessary capability is not implemented" in guidance
    assert "not classify a functional defect" in guidance
    assert "enabled and implemented" in guidance
    assert "optimization opportunities" in guidance
    assert "only for genuinely unimplemented" in guidance
    assert set(staged.ISSUE_SCHEMA["properties"]) == set(staged.ISSUE_SCHEMA["required"])


def test_namespaced_finding_ids_are_valid_and_have_portable_artifact_paths():
    classification = {"issues": [issue("blarglike:reusable_behavior_effect_unverified")],
        "decision_assessments": []}

    validated = staged.validate_and_consolidate_classification(
        classification, staged.roadmap_versions(), current_version="V10.2.54")

    assert validated["issues"][0]["issue_id"] == "blarglike:reusable_behavior_effect_unverified"
    assert staged._issue_artifact_slug(validated["issues"][0]["issue_id"]) == \
        "blarglike~3Areusable_behavior_effect_unverified"


def test_completed_investigation_accepts_exact_trace_id_without_label_prefix():
    completed = result()
    completed["confirmed_evidence"] = "Trace event 679bae715d60437598aa2f3ebf0de6c5 confirms the failure."
    staged.validate_investigation(completed, staged.roadmap_versions(), current_version="V10.2.16")


def test_classification_evidence_bounds_verbose_diagnostics_and_trace_payloads():
    from tools.abti.staged import _classification_decision_windows, _compact_functional_classification

    diagnostic = {"per_game": {"game-a": {"groups": {
        "G3": {"event_count": 10, "selected_behaviours": [
            {"event_id": "ev-1", "action": "right", "huge_debug_dump": "x" * 100_000}],
            "reusable_behavior_pipeline": {"candidate_count": 2, "cpu_selected_count": 1,
                "candidate_records": [{"candidate_id": "behavior-1", "score_components": {"switching_cost": .03}}]},
            "visual_assessment_coverage": {"behavior_transition_observations": 10,
                "visual_judgments_returned": 2},
            "private_image_bytes": "x" * 100_000},
        "G5": {"objective_reward_pipeline": {"measurements": 20,
            "debug": "x" * 100_000}, "valid_measurements": 0}},
        "findings": [{"finding_id": "game-a:G5:no_valid_measurements"}]}}}
    compact = _compact_functional_classification(diagnostic)
    assert len(json.dumps(compact).encode()) < 10_000
    assert compact["game-a"]["groups"]["G3"]["selected_behaviours_samples"][0]["event_id"] == "ev-1"
    assert compact["game-a"]["groups"]["G3"]["reusable_behavior_pipeline"]["cpu_selected_count"] == 1
    assert compact["game-a"]["groups"]["G3"]["visual_assessment_coverage"][
        "behavior_transition_observations"] == 10

    windows = [{"game_id": "game-a", "episode_id": "ep-1", "classification": "ineffective",
        "observation_id": "obs-1", "component": "cpu", "screenshot_ref": "episodes/ep-1/frame.png",
        "events": [{"event_id": f"ev-{i}", "event_type": "agent.decision",
            "payload": {"action": {"key": "right"}, "debug_image": "x" * 100_000}}
            for i in range(20)]} for _ in range(30)]
    bounded = _classification_decision_windows({"component_trace_windows": windows})
    assert len(bounded) == 24
    assert all(len(row["events"]) <= 6 for row in bounded)
    assert len(json.dumps(bounded).encode()) < 100_000


def test_visual_assessment_attachments_include_exact_paired_frames_and_provenance(tmp_path):
    from tools.abti.staged import _classification_visual_attachments

    before = tmp_path / "episodes" / "ep-1" / "screenshots" / "pre.jpg"
    after = tmp_path / "episodes" / "ep-1" / "screenshots" / "post.jpg"
    before.parent.mkdir(parents=True)
    before.write_bytes(b"before")
    after.write_bytes(b"after")
    data = {"component_trace_windows": [{"game_id": "blarglike", "episode_id": "ep-1",
        "component": "cpu", "observation_id": "obs-4", "behavior_type": "follow_target",
        "behavior_selected_by_cpu": True,
        "action_screenshot_pair": {
            "pre_action": {"path": "episodes/ep-1/screenshots/pre.jpg"},
            "post_action": {"path": "episodes/ep-1/screenshots/post.jpg"},
            "execution_ids": ["exec-5"]},
        "events": [{"event_type": "cpu.action_selection", "event_id": "event-3"}]}]}

    images, records = _classification_visual_attachments(data, tmp_path)

    assert images == [before.resolve(), after.resolve()]
    assert records == [{"game_id": "blarglike", "episode_id": "ep-1", "component": "cpu",
        "observation_id": "obs-4", "behavior_type": "follow_target",
        "behavior_selected_by_cpu": True, "event_id": "event-3", "execution_ids": ["exec-5"],
        "images": [{"index": 1, "role": "pre_action", "path": "episodes/ep-1/screenshots/pre.jpg"},
            {"index": 2, "role": "post_action", "path": "episodes/ep-1/screenshots/post.jpg"}]}]


def test_visual_assessment_attachments_reject_missing_and_outside_artifact_paths(tmp_path):
    from tools.abti.staged import _classification_visual_attachments

    outside = tmp_path.parent / "outside.jpg"
    outside.write_bytes(b"outside")
    data = {"component_trace_windows": [{"game_id": "blarglike", "episode_id": "ep-1",
        "observation_id": "obs-4", "behavior_type": "follow_target",
        "screenshot_ref": str(outside), "action_screenshot_pair": {
            "pre_action": {"path": "missing.jpg"}, "post_action": None}}]}

    images, records = _classification_visual_attachments(data, tmp_path)

    assert images == []
    assert records == []


def test_classification_retry_preserves_supported_visual_assessment_over_unclear_duplicate():
    from tools.abti.staged import _merge_decision_assessments

    judged = {"game_id": "blarglike", "event_id": "evt-1", "observation_id": "obs-1",
        "component": "cpu", "visual_appropriateness": "inappropriate", "confidence": 0.9,
        "visual_evidence_basis": "pre/post images show no movement"}
    retry_unclear = {**judged, "visual_appropriateness": "unclear", "confidence": 0.3,
        "visual_evidence_basis": "image contents unavailable"}

    merged = _merge_decision_assessments([retry_unclear], [judged])

    assert merged == [judged]


def test_current_patch_version_is_valid_defect_target_but_not_roadmap_milestone():
    classification = {
        "issues": [issue("BUG-TEST")],
        "decision_assessments": [],
    }
    classification["issues"][0]["roadmap_milestone"] = "V10.2"
    classification["issues"][0]["target_version"] = "V10.2.2"
    versions = {"V8.2", "V10.2", "V10.3"}

    staged.validate_classification(classification, versions, current_version="V10.2.2")

    classification["issues"][0]["roadmap_milestone"] = "V10.2.2"
    with pytest.raises(ValueError, match="roadmap_milestone"):
        staged.validate_classification(classification, versions, current_version="V10.2.2")


def test_current_patch_target_is_not_accepted_for_non_defect_classification():
    classification = {"issues": [issue("GAP-TEST")], "decision_assessments": []}
    classification["issues"][0].update(category="CAPABILITY_GAP",
        roadmap_milestone="V10.2", target_version="V10.2.2")

    with pytest.raises(ValueError, match="target_version"):
        staged.validate_classification(classification, {"V8.2", "V10.2"}, current_version="V10.2.2")
from threading import Barrier


def test_issue_timeout_allocation_prioritizes_severity_and_evidence_complexity():
    issues = [
        {"issue_id": "critical", "severity": "critical"},
        {"issue_id": "low", "severity": "low"},
    ]

    allocations = staged.allocate_issue_timeouts(
        issues, {"critical": 3.0, "low": 1.0}, available_s=600, max_call_s=200)

    assert allocations == {"critical": 200, "low": 200}


def test_issue_timeout_allocation_defers_when_full_200_second_budget_is_unavailable():
    allocations = staged.allocate_issue_timeouts(
        [{"issue_id": "one", "severity": "high"}], {}, available_s=199,
        max_call_s=200)

    assert allocations == {}


def test_issue_investigation_ranking_uses_expected_score_impact_before_severity():
    issues = [
        issue("low-impact-critical"),
        issue("high-impact-medium"),
    ]
    issues[0].update(severity="critical", expected_normalized_score_impact="low_potential")
    issues[1].update(severity="medium", expected_normalized_score_impact="high_potential")

    ranked = staged.rank_issues(issues, previous_items={}, rerun=())

    assert [row["issue_id"] for row in ranked] == ["high-impact-medium", "low-impact-critical"]


def test_completed_investigation_requires_trace_and_source_references():
    invalid = result() | {"confirmed_evidence": "the measurement failed",
        "source": "the objective reward module"}

    with pytest.raises(ValueError, match="trace event or observation reference"):
        staged.validate_investigation(invalid, {"V8.1"}, current_version="V8.1")

    invalid = result() | {"confirmed_evidence": "trace.jsonl event_id=event-12",
        "source": "the objective reward module"}
    with pytest.raises(ValueError, match="repository source reference"):
        staged.validate_investigation(invalid, {"V8.1"}, current_version="V8.1")


def test_completed_investigation_accepts_function_names_near_repository_paths():
    completed = result() | {
        "source": ("Source functions: `refresh_entity_candidates` and CPU selection trace emission "
            "in harnesses/hybrid.py; `AdaptiveExplorer._score_candidate` and switching-cost "
            "calculation in harnesses/cpu/adaptive_explorer.py.")
    }

    staged.validate_investigation(completed, staged.roadmap_versions(), current_version="V10.2.34")
    assert staged._validated_saved_completion(
        completed, staged.roadmap_versions(), current_version="V10.2.34") == completed


def test_completed_investigation_accepts_path_colon_function_source_reference():
    completed = result() | {
        "source": "harnesses/cpu/behaviors.py:follow_target and "
            "tests/test_gcav4.py:test_visual_descriptor_is_primary_and_motion_is_fallback"}

    staged.validate_investigation(completed, staged.roadmap_versions(), current_version="V10.2.54")


def test_resume_promotes_saved_complete_investigation_after_validation_gap(tmp_path, monkeypatch):
    calls = []
    incomplete = result() | {"status": "incomplete"}

    def first_call(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        return {"issues": [issue("G3-RECOVERY")]} if directory.name == "classification" else incomplete

    monkeypatch.setattr(staged, "codex_call", first_call)
    opts = dict(model="m", reasoning="medium", output=tmp_path/"out", max_issues=1)
    staged.run(dataset(), tmp_path, [], **opts)
    output = tmp_path / "out"
    saved = result() | {"source": (
        "Source function: `refresh_entity_candidates` in harnesses/hybrid.py; "
        "`AdaptiveExplorer._score_candidate` in harnesses/cpu/adaptive_explorer.py.")}
    staged.atomic_json(output/"calls"/"G3-RECOVERY"/"last_response.json", saved)
    calls.clear()

    def should_reuse(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        raise AssertionError("a valid saved completion should be promoted without a new model call")

    monkeypatch.setattr(staged, "codex_call", should_reuse)
    resumed = staged.run(dataset(), tmp_path, [], **opts)

    assert calls == []
    assert resumed["issues"][0]["investigation_status"] == "complete"
    assert resumed["investigation_counts"]["complete"] == 1
    assert json.loads((output/"issues"/"G3-RECOVERY.json").read_text())["status"] == "complete"


def test_investigation_result_is_not_reused_when_issue_id_is_reassigned():
    old_issue = {"issue_id": "V10.2.34-01", "title": "Lifecycle ownership timeout",
        "category": "DEFECT", "source": "harnesses/lifecycle.py:VisualLifecycleManager.observe"}
    new_issue = {"issue_id": "V10.2.34-01", "title": "Behavior selection fails before arbitration",
        "category": "INVESTIGATION", "source": "harnesses/hybrid.py:HybridHarness.decide"}
    previous = {"fingerprint": "old-evidence", "issue_identity": staged._issue_identity(old_issue)}

    assert not staged._prior_result_matches_issue(previous, new_issue, "new-evidence")
    assert staged._prior_result_matches_issue(previous, old_issue, "new-evidence")


def test_explicit_issue_rerun_overrides_classification_investigation_eligibility():
    issue = {"issue_id": "V10.2.34-01", "needs_investigation": False,
        "expected_normalized_score_impact": "high_potential", "blocks_progression": True,
        "severity": "high", "investigation_priority": "high"}

    assert staged.rank_issues([issue], previous_items={}, rerun=(issue["issue_id"],)) == [issue]
    assert staged.rank_issues([issue], previous_items={}, rerun=()) == []


def test_parallel_issue_jobs_overlap():
    barrier = Barrier(2)

    def meet():
        barrier.wait(timeout=2)
        return "done"

    results = list(staged.run_parallel_jobs(
        [("one", meet), ("two", meet)], max_workers=2))

    assert dict(results) == {"one": "done", "two": "done"}


def issue(ident, blocker=False):
    return dict(issue_id=ident, title='Example', category='DEFECT', severity='high', functions=['F2'],
        affected_games='game', evidence='trace event', source='harnesses/hybrid.py', root_cause='unknown',
        roadmap_milestone='V8.1', target_version='V8.1', blocks_progression=blocker,
        needs_investigation=True, investigation_priority='high', investigation_question='Why?',
        candidate_roadmap_associations=['V8.2'], expected_normalized_score_impact='unknown')


def result():
    return dict(status='complete', confirmed_evidence='trace.jsonl event_id=event-12',
                root_cause='indicator extraction rejected all current-frame measurements', confidence='high',
                source='tools/abti/analysis.py::_objective_reward_pipeline',
                correction='Use the recorded observation and indicator provenance when validating extraction.',
                test='tests/test_abti_functional.py::test_g5_and_g6_findings_share_stable_references_and_upstream_dependency',
                acceptance='The replay reports the valid measurement rate and links the failed stage to evidence.',
                decision_assessments=[],
                updated_classification={'category': 'DEFECT', 'severity': 'high', 'functions': ['F2'],
                    'roadmap_milestone': 'V8.1', 'target_version': 'V8.1',
                    'blocks_progression': True, 'justification': 'Supported by evidence.'}, uncertainties='')


def dataset():
    return {'benchmark': {'config': {'run_id': 'example'}}, 'checks': [], 'source_revision': 'rev'}


def test_stages_resume_after_individual_timeout(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if directory.name == 'classification':
            return {'issues': [issue('V81-01'), issue('V81-05', True), issue('V81-06', True)]}
        if directory.name == 'V81-06':
            raise TimeoutError('timeout')
        return result()
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='model', reasoning='medium', output=tmp_path/'out', timeout_s=5,
        issue_timeout_s=5, total_budget_s=60)
    first = staged.run(dataset(), tmp_path, [], **opts)
    assert calls == ['classification', 'V81-05', 'V81-06', 'V81-01']
    assert first['issue_count'] == 3 and first['investigation_counts']['timed_out'] == 1
    assert first['actionable_improvement_count'] == 2
    assert (tmp_path/'out/issues/V81-05.json').exists()
    calls.clear()
    second = staged.run(dataset(), tmp_path, [], **opts)
    assert calls == ['V81-06']
    assert second['issue_count'] == 3
    manifest = json.loads((tmp_path/'out/investigation-manifest.json').read_text())
    assert manifest['investigations']['V81-06']['attempts'] == 2
    assert manifest['investigations']['V81-05']['attempts'] == 1


def test_classification_validation_failure_preserves_evidence(tmp_path, monkeypatch):
    def bad(*args, **kwargs):
        raise ValueError('missing field')
    monkeypatch.setattr(staged, 'codex_call', bad)
    out = tmp_path/'out'
    result_data = staged.run(dataset(), tmp_path, [], model='m', reasoning='medium', output=out)
    assert result_data['status'] == 'limited'
    assert result_data['classification_freshness'] == 'unavailable'
    assert json.loads((out/'evidence-package.json').read_text())['data']['checks'] == []
    assert json.loads((out/'investigation-manifest.json').read_text())['stages']['classification']['status'] == 'failed'


def test_classification_retries_once_with_precise_roadmap_validation_error(tmp_path, monkeypatch):
    calls = []
    valid = {'issues': []}
    def classify(prompt, schema, model, reasoning, directory, timeout):
        calls.append((directory.name, prompt))
        if len(calls) == 1:
            invalid = issue('V81-05')
            invalid['candidate_roadmap_associations'] = ['V10.2 spatial modelling']
            return {'issues': [invalid]}
        return valid
    monkeypatch.setattr(staged, 'codex_call', classify)
    out = tmp_path/'out'
    result_data = staged.run(dataset(), tmp_path, [], model='m', reasoning='medium', output=out)
    assert result_data['classification_freshness'] == 'current'
    assert [name for name, _ in calls] == ['classification', 'classification-retry-2']
    assert 'candidate roadmap association' in calls[1][1]
    assert json.loads((out/'investigation-manifest.json').read_text())[
        'stages']['classification']['attempts'] == 2


def test_classification_budget_does_not_reserve_issue_time_when_issue_limit_is_zero(tmp_path, monkeypatch):
    seen_timeouts = []
    def classify(prompt, schema, model, reasoning, directory, timeout):
        seen_timeouts.append(timeout)
        return {'issues': []}
    monkeypatch.setattr(staged, 'codex_call', classify)

    staged.run(dataset(), tmp_path, [], model='gpt-6-luna', reasoning='medium',
        output=tmp_path/'out', timeout_s=20, issue_timeout_s=200,
        total_budget_s=100, max_issues=0)

    assert seen_timeouts == [20]


def test_nested_large_trace_evidence_is_compacted_recursively():
    from tools.abti.staged import _compact_metric
    value = [{'observations': [{'id': index, 'details': 'x' * 5000} for index in range(2000)]}]
    compacted = _compact_metric(value)
    assert compacted['count'] == 1
    assert compacted['samples'][0]['observations']['count'] == 2000
    assert len(json.dumps(compacted)) < 10000


def test_classification_retries_when_issue_id_contains_model_commentary(tmp_path, monkeypatch):
    calls = []
    def classify(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if len(calls) == 1:
            invalid = issue('V81-05 (consolidates V883-02)')
            return {'issues': [invalid]}
        return {'issues': []}
    monkeypatch.setattr(staged, 'codex_call', classify)
    report = staged.run(dataset(), tmp_path, [], model='m', reasoning='medium',
        output=tmp_path/'retry-out')
    assert report['classification_freshness'] == 'current'
    assert calls == ['classification', 'classification-retry-2']


def test_schema_validation_rejects_invalid_values():
    value = {'issues': [issue('V81-01')], 'decision_assessments': []}
    staged.validate(value, staged.CLASSIFICATION_SCHEMA)
    value['issues'][0]['blocks_progression'] = 'yes'
    with pytest.raises(ValueError, match='boolean'):
        staged.validate(value, staged.CLASSIFICATION_SCHEMA)


def test_investigation_schema_validates_semantic_decision_assessment_evidence():
    value = result()
    value['decision_assessments'] = [{"game_id": "asteroid_capitalist", "event_id": "e1",
        "observation_id": "obs-1", "component": "cpu", "classification": "ineffective",
        "confidence": 0.8, "causal_status": "associated", "reason": "No movement followed input.",
        "evidence_references": ["e1", "e2"], "screenshot_paths": ["screenshots/frame.jpg"],
        "visual_appropriateness": "inappropriate",
        "visual_evidence_basis": "The player moved away from the visible target."}]
    staged.validate(value, staged.INVESTIGATION_SCHEMA)
    value['decision_assessments'][0]['confidence'] = 1.1
    with pytest.raises(ValueError, match='above maximum'):
        staged.validate(value, staged.INVESTIGATION_SCHEMA)


def test_classification_persists_sampled_semantic_decisions(tmp_path, monkeypatch):
    assessment = {"game_id": "asteroid_capitalist", "event_id": "decision-1",
        "observation_id": "obs-1", "component": "cpu", "classification": "ineffective",
        "confidence": .8, "causal_status": "associated", "reason": "No progress is visible.",
        "evidence_references": ["decision-1", "trial-1"],
        "screenshot_paths": ["episodes/a/screenshots/frame.jpg"],
        "visual_appropriateness": "unclear",
        "visual_evidence_basis": "The screenshot pair is incomplete."}

    def fake(prompt, schema, model, reasoning, directory, timeout):
        assert "component_decision_windows" in prompt
        return {"issues": [], "decision_assessments": [assessment]}

    monkeypatch.setattr(staged, 'codex_call', fake)
    data = dataset() | {"component_trace_windows": [{"game_id": "asteroid_capitalist",
        "observation_id": "obs-1", "screenshot_ref": "episodes/a/screenshots/frame.jpg",
        "events": [{"event_id": "decision-1", "event_type": "agent.decision"}]}]}
    report = staged.run(data, tmp_path, [], model='m', reasoning='medium', output=tmp_path/'out')

    assert report['decision_assessments'] == [assessment]
    persisted = json.loads((tmp_path/'out/classification.json').read_text())
    assert persisted['decision_assessments'] == [assessment]


def test_investigation_merge_retains_contradictory_semantic_assessments_with_provenance():
    one = {"event_id": "e1", "component": "cpu", "classification": "ineffective",
        "reason": "No movement.", "evidence_references": ["e1"], "confidence": .8}
    two = {"event_id": "e1", "component": "cpu", "classification": "inconclusive",
        "reason": "Screenshot unavailable.", "evidence_references": ["e1"], "confidence": .4}
    merged = staged._merge_investigation({"decision_assessments": [one]},
        {"decision_assessments": [two], "confirmed_evidence": "new"})
    assert merged['decision_assessments'] == [one, two]


def test_issue_evidence_context_includes_matching_component_decision_windows(tmp_path):
    data = dataset() | {"per_game": {}, "checks": [], "component_trace_windows": [
        {"game_id": "asteroid_capitalist", "observation_id": "obs-1",
            "classification": "ineffective", "screenshot_ref": "episodes/a/screenshots/frame.jpg",
            "events": [{"event_id": "e1"}]},
        {"game_id": "cavebots", "observation_id": "obs-2", "events": []}]}
    target = issue("V1", False) | {"affected_games": "Asteroid Capitalist"}
    context = staged._issue_evidence_context(data, tmp_path, target)
    assert [row['observation_id'] for row in context['component_decision_windows']] == ["obs-1"]


def test_issue_evidence_context_bounds_repeated_visual_windows_and_prior_assessments(tmp_path):
    windows = [{"game_id": "asteroid_capitalist", "observation_id": f"obs-{index}",
        "events": [{"event_id": f"event-{event}"} for event in range(30)]}
        for index in range(30)]
    data = dataset() | {"per_game": {}, "checks": [], "component_trace_windows": windows}
    target = issue("V1", False) | {"affected_games": "all"}

    context = staged._issue_evidence_context(data, tmp_path, target)

    assert len(context["component_decision_windows"]) == 2
    assert all(len(row["events"]) <= 5
        for row in context["component_decision_windows"])
    compact = staged._compact_prior_investigation({"decision_assessments": [
        {"event_id": str(index), "reason": "x" * 5000} for index in range(40)],
        "updated_classification": {"justification": "y" * 50000,
            "functions": ["f" * 10000 for _ in range(100)]}})
    assert len(compact["decision_assessments"]) == staged.MAX_PRIOR_ASSESSMENTS
    assert len(compact["decision_assessments"][0]["reason"]) == 1000
    compact_json = __import__("json").dumps(compact)
    assert len(compact_json.encode()) < 100_000
    assert len(compact["updated_classification"]["justification"]) == 4000
    assert len(compact["updated_classification"]["functions"]) == 4000


def test_issue_context_excludes_unrelated_large_checks_and_keeps_artifact_references(tmp_path):
    from tools.abti.staged import _issue_evidence_context

    huge_check = {"check_id": "T-03", "status": "WARNING", "severity": "medium",
        "description": "Decision timing", "observed": {"samples": ["x" * 100_000 for _ in range(40)]}}
    objective_check = {"check_id": "E-05", "status": "WARNING", "severity": "high",
        "description": "Strategic initialization latency", "explanation": "Objective arrived late.",
        "evidence": ["observation-8", "request-1"], "observed": {"delay_s": 20.2}}
    data = dataset() | {"checks": [huge_check, objective_check],
        "per_game": {"blarglike": {"groups": {"G1": {
            "initialization_latency_s": 20.2, "refinements": ["x" * 100_000 for _ in range(40)]}}}},
        "functional_diagnostics": {"prioritized_findings": [{
            "finding_id": "blarglike:late_objective_initialization", "group_id": "G1",
            "game_id": "blarglike", "frequency": 1,
            "evidence_references": ["objective-event-1"]}]}}
    target = issue("G1-TEST") | {"affected_games": "Blarglike",
        "title": "Late objective initialization", "functions": ["F1"],
        "evidence": "blarglike:late_objective_initialization objective-event-1 E-05",
        "investigation_question": "Why was the objective committed late?"}

    context = _issue_evidence_context(data, tmp_path, target)
    encoded = json.dumps(context, ensure_ascii=False).encode()

    assert len(encoded) < 20_000
    assert "T-03" not in encoded.decode()
    assert "E-05" in encoded.decode()
    assert "deterministic-evidence.json" in encoded.decode()
    assert "late_objective_initialization" in encoded.decode()


def test_issue_context_links_trace_observation_to_retained_screenshot(tmp_path):
    from tools.abti.staged import _issue_evidence_context

    episode = tmp_path / "episodes" / "episode_blarglike"
    screenshot = episode / "screenshots" / "frame-000008.jpg"
    screenshot.parent.mkdir(parents=True)
    screenshot.write_bytes(b"fixture")
    trace = episode / "trace.jsonl"
    rows = [
        {"event_id": "a" * 32, "event_type": "objective.initialized",
            "payload": {"observation_id": "gga-1:blarglike:8"}},
        {"event_id": "screenshot-observation", "event_type": "observation.available",
            "payload": {"observation_id": "gga-1:blarglike:8",
                "screenshot": "episodes/episode_blarglike/screenshots/frame-000008.jpg"}},
    ]
    trace.write_text("\n".join(json.dumps(row) for row in rows) + "\n")
    target = issue("G1-TEST") | {"affected_games": "Blarglike",
        "functions": ["F1"], "evidence": "event " + "a" * 32}

    context = _issue_evidence_context({"per_game": {}, "checks": []}, tmp_path, target)

    assert "episodes/episode_blarglike/trace.jsonl" in json.dumps(context)
    assert "episodes/episode_blarglike/screenshots/frame-000008.jpg" in context["screenshots"]
    assert context["trace_event_summary"][0]["matched_count"] == 1


def test_issue_context_aggregates_repeated_domain_events_and_keeps_representative_refs(tmp_path):
    from tools.abti.staged import _issue_evidence_context

    episode = tmp_path / "episodes" / "episode_blarglike"
    episode.mkdir(parents=True)
    rows = [
        {"event_id": f"{index + 1:032x}", "event_type": "reward.objective_event",
            "sequence": index + 1, "payload": {"reward_id": f"reward-{index}",
                "attribution": "unattributed"}}
        for index in range(30)
    ]
    trace = episode / "trace.jsonl"
    trace.write_text("\n".join(json.dumps(row) for row in rows) + "\n")
    finding_id = "blarglike:objective_reward_unattributed"
    data = {"per_game": {}, "checks": [], "functional_diagnostics": {
        "prioritized_findings": [{"finding_id": finding_id, "group_id": "G5",
            "game_id": "blarglike", "frequency": 30,
            "evidence_references": [rows[0]["event_id"]],
            "recommended_action": "Follow execution correlations."}]}}
    target = issue("V889-03") | {"affected_games": "Blarglike", "functions": ["F8"],
        "evidence": finding_id, "title": "Objective reward attribution"}

    context = _issue_evidence_context(data, tmp_path, target)

    summary = next(row for row in context["trace_event_summary"]
        if row["event_type"] == "reward.objective_event")
    sampled = [row["line"] for row in context["trace_events"]
        if row["event"]["event_type"] == "reward.objective_event"]
    assert summary["matched_count"] == 30
    assert 1 in sampled and 30 in sampled
    assert len(context["trace_events"]) <= 12


def test_issue_context_prioritizes_explicit_trace_references_over_representative_samples(tmp_path):
    episode = tmp_path / "episodes" / "episode_blarglike"
    episode.mkdir(parents=True)
    rows = [{"event_id": f"{index + 1:032x}", "event_type": "agent.decision",
        "sequence": index + 1, "payload": {"action": {"key": "right"}}}
        for index in range(20)]
    (episode / "trace.jsonl").write_text(
        "\n".join(json.dumps(row) for row in rows) + "\n")
    referenced_id = rows[9]["event_id"]
    target = issue("B06-TEST") | {"affected_games": "Blarglike", "functions": ["F4"],
        "evidence": f"Explicit event_id={referenced_id}"}

    context = staged._issue_evidence_context(
        {"per_game": {}, "checks": []}, tmp_path, target, max_trace_events=3)

    selected = [row["event"]["event_id"] for row in context["trace_events"]]
    assert referenced_id in selected
    assert selected[0] == referenced_id
    assert rows[8]["event_id"] in selected or rows[10]["event_id"] in selected


@pytest.mark.parametrize("multipart", [False, True], ids=["gzip", "gzip-multipart"])
def test_issue_context_registers_manifest_resolved_compressed_trace_files(tmp_path, multipart):
    import gzip
    import hashlib

    episode = tmp_path / "episodes" / "episode_blarglike"
    episode.mkdir(parents=True)
    raw = (json.dumps({"event_id": "a" * 32, "event_type": "agent.decision",
        "payload": {"action": {"key": "left"}}}) + "\n").encode()
    packed = gzip.compress(raw)
    if multipart:
        cut = len(packed) // 2
        names = ["trace.jsonl.gz.part0000", "trace.jsonl.gz.part0001"]
        (episode / names[0]).write_bytes(packed[:cut])
        (episode / names[1]).write_bytes(packed[cut:])
    else:
        names = ["trace.jsonl.gz"]
        (episode / names[0]).write_bytes(packed)
    manifest_files = [f"episodes/episode_blarglike/{name}" for name in names]
    (tmp_path / "raw-evidence-manifest.json").write_text(json.dumps({
        "status": "complete", "files": [{
            "source": "episodes/episode_blarglike/trace.jsonl",
            "status": "published", "published_files": manifest_files,
            "sha256": hashlib.sha256(raw).hexdigest()}]}))
    target = issue("B07-TEST") | {"affected_games": "Blarglike", "functions": ["F4"],
        "evidence": "action decision"}

    context = staged._issue_evidence_context(
        {"per_game": {}, "checks": []}, tmp_path, target)

    references = next(row["items"] for row in context["artifact_references"]
                      if row["kind"] == "episode_traces")
    trace_ref = next(row for row in references if row["episode"] == "episode_blarglike")
    assert trace_ref["trace"] == "episodes/episode_blarglike/trace.jsonl"
    assert trace_ref["resolved_files"] == manifest_files
    assert trace_ref["manifest"] == "raw-evidence-manifest.json"
    assert context["trace_events"]


def test_model_aware_investigation_budget_respects_model_context_and_truncation_policy(tmp_path):
    from tools.abti.staged import model_input_token_budget

    cache = tmp_path / "models_cache.json"
    cache.write_text(json.dumps({"models": [
        {"slug": "gpt-large", "context_window": 200_000,
            "effective_context_window_percent": 90},
        {"slug": "gpt-small", "context_window": 32_000,
            "effective_context_window_percent": 80,
            "truncation_policy": {"mode": "tokens", "limit": 8_000}},
    ]}))

    assert model_input_token_budget("gpt-large", cache_path=cache) > model_input_token_budget(
        "gpt-small", cache_path=cache)
    assert model_input_token_budget("gpt-small", cache_path=cache) <= 6_400
    assert model_input_token_budget("missing-model", cache_path=tmp_path / "missing.json") > 0


def test_large_check_payload_does_not_defer_investigation_over_context_budget(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append((directory.name, prompt))
        if directory.name == "classification":
            return {"issues": [issue("V81-05", True)]}
        assert len(prompt.encode("utf-8")) < 40_000
        assert "analysis.json" in prompt or "deterministic-evidence.json" in prompt
        assert "x" * 2_000 not in prompt
        return result()

    monkeypatch.setattr(staged, "codex_call", fake)
    data = dataset() | {"benchmark": {"config": {"run_id": "large-evidence"}},
        "checks": [{"check_id": "T-03", "status": "WARNING", "severity": "medium",
            "description": "Large diagnostic payload", "observed": {"samples": ["x" * 100_000]}}]}

    report = staged.run(data, tmp_path, [], model="gpt-6-luna", reasoning="medium",
        output=tmp_path / "compact", issue_timeout_s=5, total_budget_s=60)

    assert [name for name, _ in calls] == ["classification", "V81-05"]
    assert report["investigation_counts"]["complete"] == 1
    manifest = json.loads((tmp_path / "compact/investigation-manifest.json").read_text())
    assert manifest["investigations"]["V81-05"]["status"] == "complete"
    assert manifest["investigations"]["V81-05"]["context_budget_tokens"] > 0


def test_context_schema_change_invalidates_cached_issue_investigation(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        return {"issues": [issue("V81-05")]} if directory.name == "classification" else result()

    monkeypatch.setattr(staged, "codex_call", fake)
    opts = dict(model="model", reasoning="medium", output=tmp_path / "out", max_issues=1)
    first = staged.run(dataset(), tmp_path, [], **opts)
    assert first["investigation_counts"]["complete"] == 1
    assert calls == ["classification", "V81-05"]

    calls.clear()
    monkeypatch.setattr(staged, "ISSUE_EVIDENCE_CONTEXT_VERSION",
        staged.ISSUE_EVIDENCE_CONTEXT_VERSION + 1)
    resumed = staged.run(dataset(), tmp_path, [], **opts)

    assert resumed["investigation_counts"]["complete"] == 1
    assert calls == ["V81-05"]


def test_roadmap_parser_and_classification_accept_three_part_versions():
    roadmap = """## Roadmap summary
| Version | Capability |
|---|---|
| V8.8.3 | Runtime reliability |
| V8.8.4 | Benchmark correctness |
"""
    versions = staged.roadmap_versions(roadmap)
    assert {'V8.8.3', 'V8.8.4'} <= versions
    assert staged._version_in('V8.8.3 and V8.8.4', versions)
    assert not staged._version_in('V8.8.5', versions)


def test_revision_and_evidence_invalidation(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        return {'issues': []}
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    staged.run(dataset(), tmp_path, [], **opts)
    assert calls == ['classification']
    changed = dataset() | {'source_revision': 'other'}
    staged.run(changed, tmp_path, [], **opts)
    assert calls == ['classification', 'classification']


def test_duplicate_ids_merge_and_targeted_rerun(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if directory.name == 'classification':
            one = issue('V81-05', True)
            two = issue('V81-05', True)
            two['evidence'] = 'additional event'
            return {'issues': [one, two]}
        return result()
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    first = staged.run(dataset(), tmp_path, [], **opts)
    assert first['issue_count'] == 1
    assert 'additional event' in first['issues'][0]['evidence']
    calls.clear()
    staged.run(dataset(), tmp_path, [], rerun=('V81-05',), **opts)
    assert calls == ['V81-05']


def test_total_limit_defers_remaining_investigations(tmp_path, monkeypatch):
    monkeypatch.setattr(staged, 'codex_call', lambda prompt, schema, model, reasoning, directory, timeout:
        {'issues': [issue('V81-05', True), issue('V81-06', True)]} if directory.name == 'classification' else result())
    output = tmp_path/'out'
    review = staged.run(dataset(), tmp_path, [], model='m', reasoning='medium', output=output, max_issues=1)
    assert review['status'] == 'limited'
    assert review['investigation_counts']['complete'] == 1
    assert review['investigation_counts']['deferred'] == 1
    assert review['issue_count'] == 2


def test_interrupted_investigation_is_retried(tmp_path, monkeypatch):
    def fake(prompt, schema, model, reasoning, directory, timeout):
        return {'issues': [issue('V81-05')]} if directory.name == 'classification' else result()
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    path = tmp_path/'out/investigation-manifest.json'
    manifest = json.loads(path.read_text())
    manifest['investigations']['V81-05']['status'] = 'running'
    staged.atomic_json(path, manifest)
    staged.run(dataset(), tmp_path, [], **opts)
    manifest = json.loads(path.read_text())
    assert manifest['investigations']['V81-05']['attempts'] == 2


def test_failed_rerun_keeps_previous_issue_evidence(tmp_path, monkeypatch):
    def good(prompt, schema, model, reasoning, directory, timeout):
        return {'issues': [issue('V81-05')]} if directory.name == 'classification' else result()
    monkeypatch.setattr(staged, 'codex_call', good)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    def fail(*args, **kwargs):
        raise TimeoutError('timed out')
    monkeypatch.setattr(staged, 'codex_call', fail)
    review = staged.run(dataset(), tmp_path, [], rerun=('V81-05',), **opts)
    assert review['investigation_counts']['timed_out'] == 1
    assert review['issues'][0]['root_cause'] == 'indicator extraction rejected all current-frame measurements'
    assert review['issues'][0]['investigation_status'] == 'timed_out'
    assert review['investigation_details']['V81-05']['retained_previous_result']


def test_incomplete_results_are_reused_and_cached_work_does_not_consume_issue_limit(tmp_path, monkeypatch):
    calls = []
    partial = result() | {'status': 'incomplete', 'root_cause': 'partial cause'}
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if directory.name == 'classification':
            return {'issues': [issue('V81-05', True), issue('V81-06', True)]}
        return partial
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out', max_issues=1)
    first = staged.run(dataset(), tmp_path, [], **opts)
    assert first['investigation_counts']['incomplete'] == 1
    assert first['investigation_counts']['deferred'] == 1
    calls.clear()
    second = staged.run(dataset(), tmp_path, [], **opts)
    # The incomplete cached result is reused without a new Codex call, so the
    # deferred higher-priority issue can use the one-call allowance.
    assert calls == ['V81-06']
    assert second['investigation_counts']['incomplete'] == 2
    assert second['reused_investigations'] == 1
    assert second['new_investigation_calls'] == 1
    calls.clear()
    third = staged.run(dataset(), tmp_path, [], max_issues=0, model='m', reasoning='medium', output=tmp_path/'out')
    assert calls == []
    assert third['investigation_counts']['incomplete'] == 2


def test_progression_blocker_precedes_unresolved_nonblocking_investigation(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if directory.name == 'classification':
            return {'issues': [issue('V81-02'), issue('V81-05', True)]}
        return result()
    monkeypatch.setattr(staged, 'codex_call', fake)
    report = staged.run(dataset(), tmp_path, [], model='m', reasoning='medium',
        output=tmp_path/'out', max_issues=1)
    assert calls == ['classification', 'V81-05']
    assert report['investigation_counts']['deferred'] == 1


def test_deferred_issue_keeps_its_last_attempt_outcome(tmp_path, monkeypatch):
    def timeout_blocker(prompt, schema, model, reasoning, directory, timeout):
        if directory.name == 'classification':
            return {'issues': [issue('V81-05', True), issue('V81-06')]}
        raise TimeoutError('bounded issue call timed out')
    monkeypatch.setattr(staged, 'codex_call', timeout_blocker)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out', max_issues=1)
    first = staged.run(dataset(), tmp_path, [], **opts)
    assert first['investigation_counts']['timed_out'] == 1
    second = staged.run(dataset(), tmp_path, [], max_issues=0, **{k: v for k, v in opts.items() if k != 'max_issues'})
    detail = second['investigation_details']['V81-05']
    assert detail['status'] == 'deferred'
    assert detail['last_attempt_status'] == 'timed_out'
    assert second['investigation_attempt_counts']['timed_out'] == 1


def test_classification_refresh_failure_retains_valid_classification_and_current_evidence(tmp_path, monkeypatch):
    calls = []
    def valid(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        return {'issues': [issue('V81-05', True)]}
    monkeypatch.setattr(staged, 'codex_call', valid)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    monkeypatch.setattr(staged, 'codex_call', lambda *a, **k: (_ for _ in ()).throw(TimeoutError('classification timed out')))
    changed_data = dataset() | {'checks': [{'check_id': 'R-04', 'status': 'WARNING', 'evidence': ['ev-1']} ]}
    review = staged.run(changed_data, tmp_path, [], refresh=True, **opts)
    assert review['classification_freshness'] == 'retained_stale'
    assert review['classification_failure'].startswith('TimeoutError')
    assert review['issue_count'] == 1 and review['issues'][0]['issue_id'] == 'V81-05'
    saved = json.loads((tmp_path/'out/evidence-package.json').read_text())
    assert saved['data']['checks'][0]['check_id'] == 'R-04'


def test_classification_reused_when_only_investigation_implementation_changes(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        return {'issues': [issue('V81-05')]} if directory.name == 'classification' else result()
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out', max_issues=0)
    staged.run(dataset(), tmp_path, [], **opts)
    manifest_path = tmp_path/'out/investigation-manifest.json'
    manifest = json.loads(manifest_path.read_text())
    manifest['analysis_revision'] = 'changed investigation workflow'
    manifest['fingerprint'] = 'changed whole-analysis fingerprint'
    staged.atomic_json(manifest_path, manifest)
    calls.clear()
    resumed = staged.run(dataset(), tmp_path, [], **opts)
    assert calls == []
    assert resumed['classification_freshness'] == 'current'


def test_changed_evidence_merges_contradictory_findings_with_provenance(tmp_path, monkeypatch):
    calls = []
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if directory.name == 'classification':
            return {'issues': [issue('V81-05', True)]}
        if len(calls) <= 2:
            return result()
        return result() | {'status': 'incomplete', 'root_cause': 'different hypothesis'}
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    changed = dataset() | {'checks': [{'check_id': 'E-01', 'status': 'WARNING'}]}
    report = staged.run(changed, tmp_path, [], **opts)
    item = report['issues'][0]
    assert 'Previously established: indicator extraction rejected all current-frame measurements' in item['root_cause']
    assert 'Latest investigation: different hypothesis' in item['root_cause']
    assert len(item['investigation_history']) == 1
    assert item['classification_evidence'] == 'trace event'
    assert 'V81-05' in item['registered_issue_evidence']


def test_registered_issue_excerpt_reads_markdown_table_rows_and_exact_ids():
    register = """| Issue | Category | Current evidence | Next action |
|---|---|---|---|
| V81-05 · Lifecycle issue | Defect | Table evidence. | Verify lifecycle. |
| V81-050 · Different issue | Defect | Other evidence. | Other action. |
"""
    excerpt = staged._registered_issue_excerpt(register, 'V81-05')
    assert 'Table evidence.' in excerpt
    assert 'V81-050' not in excerpt
    assert staged._registered_issue_excerpt(register, 'V81-050') != excerpt


def test_registered_issue_excerpt_keeps_legacy_heading_sections():
    register = """## V81-05 · Lifecycle issue
Evidence: legacy format.

## V81-06 · Next issue
Other evidence.
"""
    excerpt = staged._registered_issue_excerpt(register, 'V81-05')
    assert 'Evidence: legacy format.' in excerpt
    assert 'V81-06' not in excerpt


def test_structured_classification_updates_and_roadmap_labels_are_validated(tmp_path, monkeypatch):
    valid = result()
    valid['updated_classification']['target_version'] = 'V999'
    monkeypatch.setattr(staged, 'codex_call', lambda prompt, schema, model, reasoning, directory, timeout:
        {'issues': [issue('V81-05', True)]} if directory.name == 'classification' else valid)
    report = staged.run(dataset(), tmp_path, [], model='m', reasoning='medium', output=tmp_path/'out')
    assert report['investigation_counts']['failed'] == 1
    assert report['issues'][0]['investigation_status'] == 'failed'


def test_classification_roadmap_unknowns_must_be_explicit(tmp_path, monkeypatch):
    invalid = issue('V81-05', True)
    invalid['target_version'] = 'V999'
    monkeypatch.setattr(staged, 'codex_call', lambda *a, **k: {'issues': [invalid]})
    report = staged.run(dataset(), tmp_path, [], model='m', reasoning='medium', output=tmp_path/'out')
    assert report['classification_freshness'] == 'unavailable'
    assert report['classification_failure'] and 'absent from the authoritative roadmap' in report['classification_failure']


def test_only_referenced_source_invalidates_issue(tmp_path, monkeypatch):
    calls = []
    original = staged.file_digest
    versions = {'harnesses/hybrid.py': 'first', 'harnesses/lifecycle.py': 'first'}
    def files(path):
        name = str(path.relative_to(staged.ROOT))
        return versions.get(name, original(path))
    def fake(prompt, schema, model, reasoning, directory, timeout):
        calls.append(directory.name)
        if directory.name == 'classification':
            first, second = issue('V81-05'), issue('V81-06')
            second['source'] = 'harnesses/lifecycle.py'
            return {'issues': [first, second]}
        return result()
    monkeypatch.setattr(staged, 'file_digest', files)
    monkeypatch.setattr(staged, 'codex_call', fake)
    opts = dict(model='m', reasoning='medium', output=tmp_path/'out')
    staged.run(dataset(), tmp_path, [], **opts)
    calls.clear()
    versions['harnesses/lifecycle.py'] = 'changed'
    staged.run(dataset(), tmp_path, [], **opts)
    assert calls == ['V81-06']
