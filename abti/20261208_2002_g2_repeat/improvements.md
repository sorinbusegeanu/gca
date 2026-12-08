# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (3)

**Counts by severity**

high (1), medium (2)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V889-03 — Objective progress is measured but action-linked reward attribution remains absent

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**

blarglike:objective_reward_unattributed

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F8, F9

**Functional groups**

G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The run recorded 164 indicator measurements and 103 objective rewards, but zero attributed rewards and zero objective-learning updates. One measurement stop reason was `reward_has_no_action_execution_or_trial_link`; V82-05 and V82-06 remain insufficient evidence. This establishes missing attribution in this run but not whether the cause is a defect in reward linkage, an intentionally unlinked visual change, or another source-level condition. Trace evidence includes events 5bdefc5e564f45328ee54f1522e5fdde, 87d59879e8184861ad89104028cbc161, aa8b4350eed34a26ad39a570a2890411 and 0b5d25c7f5564fe7bbd45a4dc07e3630; functional diagnostics report 103 rewards, 0 attributed, 0 updates.

**Source functions**

harnesses/rewards.py (`_action_matches_expected`, line 1503); harnesses/hybrid.py (`_record_tactical_reward`, line 6475). The supplied evidence does not identify which source path prevented attribution.

**Root cause**

Unresolved: objective reward events lack sufficient action-trial or physical-execution linkage for learning. The evidence does not establish whether that is incorrect runtime behavior or correctly conservative handling of ambiguous attribution.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### V10.2.31-BLARG-LIFECYCLE — Long inter-dispatch gaps coincide with repeated lifecycle interruptions

**Consolidated issue IDs**

V10.2.31-BLARG-LIFECYCLE

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Five inter-dispatch gaps exceeded one second, with a maximum of 5.2 seconds and five gameplay interruptions. No execution errors or timeouts occurred; CPU actions were suppressed by lifecycle 49 times. The evidence does not show whether a held action covered those gaps or whether lifecycle gating suppressed otherwise executable actions. Trace references from the finding include d2aaab6caa794a989e0a25d1e74e2fd0, 195110108e0240ecb12ab6d12bc980ce, 6857c8e9292f4bc5b2f783570d26ae55, c9aebb0b3bab4a14b163340c7301b729 and b83f1c616b6d48a2a7a3d4c29309880e.

**Source functions**

harnesses/hybrid.py (lifecycle/action arbitration; relevant implementation line not established by supplied evidence).

**Root cause**

Unresolved: the available summary does not distinguish held-input coverage from lifecycle suppression or a decision path returning no action.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### V10.2.31-SPATIAL-PLAYER — Spatial player identity remains unconfirmed in the matched Blarglike run

**Consolidated issue IDs**

V10.2.31-SPATIAL-PLAYER

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F3

**Functional groups**

G2

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The player track has identity confidence 0.0 and provenance `insufficient_input_motion_evidence`; only two player-position samples are summarized. Spatial snapshots ran 297 times and the run recorded 162 confirmed identity observations in the aggregate check, so this evidence alone does not establish that the current matching implementation violated its contract. Events 6600740c67804d829503bc8618b8aced (reported player position), a20818966aa4437a8e4897719fad97ab, c0b5a48a378641ada3edfa653e1981a7 and cc5ca2bb319243559bf04ebac862a8bc are cited in the supplied package.

**Source functions**

harnesses/cpu/spatial.py (`player_claim_valid`, line 226; `observe_semantic_player`, line 512); harnesses/hybrid.py (`_spatial_semantic_player_claims`, line 9285).

**Root cause**

Unresolved: the run records low-confidence player identity despite spatial tracking, but does not include annotated visual ground truth to establish a false match or lost supported evidence.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable
