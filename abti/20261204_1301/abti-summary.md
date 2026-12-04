# ABTI Summary

- **Run:** `V8.8.8-C` / `20261204_1301`
- **Configuration:** valid
- **Benchmark status:** partial
- **Aggregate normalized score:** 0.008002560819462228
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 34 / 47 registered checks supported by evidence
- **Checklist results:** 24 pass, 7 warning, 3 fail, 11 insufficient evidence, 2 not applicable
- **Model calls:** 30

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-09:** Action starvation — No qualifying gaps in available decision evidence.
- **INSUFFICIENT_EVIDENCE R-10:** Lifecycle ownership — No qualifying gaps in available decision evidence.
- **FAIL B-02:** Benchmark completion and game coverage — Completed/scored configured episodes: 0/4 across 1/1 repetitions.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **FAIL T-04:** Tactical recommendation age and processing stages — Capture-to-arbitration p95 is 0.717722 s; successful requests 318/617; stage samples 1888.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 156.599/156.599s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 57.400/58.801s=0.976 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 87.799/87.799s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 54.400/58.601s=0.928 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **WARNING R-11:** Lifecycle telemetry completeness — Lifecycle state coverage across recorded decisions.
- **WARNING T-05:** Tactical decision influence and outcome evidence — Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE V82-02:** Indicator measurement integrity — Measurement records include confidence, original observation and source region.
- **INSUFFICIENT_EVIDENCE V82-03:** Indicator temporal consistency — Reward change IDs and source observation order are consistent.
- **INSUFFICIENT_EVIDENCE V82-04:** Objective reward semantics — Reward labels are recognized and components remain normalized to [-1, 1].
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **B-02** (FAIL): Completed/scored configured episodes: 0/4 across 1/1 repetitions.
2. Address **R-05** (FAIL): Action errors or decision timeouts occurred.
3. Address **T-04** (FAIL): Capture-to-arbitration p95 is 0.717722 s; successful requests 318/617; stage samples 1888.
4. Address **T-05** (WARNING): Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
5. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
6. Address **R-11** (WARNING): Lifecycle state coverage across recorded decisions.
7. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 156.599/156.599s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 57.400/58.801s=0.976 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 87.799/87.799s=1.000 > 0.500 (uncertainty branch)
8. Address **E-02** (WARNING): off_line: exhausted 54.400/58.601s=0.928 > 0.250 (duration branch)
9. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
10. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **R-09:** No qualifying gaps in available decision evidence.
- **R-10:** No qualifying gaps in available decision evidence.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **V82-02:** Measurement records include confidence, original observation and source region.
- **V82-03:** Reward change IDs and source observation order are consistent.
- **V82-04:** Reward labels are recognized and components remain normalized to [-1, 1].
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 0, "deferred": 10, "failed": 0, "incomplete": 2, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 1}

Classification freshness: `current`; classification duration: `66.073s`; investigation duration this resume: `206.977s`; cumulative investigation duration: `206.977s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `26.934s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 51.95 | 1 |  |
| V883-01 | timed_out | timed_out | 90.583 | 1 | TimeoutError: investigation exceeded 90.0s wall-clock budget |
| V886-03 | incomplete | incomplete | 64.444 | 1 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V888-01 | deferred | None | N/A | 0 |  |
| V888-02 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V888-06 | deferred | None | N/A | 0 |  |
| V888-03 | deferred | None | N/A | 0 |  |
| V888-05 | deferred | None | N/A | 0 |  |
| V888-04 | deferred | None | N/A | 0 |  |

Codex reported 13 distinct issues and 2 actionable improvements.
