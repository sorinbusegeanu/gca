from __future__ import annotations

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
