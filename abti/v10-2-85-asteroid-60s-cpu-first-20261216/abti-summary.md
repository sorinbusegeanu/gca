# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.07291666666666667; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — v10-2-85-asteroid-60s-cpu-first-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked no relevant entity roles recorded; 3 meaningful state changes; lifecycle uncertain 77%; weakness: no spatial snapshots were recorded Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: asteroid_capitalist:lifecycle_uncertainty (medium; observed_weakness).
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via drag left with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 278 behaviour transitions Justification: 278 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/278 behavior-transition observations; 0 paired windows Priority: asteroid_capitalist:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** no execution failure or long interruption observed; 368 confirmed inputs Justification: 368 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:lifecycle_uncertainty [G2; high_potential]:** Use the recorded freshness/confirmation gate timeline to identify which source-valid post-input evidence is missing; correct the rejecting gate and replay the retained transition frames. Do not bypass lifecycle confirmation. Evidence: ea6a628314844988bba51d551ee5dbf3.
- **asteroid_capitalist:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 0abe49dcd66744c4a1697b8367482a71, 09af8ec27b3d433089b4102e15db95cf, e338b81cbe1c4ac0a1e86be53c1e3a4e, 461bff8091284dfa828ff9b67fb43957.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.85-lumine2-cpu-async-execution` / `v10-2-85-asteroid-60s-cpu-first-20261216`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.07291666666666667
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 19 / 51 registered checks supported by evidence
- **Checklist results:** 17 pass, 0 warning, 2 fail, 12 insufficient evidence, 20 not applicable
- **Model calls:** 14

Check-level details and evidence gaps are in `trace-analysis.md`.
