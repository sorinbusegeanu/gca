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


def test_screen_history_shows_requests_with_only_their_attached_images(tmp_path):
    import base64
    from tools.gcastarter_html import render_screen_prompt_history

    image = b"standalone screenshot bytes"
    (tmp_path / "screenshots").mkdir()
    (tmp_path / "screenshots" / "obs-1.jpg").write_bytes(image)
    (tmp_path / "prompt_000001.json").write_text(json.dumps({
        "system_prompt": "System instruction", "prompt": "User asks to play",
        "images": [{"type": "image_ref", "observation_id": "episode:obs-1"}]}),
        encoding="utf-8")
    (tmp_path / "answer_000001.json").write_text(json.dumps({
        "raw_text": "raw answer", "parsed": {"action": "fire"},
        "validation": {"status": "valid"}}), encoding="utf-8")
    events = [
        {"event_type": "observation.captured", "episode_id": "episode",
         "observation_id": "episode:obs-1", "timestamp_monotonic": 100.0,
         "elapsed_s": 1.0, "screenshot_ref": "screenshots/obs-1.jpg"},
        {"event_type": "gcastarter.current_game_state", "episode_id": "episode",
         "observation_id": "episode:obs-1", "timestamp_monotonic": 101.0,
         "elapsed_s": 1.0, "payload": {"score": {"value": 12,
             "source_observation_id": "episode:obs-1"}, "health_resources": [
                 {"name": "Battery", "value": 4}]}},
        {"event_type": "vlm.request", "episode_id": "episode",
         "observation_id": "episode:obs-1", "request_id": "request-1",
         "timestamp_monotonic": 105.0, "payload": {
             "request_type": "strategic_scripts", "model": "test-model",
             "prompt_ref": "prompt_000001.json", "response_ref": "answer_000001.json",
             "request_started_monotonic": 105.0, "status": "valid"}},
        {"event_type": "vlm.response", "episode_id": "episode",
         "observation_id": "episode:obs-1", "request_id": "request-1",
         "timestamp_monotonic": 106.25, "payload": {
             "response_arrived_monotonic": 106.25, "status": "valid"}},
    ]
    (tmp_path / "events.jsonl").write_text(
        "\n".join(json.dumps(event) for event in events) + "\n", encoding="utf-8")

    page = render_screen_prompt_history(tmp_path)

    encoded = base64.b64encode(image).decode("ascii")
    assert f"data:image/jpeg;base64,{encoded}" in page
    assert page.count(f"data:image/jpeg;base64,{encoded}") == 1
    assert "System instruction" in page and "User asks to play" in page
    assert "raw answer" in page and "action&quot;: &quot;fire" in page
    # Request timestamps are episode-relative: the first observation was at
    # game time 1.0 s, so monotonic 105.0 is game time 6.0 s.
    assert "00:00:06.000" in page and "00:00:07.250" in page
    assert "00:00:01.250" in page
    assert "<details" not in page
    assert ".request-screens{display:grid;grid-template-columns:1fr;" in page
    assert "LLM requests and responses" in page
    assert "Screen timeline" not in page
    assert "screen-card" not in page


def test_screen_history_resizes_attached_images_to_quarter_dimensions(tmp_path):
    import base64
    from io import BytesIO
    from PIL import Image
    from tools.gcastarter_html import render_screen_prompt_history

    screenshots = tmp_path / "screenshots"
    screenshots.mkdir()
    image_path = screenshots / "obs-1.png"
    Image.new("RGB", (80, 40), "red").save(image_path)
    (tmp_path / "prompt_000001.json").write_text(json.dumps({
        "prompt": "Inspect this screen", "images": [
            {"type": "image_ref", "observation_id": "episode:obs-1"}]}),
        encoding="utf-8")
    (tmp_path / "events.jsonl").write_text("\n".join(json.dumps(row) for row in [
        {"event_type": "observation.captured", "observation_id": "episode:obs-1",
         "timestamp_monotonic": 1.0, "screenshot_ref": "screenshots/obs-1.png"},
        {"event_type": "vlm.request", "request_id": "request-1",
         "timestamp_monotonic": 1.1, "payload": {"prompt_ref": "prompt_000001.json"}},
    ]) + "\n", encoding="utf-8")

    page = render_screen_prompt_history(tmp_path)
    encoded = page.split("data:image/png;base64,", 1)[1].split('"', 1)[0]
    with Image.open(BytesIO(base64.b64decode(encoded))) as attached:
        assert attached.size == (20, 10)


