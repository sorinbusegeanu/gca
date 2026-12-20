import json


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


def test_debug_writer_correlates_inference_with_saved_screenshot(tmp_path):
    import base64
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    image = b"debug-screenshot"
    data_url = "data:image/jpeg;base64," + base64.b64encode(image).decode()
    writer = AsyncDebugDumpWriter(tmp_path, episode_id="episode-1")
    writer.submit_event("observation.captured", {"capture_t": 1.25},
        elapsed_s=1.25, observation_id="obs-1", screenshot_bytes=image)
    writer.submit({"image": data_url}, {"raw": "answer"}, metadata={
        "episode_id": "episode-1", "observation_id": "obs-1", "request_id": "req-1",
        "elapsed_s": 1.25, "request_started_monotonic": 5.0,
        "response_arrived_monotonic": 5.2, "request_type": "gameplay",
        "status": "valid", "parsed": True})
    writer.close()

    events = [json.loads(line) for line in (tmp_path / "events.jsonl").read_text().splitlines()]
    assert [event["event_type"] for event in events] == [
        "observation.captured", "vlm.request", "vlm.response"]
    assert events[1]["request_id"] == "req-1"
    assert events[1]["episode_id"] == "episode-1"
    assert (tmp_path / "screenshots/obs-1.jpg").read_bytes() == image
    prompt = json.loads((tmp_path / "prompt_000001.json").read_text())
    assert prompt["image"]["type"] == "image_ref"


def test_offline_analyzer_classifies_responses_and_reward_attribution(tmp_path):
    from tools.gcastarter_analysis import analyze_events

    events = [
        {"event_type": "vlm.request", "request_id": "r1", "elapsed_s": 1,
         "payload": {"prompt_ref": "prompt_1.json"}},
        {"event_type": "vlm.response", "request_id": "r1", "elapsed_s": 2,
         "payload": {"response_ref": "answer_1.json", "status": "valid", "parsed": True}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 3,
         "payload": {"execution_id": "a1", "controller_id": "gamescaling", "state": "completed"}},
        {"event_type": "evaluator.score", "elapsed_gameplay_s": 1,
         "payload": {"current_score": 0}},
        {"event_type": "evaluator.score", "elapsed_gameplay_s": 4,
         "payload": {"current_score": 10}},
        {"event_type": "action.execution_feedback", "elapsed_gameplay_s": 3.5,
         "payload": {"execution_id": "a2", "controller_id": "gcastarter_cpu", "state": "completed"}},
    ]
    report = analyze_events(events, tmp_path)
    assert report["vlm_response_quality"]["counts"]["valid"] == 1
    assert report["gameplay_contribution"]["positive_reward_frequency"] == 1
    assert len(report["gameplay_contribution"]["ambiguous_attribution"]) == 1


def test_debug_publisher_keeps_raw_files_local_and_publishes_only_markdown(tmp_path, monkeypatch):
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    output = tmp_path / "data" / "run"
    episode = output / "episodes" / "run" / "game"
    episode.mkdir(parents=True)
    (episode / "trace.jsonl").write_text(json.dumps({
        "event_type": "evaluator.score", "event_id": "ev-1", "game_id": "game",
        "episode_id": "ep-1", "elapsed_gameplay_s": 3.0,
        "payload": {"score": 12}}) + "\n", encoding="utf-8")
    dump = output / "gcastarter_debug" / "run_game"
    dump.mkdir(parents=True)
    (dump / "prompt_000001.json").write_text('{"messages":[]}', encoding="utf-8")

    runner._publish_debug_artifacts(output, "run-id", ["score line"])

    events = (dump / "events.jsonl").read_text(encoding="utf-8")
    assert '"event_type":"evaluator.score"' in events
    mirror = tmp_path / "abti" / "run-id"
    assert (dump / "prompt_000001.json").is_file()
    assert not (mirror / "gcastarter_debug").exists()
    assert sorted(path.name for path in mirror.iterdir()) == ["sysout.md"]


def test_debug_event_import_matches_game_id_with_display_title_suffix(tmp_path):
    import tools.gcastarter as runner

    output = tmp_path / "run"
    trace = output / "episodes" / "episode"
    trace.mkdir(parents=True)
    (trace / "trace.jsonl").write_text("\n".join(json.dumps(event) for event in [
        {"event_type": "action.execution", "event_id": "exec-1",
         "game_id": "asteroid_capitalist", "episode_id": "ep-1",
         "elapsed_gameplay_s": 1.0, "payload": {"execution_id": "exec-1"}},
        {"event_type": "action.execution_feedback", "event_id": "feedback-1",
         "game_id": "asteroid_capitalist", "episode_id": "ep-1",
         "elapsed_gameplay_s": 1.2, "payload": {"execution_id": "exec-1",
         "actual_input": True}},
    ]) + "\n", encoding="utf-8")
    dump_root = output / "gcastarter_debug"
    episode_dump = dump_root / "run_r01_asteroid_capitalist_Asteroid Capitalist"
    episode_dump.mkdir(parents=True)

    runner._import_debug_trace_events(output, dump_root)

    imported = [json.loads(line) for line in
        (episode_dump / "events.jsonl").read_text().splitlines()]
    assert [event["event_type"] for event in imported] == [
        "action.execution", "action.execution_feedback"]


