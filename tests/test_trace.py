import json
from pathlib import Path

from tools.trace import TraceWriter
from tools.trace.render import render_episode
from tools.trace.writer import redact_multimodal_request


def test_trace_writer_persists_ordered_events_and_reconciles(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="r1", game_id="g1", episode_id="e1",
                         capacity=64, batch_size=7)
    for index in range(80):
        writer.emit("decision", {"index": index}, critical=index in {0, 79})
    metrics = writer.close()
    rows = [json.loads(line) for line in (tmp_path / "trace.jsonl").read_text().splitlines()]
    assert metrics["events"] + metrics["dropped"] == 80
    rows.sort(key=lambda row: row["sequence"])
    assert [row["payload"]["index"] for row in rows if row["payload"]["index"] in {0, 79}] == [0, 79]
    assert all(row["event_id"] and row["timestamp_utc"] and row["timestamp_monotonic"]
               for row in rows)
    assert metrics["writer_terminated"]


def test_multimodal_request_redacts_bytes_and_preserves_image_order():
    payload = {"model": "m", "messages": [{"role": "user", "content": [
        {"type": "text", "text": "objective"},
        {"type": "image_url", "image_url": {"url": "data:image/png;base64,SECRET1"}},
        {"type": "image_url", "image_url": {"url": "data:image/png;base64,SECRET2"}},
    ]}]}
    cleaned, refs = redact_multimodal_request(json.dumps(payload))
    assert cleaned["model"] == "m"
    assert len(refs) == 2
    assert "SECRET" not in json.dumps(cleaned)
    assert [ref["content_index"] for ref in refs] == [1, 2]


def test_screenshot_archive_creates_stable_local_reference(tmp_path: Path):
    source = tmp_path / "input.png"
    source.write_bytes(b"image fixture")
    writer = TraceWriter(tmp_path / "episode", run_id="r", game_id="g", episode_id="e")
    relative = writer.archive_screenshot(source)
    assert (tmp_path / "episode" / relative).read_bytes() == b"image fixture"
    assert writer.archive_screenshot(source) == relative
    writer.close()


def test_trace_flush_makes_events_available_incrementally(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="r", game_id="g", episode_id="e")
    writer.emit("observation.available", {"step": 1})
    writer.flush()
    rows = (tmp_path / "trace.jsonl").read_text().splitlines()
    assert len(rows) == 1
    assert json.loads(rows[0])["payload"]["step"] == 1
    writer.close()


def test_automated_recorder_routes_actual_inputs_into_shared_trace(tmp_path: Path):
    from types import SimpleNamespace
    from tools.session_runner.automated import AutomatedTrajectoryRecorder

    recorder = object.__new__(AutomatedTrajectoryRecorder)
    recorder.episode_dir = tmp_path / "episode"
    recorder.inputs_path = recorder.episode_dir / "inputs.jsonl"
    recorder.states_path = recorder.episode_dir / "states.jsonl"
    recorder.video_path = recorder.episode_dir / "video.webm"
    recorder.config = SimpleNamespace(run_plan={"name": "unit"}, player_type="cpu",
                                      random_seed=7)
    recorder.game_id, recorder.episode_id = "game", "episode"
    recorder._trace_writer = None
    recorder._prepare_output_dir()
    recorder._active_action_started_s = None
    recorder._first_action_input_s = None
    recorder._raw_input_index = 0
    recorder._python_monotonic_start = None
    recorder._python_monotonic_end = None
    recorder._inference_pauses = []
    recorder._active_inference_pause = None
    recorder._write_executed_input({"event": "keydown", "key": "ArrowLeft"})
    recorder._trace_writer.close()
    rows = [json.loads(line) for line in (recorder.episode_dir / "trace.jsonl").read_text().splitlines()]
    assert any(row["event_type"] == "input.dispatched" and
               row["payload"]["key"] == "ArrowLeft" for row in rows)


def test_renderer_recovers_legacy_artifacts_and_generates_standalone_viewer(tmp_path: Path):
    episode = tmp_path / "legacy"
    episode.mkdir()
    (episode / "observations.jsonl").write_text(json.dumps({"elapsed_s": 1.0,
        "screenshot": "observations/shot.png"}) + "\n")
    (episode / "decisions.jsonl").write_text(json.dumps({"elapsed_s": 1.1,
        "action": {"action": "press_key", "key": "Space"}}) + "\n")
    report, viewer = render_episode(episode)
    assert "reconstructed from legacy artifacts" in report.read_text()
    html = viewer.read_text()
    assert "__EVENTS__" not in html
    assert "DecompressionStream('gzip')" in html
    assert "reconstructed" in html
