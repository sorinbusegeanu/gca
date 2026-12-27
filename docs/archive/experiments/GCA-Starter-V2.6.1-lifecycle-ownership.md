# GCA Starter V2.6.1 — Lifecycle ownership corrections

## Changes

- Supported CPU opener actions use the normal script registration and execution path even when the action uses a lifecycle-related key.
- Failed recovery script registration is reported to the matching Start_Restart attempt as failed, allowing its candidate selection to advance.
- Start_Restart's `owns_input` result is the lifecycle ownership contract consumed by V2. Pending native execution retains its execution continuity.

## Validation

Focused Start_Restart and V2 policy regressions pass. No gameplay evaluation or benchmark was run; gameplay impact is unvalidated.
