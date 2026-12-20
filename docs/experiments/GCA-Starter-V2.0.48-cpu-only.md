# GCA Starter V2.0.48 — CPU-only mode

## Change

Adds the `--cpu` CLI flag. It selects the existing CPU script exploration and
lifecycle path without constructing a strategic model client, checking a model
endpoint, or scheduling strategic LLM requests. CPU-only mode also disables the
optional model-based Agent57 score reader. The runtime reports zero model calls.

Example:

```bash
.venv/bin/python -m tools.gcastarter --cpu --fasteval --debug
```

## Validation

Implementation and version registration are complete. Automated tests and gameplay
evaluation were not run.

V2.0.47 has an incomplete retained run directory from an interrupted experiment;
this feature therefore uses V2.0.48 to keep run identity distinct.
