# GCA Starter V3.4.18 — V6 harness defect corrections

## Scope

Correct the 15 confirmed defects supplied for V6 while preserving the existing
strategic prompt, generalist gameplay approach, and component boundaries. The
five suspected issues remain outside this implementation.

## Changes

- Keep structured spatial findings and accumulated spatial memory records whole
  under configured limits, and derive target applicability only from accepted
  consolidated memory.
- Deliver failure feedback only after response state commits. Send each prepared
  request's matching system prompt to the structured inference backend.
- Validate full score, points, currency, and resource readings; report missing or
  malformed resource values as uncertain and classify lifecycle from recognized
  screenshot text and visual controls.
- Clear obsolete short-term state at game-time resets, close gameplay evidence
  eligibility on lifecycle reacquisition, and reject exhausted recovery clicks.
- Preserve script creation, recommendation, and applicability request identities;
  scope execution attribution to its originating score context and reconcile
  postmortem counts by invocation ID.
- Clear stale recommendation applicability for CPU-generated scripts so their
  intrinsic applicability is reevaluated.

## Validation

All affected GCA Starter, OCR, lifecycle, postmortem, and version suites pass:
778 passed. PP-OCR was configured for CPU during validation to avoid CUDA memory
contention. The complete repository suite was not run.

No V3.4.18 gameplay benchmark has run. Gameplay score impact is unvalidated.
