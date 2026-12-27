# GCA Starter V2.0.23 — Repeated-run aggregate reporting

## Confirmed defect

The five-run V2.0.22 fast evaluation printed the correct per-game means and
cross-game mean, but the official runner built its top-level `aggregate_score` by
collapsing rows with repeated game IDs into a dictionary. That left the final run's
score for each game in `results.json` and `results.md`.

For `v2022-20261220_070827-gcastarter`, the CLI reported `0.056867` across games;
the top-level artifact aggregate incorrectly contained the last run's `0.051270`.
The five retained run-level results independently reproduce the CLI average.

## Correction

V2.0.23 averages the available run-level aggregates. It excludes non-finite,
boolean and unavailable values. Per-game and per-run result rows remain unchanged.

## Verification

- Added a regression with two run aggregates (`0.15`, `0.35`) and expected mean
  `0.25`; it failed before the correction and passes now.
- `.venv/bin/python -m pytest -q tests/test_gga_official_runtime.py::test_official_aggregate_score_averages_repetition_scores tests/test_gcastarter.py tests/test_gcastarter_v2_scripts.py tests/test_gcastarter_debug.py` — 101 passed.
- No gameplay rerun was needed; V2.0.23 changes report aggregation only.

V2.0.22's raw historical artifact is retained without alteration.
