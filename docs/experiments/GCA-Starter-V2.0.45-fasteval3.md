# GCA Starter V2.0.45 — Three-repetition fast evaluation

Adds mutually exclusive `--fasteval3` to the GCA Starter CLI. It runs the two
FastEval games three times each, using the same default 100-second episode length
as the other FastEval modes, and reports per-game mean raw and normalized scores
plus the unweighted mean normalized score across games. Incomplete or failed
repetitions suppress averages and return a failure status. Existing `--fasteval`
and `--fasteval5` behavior is unchanged.

Validation:

- Added success and incomplete-run regressions for `--fasteval3`.
- Gameplay score impact is not applicable; no `--fasteval3` evaluation was run.
