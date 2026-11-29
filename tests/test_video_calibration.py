from __future__ import annotations

import asyncio
import logging
from pathlib import Path
from types import SimpleNamespace

from tools.trajectory_recorder import recorder as recorder_module
from tools.trajectory_recorder.recorder import TrajectoryRecorder


def test_missing_playwright_sidecar_silently_uses_visual_marker(
    tmp_path: Path, monkeypatch, caplog,
) -> None:
    recorder = object.__new__(TrajectoryRecorder)
    recorder.config = SimpleNamespace(video_backend="playwright")
    recorder._playwright_timing_path = tmp_path / "missing.timing.json"
    recorder._trajectory_start_epoch_ms = 1_000.0
    recorder._video_timing_marker_events = [{"marker": "start"}]
    recorder.video_path = tmp_path / "video.webm"
    recorder._video_time_offset_s = 0.0
    recorder._video_time_offset_method = None
    recorder._video_timing_error = None
    monkeypatch.setattr(
        recorder_module,
        "calibrate_video_offset",
        lambda *args, **kwargs: SimpleNamespace(offset_s=0.25),
    )

    with caplog.at_level(logging.WARNING):
        recorder._calibrate_video_time_offset()

    assert recorder._video_time_offset_s == 0.25
    assert recorder._video_time_offset_method == "visual_marker"
    assert recorder._video_timing_error is None
    assert "Video capture timestamp unavailable" not in caplog.text
    assert "FileNotFoundError" not in caplog.text


def test_concurrent_playwright_recorders_get_isolated_driver_preloads(
    tmp_path: Path, monkeypatch,
) -> None:
    """Video options must not leak into the process environment or other Node children."""
    monkeypatch.setattr(recorder_module, "temporary_dir", lambda _name: tmp_path)
    monkeypatch.setenv("NODE_OPTIONS", "--trace-warnings")
    original_node_options = recorder_module.os.environ["NODE_OPTIONS"]
    recorders = []
    for _ in range(2):
        recorder = object.__new__(TrajectoryRecorder)
        recorder.config = SimpleNamespace(video_fps=30, video_bitrate="2M", smooth_video=False)
        recorders.append(recorder)

    async def start_one(recorder: TrajectoryRecorder) -> tuple[str, Path]:
        with recorder._playwright_video_patch_env():
            driver_options = recorder_module.playwright_transport.get_driver_env()["NODE_OPTIONS"]
            preload = Path(driver_options.split("--require ", 1)[1].strip('"'))
            assert preload.is_file()
            await asyncio.sleep(0)
            assert preload.is_file()
            return driver_options, preload

    async def run_both():
        return await asyncio.gather(*(start_one(r) for r in recorders))

    results = asyncio.run(run_both())
    assert len({path for _, path in results}) == 2
    assert all("--trace-warnings" in options for options, _ in results)
    assert all(not path.exists() for _, path in results)
    assert recorder_module.os.environ["NODE_OPTIONS"] == original_node_options

    # Unrelated Node processes must not inherit a temporary preload path.
    assert recorder_module.playwright_transport.get_driver_env()["NODE_OPTIONS"] == original_node_options


def test_missing_ffprobe_does_not_discard_completed_gameplay(tmp_path: Path, monkeypatch, caplog) -> None:
    recorder = object.__new__(TrajectoryRecorder)
    recorder.video_path = tmp_path / "video.webm"
    recorder.video_path.write_bytes(b"recorded video")

    def missing_ffprobe(*args, **kwargs):
        raise FileNotFoundError("ffprobe")

    monkeypatch.setattr(recorder_module.subprocess, "run", missing_ffprobe)
    with caplog.at_level(logging.WARNING):
        probe = recorder._probe_video()

    assert probe and probe["error"].startswith("ffprobe_unavailable:")
    assert "keeping the recorded video without probe metadata" in caplog.text
    assert recorder.video_path.is_file()
