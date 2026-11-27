from __future__ import annotations

import asyncio

import pytest

from catalog.games import load_game
from catalog.tasks import load_task
from env import BrowserConfig, BrowserGameManager, GameLauncher, build_task_evaluator
from env.action_executor import ActionExecutor
from env.game_launcher import append_url_suffix
from env.game_state_tracker import build_game_state_tracker
from harnesses.base import HarnessObservation
from tools.session_runner.automated import AutomatedTrajectoryRecorder


@pytest.mark.parametrize("game_id,task_id", [
    ("105_memory-match", "105_01"),
    ("107_simon-sequence", "107_01"),
])
def test_game_starts_screenshot_action_and_evaluator(game_id: str, task_id: str) -> None:
    async def run() -> None:
        game = load_game(game_id)
        task = load_task(game_id, task_id)
        launcher = GameLauncher(game_id)
        base_url = launcher.start()
        try:
            config = BrowserConfig(
                game_url=append_url_suffix(base_url, task.game_url_suffix),
                width=game.width,
                height=game.height,
                headless=True,
                random_seed=67,
                block_external_network=True,
            )
            async with BrowserGameManager(config) as browser:
                screenshot = await browser.capture_screenshot("smoke.png")
                assert screenshot.is_file() and screenshot.stat().st_size > 1000
                observation = HarnessObservation(step_index=0, t=0.0, screenshot_path=screenshot)
                assert observation.policy_state is None
                tracker = build_game_state_tracker()
                state = await tracker.capture(browser.page)
                assert isinstance(state, dict)
                recorder = object.__new__(AutomatedTrajectoryRecorder)
                recorder.tracker = tracker
                recorder._policy_state_bundle_tracker = None
                trusted_state, policy_state = await recorder._capture_state_bundle(browser.page)
                assert isinstance(trusted_state, dict)
                assert policy_state is None

                executor = ActionExecutor(browser.page, game.player.controls)
                action = {"action": "click", "x": game.width // 2, "y": game.height // 2}
                assert executor.inspect_action(action)["is_valid"]
                await executor.execute_actions([action])

                evaluator = build_task_evaluator(
                    task.evaluator_id,
                    task.evaluator_config,
                    task.task_start_score_field,
                    task.task_target_score_field,
                    max_steps=100,
                )
                score = await evaluator(state, 0, {})
                # An in-progress task is reported as unknown outcome until terminal,
                # while progress and score are already available to the evaluator.
                assert score.metrics["progress_current"] == 0.0
                assert not score.metrics.get("evaluation_runtime_issues")
        finally:
            launcher.stop()

    asyncio.run(run())
