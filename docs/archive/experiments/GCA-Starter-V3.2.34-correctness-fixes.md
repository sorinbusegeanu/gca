# GCA Starter V3.2.34 — Strategic and recovery correctness fixes

## Hypothesis

Source-confirmed defects in lifecycle handoff, asynchronous request freshness,
prompt fitting and persistent-memory accounting can be corrected without changing
the gameplay architecture or running a gameplay benchmark.

## Changes

- A completed start action now yields input ownership while fresh observations
  assess the transition. Start_Restart reacquires ownership when it dispatches a
  retry; restart-screen ownership remains unchanged.
- The strategic scheduler discards preparation based on an observation that is
  no longer current and rebuilds the request from the latest observation in the
  same valid episode and context.
- Strategic input fitting still removes older screenshots first. If necessary,
  it omits complete execution-history and transferable-memory sections with an
  explicit marker; it no longer cuts the user prompt at an arbitrary character.
  Requests whose required content still exceeds the configured budget fail with
  the existing clear budget error.
- Memory deduplication now requires both sufficient token overlap and comparable
  lesson length, preserving useful extensions to existing lessons.
- Persisted multi-sentence lesson entries are checked as complete lines, so
  successful writes are reflected accurately in consolidation results.

## Verification

Focused GCA Starter suites: 252 passed. Full repository suite: 2,279 passed,
14 skipped because retained artifacts or optional external installations were
unavailable. Regressions cover recovery handoff and retry, stale scheduler
preparation, budget fitting without loss of trailing response instructions,
useful memory extensions and persisted multi-sentence lessons. Gameplay score
impact remains unvalidated; no gameplay benchmark was run.
