from __future__ import annotations

import math

import pytest

from gca.benchmark import parser
from gca.gga import (
    GGA_DECISION_INTERVAL_S,
    OFFICIAL_GAME_ORDER,
    aggregate_gga_scores,
    game_seed,
    load_practice_games,
    next_decision_boundary,
    normalize_gga_score,
)
from gca.gga_benchmark import _game_context
from harnesses.actions import ActionContract


def test_public_practice_catalog_matches_official_four_games() -> None:
    games = load_practice_games()
    assert tuple(game_id for game_id in OFFICIAL_GAME_ORDER if game_id in games) == OFFICIAL_GAME_ORDER
    assert games["asteroid_capitalist"].width == 1600
    assert games["cavebots"].height == 900
    assert games["off_line"].width == 640
    assert games["off_line"].reference == 781


@pytest.mark.parametrize(
    ("value", "reference", "direction", "floor", "expected"),
    [
        (0, 100, "maximize", 0, 0),
        (50, 100, "maximize", 0, 0.5),
        (50, 100, "maximize", 10, 4 / 9),
        (120, 100, "maximize", 0, 1),
        (20, 40, "minimize", 0, 1),
        (80, 40, "minimize", 0, 0.5),
        (0, 40, "minimize", 0, 0),
    ],
)
def test_official_score_normalization(value, reference, direction, floor, expected) -> None:
    assert normalize_gga_score(value, reference, direction, floor) == pytest.approx(expected)


def test_official_score_normalization_rejects_invalid_values() -> None:
    with pytest.raises(ValueError, match="non-finite"):
        normalize_gga_score(math.nan, 1)
    with pytest.raises(ValueError, match="unsupported"):
        normalize_gga_score(1, 2, "sideways")


def test_aggregate_uses_unweighted_mean_and_zero_for_unscored_games() -> None:
    assert aggregate_gga_scores({"a": 1.0, "b": 0.5, "c": None}) == pytest.approx(0.5)
    assert aggregate_gga_scores({}) is None


def test_game_seed_is_stable_and_game_specific() -> None:
    assert game_seed(67, "blarglike") == game_seed(67, "blarglike")
    assert game_seed(67, "blarglike") != game_seed(67, "cavebots")
    assert game_seed(67, "blarglike") != game_seed(68, "blarglike")


def test_decision_clock_uses_next_200ms_grid_point() -> None:
    assert GGA_DECISION_INTERVAL_S == pytest.approx(0.2)
    assert next_decision_boundary(0.0) == pytest.approx(0.2)
    assert next_decision_boundary(0.199) == pytest.approx(0.2)
    assert next_decision_boundary(0.2) == pytest.approx(0.4)


def test_agent_context_has_public_brief_but_no_evaluator_metadata() -> None:
    game = load_practice_games()["asteroid_capitalist"]
    context = _game_context(game, 123, ActionContract())
    assert context.task.task_prompt.startswith("Official public GGA practice game")
    assert game.description in context.task.task_prompt
    assert "20 FPS" in context.task.task_prompt
    assert "90-second deadline" in context.task.task_prompt
    assert not hasattr(context.task, "reference")
    assert not hasattr(context.task, "raw_score")


def test_benchmark_keeps_v0_default_and_exposes_gga_suite() -> None:
    assert parser().parse_args([]).suite == "v0"
    args = parser().parse_args(["--suite", "gga-practice", "--duration-s", "5", "--runs", "2"])
    assert args.duration_s == 5
    assert args.runs == 2
