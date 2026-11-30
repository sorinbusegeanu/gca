import json
import time
from pathlib import Path

from fastapi.testclient import TestClient

from tools.trace.dashboard import DashboardData, TraceTail, create_app
from tools.trace.dashboard import TraceFileCursor


def event(sequence: int, event_type: str = "decision", **payload):
    return {"schema_version": 1, "sequence": sequence, "event_id": f"event-{sequence}",
            "event_type": event_type, "timestamp_monotonic": float(sequence),
            "elapsed_gameplay_s": float(sequence), "run_id": "run", "game_id": "off_line",
            "episode_id": "episode", "correlations": {}, "payload": payload}


def write_event(path: Path, row: dict, *, newline=True):
    with path.open("ab") as stream:
        stream.write(json.dumps(row).encode() + (b"\n" if newline else b""))


def test_discovery_groups_runs_and_marks_live_and_reconstructed(tmp_path):
    live = tmp_path / "V6" / "live" / "episodes" / "live_r01_off_line"
    live.mkdir(parents=True)
    write_event(live / "trace.jsonl", event(1))
    legacy = tmp_path / "V6.4" / "old" / "episodes" / "old_r01_cavebots"
    legacy.mkdir(parents=True)
    (legacy / "observations.jsonl").write_text(json.dumps({"elapsed_s": 3}) + "\n")
    (legacy.parent.parent / "results.json").write_text(json.dumps({"status": "complete"}))
    (tmp_path / "V6" / "live" / "config.json").write_text(json.dumps({"model": "fixture"}))

    data = DashboardData(tmp_path)
    runs = data.runs()
    assert {row["key"] for row in runs} == {"V6/live", "V6.4/old"}
    assert next(row for row in runs if row["key"] == "V6/live")["active"]
    assert not next(row for row in runs if row["key"] == "V6.4/old")["active"]
    items = data.episodes()
    assert next(row for row in items if row["game_id"] == "cavebots")["reconstructed"]
    assert data.run("V6/live")["config"]["model"] == "fixture"


def test_incremental_tail_handles_partial_lines_order_and_dedup(tmp_path):
    path = tmp_path / "trace.jsonl"
    tail = TraceTail(path)
    write_event(path, event(2))
    assert [x["sequence"] for x in tail.poll()] == [2]
    write_event(path, event(1), newline=False)
    assert tail.poll() == []
    with path.open("ab") as stream:
        stream.write(b"\n")
    assert [x["sequence"] for x in tail.poll()] == [1]
    assert tail.poll() == []
    assert [x["sequence"] for x in tail.after(0)] == [1, 2]


def test_sse_stream_reconnects_from_last_event_id_and_receives_new_events(tmp_path):
    episode = tmp_path / "run" / "episodes" / "run_r01_off_line"
    episode.mkdir(parents=True)
    trace = episode / "trace.jsonl"
    write_event(trace, event(1, "observation.available"))
    app = create_app(tmp_path)
    with TestClient(app) as client:
        key = "run/episodes/run_r01_off_line"
        with client.stream("GET", f"/api/episodes/{key}/stream") as response:
            assert response.status_code == 200
            lines = iter(response.iter_lines())
            first_cursor = int(next(lines).split(":", 1)[1].strip())
            assert json.loads(next(lines)[6:])["event_type"] == "observation.available"
        write_event(trace, event(2, "model.response", raw_response="ok"))
        with client.stream("GET", f"/api/episodes/{key}/stream?after=1") as response:
            lines = iter(response.iter_lines())
            assert int(next(lines).split(":", 1)[1].strip()) > first_cursor
            assert json.loads(next(lines)[6:])["sequence"] == 2
        with client.stream("GET", f"/api/episodes/{key}/stream", headers={"Last-Event-ID": str(first_cursor)}) as response:
            lines = iter(response.iter_lines())
            assert int(next(lines).split(":", 1)[1].strip()) > first_cursor


