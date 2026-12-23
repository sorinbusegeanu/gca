# GCA Starter V3.3.10 — Catalogue ID prompt clarification

## Evidence and hypothesis

The V3.3.9 run completed without strategic request-preparation failures, but its
model responses sometimes placed existing catalogue IDs in `new_scripts`. The
runtime correctly rejects those duplicate IDs, so these responses did not create
new candidates. The prompt did not state clearly enough that existing IDs must be
returned only as recommendations.

V3.3.10 explicitly separates existing catalogue IDs from newly generated script
IDs and asks for genuinely new action sequences. This should reduce avoidable
validation failures without weakening validation or forcing script generation.

## Change

- Added the catalogue-ID distinction to the V3 strategic user prompt.
- Added prompt-contract assertions to `test_v3_strategic_prompt_loads_the_requested_score_controller_contract`.
- Preserved the response schema, script library and CPU selection policy.

## Validation

- Focused tests: 174 passed.
- Four-game 100-second run: complete, `v3310-20261223_001800-gcastarter`.
- Scores: Asteroid Capitalist 380 raw / 0.065972 normalized; Blarglike 2 / 0.001110; Cavebots 99 / 0.165000; Off Line 46 / 0.058899. Aggregate normalized score: 0.072745.
- Compared with V3.3.9 (0.069707), aggregate improved by 0.003038. Asteroid improved from 310 to 380 raw; the other three raw scores were unchanged.
- Duplicate-ID validation failures changed from Blarglike 8 to 4 and Cavebots 11 to 13. The prompt change did not resolve the issue consistently. Trace evidence shows identical replays of previously registered scripts being rejected, motivating V3.3.11.
- Full results: [`results.md`](../../data/experiments/v3310-20261223_001800-gcastarter/results.md); postmortem: [`postmortem.md`](../../data/experiments/v3310-20261223_001800-gcastarter/postmortem/postmortem.md).
