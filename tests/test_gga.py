from __future__ import annotations

import asyncio
import math
import time
from collections import deque
from types import SimpleNamespace

import pytest

from gca.benchmark import parser
from gca.benchmark_results import (
    aggregate_gga_metrics,
    append_gga_result_row,
    append_gga_run_result_row,
    format_gga_result_row,
    metric_summary,
)
from gca.gga import (
    GGA_DECISION_INTERVAL_S,
    OFFICIAL_GAME_ORDER,
    aggregate_gga_scores,
    game_seed,
    load_practice_games,
    next_decision_boundary,
    normalize_gga_score,
)
from gca.gga_benchmark import (
    _attach_postmortem_analysis,
    _RamScreenshotStore,
    _json_compatible,
    same_owned_held_action,
    _adapt_gga_actions,
    _game_context,
    _sample_frames,
    _score_improves,
    _resolve_version_execution_profile,
    _decision_tick,
    _duration_override_s,
    _replace_program,
    same_running_cpu_execution,
    should_defer_finite_cpu_action,
    input_event_confirms_action_dispatch,
    attach_physical_input_origin,
    _evidence_priority,
    _confirmed_pair_execution_ids,
)


def test_evaluation_attaches_postmortem_report_without_changing_score(tmp_path, monkeypatch):
    import tools.gga_postmortem as postmortem

    monkeypatch.setattr(postmortem, "run_postmortem", lambda output: {
        "status": "complete", "report": "postmortem/postmortem.md"})
    results = {"status": "complete", "aggregate_score": 0.42}

    attached = _attach_postmortem_analysis(results, tmp_path)

    assert attached["aggregate_score"] == 0.42
    assert attached["postmortem_analysis"]["status"] == "complete"
    assert attached["postmortem_analysis"]["report"] == "postmortem/postmortem.md"


def test_postmortem_failure_does_not_mark_gameplay_evaluation_failed(tmp_path, monkeypatch):
    import tools.gga_postmortem as postmortem

    def fail(_output):
        raise RuntimeError("visual backend unavailable")

    monkeypatch.setattr(postmortem, "run_postmortem", fail)
    results = {"status": "complete", "aggregate_score": 0.42}

    attached = _attach_postmortem_analysis(results, tmp_path)

    assert attached["status"] == "complete"
    assert attached["postmortem_analysis"]["status"] == "failed"
    assert "visual backend unavailable" in attached["postmortem_analysis"]["error"]


def test_ram_screenshot_store_is_write_on_demand_pinned_and_thread_safe():
    async def scenario():
        store = _RamScreenshotStore("episode-test", capacity=8)
        try:
            frame = store.store(7, b"frame-data", ".jpg", alias_frame_ids=(70,))
            assert not frame.exists()
            aliased = store.frame_capture(70)
            assert aliased is not None and aliased.compressed_data == b"frame-data"
            store.pin((frame,), "model-request")
            await asyncio.gather(*(store.materialize_paths((frame,)) for _ in range(4)))
            assert frame.read_bytes() == b"frame-data"
            stamp = frame.stat().st_mtime_ns
            await store.materialize_paths((frame,))
            assert frame.stat().st_mtime_ns == stamp
            for frame_id in range(8, 15):
                store.store(frame_id, f"{frame_id}".encode(), ".jpg")
            assert store.has(frame) and frame.exists()
            store.release("model-request")
            store.store(15, b"new-frame", ".jpg")
            assert not store.has(frame)
        finally:
            store.close()
    asyncio.run(scenario())





















def test_benchmark_result_telemetry_normalizes_nested_sets_and_dataclasses():
    from dataclasses import dataclass, field
    import json

    @dataclass
    class ProgramMetric:
        reward_event_ids: set[str] = field(default_factory=lambda: {"reward-b", "reward-a"})

    normalized = _json_compatible({"hybrid": {"execution_objectives": [
        {"program": ProgramMetric()}]}})
    assert normalized["hybrid"]["execution_objectives"][0]["program"]["reward_event_ids"] == [
        "reward-a", "reward-b"]
    assert json.loads(json.dumps(normalized))["hybrid"]["execution_objectives"]
from harnesses.actions import ActionContract


def test_duration_override_uses_execution_profile_not_model_profile_path():
    execution_profile = {"duration_s_per_game": 300.0}
    assert _duration_override_s(300.0, execution_profile) is None
    assert _duration_override_s(600.0, execution_profile) == 600.0




def test_cancelled_execution_records_explicit_cancellation_reason():
    import asyncio
    import time
    from gca.gga_benchmark import _execute_program

    class SlowExecutor:
        async def execute(self, _action):
            await asyncio.sleep(10)

    async def run():
        events = []
        task = asyncio.create_task(_execute_program(SlowExecutor(),
            [{"action": "set_keys", "keys": ["ArrowRight"]}], {}, time.monotonic(),
            execution_events=events))
        await asyncio.sleep(0)
        task.cancel("regression_test_replacement")
        try:
            await task
        except asyncio.CancelledError:
            pass
        return events

    records = asyncio.run(run())
    assert records[-1]["state"] == "cancelled"
    assert records[-1]["cancellation_reason"] == "regression_test_replacement"








