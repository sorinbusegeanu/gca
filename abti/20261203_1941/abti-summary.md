# ABTI Summary

- **Run:** `V8.8.3` / `20261203_1941`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.12738958689002702
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 30 / 42 registered checks supported by evidence
- **Checklist results:** 23 pass, 6 warning, 1 fail, 11 insufficient evidence, 1 not applicable
- **Model calls:** 89

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-09:** Action starvation — No qualifying gaps in available decision evidence.
- **INSUFFICIENT_EVIDENCE R-10:** Lifecycle ownership — No qualifying gaps in available decision evidence.
- **FAIL F2-01:** Screenshot availability and integrity — Decoded distinct observation screenshot references.
- **WARNING E-01:** Lifecycle uncertainty — No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
- **WARNING E-02:** Recovery exhaustion — off_line: exhausted 295.402/299.602s=0.986 > 0.250 (duration branch)
- **WARNING E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure, unexpected cancellation or response parsing failure occurred.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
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
3. Address **F2-01** (FAIL): Decoded distinct observation screenshot references.
4. Address **E-01** (WARNING): No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
5. Address **E-02** (WARNING): off_line: exhausted 295.402/299.602s=0.986 > 0.250 (duration branch)
6. Address **E-03** (WARNING): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
7. Address **R-06** (WARNING): Inference failure, unexpected cancellation or response parsing failure occurred.
8. Address **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
9. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.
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

Classification freshness: `current`; classification duration: `56.25s`; investigation duration this resume: `317.889s`; cumulative investigation duration: `317.889s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `525.846s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 49.517 | 1 |  |
| V81-06 | complete | complete | 101.203 | 1 |  |
| V883-01 | incomplete | incomplete | 111.65 | 1 |  |
| V883-02 | incomplete | incomplete | 55.519 | 1 |  |
| V883-04 | deferred | None | N/A | 0 |  |
| V884-01 | deferred | None | N/A | 0 |  |
| V884-02 | deferred | None | N/A | 0 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V883-05 | deferred | None | N/A | 0 |  |

Codex reported 10 distinct issues and 4 actionable improvements.
