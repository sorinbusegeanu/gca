# GCA Starter V3.3.12 — Process recovery evidence while OCR is pending

## Evidence and root cause

The V3.3.11 Blarglike start recovery took 12.65 seconds in one run and 48.55
seconds in another. Its traces show Start_Restart repeatedly returning early
with `OCR assessment pending` and `OCR source screenshot is stale` after recovery
input. The early returns prevented the lifecycle state machine from processing
confirmed execution feedback and visual transition evidence, although the
recovery context was already known.

## Change

During an established start/restart recovery context, an unavailable or stale
asynchronous OCR result is treated as unknown for that observation. The stale
text is not reused. Existing execution correlation and visual confirmation
logic continue, so confirmed input can advance transition assessment while OCR
runs.

## Validation

- Focused regression tests for pending and stale OCR recovery: passed (2 tests).
- Start_Restart and version suites: 105 passed; compile check passed.
- Four-game 100-second run: complete, `v3312-20261223_010006-gcastarter`.
- Scores: Asteroid Capitalist 620 raw / 0.107639 normalized; Blarglike 1 / 0; Cavebots 99 / 0.165000; Off Line 55 / 0.070423. Aggregate normalized score: 0.085765.
- Blarglike start recovery completed in 2.66 s, compared with 12.65 s and 48.55 s in the two V3.3.11 runs. Its trace recorded no OCR-pending or stale-source waits. This supports the intended lifecycle effect, though the score stayed at raw 1.
- Asteroid start still took 56.33 s. Its trace records 33 `no supported recovery control` events and four Qwen4 HTTP 502 failures before the strategic recovery click succeeded. This was an endpoint failure combined with no locally grounded recovery candidate; it is not evidence that OCR-pending handling remains blocked.
- Aggregate improved from the V3.3.11 two-run mean of 0.068358, but a single V3.3.12 run cannot establish causality.
- Full results: [`results.md`](../../data/experiments/v3312-20261223_010006-gcastarter/results.md); postmortem: [`postmortem.md`](../../data/experiments/v3312-20261223_010006-gcastarter/postmortem/postmortem.md).

## Repeat run

- Four-game 100-second run: `v3312-20261223_011206-gcastarter`.
- Scores: Asteroid Capitalist 300 raw / 0.052083 normalized; Blarglike 2 / 0.001110; Cavebots 99 / 0.165000; Off Line 26 / 0.033291. Aggregate: 0.062871.
- Blarglike start recovery again completed in 2.66 s; the trace recorded one restart taking 8.51 s. The OCR pending/stale recovery stall did not recur.
- V3.3.12's two-run aggregate mean is 0.074318. Its variability is large, so the first-run gain over V3.3.11 is not established as a stable improvement.
- Repeat results: [`results.md`](../../data/experiments/v3312-20261223_011206-gcastarter/results.md); postmortem: [`postmortem.md`](../../data/experiments/v3312-20261223_011206-gcastarter/postmortem/postmortem.md).
