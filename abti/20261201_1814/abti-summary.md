# ABTI Summary

- **Run:** `V8.0` / `20261201_1814`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.15006
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 15 / 15 registered checks evaluated
- **Checklist results:** 10 pass, 5 warning, 0 fail, 0 insufficient evidence, 0 not applicable
- **Model calls:** 62

## Critical findings

- **WARNING R-01:** Screenshot capture latency — 1 latency samples are invalid or exceed 0.500s.
- **WARNING R-04:** Missed decision boundaries — 9 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure, unexpected cancellation or response parsing failure occurred.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.
- **WARNING R-08:** Input ownership and cleanup — Inputs remained held at the end of recorded trace.

## Prioritized next activities

1. Resolve **R-01** (WARNING): 1 latency samples are invalid or exceed 0.500s.
1. Resolve **R-04** (WARNING): 9 decision boundaries were missed.
1. Resolve **R-06** (WARNING): Inference failure, unexpected cancellation or response parsing failure occurred.
1. Resolve **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
1. Resolve **R-08** (WARNING): Inputs remained held at the end of recorded trace.
