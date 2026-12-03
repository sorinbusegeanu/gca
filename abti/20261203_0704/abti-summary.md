# ABTI Summary

- **Run:** `V8.1b` / `20261203_0704`
- **Configuration:** valid
- **Benchmark status:** partial
- **Aggregate normalized score:** 0.00032
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 24 / 32 registered checks supported by evidence
- **Checklist results:** 18 pass, 4 warning, 2 fail, 7 insufficient evidence, 1 not applicable
- **Model calls:** 4

## Warnings, failures and evidence gaps

- **FAIL B-02:** Benchmark completion and game coverage — Completed/scored games: 0/4.
- **FAIL R-05:** Action execution errors and timeouts — Action errors or decision timeouts occurred.
- **WARNING E-01:** Lifecycle uncertainty — Observed state duration fraction, threshold 0.5.
- **WARNING R-01:** Screenshot capture latency — 1 latency samples are invalid or exceed 0.500s.
- **WARNING R-04:** Missed decision boundaries — 5 decision boundaries were missed.
- **WARNING R-11:** Lifecycle telemetry completeness — Lifecycle state coverage across recorded decisions.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE F5-03:** Proposal freshness — Verified 0 of 0 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE F6-03:** Macro horizon — Verified 0 of 0 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE F6-04:** Macro rejection reasons — Checked rejection and expiry records for specific reasons.
- **INSUFFICIENT_EVIDENCE F9-04:** Rejection penalty attribution — Verified 0 of 0 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE M-05:** Inference latency outliers — Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.

## Prioritized next activities

1. Address **B-02** (FAIL): Completed/scored games: 0/4.
2. Address **R-05** (FAIL): Action errors or decision timeouts occurred.
3. Address **E-01** (WARNING): Observed state duration fraction, threshold 0.5.
4. Address **R-01** (WARNING): 1 latency samples are invalid or exceed 0.500s.
5. Address **R-04** (WARNING): 5 decision boundaries were missed.
6. Address **R-11** (WARNING): Lifecycle state coverage across recorded decisions.
7. Address **E-03** (INSUFFICIENT_EVIDENCE): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
8. Address **E-04** (INSUFFICIENT_EVIDENCE): First committed objective per episode, threshold 60.0 seconds.
9. Address **F5-03** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
10. Address **F6-03** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
11. Address **F6-04** (INSUFFICIENT_EVIDENCE): Checked rejection and expiry records for specific reasons.
12. Address **F9-04** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
13. Address **M-05** (INSUFFICIENT_EVIDENCE): Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `32.683s`; investigation duration this resume: `283.843s`; cumulative investigation duration: `283.843s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `583.467s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 79.989 | 1 |  |
| V81-06 | incomplete | incomplete | 53.046 | 1 |  |
| V81-03 | incomplete | incomplete | 92.851 | 1 |  |
| V81-02 | incomplete | incomplete | 57.957 | 1 |  |

Codex reported 4 distinct issues and 4 actionable improvements.
