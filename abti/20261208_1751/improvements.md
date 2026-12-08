# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2)

**Counts by severity**

high (2)

**Counts by target version**

Unresolved (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10-01 — Blarglike player identity remains unresolved despite enabled spatial tracking

**Consolidated issue IDs**

V10-01

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

In run 20261208_1751, 294 spatial snapshots and 268 physical input events yielded zero confirmed player identities; identity provenance remained insufficient_input_motion_evidence. The yellow player is visible in retained frames, but this run does not establish why input-grounded identity was not confirmed. Score was 0.0011099; causal score impact is unmeasured. Relevant trace references: 66bcb48b5a7e40fbb51e1e6cb98d2dff, bba92921356f4043a92712ebb01b287e, 439fc4a955e942388d7c2bbc953738c5, 7793a5a82507451e97334c1b23abf22c. Source: harnesses/cpu/spatial.py:456-511; harnesses/hybrid.py:8390-8489.

**Source functions**

harnesses/cpu/spatial.py:600-926, especially update_frame input dispatch filtering, prior-position and displacement gating, and winner selection; harnesses/hybrid.py:8343-8369 and 9284-9335 for input-history and validated-template claim handoff. Roadmap association: V10, Spatial understanding and world modelling (docs/roadmap.md).

**Root cause**

The failed confirmation stage is input-motion identity scoring in SpatialWorldModel.update_frame: it only accumulates identity evidence for unknown/player/avatar entities with a prior position, a recent directional dispatch or held-input transition, and observed displacement of at least 1 pixel. The cited frames and dispatches are consistent with no player movement while ArrowLeft is pressed into a wall, leaving that stage without confirming motion. Whether visual association ever produced a yellow-character track is unresolved: the retained spatial events expose counts and identity results, not per-observation candidate track records. Thus the run does not demonstrate a spatial snapshot bug or justify a DEFECT classification.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F3", "F7"], "justification": "Evidence narrows the failure to input-motion confirmation but does not show whether a yellow-character visual track was generated or whether source-grounded semantic evidence was eligible. A defect and corrective patch version are therefore unsupported. Identity grounding remains an open V10 validation gate.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Add bounded per-observation identity-stage diagnostics that record eligible track IDs, prior-position availability, recent input eligibility, measured displacement, semantic-claim eligibility/rejection reason, and final scoring outcome. For stationary or blocked movement, do not relax input-motion thresholds into an identity guess; permit confirmation only from fresh source-grounded semantic evidence already supported by the validated player-template claim path, and keep identity unresolved when neither evidence source qualifies.

**Regression test**

Add deterministic SpatialWorldModel.update_frame regression fixtures: (1) an unknown tracked entity with recent directional inputs but less than 1 px displacement remains unconfirmed and reports a motion/displacement rejection; (2) the same track with repeated aligned displacement meeting the existing minimum-observation policy is confirmed; (3) a fresh, episode/scene/observation-matched validated semantic player claim confirms a stationary track; (4) stale or mismatched semantic claims do not confirm it. Assert diagnostic stage/reason fields and that no stale identity leaks across scene changes.

**Measurable acceptance criteria**

In deterministic tests, each confirmation attempt has exactly one attributable stage outcome; blocked/stationary input alone never confirms a player; qualifying aligned motion or a fresh validated semantic claim confirms the correct track; stale claims and scene changes never confirm it. On a retained or future blarglike run, diagnostics must identify the candidate-track and rejection stage for each spatial update, and a confirmed identity must include fresh position provenance. Gameplay score impact remains unmeasured; no causal score claim is made.

**Remaining uncertainties**

The available trace excerpts do not expose per-observation visual tracks or the exact identity scoring inputs for the yellow character. The screenshots support apparent visual persistence and blocked movement, but cannot prove detector association, track continuity, or that ArrowLeft caused the stationary state. No action-quality or score-causality assessment is supported. The finding is a proposal only; no persistent issue register was changed.

### V889-03 — Objective reward changes remain unattributed to physical actions

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**

blarglike:objective_reward_unattributed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The enabled coach-mode objective pipeline recorded 55 objective rewards and 226 valid measurements, but zero attributed rewards and zero learning updates. One measurement stop reason was reward_has_no_action_execution_or_trial_link. Example trace references: 7a07d4bc913945ecbba355476862f72a, cb84edaf955a44dda1932d782edf6e6c, 032a2a79461f4dafb74bb215d034ed51, 761d76ac1c1f4e439f7f9c1f40112a4e, a09ae951b0744a0986ccb38ce4906be2. The run confirms missing links, but does not establish whether the cause is a producer defect, conservative attribution, or unavailable trial linkage. Source: harnesses/hybrid.py:4050-4250, 6772-6787; harnesses/rewards.py.

**Source functions**

Trace line 4154 reward `d4ad99a8a6525fdff8562abf`, measurement line 4145, dispatch line 4141, trial line 4129; source `harnesses/rewards.py:1256-1302` (frame-clock selection and uncertainty guard), `:1322-1360` (attribution fields), `:1412-1422` and `:1464-1481` (capture uncertainty propagated into measurements); `harnesses/hybrid.py:3981-3983` (record dispatches before reward observation), `:4103-4114` (learning gated on attributed execution and eligibility). Roadmap label V8.2 is authoritative for objective reward extraction.

**Root cause**

The links are present in the action producer trace, but the reward attribution path conservatively discards candidate/trial/dispatch matches when transition timing is uncertain. In `harnesses/rewards.py`, `ObjectiveRewardEngine.observe` sets `uncertain_transition_time` when it cannot use a reliable frame clock and any of the transition measurements has an uncertain capture timestamp; it then clears the eligible execution list. That produces empty attribution fields and prevents learning. This explains where the links are lost; the artifacts do not explain why the upstream observation capture timestamps were marked uncertain.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The immediate loss point is established, but the investigation question asks where missing links originate. Evidence shows upstream uncertainty flags reach reward extraction, but does not establish why those flags are set. Keep this as an investigation rather than asserting a producer defect or assigning a corrective patch version.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Trace and correct the upstream source of `capture_timestamp_uncertain`. Where an observation has reliable capture/frame provenance, propagate its authoritative timestamp and clear uncertainty; keep attribution disabled when timestamp provenance is genuinely uncertain. Preserve the existing action-semantic, scene, and unique-trial safeguards. Do not infer causal attribution from temporal proximity alone.

**Regression test**

Add a focused `ObjectiveRewardEngine.observe` regression fixture with a confirmed indicator change, reliable observation/frame timestamps, and exactly one matching trial-linked physical dispatch; assert reward attribution includes that candidate, trial, execution, and dispatch. Add a paired fixture with uncertain capture timing and assert attribution remains empty and learning-ineligible. Also test the observation-to-measurement propagation path so reliable frame provenance is not incorrectly marked uncertain.

**Measurable acceptance criteria**

In synthetic tests, reliable capture provenance plus one matching candidate/trial/dispatch produces populated attribution fields and a learning-eligible event; uncertain provenance remains unattributed. In a subsequent retained benchmark artifact, report counts for rewards with reliable/uncertain capture provenance and confirm every attributed reward references an actual physical dispatch and exactly one candidate/trial. Require zero attribution from uncertain timestamps and no duplicate learning updates. Gameplay impact remains unvalidated until benchmarked.

**Remaining uncertainties**

The artifacts do not establish why the observation capture timestamps carry the uncertainty flag, or whether reliable frame provenance exists upstream and is being dropped. No causal gameplay claim is made. No edits or gameplay were performed.
