# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### asteroid_capitalist — 20261231T222230Z_r01_01_asteroid_capitalist_asteroid_capitalist

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; lifecycle uncertain 7%; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via drag left with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 53 behaviour transitions Justification: 53 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/53 behavior-transition observations; 0 paired windows Priority: asteroid_capitalist:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Degraded):** action.execution_feedback cancelled: reason unavailable; 43 confirmed inputs Justification: 43 physical action(s) were confirmed alongside 34 execution failure(s). Priority: asteroid_capitalist:physical_execution_failures (medium; observed_failure).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **asteroid_capitalist:physical_execution_failures [G4; high_potential]:** Fix the executor failure path and validate that the selected command receives confirmed physical dispatch and terminal feedback. Evidence: fa0ec4a20dd741cb91284205ecdb4325, 0a90d6b61ac84913886b16388e9eec72, a724eac43f6342d1aa65d13d579dbe18, 99c7cebed9304d7b9ad9fd2e1d1b9ead, b33aa2a2dcba4a9eba1b49ce6168d91d.
- **asteroid_capitalist:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 09fb04bf88064e39887fa41956c607d1, 2dfdf7cc16f34cbbb46342a92a58181d, bb6bb1510b3943c38fd729631d28ceab, b7d66046cbc043288dc249eec9dd74e5.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V4.5.133-GCA-Starter` / `20261231T222230Z`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 24 / 51 registered checks supported by evidence
- **Checklist results:** 23 pass, 0 warning, 1 fail, 7 insufficient evidence, 20 not applicable
- **Model calls:** 2

Check-level details and evidence gaps are in `trace-analysis.md`.
