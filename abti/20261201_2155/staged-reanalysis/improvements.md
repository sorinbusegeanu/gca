# Improvements

## Priorities

See classified issues and individual investigation records.

**Counts by category**

CAPABILITY_GAP (1), DEFECT (2), INVESTIGATION (5)

**Counts by severity**

high (3), medium (5)

**Counts by target version**

Unclassified (3), V8.1 (5)

## Current-version corrections

### V81-01 — Omitted trial duration invalidated coaching responses

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

Run 20261201_2155 recorded seven parsing failures when responses omitted trial_duration_s. The register marks the correction implemented. Offline replay of all seven saved payloads retained coaching and used the configured explorer duration. Malformed duration values and unrelated missing fields still failed validation. The recorded benchmark predates this replay validation.

**Source**

docs/abti-issues.md, V81-01. docs/experiments/V8.1.md, Targeted corrections after run 2155. Run 20261201_2155, R-06.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

The benchmark-time response contract rejected an omitted trial duration. The current contract treats omission as null and uses the explorer's configured duration.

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

### V81-05 — Missing positive lifecycle confirmation and exhausted recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games, especially Off Line

**Evidence**

Run 20261201_2155 reported zero confirmed active gameplay across all four games despite 4,078 completed actions and 4/4 scoring coverage. Asteroid Capitalist and Cavebots were uncertain for 100% of sampled time. Blarglike was uncertain for 72.59% and in recovery exhaustion for 15.36%. Off Line was in recovery exhaustion for 97.46% despite recognized title signatures and 14 Space key-downs. Historical run 20261201_2119 showed 13 qualifying action starvation or lifecycle ownership intervals across all four games. Run 2155 passed both checks after the ownership correction.

**Source**

Run 20261201_2155, E-01, E-02, R-09, R-10 and per-game lifecycle metrics. docs/abti-issues.md, V81-05. docs/experiments/V8.1.md, Action starvation correction and Targeted corrections after run 2155.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.2 reusable visual algorithms may improve recognition beyond learned regions. The registered progression gate remains V8.1 lifecycle validation.

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

In run 2119, retained lifecycle ownership suppressed ordinary gameplay when current evidence could no longer justify it. In run 2155, the parser missed eight active findings that used aliases and omitted the optional action, and three Off Line Space dispatches were counted as failures before their evidence arrived. Offline replays verified fixes for those cases. End-to-end active confirmation and the reason Off Line failed to reach a verified transition remain unresolved.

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

### V81-06 — Recognized rejection cues did not produce penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Run 20261201_2155 learned three invalid-dig signatures and logged 538 decision-level matches, with zero recorded penalties. Those matches can include persistent cues. F9-04 had zero eligible penalty samples, and E-03 lacked sufficient attribution outcome evidence. Offline replay applied penalties to matched targets on recorded training observations. Suppression after a fresh cue onset beyond those windows remains unverified.

**Source**

[Physical dispatch](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:6750), [frame 1035](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/screenshots/observation_001035.png), [frame 1036](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/screenshots/observation_001036.png), [F9-04](/home/zodrak/gca/abti/20261201_2155/staged-reanalysis/trace-analysis.md:141), [E-03](/home/zodrak/gca/abti/20261201_2155/staged-reanalysis/trace-analysis.md:177), [dispatch selection](/home/zodrak/gca/harnesses/lifecycle.py:303), [runtime penalty application](/home/zodrak/gca/harnesses/hybrid.py:1468).

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Cavebots run 20261201_2155 logged three learned invalid-dig signatures and 538 rejection matches across 528 decisions. It recorded zero action rejections or applied penalties. F9-04 had zero eligible samples, and E-03 had zero recorded cue onsets. Frames 652 and 653 both show the same fading error. Frames 1035 and 1036 show a clear transition from no visible error to “Error: can't dig here.” The only matching left mousedown in the preceding two seconds was a click_hold at (800, 630), 158 ms before capture start. The two rejection templates available at that point missed the cue in an OCR-free replay. The third template was learned afterward from frame 1036 itself.

**Cause assessment**

The historical click hint and physical click_hold dispatch had different action identities. The current shared identity fixes that mismatch. A separate recognition gap remains in the clearest fresh-onset window. Frames 1188 and 1189 also show that a newly recognized match can occur while an older notice remains visible. The current selector can choose the newest of multiple eligible executions at the same target, so a unique target identity alone does not establish a unique causal dispatch.

**Confidence**

High for the identity mismatch, the visible fresh cue at frame 1036, and the OCR-free recognition miss with the templates available at capture time. The contribution of each failure mode to the historical zero remains undetermined.

**Updated classification proposal**

