# GCA Starter V3.2.17 — Outcome measurement coverage in postmortem

## Change

The per-game gameplay outcome chapter now includes a compact measurement-coverage table for physical execution evidence, pixel-change readings, score changes, health changes, resource changes and paired before/after screenshots. Each item is reported as a count and percentage of assessed executions. Paired screenshot observation IDs are included in the strategic evidence only when both screenshots are present in that request.

The report clarifies that outcome labels are strategic-model assessments and coverage indicates measurement availability. Neither is causal validation that a script produced an outcome or that a signal predicts score.

## Validation

Focused postmortem and gameplay-script tests pass (145 passed). No gameplay benchmark was run; gameplay score impact is unvalidated.
