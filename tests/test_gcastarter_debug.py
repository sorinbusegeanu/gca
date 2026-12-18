import json
import re


def test_debug_dump_writes_prompt_and_answer_as_raw_json(tmp_path):
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    writer = AsyncDebugDumpWriter(tmp_path)
    prompt = {"messages": [{"role": "user", "content": "screen"}]}
    answer = {"choices": [{"message": {"content": "move"}}]}
    writer.submit(prompt, answer)
    writer.close()

    assert json.loads((tmp_path / "prompt_000001.json").read_text()) == prompt
    assert json.loads((tmp_path / "answer_000001.json").read_text()) == answer


def test_debug_writer_flushes_queued_calls_on_close(tmp_path):
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    writer = AsyncDebugDumpWriter(tmp_path)
    for index in range(20):
        writer.submit({"prompt": index}, {"answer": index})
    writer.close()

    assert len(list(tmp_path.glob("prompt_*.json"))) == 20
    assert len(list(tmp_path.glob("answer_*.json"))) == 20


def test_debug_writer_records_correlated_event_and_stores_observation_image_once(tmp_path):
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    image = b"fake-image-bytes"
    import base64
    import hashlib
    data_url = "data:image/jpeg;base64," + base64.b64encode(image).decode()
    writer = AsyncDebugDumpWriter(tmp_path, episode_id="episode-1")
    writer.submit_event("observation.captured", {}, elapsed_s=1.25,
        observation_id="obs-1", screenshot_bytes=image)
    writer.submit({"messages": [{"content": data_url}]}, {"text": "ok"}, metadata={
        "episode_id": "episode-1", "observation_id": "obs-1", "request_id": "req-1",
        "elapsed_s": 1.25, "request_started_monotonic": 5.0,
        "response_arrived_monotonic": 5.2, "request_type": "gameplay",
        "status": "valid", "parsed": True})
    writer.close()

    events = [json.loads(line) for line in (tmp_path / "events.jsonl").read_text().splitlines()]
    assert events[0]["episode_id"] == "episode-1"
    assert events[0]["observation_id"] == "obs-1"
    assert events[1]["request_id"] == "req-1"
    assert events[1]["event_type"] == "vlm.request"
    assert events[2]["event_type"] == "vlm.response"
    prompt = json.loads((tmp_path / "prompt_000001.json").read_text())
    assert prompt["messages"][0]["content"]["asset"] == "screenshots/obs-1.jpg"
    assert (tmp_path / "screenshots/obs-1.jpg").read_bytes() == image
    assert json.loads((tmp_path / "manifest.json").read_text())["screenshot_count"] == 1
    assert not (tmp_path / "screenshots/assets" /
        f"{hashlib.sha256(image).hexdigest()}.jpg").exists()


def test_offline_analyzer_classifies_responses_and_separates_ambiguous_rewards(tmp_path):
    from tools.gcastarter_analysis import analyze_events

    events = [
        {"event_type": "vlm.request", "request_id": "r1", "observation_id": "o1",
         "elapsed_s": 1, "payload": {"prompt_ref": "prompt_1.json"}},
        {"event_type": "vlm.response", "request_id": "r1", "observation_id": "o1",
         "elapsed_s": 2, "payload": {"response_ref": "answer_1.json", "status": "valid",
             "parsed": True}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 3,
         "correlations": {"execution_id": "a1"}, "payload": {"execution_id": "a1",
             "controller_id": "gamescaling", "state": "completed"}},
        {"event_type": "evaluator.score", "elapsed_gameplay_s": 1,
         "payload": {"current_score": 0}},
        {"event_type": "evaluator.score", "elapsed_gameplay_s": 4,
         "payload": {"current_score": 10}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 3.5,
         "payload": {"execution_id": "a2", "controller_id": "gcastarter_cpu",
             "state": "completed"}},
    ]
    report = analyze_events(events, tmp_path)
    assert report["vlm_response_quality"]["counts"]["valid"] == 1
    assert report["gameplay_contribution"]["positive_reward_frequency"] == 1
    assert len(report["gameplay_contribution"]["ambiguous_attribution"]) == 1


