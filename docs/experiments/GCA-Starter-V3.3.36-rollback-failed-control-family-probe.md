# GCA Starter V3.3.36 — Restore exact-signature failure exclusion

## Evidence and decision

V3.3.35's exact Cavebots benchmark completed at raw 111 / normalized 0.185.
This is below the V3.3.31 one-run baseline (191 / 0.318333) and the V3.3.32
three-run mean (223 / 0.371111). The result is one sample and does not prove the
V3.3.35 change caused the decrease.

The trace records 265 of 265 completed physical steps, 35 strategic requests,
one confirmed restart, and no valid score measurements in the current-state
records. The game ended in defeat after its observed score plateaued at 111.
OCR evidence includes repeated `can't dig here` and `Unreachable block`
messages; the report has no formal per-execution outcome classifications.
These facts do not establish whether the control-family exclusion changed the
score. Since it did not demonstrate a score improvement, restore the previous
exact-signature failure handling and retain the V3.3.32 prompt.

## Change

V3.3.36 removes the V3.3.35 family-level candidate exclusion and its execution
feedback hook. Exact failed script signatures remain excluded by the previous
mechanism. The prompt, score reward, exploration, lifecycle and strategic
inference behavior remain as in V3.3.34.

## Validation

- `.venv/bin/python -m pytest tests/test_gcastarter.py tests/test_gcastarter_gameplay_scripts.py tests/test_version_registry.py -q`: 277 passed.
- Exact supplied Cavebots benchmark completed: raw 109 / normalized 0.181667; 1/1 score coverage; 251 actions and 1021 steps; response P50 7.632563 s, P95 8.401480 s.
- Postmortem: `abti/v3336-20261223_084622-gcastarter/postmortem.md`.
- V3.3.35 artifacts: `abti/v3335-20261223_083610-gcastarter/` and
  `data/experiments/v3335-20261223_083610-gcastarter/`.
- V3.3.35 score: raw 111 / normalized 0.185; model response P50 7.799165 s,
  P95 8.809488 s.
- V3.3.36 also scored near V3.3.35, showing this pair does not identify a
  causal score effect for the family exclusion. Both results are below the
  V3.3.31 baseline and V3.3.32 three-run mean, with substantial run variation.
- The V3.3.36 recovery trace exposed a separate issue now addressed in V3.3.37:
  a restart-to-start lifecycle classification changed while a native action was
  pending. The pending return skipped candidate refresh. After completion, the
  tool yielded and gameplay clicked `CREDITS` even though the screenshot showed
  `PLAY`. See the V3.3.37 experiment record for the focused correction.

## Version

- GCA Starter version: `V3.3.36`
- Benchmark profile: `V3.3.36-GCA-Starter`
