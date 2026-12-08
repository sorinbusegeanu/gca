# ABTI Summary

- **Run:** `V10.2.16` / `blarg_opt_i1_baseline60`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 33 / 51 registered checks supported by evidence
- **Checklist results:** 25 pass, 7 warning, 1 fail, 13 insufficient evidence, 5 not applicable
- **Model calls:** 6

Check-level details and evidence gaps are in `trace-analysis.md`.

## Functional diagnostics (G1-G6)

Compact trace-backed view. `Observed` is not a causal score claim; expected impact tiers are qualitative and require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — blarg_opt_i1_baseline60_r01_01_blarglike_blarglike

- **G1 — Objective understanding (observed):** understood provisional objective Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the sta Priority: no priority finding.
- **G2 — Game-state understanding (observed):** player unidentified; tracked resource; 144 meaningful state changes; lifecycle uncertain 34%; weakness: player identity was unresolved Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (observed):** selected produce the documented effect of ArrowUp with target unavailable because recorded score terms: exploration_bonus=0.4, strategic_preference; visual assessment unclear; observed outcome maximum_duration; 109 behaviour transitions; context compacted 8 time(s) Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (observed):** possible interruption 1.2s (held-input state must be checked); 268 confirmed inputs Priority: no priority finding.
- **G5 — Objective progress (observed):** no behaviour-linked progress observed; 0 valid of 0 attempted indicator measurements; findings none Priority: no priority finding.
- **G6 — Learning and adaptation (observed):** objective learning 0 applied updates; 6 observed action-selection changes after learning events; 0 mechanics acquired; findings blarglike:objective_learning_not_adapting Priority: blarglike:objective_learning_not_adapting (high; observed_failure).

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 5b2298c9409441ba939e901f29732b10, 352ef5b32eb94ccfa8dfd41a99d89f5b, dcc49c359050455ebeeb26341e3ccdfd, a6cc355bf22c438494daa93daaf4c8d0.
- **blarglike:objective_learning_not_adapting [G6; high_potential]:** Trace the enabled objective reward from valid measurement through attribution to an applied CPU learning update, then verify the update changes a later behavior selection. Evidence: 5298a3c12d8f4705b8f3a61f1f3cb883, 00d667cde05145a3b74f10b9dcc737c3, e8e70b9cbf524118a59352a1c5297834, 296bee787ac84114a584f581148b4dc7, 221a29f36b3c479b91033a5b9b4fd7cd.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 5433d0a9ec26448d9bf8827f971fc078, 895fc05fc1294bab9e61b161a653a1ba, 6ca5beac324847fbbce402b60ecf4a88, 6820e0636f214b0db695af3a212dc22a.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.