def test_screen_history_zip_contains_only_the_standalone_html_page(tmp_path):
    import zipfile
    from tools.gcastarter_html import write_history_zip

    page = tmp_path / "screen_prompt_history.html"
    page.write_text("<!doctype html><title>history</title>", encoding="utf-8")
    archive_path = write_history_zip(page, tmp_path / "game" / "screen_prompt_history.zip")

    with zipfile.ZipFile(archive_path) as archive:
        assert archive.namelist() == ["screen_prompt_history.html"]
        assert archive.read("screen_prompt_history.html").decode() == page.read_text()


def test_screen_history_renders_v4_model_events_without_legacy_vlm_records(tmp_path):
    from tools.gcastarter_html import render_screen_prompt_history

    debug_dir = tmp_path / "v4"
    (debug_dir / "screenshots").mkdir(parents=True)
    (debug_dir / "screenshots" / "one.jpg").write_bytes(b"screen")
    events = [
        {"event_type": "observation.captured", "episode_id": "ep:game",
         "observation_id": "ep:game:1", "elapsed_s": 1.0,
         "timestamp_monotonic": 100.0, "screenshot_ref": "screenshots/one.jpg"},
        {"event_type": "model.request.created", "episode_id": "ep:game",
         "elapsed_s": 2.0, "timestamp_monotonic": 101.0, "request_id": None,
         "payload": {"request_id": "v4-request-1", "request_type": "strategic_v8",
             "model": "qwen-v4", "started_at": 101.0,
             "image_index": [{"observation_id": "ep:game:1"}]}},
        {"event_type": "model.response", "episode_id": "ep:game",
         "elapsed_s": 3.0, "timestamp_monotonic": 102.0, "request_id": None,
         "payload": {"request_id": "v4-request-1", "state": "failed",
             "error": "HTTPError: 502 Server Error"}},
    ]
    (debug_dir / "events.jsonl").write_text("\n".join(json.dumps(row) for row in events),
        encoding="utf-8")

    page = render_screen_prompt_history(debug_dir)

    assert "1 LLM calls" in page
    assert "strategic_v8" in page and "qwen-v4" in page
    assert "HTTPError: 502 Server Error" in page
    assert "Prompt body was not captured in this run." in page
    assert "Attached screens (1)" in page


def test_screen_history_omits_validation_record_section(tmp_path):
    from tools.gcastarter_html import render_screen_prompt_history

    events = [
        {"event_type": "model.request.created", "request_id": "request-1",
         "timestamp_monotonic": 10.0, "payload": {
             "request_id": "request-1", "request_type": "strategic_v8",
             "started_at": 10.0}},
        {"event_type": "model.response", "request_id": "request-1",
         "timestamp_monotonic": 11.0, "payload": {
             "request_id": "request-1", "state": "completed",
             "guidance_count": 3}},
    ]
    (tmp_path / "events.jsonl").write_text(
        "\n".join(json.dumps(event) for event in events) + "\n", encoding="utf-8")

    page = render_screen_prompt_history(tmp_path)

    assert "Validation record" not in page
    assert "Strategic response accepted" not in page


