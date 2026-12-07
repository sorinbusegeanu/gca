# Improvements

**Counts by category**

CAPABILITY_GAP (7), DEFECT (8), INVESTIGATION (4)

**Counts by severity**

high (13), low (1), medium (5)

**Counts by target version**

Unresolved (2), V10 (2), V4 (1), V8.1 (2), V8.2 (3), V8.6 (1), V8.7 (5), V8.8.3 (1), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V10-04 — Blarglike has a 17-second valid-action starvation interval

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7

**Affected games**

Blarglike

**Evidence**

R-09 fails with one 17.0-second gap from 8.4s to 25.4s despite valid action proposals; lifecycle_owned is false. Blarglike also had 0 active gameplay seconds and a normalized score of 0.00111.

**Source**

R-09 episode trace: agent decisions around observations 168–504, corresponding dispatch records, and retained screenshots frames 208 and 512; implementation in `tools/abti/runtime_evidence.py` (`episode_runtime`) and `tools/abti/checks.py` (R-09 classification).

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.8.9, V9, V12

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the R-09 interval, decisions repeatedly chose `wait` with `release_inputs: true` from 8.2s through 25.0s; the next key action appears at 25.2s and dispatches at 25.4s. These decisions report lifecycle `uncertain`, no lifecycle owner, and no dispatch failures. A retained screenshot at frame 208 shows Blarglike gameplay with HUD and a wall-collision message; frame 512 shows the same game still running. Thus the trace does not support a 17-second dispatch failure, and the game was active in the ordinary visual sense during the interval.

**Cause assessment**

R-09’s interval detector takes `hybrid.cpu_action` before the selected top-level action when deciding whether an opportunity was a wait. In this trace, the CPU candidate remains a key press while the selected action is `wait`; the detector therefore counts repeated waits as valid opportunities and reports starvation. Separately, lifecycle classification stayed `uncertain` despite gameplay screenshots, so `active_gameplay_s` remained zero. The available evidence does not identify why lifecycle recognition failed; the interval itself is not evidence that gameplay remained inactive.

**Confidence**

High that R-09 is a false positive caused by checking the counterfactual CPU candidate instead of the selected action. High that the screenshots show gameplay during the interval. Medium on why lifecycle classification remained uncertain: retained images establish the mismatch, but the specific recognition failure cannot be isolated from this trace.

**Updated classification proposal**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The reported starvation is an ABTI evidence-classification defect: the detector substitutes a counterfactual CPU proposal for the selected wait action. The related lifecycle uncertainty merits separate follow-up, but the current trace does not establish its implementation-level cause or a supported roadmap milestone. The issue does not establish that valid selected actions were lost in dispatch.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The precise cause of lifecycle recognition remaining uncertain is unresolved. This read-only investigation did not run gameplay or alter the persistent issue register.

**Proposed change**

In `episode_runtime`, determine intentional waiting from the selected top-level action first, and only use the CPU candidate when no selected action is recorded. Keep counterfactual proposals separate from dispatch opportunity evidence. Investigate lifecycle uncertainty separately by checking the lifecycle classifier’s evidence and state transitions for these same screenshots; do not infer inactivity from absent `active` labels alone.

**Regression test**

Add a trace regression with a non-wait `hybrid.cpu_action` and selected top-level `wait`: it must produce no starvation interval. Add a paired case with a selected physical action and no dispatch across the threshold: it must still produce R-09. For lifecycle evidence, add a retained-frame assessment fixture showing that clear gameplay HUD/state is not left uncertain without an explicit insufficient-evidence reason.

**Acceptance criteria**

On the supplied trace, R-09 no longer reports the 8.4–25.4s wait interval as starvation. A synthetic selected-action-without-dispatch interval still fails R-09 at the configured threshold. In subsequent retained Blarglike evidence, lifecycle reporting must either classify gameplay as active from supported visual evidence or record a traceable reason for uncertainty; active gameplay seconds must agree with those classifications.

### V81-05 — Lifecycle confirmation and recovery remain unreliable

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Blarglike; prior evidence also covers all four games, especially Off Line

**Evidence**

Current run: Blarglike was uncertain for 97.98% of its 59.4-second lifecycle and had 0 active gameplay seconds. Prior register evidence records unresolved lifecycle confirmation and recovery behavior across games.

**Source**

Current E-01 and per-game lifecycle state; docs/abti-issues.md register history

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved; current evidence shows lifecycle uncertainty but does not establish its cause.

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

### V883-01 — Objective indicator discovery, measurement, and reward learning are not demonstrated end to end

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

