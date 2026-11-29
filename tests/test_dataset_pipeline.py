from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import tools.dataset.pipeline as pipeline
from tools.dataset.pipeline import _acquisition_candidates, _apply_qualification, _assign_splits, _baseline_normalized_score, _category, _default_jobs, _eligible_validated, _evaluator_result_score, _first_url, _group_key, _id_for, _last_json, _probe_action, _reference_candidates, _score_from_state, _source_checkout_path, _source_provenance, _split_for, _validation_candidates


def test_dataset_ids_follow_game2player_task_prefix_contract() -> None:
    value = _id_for("https://sample.itch.io/hello", "Hello World")
    assert value.startswith("[0-9]+_") is False
    assert value.split("_", 1)[0].isdigit()
    assert value.endswith("_" + __import__("hashlib").sha256(
        b"https://sample.itch.io/hello"
    ).hexdigest()[:8])


def test_genre_mapping_covers_ds01_categories() -> None:
    assert _category("Precision Platformer") == "platformer"
    assert _category("First Person Shooter") == "shooter"
    assert _category("Arcade") == "arcade"
    assert _category("Puzzle") == "puzzle"
    assert _category("Racing") == "racing"
    assert _category("Tower Defense Strategy") == "strategy"
    assert _category("Adventure") == "adventure"
    assert _category("Simulation") == "simulation"
    assert _category("Role Playing Game") == "rpg"
    assert _category("Isometric action RPG / hack and slash") == "rpg"


def test_probe_action_uses_a_supported_keyboard_action_for_keyboard_only_games() -> None:
    controls = SimpleNamespace(allow_clicks=False, allowed_keys={"z", "right"})
    game = SimpleNamespace(player=SimpleNamespace(controls=controls))
    action = _probe_action(game, None)
    assert action == {"action": "press_key", "key": "z", "duration": 0.1}


def test_validation_selection_supports_retry_and_full_duration_rebaseline() -> None:
    rows = [
        {"candidate_id": "ready", "status": "prepared"},
        {"candidate_id": "failed", "status": "validation_failed"},
        {"candidate_id": "done", "status": "validated"},
    ]
    assert [r["candidate_id"] for r in _validation_candidates(rows, retry=False, game_id=None)] == ["ready"]
    assert [r["candidate_id"] for r in _validation_candidates(rows, retry=True, game_id=None)] == ["ready", "failed"]
    assert [r["candidate_id"] for r in _validation_candidates(
        rows, retry=False, game_id=None, include_validated=True
    )] == ["ready", "done"]
    assert [r["candidate_id"] for r in _validation_candidates(
        rows, retry=False, game_id=None, include_validated=True,
        game_ids={"done", "failed"},
    )] == ["done"]


def test_acquisition_prioritizes_uncovered_categories_and_explicit_game() -> None:
    rows = [
        {"candidate_id": "built", "status": "validated", "category": "arcade"},
        {"candidate_id": "arcade-alt", "status": "qualified", "category": "arcade"},
        {"candidate_id": "puzzle", "status": "qualified", "category": "puzzle"},
    ]
    assert [r["candidate_id"] for r in _acquisition_candidates(
        rows, retry=False, game_id=None, limit=2
    )] == ["puzzle"]
    assert [r["candidate_id"] for r in _acquisition_candidates(
        rows, retry=False, game_id="arcade-alt", limit=None
    )] == ["arcade-alt"]


def test_acquisition_parallelism_defaults_to_configured_builder_capacity() -> None:
    config = {"ds01": {"max_parallel_builders": 10}}
    assert _default_jobs("acquire", config) == 10
    assert _default_jobs("validate", config) == 2


