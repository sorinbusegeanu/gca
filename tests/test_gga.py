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


def test_ram_screenshot_store_returns_source_frame_for_entity_audit():
    store = _RamScreenshotStore("entity-audit", capacity=4)
    try:
        store.store(42, b"jpeg-frame", ".jpg")
        capture = store.frame_capture(42)
        assert capture is not None
        assert capture.compressed_data == b"jpeg-frame"
        assert capture.metadata["frame_id"] == 42
        assert capture.metadata["episode_id"] == "entity-audit"
        assert capture.path.suffix == ".jpg"
        assert store.frame_capture(43) is None
    finally:
        store.close()


def test_lean_decision_trace_preserves_entity_tracking_evidence(tmp_path, monkeypatch):
    import gca.gga_benchmark as benchmark

    captured = []
    class Writer:
        artifact_profile = "lean"
        def record_producer_overhead(self, _seconds):
            pass
        def emit(self, event_type, payload, **_kwargs):
            captured.append((event_type, payload))

    monkeypatch.setitem(benchmark._TRACE_WRITERS, tmp_path, Writer())
    track = {"track_id": "track-1", "frame_id": 17,
        "captured_at_monotonic_s": 12.5, "centroid": [50.0, 20.0]}
    benchmark._write_jsonl(tmp_path / "decisions.jsonl", {
        "step": 3, "elapsed_s": 1.0,
        "hybrid": {"entity_tracking": {"track_count": 1, "tracks": [track]}},
    })
    assert captured[0][0] == "agent.decision"
    assert captured[0][1]["hybrid"]["entity_tracking"]["tracks"] == [track]


def test_entity_tracking_trace_snapshots_source_provenance():
    from gca.gga_benchmark import _entity_tracking_trace

    row = {"track_id": "track-2", "entity_type": "core_bot",
        "semantic_role": "player", "frame_id": 24, "observation_id": "episode:24",
        "source_observation_id": "episode:24", "captured_at_monotonic_s": 8.25,
        "centroid": (240.0, 180.0), "bbox": (232, 170, 248, 190),
        "confidence": .91, "episode_id": "episode", "scene_id": "scene",
        "detector_revision": "rev-1", "coordinate_space": "viewport_pixels"}
    harness = SimpleNamespace(_current_entity_evidence=lambda: [row], entity_worker=None)
    result = _entity_tracking_trace(harness)
    assert result["track_count"] == 1
    assert result["tracks"][0]["frame_id"] == 24
    assert result["tracks"][0]["captured_at_monotonic_s"] == 8.25
    assert result["tracks"][0]["centroid"] == (240.0, 180.0)


def test_entity_tracking_trace_includes_detector_configuration_and_progress():
    from gca.gga_benchmark import _entity_tracking_trace
    description = SimpleNamespace(entity_type="player", semantic_role="player",
        recognition_method="template", region=(.1, .2, .4, .5),
        template_region=(.4, .4, .1, .1), template_threshold=.8, shape="any",
        min_area=20, max_area=300, applicable_scenes=(),
        applicable_lifecycle_states=(), source_observation_id="episode:3")
    tracker = SimpleNamespace(tracks={"track-1": object()}, has_pending_search=True)
    harness = SimpleNamespace(_current_entity_evidence=lambda: [], entity_worker=None,
        visual_entity_descriptions=[description], visual_entity_trackers={"player": tracker},
        _entity_detector_revisions={"player": "rev-7"})
    result = _entity_tracking_trace(harness)
    assert result["detectors"] == [{
        "entity_type": "player", "semantic_role": "player",
        "recognition_method": "template", "search_region": (.1, .2, .4, .5),
        "template_region": (.4, .4, .1, .1), "template_threshold": .8,
        "shape": "any", "min_area": 20, "max_area": 300,
        "applicable_scenes": [], "applicable_lifecycle_states": [],
        "revision": "rev-7", "track_count": 1, "search_pending": True,
    }]