def test_sse_byte_cursor_catches_appends_between_snapshot_and_connection(tmp_path):
    episode = tmp_path / "run" / "episodes" / "run_r01_off_line"
    episode.mkdir(parents=True)
    trace = episode / "trace.jsonl"
    write_event(trace, event(1))
    key = "run/episodes/run_r01_off_line"
    with TestClient(create_app(tmp_path)) as client:
        snapshot = client.get(f"/api/episodes/{key}/events").json()
        cursor = snapshot["cursor_offset"]
        write_event(trace, event(2, "input.dispatched"))
        with client.stream("GET", f"/api/episodes/{key}/stream?after=1&offset={cursor}") as response:
            lines = iter(response.iter_lines())
            assert int(next(lines).split(":", 1)[1].strip()) > cursor
            assert json.loads(next(lines)[6:])["sequence"] == 2


def test_live_event_api_paginates_and_exposes_model_inspection_payload(tmp_path):
    episode = tmp_path / "V6" / "run" / "episodes" / "run_r01_off_line"
    episode.mkdir(parents=True)
    path = episode / "trace.jsonl"
    request = event(1, "model.request.created", system_prompt="system", user_prompt="user",
                    screenshots=["first.png", "second.png"], parameters={"temperature": 0.2}, request_id="req1")
    response = event(2, "model.response", raw_response="raw", parsed_response={"ok": True},
                     usage={"input_tokens": 3, "output_tokens": 1}, validation={"valid": True}, request_id="req1")
    write_event(path, request)
    write_event(path, response)
    with TestClient(create_app(tmp_path)) as client:
        discovered = client.get("/api/runs").json()
        assert discovered[0]["key"] == "V6/run"
        key = "V6/run/episodes/run_r01_off_line"
        page1 = client.get(f"/api/episodes/{key}/events?limit=1").json()["events"]
        page2 = client.get(f"/api/episodes/{key}/events?after={page1[0]['sequence']}&limit=1").json()["events"]
        assert page1[0]["payload"]["detail_available"] is True
        assert "system_prompt" not in page1[0]["payload"]
        detail = client.get(f"/api/episodes/{key}/events/1/detail").json()
        assert detail["selected"]["payload"]["system_prompt"] == "system"
        assert detail["correlated_events"][1]["payload"]["raw_response"] == "raw"
        assert page2[0]["payload"]["usage"]["input_tokens"] == 3


def test_screenshot_retrieval_is_on_demand_and_confined_to_episode(tmp_path):
    episode = tmp_path / "run" / "episodes" / "run_r01_off_line"
    (episode / "screenshots").mkdir(parents=True)
    (episode / "screenshots" / "frame.png").write_bytes(b"png-fixture")
    write_event(episode / "trace.jsonl", event(1, "observation.available",
                                               screenshot_references=[{"path": "screenshots/frame.png"}]))
    outside = tmp_path / "secret.png"
    outside.write_bytes(b"must-not-serve")
    key = "run/episodes/run_r01_off_line"
    with TestClient(create_app(tmp_path)) as client:
        image = client.get(f"/api/episodes/{key}/screenshot", params={"path": "screenshots/frame.png"})
        assert image.status_code == 200
        assert image.content == b"png-fixture"
        denied = client.get(f"/api/episodes/{key}/screenshot", params={"path": "../../../../secret.png"})
        assert denied.status_code == 400


def test_large_trace_has_bounded_buffer_and_paged_replay(tmp_path):
    path = tmp_path / "trace.jsonl"
    with path.open("w") as stream:
        for i in range(1, 2001):
            stream.write(json.dumps(event(i)) + "\n")
    tail = TraceTail(path, capacity=64)
    assert len(tail.after(1995, limit=2)) == 2
    assert len(tail.events) == 64
    assert [e["sequence"] for e in tail.after(1998, limit=10)] == [1999, 2000]
    assert [e["sequence"] for e in tail.after(0, limit=10)] == list(range(1, 11))


