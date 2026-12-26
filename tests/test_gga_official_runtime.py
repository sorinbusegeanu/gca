from __future__ import annotations

import sys
from pathlib import Path
import os
import subprocess

import pytest

from tools.gga_runtime import OfficialGGARuntime, discover_official_gga_runtime


ROOT = Path(__file__).resolve().parents[1]


def test_official_aggregate_score_averages_repetition_scores():
    from gca.gga_official_benchmark import _mean_run_aggregate_score

    assert _mean_run_aggregate_score([
        {"aggregate_score": 0.15},
        {"aggregate_score": 0.35},
    ]) == pytest.approx(0.25)


def test_execution_feedback_retains_confirmed_normalized_pointer_and_wheel():
    from agents.gga_adapter import _action_outcome

    action = {"action": "gamescaling_chunk", "steps": [{
        "keys": [], "buttons": [], "wheel": 2, "duration_ms": 100}]}
    outcome = _action_outcome({"ok": True, "frame": 10}, {
        "execution_id": "exec-scroll", "tool": "scroll",
        "canonical_actions": [action], "observation_id": "obs-10",
        "viewport_width": 1000, "viewport_height": 500}, 0.5,
        frame=10, held_state={"keys": [], "buttons": [], "pointer": [500, 125]})

    feedback = outcome.execution_events[0]
    assert feedback["actual_input"] is True
    assert feedback["pointer"] == [0.5, 0.25]
    assert feedback["wheel"] == 2


def test_discovery_uses_pinned_official_checkout_and_real_protocol():
    runtime = discover_official_gga_runtime(project_root=ROOT)

    assert runtime.root == ROOT / "official_kaggle_gga"
    assert runtime.harness_commit == "5069720c6bd5b522081fedc2257be4952b14ae92"
    assert runtime.protocol_api_version == "1.3"
    assert runtime.game_module.is_file()
    assert runtime.runner_module.is_file()


def test_runtime_imports_official_observation_and_validates_action_schema():
    runtime = discover_official_gga_runtime(project_root=ROOT)
    runtime.activate()
    protocol = runtime.protocol

    observation = protocol.Observation(
        image=b"jpeg-frame",
        elapsed_s=0.2,
        info={"game_id": "unfamiliar", "width": 1600, "height": 1000},
        frame=4,
    )
    action = protocol.Action("press_key", {"key": "Space"})

    assert isinstance(observation, protocol.Observation)
    assert protocol.validate(action.tool, action.params, 1600, 1000)
    assert [item.name for item in protocol.tools(1600, 1000) if item.name == "sequence"] == ["sequence"]


def test_runtime_rejects_mismatched_source_revision(tmp_path):
    root = tmp_path / "official_kaggle_gga"
    (root / "gga").mkdir(parents=True)
    (root / "gga" / "protocol.py").write_text('API_VERSION = "1.3"\n')
    (root / "gga" / "game.py").write_text("")
    (root / "gga" / "runner.py").write_text("")
    (root / "dataset_provenance.json").write_text(
        '{"harness_commit":"unexpected","harness_dirty":false}'
    )

    with pytest.raises(ValueError, match="revision mismatch"):
        discover_official_gga_runtime(project_root=tmp_path)


def test_official_runner_uses_its_bundled_playwright_and_browser_revision(tmp_path):
    runtime = discover_official_gga_runtime(project_root=ROOT)
    from gca.gga_official_benchmark import _install_official_playwright

    target = tmp_path / "official-python-packages"
    _install_official_playwright(runtime, target)
    environment = dict(os.environ)
    environment["PYTHONPATH"] = os.pathsep.join((str(target), environment.get("PYTHONPATH", "")))
    environment["PLAYWRIGHT_BROWSERS_PATH"] = str(runtime.root / "kit" / "browsers")
    check = subprocess.run([
        sys.executable, "-c",
        "from importlib.metadata import version; from playwright.sync_api import sync_playwright; "
        "p=sync_playwright().start(); print(version('playwright')); "
        "print(p.chromium.executable_path); p.stop()",
    ], env=environment, capture_output=True, text=True, timeout=20)

    assert check.returncode == 0, check.stderr
    assert "1.60.0" in check.stdout
    assert "chromium-1223" in check.stdout


def test_official_episode_completion_does_not_require_evaluator_score():
    from gca.gga_official_benchmark import _execution_status

    game_ids = ("asteroid_capitalist", "blarglike", "cavebots", "off_line")
    run = {"games": [{"game_id": game_id, "status": "complete",
                      "raw_score": None, "normalized_score": None}
                     for game_id in game_ids]}

    assert _execution_status([run], 1, game_ids) == "complete"

    run["games"][2]["status"] = "error"
    assert _execution_status([run], 1, game_ids) == "partial"
    assert _execution_status([], 1, game_ids) == "partial"


