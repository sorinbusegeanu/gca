# GCA Starter V3.3.35 — Limit retries after direct action failure

## Evidence and cause

V3.3.31–34 Cavebots traces record direct OCR failure feedback such as `can't
dig here` and `Unreachable block`. The CPU penalized the exact failed script
signature, which includes mouse target coordinates. Later model responses could
register nearby targets with the same ordered controls, and those sibling scripts
remained eligible. V3.3.33 attempted to limit this in the prompt, but responses
continued to produce multiple variants. The source therefore had no runtime
gate for the related action family.

## Change

`NotebookExplorer` now records a probe when a same-context action from a failed
ordered control family is physically verified as completed. The exact failed
signature remains excluded. One distinct target with the same control family may
be tried; after it completes, other target variants from that family are excluded
until a positive score reward on the family or a context change. Other control
families remain eligible. The integration occurs only after execution verification
reports `completed`; rejected, pending or unverified actions do not consume the
probe.

This is game-independent and does not change the script format, inference
schedule, strategic prompt, or lifecycle handling.

## Validation

- Regression coverage: one confirmed alternate probe, exclusion of sibling
  coordinate variants, reopening after same-family positive score progress, and
  notification from the production execution-feedback path.
- `.venv/bin/python -m pytest tests/test_gcastarter.py tests/test_gcastarter_gameplay_scripts.py tests/test_version_registry.py -q`: 280 passed.
- Exact Cavebots benchmark: running; score and trace review pending.
- V3.3.34 Cavebots: raw 118 / normalized 0.196667; score is noisy across runs.

## Version

- GCA Starter version: `V3.3.35`
- Benchmark profile label: `V3.3.35-GCA-Starter`
