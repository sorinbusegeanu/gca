# GCA Starter V3.3.91 — Enforcement hardening

## Confirmed corrections

- Spatial scripts now require a source context generation matching the current lifecycle/scene context. Prepared strategic requests are rejected if the context changes before submission.
- Terminal verification accumulators are released after execution feedback attribution. Pending physical execution and unresolved verification retain their accumulators.
- Strategic request source metadata is pruned when no script, pending response, active execution, or retained evidence references it.
- New strategic requests wait until the prior completion has been harvested, bounding outstanding completed responses while preserving request-ID correlation.

## Inspected without changes

Execution-boundary checks already preserve productive scripts and stop scripts when failure or invalid applicability is established. Engine-declared keyboard and mouse capabilities are enforced through script validation, lifecycle recovery candidate filtering, CPU registration, and final dispatch. No EN02 or EN06 defect was confirmed.

## Validation

Focused gameplay-script regressions pass (221 passed). The full suite passes (2,413 passed, 14 skipped). Gameplay score impact has not been benchmarked and remains unvalidated.