def test_action_evidence_window_requires_the_matching_physical_dispatch():
    action = {"action": "press_key", "key": "Space", "duration": .05}
    assert input_event_confirms_action_dispatch(action, {"event": "keydown", "key": "Space"})
    assert not input_event_confirms_action_dispatch(action, {"event": "keyup", "key": "Space"})
    assert input_event_confirms_action_dispatch({"action": "click", "x": 2, "y": 3},
        {"event": "mousedown", "client_x": 2, "client_y": 3, "button": 0})
    assert not input_event_confirms_action_dispatch({"action": "click", "x": 2, "y": 3},
        {"event": "mousemove", "client_x": 2, "client_y": 3})


def test_dispatch_confirmation_matches_requested_controls_and_coordinates():
    assert not input_event_confirms_action_dispatch(
        {"action": "press_key", "key": "Space"}, {"event": "keydown", "key": "Enter"})
    assert input_event_confirms_action_dispatch(
        {"action": "press_key", "key": "Space"}, {"event": "keydown", "key": " "})
    assert not input_event_confirms_action_dispatch(
        {"action": "click", "x": 20, "y": 30, "button": "left"},
        {"event": "mousedown", "client_x": 20, "client_y": 30, "button": 2})
    assert input_event_confirms_action_dispatch(
        {"action": "click", "x": 20, "y": 30, "button": "left"},
        {"event": "mousedown", "client_x": 20, "client_y": 30, "button": 0})
    assert not input_event_confirms_action_dispatch(
        {"action": "mouse_move", "x": 20, "y": 30},
        {"event": "mousemove", "client_x": 21, "client_y": 80})
    assert input_event_confirms_action_dispatch(
        {"action": "set_keys", "keys": []},
        {"event": "set_keys_applied", "keys": []})




def test_action_executor_honors_configured_finite_durations():
    import asyncio
    from types import SimpleNamespace
    from env.action_executor import ActionExecutor

    class Keyboard:
        async def down(self, *_args, **_kwargs): pass
        async def up(self, *_args, **_kwargs): pass
    class Mouse:
        async def click(self, *_args, **_kwargs): pass
        async def move(self, *_args, **_kwargs): pass
        async def down(self, *_args, **_kwargs): pass
        async def up(self, *_args, **_kwargs): pass

    durations = []
    async def sleep(duration): durations.append(duration)
    executor = ActionExecutor(SimpleNamespace(keyboard=Keyboard(), mouse=Mouse()),
        SimpleNamespace(allowed_keys={"Space", "ArrowRight", "ArrowUp"},
                        hold_duration=.05, allow_clicks=True), sleep=sleep)

    async def run():
        for action in (
            {"action": "press_key", "key": "Space", "duration": .05},
            {"action": "press_keys", "keys": ["ArrowRight", "ArrowUp"], "duration": .4},
            {"action": "click", "x": 10, "y": 20, "duration": .3},
            {"action": "click_hold", "x": 10, "y": 20, "duration": .6},
            {"action": "wait", "duration": .2},
        ):
            await executor.execute(action)

    asyncio.run(run())
    assert durations == [.05, .4, .3, .6, .2]
    assert not executor._pressed_keys
    assert not executor._pressed_mouse_buttons




def test_sample_frames_archives_capture_bytes_without_waiting_for_capture_path(tmp_path):
    import asyncio
    import time
    from collections import deque
    from pathlib import Path
    from types import SimpleNamespace
    from gca.gga_benchmark import _sample_frames

    payload = b"original-compressed-frame"
    captured_at = time.monotonic()
    stop = asyncio.Event()
    archived = []
    class Manager:
        page = object()
        async def capture_screenshot_with_metadata(self, name):
            return SimpleNamespace(path=tmp_path / "not-yet-written.jpg",
                metadata={"captured_at_monotonic_s": captured_at,
                          "timestamp_uncertain": False}, compressed_data=payload)
        def archive_screenshot(self, capture, paths):
            archived.append((capture.compressed_data, tuple(paths)))
            for path in paths:
                Path(path).parent.mkdir(parents=True, exist_ok=True)
                Path(path).write_bytes(capture.compressed_data)
            stop.set()
            return True

    async def run():
        frames = deque()
        await _sample_frames(Manager(), started=captured_at - 1, output=tmp_path,
            counter=[0], result=frames, stop=stop)
        assert archived and archived[0][0] == payload
        assert frames and frames[0].screenshot_path.read_bytes() == payload
    asyncio.run(run())




@pytest.mark.parametrize(("elapsed_s", "previous_tick", "expected_tick", "expected_missed"), [
    (0.4, 1, 2, 0),
    (0.6, 1, 3, 1),
    (1.4, 1, 7, 5),
])
def test_decision_tick_reports_exact_missed_boundaries(
        elapsed_s, previous_tick, expected_tick, expected_missed):
    assert _decision_tick(elapsed_s, previous_tick) == (expected_tick, expected_missed)


def test_public_practice_catalog_matches_official_four_games() -> None:
    games = load_practice_games()
    assert tuple(game_id for game_id in OFFICIAL_GAME_ORDER if game_id in games) == OFFICIAL_GAME_ORDER
    assert games["asteroid_capitalist"].width == 1600
    assert games["cavebots"].height == 900
    assert games["off_line"].width == 640
    assert games["off_line"].reference == 781


