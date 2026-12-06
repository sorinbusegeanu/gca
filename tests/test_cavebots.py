from __future__ import annotations

import asyncio
import hashlib
from io import BytesIO
from pathlib import Path
import shutil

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
    _adapt_and_validate_macro,
    _adapt_compiled_macro,
    _find_visible_play_target,
    _initialize_f02_cavebots_ui,
    _prepare_game_directory,
    _score_improves,
)
from harnesses.macros import MacroRuntimeConstraints, compile_typed_macro
from harnesses.actions import ActionContract, validate_competition_actions
from harnesses.hybrid import HybridHarness
from harnesses.lifecycle import _ocr_image
from harnesses.runtime import StrategicProposal, StrategicRequest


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


def test_retained_cavebots_title_ocr_finds_play_control_in_viewport_coordinates() -> None:
    executable = shutil.which("tesseract")
    screenshot = (Path(__file__).resolve().parents[1] / "data/experiments" /
        "F02-C-20261205-execution-verified/episodes/"
        "F02-C-execution-verified-20261205_r01_cavebots/evidence/frame_00000002.jpg")
    if not executable or not screenshot.is_file():
        pytest.skip("local Tesseract or retained F02 Cavebots title evidence is unavailable")

    text = _ocr_image(screenshot, executable)
    # The general full-frame OCR pass can miss small menu text after its
    # performance downscale. Verify that it recognizes the CaveBots title;
    # the dedicated control-localizer below is responsible for PLAY itself.
    assert "CAVEBOTS" in text.upper()
    target = _find_visible_play_target(screenshot.read_bytes(), executable=executable,
                                       viewport=(1600, 900))
    assert target is not None and target["confidence"] >= 40
    x, y = target["center_viewport_px"]
    assert 750 <= x <= 850
    assert 310 <= y <= 360


def test_f02_startup_helper_uses_ocr_target_and_keeps_test_input_separate(tmp_path, monkeypatch) -> None:
    executable = shutil.which("tesseract")
    root = Path(__file__).resolve().parents[1]
    artifacts = root / "data/experiments" / \
        "F02-C-20261205-execution-verified/episodes/" \
        "F02-C-execution-verified-20261205_r01_cavebots/evidence"
    title_path = artifacts / "frame_00000002.jpg"
    battle_path = root / "data/experiments/V8.8.9-E02/" \
        "V889E02-20261204T213246Z/episodes/" \
        "V889E02-20261204T213246Z_r01_cavebots/evidence/frame_00003124.jpg"
    if not executable or not title_path.is_file() or not battle_path.is_file():
        pytest.skip("local Tesseract or retained Cavebots startup screenshots are unavailable")
    title_bytes, battle_bytes = title_path.read_bytes(), battle_path.read_bytes()

    class Mouse:
        def __init__(self, page):
            self.page = page

        async def move(self, x, y, **_kwargs):
            self.page.acks.append({"type": "mousemove", "x": x, "y": y,
                                   "trusted": True, "targetIsCanvas": True})

        async def down(self, button="left", **_kwargs):
            self.page.acks.append({"type": "mousedown", "button": 0,
                                   "trusted": True, "targetIsCanvas": True})

        async def up(self, button="left", **_kwargs):
            self.page.acks.extend([
                {"type": "mouseup", "button": 0, "trusted": True,
                 "targetIsCanvas": True},
                {"type": "click", "button": 0, "trusted": True,
                 "targetIsCanvas": True},
            ])
            self.page.started = True

    class Page:
        def __init__(self):
            self.mouse = Mouse(self)
            self.keyboard = object()
            self.acks = []
            self.started = False
            self.screenshots = 0

        async def wait_for_function(self, _script, timeout):
            assert timeout == 15_000

        async def bring_to_front(self):
            return None

        async def evaluate(self, script, argument=None):
            if "__gcaStartupInputAcks = []" in script:
                self.acks.clear()
                return None
            if "focused:document.hasFocus()" in script:
                return {"focused": True, "viewport": {"width": 1600, "height": 900},
                        "canvas": {"x": 0, "y": 0, "width": 1600, "height": 900}}
            if "__gcaStartupInputAcks || []" in script:
                return list(self.acks)
            if isinstance(argument, dict) and argument.get("gameId") == "cavebots":
                return {"started": self.started, "active": self.started,
                        "battle_id": 1 if self.started else 0,
                        "value": 1 if self.started else 0}
            raise AssertionError(f"unexpected page evaluation: {script[:80]}")

        async def screenshot(self, **_kwargs):
            self.screenshots += 1
            return title_bytes if self.screenshots <= 2 else battle_bytes

        async def wait_for_timeout(self, _ms):
            await asyncio.sleep(.01)

    page = Page()
    result = asyncio.run(_initialize_f02_cavebots_ui(
        page, controls=RoleControls(allowed_keys={"Escape", "ArrowLeft"}, allow_clicks=True),
        episode_dir=tmp_path, browser_errors=[]))
    assert result["success"] is True, result.get("error")
    assert result["visible_play_control"]["text"] == "PLAY"
    assert result["adapted_action"]["action"] == "click_hold"
    assert result["adapted_action"]["duration"] == .2
    assert {"before", "during", "after_click", "battle_confirmed"} <= set(result["screenshots"])
    assert [event["event"] for event in result["physical_input_events"]] == [
        "mousemove", "mousedown", "mouseup"]
    assert any(event["type"] == "click" and event["trusted"]
               for event in result["browser_input_acknowledgements"])
    assert result["input_excluded_from_agent_metrics"] is True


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


