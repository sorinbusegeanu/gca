import json
from pathlib import Path

import pytest

from tools.gga_postmortem import (
    POSTMORTEM_SCHEMA,
    analyze_visual_response,
    calculate_trace_metrics,
    calculate_objective_indicator_metrics,
    calculate_gameplay_failure_metrics,
    collect_strategic_memory_evidence,
    prepare_visual_evidence,
    render_postmortem,
    summarize_llm_scripts,
)


def test_postmortem_reports_identified_resource_changes_and_numeric_direction():
    metrics = calculate_objective_indicator_metrics([
        {"event_type": "gcastarter.objective_indicator_change", "payload": {
            "indicator_name": "Stone", "direction": "positive",
            "executions": [{"script_id": "collect", "execution_id": "exec-1"}]}},
        {"event_type": "gcastarter.objective_indicator_change", "payload": {
            "indicator_name": "Energy", "direction": "negative", "executions": []}},
        {"event_type": "gcastarter.objective_indicator_change", "payload": {
            "indicator_name": "Health", "direction": "negative",
            "progress_attribution": "action-associated", "executions": [
                {"script_id": "collect", "execution_id": "exec-2"}]}},
    ])
    assert metrics == {"change_count": 3, "indicator_names": ["Energy", "Health", "Stone"],
        "positive_change_count": 1, "negative_change_count": 2,
        "maximum_changed_count": 0,
        "execution_correlated_change_count": 2,
        "progress_attribution_counts": {"passive": 0, "action-associated": 1, "uncertain": 0}}
    from tools.gga_postmortem import _render_episode
    report = _render_episode({"game_id": "cavebots", "run_id": "run", "duration_s": 4,
        "visual_status": "unavailable", "trace_metrics": {"strategic_llm": {}},
        "objective_indicator_metrics": metrics})
    assert "Stone" in report and "Energy" in report
    assert "1 increased and 2 decreased" in report
    assert "1 action-associated" in report
    assert "benefit is not inferred" in report


def test_current_state_metrics_count_source_grounded_score_resource_and_failures():
    from tools.gga_postmortem import calculate_current_state_metrics, render_postmortem

    metrics = calculate_current_state_metrics([
        {"event_type": "gcastarter.current_game_state", "payload": {
            "source_observation_id": "obs-1", "score": {"value": 4,
                "source_observation_id": "score-1", "source_timestamp_s": 1.0},
            "health_resources": [{"name": "Energy", "value": 8,
                "source_observation_id": "energy-1", "source_timestamp_s": 1.0}],
            "observed_failure_messages": [{"identified_failure_message": "blocked",
                "target_coordinates": [{"coordinates": [0.2, 0.3]}]}]}}])

    assert metrics["record_count"] == 1
    assert metrics["score_value_count"] == 1
    assert metrics["indicator_value_count"] == 1
    assert metrics["failure_message_count"] == 1
    assert metrics["failure_messages_with_target_coordinates"] == 1
    rendered = render_postmortem({"episodes": [{"game_id": "sample", "episode_id": "ep",
        "duration_s": 0, "trace_metrics": {"strategic_llm": {}},
        "current_state_metrics": metrics}]})
    assert "## Current game state evidence" in rendered
    assert "| sample | 1 | 1 | 1 | 1 | 1 |" in rendered


def test_postmortem_gameplay_outcome_metrics_deduplicate_invocations_and_render_rates():
    from tools.gga_postmortem import (calculate_gameplay_outcome_metrics,
        _postmortem_outcome_metrics, render_postmortem)

    events = [
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "script_id": "fire", "execution_id": "inv-1", "physical_execution_status": "completed",
            "physical_execution_record": {"native_execution_ids": ["native-1"]}}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "script_id": "fire", "execution_id": "inv-1", "physical_execution_status": "completed",
            "physical_execution_record": {"native_execution_ids": ["native-1"]}}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "script_id": "dodge", "execution_id": "inv-2", "physical_execution_status": "partial",
            "physical_execution_record": {"native_execution_ids": ["native-2"],
                "confirmed_physical_inputs": {"keys": ["s"]}}}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "script_id": "unknown", "execution_id": "inv-3",
            "physical_execution_status": "unverified", "physical_execution_record": {}}},
        {"event_type": "gcastarter.gameplay_outcome_assessment", "payload": {
            "script_id": "fire", "execution_id": "inv-1", "outcome": "effective"}},
        {"event_type": "gcastarter.gameplay_outcome_assessment", "payload": {
            "script_id": "fire", "execution_id": "inv-1", "outcome": "effective"}},
        {"event_type": "gcastarter.gameplay_outcome_assessment", "payload": {
            "script_id": "dodge", "execution_id": "inv-2", "outcome": "uncertain"}},
    ]
    metrics = calculate_gameplay_outcome_metrics(events)
    assert metrics["eligible_execution_count"] == 3
    assert metrics["assessed_execution_count"] == 2
    assert metrics["assessed_percentage"] == 200 / 3
    assert metrics["outcome_counts"] == {
        "effective": 1, "ineffective": 0, "neutral": 0, "uncertain": 1}
    assert metrics["outcome_percentages"] == {
        "effective": 50.0, "ineffective": 0.0, "neutral": 0.0, "uncertain": 50.0}
    assert metrics["by_script"]["fire"]["effective"] == 1
    report_metrics = _postmortem_outcome_metrics([
        {"execution_id": "fire-1", "script_id": "fire"},
        {"execution_id": "dodge-1", "script_id": "dodge"},
        {"execution_id": "idle-1", "script_id": "idle"}], [
        {"execution_id": "fire-1", "script_id": "fire", "outcome": "effective",
            "supporting_observation_ids": ["o1"], "assessment_source": "gpt"},
        {"execution_id": "dodge-1", "script_id": "dodge", "outcome": "uncertain",
            "supporting_observation_ids": [], "assessment_source": "gpt"},
        {"execution_id": "idle-1", "script_id": "idle", "outcome": "uncertain",
            "supporting_observation_ids": [], "assessment_source": "fallback"}])
    rendered = render_postmortem({"episodes": [
        {"game_id": "test", "episode_id": "ep-1", "duration_s": 4,
            "trace_metrics": {"strategic_llm": {}}, "gameplay_outcome_metrics": report_metrics},
        {"game_id": "test", "episode_id": "ep-2", "duration_s": 4,
            "trace_metrics": {"strategic_llm": {}}, "gameplay_outcome_metrics": report_metrics}]})
    assert "Gameplay outcome assessments" in rendered
    assert "| test | 4/6 (66.7%)" in rendered
    assert "dodge: 0/0; fire: 2/0" in rendered


def test_postmortem_outcome_chapter_summarizes_measurement_coverage_and_limits():
    from tools.gga_postmortem import calculate_gameplay_outcome_metrics, render_postmortem

    physical = {"step_index": 0, "native_execution_ids": ["native-1"],
        "confirmed_physical_inputs": {"keys": ["d"]}, "status": "completed"}
    snapshot = {"script_id": "fire", "execution_id": "inv-1",
        "physical_execution_statuses": ["completed"],
        "physical_execution_records": [physical],
        "visual_pixel_changes": [{"pixel_change": 0.2}],
        "score_changes": [{"score_delta": 5}],
        "indicator_changes": [
            {"indicator_name": "Health", "indicator_kind": "resource", "delta": -1},
            {"indicator_name": "Coins", "indicator_kind": "resource", "delta": 3}],
        "screenshot_pairs": [{"before_observation_id": "obs-1",
            "after_observation_id": "obs-2"}]}
    events = [
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "script_id": "fire", "execution_id": "inv-1",
            "physical_execution_status": "completed",
            "physical_execution_record": physical}},
        {"event_type": "gcastarter.gameplay_outcome_assessment", "payload": {
            "script_id": "fire", "execution_id": "inv-1", "outcome": "effective",
            "evidence_snapshot": snapshot}},
    ]
    metrics = calculate_gameplay_outcome_metrics(events)
    assert metrics["evidence_coverage"] == {
        "physical_execution": {"count": 1, "percentage": 100.0},
        "pixel_change": {"count": 1, "percentage": 100.0},
        "score_change": {"count": 1, "percentage": 100.0},
        "health_change": {"count": 1, "percentage": 100.0},
        "resource_change": {"count": 1, "percentage": 100.0},
        "before_after_screenshots": {"count": 1, "percentage": 100.0},
    }
    rendered = render_postmortem({"episodes": [{"game_id": "test", "episode_id": "ep1",
        "duration_s": 1, "trace_metrics": {"strategic_llm": {}},
        "gameplay_outcome_metrics": metrics}]})
    assert "Measurement coverage" in rendered
    assert "model assessments, not causal validation" in rendered
    assert "pixel change only shows visual activity" in rendered
    assert "| test | 1/1 (100.0%) | 1/1 (100.0%)" in rendered


def test_measurement_coverage_uses_reconstructed_execution_population():
    from tools.gga_postmortem import render_postmortem

    metrics = {"eligible_execution_ids": [],
        "measurement_coverage": {"eligible_execution_count": 4,
            "physical_execution": {"count": 3, "percentage": 75.0},
            "pixel_change": {"count": 1, "percentage": 25.0},
            "score_change": {"count": 0, "percentage": 0.0},
            "health_change": {"count": 0, "percentage": 0.0},
            "resource_change": {"count": 0, "percentage": 0.0},
            "before_after_screenshots": {"count": 2, "percentage": 50.0}}}

    rendered = render_postmortem({"episodes": [{"game_id": "test", "episode_id": "ep1",
        "duration_s": 1, "trace_metrics": {"strategic_llm": {}},
        "gameplay_outcome_metrics": metrics}]})

    assert "| test | 3/4 (75.0%) | 1/4 (25.0%) | 0/4 (0.0%)" in rendered
    measurement_table = rendered.split("### Measurement coverage", 1)[1].split("\n\n", 1)[0]
    assert "0/0 (0.0%)" not in measurement_table


def test_postmortem_interpretation_separates_formal_outcomes_runtime_reward_and_ocr():
    from tools.gga_postmortem import (AGGREGATE_POSTMORTEM_PROMPT,
        _score_semantics, calculate_gameplay_outcome_metrics,
        calculate_runtime_score_reward_metrics, render_postmortem)

    score_labels = _score_semantics({"raw_score": 80, "normalized_score": 0.2},
        [{"score": 100}, {"score": 200}])
    assert score_labels["final_evaluator_raw_score"] == 80
    assert score_labels["highest_observed_evaluator_raw_score"] == 200
    assert score_labels["benchmark_best_score"] is None

    runtime_metrics = calculate_runtime_score_reward_metrics([
        {"event_type": "gcastarter.score_reward_calculated", "payload": {
            "previous_score": 10, "current_score": 15, "applied_reward": 5,
            "attribution_status": "credited"}},
        {"event_type": "gcastarter.score_reward_calculated", "payload": {
            "previous_score": 15, "current_score": 15, "applied_reward": 0,
            "attribution_status": "no_change"}},
    ])
    assert runtime_metrics == {
        "calculation_count": 2, "positive_score_delta_count": 1,
        "credited_reward_count": 1, "applied_reward_total": 5.0,
        "attribution_status_counts": {"credited": 1, "no_change": 1}}
    integrated = calculate_gameplay_outcome_metrics([
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "execution_id": "exec-1", "script_id": "fire"}},
        {"event_type": "gcastarter.score_reward_calculated", "payload": {
            "previous_score": 10, "current_score": 15, "applied_reward": 5,
            "attribution_status": "credited"}},
    ])
    assert integrated["assessed_execution_count"] == 0
    assert integrated["runtime_score_reward_metrics"]["calculation_count"] == 1
    assert integrated["runtime_score_reward_metrics"]["credited_reward_count"] == 1

    rendered = render_postmortem({"episodes": [{"game_id": "sample",
        "episode_id": "ep", "duration_s": 0,
        "score_semantics": score_labels,
        "trace_metrics": {"strategic_llm": {}, "script_execution": {},
            "input_activity": {}}, "gameplay_outcome_metrics": {
            "eligible_execution_count": 10, "assessed_execution_count": 0,
            "runtime_score_reward_metrics": runtime_metrics},
        "gameplay_failure_metrics": {"ocr_recognized_message_count": 0,
            "strategically_classified_message_count": 0,
            "awaiting_strategic_assessment_count": 0}}]})
    assert "Zero recorded A03 assessments means no formal A03 classifications were stored" in rendered
    assert "Runtime score-reward calculations" in rendered
    assert "does not establish that the runtime controller ignored every OCR message" in rendered
    assert "| sample | 2 | 1 | 1 | 5.000 |" in rendered
    assert "benchmark best score" in AGGREGATE_POSTMORTEM_PROMPT
    assert "Final evaluator raw score for this run: 80" in rendered
    assert "highest observed evaluator sample: 200" in rendered


def test_postmortem_gpt_assessment_uses_verified_execution_and_screenshots(tmp_path):
    from PIL import Image
    from tools.gga_postmortem import analyze_visual_response, prepare_visual_evidence

    screenshot_rows = []
    for index, observation_id in enumerate(("before", "after")):
        path = tmp_path / f"{observation_id}.jpg"
        Image.new("RGB", (16, 16), (index * 100, 0, 0)).save(path)
        screenshot_rows.append({"event_type": "evidence.screenshot_retained",
            "elapsed_gameplay_s": index + 1,
            "payload": {"observation_id": observation_id, "path": path.name}})
    events = [*screenshot_rows, {"event_type": "gcastarter.gameplay_execution_evidence",
        "elapsed_gameplay_s": 1.5, "payload": {"execution_id": "exec-1",
            "script_id": "move-right", "physical_execution_status": "completed",
            "physical_execution_verified": True,
            "physical_execution_record": {"status": "completed",
                "actual_duration_ms": 200, "requested_inputs": {"keys": ["d"]}},
            "before_observation_id": "before", "after_observation_id": "after",
            "visual_pixel_change": .15}}]
    evidence = prepare_visual_evidence(events, tmp_path, game_id="game", duration_s=3)
    assert [row["execution_id"] for row in evidence["verified_executions"]] == ["exec-1"]
    response = {"state_assessments": [
        {"screenshot_id": "before", "state": "active_gameplay",
         "visible_progress": False, "action_correlated_change": False, "summary": "Before."},
        {"screenshot_id": "after", "state": "active_gameplay",
         "visible_progress": True, "action_correlated_change": True, "summary": "Moved."}],
        "execution_assessments": [{"execution_id": "exec-1", "script_id": "move-right",
            "outcome": "effective", "explanation": "The player moved right after the input.",
            "supporting_observation_ids": ["before", "after"]}],
        "problems": [], "overall_summary": "The verified input moved the player.",
        "strategic_memory_analysis": {"useful_discoveries": "Movement worked.",
            "redundant_or_stale_information": "None.", "incorrect_observations": "None.",
            "useful_knowledge_retained": "Movement worked.",
            "recommended_improvements": "Continue testing movement."}}
    analysis = analyze_visual_response(response, evidence)
    assert analysis["execution_assessments"][0]["execution_id"] == "exec-1"
    assert analysis["gameplay_outcome_metrics"]["eligible_execution_count"] == 1
    assert analysis["gameplay_outcome_metrics"]["assessed_percentage"] == 100.0
    assert analysis["gameplay_outcome_metrics"]["outcome_counts"]["effective"] == 1


def test_postmortem_execution_evidence_keeps_unverified_invocations_and_measures_coverage(tmp_path):
    from PIL import Image
    from tools.gga_postmortem import prepare_visual_evidence, calculate_postmortem_measurement_coverage

    for name in ("before", "after"):
        Image.new("RGB", (8, 8), (0, 0, 0)).save(tmp_path / f"{name}.jpg")
    events = [
        {"event_type": "evidence.screenshot_retained", "elapsed_gameplay_s": 1,
         "payload": {"observation_id": "before", "path": "before.jpg"}},
        {"event_type": "evidence.screenshot_retained", "elapsed_gameplay_s": 2,
         "payload": {"observation_id": "after", "path": "after.jpg"}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "elapsed_gameplay_s": 1.2,
         "payload": {"execution_id": "e1", "script_id": "move", "physical_execution_status": "completed",
             "physical_execution_record": {"status": "completed", "requested_inputs": {"keys": ["d"]},
                 "confirmed_physical_inputs": {"keys": ["d"]}, "actual_duration_ms": 200},
             "before_observation_id": "before", "after_observation_id": "after",
             "visual_pixel_change": 0.0}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "elapsed_gameplay_s": 2.2,
         "payload": {"execution_id": "e2", "script_id": "idle", "physical_execution_status": "unverified",
             "physical_execution_record": {"status": "unverified", "requested_inputs": {"keys": []}}}},
    ]
    evidence = prepare_visual_evidence(events, tmp_path, game_id="game", duration_s=3)

    assert [row["execution_id"] for row in evidence["eligible_executions"]] == ["e1", "e2"]
    assert evidence["eligible_executions"][0]["completion_s"] == 1.2
    assert evidence["eligible_executions"][0]["start_s"] == 1.2
    coverage = calculate_postmortem_measurement_coverage(evidence["eligible_executions"])
    assert coverage["eligible_execution_count"] == 2
    assert coverage["physical_execution"] == {"count": 1, "percentage": 50.0}
    assert coverage["pixel_change"] == {"count": 1, "percentage": 50.0}
    assert coverage["before_after_screenshots"] == {"count": 1, "percentage": 50.0}


