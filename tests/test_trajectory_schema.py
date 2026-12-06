from __future__ import annotations

import json

import pytest

from tools.trajectory_schema import validate_episode


def _episode(path):
    path.mkdir()
    (path / "summary.json").write_text(json.dumps({"schema_version": 2}), encoding="utf-8")
    (path / "video.webm").write_bytes(b"video")
    (path / "inputs.jsonl").write_text("", encoding="utf-8")
    (path / "states.jsonl").write_text("", encoding="utf-8")


def test_validate_episode_accepts_recorder_trace_and_request_artifacts(tmp_path):
    episode = tmp_path / "episode"
    _episode(episode)
    for name in ("trace.jsonl", "model_requests.jsonl", "model_responses.jsonl"):
        (episode / name).write_text("", encoding="utf-8")
    (episode / "screenshots").mkdir()
    validate_episode(episode)


def test_validate_episode_still_rejects_unknown_entries(tmp_path):
    episode = tmp_path / "episode"
    _episode(episode)
    (episode / "unexpected.txt").touch()
    with pytest.raises(ValueError, match="unexpected"):
        validate_episode(episode)
