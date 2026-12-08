# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (1), OPTIMIZATION (1)

**Counts by severity**

high (2), medium (1)

**Counts by target version**

Unresolved (2), V10.2.24 (1)

## Current-version corrections

### V889-03 — Objective progress measurements produce no attributed rewards or learning updates

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:objective_reward_unattributed

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Functional groups**

G1, G2, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike; prior register scope: all four games

**Trace evidence**

This run emitted 3,205 objective-reward events but zero attributed rewards and zero CPU learning updates (G5; V82-05–07). The finding `blarglike:objective_reward_unattributed` records 3,205 affected events; representative event IDs include `df115bc7eeb04b95b6755716076aa515` and `5385f85370a843e39339eceb11d031a4`. This confirms the live attribution gap after the prior V8.8.9 correction; it does not establish that a specific action caused any reward.

**Source functions**

harnesses/hybrid.py: objective reward production and attribution path (exact line not present in supplied evidence); harnesses/cpu/adaptive_explorer.py:1056 (`apply_objective_reward`).

**Root cause**

Objective reward measurements are generated, but the runtime trace shows none linked to candidate, trial, or physical execution evidence, so the enabled learning path cannot apply them. The supplied evidence does not isolate the missing link’s precise producer or consumer.

**Roadmap milestone**

V8.8.9

**Recommended target version**

V10.2.24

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

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Validated objective and actionable guidance initialize late

**Consolidated issue IDs**

V887-04

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:visually_inappropriate_behaviour

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Trace evidence**

Objective initialization event `bb517e28e7a644ec80cc96ae0bb25d6e` records a 20.239-second delay to validated objective and 20.245 seconds to actionable guidance; E-05 marks initialization late against 15-second objective and 20-second guidance targets. The run still committed a valid objective, so the evidence supports slow effectiveness rather than contract failure.

**Source functions**

harnesses/hybrid.py: objective request scheduling and commit path (exact line reference not present in supplied evidence).

**Root cause**

The enabled strategic path obtains validated objective and guidance after the intended startup targets, limiting time available for objective-directed play.

**Roadmap milestone**

V8.8.7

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

## Required investigations

### Unresolved — Macro proposals are repeatedly rejected before execution

**Consolidated issue IDs**

Unresolved

**Related findings / functional areas / groups**

blarglike:visually_inappropriate_behaviour

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Blarglike

**Trace evidence**

The final metrics snapshot reports four generated macros, zero accepted, zero completed, and four rejected. Rejection reasons include expiration, invalid scene or episode, and failed applicability conditions. Four typed compilations succeeded, so the trace does not establish a compiler defect. Snapshot persistence is marked in progress and does not confirm final flush.; R-05 reports two decision timeouts, with event IDs `9fb1fdb3dc6146efb82d4acfbf84d9c2` at 249.2 seconds and `079f00819cf348feb11d7946ccd27d25` at 283.4 seconds. No execution errors occurred. R-06 separately records a failed request after episode time, which does not establish an in-episode cause.

**Source functions**

harnesses/hybrid.py: macro validation, applicability, and acceptance path (exact line reference not present in supplied evidence).

**Root cause**

Unresolved: several rejection reasons are reported, but the supplied evidence does not determine whether proposal freshness, scene changes, or applicability conditions are the dominant cause.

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
