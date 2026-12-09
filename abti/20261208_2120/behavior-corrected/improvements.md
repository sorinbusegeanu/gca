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

### V889-03 — Objective indicator measurements remain unavailable

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**

blarglike:reusable_behavior_effect_unverified, blarglike:no_valid_objective_measurements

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

**Trace evidence**

The run recorded 4 accepted indicator definitions but 0 measurements, 0 objective rewards and 0 objective-learning updates; measurement skips were recorded 4 times. V82-02–V82-07 lack enough evidence to identify whether extraction, applicability, or another stage caused the gap. Related prior issue V887-01 describes the same unresolved measurement-to-reward pipeline cause; consolidate under V889-03 pending stronger cause evidence. Trace references include `ffb545a966a5407c878057a4986c6286`, `66981dc7910146a081a3dc64a1677a1d`, `af7baec1519d4bd4b7df4caa513c444e`, `dbf8ad049b9d4e90b3a1562569c525a2`, and `804c1f558ea5444086c558184aa387ff`; observation-specific screenshot or indicator extraction details were not supplied.

**Source functions**

docs/abti-issues.md (V887-01, V889-03); repository function/line evidence was not supplied.

**Root cause**

Unresolved: the evidence shows no valid measurements, but does not establish which enabled pipeline stage failed. The supplied finding's `objective-progress:measurement_applicability_or_extraction` remains a hypothesis.

**Roadmap milestone**

V8.8.9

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

### V889-04 — ABTI flags terminal gameplay as action starvation and lifecycle ownership failure

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**

blarglike:reusable_behavior_effect_unverified, blarglike:no_valid_objective_measurements

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

R-09 and R-10 report one 31.2-second gap from 28.6 to 59.8, starting at observation `gga-1:blarglike:572`. However, the retained screenshot at observation `gga-1:blarglike:304` shows `MISSION SUCCESS` and the HUD battery at 0; the linked post screenshot at observation `gga-1:blarglike:308` is unchanged. The evidence does not include the screenshots for observations 572–1196 or the lifecycle state at the gap boundaries, so it cannot confirm that the gap was incorrectly treated as active gameplay. Exact reported trace event: `4cdb8bcdaae741eb8b96a5ca9404e57b`; preceding execution `77306148343b4e87837c30821695dd26`.

**Source functions**

docs/abti-issues.md (V889-04); supplied trace check R-09/R-10. Repository function/line evidence was not supplied.

**Root cause**

Unresolved: the ABTI gap may overlap terminal success, but the relevant boundary observations and lifecycle state were not supplied. Do not treat the check result alone as proof of runtime action starvation.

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
