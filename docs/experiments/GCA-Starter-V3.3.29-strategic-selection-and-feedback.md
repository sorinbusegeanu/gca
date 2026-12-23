# GCA Starter V3.3.29 — Strategic selection and objective feedback

## Confirmed issues

- Recommendation-attempt state was episode-scoped, so a later response repeating a useful script could not receive its own selection opportunity.
- A new response could arrive while a multi-step script was active; the policy continued the old script past the next completed native-action boundary.
- Score attribution already shared ambiguous interval deltas across verified arms, but dropped an arm if it had left the current candidate list before the delayed score arrived.
- Pixel-change and novelty were credited directly to the current arm without objective progress.
- Direct OCR failure exclusions lasted only one selection, then allowed the same arm to return despite the failure remaining in the same scene.
- Failure records retained the target but did not preserve full ordered script input semantics and lifecycle context for eligibility decisions.

## Corrections

- A valid new strategic response resets recommendation-attempt tracking. If it arrives while a native action is pending, its valid queue is retained; once that native action completes, the active script yields before another step is dispatched. CPU UCB resumes when the queue has no untried recommendation.
- Verified positive score deltas are shared over all verified candidate arms in their source-observation interval, even if an arm is no longer currently selectable.
- Pixel change and novelty remain measured, but no longer update arm effectiveness. Score deltas remain the CPU's objective reward.
- Explicit failure exclusions persist for the current score/lifecycle context. Selection avoids equivalent ordered action signatures, including target coordinates, across script IDs. Positive objective reward resolves the matching exclusion; context change permits reassessment. If no nonfailed action exists, the controller waits instead of immediately replaying a failed arm.

## Validation

- Focused GCA CPU and gameplay-script suites: **265 passed**.
- Added regressions for new-batch recommendation opportunities, handoff at a completed native boundary, ambiguous score attribution after candidate-pool changes, no pixel-only learning, persistent contextual failure exclusions, equivalent target/action exclusion, and neutral fallback when all actions are failed.
- No V3.3.29 gameplay benchmark was run, as requested after the V3.3.28 run. Score impact remains unvalidated.
