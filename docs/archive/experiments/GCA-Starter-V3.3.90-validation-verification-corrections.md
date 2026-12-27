# GCA Starter V3.3.90 — Validation and verification corrections

## Corrections

Strategic response validation now checks memory operation shapes and enforces the memory and gameplay-plan fields requested by V5. Script key uniqueness is checked after physical-key normalization.

Execution verification now requires exact script invocation and step correlation, uses only canonical requested inputs recorded at selection, requires matching physical hold evidence before completing held steps, and uses recorded viewport and frame-duration values. Missing required evidence returns `unverified`.

Score evaluation includes failed and invalid responses in the applicable scenario denominators and rejects non-finite score or confidence values.

## Validation

Focused correction, execution-verification, memory, gameplay-script and version-registry tests pass (316 passed). The full suite passes (2,407 passed, 14 skipped). Gameplay score impact has not been benchmarked and remains unvalidated.