def test_entity_discovery_source_screenshot_outranks_ordinary_evidence():
    capture = SimpleNamespace(metadata={"frame_id": 7})
    assert _evidence_priority("entity_discovery_source", capture, "episode:7") == 97
    assert _evidence_priority("abti_visual_pair:episode:7:pre", capture,
        "episode:7") == 82
    assert _evidence_priority("action_rejection_or_learning", capture, "episode:8") < 97
    assert _evidence_priority("initial_state", capture, "episode:0") == 100
    assert _evidence_priority("final_state", capture, "episode:9") > 97
    assert 95 < _evidence_priority("entity_tracking_source", capture, "episode:7") < 100
    assert _evidence_priority("entity_tracking_source:appeared:player", capture,
        "episode:7") > _evidence_priority("entity_tracking_failure:player", capture,
        "episode:7")
    assert _evidence_priority("entity_tracking_source:moved:player", capture,
        "episode:7") > _evidence_priority("entity_tracking_source:moved:environment", capture,
        "episode:7")


def test_abti_visual_pair_requires_physical_dispatch_from_sampled_observation():
    input_events = [
        {"execution_id": "old-held", "source_observation_id": "obs-old",
            "input_dispatch_monotonic_s": 10.0},
        {"execution_id": "not-dispatched", "source_observation_id": "obs-current"},
        {"execution_id": "new-dispatch", "source_observation_id": "obs-current",
            "input_dispatch_monotonic_s": 12.0},
    ]

    assert _confirmed_pair_execution_ids("obs-current", input_events) == ["new-dispatch"]
    assert _confirmed_pair_execution_ids("obs-unrelated", input_events) == []


def test_priority_evidence_victim_and_physical_tactical_dispatch_deduplication():
    from types import SimpleNamespace
    from gca.gga_benchmark import _evidence_victim, _record_tactical_physical_dispatch

    evidence = {index: {"priority": 10 if index < 99 else 90} for index in range(100)}
    assert _evidence_victim(evidence, 110) == 0
    assert _evidence_victim(evidence, 90) == 0
    assert _evidence_victim(evidence, 10) is None
    assert _evidence_victim({0: {"priority": 97}}, 97) is None

    class Sink:
        def __init__(self):
            self.events = []
        def emit(self, kind, payload, **kwargs):
            self.events.append((kind, payload, kwargs))

    harness = SimpleNamespace(metrics={"tactical": {"dispatched": 0,
        "dispatch_event_count": 0}}, records=[])
    harness.record_tactical_dispatch = lambda record: harness.records.append(record)
    sink, seen = Sink(), set()
    context = {"tactical_request_id": "req-1", "candidate_id": "candidate-2",
        "execution_id": "child-1", "parent_execution_id": "program-1",
        "source_observation_id": "episode:4", "action": {"key": "ArrowRight"}}
    event = {"event": "keydown", "key": "ArrowRight"}
    assert _record_tactical_physical_dispatch(harness, context, event, event_at=5,
        episode_started=1, seen_execution_ids=seen, trace_writer=sink)
    assert not _record_tactical_physical_dispatch(harness, context, event, event_at=5.1,
        episode_started=1, seen_execution_ids=seen, trace_writer=sink)
    assert _record_tactical_physical_dispatch(harness, {**context, "execution_id": "child-2"},
        event, event_at=5.2, episode_started=1, seen_execution_ids=seen, trace_writer=sink)
    assert harness.metrics["tactical"]["dispatched"] == 2
    assert [row[1]["execution_id"] for row in sink.events] == ["child-1", "child-2"]


