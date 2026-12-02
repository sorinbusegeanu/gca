# ABTI Summary

- **Run:** `V8.1` / `20261201_2155`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.086359
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 29 / 32 registered checks supported by evidence
- **Checklist results:** 22 pass, 7 warning, 0 fail, 3 insufficient evidence, 0 not applicable
- **Model calls:** 49

## Warnings, failures and evidence gaps

- **WARNING E-01:** Lifecycle uncertainty — Observed state duration fraction, threshold 0.5.
- **WARNING E-02:** Recovery exhaustion — Observed state duration fraction, threshold 0.25.
- **WARNING E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **WARNING M-05:** Inference latency outliers — Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **WARNING R-01:** Screenshot capture latency — 1 latency samples are invalid or exceed 0.500s.
- **WARNING R-04:** Missed decision boundaries — 65 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure, unexpected cancellation or response parsing failure occurred.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE F5-03:** Proposal freshness — Verified 0 of 44 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE F9-04:** Rejection penalty attribution — Verified 0 of 0 eligible samples. 0 violated the rule.

## Prioritized next activities

1. Address **E-01** (WARNING): Observed state duration fraction, threshold 0.5.
2. Address **E-02** (WARNING): Observed state duration fraction, threshold 0.25.
3. Address **E-04** (WARNING): First committed objective per episode, threshold 60.0 seconds.
4. Address **M-05** (WARNING): Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
5. Address **R-01** (WARNING): 1 latency samples are invalid or exceed 0.500s.
6. Address **R-04** (WARNING): 65 decision boundaries were missed.
7. Address **R-06** (WARNING): Inference failure, unexpected cancellation or response parsing failure occurred.
8. Address **E-03** (INSUFFICIENT_EVIDENCE): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
9. Address **F5-03** (INSUFFICIENT_EVIDENCE): Verified 0 of 44 eligible samples. 0 violated the rule.
10. Address **F9-04** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.

Investigation statuses: {"complete": 0, "deferred": 6, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 2}

Classification freshness: `current`; classification duration: `70.184s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `870.502s`; new calls: `0`; recorded calls: `6`; reused results: `2`; remaining budget: `239.995s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 139.525 | 2 |  |
| V81-06 | deferred | timed_out | 121.24 | 2 | TimeoutError: investigation exceeded 120.0s wall-clock budget |
| V81-02 | incomplete | incomplete | 102.334 | 2 |  |
| V81-03 | deferred | None | N/A | 0 |  |
| V81-07 | deferred | None | N/A | 0 |  |
| V81-08 | deferred | None | N/A | 0 |  |
| V81-09 | deferred | None | N/A | 0 |  |
| V81-01 | deferred | None | N/A | 0 |  |

Codex reported 8 distinct issues and 2 actionable improvements.