def test_execution_invocation_and_native_timing_ids_remain_distinct(tmp_path):
    from tools.gga_postmortem import prepare_visual_evidence

    events = [
        {"event_type": "gcastarter.gameplay_execution_evidence",
         "elapsed_gameplay_s": 1.0, "timestamp_monotonic": 900.0,
         "payload": {"execution_id": "invocation-1", "script_id": "move",
             "physical_execution_status": "started"}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 1.1,
         "timestamp_monotonic": 900.1, "correlations": {"execution_id": "native-1",
             "script_execution_id": "invocation-1"},
         "payload": {"state": "started"}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 1.7,
         "timestamp_monotonic": 900.7, "correlations": {"execution_id": "native-1",
             "script_execution_id": "invocation-1"},
         "payload": {"state": "completed"}},
        {"event_type": "gcastarter.gameplay_execution_evidence",
         "elapsed_gameplay_s": 2.0, "timestamp_monotonic": 901.0,
         "payload": {"execution_id": "invocation-1", "script_id": "move",
             "physical_execution_status": "completed",
             "physical_execution_record": {"status": "completed",
                 "native_execution_ids": ["native-1"], "actual_duration_ms": 600}}},
    ]

    evidence = prepare_visual_evidence(events, tmp_path, game_id="game", duration_s=2)
    execution = evidence["eligible_executions"][0]

    assert execution["execution_id"] == "invocation-1"
    assert execution["execution_type"] == "script_invocation"
    assert execution["script_invocation_start_s"] == 1.0
    assert execution["script_invocation_completion_s"] == 2.0
    assert execution["script_invocation_start_monotonic"] == 900.0
    assert execution["script_invocation_completion_monotonic"] == 901.0
    assert execution["native_execution_timing"] == [{
        "native_execution_id": "native-1", "start_elapsed_s": 1.1,
        "completion_elapsed_s": 1.7, "start_monotonic": 900.1,
        "completion_monotonic": 900.7, "status": "completed"}]
    native_action = next(row for row in evidence["action_events"]
        if row["native_execution_id"] == "native-1")
    assert native_action["execution_type"] == "native_action"
    assert native_action["script_execution_id"] == "invocation-1"


def test_execution_assessment_rejects_native_id_for_invocation_assessment():
    evidence = {"duration_s": 1, "screenshots": [{"screenshot_id": "obs", "elapsed_s": 0}],
        "review_screenshots": [{"screenshot_id": "obs"}], "action_ids": ["native-1"],
        "eligible_executions": [{"execution_id": "invocation-1", "script_id": "move",
            "supporting_observation_ids": ["obs"]}], "action_events": [],
        "input_activity": {"no_input_intervals_requiring_visual_state_check": [],
            "repeated_action_candidates_requiring_visual_result_check": []}}
    response = {"state_assessments": [{"screenshot_id": "obs", "state": "active_gameplay",
        "visible_progress": False, "action_correlated_change": False, "summary": "Active."}],
        "execution_assessments": [{"execution_id": "native-1", "script_id": "move",
            "outcome": "effective", "explanation": "Moved.",
            "supporting_observation_ids": ["obs"]}], "failure_assessments": [],
        "strategic_assessments": [], "problems": [], "overall_summary": "Active.",
        "strategic_memory_analysis": {"useful_discoveries": "None.",
            "redundant_or_stale_information": "None.", "incorrect_observations": "None.",
            "useful_knowledge_retained": "None.", "recommended_improvements": "None."}}

    analysis = analyze_visual_response(response, evidence)

    assert analysis["execution_assessments"] == []
    assert analysis["rejected_execution_assessments"][0]["execution_id"] == "native-1"


def test_postmortem_reconstructs_script_invocations_from_native_execution_events(tmp_path):
    from tools.gga_postmortem import prepare_visual_evidence

    events = [
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 1.0,
         "correlations": {"script_execution_id": "inv-1", "observation_id": "obs-before"},
         "payload": {"script_id": "fire", "step_index": 0,
             "requested_inputs": {"keys": [], "mouse_buttons": ["left"], "wheel": 0},
             "selected_source": "gcastarter_cpu_script", "lifecycle_owner": "cpu"}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 1.0,
         "correlations": {"execution_id": "native-1", "script_execution_id": "inv-1"},
         "payload": {"state": "started", "script_id": "fire"}},
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 1.05,
         "correlations": {"execution_id": "native-1", "script_execution_id": "inv-1"},
         "payload": {"event": "mousedown", "button": "left"}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 1.2,
         "correlations": {"execution_id": "native-1", "script_execution_id": "inv-1"},
         "payload": {"state": "completed", "script_id": "fire"}},
    ]

    evidence = prepare_visual_evidence(events, tmp_path, game_id="game", duration_s=2)

    assert len(evidence["eligible_executions"]) == 1
    execution = evidence["eligible_executions"][0]
    assert execution["execution_id"] == "inv-1"
    assert execution["script_id"] == "fire"
    assert execution["physical_execution_confirmed"] is True
    assert execution["physically_executed_inputs"]["mouse_buttons"] == ["left"]
    assert execution["start_s"] == 1.0
    assert execution["completion_s"] == 1.2


def test_postmortem_prompt_includes_public_objective_and_controls():
    from tools.gga_postmortem import _build_prompt

    prompt = _build_prompt({"game_id": "sample", "duration_s": 2,
        "game_context": {"objective": "maximize score", "controls": "press left"},
        "timeline": [], "eligible_executions": [], "recognized_gameplay_text": [],
        "strategic_request_evidence": [], "score_progression": [],
        "review_screenshots": [], "screenshots": []},
        {"input_activity": {}})

    assert '"objective":"maximize score"' in prompt
    assert '"controls":"press left"' in prompt


def test_postmortem_prompt_includes_recognized_gameplay_text_once():
    from tools.gga_postmortem import _build_prompt

    prompt = _build_prompt({"game_id": "sample", "duration_s": 2,
        "game_context": {}, "timeline": [], "eligible_executions": [],
        "recognized_gameplay_text": [{"source_observation_id": "obs",
            "regions": [{"text": "Blocked"}]}], "strategic_request_evidence": [],
        "score_progression": [], "review_screenshots": [], "screenshots": []},
        {"input_activity": {}})

    assert prompt.count('"text":"Blocked"') == 1


def test_execution_assessments_are_requested_in_bounded_complete_batches():
    from tools.gga_postmortem import _assess_execution_batches

    executions = [{"execution_id": f"e{index}", "script_id": "move",
        "supporting_observation_ids": []} for index in range(13)]

    class FakeClient:
        def __init__(self):
            self.prompts = []

        def run_structured(self, *, prompt, image_paths, schema):
            self.prompts.append(prompt)
            marker = "Execution evidence batch:\n"
            batch = json.loads(prompt.split(marker, 1)[1].split(
                "\nScreenshots are identified", 1)[0])
            return ({"parsed": {"execution_assessments": [{
                "execution_id": row["execution_id"], "script_id": row["script_id"],
                "outcome": "uncertain", "explanation": "Insufficient evidence.",
                "supporting_observation_ids": []} for row in batch]}}, 0.25)

    client = FakeClient()
    assessments, errors, latency = _assess_execution_batches(client, {
        "game_id": "sample", "eligible_executions": executions})

    assert len(client.prompts) == 2
    assert len(assessments) == 13
    assert not errors
    assert latency == 0.5


def test_execution_assessment_retries_only_invalid_or_missing_ids_and_refs():
    from tools.gga_postmortem import _assess_execution_batches

    calls = []
    executions = [
        {"execution_id": "e1", "script_id": "move", "supporting_observation_ids": ["o1"]},
        {"execution_id": "e2", "script_id": "fire", "supporting_observation_ids": ["o2"]},
    ]

    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            calls.append((prompt, list(image_paths)))
            if len(calls) == 1:
                return {"parsed": {"execution_assessments": [
                    {"execution_id": "e1", "script_id": "move", "outcome": "effective",
                        "explanation": "Moved.", "supporting_observation_ids": ["bad-ref"]},
                    {"execution_id": "e1", "script_id": "move", "outcome": "uncertain",
                        "explanation": "Evidence is inconclusive.", "supporting_observation_ids": ["o1"]},
                    {"execution_id": "e2", "script_id": "fire", "outcome": "uncertain",
                        "explanation": "Shot result is unclear.", "supporting_observation_ids": ["o2"]}]}}, .1
            batch = json.loads(prompt.split("Execution evidence batch:\n", 1)[1].split(
                "\nScreenshots", 1)[0])
            return {"parsed": {"execution_assessments": [{
                "execution_id": row["execution_id"], "script_id": row["script_id"],
                "outcome": "uncertain", "explanation": "Evidence is unclear.",
                "supporting_observation_ids": row["supporting_observation_ids"]}
                for row in batch]}}, .1

    rows, errors, _ = _assess_execution_batches(Client(), {"game_id": "x",
        "eligible_executions": executions, "review_screenshots": [
            {"screenshot_id": "o1", "image_path": "/tmp/o1.jpg"},
            {"screenshot_id": "o2", "image_path": "/tmp/o2.jpg"}]})

    assert len(calls) == 1
    assert {row["execution_id"] for row in rows if row["assessment_source"] == "gpt"} == {"e1", "e2"}
    assert errors == []


def test_execution_fallback_keeps_validation_history_per_execution():
    from tools.gga_postmortem import _assess_execution_batches

    calls = 0
    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            nonlocal calls
            calls += 1
            if calls == 1:
                return {"parsed": {"execution_assessments": [
                    {"execution_id": "e1", "script_id": "wrong", "outcome": "uncertain",
                        "explanation": "No", "supporting_observation_ids": []}]}}, .1
            return {"parsed": {"execution_assessments": []}}, .1

    rows, errors, _ = _assess_execution_batches(Client(), {"eligible_executions": [
        {"execution_id": "e1", "script_id": "s1", "supporting_observation_ids": []},
        {"execution_id": "e2", "script_id": "s2", "supporting_observation_ids": []}]})
    failure_by_id = {row["execution_id"]: row["assessment_failure_reason"] for row in rows}
    assert calls == 2
    assert "script ID mismatch" in failure_by_id["e1"]
    assert "missing" in failure_by_id["e2"].casefold()
    assert "script ID mismatch" not in failure_by_id["e2"]
    assert len(errors) == 2


def test_visual_batches_keep_valid_rows_and_retry_only_missing_screenshot():
    from tools.gga_postmortem import _review_visual_batches

    calls = []
    def assessment(screenshot_id):
        return {"screenshot_id": screenshot_id, "state": "active_gameplay",
            "visible_progress": False, "action_correlated_change": False,
            "summary": f"Reviewed {screenshot_id}."}

    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            ids = [row["screenshot_id"] for row in json.loads(
                prompt.split("Screenshot IDs and times: ", 1)[1].split(
                    "\nActions between", 1)[0])]
            calls.append(ids)
            invalid = assessment(ids[0])
            invalid["state"] = "not-a-state"
            states = [invalid, assessment(ids[0]), assessment("unknown")]
            if len(calls) > 1:
                states = [assessment(ids[-1])]
            return {"parsed": {"state_assessments": states, "problems": [],
                "overall_summary": "Reviewed."}}, .1

    rows, errors, _ = _review_visual_batches(Client(), {"review_screenshots": [
        {"screenshot_id": "o1", "elapsed_s": 1, "image_path": "/tmp/o1.jpg"},
        {"screenshot_id": "o2", "elapsed_s": 2, "image_path": "/tmp/o2.jpg"}],
        "timeline": []}, image_cache=Path("/tmp/gca-visual-test"))

    assert calls == [["o1", "o2"], ["o2"]]
    assert {row["screenshot_id"]: row["state"] for row in rows["state_assessments"]} == {
        "o1": "active_gameplay", "o2": "active_gameplay"}
    assert errors == []


def test_visual_batches_assign_unknown_when_screenshot_remains_unassessed():
    from tools.gga_postmortem import _review_visual_batches

    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            return {"parsed": {"state_assessments": [], "problems": [],
                "overall_summary": "No screenshot classification."}}, .1

    rows, errors, _ = _review_visual_batches(Client(), {"review_screenshots": [
        {"screenshot_id": "o1", "elapsed_s": 1, "image_path": "/tmp/o1.jpg"}],
        "timeline": []}, image_cache=Path("/tmp/gca-visual-test"))
    assert rows["state_assessments"][0]["state"] == "unknown"
    assert errors


def test_strategic_retry_rebuilds_images_from_only_unresolved_records(tmp_path):
    from PIL import Image
    from tools.gga_postmortem import _assess_strategic_batches

    screenshots = {}
    for name in ("source-1", "exec-1", "source-2", "exec-2"):
        path = tmp_path / f"{name}.jpg"
        Image.new("RGB", (10, 10), "white").save(path)
        screenshots[name] = {"screenshot_id": name, "elapsed_s": 1,
            "image_path": str(path)}
    records = [{"request_id": f"r{i}", "script_id": f"s{i}",
        "execution_id": f"e{i}", "source_observation_ids": [f"source-{i}"],
        "execution_observation_ids": [f"exec-{i}"]} for i in (1, 2)]
    calls = []

    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            rows = json.loads(prompt.split("Records: ", 1)[1])
            calls.append((rows, list(image_paths)))
            selected = rows[0] if len(calls) == 1 else rows[-1]
            if len(calls) == 1:
                outputs = [{"request_id": "r1", "script_id": "s1", "execution_id": "e1",
                    "spatial_applicability": "applicable", "explanation": "Supported at execution.",
                    "supporting_observation_ids": ["exec-1"]}]
            else:
                outputs = [{"request_id": selected["request_id"],
                    "script_id": selected["script_id"], "execution_id": selected["execution_id"],
                    "spatial_applicability": "uncertain", "explanation": "Unclear.",
                    "supporting_observation_ids": []}]
            return {"parsed": {"strategic_assessments": outputs}}, .1

    output, errors, _ = _assess_strategic_batches(Client(), {
        "strategic_request_evidence": records,
        "all_screenshots": list(screenshots.values())}, image_cache=tmp_path / "cache")
    assert [row["request_id"] for row in output] == ["r1", "r2"]
    assert not errors
    assert len(calls) == 2
    assert {Path(path).name for path in calls[0][1]} == {
        "source-1.jpg", "exec-1.jpg", "source-2.jpg", "exec-2.jpg"}
    assert [row["request_id"] for row in calls[1][0]] == ["r2"]
    assert {Path(path).name for path in calls[1][1]} == {"source-2.jpg", "exec-2.jpg"}


def test_strategic_oversized_retry_splits_only_unresolved_and_keeps_accepted():
    from tools.gga_postmortem import _assess_strategic_batches

    records = [{"request_id": f"r{i}", "script_id": f"s{i}",
        "execution_id": f"e{i}", "source_observation_ids": [],
        "execution_observation_ids": []} for i in (1, 2, 3)]
    calls = []
    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            rows = json.loads(prompt.split("Records: ", 1)[1])
            calls.append([row["request_id"] for row in rows])
            if len(calls) == 1:
                return {"parsed": {"strategic_assessments": [{"request_id": "r1",
                    "script_id": "s1", "execution_id": "e1",
                    "spatial_applicability": "uncertain", "explanation": "Unclear.",
                    "supporting_observation_ids": []}]}}, .1
            if len(calls) == 2:
                raise RuntimeError("input_too_large")
            row = rows[0]
            return {"parsed": {"strategic_assessments": [{"request_id": row["request_id"],
                "script_id": row["script_id"], "execution_id": row["execution_id"],
                "spatial_applicability": "uncertain", "explanation": "Unclear.",
                "supporting_observation_ids": []}]}}, .1

    output, errors, _ = _assess_strategic_batches(Client(), {
        "strategic_request_evidence": records}, image_cache=Path("/tmp/gca-strategic-split"))
    assert calls == [["r1", "r2", "r3"], ["r2", "r3"], ["r2"], ["r3"]]
    assert [row["request_id"] for row in output] == ["r1", "r2", "r3"]
    assert all(row["assessment_source"] == "gpt" for row in output)
    assert not errors


def test_visual_retry_consolidates_overlapping_findings_against_accepted_screenshots():
    from tools.gga_postmortem import _review_visual_batches

    def state(screenshot_id):
        return {"screenshot_id": screenshot_id, "state": "active_gameplay",
            "visible_progress": False, "action_correlated_change": False,
            "summary": "Gameplay remains active."}

    def problem(screenshot_ids, description):
        return {"category": "repeating_actions_no_visible_result", "start_s": 1,
            "end_s": 2, "duration_s": 1, "description": description,
            "screenshot_ids": screenshot_ids, "execution_ids": ["e1"],
            "confirmed_cause": "The repeated movement produced no visible progress.",
            "cause_confidence": "likely"}

    class Client:
        calls = 0
        def run_structured(self, *, prompt, image_paths, schema):
            self.calls += 1
            rows = json.loads(prompt.split("Screenshot IDs and times: ", 1)[1].split(
                "\nActions between", 1)[0])
            if self.calls == 1:
                return {"parsed": {"state_assessments": [state("o1")],
                    "problems": [problem(["o1", "unknown"], "Repeated movement stalls.")],
                    "overall_summary": "Stalled."}}, .1
            return {"parsed": {"state_assessments": [state("o2")],
                "problems": [problem(["o2"], "Movement still produces no progress.")],
                "overall_summary": "Still stalled."}}, .1

    result, errors, _ = _review_visual_batches(Client(), {"review_screenshots": [
        {"screenshot_id": "o1", "elapsed_s": 1, "image_path": "/tmp/o1.jpg"},
        {"screenshot_id": "o2", "elapsed_s": 2, "image_path": "/tmp/o2.jpg"}],
        "eligible_executions": [{"execution_id": "e1", "start_s": 1,
            "completion_s": 2}]}, image_cache=Path("/tmp/gca-visual-problem-test"))
    assert not errors
    assert len(result["problems"]) == 1
    assert result["problems"][0]["screenshot_ids"] == ["o1", "o2"]
    assert result["problems"][0]["execution_ids"] == ["e1"]
    assert "no progress" in result["problems"][0]["description"].casefold()


