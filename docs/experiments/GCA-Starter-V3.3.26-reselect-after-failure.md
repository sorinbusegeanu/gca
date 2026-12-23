# GCA Starter V3.3.26 — Reselect after explicit failure

## Root cause

V3.3.25's Cavebots trace recorded 33 applied failure-penalty events, yet in 11/30 cases the next actual selection chose a penalized arm. `penalize_action()` updated UCB statistics but left the arm eligible for the next selection; a favorable previous mean could keep it at the top.

## Change and validation

Explicit failure feedback now invalidates the current arm and excludes it for the next selection. If that leaves no eligible arm, the explorer falls back to the available pool so gameplay does not stop. A focused test gives the failed arm a very high prior reward and verifies that the next action is an alternative.

- Focused GCA CPU/gameplay/version tests: **269 passed**.
- Run `v3326-20261223_053011-gcastarter` completed with postmortem.

| Game | Raw | Normalized |
|---|---:|---:|
| Asteroid Capitalist | 430 | 0.074653 |
| Blarglike | 4 | 0.003330 |
| Cavebots | 99 | 0.165000 |
| Off Line | 53 | 0.067862 |
| **Aggregate** | — | **0.077711** |

The aggregate rose 0.010202 from V3.3.25's 0.067510, but this is one unpaired run. Trace review found that 11/30 next actual selections still matched a penalized arm: invalidating the current selection was insufficient because its UCB estimate could remain high. V3.3.27 adds a one-selection exclusion while preserving fallback when the pool has no alternative. Score impact is not established.
