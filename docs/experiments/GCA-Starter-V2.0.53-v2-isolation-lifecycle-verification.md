# GCA Starter V2.0.53 — V2 isolation, lifecycle and execution verification

## Hypothesis

Separating V2 gameplay from the mixed legacy policy and using a single lifecycle state machine and execution verifier will reduce duplicated behavior and make recovery and execution attribution consistent.

## Changes

- Moved V2-specific inference proposal handling, strategic prompt/request processing, lifecycle logic and script execution selection into `agents/_gcastarter/v2.py`, inherited by the policy shell. V1 inference and Agent57 decisions remain in the legacy methods and are not called by V2 `decide()`.
- Lifecycle recovery now has only `start`, `active` and `restart` states. It cancels active gameplay scripts, clears queued gameplay recommendations, releases held input, tries candidates sequentially and retains CPU ownership until physical script-step verification and two fresh non-title observations confirm gameplay.
- Removed lifecycle retry timeout, cooldown and suspended-script behavior. Failed candidates advance immediately; exhausted candidate pools start another pass while lifecycle owns execution.
- Added one authoritative record with invocation, step and native IDs, requested/confirmed inputs, frame-aware duration, and one of `completed`, `partial`, `failed`, `interrupted` or `unverified` statuses. Runtime CPU rewards, strategic history, post-mortem and script consolidation consume the shared verifier.
- Runtime script progression now requires physically verified completion; an accepted tool result alone does not advance a script or reward CPU exploration.

## Validation

- Focused suites: 170 passed.
- Full suite: 1,969 passed, 14 skipped, 4 pre-existing failures. The failures are one unavailable retained capability-health trace, one stale lockfile dependency expectation, and two legacy Agent57 CLI tests that expect an option absent from the current Starter CLI.
- Gameplay benchmark: not run; score impact is unvalidated.

## Risks and limits

Lifecycle recognition remains based on a remembered initial title screen and its generic visual matcher. A game that changes title-screen appearance substantially after restart may require better generic lifecycle evidence. Recovery intentionally continues without a deadline until a verified transition occurs.
