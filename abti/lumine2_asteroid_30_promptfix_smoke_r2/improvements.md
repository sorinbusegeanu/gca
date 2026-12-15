# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2)

**Counts by severity**

high (1), medium (1)

**Counts by target version**

Unresolved (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### asteroid_capitalist:long_inter_dispatch_gap — Decision timeouts and long dispatch gaps lack an established cause

**Consolidated issue IDs**

asteroid_capitalist:long_inter_dispatch_gap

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

Asteroid Capitalist

**Trace evidence**

The 30-second run scored 0.0 and recorded 8 decision timeouts, 5 dispatched actions, 0 completed actions, and 4 inter-dispatch gaps over 1 second (maximum 5.8 seconds). Timeout events c9e11e2f4d644a1eaae31c043b78a3b2, 1260160999bf42bead4ca25376a32f0a, d739cfb1b1e84224891e3a1b14e49683, 6db27eaf37744388a0a6c135166d2323, d548df6057dc44b798500c1d8d05f989, 5afa53983f424e589713fe37995c98df, f456aa3a009b42218b22a8a5cfa9d1f2, and 616a0ff2763941368fe6ff4d97e0692e each specify a 0.2-second decision budget. The supplied evidence does not link these events to the dispatch gaps or establish whether an action was held during gaps.

**Source functions**

data/experiments/V10.2.71-lumine2/lumine2_asteroid_30_promptfix_smoke_r2/episodes/lumine2_asteroid_30_promptfix_smoke_r2_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl; supplied ABTI R-05 and G4 diagnostics. No source function or line reference is established by the supplied evidence.

**Root cause**

Unresolved: timeout events are confirmed, but the evidence does not establish whether they caused the dispatch gaps or identify the underlying decision/execution path.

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

### asteroid_capitalist:visual_quality_not_assessed — Selected behavior effectiveness cannot be judged from retained visual evidence

**Consolidated issue IDs**

asteroid_capitalist:visual_quality_not_assessed

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist

**Trace evidence**

The supplied G3 finding reports 61 behavior transitions and zero sampled visual assessments; no component_decision_windows or attached_visual_evidence were supplied. The behavior pipeline reports zero reusable behavior candidates and zero CPU-selected candidates, so selection, arbitration, and physical execution of reusable behavior candidates cannot be assessed from this evidence.

**Source functions**

Supplied ABTI finding asteroid_capitalist:visual_quality_not_assessed and G3 diagnostics; no repository source function or line reference is established by the supplied evidence.

**Root cause**

Required decision-window and exact pre/post screenshot evidence is absent from the supplied package; behavior effectiveness is therefore undetermined.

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 61 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=61.
