# GCA Starter V2.0.22 — Lifecycle retry cooldown

## Confirmed defect

V2.0.21 ended a failed lifecycle recovery after 10 seconds, then set
`_lifecycle_blocked_until_non_title`. If the same title or restart screen remained
visible, recovery was suppressed until that screen changed. Off Line traces showed
long title-screen intervals with no later lifecycle recovery cycle.

## Correction

After the 10-second recovery window, V2.0.22 releases normal arbitration for two
seconds and then permits a new lifecycle recovery attempt if the title screen is
still visible. A non-title observation clears the cooldown. Strategic and gameplay
queues remain available during recovery.

## Verification

- The regression test fails on V2.0.21 because title-screen recovery remains
  blocked after the deadline. It passes on V2.0.22 and verifies retry after the
  cooldown.
- `.venv/bin/python -m pytest -q tests/test_gcastarter.py tests/test_gcastarter_v2_scripts.py tests/test_gcastarter_debug.py` — 100 passed.
- Five-run fast evaluation: `data/experiments/GCA-Starter/V2.0.22/v2022-20261220_070827-gcastarter/`
- Configuration: Asteroid Capitalist and Off Line, 100 seconds each, five runs,
  seed 67, GPT-6-Luna medium, prompt v2.
- Gameplay scores: 10/10 episodes scored. Post-mortem visual review completed for
  9/10 episodes; one response failed schema validation because it repeated action
  IDs. Script consolidation completed with zero recommended scripts.

## Scores

| Game | V2.0.21 mean raw | V2.0.21 mean normalized | V2.0.22 mean raw | V2.0.22 mean normalized | Change |
|---|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 462.0 | 0.080208 | 484.0 | 0.084028 | +0.003819 |
| Off Line | 26.8 | 0.034315 | 23.2 | 0.029706 | -0.004609 |
| Mean across games | — | 0.057262 | — | 0.056867 | -0.000395 |

The retry correction did not improve aggregate score. In the four Off Line
episodes with completed visual review, restart-screen durations remained about
70.5–88.7 seconds. The traces show lifecycle scripts being retried after cooldown,
but the screen often remains on “press space to start”; the cause of those
physically dispatched actions failing to start gameplay is not established.
V2.0.21's review estimated an 80.46-second mean across its five Off Line episodes;
V2.0.22's four completed reviews averaged 78.20 seconds. This small approximate
difference is not enough to establish a gameplay improvement.

## Remaining findings

- Off Line recovery actions are dispatched but often do not produce a visible
  transition. The exact cause remains unknown.
- One visual post-mortem failed the strict schema because `execution_ids` contained
  duplicates. This affected report coverage, not gameplay execution.
- No generated script was recommended for retention; the consolidation report is
  `data/experiments/GCA-Starter/V2.0.22/v2022-20261220_070827-gcastarter/postmortem/script_consolidation.md`.

The standard four-game benchmark was not run. Gameplay improvement is unvalidated.
