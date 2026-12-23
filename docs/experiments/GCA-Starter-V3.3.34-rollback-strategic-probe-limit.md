# GCA Starter V3.3.34 — Roll back ineffective probe limit

## Decision

V3.3.33 scored raw 168 / normalized 0.28, below the V3.3.31 baseline (191 /
0.318333) and V3.3.32 three-run mean (223 / 0.371111). Its debug responses
continued to generate multiple scripts using the failed interaction family,
including responses 1–3, 6 and 10. The added prompt restriction did not reliably
change model behavior and did not improve the score.

Restore the V3.3.32 strategic prompt. This keeps the earlier instruction that
script controls must match described actions and discourages near-coordinate
variants of failed controls without newly grounded targets. Gameplay architecture,
response schema, inference settings, CPU selection, scripts and lifecycle logic
are unchanged.

## Validation

- Focused prompt and version registry tests: 2 passed.
- V3.3.33: raw 168 / normalized 0.28.
- Previous V3.3.32 runs: raw 296, 179 and 194; mean raw 223 / normalized
  0.3711111111111111.
- V3.3.34 matched benchmark: pending.

## Version

- GCA Starter version: `V3.3.34`
- Benchmark profile label: `V3.3.34-GCA-Starter`

## Rollback run result

V3.3.34 completed the exact Cavebots command at raw 118 / normalized
0.19666666666666666. This remains consistent with the large run-to-run variation
seen for the V3.3.32 prompt behavior and does not validate a stable score gain.
The implementation remains the V3.3.32 prompt because it is the best observed
mean among comparable current trials (0.371111 across three runs), but confidence
is low; the same prompt behavior has now produced a wide score range. The
remaining repeated-action issue is addressed separately in V3.3.35 with runtime
failure-family arbitration.
