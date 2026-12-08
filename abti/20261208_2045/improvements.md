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

### V887-03 — Strategic guidance has no observed association with attributed objective progress

**Consolidated issue IDs**

V887-03

**Related findings / functional areas / groups**

blarglike:visually_inappropriate_behaviour, blarglike:objective_reward_unattributed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F5, F8, F9

**Functional groups**

G1, G3, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike; previously observed across all games

**Trace evidence**

The run recorded 137 applicable guidance events and zero followed by attributed progress. The ABTI explicitly describes these as temporal associations, not causal evidence. G5 also reports zero attributed rewards, limiting the ability to assess guidance outcomes. Relevant evidence: check E-06 events d0b35de3eb7f40709e695bc852d22570, 0ac91ee5486b42afbdd006cd016c7040, 21a6277f992643588abdaad1eafcedfc, 11714d1b9bbc4d4aaec3e5adea4c434b, a2cb30f886354038bb1bea2640a5fd93, bfd3341d63334166af3082514966f0e4, 06dbca2985a645899bcfbd728ef27b22, 6caabb80caf94765a75049bf8a085e38, 08c4dd49d9254b6784782b33d54326e7, ceeb60028682407799137890edb0d216, 9e080ae2874f4ef0bfaf3c1d7acf3be0, 13a003907bd743ddb672e9ce0721a392.

**Source functions**

Guidance event construction and influence accounting: harnesses/hybrid.py, strategic decision loop around lines 5640–5673. Adapter provenance: agents/gga_adapter.py, action selection around lines 1321–1328. Objective reward attribution: harnesses/rewards.py, RewardEvent construction around lines 1322–1358; emission and learning gate: harnesses/hybrid.py around lines 4146–4275. ABTI temporal association: tools/abti/checks.py around lines 537–561; reward attribution checks: tools/abti/checks.py around lines 354–374. The current trace labels accepted/applicable guidance as an influence opportunity while separately recording whether it changed scoring or selection.

**Root cause**

The sampled guidance did not change candidate scoring or action selection. Separately, the traceable objective-reward signal is insufficient to determine whether progress occurred without attribution: no qualifying attributed beneficial objective event appears in the sampled 20-second window. A later objective event at 46.0 s is classified uncertain, has reward 0, empty execution/trial attribution, and is not applied to learning.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F1", "F5", "F8", "F9"], "justification": "The trace confirms no selection change in the supplied guidance events, but does not establish whether gameplay progress occurred without a traceable reward link or whether guidance was strategically poor. Evidence supports continued investigation, not a confirmed defect or a corrective patch classification. V8.8.7 is the roadmap milestone associated with strategic objective and guidance management.", "roadmap_milestone": "V8.8.7", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep guidance applicability distinct from measured influence in trace and ABTI reporting. Count selection influence only when scores, selected action, or trial duration actually change, and retain the selected/counterfactual action IDs. Improve objective attribution by linking confirmed indicator changes to candidate, trial, dispatch, and execution provenance when supported; preserve ambiguous or unlinked changes as uncertain rather than treating them as evidence of influence.

**Regression test**

Add focused fixtures for: applicable guidance that leaves the selected action unchanged; guidance that changes the selected action and links to its dispatched execution; and a detected objective change with no reliable execution link. Assert event fields, ABTI counts, and that uncertain or unlinked reward cannot count as attributable progress. No tests were run, as requested.

**Measurable acceptance criteria**

In deterministic fixtures, unchanged guidance produces zero selection-influence count; changed guidance records distinct selected and counterfactual action IDs and the selected action's dispatch provenance. Objective progress counts only when a beneficial event within the configured horizon has valid physical-dispatch attribution. Unlinked changes remain explicitly uncertain. Reanalysis of a retained artifact reports these counts consistently without making causal claims.

**Remaining uncertainties**

Previously established: The supplied exact screenshots are startup frames 8 and 12 and frame 32; they do not form exact pre/post pairs for the guidance observations. Paths: data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg, frame-000000012.jpg, and frame-000000032.jpg. They cannot establish the semantic appropriateness of the later selected actions. No decision assessment is included because exact pre/post visual evidence for those actions is unavailable. The absence of an attributed reward is not proof that no progress occurred.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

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

blarglike; previously observed across all four games

**Trace evidence**

