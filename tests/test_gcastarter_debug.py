import json

import pytest


def test_debug_dump_writes_prompt_and_answer_as_raw_json(tmp_path):
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    writer = AsyncDebugDumpWriter(tmp_path)
    prompt = {"messages": [{"role": "user", "content": "screen"}]}
    answer = {"choices": [{"message": {"content": "move"}}]}
    writer.submit(prompt, answer)
    writer.close()

    assert json.loads((tmp_path / "prompt_000001.json").read_text()) == prompt
    assert json.loads((tmp_path / "answer_000001.json").read_text()) == answer


def test_postmortem_duration_uses_gameplay_events_not_late_teardown_events():
    from tools.gga_postmortem import episode_gameplay_duration

    events = [
        {"event_type": "observation.available", "elapsed_gameplay_s": 299.8},
        {"event_type": "evaluator.score", "elapsed_gameplay_s": 300.0},
        {"event_type": "action.execution", "elapsed_gameplay_s": 300.2},
        {"event_type": "runtime.input_cleanup", "elapsed_gameplay_s": 453.5},
    ]

    assert episode_gameplay_duration(events) == 300.0


def test_debug_writer_flushes_queued_calls_on_close(tmp_path):
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    writer = AsyncDebugDumpWriter(tmp_path)
    for index in range(20):
        writer.submit({"prompt": index}, {"answer": index})
    writer.close()

    assert len(list(tmp_path.glob("prompt_*.json"))) == 20
    assert len(list(tmp_path.glob("answer_*.json"))) == 20


def test_debug_writer_reports_queue_backlog_and_processing_duration(tmp_path):
    from agents._gcastarter.debug_dump import AsyncDebugDumpWriter

    writer = AsyncDebugDumpWriter(tmp_path, episode_id="ep")
    writer.submit_event("debug.sample", {"value": 1}, episode_id="ep")
    writer.close()

    stats = writer.performance_stats()
    assert stats["queue_backlog"] == 0
    assert stats["processing_duration_s"] >= 0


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
        "status": "valid", "parsed": True, "attached_image_count": 1,
        "prompt_text_tokens": 124, "request_summary": "Prompt 124tok + 1 img"})
    writer.close()

    events = [json.loads(line) for line in (tmp_path / "events.jsonl").read_text().splitlines()]
    assert [event["event_type"] for event in events] == [
        "observation.captured", "vlm.request", "vlm.response"]
    assert events[1]["request_id"] == "req-1"
    assert events[1]["episode_id"] == "episode-1"
    assert events[1]["payload"]["attached_image_count"] == 1
    assert events[1]["payload"]["prompt_text_tokens"] == 124
    assert events[1]["payload"]["request_summary"] == "Prompt 124tok + 1 img"
    assert (tmp_path / "screenshots/obs-1.jpg").read_bytes() == image
    prompt = json.loads((tmp_path / "prompt_000001.json").read_text())
    assert prompt["image"]["type"] == "image_ref"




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

    runner._publish_run_artifacts(output, "run-id", ["score line"], include_debug_evidence=True)

    events = (dump / "events.jsonl").read_text(encoding="utf-8")
    assert '"event_type":"evaluator.score"' in events
    mirror = tmp_path / "abti" / "run-id"
    assert (dump / "prompt_000001.json").is_file()
    assert not (mirror / "gcastarter_debug").exists()
    assert sorted(path.name for path in mirror.iterdir()) == ["ppocrv5_shadow.md", "sysout.md"]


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


def test_gcastarter_cli_debug_is_opt_in_and_tesseract_comparison_is_removed():
    from tools.gcastarter import _argument_parser

    assert not _argument_parser().parse_args([]).debug
    assert _argument_parser().parse_args(["--debug"]).debug
    with pytest.raises(SystemExit):
        _argument_parser().parse_args(["--debug", "--ocr-comparison"])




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
    runner._publish_run_artifacts(output, "run-id", ["score line", "aggregate"], include_debug_evidence=True)

    assert (output / "gcastarter_debug/game/prompt_000001.json").is_file()
    assert (output / "gcastarter_debug/game/answer_000001.json").is_file()
    assert (output / "sysout.md").read_text() == "score line\naggregate\n"
    mirror = tmp_path / "abti" / "run-id"
    assert (mirror / "sysout.md").read_text() == "score line\naggregate\n"
    assert (mirror / "summary.md").read_text() == "# Run summary\n"
    assert (mirror / "results.md").read_text() == "# Evaluation results\n"
    assert not (mirror / "gcastarter_debug").exists()
    assert sorted(path.name for path in mirror.iterdir()) == [
        "ppocrv5_shadow.md", "results.md", "summary.md", "sysout.md"]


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

    runner._publish_run_artifacts(output, "run-id", ["evaluation complete"], include_debug_evidence=True)

    mirror = tmp_path / "abti" / "run-id"
    assert (mirror / "postmortem.md").read_text() == "# Gameplay post-mortem\n"
    assert (mirror / "script_consolidation.md").read_text() == "# Script Consolidation\n"
    assert (mirror / "results.md").read_text() == "# Evaluation results\n"
    assert (mirror / "sysout.md").is_file()
    assert (mirror / "ppocrv5_shadow.md").is_file()


