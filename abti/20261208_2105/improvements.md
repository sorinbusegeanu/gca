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

### V889-03 — Objective indicators produce no valid measurements or rewards

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**

blarglike:no_valid_objective_measurements

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Functional groups**

G1, G2, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The objective pipeline registered four indicators but recorded zero measurements, rewards, or learning updates; 16 measurement attempts were skipped. The trace summary reports alternative_visual_anchor_missing as the dominant stop reason (196 occurrences), but the supplied evidence does not establish whether a valid anchor was visible for any skipped attempt. Related unresolved register entry V887-01 is consolidated here. Exact evidence references: G5 evidence events 19fde34b69d943be897139a6174b2fe6, 300a4a27a31d4658867cd64638f34efa, e0dc86c2b98848fc8dca78328987d91f, 76fa7753938f48cb853649ec34da8026, d3154a963ee44fb096914a0c3c64145b; observations are not identified in the supplied evidence.

**Source functions**

`harnesses/rewards.py::ObjectiveRewardEngine._applicability_reason` and `ObjectiveRewardEngine.observe`; `harnesses/hybrid.py` measurement-skip trace emission in the observation processing path. Screenshot references inspected: `episodes/20261208_2105_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg`, `frame-000000160.jpg`, and `frame-000000416.jpg`.

**Root cause**

Unresolved for the question’s exact observations: the provided evidence has no screenshots for `:924` or `:1196`, so it cannot establish whether their labels were visible and missed by anchor extraction or absent from those images. The skip records do establish that the `:1108` and `:1132` skips were lifecycle gating, not missing-anchor rejection. In `ObjectiveRewardEngine._applicability_reason`, an active state does not waive `any_anchors`: configured alternatives are still required. Thus visible labels at a skipped source observation would be rejected if the supplied `visible_anchors` set remained empty, but the evidence does not prove that happened.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F2", "F8", "F9"], "justification": "The exact source observations needed to distinguish unavailable visual evidence from lost extracted anchors were not supplied. Retain the investigation classification until those observations are inspected; no persistent register change is implied.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Retrieve or retain the exact source screenshots for observations `:924` and `:1196`, then replay anchor extraction against those images. If labels are visibly present but missing from `visible_anchors`, correct the visual-anchor extraction or normalization path. If the labels are absent, adjust indicator applicability to avoid treating those indicators as measurable at that observation. Preserve lifecycle gating for the `:1108` and `:1132` cases unless their lifecycle evidence is independently shown incorrect.

**Regression test**

Add a read-only replay regression using the exact saved observations `:924` and `:1196`: assert whether each of Battery, Nutrients, Floor, and Score has its configured anchor in the extracted anchor set, and assert applicability agrees with that result. Add lifecycle cases confirming success and uncertain states remain inapplicable when the configured conditions exclude them. The exact source screenshots are not among the supplied screenshot references, so this regression cannot yet be populated from the cited evidence.

**Measurable acceptance criteria**

For all 16 replayed attempts, emit source observation ID, screenshot reference, lifecycle state, detected anchors, indicator ID, and applicability result. Each active attempt with a visible configured label must pass anchor applicability; each attempt with no visible configured label must remain rejected. Success/uncertain lifecycle skips must report lifecycle as the rejection reason. Report counts for anchor-present replays accepted/rejected and anchor-absent replays rejected; do not infer gameplay-score impact from these checks.

**Remaining uncertainties**

The cited screenshots show the labels at observations `:160` and `:416`, but not at the active skipped observations `:924` and `:1196`. Those screenshots therefore cannot answer whether the labels were present for the eight anchor-gated skips. The requested exact root cause remains unresolved.

### BLARG-REUSE-01 — Reusable behavior candidates are repeatedly not selected

**Consolidated issue IDs**

BLARG-REUSE-01

**Related findings / functional areas / groups**

blarglike:reusable_behavior_not_selected

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F3, F4, F5, F6, F9

**Functional groups**

G2, G3, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The G3 finding reports 13 occurrences of reusable_behavior_not_selected and labels potential score impact high. The supplied evidence does not expose the applicable candidate set, scores, or arbitration decisions needed to distinguish an eligibility issue from weak prioritization. Exact finding evidence references: 0aabfff0236740de93cbc299ef208161, d1feb7a85b2741bdac8fc230f01a9951, a99af9a6f474490aadce37e419fa8d12, 24a409d8e1564f79a1e1a02f00b066d9, db5d3891d76c43cbb96ca94c8b1bd48f, 8d9aed29e2c54f22ad45f4acc3a7a1bb, 3ca04ef4582a4ffca3b594146f4467c1, e8c12befe99e459187d6c832b278a55e. The supplied finding does not identify observation IDs for these events.

**Source functions**

Trace: `episodes/20261208_2105_r01_01_blarglike_blarglike/trace.jsonl`, sequences 3780–3785, 3793, 4578–4581, and 4598. Source functions inspected: `harnesses/cpu/behaviors.py::reusable_behavior_step` (line 336) and `harnesses/hybrid.py::_evaluate_active_reusable_behavior` (line 8057). The former returns no step when required target/player evidence is absent; the latter evaluates an already active behavior’s applicability and terminal conditions. Neither inspected function supplies the missing candidate arbitration evidence.

**Root cause**

Unresolved. The trace confirms that candidates were made available and that CPU continued an existing action trial, but does not show each candidate’s prerequisite evaluation, arbitration scores, or whether continuation outranked or bypassed those candidates. Candidate availability alone does not establish that a behavior met its execution prerequisites or was improperly rejected.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4", "F5", "F6", "F9"], "justification": "The available trace shows proposals and action-trial continuation but omits prerequisite evaluations, candidate scores, and rejection/arbitration outcomes. It does not establish a runtime defect or support a roadmap reassignment.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument the existing candidate-arbitration boundary to record, for each reusable-behavior proposal, prerequisite results, score components, selected candidate or rejection reason, and any active-trial continuation decision that takes precedence. Preserve candidate IDs and observation IDs so the records can be joined to behavior lifecycle and action decisions. Do not change ranking based on this trace alone.

**Regression test**

Add a deterministic arbitration regression test with multiple behavior candidates, including one meeting prerequisites and one failing them, plus an active CPU action trial. Assert that the trace records each candidate’s prerequisite result and score, identifies the selected action, and gives a specific reason for every unselected candidate—including when trial continuation wins. Also assert that unavailable player or target evidence marks the corresponding behavior ineligible rather than treating `candidate_available` as proof of eligibility.

**Measurable acceptance criteria**

For every candidate considered in the regression fixture, emit exactly one arbitration outcome linked to its observation and candidate ID. All rejected or bypassed candidates must have a nonempty reason; all eligible candidates must have recorded score components; the selected action must be trace-linked. On a retained artifact, the same evidence must allow each of the eight cited occurrences to be classified as ineligible, outranked, or bypassed without relying on aggregate counts.

**Remaining uncertainties**

Previously established: Only two of the reported thirteen occurrences are represented by the supplied eight event references. The current evidence does not establish eligibility for those candidates, whether scores existed internally, or whether continuing the trial was the correct choice. No causal outcome is established. No semantic decision assessment is included because exact pre/post action screenshot and trace evidence was not supplied for these selected actions.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference
