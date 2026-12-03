# ABTI Summary

- **Run:** `V8.1d-run2` / `20261203_0818`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.07828
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 27 / 32 registered checks supported by evidence
- **Checklist results:** 21 pass, 6 warning, 0 fail, 4 insufficient evidence, 1 not applicable
- **Model calls:** 109

## Warnings, failures and evidence gaps

- **WARNING E-01:** Lifecycle uncertainty — Observed state duration fraction, threshold 0.5.
- **WARNING E-02:** Recovery exhaustion — Observed state duration fraction, threshold 0.25.
- **WARNING R-01:** Screenshot capture latency — 1 latency samples are invalid or exceed 0.500s.
- **WARNING R-04:** Missed decision boundaries — 75 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure, unexpected cancellation or response parsing failure occurred.
- **WARNING R-08:** Input ownership and cleanup — Inputs remained held at the end of recorded trace.
- **INSUFFICIENT_EVIDENCE E-03:** Rejection attribution — Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
- **INSUFFICIENT_EVIDENCE E-04:** Objective initialization latency — First committed objective per episode, threshold 60.0 seconds.
- **INSUFFICIENT_EVIDENCE F6-03:** Macro horizon — Verified 0 of 0 eligible samples. 0 violated the rule.
- **INSUFFICIENT_EVIDENCE F9-04:** Rejection penalty attribution — Verified 0 of 0 eligible samples. 0 violated the rule.

## Prioritized next activities

1. Address **E-01** (WARNING): Observed state duration fraction, threshold 0.5.
2. Address **E-02** (WARNING): Observed state duration fraction, threshold 0.25.
3. Address **R-01** (WARNING): 1 latency samples are invalid or exceed 0.500s.
4. Address **R-04** (WARNING): 75 decision boundaries were missed.
5. Address **R-06** (WARNING): Inference failure, unexpected cancellation or response parsing failure occurred.
6. Address **R-08** (WARNING): Inputs remained held at the end of recorded trace.
7. Address **E-03** (INSUFFICIENT_EVIDENCE): Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
8. Address **E-04** (INSUFFICIENT_EVIDENCE): First committed objective per episode, threshold 60.0 seconds.
9. Address **F6-03** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.
10. Address **F9-04** (INSUFFICIENT_EVIDENCE): Verified 0 of 0 eligible samples. 0 violated the rule.

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `37.613s`; investigation duration this resume: `362.003s`; cumulative investigation duration: `362.003s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `500.374s`.

| Issue | Current status | Last attempt | Duration (s) | Attempts | Error |
|---|---|---|---:|---:|---|
| V81-05 | incomplete | incomplete | 116.668 | 1 |  |
| V81-06 | incomplete | incomplete | 90.245 | 1 |  |
| V81-03 | incomplete | incomplete | 89.844 | 1 |  |
| ABTI-NEW-02 | incomplete | incomplete | 65.246 | 1 |  |
| V81-02 | deferred | None | N/A | 0 |  |
| ABTI-NEW-01 | deferred | None | N/A | 0 |  |

Codex reported 6 distinct issues and 4 actionable improvements.
