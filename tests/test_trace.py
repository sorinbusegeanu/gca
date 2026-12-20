import json
from pathlib import Path

from tools.trace import TraceWriter
from tools.trace.render import render_episode
from tools.trace.writer import read_trace_jsonl, redact_multimodal_request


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


def test_non_finite_metrics_do_not_drop_the_trace_batch(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="r", game_id="g", episode_id="e")
    writer.emit("spatial.world_state", {
        "player_confidence": float("nan"),
        "navigation": {"cost": float("inf")},
    }, critical=True)
    writer.emit("episode.score", {"score": 7}, critical=True)
    metrics = writer.close()
    rows = [json.loads(line) for line in (tmp_path / "trace.jsonl").read_text().splitlines()]
    assert [row["event_type"] for row in rows] == ["spatial.world_state", "episode.score"]
    assert rows[0]["payload"]["player_confidence"] is None
    assert rows[0]["payload"]["navigation"]["cost"] is None
    assert metrics["write_errors"] == 0
    assert metrics["dropped_essential"] == 0


def test_lean_profile_uses_compact_authoritative_trace_without_sidecars(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="r", game_id="g", episode_id="e",
                         artifact_profile="lean")
    writer.append_artifact_jsonl("model_requests.jsonl", {
        "request_id": "req", "observation_id": "obs", "request_payload": {"secret_prompt": "x" * 5000},
        "image_base64": "aGVsbG8="})
    metrics = writer.close()
    assert not (tmp_path / "model_requests.jsonl").exists()
    event = json.loads((tmp_path / "trace.jsonl").read_text().splitlines()[0])
    assert event["event_type"] == "model.request"
    assert event["correlations"]["request_id"] == "req"
    assert "image_base64" not in event["payload"]
    assert len(event["payload"]["context_summary"]) <= 2000
    assert metrics["bytes_written"] == (tmp_path / "trace.jsonl").stat().st_size
    assert metrics["serialization_s"] >= 0 and metrics["queue_peak"] >= 1


def test_lean_trace_snapshots_payloads_and_deduplicates_request_lifecycle(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="r", game_id="g", episode_id="e",
                         artifact_profile="lean")
    payload = {"request_id": "req", "nested": {"value": 1}}
    writer.emit("model.request", payload, correlations={"request_id": "req"})
    payload["nested"]["value"] = 2
    writer.append_artifact_jsonl("model_requests.jsonl", {
        "request_id": "req", "nested": {"value": 3}})
    metrics = writer.close()
    rows = [json.loads(line) for line in writer.path.read_text().splitlines()]
    assert len(rows) == 1
    assert rows[0]["payload"]["nested"]["value"] == 1
    assert metrics["written"] == 1 and metrics["flush_complete"]


def test_critical_trace_events_evict_diagnostic_events_without_sync_disk_fallback(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="r", game_id="g", episode_id="e", capacity=64)
    with writer._condition:
        writer._queue.extend((({"event_id": str(i), "sequence": i}, False) for i in range(64)))
        writer._counts["events"] = 64
        writer.emit("input.dispatched", {"key": "Space"}, critical=True)
        assert len(writer._queue) == 64
        assert writer._counts["dropped"] == 1
        assert writer._counts["dropped_essential"] == 0
        assert not writer.path.exists()
    metrics = writer.close()
    rows = [json.loads(line) for line in writer.path.read_text().splitlines()]
    assert any(row.get("event_type") == "input.dispatched" for row in rows)
    assert metrics["dropped"] == 1 and metrics["write_errors"] == 0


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


def test_v2_trace_header_compacts_event_metadata_and_preserves_meaningful_empty_values(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="r2", game_id="g2", episode_id="e2",
                         compact_gcastarter_v2=True,
                         episode_started_utc="2026-12-20T10:00:00+00:00",
                         trace_metadata={"screenshot_capture": {"format": "jpeg", "interval_s": 5}})
    writer.emit("input.dispatched", {"observation_id": "obs-1", "execution_id": "exec-1",
        "request_id": None, "diagnostics": {}, "keys": [], "buttons": [], "wheel": 0,
        "confirmed": False, "lumine_http_latency_s": 3.0},
        correlations={"observation_id": "obs-1", "execution_id": "exec-1"}, critical=True)
    writer.emit("lumine.inference_attempt", {"latency_s": 1.0}, critical=True)
    writer.close()
    rows = [json.loads(line) for line in writer.path.read_text().splitlines()]
    header, event = rows
    assert header == {"record_type": "trace.header", "schema_version": 1,
        "run_id": "r2", "game_id": "g2", "episode_id": "e2",
        "episode_started_utc": "2026-12-20T10:00:00+00:00",
        "metadata": {"screenshot_capture": {"format": "jpeg", "interval_s": 5}}}
    assert set(event) == {"sequence", "event_id", "event_type", "timestamp_monotonic",
                          "elapsed_gameplay_s", "correlations", "payload"}
    assert event["correlations"] == {"observation_id": "obs-1", "execution_id": "exec-1"}
    assert event["payload"] == {"keys": [], "buttons": [], "wheel": 0, "confirmed": False}
    assert len(rows) == 2


