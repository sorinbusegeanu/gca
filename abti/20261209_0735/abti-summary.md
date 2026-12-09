# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0735_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Gather nutrients from flowers and batteries, then reach the stairs down before the battery runs out; scor in 6.5s; refined to Gather nutrients from flowers and batteries, then reach for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player entity:aefade79e4:yellow_robot:3; tracked player, resource; 450 meaningful state changes; lifecycle uncertain 29%; identity diagnostics 1755 candidate samples, 359 input-correlated, semantic claims 97 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowUp with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 97 behaviour transitions Justification: 5 of 7 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=132/23/22/124/0; independent visual behavior review=7/97 behavior-transition observations; 24 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 267 confirmed inputs Justification: 267 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:reusable_behavior_not_arbitrated (medium; observed_failure).
- **G5 — Objective progress (Blocked):** no behaviour-linked progress observed; indicator discovery 0 accepted from 1 request(s); terminal states {'cancelled': 1}; 0 valid of 0 attempted indicator measurements (0 unchanged); pipeline stopped at indicator_discovery_or_registration; findings none Justification: Objective progress could not be assessed because indicator discovery or measurement did not produce usable evidence. Priority: no priority finding.
- **G6 — Learning and adaptation (Blocked):** objective learning 0 applied updates (no_attributed_reward_to_learn_from); 45 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective-driven adaptation is blocked by the upstream G5 progress-measurement pipeline. Upstream dependencies: G5. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: cf5ffa6f405b44e4b1838188a61aa606, 8ec78d6d6dae4730984a636728c4071b, f3ad3c3795574ef29122ddf9d786d0f6, 4d4f3ac3f8dd47068bc814c355f6d2f3, 0c40de7b24e141c2a32abb4a0b3ae252.
- **blarglike:reusable_behavior_not_arbitrated [G4; high_potential]:** CPU selected a reusable behavior but final arbitration selected another owner or candidate. Follow the same observation, candidate and trial IDs; preserve the arbitration reason and distinguish suppression from dispatch failure. Evidence: f5bed986454a480faa968f9f9c7f3fb6, fb877a3f209f44a5b9c88a2ecfc338e7, 9e43c962abaa4a4fbc6664c76d8e0be7, 70359287212e4faa99c6b0bb987c631d, 41cd7bd2475a400c946fa08674608001.

### Confirmed root causes and recommended corrections

- **V102-01 [G2, G3, G4, G5, G6]** (blarglike:visually_inappropriate_behaviour, blarglike:reusable_behavior_not_arbitrated): The evidence narrows the repeated zero-reward pattern for the 688 selection: CPU selection and final arbitration agreed, physical input was dispatched, and visible movement occurred, but no nutrient was collected in the inspected interval. That rules out arbitration suppression and missing dispatch for this sample. It does not establish why the movement failed to collect the flower or explain the whole run. For the 640 selection, dispatch is confirmed but the cited paired frame is unavailable here. The 1028 record shows CPU selecting another candidate, but does not establish that the rejected follow_path would have produced progress. No root cause spanning the reported zero-progress pattern is established; outcome attribution remains incomplete. Correction: For a future corrective change, trace an explicit per-observation final-arbitration record linking the CPU-selected candidate, final selected owner/candidate, execution ID, dispatch, and bounded post-action visual outcome. Preserve rejected candidate IDs and their rejection/suppression reasons. For objective-specific behaviors, record whether the target moved, was reached, disappeared, or yielded reward within a defined observation window. This would distinguish selection quality from execution and attribution without inferring counterfactual outcomes.

## Run and benchmark

- **Run:** `V10.2.49` / `20261209_0735`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 34 / 51 registered checks supported by evidence
- **Checklist results:** 29 pass, 5 warning, 0 fail, 12 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.
