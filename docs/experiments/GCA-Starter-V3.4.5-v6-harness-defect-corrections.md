# GCA Starter V3.4.5 — V6 harness defect corrections

## Scope

Correct the 13 confirmed V6 harness defects IM06, IM07, TL07–TL09, CF09–CF10,
CH04–CH06 and EN07–EN09 in the existing components. No gameplay benchmark was
requested or run; normalized score impact is unvalidated.

## Corrections

- Score candidates are filtered against current indicator definitions, including
  every definition contributing to a combined OCR crop. Remaining candidates
  retain confidence, ambiguity and semantic ranking. Synthetic numeric-label
  provenance stays on each evidence record through candidate filtering.
- Score objective history now accepts only validated score transitions. Execution
  reward eligibility is computed after native execution reconciliation.
- CPU script creation and strategic recommendation provenance are stored
  separately. Generic CPU scripts retain intrinsic applicability after a
  recommendation expires. Coordinate-bearing clicks, drags and wheel actions
  resolve inherited pointer positions and require fresh target evidence for every
  target. Persistent spatial memory must carry the matching target coordinate.
- Recovery attempts retain terminal execution outcome and stay under recovery
  ownership after partial or unverified dispatch. Active gameplay handoff needs
  confirmed recovery progress or fresh active HUD evidence.
- Equivalent objective paraphrases retain applicable unevaluated recommendations;
  materially different objectives supersede them.
- Execution history reports completed, failed, interrupted, in-progress and
  partially observed invocations based on invocation state. Its time window
  remains the configured strategic interval. Emergency catalogue compaction keeps
  the original priority order. Execution evidence is emitted during unknown and
  yielded lifecycle states and is consumed by postmortem contribution metrics.

## Validation

- Focused regressions cover stale score fallback, combined indicator definitions,
  synthetic label provenance, post-reconciliation reward eligibility, validated
  score transitions, recommendation/objective continuity, inherited mouse targets,
  target-specific persistence, recovery attempt retention, invocation states,
  priority-preserving compaction, and unknown-state execution evidence.
- Focused gameplay, OCR, lifecycle, postmortem, tool and version registry suites:
  458 passed, 3 environment-bound cases deselected.
- Complete suite with only the PP-OCR device-selection case and two retained
  V3.2.3 artifact-dependent cases deselected: 2,501 passed, 14 skipped, 3
  deselected. The retained cases require missing data under
  `data/experiments/v323-20261222_104528-gcastarter/gcastarter_debug/`.
- The PP-OCR device-selection case passed separately without the CPU override.
  The complete suite under the CPU override otherwise passed; one initial run
  showed the expected device-selection conflict caused by that override.
- Fresh-context adversarial review found and closed two edge cases before final
  validation: objective polarity changes now supersede pending recommendations,
  and postmortem metrics retain partially observed and in-progress invocation
  states even when no step was verified.
- No benchmark run; gameplay score impact remains unvalidated.
