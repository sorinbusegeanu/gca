# GCA Starter V3.3.13 — Avoid rewarding passive animation for idle scripts

## Evidence and root cause

V3.3.12 source review found that `NotebookExplorer.observe()` always converted
pixel change and visual novelty into arm reward. An idle script could therefore
gain reward from ambient animation even though it produced no input. This is a
confirmed attribution defect in the feedback mechanism; its frequency in live
episodes was not isolated by the available run evidence.

## Change

The gameplay feedback path now supplies the prior verified script step's input
state. Idle steps receive no pixel-change or novelty reward. Score-delta reward
continues to be processed independently, so objective progress is retained.
Existing CPU and strategic script selection mechanisms are unchanged.

## Validation

- Focused gameplay tests: 251 passed.
- Four-game 100-second evaluation: `v3313-20261223_012759-gcastarter`.
- Scores: Asteroid Capitalist 610 / 0.105903 normalized; Blarglike 2 / 0.001110; Cavebots 90 / 0.150000; Off Line 38 / 0.048656. Aggregate: 0.076417; model response P50 7.54 s, P95 9.30 s.
- The aggregate is 0.0021 above the V3.3.12 two-run mean (0.074318), but a single run cannot establish a score effect. Blarglike stayed at raw 2 and Cavebots plateaued, so no broad improvement is demonstrated.
- The same postmortem reported Blarglike P09 max 97.74 s despite its trace's actual submissions being spaced about 5.75–10.51 s apart. This is corrected in V3.3.14.
- Run results: [`results.md`](../../data/experiments/v3313-20261223_012759-gcastarter/results.md); postmortem: [`postmortem.md`](../../data/experiments/v3313-20261223_012759-gcastarter/postmortem/postmortem.md).