def test_html_server_restarts_on_the_stable_report_directory(tmp_path, monkeypatch):
    from pathlib import Path
    from types import SimpleNamespace
    import tools.gcastarter as runner

    stopped = []
    started = []
    monkeypatch.setattr(runner, "_stop_history_http_servers",
        lambda root: stopped.append(root) or None)
    monkeypatch.setattr(runner, "_http_port_is_open", lambda _host, _port: False)
    monkeypatch.setattr(runner.urllib.request, "urlopen",
        lambda *_args, **_kwargs: _NewPage(b"new page"))
    monkeypatch.setattr(runner.subprocess, "Popen",
        lambda args, **kwargs: started.append((args, kwargs)) or SimpleNamespace(pid=4567))

    web_root = tmp_path / "stable"
    web_root.mkdir()
    url, error = runner._restart_history_http_server(web_root, b"new page")

    assert error is None
    assert url == "http://192.168.0.51:8089/screen_prompt_history.html"
    assert stopped == [web_root]
    assert started[0][0][2:5] == ["http.server", "8089", "--bind"]
    assert started[0][0][-2:] == ["--directory", str(web_root.resolve())]
    assert (web_root / "server.pid").read_text() == "4567"


def test_html_server_leaves_unmanaged_port_owner_running(tmp_path, monkeypatch):
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "_stop_history_http_servers", lambda _root: None)
    monkeypatch.setattr(runner, "_http_port_is_open", lambda _host, _port: True)
    monkeypatch.setattr(runner.subprocess, "Popen",
        lambda *_args, **_kwargs: pytest.fail("unmanaged server must not be stopped"))

    url, error = runner._restart_history_http_server(tmp_path, b"new page")

    assert url is None
    assert "owned by a server outside the GCA project" in error


class _NewPage:
    def __init__(self, content):
        self.content = content
    def __enter__(self):
        return self
    def __exit__(self, *_args):
        return False
    def read(self):
        return self.content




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
    assert sorted(path.name for path in mirror.iterdir()) == ["ppocrv5_service.md", "sysout.md"]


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


def test_gcastarter_cli_debug_is_opt_in_and_exposes_no_ocr_comparison():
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
        "ppocrv5_service.md", "results.md", "summary.md", "sysout.md"]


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
    assert (mirror / "ppocrv5_service.md").is_file()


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
    assert "ppocrv5_service.md" not in {path.name for path in mirror.iterdir()}
    assert (dump / "events.jsonl").read_text() == '{"event_type":"example"}\n'


def test_ppocr_service_report_uses_processing_and_score_events(tmp_path):
    import json
    from tools.gcastarter import _write_ppocr_service_report

    events = tmp_path / "gcastarter_debug" / "run_game" / "events.jsonl"
    events.parent.mkdir(parents=True)
    rows = [
        {"event_type": "observation.captured", "episode_id": "ep", "observation_id": "ep:1"},
        {"event_type": "observation.captured", "episode_id": "ep", "observation_id": "ep:2"},
        {"event_type": "gcastarter.ppocrv5", "episode_id": "ep", "observation_id": "ep:1",
         "payload": {"status": "complete", "latency_ms": {"total": 120}}},
        {"event_type": "gcastarter.ppocrv5", "episode_id": "ep", "observation_id": "ep:2",
         "payload": {"status": "error", "latency_ms": {"total": 20}}},
        {"event_type": "gcastarter.score_reward_calculated", "episode_id": "ep",
         "payload": {"current_score": 12, "applied_reward": 1,
             "attribution_status": "credited"}},
    ]
    events.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")

    report = _write_ppocr_service_report(tmp_path).read_text(encoding="utf-8")

    assert "Processing coverage: 1/2 retained observations" in report
    assert "Processing errors: 1" in report
    assert "Total processing latency mean / P50 / P95: 70.0 ms / 70.0 ms / 120.0 ms" in report
    assert "Score feedback: 1 valid readings; 1 positive reward credits" in report
    assert "Tesseract" not in report
    assert "comparison" not in report.casefold()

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
        debug = output / "gcastarter_debug" / "episode"
        debug.mkdir(parents=True)
        (debug / "events.jsonl").write_text(json.dumps({
            "event_type": "observation.captured", "episode_id": "episode:game",
            "observation_id": "episode:game:1", "elapsed_s": .1,
            "timestamp_monotonic": 10.0, "screenshot_ref": None}) + "\n",
            encoding="utf-8")
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.0,
            "metrics": {"model_response_latency_s": {"count": 4, "p50": 2.5,
                "p95": 4.0}},
            "runs": [{"games": [{"game_id": game, "raw_score": 0,
                "normalized_score": 0.0, "status": "complete",
                "model_response_latency_s": []} for game in OFFICIAL_GAME_ORDER]}]}))
        return 0

    import json
    monkeypatch.setattr(runner, "run_gcastarter_benchmark", fake_benchmark)
    assert runner.main(["--debug"]) == 0
    run_dir = next((tmp_path / "data/experiments").iterdir())
    sysout = (run_dir / "sysout.md").read_text()
    assert "starting " in sysout
    assert f"overall normalized score=0.000000" in sysout
    assert "Model response latency P50/P95: 2.500000 / 4.000000 s (n=4)" in sysout
    assert "postmortem_analysis=" not in sysout
    assert "script_consolidation=" not in sysout


