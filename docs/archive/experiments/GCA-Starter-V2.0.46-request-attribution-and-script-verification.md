# GCA Starter V2.0.46 — Request attribution and script verification

## Scope

Fixes three V2 script-trace defects while preserving the existing prompts, script
schema, CPU selection strategy, and FastEval configuration.

- Successfully executed LLM-recommended restart scripts remain in the lifecycle
  pool and receive priority on later restart attempts.
- Script execution trace events carry their originating strategic request ID and
  a unique script invocation ID. A script continuing across a later response
  retains its original request ID.
- Script consolidation separates invocations, verifies ordered step execution,
  and checks confirmed execution duration against the dispatched duration. Only
  complete, duration-verified invocations are eligible for retention.

## Validation

Focused Starter, post-mortem, and consolidation tests pass (171 passed). The full
suite reports 1,951 passed and 14 skipped, with four unrelated failures: a missing
retained capability-health artifact, a stale dependency-lock expectation, and two
legacy Agent57 CLI tests. No gameplay benchmark was run; score impact is
unvalidated.
