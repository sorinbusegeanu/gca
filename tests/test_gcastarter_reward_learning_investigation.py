"""Deterministic CPU reward-learning probes (no game runtime required).

These tests capture the current learning semantics for the RL01-RL10 audit.
They intentionally exercise the production CPU explorer without changing it.
"""
from __future__ import annotations

from types import SimpleNamespace

import numpy as np
import pytest

from agents._gcastarter.cpu import NotebookExplorer


def _explorer() -> tuple[NotebookExplorer, tuple[str, str], tuple[str, str]]:
    explorer = NotebookExplorer(seed=19)
    explorer.reset_game({"controls": "Use A and D", "description": ""},
        allowed_keys={"a", "d"}, allow_mouse=False)
    productive = ("script", "productive")
    ineffective = ("script", "ineffective")
    explorer.arms.extend((productive, ineffective))
    return explorer, productive, ineffective


def test_missing_and_measured_zero_score_do_not_update_arm_statistics() -> None:
    explorer, _productive, ineffective = _explorer()
    explorer.arm = ineffective
    explorer._score_reward([{"value": 10, "source_timestamp_s": 1.0,
        "verified_executions": []}], True)
    explorer._score_reward([{"value": 10, "source_timestamp_s": 2.0,
        "verified_executions": []}], True)
    explorer._score_reward([None], True)

    assert ineffective not in explorer.stats
    events = explorer.take_score_debug_events()
    assert [row["attribution_status"] for row in events] == [
        "baseline_initialized", "no_score_change", "missing_reading"]


def test_repeated_ineffective_invocations_keep_optimistic_default_reward() -> None:
    explorer, productive, ineffective = _explorer()
    for index in range(8):
        explorer.record_execution_attempt(f"ineffective-{index}", ineffective)
    explorer.record_execution_attempt("productive-0", productive)

    # No score/objective/visual outcome means no stats row, so _choose still
    # substitutes the optimistic mean 1.0 despite eight completed trials.
    assert ineffective not in explorer.stats
    assert explorer.execution_counts[ineffective] == 8
    reward, updates = explorer.stats.get(ineffective, (0.0, 0.0))
    assert updates == 0
    assert reward == 0
    assert explorer._choose(candidates=[ineffective, productive]) in {
        ineffective, productive}


def test_productive_and_harmful_objective_measurements_are_signed_and_normalized() -> None:
    explorer, productive, ineffective = _explorer()
    for arm, before, after, sign in (
        (productive, 100, 120, 1), (ineffective, 100, 80, -1),
    ):
        change = {"previous_value": before, "current_value": after,
            "indicator_kind": "resource",
            "progress_attribution": "action-associated",
            "reward_semantics": {"direction": "increase"},
            "executions": [{"execution_id": arm[1], "script_id": arm[1],
                "physical_execution_status": "completed"}]}
        reward = explorer._indicator_rewards([change])[arm][0]
        assert np.sign(reward) == sign
        expected = abs(after - before) / max(abs(before), abs(after), 1)
        assert abs(reward) == pytest.approx(expected)


def test_score_credit_shrinks_as_cumulative_score_grows() -> None:
    explorer, productive, _ineffective = _explorer()
    explorer.last_cumulative_score = 1000
    explorer.last_score_source_timestamp = 1.0
    reading = {"value": 1010, "source_timestamp_s": 2.0,
        "source_observation_id": "obs-2", "verified_executions": [{
            "execution_id": "exec-1", "arm": productive,
            "started_at_s": 1.1, "completed_at_s": 1.8}]}
    explorer._score_reward([reading], True, reward_weight=0.5)

    # Existing normalization is delta / cumulative-score scale, then the fixed
    # 0.50 score share: +10 at score 1000 credits about +0.00495.
    assert explorer.stats[productive][0] == pytest.approx(0.5 * 10 / 1010)
    assert explorer.stats[productive][1] == 1

