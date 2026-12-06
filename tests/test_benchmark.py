from __future__ import annotations

import json
import asyncio
from collections import deque
from pathlib import Path
from types import SimpleNamespace

import pytest

from catalog import list_tasks
from catalog.games import load_game
from catalog.tasks import load_task
from tools.session_runner.automated import _archive_model_screenshot_references
from gca.benchmark import (
    _inference_mode_for_suite, build_results, parser, read_decision_metrics, select_cases,
    select_validated_ds01_cases,
)
from gca.gga_benchmark import (_latest_observation, _macro_completion_status, _observation_events,
                               _execute_program, _release_inputs,
                               _wait_for_post_action_observation)
from harnesses.actions import ActionContract
from harnesses.base import Decision, HarnessObservation, ObservationFrame, PublicTaskInstructions


def test_observation_events_defer_input_during_capture_and_consume_once():
    inputs = [{"execution_id": "a", "input_dispatch_monotonic_s": 10.1}]
    executions = [{"execution_id": "a", "state": "running", "started_at_monotonic_s": 9.9}]
    assert _observation_events(inputs, executions, 10.0) == ((), [])
    observed_inputs, observed_executions = _observation_events(inputs, executions, 10.2)
    assert len(observed_inputs) == len(observed_executions) == 1
    assert _observation_events(inputs, executions, 10.3) == ((), [])


def test_model_screenshot_archival_skips_missing_paths_and_archives_existing(tmp_path):
    source = tmp_path / "request.png"
    source.touch()
    archived = _archive_model_screenshot_references(
        [{"path": str(source), "role": "current"},
         {"path": str(tmp_path / "missing.png"), "role": "history"}],
        lambda path: f"archive/{Path(path).name}")
    assert archived == [{"path": "archive/request.png", "role": "current"}]


@pytest.mark.parametrize("outcome", ["success", "failure", "cancel"])
def test_execution_context_cleared_and_release_owned(outcome):
    async def run():
        context = {}
        released = []
        class Executor:
            async def execute(self, action):
                assert context["controller_id"] == "cpu"
                if outcome == "failure":
                    raise ValueError("failure")
                if outcome == "cancel":
                    raise asyncio.CancelledError()
            async def release_all_inputs(self):
                released.append(dict(context))
        executor = Executor()
        if outcome == "cancel":
            with pytest.raises(asyncio.CancelledError):
                await _execute_program(executor, [{}], {}, 0, controller_id="cpu", execution_context=context)
        else:
            await _execute_program(executor, [{}], {}, 0, controller_id="cpu", execution_context=context)
        assert context == {}
        await _release_inputs(executor, context=context, owner={"controller_id": "cpu", "execution_id": "old"})
        assert released == [{"controller_id": "cpu", "execution_id": "old", "state": "releasing"}]
        assert context == {}
    asyncio.run(run())


def test_program_execution_events_keep_candidate_trial_identity():
    async def run():
        events = []
        class Executor:
            async def execute(self, action):
                return None
        await _execute_program(Executor(), [{"action": "press_key", "key": "a"}], {}, 0,
            execution_id="physical-parent", controller_id="cpu", candidate_id="candidate-a",
            trial_id="trial-a", execution_events=events)
        assert events[0]["trial_id"] == "trial-a"
        assert events[1]["trial_id"] == "trial-a"
        assert events[0]["candidate_id"] == "candidate-a"
    asyncio.run(run())
from tools.session_runner.automated import AutomatedTrajectoryRecorder
from tools.session_runner import runner as session_runner_module
from tools.session_runner.runner import SessionConfig, SessionRunner
from tools.trajectory_recorder.video_timing import _encoder_attempts


GAMES = ("105_memory-match", "107_simon-sequence")


def test_macro_completion_status_counts_only_full_success_as_completed():
    assert _macro_completion_status(errors=False, horizon_reached=False,
                                    completed_actions=3, total_actions=3) == "completed"
    assert _macro_completion_status(errors=False, horizon_reached=True,
                                    completed_actions=1, total_actions=3) == "horizon_exhausted"
    assert _macro_completion_status(errors=False, horizon_reached=True,
                                    completed_actions=3, total_actions=3) == "completed"
    assert _macro_completion_status(errors=False, horizon_reached=False,
                                    completed_actions=1, total_actions=3) == "execution_failed"
    assert _macro_completion_status(errors=False, horizon_reached=False,
                                    completed_actions=1, total_actions=3,
                                    interrupted=True) == "interrupted"
    assert _macro_completion_status(errors=True, horizon_reached=False,
                                    completed_actions=1, total_actions=3) == "execution_failed"