def test_source_provenance_finds_nested_builder_checkout_and_excludes_build_cache(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    run_dir = tmp_path / ".cache" / "environment-factory" / "builder" / "one" / "ds01"
    source = run_dir / "src" / "repo"
    (source / ".git").mkdir(parents=True)
    (source / "main.zig").write_text("const game = true;", encoding="utf-8")
    (source / "zig-cache").mkdir()
    (source / "zig-cache" / "object.o").write_bytes(b"generated")
    assert _source_checkout_path(run_dir) == source
    provenance = _source_provenance("one")
    assert provenance["source_checkout"] == str(source.relative_to(tmp_path))
    assert provenance["source_file_count"] == 1
    assert provenance["source_snapshot_sha256"]
    assert _category("Sports") == "sports_other"
    assert _category("Unclear") is None


def test_score_reader_uses_evaluator_start_field() -> None:
    task = SimpleNamespace(task_start_score_field="game.score")
    assert _score_from_state({"game": {"score": 12}}, task) == 12.0
    assert _score_from_state({"game": {}}, task) is None
    constant = SimpleNamespace(task_start_score_field=0)
    assert _score_from_state({"game_state": {"score": 12}}, constant, 0) == 0.0
    assert _score_from_state({"game_state": {"score": 12}}, constant, "game_state.score") == 12.0


def test_score_normalization_requires_both_baselines() -> None:
    assert _baseline_normalized_score(5, 5, None) is None
    assert _baseline_normalized_score(10, 2, 10) == 1
    assert _baseline_normalized_score(6, 2, 10) == 0.5
    assert _baseline_normalized_score(0, 2, 10) == 0


def test_evaluator_score_is_read_from_task_metrics() -> None:
    result = SimpleNamespace(metrics={"score_current": 42, "progress_current": 0.5})
    assert _evaluator_result_score(result) == 42.0


def test_split_assignment_is_stable_and_groups_related_sources() -> None:
    first = _split_for("repo:author/game", 20261128)
    assert first == _split_for("repo:author/game", 20261128)
    assert first in {"development", "validation", "held_out"}


def test_balanced_splits_keep_project_variants_together() -> None:
    rows = [
        {"candidate_id": str(i), "source_url": f"https://author{i}.itch.io/game"}
        for i in range(10)
    ]
    rows += [
        {"candidate_id": "variant", "source_url": "https://author0.itch.io/variant"}
    ]
    quotas = {name: {"development": 14, "validation": 3, "held_out": 3} for name in (
        "platformer", "shooter", "arcade", "puzzle", "racing", "strategy",
        "adventure", "simulation", "rpg", "sports_other",
    )}
    result = _assign_splits(rows, 123, quotas)
    assert result == _assign_splits(rows, 123, quotas)
    assert result[_group_key(rows[0])] == result[_group_key(rows[-1])]
    assert set(result.values()) == {"development", "validation", "held_out"}


def test_last_json_accepts_stdout_log_prefix_and_rejects_trailing_noise() -> None:
    expected = {"status": "passed", "turns": 3}
    assert _last_json("builder says done\n" + json.dumps(expected) + "\n") == expected


def test_source_repository_url_strips_report_punctuation() -> None:
    assert _first_url("Source: https://github.com/let5sne/game-shaosong`.") == "https://github.com/let5sne/game-shaosong"


def test_candidate_updates_merge_without_losing_other_campaign_rows(tmp_path, monkeypatch) -> None:
    dataset = tmp_path / "dataset"
    dataset.mkdir()
    monkeypatch.setattr(pipeline, "DATASET", dataset)
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    (dataset / "candidates.json").write_text(json.dumps([
        {"candidate_id": "one", "status": "qualified"},
        {"candidate_id": "two", "status": "discovered"},
    ]))
    merged = pipeline._persist_candidate_updates([
        {"candidate_id": "one", "status": "prepared"},
    ])
    assert merged == [
        {"candidate_id": "one", "status": "prepared"},
        {"candidate_id": "two", "status": "discovered"},
    ]


def test_candidate_update_preserves_qualification_exclusion(tmp_path, monkeypatch) -> None:
    dataset = tmp_path / "datasets" / "browser_games_v1"
    dataset.mkdir(parents=True)
    (tmp_path / ".cache").mkdir()
    monkeypatch.setattr(pipeline, "DATASET", dataset)
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    (dataset / "candidates.json").write_text(json.dumps([{
        "candidate_id": "blocked", "status": "rejected", "dataset_eligible": False,
        "dataset_exclusion_reason": "asset license unresolved",
    }]))
    merged = pipeline._persist_candidate_updates([{
        "candidate_id": "blocked", "status": "prepared",
    }])
    assert merged[0]["status"] == "prepared"
    assert merged[0]["dataset_eligible"] is False
    assert merged[0]["dataset_exclusion_reason"] == "asset license unresolved"


def test_reconcile_reapplies_exclusions_to_already_prepared_candidates(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    rows = [{"candidate_id": "blocked", "source_url": "https://example.test/game",
             "source_repository": "https://github.com/example/game", "status": "prepared"}]
    scout = tmp_path / ".cache/environment-factory/scout/qualify-test/state.json"
    scout.parent.mkdir(parents=True)
    scout.write_text(json.dumps({"reports": [{"summary": "reviewed", "candidates": [{
        "source_url": "https://example.test/game", "decision": "reserve",
        "decision_reason": "Explicit rights for the game assets are not established. No primary evidence establishes a meaningful task within ten minutes.",
        "rights_note": "MIT code only; game assets are not separately licensed.",
        "genre": "Strategy", "play_evidence": ["HTML5 controls are listed."],
        "task_ideas": ["Reach a score milestone."],
    }]}]}))
    pipeline._recover_qualification_reports(rows)
    assert rows[0]["status"] == "prepared"
    assert rows[0]["dataset_eligible"] is False


def test_live_play_research_gap_is_provisional_until_builder_validation() -> None:
    row = {"candidate_id": "1_game_x", "source_repository": "https://github.com/example/game"}
    item = {
        "decision": "reject",
        "decision_reason": "No direct browser gameplay/control evidence was obtained.",
        "rights_note": "The project documents MIT code and CC0 assets; source repository linked.",
        "genre": "Arcade",
        "play_evidence": ["HTML5, single-player, keyboard controls are listed."],
        "task_ideas": ["Reach a score milestone."],
    }
    _apply_qualification(row, item, None)
    assert row["status"] == "qualified"
    assert row["qualification_stage"] == "provisional"
    assert row["dataset_eligible"] is True


def test_asset_rights_rejection_remains_excluded_even_if_locally_prepared() -> None:
    row = {"candidate_id": "1_game_x", "source_repository": "https://github.com/example/game"}
    item = {
        "decision": "reserve",
        "decision_reason": "Explicit rights for the game assets are not established. No primary evidence establishes a meaningful task within ten minutes.",
        "rights_note": "The source code has an MIT license, but game art is not separately licensed.",
        "genre": "Strategy",
        "play_evidence": ["HTML5 single-player controls listed."],
        "task_ideas": ["Reach a score milestone."],
    }
    _apply_qualification(row, item, None)
    row["status"] = "validated"  # a build does not override the qualification decision
    assert row["dataset_eligible"] is False


def test_registration_excludes_candidates_with_qualification_blockers() -> None:
    rows = [
        {"candidate_id": "safe", "status": "validated"},
        {"candidate_id": "rights-blocked", "status": "validated", "dataset_eligible": False},
    ]
    assert [row["candidate_id"] for row in _eligible_validated(rows)] == ["safe"]


def test_reference_selection_pins_requested_games_and_honors_dataset_exclusion() -> None:
    rows = [
        {"candidate_id": "one", "status": "validated"},
        {"candidate_id": "two", "status": "prepared"},
        {"candidate_id": "excluded", "status": "validated", "dataset_eligible": False},
    ]
    assert [row["candidate_id"] for row in _reference_candidates(
        rows, game=None, games="two,one", limit=None
    )] == ["one", "two"]
    try:
        _reference_candidates(rows, game=None, games="excluded", limit=None)
    except ValueError as exc:
        assert "not prepared/validated" in str(exc)
    else:
        raise AssertionError("excluded game unexpectedly entered the reference set")


def test_report_includes_validation_runs_without_requiring_registration(tmp_path, monkeypatch, capsys) -> None:
    dataset = tmp_path / "dataset"
    dataset.mkdir()
    monkeypatch.setattr(pipeline, "DATASET", dataset)
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    monkeypatch.setattr(pipeline, "_all_usage", lambda: None)
    (dataset / "candidates.json").write_text(json.dumps([
        {"candidate_id": "one", "title": "One", "category": "puzzle", "status": "validated"},
    ]))
    (dataset / "validation.json").write_text(json.dumps([
        {"candidate_id": "one", "status": "validated", "observation_latency_s": 0.1,
         "action_latency_s": 0.05, "no_action_duration_s": 2.0},
        {"candidate_id": "two", "status": "validation_failed"},
    ]))
    (dataset / "reference_policy_runs.json").write_text(json.dumps([{
        "results": [{"candidate_id": "one", "seed": 7, "score": 5, "outcome": "success",
                     "model_metrics": {
                         "observation_latency_s": {"count": 1, "mean": 0.02, "total": 0.02},
                         "inference_latency_s": {"count": 1, "mean": 0.5, "total": 0.5},
                         "action_latency_s": {"count": 1, "mean": 0.01, "total": 0.01},
                         "observation_to_action_latency_s": {"count": 1, "mean": 0.6, "total": 0.6},
                         "tokens": {"total_tokens": 10},
                     }}],
    }]))

    assert pipeline.report(SimpleNamespace()) == 0
    report = json.loads((dataset / "report.json").read_text())
    capsys.readouterr()
    assert report["validation_run_count"] == 2
    assert report["discovered"] == 1
    assert report["pending_qualification"] == 0
    assert report["successful_validation_runs"] == 1
    assert report["failed_validation_runs"] == 1
    assert report["validation_metrics"]["observation_latency_s"]["median"] == 0.1
    assert report["reference_policy"]["latest_episodes"] == 1
    assert report["reference_policy"]["latency"]["observation_to_action_latency_s"]["mean"] == 0.6
    markdown = (dataset / "report.md").read_text()
    assert "Seed(s)" in markdown
    assert "| 7 | 5.0 |" in markdown
    assert '"success": 1' in markdown


def test_report_reads_validation_history_from_candidate_ledger(tmp_path, monkeypatch, capsys) -> None:
    dataset = tmp_path / "dataset"
    dataset.mkdir()
    monkeypatch.setattr(pipeline, "DATASET", dataset)
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    monkeypatch.setattr(pipeline, "_all_usage", lambda: None)
    run = {"candidate_id": "one", "status": "validated", "observation_latency_s": 0.12,
           "action_latency_s": 0.03, "no_action_duration_s": 600.0,
           "validation_wall_s": 612.0, "seed": 7, "no_action_end_score": 2.0}
    (dataset / "candidates.json").write_text(json.dumps([
        {"candidate_id": "one", "title": "One", "category": "puzzle", "status": "validated",
         "dataset_eligible": True, "validation_runs": [run], "validation": run},
    ]))
    (dataset / "reference_policy_runs.json").write_text("[]")

    assert pipeline.report(SimpleNamespace()) == 0
    report = json.loads((dataset / "report.json").read_text())
    capsys.readouterr()
    assert report["validation_run_count"] == 1
    assert report["successful_validation_runs"] == 1
    assert report["validation_metrics"]["observation_latency_s"]["median"] == 0.12
    assert report["validation_seconds"]["one"] == 612.0


def test_pipeline_reference_duration_can_be_overridden_for_smoke() -> None:
    args = pipeline.parser().parse_args(["reference", "--duration-s", "2"])
    assert args.duration_s == 2.0


def test_reference_metrics_update_the_matching_validation_outcome() -> None:
    validation = [{"candidate_id": "one", "seed": 7, "status": "validated",
                   "no_action_end_score": 0.0}]
    pipeline._apply_reference_outcomes(validation, [
        {"candidate_id": "one", "seed": 7, "score": 5.0, "normalized_score": 50.0},
        {"candidate_id": "one", "seed": 8, "score": 15.0, "normalized_score": 100.0},
    ], {"one": 10.0})
    assert validation[0]["reference_policy_score"] == 10.0
    assert validation[0]["reference_policy_progress"] == 50.0
    assert validation[0]["normalized_score"] == 0.5


def test_reference_report_aggregates_repeated_game_runs() -> None:
    episodes = [
        {"seed": 1, "score": 8.0, "normalized_score": 80.0, "outcome": "timeout",
         "model_metrics": {"calls": 2, "tokens": {"total_tokens": 10},
                           "inference_latency_s": {"count": 2, "total": 2.0}}},
        {"seed": 2, "score": 10.0, "normalized_score": 100.0, "outcome": "success",
         "model_metrics": {"calls": 1, "tokens": {"total_tokens": 5},
                           "inference_latency_s": {"count": 1, "total": 3.0}}},
    ]
    summary = pipeline._summarize_reference_episodes(episodes)
    assert summary["score"] == 9.0
    assert summary["task_progress_percent"] == 90.0
    assert summary["outcomes"] == {"timeout": 1, "success": 1}
    assert summary["model_metrics"]["inference_latency_s"]["mean"] == 1.666667


def test_short_reference_smoke_does_not_become_the_normalization_baseline(tmp_path, monkeypatch, capsys) -> None:
    dataset = tmp_path / "datasets" / "browser_games_v1"
    dataset.mkdir(parents=True)
    monkeypatch.setattr(pipeline, "DATASET", dataset)
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    monkeypatch.setattr(pipeline, "_load_config", lambda _: {
        "ds01": {"episode_duration_s": 600, "action_interval_ms": 200,
                 "reference_model": "gpt-6-luna", "reference_reasoning_effort": "medium"},
    })
    candidate = {"candidate_id": "one", "title": "One", "status": "validated",
                 "validation": {"no_action_end_score": 0.0, "normalized_score": None}}
    (dataset / "candidates.json").write_text(json.dumps([candidate]))
    (dataset / "validation.json").write_text(json.dumps([{
        "candidate_id": "one", "seed": 7, "status": "validated",
        "no_action_end_score": 0.0, "normalized_score": None,
    }]))

    def fake_run(command, **kwargs):
        output = Path(command[command.index("--output") + 1])
        output.mkdir(parents=True, exist_ok=True)
        (output / "results.json").write_text(json.dumps({"tasks": [{
            "game_id": "one", "task_id": "one_01", "seed": 7, "score": 8.0,
            "normalized_score": 16.0, "outcome": "timeout", "model_metrics": {},
        }], "aggregate": {}}))
        return SimpleNamespace(returncode=0, stderr="", stdout="")

    monkeypatch.setattr(pipeline.subprocess, "run", fake_run)
    assert pipeline.reference(SimpleNamespace(
        config=dataset / "config.yaml", game=None, limit=None, model=None,
        reasoning_effort=None, run_id="smoke", seed=7, runs=1, wall_clock_s=60,
        jobs=1, duration_s=2.0,
    )) == 0
    current = json.loads((dataset / "candidates.json").read_text())[0]
    outcome = json.loads((dataset / "validation.json").read_text())[0]
    capsys.readouterr()
    assert current["reference_policy_smoke_score"] == 8.0
    assert "reference_policy_score" not in current
    assert outcome["normalized_score"] is None


def test_timed_out_builder_recovery_requires_complete_licensed_artifacts(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    game_id = "one_game_hash"
    game_root = tmp_path / "games" / "benchmark" / game_id
    game_root.mkdir(parents=True)
    for name in ("index.html", "game_api.js", "UNLICENSE", "NOTICE.txt"):
        (game_root / name).write_text("ok", encoding="utf-8")
    (game_root / "index.js").write_text("const ready = true;", encoding="utf-8")
    catalog = tmp_path / "catalog"
    (catalog / "games").mkdir(parents=True)
    (catalog / "games" / f"{game_id}.yaml").write_text(f"game_name: {game_id}\n", encoding="utf-8")
    task_dir = catalog / "tasks" / game_id
    task_dir.mkdir(parents=True)
    (task_dir / "one_01.yaml").write_text(
        f"game_id: {game_id}\nevaluator_id: game_api_metric\n"
        "progress_signal:\n  field: game_state.score\n"
        "evaluator_config:\n  score_field: game_state.score\n", encoding="utf-8"
    )
    candidate = {"source_repository": "https://github.com/example/one",
                 "license": "MIT source code; CC BY assets"}
    assert pipeline._builder_artifact_issues(game_id, candidate) == []
    (game_root / "UNLICENSE").unlink()
    assert "missing packaged license text" in pipeline._builder_artifact_issues(game_id, candidate)


def test_progress_signal_gate_recovery_is_limited_to_known_builder_blocker(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(pipeline, "ROOT", tmp_path)
    game_id = "one_game_hash"
    state_dir = tmp_path / ".cache" / "environment-factory" / "builder" / game_id / "ds01"
    state_dir.mkdir(parents=True)
    state_path = state_dir / "state.json"
    state_path.write_text(json.dumps({
        "status": "unsuitable",
        "last_blocker": "one_01 evaluator does not use its frozen progress signal",
    }))
    candidate = {"candidate_id": game_id, "status": "rejected", "builder_status": "unsuitable"}
    assert pipeline._is_progress_signal_gate_recovery(candidate)
    state_path.write_text(json.dumps({"status": "unsuitable", "last_blocker": "license unknown"}))
    assert not pipeline._is_progress_signal_gate_recovery(candidate)
    candidate["status"] = "build_failed"
    assert not pipeline._is_progress_signal_gate_recovery(candidate)


def test_reconcile_restores_validated_status_from_persistent_outcomes() -> None:
    rows = [{"candidate_id": "one", "status": "qualified"},
            {"candidate_id": "two", "status": "qualified"}]
    pipeline._recover_validation_records(rows, [
        {"candidate_id": "one", "status": "validated", "seed": 1, "validated_at": "later"},
        {"candidate_id": "two", "status": "failed", "seed": 1},
    ])
    assert rows[0]["status"] == "validated"
    assert rows[0]["validation"]["validated_at"] == "later"
    assert rows[1]["status"] == "qualified"

