# GCA Starter V3.2.35 — B50–B57 corrections

## Scope

Corrected recovery button grounding and retry selection, moved execution outcome
assessment to the post-game GPT Luna review, clarified PP-OCR score extraction,
registered discovered controls as executable CPU scripts, improved section-aware
strategic prompt budgeting, added timestamped objective values, and corrected P07
scheduler delay correlation and deadline resets.

## Verification

- Focused Start_Restart, PP-OCR, gameplay-script, post-mortem and version tests:
  **311 passed**.
- Full repository suite: **2,283 passed, 14 skipped**. Skips require retained
  screenshots/traces or optional installations unavailable in this checkout.
- Gameplay benchmark: not run; score impact is unvalidated.

## Configuration

The active release and benchmark profile are V3.2.35 / V3.2.35-GCA-Starter.
No model, prompt profile, inference cadence, or benchmark settings were changed.
