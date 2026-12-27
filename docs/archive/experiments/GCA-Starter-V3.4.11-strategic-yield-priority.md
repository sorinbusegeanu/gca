# GCA Starter V3.4.11 — strategic scheduling during yielded recovery

## Scope

Correct strategic request priority found in the V3.4.10 Asteroid Capitalist candidate. Preserve the V6 prompt and the generalist gameplay architecture.

## Evidence and correction

The V3.4.10 run scored raw 300 / normalized 0.052083, with CPU gameplay running after lifecycle yielded input. All eight model calls were still `strategic_recovery` requests returning `recovery_action: null`. Scheduler snapshots retained both a recovery id and active gameplay eligibility. `_run_strategic_scheduler()` checked recovery readiness before ordinary gameplay eligibility.

V3.4.11 now prioritizes ordinary strategic calls whenever CPU gameplay is eligible. Recovery requests retain priority while lifecycle owns input. The lifecycle recovery context remains available for monitoring and can resume recovery scheduling when input ownership returns.

## Validation

- Focused scheduler tests: 3 passed, including ordinary requests while a recovery context is open and recovery requests while lifecycle ownership blocks gameplay.
- Candidate benchmark and independent assessment are pending.
