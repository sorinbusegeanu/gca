# GCA Starter V3.3.99 — Complete objective indicator boxes

## Finding

V3.3.98 retained Blarglike score-target crops such as `SCOTEIO` and `h SCOrE1`, which did not provide a complete, reliable label/value pair. The user prompt asked the model to verify normalized boxes but did not require that each box contain the whole label and current value or exclude neighboring counters.

## Correction

The V5 user prompt now asks for complete, non-overlapping indicator boxes containing the full label and current numeric value, specifically distinguishing adjacent fields such as Score and High Score. The response schema, OCR algorithm, CPU selection and other prompt sections are unchanged.

## Validation

- The prompt regression checks for complete label/value coverage and exclusion of neighboring labels/values.
- Matched benchmark: raw 2 / normalized 0.0011098779; 59 actions. The postmortem reports peak gameplay score 2 and final gameplay score 1.
- The prompt change did not fix the indicator localization: the configured `Floor` crop recognized `score:1 | Hig`, while the configured `Score` crop recognized `SCOTE:O`. The current-score and High Score row remained split across crop boundaries.
- The best observed single-run score remains raw 2 / normalized 0.0011099, tied with earlier runs. One run per version is insufficient to establish a score effect.
- Qualitative assessment: `data/experiments/v3399-20261224_123309-gcastarter/gameplay_assessment.md`.
