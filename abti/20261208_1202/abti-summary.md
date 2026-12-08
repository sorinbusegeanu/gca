# ABTI Summary

- **Run:** `V10.2.18` / `20261208_1202`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 33 / 51 registered checks supported by evidence
- **Checklist results:** 26 pass, 7 warning, 0 fail, 13 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1202_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood validated objective Traverse the turn-based dungeon, collect nutrients from flowers and batteries, and reach the stairs down  in 18.6s; refined to {'primary': {'text': 'Traverse the turn-based dungeon, collect nu because The informative screenshot is still the title Justification: The objective was validated, but initialization was delayed. Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked resource; 178 meaningful state changes; lifecycle uncertain 25%; weakness: player identity was unresolved Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected produce the documented effect of ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome maximum_duration; 16 behaviour transitions Justification: 16 behaviour selection(s) were recorded without independent visual assessment. Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Justification: 272 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Unproven):** no behaviour-linked progress observed; 0 valid of 0 attempted indicator measurements; findings none Justification: No objective progress measurement or attributed reward was recorded. Priority: no priority finding.
- **G6 — Learning and adaptation (Effective):** objective learning 0 applied updates; 7 observed action-selection changes after learning events; 0 mechanics acquired; findings blarglike:objective_learning_not_adapting Justification: Learning was followed by 7 observed behaviour change(s); causality remains unproven. Priority: blarglike:objective_learning_not_adapting (high; observed_failure).

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: e284da1bb57f48f7a39fcd61b0eb75ac, b128061aee224802929d93cf8bb35108, 0e3062609c304d0881da1a6521d11124, 94758de71aea495381a2d5d5de0979dc.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 55a44a21ff0d43789940de3cce64cc0d.
- **blarglike:objective_learning_not_adapting [G6; high_potential]:** Trace the enabled objective reward from valid measurement through attribution to an applied CPU learning update, then verify the update changes a later behavior selection. Evidence: 848cd4379b244886bbb5dc9e8a393aad, 28dfe21fb27e4101aa7517daf1a2ee17, e1880ca922664fd78f38fa92b1527c6a, 641ae0dbab264a2bafcdaafdddf86f95, 361763b7f6414b378cef42864d0e72bc.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 0ee351d8264742958cc739a62f12b9f5, d748d667db1b4daaba0ce0bf17fe537f, 1f2af3695e86419f8374b1ecae3f9dd1, 63a190ae86db41fca9d9e0d24be8f520.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.
