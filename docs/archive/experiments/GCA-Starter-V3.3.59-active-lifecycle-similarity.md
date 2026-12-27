# GCA Starter V3.3.59 — Active lifecycle similarity guard

## Evidence and change

The exact-setting V3.3.58 Cavebots FastEval3 baseline completed at normalized
scores 0.243333, 0.378333 and 0.173333 (mean 0.265). In each episode, the first
start recovery was followed by several restart recovery cycles within the first
12 seconds. For example, episode `v3358-20261223_214251-gcastarter_r01_01_cavebots_cavebots`
records start recovery success at 5.8 seconds, followed by restart recoveries at
6.0, 6.8, 7.8 and 10.0 seconds. PP-OCR classified observations 120–240 as
`active`; the retained screenshots show CaveBots gameplay and an `Energy` HUD.

The cause was confirmed in `StartRestart.observe()`: a visual match to the
initial reference triggered restart even when current lifecycle OCR positively
reported `active`. V3.3.59 permits the reference-similarity fallback only when
current recognition is not active. Explicit start/restart recognition remains
unchanged.

## Verification

- Added a regression that reproduces the false restart after a successful start
  while an active HUD is recognized.
- Before the fix, the regression failed with state `restart`; after the fix it
  passes with state `active` and no recovery action.
- `.venv/bin/python -m pytest tests/test_gcastarter_start_restart.py tests/test_version_registry.py -q`:
  110 passed.
- Exact-setting V3.3.59 FastEval3 score validation is pending.

## First matched score run

V3.3.59 FastEval3 completed at raw 223, 211 and 208; normalized mean
0.356667. V3.3.58 baseline raw 146, 227 and 104; normalized mean 0.265000.
The difference is +0.091667 (+34.6%). The deterministic Welch comparison
returns `retain` (p=0.866984 for candidate < reference), which only rules out
significant deterioration under the configured test; it does not establish a
statistically significant improvement. One further exact-settings V3.3.59
FastEval3 confirmation is pending. The candidate postmortem and results are in
`data/experiments/v3359-20261223_220551-gcastarter/`.

## Matched confirmation

A second V3.3.59 FastEval3 scored raw 196, 147 and 156 (normalized mean
0.277222). Pooling both V3.3.59 runs gives n=6, mean 0.316944, SD 0.052147,
versus V3.3.58 n=3, mean 0.265000, SD 0.104203. The difference is +0.051944
(+19.6%). The configured one-sided Welch test returns `retain`, p=0.757235 for
candidate < reference; this does not prove superiority.

The third matched V3.3.59 FastEval3 completed at raw 152, 193 and 181
(normalized mean 0.292222). Pooling all three candidate runs gives n=9, mean
0.308704, SD 0.046486, versus baseline n=3, mean 0.265000, SD 0.104203.
The observed difference is +0.043704 (+16.5%); the one-sided Welch result
(p=0.726546 for candidate < reference) does not establish a score improvement.

## Further trace finding

The V3.3.59 traces still contain false CaveBots restart cycles. At 7.2 seconds
in episode `v3359-20261223_220551-gcastarter_r01_01_cavebots_cavebots`, screenshot
`gga-1:cavebots:144` is visibly active gameplay with the Energy HUD. Its PP-OCR
result later classified it as `active`, but the result was published after the
7.2-second decision. The lifecycle decision recorded `restart` before that
result arrived. The initial-screen visual metric assigns the active frame
similarity 1.0, because unchanged background tiles dominate the coarse match.
Consequently, both learned-reference classification of an unknown frame and
the return-to-initial-reference fallback can infer a lifecycle state from a
visual match while the controller is already active.

V3.3.60 blocks learned visual references from changing an active controller's
unknown classification, and requires positive `start` OCR before the initial
reference can trigger a return-to-start transition. Explicit `restart` OCR
continues to activate recovery. This avoids false recovery when PP-OCR is
temporarily pending; recovery then waits for lifecycle text evidence.