@pytest.mark.parametrize(
    ("value", "reference", "direction", "floor", "expected"),
    [
        (0, 100, "maximize", 0, 0),
        (50, 100, "maximize", 0, 0.5),
        (50, 100, "maximize", 10, 4 / 9),
        (120, 100, "maximize", 0, 1),
        (20, 40, "minimize", 0, 1),
        (80, 40, "minimize", 0, 0.5),
        (0, 40, "minimize", 0, 0),
    ],
)
def test_official_score_normalization(value, reference, direction, floor, expected) -> None:
    assert normalize_gga_score(value, reference, direction, floor) == pytest.approx(expected)


def test_official_score_normalization_rejects_invalid_values() -> None:
    with pytest.raises(ValueError, match="non-finite"):
        normalize_gga_score(math.nan, 1)
    with pytest.raises(ValueError, match="unsupported"):
        normalize_gga_score(1, 2, "sideways")


def test_aggregate_uses_unweighted_mean_and_zero_for_unscored_games() -> None:
    assert aggregate_gga_scores({"a": 1.0, "b": 0.5, "c": None}) == pytest.approx(0.5)
    assert aggregate_gga_scores({}) is None


def test_game_seed_is_stable_and_game_specific() -> None:
    assert game_seed(67, "blarglike") == game_seed(67, "blarglike")
    assert game_seed(67, "blarglike") != game_seed(67, "cavebots")
    assert game_seed(67, "blarglike") != game_seed(68, "blarglike")


def test_cavebots_clicks_are_held_across_frame_polled_input() -> None:
    original = [{"action": "click", "x": 800, "y": 335}]
    adapted = _adapt_gga_actions("cavebots", original)
    assert adapted == [{"action": "click_hold", "x": 800, "y": 335, "duration": 0.2}]
    assert original == [{"action": "click", "x": 800, "y": 335}]
    assert _adapt_gga_actions("off_line", original) is original




def test_decision_clock_uses_next_200ms_grid_point() -> None:
    assert GGA_DECISION_INTERVAL_S == pytest.approx(0.2)
    assert next_decision_boundary(0.0) == pytest.approx(0.2)
    assert next_decision_boundary(0.199) == pytest.approx(0.2)
    assert next_decision_boundary(0.2) == pytest.approx(0.4)


def test_frame_sampler_stops_without_waiting_for_one_second_sample_period(tmp_path) -> None:
    class Manager:
        page = object()

        async def capture_screenshot(self, _name):
            raise AssertionError("a stopped sampler must not request another frame")

    async def run():
        stopped = asyncio.Event()
        frames = deque()
        task = asyncio.create_task(_sample_frames(
            Manager(), started=time.monotonic(), output=tmp_path,
            counter=[0], result=frames, stop=stopped,
        ))
        await asyncio.sleep(0.01)
        start = time.monotonic()
        stopped.set()
        await asyncio.wait_for(task, timeout=0.1)
        assert time.monotonic() - start < 0.1

    asyncio.run(run())




def test_agent_context_has_public_brief_but_no_evaluator_metadata() -> None:
    game = load_practice_games()["asteroid_capitalist"]
    context = _game_context(game, 123, ActionContract())
    assert context.task.task_prompt.startswith("Official public GGA practice game")
    assert game.description in context.task.task_prompt
    assert "20 FPS" in context.task.task_prompt
    assert "90-second deadline" in context.task.task_prompt
    assert not hasattr(context.task, "reference")
    assert not hasattr(context.task, "raw_score")


def test_benchmark_defaults_to_gga_starter_and_exposes_other_suites() -> None:
    defaults = parser().parse_args([])
    assert defaults.suite == "gga-practice"
    assert defaults.agent == "gcastarter"
    assert defaults.strategic_prompt == "v9"
    assert defaults.llm_img == 4
    from gca.gga_benchmark import resolve_registered_version
    assert resolve_registered_version(defaults.agent, defaults.benchmark_version) == \
        "V4.5.149-GCA-Starter"
    args = parser().parse_args(["--suite", "gga-practice", "--duration-s", "5", "--runs", "2"])
    assert args.duration_s == 5
    assert args.runs == 2


def test_cpu_pipeline_timing_wraps_full_gga_observation_to_action_boundary():
    from agents.gga_adapter import Agent

    agent = object.__new__(Agent)
    emitted = []

    def process_observation(_obs, _tools):
        time.sleep(0.01)
        agent.adapter._cpu_pipeline_timing_observation_id = "episode-1:frame-7"
        return {"action": "press_key", "key": "ArrowRight"}

    def capture_timing(*, observation_id, started_monotonic_s, status):
        emitted.append((observation_id,
            (time.monotonic() - started_monotonic_s) * 1000.0, status))

    agent.adapter = SimpleNamespace(step=process_observation,
        _emit_cpu_pipeline_timing=capture_timing,
        _cpu_pipeline_timing_observation_id=None,
        _cpu_pipeline_timing_status=None)
    result = agent.step(SimpleNamespace(observation_id="raw-observation"), object())

    assert result == {"action": "press_key", "key": "ArrowRight"}
    assert len(emitted) == 1
    assert emitted[0][0] == "episode-1:frame-7"
    assert emitted[0][1] >= 10.0
    assert emitted[0][2] == "action_emitted"


