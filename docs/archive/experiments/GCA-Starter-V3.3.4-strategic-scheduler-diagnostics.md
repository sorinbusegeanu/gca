# GCA Starter V3.3.4 — Strategic scheduler diagnostics

## Configuration

Ran the requested four-game benchmark with V3, Qwen4, reasoning off, 10 generated scripts, 100 findings words, 10-second strategic cadence, 1-second screenshot sampling and 100 seconds per game. Run: `v334-20261222_225104-gcastarter`.

## Results

| Game | Raw score | Normalized score | Strategic HTTP requests |
|---|---:|---:|---:|
| Asteroid Capitalist | 0 | 0.000000 | 0 |
| Blarglike | 1 | 0.000000 | 0 |
| Cavebots | 89 | 0.148333 | 0 |
| Off Line | 38 | 0.048656 | 0 |
| Aggregate | — | 0.049247 | 0 |

## Confirmed cause

V3.3.4 tracing showed the scheduler started and repeatedly reached request preparation. Every attempt failed in `_fit_strategic_input_budget()` with `ValueError: strategic system prompt and response schema exceed the 3000-token input limit`. Consequently `_submit_strategic_request_internal()` was never reached and the server received no request. This explains the zero model calls in V3.3.2 and V3.3.3 as well; those versions did not expose the preparation failure in their episode traces.

## Correction

V3.3.5 shortens the V3 system prompt, preserving score focus, evidence-based reasoning, controlled tests and reassessment after state changes. The fitting error now reports the minimum estimated token count and retained screenshot count. A regression test verifies that the V3 prompt, response schema at the requested limits, core request context and one current screenshot fit within 3,000 tokens.

The correction's gameplay impact remains unvalidated until the next comparable run.
