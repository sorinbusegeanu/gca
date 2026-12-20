# GCA Starter V2.0.42 — Cumulative strategic findings

## Change

The `findings` field now represents the complete updated cumulative game memory
instead of a short response summary. Both strategic prompt variants instruct the
model to preserve useful discoveries, correct contradicted observations and
incorporate current gameplay evidence about mechanics, productive and
unsuccessful behaviours, and unresolved problems.

The default response budget is 150 words, and prior findings are truncated to
150 words before inclusion in the next prompt. `--max-words` remains available
to explicitly configure the budget.

## Validation

- Updated regressions cover the 150-word default schema/CLI limit, prior-memory
  truncation and both prompt variants.
- Focused tests: GCA Starter, script-v2 and benchmark tests — 160 passed.
- Gameplay benchmark: not run; score is unvalidated.
