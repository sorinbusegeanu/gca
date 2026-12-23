# GCA Starter V3.3.37 — Refresh lifecycle candidates after pending actions

## Confirmed cause

In the V3.3.36 Cavebots trace, Start_Restart physically clicked the defeat
dialog's `OK` button. The game returned to its title menu. A recovery observation
classified the menu as `start` while the next native lifecycle action was still
pending. `observe()` returned early for that pending action, so the candidate
pool was not rebuilt for the changed lifecycle classification. When the native
action completed, the stored image no longer indicated a visual change and the
old candidate pool was reused. Start_Restart yielded to gameplay; the CPU then
clicked the visible `CREDITS` button while `PLAY` was available.

Evidence is in `abti/v3336-20261223_084622-gcastarter/postmortem.md`, the raw
trace under `data/experiments/v3336-20261223_084622-gcastarter/`, and retained
screenshots `gga-1_cavebots_2312.jpg` (defeat dialog),
`gga-1_cavebots_2320.jpg` (title menu), and `gga-1_cavebots_2332.jpg` (pending
transition frame).

## Change

Start_Restart now marks recovery candidates stale when lifecycle state changes
within a start/restart opportunity. If a native action is pending, it retains
that marker across the early return. After execution evidence becomes terminal,
the controller refreshes candidates from the current lifecycle recognition
before selecting another action. Candidate refresh does not dispatch while a
native execution is pending.

## Validation

- Added a controller regression covering restart-to-start classification change
  during pending execution and expecting a grounded Play click after completion.
- `.venv/bin/python -m pytest tests/test_gcastarter_start_restart.py tests/test_gcastarter_gameplay_scripts.py tests/test_version_registry.py -q`: 279 passed.
- CLI help and `git diff --check` succeeded.
- Exact supplied Cavebots benchmark completed: raw 221 / normalized 0.368333;
  244 actions, 1050 steps; model response P50 7.681000 s, P95 8.695348 s.
- The trace confirms the defect is addressed: after a defeat at 225.8 s, the
  controller selected the grounded `OK` action, transitioned to `start`, then
  selected `start-click-play` at 227.8 s. At 229.8 s it logged
  `recovery_succeeded`. The official raw score is the observed best 221; the
  final score was 71 after the battle reset. The score improvement versus
  V3.3.36 is promising but needs a matched repeat.
- Artifact: `abti/v3337-20261223_090042-gcastarter/`; detailed trace and
  screenshots: `data/experiments/v3337-20261223_090042-gcastarter/`.
- Prior exact Cavebots run, V3.3.36: raw 109 / normalized 0.181667.
- Matched V3.3.37 confirmation: pending.

## Version

- GCA Starter version: `V3.3.37`
- Benchmark profile: `V3.3.37-GCA-Starter`