def test_coordinate_macro_revalidation_selects_newest_available_frame(tmp_path):
    old = tmp_path / "old.png"
    new = tmp_path / "new.png"
    old.touch()
    new.touch()
    observation = HarnessObservation(0, 1.0, screenshot_path=old,
                                     screenshot_archive_path=old)
    current = _latest_observation(observation, deque([ObservationFrame(1.1, new,
        captured_at_monotonic_s=11.0, capture_completed_monotonic_s=11.2)]))
    assert current is not None
    assert current.screenshot_path == new
    assert current.screenshot_archive_path == new
    assert current.captured_at_monotonic_s == 11.0
    assert current.capture_completed_monotonic_s == 11.2


def test_coordinate_macro_waits_for_observation_after_previous_action(tmp_path):
    async def run():
        old = tmp_path / "old-after-action.png"
        new = tmp_path / "new-after-action.png"
        old.touch()
        new.touch()
        current = [HarnessObservation(0, 1.0, screenshot_path=old,
            screenshot_archive_path=old, captured_at_monotonic_s=10.0)]
        updated = asyncio.Event()
        task = asyncio.create_task(_wait_for_post_action_observation(
            lambda: current[0], deque(), updated, after_monotonic_s=10.05))
        await asyncio.sleep(0)
        assert not task.done()
        current[0] = HarnessObservation(1, 1.1, screenshot_path=new,
            screenshot_archive_path=new, captured_at_monotonic_s=10.1)
        updated.set()
        result = await task
        assert result.screenshot_archive_path == new
        assert result.captured_at_monotonic_s > 10.05

    asyncio.run(run())


def test_catalog_contains_all_bundled_tasks() -> None:
    assert len(list_tasks(GAMES[0])) == 6
    assert len(list_tasks(GAMES[1])) == 6
    cases = select_cases(GAMES)
    assert len(cases) == 12
    for game_id, task_id in cases:
        task = load_task(game_id, task_id)
        assert task.game_id == game_id
        assert task.task_prompt
        assert task.evaluator_id == "game_api_metric"


def test_task_selection_supports_exact_ids_and_suffixes() -> None:
    assert select_cases((GAMES[0],), ("105_01",)) == [(GAMES[0], "105_01")]
    assert select_cases((GAMES[1],), ("03",)) == [(GAMES[1], "107_03")]
    with pytest.raises(ValueError, match="Unknown tasks"):
        select_cases((GAMES[0],), ("107_01",))


def test_ds01_selection_uses_validated_task_ids_from_manifest(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"games": [
        {"candidate_id": GAMES[0], "status": "validated",
         "validation": {"task_id": "105_02"}},
        {"candidate_id": GAMES[1], "status": "candidate",
         "validation": {"task_id": "107_01"}},
    ]}), encoding="utf-8")
    assert select_validated_ds01_cases(manifest, [GAMES[0]]) == [(GAMES[0], "105_02")]
    with pytest.raises(ValueError, match="Unknown validated DS-01 games"):
        select_validated_ds01_cases(manifest, [GAMES[1]])


def test_vlm_context_contains_only_public_game_and_task_fields() -> None:
    recorder = object.__new__(AutomatedTrajectoryRecorder)
    recorder.game_id = GAMES[0]
    recorder.game = load_game(GAMES[0])
    recorder.task = load_task(GAMES[0], "105_01")
    recorder.harness = SimpleNamespace(
        actor_metadata={"kind": "vlm"},
        action_contract=ActionContract(),
    )
    recorder.config = SimpleNamespace(random_seed=67)

    context = recorder._context()

    assert isinstance(context.task, PublicTaskInstructions)
    assert context.task.task_prompt == recorder.task.task_prompt
    assert not hasattr(context.task, "evaluator_config")
    assert context.game.url is None
    assert context.game.readiness_timeout_s is None
    assert context.game.game_rules == recorder.game.game_rules
    assert context.game.player.controls.allow_clicks


