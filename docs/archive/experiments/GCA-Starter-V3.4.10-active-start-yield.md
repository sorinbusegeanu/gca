# GCA Starter V3.4.10 — active start transition yield

## Scope

Correct the lifecycle handoff failure found in the V3.4.9 Asteroid Capitalist baseline. Preserve V6 strategic prompt behavior and the generalist gameplay architecture.

## Evidence and correction

In `v349-20261225_201203-gcastarter` (seed 67, 120 seconds), a lifecycle Play click completed with confirmed physical input at observation `gga-1:asteroid_capitalist:120`. Observation `gga-1:asteroid_capitalist:148` shows active gameplay, but OCR could not classify the screen. The controller emitted 491 recovery-wait events with lifecycle input ownership and made a second Play attempt at 66.6 seconds. All eight strategic calls were recovery-only and returned null. The episode evaluator recorded raw 0 / normalized 0.0.

V3.4.10 preserves the existing gameplay yield after a completed start action when the changed screen remains unclassified. It does not declare active gameplay from image change alone. A later explicit lifecycle classification or grounded action can still cause recovery ownership to be reacquired. Focused regression coverage verifies this handoff and preserves the existing restart ownership case.

## Validation

- Focused lifecycle tests: 4 passed.
- Candidate score iteration uses the exact user-supplied command, seed/profile defaults, and one 120-second episode. Results and independent assessment will be added after completion.
- Gameplay impact is unvalidated until the candidate benchmark completes; one run cannot establish score variance.