def test_strategic_assessment_prompt_includes_execution_state_and_screenshots(tmp_path):
    from PIL import Image
    from tools.gga_postmortem import _assess_strategic_batches

    paths = {}
    for name in ("source", "before", "after"):
        path = tmp_path / f"{name}.jpg"
        Image.new("RGB", (8, 8), "white").save(path)
        paths[name] = str(path)
    captured = []

    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            captured.append((prompt, image_paths))
            return {"parsed": {"strategic_assessments": [{"request_id": "r1",
                "script_id": "move", "execution_id": "e1",
                "spatial_applicability": "applicable", "explanation": "Player remained nearby.",
                "supporting_observation_ids": ["after"]}]}}, .1

    execution = {"execution_id": "e1", "script_id": "move", "start_s": 4.0,
        "completion_s": 5.0, "requested_inputs": {"keys": ["d"]},
        "physically_executed_inputs": {"keys": ["d"]},
        "supporting_observation_ids": ["before", "after"],
        "before_observation_id": "before", "after_observation_id": "after"}
    result, errors, _ = _assess_strategic_batches(Client(), {
        "strategic_request_evidence": [{"request_id": "r1", "script_id": "move",
            "execution_id": "e1", "request_elapsed_s": 1.0, "response_elapsed_s": 2.0,
            "source_observation_ids": ["source"]}],
        "eligible_executions": [execution], "all_screenshots": [
            {"screenshot_id": name, "elapsed_s": when, "image_path": path}
            for name, when, path in (("source", 1., paths["source"]),
                ("before", 4., paths["before"]), ("after", 5., paths["after"]))]},
        image_cache=tmp_path / "cache")

    assert not errors and result[0]["spatial_applicability"] == "applicable"
    prompt, images = captured[0]
    assert all(token in prompt for token in ('"source"', '"before"', '"after"', '"keys":["d"]'))
    assert {Path(path).name for path in images} == {"source.jpg", "before.jpg", "after.jpg"}


def test_execution_assessment_batch_retries_and_falls_back_to_uncertain():
    from tools.gga_postmortem import _assess_execution_batches

    executions = [{"execution_id": "e1", "script_id": "move",
        "supporting_observation_ids": []}, {"execution_id": "e2",
        "script_id": "fire", "supporting_observation_ids": []}]

    class RetryThenFail:
        def __init__(self):
            self.calls = 0

        def run_structured(self, *, prompt, image_paths, schema):
            self.calls += 1
            if self.calls == 1:
                raise RuntimeError("temporary model error")
            return ({"parsed": {"execution_assessments": [{
                "execution_id": "e1", "script_id": "move", "outcome": "uncertain",
                "explanation": "There is no paired visual evidence.",
                "supporting_observation_ids": []}]}}, 0.4)

    client = RetryThenFail()
    assessments, errors, latency = _assess_execution_batches(client, {
        "game_id": "sample", "eligible_executions": executions})

    assert client.calls == 2
    assert assessments[0]["assessment_source"] == "gpt"
    fallback = next(row for row in assessments if row["execution_id"] == "e2")
    assert fallback["outcome"] == "uncertain"
    assert fallback["assessment_source"] == "fallback"
    assert "temporary model error" in fallback["assessment_failure_reason"]
    assert errors and latency == 0.4


def test_strategic_source_screenshots_and_vlm_requests_are_indexed(tmp_path):
    from PIL import Image
    from tools.gga_postmortem import prepare_visual_evidence, collect_strategic_request_evidence

    for name in ("source", "later"):
        Image.new("RGB", (8, 8), (1, 1, 1)).save(tmp_path / f"{name}.jpg")
    events = [
        {"event_type": "evidence.screenshot_retained", "elapsed_gameplay_s": 1,
         "payload": {"observation_id": "source", "path": "source.jpg"}},
        {"event_type": "evidence.screenshot_retained", "elapsed_gameplay_s": 2,
         "payload": {"observation_id": "later", "path": "later.jpg"}},
        {"event_type": "gcastarter.strategic_request_evidence", "elapsed_gameplay_s": 1,
         "payload": {"source_observation_id": "source", "source_timestamp_s": 1,
             "execution_evidence": [{"execution_id": "e1"}]}},
        {"event_type": "vlm.request", "timestamp_monotonic": 100,
         "request_id": "r1", "payload": {"request_type": "strategic_scripts",
             "status": "valid", "parsed": {"recommended_script_ids": ["move"]},
             "screenshot_refs": []}},
        {"event_type": "vlm.response", "timestamp_monotonic": 102,
         "elapsed_gameplay_s": 3, "request_id": "r1",
         "payload": {"request_type": "strategic_scripts", "status": "valid",
             "parsed": {"recommended_script_ids": ["move"]}}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 4,
         "payload": {"selected_source": "gcastarter_strategic_script", "request_id": "r1",
             "script_id": "move", "script_execution_id": "e1"}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "elapsed_gameplay_s": 5,
         "payload": {"request_id": "r1", "execution_id": "e1", "script_id": "move",
             "physical_execution_status": "completed", "physical_execution_record": {"status": "completed"}}},
    ]
    evidence = prepare_visual_evidence(events, tmp_path, game_id="game", duration_s=6,
        max_screenshots=1)
    requests = collect_strategic_request_evidence(events, evidence)

    assert len(evidence["screenshots"]) == 1
    assert requests[0]["request_id"] == "r1"
    assert requests[0]["source_observation_ids"] == ["source"]
    assert requests[0]["source_screenshot_paths"] == [str((tmp_path / "source.jpg").resolve())]
    assert requests[0]["execution_id"] == "e1"


def test_p07_requires_deadline_activation_pair_and_p09_uses_submission_intervals():
    from tools.gga_postmortem import calculate_strategic_performance_metrics

    events = [
        {"event_type": "model.request.created", "timestamp_monotonic": 10,
         "payload": {"request_id": "r1", "request_type": "strategic_scripts"}},
        {"event_type": "model.request.created", "timestamp_monotonic": 20,
         "payload": {"request_id": "r2", "request_type": "strategic_scripts"}},
        {"event_type": "gcastarter.performance", "payload": {"metric_id": "P07",
             "value": 91.9, "intended_deadline_monotonic": 100,
             "scheduler_activation_monotonic": 101.25}, "correlations": {"request_id": "r2"}},
        {"event_type": "gcastarter.performance", "payload": {"metric_id": "P07", "value": 91.9},
         "correlations": {"request_id": "r1"}},
    ]
    metrics = calculate_strategic_performance_metrics(events)

    assert metrics["measurements"]["P07"]["samples"] == [1.25]
    assert metrics["measurements"]["P09"]["samples"] == [10.0]


def test_p09_cadence_does_not_split_recovery_and_gameplay_requests():
    from tools.gga_postmortem import calculate_strategic_performance_metrics

    events = [
        {"event_type": "model.request.created", "timestamp_monotonic": 100.0,
         "correlations": {"request_id": "recovery-1"},
         "payload": {"request_type": "strategic_recovery"}},
        {"event_type": "model.request.created", "timestamp_monotonic": 110.0,
         "correlations": {"request_id": "gameplay-1"},
         "payload": {"request_type": "strategic_scripts"}},
        {"event_type": "model.request.created", "timestamp_monotonic": 120.0,
         "correlations": {"request_id": "gameplay-2"},
         "payload": {"request_type": "strategic_scripts"}},
        {"event_type": "model.request.created", "timestamp_monotonic": 130.0,
         "correlations": {"request_id": "recovery-2"},
         "payload": {"request_type": "strategic_recovery"}},
    ]

    metrics = calculate_strategic_performance_metrics(events)

    assert metrics["measurements"]["P09"]["samples"] == [10.0, 10.0, 10.0]


def test_lifecycle_interval_ends_at_confirmed_active_sample_and_recovery_uses_id():
    from tools.gga_postmortem import analyze_visual_response, calculate_start_restart_metrics

    evidence = {"game_id": "g", "duration_s": 20,
        "screenshots": [{"screenshot_id": "s0", "elapsed_s": 0},
            {"screenshot_id": "s1", "elapsed_s": 5}, {"screenshot_id": "s2", "elapsed_s": 8}],
        "action_ids": [], "action_events": [], "verified_executions": []}
    response = {"state_assessments": [
        {"screenshot_id": "s0", "state": "active_gameplay", "visible_progress": True,
         "action_correlated_change": False, "summary": "Gameplay."},
        {"screenshot_id": "s1", "state": "death_or_restart", "visible_progress": False,
         "action_correlated_change": False, "summary": "Restart screen."},
        {"screenshot_id": "s2", "state": "active_gameplay", "visible_progress": True,
         "action_correlated_change": False, "summary": "Gameplay resumed."}],
        "execution_assessments": [], "problems": [], "overall_summary": "Recovered.",
        "strategic_memory_analysis": {"useful_discoveries": "", "redundant_or_stale_information": "",
            "incorrect_observations": "", "useful_knowledge_retained": "",
            "recommended_improvements": ""}}
    analysis = analyze_visual_response(response, evidence)
    recovery = calculate_start_restart_metrics([
        {"event_type": "gcastarter.start_restart", "timestamp_monotonic": 100,
         "payload": {"phase": "recovery_started", "kind": "restart", "recovery_id": "r"}},
        {"event_type": "gcastarter.start_restart", "timestamp_monotonic": 106.5,
         "payload": {"phase": "recovery_succeeded", "kind": "active", "recovery_id": "r"}},
    ])

    restart = next(row for row in analysis["state_intervals_approx"]
        if row["state"] == "death_or_restart")
    assert restart["start_s"] == 5 and restart["end_s"] == 8
    assert recovery["restart_durations_s"] == [6.5]


def test_causal_claim_without_evidence_is_downgraded_and_partial_refs_are_kept():
    from tools.gga_postmortem import analyze_visual_response

    evidence = {"game_id": "g", "duration_s": 5,
        "screenshots": [{"screenshot_id": "s0", "elapsed_s": 0},
            {"screenshot_id": "s1", "elapsed_s": 5}],
        "action_ids": ["e1"], "action_events": [{"execution_id": "e1", "elapsed_s": 2}],
        "verified_executions": []}
    response = {"state_assessments": [{"screenshot_id": "s0", "state": "active_gameplay",
            "visible_progress": False, "action_correlated_change": False, "summary": "Start."},
        {"screenshot_id": "s1", "state": "active_gameplay", "visible_progress": True,
            "action_correlated_change": False, "summary": "End."}],
        "execution_assessments": [], "overall_summary": "No conclusion.",
        "strategic_memory_analysis": {"useful_discoveries": "", "redundant_or_stale_information": "",
            "incorrect_observations": "", "useful_knowledge_retained": "",
            "recommended_improvements": ""},
        "problems": [{"category": "other", "start_s": 1, "end_s": 3, "duration_s": 2,
            "description": "Problem.", "screenshot_ids": ["s0", "bad"],
            "execution_ids": ["e1", "bad-exec"], "confirmed_cause": "Unknown mechanism",
            "cause_confidence": "confirmed"}]}
    analysis = analyze_visual_response(response, evidence)

    assert analysis["problems"][0]["screenshot_ids"] == ["s0"]
    assert analysis["problems"][0]["execution_ids"] == ["e1"]
    assert analysis["problems"][0]["cause_confidence"] == "unknown"


def test_recommendation_freshness_does_not_require_a03_outcome():
    from tools.gga_postmortem import calculate_recommendation_freshness_metrics

    events = []
    rows = [
        ("req-a", "script-a", "exec-a", 1.0, 3.0, 5.0, "effective"),
        ("req-b", "script-b", "exec-b", 10.0, 14.0, 15.0, "ineffective"),
    ]
    for index, (request_id, script_id, execution_id, source_t, response_t,
                execution_t, outcome) in enumerate(rows):
        events.extend([
            {"event_type": "model.request.created", "elapsed_gameplay_s": source_t,
                "payload": {"request_id": request_id, "request_type": "strategic_scripts",
                    "source_observation_id": f"obs-{index}"}},
            {"event_type": "model.response", "elapsed_gameplay_s": response_t,
                "payload": {"request_id": request_id, "request_type": "strategic_scripts",
                    "status": "valid", "recommended_script_ids": [script_id]}},
            {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": execution_t,
                "payload": {"selected_source": "gcastarter_strategic_script",
                    "request_id": request_id, "script_id": script_id,
                    "script_execution_id": execution_id}},
            {"event_type": "gcastarter.gameplay_execution_evidence",
                "payload": {"request_id": request_id, "physical_execution_status": "completed",
                    "script_id": script_id,
                    "execution_id": execution_id,
                    "physical_execution_record": {"native_execution_ids": [f"native-{index}"]}}},
            {"event_type": "gcastarter.gameplay_outcome_assessment",
                "payload": {"request_id": request_id, "script_id": script_id,
                    "execution_id": execution_id, "outcome": outcome}},
        ])
    # Outcome coverage is separate from request-to-execution freshness coverage.
    events.extend([
        {"event_type": "model.request.created", "elapsed_gameplay_s": 20.0,
            "payload": {"request_id": "req-c", "request_type": "strategic_scripts"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 21.0,
            "payload": {"request_id": "req-c", "request_type": "strategic_scripts",
                "status": "valid", "recommended_script_ids": ["script-c"]}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 23.0,
            "payload": {"selected_source": "gcastarter_strategic_script",
                "request_id": "req-c", "script_id": "script-c", "script_execution_id": "exec-c"}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "request_id": "req-c", "physical_execution_status": "completed",
            "script_id": "script-c", "execution_id": "exec-c",
            "physical_execution_record": {"native_execution_ids": ["native-c"]}}},
        # Continuing the same invocation must not move its execution start time.
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 8.0,
            "payload": {"selected_source": "gcastarter_strategic_script",
                "request_id": "req-a", "script_id": "script-a",
                "script_execution_id": "exec-a"}},
    ])

    metrics = calculate_recommendation_freshness_metrics(events)

    assert metrics["correlated_execution_count"] == 3
    assert metrics["delay_s"]["source_to_response"]["median"] == 2.0
    assert metrics["delay_s"]["source_to_response"]["p95"] == 4.0
    assert metrics["delay_s"]["response_to_execution"]["median"] == 2.0
    assert metrics["delay_s"]["source_to_execution"]["median"] == 4.0
    assert metrics["recommendation_age_by_outcome"]["effective"]["median"] == 4.0
    assert metrics["recommendation_age_by_outcome"]["ineffective"]["median"] == 5.0
    assert {(row["request_id"], row["script_id"], row["execution_id"])
        for row in metrics["measurements"]} == {
            ("req-a", "script-a", "exec-a"), ("req-b", "script-b", "exec-b"),
            ("req-c", "script-c", "exec-c")}

    rendered = render_postmortem({"episodes": [{"game_id": "freshness-game",
        "episode_id": "ep1", "duration_s": 1, "trace_metrics": {"strategic_llm": {}},
        "recommendation_freshness_metrics": metrics}]})
    assert "Strategic recommendation freshness" in rendered
    assert "| freshness-game | 3 | 2.00s / 4.00s | 2.00s / 2.00s | 4.00s / 5.00s |" in rendered
    assert "effective: 4.00s" in rendered


def test_recommendation_freshness_requires_response_script_link():
    from tools.gga_postmortem import calculate_recommendation_freshness_metrics

    events = [
        {"event_type": "model.request.created", "elapsed_gameplay_s": 1,
         "payload": {"request_id": "r", "request_type": "strategic_scripts"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 2,
         "payload": {"request_id": "r", "request_type": "strategic_scripts", "status": "valid",
             "recommended_script_ids": ["recommended"]}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 3,
         "payload": {"selected_source": "gcastarter_strategic_script", "request_id": "r",
             "script_id": "other", "script_execution_id": "e"}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "request_id": "r", "script_id": "other", "execution_id": "e",
            "physical_execution_status": "completed",
            "physical_execution_record": {"confirmed_physical_inputs": {"keys": ["a"]}}}},
    ]

    assert calculate_recommendation_freshness_metrics(events)["correlated_execution_count"] == 0


