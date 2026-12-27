# GCA Starter V2.7.5 — Official action accounting

## Root cause

The official GGA trace contract stores native execution IDs in each event's `correlations.execution_id`. The benchmark reader only inspected `payload.execution_id` when collecting completed executions. These actual completed events had no payload ID, so the set remained empty. The legacy fallback also excluded successful `sequence` steps to avoid double-counting individual realization steps. The combined behavior therefore reported zero actions despite completed native programs and physical input dispatches.

## Correction

Read the execution ID from the payload for older event shapes or from trace correlations for the canonical shape. Count the ID only on a `completed` event and deduplicate paired `action.execution` and `action.execution_feedback` records. This preserves the existing fallback and avoids counting `sequence` steps twice.

## Retained trace verification

The correction was checked by passing the retained V2.6.0 official runner output and trace files through `_read_official_run()` without starting gameplay. The previous `results.md` reported zero for every game's Actions column. The correlation-aware reader reports:

| Game | Completed execution IDs | Physical input dispatch records |
|---|---:|---:|
| Asteroid Capitalist | 604 | 1,747 |
| Blarglike | 4 | 8 |
| Cavebots | 303 | 812 |
| Off Line | 587 | 840 |

The action total counts unique completed native executions; physical input records are reported separately because a single execution can dispatch multiple key or mouse events.

## Regression and validation

- Added a compact fixture containing actual V2.6.0 `action.execution` and paired `action.execution_feedback` records whose ID is present only in correlations.
- The new test failed before the correction (`effective_actions == 0`) and passes after it (`effective_actions == 1`), proving the paired records are counted once.
- Relevant test suite: `tests/test_gga_official_runtime.py` and `tests/test_version_registry.py`.
- No gameplay benchmark was run. Score impact is unvalidated.
