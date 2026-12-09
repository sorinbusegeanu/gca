# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0559_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Gather nutrients from flowers and batteries while traversing the dungeon, then descend the stairs before  in 10.1s; refined to Gather nutrients from flowers and batteries while trave for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player entity:2d727ea8e6:yellow_robot:2; tracked player, resource; 435 meaningful state changes; lifecycle uncertain 27%; identity diagnostics 1743 candidate samples, 319 input-correlated, semantic claims 19 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 44 behaviour transitions Justification: 2 of 3 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=10/2/2/2/0; independent visual behavior review=3/44 behavior-transition observations; 18 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 269 confirmed inputs Justification: 269 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 8 accepted from 1 request(s); terminal states {'completed': 1}; 225 valid of 376 attempted indicator measurements (137 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:reusable_behavior_effect_unverified, blarglike:objective_reward_unattributed Justification: 225 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence), blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 7 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: cfa19a852c0546dfac7efe72df23a335, 623e81b3980d4ceca658bb5e28523766, 13acbb9ce4fb46bf9cd204cab036a4e0, 05a1149695fa45d7a84229951edc7090, 6643a20d4a1c4fe7bdf785533951d5c9.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: ad02f51460ee4df7b5e57c1a3bc75271, b4fc9339cafb4d4eb1f226ad8d29a865.
- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: 0efe831858174b96bc368f103a8ce3a0, 4878129e770b4229ab810799431cb49c, 10a3fba4d0494234996a9b0225e91877, a698c88287a34c7da4928f8c5ca84fed.

### Confirmed root causes and recommended corrections

No completed root-cause investigation is available for this report; unresolved findings remain hypotheses.

## Run and benchmark

- **Run:** `V10.2.41` / `20261209_0559`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 39 / 51 registered checks supported by evidence
- **Checklist results:** 35 pass, 4 warning, 0 fail, 7 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
