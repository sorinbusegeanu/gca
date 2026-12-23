# GCA Starter V3.3.2 — Gameplay feedback corrections

## Scope

Corrects the source-confirmed gameplay defects B108–B114 and B116. The changes preserve the independent Start_Restart and strategic scheduling components and do not modify model prompts or scoring rules beyond adding compact historical evidence.

## Corrections

- Start_Restart yields gameplay input when its current recovery candidates are exhausted or unavailable. The lifecycle recovery context remains present, allowing the existing recovery-specific strategic scheduler to submit assistance. Declared lifecycle controls and grounded targets remain first; supported public gameplay keys are fallback candidates.
- PP-OCR source-generation mappings are retained until their source results arrive or lifecycle context invalidation clears them.
- Positive score deltas spanning multiple verified CPU scripts are divided equally among distinct candidate arms and explicitly marked `shared_ambiguous`; a single candidate arm still receives the full delta.
- Each newly recommended strategic script gets one selection opportunity, after which normal UCB selection resumes for that script.
- Strategic prompts retain a concise summary of older verified script outcomes and OCR failure messages alongside the exact recent execution window. Bounded episode evidence buffers now hold 4,096 records, enough for the 600-second benchmark's expected execution and OCR volume, so older records remain available for that summary.
- Explicit OCR failure feedback is applied to the uniquely associated execution at full weight, or shared evenly across distinct plausible script arms when multiple verified executions fall within the OCR interval.

## Findings not changed

B115 describes a real design risk: visual responsiveness and novelty can be rewarded without a measured score increase. That proxy is also the CPU explorer's available feedback for games without reliable score indicators. Source review alone cannot determine whether observed changes were ambient or action-caused. The reward was left unchanged pending action-correlated gameplay evidence.

## Validation

- Focused GCA Starter gameplay, CPU, OCR-tools, Start_Restart and registry suites: 355 passed.
- Full test suite: 2,355 passed, 14 skipped.
- No gameplay benchmark was run. Normalized-score effects are unvalidated.
