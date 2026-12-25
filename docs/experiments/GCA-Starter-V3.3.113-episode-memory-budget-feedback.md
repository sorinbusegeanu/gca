# GCA Starter V3.3.113 — episode-memory budget feedback

## Hypothesis

Showing the strategic model exact remaining whitespace-word capacity for each atomic episode-memory category will reduce rejected memory batches and preserve verified mechanics, failures and spatial context across requests. This is a general-purpose prompt correction; memory reliability is the functional hypothesis. A score gain is unvalidated until matched gameplay evidence supports it.

## Evidence and change

The Cavebots baseline `data/experiments/v33112-20261224_215448-gcastarter` scored raw 111 / normalized 0.185. Its 28 saved answers include 20 category-budget rejections (14 SPATIAL, 6 MECHANICS), only three applied memory updates, and three plans over the V5 word/character limit. The atomic validation behavior was preserved. V3.3.113 adds current used/available words for each category to the V5 user prompt and explains that operation effects are budgeted in the final atomic batch. Stored memory is quoted and explicitly treated as untrusted evidence; embedded directives are ignored.

## Validation

- Added a focused formatter test for exact category use and remaining capacity.
- Added a live prompt-render assertion and retained the V5 profile/registry checks.
- Test results and independent review are recorded in `abti/20261224_skillexecution.log`.

## Benchmark

Command settings are preserved from the user's supplied Cavebots command; the CLI requires registered ID `cavebots` in place of rejected singular `cavebot`. Candidate benchmark is pending. Baseline reference is V3.3.112, seed 67, one 300-second run, raw 111 / normalized 0.185. Current-working and best-performing begin at that baseline; n=1 does not establish statistical significance.

## Acceptance

Functional success requires V5 prompts to show exact remaining category budgets and candidate answers to apply memory without category-budget rejection. Gameplay effectiveness requires later decisions to reuse retained evidence. Score improvement is a separate result assessed only by the existing matched statistical comparison. Revert on significant score deterioration; otherwise retain provisionally only when the correction is exercised and memory reliability improves.
