# GCA Starter V2.1.5 — Execution timing and hold verification

## Scope

Fix five confirmed execution-verification defects from V2.1.4: non-hold actions
were subjected to hold-duration checks; scheduled durations were emitted as
execution timing; mixed clocks could be combined; zero-duration holds could pass
under frame tolerance; and simultaneous input duration was not measured as an
overlap.

## Changes

- Idle, pointer movement and scroll actions use native execution duration without
  requiring keyboard or mouse-button hold evidence.
- GGA execution timing now preserves runtime-confirmed start and termination
  fields and does not derive termination from requested duration or observation
  arrival.
- Verification accepts a duration interval only when both endpoints come from
  the same runtime clock. Incompatible evidence is unverified.
- Requested key/button holds require a positive measured duration, even when
  duration tolerance would otherwise allow zero.
- Combined keyboard and mouse-button holds are measured over their concurrent
  interval.

## Validation

Focused affected suites: 296 passed. The full suite had 2,025 passed, 14 skipped
and 2 unrelated existing failures: a missing retained GameScaling trace fixture
and a stale SciPy dependency-lock assertion. No gameplay benchmark was run;
score impact is unvalidated.
