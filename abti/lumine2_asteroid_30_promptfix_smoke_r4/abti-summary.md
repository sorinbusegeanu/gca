# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — lumine2_asteroid_30_promptfix_smoke_r4_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 60 behaviour transitions Justification: 60 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/60 behavior-transition observations; 0 paired windows Priority: asteroid_capitalist:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 3.6s (held-input state must be checked); 28 confirmed inputs Justification: 28 physical action(s) were confirmed without recorded execution failures. Priority: asteroid_capitalist:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 9e84be6d787a439d8cfe1682a77b5ced, f4de94f6afcd4b5e99898c17f5cb0e8e, a263543b806d43e68edd1fd40bfa5b79, d7df3748359e411cbb6ee2da1a0eb971, dfb58d09fe614eacaa00756ba4f1e503.
- **asteroid_capitalist:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 169f8329ac1740a3a8d556dd836c96a1, fc47d835ab8a4289868bcca3444f57c1, 1f3656a9a32a49ae975e8fecda2f7e0c, e4d980a993094b989477842c08203ac5.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.71-lumine2` / `lumine2_asteroid_30_promptfix_smoke_r4`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 18 / 51 registered checks supported by evidence
- **Checklist results:** 17 pass, 0 warning, 1 fail, 13 insufficient evidence, 20 not applicable
- **Model calls:** 69

Check-level details and evidence gaps are in `trace-analysis.md`.