def test_recommendation_execution_delay_uses_native_start_not_selection_time():
    from tools.gga_postmortem import calculate_recommendation_freshness_metrics

    events = [
        {"event_type": "model.request.created", "elapsed_gameplay_s": 1,
         "payload": {"request_id": "r", "request_type": "strategic_scripts"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 2,
         "payload": {"request_id": "r", "request_type": "strategic_scripts", "status": "valid",
             "recommended_script_ids": ["move"]}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 5,
         "correlations": {"script_execution_id": "e", "request_id": "r"},
         "payload": {"selected_source": "gcastarter_strategic_script", "script_id": "move"}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 4.5,
         "correlations": {"script_execution_id": "e", "execution_id": "native"},
         "payload": {"state": "started"}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "elapsed_gameplay_s": 5.1,
         "payload": {"request_id": "r", "script_id": "move", "execution_id": "e",
             "physical_execution_status": "completed",
             "physical_execution_record": {"status": "completed", "confirmed": True}}},
    ]

    result = calculate_recommendation_freshness_metrics(events)

    assert result["measurements"][0]["response_to_execution_s"] == 2.5
    assert result["measurements"][0]["source_to_execution_s"] == 3.5


def test_spatial_recommendation_freshness_uses_source_age_and_execution_observation():
    from tools.gga_postmortem import calculate_recommendation_freshness_metrics

    events = [
        {"event_type": "model.request.created", "elapsed_gameplay_s": 1,
            "payload": {"request_id": "r", "request_type": "strategic_scripts",
                "source_observation_id": "obs-source"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 2,
            "payload": {"request_id": "r", "request_type": "strategic_scripts",
                "status": "valid", "recommended_script_ids": ["aim"]}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 13,
            "payload": {"selected_source": "gcastarter_strategic_script", "request_id": "r",
                "script_id": "aim", "script_execution_id": "e", "spatial_recommendation": True,
                "recommendation_source_observation_id": "obs-source",
                "recommendation_source_timestamp_s": 1,
                "recommendation_screenshot_observation_ids": ["obs-source"],
                "execution_observation_id": "obs-now"}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "request_id": "r", "script_id": "aim", "execution_id": "e",
            "physical_execution_status": "completed",
            "physical_execution_record": {"confirmed_physical_inputs": {"mouse": True}}}},
        {"event_type": "gcastarter.gameplay_outcome_assessment", "payload": {
            "execution_request_id": "r", "script_id": "aim", "execution_id": "e",
            "outcome": "uncertain"}},
    ]

    metrics = calculate_recommendation_freshness_metrics(events)

    assert metrics["correlated_execution_count"] == 1
    assert metrics["measurements"][0]["source_observation_id"] == "obs-source"
    assert metrics["measurements"][0]["spatial_information_status"] == "stale"
    assert metrics["spatial_information_status_counts"]["stale"] == 1


def test_recommendation_freshness_uses_one_clock_domain_for_source_and_execution():
    from tools.gga_postmortem import calculate_recommendation_freshness_metrics

    events = [
        # The observation clock and runtime elapsed field have different origins.
        {"event_type": "observation.available", "elapsed_gameplay_s": 17.4,
         "timestamp_monotonic": 100.0,
         "correlations": {"observation_id": "source"}},
        {"event_type": "model.request.created", "elapsed_gameplay_s": 17.4,
         "timestamp_monotonic": 100.5,
         "correlations": {"request_id": "r", "observation_id": "source"},
         "payload": {"request_type": "strategic_scripts", "source_observation_id": "source"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 23.6,
         "timestamp_monotonic": 108.4,
         "correlations": {"request_id": "r"},
         "payload": {"request_type": "strategic_scripts", "status": "valid",
             "recommended_script_ids": ["aim"]}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 23.6,
         "timestamp_monotonic": 108.5,
         "correlations": {"script_execution_id": "invocation", "request_id": "r"},
         "payload": {"selected_source": "gcastarter_strategic_script", "request_id": "r",
             "script_id": "aim", "script_execution_id": "invocation",
             "spatial_recommendation": True, "recommendation_source_observation_id": "source",
             "recommendation_screenshot_observation_ids": ["source"]}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 28.17,
         "timestamp_monotonic": 108.54,
         "correlations": {"script_execution_id": "invocation"},
         "payload": {"state": "started"}},
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "request_id": "r", "script_id": "aim", "execution_id": "invocation",
            "physical_execution_status": "completed",
            "physical_execution_record": {"confirmed": True}}},
    ]

    metrics = calculate_recommendation_freshness_metrics(events)

    assert metrics["correlated_execution_count"] == 1
    row = metrics["measurements"][0]
    assert row["source_to_response_s"] == pytest.approx(8.4)
    assert row["response_to_execution_s"] == pytest.approx(.14)
    assert row["source_to_execution_s"] == pytest.approx(8.54)
    assert row["spatial_information_status"] == "uncertain"


def test_shadow_metrics_group_repeated_ineffective_executions_by_message_and_target():
    from tools.gga_postmortem import calculate_gameplay_outcome_metrics, render_postmortem

    events = []
    for execution_id in ("e1", "e2"):
        events.extend([
            {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
                "script_id": "click-target", "execution_id": execution_id,
                "physical_execution_status": "completed",
                "physical_execution_record": {"confirmed_physical_inputs": {"mouse": True}}}},
            {"event_type": "gcastarter.gameplay_outcome_assessment", "payload": {
                "script_id": "click-target", "execution_id": execution_id,
                "outcome": "ineffective"}},
        ])
    events.append({"event_type": "gcastarter.gameplay_failure_assessment", "payload": {
        "identified_failure_message": "Target is blocked", "script_relevance": "relevant",
        "associated_executions": [{"script_id": "click-target", "execution_id": "e1"},
            {"script_id": "click-target", "execution_id": "e2"}],
        "target_coordinates": [{"execution_id": "e1", "coordinates": [0.4, 0.6]},
            {"execution_id": "e2", "coordinates": [0.4, 0.6]}]}})

    metrics = calculate_gameplay_outcome_metrics(events)

    assert metrics["repeated_ineffective_failure_patterns"] == [{
        "script_id": "click-target", "target_coordinates": "0.4,0.6",
        "failure_message": "Target is blocked", "ineffective_execution_count": 2,
        "execution_ids": ["e1", "e2"]}]
    rendered = render_postmortem({"episodes": [{"game_id": "sample", "episode_id": "ep",
        "duration_s": 0, "trace_metrics": {"strategic_llm": {}},
        "gameplay_outcome_metrics": metrics}]})
    assert "## Repeated ineffective executions" in rendered
    assert "Target is blocked" in rendered and "0.4,0.6" in rendered

    events[-1]["payload"]["target_coordinates"][1]["coordinates"] = ["invalid", 0.6]
    invalid_metrics = calculate_gameplay_outcome_metrics(events)
    assert invalid_metrics["repeated_ineffective_failure_patterns"] == []


def test_a03_metrics_separate_reviewed_inferred_unreviewed_and_bad_references():
    from tools.gga_postmortem import calculate_gameplay_outcome_metrics, render_postmortem

    events = [
        {"event_type": "gcastarter.gameplay_execution_evidence", "payload": {
            "script_id": "move", "execution_id": "e1",
            "physical_execution_status": "completed"}},
        {"event_type": "gcastarter.gameplay_outcome_assessment", "payload": {
            "script_id": "move", "execution_id": "e1", "outcome": "effective",
            "evidence_reference_status": "directly_reviewed",
            "outcome_basis": "inferred_from_directly_reviewed_evidence"}},
        {"event_type": "gcastarter.gameplay_outcome_evidence_status", "payload": {
            "script_id": "jump", "execution_id": "e2", "evidence_status": "unreviewed"}},
        {"event_type": "gcastarter.gameplay_outcome_reference_issue", "payload": {
            "execution_id": "missing", "reference_status": "invalid"}},
        {"event_type": "gcastarter.gameplay_outcome_reference_issue", "payload": {
            "execution_id": "e1", "reference_status": "ambiguous"}},
    ]

    metrics = calculate_gameplay_outcome_metrics(events)

    assert metrics["evidence_reference_status_counts"] == {
        "directly_reviewed": 1, "inferred_outcome": 1,
        "inferred_without_visual_evidence": 0, "unreviewed": 1,
        "invalid": 1, "ambiguous": 1}
    rendered = render_postmortem({"episodes": [{"game_id": "sample", "episode_id": "ep",
        "duration_s": 0, "trace_metrics": {"strategic_llm": {}},
        "gameplay_outcome_metrics": metrics}]})
    assert "### Evidence reference status" in rendered
    assert "| Game | Eligible | Directly reviewed | Inferred | Unreviewed | Unavailable | " in rendered


def test_postmortem_counts_failure_messages_scripts_and_repeated_executions():
    events = [
        {"event_type": "gcastarter.gameplay_text_observation", "payload": {
            "source_observation_id": "o1", "source_timestamp_s": 1.0,
            "regions": [{"text": "Cannot reach that block"}],
            "executions": [{"script_id": "mine", "execution_id": "e1"}]}},
        {"event_type": "gcastarter.gameplay_failure_assessment", "payload": {
            "source_observation_id": "o1", "identified_failure_message": "Cannot reach that block",
            "original_ocr_text": "Cannot reach that block", "script_relevance": "relevant",
            "associated_executions": [{"script_id": "mine", "execution_id": "e1"}]}},
        {"event_type": "gcastarter.gameplay_failure_assessment", "payload": {
            "source_observation_id": "o2", "identified_failure_message": "Cannot reach that block",
            "original_ocr_text": "Cannot reach that block", "script_relevance": "relevant",
            "associated_executions": [{"script_id": "mine", "execution_id": "e2"}]}},
    ]
    metrics = calculate_gameplay_failure_metrics(events)
    assert metrics["detected_failure_message_count"] == 2
    assert metrics["failure_counts_by_message"] == {"Cannot reach that block": 2}
    assert metrics["failure_counts_by_script"] == {"mine": 2}
    assert metrics["repeated_execution_association_count"] == 1
    assert metrics["repeated_execution_associations"] == [{"message": "Cannot reach that block",
        "script_id": "mine", "execution_count": 2, "repeated_execution_count": 1}]
    from tools.gga_postmortem import _render_episode
    rendered = _render_episode({"game_id": "cavebots", "run_id": "run", "duration_s": 4,
        "visual_status": "unavailable", "trace_metrics": {"strategic_llm": {}},
        "gameplay_failure_metrics": metrics})
    assert "explicit failures identified by GPT Luna: 2" in rendered
    assert "Cannot reach that block: 2" in rendered
    assert "mine: 2" in rendered
    assert "2 distinct executions" in rendered
    report_md = render_postmortem({"episodes": [{"game_id": "cavebots", "run_id": "r",
        "duration_s": 4, "visual_status": "unavailable",
        "trace_metrics": {"strategic_llm": {}}, "start_restart_metrics": {},
        "gameplay_failure_metrics": metrics}]})
    assert "Gameplay failure feedback by game" in report_md
    assert "| cavebots | 1 | 2 | 0 | 1 |" in report_md


def test_existing_visual_outcome_prompt_receives_ocr_failure_messages_and_assessments(tmp_path):
    from tools.gga_postmortem import _build_prompt
    events = [
        {"event_type": "gcastarter.gameplay_text_observation", "elapsed_gameplay_s": 2.0,
         "payload": {"source_observation_id": "o2", "source_timestamp_s": 2.0,
             "regions": [{"text": "Cannot reach that block"}],
             "executions": [{"script_id": "mine", "execution_id": "e1"}]}},
        {"event_type": "gcastarter.gameplay_failure_assessment", "elapsed_gameplay_s": 3.0,
         "payload": {"source_observation_id": "o2", "source_timestamp_s": 2.0,
             "original_ocr_text": "Cannot reach that block",
             "identified_failure_message": "Cannot reach that block",
             "associated_executions": [{"script_id": "mine", "execution_id": "e1"}]}}
    ]
    evidence = prepare_visual_evidence(events, tmp_path, game_id="cavebots", duration_s=5)
    prompt = _build_prompt(evidence, {"input_activity": {}}, strategic_memory=[])
    assert "Cannot reach that block" in prompt
    assert '"execution_id":"e1"' in prompt
    assert "gameplay_failure_assessments" in evidence


def test_trace_metrics_report_latency_errors_scripts_and_execution_discrepancies():
    events = [
        {"event_type": "model.request.created", "elapsed_gameplay_s": 10,
         "correlations": {"request_id": "req-1"},
         "payload": {"request_type": "strategic_scripts"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 11,
         "correlations": {"request_id": "req-1"},
         "payload": {"request_type": "strategic_scripts", "status": "valid", "latency_s": 1.0,
             "findings": "Space starts the game."}},
        {"event_type": "model.request.created", "elapsed_gameplay_s": 20,
         "correlations": {"request_id": "req-2"},
         "payload": {"request_type": "strategic_scripts"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 24,
         "correlations": {"request_id": "req-2"},
         "payload": {"request_type": "strategic_scripts", "status": "timeout", "latency_s": 4.0}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 3,
         "correlations": {"execution_id": "exec-1"},
         "payload": {"execution_id": "exec-1", "state": "started", "actions": [
             {"action": "gamescaling_chunk", "steps": [
                 {"keys": ["ArrowUp"], "buttons": ["left"], "wheel": 0, "duration_ms": 200}]}]}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 3.2,
         "correlations": {"execution_id": "exec-1"},
         "payload": {"execution_id": "exec-1", "state": "completed", "actual_input": True,
             "held_keys": ["ArrowUp"], "held_buttons": ["left"]}},
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 3.1,
         "correlations": {"execution_id": "exec-1", "physical_dispatch_id": "exec-1:0"},
         "payload": {"execution_id": "exec-1", "physical_dispatch_id": "exec-1:0",
             "event": "keydown", "key": "ArrowUp"}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 5,
         "correlations": {"execution_id": "exec-2"},
         "payload": {"execution_id": "exec-2", "state": "failed", "error": "dispatch failed"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 12,
         "correlations": {"request_id": "req-1"},
         "payload": {"request_type": "strategic_scripts", "status": "valid",
             "latency_s": 1.0, "rejected_scripts": {"bad-script": ["unsupported key"]}}},
    ]

    report = calculate_trace_metrics(events)

    assert report["strategic_llm"] == {
        "request_count": 2, "response_count": 1, "failed_count": 0,
        "timeout_count": 1, "invalid_response_count": 0, "unanswered_count": 0,
        "cancelled_count": 0, "completed_unharvested_count": 0,
        "terminal_count": 2,
        "findings_count": 1, "average_findings_words": 4.0,
        "latency_s": {"count": 1, "mean": 1.0, "p95": 1.0, "max": 1.0},
        "errors": [{"request_id": "req-2", "status": "timeout", "error": None}],
    }
    assert report["script_execution"]["validation_failure_count"] == 1
    assert report["script_execution"]["execution_failure_count"] == 1
    discrepancy = report["script_execution"]["requested_executed_discrepancies"][0]
    assert discrepancy["execution_id"] == "exec-1"
    assert discrepancy["missing_buttons"] == ["left"]
    assert discrepancy["native_execution_status"] == "unverified"


def test_cancelled_model_request_is_terminal_not_unanswered():
    metrics = calculate_trace_metrics([
        {"event_type": "model.request.created", "elapsed_gameplay_s": 9,
            "correlations": {"request_id": "req-cancel"},
            "payload": {"request_type": "strategic_scripts"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 10,
            "correlations": {"request_id": "req-cancel"},
            "payload": {"request_type": "strategic_scripts", "status": "cancelled",
                "terminal": True, "error": "episode ended"}},
    ])["strategic_llm"]

    assert metrics["terminal_count"] == 1
    assert metrics["cancelled_count"] == 1
    assert metrics["unanswered_count"] == 0
    assert metrics["response_count"] == 0


def test_trace_metrics_find_repeated_action_runs_and_input_gaps_for_visual_review():
    events = []
    for index in range(6):
        events.append({"event_type": "action.execution", "elapsed_gameplay_s": index * 0.5,
            "correlations": {"execution_id": f"e{index}"},
            "payload": {"execution_id": f"e{index}", "state": "started", "actions": [
                {"action": "gamescaling_chunk", "steps": [
                    {"keys": ["ArrowLeft"], "buttons": [], "wheel": 0,
                     "duration_ms": 100 + index}]}]}})
    events.extend([
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 0.1,
         "payload": {"actual_input": True}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 0.2,
         "payload": {"actual_input": True}},
    ])

    activity = calculate_trace_metrics(events, duration_s=8)["input_activity"]

    assert activity["repeated_action_candidates_requiring_visual_result_check"][0]["count"] == 6
    assert activity["repeated_action_candidates_requiring_visual_result_check"][0]["execution_ids"] == [
        "e0", "e1", "e2", "e3", "e4", "e5"]
    assert activity["no_input_intervals_requiring_visual_state_check"][-1] == {
        "start_s": 0.2, "end_s": 8.0, "duration_s": 7.8,
        "classification": "visual_review_required_active_state"}


def test_held_input_interval_is_not_reported_as_inactivity():
    events = [
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 0.0,
         "payload": {"event": "keydown", "key": "w",
             "input_dispatch_game_time_s": 0.0,
             "physical_input_state": {"keys": ["w"], "buttons": []}}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 0.0,
         "payload": {"actual_input": True, "held_keys": ["w"], "held_buttons": []}},
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 4.0,
         "payload": {"event": "keyup", "key": "w",
             "input_dispatch_game_time_s": 4.0,
             "physical_input_state": {"keys": [], "buttons": []}}},
    ]

    intervals = calculate_trace_metrics(events, duration_s=5)["input_activity"][
        "no_input_intervals_requiring_visual_state_check"]

    assert intervals == [{"start_s": 4.0, "end_s": 5.0, "duration_s": 1.0,
        "classification": "visual_review_required_active_state"}]


def test_release_feedback_closes_hold_even_without_actual_input_flag():
    events = [
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 1.0,
         "payload": {"actual_input": True, "held_keys": ["w"], "held_buttons": []}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 3.0,
         "payload": {"actual_input": False, "held_keys": [], "held_buttons": []}},
    ]
    intervals = calculate_trace_metrics(events, duration_s=5)["input_activity"][
        "no_input_intervals_requiring_visual_state_check"]
    assert intervals == [
        {"start_s": 0.0, "end_s": 1.0, "duration_s": 1.0,
         "classification": "visual_review_required_active_state"},
        {"start_s": 3.0, "end_s": 5.0, "duration_s": 2.0,
         "classification": "visual_review_required_active_state"},
    ]


