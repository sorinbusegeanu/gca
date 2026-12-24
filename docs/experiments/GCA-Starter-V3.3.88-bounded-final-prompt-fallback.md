# GCA Starter V3.3.88 — Bounded final strategic prompt fallback

## Finding

V3.3.86 corrected fallback reconstruction from the un-compacted prompt, but
matched Blarglike traces still showed request-preparation failures between
2,117 and 2,425 estimated text tokens as context accumulated. A synthetic V5
request reproduced an 8,627-token overflow because the emergency fallback did
not refit the sum of its remaining sections.

## Correction

The fallback now bounds oversized single-record feedback and iteratively trims
optional sections, checking the complete system-plus-user request estimate after
each reduction. It keeps the game rules and controls, latest screenshot
reference and current objective values while reducing lower-priority catalogue,
plan, history, memory and feedback context.

## Validation

The growing-context regression failed before the correction at 8,627 estimated
tokens and passes afterward. Prompt-budget tests: 12 passed. Version-registry
tests are recorded with the iteration results. No gameplay benchmark has yet
been run for V3.3.88; score impact is unvalidated.