Current run registered one objective-linked indicator and emitted 28 measurements, but recorded zero attributed rewards and zero learning updates. V82-05 through V82-07 and V82-10 have insufficient evidence; no offline reward/progress pairs were available.

**Source**

Current V82-01–V82-10; docs/abti-issues.md V883-01 and V887-01 history

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.7, V8.8.9

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current evidence does not identify the remaining cause between measurement confidence, reward attribution, and learning eligibility. Earlier adapter and validation defects were corrected, but live end-to-end verification remained pending.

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

### V886-01 — Objective reward does not yet demonstrate influence on action selection

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

All four games

**Evidence**

Current V82-06 has zero learning updates; V82-05 has zero attributed rewards; V82-10 has zero reward events and zero aligned pairs. Current strategic guidance had zero attributed progress associations among 453 applicable events.

**Source**

Current V82-05, V82-06, V82-10, and E-06; docs/abti-issues.md V886-01 history

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.6, V8.8.7

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The evidence chain from objective progress to attributed reward and applied selection learning is absent, so influence cannot be established.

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

### V886-02 — Rejection eligibility effects remain unverified in gameplay

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

All games; earlier rejection evidence specifically covers Cavebots

**Evidence**

Current run recorded zero action rejections, so it provides no eligible opportunity to verify rejection penalties or their effect on selection. Prior register records the same live verification gap.

**Source**

Current per-game action_rejections and F9-04; docs/abti-issues.md V886-02 history

**Roadmap milestone**

V8.6

**Candidate future roadmap associations**

V8.8.6

**Target version**

V8.6

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection opportunity occurred in this run; prior code-level corrections do not establish live selection impact.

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

### V886-03 — Visual action effects lack confirmed causal entity relationships

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

All four games

**Evidence**

Current S-02 confirms 141 input-grounded identity observations but explicitly says accuracy requires annotated fixtures. V82-05 reports no attributed rewards; current evidence does not establish repeated, uniquely dispatched action-to-entity effects. Prior register records this live gap.

**Source**

Current S-02 and V82-05; docs/abti-issues.md V886-03 history

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V11

**Target version**

V10

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Input-grounded identity and spatial updates establish evidence availability, not annotated accuracy or causal action/entity effects.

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

### V887-03 — Strategic guidance has no demonstrated attributable progress

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

All four games

**Evidence**

Current E-06 records 453 applicable guidance events and zero followed by attributed progress; its report explicitly limits interpretation to temporal association. Current model guidance and recommendation evidence therefore does not establish gameplay influence.

**Source**

Current E-06; docs/abti-issues.md V887-03 history

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No attributable objective progress evidence connects persistent guidance to outcomes in this run.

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

### V887-04 — Strategic objective and guidance initialization is slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

All four games

**Evidence**

Current validated-objective delays were 18.31s, 32.93s, 24.44s, and 29.21s; actionable-guidance delays were 18.31s, 32.94s, 24.44s, and 29.21s. All exceed the 15s objective target; three exceed the 20s guidance target and one is below it.

**Source**

Current E-05 and E-04; docs/abti-issues.md V887-04 history

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The validated objective and actionable guidance become available late; evidence does not isolate request scheduling from model completion time.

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

### V889-01 — Stagnation-driven CPU trial cancellation requires live confirmation

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F9

**Affected games**

All four games

**Evidence**

Current R-13 reports zero cancelled fraction among terminal executions; no current evidence reports stagnation-driven trial ends. The register says the fix is implemented, with historical cancellations awaiting live confirmation.

**Source**

Current R-13 and docs/abti-issues.md V889-01 history

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V12

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Prior runs showed stagnation ending trials and repeated cancellations; the current run does not reproduce the failure, but does not explicitly reconcile all trial-end causes.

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

### V889-03 — Objective indicator extraction and end-to-end reward attribution remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four games

**Evidence**

Current run produced 28 indicator measurements but no attributed reward events or learning updates. Earlier register evidence records indicator measurement and attribution as unresolved after implementation.

**Source**

Current V82-01 through V82-07; docs/abti-issues.md V889-03 history

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.8.9

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current evidence chain stops before reward attribution and learning; it does not identify whether measurement quality, dispatch linkage, or learning eligibility is the limiting stage.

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

### V889-05 — Tactical recommendations lack initial outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

All four games

**Evidence**

Current T-05 reports zero outcome records for 35 recommendations, including zero positive, negative, neutral, or unknown outcomes. The register previously identified the same outcome evidence gap.

**Source**

Current T-05; docs/abti-issues.md V889-05 history

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.8

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No recommendation-to-outcome attribution is present in the current trace evidence.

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

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

