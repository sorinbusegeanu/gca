from __future__ import annotations

import asyncio
import hashlib
from io import BytesIO

from PIL import Image
import pytest

from catalog.games._base import RoleControls
from env.action_executor import ActionExecutor
from env.browser_manager import BrowserConfig, BrowserGameManager
from env.game_launcher import GameLauncher
from gca.gga import load_practice_games, normalize_gga_score
from gca.gga_benchmark import (
    SCORE_READ_SCRIPT,
    _adapt_gga_actions,
    _adapt_compiled_macro,
    _prepare_game_directory,
    _score_improves,
)
from harnesses.macros import MacroRuntimeConstraints, compile_typed_macro


def test_cavebots_headless_render_score_clock_and_restart() -> None:
    async def run() -> None:
        game = load_practice_games()["cavebots"]
        original_wasm = game.directory / "main.wasm"
        assert hashlib.sha256(original_wasm.read_bytes()).hexdigest() == (
            "f4b41f48dbe8b2b278db62e3baf2ef9cf39cf01282b35d2fddf9c1037243d21c"
        )
        served = _prepare_game_directory("cavebots", game.directory)
        assert not (served / "local_evaluator").exists()
        launcher = GameLauncher(game_name=served.name, base_dir=served.parent)
        url = launcher.start()
        manager = BrowserGameManager(BrowserConfig(
            game_url=url,
            width=game.width,
            height=game.height,
            headless=True,
            random_seed=67,
            block_external_network=True,
        ))
        await manager.start(wait_actionable=False)
        try:
            assert manager.page is not None
            page = manager.page
            await page.wait_for_function(
                "() => !!window.__gcaCavebotsEvaluator", timeout=15_000,
            )
            executor = ActionExecutor(page, RoleControls(
                allowed_keys={"Escape", "ArrowLeft"}, allow_clicks=True,
            ))
            score_args = {"gameId": "cavebots", "elapsed": 0}
            menu_score = await page.evaluate(SCORE_READ_SCRIPT, score_args)
            assert menu_score["value"] == 0
            assert menu_score["started"] is False

            play = _adapt_gga_actions("cavebots", [{"action": "click", "x": 800, "y": 335}])[0]
            await executor.execute(play)
            await page.wait_for_timeout(1200)
            state = await page.evaluate(SCORE_READ_SCRIPT, score_args)
            assert state["active"] is True
            assert state["started"] is True
            assert state["battle_id"] == 1
            assert state["difficulty"] == 0
            assert state["evolution_rate"] == 0.8
            assert state["value"] >= 1
            assert state["value"] == int(state["creep_base_level"] // state["evolution_rate"])
            normalized = normalize_gga_score(
                state["value"], game.reference, game.direction, game.floor,
            )
            assert normalized == state["value"] / 600

            screenshot = Image.open(BytesIO(await page.screenshot())).convert("RGB").resize((160, 90))
            green_pixels = sum(
                1 for red, green, blue in screenshot.get_flattened_data()
                if green > 30 and green > red * 1.2 and green > blue * 1.1
            )
            assert green_pixels > 300, "battle view should render its green field after PLAY"

            await executor.execute({"action": "press_key", "key": "ArrowLeft", "duration": 0.2})
            first_battle_id = state["battle_id"]
            await executor.execute({"action": "press_key", "key": "Escape", "duration": 0.2})
            await page.wait_for_timeout(200)
            await executor.execute(play)
            for _ in range(20):
                restarted = await page.evaluate(SCORE_READ_SCRIPT, score_args)
                if restarted["battle_id"] > first_battle_id:
                    break
                await page.wait_for_timeout(100)
            assert restarted["battle_id"] == first_battle_id + 1
            assert restarted["value"] < state["value"]

            victory = await page.evaluate("""(reader) => {
              window.__gcaCavebotsEvaluator = {
              battle_id: 3, started: true, active: false, victory: true, defeat: false,
              difficulty: 0, creep_base_level: 0, evolution_rate: 0.8, survival_seconds: 600
              };
              return eval(reader)({gameId: 'cavebots', elapsed: 0});
            }""", SCORE_READ_SCRIPT)
            assert victory["value"] == 600
            assert victory["victory"] is True
            assert normalize_gga_score(victory["value"], game.reference) == 1.0
            assert not manager.browser_errors
        finally:
            await manager.close()
            launcher.stop()

    asyncio.run(run())


def test_cavebots_macro_adaptation_uses_click_hold_duration_and_adapted_horizon() -> None:
    click = compile_typed_macro([{"command": "click", "x": 10, "y": 20,
                                 "button": "left"}], MacroRuntimeConstraints())
    adapted = _adapt_compiled_macro("cavebots", click)
    assert adapted.actions[0]["action"] == "click_hold"
    assert adapted.actions[0]["duration"] == 0.2
    assert adapted.duration_s == 0.2

    many_clicks = compile_typed_macro(
        [{"command": "click", "x": 10, "y": 20, "button": "left"} for _ in range(26)],
        MacroRuntimeConstraints(max_commands=30),
    )
    with pytest.raises(ValueError, match="adapted macro duration"):
        _adapt_compiled_macro("cavebots", many_clicks)


def test_best_score_does_not_drop_on_new_battle_clock() -> None:
    best = None
    for score in (27, 41, 0, 4):
        if _score_improves(best, score, "maximize"):
            best = score
    assert best == 41