def test_step3_timing_report_includes_internal_pipeline_measurements(tmp_path):
    import json

    from gca.benchmark_console import write_step3_operation_timing_report

    event_dir = tmp_path / "gcav4_debug" / "episode"
    event_dir.mkdir(parents=True)
    events = [
        {"event_type": "gcav4.cpu_pipeline_timing", "episode_id": "ep:blarglike",
            "payload": {"elapsed_ms": 84.0, "status": "action_emitted",
                "timed_out": False}},
        {"event_type": "gcav4.cpu_pipeline_timing", "episode_id": "ep:blarglike",
            "payload": {"elapsed_ms": 150.1, "status": "timed_out",
                "timed_out": True}},
        {"event_type": "gcav4.step3_operation_timings", "episode_id": "ep:blarglike",
            "payload": {"screenshot_decode_ms": 1.0,
                "camera_motion_ms": 3.0, "descriptor_detection_ms": 4.0,
                "motion_detection_ms": 5.0, "component_merge_ms": 0.0,
                "candidate_association_ms": 6.0, "player_localization_ms": 0.0,
                "object_deduplication_ms": 0.0, "spatial_analysis_ms": 0.0,
                "behaviour_evaluation_ms": 0.0}},
        {"event_type": "gcav4.visual_pipeline_profile", "episode_id": "ep:blarglike",
            "payload": {"p02": {"frame_conversion_ms": 1.0,
                "phase_correlation_ms": 2.0,
                "phase_correlation_ran": True},
                "p03_calls": [{"descriptor": ["green", None, None],
                    "candidate_count": 3, "colour_segmentation_ms": 1.1,
                    "component_extraction_ms": .2, "descriptor_filter_ms": .3,
                    "shape_size_validation_ms": .1, "appearance_feature_ms": .4,
                    "appearance_template_ms": .5, "template_matching_ms": .2,
                    "appearance_similarity_ms": .1, "association_ms": 1.0,
                    "candidate_track_comparison_count": 6,
                    "potential_candidate_track_pair_count": 6,
                    "spatial_query_result_count": 6,
                    "eligibility_check_count": 6,
                    "track_history_lookup_count": 2,
                    "track_history_lookup_avoided_count": 2,
                    "cost_calculation_count": 4,
                    "eligibility_check_ms": .15,
                    "track_history_lookup_ms": .08,
                    "cost_calculation_ms": .11,
                    "assignment_preparation_ms": .3}],
                "p06_calls": [{"candidate_count": 3, "track_count": 2,
                    "eligible_pair_count": 4, "component_count": 1,
                    "spatial_query_result_count": 6,
                    "spatial_query_group_count": 2,
                    "local_matching_ms": .4, "local_matching_edge_count": 4,
                    "local_matching_count": 2,
                    "spatial_query_ms": .6, "graph_construction_ms": .1,
                    "matrix_construction_ms": .2, "hungarian_ms": .3,
                    "components": [{"candidate_count": 3, "track_count": 2,
                        "assignment_matrix_rows": 3,
                        "assignment_matrix_columns": 5}]}],
                "p04": {"motion_detection_ms": 5.0,
                    "motion_detection_ran": True,
                    "motion_detection_reason": "tracking_uncertain",
                    "descriptor_localization_succeeded": True,
                    "motion_candidate_found": True,
                    "motion_changed_localization": False,
                    "motion_confirmed_existing_identity": True,
                    "motion_action_correlated_evidence": True,
                    "reacquisition_triggered": False,
                    "reacquisition_completed": False},
                "p04_color_calls": [{"colour": "cyan", "duration_ms": 2.0,
                    "candidate_count": 7}],
                "p04_diagnostic_payload_ms": .25}},
        {"event_type": "gcav4.visual_pipeline_profile", "episode_id": "ep:blarglike",
            "payload": {"p04": {}}},
    ]
    events[-1]["payload"] = {key: events[-2]["payload"][key]
        for key in ("p02", "p03_calls", "p06_calls")}
    events[-1]["payload"]["p04"] = {}
    (event_dir / "events.jsonl").write_text("\n".join(
        json.dumps(event) for event in events) + "\n", encoding="utf-8")

    report = write_step3_operation_timing_report(tmp_path,
        game_ids=["blarglike"], game_titles={"blarglike": "Blarglike"})

    text = report.read_text(encoding="utf-8")
    assert "| P00 | End-to-end CPU pipeline latency | 117.050 | 146.795 | 117.050 |" in text
    assert "| Timed-out CPU decisions | 1 |" in text
    assert "| P06 spatial query | 0.600 | 0.600 | 0.600 |" in text
    assert "| P06 deterministic local matching | 0.400 | 0.400 | 0.400 |" in text
    assert "| P03 association eligibility checks | 0.150 | 0.150 | 0.150 |" in text
    assert "| P03 colour segmentation | 1.100 | 1.100 | 1.100 |" in text
    assert "| P04 diagnostic construction | 0.125 | 0.125 | 0.237 |" in text
    assert "| P02 phase correlation | 2.000 | 2.000 | 2.000 |" in text
    assert "| `phase_correlation_completed` | 2 |" in text
    assert "| cyan | 1 | 7.00 | 2.000 | 2.000 |" in text
    assert "`[\"green\",null,null]`" in text
    assert "| ran | `tracking_uncertain` | 1 |" in text
    assert "| not invoked | `not_invoked_for_decision_path` | 1 |" in text
    assert "| Candidate-track comparisons | 6.00 | 6 |" in text
    assert "| Spatial-query results | 6.00 | 6 |" in text
    assert "| Local eligible edges | 4.00 | 4 |" in text
    assert "| Local matches | 2.00 | 2 |" in text
    args = parser().parse_args(["--suite", "gga-practice", "--benchmark-version", "V1.1"])
    assert args.benchmark_version == "V1.1"