def test_abti_debug_functional_transitions_include_behavior_and_game_state_changes():
    from types import SimpleNamespace
    from gca.gga_benchmark import _record_abti_functional_debug_transition

    class Writer:
        def __init__(self):
            self.events = []
        def emit(self, *args, **kwargs):
            self.events.append((args, kwargs))

    action = {"action": "press_key", "key": "ArrowRight"}
    decision = SimpleNamespace(plan=SimpleNamespace(actions=[action]), selected_execution_mode="cpu")
    trace_before = {"current_objective": "reach exit", "lifecycle": {"state": "active"},
        "selected_expected_effect": "approach door", "selection_rationale": "door is objective",
        "entity_tracking": [{"track_id": "player", "semantic_role": "player",
            "centroid": [10, 10]}, {"track_id": "enemy", "semantic_role": "threat",
            "centroid": [40, 10]}]}
    trace_after = {**trace_before, "selected_expected_effect": "evade enemy",
        "selection_rationale": "enemy is close", "entity_tracking": [
            {"track_id": "player", "semantic_role": "player", "centroid": [18, 10]},
            {"track_id": "enemy", "semantic_role": "threat", "centroid": [28, 10]}]}
    writer, retained = Writer(), []
    previous = _record_abti_functional_debug_transition(writer, object(), "ep:1", 1.0,
        trace_before, decision, action, {}, lambda *args: retained.append(args))
    previous_g2, previous_g3 = previous["G2"], previous["G3"]

    updated = _record_abti_functional_debug_transition(writer, object(), "ep:2", 2.0,
        trace_after, decision, action, previous, lambda *args: retained.append(args))

    event = writer.events[-1][0]
    assert event[0] == "abti.functional_transition"
    assert {"G2", "G3"} <= set(event[1]["groups"])
    assert "G2" in retained[-1][2]
    assert updated["G3"] != previous_g3
    assert updated["G2"] != previous_g2


def test_abti_debug_signatures_support_generic_harness_without_hybrid_trace():
    from types import SimpleNamespace
    from gca.gga_benchmark import _record_abti_functional_debug_transition

    class Writer:
        def __init__(self):
            self.events = []
        def emit(self, *args, **kwargs):
            self.events.append(args)

    writer = Writer()
    action = {"action": "press_key", "key": "Space"}
    decision = SimpleNamespace(plan=SimpleNamespace(actions=[action]), selected_execution_mode="model")
    # This helper is profile-independent; the benchmark invokes it for both
    # lean and diagnostic artifacts and does not require HybridHarness.
    for artifact_profile in ("lean", "diagnostic"):
        _record_abti_functional_debug_transition(writer, object(), f"{artifact_profile}:1", 1.0,
            {}, decision, action, {}, lambda *args: None)
    assert len(writer.events) == 2
    assert all(row[0] == "abti.functional_transition" for row in writer.events)
    assert all("G3" in row[1]["groups"] for row in writer.events)


def test_abti_debug_records_no_action_decision_as_functional_evidence():
    from types import SimpleNamespace
    from gca.gga_benchmark import _record_abti_functional_debug_transition

    class Writer:
        def __init__(self):
            self.events = []
        def emit(self, *args, **kwargs):
            self.events.append(args)

    writer, screenshots = Writer(), []
    decision = SimpleNamespace(plan=SimpleNamespace(actions=[]), selected_execution_mode="wait")
    _record_abti_functional_debug_transition(writer, object(), "ep:1", 1.0, {},
        decision, None, {}, lambda *args: screenshots.append(args))

    assert writer.events
    assert {"G3", "G4"} <= set(writer.events[0][1]["groups"])
    assert writer.events[0][1]["snapshots"]["G3"]["decision_state"] == "no_action_selected"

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


def test_version_profile_resolves_v71_and_accepts_explicit_duration_override() -> None:
    args = SimpleNamespace(benchmark_version="V7.1", agent="hybrid", hybrid_config=None,
        model="gpt-6-luna", reasoning_effort="medium", hybrid_response_mode=None)
    assert _resolve_version_execution_profile(args,
        selected_ids=OFFICIAL_GAME_ORDER, duration_s=300, run_count=1, base_seed=67) == "V7.1"
    assert args.hybrid_config == "V7.1"
    assert args.hybrid_response_mode == "v7.1-coaching"

    args = SimpleNamespace(benchmark_version="V7.1", agent="hybrid", hybrid_config=None,
        model="gpt-6-luna", reasoning_effort="medium", hybrid_response_mode="strategic")
    assert _resolve_version_execution_profile(args,
        selected_ids=OFFICIAL_GAME_ORDER, duration_s=600, run_count=1, base_seed=67) == "V7.1"
    assert _resolve_version_execution_profile(args,
        selected_ids=OFFICIAL_GAME_ORDER, duration_s=137, run_count=1, base_seed=67) == "V7.1"

    args = SimpleNamespace(benchmark_version="V7.1", agent="hybrid", hybrid_config="V7",
        model="gpt-6-luna", reasoning_effort="medium", hybrid_response_mode=None)
    with pytest.raises(SystemExit, match="requires hybrid_config=V7.1"):
        _resolve_version_execution_profile(args,
            selected_ids=OFFICIAL_GAME_ORDER, duration_s=300, run_count=1, base_seed=67)


