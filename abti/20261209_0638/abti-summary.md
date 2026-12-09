# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0638_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Gather nutrients from flowers and batteries, then descend the stairs before the battery runs out; score i in 9.4s; refined to Gather nutrients from flowers and batteries, then desce for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:52a8d955bb:yellow_robot:5; tracked player, resource, threat; 448 meaningful state changes; lifecycle uncertain 26%; identity diagnostics 1744 candidate samples, 328 input-correlated, semantic claims 105 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 106 behaviour transitions Justification: 3 of 5 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=170/33/31/96/0; independent visual behavior review=5/106 behavior-transition observations; 19 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 255 confirmed inputs Justification: 255 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:reusable_behavior_not_arbitrated (medium; observed_failure).
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 5 accepted from 1 request(s); terminal states {'completed': 1}; 103 valid of 118 attempted indicator measurements (83 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:objective_reward_unattributed Justification: 103 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 43 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: a9cccbd4efdc4f1f93b978b522490925, 1624a7bb0c554f3d96a8b8807f045e15, 4dad67db5c4a48939e23a088e80437ba, ca46e5d108fd40dbacd4a5ccf5565177, 2b331f16fe3d4b56aa7702b2596e98d6.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: f450c4aa91554a608475d106e44212e7, da83d9ca40f14f8a88fe4ccb5ed22a71, 677bdfba9de543b8a68acb95917239cf.
- **blarglike:reusable_behavior_not_arbitrated [G4; high_potential]:** CPU selected a reusable behavior but final arbitration selected another owner or candidate. Follow the same observation, candidate and trial IDs; preserve the arbitration reason and distinguish suppression from dispatch failure. Evidence: 8e688d78129e4b198873a148e69bac90, 8ba6c720d092410b909b502cea54993a, 1a526110109e4ed8805248b27f1d3a01, 1dbe7d044a33466b9877e54f4ea2e6f4, f0cbc2bc03ee4248973fd85fdffdd428.

### Confirmed root causes and recommended corrections

- **V887-01 [G1, G5, G6]**: Unresolved. The reward records stop at the attribution stage: their candidate, trial, and dispatch links are absent even though the trace contains candidate/trial and confirmed-dispatch evidence elsewhere. `ObjectiveRewardEngine.observe` only attributes executions within its temporal window after scene, timing, and declared-action checks; the available evidence does not prove which check rejected the candidate executions for each of the 15 changes. The mission-success first-appearance event has no measured previous observation, adding uncertainty to its temporal correlation. Correction: Instrument the attribution boundary to retain a bounded per-reward eligibility result: candidate dispatch IDs considered, temporal window and clock basis, scene/action-kind/timestamp rejection reasons, selected trial/candidate, and whether source timing is uncertain. Then correct the specific failed link once the rejected stage is identified. Preserve rewards as unattributed unless one uniquely supported candidate, trial, and confirmed physical dispatch passes those checks.
- **V889-05 [G3, G4, G5, G6]**: Confirmed: recommendations reached physical execution, including the changed decision, but no outcome was attributed to those executions in the retained trace. In `harnesses/hybrid.py`, `_record_tactical_reward` only matches reward events against `attributed_execution_ids`; the observed objective events carry none, so no tactical outcome record is emitted. Why reward attribution omitted these execution IDs is unresolved. This establishes an outcome-evidence gap, not a recommendation-quality or causal-effect finding. Correction: Trace the missing attribution upstream: for a reward observation following a tactical dispatch, retain candidate execution/trial provenance when the reward detector confirms a change; emit an explicit unmatched/ambiguous reason when provenance cannot be established. Keep reward-to-execution attribution conservative; do not infer it from temporal proximity alone.

## Run and benchmark

- **Run:** `V10.2.43` / `20261209_0638`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 39 / 51 registered checks supported by evidence
- **Checklist results:** 33 pass, 4 warning, 2 fail, 7 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
