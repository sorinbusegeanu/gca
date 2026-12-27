# GCA Starter V2.0.28 — Regression fixes

## Scope

Fixes five confirmed V2 defects without changing the architecture, prompts,
inference configuration or adaptive selection strategy:

- Lifecycle recovery remembers attempted start/restart scripts across recovery
  timeout and cooldown cycles. Current LLM lifecycle recommendations lead the
  candidate order and are tried before cycling back to failed standard scripts.
- CPU reward eligibility accepts successful official GGA tool feedback and
  remains restricted to confirmed CPU-originated actions.
- An accepted native `skip` continuation leaves the active script and step intact;
  only confirmed execution consumes the dispatched duration or advances a step.
- Every compatible standard gameplay script is restored to the explorer pool after
  reset, while lifecycle scripts remain in their separate pool.
- FastEval5 suppresses score averages and exits with failure unless every requested
  repetition has one complete result with finite raw and normalized scores for
  both games.

## Validation

Focused regressions reproduce each defect and pass after the corrections. The
existing test suite was run after implementation. No gameplay benchmark was run;
score impact is unvalidated.