def test_unversioned_standard_gga_dry_run_resolves_v10232_and_spatial_capabilities(tmp_path, capsys):
    import asyncio
    import json
    from dataclasses import fields
    from gca.gga_benchmark import run_gga_benchmark
    from harnesses.capabilities import CapabilityConfig
    args = parser().parse_args(["--suite", "gga-practice", "--dry-run",
        "--output", str(tmp_path / "default-v102")])
    assert asyncio.run(run_gga_benchmark(args)) == 0
    config = json.loads(capsys.readouterr().out)
    assert config["benchmark_version"] == "V10.3.1"
    assert config["artifact_profile"] == "lean"
    assert config["games"] == list(OFFICIAL_GAME_ORDER)
    assert config["duration_s_per_game"] == 300
    assert config["runs"] == 1 and config["seed"] == 67 and config["headless"]
    assert config["agent"] == "hybrid" and config["hybrid_config"] == "V8.1"
    assert config["model"] == "gpt-6-luna" and config["reasoning_effort"] == "medium"
    assert config["hybrid_response_mode"] == "v8.1b-coaching"
    assert set(config["capabilities"]) == {field.name for field in fields(CapabilityConfig)}
    for name in ("spatial_world_model", "autonomous_object_discovery",
        "robust_spatial_correlation", "visual_navigation_reconstruction",
        "spatial_control_primitives"):
        assert config["capabilities"][name] is True
    assert "controller_replay_validation" not in config["capabilities"]
    assert "controller_effectiveness_monitoring" not in config["capabilities"]


def test_v10_dry_run_records_spatial_world_model_capability(tmp_path, capsys):
    import asyncio
    import json
    from gca.gga_benchmark import run_gga_benchmark

    args = parser().parse_args(["--suite", "gga-practice", "--benchmark-version", "V10",
        "--dry-run", "--output", str(tmp_path / "v10-profile")])
    assert asyncio.run(run_gga_benchmark(args)) == 0
    config = json.loads(capsys.readouterr().out)

    assert config["benchmark_version"] == "V10"
    assert config["capabilities"]["spatial_world_model"] is True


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


def test_same_cpu_trial_keeps_running_finite_action_across_decision_boundary():
    import asyncio

    async def run():
        completed = asyncio.Event()
        started = asyncio.Event()
        class TimedExecutor:
            def __init__(self):
                self.releases = 0
                self.actions = []
            async def execute(self, action):
                self.actions.append(dict(action))
                started.set()
                await completed.wait()
            async def release_all_inputs(self):
                self.releases += 1

        executor = TimedExecutor()
        context = {}
        metrics = {"effective_actions": 0, "observation_to_action_s": []}
        first = await _replace_program(executor, None, None,
            [{"action": "press_key", "key": "Space", "duration": .4}], metrics, 0,
            execution_id="exec-1", controller_id="cpu", candidate_id="fire",
            trial_id="trial-1", execution_context=context)
        await started.wait()
        assert context["state"] == "running"
        assert same_running_cpu_execution(
            {"action": "press_key", "key": "Space", "duration": .4}, context,
            controller_id="cpu", candidate_id="fire", trial_id="trial-1")
        same = await _replace_program(executor, None, first,
            [{"action": "press_key", "key": "Space", "duration": .4}], metrics, 0,
            execution_id="exec-2", controller_id="cpu", candidate_id="fire",
            trial_id="trial-1", execution_context=context,
            preserve_running_same_trial=True)
        assert same is first
        assert not first.cancelled()
        assert executor.releases == 1
        completed.set()
        await first
        return executor, metrics

    executor, metrics = asyncio.run(run())
    assert executor.actions == [{"action": "press_key", "key": "Space", "duration": .4}]
    assert metrics["effective_actions"] == 1