def test_gcav4_cli_settings_reach_benchmark_configuration(tmp_path, capsys):
    import asyncio
    import json

    from gca.gga_benchmark import run_gga_benchmark

    args = parser().parse_args([
        "--suite", "gga-practice", "--agent", "gcastarter",
        "--benchmark-version", "V4.0.1-GCA-Starter", "--game", "blarglike",
        "--duration", "30", "--debug", "--html", "--qwen4",
        "--strategic-prompt", "v8", "--reasoning", "off", "--max-words", "100",
        "--llm-freq", "6", "--sample-freq", "0.3", "--llm-img", "10",
        "--wait-llm-call", "10", "--dry-run", "--run-id", "gcav4-cli-dry",
        "--output", str(tmp_path / "gcav4-cli-dry"),
    ])
    assert asyncio.run(run_gga_benchmark(args)) == 0
    config = json.loads(capsys.readouterr().out)
    assert config["agent"] == "gcastarter"
    assert config["gcastarter_architecture"] == "target_v4"
    assert config["gcav4_lifecycle_ocr"] == "tesseract"
    assert config["gcav4_agent_version"] == "V4.0.1"
    assert config["model"] == "qwen4-35b-a3b-compact"
    assert "gcastarter_max_scripts" not in config
    assert config["gcav4_strategic_prompt"] == "v8"
    assert config["gcav4_reasoning"] is False
    assert config["gcav4_reasoning_effort"] == "off"
    assert config["gcav4_strategy_interval_s"] == 6.0
    assert config["gcav4_initial_wait_s"] == 10.0
    assert config["gcav4_screenshot_frequency_s"] == 0.3
    assert config["gcav4_max_words"] == 100
    assert config["gcav4_max_images"] == 10
    assert config["artifact_profile"] == "diagnostic"








def test_standard_metric_aggregation_defines_coverage_latency_and_actions() -> None:
    runs = [{"games": [
        {"game_id": "asteroid_capitalist", "raw_score": 5, "duration_s": 10,
         "effective_actions": 2, "model_calls": 2, "tokens": {"total_tokens": 20},
         "latency_samples": {"screenshot_capture_s": [0.1, 0.3], "decision_s": [1, 3],
                             "observation_to_action_s": [1.2], "action_dispatch_s": [0.02]},
         "decision_timeouts": 0, "execution_errors": 0},
        {"game_id": "cavebots", "raw_score": None, "duration_s": 10,
         "effective_actions": 1, "model_calls": 1, "tokens": {"total_tokens": 10},
         "latency_samples": {"screenshot_capture_s": [0.2], "decision_s": [2],
                             "observation_to_action_s": [], "action_dispatch_s": [0.01]},
         "decision_timeouts": 1, "execution_errors": 0},
    ]}]
    result = aggregate_gga_metrics(runs)
    assert result["scoring_coverage"] == {"scored": 1, "total": 2}
    assert result["latency_s"]["screenshot_capture_latency_s"] == {"count": 3, "mean": 0.2, "p95": 0.3}
    assert result["latency_s"]["decision_latency_s"] == {"count": 3, "mean": 2.0, "p95": 3.0}
    assert result["effective_actions_per_s"] == 0.15
    assert result["model_calls"] == 3
    assert result["tokens"]["total_tokens"] == 30
    assert result["decision_timeouts"] == 1
    assert metric_summary([]) == {"count": 0, "mean": None, "p95": None}


def test_v4_stdout_model_response_latency_reports_p50_and_p95():
    from gca.gga_benchmark import (_format_model_response_latency,
        _model_response_latency_summary)

    runs = [{"games": [
        {"model_response_latency_s": [1.0, 2.0]},
        {"model_response_latency_s": [3.0, 4.0]},
    ]}]
    summary = _model_response_latency_summary(runs)

    assert summary == {"count": 4, "p50": 2.5, "p95": 4.0}
    assert _format_model_response_latency(summary) == (
        "model_response_time_p50=2.500000s\nmodel_response_time_p95=4.000000s")
    assert _format_model_response_latency(_model_response_latency_summary([])) == (
        "model_response_time_p50=N/A\nmodel_response_time_p95=N/A")


