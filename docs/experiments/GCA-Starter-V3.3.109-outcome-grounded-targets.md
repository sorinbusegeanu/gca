# GCA Starter V3.3.109: Outcome grounded target hypotheses

## Evidence and hypothesis

The V3.3.107 baseline and V3.3.108 candidate both scored raw 1 with Nutrients and Score unchanged. V3.3.108 delivered explicit visual-role grounding, but all eight completed responses still called pink objects flowers and proposed resource routes. This confirms that the previous prompt wording did not operationally constrain target memory or subsequent recommendations in this run. It does not prove whether any route physically reached a target.

## Correction

V5 now explicitly keeps target roles unverified until supported, prevents uncertain objects from being stored or routed to as verified resources, and requires completed routes with unchanged expected objectives to be marked ineffective and not repeated without new evidence. The rule is general-purpose and does not identify game-specific sprites or routes.

## Validation

- Focused prompt and active-version regressions: passed (2 tests).
- Exact supplied 60-second Blarglike benchmark: raw 2 / normalized 0.0011098779, compared with V3.3.107 raw 1 / normalized 0.0.
- Statistical comparison: inconclusive (n=1 per version; SD and p-value unavailable).
- The response sequence includes a model-reported nutrient collection and score rose from 1 to 2. Target causality is not confirmed because no Nutrients indicator series was recorded. The model still labels pink targets as flowers in all eight responses.
- Reverted as current working after independent review: all eight answers continued labeling pink targets as flowers, and the reported collection was not independently verified. The raw score difference is an observation only. V3.3.107 remains current-working and best-performing reference; V3.3.109 is retained as a recoverable candidate.
