# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.003329633740288568; coverage: {'scored': 1, 'total': 1}.

### blarglike — v10-2-104-smart-quote-restart-blarglike-60-seed67_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Unproven):** understood not_observed objective no objective understanding recorded Justification: No objective evidence was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Ineffective):** player unidentified; tracked no relevant entity roles recorded; 107 meaningful state changes; lifecycle uncertain 15%; identity diagnostics 1296 candidate samples, 342 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was unresolved Justification: Spatial snapshots were recorded without identifying the player or relevant entities. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected behaviour not recorded via wait with target unavailable because reason not recorded; visual assessment unclear; observed outcome unavailable; 39 behaviour transitions Justification: 39 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/39 behavior-transition observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.0s (held-input state must be checked); 221 confirmed inputs Justification: 221 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 0 request(s); terminal states {}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at not_exercised_or_not_instrumented; findings none Justification: Objective progress could not be assessed because prerequisite objective or game-state evidence is missing. Upstream dependencies: G1. Priority: no priority finding.
- **G6 — Learning and adaptation (Unproven):** objective learning not enabled (disabled); 0 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: No learning update or resulting decision change was recorded. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: bca265345e8943009367f76c961c3291, 70e91272afb649f1bf2c166e0d9475cf, 4b03b89e75304e029b82b5065de4301c, 7de827636ed14e95a6e03067478f437b.
- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: b5f30cecf05647358ccd17fdd3309d98, 9dd63fcb940d48f0a5a2c7e5d21f48e8, 64cae8200de146a887e2c6287e32c42d, 31aef09a7e2b4c1a8bcc23e8e6e2ade7, 83b35e82a2f74d0e98d99ca0d19be56f.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: 135256973c534a50a1b681c0e2caed8d, edcdd1b1196b494aa47d69a5666d04b2, 42ebd4e2556d4dd5bea5c0b1a54e213f, cc29aaa7aba2426aa242d7b38fb35fb6.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.104-lumine2-cpu-smart-quote-restart-dispatch` / `v10-2-104-smart-quote-restart-blarglike-60-seed67`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.003329633740288568
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 24 / 51 registered checks supported by evidence
- **Checklist results:** 23 pass, 0 warning, 1 fail, 9 insufficient evidence, 18 not applicable
- **Model calls:** 53

Check-level details and evidence gaps are in `trace-analysis.md`.