def test_v4_trace_metrics_are_derived_from_persisted_events(tmp_path):
    import json

    from gca.gga_benchmark import _v4_trace_metrics

    trace = tmp_path / "trace.jsonl"
    events = [
        {"event_type": "gcav4.cpu_pipeline_timing", "payload": {"elapsed_ms": 80.0}},
        {"event_type": "gcav4.cpu_pipeline_timing", "payload": {"elapsed_ms": 88.0}},
        {"event_type": "gca_v4.behaviour", "payload": {"state": "exploring",
            "source_observation_id": "obs-1", "localization_eligible": True,
            "player_located": True}},
        {"event_type": "gca_v4.behaviour", "payload": {"state": "outcome",
            "source_observation_id": "obs-1", "player_located": False}},
        {"event_type": "gca_v4.behaviour", "payload": {"state": "guided",
            "source_observation_id": "obs-1", "localization_eligible": True,
            "player_located": True}},
        {"event_type": "gca_v4.behaviour", "payload": {"state": "exploring",
            "source_observation_id": "obs-2", "localization_eligible": True,
            "player_located": False}},
        {"event_type": "gca_v4.behaviour", "payload": {"state": "exploring",
            "source_observation_id": "menu-1", "localization_eligible": False,
            "player_located": False}},
        {"event_type": "gca_v4.strategy", "payload": {"state": "completed",
            "obsolete": True}},
        {"event_type": "gca_v4.strategy", "payload": {"state": "completed",
            "obsolete": False}},
        {"event_type": "gca_v4.measurement", "payload": {"score": 4}},
        {"event_type": "gca_v4.measurement", "payload": {"score": None}},
        {"event_type": "gca_v4.behaviour", "payload": {"state": "outcome",
            "outcomes": [{"achievement_confirmed": True, "outcome": "achievement_confirmed"},
                {"achievement_confirmed": False, "outcome": "movement_away"}]}},
    ]
    trace.write_text("\n".join(json.dumps(event) for event in events), encoding="utf-8")

    assert _v4_trace_metrics(trace) == {
        "p00_cpu_pipeline_latency_mean_ms": 84.0,
        "p00_cpu_pipeline_latency_p50_ms": 84.0,
        "p00_cpu_pipeline_latency_p95_ms": 87.6,
        "player_localization_rate": 50.0,
        "obsolete_strategic_responses": 50.0,
        "applied_numerical_score_measurements": 1,
        "confirmed_objective_achievements": 1,
        "movement_away_outcomes": 1,
    }


def test_v4_localization_metric_is_na_without_eligible_observations(tmp_path):
    import json

    from gca.benchmark_console import v4_trace_metrics

    trace = tmp_path / "no-eligible-localization.jsonl"
    trace.write_text("\n".join(json.dumps(event) for event in [
        {"event_type": "gca_v4.behaviour", "payload": {"state": "exploring",
            "source_observation_id": "menu-1", "localization_eligible": False,
            "player_located": False}},
        {"event_type": "gca_v4.behaviour", "payload": {"state": "outcome",
            "source_observation_id": "menu-1", "player_located": True}},
    ]), encoding="utf-8")

    metrics = v4_trace_metrics(trace)

    assert metrics is not None
    assert metrics["player_localization_rate"] is None


def test_v4_trace_metrics_counts_unique_achievements_across_channels(tmp_path):
    import json

    from gca.benchmark_console import v4_trace_metrics

    confirmed = {"achievement_confirmed": True, "behaviour": "collect"}
    duplicate = {**confirmed, "action_id": "a", "target_id": 1}
    events = [
        {"event_type": "gca_v4.measurement", "payload": {"target_feedback": [
            duplicate,
            {**duplicate, "target_id": 2},
            {**duplicate, "action_id": "b"},
            {**duplicate, "target_id": 3, "achievement_confirmed": 1},
        ]}},
        {"event_type": "gca_v4.behaviour", "payload": {"action_id": "a",
            "outcomes": [{**confirmed, "target_id": 1},
                {**confirmed, "target_id": 4}]}},
        {"event_type": "gca_v4.behaviour", "payload": confirmed},
    ]
    trace = tmp_path / "achievements.jsonl"
    trace.write_text("\n".join(json.dumps(event) for event in events), encoding="utf-8")

    assert v4_trace_metrics(trace)["confirmed_objective_achievements"] == 5


