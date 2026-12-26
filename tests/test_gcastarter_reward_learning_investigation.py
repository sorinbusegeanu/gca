"""Deterministic CPU reward-learning probes (no game runtime required).

These tests cover deterministic invocation-level reward learning for RL01-RL10.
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


def test_missing_score_is_distinct_from_attributed_measured_zero() -> None:
    explorer, _productive, ineffective = _explorer()
    explorer._score_reward([{"value": 10, "source_timestamp_s": 1.0,
        "verified_executions": []}], True)
    explorer.record_execution_attempt("zero-score", ineffective)
    explorer._score_reward([{"value": 10, "source_timestamp_s": 2.0,
        "source_observation_id": "zero-obs", "verified_executions": [{
            "execution_id": "zero-score", "arm": ineffective,
            "started_at_s": 1.1, "completed_at_s": 1.9,
            "physical_execution_status": "completed"}]}], True)
    explorer.mark_execution_terminal("zero-score", ineffective, completed_at_s=1.9)
    explorer.finalize_execution_rewards(now_s=3.9)
    explorer._score_reward([None], True)

    assert explorer.stats[ineffective] == [0.0, 1.0]
    events = explorer.take_score_debug_events()
    assert [row["attribution_status"] for row in events
        if row["event_type"] == "gcastarter.score_reward_calculated"] == [
        "baseline_initialized", "measured_zero", "missing_reading"]


def test_repeated_measured_zero_invocations_reduce_optimistic_default_reward() -> None:
    explorer, productive, ineffective = _explorer()
    for index in range(8):
        execution_id = f"ineffective-{index}"
        explorer.record_execution_attempt(execution_id, ineffective)
        explorer._credit_execution_reward(execution_id, ineffective, 0.0,
            component="objective", evidence_id=f"objective-{index}")
        explorer.mark_execution_terminal(execution_id, ineffective,
            completed_at_s=float(index))
        explorer.finalize_execution_rewards(now_s=float(index) + 2.0)
    explorer.record_execution_attempt("productive-0", productive)

    assert explorer.execution_counts[ineffective] == 8
    assert explorer.reward_update_counts[ineffective] == 8
    assert explorer._mean_reward(ineffective) < 1.0
    for index in range(8):
        execution_id = f"productive-{index}"
        explorer.record_execution_attempt(execution_id, productive)
        explorer._credit_execution_reward(execution_id, productive, 1.0,
            component="objective", evidence_id=f"good-{index}")
        explorer.mark_execution_terminal(execution_id, productive,
            completed_at_s=float(index))
        explorer.finalize_execution_rewards(now_s=float(index) + 2.0)
    assert explorer._choose(candidates=[ineffective, productive]) == productive


def test_measured_zero_updates_once_and_missing_outcome_stays_unmeasured() -> None:
    explorer, _productive, ineffective = _explorer()
    explorer.record_execution_attempt("zero-1", ineffective)
    explorer._credit_execution_reward("zero-1", ineffective, 0.0,
        component="objective", available=True, evidence_id="indicator-1")
    explorer.mark_execution_terminal("zero-1", ineffective, completed_at_s=1.0)
    explorer.finalize_execution_rewards(now_s=3.0)

    assert explorer.stats[ineffective][0] == 0.0
    assert explorer.reward_update_counts[ineffective] == 1

    missing = ("script", "missing")
    explorer.arms.append(missing)
    explorer.record_execution_attempt("missing-1", missing)
    explorer.mark_execution_terminal("missing-1", missing, completed_at_s=4.0)
    explorer.finalize_execution_rewards(now_s=6.0)
    assert missing not in explorer.stats
    assert explorer.reward_update_counts.get(missing, 0) == 0


def test_invocation_learning_is_once_per_execution_and_visual_is_separate() -> None:
    explorer, productive, _ineffective = _explorer()
    explorer.record_execution_attempt("productive-1", productive)
    for observation_id in ("obs-1", "obs-2", "obs-3", "obs-4"):
        explorer._credit_execution_reward("productive-1", productive, 0.7,
            component="visual", available=True, evidence_id=observation_id)
    explorer._credit_execution_reward("productive-1", productive, 0.8,
        component="objective", available=True, evidence_id="objective-1")
    explorer.mark_execution_terminal("productive-1", productive, completed_at_s=1.0)
    explorer.finalize_execution_rewards(now_s=3.0)

    assert explorer.reward_update_counts[productive] == 1
    assert explorer.execution_counts[productive] == 1
    assert explorer.stats[productive][0] == pytest.approx(0.8 * 0.35)
    assert explorer.visual_stats[productive][0] == pytest.approx(0.7)


def test_delayed_score_reading_uses_execution_snapshot_for_its_source_observation():
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    import queue

    policy = object.__new__(GcaStarterGameplayMixin)
    policy._score_source_lock = __import__("threading").Lock()
    policy._score_source_generations = {"score-obs": 0}
    policy._score_source_execution_snapshots = {"score-obs": ({
        "execution_id": "exec-delayed", "arm": ("script", "productive"),
        "started_at_s": 1.0, "completed_at_s": 2.0,
        "physical_execution_status": "completed"},)}
    policy._pending_score_results = queue.SimpleQueue()
    source = SimpleNamespace(observation_id="score-obs", timestamp_s=2.5,
        recognition=None, regions=(), objective_indicators=(), image_size=None)
    GcaStarterGameplayMixin._receive_score_result(policy, 12, source)
    result = policy._pending_score_results.get_nowait()

    assert result[8] == ({"execution_id": "exec-delayed",
        "arm": ("script", "productive"), "started_at_s": 1.0,
        "completed_at_s": 2.0, "physical_execution_status": "completed"},)
    explorer, productive, _ineffective = _explorer()
    explorer.last_cumulative_score = 10
    explorer.last_score_source_timestamp = 1.0
    explorer._score_reward([{"value": 12, "source_timestamp_s": 2.5,
        "source_observation_id": "score-obs", "verified_executions": result[8]}], True)
    assert explorer._execution_reward_components["exec-delayed"]["components"]["score"] == .02


def test_delayed_indicator_reading_uses_its_source_execution_snapshot():
    from agents._gcastarter.gameplay import GcaStarterGameplayMixin
    import queue
    import threading

    snapshot = ({"execution_id": "exec-indicator", "arm": ("script", "productive"),
        "script_id": "productive", "started_at_s": 1.0, "completed_at_s": 2.0,
        "physical_execution_status": "completed"},)
    policy = object.__new__(GcaStarterGameplayMixin)
    policy._score_source_lock = threading.Lock()
    policy._indicator_source_generations = {"indicator-obs": 0}
    policy._indicator_source_execution_snapshots = {"indicator-obs": snapshot}
    policy._indicator_source_definitions = {"indicator-obs": []}
    policy._pending_indicator_results = queue.SimpleQueue()
    source = SimpleNamespace(observation_id="indicator-obs", timestamp_s=2.5)
    health = SimpleNamespace(measurements={"indicators": [{"name": "ore", "value": 3}]})

    GcaStarterGameplayMixin._receive_indicator_result(policy, health, source)
    result = policy._pending_indicator_results.get_nowait()
    assert result[-1] == snapshot


def test_equal_absolute_score_gains_have_equal_reward_at_different_score_levels():
    rewards = []
    for base in (100.0, 1000.0):
        explorer, productive, _ineffective = _explorer()
        explorer.last_cumulative_score = base
        explorer.last_score_source_timestamp = 1.0
        reading = {"value": base + 10, "source_timestamp_s": 2.0,
            "source_observation_id": "score-obs", "verified_executions": [{
                "execution_id": "score-exec", "arm": productive,
                "started_at_s": 1.1, "completed_at_s": 1.9,
                "physical_execution_status": "completed"}]}
        explorer._score_reward([reading], True)
        rewards.append(explorer._execution_reward_components["score-exec"]
            ["components"]["score"])

    assert rewards == pytest.approx([0.1, 0.1])


def test_ucb_prefers_repeated_productive_invocations_over_measured_zero():
    explorer, productive, ineffective = _explorer()
    for index in range(6):
        execution_id = f"good-{index}"
        explorer.record_execution_attempt(execution_id, productive)
        explorer._credit_execution_reward(execution_id, productive, 1.0,
            component="objective", available=True, evidence_id=f"good-o-{index}")
        explorer.mark_execution_terminal(execution_id, productive,
            completed_at_s=float(index))
        explorer.finalize_execution_rewards(now_s=float(index) + 2)
    for index in range(6):
        execution_id = f"bad-{index}"
        explorer.record_execution_attempt(execution_id, ineffective)
        explorer._credit_execution_reward(execution_id, ineffective, 0.0,
            component="objective", available=True, evidence_id=f"bad-o-{index}")
        explorer.mark_execution_terminal(execution_id, ineffective,
            completed_at_s=float(index))
        explorer.finalize_execution_rewards(now_s=float(index) + 2)

    assert explorer.stats[productive][0] > explorer.stats[ineffective][0]
    assert explorer._choose(candidates=[ineffective, productive]) == productive
    selections = [explorer._choose(candidates=[ineffective, productive])
        for _ in range(100)]
    assert selections.count(productive) > selections.count(ineffective)


def test_productive_and_harmful_objective_measurements_are_signed_and_normalized() -> None:
    explorer, productive, ineffective = _explorer()
    for arm, before, after, sign in (
        (productive, 100, 120, 1), (ineffective, 100, 80, -1),
    ):
        change = {"previous_value": before, "current_value": after,
            "indicator_kind": "resource",
            "normalization_scale": 100.0,
            "progress_attribution": "action-associated",
            "reward_semantics": {"direction": "increase"},
            "executions": [{"execution_id": arm[1], "script_id": arm[1],
                "physical_execution_status": "completed"}]}
        reward = explorer._indicator_rewards([change])[arm][0]
        assert np.sign(reward) == sign
        expected = abs(after - before) / 100.0
        assert abs(reward) == pytest.approx(expected)


def test_score_credit_uses_fixed_normalization_as_cumulative_score_grows() -> None:
    explorer, productive, _ineffective = _explorer()
    explorer.last_cumulative_score = 1000
    explorer.last_score_source_timestamp = 1.0
    reading = {"value": 1010, "source_timestamp_s": 2.0,
        "source_observation_id": "obs-2", "verified_executions": [{
            "execution_id": "exec-1", "arm": productive,
            "started_at_s": 1.1, "completed_at_s": 1.8}]}
    explorer._score_reward([reading], True, reward_weight=0.5)
    explorer.mark_execution_terminal("exec-1", productive, completed_at_s=1.8)
    explorer.finalize_execution_rewards(now_s=3.8)

    # A fixed episode scale maps +10 to 0.1, then applies the fixed 0.50 share.
    assert explorer.stats[productive][0] == pytest.approx(0.5 * 0.1)
    assert explorer.stats[productive][1] == 1