V81-06 remains a high-severity Cavebots defect at V8.1. The identity correction has offline component validation. End-to-end target suppression remains under investigation and continues to block progression.

**Remaining uncertainties**

The saved run does not establish whether chronological recognition, attribution and candidate selection work together on a fresh cue outside the training frames. The focused replay supplied empty OCR text, so it leaves the OCR path unverified.



**Proposed change**

Keep the shared click identity. Detect the onset from the current and preceding observations, and use the learned hint to filter same-scene physical dispatches for that onset. Apply the scene- and target-scoped penalty only when one execution is supported. Record an explicit unattributed reason for missing or ambiguous dispatch evidence, including repeated executions at the same target. Make the penalty available before the first eligible CPU selection after attribution.

**Regression test**

Two existing offline regressions passed. In a read-only replay of the recorded dispatches, supplying the later frame-1036 finding resolved execution eef212c913ea4e56a35ce9098f728449 at 0.95 and returned a 0.8 penalty only for the intended target. Recognition with the earlier templates returned no match. No files were changed and no gameplay ran. [Offline regressions](/home/zodrak/gca/tests/test_v81_lifecycle.py:844)

**Acceptance criteria**

Replay at least one visually verified fresh onset outside the learning frames, in chronological order, through recognition, attribution and CPU selection. Require exactly one onset and one attribution to the supported physical execution. At the first eligible selection, require a 0.8 penalty only for the same-scene left-click target and a different selected action when the target wins the identical-state no-penalty baseline by less than 0.8. Require zero penalties for other targets, buttons or scenes, zero additional attributions on persistence-only frames, zero attributions for ambiguous dispatches, and expiry after 30 seconds.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Missed decision boundaries

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist

**Evidence**

R-04 recorded 65 misses on the 200 ms grid, 64 in Cavebots and one in Asteroid Capitalist. The 1.099712 s Cavebots startup capture flagged by R-01 accounts for five misses and is the V81-04 alias. Historical reconstruction places 58 more Cavebots misses and the Asteroid Capitalist miss in preceding decision spans. One Cavebots miss falls outside measured spans. Run 2155 recorded zero decision timeouts.

**Source**

Run 2155 R-01 and R-04, [Cavebots startup capture](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:5), [Cavebots unresolved boundary](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:1380), [Asteroid Capitalist boundary](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_asteroid_capitalist/trace.jsonl:4920), [capture implementation](/home/zodrak/gca/env/browser_manager.py:165), [decision timing event](/home/zodrak/gca/gca/gga_benchmark.py:1491), [R-04 attribution](/home/zodrak/gca/tools/abti/scheduling.py:16) and the supplied reference runs 1814 and 1927.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

Run 2155 recorded 65 misses on the 200 ms grid and zero decision timeouts. In Cavebots, the 1.099712 s first capture covered five deadlines from 0.4 through 1.2 s. Another 58 deadlines overlapped the preceding decision. At 45.400 s, the recorded decision span ended 0.151 ms before the deadline, leaving one miss unresolved. The Asteroid Capitalist deadline at 163.200 s fell inside the 163.136693–163.213351 s decision span after a 134.913 ms capture. In Cavebots, the median capture and decision latencies preceding the 59 steady-state misses were 132.263 ms and 61.981 ms. The corresponding medians for other steady-state decisions were 105.698 ms and 58.425 ms. The saved screenshots show the Cavebots title screen at startup, an in-game dig rejection near the unresolved tick, and active play near the Asteroid Capitalist miss. The screenshots establish scene context. Under the same 300 s, seed 67, headless, GPT-6-Luna medium and 200 ms settings, the Cavebots/Asteroid Capitalist counts were 8/0 in run 1814, 12/0 in run 1927 and 64/1 in run 2155. All three Cavebots episodes recorded five startup misses.

**Cause assessment**

The first Cavebots capture occupied the serial observation path across five deadlines. For 59 other deadlines across the two games, the preceding decision was still in progress after capture had used part of the same scheduling interval. The saved traces lack timings for individual decision phases. A separate reporting gap exists in the current implementation. R-04 ignores the explicit runtime.decision_timing event and drops the enclosing agent.decision span whenever named subphases are present. A deadline between named subphases can therefore be reported as unresolved even when the enclosing decision is measured.

**Confidence**

High for the startup overrun, the reconstructed phase overlaps and the current reporting gap. Low for the slow operation within the cold capture and for attribution to CPU assessment, visual recognition, arbitration or other runtime work during the steady-state misses.

**Updated classification proposal**

V81-02 remains INVESTIGATION / medium, F7, investigating and non-blocking. V81-04 remains the alias for the confirmed Cavebots startup overrun.

