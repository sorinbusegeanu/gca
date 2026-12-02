import json
from pathlib import Path

import pytest

from tools.prompt_eval.dataset_capture import (
    CaptureConfig,
    DatasetCaptureError,
    EpisodeRequestJournal,
    OFFICIAL_GAMES,
    benchmark_command,
    validate_benchmark_run,
)


PNG_HEADER = (
    b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x0dIHDR"
    + (320).to_bytes(4, "big") + (240).to_bytes(4, "big")
)


class FakeTraceWriter:
    def __init__(self, episode_dir: Path):
        self.episode_dir = episode_dir
        self.events = []

    def archive_screenshot(self, source: Path) -> str:
        destination = self.episode_dir / "screenshots" / source.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(source.read_bytes())
        return str(destination.relative_to(self.episode_dir))

    def append_artifact_jsonl(self, name: str, payload: dict) -> None:
        with (self.episode_dir / name).open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(payload) + "\n")

    def emit(self, event_type: str, payload: dict, **kwargs) -> None:
        self.events.append((event_type, payload, kwargs))


def _write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


def _make_runner_output(root: Path) -> Path:
    output = root / "benchmark"
    _write_json(output / "config.json", {
        "games": list(OFFICIAL_GAMES), "duration_s_per_game": 300.0,
        "seed": 67, "runs": 1, "headless": True,
        "hybrid_config": "V8.1", "model": "gpt-6-luna",
        "reasoning_effort": "medium", "official_decision_deadline_s": 0.2,
    })
    game_rows = []
    for game_id in OFFICIAL_GAMES:
        episode = output / "episodes" / f"run_{game_id}"
        episode.mkdir(parents=True)
        (episode / "screenshots").mkdir()
        (episode / "screenshots" / "frame.png").write_bytes(PNG_HEADER + b"\x00\x00\x00\x00")
        observation = {"step": 0, "elapsed_s": 0.0, "screenshot": "screenshots/frame.png"}
        request = {"request_id": f"{game_id}:0", "system_prompt": "system", "context_entries": []}
        response = {"request_id": f"{game_id}:0", "state": "cancelled"}
        for name, rows in (("observations.jsonl", [observation]),
                           ("model_requests.jsonl", [request]),
                           ("model_responses.jsonl", [response]),
                           ("actions.jsonl", [])):
            (episode / name).write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        game_rows.append({
            "game_id": game_id, "status": "complete", "duration_s": 300.0,
            "raw_score": 1, "normalized_score": 0.5,
            "artifacts": {"directory": str(episode)},
        })
    _write_json(output / "results.json", {"runs": [{"games": game_rows}]})
    return output


def test_benchmark_command_uses_fixed_protocol_without_results_writer(tmp_path):
    command = benchmark_command(CaptureConfig(dataset_root=tmp_path, run_id="test"), python="python")
    assert command[:4] == ["python", "-m", "gca.benchmark", "--suite"]
    assert "gga-practice" in command
    assert "--benchmark-version" not in command
    assert command[command.index("--duration-s") + 1] == "300"
    assert command[command.index("--seed") + 1] == "67"
    assert command[command.index("--reasoning-effort") + 1] == "medium"


def test_journal_persists_complete_request_and_screenshot_refs(tmp_path):
    episode = tmp_path / "episode"
    episode.mkdir()
    shot = episode / "frame.png"
    shot.write_bytes(PNG_HEADER + b"\x00\x00\x00\x00")
    writer = FakeTraceWriter(episode)
    journal = EpisodeRequestJournal(episode, writer)

    journal.record_prepared_request({
        "request_id": "request-1", "observation_id": "obs-1", "system_prompt": "prompt",
        "screenshot_path": str(shot), "context_entries": [{"type": "image", "image_path": str(shot)}],
        "response_contract": {"schema": {"type": "object"}},
    })

    record = json.loads((episode / "model_requests.jsonl").read_text().splitlines()[0])
    assert record["request_id"] == "request-1"
    assert record["state"] == "prepared"
    assert record["system_prompt"] == "prompt"
    assert record["screenshot_references"]
    assert (episode / record["screenshot_references"][0]["path"]).is_file()
    assert writer.events[0][0] == "model.request"


def test_validator_accepts_complete_four_game_run(tmp_path):
    output = _make_runner_output(tmp_path)
    report = validate_benchmark_run(output)
    assert report["valid"] is True
    assert set(report["episodes"]) == set(OFFICIAL_GAMES)
    assert all(row["screenshot_errors"] == 0 for row in report["episodes"].values())


def test_validator_rejects_missing_prompt_and_unpaired_cancelled_request(tmp_path):
    output = _make_runner_output(tmp_path)
    episode = output / "episodes" / f"run_{OFFICIAL_GAMES[0]}"
    (episode / "model_requests.jsonl").write_text(
        json.dumps({"request_id": "orphan", "system_prompt": ""}) + "\n", encoding="utf-8")
    with pytest.raises(DatasetCaptureError, match="validation failed"):
        validate_benchmark_run(output)


def test_validator_checks_exact_reference_model_profile(tmp_path):
    output = _make_runner_output(tmp_path)
    config_path = output / "config.json"
    config = json.loads(config_path.read_text())
    config["reasoning_effort"] = "low"
    config_path.write_text(json.dumps(config), encoding="utf-8")
    with pytest.raises(DatasetCaptureError, match="medium reasoning"):
        validate_benchmark_run(output)
