# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — blarg_opt_i1_baseline60_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood provisional objective Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the sta Justification: Only a provisional objective was recorded; validation is missing. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked resource; 144 meaningful state changes; lifecycle uncertain 34%; weakness: player identity was unresolved Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected produce the documented effect of ArrowUp via press_key ArrowUp with target unavailable because recorded score terms: exploration_bonus=0.4, strategic_preference; visual assessment unclear; observed outcome maximum_duration; 119 behaviour transitions Justification: 119 behaviour selection(s) were recorded without independent visual assessment.; context compacted 8 time(s) Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 268 confirmed inputs Justification: 268 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at indicator_discovery_or_registration; findings none Justification: Objective progress could not be assessed because indicator discovery or measurement did not produce usable evidence. Priority: no priority finding.
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (no_attributed_reward_to_learn_from); 6 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 5b2298c9409441ba939e901f29732b10, 352ef5b32eb94ccfa8dfd41a99d89f5b, dcc49c359050455ebeeb26341e3ccdfd, a6cc355bf22c438494daa93daaf4c8d0.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 5433d0a9ec26448d9bf8827f971fc078, 4a626939759c4af6b4af59fe7fb335a3, 895fc05fc1294bab9e61b161a653a1ba, 6ca5beac324847fbbce402b60ecf4a88.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.16` / `blarg_opt_i1_baseline60`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 32 / 51 registered checks supported by evidence
- **Checklist results:** 24 pass, 7 warning, 1 fail, 14 insufficient evidence, 5 not applicable
- **Model calls:** 6

Check-level details and evidence gaps are in `trace-analysis.md`.
