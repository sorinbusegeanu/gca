# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (1)

**Counts by severity**

medium (1)

**Counts by target version**

Unresolved (1)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### Unresolved — Reusable behavior not selected

**Consolidated issue IDs**

Unresolved

**Related findings / functional areas / groups**

blarglike:reusable_behavior_not_selected

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F9

**Functional groups**

G3, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Finding blarglike:reusable_behavior_not_selected is marked observed_failure with frequency 2 and high_potential normalized-score impact. Evidence references 64125c63d9444176a0d43520718660ae and c822a0bf33ab467da1061ec695b8d5d1; the supplied recommendation calls for inspecting candidate scoring and arbitration. The cause is not established.

**Source functions**

Trace: episodes/20261208_2058_r01_01_blarglike_blarglike/trace.jsonl, lines 2821–2823 (events 64125c63d9444176a0d43520718660ae, c822a0bf33ab467da1061ec695b8d5d1, c16373831c43457c94b81455b2df1510). Source functions: `refresh_entity_candidates` and CPU selection trace emission in harnesses/hybrid.py; `AdaptiveExplorer._score_candidate` and its switching-cost calculation in harnesses/cpu/adaptive_explorer.py.

**Root cause**

The reported failure is not supported as a general claim that reusable behavior was not selected: a reusable behavior was selected at the referenced observation. The competing intercept_target candidate was ranked below follow_target; its switching cost accounts for the score difference in this record. The trace does not establish that intercept_target should have won. Both were available and included in candidate_scores, but the emitted pool event reports candidate_count 0 and no `eligible` value is present in the compact candidate score rows, so formal eligibility and the complete arbitration details are not fully evidenced. The screenshot shows active gameplay, while the selected candidate metadata describes a “Begin the run” objective. That mismatch leaves semantic applicability uncertain; it does not establish why one of the two candidates should have been selected.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F6", "F9"], "justification": "The cited trace demonstrates that a reusable behavior was selected and provides a plausible score-ranking explanation for the competing candidate, but does not establish semantic applicability or a defect. Retain the investigation classification pending complete eligibility/arbitration evidence and objective freshness validation.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Correct the finding’s evidence interpretation: distinguish “candidate available but not selected” from “no reusable behavior selected.” Preserve candidate score components that explain the ranking, including the behavior preference and eligibility, and report a specific rejection/ranking reason for each available behavior candidate. Separately verify objective and target freshness before treating an available candidate as semantically applicable; the screenshot and selected candidate’s “Begin the run” objective are inconsistent.

**Regression test**

Read-only investigation only; no test was run. Regression test proposal: construct a decision with two available behavior candidates where one is selected and the other loses solely because of the recorded switching cost. Assert that the trace records both as candidates, records the selected candidate and complete score components/eligibility, and identifies the losing candidate’s ranking reason. Add a stale-objective fixture where the screenshot-backed objective differs from candidate metadata and assert that applicability is marked uncertain or the candidate is excluded, rather than counted as a confirmed missed selection.

**Measurable acceptance criteria**

In a deterministic arbitration fixture, every available reusable behavior has an explicit eligibility state and a score breakdown whose components sum to its final score within 1e-6; the selected candidate matches the maximum eligible score, and each unselected candidate has a recorded ranking reason. For a stale or contradictory objective fixture, the report does not classify the behavior as semantically applicable without supporting evidence. Gameplay improvement remains unvalidated until a matched benchmark is run.

**Remaining uncertainties**

Previously established: The referenced trace events lack a complete eligibility field and the dynamic pool record’s candidate_count is zero despite two following behavior-availability events. The single supplied screenshot cannot establish whether either flower_patch target or the “Begin the run” objective was applicable at this decision. No conclusion about gameplay effect or score causality is supported.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line