def test_independent_sse_cursors_deliver_late_out_of_order_appends(tmp_path):
    path = tmp_path / "trace.jsonl"
    write_event(path, event(3))
    first = TraceFileCursor(path, path.stat().st_size)
    second = TraceFileCursor(path, path.stat().st_size)
    write_event(path, event(1, "runtime.missed_decision_boundaries"))
    assert [(e["sequence"], offset) for e, offset in first.poll()] == [(1, path.stat().st_size)]
    assert [e["sequence"] for e, _ in second.poll()] == [1]


def test_byte_cursor_waits_for_a_complete_jsonl_record(tmp_path):
    path = tmp_path / "trace.jsonl"
    cursor = TraceFileCursor(path)
    row = json.dumps(event(1))
    path.write_text(row[:-5])
    assert cursor.poll() == []
    with path.open("a") as stream:
        stream.write(row[-5:] + "\n")
    rows = cursor.poll()
    assert len(rows) == 1
    assert rows[0][0]["sequence"] == 1
    assert rows[0][1] == path.stat().st_size


def test_historical_reconstruction_and_screenshot_reference_are_reported(tmp_path):
    ep = tmp_path / "archive" / "episodes" / "archive_r01_game"
    ep.mkdir(parents=True)
    (ep / "observations.jsonl").write_text(json.dumps({"elapsed_s": 1, "screenshot": "shot.png"}) + "\n")
    data = DashboardData(tmp_path)
    item = data.episodes()[0]
    rows = data.events(item)
    assert rows[0]["reconstructed"] is True
    assert rows[0]["payload"]["screenshot"] == "shot.png"


def test_reconstructed_historical_sse_replay_and_reconnect(tmp_path):
    ep = tmp_path / "archive" / "episodes" / "archive_r01_off_line"
    ep.mkdir(parents=True)
    (ep / "observations.jsonl").write_text(
        json.dumps({"elapsed_s": 1}) + "\n" + json.dumps({"elapsed_s": 2}) + "\n")
    key = "archive/episodes/archive_r01_off_line"
    with TestClient(create_app(tmp_path)) as client:
        with client.stream("GET", f"/api/episodes/{key}/stream") as response:
            lines = iter(response.iter_lines())
            first_id = next(lines).split(":", 1)[1].strip()
            assert json.loads(next(lines)[6:])["sequence"] == 1
        with client.stream("GET", f"/api/episodes/{key}/stream", headers={"Last-Event-ID": first_id}) as response:
            lines = iter(response.iter_lines())
            assert next(lines) == "id: 2"
            assert json.loads(next(lines)[6:])["sequence"] == 2


def test_dashboard_reads_without_mutating_benchmark_artifacts(tmp_path):
    ep = tmp_path / "run" / "episodes" / "run_r01_off_line"
    ep.mkdir(parents=True)
    path = ep / "trace.jsonl"
    write_event(path, event(1))
    before = path.read_bytes()
    with TestClient(create_app(tmp_path)) as client:
        assert client.get("/").status_code == 200
        assert client.get("/api/runs").status_code == 200
        assert client.get("/api/episodes/run/episodes/run_r01_off_line/events").status_code == 200
    assert path.read_bytes() == before


def test_run_telemetry_reads_existing_gpu_samples_without_guessing(tmp_path):
    run = tmp_path / "V6" / "run"
    ep = run / "episodes" / "run_r01_off_line"
    ep.mkdir(parents=True)
    write_event(ep / "trace.jsonl", event(1))
    (run / "gpu_telemetry.csv").write_text(
        "timestamp_utc,gpu_index,memory_used_mb,memory_total_mb,gpu_utilization_pct\n"
        "2026-01-01T00:00:00Z,0,100,1000,25\n")
    with TestClient(create_app(tmp_path)) as client:
        telemetry = client.get("/api/runs/V6/run/telemetry").json()
        assert telemetry["gpu"]["gpu_utilization_pct"] == 25.0
        assert telemetry["gpu"]["memory_used_mb"] == 100.0
        assert telemetry["cpu_percent"] is None or 0 <= telemetry["cpu_percent"] <= 100