def test_same_owner_key_replacement_uses_differential_transitions():
    import asyncio
    from types import SimpleNamespace
    from env.action_executor import ActionExecutor

    class Keyboard:
        def __init__(self):
            self.events = []
        async def down(self, key, **_kwargs): self.events.append(("down", key))
        async def up(self, key, **_kwargs): self.events.append(("up", key))
    class Mouse:
        pass

    keyboard = Keyboard()
    input_events = []
    executor = ActionExecutor(SimpleNamespace(keyboard=keyboard, mouse=Mouse()),
        SimpleNamespace(allowed_keys={"ArrowRight", "ArrowUp", "ArrowLeft"},
                        hold_duration=.05, allow_clicks=True), on_input=input_events.append)

    async def run():
        await executor.execute({"action": "set_keys", "keys": ["ArrowRight"]})
        await executor.execute({"action": "set_keys", "keys": ["ArrowRight", "ArrowUp"]})
        await executor.execute({"action": "set_keys", "keys": ["ArrowRight"]})
        await executor.execute({"action": "set_keys", "keys": ["ArrowLeft"]})
        assert executor._pressed_keys == {"ArrowLeft"}
        await executor.release_all_inputs()

    asyncio.run(run())
    assert keyboard.events == [
        ("down", "ArrowRight"), ("down", "ArrowUp"), ("up", "ArrowUp"),
        ("up", "ArrowRight"), ("down", "ArrowLeft"), ("up", "ArrowLeft"),
    ]
    assert [(event["event"], event.get("key")) for event in input_events
            if event["event"] in {"keydown", "keyup"}] == [
        ("keydown", "ArrowRight"), ("keydown", "ArrowUp"), ("keyup", "ArrowUp"),
        ("keyup", "ArrowRight"), ("keydown", "ArrowLeft"), ("keyup", "ArrowLeft"),
    ]


def test_finite_cpu_action_is_deferred_for_completion_unless_interrupted():
    context = {"state": "running", "controller_id": "cpu",
               "action": {"action": "press_key", "key": "Space", "duration": .4}}
    assert should_defer_finite_cpu_action(context, cpu_controller_id="cpu",
        proposed_controller_id="cpu", execution_active=True, urgent_interruption=False)
    assert not should_defer_finite_cpu_action(context, cpu_controller_id="cpu",
        proposed_controller_id="cpu", execution_active=True, urgent_interruption=True)
    assert not should_defer_finite_cpu_action(context, cpu_controller_id="cpu",
        proposed_controller_id="strategic", execution_active=True, urgent_interruption=False)
    assert not should_defer_finite_cpu_action({**context,
        "action": {"action": "set_keys", "keys": ["ArrowRight"]}},
        cpu_controller_id="cpu", proposed_controller_id="cpu",
        execution_active=True, urgent_interruption=False)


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


def test_same_running_cpu_execution_does_not_suppress_urgent_interruption():
    context = {"state": "running", "controller_id": "cpu", "candidate_id": "c",
        "trial_id": "t", "action": {"action": "press_key", "key": "Space"}}
    action = {"action": "press_key", "key": "Space"}
    assert same_running_cpu_execution(action, context, controller_id="cpu",
        candidate_id="c", trial_id="t")
    assert not same_running_cpu_execution(action, context, controller_id="cpu",
        candidate_id="c", trial_id="t", urgent_interruption=True)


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


