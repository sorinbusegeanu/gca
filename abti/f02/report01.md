# F02 Cavebots startup investigation

## Findings

The artifacts point to two separate startup failures: the test-only click did not start the battle, and CPU exploration then clicked through menu controls without confirming which screen it was on.

### Successful startup pattern

In successful E02–E14 Cavebots episodes, the first evaluator sample showing `started=true` or `battle_id > 0` followed a left-button `click_hold` at **(800, 337.5)**. For the usual early starts, the button was held for about **0.16–0.19 s**. The first positive evaluator sample came shortly after release:

| Run | First positive evaluator sample | Click hold | Positive sample after release |
|---|---:|---:|---:|
| E02 | 13.085 s | 12.828–13.012 s | 73 ms |
| E03 | 13.092 s | 12.840–13.002 s | 90 ms |
| E04 | 13.091 s | 12.825–13.007 s | 84 ms |
| E05 | 13.080 s | 12.838–13.007 s | 73 ms |
| E06 | 13.123 s | 12.835–13.006 s | 117 ms |
| E07 | 13.092 s | 12.833–13.002 s | 90 ms |
| E08 | 13.082 s | 12.837–13.012 s | 70 ms |
| E09 | 21.109 s | 20.844–21.003 s | 106 ms |
| E10 | 40.266 s | 40.240–40.415 s | Sample occurred while held |
| E11 | 180.432 s | 179.431–179.606 s | 826 ms |
| E12 | 34.224 s | 33.831–34.013 s | 211 ms |
| E13 | 144.083 s | 144.042–144.204 s | Sample occurred while held |
| E14 | 44.345 s | 43.837–44.010 s | 335 ms |

The evaluator is sampled discretely, so these are confirmation times, not exact transition times. E02–E09 and E12/E14 show the transition was confirmed shortly after release; E10 and E13 were confirmed while the button was still down. E11 is ambiguous because an `ArrowDown` keydown followed the click and preceded confirmation.

For E02, the click was candidate `action:595865f927460bc9`, trial `f3472775afd3476a8ea409a07cc2b6e5`, execution `a42e86df63c342eaa0e3aeae36067ce7:b49d6938`, controller `hybrid-cpu-explorer-async-vlm-v3`. The pointer moved to the target before mousedown. Other early E runs used the same candidate ID and coordinates, with distinct trial and execution IDs in their traces.

This pattern strongly supports the PLAY click as the usual startup action. It does not establish that release is required: some successful samples arrived while the button was held.

### Failed F02-C sequence

The initial retained screenshot, [frame 2](</home/zodrak/gca/data/experiments/F02-C-20261205-execution-verified/episodes/F02-C-execution-verified-20261205_r01_cavebots/evidence/frame_00000002.jpg>), visibly shows the title menu and PLAY button centered at approximately **(800, 337.5)**. The recorded viewport and canvas are both 1600×900, so the requested coordinate is in the expected viewport pixel space.

The test-only click is recorded only as `test.public_ui_setup` metadata. It has no physical down/up timestamps, execution identity, or source screenshot immediately before and after it. The first scored screenshot still shows the title menu, and the evaluator reports `started=false`. Thus, the click did not start the battle, but the artifacts cannot establish whether the browser delivered its mouse events to the game handler.

The CPU then produced this sequence:

- At 12.418–12.631 s: left click at **(800, 450)**, candidate `action:53db9cdddf1388e6`. On the retained title screen, this is the **Settings** button area.
- At 12.831–13.033 s: left click at **(800, 337.5)**, candidate `action:0aeb6deb36c19cbe`.
- At 13.230–13.449 s: click at **(800, 562.5)**.
- At 13.631–13.833 s: click at **(800, 630)**.
- At 14.018–14.231 s: click at **(800, 765)**.
- At 14.432–14.659 s: another click at **(800, 450)**.
- At 14.831–15.032 s: another click at **(800, 337.5)**.

The first CPU click is strong evidence of the screen-navigation problem: it targets Settings before the later click at the title-screen PLAY coordinate. The subsequent **(800, 337.5)** click may therefore have landed on a Settings control, rather than PLAY. Later retained evidence shows the Credits screen at [frame 202](</home/zodrak/gca/data/experiments/F02-C-20261205-execution-verified/episodes/F02-C-execution-verified-20261205_r01_cavebots/evidence/frame_00000202.jpg>). The screenshots around the clicks were evicted, so the exact intermediate screen transitions cannot be verified.

The two CPU clicks at `(800, 337.5)` were physically recorded as mousedown/up events with holds of about 202 ms and 201 ms. They had no execution errors, but no battle-start sample followed. This confirms that the executor issued the inputs; it does not prove the game’s current UI interpreted them as PLAY clicks.

### Confirmed defects and remaining hypotheses

**Confirmed:** The test setup in `gca/gga_benchmark.py` waits one second, clicks, then starts the episode; it does not wait for the Cavebots evaluator/game readiness signal. By contrast, `tests/test_cavebots.py::test_cavebots_headless_render_score_clock_and_restart` waits for `window.__gcaCavebotsEvaluator` before clicking. That readiness difference is the leading explanation for the test-only click failure.

**Strongly supported:** F02 primitive exploration clicked the title screen’s Settings area before it clicked the PLAY coordinate. Because the exact intervening screenshots are missing, the claim that the later click landed on a Settings page is probable, not directly confirmed. The later Credits screenshot is consistent with unintended menu navigation.

**Not supported as a primary cause:** Coordinate conversion or action-executor regression. The viewport and canvas geometry match the screenshot, the coordinates align with PLAY, physical mouse events are present, and `env/action_executor.py` did not change between the recorded E02 and F02 source revisions.

**Unresolved, weakly supported:** Periodic capture interference with the game’s frame-polled Go/WASM input loop. E02 used continuous capture; F02 used periodic capture. However, F02 recorded no decision timeouts or execution errors, about 84 ms mean screenshot capture latency, and about 15 ms p95 decision latency. The available traces show no input-delivery failure correlated with capture. Browser focus, console errors, and exact game-handler receipt were not recorded, so this cannot be ruled out.

There is also a reproducibility limitation: both E02 and F02 configurations report dirty source trees, so their revision IDs alone do not identify the exact executable source state.

## Recommended corrections for review

- In the test-only setup path in `gca/gga_benchmark.py`, wait for the same game-readiness condition used by the Cavebots integration test before clicking. Record the click’s actual dispatch timing and capture a post-click observation before timed gameplay starts.
- In lifecycle/startup arbitration, require a fresh screenshot-grounded start action and verify the resulting screen before allowing ordinary mouse exploration to continue. This prevents a title-screen Settings click from turning later PLAY-coordinate clicks into unrelated interactions.
- For any follow-up validation, retain the screenshots around each startup input and record browser focus, mouse event acknowledgements, game readiness, and console errors. Those records are needed to distinguish a missed setup click from later menu misnavigation.

No code was changed and no gameplay was run.
