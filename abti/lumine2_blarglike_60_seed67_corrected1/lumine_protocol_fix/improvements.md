# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (4)

**Counts by severity**

high (2), low (1), medium (1)

**Counts by target version**

Unresolved (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### blarglike:long_inter_dispatch_gap — Prolonged action starvation during Blarglike episode

**Consolidated issue IDs**

blarglike:long_inter_dispatch_gap

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed, blarglike:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

R-09 reports one 33.8 s gap from 0.8 s to 34.6 s (observations gga-1:blarglike:16 through gga-1:blarglike:684; event 9ea3c3da4fd845feaaaef17e2f0c5fc2). The run scored 0.0. R-12 records 122 selected decisions, 25 dispatched actions, 9 completed actions, and 0 effective actions. G4 also reports five inter-dispatch gaps over 1 s. The trace does not establish whether a held action spanned the long gap or why actions were not dispatched.

**Source functions**

tools/abti/checks.py; exact function or line reference was not included in the supplied evidence. Trace: episodes/gga-1:blarglike/trace.jsonl; finding evidence references include 9ea3c3da4fd845feaaaef17e2f0c5fc2, a6e039053e5e49e39aeeb7ff053eb0c9, 8c686a7a32e945b885a9a809af57bed1, 338647a23654427dba8c6c4452021381, 997955dc2a1f47c19393b2736b94b8cb, 7be6a296fd1447b1b099ce0b22ee6cb9, 8518807eead149fb8ee00949795c68ab, 55e9b117b8e444429e71bc7f9c84041b, d094ce070fdd412d9c94e4040e402939.

**Root cause**

Unresolved: evidence establishes a long gap despite valid action proposals, but does not distinguish a sustained physical action from wait/suppression or another dispatch-path cause.

**Roadmap milestone**

Unresolved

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

### blarglike:decision_timeouts — Repeated decision timeouts during the Lumine run

**Consolidated issue IDs**

blarglike:decision_timeouts

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-05 reports 44 decision timeouts and provides 12 sample event IDs, including e01b04e2360a46f797afc5dab9029b3e at 0.4 s and 6c0e270d22fa4e81a8780a02d765d87b at 25.0 s. R-06 reports no failed requests or parse failures. Aggregate decision latency is reported as 0.166 s mean / 0.2273 s p95, while R-02's separately calculated decision sample is 0.292 s mean / 0.533 s p95. Cause and relation to action starvation are not established.

**Source functions**

tools/abti/checks.py; exact function or line reference was not included in the supplied evidence. Trace: episodes/gga-1:blarglike/trace.jsonl; R-05 sample event IDs include e01b04e2360a46f797afc5dab9029b3e, ccb4399a25f7430f8b2aaff42f3878be, aae580b06fed4de5a160bfd1500de4aa, c422497b25cb40d684776c13d633c136, dff2bc90863b49d3b00807b0f7770508, 5837780b27f5448da343f02a3fa8701a, 4220823e830f47658cf32fcde252b563, 929962ea640a4853984e9ed11a53571e, 1422731855e748db97599b648ab39872, 25773a28d65b4569baac8b077cae3b47, 5f716581f49a45389922a7f22b18eb1a, 6c0e270d22fa4e81a8780a02d765d87b.

**Root cause**

Unresolved: the supplied evidence reports timeout totals and sample events but does not include the timeout event details or a causal link to inference, action execution, or the reported latency samples.

**Roadmap milestone**

Unresolved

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

### R-13 — Action persistence and cancellation outcomes are not available

**Consolidated issue IDs**

R-13

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-13 reports 122 started executions and zero terminal executions, so cancellation fraction cannot be calculated. R-12 separately reports 9 completed actions and no accounting faults. The evidence does not reconcile those terminal counts or establish whether persistence/cancellation behavior was defective.

**Source functions**

tools/abti/checks.py; exact function or line reference was not included in the supplied evidence. Trace: episodes/gga-1:blarglike/trace.jsonl; R-13 check evidence is empty, with aggregate state counts in the supplied ABTI result.

**Root cause**

Insufficient terminal execution evidence; the discrepancy between R-12 completed actions and R-13 terminal executions has no supplied explanation.

**Roadmap milestone**

Unresolved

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

### blarglike:visual_quality_not_assessed — Selected behavior outcomes lack retained visual assessment

**Consolidated issue IDs**

blarglike:visual_quality_not_assessed

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F2, F6, F8

**Functional groups**

G2, G3, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The G3 finding reports 25 behavior transitions but zero sampled assessment windows and no reusable-behavior candidate observations. The configuration disables reusable behaviors and dynamic CPU candidates. component_decision_windows and attached_visual_evidence are empty; no behavior decision can be independently judged from supplied pre/post frames.

**Source functions**

tools/abti/checks.py; exact function or line reference was not included in the supplied evidence. Finding references: 9ea3c3da4fd845feaaaef17e2f0c5fc2, 69f3ed9db20d4559bed5daae666006f0, 012b569c83714a7e91d65631cc4e4811, dfd0deb428dd413c83e986fe9e1827b2.

**Root cause**

Visual outcome assessment was not available for the sampled transitions. Selection and transition counts alone do not establish execution or effectiveness.

**Roadmap milestone**

Unresolved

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

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 25 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=25.
