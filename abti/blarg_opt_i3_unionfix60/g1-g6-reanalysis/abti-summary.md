# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Degraded):** understood validated objective Collect flower nutrients and batteries, then reach the stairs down before battery power runs out. in 35.3s; refined to Collect flower nutrients and batteries, then reach the  for new evidence Justification: The objective was validated, but initialization was delayed. Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (Ineffective):** player unidentified; tracked no relevant entity roles recorded; 149 meaningful state changes; lifecycle uncertain 40%; weakness: player identity was unresolved Justification: Spatial snapshots were recorded without identifying the player or relevant entities. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected produce the documented effect of ArrowLeft via press_key ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4, tactical_preference=; visual assessment unclear; observed outcome maximum_duration; 108 behaviour transitions Justification: 108 behaviour selection(s) were recorded without independent visual assessment.; context compacted 2 time(s) Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 274 confirmed inputs Justification: 274 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 2 accepted from 0 request(s); terminal states {}; 14 valid of 96 attempted indicator measurements (12 unchanged); valid indicators were unchanged; pipeline stopped at no_objective_change_observed; findings none Justification: 14 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (no_objective_change_observed); 3 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No objective change was observed to produce an objective-driven learning update. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 612d5827db0e4688bb313e201cf8d206, b4d3b3a7381e4cfe96bf18b15f53a48c, b777870e0a7242cea9025747f0ed0ce1, f49e41bc9ac744c8a50d4342df2387e3.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 3724d1b09e6241a4b05ed4f479714b9d.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: b18385ad1b3d4d05a88dc231cc064731, 907ac95ba8804255ac99ef2719abd8df, e43f2d622d264414b9a0fb3c7e8423c1, 24907353087449fb96afd02a05f160b6.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.17` / `blarg_opt_i3_unionfix60`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 29 pass, 5 warning, 0 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 6

Check-level details and evidence gaps are in `trace-analysis.md`.
