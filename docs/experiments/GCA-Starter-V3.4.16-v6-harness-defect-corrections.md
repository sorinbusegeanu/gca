# GCA Starter V3.4.16 — V6 harness defect corrections

## Scope

Correct ten confirmed defects while preserving the V6 strategic prompt and generalist gameplay architecture. The changes cover structured V6 spatial findings and isolated memory validation; targeted resource isolation, complete numeric validation, candidate ranking and registered currency score crops; recovery retry progression and gameplay handoff; post-handoff gameplay evidence and separate lifecycle/gameplay accounting; and stale strategic context invalidation when lifecycle recovery retakes input.

The highest-priority changes address repeated lifecycle actions, the Off Line changed-screen handoff (including the retained 524 completed Space invocation case), and immediate eligibility of physically verified gameplay executions after a valid handoff.

## Implementation decisions

- Recovery attempt history remains scoped to its recovery opportunity. Equivalent screens preserve the candidate cursor and counts. A screen that changes after a completed start input yields CPU input while remaining lifecycle-unconfirmed; a later positive lifecycle classification can reacquire exclusive recovery ownership.
- Strategic recovery input is grounded against available candidates and cannot repeat an unsuccessful key on an unchanged screen. Fresh screen evidence continues to rebuild the available pool.
- The existing source timestamp boundary gates score, resource and gameplay-text readings. Verified gameplay executions use the same handoff boundary and carry the active score context generation into attribution history.
- Reacquisition invalidates queued/in-flight gameplay strategy context, temporary spatial evidence, and score/resource/failure attribution context. Durable findings, learned script definitions and the current recovery opportunity ID remain available.
- Targeted resource OCR extracts only the requested resource label and complete current/maximum value. Full-screen numeric parsing uses the same complete-value checks. Currency forms are treated as scores only for registered score regions.
- Memory operations are sanitized independently; rejected entries no longer discard valid recommendations, scripts or objective indicators.
- Postmortem counts use execution evidence provenance and keep gameplay and lifecycle recovery invocations distinct. Recommendation influence is counted only when request and script identity match a strategic recommendation.

## Validation

Focused suites pass (236 tests). The complete suite passes with PP-OCR set to CPU to avoid CUDA memory contention: 2,566 passed, 14 skipped. Skips require unavailable retained screenshots, local Tesseract evidence or an external Lumine 2 checkout.

No V3.4.16 gameplay benchmark has run. Gameplay score impact is unvalidated; do not interpret test coverage as a score improvement.