def test_v71_compilation_success_waits_for_runtime_adaptation_and_validation() -> None:
    harness = HybridHarness(model_id="codex-player", response_mode="v7.1-coaching")
    request = StrategicRequest("r-compile", "ep", "ep:0", 1.0, 10.0, "start")
    click = compile_typed_macro([{"command": "click", "x": 10, "y": 20,
                                 "button": "left"}], MacroRuntimeConstraints())
    proposal = StrategicProposal(request, ActionContract().normalize([]), 1.0,
        proposal_id="p-compile", macro_id="m-compile", action_program=click,
        response_mode="macro")
    harness.metrics["macro_compilation_attempts"] = 1
    assert harness.metrics["macro_compilation_successes"] == 0

    def validate(actions):
        return validate_competition_actions(actions, allow_clicks=True,
            viewport=(1280, 720)).actions

    adapted = _adapt_and_validate_macro(
        harness, proposal, click, game_id="cavebots", max_horizon_s=5.0,
        validate_action=validate)
    assert adapted.actions[0]["action"] == "click_hold"
    assert adapted.duration_s == 0.2
    assert harness.metrics["macro_compilation_successes"] == 1

    oversized = compile_typed_macro(
        [{"command": "click", "x": 10, "y": 20, "button": "left"} for _ in range(26)],
        MacroRuntimeConstraints(max_commands=30))
    failed_proposal = StrategicProposal(request, ActionContract().normalize([]), 1.0,
        proposal_id="p-oversized", macro_id="m-oversized", action_program=oversized,
        response_mode="macro")
    harness.metrics["macro_compilation_attempts"] += 1
    harness.metrics["macro_events"].append({"macro_id": "m-oversized", "state": "generated"})
    with pytest.raises(ValueError, match="adapted macro duration"):
        _adapt_and_validate_macro(
            harness, failed_proposal, oversized, game_id="cavebots", max_horizon_s=5.0,
            validate_action=validate)
    assert harness.metrics["macro_compilation_successes"] == 1
    assert harness.metrics["macro_compilation_failure_reasons"][
        "adapted macro duration 5.200s exceeds 5.000s horizon"] == 1
    assert harness.metrics["macro_events"][-1]["state"] == "compilation_failed"


def test_best_score_does_not_drop_on_new_battle_clock() -> None:
    best = None
    for score in (27, 41, 0, 4):
        if _score_improves(best, score, "maximize"):
            best = score
    assert best == 41
