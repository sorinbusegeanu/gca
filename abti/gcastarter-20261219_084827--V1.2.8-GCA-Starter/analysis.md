# V1.2.8 — LLM and Agent57 Contribution

Run `gcastarter-20261219_084827` used gameplay prompt D and Agent57 prompt B with Qwen3.5-0.8B. Overall normalized score was **0.185923**. Per-game results: Asteroid Capitalist 720 / 0.125000; Blarglike 1 / 0.000000; Cavebots 246 / 0.410000; Off Line 94 / 0.120359.

## 1. Gameplay LLM

| Game | Requests | Valid responses | Executed LLM actions | Executed CPU actions |
|---|---:|---:|---:|---:|
| Asteroid Capitalist | 183 | 183 | 102 | 170 |
| Blarglike | 342 | 342 | 176 | 85 |
| Cavebots | 211 | 211 | 107 | 93 |
| Off Line | 394 | 394 | 204 | 153 |

Valid means a response was parsed and passed action validation; empty responses are included as valid parses but produced no action. There were no 404s. Executed actions count started high-level action commands; CPU combines explorer, repetition fallback and opener actions. Arbitration selected the CPU-family strategy despite a fresh model proposal in 660 / 676 / 637 / 690 decisions respectively (game order above); this includes decisions with no executable CPU action, so it is not an executed-override count.

## 2. Agent57

| Game | Correct score readings (%) | Attributed rewards | Successful replays |
|---|---:|---:|---:|
| Asteroid Capitalist | 85.2% (138/162) | 0 | 0 |
| Blarglike | 98.9% (184/186) | 0 | 0 |
| Cavebots | N/A (188/188 missing) | 0 | 0 |
| Off Line | 67.9% (125/184) | 0 | 0 |

“Correct” is exact agreement with the nearest evaluator score sample (all matched within 0.6 s), not a complete visual audit. Screenshots confirm concrete Asteroid errors: at 30.8 s, extraction event 555 read `90` while screenshot `gcastarter_debug/gcastarter-20261219_084827_r01_01_asteroid_capitalist_Asteroid Capitalist/screenshots/gga-1_asteroid_capitalist_616.jpg` shows `$0`; at 43.6 s, event 779 read `$560` while screenshot `gcastarter_debug/gcastarter-20261219_084827_r01_01_asteroid_capitalist_Asteroid Capitalist/screenshots/gga-1_asteroid_capitalist_872.jpg` shows `$60`. Event 4202 read `$720` correctly from the terminal screenshot `gcastarter_debug/gcastarter-20261219_084827_r01_01_asteroid_capitalist_Asteroid Capitalist/screenshots/gga-1_asteroid_capitalist_4808.jpg`. Cavebots’ sampled HUD shows Energy, Iron and Stone but no explicit score label; the reader abstained throughout, so its agreement with evaluator score 246 cannot be measured from these readings.

The reward loop assigned no reward to any strategy. All action confirmations were recorded as `confirmed=false`, reason `no_actions_reported`, and `agent57_action_registered=false`, despite successful execution events. Consequently score changes had no overlapping confirmed actions for attribution. All replay checks reported `no_positive_reward_sequences`; zero sequences were stored or replayed.

## 3. Strategy Effectiveness

Attributed reward and mean reward were zero for every strategy: no rewards entered Agent57’s learner.

| Game | Strategy | Selection count | Attributed reward | Mean reward |
|---|---|---:|---:|---:|
| Asteroid Capitalist | CPU | 15 | 0 | 0 |
| Asteroid Capitalist | VLM | 16 | 0 | 0 |
| Asteroid Capitalist | Hybrid | 14 | 0 | 0 |
| Asteroid Capitalist | Repetition | 15 | 0 | 0 |
| Blarglike | CPU | 15 | 0 | 0 |
| Blarglike | VLM | 16 | 0 | 0 |
| Blarglike | Hybrid | 14 | 0 | 0 |
| Blarglike | Repetition | 15 | 0 | 0 |
| Cavebots | CPU | 15 | 0 | 0 |
| Cavebots | VLM | 16 | 0 | 0 |
| Cavebots | Hybrid | 14 | 0 | 0 |
| Cavebots | Repetition | 15 | 0 | 0 |
| Off Line | CPU | 15 | 0 | 0 |
| Off Line | VLM | 16 | 0 | 0 |
| Off Line | Hybrid | 14 | 0 | 0 |
| Off Line | Repetition | 15 | 0 | 0 |

