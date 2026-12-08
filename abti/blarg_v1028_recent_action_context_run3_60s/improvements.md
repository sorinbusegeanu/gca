# Improvements

**Counts by category**

CAPABILITY_GAP (2), INVESTIGATION (2), OPTIMIZATION (1)

**Counts by severity**

high (4), medium (1)

**Counts by target version**

Unresolved (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V887-04 — Strategic objective and guidance initialize too slowly

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike; previously observed across all four games

**Evidence**

In this run, the first committed objective was at 39.19 s; actionable guidance arrived at 38.93 s. The run recorded five applicable guidance events and no guidance-followed-by-attributed-progress associations. The latter is temporal evidence only and does not establish that guidance caused the lack of progress.

**Source**

V10.2.8 ABTI: E-04, E-05, E-06; prior issue register entry V887-04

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

Strategic initialization misses the recorded timing targets. The evidence does not establish why initialization was delayed or whether guidance quality caused the zero score.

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

### V889-02 — Lifecycle remains uncertain during gameplay

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike; previously observed across all four games

**Evidence**

Lifecycle was uncertain for 24.92% of sampled time. The run later recorded a success state using OCR, and no recovery exhaustion was reported; therefore this is not evidence of a persistent lifecycle failure throughout the episode.

**Source**

V10.2.8 ABTI: per-game lifecycle state percentages, E-01, E-02; prior issue register entry V889-02

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Generic visual activity did not confirm active play during a substantial portion of the episode; the supplied evidence does not isolate whether the remaining uncertainty reflects missing visual evidence or insufficient confirmation.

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

## Optimization opportunities

### V10.2.8-T04 — Tactical recommendations often fail or arrive near their freshness limit

**Category**

OPTIMIZATION

**Severity**

medium

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Evidence**

Tactical requests succeeded 173/179 times. Capture-to-arbitration p95 was 0.871 s against a 2.0 s recommendation TTL; mean recommendation age was 0.716 s. T-04 is a warning, but the supplied evidence does not establish an expired or stale recommendation caused an incorrect action.

**Source**

V10.2.8 ABTI: T-04; tactical configuration records a 2.0 s TTL

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V12

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

Request failures and queue/preprocessing/inference time consume recommendation freshness budget; no specific correctness failure is demonstrated.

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

### V887-01 — Objective indicators produce no measured reward evidence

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

blarglike; previously observed across all four games

**Evidence**

This run had zero objective reward events and zero valid indicator-discovery events. The reward integrity checks report insufficient evidence rather than invalid records, so the trace does not establish a functional failure in extraction or learning.

**Source**

V10.2.8 ABTI: V82-01–V82-10; prior issue register entry V887-01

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

The run did not produce indicator measurements or attributed reward events. Available evidence cannot distinguish absent usable indicators from a discovery, measurement, or attribution limitation.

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

### V887-03 — Strategic guidance has no demonstrated objective-progress effect

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Functional groups**

G3, G4, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike; previously observed across all four games

**Evidence**

Five applicable guidance events had no attributed objective-progress events within the 20-second horizon. ABTI explicitly describes this as temporal association only. Objective reward checks V82-01–V82-10 provide no objective-reward or attribution records in this run.

**Source**

V10.2.8 ABTI: E-06 and V82-01–V82-10; prior issue register entry V887-03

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

Unresolved. The run does not show whether guidance was inappropriate, whether the game state offered progress, or whether progress extraction and attribution lacked evidence.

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
