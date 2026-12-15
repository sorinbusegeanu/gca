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

### LUMINE2-INV-01 — No effective actions in Asteroid Capitalist smoke

**Consolidated issue IDs**

LUMINE2-INV-01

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

asteroid_capitalist

**Trace evidence**

The 30-second episode scored 0.0 and recorded 0 effective actions. The first five listed Lumine inference events returned valid all-zero action sequences (`<|action_start|>0 0 0...`) with state `completed_empty`; the aggregate reports 14 valid empty actions. No component decision windows, dispatch evidence, or screenshots were supplied, so the cause and gameplay appropriateness cannot be established.

**Source functions**

Evidence package summary; trace event IDs for these inference samples were not supplied. Relevant source location is not established by the evidence.

**Root cause**

Unresolved: valid empty outputs are observed, but the evidence does not establish whether prompt interpretation, action translation, arbitration, or dispatch prevented progress.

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

### LUMINE2-INV-02 — Decision timeouts during the episode

**Consolidated issue IDs**

LUMINE2-INV-02

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

ABTI check R-05 reports nine decision timeouts. It cites trace events `9ffd39efd6754e858095f5470f41292d`, `f5388779597249a2b401f4388fbea849`, `b2e268993b384ac5bf8f056b9e2d39cf`, `b6a891b0b5694faa8cb1f9d99e3bdbd5`, `759f3a0f6e154cbaba7885ac6a0c43c8`, `f48b684fae8048c4acb1aaca943f66d8`, `5c1de61e15f444f0bc1f2033b2d349f1`, `af73a72b453f491ebeba5221c5a68555`, and `f3f383c7bb7d4a03b6d0ace4ad51a28d`. Mean decision latency was 0.157 s and p95 was 0.202 s; inference failures and parse failures were zero. The supplied evidence does not identify the timeout mechanism or show whether those events affected physical actions.

**Source functions**

ABTI R-05 evidence in the supplied benchmark report; repository function or line reference not established by the evidence.

**Root cause**

Unresolved: timeout events are confirmed, but their execution stage and gameplay effect are not identified.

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 0 | 0 | 0 |

### asteroid_capitalist evidence details

