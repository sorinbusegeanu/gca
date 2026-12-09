# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1938_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Descend through the turn-based dungeon by reaching the stairs on each floor before the battery runs out;  in 8.9s; refined to Descend through the turn-based dungeon by reaching the  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked resource; 461 meaningful state changes; lifecycle uncertain 24%; identity diagnostics 1764 candidate samples, 171 input-correlated, semantic claims 0 accepted/0 rejected; weakness: player identity was unresolved Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Unproven):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 35 behaviour transitions Justification: 35 behaviour selection(s) were recorded without independent visual assessment.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=0/0 observations; 0 paired windows Priority: blarglike:visual_quality_not_assessed (medium; insufficient_evidence).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 247 confirmed inputs Justification: 247 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 5 accepted from 1 request(s); terminal states {'completed': 1}; 70 valid of 119 attempted indicator measurements (55 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:objective_reward_unattributed Justification: 70 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 7 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 32332b546a87461faffe94242df8bf7c, 2d56ef776822400986597a77faf47131, 9899009db902404c806e424c6d5c6d7a, 14740221eb8641e0b3e87be87785a3e6.
- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: 23ac257e63e24a22b59b2cf25a2f5295, 55b877a2a2e144c0a6b1d9f84c07331f, 26fff2d7eaf34ac0aa7c38e7a6fdb474, d2ded22ecf0b4abfa69ffe9e319ca2d9, 42d5cb2603144b9e886fdbd1c0932376.
- **blarglike:visual_quality_not_assessed [G3; unknown]:** Capture and independently assess exact pre/post screenshots for selected behaviours before recommending a policy change. Evidence: f2b8dfb89a4045a8aa9e7fd773fec61e, 9b244a370cf44d5ca67938fa618222ce, 81b541f5bd40403880af83cf4c7e026f, ab84caa1ae4a4c06808c7cebcf8ed4de.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.30` / `20261208_1938`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 37 / 51 registered checks supported by evidence
- **Checklist results:** 32 pass, 4 warning, 1 fail, 9 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