def test_v4_console_prints_latency_distributions_and_available_game_means(capsys):
    from gca.benchmark_console import print_v4_console_summary

    runs = [{"games": [
        {"game_id": "alpha", "raw_score": 100, "normalized_score": 0.5,
         "model_response_latency_s": [1.0, 2.0, 9.0],
         "v4_console_metrics": {"player_localization_rate": 50.0,
             "p00_cpu_pipeline_latency_mean_ms": 84.0,
             "p00_cpu_pipeline_latency_p50_ms": 80.0,
             "p00_cpu_pipeline_latency_p95_ms": 114.0,
             "obsolete_strategic_responses": 50.0,
             "applied_numerical_score_measurements": 2,
             "confirmed_objective_achievements": 1, "movement_away_outcomes": 2}},
        {"game_id": "beta", "raw_score": None, "normalized_score": 0.3,
         "v4_console_metrics": {"player_localization_rate": 100.0,
             "p00_cpu_pipeline_latency_mean_ms": 120.0,
             "obsolete_strategic_responses": 0.0,
             "applied_numerical_score_measurements": 0,
             "confirmed_objective_achievements": 0, "movement_away_outcomes": 0}},
    ]}]

    print_v4_console_summary(runs, ["alpha", "beta"])
    table = capsys.readouterr().out

    assert table.splitlines()[0] == "| Metric | alpha | beta | Average |"
    assert len(table.splitlines()) == 15
    assert "| Raw gameplay score | 100 | N/A | 100 |" in table
    assert "| Normalized score | 0.500 | 0.300 | 0.400 |" in table
    assert "| P00 CPU pipeline latency mean (ms) | 84 | 120 | 102 |" in table
    assert "| P00 CPU pipeline latency p50 (ms) | 80 | N/A | 80 |" in table
    assert "| P00 CPU pipeline latency p95 (ms) | 114 | N/A | 114 |" in table
    assert "| LLM response latency mean (s) | 4 | N/A | 4 |" in table
    assert "| LLM response latency p50 (s) | 2 | N/A | 2 |" in table
    assert "| LLM response latency p95 (s) | 9 | N/A | 9 |" in table
    assert "| Player localization rate (%) | 50.0% | 100.0% | 75.0% |" in table
    assert "| Applied numerical score measurements | 2 | 0 | 1 |" in table


def test_token_aggregation_keeps_unreported_usage_unavailable():
    result = aggregate_gga_metrics([{"games": [{
        "model_calls": 133,
        "tokens": {"prompt_tokens": None, "completion_tokens": None, "total_tokens": None},
    }]}])
    assert result["tokens"] == {
        "prompt_tokens": None, "completion_tokens": None, "total_tokens": None,
    }

    cpu = aggregate_gga_metrics([{"games": [{"model_calls": 0}]}])
    assert cpu["tokens"] == {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}

    from gca.benchmark_results import format_gga_result_row
    row = format_gga_result_row("Lumine-test", {
        "config": {"agent": "lumine2", "model": "Lumine2", "games": ["blarglike"]},
        "aggregate_score": 0.0,
        "runs": [{"games": [{
            "game_id": "blarglike", "raw_score": 1, "normalized_score": 0.0,
            "duration_s": 10, "effective_actions": 0, "model_calls": 2,
            "tokens": {"prompt_tokens": None, "completion_tokens": None,
                       "total_tokens": None},
        }]}],
    })
    assert row.endswith("| 2 | N/A | 0 errors / 0 timeouts |")




def test_standard_results_table_appends_once_without_rewriting_history(tmp_path: Path) -> None:
    table = tmp_path / "benchmark-results.md"
    table.write_text(
        "# Results\n\n| Version | Agent / model configuration | Asteroid Capitalist (raw / norm) | "
        "Blarglike (raw / norm) | Cavebots (raw / norm) | Off Line (raw / norm) | "
        "Official aggregate normalized | Comparable aggregate (scored games) | Scoring coverage | Screenshot latency mean/p95 (ms) | "
        "Decision latency mean/p95 (s) | Observation-to-action mean/p95 (s) | Actions/s | "
        "Model calls | Total tokens | Errors/timeouts |\n"
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|\n"
        "| V1 | historical | 1 / 0.1 | 1 / 0.1 | N/A / 0 | 1 / 0.1 | 0.075 | 0.100000 | 3/4 | "
        "N/A / N/A | N/A / N/A | N/A / N/A | N/A | 3 | 30 | N/A |\n",
        encoding="utf-8",
    )
    results = {
        "config": {"model": "test-model", "reasoning_effort": "medium", "games": ["asteroid_capitalist", "cavebots"]},
        "aggregate_score": 0.5,
        "runs": [{"games": [
            {"game_id": "asteroid_capitalist", "raw_score": 5, "normalized_score": 1,
             "duration_s": 10, "effective_actions": 2, "model_calls": 1,
             "tokens": {"total_tokens": 20}, "latency_samples": {"screenshot_capture_s": [0.1], "decision_s": [1], "observation_to_action_s": [0.2], "action_dispatch_s": [0.01]}},
            {"game_id": "cavebots", "raw_score": None, "normalized_score": None,
             "duration_s": 10, "effective_actions": 1, "model_calls": 1,
             "tokens": {"total_tokens": 10}, "latency_samples": {}, "decision_timeouts": 1},
        ]}],
    }
    append_gga_result_row(results, "V1.1", table)
    text = table.read_text(encoding="utf-8")
    assert "submission routing" not in text
    assert text.count("| V1.1 |") == 1
    assert "N/A / 0.000000" in text
    assert "0.500000 | 1.000000 | 1/2" in text
    with pytest.raises(ValueError, match="already exists"):
        append_gga_result_row(results, "V1.1", table)
    assert text.count("| V1 | historical") == 1

    results["config"]["run_id"] = "run-abc"
    label = append_gga_run_result_row(results, "V1.1", table)
    updated = table.read_text(encoding="utf-8")
    assert label == "V1.1 (run run-abc)"
    assert updated.count("| V1.1 |") == 1
    assert updated.count("| V1.1 (run run-abc) |") == 1


