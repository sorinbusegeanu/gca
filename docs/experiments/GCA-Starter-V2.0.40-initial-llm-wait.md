# GCA Starter V2.0.40 — Initial strategic LLM wait

## Change

Added `--wait-llm-call SECONDS` to delay the first strategic LLM request while
the CPU explores independently. The default is 10 seconds; zero is accepted for
an immediate first request. This setting is independent of `--llm-freq`, which
continues to control the recurring request cadence after the first request.

The CLI passes the value into the GCA Starter runtime configuration. Runtime
initialization and episode reset schedule the first request at the configured
initial wait, then advance scheduled requests by the configured recurring
frequency.

## Validation

- Focused tests: `tests/test_gcastarter.py`,
  `tests/test_gcastarter_v2_scripts.py` and
  `tests/test_gcastarter_debug.py` — 140 passed.
- Gameplay benchmark: not run; score is unvalidated.
