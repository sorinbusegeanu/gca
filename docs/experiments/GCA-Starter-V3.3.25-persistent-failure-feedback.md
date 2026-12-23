# GCA Starter V3.3.25 — Persistent failure feedback

## Root cause

The V3.3.24 Cavebots trace contains recurring OCR observations of `Error: can't dig here`. Gameplay deduplicated by message text and stopped associating later executions once the same text was already seen. In V3.3.25, each newly completed verified execution is correlated at most once while the visible failure persists. OCR output from the V3.3.25 trace confirms this path: 55 failure observations, 43 associated completed executions, and 33 applied penalty events.

## Validation

- Focused OCR feedback, gameplay, and version tests: **181 passed**.
- Four-game 100-second run `v3325-20261223_051635-gcastarter`: complete, postmortem complete.

| Game | Raw | Normalized |
|---|---:|---:|
| Asteroid Capitalist | 370 | 0.064236 |
| Blarglike | 2 | 0.001110 |
| Cavebots | 99 | 0.165000 |
| Off Line | 31 | 0.039693 |
| **Aggregate** | — | **0.067510** |

Aggregate score was 0.005029 below V3.3.24's 0.072539. Cavebots stayed at 99. The feedback path now applies repeated evidence, but the postmortem still shows no GPT-assessed execution outcomes and does not attribute the score difference causally.

## Follow-up

Trace inspection found a second issue: after a failure penalty, the CPU explorer can continue its currently selected arm until the normal reselection interval. V3.3.26 addresses that selection continuity defect; gameplay impact remains unvalidated.
