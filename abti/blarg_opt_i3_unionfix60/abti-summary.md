# ABTI Summary

- **Run:** `V10.2.17` / `blarg_opt_i3_unionfix60`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 35 / 51 registered checks supported by evidence
- **Checklist results:** 30 pass, 5 warning, 0 fail, 11 insufficient evidence, 5 not applicable
- **Model calls:** 6

Check-level details and evidence gaps are in `trace-analysis.md`.

## Functional diagnostics (G1-G6)

Compact trace-backed view. `Observed` is not a causal score claim; expected impact tiers are qualitative and require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — blarg_opt_i3_unionfix60_r01_01_blarglike_blarglike

- **G1 — Objective understanding (observed):** understood validated objective Collect flower nutrients and batteries, then reach the stairs down before battery power runs out. in 35.3s; refined to {'primary': {'text': 'Collect flower nutrients and batteries, the because Initial state: prioritize efficient traversal Priority: blarglike:late_objective_initialization (medium; observed_weakness).
- **G2 — Game-state understanding (observed):** player unidentified; tracked no relevant entity roles recorded; 149 meaningful state changes; lifecycle uncertain 40%; weakness: player identity was unresolved Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (observed):** selected produce the documented effect of ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4, tactical_preference=; visual assessment unclear; observed outcome maximum_duration; 97 behaviour transitions; context compacted 2 time(s) Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (observed):** possible interruption 1.2s (held-input state must be checked); 274 confirmed inputs Priority: no priority finding.
- **G5 — Objective progress (observed):** no behaviour-linked progress observed; 14 valid of 96 attempted indicator measurements; findings none Priority: no priority finding.
- **G6 — Learning and adaptation (observed):** objective learning 0 applied updates; 3 observed action-selection changes after learning events; 0 mechanics acquired; findings blarglike:objective_learning_not_adapting Priority: blarglike:objective_learning_not_adapting (high; observed_failure).

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 612d5827db0e4688bb313e201cf8d206, b4d3b3a7381e4cfe96bf18b15f53a48c, b777870e0a7242cea9025747f0ed0ce1, f49e41bc9ac744c8a50d4342df2387e3.
- **blarglike:objective_learning_not_adapting [G6; high_potential]:** Trace the enabled objective reward from valid measurement through attribution to an applied CPU learning update, then verify the update changes a later behavior selection. Evidence: de6cb9d97e654126aa2b856d29330c38, 665ac23e2cc640f1a0ed9dee82898091, dfb07f5dd13c428d9038ff96509ffd42, 8a5722866d714aad9f605559a0296421, 729136721a5244f29c967b52a71af8a0.
- **blarglike:late_objective_initialization [G1; high_potential]:** Reduce time to validated objective by prioritizing the mandatory objective request and keeping recovery/coaching from starving it; add a trace replay bound for initialization latency. Evidence: 3724d1b09e6241a4b05ed4f479714b9d.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: b18385ad1b3d4d05a88dc231cc064731, 24907353087449fb96afd02a05f160b6, ec4fdc0dba9b4c888f504b443d4f2eb6, 60fbf6f13d4e4021ac57e147d1fbb50c.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.
