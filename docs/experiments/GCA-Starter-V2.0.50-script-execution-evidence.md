# GCA Starter V2.0.50 — script execution evidence

## Change

Script-step verification now uses correlated `input.dispatched` state and edge events together with native `action.execution` completion. Events carry script invocation ID, script step index and native execution ID. Ordered step completion and duration are checked with a one-frame timing allowance. Failed, interrupted, partial and unverified executions remain distinct.

Strategic history separates runtime acceptance from verified physical execution. Post-mortem input discrepancy checks use dispatched input events instead of later held-state snapshots. Consolidation requires exactly one assessment for every fully verified candidate and explains why no candidates qualify when execution evidence is incomplete.

The V2 prompts use the requested cumulative OBSERVED/HYPOTHESIS/UNRESOLVED memory contract. Configured word limits apply before memory is stored and when prior memory is rendered. Scene and confirmed title/restart changes invalidate pending gameplay recommendations and expire position-specific findings while retaining durable findings.

## Validation

The focused adapter, consolidation, post-mortem and Starter V2 tests pass: 240 passed. No gameplay benchmark was run; score impact is unvalidated.
