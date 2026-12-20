# GCA Starter V2.1.6 — Execution continuity and evidence

## Scope

Correct the confirmed execution-path and evidence defects in the V2.1.4 review
while preserving the V2 CPU-script and asynchronous strategic architecture.

## Changes

- CPU opener actions execute unless their controls are explicitly lifecycle
  controls. A terminal partial or unverified native chunk clears the active
  script, preventing repeated dispatch of a chunk with no verified progress.
- Mouse-only native chunks now produce physical pointer dispatch events. Rejected
  native continuations are recorded as failed.
- The shared verifier rejects unexpected simultaneous inputs and does not confirm
  a requested dispatch lacking its native completion. Unrelated orphan chunks do
  not invalidate a separately verified action.
- Postmortem inactivity intervals include confirmed held-input spans. Script
  consolidation no longer invents an execution termination timestamp from event
  arrival time.
- Existing V2.1.5 duration, clock-domain, hold and overlap corrections remain in
  force.

## Validation

Eight targeted regressions pass. The affected GCA Starter, adapter, verification,
consolidation and postmortem suites pass (304 passed). The full suite reports
2,033 passed and 14 skipped, with two unrelated existing failures: the retained
GameScaling trace fixture is absent and the dependency-lock test expects a SciPy
pin not present in the lock. No gameplay benchmark was run; score impact is
unvalidated.
