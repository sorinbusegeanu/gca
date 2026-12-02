# Improvements

## Priorities

Independent offline review of run 20261201_2155. The Codex investigation timed out. V81-04 is consolidated into V81-02.

**Counts by category**

CAPABILITY_GAP (1), DEFECT (2), INVESTIGATION (2)

**Counts by severity**

high (3), medium (2)

**Counts by target version**

V8.1 (5)

## Current-version corrections

### V81-01 — Coaching duration omission

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

Seven saved model responses in tests/fixtures/v81_missing_trial_duration.json. Separate Off Line timeout.

**Source**

harnesses/hybrid.py: prepare_v81_strategy_response and validate_v71_response

**Roadmap milestone**

V8.1

**Target version**

V8.1

**Blocks progression**

False

**Cause assessment**

The archived parser required a field the responses omitted.

**Proposed change**

Keep the existing optional V8.1 duration default and report parse failures separately.

**Regression test**

Replay all seven saved responses and malformed duration fixtures.

**Acceptance criteria**

All seven retain coaching and malformed input fails with a field diagnostic.

### V81-05 — Lifecycle confirmation and recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games

**Evidence**

Run 2155 zero confirmed active duration. Off Line 97.46% exhausted. Recorded active findings and title screenshot in tests/fixtures/v81_lifecycle_findings.json.

**Source**

harnesses/hybrid.py: validate_visual_findings; harnesses/lifecycle.py: observe

**Roadmap milestone**

V8.1

**Target version**

V8.1

**Blocks progression**

True

**Cause assessment**

Eight active findings used aliases and omitted the action. Off Line dispatches did not establish a transition.

**Proposed change**

Accept observed aliases and omitted actions independently per finding. Verify bounded recovery in future evaluation.

**Regression test**

Learn and recognize saved lifecycle screenshots and verify the Off Line Space action.

**Acceptance criteria**

Confirm active play and verified recovery across real transitions, with CPU execution during uncertainty.

### V81-06 — Held clicks fail rejection attribution

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Three learned invalid-dig templates, 538 decision-level matches and zero penalties. Event 2fb153f41f2f4f55b5e818dff2ede419 and saved physical dispatch fixtures.

**Source**

harnesses/lifecycle.py: RejectionFeedback.action_identity and select_causal_dispatch

**Roadmap milestone**

V8.1

**Target version**

V8.1

**Blocks progression**

True

**Cause assessment**

Associated click hints did not match physically dispatched held clicks.

**Proposed change**

Share button-down identity for click and held click. Keep scene and target matching.

**Regression test**

Replay saved templates and physical inputs, verify only matching target is penalized.

**Acceptance criteria**

Recognize fresh rejection onsets and suppress repeated rejected targets over sustained gameplay.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision boundaries missed

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

R-04 event 22ce91f4f6b24054804ac1df53825c72 and reconstructed per-boundary attribution. Five startup, 59 decision and one unresolved. Includes V81-04.

**Source**

gca/gga_benchmark.py: benchmark decision loop; tools/abti/scheduling.py

**Roadmap milestone**

V8.1

**Target version**

V8.1

**Blocks progression**

False

**Cause assessment**

Historical decision subphase timing is absent.

**Proposed change**

Inspect phase spans on a later approved run before changing runtime behavior.

**Regression test**

Exercise on-time, startup, single and multiple boundary cases.

**Acceptance criteria**

Every missed boundary is assigned an overlap or explicitly unresolved.

### V81-03 — Score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

Run 2155 versus corrected run 1927. Asteroid 300 vs 640 and Cavebots 165 vs 223.

**Source**

harnesses/hybrid.py and benchmark traces

**Roadmap milestone**

V8.1

**Target version**

V8.1

**Blocks progression**

False

**Cause assessment**

Aggregate scores cannot establish a causal behavioral difference.

**Proposed change**

Compare matched gameplay intervals and input effects against reference evidence.

**Regression test**

Create replay for each confirmed behavior defect.

**Acceptance criteria**

Reproduce a specific behavioral difference before attributing score regression.

Reusable perception and world modelling belong to V8.2, comprehensive mechanics and reusable controllers to V9, and objective-aligned rewards to V10. The saved run did not establish an additional issue requiring those milestones.
