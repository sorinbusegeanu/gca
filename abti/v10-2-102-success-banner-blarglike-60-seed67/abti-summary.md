# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-102-success-banner-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Ineffective):** player unidentified; tracked no relevant entity roles recorded; 162 meaningful state changes; lifecycle uncertain 1%; identity diagnostics 1548 candidate samples, 257 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was unresolved Justification: Spatial snapshots were recorded without identifying the player or relevant entities. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via press_key ArrowLeft with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 27 behaviour transitions Justification: 27 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/27 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.4s (held-input state must be checked); 267 confirmed inputs Justification: 267 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 5b573bbafc40457d9da7235f668b6b0e, 103ffc22443548ec9dd80188f8a8e7c6, b3ee88fffdef48329b9e318a64cdd257, 7598911c90d54a72aff532279ac2c62f.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 01fd8dd755954db493c2debb3f70d6d2, c116f62b68944e868d84110a88b900bb, e3f02d1c7b994ac8bb7e53aff4f97b98, 6f20324ca21249bb9612ec92eb5b4f83.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.102-lumine2-cpu-success-banner-precedence` / `v10-2-102-success-banner-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 23 / 51 registered checks supported by evidence
- **Checklist results:** 23 pass, 0 warning, 0 fail, 10 insufficient evidence, 18 not applicable
- **Model calls:** 69

Check-level details and evidence gaps are in `trace-analysis.md`.
