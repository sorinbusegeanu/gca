from io import BytesIO

from PIL import Image


def _image(color=(20, 20, 20)):
    stream = BytesIO()
    Image.new("RGB", (96, 60), color).save(stream, format="PNG")
    return stream.getvalue()


def test_eval_monitor_uses_ppocr_recognition_and_retains_evidence(tmp_path):
    from agents._gcastarter import start_restart

    monitor = start_restart.StartRestartEvaluationMonitor(5, tmp_path)
    started = monitor.observe(_image(), elapsed_s=5, observation_id="obs-start",
        feature_action={"keys": ["r"]}, feature_attempt_id="attempt-1",
        previous_execution_status=None,
        recognition=start_restart.LifecycleRecognition("restart", "GAME OVER"))
    assert started[0]["phase"] == "opportunity_started"
    complete = monitor.observe(_image((25, 20, 20)), elapsed_s=7,
        observation_id="obs-active", feature_action=None,
        previous_execution_status="completed",
        previous_execution_attempt_id="attempt-1",
        recognition=start_restart.LifecycleRecognition("active", "SCORE 4"))
    assert not any(event["phase"] == "opportunity_evaluated" for event in complete)
    complete = monitor.observe(_image((30, 20, 20)), elapsed_s=8,
        observation_id="obs-active-confirmed", feature_action=None,
        recognition=start_restart.LifecycleRecognition("active", "SCORE 5"))
    outcome = next(event for event in complete if event["phase"] == "opportunity_evaluated")
    assert outcome["success"] is True
    assert outcome["duration_s"] == 3
    assert outcome["attempts"][0]["physical_execution_status"] == "completed"
    assert (tmp_path / "obs-start.png").is_file()
    assert (tmp_path / "obs-active.png").is_file()
    assert (tmp_path / "obs-active-confirmed.png").is_file()


def test_v2_reuses_ppocr_result_for_evaluation_without_a_second_pass(monkeypatch):
    from types import SimpleNamespace
    import numpy as np
    from agents._gcastarter import start_restart
    from agents._gcastarter.agent import GcaStarterGameplayPolicy
    from agents._gcastarter.strategic_scripts import ScriptLibrary, ScriptPriorityQueue

    image = _image()
    recognition = start_restart.LifecycleRecognition("start", "PRESS SPACE TO START",
        start_key="Space")
    policy = GcaStarterGameplayPolicy({"gcastarter_cpu_only": True})
    policy._start_restart = start_restart.StartRestart(asynchronous_ocr=False)
    policy._start_restart_eval = start_restart.StartRestartEvaluationMonitor()
    policy._context = SimpleNamespace(game=SimpleNamespace(
        player=SimpleNamespace(controls=SimpleNamespace(allowed_keys=("Space",),
            lifecycle_keys=(), start_keys=("Space",), restart_keys=(), allow_mouse=False),
            context=SimpleNamespace(control_notes="")), game_rules="", description=""))
    policy._allowed_keys = {"Space"}
    policy._allow_mouse = False
    policy._viewport = (96, 60)
    policy._script_library = ScriptLibrary(allowed_keys={"Space"}, allow_mouse=False)
    policy._script_queue = ScriptPriorityQueue()
    policy._lifecycle_scripts = {"start": [], "restart": []}
    policy._lifecycle_script_ids = set()
    policy._lifecycle_state = "unknown"
    policy._lifecycle_recovery = None
    policy.explorer = SimpleNamespace(arm=None, reset_score_baseline=lambda **_kwargs: None,
        last_cumulative_score=None, take_score_debug_events=lambda: [])
    policy._score_context_generation = 0
    policy._score_source_lock = __import__("threading").Lock()
    policy._score_source_generations = {}
    policy._indicator_source_generations = {}
    policy._pending_score_results = __import__("queue").SimpleQueue()
    policy._pending_indicator_results = __import__("queue").SimpleQueue()
    policy._pending_gameplay_text_results = __import__("queue").SimpleQueue()
    policy._indicator_baselines = {}
    policy._emit_score_debug_events = lambda *_args: None
    policy._emit_v2_debug_event = lambda *_args: None
    observation = SimpleNamespace(image_bytes=image, screenshot_path=None,
        public_info={"fps": 20}, t=0.2, observation_id="ocr-reuse-observation")
    policy._fresh_v2_lifecycle_evidence = lambda *_args: {
        "lifecycle": {"state": "start", "text": recognition.text,
            "start_key": "Space"},
        "source_observation_id": observation.observation_id,
        "source_image_bytes": image}

    handled, action = policy._lifecycle_decision(observation,
        np.zeros((60, 96), dtype=np.uint8), None, "unverified")

    assert handled
    assert action is not None
    assert policy._start_restart_eval.pending is not None
    assert len(policy._start_restart_eval.pending["attempts"]) == 1


