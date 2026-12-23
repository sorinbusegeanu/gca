# GCA Starter V3.3.48 — postmortem statistical comparison

## Changes

- Adds optional comparisons against separate current-working and best-performing postmortems, including pooling additional reports for the same version.
- Compares matching game's individual normalized evaluator scores with SciPy's one-sided Welch t-test (`candidate < reference`, unequal variances, significance threshold 0.05).
- Writes reference/candidate versions, repetition counts, means, sample standard deviations, candidate-minus-reference difference, p-value and per-reference decision to JSON and Markdown.
- A significant deterioration against either reference yields `revert`. Adequately sampled comparisons with no significant deterioration yield `retain`. Missing comparable repetitions yield `inconclusive`, prompting matched additional runs.
- Adds a postmortem CLI for the two distinct references and additional candidate repetitions. The comparison decision is also returned by the Python API.
- Bumps the deterministic postmortem JSON schema to version 5.
- Updates the optimization skill and investigation field guide to follow these decisions and preserve separate working and best-performing references.

## Validation

- `.venv/bin/python -m pytest tests/test_gga_postmortem.py tests/test_version_registry.py -q`: **24 passed**. Tests cover significant deterioration, improvement, equal-score test uncertainty, insufficient samples, dual references and pooling additional candidate repetitions.
- No gameplay benchmark was run. Gameplay score impact is unvalidated.
