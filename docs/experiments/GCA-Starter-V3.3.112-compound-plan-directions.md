# GCA Starter V3.3.112: Compound plan direction parsing

## Confirmed deficiency

The V3.3.110 300-second baseline includes repeated stair plans phrased “Move left and down to stairs” (answers 30–34). Its direction parser recognized only the first direction because it handled hyphen/space separators but not the conjunction “and”; a left-then-up recommendation therefore appeared aligned when the stated plan was left-and-down. A regression reproduced this false negative before the fix.

## Correction

V3.3.112 expands the general V5 direction parser to recognize compound directions joined by “and” or “then,” preserving active numbered step selection, arrow-key-only mapping and the existing fallback for implicit/non-English plans.

## Validation

- Test first: compound-direction regression failed before the parser update and passes afterward.
- Focused script/version suite: passed (230 tests). Independent review found no remaining material false positive/false negative after adding “and then” and comma-then forms.
- Exact supplied 300-second benchmark: raw 4 / normalized 0.0033296337, versus V3.3.111 raw 2 / normalized 0.0011098779 and V3.3.110 raw 2 / normalized 0.0011098779.
- Integrated assessment: `data/experiments/v33112-20261224_213901-gcastarter/gameplay_assessment.md`.
- The general plan/action filter was exercised repeatedly, but the specific newly added “and then” / “, then” wording was not present in the answer plans. Score comparison is inconclusive (n=1/version; no SD/p-value).
- Provisionally retain V3.3.112 as current working because regression tests pass and the broader filter was exercised without score deterioration. Best-performing reference remains V3.3.110; observed raw 4 is not a validated best or a proven effect of this parser extension.
