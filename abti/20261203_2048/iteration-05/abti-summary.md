# ABTI Summary

- **Run:** `V8.8.5` / `20261203_2048`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.06382275952672842
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 30 / 42 registered checks supported by evidence
- **Checklist results:** 24 pass, 6 warning, 0 fail, 11 insufficient evidence, 1 not applicable
- **Model calls:** 93

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-09:** Action starvation — No qualifying gaps in available decision evidence.
- **INSUFFICIENT_EVIDENCE R-10:** Lifecycle ownership — No qualifying gaps in available decision evidence.
- **WARNING E-01:** Lifecycle uncertainty — blarglike: uncertain/unknown 298.201/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.615/299.615s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.402/299.602s=0.986 > 0.250 (duration branch)
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING R-04:** Missed decision boundaries — 79 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — 10 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE V82-02:** Indicator measurement integrity — Measurement records include confidence, original observation and source region.
- **INSUFFICIENT_EVIDENCE V82-03:** Indicator temporal consistency — Reward change IDs and source observation order are consistent.
- **INSUFFICIENT_EVIDENCE V82-04:** Objective reward semantics — Reward labels are recognized and components remain normalized to [-1, 1].
- **INSUFFICIENT_EVIDENCE V82-05:** Reward attribution — Attributed reward events reference a physical-dispatch trace record.
- **INSUFFICIENT_EVIDENCE V82-06:** Objective reward learning influence — CPU updates require attributed execution, candidate identity and applied learning evidence.
- **INSUFFICIENT_EVIDENCE V82-07:** Objective reward duplicate prevention — Each reward event is applied no more than once.
- **INSUFFICIENT_EVIDENCE V82-08:** Evaluator isolation — Reward pipeline payloads are checked for evaluator-only fields.
- **INSUFFICIENT_EVIDENCE V82-09:** Objective extraction runtime budget — Asynchronous processing latency p95 compared with 0.020s.
- **INSUFFICIENT_EVIDENCE V82-10:** Offline reward/progress alignment — Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

## Prioritized next activities

1. Address **R-09** (INSUFFICIENT_EVIDENCE): No qualifying gaps in available decision evidence.
2. Address **R-10** (INSUFFICIENT_EVIDENCE): No qualifying gaps in available decision evidence.
3. Address **E-01** (WARNING): blarglike: uncertain/unknown 298.201/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.615/299.615s=1.000 > 0.500 (uncertainty branch)
4. Address **E-02** (WARNING): off_line: exhausted 295.402/299.602s=0.986 > 0.250 (duration branch)
5. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
6. Address **R-04** (WARNING): 79 decision boundaries were missed.
7. Address **R-06** (WARNING): 10 response parsing failure(s) were recorded after the configured episode duration; they are retained for diagnostics and were not available to affect gameplay.
8. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.
9. Address **V82-02** (INSUFFICIENT_EVIDENCE): Measurement records include confidence, original observation and source region.
10. Address **V82-03** (INSUFFICIENT_EVIDENCE): Reward change IDs and source observation order are consistent.
11. Address **V82-04** (INSUFFICIENT_EVIDENCE): Reward labels are recognized and components remain normalized to [-1, 1].
12. Address **V82-05** (INSUFFICIENT_EVIDENCE): Attributed reward events reference a physical-dispatch trace record.
13. Address **V82-06** (INSUFFICIENT_EVIDENCE): CPU updates require attributed execution, candidate identity and applied learning evidence.
14. Address **V82-07** (INSUFFICIENT_EVIDENCE): Each reward event is applied no more than once.
15. Address **V82-08** (INSUFFICIENT_EVIDENCE): Reward pipeline payloads are checked for evaluator-only fields.
16. Address **V82-09** (INSUFFICIENT_EVIDENCE): Asynchronous processing latency p95 compared with 0.020s.
17. Address **V82-10** (INSUFFICIENT_EVIDENCE): Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 0, "deferred": 1, "failed": 1, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 1, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `41.062s`; investigation duration this resume: `226.707s`; cumulative investigation duration: `226.707s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `632.221s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-02 | incomplete | incomplete | 47.401 | 1 |  |
| V81-05 | incomplete | incomplete | 62.724 | 1 |  |
| V81-06 | incomplete | incomplete | 57.799 | 1 |  |
| V883-01 | failed | failed | 58.783 | 1 | ValueError: updated_classification.target_version 'V8.8.6' is absent from the authoritative roadmap |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 5 distinct issues and 3 actionable improvements.
