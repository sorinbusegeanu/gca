# ABTI Summary

- **Run:** `V8.1` / `20261201_2155`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.086359
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 29 / 32 registered checks supported by evidence
- **Checklist results:** 22 pass, 7 warning, 0 fail, 3 insufficient evidence, 0 not applicable
- **Model calls:** 49

## Critical findings

- **WARNING R-01:** Screenshot capture latency — 1 latency samples are invalid or exceed 0.500s.
- **WARNING R-04:** Missed decision boundaries — 65 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure, unexpected cancellation or response parsing failure occurred.
- **WARNING M-05:** Inference latency outliers — Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
- **WARNING E-01:** Lifecycle uncertainty — Observed state duration fraction, threshold 0.5.

## Prioritized next activities

1. Resolve **R-01** (WARNING): 1 latency samples are invalid or exceed 0.500s.
1. Resolve **R-04** (WARNING): 65 decision boundaries were missed.
1. Resolve **R-06** (WARNING): Inference failure, unexpected cancellation or response parsing failure occurred.
1. Resolve **M-05** (WARNING): Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
1. Resolve **E-01** (WARNING): Observed state duration fraction, threshold 0.5.

Investigation statuses: {"complete": 0, "deferred": 4, "failed": 1, "incomplete": 2}

| Issue | Status | Duration (s) | Attempts | Error |
|---|---|---:|---:|---|
| V81-05 | failed | 180.126 | 1 | TimeoutError: investigation exceeded 180.0s wall-clock budget |
| V81-06 | incomplete | 170.046 | 1 |  |
| V81-02 | incomplete | 157.231 | 1 |  |
| V81-03 | deferred | N/A | 0 |  |
| V81-07 | deferred | N/A | 0 |  |
| V81-08 | deferred | N/A | 0 |  |
| V81-09 | deferred | N/A | 0 |  |

Codex reported 8 distinct issues and 2 actionable improvements.
