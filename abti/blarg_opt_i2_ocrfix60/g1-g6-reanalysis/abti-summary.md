# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — blarg_opt_i2_ocrfix60_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood provisional objective Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the sta Justification: Only a provisional objective was recorded; validation is missing. Priority: no priority finding.
- **G2 — Game-state understanding (Ineffective):** player unidentified; tracked no relevant entity roles recorded; 83 meaningful state changes; lifecycle uncertain 21%; weakness: player identity was unresolved Justification: Spatial snapshots were recorded without identifying the player or relevant entities. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected produce the documented effect of ArrowLeft via press_key ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome confirmed_rejection; 139 behaviour transitions Justification: 139 behaviour selection(s) were recorded without independent visual assessment.; context compacted 10 time(s) Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Justification: 272 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at indicator_discovery_or_registration; findings none Justification: Objective progress could not be assessed because indicator discovery or measurement did not produce usable evidence. Priority: no priority finding.
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (no_attributed_reward_to_learn_from); 7 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: ac4e7ecf921648eba6669241fcdbd576, bc72f449a79142c1afcb8f1320980450, b0317d95de36481a8f06b4fa431584d4, 6312238961ca4a2a81927f192bb6dd52.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 8b70eba715ba4c7eb8672bbf58ddf983, 8dbedb4f36254944aaf65c43de5c9cf4, f3839e426490403db7e0318763788ec1, 0f12626c41c24d9d99cf3678768f2bdb.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.17` / `blarg_opt_i2_ocrfix60`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 31 / 51 registered checks supported by evidence
- **Checklist results:** 24 pass, 6 warning, 1 fail, 15 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