def test_v2_trace_coalesces_routine_timing_with_script_arbitration_but_keeps_failures(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="r", game_id="g", episode_id="e",
                         compact_gcastarter_v2=True)
    writer.emit("runtime.decision_timing", {"status": "completed_within_budget",
        "decision_latency_s": 0.02, "unattributed_latency_s": 0.02,
        "decision_phase_latency_s": {}, "cpu_internal_stage_latency_s": {},
        "lumine_total_latency_s": 3.0}, correlations={"observation_id": "o1"})
    writer.emit("gcastarter.script_arbitration", {"selected_source": "cpu",
        "observation_id": "o1", "script_id": "s", "request_id": None})
    writer.emit("runtime.decision_timing", {"status": "failed", "decision_latency_s": 0.5,
        "unattributed_latency_s": 0.5}, correlations={"observation_id": "o2"})
    writer.close()
    rows = [json.loads(line) for line in writer.path.read_text().splitlines()][1:]
    assert [row["event_type"] for row in rows] == [
        "gcastarter.script_arbitration", "runtime.decision_timing"]
    arbitration, failure = rows
    assert arbitration["payload"]["decision_timing"] == {"status": "completed_within_budget",
        "decision_latency_s": 0.02}
    assert "observation_id" not in arbitration["payload"]
    assert "lumine_total_latency_s" not in arbitration["payload"]["decision_timing"]
    assert failure["payload"]["status"] == "failed"


def test_v2_trace_reader_hydrates_file_identity_without_returning_header_as_event(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="run", game_id="game", episode_id="episode",
                         compact_gcastarter_v2=True)
    writer.emit("evaluator.score", {"score": 0})
    writer.close()
    header, events = read_trace_jsonl(writer.path)
    assert header and header["record_type"] == "trace.header"
    assert len(events) == 1
    assert events[0]["game_id"] == "game"
    assert events[0]["episode_id"] == "episode"
    assert events[0]["payload"]["score"] == 0
    report, _viewer = render_episode(tmp_path)
    assert "trace.header" not in report.read_text(encoding="utf-8")


def test_abti_reader_accepts_compact_v2_header_and_correlation_only_ids(tmp_path: Path):
    from tools.abti.analysis import _read_jsonl

    path = tmp_path / "trace.jsonl"
    path.write_text("\n".join([
        json.dumps({"record_type": "trace.header", "schema_version": 1,
            "run_id": "r", "game_id": "g", "episode_id": "e"}),
        json.dumps({"sequence": 1, "event_id": "evt", "event_type": "action.execution_feedback",
            "timestamp_monotonic": 2.0, "elapsed_gameplay_s": 1.0,
            "correlations": {"execution_id": "exec", "observation_id": "obs"},
            "payload": {"actual_input": True}})]) + "\n", encoding="utf-8")
    events, malformed = _read_jsonl(path)
    assert not malformed and len(events) == 1
    assert events[0]["episode_id"] == "e" and events[0]["game_id"] == "g"
    assert events[0]["payload"]["execution_id"] == "exec"
    assert events[0]["payload"]["observation_id"] == "obs"
    assert events[0]["payload"]["actual_input"] is True


def test_v2_trace_separates_initialization_timing_from_gameplay_late_decisions(tmp_path: Path):
    writer = TraceWriter(tmp_path, run_id="run", game_id="game", episode_id="episode",
                         compact_gcastarter_v2=True)
    writer.emit("runtime.initialization_timing", {"status": "completed", "latency_s": 1.25})
    writer.emit("runtime.decision_timing", {"status": "completed_late", "decision_latency_s": 2.0})
    writer.close()
    events = read_trace_jsonl(writer.path)[1]
    assert [event["event_type"] for event in events] == [
        "runtime.initialization_timing", "runtime.decision_timing"]
