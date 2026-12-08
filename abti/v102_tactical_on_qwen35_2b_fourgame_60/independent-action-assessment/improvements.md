# Improvements

**Counts by category**

CAPABILITY_GAP (2), DEFECT (4), INVESTIGATION (2)

**Counts by severity**

high (6), medium (2)

**Counts by target version**

Unresolved (8)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V887-04 — Strategic objective and guidance initialization is too slow or incomplete

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Asteroid Capitalist; Cavebots

**Evidence**

E-05 reports a validated-objective delay of 13.54 seconds for Asteroid Capitalist and no validated objective or actionable guidance for Cavebots. The previous register entry V887-04 documents late initialization across games; this run adds incomplete Cavebots initialization but is too incomplete to establish a new general timing pattern.

**Source**

Read-only inspection of the two relevant V10.2 episode traces, their opening screenshots, objective request/validation handling in harnesses/hybrid.py, and docs/roadmap.md V8.8.7 entry. No gameplay or files were modified.

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Asteroid Capitalist episode, the provisional objective was available before the first decision and objective understanding was routed at 0.4s. The model response arrived after 13.49s; a validated objective was committed at 13.54s and actionable guidance at 13.54s, meeting the supplied 2s/15s/20s targets. The opening screenshot shows the Play menu, and the response uses its visible state and public instructions. In Cavebots, a provisional objective and objective request were recorded at 0.4s, but the request was cancelled when the agent process exited at 5.31s. Its opening screenshot shows an active game scene with the Core and status indicators. The trace therefore cannot establish whether initialization would have completed within a full episode. The request was routed promptly; the observed Cavebots failure is cancellation, not a recorded validation failure.

**Cause assessment**

Not confirmed for complete episodes. For the observed Cavebots episode, strategic initialization remained incomplete because the agent process exited while the objective-understanding request was still pending. The evidence does not establish why the process exited or whether the pending request would have met the timing targets. Asteroid Capitalist provides a successful within-target example, not evidence of a general timing defect.

**Confidence**

High for the recorded Asteroid Capitalist timings and Cavebots request cancellation; low for the issue-wide question because Cavebots did not complete a full episode.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F5"], "justification": "The authoritative roadmap assigns strategic objective initialization and guidance management to V8.8.7 and defines the relevant E-05 timing targets. The current evidence confirms one successful episode but does not answer the complete-episode question for Cavebots; leave the target version unresolved until full-episode confirmation.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The supplied artifact lacks results.json and has no evaluator-scored complete-episode record for Cavebots. Its trace ends with expected agent-process-exit cancellation at 5.31s; the cause and whether this was intended truncation are not established. This investigation proposes a classification only and does not update the persistent issue register.

**Proposed change**

Retain this as unresolved pending complete-episode evidence. First determine why the Cavebots agent process exited at 5.31s; then, in an authorized complete episode, verify pending objective requests are allowed to finish or are retried after transient inference failure. Preserve the current early objective routing and distinguish endpoint unavailability from objective validation failure in diagnosis.

**Regression test**

No tests or gameplay were run, as requested. Relevant trace checks: Asteroid Capitalist request 97eb58d7a7e74e898786aacf63f758e9 completed and committed at 13.54s; Cavebots request ceb675a235d347bc99ea2dbe909201f4 was cancelled at 5.31s on process exit. The complete-episode timing question remains untested.

**Acceptance criteria**

In complete episodes for both games, record a provisional objective before the first decision, route objective reasoning within 2s of the first informative observation, commit a validated objective within 15s, and provide actionable guidance within 20s. Require usable, provenance-valid objective and guidance outputs, and report cancellation or inference failure separately. Demonstrate the criteria across repeated episodes rather than relying on one Asteroid Capitalist success.

### V889-03 — Discovered objective indicators receive no measurements or rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

All four configured games; no objective indicator evidence was recorded

**Evidence**

The supplied run has zero V82 indicator discoveries, measurements, reward events, attributed rewards, learning updates, or offline alignment pairs. This is consistent with the previously observed V889-03 issue, but the incomplete run does not establish a renewed runtime failure or its cause.

**Source**

Issue register V889-03; supplied checks V82-01–V82-10 and missing evidence list

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2, V8.8.9

**Target version**

Unresolved

**Blocks progression**

True

**Investigation status**

timed_out

**Confirmed evidence**

Unavailable

**Cause assessment**

Previously observed issue: indicator measurements and reward attribution were not reaching the learning path. This run cannot determine whether that cause persists because the benchmark is incomplete and indicator discovery evidence is absent.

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

### NEW-01 — Tactical Qwen server fails during startup, leaving no tactical recommendations

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

All configured games; trace reports failed requests in Asteroid Capitalist and Cavebots

**Evidence**

Tactical server exited during startup (2); configured tactical model was not operational. T-04 reports 0/2 successful requests; T-05 records zero recommendations or decision influence. The server log and failed-request events are cited in the supplied evidence.

**Source**

Supplied V10.2 run configuration and checks T-04, T-05, R-06

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The evidence confirms startup failure but does not identify why the server exited.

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

### NEW-02 — Strategic guidance has no observed attributed progress

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F5, F8

**Affected games**

Asteroid Capitalist; Cavebots objective validation and actionable guidance were also incomplete

**Evidence**

E-06 found 0/83 applicable guidance events followed by attributed progress; associations were temporal only and no causal claim is supported. E-05 recorded no validated objective or actionable guidance for Cavebots. F1-01 reports a missing committed primary objective in Cavebots.

**Source**

Supplied checks E-05, E-06, F1-01

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7, V8.2

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The run does not establish whether guidance quality, objective initialization, reward measurement, attribution, or other factors explain the lack of observed progress.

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

### NEW-03 — Cavebots lifecycle remains uncertain during gameplay

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Cavebots

**Evidence**

E-01 reports 3.4/4.2 seconds (81%) uncertain or unknown lifecycle state; only 0.8 seconds were active. No action rejections were recorded.

**Source**

Supplied check E-01 and per-game lifecycle evidence

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.1, V8.8.3

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established by this run.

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

### NEW-04 — The benchmark is incomplete and required result artifacts are missing

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

All four configured games

**Evidence**

The run is marked missing, has zero episodes and no scores, B-02 reports 0/4 coverage, B-03 cannot validate the aggregate, and T-06 reports missing results.json. The reported trace contains activity for Asteroid Capitalist and Cavebots, but no completed/scored episodes.

**Source**

Supplied run status, checks B-02, B-03 and T-06

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V10, V9

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The evidence does not identify why gameplay stopped or the results artifact was not produced.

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

### NEW-05 — Inference requests failed during gameplay

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist; Cavebots

**Evidence**

R-06 reports 2 failed requests among 4 submitted, with 2 completed and no response parse failures. M-05 reports two completed latency samples (median 12.68 seconds) and no outliers; the evidence does not identify the failed-request cause.

**Source**

Supplied checks R-06 and M-05

**Roadmap milestone**

V3

**Candidate future roadmap associations**

V3, V8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. Failed requests are reported, but their cause is not given.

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

### NEW-06 — Tactical effect cannot be assessed because no recommendations succeeded

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8

**Affected games**

Asteroid Capitalist; Cavebots

**Evidence**

T-05 reports zero recommendations, dispatches, or outcomes; T-04 reports zero successful tactical requests. This gives no evidence about whether recommendations influence choices or outcomes when available.

**Source**

Supplied checks T-04 and T-05

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V8.7

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Assessment is blocked by the absence of successful tactical recommendations; underlying startup cause is unresolved.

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
