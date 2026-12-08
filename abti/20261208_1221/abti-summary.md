# ABTI Summary

- **Run:** `V10.2.20` / `20261208_1221`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 33 / 51 registered checks supported by evidence
- **Checklist results:** 26 pass, 6 warning, 1 fail, 13 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1221_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood validated objective Traverse the dungeon, collect nutrients from flowers and batteries, and descend the stairs before battery in 19.0s; refined to {'primary': {'text': 'Traverse the dungeon, collect nutrients fro because Initial frame is a start prompt; begin safely Justification: The objective was validated, but initialization was delayed. Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked threat; 266 meaningful state changes; lifecycle uncertain 25%; weakness: player identity was unresolved Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected produce the documented effect of ArrowRight with target unavailable because {'objective_exploitation': 0.0, 'exploration_bonus': 0.4, 'explor; visual assessment unclear; observed outcome confirmed_rejection; 17 behaviour transitions Justification: 17 behaviour selection(s) were recorded without independent visual assessment.; context compacted 12 time(s) Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 272 confirmed inputs Justification: 272 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Unproven):** no behaviour-linked progress observed; 0 valid of 0 attempted indicator measurements; findings none Justification: No objective progress measurement or attributed reward was recorded. Priority: no priority finding.
- **G6 — Learning and adaptation (Effective):** objective learning 0 applied updates; 5 observed action-selection changes after learning events; 0 mechanics acquired; findings blarglike:objective_learning_not_adapting Justification: Learning was followed by 5 observed behaviour change(s); causality remains unproven. Priority: blarglike:objective_learning_not_adapting (high; observed_failure).

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: b642a6b75d314a71bf8c19258757127d, a9ac3de3945c464380f20183db65fba2, 266db07f1ff5420696f25c6841eea3dd, f9a1ac78a05d49df8eb415bdfc732194.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 23a28c29731941e1ac2d8bd06361c3d3.
- **blarglike:objective_learning_not_adapting [G6; high_potential]:** Trace the enabled objective reward from valid measurement through attribution to an applied CPU learning update, then verify the update changes a later behavior selection. Evidence: 1a751e8d2bcd40debf65f4181b99327b, c046589e6542477c9c69c78901fa1145, 6da35d4b0ed742e18ff2a485d2d29ab5, 86e398d8ea5540e285efb53782765ec6, 29be0c7ba45346239305a23f97dae555.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 6c3b32f7f44e41f19b898a82409f139f, 81400945b7ca4cfd8e8b424bf8609c94, c1f311ba66f547caaa2ef9e25ad5b78c, a7572001419d4bebb84dc0d32b61f476.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.
