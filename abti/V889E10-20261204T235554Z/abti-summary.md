# ABTI Summary

- **Run:** `V8.8.9-E10` / `V889E10-20261204T235554Z`
- **Configuration:** valid
- **Benchmark status:** partial
- **Aggregate normalized score:** 0.0272872681694941
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 35 / 48 registered checks supported by evidence
- **Checklist results:** 26 pass, 7 warning, 2 fail, 9 insufficient evidence, 4 not applicable
- **Model calls:** 15

## Warnings, failures and evidence gaps

- **FAIL B-02:** Benchmark completion and game coverage — Completed/scored configured episodes: 0/4 across 1/1 repetitions.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 35.200/35.200s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 65.000/66.400s=0.979 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 73.000/73.000s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 53.000/57.199s=0.927 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure or response parsing failure occurred during gameplay.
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
3. Address **R-06** (WARNING): Inference failure or response parsing failure occurred during gameplay.
4. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
5. Address **R-11** (WARNING): Lifecycle state coverage across recorded decisions.
6. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 35.200/35.200s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 65.000/66.400s=0.979 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 73.000/73.000s=1.000 > 0.500 (uncertainty branch)
7. Address **E-02** (WARNING): off_line: exhausted 53.000/57.199s=0.927 > 0.250 (duration branch)
8. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
9. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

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

Investigation statuses: {"complete": 0, "deferred": 10, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `60.675s`; investigation duration this resume: `258.763s`; cumulative investigation duration: `258.763s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `580.545s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 48.961 | 1 |  |
| V81-02 | incomplete | incomplete | 66.049 | 1 |  |
| V883-01 | incomplete | incomplete | 95.956 | 1 |  |
| V887-01 | incomplete | incomplete | 47.797 | 1 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-01 | deferred | None | N/A | 0 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V883-02 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 14 distinct issues and 4 actionable improvements.