def test_repeated_empty_feedback_does_not_fragment_inactivity_or_count_as_activity():
    events = [
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 0.0,
         "payload": {"actual_input": True, "held_keys": ["w"], "held_buttons": []}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 1.0,
         "payload": {"actual_input": False, "held_keys": [], "held_buttons": []}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 2.0,
         "payload": {"actual_input": False, "held_keys": [], "held_buttons": []}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 3.0,
         "payload": {"actual_input": False, "held_keys": [], "held_buttons": []}},
    ]
    activity = calculate_trace_metrics(events, duration_s=4)["input_activity"]
    assert activity["confirmed_input_observation_count"] == 1
    assert activity["no_input_intervals_requiring_visual_state_check"] == [{
        "start_s": 1.0, "end_s": 4.0, "duration_s": 3.0,
        "classification": "visual_review_required_active_state"}]


def test_input_activity_uses_physical_dispatch_times_not_trace_arrival_times():
    events = [
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 9.0, "payload": {
            "event": "keydown", "key": "w", "input_dispatch_game_time_s": 1.0,
            "physical_input_state": {"keys": ["w"], "buttons": []}}},
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 10.0, "payload": {
            "event": "keyup", "key": "w", "input_dispatch_game_time_s": 2.0,
            "physical_input_state": {"keys": [], "buttons": []}}},
    ]
    activity = calculate_trace_metrics(events, duration_s=5)["input_activity"]
    assert activity["no_input_intervals_requiring_visual_state_check"][0]["end_s"] == 1.0
    assert activity["no_input_intervals_requiring_visual_state_check"][1] == {
        "start_s": 2.0, "end_s": 5.0, "duration_s": 3.0,
        "classification": "visual_review_required_active_state"}


def test_missing_physical_dispatch_time_is_not_replaced_by_observation_arrival():
    activity = calculate_trace_metrics([{"event_type": "input.dispatched",
        "elapsed_gameplay_s": 4.0, "payload": {"event": "keydown", "key": "w",
            "physical_input_state": {"keys": ["w"], "buttons": []}}}],
        duration_s=5)["input_activity"]
    assert activity["confirmed_input_observation_count"] == 0


def test_confirmed_persistent_held_input_covers_episode_end_without_release_event():
    events = [
        {"event_type": "input.dispatched", "elapsed_gameplay_s": 1.0, "payload": {
            "event": "keydown", "key": "w", "input_dispatch_game_time_s": 1.0,
            "physical_input_state": {"keys": ["w"], "buttons": []}}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 2.0, "payload": {
            "actual_input": True, "held_keys": ["w"], "held_buttons": []}},
    ]
    intervals = calculate_trace_metrics(events, duration_s=5)["input_activity"][
        "no_input_intervals_requiring_visual_state_check"]
    assert intervals == [{"start_s": 0.0, "end_s": 1.0, "duration_s": 1.0,
        "classification": "visual_review_required_active_state"}]


def test_visual_evidence_pairs_sampled_screenshots_with_timestamped_action_ids(tmp_path):
    from PIL import Image

    screenshot = tmp_path / "frame.jpg"
    Image.new("RGB", (8, 8), "white").save(screenshot)
    events = [
        {"event_type": "observation.available", "elapsed_gameplay_s": 1.0,
         "correlations": {"observation_id": "obs-1"},
         "payload": {"screenshot": "frame.jpg", "screenshot_retention_status": "retained",
                     "screenshot_role": "observation"}},
        {"event_type": "action.execution", "elapsed_gameplay_s": 0.9,
         "correlations": {"execution_id": "exec-1"},
         "payload": {"state": "started", "actions": [
             {"action": "gamescaling_chunk", "steps": [
                 {"keys": ["Space"], "buttons": [], "wheel": 0, "duration_ms": 200}]}]}},
    ]

    evidence = prepare_visual_evidence(events, tmp_path, game_id="test-game", duration_s=2)

    assert evidence["screenshots"] == [{
        "screenshot_id": "obs-1", "elapsed_s": 1.0,
        "image_path": str(screenshot.resolve()),
    }]
    assert evidence["timeline"][0]["actions_since_previous_screenshot"][0]["execution_ids"] == ["exec-1"]


def test_postmortem_uses_shared_script_step_verification_records():
    events = [
        {"event_type": "gcastarter.script_arbitration", "correlations": {
            "script_execution_id": "inv", "observation_id": "obs"},
         "payload": {"script_id": "move", "selected_source": "gcastarter_cpu_script",
             "step_index": 0, "dispatched_ms": 100}},
        {"event_type": "input.dispatched", "correlations": {"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": "native"}, "payload": {
            "event": "input_state", "physical_input_state": {"keys": ["d"],
                "buttons": [], "wheel": 0}, "input_dispatch_monotonic_s": 2}},
        {"event_type": "action.execution", "correlations": {"script_execution_id": "inv",
            "script_step_index": 0, "execution_id": "native"}, "payload": {
            "script_id": "move", "state": "completed", "started_at_monotonic_s": 2,
            "terminated_at_monotonic_s": 2.1, "frame_duration_ms": 50,
            "held_keys": [], "held_buttons": [],
            "actions": [{"keys": ["d"], "duration_ms": 100}]}}]
    report = calculate_trace_metrics(events)
    step = report["script_execution"]["verified_steps"][0]
    assert step["status"] == "completed"
    assert step["script_execution_id"] == "inv"
    assert step["native_execution_ids"] == ["native"]


def test_visual_response_requires_grounded_timestamps_and_evidence_ids():
    evidence = {"duration_s": 10, "screenshots": [{"screenshot_id": "obs-1", "elapsed_s": 0}],
                "action_ids": ["exec-1"]}
    valid = {"execution_assessments": [], "state_assessments": [{"screenshot_id": "obs-1", "state": "start_screen",
        "visible_progress": False, "action_correlated_change": False,
        "summary": "Title screen"}],
        "problems": [{"category": "start_screen", "start_s": 0, "end_s": 5,
            "duration_s": 5, "description": "Start was never confirmed.",
            "screenshot_ids": ["obs-1"], "execution_ids": ["exec-1"],
            "confirmed_cause": None, "cause_confidence": "unknown"}],
        "overall_summary": "The episode remained on the title screen.",
        "strategic_memory_analysis": {"useful_discoveries": "None.",
            "redundant_or_stale_information": "None.", "incorrect_observations": "None.",
            "useful_knowledge_retained": "None.", "recommended_improvements": "None."}}

    result = analyze_visual_response(valid, evidence)

    assert result["problems"][0]["duration_s"] == 10
    assert result["state_durations_approx_s"]["start_screen"] == 10
    invalid = json.loads(json.dumps(valid))
    invalid["problems"][0]["screenshot_ids"] = ["invented"]
    rejected = analyze_visual_response(invalid, evidence)
    assert rejected["rejected_visual_problems"][0]["reason"] == "unknown screenshot invented cited"


def test_no_input_problem_is_retained_only_where_trace_gap_overlaps_active_gameplay():
    evidence = {"duration_s": 10, "screenshots": [
        {"screenshot_id": "obs-1", "elapsed_s": 0},
        {"screenshot_id": "obs-2", "elapsed_s": 10}], "action_ids": [],
        "action_events": [], "input_activity": {
            "no_input_intervals_requiring_visual_state_check": [
                {"start_s": 2, "end_s": 8, "duration_s": 6}],
            "repeated_action_candidates_requiring_visual_result_check": []}}
    response = {"execution_assessments": [], "state_assessments": [
        {"screenshot_id": "obs-1", "state": "active_gameplay",
         "visible_progress": False, "action_correlated_change": False,
         "summary": "Player is on the board."},
        {"screenshot_id": "obs-2", "state": "active_gameplay",
         "visible_progress": False, "action_correlated_change": False,
         "summary": "Player remains on the board."}],
        "problems": [{"category": "no_input_active_gameplay", "start_s": 0, "end_s": 10,
            "duration_s": 10, "description": "No input was observed.",
            "screenshot_ids": ["obs-1", "obs-2"], "execution_ids": [],
            "confirmed_cause": None, "cause_confidence": "unknown"}],
        "overall_summary": "The game remained active.",
        "strategic_memory_analysis": {"useful_discoveries": "None.",
            "redundant_or_stale_information": "None.", "incorrect_observations": "None.",
            "useful_knowledge_retained": "None.", "recommended_improvements": "None."}}

    report = analyze_visual_response(response, evidence)

    assert [(row["start_s"], row["end_s"], row["duration_s"])
            for row in report["problems"]] == [(2, 8, 6)]
    response["state_assessments"][0]["state"] = "start_screen"
    response["state_assessments"][1]["state"] = "start_screen"
    report = analyze_visual_response(response, evidence)
    assert all(row["category"] != "no_input_active_gameplay" for row in report["problems"])


def test_repeated_actions_are_not_reported_as_result_free_when_execution_was_effective():
    evidence = {"duration_s": 5, "screenshots": [
        {"screenshot_id": "obs-1", "elapsed_s": 0},
        {"screenshot_id": "obs-2", "elapsed_s": 5}],
        "action_ids": ["exec-1"], "action_events": [{"execution_id": "exec-1", "elapsed_s": 2}],
        "eligible_executions": [{"execution_id": "exec-1", "script_id": "move",
            "supporting_observation_ids": ["obs-1", "obs-2"]}],
        "score_progression": [{"elapsed_s": 1, "score": 0}, {"elapsed_s": 4, "score": 1}],
        "input_activity": {"no_input_intervals_requiring_visual_state_check": [],
            "repeated_action_candidates_requiring_visual_result_check": [
                {"start_s": 1, "end_s": 4, "execution_ids": ["exec-1"]}]}}
    response = {"execution_assessments": [{"execution_id": "exec-1", "script_id": "move",
        "outcome": "effective", "explanation": "The specific movement reached its target.",
        "supporting_observation_ids": ["obs-1", "obs-2"]}], "state_assessments": [
        {"screenshot_id": "obs-1", "state": "active_gameplay", "visible_progress": False,
         "action_correlated_change": False, "summary": "Playfield."},
        {"screenshot_id": "obs-2", "state": "active_gameplay", "visible_progress": True,
         "action_correlated_change": True, "summary": "Score increased."}],
        "problems": [{"category": "repeating_actions_no_visible_result", "start_s": 1,
            "end_s": 4, "duration_s": 3, "description": "Repeated inputs showed no result.",
            "screenshot_ids": ["obs-1", "obs-2"], "execution_ids": ["exec-1"],
            "confirmed_cause": None, "cause_confidence": "unknown"}],
        "overall_summary": "The score increased.",
        "strategic_memory_analysis": {"useful_discoveries": "None.",
            "redundant_or_stale_information": "None.", "incorrect_observations": "None.",
            "useful_knowledge_retained": "None.", "recommended_improvements": "None."}}

    report = analyze_visual_response(response, evidence)

    assert not any(row["category"] == "repeating_actions_no_visible_result"
                   for row in report["problems"])
    assert report["rejected_visual_problems"][0]["reason"].startswith(
        "every cited execution was assessed effective")


def test_unrelated_score_change_does_not_invalidate_ineffective_action_finding():
    evidence = {"duration_s": 5, "screenshots": [
        {"screenshot_id": "obs-1", "elapsed_s": 0},
        {"screenshot_id": "obs-2", "elapsed_s": 5}],
        "action_ids": ["exec-1"], "action_events": [{"execution_id": "exec-1", "elapsed_s": 2}],
        "score_progression": [{"elapsed_s": 1, "score": 0}, {"elapsed_s": 4, "score": 1}],
        "input_activity": {"no_input_intervals_requiring_visual_state_check": [],
            "repeated_action_candidates_requiring_visual_result_check": [
                {"start_s": 1, "end_s": 4, "execution_ids": ["exec-1"]}]}}
    response = {"execution_assessments": [{"execution_id": "exec-1",
        "script_id": "move", "outcome": "ineffective",
        "explanation": "The player remained blocked.",
        "supporting_observation_ids": ["obs-1", "obs-2"]}], "state_assessments": [
        {"screenshot_id": "obs-1", "state": "active_gameplay", "visible_progress": False,
         "action_correlated_change": False, "summary": "Player is still blocked."},
        {"screenshot_id": "obs-2", "state": "active_gameplay", "visible_progress": True,
         "action_correlated_change": True,
         "summary": "Score increased from passive resource accumulation; player remains blocked."}],
        "problems": [{"category": "repeating_actions_no_visible_result", "start_s": 1,
            "end_s": 4, "duration_s": 3, "description": "Repeated movement is blocked.",
            "screenshot_ids": ["obs-1", "obs-2"], "execution_ids": ["exec-1"],
            "confirmed_cause": "Movement is blocked at the target.",
            "cause_confidence": "likely"}],
        "overall_summary": "The score changed, but the movement remains blocked.",
        "strategic_memory_analysis": {"useful_discoveries": "None.",
            "redundant_or_stale_information": "None.", "incorrect_observations": "None.",
            "useful_knowledge_retained": "None.", "recommended_improvements": "None."}}

    report = analyze_visual_response(response, evidence)

    assert any(row["category"] == "repeating_actions_no_visible_result"
        for row in report["problems"])


def test_schema_and_render_include_all_requested_postmortem_categories():
    assert POSTMORTEM_SCHEMA["properties"]["problems"]["items"]["properties"]["category"]["enum"]
    markdown = render_postmortem({"episodes": [{"game_id": "game", "duration_s": 10,
        "run_id": "run", "visual_status": "complete",
        "trace_metrics": {"strategic_llm": {"request_count": 1, "response_count": 1,
            "failed_count": 0, "timeout_count": 0, "invalid_response_count": 0,
            "unanswered_count": 0, "findings_count": 1, "average_findings_words": 49.0,
            "latency_s": {"mean": 1, "p95": 2, "max": 3}},
            "script_execution": {"validation_failure_count": 0,
                "execution_failure_count": 0, "requested_executed_discrepancies": []},
            "input_activity": {"no_input_intervals_requiring_visual_state_check": [],
                "repeated_action_candidates_requiring_visual_result_check": []}},
        "visual_analysis": {"state_durations_approx_s": {}, "problems": [],
            "overall_summary": "No issues.", "strategic_memory_analysis": {
                "useful_discoveries": "Space starts gameplay (response r1).",
                "redundant_or_stale_information": "None.",
                "incorrect_observations": "None confirmed.",
                "useful_knowledge_retained": "The later response kept the start mechanic.",
                "recommended_improvements": "Keep the finding evidence grounded."}},
        "execution_assessment_sources": {"gpt": 4, "fallback": 1},
        "strategic_performance_metrics": {"measurements": {"P06": {
            "count": 1, "median": .2, "p95": .2, "maximum": .2, "samples": [.2]}},
            "delayed_request_count": 0, "delayed_requests": []}}]})
    for category in ("start screen", "death or restart", "menus",
                     "repeating actions", "without input", "Strategic LLM Memory",
                     "49.0 words", "Useful discoveries", "response r1",
                     "GPT / eligible",
                     "Strategic and debug performance", "Gameplay callback duration (P06)"):
        assert category.casefold() in markdown.casefold()
    for log_heading in ("Trace metrics are deterministic", "### Trace metrics",
                        "### LLM-generated scripts",
                        "### Requested versus executed inputs",
                        "Scripts/actions: validation failures="):
        assert log_heading not in markdown


def test_strategic_memory_evidence_pairs_findings_prompts_and_confirmed_execution(tmp_path):
    debug = tmp_path / "gcastarter_debug" / "episode-1"
    debug.mkdir(parents=True)
    (debug / "events.jsonl").write_text("\n".join(json.dumps(row) for row in [
        {"event_type": "vlm.request", "episode_id": "episode-1", "request_id": "req-1",
         "payload": {"prompt_ref": "prompt_1.json"}},
        {"event_type": "vlm.response", "episode_id": "episode-1", "request_id": "req-1",
         "payload": {"response_ref": "answer_1.json"}},
        {"event_type": "vlm.request", "episode_id": "episode-1", "request_id": "req-2",
         "payload": {"prompt_ref": "prompt_2.json"}},
        {"event_type": "vlm.response", "episode_id": "episode-1", "request_id": "req-2",
         "payload": {"response_ref": "answer_2.json"}},
    ]), encoding="utf-8")
    (debug / "prompt_1.json").write_text(json.dumps({"prompt":
        "Previous findings (max 50 words):\nSpace starts gameplay.\n\n"
        "Update the previous findings with current evidence.\n\n"
        "Execution history (consecutive runs grouped; pixel_change is not score):\n"
        "0.5s: cpu-start ×1 confirmed\n\nCompatible script catalogue: start-space",
        "images": [{"observation_id": "obs-1"}]}), encoding="utf-8")
    (debug / "answer_1.json").write_text(json.dumps({"parsed": {
        "findings": "Space starts gameplay and the title screen disappeared.",
        "recommended_existing_scripts": ["start-space"], "new_scripts": []}}), encoding="utf-8")
    (debug / "prompt_2.json").write_text(json.dumps({"prompt": "Previous findings:\nSpace starts gameplay."}), encoding="utf-8")
    (debug / "answer_2.json").write_text(json.dumps({"parsed": {
        "findings": "Space still starts gameplay.", "recommended_existing_scripts": [],
        "new_scripts": []}}), encoding="utf-8")
    events = [
        {"event_type": "model.request.created", "elapsed_gameplay_s": 1,
         "episode_id": "episode-1", "correlations": {"request_id": "req-1"},
         "payload": {"request_type": "strategic_scripts", "source_observation_id": "obs-1",
             "screenshot_observation_ids": ["obs-1"],
             "execution_history_available": True,
             "execution_history_submitted": [{"script_id": "cpu-start", "t": 0.5,
                 "physical_execution_status": "completed"}]}},
        {"event_type": "model.response", "elapsed_gameplay_s": 2,
         "episode_id": "episode-1", "correlations": {"request_id": "req-1"},
         "payload": {"request_type": "strategic_scripts", "status": "valid",
             "findings": "Space starts gameplay and the title screen disappeared."}},
        {"event_type": "model.request.created", "elapsed_gameplay_s": 4,
         "episode_id": "episode-1", "correlations": {"request_id": "req-2"},
         "payload": {"request_type": "strategic_scripts", "source_observation_id": "obs-4",
             "execution_history_available": True, "execution_history_submitted": []}},
        {"event_type": "model.response", "elapsed_gameplay_s": 4.5,
         "episode_id": "episode-1", "correlations": {"request_id": "req-2"},
         "payload": {"request_type": "strategic_scripts", "status": "valid",
             "findings": "Space still starts gameplay."}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 3,
         "payload": {"selected_source": "gcastarter_strategic_script", "script_id": "start-space",
             "request_id": "req-1", "script_execution_id": "script-run-1",
             "observation_id": "obs-2"}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 5,
         "payload": {"selected_source": "gcastarter_lifecycle_script", "script_id": "late-script",
             "request_id": "req-1", "observation_id": "obs-5"}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 3.2,
         "payload": {"pre_action_observation_id": "obs-2", "state": "completed", "actual_input": True}},
    ]

    evidence = collect_strategic_memory_evidence(events, tmp_path, episode_id="episode-1")

    assert len(evidence) == 2
    assert evidence[0]["response_id"] == "req-1"
    assert evidence[0]["previous_findings"] == "Space starts gameplay."
    assert evidence[0]["execution_history_available"] is True
    assert evidence[0]["execution_history_submitted"] == [{
        "script_id": "cpu-start", "t": 0.5, "physical_execution_status": "completed"}]
    assert evidence[0]["request_screenshot_ids"] == ["obs-1"]
    assert evidence[0]["current_findings"].startswith("Space starts gameplay")
    assert [item["script_id"] for item in evidence[0]["strategic_scripts_executed"]] == [
        "start-space", "late-script"]
    assert evidence[0]["strategic_scripts_executed"][1]["request_id"] == "req-1"
    assert evidence[1]["strategic_scripts_executed"] == []
    assert evidence[1]["execution_history_available"] is True
    assert evidence[1]["execution_history_submitted"] == []


