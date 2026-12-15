# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — lumine2_blarglike_30_seed67_fp8_udg_vit_2nd_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Unproven):** player unidentified; tracked no relevant entity roles recorded; 0 meaningful state changes; weakness: no spatial snapshots were recorded Justification: No lifecycle, spatial, or entity-state evidence was recorded. Priority: no priority finding.
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via sequence with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 1 behaviour transitions Justification: 1 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/1 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Ineffective):** no execution failure or long interruption observed; 0 confirmed inputs Justification: Behaviours were selected, but no physical input was confirmed. Upstream dependencies: G3. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1, G2. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 1f6518458ae34c2b8d8784494ed13284.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.65-lumine2` / `lumine2_blarglike_30_seed67_fp8_udg_vit_2nd`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 17 / 51 registered checks supported by evidence
- **Checklist results:** 15 pass, 0 warning, 2 fail, 14 insufficient evidence, 20 not applicable
- **Model calls:** 74

Check-level details and evidence gaps are in `trace-analysis.md`.
