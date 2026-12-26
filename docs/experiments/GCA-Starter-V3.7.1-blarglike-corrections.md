# GCA Starter V3.7.1 — Blarglike investigation corrections

**Date:** 2026-12-26  
**Predecessor:** V3.7.0  
**Profile:** `V3.7.1-GCA-Starter`

## Findings and changes

The retained V3.6.1 Blarglike trace and the current implementation confirmed B12 as a selection arbitration defect. Newly registered LLM scripts were added to `explorer.arms` independently of the response's recommendation list. UCB could then choose those scripts without recommendation influence. Explorer reset also repopulated arms from the entire script library. Registration now persists definitions separately; only script IDs in the latest accepted recommendation queue enter strategic selection. A newly accepted response replaces pending priorities. An already active invocation may finish, while its unqueued script cannot be selected again.

Strategic prompts now include grouped outcomes for all action records accumulated since the prior submitted request. Context invalidation keeps these records; successful request submission consumes only records represented by that request. The V6 prompt asks the model to assess recommendations using objective changes, resource use and execution outcomes, compare repeated resource costs against progress, consider other visually grounded reachable objectives and preserve demonstrated effective methods.

V6 spatial findings now ask for distinctive color and shape details. When a position-dependent action is checked, the harness compares a small color-and-shape template from the grounded source screenshot against the latest frame. It updates script coordinates only when the match clears a confidence threshold and is unambiguous; otherwise existing evidence applicability rules apply. Distinct successive target coordinates change a formerly persistent target to moving and refresh its structured memory entry.

The legacy findings parser now replaces only categories that have valid replacement content. Empty category headings and unknown labels cannot remove existing findings. Reward direction semantics were already present in the V6 prompt; they remain in the initial and every subsequent request. Accepted strategic score and indicator readings are now drained through the existing reward and indicator mechanisms at response harvest, so the first score establishes the baseline immediately and later values update current state.

## Validation

- Regression-first source tests reproduced the unqueued-script candidate leak, findings deletion, stale history filtering and delayed score baseline.
- Focused memory, gameplay, and version suites: 342 passed.
- Full suite excluding the three PP-OCR CUDA startup tests: 2,636 passed, 14 skipped, 3 deselected.
- Gameplay score and standard benchmark metrics are unvalidated. No game was run for this patch.

## Limits

Template localization intentionally fails closed when source imagery is unavailable, the visual patch is low confidence, or another location produces a near-tied match. The strategic planner still supplies semantic target identity and source-frame position. No new game-specific logic or specialist was added.
