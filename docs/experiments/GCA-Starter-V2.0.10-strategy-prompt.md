# GCA Starter V2.0.10 — strategy-focused prompt variant

**Date:** 2026-12-19  
**Change type:** Strategic prompt experiment  
**Gameplay validation:** Two-game 100-second fast evaluation completed; standard benchmark not run

## Change

Adds `strategic_scripts_v2_v2.json` as an opt-in second strategic prompt. It asks
the model to identify the scoring objective, controllable player, threats and
mechanics; reason from outcomes and unresolved problems; define objectives for
new scripts; compose coordinated multi-step behaviors when appropriate; choose
duration from observed responsiveness; seek meaningful behavioral differences;
explain new-script intent in findings; and prefer behavior robust to a few seconds
of screenshot age. It explicitly states that useful behavior, not script length,
is the objective, and preserves one-step scripts when sufficient.

Use `--strategic-prompt v2` to select it. V1 remains the default. Both variants
use the same strict V2 JSON schema, script validation, priority queue and execution
path. No architecture or script executor changes were made.

Example fast evaluation:

```bash
.venv/bin/python tools/gcastarter.py --fasteval --strategic-prompt v2 --debug
```

## Validation

- Prompt-contract, variant selection, CLI forwarding, and unchanged schema tests
  pass.
- Matched fast-evaluation settings: GPT-6-Luna via Codex app-server, seed 67,
  Asteroid Capitalist and Off Line, 100 seconds each.
- Prompt V2 produced multi-step movement-and-fire scripts for Asteroid Capitalist
  and an ArrowRight correction script for OFF LINE. The consolidation review
  recommended only the short OFF LINE correction; it rejected the unproven
  Asteroid sequences.

| Game | Prompt V1 normalized | Prompt V2 normalized | Change | Prompt V2 raw |
|---|---:|---:|---:|---:|
| Asteroid Capitalist | 0.098958 | 0.053819 | -0.045139 | 310 |
| Off Line | 0.096031 | 0.062740 | -0.033291 | 49 |
| Aggregate | 0.097495 | 0.058280 | -0.039215 | — |

Each episode made three strategic requests. There were no strategic inference
failures or execution errors; Asteroid Capitalist had one decision deadline
timeout. This single fast-evaluation comparison is a regression signal, not
conclusive evidence that prompt V2 caused the score decrease. The standard
four-game benchmark and repeat runs remain untested.

Artifacts: `data/experiments/GCA-Starter/V2.0.10/gcastarter-20261219_195531/`
and `abti/gcastarter-20261219_195531--V2.0.10-GCA-Starter/`.