def test_ds01_overlay_registers_all_validated_games_and_pinned_score_readers(tmp_path):
    import json
    from gca.gga import load_ds01_games
    from gca.gga_official_benchmark import _runtime_overlay

    overlay = _runtime_overlay(discover_official_gga_runtime(), tmp_path)
    ds_games = load_ds01_games()
    registry = json.loads((overlay / "games.json").read_text())
    readers = json.loads((overlay / "ds01-readers.json").read_text())
    assert len(ds_games) == 10
    assert set(ds_games) <= registry["games"].keys()
    assert set(readers) == set(ds_games)
    for game_id in ds_games:
        assert len(readers[game_id]["sha256"]) == 64
        assert (overlay / "assets" / readers[game_id]["hook"]).is_file()
    os_game = "7308302_you-re-the-os_6e4b8ed6"
    assert registry["games"][os_game]["entry"].endswith("?difficulty=easy")
    assert registry["games"][os_game]["start_policy"] == [
        {"tool": "click", "params": {"x": 640, "y": 360, "button": "left"}},
    ]
    assert registry["games"]["cavebots"]["start_policy"] == [
        {"tool": "click", "params": {"x": 800, "y": 335, "button": "left"}},
    ]
    assert '"best_score"' in readers[os_game]["code"]
    puzzle_id = "15076798_puzzlepuzzle_e4d53e36"
    assert "__unityBridge" in readers[puzzle_id]["code"]
    assert "unityAdapter" in readers[puzzle_id]["code"]
    assert "configure(profile)" in readers[puzzle_id]["code"]
    register_id = "710414_the-register-a-paper-campaign_099e8ef4"
    assert "gameAPI?.init" in readers[register_id]["code"]
    assert "self.entry.split('?', 1)[0]" in (overlay / "gga" / "spec.py").read_text()
    assert "safe='/?:=&'" in (overlay / "gga" / "browser.py").read_text()


def test_progress_reporter_emits_worker_lifecycle(capsys):
    from gca.gga_official_benchmark import _Progress

    reporter = _Progress(14, {"one": "Asteroid Capitalist", "two": "Blarglike"})
    reporter.started(1, 1, "one")
    reporter.started(2, 2, "two")
    reporter.finished(1, 1, "one", {"steps": 149, "raw_score": 0, "normalized_score": 0.0})
    output = capsys.readouterr().out
    assert "01/14 | W1 | START | Asteroid Capitalist" in output
    assert "02/14 | W2 | START | Blarglike" in output
    assert "01/14 | W1 | DONE  | Asteroid Capitalist | steps=149 | raw=0 | norm=0.0000" in output


def test_standard_result_publication_requires_complete_full_public_protocol():
    from gca.gga import OFFICIAL_GAME_ORDER
    from gca.gga_official_benchmark import _should_publish_standard_result

    config = {"benchmark_version": "V10-A"}
    results = {"status": "complete"}
    assert _should_publish_standard_result(config, results, OFFICIAL_GAME_ORDER, 300)
    assert _should_publish_standard_result(config, results, OFFICIAL_GAME_ORDER, 600)
    assert not _should_publish_standard_result(config, results, OFFICIAL_GAME_ORDER, 30)
    assert not _should_publish_standard_result(config, results, OFFICIAL_GAME_ORDER[:-1], 300)
    assert not _should_publish_standard_result(config, {"status": "partial"}, OFFICIAL_GAME_ORDER, 300)


def test_official_result_uses_persisted_agent_metrics_when_model_trace_events_are_absent(tmp_path):
    import json
    from types import SimpleNamespace
    from gca.gga_official_benchmark import _read_official_run

    output = tmp_path / "artifacts"
    runner_output = output / "official_runtime" / "run-job"
    source = runner_output / "blarglike"
    source.mkdir(parents=True)
    (source / "episode.json").write_text(json.dumps({
        "status": "ok", "elapsed_s": 60, "steps": 2, "raw_best": 1, "score": 0,
    }))
    # Official steps are the low-level realization of the completed GGA
    # execution below; they must not be added as a second high-level action.
    (source / "steps.jsonl").write_text(json.dumps({
        "ok": True, "tool": "press_key", "execution_id": "lumine-seq-1",
    }) + "\n")
    metrics_dir = output / "episodes" / "run_blarglike"
    metrics_dir.mkdir(parents=True)
    (metrics_dir / "trace.jsonl").write_text(json.dumps({
        "event_type": "action.execution_feedback", "payload": {
            "execution_id": "lumine-seq-1", "controller_id": "lumine2", "state": "completed"}
    }) + "\n")
    (metrics_dir / "trace_metrics.json").write_text(json.dumps({
        "agent_metrics": {
            "model_calls": 2,
            "tokens": None,
            "inference_events": [
                {"state": "completed", "latency_s": 0.28, "http_request_latency_s": 0.25},
                {"state": "completed", "latency_s": 0.37, "http_request_latency_s": 0.35},
            ],
        },
    }))

    class Runtime:
        @staticmethod
        def import_module(_name):
            return SimpleNamespace(summarize_run=lambda _path: ([{
                "game": "blarglike", "score": 0.0,
            }], []))

    result = _read_official_run(
        runtime=Runtime(), runner_output=runner_output, output=output,
        run_id="run", seed=67, game_ids=("blarglike",),
    )

    row = result["games"][0]
    assert row["model_calls"] == 2
    assert row["inference_latency_samples_s"] == [0.25, 0.35]
    assert row["tokens"] == {
        "prompt_tokens": None, "completion_tokens": None, "total_tokens": None,
        "cached_prompt_tokens": None,
    }
    assert row["effective_actions"] == 1