def test_debug_event_import_isolated_by_run_and_episode(tmp_path):
    import tools.gcastarter as runner

    output = tmp_path / "run"
    trace_root = output / "episodes"
    trace_root.mkdir(parents=True)
    trace_rows = []
    dump_root = output / "gcastarter_debug"
    for repetition in ("r01", "r02"):
        run_id = f"run_{repetition}_asteroid_capitalist"
        episode_id = f"episode-{repetition}"
        trace_rows.append({"event_type": "evaluator.score", "event_id": f"{repetition}-score",
            "game_id": "asteroid_capitalist", "run_id": run_id, "episode_id": episode_id,
            "elapsed_gameplay_s": 1.0, "payload": {"score": repetition}})
        episode_dump = dump_root / f"{run_id}_asteroid_capitalist_Asteroid Capitalist"
        episode_dump.mkdir(parents=True)
        (episode_dump / "events.jsonl").write_text(json.dumps({
            "event_id": f"{repetition}-debug", "episode_id": episode_id,
            "event_type": "debug.started"}) + "\n", encoding="utf-8")
    (trace_root / "trace.jsonl").write_text(
        "\n".join(json.dumps(event) for event in trace_rows) + "\n", encoding="utf-8")

    runner._import_debug_trace_events(output, dump_root)

    for repetition in ("r01", "r02"):
        episode_dump = next(dump_root.glob(f"run_{repetition}_asteroid_capitalist*"))
        imported = [json.loads(line) for line in
            (episode_dump / "events.jsonl").read_text(encoding="utf-8").splitlines()]
        assert {event["episode_id"] for event in imported} == {f"episode-{repetition}"}


def test_gcastarter_cli_debug_is_opt_in():
    from tools.gcastarter import _argument_parser

    assert not _argument_parser().parse_args([]).debug
    assert _argument_parser().parse_args(["--debug"]).debug


def test_generated_run_id_uses_compact_version_timestamp_and_agent_name():
    from datetime import datetime, timezone
    from tools.gcastarter import _make_run_id

    stamp = datetime(2026, 12, 19, 6, 18, 47, tzinfo=timezone.utc)

    assert _make_run_id(stamp) == "v2040-20261219_061847-gcastarter"


def test_debug_artifacts_include_raw_dumps_locally_and_only_summary_markdown_in_abti(tmp_path, monkeypatch):
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    output = tmp_path / "data" / "run"
    dump = output / "gcastarter_debug" / "game"
    dump.mkdir(parents=True)
    (dump / "prompt_000001.json").write_text('{"messages":[]}', encoding="utf-8")
    (dump / "answer_000001.json").write_text('{"choices":[]}', encoding="utf-8")
    (output / "summary.md").write_text("# Run summary\n", encoding="utf-8")
    (output / "results.md").write_text("# Evaluation results\n", encoding="utf-8")
    runner._publish_debug_artifacts(output, "run-id", ["score line", "aggregate"])

    assert (output / "gcastarter_debug/game/prompt_000001.json").is_file()
    assert (output / "gcastarter_debug/game/answer_000001.json").is_file()
    assert (output / "sysout.md").read_text() == "score line\naggregate\n"
    mirror = tmp_path / "abti" / "run-id"
    assert (mirror / "sysout.md").read_text() == "score line\naggregate\n"
    assert (mirror / "summary.md").read_text() == "# Run summary\n"
    assert (mirror / "results.md").read_text() == "# Evaluation results\n"
    assert not (mirror / "gcastarter_debug").exists()
    assert sorted(path.name for path in mirror.iterdir()) == ["results.md", "summary.md", "sysout.md"]


def test_debug_publisher_copies_postmortem_summary_to_abti(tmp_path, monkeypatch):
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    output = tmp_path / "data" / "run"
    postmortem = output / "postmortem" / "postmortem.md"
    postmortem.parent.mkdir(parents=True)
    postmortem.write_text("# Gameplay post-mortem\n", encoding="utf-8")
    consolidation = postmortem.parent / "script_consolidation.md"
    consolidation.write_text("# Script Consolidation\n", encoding="utf-8")
    (output / "results.md").write_text("# Evaluation results\n", encoding="utf-8")

    runner._publish_debug_artifacts(output, "run-id", ["evaluation complete"])

    mirror = tmp_path / "abti" / "run-id"
    assert (mirror / "postmortem.md").read_text() == "# Gameplay post-mortem\n"
    assert (mirror / "script_consolidation.md").read_text() == "# Script Consolidation\n"
    assert (mirror / "results.md").read_text() == "# Evaluation results\n"
    assert (mirror / "sysout.md").is_file()


def test_debug_cli_enables_policy_capture_and_writes_sysout(tmp_path, monkeypatch):
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args):
        assert args.gcastarter_debug is True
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
    run_dir = next((tmp_path / "data/experiments/GCA-Starter/V2.0.40").iterdir())
    sysout = (run_dir / "sysout.md").read_text()
    assert "starting " in sysout
    assert f"overall normalized score=0.000000" in sysout
    assert "postmortem_analysis=" not in sysout
    assert "script_consolidation=" not in sysout

