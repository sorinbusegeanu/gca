# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261209_0650_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Gather nutrients from flowers and batteries, then descend the stairs; score is floor number multiplied by in 7.6s; refined to Gather nutrients from flowers and batteries, then desce for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Effective):** player entity:9c7c23376d:yellow_robot:1; tracked player, resource, threat; 863 meaningful state changes; lifecycle uncertain 27%; identity diagnostics 1761 candidate samples, 340 input-correlated, semantic claims 34 accepted/0 rejected Justification: Player position, relevant entities, and lifecycle state were available. Priority: no priority finding.
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowDown with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 74 behaviour transitions Justification: 1 of 2 assessed behaviour selection(s) were inappropriate.; reusable behavior candidates/CPU-selected/finally-arbitrated/dispatched/progress=27/9/8/10/0; independent visual behavior review=2/74 behavior-transition observations; 21 paired windows Priority: blarglike:visually_inappropriate_behaviour (medium; independently_assessed_failure).
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 270 confirmed inputs Justification: 270 physical action(s) were confirmed without recorded execution failures. Priority: blarglike:reusable_behavior_not_arbitrated (medium; observed_failure).
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'completed': 1}; 28 valid of 32 attempted indicator measurements (18 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:objective_reward_unattributed Justification: 28 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 24 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: 6ec8a0df686e4f0d85dba14cd7f07f92, 894ee1a663e644f0a80e9436af05db9b, 44f2779e8df04c2c87107a5d90e76159, e0ee515ccca54b52baeadf7020c87cc4, 3cb38f6e635142b5b3f070eabbeeb52e.
- **blarglike:visually_inappropriate_behaviour [G3; high_potential]:** Correct the selection rationale or applicability gate for the visually inappropriate recommendations and replay their exact screenshot pairs. Evidence: 6d2c799cc8d9484eb2534b45acbb37d0.
- **blarglike:reusable_behavior_not_arbitrated [G4; high_potential]:** CPU selected a reusable behavior but final arbitration selected another owner or candidate. Follow the same observation, candidate and trial IDs; preserve the arbitration reason and distinguish suppression from dispatch failure. Evidence: f68f8fa06ec34f31be5f8ede99fc4b2e, ddb08ac96f064b7ca137004b83945aaf, d7332f863baf4fafa51c35d188a04a87, fcedeb90bc564dd78b921849ab264828, 2a023cfe5ade482eb10d28df2f73f7ed.

### Confirmed root causes and recommended corrections

- **V887-01 [G1, G5, G6]** (blarglike:objective_reward_unattributed): The immediately blocking reference is trustworthy transition timing. In `ObjectiveRewardEngine`’s reward attribution path (`harnesses/rewards.py`, lines 1260–1306), the pipeline cannot use the frame clock for these events and explicitly clears eligible executions when any transition measurement has uncertain capture timing. This explains why physical activity does not become an attributed execution. It preserves the evidence threshold; the supplied trace does not establish why the screenshot capture timestamps were marked uncertain upstream, nor whether a valid game-time reference existed but was lost. Correction: Trace the provenance of `capture_timestamp_uncertain` from screenshot capture through indicator measurements. Preserve and validate a trustworthy capture monotonic timestamp or game-time timestamp at that boundary. Use frame-clock attribution only when both measurement and dispatch game-time references are valid; otherwise retain the current no-attribution behavior. Do not infer a candidate, trial, or causal link from proximity alone.

## Run and benchmark

- **Run:** `V10.2.44` / `20261209_0650`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 38 / 51 registered checks supported by evidence
- **Checklist results:** 36 pass, 2 warning, 0 fail, 8 insufficient evidence, 5 not applicable
- **Model calls:** 4

Check-level details and evidence gaps are in `trace-analysis.md`.
