# GCA Starter V3.2.26 — Strategic scheduler retry and delay fixes

## Change

Fixes B46–B49 in the independent strategic scheduler:

- Rearms scheduling after awaiting an existing inference task, regardless of successful completion, cancellation or failure.
- Sets an independent monotonic retry deadline after preparation exceptions and false submissions. The configured strategic interval bounds retries without requiring another gameplay callback.
- Defines P07 scheduling delay as scheduler activation time minus the intended monotonic inference deadline.

The strategic cadence, context checks and action arbitration remain unchanged.

## Validation

Focused regressions cover inference cancellation/rearming, preparation retry, submission retry and P07 deadline-based delay. `.venv/bin/python -m pytest tests/test_gcastarter_gameplay_scripts.py tests/test_version_registry.py -q` passed (**149 passed**). No gameplay benchmark was run; gameplay impact is unvalidated.
