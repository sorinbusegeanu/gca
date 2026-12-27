# GCA Starter V3.3.27 — Exclude penalized arm once

## Change

V3.3.26 invalidated the current arm on direct OCR failure evidence, but its UCB score could immediately select that arm again. V3.3.27 excludes directly penalized arms from the next selection; it restores the candidate pool if no alternative exists.

## Validation

- Focused GCA CPU, gameplay, and version tests: **269 passed**.
- Run `v3327-20261223_054348-gcastarter` completed with postmortem.

| Game | Raw | Normalized |
|---|---:|---:|
| Asteroid Capitalist | 200 | 0.034722 |
| Blarglike | 2 | 0.001110 |
| Cavebots | 99 | 0.165000 |
| Off Line | 21 | 0.026889 |
| **Aggregate** | — | **0.056930** |

The aggregate was 0.020781 below V3.3.26's 0.077711. In Cavebots, 18 failure penalties were applied; none of the 18 next actual selections (excluding native-continuation `none` events) selected a penalized arm, compared with 11/30 in V3.3.26. This confirms the selection correction. Overall score fell and no causal score benefit is established.
