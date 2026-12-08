# ABTI Summary

- **Run:** `V10.2.17` / `blarg_opt_i2_ocrfix60`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 32 / 51 registered checks supported by evidence
- **Checklist results:** 25 pass, 6 warning, 1 fail, 14 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.

## Functional diagnostics (G1-G6)

Compact trace-backed view. `Observed` is not a causal score claim; expected impact tiers are qualitative and require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike

- **G1 — Objective understanding (observed):** understood provisional objective Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the sta Priority: no priority finding.
- **G2 — Game-state understanding (observed):** player unidentified; tracked no relevant entity roles recorded; 83 meaningful state changes; lifecycle uncertain 21%; weakness: player identity was unresolved Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (observed):** selected produce the documented effect of ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome confirmed_rejection; 132 behaviour transitions; context compacted 10 time(s) Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (observed):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Priority: no priority finding.
- **G5 — Objective progress (observed):** no behaviour-linked progress observed; 0 valid of 0 attempted indicator measurements; findings none Priority: no priority finding.
- **G6 — Learning and adaptation (observed):** objective learning 0 applied updates; 7 observed action-selection changes after learning events; 0 mechanics acquired; findings blarglike:objective_learning_not_adapting Priority: blarglike:objective_learning_not_adapting (high; observed_failure).

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: ac4e7ecf921648eba6669241fcdbd576, bc72f449a79142c1afcb8f1320980450, b0317d95de36481a8f06b4fa431584d4, 6312238961ca4a2a81927f192bb6dd52.
- **blarglike:objective_learning_not_adapting [G6; high_potential]:** Trace the enabled objective reward from valid measurement through attribution to an applied CPU learning update, then verify the update changes a later behavior selection. Evidence: 1734b6b3fd3b43e7891479df84a637be, 1d9a0dc340664a36979863301f9bb270, 0f0e8edd9e134494b0c170c8034803a9, 0c8d3c083c4f4e1f9036556bf16ce876.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 8b70eba715ba4c7eb8672bbf58ddf983, f3839e426490403db7e0318763788ec1, 0f12626c41c24d9d99cf3678768f2bdb, 4c873f0da34b49be9472f03ff0e48afb.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.
