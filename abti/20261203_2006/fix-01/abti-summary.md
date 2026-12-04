# ABTI Summary

- **Run:** `V8.8.4` / `20261203_2006`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0709691545739081
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 29 / 42 registered checks supported by evidence
- **Checklist results:** 23 pass, 6 warning, 0 fail, 12 insufficient evidence, 1 not applicable
- **Model calls:** 95

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-09:** Action starvation — No qualifying gaps in available decision evidence.
- **INSUFFICIENT_EVIDENCE R-10:** Lifecycle ownership — No qualifying gaps in available decision evidence.
- **WARNING E-01:** Lifecycle uncertainty — asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.606/299.606s=1.000 > 0.500 (uncertainty branch)
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.399/299.599s=0.986 > 0.250 (duration branch)
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING R-04:** Missed decision boundaries — 44 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure, unexpected cancellation or response parsing failure occurred.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE R-08:** Input ownership and cleanup — Legacy cleanup was marked complete without per-input release outcomes; final held-input state is unverified.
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
3. Address **E-01** (WARNING): asteroid_capitalist: uncertain/unknown 299.600/299.600s=1.000 > 0.500 (uncertainty branch); blarglike: uncertain/unknown 298.201/299.600s=0.995 > 0.500 (uncertainty branch); cavebots: uncertain/unknown 299.606/299.606s=1.000 > 0.500 (uncertainty branch)
4. Address **E-02** (WARNING): off_line: exhausted 295.399/299.599s=0.986 > 0.250 (duration branch)
5. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
6. Address **R-04** (WARNING): 44 decision boundaries were missed.
7. Address **R-06** (WARNING): Inference failure, unexpected cancellation or response parsing failure occurred.
8. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.
9. Address **R-08** (INSUFFICIENT_EVIDENCE): Legacy cleanup was marked complete without per-input release outcomes; final held-input state is unverified.
10. Address **V82-02** (INSUFFICIENT_EVIDENCE): Measurement records include confidence, original observation and source region.
11. Address **V82-03** (INSUFFICIENT_EVIDENCE): Reward change IDs and source observation order are consistent.
12. Address **V82-04** (INSUFFICIENT_EVIDENCE): Reward labels are recognized and components remain normalized to [-1, 1].
13. Address **V82-05** (INSUFFICIENT_EVIDENCE): Attributed reward events reference a physical-dispatch trace record.
14. Address **V82-06** (INSUFFICIENT_EVIDENCE): CPU updates require attributed execution, candidate identity and applied learning evidence.
15. Address **V82-07** (INSUFFICIENT_EVIDENCE): Each reward event is applied no more than once.
16. Address **V82-08** (INSUFFICIENT_EVIDENCE): Reward pipeline payloads are checked for evaluator-only fields.
17. Address **V82-09** (INSUFFICIENT_EVIDENCE): Asynchronous processing latency p95 compared with 0.020s.
18. Address **V82-10** (INSUFFICIENT_EVIDENCE): Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 1, "deferred": 6, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `60.163s`; investigation duration this resume: `332.184s`; cumulative investigation duration: `332.184s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `507.64s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 98.062 | 1 |  |
| V883-01 | incomplete | incomplete | 123.937 | 1 |  |
| V883-02 | incomplete | incomplete | 62.3 | 1 |  |
| V883-04 | complete | complete | 47.885 | 1 |  |
| V81-06 | deferred | None | N/A | 0 |  |
| R06-INFERENCE-FAILURES | deferred | None | N/A | 0 |  |
| R08-INPUT-CLEANUP | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V883-05 | deferred | None | N/A | 0 |  |

Codex reported 10 distinct issues and 4 actionable improvements.