Current strategic initialization was slow in all episodes: validated objectives arrived at 18.3–32.9 seconds and actionable guidance at 18.3–32.9 seconds. Current request totals and routing do not show the prior request-class imbalance directly.

**Source**

Current E-05; docs/abti-issues.md V887-02 history

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.8.7

**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Current evidence establishes late actionable guidance, but does not establish request starvation as the cause.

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

### V889-04 — Tactical influence and outcome evidence remain sparse

**Category**

CAPABILITY_GAP

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

Current T-05 reports 35 recommendations, two changed CPU decisions, nine dispatches, and zero outcomes. Current T-04 reports 176 successful of 178 submitted requests, with capture-to-arbitration p95 of 1.924s against the configured 2s recommendation TTL; the check fails.

**Source**

Current T-04 and T-05; docs/abti-issues.md V889-04 history

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.8.8, V8.8.9

**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Recommendations rarely changed CPU decisions and no attributed outcomes were recorded. The evidence does not establish whether sparse influence is due to stale recommendations, arbitration, or attribution gaps.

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

### V10-02 — Tactical inference latency exceeds recommendation freshness target

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Affected games**

All four games

**Evidence**

T-04 fails: capture-to-arbitration p95 is 1.9235s against a 2.0s TTL; inference p95 is 2.3286s, with 176 successful requests of 178 submitted. T-05 shows only two changed CPU decisions and zero outcomes.

**Source**

Current T-04 and T-05

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.8.7, V8.8.8

**Target version**

V8.7

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Tactical recommendations take long enough to approach or exceed the configured freshness window, limiting usable influence; the evidence does not isolate queue, inference, or arbitration as the dominant cause.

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

### V10-05 — Macro compilation and acceptance are not demonstrated in this run

**Category**

CAPABILITY_GAP

**Severity**

low

**Functional areas**

F6, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Across episode writer metrics, macros were generated but none accepted; typed compilation succeeded for generated candidates, while compilation successes were zero. Rejection reasons include scene or episode invalidation, failed applicability, and expiry. F6-04 has insufficient evidence for specific rejection reasons.

**Source**

Current T-03 writer metrics and F6-04

**Roadmap milestone**

V4

**Candidate future roadmap associations**

V8.5, V10, V11

**Target version**

V4

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Candidates failed admission due to scene/episode validity, applicability, or expiry; the supplied evidence does not isolate a common defect or show that a usable macro opportunity existed.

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

No issues recorded.

## Required investigations

### V10-01 — Benchmark score is below compatible references

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

Current aggregate is 0.056507. It is lower by 0.007021 than the compatible V10.2 2B retry reference and by 0.119985 than the compatible short4 reference. Game regressions include Asteroid Capitalist (-0.088542), Blarglike (-0.110988), and Off Line (-0.280410) against the latter. The run is 60 seconds per game, not the standard 300-second benchmark.

**Source**

Current compatible references and regressions; benchmark run configuration

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V12

**Target version**

V10

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

The comparisons establish score regressions under matched 60-second conditions but do not establish their cause. The run also records four failed model requests, delayed strategic guidance, and zero active gameplay for Blarglike.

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

### V81-06 — Rejection cues do not produce verified target penalties

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots; prior evidence covers Cavebots

**Evidence**

Prior register evidence says rejection attribution and penalty behavior remain open pending a fresh cue onset. Current run reports no action rejections and does not provide new confirmation of the penalty-to-selection chain.

**Source**

docs/abti-issues.md V81-06 history; current per-game action_rejections

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.8.6

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; prior evidence identifies ambiguous or uncertain cue-to-dispatch attribution as a possible limiting factor.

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

### V10-03 — Model inference requests fail during gameplay

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

All four games

**Evidence**

R-06 reports four failed requests across the four episodes, 19 submitted and 15 completed, with no parse failures. The reported inference latency outlier check passes for completed requests.

**Source**

Current R-06 and M-05

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.7, V9

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Failure mode is not given in the supplied evidence; parsing is explicitly not implicated.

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

### V883-04 — Cavebots decision-boundary misses lack a confirmed cause

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots

**Evidence**

Prior register evidence records decision-boundary misses and a recognition/CPU-selection breakdown from an earlier run. Current R-04 reports zero missed decision boundaries; the earlier issue remains unresolved as a cause investigation, but this run does not reproduce it.

**Source**

docs/abti-issues.md V883-04 and V8.8.5 run follow-up; current R-04

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.8.5

**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Prior evidence attributed missed boundaries to recognition and CPU selection, but did not establish a single persistent cause. Current run has no missed boundaries.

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