Each game had 60 strategy-boundary selections with the same counts. The UCB means and accumulated rewards remained zero; selection was driven by exploration bonuses, with no adaptation toward productive strategies.

## 4. Observed LLM Interventions

| Game | Timestamp | Action | Observed outcome | Score change |
|---|---:|---|---|---:|
| Asteroid Capitalist | 35.4 s | Hold `A` + left mouse at (800,250); arbitration event 631 selected the model action. | The request’s screenshot history ends at frame 648 ([screenshot](../data/experiments/GCA-Starter/V1.2.8/gcastarter-20261219_084827/gcastarter_debug/gcastarter-20261219_084827_r01_01_asteroid_capitalist_Asteroid%20Capitalist/screenshots/gga-1_asteroid_capitalist_648.jpg)), showing active play and score `$0`. Evaluator score rose from 0 to 20 by 39.2 s and later reached 310 by 83.2 s under mixed CPU/LLM control. This is temporal association, not isolated LLM causation. | +20 shortly after |
| Asteroid Capitalist | 110.4 s | Left mouse at (320,750); event 1940. | The request screenshot `gga-1_asteroid_capitalist_2152.jpg` already shows the terminal screen and `$310`; this click missed the visible Play button. Score stayed 310 through 114.2 s. It was ineffective; the later restart and subsequent score cannot be attributed to it. | 0 |
| Blarglike | 2.4 s | Hold `ArrowRight`; event 46. | Evaluator score changed 0→1 by 3.2 s. The model acted during this interval, but CPU actions also ran, so contribution is not isolated. The gameplay request history includes frames 8–20, with the final frame at `screenshots/gga-1_blarglike_20.jpg`. | +1 shortly after |
| Cavebots | 4.6 s | Hold `QWER`, mouse at (591,420); event 76. | Evaluator score rose 4→5 by 5.4 s, then increased almost exactly +1 per second for the rest of the episode. This regular progression does not establish an LLM effect; the request screenshot history includes `screenshots/gga-1_cavebots_60.jpg`. | +1 shortly after |
| Off Line | 1.8 s | Hold `ArrowDown` + `Space`; event 34. | Evaluator score rose 3→9 by 2.2 s. Other control was active in the episode; this correlation does not isolate the model action. The request screenshot history includes `screenshots/gga-1_off_line_20.jpg`. | +6 shortly after |

Trace evidence is in each game’s `gcastarter_debug/<episode>/events.jsonl`; event sequence numbers above are from the corresponding per-game file. Screenshot references resolve under that episode’s `screenshots/` directory. The Asteroid score comparison uses evaluator samples in `episodes/*asteroid_capitalist*/trace.jsonl` and the visible HUD screenshots.

## 5. Conclusions

- **Verified gameplay LLM contribution:** The model returned valid responses and its actions were selected and executed in all four games (102–204 high-level actions each). Near-term score rises followed some interventions, but overlapping CPU control prevents attributing those gains exclusively to the LLM. The trace verifies participation, not causal score gain.
- **Verified Agent57 contribution:** None. It registered no confirmed actions, assigned no rewards, learned no strategy values and replayed no sequences.
- **CPU-driven achievements:** CPU actions ran throughout: 85–170 high-level actions per game. Cavebots’ near-deterministic +1/sec score progression is especially consistent with ongoing gameplay but cannot be partitioned between CPU and LLM from these traces. Asteroid’s 720 is confirmed by the terminal screenshot and evaluator trace; it was achieved during mixed control. The score had reached 720 by 220.2 s, before subsequent model actions on the terminal screen. Neither CPU nor LLM can be credited with the 720 independently from this run.
- **Main remaining issues:** Action confirmation is not connected to actual execution, blocking all reward attribution and replay. Score extraction has screenshot-confirmed overreads, and Agent57 did not obtain any Cavebots score readings. CPU-family arbitration frequently took priority even when a model proposal was available.
- **Recommended next experiment:** Repair action-to-Agent57 confirmation and score/action interval correlation before testing adaptive strategy learning; retain screenshot-grounded score validation for Asteroid and improve score observability for Cavebots. Compare gameplay with the same duration and game setup to isolate prompt effects.
