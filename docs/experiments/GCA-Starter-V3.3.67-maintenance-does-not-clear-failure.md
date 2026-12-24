# GCA Starter V3.3.67 — Maintenance reward does not clear explicit failure

## Finding

The V3.3.66 R01 Cavebots trace records `Unreachable block` for a verified left
click at 33.2s. At 34.0s, the unchanged Energy indicator has `maintain`
semantics and is credited to the same script. The CPU's positive-reward path
then clears that script's explicit failure exclusion even though the resource
did not improve.

## Correction

The existing objective maintenance reward remains available for CPU learning.
It no longer resolves an explicit failure. Only positive progress with an
increasing, decreasing or target-range objective can clear the failure
exclusion. Score and visual reward behavior is unchanged.

## Verification

- Added a regression that applies unchanged Energy maintenance reward to a
  penalized script and asserts its failure exclusion remains. It failed before
  the code change.
- Gameplay, script-execution and version suites: 305 passed.
- `git diff --check`: passed.
- Exact-setting Cavebots FastEval3 completed 3/3: raw 184/175/162, normalized
  mean 0.289444 (SD 0.018434); response P50/P95 5.068079/7.013020 s.
  Artifact: `data/experiments/v3367-20261224_023500-gcastarter/`.
- Compared with current V3.3.66 (n=3, mean 0.287222), delta +0.002222,
  p=0.512812. Compared with pooled best V3.3.60 (n=6, mean 0.332778), delta
  -0.043333, p=0.123590. The postmortem decision is retain; no score
  improvement is established. V3.3.60 remains best-performing.
- Trace check: across the three runs, 328 explicit failure-feedback events
  were followed by zero accepted CPU/strategic proposals containing the same
  exact failed physical input. This confirms the intended runtime behavior in
  these traces, not a score gain.
- Postmortem: `data/experiments/v3367-20261224_023500-gcastarter/postmortem/postmortem.md`.

## Matched confirmation

- A second exact-setting FastEval3 completed 3/3: raw 207/156/143, normalized
  mean 0.281111 (SD 0.055386); response P50/P95 5.080006/7.463651 s.
  Artifact: `data/experiments/v3367-20261224_030112-gcastarter/`.
- Pooled V3.3.67 results: mean 0.285278 (n=6, SD 0.037792). Against the
  V3.3.58 exact-setting baseline (n=3, mean 0.265000), p=0.614117 for the
  candidate being lower. Against V3.3.60 best (n=6, mean 0.332778), p=0.111338.
  Neither comparison establishes a score change. V3.3.67 remains current;
  V3.3.60 remains best.
- Confirmation postmortem:
  `data/experiments/v3367-20261224_030112-gcastarter/postmortem/postmortem.md`.

