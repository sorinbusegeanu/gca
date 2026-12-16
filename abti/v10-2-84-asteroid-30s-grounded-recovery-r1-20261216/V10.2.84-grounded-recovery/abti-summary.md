# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.024305555555555556; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — v10-2-84-asteroid-30s-grounded-recovery-r1-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked no relevant entity roles recorded; 3 meaningful state changes; lifecycle uncertain 75%; weakness: no spatial snapshots were recorded Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: asteroid_capitalist:lifecycle_uncertainty (medium; observed_weakness).
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via drag left with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 53 behaviour transitions Justification: 53 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/53 behavior-transition observations; 0 paired windows Priority: asteroid_capitalist:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 10.6s (held-input state must be checked); 51 confirmed inputs Justification: 51 physical action(s) were confirmed without recorded execution failures. Priority: asteroid_capitalist:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 391934f603c74492a929b545de8c17f7, 5cc38bc35584441fa0d2261f3eed8625, fe8292edd5064cfdb77df04d116a4b55, b524297fd58c42c7bd73c207aa4d5c9c.
- **asteroid_capitalist:lifecycle_uncertainty [G2; high_potential]:** Use the recorded freshness/confirmation gate timeline to identify which source-valid post-input evidence is missing; correct the rejecting gate and replay the retained transition frames. Do not bypass lifecycle confirmation. Evidence: 6db65a5e7b3b40a8a39682f08f4fb6ea.
- **asteroid_capitalist:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: c8e0621815274f62ade0d50e431cb2c2, 90758ac0d52b4941836c14308ab1d45c, fb9e8b63aa634bc39c64cc1d801af7a6, 3482db16cf8846ec8f9feffe4daf81be.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.84-lumine2-gameplay-recovery` / `v10-2-84-asteroid-30s-grounded-recovery-r1-20261216`
- **Configuration:** invalid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.024305555555555556
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 18 / 51 registered checks supported by evidence
- **Checklist results:** 15 pass, 0 warning, 3 fail, 13 insufficient evidence, 20 not applicable
- **Model calls:** 17

Check-level details and evidence gaps are in `trace-analysis.md`.