def test_run_publisher_copies_summaries_without_debug_evidence(tmp_path, monkeypatch):
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    output = tmp_path / "data" / "run"
    postmortem = output / "postmortem" / "postmortem.md"
    postmortem.parent.mkdir(parents=True)
    postmortem.write_text("# Gameplay post-mortem\n", encoding="utf-8")
    (output / "results.md").write_text("# Results\n", encoding="utf-8")
    dump = output / "gcastarter_debug" / "episode"
    dump.mkdir(parents=True)
    (dump / "events.jsonl").write_text('{"event_type":"example"}\n', encoding="utf-8")

    runner._publish_run_artifacts(output, "run-id", ["evaluation complete"])

    mirror = tmp_path / "abti" / "run-id"
    assert (mirror / "results.md").read_text() == "# Results\n"
    assert (mirror / "postmortem.md").read_text() == "# Gameplay post-mortem\n"
    assert (mirror / "sysout.md").read_text() == "evaluation complete\n"
    assert "ppocrv5_shadow.md" not in {path.name for path in mirror.iterdir()}
    assert (dump / "events.jsonl").read_text() == '{"event_type":"example"}\n'


def test_ppocr_shadow_report_uses_correlated_events_for_coverage_and_latency(tmp_path):
    import json
    from tools.gcastarter import _write_ppocr_shadow_report

    events = tmp_path / "gcastarter_debug" / "run_game" / "events.jsonl"
    events.parent.mkdir(parents=True)
    rows = [
        {"event_type": "observation.captured", "episode_id": "ep", "observation_id": "ep:1"},
        {"event_type": "observation.captured", "episode_id": "ep", "observation_id": "ep:2"},
        {"event_type": "gcastarter.ppocrv5", "episode_id": "ep", "observation_id": "ep:1",
         "payload": {"status": "complete", "latency_ms": {"total": 120}}},
        {"event_type": "gcastarter.ppocrv5", "episode_id": "ep", "observation_id": "ep:2",
         "payload": {"status": "error", "latency_ms": {"total": 20}}},
        {"event_type": "gcastarter.ocr_comparison_summary", "episode_id": "ep",
         "payload": {"paired_observations": 2, "exact_text_agreement_pct": 50.0,
             "mean_character_similarity_pct": 75.0,
             "nonempty_transcript_pct": {"tesseract": 100.0, "ppocr": 50.0},
             "recognized_token_counts": {"tesseract": 8, "ppocr": 5},
             "ppocr_region_count": 3,
             "comparison_attempts": {"eligible_observations": 4,
                 "submitted_observations": 2, "skipped_busy": 2,
                 "comparison_errors": 0},
             "latency_ms": {"tesseract": {"p50": 20.0, "p95": 40.0},
                 "ppocr": {"p50": 90.0, "p95": 120.0}},
             "hypothetical_lifecycle_decision_counts": {
                 "tesseract_only": 1, "ppocr_only": 0,
                 "agree": 1, "conflict": 0,
                 "tesseract_changed_combined_state": 0,
                 "ppocr_changed_combined_state": 0}}},
        {"event_type": "gcastarter.ocr_comparison", "episode_id": "ep",
         "observation_id": "ep:2", "payload": {"status": "comparison_error",
             "source_observation_id": "ep:2", "error": "RuntimeError: tesseract failed"}},
        {"event_type": "gcastarter.score_reward_calculated", "episode_id": "ep",
         "payload": {"current_score": 12, "applied_reward": 1,
             "attribution_status": "credited"}},
        {"event_type": "gcastarter.score_reward_calculated", "episode_id": "ep",
         "payload": {"current_score": 13, "applied_reward": 0,
             "attribution_status": "shared_ambiguous",
             "reward_allocations": [{"reward": 0.2}, {"reward": 0.2}]}},
    ]
    events.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")

    report = _write_ppocr_shadow_report(tmp_path).read_text(encoding="utf-8")

    assert "Processing coverage: 2/2 retained observations" in report
    assert "Processing errors: 1" in report
    assert "Total processing latency mean / P50 / P95: 70.0 ms / 70.0 ms / 120.0 ms" in report
    assert "Exact agreement" in report and "50.0%" in report
    assert "20.0 ms / 40.0 ms" in report and "90.0 ms / 120.0 ms" in report
    assert "PP-OCR score feedback: 2 valid readings; 3 positive reward credits" in report
    assert "Comparison errors: 1; reasons: RuntimeError: tesseract failed." in report
    assert "hypothetical combinations" in report
    assert "8 / 5" in report and "| 3 |" in report
    assert "pairing: 2/4 eligible (50.0%)" in report
    assert "skipped while Tesseract busy 2" in report
    assert "run_game/events.jsonl" not in report


def test_debug_cli_enables_policy_capture_and_writes_sysout(tmp_path, monkeypatch):
    import tools.gcastarter as runner
    from gca.gga import OFFICIAL_GAME_ORDER

    monkeypatch.setattr(runner, "ROOT", tmp_path)

    async def fake_benchmark(args, *, game_started=None):
        assert args.debug.enabled is True
        for game in OFFICIAL_GAME_ORDER:
            game_started(game)
        output = __import__("pathlib").Path(args.evaluation.output)
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.0,
            "runs": [{"games": [{"game_id": game, "raw_score": 0,
                "normalized_score": 0.0, "status": "complete",
                "model_response_latency_s": []} for game in OFFICIAL_GAME_ORDER]}]}))
        return 0

    import json
    monkeypatch.setattr(runner, "run_gcastarter_v2_benchmark", fake_benchmark)
    assert runner.main(["--debug"]) == 0
    run_dir = next((tmp_path / "data/experiments").iterdir())
    sysout = (run_dir / "sysout.md").read_text()
    assert "starting " in sysout
    assert f"overall normalized score=0.000000" in sysout
    assert "postmortem_analysis=" not in sysout
    assert "script_consolidation=" not in sysout