def test_strategic_execution_history_distinguishes_unavailable_from_empty(tmp_path):
    events = [
        {"event_type": "model.request.created", "elapsed_gameplay_s": 1,
         "episode_id": "episode-1", "correlations": {"request_id": "empty"},
         "payload": {"request_type": "strategic_scripts", "execution_history_available": True,
             "execution_history_submitted": []}},
        {"event_type": "model.response", "elapsed_gameplay_s": 2,
         "episode_id": "episode-1", "correlations": {"request_id": "empty"},
         "payload": {"request_type": "strategic_scripts", "findings": "Updated."}},
        {"event_type": "model.request.created", "elapsed_gameplay_s": 3,
         "episode_id": "episode-1", "correlations": {"request_id": "missing"},
         "payload": {"request_type": "strategic_scripts"}},
        {"event_type": "model.response", "elapsed_gameplay_s": 4,
         "episode_id": "episode-1", "correlations": {"request_id": "missing"},
         "payload": {"request_type": "strategic_scripts", "findings": "Still updated."}},
    ]
    result = collect_strategic_memory_evidence(events, tmp_path, episode_id="episode-1")
    assert result[0]["execution_history_available"] is True
    assert result[0]["execution_history_submitted"] == []
    assert result[1]["execution_history_available"] is False
    assert result[1]["execution_history_submitted"] is None


def test_failure_metrics_keep_ocr_messages_separate_from_strategic_classification():
    from tools.gga_postmortem import (calculate_gameplay_failure_metrics,
        calculate_postmortem_failure_metrics)

    events = [{"event_type": "gcastarter.gameplay_text_observation",
        "payload": {"source_observation_id": "obs-76", "source_timestamp_s": 3.8,
            "regions": [{"text": "Error: can't dig here", "confidence": .94},
                {"text": "Unreachable block", "confidence": .98}]}}]
    metrics = calculate_gameplay_failure_metrics(events)
    assert metrics["ocr_recognized_message_count"] == 2
    assert metrics["strategically_classified_message_count"] == 0
    assert metrics["awaiting_strategic_assessment_count"] == 2
    assert {row["text"] for row in metrics["awaiting_strategic_assessment_messages"]} == {
        "Error: can't dig here", "Unreachable block"}

    postmortem = calculate_postmortem_failure_metrics([
        {"source_observation_id": "obs-1", "source_timestamp_s": 1,
         "regions": [{"text": "Mission failed"}]},
        {"source_observation_id": "obs-2", "source_timestamp_s": 2,
         "regions": [{"text": "Mission failed"}]},
        {"source_observation_id": "obs-3", "source_timestamp_s": 3,
         "regions": [{"text": "Continue"}]},
    ], [], [])
    assert postmortem["ocr_recognized_message_count"] == 3
    assert len(postmortem["persistent_ocr_messages"]) == 1
    assert postmortem["persistent_ocr_messages"][0]["region_id"]
    assert postmortem["persistent_ocr_messages"][0] == {
        "text": "Mission failed",
        "region_id": postmortem["persistent_ocr_messages"][0]["region_id"],
        "observation_ids": ["obs-1", "obs-2"],
        "timestamps_s": [1, 2], "persistent_observation_count": 2}


def test_measurement_coverage_deduplicates_eligible_invocations_and_never_exceeds_100():
    from tools.gga_postmortem import calculate_postmortem_measurement_coverage

    rows = [
        {"execution_id": "e1", "physical_execution_confirmed": True,
         "score_change": 0, "visual_pixel_change": 0.0,
         "indicator_changes": [{"indicator_kind": "score", "indicator_name": "score"}]},
        {"execution_id": "e1", "physical_execution_confirmed": True},
        {"execution_id": "e2", "physical_execution_confirmed": False},
    ]
    coverage = calculate_postmortem_measurement_coverage(rows)
    assert coverage["eligible_execution_count"] == 2
    assert coverage["physical_execution"] == {"count": 1, "percentage": 50.0}
    assert coverage["score_change"] == {"count": 1, "percentage": 50.0}
    assert coverage["resource_change"] == {"count": 0, "percentage": 0.0}
    assert all(value["percentage"] <= 100 for key, value in coverage.items()
        if key != "eligible_execution_count" and isinstance(value, dict))


def test_ocr_evidence_is_canonical_counted_and_consolidated_by_region():
    from tools.gga_postmortem import (calculate_gameplay_failure_metrics,
        consolidate_ocr_evidence)

    events = [
        {"event_type": "gcastarter.gameplay_text_observation", "payload": {
            "source_observation_id": "o1", "source_timestamp_s": 1,
            "regions": [{"text": "PRESS R TO RESTART", "bbox": [10, 10, 90, 30]},
                {"text": "Created by studio", "bbox": [10, 80, 90, 100]}]}},
        {"event_type": "gcastarter.ppocrv5", "payload": {
            "source_observation_id": "o2", "source_timestamp_s": 2,
            "regions": [{"text": "Press R to restart!", "bbox": [11, 11, 91, 31]}]}},
    ]
    metrics = calculate_gameplay_failure_metrics(events)
    assert metrics["ocr_text_region_count"] == 3
    assert metrics["ocr_recognized_message_count"] == 3
    consolidated = consolidate_ocr_evidence([
        {"source_observation_id": "o1", "source_timestamp_s": 1,
         "regions": events[0]["payload"]["regions"]},
        {"source_observation_id": "o2", "source_timestamp_s": 2,
         "regions": events[1]["payload"]["regions"]}])
    restart = next(row for row in consolidated if row["kind"] == "gameplay_instruction")
    assert restart["occurrence_count"] == 2
    assert restart["first_observation_id"] == "o1"
    assert restart["last_observation_id"] == "o2"
    assert next(row for row in consolidated if row["message"] == "Created by studio")["kind"] == "credits"


def test_postmortem_request_size_counts_images_schema_and_prompt(tmp_path):
    from tools.gga_postmortem import _SYSTEM_PROMPT, serialized_request_characters

    image = tmp_path / "screen.bin"
    image.write_bytes(b"x" * 300)
    size = serialized_request_characters("prompt", [image], {"type": "object"})
    assert size >= 400 + len("prompt") + len(_SYSTEM_PROMPT) + len('{"type":"object"}')


def test_checked_postmortem_request_rejects_oversize_before_app_server_call(tmp_path):
    import pytest
    from tools.gga_postmortem import (POSTMORTEM_MAX_SERIALIZED_CHARS,
        _run_checked_structured)

    image = tmp_path / "oversize.bin"
    image.write_bytes(b"x" * POSTMORTEM_MAX_SERIALIZED_CHARS)

    class Client:
        called = False

        def run_structured(self, **_kwargs):
            self.called = True

    client = Client()
    with pytest.raises(ValueError, match="input_too_large"):
        _run_checked_structured(client, prompt="request", image_paths=[str(image)],
            schema={"type": "object"})
    assert not client.called


def test_analyze_visual_response_keeps_execution_assessment_when_visual_set_is_empty():
    from tools.gga_postmortem import analyze_visual_response

    value = {"state_assessments": [], "execution_assessments": [{
        "execution_id": "e1", "script_id": "move", "outcome": "uncertain",
        "explanation": "No visual evidence is available.",
        "supporting_observation_ids": [], "assessment_source": "gpt"}],
        "failure_assessments": [], "strategic_assessments": [], "problems": [],
        "overall_summary": "Visual review was unavailable.",
        "strategic_memory_analysis": {field: "" for field in (
            "useful_discoveries", "redundant_or_stale_information",
            "incorrect_observations", "useful_knowledge_retained",
            "recommended_improvements")}}
    evidence = {"screenshots": [], "review_screenshots": [], "action_ids": [],
        "eligible_executions": [{"execution_id": "e1", "script_id": "move",
            "supporting_observation_ids": [], "physical_execution_status": "completed"}],
        "duration_s": 1.0, "input_activity": {}, "score_progression": [],
        "recognized_gameplay_text": []}
    result = analyze_visual_response(value, evidence)
    assert result["gameplay_outcome_metrics"]["assessed_execution_count"] == 1


def test_oversized_execution_batch_is_split_using_actual_batch_length():
    from tools.gga_postmortem import _assess_execution_batches

    class Client:
        calls = 0

        def run_structured(self, *, prompt, image_paths, schema):
            self.calls += 1
            if self.calls == 1:
                raise RuntimeError("input_too_large")
            marker = "Execution evidence batch:\n"
            batch = json.loads(prompt.split(marker, 1)[1].split(
                "\nScreenshots", 1)[0])
            return {"parsed": {"execution_assessments": [{
                "execution_id": row["execution_id"], "script_id": row["script_id"],
                "outcome": "uncertain", "explanation": "Evidence is insufficient.",
                "supporting_observation_ids": []} for row in batch]}}, 0.1

    evidence = {"game_id": "sample", "eligible_executions": [
        {"execution_id": "e1", "script_id": "s1", "supporting_observation_ids": []},
        {"execution_id": "e2", "script_id": "s2", "supporting_observation_ids": []}]}
    client = Client()
    rows, errors, _latency = _assess_execution_batches(client, evidence)
    assert client.calls == 3
    assert {row["execution_id"] for row in rows} == {"e1", "e2"}
    assert all(row["assessment_source"] == "gpt" for row in rows)
    assert errors == []


def test_execution_batches_downsize_oversized_singleton_screenshots(tmp_path, monkeypatch):
    from PIL import Image
    import tools.gga_postmortem as postmortem

    image = tmp_path / "large.jpg"
    Image.new("RGB", (1600, 1200), (70, 80, 90)).save(image, quality=98)
    monkeypatch.setattr(postmortem, "POSTMORTEM_MAX_SERIALIZED_CHARS", 70_000)
    calls = []

    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            calls.append((prompt, list(image_paths)))
            return {"parsed": {"execution_assessments": [{
                "execution_id": "e1", "script_id": "move", "outcome": "uncertain",
                "explanation": "Insufficient evidence.",
                "supporting_observation_ids": ["obs"]}]}}, 0.1

    rows, errors, _ = postmortem._assess_execution_batches(Client(), {
        "game_id": "sample", "eligible_executions": [{"execution_id": "e1",
            "script_id": "move", "supporting_observation_ids": ["obs"]}],
        "review_screenshots": [{"screenshot_id": "obs", "image_path": str(image)}]})

    assert len(rows) == 1 and not errors
    assert len(calls) == 1
    assert postmortem.serialized_request_characters(calls[0][0], calls[0][1],
        postmortem.EXECUTION_ASSESSMENT_SCHEMA) <= postmortem.POSTMORTEM_MAX_SERIALIZED_CHARS
    assert Path(calls[0][1][0]).stat().st_size < image.stat().st_size


def test_ocr_assessment_retries_missing_records_and_marks_persistent_omission():
    from tools.gga_postmortem import _assess_ocr_messages

    class Client:
        calls = 0
        def run_structured(self, *, prompt, image_paths, schema):
            self.calls += 1
            records = json.loads(prompt.split("Evidence: ", 1)[1])
            row = next((item for item in records if item["message"] == "Ready"),
                {"observation_id": "obs-1", "message": "Ready"})
            return {"parsed": {"failure_assessments": [{
                "observation_id": row["observation_id"], "message": row["message"],
                "region_id": row["region_id"],
                "classification": "not_failure", "message_kind": "other",
                "relevant_execution_ids": [], "explanation": "No failure."}]}}, 0.1

    client = Client()
    results, errors, _ = _assess_ocr_messages(client, {"recognized_gameplay_text": [
        {"source_observation_id": "obs-1", "source_timestamp_s": 1,
            "regions": [{"text": "Ready"}, {"text": "Press space"}]},
    ]}, image_cache=Path("/tmp/gca-ocr-test"))

    assert client.calls == 2
    assert len(results) == 2
    assert sum(row.get("assessment_source") == "gpt" for row in results) == 1
    fallback = next(row for row in results if row.get("assessment_source") == "fallback")
    assert fallback["classification"] == "uncertain"
    assert fallback["assessment_failure_reason"]
    assert errors


def test_ocr_assessment_supplies_and_retries_temporally_invalid_execution_links(tmp_path):
    from tools.gga_postmortem import _assess_ocr_messages

    calls = []
    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            records = json.loads(prompt.split("Evidence: ", 1)[1])
            calls.append((records, prompt))
            row = records[0]
            refs = ["e2"] if len(calls) == 1 else ["e1"]
            return {"parsed": {"failure_assessments": [{
                "observation_id": row["observation_id"], "region_id": row["region_id"],
                "message": row["message"], "classification": "explicit_failure",
                "message_kind": "gameplay_failure", "relevant_execution_ids": refs,
                "explanation": "The message explicitly reports a failed action."}]}}, .1

    screenshots = [{"screenshot_id": name, "elapsed_s": timestamp,
        "image_path": str(tmp_path / f"{name}.jpg")} for name, timestamp in (
            ("before", 1), ("failure", 3), ("later", 5))]
    evidence = {"recognized_gameplay_text": [{"source_observation_id": "failure",
        "source_timestamp_s": 3, "regions": [{"text": "Cannot reach target",
            "bbox": [10, 10, 90, 30]}]}], "review_screenshots": screenshots,
        "eligible_executions": [
            {"execution_id": "e1", "script_id": "move", "start_s": 1.5,
                "completion_s": 2.0, "requested_inputs": {"keys": ["d"]}},
            {"execution_id": "e2", "script_id": "jump", "start_s": 4,
                "completion_s": 4.5, "requested_inputs": {"keys": ["w"]}}]}
    rows, errors, _ = _assess_ocr_messages(Client(), evidence, image_cache=tmp_path / "cache")

    assert len(calls) == 2
    supplied = calls[0][0][0]["relevant_execution_evidence"]
    assert [row["execution_id"] for row in supplied] == ["e1"]
    assert supplied[0]["requested_inputs"] == {"keys": ["d"]}
    assert calls[0][0] == calls[1][0]
    assert rows[0]["classification"] == "explicit_failure"
    assert rows[0]["relevant_execution_ids"] == ["e1"]
    assert rows[0]["association_status"] == "verified"
    assert not errors


def test_strategic_assessments_are_correlated_by_full_identity_and_fallback_missing():
    from tools.gga_postmortem import _assess_strategic_batches

    records = [
        {"request_id": "r1", "script_id": "move", "execution_id": "e1"},
        {"request_id": "r2", "script_id": "fire", "execution_id": "e2"},
    ]

    class Client:
        calls = 0
        def run_structured(self, *, prompt, image_paths, schema):
            self.calls += 1
            rows = json.loads(prompt.split("Records: ", 1)[1])
            if self.calls == 1:
                source = rows[0]
                return {"parsed": {"strategic_assessments": [{
                    "request_id": source["request_id"], "script_id": source["script_id"],
                    "execution_id": source["execution_id"],
                    "spatial_applicability": "uncertain", "explanation": "Insufficient evidence.",
                    "supporting_observation_ids": []}, {"request_id": "wrong",
                    "script_id": "fire", "execution_id": "e2",
                    "spatial_applicability": "stale", "explanation": "Unknown.",
                    "supporting_observation_ids": []}]}}, 0.1
            return {"parsed": {"strategic_assessments": []}}, 0.1

    client = Client()
    output, errors, _ = _assess_strategic_batches(client, {
        "strategic_request_evidence": records}, image_cache=Path("/tmp/gca-strategic-test"))

    assert client.calls == 2
    assert output[0]["request_id"] == "r1"
    fallback = next(row for row in output if row.get("assessment_source") == "fallback")
    assert fallback["request_id"] == "r2"
    assert fallback["spatial_applicability"] == "uncertain"
    assert fallback["assessment_failure_reason"]
    assert errors


