# ABTI Summary

- **Run:** `V8.8.9` / `20261205_1452`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.06868387063783953
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 42 / 48 registered checks supported by evidence
- **Checklist results:** 30 pass, 10 warning, 2 fail, 5 insufficient evidence, 1 not applicable
- **Model calls:** 101

## Warnings, failures and evidence gaps

- **FAIL F7-07:** Dispatch reconciliation — Verified 1847 of 1847 eligible samples. 1 violated the rule.
- **FAIL T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.839359 s; successful requests 876/1904; stage samples 5414.
- **WARNING E-01:** Lifecycle uncertainty — blarglike: uncertain/unknown 298.200/299.601s=0.995 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 137.605/299.600s=0.459 > 0.250 (duration branch)
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-04:** Missed decision boundaries — 1 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — 12 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **R-04** (WARNING): 1 decision boundaries were missed.
2. Address **R-06** (WARNING): 12 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
3. Address **T-04** (FAIL): Capture-to-arbitration p95 is 0.839359 s; successful requests 876/1904; stage samples 5414.
4. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
5. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
6. Address **F7-07** (FAIL): Verified 1847 of 1847 eligible samples. 1 violated the rule.
7. Address **E-01** (WARNING): blarglike: uncertain/unknown 298.200/299.601s=0.995 > 0.500 (uncertainty branch)
8. Address **E-02** (WARNING): off_line: exhausted 137.605/299.600s=0.459 > 0.250 (duration branch)
9. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
10. Address **E-04** (WARNING): First committed objective per episode, threshold 60.0 seconds.
11. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
12. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 1, "deferred": 4, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `58.427s`; investigation duration this resume: `407.062s`; cumulative investigation duration: `407.062s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `434.496s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 136.327 | 1 |  |
| V889-03 | incomplete | incomplete | 42.041 | 1 |  |
| V889-05 | incomplete | incomplete | 185.801 | 1 |  |
| V887-04 | complete | complete | 42.893 | 1 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V889-01 | deferred | None | N/A | 0 |  |

Codex reported 8 distinct issues and 4 actionable improvements.