def test_versioned_gga_dry_run_accepts_one_game_as_custom_scope(tmp_path, capsys):
    import asyncio
    import json
    from gca.gga_benchmark import run_gga_benchmark
    args = parser().parse_args(["--suite", "gga-practice", "--benchmark-version", "V8.8.5",
        "--games", "off_line", "--dry-run", "--output", str(tmp_path / "one-game")])
    assert asyncio.run(run_gga_benchmark(args)) == 0
    config = json.loads(capsys.readouterr().out)
    assert config["benchmark_version"] == "V8.8.5"
    assert config["games"] == ["off_line"]
    assert config["benchmark_scope"] == "custom_game_subset"
    assert config["duration_s_per_game"] == 300
    assert config["hybrid_config"] == "V8.1"


def test_tactical_aggregation_keeps_every_repeated_game_episode():
    from gca.gga_benchmark import _aggregate_tactical_metrics

    rows = [
        {"run_id": "run-1", "game_id": "cavebots", "hybrid": {
            "tactical": {"requests": 2, "submitted": 2, "valid": 2,
                "latency_s": [.2], "recommendation_age_s": [.1],
                "queue_wait_s": [.01], "preprocessing_s": [.02],
                "inference_latency_s": [.03], "capture_to_completion_s": [.05],
                "abstention_reasons": {"no_useful_action": 1},
                "visual_view_counts": {"overview": 1, "crop": 2},
                "selection_events": [{"changed_cpu_decision": True}],
                "outcome_events": [{"classification": "positive"}]}}},
        {"run_id": "run-2", "game_id": "cavebots", "hybrid": {
            "tactical": {"requests": 3, "submitted": 3, "valid": 1,
                "latency_s": [.4], "recommendation_age_s": [.3]}}},
    ]
    summary = _aggregate_tactical_metrics(rows)
    assert summary["requests"] == 5
    assert summary["valid"] == 3
    assert len(summary["per_game"]) == 2
    assert summary["stage_latency_s"]["queue_wait_s"]["mean"] == .01
    assert summary["abstention_reasons"] == {"no_useful_action": 1}
    assert summary["visual_view_counts"] == {"overview": 1, "crop": 2}
    assert summary["selection_events"][0]["changed_cpu_decision"] is True
    assert summary["outcome_events"][0]["classification"] == "positive"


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


def test_canonical_profile_dry_run_accepts_600_second_override(tmp_path, capsys):
    import asyncio
    import json
    from gca.gga_benchmark import run_gga_benchmark
    args = parser().parse_args(["--suite", "gga-practice", "--dry-run",
        "--benchmark-version", "V8.5", "--duration-s", "600",
        "--output", str(tmp_path / "long-v85")])
    assert asyncio.run(run_gga_benchmark(args)) == 0
    config = json.loads(capsys.readouterr().out)
    assert config["benchmark_version"] == "V8.5"
    assert config["duration_s_per_game"] == 600
    assert config["duration_override_s"] == 600
    assert config["runs"] == 1 and config["seed"] == 67


def test_explicit_hybrid_profile_remains_available_without_version(tmp_path, capsys):
    import asyncio
    import json
    from gca.gga_benchmark import run_gga_benchmark
    args = parser().parse_args(["--suite", "gga-practice", "--agent", "hybrid",
        "--hybrid-config", "V6", "--games", "off_line", "--duration-s", "1",
        "--dry-run", "--output", str(tmp_path / "custom-profile")])
    assert asyncio.run(run_gga_benchmark(args)) == 0
    config = json.loads(capsys.readouterr().out)
    assert config["benchmark_version"] is None
    assert config["hybrid_config"] == "V6"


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


def test_best_battle_score_survives_a_battle_clock_reset() -> None:
    best = None
    for battle_score in (12, 19, 0, 3):
        if _score_improves(best, battle_score, "maximize"):
            best = battle_score
    assert best == 19
    assert _score_improves(None, 600, "maximize")
    assert not _score_improves(600, 0, "maximize")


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


