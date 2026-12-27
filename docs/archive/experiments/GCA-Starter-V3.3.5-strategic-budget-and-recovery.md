# GCA Starter V3.3.5 — Strategic request budget and recovery grounding

## Evaluation

Run: `v335-20261222_230309-gcastarter`. Configuration matched the requested V3 Qwen4 settings (reasoning off, 10 scripts, 100 findings words, 10-second cadence, 1-second screenshot sampling, 100 seconds per game).

| Game | Raw score | Normalized score | Model requests | Responses |
|---|---:|---:|---:|---:|
| Asteroid Capitalist | 0 | 0.000000 | 12 | 11 |
| Blarglike | 2 | 0.001110 | 7 | 6 |
| Cavebots | 89 | 0.148333 | 1 | 1 |
| Off Line | 29 | 0.037132 | 2 | 2 |
| Aggregate | — | 0.046644 | 22 | 20 |

The aggregate is below V3.3.2 (0.049247) and V3.3.3 (0.049802). V3.3.5 repaired request preparation; score impact is negative for this run and strategic recommendations did not materially improve game scores.

## Confirmed Asteroid recovery blocker

The first recovery request used the title-screen image at observation `gga-1:asteroid_capitalist:24` (1.2 s) and returned normalized click coordinates `[0.5, 0.63]`. Tesseract recognizes the visible Play button with normalized bounds `(0.420625, 0.537, 0.579375, 0.669)`. The recommended point lies inside that button.

The full-frame OCR cache check rejects later screenshots as stale because asteroids move in the background, even though the Play button remains visually present. The trace then repeatedly records `OCR assessment pending` or `OCR source screenshot is stale`; no recovery click is dispatched after the three initial CPU fire clicks. The same grounded recommendation is repeated in later responses, but the controller's source-frame gate discards it before current-screen button grounding can execute it.

## Next correction

V3.3.6 compares a delayed click recommendation's source and current image within the OCR-recognized button region. This keeps screen changes outside the target from invalidating a visible, unchanged button; a materially changed target still fails grounding. A focused regression reproduces a changed animated background with a stable button. The four-game score impact remains unvalidated until that version is run.
