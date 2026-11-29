"""Evaluator-isolated, seeded input-semantics diagnostic for Blarglike.

The player-facing controller never receives the state sampled here. This utility
is for validating keyboard event delivery, game restart, and scorer readings.
"""

from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path

from catalog.games._base import RoleControls
from env.action_executor import ActionExecutor
from env.browser_manager import BrowserConfig, BrowserGameManager
from env.game_launcher import GameLauncher

ROOT = Path(__file__).resolve().parents[1]


async def diagnose(output: Path, seed: int) -> dict:
    output.mkdir(parents=True, exist_ok=True)
    launcher = GameLauncher("blarglike", base_dir=ROOT / "games/benchmark/gga-practice")
    manager = BrowserGameManager(BrowserConfig(
        game_url=launcher.start(), width=1600, height=1000, headless=True,
        random_seed=seed, block_external_network=True,
    ))
    rows: list[dict] = []
    try:
        await manager.start(wait_actionable=False)
        page = manager.page
        if page is None:
            raise RuntimeError("browser did not create a page")
        executor = ActionExecutor(page, RoleControls(allow_clicks=False))

        async def state() -> dict:
            # Deliberately evaluator-only. Never pass this result to an agent.
            return await page.evaluate("""() => {
              const g = window.global || {};
              return Object.fromEntries(['gmlplayer_score','gmlplayer_health',
                'gmlplayer_nutrients','gmlplayer_floor','gmlplayer_moves']
                .map(key => [key, g[key] ?? null]));
            }""")

        async def snapshot(label: str) -> None:
            await page.screenshot(path=str(output / f"{label}.png"))

        await snapshot("00-title")
        await executor.execute_actions([{"action": "press_key", "key": "ArrowRight", "duration": 0.05}])
        await asyncio.sleep(1.0)
        baseline = await state()
        await snapshot("01-started")
        rows.append({"mode": "single_start_press", "state": baseline})

        before = await state()
        await executor.execute_actions([{"action": "set_keys", "keys": ["ArrowRight"]}])
        await asyncio.sleep(1.0)
        await executor.release_all_inputs()
        after = await state()
        rows.append({"mode": "persistent_hold_1s", "before": before, "after": after,
                     "move_delta": (after.get("gmlplayer_moves") or 0) - (before.get("gmlplayer_moves") or 0)})

        for interval in (0.05, 0.10, 0.20, 0.30):
            before = await state()
            for _ in range(8):
                await executor.execute_actions([{"action": "press_key", "key": "ArrowRight", "duration": 0.05}])
                await asyncio.sleep(max(0.0, interval - 0.05))
            after = await state()
            rows.append({"mode": "discrete_presses", "keydown_interval_s": interval,
                         "press_count": 8, "before": before, "after": after,
                         "move_delta": (after.get("gmlplayer_moves") or 0) - (before.get("gmlplayer_moves") or 0)})

        # Exhaust the 50-move run through normal keypresses, wait for the end
        # overlay, issue the documented R restart, and wait through its transition.
        for _ in range(60):
            current = await state()
            if current.get("gmlplayer_health") == 0:
                break
            await executor.execute_actions([{"action": "press_key", "key": "ArrowRight", "duration": 0.05}])
            await asyncio.sleep(0.12)
        await asyncio.sleep(0.4)
        dead = await state()
        await snapshot("02-mission-end")
        await executor.execute_actions([{"action": "press_key", "key": "r", "duration": 0.05}])
        await asyncio.sleep(7.0)
        restarted = await state()
        await snapshot("03-after-r-restart")
        rows.append({"mode": "restart_r", "before": dead, "after_transition": restarted,
                     "restart_reset_verified": bool(
                         dead.get("gmlplayer_health") == 0 and
                         restarted.get("gmlplayer_health", 0) > 0 and
                         restarted.get("gmlplayer_moves") == 0
                     )})
    finally:
        await manager.close()
        launcher.stop()
    result = {"game": "blarglike", "seed": seed, "evaluator_state_isolated": True,
              "measurements": rows}
    (output / "diagnostic.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=3331250778)
    parser.add_argument("--output", type=Path,
                        default=ROOT / "data/experiments/V1/v4.1-blarg-input-diagnostic")
    args = parser.parse_args()
    print(json.dumps(asyncio.run(diagnose(args.output.resolve(), args.seed)), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
