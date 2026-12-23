# GCA Starter V3.3.30 — Postmortem interpretation

## Hypothesis

Explicit score terminology and evidence-scope labels will prevent the report and GPT Luna from treating final run scores as benchmark best scores, treating missing formal A03 classifications as missing runtime reward attribution, or treating zero recorded OCR classifications as proof that runtime OCR was ignored.

## Changes

- Added score semantics that separately name the final evaluator score and highest observed evaluator sample. Benchmark-best score is marked unavailable unless separately supplied.
- Added deterministic counts for runtime `gcastarter.score_reward_calculated` events, positive score deltas, credited positive rewards, applied reward total and attribution statuses. These appear separately from recorded A03 assessments.
- Clarified that zero OCR failure-classification records only describes the postmortem evidence collected and does not establish that the runtime controller ignored OCR.
- Added matching constraints to the GPT Luna assessment instructions.

## Validation

Focused postmortem and version-registry tests passed. No gameplay benchmark or postmortem run was executed; gameplay score impact is unvalidated.
