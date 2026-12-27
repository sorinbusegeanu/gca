# GCA Starter V3.2.21 — Strategic history, recovery, and postmortem corrections

## Changes

- Strategic request trace events now retain the exact structured execution-history rows submitted to the model. `execution_history_available` distinguishes an empty history from unavailable history; recovery requests explicitly record unavailable gameplay history. Postmortem evidence reads these fields and no longer scrapes prompt headings.
- Fresh strategic recovery recommendations must be tied to the current observation or to a visually matching source screenshot. In-bounds normalized clicks can introduce a candidate; the controller adds it to the current pool and selects that exact candidate.
- Outcome assessment evidence includes completed physical executions in the current strategic window even when their execution observation IDs are not among the sampled screenshots. It associates a nearest available request screenshot when possible. The response can use `uncertain` with no cited screenshots when the evidence is insufficient.
- Recovery accounting keeps the original recovery classification and recovery ID while separately recording classification changes. Terminal recovery metrics pair by recovery ID and count the outcome under the original classification.
- Postmortem metrics separate text recognized by gameplay PP-OCR, strategic failure classifications, and OCR text still awaiting strategic assessment.
- Repeating-action findings are dismissed only when a relevant screenshot change is temporally correlated with one of the specifically cited executions. Unrelated score changes do not invalidate the finding.

## Retained Cavebots evidence

The V3.2.15 trace at `data/experiments/v3215-20261222_122012-gcastarter/gcastarter_debug/v3215-20261222_122012-gcastarter_r01_03_cavebots_Cavebots/events.jsonl` contains PP-OCR regions reading “Error: can't dig here” and “Unreachable block”, including observation `gga-1:cavebots:76`. Across the retained trace, the generic failure-message matcher found 101 OCR region occurrences and zero corresponding strategic failure assessments. This confirms message extraction and identifies the reporting/assessment gap; it does not establish that the strategic model should have associated every repeated message with an action.

## Validation

- `tests/test_gga_postmortem.py` and `tests/test_gcastarter_start_restart.py`: 114 passed.
- Focused A03 schema, evidence selection, uncertainty, and reference validation tests: 6 passed.
- Combined focused postmortem, Start_Restart, gameplay-script, and version-registry suites: 255 passed.
- No gameplay benchmark was run. Score impact is unvalidated.