def test_eval_monitor_marks_timeout_and_counts_false_activation():
    from agents._gcastarter import start_restart

    recognition = start_restart.LifecycleRecognition("restart", "TRY AGAIN")
    monitor = start_restart.StartRestartEvaluationMonitor(5)
    monitor.observe(_image(), elapsed_s=1, observation_id="r0",
        feature_action={"keys": ["r"]}, previous_execution_status=None,
        recognition=recognition)
    timeout = monitor.finish(elapsed_s=12)
    assert timeout["success"] is False
    assert timeout["reason"] == "duration_expired"

    false_event = monitor.observe(_image(), elapsed_s=13, observation_id="active0",
        feature_action={"keys": ["r"]}, previous_execution_status="completed",
        recognition=start_restart.LifecycleRecognition("active", "SCORE 5"))
    assert monitor.false_activations == 0
    false_event = monitor.observe(_image((25, 25, 25)), elapsed_s=14,
        observation_id="active1", feature_action={"keys": ["r"]},
        previous_execution_status="completed",
        recognition=start_restart.LifecycleRecognition("active", "SCORE 5"))
    assert monitor.false_activations == 1
    assert any(event["phase"] == "false_activation" for event in false_event)


def test_start_and_restart_causes_share_the_five_opportunity_limit():
    from agents._gcastarter import start_restart

    states = ("start", "active", "active", "restart", "active", "active",
        "start", "active", "active", "restart", "active", "active",
        "start", "active", "active")
    monitor = start_restart.StartRestartEvaluationMonitor(5)
    current_attempt = None
    for index in range(15):
        state = states[index]
        action = ({"keys": ["Space"]} if state in {"start", "restart"} else None)
        attempt_id = f"attempt-{index}" if action else None
        monitor.observe(_image(), elapsed_s=index, observation_id=f"obs-{index}",
            feature_action=action, feature_attempt_id=attempt_id,
            previous_execution_status="completed" if state == "active" and current_attempt else None,
            previous_execution_attempt_id=current_attempt,
            recognition=start_restart.LifecycleRecognition(state,
                "GAME OVER" if state in {"start", "restart"} else "SCORE 4"))
        if action:
            current_attempt = attempt_id
        elif state == "active" and current_attempt:
            current_attempt = None
    assert monitor.complete
    assert [item["kind"] for item in monitor.opportunities] == [
        "start", "restart", "start", "restart", "start"]
    assert all(item["success"] for item in monitor.opportunities)


def test_start_restart_summary_uses_all_completed_opportunity_outcomes():
    from gca.gga_official_benchmark import (render_start_restart_evaluation_report,
        summarize_start_restart_evaluation)

    events = [
        {"event_type": "gcastarter.start_restart_eval", "payload": {
            "phase": "opportunity_evaluated", "success": True, "duration_s": 2}},
        {"event_type": "gcastarter.start_restart_eval", "payload": {
            "phase": "opportunity_evaluated", "success": False, "duration_s": 4}},
        {"event_type": "gcastarter.start_restart_eval", "payload": {
            "phase": "false_activation"}},
    ]
    summary = summarize_start_restart_evaluation(events, duration_s=30)
    assert summary["evaluated_opportunities"] == 2
    assert summary["success_rate"] == .5
    assert summary["mean_recovery_duration_s"] == 3
    assert summary["p95_recovery_duration_s"] == 4
    assert summary["false_recovery_activations"] == 1
    report = render_start_restart_evaluation_report([{"game_id": "example",
        "title": "Example", "start_restart_evaluation": {**summary,
            "opportunities": [{"opportunity_id": "sr-1", "success": False,
                "duration_s": 4, "reason": "duration_expired",
                "source_screenshot_path": "screens/start.png",
                "recognition_text": "GAME OVER", "attempts": [{"action": {"keys": ["r"]}}]}]}}],
        duration_s=30)
    assert "50.0%" in report
    assert "4.00s" in report
    assert "screens/start.png" in report
    assert "duration_expired" in report
    assert '"keys":["r"]' in report


