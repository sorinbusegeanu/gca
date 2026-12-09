# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0743_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, gathering nutrients from flowers and batteries, and reach the stairs dow in 6.8s; refined to Traverse the turn-based dungeon, gathering nutrients fr for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player entity:1e6403efbf:yellow_robot:2; tracked player, resource, threat; 401 meaningful state changes; lifecycle uncertain 21%; identity diagnostics 1759 candidate samples, 285 input-correlated, semantic claims 27 accepted/0 rejected; weakness: player identity was tracked without a usable position Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via skip with target unavailable because recorded score terms: exploration_bonus=0.4, strategic_preference; visual assessment unclear; observed outcome unavailable; 49 behaviour transitions Justification: 1 of 3 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=23/4/4/16/0; independent visual behavior review=3/49 behavior-transition observations; 22 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 234 confirmed inputs Justification: 234 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 3 accepted from 0 request(s); terminal states {}; 248 valid of 266 attempted indicator measurements (239 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:reusable_behavior_effect_unverified, blarglike:objective_reward_unattributed Justification: 248 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:reusable_behavior_effect_unverified (medium; insufficient_evidence), blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 12 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: ffcd0e727ac5492998f289550ab7e46b, 70d5af16144640dda2ab2ccf2ce30061, 5731b869578d4196a822ecd508117fd9, 8728f9f5f0044294af471bc83258a43b, 5f18a37bfbfa4fd79fc2e5fd6b875c0e.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 867310bed2234360bde8790351832074.
- **blarglike:reusable_behavior_effect_unverified [G5; unknown]:** Correlate behavior dispatches with the following observation, objective indicators, and reward events; retain uncertainty when no supported progress or completion evidence exists. Evidence: 7edad96ec83c44ac8be6faeafe0459ed, 36a2f7894d8a4c7495ee62c9c7855858, 613e0beb0d8f4ec6ad81fa86d931bee3, a8d439412005408195c0bdc3f8e05dc8, 2d9eb2e21d2f478daa2cec7968aec45a.

### Confirmed root causes and recommended corrections

- **V887-01 [G1, G5, G6]** (blarglike:objective_reward_unattributed): The supported linkage failure is at the attribution eligibility gate: uncertain capture timing empties the candidate action set before attribution. The trace contains same-observation dispatch/trial records, but capture ordering is not sufficiently certain to tie them to the observed transition. The supplied evidence does not establish why those measurement capture timestamps are marked uncertain, so the upstream timestamp-provenance producer remains unresolved. Correction: Instrument the measurement capture path to preserve a trustworthy capture ordering/timestamp provenance alongside each observation. Permit attribution only when the changed observation is demonstrably after the dispatch and the candidate, trial, and physical dispatch references resolve consistently; otherwise continue emitting an explicitly unattributed reward. Add bounded trace evidence for the timestamp uncertainty reason so upstream uncertainty can be localized.
- **V10-MACRO-COMPILATION [G3, G4]**: Both responses failed the declared controller-development response schema before macro adaptation or compilation. `structured_response_arguments` extracts the named function arguments, and the client validates them against a schema that requires `controller`; the model omitted that field. Schema validation therefore leaves `structured_response` null, after which `adapt_v81_minimal_response` emits the generic “response must be an object” error. The trace confirms these two rejections, but provides no macro IDs linking them to the aggregate compilation counters; those counters alone cannot establish that these were the two counted compilation attempts. Correction: Make controller-development responses reliable against the existing contract: include `"controller": null` in generated macro-mode arguments and in the focused prompt/example, and preserve a specific schema-validation error in the rejection record so omitted required fields are distinguishable from a non-object response. Do not treat these rejected payloads as compiled macros.

## Run and benchmark

- **Run:** `V10.2.50` / `20261209_0743`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 38 / 51 registered checks supported by evidence
- **Checklist results:** 33 pass, 4 warning, 1 fail, 8 insufficient evidence, 5 not applicable
- **Model calls:** 7

Check-level details and evidence gaps are in `trace-analysis.md`.