def test_official_action_count_reads_execution_id_from_existing_trace_correlations(tmp_path):
    import json
    from types import SimpleNamespace
    from gca.gga_official_benchmark import _read_official_run

    output = tmp_path / "artifacts"
    runner_output = output / "official_runtime" / "run-job"
    source = runner_output / "asteroid_capitalist"
    source.mkdir(parents=True)
    (source / "episode.json").write_text(json.dumps({
        "status": "ok", "elapsed_s": 30, "steps": 1, "raw_best": 1, "score": 0,
    }))
    # The official runner records this native realization as a sequence. It is
    # deliberately excluded from the legacy atomic-step fallback below.
    (source / "steps.jsonl").write_text(json.dumps({
        "ok": True, "tool": "sequence", "execution_id": "84742ec083144bc9803cdbf6fa94a76e",
    }) + "\n")
    metrics_dir = output / "episodes" / "run_asteroid_capitalist"
    metrics_dir.mkdir(parents=True)
    trace_fixture = ROOT / "tests" / "fixtures" / "gga_official_action_accounting_trace.jsonl"
    (metrics_dir / "trace.jsonl").write_text(trace_fixture.read_text(encoding="utf-8"))
    (metrics_dir / "trace_metrics.json").write_text(json.dumps({"agent_metrics": {}}))

    class Runtime:
        @staticmethod
        def import_module(_name):
            return SimpleNamespace(summarize_run=lambda _path: ([{
                "game": "asteroid_capitalist", "score": 1.0,
            }], []))

    result = _read_official_run(runtime=Runtime(), runner_output=runner_output,
        output=output, run_id="run", seed=67, game_ids=("asteroid_capitalist",))

    # action.execution and action.execution_feedback refer to one native
    # execution ID in correlations, so count it once despite the duplicate.
    assert result["games"][0]["effective_actions"] == 1


def test_official_result_deduplicates_gamescaling_requests_and_responses(tmp_path):
    import json
    from types import SimpleNamespace
    from gca.gga_official_benchmark import _read_official_run
    output = tmp_path / "artifacts"
    runner_output = output / "official_runtime" / "run-job"
    source = runner_output / "blarglike"
    source.mkdir(parents=True)
    (source / "episode.json").write_text(json.dumps({
        "status": "ok", "elapsed_s": 30, "steps": 1, "raw_best": 0, "score": 0,
    }))
    (source / "steps.jsonl").write_text("")
    metrics_dir = output / "episodes" / "run_blarglike"
    metrics_dir.mkdir(parents=True)
    request = {"event_type": "model.request.created", "correlations": {"request_id": "g-1"},
        "payload": {"request_id": "g-1", "request_type": "gamescaling"}}
    response = {"event_type": "model.response", "correlations": {"request_id": "g-1"},
        "payload": {"request_id": "g-1", "request_type": "gamescaling", "state": "completed",
                    "latency_s": .5, "usage": {"prompt_tokens": 4, "completion_tokens": 2,
                    "total_tokens": 6, "prompt_tokens_details": {"cached_tokens": 3}}}}
    (metrics_dir / "trace.jsonl").write_text("\n".join(json.dumps(row) for row in
        (request, request, response, response)) + "\n")
    (metrics_dir / "trace_metrics.json").write_text(json.dumps({"agent_metrics": {
        "agent_kind": "gamescaling", "model_calls": 7,
        "tokens": {"prompt_tokens": 4, "completion_tokens": 2, "total_tokens": 6}}}))
    class Runtime:
        @staticmethod
        def import_module(_name):
            return SimpleNamespace(summarize_run=lambda _path: ([{"game": "blarglike",
                "score": 0.0}], []))
    result = _read_official_run(runtime=Runtime(), runner_output=runner_output,
        output=output, run_id="run", seed=67, game_ids=("blarglike",))
    row = result["games"][0]
    assert row["model_calls"] == 1
    assert row["inference_latency_samples_s"] == [.5]
    assert row["tokens"] == {"prompt_tokens": 4, "completion_tokens": 2,
        "total_tokens": 6, "cached_prompt_tokens": 3}
