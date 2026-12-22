# GCA Starter V3.1.3 Lifecycle Recovery and Duration

## Hypothesis

Lifecycle opportunities are missed when active-screen OCR is gated on visual stability, stale execution confirmation can close a later recovery opportunity, and postmortem duration is inflated by post-game runtime events. Improving recognition and recovery correlation should make lifecycle handling more reliable; anchoring duration to gameplay evidence should make reports match the configured evaluation window.

## Changes

- Continue the existing asynchronous lifecycle OCR path on unstable active screens.
- Keep the fast whole-screen pass, then inspect OCR line candidates before accepting an active-HUD-only result. Plain grayscale and thresholded line crops preserve small overlay text.
- Recognize a Play menu when OCR sees Play together with Settings, Credits or Exit, and use the OCR token box to localize its target.
- Clear confirmed action evidence as soon as a new lifecycle transition is recognized, even if a native gameplay action is still pending.
- Compute report duration from evaluator score timestamps, falling back to observation timestamps, rather than extending through runtime teardown.

## Validation

The targeted regression tests use the retained Blarglike mission-success screenshot and Cavebots menu screenshot, simulate unstable asynchronous recognition and a pending action at a new recovery transition, and check late teardown timestamps.

The comparable four-game run uses the prior V3.1.2 configuration: Qwen4, reasoning off, strategic prompt V3, 10 scripts, 100 findings words, 10-second strategic cadence, 1-second screenshot sampling and 300 seconds per game. Results will be recorded after the run completes. Score impact remains unvalidated until then.

## Results

- Targeted and existing Starter tests: **356 passed**.
- Four-game benchmark `v313-20261222_080411-gcastarter`: **complete**, with 4/4 finite scores. Per-game normalized scores: Asteroid Capitalist 0.220486, Blarglike 0.000000, Cavebots 0.201667, Off Line 0.067862. Aggregate normalized score: **0.122504**, compared with V3.1.2's 0.107766 (**+0.014738**).
- The generated postmortem reports exactly 300.0 seconds for each game; teardown events no longer extend gameplay duration.
- Lifecycle trace counts: Asteroid Capitalist 4 started / 4 confirmed; Blarglike 1 / 1; Cavebots 0 / 0; Off Line 63 started / 62 confirmed, with one opportunity still open at the episode boundary. Off Line did not repeat the prior rapid restart confirmation burst. The current Blarglike episode did not reach a mission-success screen, so the B11 fix is confirmed by the retained screenshot regression but not by a live occurrence in this run. Cavebots likewise had no lifecycle transition during this run; the retained title-menu screenshot test confirms recognition and target localization.
- Model response P50/P95: 4.298 / 7.333 seconds. Benchmark raw results and the version row are in `data/experiments/v313-20261222_080411-gcastarter/results.md` and `docs/benchmark-results.md`.