def test_html_cli_enables_debug_and_keeps_game_zip_in_experiment_run(tmp_path, monkeypatch):
    import json
    import zipfile
    import tools.gcastarter as runner

    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(runner, "_restart_history_http_server",
        lambda _root, _page: ("http://192.168.0.51:8089/screen_prompt_history.html", None))

    async def fake_benchmark(config, *, game_started=None):
        assert config.debug.enabled is True
        game_started("Asteroid Capitalist")
        output = Path(config.evaluation.output)
        episode = output / "gcastarter_debug" / "episode-asteroid"
        (episode / "screenshots").mkdir(parents=True)
        (episode / "screenshots" / "screen.jpg").write_bytes(b"screen-image")
        (episode / "events.jsonl").write_text(json.dumps({
            "event_type": "observation.captured", "episode_id": "gga-1:asteroid_capitalist",
            "observation_id": "gga-1:asteroid_capitalist:1", "elapsed_s": 0.2,
            "timestamp_monotonic": 10.0, "screenshot_ref": "screenshots/screen.jpg"}) + "\n")
        (output / "results.json").write_text(json.dumps({"aggregate_score": 0.0,
            "runs": [{"games": [{"game_id": "asteroid_capitalist", "raw_score": 0,
                "normalized_score": 0.0, "status": "complete",
                "model_response_latency_s": []}]}]}))
        return 0

    from pathlib import Path
    monkeypatch.setattr(runner, "run_gcastarter_benchmark", fake_benchmark)

    assert runner.main(["--cpu", "--game", "asteroid_capitalist", "--html"]) == 0

    run_dir = next((tmp_path / "data" / "experiments").iterdir())
    page = run_dir / "screen_prompt_history.html"
    assert "data:image/jpeg;base64," not in page.read_text(encoding="utf-8")
    assert "Screen timeline" not in page.read_text(encoding="utf-8")
    archive_path = run_dir / "html" / "asteroid_capitalist" / "screen_prompt_history.zip"
    assert archive_path.is_file()
    assert not (tmp_path / "abti" / run_dir.name / "asteroid_capitalist" /
        "screen_prompt_history.zip").exists()
    with zipfile.ZipFile(archive_path) as archive:
        assert archive.namelist() == ["screen_prompt_history.html"]
        assert b"screen-image" not in archive.read("screen_prompt_history.html")
        assert b"data:image/jpeg;base64," not in archive.read("screen_prompt_history.html")
    sysout = (run_dir / "sysout.md").read_text(encoding="utf-8")
    assert "html_url=http://192.168.0.51:8089/screen_prompt_history.html" in sysout
    assert "html_download=" in sysout

