# GCA Starter V3.1.5 Score Representations

## Change

`GetScore` now recognizes these common numeric representations, in priority
order:

1. Explicit `Score:` or `High Score:` labels.
2. Dollar, pound or euro symbols before a number.
3. Numbers followed by `pt`, `pts`, `point` or `points`.
4. A single standalone numeric OCR line.

When more than one standalone numeric line is present and no stronger score
identifier matches, the extractor returns `uncertain` with no value rather than
choosing an unrelated counter.

## Validation

Focused PP-OCR, typed tool and version registry tests passed (23 passed),
covering all four formats, currency spacing and ambiguous standalone counters.
No gameplay benchmark was run; end-to-end score accuracy and gameplay score
impact remain unvalidated.
