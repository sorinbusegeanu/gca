# ABTI Summary

- **Run:** `V8.0-corrected` / `20261201_1927`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.124728
- **Scoring coverage:** {'scored': 4, 'total': 4}
- **Effective checklist coverage:** 15 / 15 registered checks evaluated
- **Checklist results:** 10 pass, 4 warning, 0 fail, 1 insufficient evidence, 0 not applicable
- **Model calls:** 57

## Critical findings

- **WARNING R-01:** Screenshot capture latency — 1 latency samples are invalid or exceed 0.500s.
- **WARNING R-04:** Missed decision boundaries — 13 decision boundaries were missed.
- **WARNING R-06:** Model inference and response parsing failures — Inference failure, unexpected cancellation or response parsing failure occurred.
- **WARNING R-07:** Request, proposal, macro and controller lifecycle reconciliation — Requests or produced proposals lack a matching response or terminal state.

## Prioritized next activities

1. Resolve **R-01** (WARNING): 1 latency samples are invalid or exceed 0.500s.
1. Resolve **R-04** (WARNING): 13 decision boundaries were missed.
1. Resolve **R-06** (WARNING): Inference failure, unexpected cancellation or response parsing failure occurred.
1. Resolve **R-07** (WARNING): Requests or produced proposals lack a matching response or terminal state.