def test_repeated_held_action_uses_executor_state_and_controller_ownership() -> None:
    class Executor:
        _pressed_keys = {"a"}
        @staticmethod
        def _parse_action(action):
            return action

    action = {"action": "set_keys", "keys": ["a"]}
    executor = Executor()
    assert same_owned_held_action(action, executor,
        {"controller_id": "cpu:old"}, "cpu:old")
    assert not same_owned_held_action(action, executor,
        {"controller_id": "cpu:old"}, "cpu:new")
    executor._pressed_keys.clear()
    assert not same_owned_held_action(action, executor,
        {"controller_id": "generated:old"}, "generated:old")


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
    from gca.gga_benchmark import resolve_registered_version
    assert resolve_registered_version(defaults.agent, defaults.benchmark_version) == \
        "V4.0.3-GCA-Starter"
    args = parser().parse_args(["--suite", "gga-practice", "--duration-s", "5", "--runs", "2"])
    assert args.duration_s == 5
    assert args.runs == 2
    args = parser().parse_args(["--suite", "gga-practice", "--benchmark-version", "V1.1"])
    assert args.benchmark_version == "V1.1"


def test_v63_local_model_profile_and_run_overrides(tmp_path, monkeypatch, capsys) -> None:
    import json
    import yaml
    from gca.gga_benchmark import _hybrid_profile, run_gga_benchmark

    profile = _hybrid_profile("game2player-4b", "medium",
                              "http://127.0.0.1:30000/v1", max_tokens=2048)
    resolved = yaml.safe_load(profile.read_text(encoding="utf-8"))
    assert resolved["model"] == "game2player-4b"
    assert resolved["base_url"] == "http://127.0.0.1:30000/v1"
    assert resolved["max_tokens"] == 2048
    assert resolved["thinking"]["on"]["max_tokens"] == 2048
    source_profile = yaml.safe_load(
        (profile.parents[2] / "catalog/models/game2player-4b.yaml").read_text(encoding="utf-8"))
    assert source_profile["max_tokens"] == 512

    args = parser().parse_args([
        "--suite", "gga-practice", "--agent", "hybrid", "--hybrid-config", "V6.3-4B",
        "--model-endpoint", "http://127.0.0.1:30000/v1", "--model-max-tokens", "2048",
        "--dry-run", "--run-id", "v63-smoke", "--output", str(tmp_path / "dry"),
    ])
    async def run():
        assert await run_gga_benchmark(args) == 0
    asyncio.run(run())
    config = json.loads(capsys.readouterr().out)
    assert config["model"] == "game2player-4b"
    assert config["model_thinking"] == "off"
    assert config["hybrid_response_mode"] == "v6-structured"
    assert config["model_endpoint"] == "http://127.0.0.1:30000/v1"
    assert config["model_max_tokens"] == 2048


def test_v63_native_profile_selects_qwen_actions_and_original_budget(tmp_path, capsys) -> None:
    import json
    import asyncio
    from gca.gga_benchmark import run_gga_benchmark

    args = parser().parse_args([
        "--suite", "gga-practice", "--agent", "hybrid", "--hybrid-config", "V6.3-4B-Native",
        "--model-endpoint", "http://127.0.0.1:30000/v1", "--dry-run",
        "--run-id", "v63-native-dry", "--output", str(tmp_path / "native-dry"),
    ])
    async def run():
        assert await run_gga_benchmark(args) == 0
    asyncio.run(run())
    config = json.loads(capsys.readouterr().out)
    assert config["model"] == "game2player-4b"
    assert config["model_thinking"] == "off"
    assert config["hybrid_response_mode"] == "native-qwen"
    assert config["model_max_tokens"] == 512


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


def test_strata_profile_endpoint_and_capacity_survive_hybrid_resolution(tmp_path, capsys):
    import json
    import asyncio
    from gca.gga_benchmark import _hybrid_profile, run_gga_benchmark

    path = _hybrid_profile("strata-qwen3.8-flash-next-iq3_s", "medium")
    import yaml
    resolved = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert resolved["base_url"] == "http://127.0.0.1:8080/v1"
    assert resolved["context_capacity"] == 65536
    assert resolved["max_tokens"] == 4096

    args = parser().parse_args([
        "--suite", "gga-practice", "--agent", "hybrid", "--games", "off_line",
        "--duration-s", "1", "--seed", "67", "--model",
        "strata-qwen3.8-flash-next-iq3_s", "--model-thinking", "medium",
        "--hybrid-response-mode", "v6-structured", "--dry-run",
        "--run-id", "v64-strata-profile-test", "--output", str(tmp_path / "strata-dry"),
    ])
    async def run():
        assert await run_gga_benchmark(args) == 0
    asyncio.run(run())
    config = json.loads(capsys.readouterr().out)
    assert config["model_endpoint"] == "http://127.0.0.1:8080/v1"
    assert config["resolved_inference_configuration"]["context_capacity"] == 65536
    assert config["resolved_inference_configuration"]["max_output_tokens"] == 4096


