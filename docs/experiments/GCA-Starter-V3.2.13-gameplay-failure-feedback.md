# GCA Starter V3.2.13 — Gameplay failure feedback measurement

## Hypothesis

Existing PP-OCR text regions can provide explicit gameplay failure messages that the strategic model can ground to a source screenshot and assess against verified script executions. Structured logging will make repeated message/script associations measurable without affecting action selection or reward.

## Changes

- Debug-enabled episodes retain PP-OCR `GetTextRegions` results for confirmed active gameplay, with source observation IDs and timestamps.
- Each text observation records verified script executions overlapping the preceding 10-second evidence interval. Strategic prompts receive these records only in debug mode.
- The strategic response schema accepts optional failure assessments. Runtime accepts only quoted text found in the source OCR record and execution IDs present in its associated evidence, then logs the original OCR text, identified failure message, relevance assessment, request/source IDs, timestamp and associated executions.
- The existing postmortem visual outcome assessment receives both recognized OCR text and accepted failure assessments. It reports per-game detected message counts, counts by message and script, and repeated distinct executions associated with the same message.
- No game-specific failure dictionary is used. Reward, script selection and gameplay behavior are unchanged.

## Validation

- Focused PP-OCR, gameplay, postmortem, capability-health and version-registry suites: **220 passed**.
- No gameplay benchmark was run; gameplay impact is unvalidated.