def test_start_restart_summary_counts_unclosed_recovery_as_unverified_failure():
    from gca.gga_official_benchmark import summarize_start_restart_evaluation

    summary = summarize_start_restart_evaluation([{
        "event_type": "gcastarter.start_restart_eval",
        "payload": {"phase": "opportunity_started", "opportunity_id": "sr-1",
            "kind": "start", "started_at_s": 4.0, "attempts": []}},
    ], duration_s=60)
    assert summary["evaluated_opportunities"] == 1
    assert summary["successes"] == 0
    assert summary["success_rate"] == 0
    assert summary["opportunities"][0]["reason"] == "episode ended before recovery was verified"
    assert summary["opportunities"][0]["duration_s"] == 56


def test_official_boundary_passes_evaluation_mode_to_cpu_runtime(monkeypatch, tmp_path):
    import asyncio
    from agents._gcastarter.config import (DebugSettings, EvaluationSettings,
        GcaStarterV2Config, ScriptExecutionSettings)
    import gca.gga_official_benchmark as benchmark

    observed = {}
    monkeypatch.setattr(benchmark, "run_official_gga_benchmark",
        lambda **kwargs: observed.update(kwargs) or 0)
    config = GcaStarterV2Config(
        evaluation=EvaluationSettings(("asteroid_capitalist",), 30, 1, 67,
            "V2.4.0-GCA-Starter", "eval-run", tmp_path,
            eval_start_restart=True, start_restart_opportunity_limit=5),
        strategic_model=None, strategic_prompt=None,
        script_execution=ScriptExecutionSettings(), debug=DebugSettings(False))

    assert asyncio.run(benchmark.run_gcastarter_v2_benchmark(config)) == 0
    assert observed["config"]["evaluation_mode"] == "start_restart"
    assert observed["agent_config"]["gcastarter_cpu_only"] is True
    assert observed["agent_config"]["gcastarter_eval_start_restart"] is True
    assert observed["agent_config"]["gcastarter_eval_start_restart_limit"] == 5
    assert observed["config"]["strategic_model"] is None
    assert observed["config"]["strategic_prompt"] is None


def test_runner_stops_when_limit_event_is_present_but_not_for_other_events():
    from gca.gga_official_benchmark import start_restart_eval_limit_reached

    assert not start_restart_eval_limit_reached([{"event_type": "gcastarter.start_restart_eval",
        "payload": {"phase": "opportunity_evaluated"}}])
    assert start_restart_eval_limit_reached([{"event_type": "gcastarter.start_restart_eval",
        "payload": {"phase": "evaluation_complete", "evaluated_opportunities": 5}}])


def test_eval_start_restart_cli_forces_cpu_and_uses_standard_game_selection(
        monkeypatch, tmp_path, capsys):
    import asyncio
    from pathlib import Path
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    observed = {}
    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(config, *, game_started=None):
        observed["evaluation"] = config.evaluation
        observed["strategic_model"] = config.strategic_model
        observed["strategic_prompt"] = config.strategic_prompt
        output = Path(config.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "start_restart_eval.md").write_text("# Start_Restart evaluation\n")
        return 0

    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main(["--eval-start-restart", "--duration", "30",
        "--reasoning", "off"]) == 0
    evaluation = observed["evaluation"]
    assert evaluation.game_ids == tuple(OFFICIAL_GAME_ORDER)
    assert evaluation.duration_s == 30
    assert evaluation.eval_start_restart is True
    assert evaluation.start_restart_opportunity_limit == 5
    assert observed["strategic_model"] is None
    assert observed["strategic_prompt"] is None
    assert "Start_Restart evaluation" in capsys.readouterr().out