def test_decision_usage_and_latency_are_summarized(tmp_path: Path) -> None:
    inputs = tmp_path / "inputs.jsonl"
    inputs.write_text(
        "\n".join(
            [
                json.dumps({"type": "agent_decision", "usage": {"prompt_tokens": 120, "total_tokens": 130}, "inference_latency_s": 1.25}),
                json.dumps({"type": "executed_input", "usage": {"total_tokens": 99}}),
                json.dumps({"type": "agent_decision", "usage": {"prompt_tokens": 80, "completion_tokens": 20, "total_tokens": 100}, "inference_latency_s": 0.75}),
                json.dumps({"type": "decision_timing", "observation_latency_s": 0.02,
                            "action_latency_s": 0.01, "observation_to_action_latency_s": 0.80}),
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    metrics = read_decision_metrics(inputs)
    assert metrics["calls"] == 2
    assert metrics["tokens"] == {"completion_tokens": 20, "prompt_tokens": 200, "total_tokens": 230}
    assert metrics["inference_latency_s"] == {"count": 2, "mean": 1.0, "p95": 1.25, "total": 2.0}
    assert metrics["observation_latency_s"]["mean"] == 0.02
    assert metrics["action_latency_s"]["mean"] == 0.01
    assert metrics["observation_to_action_latency_s"]["mean"] == 0.8


def test_results_use_equal_game_weighting() -> None:
    rows = [
        {"game_id": GAMES[0], "task_id": "105_01", "normalized_score": 50.0, "task_completed": False,
         "outcome": "timeout", "execution_status": "complete", "model_metrics": {"calls": 2, "tokens": {"total_tokens": 20}, "inference_latency_s": {"count": 2, "mean": 1.0, "total": 2.0}}},
        {"game_id": GAMES[0], "task_id": "105_02", "normalized_score": 100.0, "task_completed": True,
         "outcome": "success", "execution_status": "complete", "model_metrics": {"calls": 1, "tokens": {"total_tokens": 10}, "inference_latency_s": {"count": 1, "mean": 2.0, "total": 2.0}}},
        {"game_id": GAMES[1], "task_id": "107_01", "normalized_score": 0.0, "task_completed": False,
         "outcome": "fail", "execution_status": "complete", "model_metrics": {"calls": 1, "tokens": {"total_tokens": 5}, "inference_latency_s": {"count": 1, "mean": 0.5, "total": 0.5}}},
    ]
    results = build_results({"model": "gpt-6-luna"}, rows)
    assert results["games"][GAMES[0]]["normalized_score"] == 75.0
    assert results["games"][GAMES[1]]["normalized_score"] == 0.0
    assert results["aggregate"]["normalized_score"] == 37.5
    assert results["aggregate"]["model_calls"] == 4
    assert results["aggregate"]["tokens"]["total_tokens"] == 35


def test_browser_dataset_suite_is_configurable_and_tags_ds_results() -> None:
    args = parser().parse_args([
        "--suite", "browser-dataset", "--games", "example_game",
        "--duration-s", "600", "--model", "gpt-6-luna",
        "--reasoning-effort", "medium", "--action-interval-s", "0.2",
    ])
    assert args.suite == "browser-dataset"
    assert args.duration_s == 600
    assert args.action_interval_s == 0.2
    assert _inference_mode_for_suite(args.suite, args.inference_mode) == "realtime"
    assert _inference_mode_for_suite("v0", None) == "paused"
    assert _inference_mode_for_suite("browser-dataset", "paused") == "paused"
    result = build_results({"experiment": "DS-01", "model": "gpt-6-luna"}, [{
        "game_id": "example_game", "task_id": "example_01", "normalized_score": 50,
        "task_completed": False, "outcome": "timeout", "execution_status": "complete",
        "model_metrics": {"calls": 0, "tokens": {}, "inference_latency_s": {"count": 0, "mean": None, "total": None}},
    }])
    assert result["experiment"] == "DS-01"


def test_decision_exposes_inference_latency_field() -> None:
    decision = Decision(inference_latency_s=0.125)
    assert decision.inference_latency_s == 0.125


def test_session_config_applies_competition_action_interval(monkeypatch) -> None:
    harness = SimpleNamespace(actor_metadata={"kind": "vlm"}, step_interval_s=0.05)
    captured = {}

    class FakeRecorder:
        def __init__(self, recording, *, harness, inference_mode):
            captured["interval"] = harness.step_interval_s

    monkeypatch.setattr(session_runner_module, "create_harness", lambda *args, **kwargs: harness)
    monkeypatch.setattr(session_runner_module, "AutomatedTrajectoryRecorder", FakeRecorder)
    session = SessionRunner(SessionConfig(game_id="example", actor="vlm", model_id="profile",
                                          action_interval_s=0.2))
    session._build_session()
    assert captured["interval"] == 0.2


def test_video_encoder_selection_uses_supported_local_codec() -> None:
    assert _encoder_attempts(" V....D libvpx-vp9") == (
        ["-c:v", "libvpx-vp9", "-deadline", "realtime", "-cpu-used", "8",
         "-crf", "34", "-b:v", "0", "-threads", "2"],
    )
    assert _encoder_attempts("V....D libsvtav1") [0][1] == "libsvtav1"
