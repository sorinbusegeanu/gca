# ABTI Summary

- **Run:** `V8.8.7` / `20261204_0917`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.089981038376725
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 35 / 44 registered checks supported by evidence
- **Checklist results:** 26 pass, 8 warning, 1 fail, 8 insufficient evidence, 1 not applicable
- **Model calls:** 87

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-09:** Action starvation — No qualifying gaps in available decision evidence.
- **INSUFFICIENT_EVIDENCE R-10:** Lifecycle ownership — No qualifying gaps in available decision evidence.
- **FAIL F1-01:** Primary objective initialization — Checked for a nonempty committed primary objective in each recorded episode.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.602/299.602s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
- **WARNING E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-04:** Missed decision boundaries — 1 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — 2 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **R-04** (WARNING): 1 decision boundaries were missed.
2. Address **R-06** (WARNING): 2 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
3. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
4. Address **F1-01** (FAIL): Checked for a nonempty committed primary objective in each recorded episode.
5. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.602/299.602s=1.000 > 0.500 (uncertainty branch)
6. Address **E-02** (WARNING): off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
7. Address **E-04** (WARNING): First committed objective per episode, threshold 60.0 seconds.
8. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
9. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

## Evidence gaps for future validation

- **R-09:** No qualifying gaps in available decision evidence.
- **R-10:** No qualifying gaps in available decision evidence.
- **E-03:** Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **V82-05:** Attributed reward events reference a physical-dispatch trace record.
- **V82-06:** CPU updates require attributed execution, candidate identity and applied learning evidence.
- **V82-07:** Each reward event is applied no more than once.
- **V82-09:** Asynchronous processing latency p95 compared with 0.020s.
- **V82-10:** Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 1, "deferred": 7, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `67.929s`; investigation duration this resume: `239.252s`; cumulative investigation duration: `239.252s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `592.804s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 65.773 | 1 |  |
| V883-03 | complete | complete | 54.316 | 1 |  |
| V886-03 | incomplete | incomplete | 52.049 | 1 |  |
| V887-01 | incomplete | incomplete | 67.114 | 1 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| R7-01 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 11 distinct issues and 4 actionable improvements.
