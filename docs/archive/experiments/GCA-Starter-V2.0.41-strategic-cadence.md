# GCA Starter V2.0.41 — Strategic request cadence

## Root cause

The script-v2 decision loop advanced `_next_strategic_at` after calling the
submission method, even when that method returned immediately because a prior
request was pending. If a response crossed the next scheduled boundary, the
boundary was discarded and the client waited another full interval after the
response completed. This created gaps close to twice `--llm-freq` when latency
was near or above the configured interval.

## Correction

The submission method now reports whether it actually created a request. The
scheduler leaves an overdue deadline unchanged while the request slot is busy.
After the response is harvested, it submits using the latest observation and
advances the deadline to the first future cadence boundary. This prevents an
extra full-frequency wait and avoids a burst of catch-up requests.

The cadence is still bounded by model latency: serialized inference cannot
start requests more frequently than the previous HTTP request completes.

## Validation

- Regression reproduces a request pending across its due boundary, then checks
  immediate submission after completion and correct next-deadline placement.
- Focused tests: GCA Starter scripts, CLI, debug and benchmark tests — 160
  passed.
- Gameplay benchmark: not run; score is unvalidated.
