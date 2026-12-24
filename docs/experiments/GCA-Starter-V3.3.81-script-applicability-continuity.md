# GCA Starter V3.3.81 — Script applicability and execution continuity

## Change

Script applicability is evaluated per script. Key-only movement and keyboard actions remain reusable in their gameplay context. Coordinate-targeted actions require source spatial evidence; temporary targets age out and become eligible again when a fresh strategic observation supplies evidence. Persistent interface targets remain eligible while their spatial memory remains applicable, and scene invalidation removes that memory.

Strategic recommendations, CPU exploration candidates and active scripts use the same target applicability gate. Active scripts retain continuity while their targets remain applicable, and the gate is evaluated before each new dispatch. When accumulated physical evidence reaches the requested duration despite a partial status, the step advances only if the requested inputs and target coordinates are confirmed. Otherwise the partial step terminates.

## Validation

Focused applicability, target persistence, fresh evidence, shared strategic/CPU filtering and accumulated execution regressions pass with the gameplay-script and version suites (214 passed). No gameplay benchmark was run; score impact is unvalidated.
