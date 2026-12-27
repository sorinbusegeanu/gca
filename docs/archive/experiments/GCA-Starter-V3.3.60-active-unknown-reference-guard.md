# GCA Starter V3.3.60 — Active unknown-frame reference guard

## Finding and evidence

The V3.3.59 Cavebots trace still recorded restart recovery during active play.
In episode `v3359-20261223_220551-gcastarter_r01_01_cavebots_cavebots`, the
decision at 7.2 seconds used screenshot `gga-1:cavebots:144`. That screenshot
shows CaveBots gameplay and the Energy HUD. Its PP-OCR result later reported
`active`, but the OCR publication followed the decision event. The controller
recorded the frame as `restart`; its start-reference similarity was 1.0.
The 8x6 tile similarity metric therefore cannot distinguish this initial
CaveBots screen from its active playfield.

## Correction

While the controller is active, an unknown frame can no longer be classified
from a learned recovery reference. Similarity to the initial reference also
cannot trigger a return-to-start transition unless the current OCR positively
recognizes `start`. Explicit `start` and `restart` OCR remains able to activate
recovery. This keeps the recovery controller waiting through temporary OCR
latency instead of dispatching an ungrounded restart input.

## Verification

- Added `test_active_state_does_not_use_stale_visual_reference_as_restart_evidence`.
- Confirmed the regression failed before the correction with state `restart`.
- `.venv/bin/python -m pytest tests/test_gcastarter_start_restart.py -q`:
  100 passed.
- `.venv/bin/python -m pytest tests/test_gcastarter_start_restart.py tests/test_version_registry.py -q`:
  111 passed.
- Exact supplied FastEval3 command completed all 3/3 Cavebots episodes.
- Scores: raw 276/152/151; normalized 0.460000/0.253333/0.251667;
  mean 0.321667. P50/P95 model response time 6.023977/7.118071 seconds.
- Artifacts: `data/experiments/v3360-20261223_230703-gcastarter/` and
  `abti/v3360-20261223_230703-gcastarter/`.

The first V3.3.60 run scored normalized mean 0.321667 (n=3); the matched
confirmation scored mean 0.343889 (n=3). Combined V3.3.60 mean is 0.332778
(n=6), SD 0.078561. The V3.3.59 runs pooled to mean 0.308704 (n=9), SD
0.046486. The candidate difference is +0.024074 (+7.8%); Welch one-sided
p=0.740100 for candidate < reference. This does not establish a score gain.
Against the V3.3.58 baseline mean 0.265000 (n=3), the candidate difference is
+0.067778 (+25.6%), with p=0.805322 for candidate < baseline; this also does
not establish a gain.

The second batch had raw scores 193, 202 and 224 (normalized 0.321667,
0.336667 and 0.373333), with model response P50/P95 5.906852/7.622368s.
Its artifact and ABTI report are at
`data/experiments/v3360-20261223_232625-gcastarter/` and
`abti/v3360-20261223_232625-gcastarter/`. Both V3.3.60 batches show no early
false restart. Across the six episodes, later restart transitions were
recognized and returned to active play. The first batch results and artifacts
are at `data/experiments/v3360-20261223_230703-gcastarter/` and
`abti/v3360-20261223_230703-gcastarter/`.

The score-based comparison retains V3.3.60 provisionally as the highest
observed mean, but the difference is not statistically established. More
actionable gameplay findings remain in the postmortem, so optimization
continues from this version.
