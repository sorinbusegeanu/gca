# GCA Starter V1.2.6 — gameplay F/G and Agent57 D/E prompt profiles

## Changes

- Added gameplay prompt F for explicit player, cursor, target and obstacle grounding, and prompt G for immediate-objective planning and press/hold timing.
- Both gameplay variants use D's six-step schema, reasoning-off setting, temperature 0 and 256-token cap.
- Added Agent57 prompt D for concise score extraction and prompt E for explicit evidence matching and current-versus-historical score selection.
- Both score-reader variants use B's structured score schema, reasoning-off setting, temperature 0 and 128-token cap.
- Added runtime selector choices F/G and D/E while retaining D/B defaults.
- Advanced the standalone evaluator to V0.5.0 and registered `V1.2.6-GCA-Starter`.

## Offline comparison

Run gameplay D/F/G and Agent57 B/D/E on the shared recorded dataset:

```bash
.venv/bin/python -m tools.gcastarter_llm_eval \
  --all --variants D F G --agent57-variants B D E
```

Run `gcastarter_llm_eval` V0.5.0 on dataset `gcastarter-prompt-eval-40-v2` with Qwen3.5-0.8B and the GPT-6-Luna medium vision judge. Results are in `data/experiments/GCA-Starter/offline-eval/V0.5.0/20261219_074151/summary.md`.

| Metric | D | F | G | B (Agent57) | D (Agent57) | E (Agent57) |
|---|---:|---:|---:|---:|---:|---:|
| Valid responses (%) | 87.5 | 80.0 | 80.0 | 100.0 | 100.0 | 92.5 |
| Appropriate actions (%) | 47.5 | 50.0 | 45.0 | — | — | — |
| Vision quality (/5) | 1.46 | 1.46 | **1.50** | — | — | — |
| Correct scores (%) | — | — | — | 52.2 | **56.5** | **56.5** |
| Correct abstentions (%) | — | — | — | **76.5** | 0.0 | 14.3 |
| P99 latency (ms) | 1054.8 | 861.9 | 856.8 | 223.8 | 132.3 | 345.3 |

The evaluator selected gameplay G by vision quality and Agent57 B by the mean of score accuracy and correct-abstention accuracy. G had eight truncated responses out of 40; D had five. The score-reader D and E prompts improved exact score accuracy on visible-score scenarios but substantially reduced correct abstentions.

## Live Starter prompt selection

The live full-suite prompt experiment ran with:

```bash
.venv/bin/python -m tools.gcastarter \
  --model qwen3.5-0.8B --use-agent57 \
  --gameplay-prompt-variant G --agent57-prompt-variant B \
  --debug --duration 300
```

Run: `gcastarter-20261219_065144`. The previous same-day four-game run was `gcastarter-20261219_061847`.

| Game | Previous run normalized | G/B run normalized | Difference |
|---|---:|---:|---:|
| Asteroid Capitalist | 0.095486 | 0.142361 | +0.046875 |
| Blarglike | 0.000000 | 0.001110 | +0.001110 |
| Cavebots | 0.498333 | 0.158333 | -0.340000 |
| Off Line | 0.120359 | 0.104994 | -0.015365 |
| **Overall** | **0.178544** | **0.101699** | **-0.076845** |

The G/B run improved Asteroid Capitalist, while the large Cavebots decrease lowered the aggregate. This is an observed single-run difference, not a repeated or statistically controlled estimate. The prior run's configuration recorded GameScaling's default model alias; the new run recorded `Qwen/Qwen3.5-0.8B`, which the owner confirmed is the model served by the local vLLM endpoint.

Post-run ABTI is under `data/experiments/GCA-Starter/V1.2.6/gcastarter-20261219_065144/abti/gcastarter-G-B-20261219_065144/`. It marks the configuration invalid because the registered benchmark profile expects `gpt-6-luna`, while this explicit prompt run used Qwen. Treat the scores above as run observations, not a valid profile-matched benchmark comparison. ABTI also found one Blarglike inference failure, one Off Line decision timeout, action-accounting and visual-assessment instrumentation defects, and an incomplete inference investigation; these findings do not establish the cause of the Cavebots score change.

## Validation

- The full 40-scenario offline comparison and four-game 300-second G/B run completed.
- The benchmark recorded overall normalized score 0.101699 and model-response P99 0.730220 s.
- ABTI completed 51 checks; configuration validity is `invalid` for the profile/model mismatch above, and the inference issue investigation remains incomplete.
