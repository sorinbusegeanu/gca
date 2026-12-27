# GCA Starter V3.3.111: Resource-budget-aware planning

## Confirmed baseline finding

In the new 300-second baseline, response 19 reports Floor 2 / Score 2 / Nutrients 1 / Battery 2 and still selects a flower route. Screenshot observation `gga-1:blarglike:2672` shows the floor-2 HUD and player position; orange battery pickups are visible but none is proven reachable within two moves. The run later reaches Battery 0 and restarts, with evaluator peak 2 and final live score 1. The confirmed issue is that the plan does not treat the critical remaining movement budget as a prerequisite; the exact causal action and floor-2 pickup reachability remain uncertain.

## Correction

V3.3.111 tells the V5 controller to compare current resource budget with action costs grounded in visible movement costs, game rules and current observations before optional targets or floor transitions. It prioritizes reachable replenishment or lower-cost routes when critical, states uncertainty where pickup reachability is unknown, and permits short low-cost probes instead of treating unknown reachability as impossible. It is game-general and does not prescribe a Blarglike route.

## Validation

- Focused prompt and active-version tests: pending.
- Independent review: requested that estimates stay grounded and uncertainty allow safe bounded exploration; prompt updated to address both points.
- Exact supplied 300-second benchmark: raw 2 / normalized 0.0011098779, same evaluator score as baseline. Final live Score/Nutrients were 2/2 versus baseline final Score/Nutrients 1/1; Battery still reached zero and one recovery was unconfirmed.
- Integrated assessment: `data/experiments/v33111-20261224_212558-gcastarter/gameplay_assessment.md`.
- Deterministic comparison with V3.3.110: inconclusive (n=1 per version, SD and p-value unavailable).
- V3.3.111 was exercised: later responses report Battery pickup and Nutrients/Score 2, but early responses still choose flowers at critical Battery and the run reaches zero. Provisionally retain as current working based on improved final HUD state and observed replenishment, with the low-resource ordering issue unresolved. No evaluator score improvement is claimed; best-performing reference remains V3.3.110.
