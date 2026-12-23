# GCA Starter V3.3.47 — deterministic postmortem fixes

## Changes

- Classifies invocation completion only after every known required step is verified, or a verified terminal invocation event confirms completion. Failed, interrupted and incomplete states remain distinct.
- Counts registered scripts only from `gcastarter.strategic_scripts` registration evidence and reports proposed scripts separately.
- Groups invocation data by script ID while retaining invocation records and their execution/observation correlations.
- Fixes confirmed-step and repeated-action Markdown field names and omits singleton physical actions.
- Filters debug artifacts by episode ID and trace-correlated request ID, preventing prompts, responses and screenshot references from leaking across episodes.
- Removes duplicate `trace_metrics`, `objective_indicator_metrics`, `current_state_metrics` and `runtime_score_reward_metrics` output groups and unreferenced calculations. Shared execution-step verification remains the source for script metrics.
- Bumps the deterministic postmortem JSON schema to version 4 for the revised metric layout.

## Validation

- `.venv/bin/python -m pytest tests/test_gga_postmortem.py tests/test_gga.py tests/test_gga_script_consolidation.py tests/test_gcastarter_start_restart.py tests/test_version_registry.py -q`: **205 passed**.
- No gameplay benchmark was run. Gameplay score impact is unvalidated.
