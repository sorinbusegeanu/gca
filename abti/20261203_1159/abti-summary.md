# ABTI Summary

- **Run:** `V8.2` / `20261203_1159`
- **Configuration:** valid
- **Benchmark status:** partial
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 0, 'total': 4}
- **Effective checklist coverage:** 10 / 42 registered checks supported by evidence
- **Checklist results:** 7 pass, 1 warning, 2 fail, 31 insufficient evidence, 1 not applicable
- **Model calls:** 0

## Warnings, failures and evidence gaps

- **INSUFFICIENT_EVIDENCE R-09:** Action starvation — No qualifying gaps in available decision evidence.
- **INSUFFICIENT_EVIDENCE R-10:** Lifecycle ownership — No qualifying gaps in available decision evidence.
- **FAIL B-02:** Benchmark completion and game coverage — Completed/scored games: 0/4.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **WARNING V82-01:** Indicator discovery and objective association — Valid objective-linked indicator discoveries: 0/0.
- **INSUFFICIENT_EVIDENCE E-01:** Lifecycle uncertainty — No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
- **INSUFFICIENT_EVIDENCE E-02:** Recovery exhaustion — No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE F2-01:** Screenshot availability and integrity — Decoded distinct observation screenshot references.
- **INSUFFICIENT_EVIDENCE F2-02:** Screenshot freshness — Verified 0 of 0 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE F5-03:** Proposal freshness — Verified 0 of 0 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE F6-03:** Macro horizon — Verified 0 of 0 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE F7-07:** Dispatch reconciliation — Verified 0 of 0 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE F9-04:** Rejection penalty attribution — Verified 0 of 0 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE M-05:** Inference latency outliers — Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **INSUFFICIENT_EVIDENCE R-01:** Screenshot capture latency — No matching trace or benchmark latency samples.
- **INSUFFICIENT_EVIDENCE R-02:** Decision latency — No matching trace or benchmark latency samples.
- **INSUFFICIENT_EVIDENCE R-03:** Observation-to-action latency — No matching trace or benchmark latency samples.
- **INSUFFICIENT_EVIDENCE R-06:** Model inference and response parsing failures — No inference lifecycle evidence.
- **INSUFFICIENT_EVIDENCE R-07:** Request, proposal, macro and controller lifecycle reconciliation — Lifecycle evidence not available.
- **INSUFFICIENT_EVIDENCE R-08:** Input ownership and cleanup — Input ownership evidence unavailable.
- **INSUFFICIENT_EVIDENCE R-11:** Lifecycle telemetry completeness — Lifecycle state coverage across recorded decisions.
- **INSUFFICIENT_EVIDENCE R-12:** Action accounting — Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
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
3. Address **B-02** (FAIL): Completed/scored games: 0/4.
4. Address **R-05** (FAIL): Action errors or decision timeouts occurred.
5. Address **V82-01** (WARNING): Valid objective-linked indicator discoveries: 0/0.
6. Address **E-01** (INSUFFICIENT_EVIDENCE): No recovery exhaustion branch exceeded configured thresholds (duration <= 0.500; success >= 0.200 after 3 attempts).
7. Address **E-02** (INSUFFICIENT_EVIDENCE): No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
8. Address **E-03** (INSUFFICIENT_EVIDENCE): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
9. Address **E-04** (INSUFFICIENT_EVIDENCE): First committed objective per episode, threshold 60.0 seconds.
10. Address **F2-01** (INSUFFICIENT_EVIDENCE): Decoded distinct observation screenshot references.
11. Address **F2-02** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
12. Address **F5-03** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
13. Address **F6-03** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
14. Address **F6-04** (INSUFFICIENT_EVIDENCE): Checked rejection and expiry records for specific reasons.
15. Address **F7-07** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
16. Address **F9-04** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
17. Address **M-05** (INSUFFICIENT_EVIDENCE): Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
18. Address **R-01** (INSUFFICIENT_EVIDENCE): No matching trace or benchmark latency samples.
19. Address **R-02** (INSUFFICIENT_EVIDENCE): No matching trace or benchmark latency samples.
20. Address **R-03** (INSUFFICIENT_EVIDENCE): No matching trace or benchmark latency samples.
21. Address **R-06** (INSUFFICIENT_EVIDENCE): No inference lifecycle evidence.
22. Address **R-07** (INSUFFICIENT_EVIDENCE): Lifecycle evidence not available.
23. Address **R-08** (INSUFFICIENT_EVIDENCE): Input ownership evidence unavailable.
24. Address **R-11** (INSUFFICIENT_EVIDENCE): Lifecycle state coverage across recorded decisions.
25. Address **R-12** (INSUFFICIENT_EVIDENCE): Physical inputs and high-level completions have distinct counts. Held-state updates and waits can complete without new input.
26. Address **V82-02** (INSUFFICIENT_EVIDENCE): Measurement records include confidence, original observation and source region.
27. Address **V82-03** (INSUFFICIENT_EVIDENCE): Reward change IDs and source observation order are consistent.
28. Address **V82-04** (INSUFFICIENT_EVIDENCE): Reward labels are recognized and components remain normalized to [-1, 1].
29. Address **V82-05** (INSUFFICIENT_EVIDENCE): Attributed reward events reference a physical-dispatch trace record.
30. Address **V82-06** (INSUFFICIENT_EVIDENCE): CPU updates require attributed execution, candidate identity and applied learning evidence.
31. Address **V82-07** (INSUFFICIENT_EVIDENCE): Each reward event is applied no more than once.
32. Address **V82-08** (INSUFFICIENT_EVIDENCE): Reward pipeline payloads are checked for evaluator-only fields.
33. Address **V82-09** (INSUFFICIENT_EVIDENCE): Asynchronous processing latency p95 compared with 0.020s.
34. Address **V82-10** (INSUFFICIENT_EVIDENCE): Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.

Investigation statuses: {"complete": 1, "deferred": 2, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `35.741s`; investigation duration this resume: `237.587s`; cumulative investigation duration: `237.587s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `626.664s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| B-02 | complete | complete | 73.508 | 1 |  |
| V81-05 | incomplete | incomplete | 67.537 | 1 |  |
| V81-06 | incomplete | incomplete | 43.793 | 1 |  |
| V8.2-validation | incomplete | incomplete | 52.749 | 1 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| V81-03 | deferred | None | N/A | 0 |  |

Codex reported 6 distinct issues and 4 actionable improvements.