@pytest.mark.parametrize(("profile", "default_mode", "default_tokens"), [
    ("V6.4-4B-Native", "native-qwen", 512),
    ("V6.4-4B-Structured", "compact-structured", 256),
])
def test_v64_profiles_resolve_defaults_and_allow_cli_overrides(
        tmp_path, capsys, profile, default_mode, default_tokens):
    import asyncio
    import json
    from gca.gga_benchmark import run_gga_benchmark

    def parse(name, suffix):
        args = parser().parse_args([
            "--suite", "gga-practice", "--agent", "hybrid", "--hybrid-config", name,
            "--model-endpoint", "http://127.0.0.1:30000/v1", "--dry-run",
            "--run-id", f"{name.lower()}-{suffix}", "--output", str(tmp_path / f"{name}-{suffix}"),
            *(suffix.split() if suffix else []),
        ])
        asyncio.run(run_gga_benchmark(args))
        return json.loads(capsys.readouterr().out)

    defaults = parse(profile, "")
    assert defaults["resolved_inference_configuration"]["response_mode"] == default_mode
    assert defaults["resolved_inference_configuration"]["thinking"] == "off"
    assert defaults["resolved_inference_configuration"]["max_output_tokens"] == default_tokens
    override = parse(profile, "--hybrid-response-mode v6-structured --model-thinking low --model-max-tokens 1024")
    resolved = override["resolved_inference_configuration"]
    assert resolved["response_mode"] == "v6-structured"
    assert resolved["thinking"] == "low"
    assert resolved["max_output_tokens"] == 1024


@pytest.mark.parametrize(("profile", "expected"), [
    ("V5.1", "v5.1-structured"), ("V6", "v6-structured"),
])
def test_legacy_hybrid_config_defaults_survive_optional_response_mode(
        tmp_path, capsys, profile, expected):
    import asyncio
    import json
    from gca.gga_benchmark import run_gga_benchmark
    args = parser().parse_args([
        "--suite", "gga-practice", "--agent", "hybrid", "--hybrid-config", profile,
        "--dry-run", "--run-id", f"{profile}-compat", "--output", str(tmp_path / profile),
    ])
    asyncio.run(run_gga_benchmark(args))
    assert json.loads(capsys.readouterr().out)["hybrid_response_mode"] == expected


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


def test_gcastarter_result_row_identifies_notebook_generic_agent():
    from gca.benchmark_results import format_gga_result_row

    row = format_gga_result_row("V10.2.109-gcastarter-gamescaling", {
        "config": {"agent": "gcastarter", "model": "gamescaling", "games": []},
        "aggregate_score": 0.0, "runs": [{"games": []}],
    })

    assert "notebook generic explorer + gamescaling" in row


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


def test_v9_dispatches_benchmark_to_official_runner_without_blocking_event_loop(tmp_path, monkeypatch):
    import asyncio
    import gca.gga_official_benchmark as official
    import gca.gga_benchmark as benchmark

    captured = {}

    def complete(**kwargs):
        captured.update(kwargs)
        return 17

    monkeypatch.setattr(official, "run_official_gga_benchmark", complete)
    args = parser().parse_args([
        "--suite", "gga-practice", "--benchmark-version", "V9",
        "--no-tactical-vlm", "--output", str(tmp_path / "V9"),
    ])

    assert asyncio.run(benchmark.run_gga_benchmark(args)) == 17
    assert captured["selected_ids"] == OFFICIAL_GAME_ORDER
    assert captured["duration_s"] == 300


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