def test_visual_validation_keeps_valid_nonvisual_assessments_and_fills_unknown_states():
    from tools.gga_postmortem import analyze_visual_response

    evidence = {"screenshots": [{"screenshot_id": "obs1", "elapsed_s": 1},
            {"screenshot_id": "obs2", "elapsed_s": 2}],
        "review_screenshots": [{"screenshot_id": "obs1"}, {"screenshot_id": "obs2"}],
        "action_ids": ["e1"], "eligible_executions": [{"execution_id": "e1",
            "script_id": "move", "supporting_observation_ids": ["obs1"]}],
        "duration_s": 3, "input_activity": {}, "score_progression": [],
        "recognized_gameplay_text": []}
    value = {"state_assessments": [
            {"screenshot_id": "obs1", "state": "active_gameplay", "visible_progress": False,
                "action_correlated_change": False, "summary": "Active."},
            {"screenshot_id": "obs1", "state": "menu", "visible_progress": False,
                "action_correlated_change": False, "summary": "Duplicate."},
            {"screenshot_id": "unknown", "state": "menu", "visible_progress": False,
                "action_correlated_change": False, "summary": "Bad ref."}],
        "execution_assessments": [{"execution_id": "e1", "script_id": "move",
            "outcome": "uncertain", "explanation": "No outcome evidence.",
            "supporting_observation_ids": []}],
        "failure_assessments": [], "strategic_assessments": [], "problems": [],
        "overall_summary": "One screenshot was reviewed.",
        "strategic_memory_analysis": {field: "" for field in (
            "useful_discoveries", "redundant_or_stale_information",
            "incorrect_observations", "useful_knowledge_retained",
            "recommended_improvements")}}

    result = analyze_visual_response(value, evidence)

    assert [(row["screenshot_id"], row["state"]) for row in result["state_assessments"]] == [
        ("obs1", "active_gameplay"), ("obs2", "unknown")]
    assert result["gameplay_outcome_metrics"]["assessed_execution_count"] == 1


def test_ocr_consolidation_keeps_full_observation_history_but_classifies_with_endpoints(tmp_path):
    from PIL import Image
    from tools.gga_postmortem import _assess_ocr_messages, consolidate_ocr_evidence

    paths = {}
    for name in ("first", "middle", "last"):
        path = tmp_path / f"{name}.jpg"
        Image.new("RGB", (16, 16), "white").save(path)
        paths[name] = path
    captured = []

    class Client:
        def run_structured(self, *, prompt, image_paths, schema):
            captured.append((prompt, list(image_paths)))
            record = json.loads(prompt.split("Evidence: ", 1)[1])[0]
            return {"parsed": {"failure_assessments": [{
                "observation_id": record["observation_id"], "message": record["message"],
                "region_id": record["region_id"],
                "classification": "explicit_failure", "message_kind": "gameplay_failure",
                "relevant_execution_ids": [], "explanation": "Failure text."}]}}, .1

    evidence = {"recognized_gameplay_text": [{"source_observation_id": observation_id,
        "source_timestamp_s": index, "regions": [{"text": "You are blocked",
            "bbox": [10, 20, 30, 40]}]} for index, observation_id in enumerate(
                ("first", "middle", "last"), 1)],
        "review_screenshots": [{"screenshot_id": key, "image_path": str(path)}
            for key, path in paths.items()]}
    rows, errors, _ = _assess_ocr_messages(Client(), evidence, image_cache=tmp_path / "cache")

    assert not errors and len(rows) == 1
    underlying = consolidate_ocr_evidence(evidence["recognized_gameplay_text"])[0]
    assert underlying["observation_ids"] == ["first", "middle", "last"]
    prompt, image_paths = captured[0]
    record = json.loads(prompt.split("Evidence: ", 1)[1])[0]
    assert record["representative_observation_ids"] == ["first", "last"]
    assert record["occurrence_count"] == 3
    assert {Path(path).stem for path in image_paths} == {"first", "last"}


def test_ocr_identity_keeps_same_text_in_distinct_regions_separate():
    from tools.gga_postmortem import consolidate_ocr_evidence, _ocr_assessment_identity

    records = consolidate_ocr_evidence([{"source_observation_id": "obs",
        "source_timestamp_s": 1, "regions": [
            {"text": "Level 4", "bbox": [10, 10, 50, 30]},
            {"text": "Level 4", "bbox": [500, 10, 540, 30]}]}])
    prompt_records = [{"observation_id": row["first_observation_id"],
        "message": row["message"], "region_id": row.get("region_id")}
        for row in records]

    assert len(records) == 2
    assert records[0]["region_id"] != records[1]["region_id"]
    assert _ocr_assessment_identity(prompt_records[0]) != _ocr_assessment_identity(prompt_records[1])


def test_ocr_regions_without_geometry_do_not_merge_with_located_region():
    from tools.gga_postmortem import consolidate_ocr_evidence

    records = consolidate_ocr_evidence([
        {"source_observation_id": "o1", "source_timestamp_s": 1,
            "regions": [{"text": "Continue", "bbox": [10, 10, 50, 30]}]},
        {"source_observation_id": "o2", "source_timestamp_s": 2,
            "regions": [{"text": "Continue"}]},
    ])
    assert len(records) == 2
    assert records[0]["region_id"] != records[1]["region_id"]


def test_ocr_consolidation_closes_disappeared_messages_and_starts_new_occurrence():
    from tools.gga_postmortem import consolidate_ocr_evidence

    observations = [
        {"source_observation_id": "o1", "source_timestamp_s": 1,
            "regions": [{"text": "Target blocked", "bbox": [10, 10, 80, 30]}]},
        {"source_observation_id": "o2", "source_timestamp_s": 2,
            "regions": [{"text": "Target blocked", "bbox": [11, 10, 81, 30]}]},
        {"source_observation_id": "o3", "source_timestamp_s": 3, "regions": []},
        {"source_observation_id": "o4", "source_timestamp_s": 4,
            "regions": [{"text": "Target blocked", "bbox": [11, 10, 81, 30]}]},
    ]
    rows = consolidate_ocr_evidence(observations)
    assert len(rows) == 2
    assert rows[0]["observation_ids"] == ["o1", "o2"]
    assert rows[0]["occurrence_count"] == 2
    assert rows[0]["first_timestamp_s"] == 1 and rows[0]["last_timestamp_s"] == 2
    assert rows[1]["observation_ids"] == ["o4"]
    assert rows[1]["occurrence_count"] == 1


def test_postmortem_codex_stages_use_independent_concurrent_sessions(monkeypatch):
    import threading
    import time
    from concurrent.futures import ThreadPoolExecutor
    import agents.codex_app_server as app_server
    from tools.gga_postmortem import _run_isolated_codex_stage

    gate = threading.Barrier(2)
    active = 0
    maximum = 0
    lock = threading.Lock()
    clients = []

    class Backend:
        def __init__(self, **_kwargs):
            clients.append(self)
        def start_episode(self, *, system_prompt):
            self.prompt = system_prompt
        def close(self):
            pass

    monkeypatch.setattr(app_server, "CodexAppServerBackend", Backend)
    def stage(_client):
        nonlocal active, maximum
        with lock:
            active += 1
            maximum = max(maximum, active)
        gate.wait(timeout=1)
        with lock:
            active -= 1
        return "ok"

    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(_run_isolated_codex_stage, stage, model="gpt-6-luna",
            effort="medium", timeout_s=10) for _ in range(2)]
        assert [future.result(timeout=2) for future in futures] == ["ok", "ok"]

    assert maximum == 2
    assert len(clients) == 2 and clients[0] is not clients[1]


def test_codex_app_server_advertises_and_owns_parallel_session_isolation():
    from agents.codex_app_server import CodexAppServerBackend

    assert CodexAppServerBackend.supports_parallel_sessions is True
    first, second = CodexAppServerBackend(), CodexAppServerBackend()
    try:
        assert first._proc is None and second._proc is None
        assert first._cwd != second._cwd
        assert first._rpc_lock is not second._rpc_lock
        assert first._lines is not second._lines
    finally:
        first.close()
        second.close()



def test_outcome_reference_status_counts_reconcile_with_eligible_population():
    from tools.gga_postmortem import _postmortem_outcome_metrics

    eligible = [{"execution_id": f"e{i}", "script_id": "s",
        "physical_execution_status": "completed"} for i in range(4)]
    assessments = [
        {"execution_id": "e0", "script_id": "s", "outcome": "effective",
         "assessment_source": "gpt", "supporting_observation_ids": ["o1"]},
        {"execution_id": "e1", "script_id": "s", "outcome": "uncertain",
         "assessment_source": "gpt", "supporting_observation_ids": []},
        {"execution_id": "e2", "script_id": "s", "outcome": "uncertain",
         "assessment_source": "fallback", "supporting_observation_ids": []},
    ]
    metrics = _postmortem_outcome_metrics(eligible, assessments,
        rejected_assessments=[{"execution_id": "e3", "reason": "unknown observation"}])
    assert metrics["assessment_status_counts"] == {
        "directly_reviewed": 1, "inferred": 1, "unreviewed": 0,
        "unavailable": 1, "invalid_reference": 1}
    assert metrics["assessment_status_total"] == metrics["eligible_execution_count"] == 4


def test_postmortem_coverage_separates_gpt_fallback_and_unassessed_outcomes():
    from tools.gga_postmortem import _postmortem_outcome_metrics

    eligible = [{"execution_id": f"e{i}", "script_id": "s",
        "physical_execution_status": "completed"} for i in range(4)]
    assessments = [
        {"execution_id": "e0", "script_id": "s", "outcome": "effective",
            "assessment_source": "gpt", "supporting_observation_ids": ["o0"]},
        {"execution_id": "e1", "script_id": "s", "outcome": "uncertain",
            "assessment_source": "gpt", "supporting_observation_ids": []},
        {"execution_id": "e2", "script_id": "s", "outcome": "uncertain",
            "assessment_source": "fallback", "assessment_failure_reason": "request failed",
            "supporting_observation_ids": []},
    ]

    metrics = _postmortem_outcome_metrics(eligible, assessments)

    assert metrics["eligible_execution_count"] == 4
    assert metrics["gpt_assessed_execution_count"] == 2
    assert metrics["gpt_assessment_percentage"] == 50.0
    assert metrics["fallback_assessment_count"] == 1
    assert metrics["unassessed_execution_count"] == 1
    assert metrics["gpt_outcome_counts"]["uncertain"] == 1
    assert metrics["fallback_outcome_counts"]["uncertain"] == 1
    assert metrics["assessment_status_total"] == 4


def test_valid_assessment_wins_over_duplicate_invalid_reference_for_status():
    from tools.gga_postmortem import _postmortem_outcome_metrics

    metrics = _postmortem_outcome_metrics([
        {"execution_id": "e1", "script_id": "move"}], [{
            "execution_id": "e1", "script_id": "move", "outcome": "uncertain",
            "assessment_source": "gpt", "supporting_observation_ids": []}],
        rejected_assessments=[{"execution_id": "e1", "reason": "duplicate bad reference"}])
    assert metrics["assessment_status_by_execution"] == {"e1": "inferred"}
    assert metrics["assessment_status_total"] == 1


def test_failure_message_association_requires_preceding_execution_timestamps():
    from tools.gga_postmortem import validate_failure_assessments

    evidence = {"recognized_gameplay_text": [{"source_observation_id": "obs",
        "source_timestamp_s": 2.0, "regions": [{"text": "Blocked"}]}],
        "eligible_executions": [
            {"execution_id": "before", "script_id": "move", "start_s": 1.0},
            {"execution_id": "after", "script_id": "move", "start_s": 3.0},
            {"execution_id": "unknown-time", "script_id": "move", "start_s": None}]}
    result = validate_failure_assessments([{"observation_id": "obs", "message": "Blocked",
        "classification": "explicit_failure", "relevant_execution_ids": [
            "before", "after", "unknown-time"], "explanation": "The message is visible."}], evidence)

    assert result[0]["relevant_execution_ids"] == ["before"]


def test_postmortem_counts_and_describes_registered_llm_scripts_and_execution(tmp_path):
    answer = tmp_path / "gcastarter_debug" / "episode" / "answer_000001.json"
    answer.parent.mkdir(parents=True)
    answer.write_text(json.dumps({
        "parsed": {"new_scripts": [{"script_id": "exp-dodge-fire", "steps": [{
            "keys": ["ArrowLeft"], "mouse_buttons": ["left"],
            "mouse_position": [0.4, 0.7], "wheel": 0, "duration_ms": 500}]}]},
        "validation": {"request_id": "request-1"}}))
    events = [
        {"event_type": "gcastarter.strategic_scripts", "elapsed_gameplay_s": 4,
         "payload": {"request_id": "request-1", "status": "valid",
             "proposed_script_count": 2, "registered_script_ids": ["exp-dodge-fire"],
             "rejected_scripts": {"exp-unsupported": "unsupported key"}}},
        {"event_type": "gcastarter.script_arbitration", "elapsed_gameplay_s": 5,
         "payload": {"selected_source": "gcastarter_strategic_script",
             "script_id": "exp-dodge-fire", "observation_id": "obs-5"}},
    ]

    summary = summarize_llm_scripts(events, tmp_path)

    assert summary["proposed_count"] == 2
    assert summary["registered_count"] == 1
    assert summary["rejected_count"] == 1
    assert summary["scripts"][0]["script_id"] == "exp-dodge-fire"
    assert summary["scripts"][0]["selected_count"] == 1
    assert summary["scripts"][0]["steps"] == [{
        "keys": ["ArrowLeft"], "mouse_buttons": ["left"],
        "mouse_position": [0.4, 0.7], "wheel": 0, "duration_ms": 500}]


def test_markdown_uses_compact_screenshot_and_action_evidence_not_trace_ids():
    long_execution_id = "execution-1234567890abcdef1234567890abcdef"
    episode = {
        "game_id": "sample", "duration_s": 10, "run_id": "run",
        "visual_status": "complete",
        "trace_metrics": {"strategic_llm": {"request_count": 0, "response_count": 0,
            "failed_count": 0, "timeout_count": 0, "invalid_response_count": 0,
            "unanswered_count": 0, "latency_s": {"mean": None, "p95": None, "max": None}},
            "script_execution": {"validation_failure_count": 0,
                "execution_failure_count": 0, "requested_executed_discrepancies": []},
            "input_activity": {"no_input_intervals_requiring_visual_state_check": [],
                "repeated_action_candidates_requiring_visual_result_check": []}},
        "visual_analysis": {"state_durations_approx_s": {},
            "problems": [{"category": "menus", "start_s": 1, "end_s": 3,
                "duration_s": 2, "description": "Menu remained visible.",
                "screenshot_ids": ["obs-1"], "execution_ids": [long_execution_id],
                "confirmed_cause": None, "cause_confidence": "unknown"}],
            "report_evidence": {"screenshots": {"obs-1": {
                "elapsed_s": 1.2, "path": "../episodes/e1/frame.jpg"}},
                "actions": {long_execution_id: {"elapsed_s": 1.4,
                    "label": "ArrowLeft + left mouse"}}},
            "overall_summary": "Menu state."},
        "llm_scripts": {"proposed_count": 1, "registered_count": 1,
            "rejected_count": 0, "scripts": [{"script_id": "exp-dodge-fire",
                "steps": [{"keys": ["ArrowLeft"], "mouse_buttons": ["left"],
                    "mouse_position": [0.4, 0.7], "wheel": 0, "duration_ms": 500}],
                "selected_count": 1}]}}
    markdown = render_postmortem({"episodes": [episode]})

    assert long_execution_id not in markdown
    assert "[1.2s](../episodes/e1/frame.jpg)" in markdown
    assert "ArrowLeft + left mouse" in markdown
    assert "exp-dodge-fire" not in markdown
    assert "### LLM-generated scripts" not in markdown
    assert "### Requested versus executed inputs" not in markdown


