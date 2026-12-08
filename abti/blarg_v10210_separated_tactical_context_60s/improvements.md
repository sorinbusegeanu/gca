# Improvements

**Counts by category**

INVESTIGATION (2), OPTIMIZATION (2)

**Counts by severity**

high (1), medium (3)

**Counts by target version**

Unresolved (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Evidence**

In this run, provisional guidance preceded the first decision, but validated objective delay was 29.33 s and actionable guidance delay was 29.33 s, above the recorded 15 s and 20 s targets. This is consistent with the register’s unresolved initialization issue; the single run does not establish cause or a score effect.

**Source**

ABTI E-05; run blarg_v10210_separated_tactical_context_60s

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established by the supplied evidence. Initialization is present but arrives later than the recorded targets.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V10-T04 — Tactical recommendations reach arbitration with high age and request failures

**Category**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F5, F7, F8

**Functional groups**

G3, G4, G5

**Expected normalized-score impact (qualitative)**

medium_potential

**Affected games**

blarglike

**Evidence**

ABTI T-04 records capture-to-arbitration mean 0.748 s and p95 1.106 s, with 148 successful requests out of 160 submitted. T-05 records only four changed CPU selections and no attributed outcomes. The compatible V10.2.9 reference also had tactical inference non-operational, so it does not establish a tactical performance regression.

**Source**

ABTI T-04 and T-05; run blarg_v10210_separated_tactical_context_60s

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The run shows recommendation age and request failures, but does not isolate their causes or establish that they caused the score.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

## Required investigations

### V887-01 — Objective indicator measurement and reward learning remain unverified

**Category**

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

**Evidence**

ABTI V82-01 reports zero discovery events and V82-02–V82-10 report no measurement, reward, attribution, or learning samples. The run’s zero normalized score and absence of attributed guidance progress do not establish whether the extraction pipeline failed or the game supplied no usable objective indicators.

**Source**

ABTI V82-01–V82-10 and E-06; run blarg_v10210_separated_tactical_context_60s

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved because no valid indicator measurement or reward-attribution opportunity was observed in the supplied evidence.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable

### V887-03 — Persistent strategic guidance has no demonstrated progress association

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

medium_potential

**Affected games**

blarglike

**Evidence**

ABTI E-06 observed 41 applicable guidance events and zero followed by attributed objective progress; the report explicitly says the temporal association is not causal. Objective reward checks V82-02 through V82-10 have no qualifying reward or attribution samples, so this run cannot establish whether guidance was ineffective or progress evidence was unavailable.

**Source**

ABTI E-06 and V82-02–V82-10; run blarg_v10210_separated_tactical_context_60s

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.2, V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved: available evidence does not distinguish ineffective guidance from missing objective measurement and reward attribution.

**Confidence**

Unavailable

**Updated classification proposal**

Unavailable

**Remaining uncertainties**

Unavailable

**Proposed change**

Unavailable

**Regression test**

Unavailable

**Acceptance criteria**

Unavailable
