# GCA Starter V2.0.56 — V2 isolation and strategic memory

## Scope

Moved the legacy tactical request helpers and `StarterReasoningMemory` into
`agents/gcastarter.py`. The standalone `GcaStarterV2Policy` now tracks only its
strategic script request lifecycle; unused tactical proposal slots and Agent57
state were removed. Strategic findings reset with each episode, and retained
findings use the configured `--max-words` value without a separate 50-word cap.
The V2 architecture description now documents the standalone config, 10-second
default cadence, 0.6-second screenshot sampling, response contents, and lifecycle
recovery.

## Validation

- Focused Starter suites: 157 passed.
- Full repository suite: 1,991 passed, 14 skipped, 2 pre-existing failures (missing retained V10.2.109 trace and stale scipy dependency-lock assertion).
- Gameplay benchmark: not run; score impact is unvalidated.

## Benchmark profile

`V2.0.56-GCA-Starter` inherits the V2.0.55 execution settings. No gameplay or
script-library behavior was intentionally changed.
