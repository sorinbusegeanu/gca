# ABTI Summary

- **Run:** `V8.8.1` / `20261203_1738`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.088297
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 28 / 42 registered checks supported by evidence
- **Checklist results:** 21 pass, 6 warning, 1 fail, 13 insufficient evidence, 1 not applicable
- **Model calls:** 106

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-09:** Action starvation — No qualifying gaps in available decision evidence.
- **INSUFFICIENT_EVIDENCE R-10:** Lifecycle ownership — No qualifying gaps in available decision evidence.
- **FAIL B-03:** Score calculation correctness — Score normalization or aggregate does not match official calculation.
- **WARNING E-01:** Lifecycle uncertainty — No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.402/299.602s=0.986 > 0.250 (duration branch)
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING R-04:** Missed decision boundaries — 73 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure, unexpected cancellation or response parsing failure occurred.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE F9-04:** Rejection penalty attribution — Verified 0 of 0 eligible samples. 0 violated the rule.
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
3. Address **B-03** (FAIL): Score normalization or aggregate does not match official calculation.
4. Address **E-01** (WARNING): No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
5. Address **E-02** (WARNING): off_line: exhausted 295.402/299.602s=0.986 > 0.250 (duration branch)
6. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
7. Address **R-04** (WARNING): 73 decision boundaries were missed.
8. Address **R-06** (WARNING): Inference failure, unexpected cancellation or response parsing failure occurred.
9. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.
10. Address **E-04** (INSUFFICIENT_EVIDENCE): First committed objective per episode, threshold 60.0 seconds.
11. Address **F9-04** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
12. Address **V82-02** (INSUFFICIENT_EVIDENCE): Measurement records include confidence, original observation and source region.
13. Address **V82-03** (INSUFFICIENT_EVIDENCE): Reward change IDs and source observation order are consistent.
14. Address **V82-04** (INSUFFICIENT_EVIDENCE): Reward labels are recognized and components remain normalized to [-1, 1].
15. Address **V82-05** (INSUFFICIENT_EVIDENCE): Attributed reward events reference a physical-dispatch trace record.
16. Address **V82-06** (INSUFFICIENT_EVIDENCE): CPU updates require attributed execution, candidate identity and applied learning evidence.
17. Address **V82-07** (INSUFFICIENT_EVIDENCE): Each reward event is applied no more than once.
18. Address **V82-08** (INSUFFICIENT_EVIDENCE): Reward pipeline payloads are checked for evaluator-only fields.
19. Address **V82-09** (INSUFFICIENT_EVIDENCE): Asynchronous processing latency p95 compared with 0.020s.
20. Address **V82-10** (INSUFFICIENT_EVIDENCE): Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 0, "deferred": 3, "failed": 1, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 1, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `39.068s`; investigation duration this resume: `385.29s`; cumulative investigation duration: `385.29s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `475.632s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 94.689 | 1 |  |
| V81-06 | incomplete | incomplete | 140.167 | 1 |  |
| B-03 | failed | failed | 56.163 | 1 | ValueError: updated_classification.target_version 'V8.8.2' is absent from the authoritative roadmap |
| V81-02 | incomplete | incomplete | 94.271 | 1 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V88-01 | deferred | None | N/A | 0 |  |
| R6-01 | deferred | None | N/A | 0 |  |

Codex reported 7 distinct issues and 3 actionable improvements.
