# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0706_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, gather nutrients from flowers and batteries, and reach the stairs down b in 6.5s; refined to Traverse the turn-based dungeon, gather nutrients from  for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:79b479d211:yellow_robot:1; tracked player, resource; 423 meaningful state changes; lifecycle uncertain 33%; identity diagnostics 1750 candidate samples, 357 input-correlated, semantic claims 93 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Ineffective):** selected test a discrete control via press_key ArrowRight with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 102 behaviour transitions Justification: All 8 independently assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=116/22/22/96/0; independent visual behavior review=8/102 behavior-transition observations; 24 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 282 confirmed inputs Justification: 282 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 5 accepted from 1 request(s); terminal states {'completed': 1}; 47 valid of 84 attempted indicator measurements (44 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:reusable_behavior_effect_unverified, blarglike:objective_reward_unattributed Justification: 47 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence), blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 36 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: 69409d6510c64fd893493570028c3965, 2bb53035e4c04b1d8f3c045eedba8c38, 4bcb4fc2954844a89b28e6b14e11de7c, 8a9595bcc59d4c9385bad82ea29ebb89, eabd88497b054dee829a3a9f51f8a989.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 4de2c17df9684b45a1efba90634f0423, 95686080a7c9419eb55aebdd2125b570, cf9304867cd84dae9b7c3c3aef98be43, 6bc52beb8184414f9908c0c8f597c5ba, c33c1a1d7a0545be9964240cac899655.
- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: 0ed7666130d5448da79f7d8329438262, 0d4321fbdaee4162b14cc97fa87d454d, 13f75cc5fee94a0eb4998df6279c7e15, d15fb6bb2ea34a9c869377837d39f2f8, 344a617b1c2a4ed1afef3fc8b8387013.

### Confirmed root causes and recommended corrections

- **V887-01 [G1, G5, G6]**: Two code-level causes are confirmed. First, `ObjectiveRewardEngine.observe` treats a configured first event appearance as a transition from a synthetic absence measurement whose observation ID is empty; ABTI check V82-03 rejects the resulting null `previous_observation_id` as temporally invalid, without recognizing the explicit first-appearance case. Second, `_action_matches_expected` does not accept the discovered semantic kind `arrow-key grid movement`: its directional movement aliases omit `grid movement`, so the action-dependent filter rejects directional key dispatches. Even after adding the missing alias, this event’s 30-second window contains many differing candidates/actions, so the evidence does not justify linking this terminal reward to one dispatch. The specific causal dispatch for mission success remains unresolved; retaining this event as unattributed is correct absent stronger evidence. Correction: Represent explicit first-event appearance provenance so V82-03 can validate the declared absence-to-event transition without requiring a nonexistent prior screenshot observation. Extend action-kind semantic normalization to recognize `arrow-key grid movement` as directional keyboard movement. Keep dispatch attribution conservative: attribute only when the eligible evidence resolves to a supported unique candidate/action sequence; leave this 30-second, multi-candidate event unattributed unless stronger evidence distinguishes its cause.

## Run and benchmark

- **Run:** `V10.2.46` / `20261209_0706`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 39 / 51 registered checks supported by evidence
- **Checklist results:** 33 pass, 4 warning, 2 fail, 7 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.
