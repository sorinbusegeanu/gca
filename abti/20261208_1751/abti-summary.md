# ABTI Summary

## Functional diagnostics (G1-G6)

Compact trace-backed view. Effectiveness reflects available trace evidence; temporal association is not causal proof, and expected impact tiers require matched gameplay validation.

Aggregate normalized score: 0.0011098779134295228; coverage: {'scored': 1, 'total': 1}.

### blarglike — 20261208_1751_r01_01_blarglike_blarglike

- **G1 — Objective understanding (Effective):** understood validated objective Traverse the turn-based dungeon, collecting nutrients from flowers and batteries for power, and reach the in 8.1s; refined to Traverse the turn-based dungeon, collecting nutrients f for new evidence Justification: A validated objective was recorded. Priority: no priority finding.
- **G2 — Game-state understanding (Degraded):** player unidentified; tracked objective, resource; 361 meaningful state changes; lifecycle uncertain 29%; weakness: player identity was unresolved Justification: State evidence exists, but player, entity, position, or lifecycle coverage has a material gap. Priority: blarglike:player_identity_unresolved (medium; evidence_backed_capability_gap).
- **G3 — Behaviour selection (Degraded):** selected test a discrete control via press_key ArrowLeft with target unavailable because recorded score terms: exploration_bonus=0.4; visual assessment unclear; observed outcome unavailable; 37 behaviour transitions Justification: 1 assessed behaviour selection(s) were appropriate, but 36 selection(s) lack independent assessment. Priority: no priority finding.
- **G4 — Action execution (Effective):** possible interruption 1.2s (held-input state must be checked); 268 confirmed inputs Justification: 268 physical action(s) were confirmed without recorded execution failures. Priority: no priority finding.
- **G5 — Objective progress (Degraded):** no behaviour-linked progress observed; indicator discovery 4 accepted from 1 request(s); terminal states {'completed': 1}; 226 valid of 238 attempted indicator measurements (162 unchanged); pipeline stopped at action_trial_or_execution_attribution; findings blarglike:objective_reward_unattributed Justification: 226 valid indicator measurement(s) were recorded without an attributed objective reward. Priority: blarglike:objective_reward_unattributed (high; observed_failure).
- **G6 — Learning and adaptation (Unproven):** objective learning 0 applied updates (blocked_by_g5_attribution); 6 observed action-selection changes after learning events (not causal attribution); 0 mechanics acquired; findings none Justification: Objective learning was enabled, but no attributed objective reward produced an update; generic action changes do not establish objective-driven learning. Priority: no priority finding.

### Highest-priority actionable findings

- **blarglike:player_identity_unresolved [G2; high_potential]:** Improve player identity and position grounding from tracked visual/motion evidence, then verify that spatial candidates consume a fresh identity rather than provisional object counts. Evidence: 66bcb48b5a7e40fbb51e1e6cb98d2dff, bba92921356f4043a92712ebb01b287e, 439fc4a955e942388d7c2bbc953738c5, 7793a5a82507451e97334c1b23abf22c.
- **blarglike:objective_reward_unattributed [G5; high_potential]:** Trace each confirmed objective change through candidate, trial and execution references; preserve uncertain attribution rather than counting an unlinked reward as learning evidence. Evidence: 7a07d4bc913945ecbba355476862f72a, cb84edaf955a44dda1932d782edf6e6c, 032a2a79461f4dafb74bb215d034ed51, 761d76ac1c1f4e439f7f9c1f40112a4e, a09ae951b0744a0986ccb38ce4906be2.

### Confirmed root causes and recommended corrections

- **V10-01 [G2, G4]** (blarglike:player_identity_unresolved): The failed confirmation stage is input-motion identity scoring in SpatialWorldModel.update_frame: it only accumulates identity evidence for unknown/player/avatar entities with a prior position, a recent directional dispatch or held-input transition, and observed displacement of at least 1 pixel. The cited frames and dispatches are consistent with no player movement while ArrowLeft is pressed into a wall, leaving that stage without confirming motion. Whether visual association ever produced a yellow-character track is unresolved: the retained spatial events expose counts and identity results, not per-observation candidate track records. Thus the run does not demonstrate a spatial snapshot bug or justify a DEFECT classification. Correction: Add bounded per-observation identity-stage diagnostics that record eligible track IDs, prior-position availability, recent input eligibility, measured displacement, semantic-claim eligibility/rejection reason, and final scoring outcome. For stationary or blocked movement, do not relax input-motion thresholds into an identity guess; permit confirmation only from fresh source-grounded semantic evidence already supported by the validated player-template claim path, and keep identity unresolved when neither evidence source qualifies.
- **V889-03 [G1, G5, G6]** (blarglike:objective_reward_unattributed): The links are present in the action producer trace, but the reward attribution path conservatively discards candidate/trial/dispatch matches when transition timing is uncertain. In `harnesses/rewards.py`, `ObjectiveRewardEngine.observe` sets `uncertain_transition_time` when it cannot use a reliable frame clock and any of the transition measurements has an uncertain capture timestamp; it then clears the eligible execution list. That produces empty attribution fields and prevents learning. This explains where the links are lost; the artifacts do not explain why the upstream observation capture timestamps were marked uncertain. Correction: Trace and correct the upstream source of `capture_timestamp_uncertain`. Where an observation has reliable capture/frame provenance, propagate its authoritative timestamp and clear uncertainty; keep attribution disabled when timestamp provenance is genuinely uncertain. Preserve the existing action-semantic, scene, and unique-trial safeguards. Do not infer causal attribution from temporal proximity alone.

## Run and benchmark

- **Run:** `V10.2.29` / `20261208_1751`
- **Configuration:** valid
- **Benchmark status:** complete
- **Aggregate normalized score:** 0.0011098779134295228
- **Scoring coverage:** {'scored': 1, 'total': 1}
- **Effective checklist coverage:** 38 / 51 registered checks supported by evidence
- **Checklist results:** 34 pass, 4 warning, 0 fail, 8 insufficient evidence, 5 not applicable
- **Model calls:** 5

Check-level details and evidence gaps are in `trace-analysis.md`.
