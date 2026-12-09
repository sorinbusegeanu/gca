# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_2045_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Descend through the turn-based dungeon by reaching the stairs on each floor before the battery runs out;  in 8.3s; refined to Descend through the turn-based dungeon by reaching the  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:17f96b787f:yellow_robot:1; tracked player, resource; 414 meaningful state changes; lifecycle uncertain 31%; identity diagnostics 1749 candidate samples, 336 input-correlated, semantic claims 0 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Ineffective):** selected test a discrete control via press_key ArrowDown with target unavailable because recorded score terms: exploration_bonus=0.4, strategic_preference; visual assessment inappropriate; observed outcome unavailable; 43 behaviour transitions Justification: All 4 independently assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=0/0/0/0/0; independent visual behavior review=5/43 behavior-transition observations; 12 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 266 confirmed inputs Justification: 266 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 4 accepted from 2 request(s); terminal states {'completed': 1, 'cancelled': 1}; 60 valid of 176 attempted indicator measurements (19 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:objective_reward_unattributed Justification: 60 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 4 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: bee636e55b1d4166bd130e15a63d4f80, a706848d885445efa146e4ceed57401b, 02c288ae04464b8d8c129f3fded45425, e5a94d609e204cd78758b293dc01e3ab, e7db130c36974cc0bdb135770531c258.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 4c42688d51384a5b90c47bb8fc1b2550, 43c762ec50164b1b962d1c3c821672b6, 5886026b196746bf9d4b81d79df5e913, 2a8ff210db944b26afa35fd9979816ff.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.33` / `20261208_2045`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 36 / 51 registered checks supported by evidence
- **Checklist results:** 33 pass, 3 warning, 0 fail, 10 insufficient evidence, 5 not applicable
- **Model calls:** 6

Check-level details and evidence gaps are in `trace-analysis.md`.
