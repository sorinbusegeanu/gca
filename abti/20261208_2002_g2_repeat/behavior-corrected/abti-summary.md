# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2002_g2_repeat_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Descend through the turn-based dungeon by gathering nutrients from flowers and batteries, then reaching t in 6.8s; refined to Descend through the turn-based dungeon by gathering nut for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:26271c139b:yellow_robot:1; tracked player, resource; 625 meaningful state changes; lifecycle uncertain 24%; identity diagnostics 1764 candidate samples, 326 input-correlated, semantic claims 93 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 107 behaviour transitions Justification: 6 of 7 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=7/107 behavior-transition observations; 21 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 251 confirmed inputs Justification: 251 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:long_inter_dispatch_gap (medium; observed_gap_needs_interpretation).
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 5 accepted from 2 request(s); terminal states {'completed': 1, 'cancelled': 1}; 93 valid of 174 attempted indicator measurements (58 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:objective_reward_unattributed Justification: 93 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 34 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: 5bdefc5e564f45328ee54f1522e5fdde, 87d59879e8184861ad89104028cbc161, aa8b4350eed34a26ad39a570a2890411, 0b5d25c7f5564fe7bbd45a4dc07e3630, 5e1f6b82485b48af8de4f8200046cf9c.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 210fa26bc3b641cea037422f19662c15, e41de36bf9c0401ba83fa6ceb43c1215, c5cedab624444d0297ee59acbe214e41, a0a4588f8d9a423e8b0c9fcd3e3344bc, 3238364716804260ae20fee819236c38.
- **blarglike:long_inter_dispatch_gap [G4; high_potential]:** Trace whether a confirmed held action spans the long dispatch gaps; if not, correct the decision path that returns wait or suppresses an executable action. Evidence: d2aaab6caa794a989e0a25d1e74e2fd0, 195110108e0240ecb12ab6d12bc980ce, 6857c8e9292f4bc5b2f783570d26ae55, c9aebb0b3bab4a14b163340c7301b729, b83f1c616b6d48a2a7a3d4c29309880e.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.31` / `20261208_2002_g2_repeat`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 36 / 51 registered checks supported by evidence
- **Checklist results:** 33 pass, 3 warning, 0 fail, 10 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