def test_debug_publisher_imports_confirmed_actions_and_evaluator_events(tmp_path):
    import tools.gcastarter as runner

    output = tmp_path / "run"
    debug_game = output / "gcastarter_debug" / "run_game"
    debug_game.mkdir(parents=True)
    (debug_game / "events.jsonl").write_text(json.dumps({
        "event_type": "action.proposed", "event_id": "proposal", "action_id": "proposal-1",
        "observation_id": "episode:7"}) + "\n")
    episode = output / "episodes" / "episode"
    episode.mkdir(parents=True)
    events = [
        {"event_id": "exec", "event_type": "action.execution_feedback",
         "game_id": "game", "episode_id": "episode", "elapsed_gameplay_s": 2.0,
         "timestamp_monotonic": 10.0,
         "correlations": {"execution_id": "exec-1"},
         "payload": {"execution_id": "exec-1", "pre_action_observation_id": "episode:7",
             "controller_id": "gamescaling", "state": "completed"}},
        {"event_id": "score", "event_type": "evaluator.score", "game_id": "game",
         "episode_id": "episode", "elapsed_gameplay_s": 3.0,
         "timestamp_monotonic": 11.0, "payload": {"current_score": 50}},
    ]
    (episode / "trace.jsonl").write_text("".join(json.dumps(row) + "\n" for row in events))

    runner._import_debug_trace_events(output, output / "gcastarter_debug")
    imported = [json.loads(line) for line in
        (debug_game / "events.jsonl").read_text().splitlines()]
    execution = next(row for row in imported if row["event_type"] == "action.execution_feedback")
    score = next(row for row in imported if row["event_type"] == "evaluator.score")
    assert execution["action_id"] == "exec-1"
    assert execution["payload"]["proposed_action_id"] == "proposal-1"
    assert score["elapsed_s"] == 3.0
    assert score["payload"]["current_score"] == 50


def test_gcastarter_cli_debug_is_opt_in():
    from tools.gcastarter import _argument_parser

    assert not _argument_parser().parse_args([]).debug
    assert _argument_parser().parse_args(["--debug"]).debug


def test_debug_artifacts_copy_raw_directory_and_stdout_to_abti_mirror(tmp_path, monkeypatch):
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    output = tmp_path / "data" / "run"
    dump = output / "gcastarter_debug" / "game"
    dump.mkdir(parents=True)
    (dump / "prompt_000001.json").write_text('{"messages":[]}', encoding="utf-8")
    (dump / "answer_000001.json").write_text('{"choices":[]}', encoding="utf-8")
    runner._publish_debug_artifacts(output, "run-id", ["score line", "aggregate"])

    assert not (output / "gcastarter_debug.zip").exists()
    assert (output / "gcastarter_debug/game/prompt_000001.json").is_file()
    assert (output / "gcastarter_debug/game/answer_000001.json").is_file()
    assert (output / "sysout.md").read_text() == "score line\naggregate\n"
    mirror = tmp_path / "abti" / f"run-id--{runner.BENCHMARK_VERSION}"
    assert (mirror / "gcastarter_debug/game/prompt_000001.json").is_file()
    assert (mirror / "gcastarter_debug/game/answer_000001.json").is_file()
    assert not (mirror / "gcastarter_debug.zip").exists()
    assert (mirror / "sysout.md").read_text() == "score line\naggregate\n"


def test_debug_cli_enables_policy_capture_and_writes_sysout(tmp_path, monkeypatch):
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args):
        assert args.gcastarter_debug is True
        assert re.fullmatch(r"gcastarter-\d{8}_\d{6}", args.run_id)
        for game in OFFICIAL_GAME_ORDER:
            args.gcastarter_game_started_callback(game)
        output = __import__("pathlib").Path(args.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.0,
            "runs": [{"games": [{"game_id": game, "raw_score": 0,
                "normalized_score": 0.0, "status": "complete",
                "model_response_latency_s": []} for game in OFFICIAL_GAME_ORDER]}]}))
        return 0

    import json
    monkeypatch.setattr(runner, "run_gga_benchmark", fake_benchmark)
    assert runner.main(["--debug"]) == 0
    run_dir = next((tmp_path / "data/experiments/GCA-Starter/V1.4.8").iterdir())
    sysout = (run_dir / "sysout.md").read_text()
    assert "version=V1.4.8" in sysout.splitlines()
    assert "starting " in sysout
    assert f"overall normalized score=0.000000" in sysout

