# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (2), OPTIMIZATION (1)

**Counts by severity**

high (1), low (1), medium (1)

**Counts by target version**

Unresolved (3)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V10.2-BLARGLIKE-FRONTIER-UTILITY — Frontier routes do not yet produce Blarglike score progress

**Consolidated issue IDs**

V10.2-BLARGLIKE-FRONTIER-UTILITY

**Related findings / functional areas / groups**



**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F2, F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

V10.2.100 diagnostic recorded six frontier routes, two selected actions matching route direction, and four selecting alternate directions; each route observation had same-observation physical input. The diagnostic scored raw 1 / normalized 0.0. The supplied standard run also scored normalized 0.0, but contains no per-route decision windows to establish route-level behavior in that run. Source: docs/experiments/V10.2.100-lumine2-cpu-frontier-arbitration.md, “Validation”; docs/roadmap.md, revision 2.95.

**Source functions**

docs/experiments/V10.2.100-lumine2-cpu-frontier-arbitration.md; docs/roadmap.md

**Root cause**

The frontier capability is implemented and route candidates reach selection, but the diagnostic shows the selector frequently choosing a different direction. This supports an optimization opportunity; it does not establish that direction mismatch caused the zero score.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Required investigations

### V10.2-100-LUMINE-DECISION-TIMEOUTS — Asteroid Capitalist has repeated decision timeouts and failed requests

**Consolidated issue IDs**

V10.2-100-LUMINE-DECISION-TIMEOUTS

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

The run reports 58 decision timeouts for Asteroid Capitalist; R-05 cites timeout events including 82ad43c0aa2f40e297c0df019a5a3687 at 81.6 s and 3607e9863a574446bf7630b3d766408f at 93.6 s. R-06 reports 49 failed requests among 873 submissions, 555 valid empty actions, and zero parse failures. The evidence does not establish whether timeouts and failed requests share a cause or whether they reduced score. Source: agents/lumine2.py, Lumine inference attempt/response accounting; agents/lumine2_cpu.py, `decide` empty-proposal arbitration (around line 1607); gca/gga_official_benchmark.py, decision-timeout aggregation (around line 799).

**Source functions**

R-05 event 82ad43c0aa2f40e297c0df019a5a3687; R-05 event 3607e9863a574446bf7630b3d766408f; R-06 event fa2fd4ec5e3f4f9aa0bdd0cafd6cc921; agents/lumine2.py: inference attempt recording; agents/lumine2_cpu.py: decide; gca/gga_official_benchmark.py:799-800

**Root cause**

Unresolved from supplied evidence. Timeout totals, request failures and valid empty responses are reported separately, without an event-level causal reconciliation.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### V10.2-100-ACTION-ACCOUNTING — ABTI action accounting reports inconsistent selection and completion counts

**Consolidated issue IDs**

V10.2-100-ACTION-ACCOUNTING

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist; off_line

**Trace evidence**

R-12 reports Asteroid Capitalist with 1,293 completed actions versus 1,161 selected action decisions, including 132 completed execution IDs unmatched to selected decisions; Off Line has one unmatched completed ID. The supplied evidence does not establish whether this is an ABTI reconciliation defect, missing selection events, or an execution lifecycle mismatch. Source: gca/gga_official_benchmark.py, metric aggregation around lines 744-800; tools/abti/checks.py, R-12 accounting check.

**Source functions**

R-12 observed.accounting_faults; gca/gga_official_benchmark.py:744-800; tools/abti/checks.py: R-12 action accounting

**Root cause**

Unresolved accounting reconciliation between selected-decision and completed-execution records; no corresponding event IDs for all mismatches are supplied.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 833 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 131 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1427 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 325 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=833.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=131.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1427.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=325.
