# ABTI Summary

- **Run:** `V8.8.8-A` / `20261204_1215`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.053835894152795556
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 33 / 47 registered checks supported by evidence
- **Checklist results:** 27 pass, 6 warning, 0 fail, 11 insufficient evidence, 3 not applicable
- **Model calls:** 100

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-09:** Action starvation — No qualifying gaps in available decision evidence.
- **INSUFFICIENT_EVIDENCE R-10:** Lifecycle ownership — No qualifying gaps in available decision evidence.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.400/299.599s=0.986 > 0.250 (duration branch)
- **WARNING E-05:** Strategic initialization latency — Per-episode objective initialization timing compared with 2s/15s/20s targets.
- **WARNING E-06:** Strategic intervention effectiveness — Applicable strategic guidance followed by attributable beneficial objective reward within the window.
- **WARNING R-06:** Model inference and response parsing failures — 3 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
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

1. Address **R-06** (WARNING): 3 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
2. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
3. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.601/299.601s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.200/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.599/299.599s=1.000 > 0.500 (uncertainty branch)
4. Address **E-02** (WARNING): off_line: exhausted 295.400/299.599s=0.986 > 0.250 (duration branch)
5. Address **E-05** (WARNING): Per-episode objective initialization timing compared with 2s/15s/20s targets.
6. Address **E-06** (WARNING): Applicable strategic guidance followed by attributable beneficial objective reward within the window.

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

Investigation statuses: {"complete": 0, "deferred": 8, "failed": 0, "incomplete": 8, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 8, "timed_out": 0}

Classification freshness: `current`; classification duration: `75.025s`; investigation duration this resume: `194.573s`; cumulative investigation duration: `410.433s`; new calls: `4`; recorded calls: `8`; reused results: `4`; remaining budget: `405.409s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V8.8.8-A-03 | incomplete | incomplete | 59.04 | 1 |  |
| V81-05 | incomplete | incomplete | 77.436 | 1 |  |
| V886-01 | incomplete | incomplete | 31.836 | 1 |  |
| V886-03 | incomplete | incomplete | 47.548 | 1 |  |
| V887-01 | incomplete | incomplete | 56.035 | 1 |  |
| V887-03 | incomplete | incomplete | 53.316 | 1 |  |
| V81-06 | incomplete | incomplete | 40.473 | 1 |  |
| V886-02 | incomplete | incomplete | 44.749 | 1 |  |
| V887-02 | deferred | None | N/A | 0 |  |
| V887-04 | deferred | None | N/A | 0 |  |
| V8.8.8-A-02 | deferred | None | N/A | 0 |  |
| V8.8.8-A-01 | deferred | None | N/A | 0 |  |
| V8.8.8-A-04 | deferred | None | N/A | 0 |  |
| V887-05 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V8.8.8-A-05 | deferred | None | N/A | 0 |  |

Codex reported 16 distinct issues and 8 actionable improvements.
