# GCA Starter V3.1.9 Score Attribution and Lifecycle Order

## Changes

Score OCR readings now retain their source timestamps without attaching the
immediately preceding script. The CPU explorer compares each score delta's
source interval with verified script invocation intervals. It credits the delta
only when all candidate executions identify one script arm; if different arms
ran during the interval, it records `ambiguous` and credits none. Multiple
native chunks of one script invocation are merged into one interval. Out-of-order
score readings do not move the retained baseline.

The decision loop now assesses lifecycle state before submitting or collecting
score OCR readings and before applying score reward. A detected restart clears
pending score results, the score baseline and the verified execution interval
history before score processing can occur.

## Validation

- Regression coverage verifies unique-interval attribution, ambiguous attribution
  across two script arms, shared-arm credit across multiple invocations,
  native-chunk deduplication, and lifecycle invalidation before score collection.
- Focused score, tool, lifecycle-order and version tests: 16 passed.
- Broader GCA Starter run: 214 passed, 1 unrelated existing failure. The failure
  is `test_strategic_prompt_v2_is_gameplay_only`, which expects the old three-field
  response schema while the current schema also requires `objective_indicators`.
- No gameplay benchmark was run; score impact is unvalidated.
