# ABTI Summary

- **Run:** `V8.8.9-E11` / `V889R11-20261205T042849Z`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.07159077862617357
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 36 / 48 registered checks supported by evidence
- **Checklist results:** 29 pass, 6 warning, 1 fail, 9 insufficient evidence, 3 not applicable
- **Model calls:** 97

## Warnings, failures and evidence gaps

- **FAIL R-09:** Action starvation — Prolonged gaps with valid action proposals.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.599s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — 4 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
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

1. Address **R-06** (WARNING): 4 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
2. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
3. Address **R-09** (FAIL): Prolonged gaps with valid action proposals.
4. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.599s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
5. Address **E-02** (WARNING): off_line: exhausted 295.401/299.601s=0.986 > 0.250 (duration branch)
6. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
7. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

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

Investigation statuses: {"complete": 2, "deferred": 11, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `69.698s`; investigation duration this resume: `277.676s`; cumulative investigation duration: `277.676s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `552.608s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V889-01 | incomplete | incomplete | 54.732 | 1 |  |
| V889-02 | incomplete | incomplete | 60.958 | 1 |  |
| V887-01 | complete | complete | 76.24 | 1 |  |
| V889-03 | complete | complete | 85.746 | 1 |  |
| V889-04 | deferred | None | N/A | 0 |  |
| V886-01 | deferred | None | N/A | 0 |  |
| V886-03 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V889-05 | deferred | None | N/A | 0 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V886-02 | deferred | None | N/A | 0 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-03 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 15 distinct issues and 4 actionable improvements.
