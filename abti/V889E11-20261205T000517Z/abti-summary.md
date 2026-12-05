# ABTI Summary

- **Run:** `V8.8.9-E11` / `V889E11-20261205T000517Z`
- **Configuration:** valid
- **Benchmark status:** partial
- **Aggregate normalized score:** 0.031665446964486275
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 35 / 48 registered checks supported by evidence
- **Checklist results:** 27 pass, 6 warning, 2 fail, 9 insufficient evidence, 4 not applicable
- **Model calls:** 19

## Warnings, failures and evidence gaps

- **FAIL B-02:** Benchmark completion and game coverage — Completed/scored configured episodes: 0/4 across 1/1 repetitions.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 34.401/34.401s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 59.399/60.199s=0.987 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 129.200/129.200s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 45.200/49.401s=0.915 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **WARNING R-11:** Lifecycle telemetry completeness — Lifecycle state coverage across recorded decisions.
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
3. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
4. Address **R-11** (WARNING): Lifecycle state coverage across recorded decisions.
5. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 34.401/34.401s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 59.399/60.199s=0.987 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 129.200/129.200s=1.000 > 0.500 (uncertainty branch)
6. Address **E-02** (WARNING): off_line: exhausted 45.200/49.401s=0.915 > 0.250 (duration branch)
7. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
8. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **V82-02:** Measurement records include confidence, original observation and source region.
- **V82-03:** Reward change IDs and source observation order are consistent.
- **V82-04:** Reward labels are recognized and components remain normalized to [-1, 1].
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 3, "deferred": 12, "failed": 0, "incomplete": 1, "timed_out": 0, "unnecessary": 1}
Investigation attempt outcomes: {"complete": 3, "failed": 0, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `77.237s`; investigation duration this resume: `248.732s`; cumulative investigation duration: `248.732s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `574.012s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 62.717 | 1 |  |
| V889-01 | complete | complete | 61.976 | 1 |  |
| V889-02 | complete | complete | 89.889 | 1 |  |
| V886-01 | complete | complete | 34.15 | 1 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V889-03 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |

Codex reported 17 distinct issues and 4 actionable improvements.