In this run, 133 objective reward events yielded zero attributed rewards and zero objective-learning updates. The trace reports one reward stopped because it had no action-execution or trial link. This confirms the pipeline did not produce learning evidence, but does not establish why the events lacked links. Relevant evidence: checks V82-05 through V82-07; functional diagnostic G5; event samples bee636e55b1d4166bd130e15a63d4f80, a706848d885445efa146e4ceed57401b, 02c288ae04464b8d8c129f3fded45425, e5a94d609e204cd78758b293dc01e3ab, e7db130c36974cc0bdb135770531c258, 0416990f40734de8801939990a7b64e1, 540d5078b59641b7b2857e1c2a5820e8, 81991b6c712a45cfa30a9ab982b0ce1d.

**Source functions**

`harnesses/rewards.py::ObjectiveRewardEngine.record_executions`, `harnesses/rewards.py::ObjectiveRewardEngine.observe` attribution filtering and unique-trial selection, and `harnesses/hybrid.py` reward processing / `apply_objective_reward` gate. Relevant trace: `data/experiments/V10.2.33/20261208_2045/episodes/20261208_2045_r01_01_blarglike_blarglike/trace.jsonl`; trial starts are events `6b807ee736d54437aed9ccf53b3554ec` and `086a162a6cb44668b04c25c1c5504f1a`, and the unattributed reward is event `6e4c78b6058f447a8af611bb38708594`. The indicator definition at event `0416990f40734de8801939990a7b64e1` marks battery attribution as `action_dependent` and includes the candidate action ID.

**Root cause**

Attribution links are attached first at physical dispatch: `ObjectiveRewardEngine.record_executions` reconstructs execution history from observation action outcomes and carries candidate/trial IDs (`harnesses/rewards.py::ObjectiveRewardEngine.record_executions`; called from `harnesses/hybrid.py` near line 4018). The reward engine then filters dispatches by scene, timing, and expected action semantics, groups them by trial, and sets `winner_rows` only when exactly one trial matches (`harnesses/rewards.py`, around lines 1269–1324). In the confirmed battery example, two distinct trials match the measurement window, so `winner_rows` is empty and the event has no attribution. This is an ambiguity gate, not evidence that dispatch-to-trial identifiers were dropped upstream. The later learning gate in `harnesses/hybrid.py` near lines 4154–4165 correctly declines to learn without attributed execution and eligibility.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The trace and source establish the unique-trial ambiguity gate for one real reward event, but do not establish that the gate is incorrect or that one causal trial can safely be selected. V8.2 is the authoritative objective-aligned reward milestone. Further attribution-policy evidence is needed before classifying this as a defect or assigning a patch target.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Make ambiguous attribution explicit and auditable: retain the complete set of eligible execution, candidate, and trial IDs plus a reason such as `multiple_trials_in_effect_window` on each unattributed objective event. Only attribute and learn when the available timestamps and trial boundaries identify a unique trial; do not arbitrarily select one of overlapping trials. If attribution coverage is to be improved, validate a narrower effect window against recorded indicator timing before changing it.

**Regression test**

Add a deterministic `ObjectiveRewardEngine` regression with two matching dispatches from one trial and a separate case with matching dispatches across two trials. Assert the unique-trial case preserves execution, dispatch, candidate, and trial IDs and remains learning-eligible when other thresholds pass. Assert the overlapping-trial case emits explicit ambiguity provenance, remains unattributed, and cannot update CPU learning. Use the V10.2.33 dispatch and measurement timing as a fixture.

**Measurable acceptance criteria**

For the regression fixtures, 100% of objective events must resolve to either a unique linked trial or an explicit ambiguity/eligibility reason; no ambiguous fixture may apply a learning update, and the unique eligible fixture must apply at most one update. In a later read-only comparable artifact analysis, report counts for unique, ambiguous, and otherwise ineligible events; do not claim gameplay improvement without a benchmark.

**Remaining uncertainties**

No semantic decision classification was made: the relevant exact pre/post screenshots were not among the supplied screenshot references, and the question concerns attribution mechanics rather than decision quality. The confirmed example supports an ambiguity explanation for one nonzero reward, not all unattributed events. The other 132 objective events include uncertain or neutral measurements and should not be described as lost positive or negative learning signals. The 133 events are not all individually enumerated here; raw traces remain authoritative. The candidate correction should preserve uncertainty until timing evidence can distinguish the two trials. Memory informed context only: prior GCA instructions require trace-linked objective attribution and prohibit causal claims from temporal association alone.
