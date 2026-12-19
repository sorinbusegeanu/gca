# GCA Starter V2.0.9 — explicit script retention decisions

**Date:** 2026-12-19  
**Change type:** Report-contract correction  
**Gameplay benchmark:** Not run; no gameplay behavior changed

## Defect

The prior consolidation response had no explicit retain/reject field. It returned
three candidate rows, including reasons that said a candidate was “Not
recommended”; the renderer treated every row as a recommendation and emitted all
three script definitions.

## Correction

The structured response now assesses candidates with an explicit `retain` or
`do_not_retain` decision. The report lists all assessments, while the recommended
JSON contains only `retain` candidates. If every candidate is rejected, it writes
an empty JSON array and says that no scripts are recommended. The final
recommendation count is distinct from the number of candidates assessed.

The V2.0.7 report for run `gcastarter-20261219_192914` now reflects the review
decision to retain zero scripts. All three candidates remain documented as
assessed, with reasons and confidence; no script library was changed.

## Validation

- Regression tests cover explicit rejection and ensure rejected script definitions
  never appear in the recommendation JSON.
- Focused script-consolidation tests pass.
- No live LLM request or gameplay run was performed.
