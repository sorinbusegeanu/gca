# ABTI Summary

- **Run:** `V10.2.19` / `20261208_1209`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 35 / 51 registered checks supported by evidence
- **Checklist results:** 30 pass, 5 warning, 0 fail, 11 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1209_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood validated objective Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and descend stairs before t in 18.1s; refined to {'primary': {'text': 'Traverse the turn-based dungeon, gather nut because Initial screenshot is a title screen; first a Justification: The objective was validated, but initialization was delayed. Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked resource; 177 meaningful state changes; lifecycle uncertain 37%; weakness: player identity was unresolved Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected produce the documented effect of ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4, tactical_preference=; visual assessment unclear; observed outcome maximum_duration; 131 behaviour transitions Justification: 131 behaviour selection(s) were recorded without independent visual assessment.; context compacted 10 time(s) Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 273 confirmed inputs Justification: 273 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Ineffective):** no behaviour-linked progress observed; 0 valid of 4 attempted indicator measurements; findings blarglike:no_valid_objective_measurements Justification: 4 indicator measurement attempt(s) produced no valid measurement. Priority: blarglike:no_valid_objective_measurements (high; observed_failure).
- **G6 — Learning and adaptation (Effective):** objective learning 0 applied updates; 1 observed action-selection changes after learning events; 0 mechanics acquired; findings blarglike:objective_learning_not_adapting Justification: Learning was followed by 1 observed behaviour change(s); causality remains unproven. Priority: blarglike:objective_learning_not_adapting (high; observed_failure).

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 31c5fa7b3fa646e88b9be85332e1e0b0, 034e7eeba6bd43adaf3d025cd52031dd, 89d7248809fc4f67b122c2865cf42358, bd382ad572b44ecf96d4b809955d8fb3.
- **blarglike:no_valid_objective_measurements [G5; high_potential]:** Trace the recorded extraction failures to their source observation, indicator region and missing visual anchor; correct that current measurement stage and add a replay proving at least one valid measure for each attempted supported indicator. Evidence: 87c071d8009542d6858d68efb902b579, d446d400def34510b1410d84c8f26845, 95ca581994754ddd8def9ad7d78d3765, 21d5828bff264f2584f98108ea97a759, a13a166f5d754788be2623226785b9d3.
- **blarglike:objective_learning_not_adapting [G6; high_potential]:** Resolve the linked G5 measurement failure first, then verify that a supported objective reward is attributed to a dispatched behaviour and changes a subsequent learning value or action ranking. Evidence: 87c071d8009542d6858d68efb902b579, d446d400def34510b1410d84c8f26845, 95ca581994754ddd8def9ad7d78d3765, 21d5828bff264f2584f98108ea97a759, a13a166f5d754788be2623226785b9d3.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: f64e8795e66346bd806c1a1cedcdeb71.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 08edc0a6e7004e2fbd8dca588c45e7e1, fc38114066704aa09cf4d3b5d94e757e, 36e5cf421aaa46528bc6e448f560d7bc, 5b1c03a4eb5744eaa6f7f7d1c50c9240.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.