def test_run_postmortem_writes_per_evaluation_report_with_codex_visual_review(tmp_path):
    from PIL import Image
    from tools.gga_postmortem import run_postmortem

    episode = tmp_path / "episodes" / "episode-1"
    screenshot = episode / "screenshots" / "one.jpg"
    screenshot.parent.mkdir(parents=True)
    Image.new("RGB", (8, 8), "white").save(screenshot)
    events = [
        {"event_type": "evidence.screenshot_retained", "game_id": "sample-game",
         "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": 0,
         "correlations": {"observation_id": "obs-1"},
         "payload": {"observation_id": "obs-1", "path": "episodes/episode-1/screenshots/one.jpg"}},
        {"event_type": "evidence.screenshot_retained", "game_id": "sample-game",
         "run_id": "run-1", "episode_id": "episode-1", "elapsed_gameplay_s": 10,
         "correlations": {"observation_id": "obs-2"},
         "payload": {"observation_id": "obs-2", "path": "episodes/episode-1/screenshots/one.jpg"}},
    ]
    (episode / "trace.jsonl").write_text("\n".join(json.dumps(row) for row in events), encoding="utf-8")

    class FakeClient:
        def __init__(self):
            self.started = []
            self.calls = []

        def start_episode(self, *, system_prompt):
            self.started.append(system_prompt)

        def run_structured(self, *, prompt, image_paths, schema):
            self.calls.append((prompt, image_paths, schema))
            if "recommendations" in schema["properties"]:
                return ({"parsed": {**{name: {"summary": f"assessed {name}",
                    "evidence_ids": []} for name in ("gameplay", "recovery", "execution",
                    "strategic_llm", "ocr", "memory")}, "recommendations": []}}, 0.5)
            return ({"parsed": {name: [] for name in schema["required"]}}, 0.4)

        def close(self):
            pass

    client = FakeClient()
    result = run_postmortem(tmp_path, client_factory=lambda: client)

    assert result["status"] == "complete"
    assert result["llm_request_count"] == 2
    assert client.calls[0][2]["required"] == ["gameplay", "recovery", "execution",
        "strategic_llm", "ocr", "memory", "recommendations"]
    assert "GAME EVIDENCE JSON" in client.calls[0][0]
    report_path = tmp_path / "postmortem" / "postmortem.md"
    assert report_path.is_file()
    assert "Per-game assessments" in report_path.read_text()
    assert "Cross-game assessment" in report_path.read_text()
    assert "### Strategic LLM Memory" in report_path.read_text()
    consolidation_path = tmp_path / "postmortem" / "script_consolidation.md"
    assert consolidation_path.is_file()
    assert "Executable scripts remain local to their game episode" in consolidation_path.read_text()
    assert result["script_consolidation"]["status"] == "game_local_scripts"


def test_postmortem_limits_llm_requests_to_four_games_plus_cross_game(tmp_path):
    from tools.gga_postmortem import run_postmortem

    for index in range(6):
        episode = tmp_path / "episodes" / f"episode-{index}"
        episode.mkdir(parents=True)
        event = {"event_type": "evaluator.score", "game_id": f"game-{index}",
            "run_id": "run", "episode_id": f"episode-{index}", "elapsed_gameplay_s": 1,
            "payload": {"score": index}}
        (episode / "trace.jsonl").write_text(json.dumps(event) + "\n", encoding="utf-8")

    class FakeClient:
        def __init__(self):
            self.calls = []

        def start_episode(self, *, system_prompt):
            pass

        def run_structured(self, *, prompt, image_paths, schema):
            self.calls.append((prompt, image_paths, schema))
            if "recommendations" in schema["properties"]:
                parsed = {**{name: {"summary": name, "evidence_ids": []}
                    for name in ("gameplay", "recovery", "execution", "strategic_llm", "ocr", "memory")},
                    "recommendations": []}
            else:
                parsed = {name: [] for name in schema["required"]}
            return {"parsed": parsed}, 0.01

        def close(self):
            pass

    client = FakeClient()
    result = run_postmortem(tmp_path, client_factory=lambda: client)
    assert result["llm_request_count"] == 5
    assert result["llm_request_limit"] == 5
    assert len(client.calls) == 5
    assert len([row for row in client.calls if "recommendations" in row[2]["properties"]]) == 4
    saved = json.loads((tmp_path / "postmortem" / "postmortem.json").read_text())
    assert saved["game_assessments"]["game-4"]["status"] == "unavailable"
    assert saved["cross_game_assessment"]["status"] == "complete"


def test_postmortem_keeps_failed_game_assessment_unavailable_without_retry(tmp_path):
    from PIL import Image
    from tools.gga_postmortem import (AGGREGATE_POSTMORTEM_PROMPT,
        CROSS_GAME_ASSESSMENT_SCHEMA, GAME_ASSESSMENT_SCHEMA,
        POSTMORTEM_MAX_SERIALIZED_CHARS, run_postmortem, serialized_request_characters)

    episode = tmp_path / "episodes" / "episode-1"
    episode.mkdir(parents=True)
    events = []
    for index in range(10):
        image = episode / f"frame-{index}.jpg"
        Image.new("RGB", (8, 8), (index, index, index)).save(image)
        events.append({"event_type": "evidence.screenshot_retained", "game_id": "sample",
            "run_id": "run", "episode_id": "episode-1", "elapsed_gameplay_s": index,
            "correlations": {"observation_id": f"obs-{index}"},
            "payload": {"observation_id": f"obs-{index}", "path": str(image.relative_to(tmp_path))}})
    (episode / "trace.jsonl").write_text("\n".join(json.dumps(row) for row in events),
        encoding="utf-8")

    class FakeClient:
        def __init__(self):
            self.calls = []

        def start_episode(self, *, system_prompt):
            pass

        def run_structured(self, *, prompt, image_paths, schema):
            self.calls.append((prompt, image_paths, schema))
            assert len(image_paths) <= 8
            assert serialized_request_characters(prompt, image_paths, schema,
                system_prompt=AGGREGATE_POSTMORTEM_PROMPT) <= POSTMORTEM_MAX_SERIALIZED_CHARS
            if schema == GAME_ASSESSMENT_SCHEMA:
                raise RuntimeError("inference unavailable")
            assert schema == CROSS_GAME_ASSESSMENT_SCHEMA
            return {"parsed": {key: [] for key in schema["required"]}}, 0.01

        def close(self):
            pass

    client = FakeClient()
    result = run_postmortem(tmp_path, client_factory=lambda: client)
    saved = json.loads((tmp_path / "postmortem" / "postmortem.json").read_text())
    assert len(client.calls) == 2
    assert sum(call[2] == GAME_ASSESSMENT_SCHEMA for call in client.calls) == 1
    assert result["llm_request_count"] == 2
    assert saved["game_assessments"]["sample"]["status"] == "unavailable"
    assert saved["cross_game_assessment"]["status"] == "complete"


def test_aggregate_assessment_size_guard_uses_actual_system_prompt(monkeypatch):
    import tools.gga_postmortem as postmortem
    seen_system_prompts = []
    real_counter = postmortem.serialized_request_characters

    def capture_size(prompt, images, schema, *, system_prompt):
        seen_system_prompts.append(system_prompt)
        return real_counter(prompt, images, schema, system_prompt=system_prompt)

    class Client:
        def run_structured(self, **kwargs):
            return {"parsed": {"ok": True}}, 0.01

    monkeypatch.setattr(postmortem, "serialized_request_characters", capture_size)
    value, _latency = postmortem._assessment_request("prompt", [], {
        "type": "object", "properties": {"ok": {"type": "boolean"}},
        "required": ["ok"], "additionalProperties": False}, Client())
    assert value["ok"] is True
    assert seen_system_prompts == [postmortem.AGGREGATE_POSTMORTEM_PROMPT]


def test_assessment_request_deduplicates_repeated_evidence_references(monkeypatch):
    import tools.gga_postmortem as postmortem

    section = {"summary": "Observed behavior.", "evidence_ids": ["obs-1", "obs-1"]}
    parsed = {name: dict(section) for name in (
        "gameplay", "recovery", "execution", "strategic_llm", "ocr", "memory")}
    parsed["recommendations"] = [{"priority": 1, "recommendation": "Reassess after each action.",
        "evidence_ids": ["obs-1", "obs-1"]}]

    class Client:
        def run_structured(self, **kwargs):
            return {"parsed": parsed}, 0.1

    monkeypatch.setattr(postmortem, "_run_checked_structured",
        lambda *args, **kwargs: ({"parsed": parsed}, 0.1))

    result, _latency = postmortem._assessment_request(
        "prompt", [], postmortem.GAME_ASSESSMENT_SCHEMA, Client())

    assert result["gameplay"]["evidence_ids"] == ["obs-1"]
    assert result["recommendations"][0]["evidence_ids"] == ["obs-1"]


def test_representative_screenshot_selection_keeps_late_failure_and_progress():
    from tools.gga_postmortem import _representative_screenshots

    shots = [{"screenshot_id": f"o{index}", "elapsed_s": float(index),
        "image_path": f"/frame-{index}.jpg"} for index in range(20)]
    events = [{"event_type": "gcastarter.start_restart", "elapsed_gameplay_s": float(index),
        "payload": {"phase": "recovery_retry", "observation_id": f"o{index}"}}
        for index in range(10)]
    events.append({"event_type": "gcastarter.ocr", "elapsed_gameplay_s": 18,
        "payload": {"observation_id": "o18", "text": "Game over: press R to restart"}})
    selected = _representative_screenshots({"all_screenshots": shots,
        "eligible_executions": [], "score_progression": []}, events)
    ids = {row["screenshot_id"] for row in selected}
    assert len(selected) <= 8
    assert "o18" in ids
    assert "o1" in ids or "o2" in ids
    assert "o19" in ids


def test_compact_game_payload_samples_late_ocr_and_strategic_evidence():
    from tools.gga_postmortem import _compact_game_payload

    key = "run/game/episode"
    ocr = [{"message": f"message-{index}", "kind": "other",
        "source_timestamp_s": float(index)} for index in range(120)]
    requests = [{"request_id": f"request-{index}", "response_time_s": float(index),
        "status": "valid"} for index in range(80)]
    evidence = {"all_screenshots": [], "selected_screenshots": [],
        "eligible_executions": [], "recognized_gameplay_text": ocr,
        "strategic_request_evidence": requests, "score_progression": []}
    episode = {"run_id": "run", "game_id": "game", "episode_id": "episode",
        "duration_s": 100.0, "game_context": None, "benchmark_score": {},
        "strategic_memory_evidence": [], "llm_scripts": {},
        **{name: {} for name in ("trace_metrics", "start_restart_metrics",
            "objective_indicator_metrics", "strategic_performance_metrics", "current_state_metrics",
            "gameplay_failure_metrics", "gameplay_outcome_metrics",
            "recommendation_freshness_metrics")}}
    payload = _compact_game_payload("game", [episode], {key: evidence})
    sampled_ocr = payload["episodes"][0]["representative_ocr_messages"]
    sampled_requests = payload["episodes"][0]["strategic_requests"]
    assert len(sampled_ocr) <= 40 and any(row["message"] == "message-119" for row in sampled_ocr)
    assert len(sampled_requests) <= 30 and any(row["request_id"] == "request-79"
        for row in sampled_requests)
    assert payload["episodes"][0]["evidence_omissions"]["ocr"]["omitted_count"] > 0
    assert payload["episodes"][0]["evidence_omissions"]["strategic"]["omitted_count"] > 0


def test_cross_game_payload_keeps_deterministic_recovery_failure_and_strategy_metrics(tmp_path):
    from tools.gga_postmortem import run_postmortem

    episode = tmp_path / "episodes" / "episode-1"
    episode.mkdir(parents=True)
    events = [
        {"event_type": "gcastarter.start_restart", "game_id": "sample", "run_id": "r",
            "episode_id": "ep", "elapsed_gameplay_s": 1,
            "payload": {"phase": "recovery_started", "recovery_id": "recover-1", "kind": "restart"}},
        {"event_type": "model.request.created", "game_id": "sample", "run_id": "r",
            "episode_id": "ep", "elapsed_gameplay_s": 2,
            "payload": {"request_id": "req-1", "request_type": "strategic_scripts"}},
        {"event_type": "gcastarter.gameplay_text_observation", "game_id": "sample", "run_id": "r",
            "episode_id": "ep", "elapsed_gameplay_s": 3,
            "payload": {"source_observation_id": "obs-fail", "regions": [
                {"text": "You failed", "bbox": [1, 1, 8, 8]}]}},
    ]
    (episode / "trace.jsonl").write_text("\n".join(json.dumps(row) for row in events),
        encoding="utf-8")

    class Client:
        def __init__(self):
            self.prompts = []

        def start_episode(self, *, system_prompt):
            pass

        def run_structured(self, *, prompt, image_paths, schema):
            self.prompts.append((prompt, schema))
            if "recommendations" in schema["properties"]:
                raise RuntimeError("game assessment unavailable")
            return {"parsed": {name: [] for name in schema["required"]}}, 0.01

        def close(self):
            pass

    client = Client()
    run_postmortem(tmp_path, client_factory=lambda: client)
    cross_prompt = next(prompt for prompt, schema in client.prompts
        if "prioritized_recommendations" in schema["properties"])
    assert "lifecycle_and_recovery" in cross_prompt
    assert "failure_messages_and_repeated_actions" in cross_prompt
    assert "strategic_latency_and_scheduling" in cross_prompt


def test_cross_game_compaction_preserves_structured_assessment_lists():
    from tools.gga_postmortem import _compact_json_value

    value = {"assessment": {"findings": [{"cause": "recovery", "evidence": ["o1", "o2"]}],
        "recommendations": ["retain", "retest"]}}
    compacted, omitted = _compact_json_value(value, string_limit=100, list_limit=1)
    assert isinstance(compacted["assessment"]["findings"], list)
    assert isinstance(compacted["assessment"]["findings"][0], dict)
    assert compacted["assessment"]["findings"][0]["evidence"] in (["o1"], ["o2"])
    assert compacted["assessment"]["recommendations"] == ["retest"]
    assert omitted


def test_postmortem_request_budget_counts_only_size_checked_submissions(monkeypatch):
    import tools.gga_postmortem as postmortem
    budget = postmortem._PostmortemRequestBudget(limit=1)
    schema = {"type": "object", "properties": {"ok": {"type": "boolean"}},
        "required": ["ok"], "additionalProperties": False}

    class Client:
        def __init__(self):
            self.calls = 0

        def run_structured(self, **kwargs):
            self.calls += 1
            raise RuntimeError("transport failed after submission")

    client = Client()
    monkeypatch.setattr(postmortem, "POSTMORTEM_MAX_SERIALIZED_CHARS", 1)
    with pytest.raises(ValueError, match="input_too_large"):
        postmortem._assessment_request("too large", [], schema, client,
            request_budget=budget)
    assert budget.count == 0
    assert client.calls == 0

    monkeypatch.setattr(postmortem, "POSTMORTEM_MAX_SERIALIZED_CHARS", 1_048_576)
    with pytest.raises(RuntimeError, match="transport failed"):
        postmortem._assessment_request("fits", [], schema, client, request_budget=budget)
    assert budget.count == 1
    assert client.calls == 1


def test_default_postmortem_does_not_construct_an_unused_coordinator_backend(tmp_path, monkeypatch):
    import agents.codex_app_server as app_server
    from tools.gga_postmortem import run_postmortem

    episode = tmp_path / "episodes" / "episode-1"
    episode.mkdir(parents=True)
    event = {"event_type": "evaluator.score", "game_id": "sample", "run_id": "r",
        "episode_id": "ep", "elapsed_gameplay_s": 1, "payload": {"score": 1}}
    (episode / "trace.jsonl").write_text(json.dumps(event) + "\n", encoding="utf-8")

    instances = []

    class FakeBackend:
        supports_parallel_sessions = True

        def __init__(self, *, model, effort, timeout_s):
            instances.append((model, effort, timeout_s))

        def start_episode(self, *, system_prompt):
            self.system_prompt = system_prompt

        def run_structured(self, *, prompt, image_paths, schema):
            if "recommendations" in schema["properties"]:
                parsed = {**{name: {"summary": name, "evidence_ids": []}
                    for name in ("gameplay", "recovery", "execution", "strategic_llm", "ocr", "memory")},
                    "recommendations": []}
            else:
                parsed = {name: [] for name in schema["required"]}
            return {"parsed": parsed}, 0.01

        def close(self):
            pass

    monkeypatch.setattr(app_server, "CodexAppServerBackend", FakeBackend)
    result = run_postmortem(tmp_path)
    assert result["status"] == "complete"
    assert len(instances) == 2  # one isolated game session and one cross-game session


def test_strategic_performance_metrics_summarize_and_correlate_delayed_requests():
    from tools.gga_postmortem import calculate_strategic_performance_metrics

    events = [
        {"event_type": "model.request.created", "timestamp_monotonic": 100,
         "correlations": {"request_id": "r1"}, "payload": {"request_type": "strategic_scripts",
             "source_observation_id": "o1"}},
        {"event_type": "model.request.created", "timestamp_monotonic": 112,
         "correlations": {"request_id": "r2"}, "payload": {"request_type": "strategic_scripts",
             "source_observation_id": "o2"}},
        {"event_type": "gcastarter.performance", "correlations": {"request_id": "r2"},
         "payload": {"metric_id": "P09", "value": 12.0, "expected_interval_s": 10.0}},
        {"event_type": "gcastarter.performance", "correlations": {"observation_id": "o2"},
         "payload": {"metric_id": "P06", "value": 0.25}},
        {"event_type": "gcastarter.performance", "correlations": {"observation_id": "o2"},
         "payload": {"metric_id": "P04", "value": 0.05}},
        {"event_type": "gcastarter.performance", "correlations": {"observation_id": "o2"},
         "payload": {"metric_id": "P08", "value": 3, "processing_duration_s": 0.02}},
        {"event_type": "gcastarter.performance", "correlations": {"observation_id": "o2"},
         "payload": {"metric_id": "P12", "value": 57.0,
             "process_role": "ppocr_worker_process"}},
    ]

    metrics = calculate_strategic_performance_metrics(events)
    assert metrics["measurements"]["P09"]["median"] == 12.0
    assert metrics["measurements"]["P06"]["maximum"] == 0.25
    assert metrics["measurements"]["P08"]["maximum"] == 3.0
    assert metrics["measurements"]["P08_processing_duration"]["maximum"] == 0.02
    assert metrics["measurements"]["P12_ppocr_worker_process"]["maximum"] == 57.0
    assert metrics["delayed_request_count"] == 1
    correlated = metrics["delayed_requests"][0]["correlated_measurements"]
    assert correlated["P06"] == 0.25
    assert correlated["P04"] == 0.05
    assert correlated["P08_processing_duration"] == 0.02
    assert correlated["P12_ppocr_worker_process"] == 57.0
