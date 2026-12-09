# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (4)

**Counts by severity**

high (2), low (1), medium (1)

**Counts by target version**

Unresolved (3), V10.2.38 (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V887-01 — Objective progress rewards remain unattributed to actions

**Consolidated issue IDs**

V887-01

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

The enabled objective-reward pipeline emitted 58 objective rewards but zero attributed rewards and zero learning updates. V82-05 through V82-07 have insufficient evidence because no reward was attributable. E-03 also records one unattributed rejection cue. Representative reward events include b3de3a5d106947669bf15538cc6cca20 and 6cd7dfee40b54f20b6e62c9a7a9af810; functional diagnostic G5 reports attributed_rewards=0 and learning_updates=0.

**Source functions**

Read-only evidence: data/experiments/V10.2.38/20261208_2345/episodes/20261208_2345_r01_01_blarglike_blarglike/trace.jsonl lines 8, 21-22, and 4007; screenshots episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg and frame-000000160.jpg. Relevant source: ObjectiveRewardEngine.record_executions and ObjectiveRewardEngine.observe/_reward attribution in harnesses/rewards.py; reward processing and trace emission in harnesses/hybrid.py near the record_executions caller and reward.objective_event emission. The supplied screenshots are not tied to the sampled observation gga-1:blarglike:872, so no visual claim about that measurement is made.

**Root cause**

The evidence does not support the issue's premise that 58 confirmed objective changes lacked action-trial or physical-dispatch links. The sampled reward event has no valid measured change to attribute: extraction returned unavailable/out-of-range values, so the reward engine correctly withheld attribution and learning. A candidate_id is also absent from the dispatch record, although its trial_id is present and the trial record maps that ID to a candidate. The immediate blocker in this sample is measurement validity, not a missing trial-to-dispatch reference.

**Roadmap milestone**

Unresolved

**Recommended target version**

V10.2.38

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The supplied evidence demonstrates no confirmed objective change with a missing physical-dispatch reference. The observed reward is uncertain because measurement extraction failed, while the sampled dispatch has a trial reference. Retain investigation status until a valid measured change demonstrates an actual broken link; this proposal does not alter the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

First correct or validate the blarglike battery indicator extraction so it emits valid, comparable measurements with source and previous observation IDs. Preserve the current rule that uncertain measurements are not attributed or learned from. Once a valid change is present, if attribution still fails, propagate candidate_id from the action-trial record when record_executions builds dispatch history from candidate_trial_id/trial_id, and retain the physical_dispatch_id. The current evidence alone does not justify treating this as an attribution-link defect.

**Regression test**

Add a focused ObjectiveRewardEngine regression using an unavailable/out-of-range measurement and a valid linked dispatch: the uncertain case must produce no confirmed reward or learning update; the valid-change case must carry the source observation, trial_id, candidate_id, and physical_dispatch_id through reward attribution. Also test a valid change with no matching dispatch remains explicitly unattributed. Existing related coverage is in tests/test_objective_rewards.py.

**Measurable acceptance criteria**

On a retained trace or deterministic fixture, invalid measurements must not be counted as confirmed objective changes or learning opportunities. For valid, confidently measured changes with a unique eligible dispatch, the emitted reward must identify its trial and physical dispatch, and identify the candidate when the trial record provides it. Ambiguous or unlinked cases must remain unattributed. Do not claim gameplay score improvement from these attribution checks.

**Remaining uncertainties**

Previously established: Only a sampled reward payload and dispatch/trial lineage were inspected; no complete trace or full 58-event enumeration was loaded. The supplied screenshots are observations 8 and 160, not the sampled reward observation 872, so they do not establish visual extraction quality at the reward point. Whether other reward events contain valid measurements and missing lineage remains unresolved.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V10-PLAYER-IDENTITY-UNRESOLVED — Player identity and position remain unresolved

**Consolidated issue IDs**

V10-PLAYER-IDENTITY-UNRESOLVED

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F8

**Functional groups**

G2, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Spatial modeling was enabled and produced 297 updates, but only 33 motion-based identity observations and no semantic identity observations; final player identity and position remained unresolved. The run scored 0.0 normalized, versus 0.0011098779134295228 in the compatible V10.2.37 run. Evidence includes S-02 events 0a77d3fe978e4afaa4d512fb383a142d and ca7d3d807ea447388498cad5cedb928d; diagnostic finding blarglike:player_identity_unresolved.

**Source functions**

Trace `episodes/20261208_2345_r01_01_blarglike_blarglike/trace.jsonl`: lines 1581 (`0a77d3fe978e4afaa4d512fb383a142d`), 1582 (`b18f5ef1df87492c84f568e73751bac7`), and 1602 (`ca7d3d807ea447388498cad5cedb928d`). Observations: `gga-1:blarglike:348` and `gga-1:blarglike:352`. Screenshots: `episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000348.jpg` and `.../frame-000000352.jpg`. Source functions: `SpatialWorldModel._reassociate_tracks` and identity selection in `harnesses/cpu/spatial.py:552, 947-1047`; `SpatialSnapshot.player_claim_valid` and `capability_evidence` in `harnesses/cpu/spatial.py:226-265`; asynchronous snapshot freshness gate and candidate assembly in `harnesses/hybrid.py:8694-8701, 8401-8424, 8910-8935`; `_merge_confirmed_spatial_player` in `harnesses/hybrid.py:82-143`. Existing regression coverage includes `tests/test_hybrid.py:1454-1530` and motion identity tests in `tests/test_spatial_world_model.py:181-225`.

**Root cause**

The confirmed proximate cause is loss of current track correspondence after a short-lived motion-based identity confirmation. The spatial model retains the identity label through its configured identity gap, but cannot provide a grounded position when that track is absent from the current entity set. No semantic player claims were accepted to recover identity. Candidate evaluation can use a recent asynchronous snapshot (here frame 348 for observation 352), but produced no actions because it had no actionable semantic roles. The evidence does not establish why the player track was not reassociated; appearance matching, ambiguity, and tracker ID churn remain possible explanations.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F3"], "justification": "The trace confirms a failure to maintain grounded player position and a zero-candidate evaluation, but does not identify why the tracker failed to reassociate the player. Keep this as an investigation under authoritative milestone V10; the proposed correction does not update the persistent register.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Preserve a motion-confirmed player claim across tracker ID changes only when a unique, fresh association is supported by appearance and predicted displacement; otherwise clear the usable player position and expose the unresolved state to candidate generation. Ensure candidate evaluation records the spatial snapshot observation ID and position source observation ID it actually consumed, and never report a current usable player position from an older result without passing the source-age and identity validation gates. Do not treat a retained track ID alone as a current grounded position.

**Regression test**

Add a deterministic spatial-model and hybrid integration regression using two consecutive screenshots/fixtures where the player remains visually present but the provisional track ID changes. Feed the same episode/scene and a confirmed input-motion history. Assert that a unique supported reassociation retains a fresh player position under the new ID and that candidate evaluation either consumes that fresh identity with source IDs recorded or abstains with `player_position_available: false`. Add an ambiguous-match case that must abstain. No tests were run during this read-only investigation.

**Measurable acceptance criteria**

On the deterministic supported-reassociation fixture, the current snapshot must expose a player position with confidence >= 0.6, source age <= 0.6 s, and a source observation no later than the evaluated observation; candidate trace must reference that identity evidence and produce spatial candidates when actionable targets and controls are present. On the ambiguous-match fixture, no stale position or spatial candidate may be emitted. Validate on a focused blarglike benchmark before claiming gameplay improvement; do not infer score impact from this trace.

**Remaining uncertainties**

The player remains visually apparent between the two retained frames, but the evidence does not identify whether the source is detector ID churn, appearance incompatibility, ambiguous matching, or another association condition. The frame 352 candidate evaluation consumed the frame 348 worker result; the spatial state for frame 352 was emitted afterward and showed no available position. This trace does not establish whether newer worker output would have changed candidate generation or gameplay outcome. No component decision effectiveness or causal outcome is assessed.

### V10-STRATEGIC-GUIDANCE-PROGRESS — Strategic guidance has no attributed progress evidence

**Consolidated issue IDs**

V10-STRATEGIC-GUIDANCE-PROGRESS

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

E-06 records 86 applicable guidance events and zero guidance events followed by attributed objective progress within the 20-second horizon. Its own interpretation limits this to temporal association, and objective rewards were not attributable in this run.

**Source functions**

Trace: `episodes/20261208_2345_r01_01_blarglike_blarglike/trace.jsonl`, including the cited guidance IDs and reward events; `abti/deterministic-evidence.json` for E-06 and G5. Source functions: `harnesses/hybrid.py` guidance record emission in the strategic influence path (around line 5713); `harnesses/rewards.py` `measure_indicator` (around line 644) and objective reward attribution/event construction (around lines 1345–1382); `tools/abti/checks.py` E-06 association check (around lines 537–570).

**Root cause**

Confirmed evidence gap: objective indicator measurements were unavailable or invalid, producing uncertain reward events without attribution links. The trace does not establish whether guidance itself was ineffective. Its influence records show no logged change to action selection or candidate scores, but do not show the guidance text or prove which recommendations were followed.

**Roadmap milestone**

V8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8", "F9"], "justification": "The exact question remains unanswered because this artifact has no attributable objective progress and does not identify the content of guidance choices. The evidence supports retaining the investigation; it does not establish a defect or authorize a roadmap change.", "roadmap_milestone": "V8.7", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

After objective measurements are valid, preserve each guidance recommendation’s identity and its link to the candidate/action it recommends, then link measured objective changes through trial and physical-dispatch IDs to that choice. Keep uncertain measurements and ambiguous links explicitly unattributed. Emit a bounded trace record distinguishing a recommendation being accepted, selected, dispatched, and followed; temporal proximity alone must not count as following.

**Regression test**

Add synthetic regression cases for `tools/abti/checks.py` E-06: (1) a valid beneficial reward with matching candidate/trial/dispatch attribution within 20 seconds is associated with the guidance record; (2) an uncertain or unlinked reward is not associated; (3) accepted guidance with identical selected/counterfactual action IDs is not reported as changing the decision. Confirm on a retained artifact that missing attribution remains an evidence gap rather than a claim of ineffective guidance.

**Measurable acceptance criteria**

For a retained blarglike trace, report attributable progress only when a beneficial objective event has valid measurement and matching candidate/trial/dispatch references within the 20-second window. Report recommendation-following only when the trace links the guidance choice to the selected and dispatched action. The association count and linked IDs must be reproducible from the trace; ambiguous cases remain unresolved. Do not claim causal influence from temporal association.

**Remaining uncertainties**

Whether gameplay made objective progress that the indicator extractor failed to measure; what recommendations were actually issued; whether any guidance choice was followed; and whether following guidance caused progress. No exact pre/post screenshot pair is supplied for these decisions.

### V10.2.38-INFERENCE-FAILURE — One strategic inference request failed

**Consolidated issue IDs**

V10.2.38-INFERENCE-FAILURE

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-06 records one failed request among five submitted; four completed. The event occurred at elapsed gameplay time 79.48 seconds, after the 60-second episode duration, so the supplied evidence does not show an in-episode gameplay impact.

**Source functions**

Supplied benchmark evidence: R-06 event 368132cb777a41b696d8867e2087f7e9 and run duration/configuration.

**Root cause**

The failure is recorded after the episode boundary; its cause is not established and impact on in-episode decisions is unsupported.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

failed

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 3 / 62 | 13 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=9; assessment_returned_unclear=1; not_sampled_within_assessment_budget=49.