def test_released_held_input_retains_original_physical_dispatch_provenance():
    origins = {}
    keydown = {"event": "keydown", "key": "ArrowLeft", "event_id": "physical-down",
        "execution_id": "exec-old", "candidate_id": "candidate-old", "trial_id": "trial-old",
        "input_dispatch_monotonic_s": 10.0}
    attach_physical_input_origin(keydown, origins)
    keyup = {"event": "keyup", "key": "ArrowLeft", "event_id": "physical-up",
        "execution_id": "exec-current", "candidate_id": "candidate-current", "trial_id": "trial-current",
        "input_dispatch_monotonic_s": 11.0}
    attach_physical_input_origin(keyup, origins)
    assert keyup["candidate_id"] == "candidate-current"
    assert keyup["trial_id"] == "trial-current"
    assert keyup["physical_input_origin"] == {
        "event_id": "physical-down", "execution_id": "exec-old",
        "candidate_id": "candidate-old", "trial_id": "trial-old",
        "source_observation_id": None, "context_key": None, "scene_id": None,
        "dispatch_monotonic_s": 10.0,
    }
    assert origins == {}


def test_official_gcastarter_latency_samples_include_qwen_gamescaling_and_codex():
    from gca.gga_official_benchmark import _model_response_latency_samples

    events = [
        {"event_type": "model.response", "payload": {"request_type": "gamescaling",
         "state": "completed", "request_id": "gs-ok", "latency_s": 0.25}},
        {"event_type": "model.response", "payload": {"request_type": "gamescaling",
         "state": "timeout", "request_id": "gs-failed", "latency_s": 2.5}},
        {"event_type": "model.response", "payload": {"request_type": "gcastarter_qwen",
         "state": "completed", "request_id": "qwen-ok", "latency_s": 0.42}},
        {"event_type": "model.response", "payload": {"request_type": "gcastarter_qwen",
         "state": "failed", "request_id": "qwen-failed", "latency_s": 1.2}},
        {"event_type": "model.response", "payload": {"request_type": "strategic_scripts",
         "state": "completed", "request_id": "scripts-ok", "latency_s": 8.25}},
        {"event_type": "model.response", "payload": {"request_type": "strategic_scripts",
         "state": "timeout", "request_id": "scripts-timeout", "latency_s": 30.0}},
        {"event_type": "model.response", "payload": {"request_type": "strategic_scripts",
         "status": "invalid", "request_id": "scripts-invalid-json", "latency_s": 1.1}},
        {"event_type": "model.response", "payload": {"request_type": "strategic_scripts",
         "status": "failed", "request_id": "scripts-failed", "latency_s": 2.1}},
        {"event_type": "gcastarter.codex.inference", "payload": {
         "state": "completed", "latency_s": 0.75}},
        {"event_type": "gcastarter.codex.inference", "payload": {
         "state": "failed", "latency_s": 3.0}},
        {"event_type": "gcastarter.codex.inference", "payload": {
         "state": "started"}},
        {"event_type": "model.response", "payload": {"request_type": "gamescaling",
         "state": "failed", "error": "response_parse_or_translation:JSONDecodeError",
         "latency_s": 0.35}},
    ]

    assert _model_response_latency_samples(events) == [0.25, 0.42, 8.25, 1.1, 0.75, 0.35]


def test_official_result_rows_expose_response_latency_samples(tmp_path):
    import json
    from gca.gga_official_benchmark import _read_official_run

    game_id, run_id = "asteroid_capitalist", "gcastarter-test"
    runner_output = tmp_path / "official" / game_id
    runner_output.mkdir(parents=True)
    (runner_output / "episode.json").write_text(json.dumps({
        "status": "ok", "elapsed_s": 300, "raw_best": 1,
    }), encoding="utf-8")
    (runner_output / "steps.jsonl").write_text("", encoding="utf-8")
    episode_dir = tmp_path / "episodes" / f"{run_id}_{game_id}"
    episode_dir.mkdir(parents=True)
    (episode_dir / "trace.jsonl").write_text(json.dumps({
        "event_type": "model.response", "payload": {
            "request_type": "strategic_scripts", "state": "completed", "latency_s": 8.1}},
    ) + "\n", encoding="utf-8")

    class Runtime:
        @staticmethod
        def import_module(_name):
            return SimpleNamespace(summarize_run=lambda _path: ([{
                "game": game_id, "score": 0.25}], []))

    result = _read_official_run(runtime=Runtime(), runner_output=tmp_path / "official",
        output=tmp_path, run_id=run_id, seed=67, game_ids=(game_id,))

    assert result["games"][0]["model_response_latency_s"] == [8.1]


def test_official_game_start_hook_only_emits_for_gcastarter():
    from gca.gga_official_benchmark import _notify_gcastarter_game_started

    started = []
    args = SimpleNamespace(gcastarter_game_started_callback=started.append)
    _notify_gcastarter_game_started(args, {"agent": "gcastarter"}, "Cavebots")
    _notify_gcastarter_game_started(args, {"agent": "gamescaling"}, "Off Line")

    assert started == ["Cavebots"]
