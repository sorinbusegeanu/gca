# GCA Starter V3.2.18 — Strategic recommendation freshness measurement

## Change

Debug traces now correlate valid strategic request and response timestamps with the selected script execution, verified physical execution evidence and its A03 outcome assessment. Per-game postmortem output reports median/P95 source-observation-to-response, response-to-execution, and source-observation-to-execution delays, plus median recommendation age for each A03 outcome class. An execution is counted only when all records match the original strategic request, script and execution IDs.

The measurement does not affect scheduling, script validity, selection, reward, or gameplay behavior. Delays use the existing trace elapsed timestamps and do not claim causal effectiveness.

## Validation

Focused postmortem, gameplay-script and version tests pass (157 passed). No gameplay benchmark was run; score impact is unvalidated.
