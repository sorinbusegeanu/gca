# GCA Starter V2.1.2 — Lifecycle startup, restart wait and verification alignment

## Defects corrected

- The first screenshot is not assumed to be a title screen when public controls or instructions provide no start cue. The CPU starts exploration without sending a lifecycle input. If a start cue is public, the existing generic start recovery remains enabled.
- A physically verified restart candidate is retained while the screen is still at the title. It gets two distinct title observations for the transition to appear before recovery advances to another candidate. An active transition still takes precedence and credits the candidate only when execution was verified.
- Execution verification now keeps each filtered physical dispatch paired with its own input snapshot. A dispatch from a native chunk without terminal feedback can no longer shift the pairing and make a later verified chunk appear physically incorrect.
- Episode clock resets preserve the active startup decision when no public start cue exists.

## Review limits

Games that expose no public start cue do not receive automatic start-screen or restart-screen recovery. The initial screenshot alone cannot establish whether an unfamiliar game is showing a title screen or active gameplay. This release chooses not to send lifecycle keys into a potentially active game. A generic visual classifier for this distinction remains a separate issue.

## Validation

- Focused Starter, verifier, adapter and consolidation suites: **258 passed**.
- Full repository suite: **1,999 passed, 14 skipped, 2 failed**. Failures remain the unavailable retained V10.2.109 trace fixture (`tests/test_capability_health.py`) and stale `scipy==1.18.1` dependency-lock expectation (`tests/test_dependency_manifest.py`).
- `git diff --check`: passed.
- Gameplay benchmark: not run; score impact is unvalidated.