**Remaining uncertainties**

The three supplied runs predate the phase instrumentation. They cannot resolve the historical decision work or validate a post-correction speedup. The 45.400 s Cavebots deadline remains outside the recorded spans.

**Proposed change**

Join runtime.decision_timing and the named hybrid spans by episode and observation. Prefer a named phase at each skipped deadline and fall back to the enclosing measured decision span when no named phase covers it. Record the skipped tick, its monotonic deadline and any unresolved gap explicitly. For the startup alias, time CDP session creation, the screenshot request, PNG normalization and file persistence separately. Test moving one-time CDP initialization before episode timing if it accounts for the cold delay. Use the measured steady-state spans to choose a runtime optimization.

**Regression test**

Recomputed the counts and phase overlaps from the saved traces. An in-memory check reproduced unresolved attribution for both a standalone runtime.decision_timing span and a deadline between named hybrid subphases inside a measured decision. A regression test should expect the decision fallback for both cases and verify named-phase precedence and explicit unresolved output. No files were modified and no gameplay was run.

**Acceptance criteria**

Account for all 65 historical deadlines individually, preserving five startup overlaps, 59 decision overlaps and one explicit unresolved result. In a future matched instrumented comparison, demonstrate fewer than five Cavebots startup misses and fewer than 59 Cavebots steady-state misses, with at most one Asteroid Capitalist miss and zero decision timeouts. Show that the measured phase targeted by the correction also improves. Keep the 200 ms grid and benchmark configuration fixed.

### V81-03 — Score regressions in Asteroid Capitalist and Cavebots

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

Run 20261201_2155 scored 0.086359 with 4/4 coverage, down 0.038369 from V8.0-corrected and 0.063701 from V8.0. Against V8.0-corrected, Asteroid Capitalist fell from 640 to 300 raw and Cavebots from 223 to 165. Both games also declined against V8.0. Blarglike improved against both references, and Off Line matched V8.0-corrected.

**Source**

Run 20261201_2155, controlled comparisons and regressions. docs/abti-issues.md, V81-03. docs/experiments/V8.1.md, Corrected benchmark run 20261201_2155.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The compatible comparisons establish where scores fell. Run 2155 passed action starvation and lifecycle ownership checks, and the supplied evidence does not isolate which behavioral changes account for the declines.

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

### V81-07 — Off Line background inference timeout

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5

**Affected games**

Off Line

**Evidence**

The register and experiment record identify one Off Line strategic request timeout separately from the seven coaching parse failures. M-05 flagged an Off Line inference latency outlier associated with event 73a41ee762a54bcea9ca46caa790dd3b. The benchmark completed with zero gameplay decision timeouts and zero execution errors.

**Source**

Run 20261201_2155, R-06 and M-05. docs/abti-issues.md, V81-01 note. docs/experiments/V8.1.md, Corrected benchmark run 20261201_2155. Proposed issue ID.

**Roadmap milestone**



**Candidate future roadmap associations**

V7 strategic coaching and event-driven reflection

**Target version**



**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The supplied summaries establish the timeout and the latency outlier. They do not identify the phase that exceeded its limit or confirm both checks refer to the same request.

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

### V81-08 — Strategic proposal freshness could not be verified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Game attribution unavailable in the supplied check summary

**Evidence**

F5-03 verified zero of 44 eligible proposals and reported insufficient evidence. R-07 passed request and proposal lifecycle reconciliation. The benchmark configured a 30 s strategic guidance age cap and a 1 s immediate-action age cap.

**Source**

Run 20261201_2155, F5-03, R-07 and benchmark configuration. Proposed issue ID.

**Roadmap milestone**



**Candidate future roadmap associations**

V3 asynchronous VLM integration and action arbitration, V7 strategic coaching and event-driven reflection

**Target version**



**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved evidence gap. The supplied check summary does not identify which freshness inputs were unavailable or unusable. No stale acceptance was demonstrated.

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

### V81-09 — Primary objective initialization exceeded the latency threshold

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F1

**Affected games**

Game attribution unavailable in the supplied check summary

**Evidence**

F1-01 confirmed a nonempty committed primary objective in every episode. E-04 warned on time to first commitment against a 60 s threshold. The supplied summary gives no affected episodes or individual commitment times.

**Source**

Run 20261201_2155, F1-01 and E-04. docs/roadmap.md, V8.0 structured objective understanding. Proposed issue ID.

**Roadmap milestone**

V8.0

**Candidate future roadmap associations**

V7 strategic request scheduling, if request timing explains the delay

**Target version**



**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The evidence establishes eventual objective commitment and a latency warning. It does not locate the delay in request scheduling, inference, response validation, or commitment.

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
