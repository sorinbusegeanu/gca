# ABTI Summary

- **Run:** `V8.8.9` / `ablation_02`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.08787972733343975
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 42 / 48 registered checks supported by evidence
- **Checklist results:** 31 pass, 9 warning, 2 fail, 5 insufficient evidence, 1 not applicable
- **Model calls:** 103

## Warnings, failures and evidence gaps

- **FAIL F7-07:** Dispatch reconciliation — Verified 1873 of 1873 eligible samples. 1 violated the rule.
- **FAIL T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.842399 s; successful requests 582/1727; stage samples 4060.
- **WARNING E-01:** Lifecycle uncertainty — blarglike: uncertain/unknown 298.200/299.599s=0.995 > 0.500 (uncertainty branch)
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-01:** Screenshot capture latency — 1 latency samples are invalid or exceed 0.500s.
- **WARNING R-04:** Missed decision boundaries — 5 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — 13 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **R-01** (WARNING): 1 latency samples are invalid or exceed 0.500s.
2. Address **R-04** (WARNING): 5 decision boundaries were missed.
3. Address **R-06** (WARNING): 13 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
4. Address **T-04** (FAIL): Capture-to-arbitration p95 is 0.842399 s; successful requests 582/1727; stage samples 4060.
5. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
6. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
7. Address **F7-07** (FAIL): Verified 1873 of 1873 eligible samples. 1 violated the rule.
8. Address **E-01** (WARNING): blarglike: uncertain/unknown 298.200/299.599s=0.995 > 0.500 (uncertainty branch)
9. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
10. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
11. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `56.003s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `843.996s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.
