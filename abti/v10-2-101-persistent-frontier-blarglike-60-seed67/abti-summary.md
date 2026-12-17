# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-101-persistent-frontier-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Ineffective):** player unidentified; tracked no relevant entity roles recorded; 173 meaningful state changes; lifecycle uncertain 20%; identity diagnostics 1218 candidate samples, 157 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was unresolved Justification: Spatial snapshots were recorded without identifying the player or relevant entities. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via press_key ArrowLeft with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 34 behaviour transitions Justification: 34 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/34 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.0s (held-input state must be checked); 206 confirmed inputs Justification: 206 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: b270964cfb3446949409e89efc98eb90, bbd2ac65aa9440e0a55949a8c2a9d7d7, ae457a6b40564da4931574bbdd23bb16, f30d4f0f966144248bfe433c3707def3.
- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: 4c839f012159492c9e9f4b8a612713bd, 144ea9bc0d4941448af530f8c33c9005, 28052045436745abaf0427776a6a0fc2, 6b24e28c56d24d67b4e663513bfd32eb, e17991fd119245078b6cc7de990e8d85.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 837eb1725a454b1f94caca9638c64d0a, 53372e0df85d459c83b24670c1399220, 7e69090afc4f4c2eb2654fd8e6b24157, 7c9527fe09e5459cbb8022f2dffc79ab.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.101-lumine2-cpu-persistent-frontier-routing` / `v10-2-101-persistent-frontier-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 24 / 51 registered checks supported by evidence
- **Checklist results:** 23 pass, 0 warning, 1 fail, 9 insufficient evidence, 18 not applicable
- **Model calls:** 45

Check-level details and evidence gaps are in `trace-analysis.md`.
