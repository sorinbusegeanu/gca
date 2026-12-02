# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (2), INVESTIGATION (5)

**Counts by severity**

high (3), medium (5)

**Counts by target version**

Unresolved (3), V8.1 (5)

## Current-version corrections

### V81-05 — Missing positive lifecycle confirmation and exhausted recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Run 20261201_2155 recorded zero confirmed active gameplay time despite observed gameplay. Asteroid Capitalist and Cavebots were classified as uncertain throughout. Blarglike was uncertain for 72.59% of sampled time and exhausted recovery twice. Off Line spent 97.46% of sampled time in recovery exhaustion with no verified transition. Earlier run 20261201_2119 showed lifecycle-owned starvation across all four games. The corrected run completed 4,078 actions and passed R-09 and R-10, while positive confirmation and recovery remained open. Offline replay verified three previously miscounted Off Line Space dispatches. Lifecycle validation is an explicit V8.1 progression gate before V8.2.

**Source**

Run 20261201_2155 Off Line trace lines 3927–3959 and screenshots 000761–000768. CPU fallback examples are Asteroid Capitalist trace lines 869–871, Cavebots lines 114–119, and Blarglike lines 39–41. [Off Line trace](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_off_line/trace.jsonl:3927) · [Lifecycle verification](/home/zodrak/gca/harnesses/lifecycle.py:695) · [Expired-guidance handling](/home/zodrak/gca/harnesses/hybrid.py:1530) · [V8.1 acceptance](/home/zodrak/gca/docs/roadmap.md:228)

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

The saved standard benchmark 20261201_2155 confirms that ordinary CPU decisions continued under uncertainty. Asteroid Capitalist step 142, Cavebots step 15, and Blarglike step 5 each show an uncertain state, no lifecycle owner, and a subsequent physical CPU input. The run logged zero confirmed active gameplay across all four games. Off Line’s public prompt at observation 761 says “press space to start.” The recovery macro dispatched Space at 152.602 s. Observation 762 began just before that dispatch and still shows the title. Observations 763–768 show the live playfield, with the visible counter rising from 1 to 7. The harness still reported title and selected another Space at step 768. The game made the transition within about 200 ms of the dispatch, but the benchmark recorded zero successful Off Line lifecycle transitions.

**Cause assessment**

The historical parser rejected eight saved Asteroid Capitalist and Cavebots findings that used active-gameplay aliases and omitted the optional action. The historical harness also dropped valid visual findings when their associated guidance expired. Current code addresses both paths. In Off Line’s inspected recovery window, the title signature matched observations 761–762 and disappeared on the live frames. No positive active signature matched, so the lifecycle manager retained title during bounded verification. Replaying the recorded macro and frames with current code and the saved title signature confirmed the dispatch and yielded zero transitions. Adding a manually annotated active exemplar from earlier observation 2 yielded one `title->active` transition at observation 763 and released lifecycle ownership. The previously documented dispatch-correlation fix addresses a separate accounting defect.

**Confidence**

High for the historical parser and guidance-expiry defects, CPU fallback in the sampled intervals, and the missing positive visual confirmation in the inspected Off Line recovery. End-to-end confidence remains limited because the replay supplied the active exemplar manually.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The authoritative roadmap explicitly makes positive lifecycle confirmation and bounded, verified recovery V8.1 acceptance criteria for progression to V8.2. The saved run demonstrates CPU fallback and a visible Off Line recovery, while automatic lifecycle confirmation remains open. This classification is a proposal for V81-05.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The archived benchmark predates the targeted corrections. The in-memory replay used a manually annotated Off Line exemplar and a fixed scene ID. Automatic cue discovery, matching across live scene changes, and benchmark-level acceptance remain unverified.

**Proposed change**

Pair the public recovery control and title cue with a positive visual cue for the destination gameplay screen. For Off Line, use the live playfield with the track and player as the replay example. Match the cue on a current screenshot captured after the correlated Space dispatch, then mark active and release lifecycle ownership before considering a retry. If the verification window ends without a positive match, require fresh applicable recovery-screen evidence before another Space press and let ordinary CPU decisions proceed while uncertain.

**Regression test**

Read-only, in-memory replay verified eight saved active findings and the saved Off Line title finding with its Space action. A separate chronological replay of Off Line observations 761–768 verified the recorded macro dispatch with zero transitions using the saved title signature alone and one transition at 0.200 s using the earlier, manually annotated active exemplar. Add a regression for those frames, a pre-dispatch capture, and an unchanged title sequence. Use a later authorized standard benchmark and ABTI to verify automatic recognition and recovery.

**Acceptance criteria**

On the standard four-game, 300-second, seed-67 headless benchmark, record positive active time with current-frame cue references in each game that visibly enters play. Record zero lifecycle suppressions caused solely by uncertainty and retain R-09 and R-10 passes. For Off Line, record at least one visible public Space cue, a correlated physical dispatch, and a positive post-dispatch `title->active` transition within the configured 1 s verification window. Release ownership on the confirming frame, issue no further lifecycle Space while play is confirmed, and keep recovery within the configured three-attempt bound. Require E-01 and E-02 to pass.

### V81-06 — Recognized Cavebots rejection cues did not yield penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Run 20261201_2155 learned three invalid-dig signatures and logged 538 decision-level matches with zero recorded penalties. F9-04 had no eligible samples and E-03 had insufficient attribution evidence. Chronological replay of observations 1035–1037 identified a fresh cue onset, linked it to the held click, excluded a later ArrowRight input, and changed the next eligible CPU selection through a target-specific penalty. Cross-scene recognition and sustained suppression remain unverified. Rejection-effectiveness validation is an explicit V8.1 progression gate before V8.2. V8.3 and V8.6 explicitly depend on V8.1 input attribution or rejection evidence.

**Source**

docs/abti-issues.md#v81-06, docs/roadmap.md V8.1 acceptance and V8.2, V8.3 and V8.6 dependencies, docs/experiments/V8.1.md, run 20261201_2155 checks F9-04 and E-03 and Cavebots event 2fb153f41f2f4f55b5e818dff2ede419

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The learned action hint used click while Cavebots dispatched click_hold. The correction gives both the same rejection identity. Replay also demonstrates a displaced cue match and causal dispatch selection. The full historical absence of penalties may have additional causes.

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

### V81-01 — Omitted coaching duration caused response rejection

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

Seven saved responses from run 20261201_2155 omitted trial_duration_s. The current parser retains coaching in all seven replays, uses the configured explorer trial duration, and still rejects malformed durations and unrelated missing fields. The register records the correction as implemented, with benchmark verification pending. The separate Off Line inference timeout is tracked in V81-07.

**Source**

docs/abti-issues.md#v81-01, docs/experiments/V8.1.md, run 20261201_2155 check R-06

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

The historical parser rejected otherwise-valid coaching when trial_duration_s was omitted. The current contract accepts omission as null.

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

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Missed decision boundaries, including the V81-04 startup capture outlier

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist

**Evidence**

Cavebots missed 64 decision boundaries and Asteroid Capitalist missed one. Replay attributed five Cavebots misses to the 1.099712 s startup screenshot capture. Another 59 misses overlapped decision spans, comprising 58 in Cavebots and one in Asteroid Capitalist. One Cavebots miss remains unattributed. New phase timing instrumentation has offline validation. A reduction in missed boundaries remains unverified.

**Source**

Previously established: Run 2155 R-01 and R-04, [Cavebots startup capture](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:5), [Cavebots unresolved boundary](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:1380), [Asteroid Capitalist boundary](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_asteroid_capitalist/trace.jsonl:4920), [capture implementation](/home/zodrak/gca/env/browser_manager.py:165), [decision timing event](/home/zodrak/gca/gca/gga_benchmark.py:1491), [R-04 attribution](/home/zodrak/gca/tools/abti/scheduling.py:16) and the supplied reference runs 1814 and 1927.

Latest investigation: [Cavebots startup](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:5), [Cavebots unresolved deadline](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:1380), [Asteroid Capitalist deadline](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_asteroid_capitalist/trace.jsonl:4918), [runtime phase timestamps](/home/zodrak/gca/gca/gga_benchmark.py:1368), [hybrid subphase spans](/home/zodrak/gca/harnesses/hybrid.py:2290), [R-04 attribution](/home/zodrak/gca/tools/abti/scheduling.py:70), [capture implementation](/home/zodrak/gca/env/browser_manager.py:165), and [roadmap disposition](/home/zodrak/gca/docs/roadmap.md:316).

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

Previously established: Run 2155 recorded 65 misses on the 200 ms grid and zero decision timeouts. In Cavebots, the 1.099712 s first capture covered five deadlines from 0.4 through 1.2 s. Another 58 deadlines overlapped the preceding decision. At 45.400 s, the recorded decision span ended 0.151 ms before the deadline, leaving one miss unresolved. The Asteroid Capitalist deadline at 163.200 s fell inside the 163.136693–163.213351 s decision span after a 134.913 ms capture. In Cavebots, the median capture and decision latencies preceding the 59 steady-state misses were 132.263 ms and 61.981 ms. The corresponding medians for other steady-state decisions were 105.698 ms and 58.425 ms. The saved screenshots show the Cavebots title screen at startup, an in-game dig rejection near the unresolved tick, and active play near the Asteroid Capitalist miss. The screenshots establish scene context. Under the same 300 s, seed 67, headless, GPT-6-Luna medium and 200 ms settings, the Cavebots/Asteroid Capitalist counts were 8/0 in run 1814, 12/0 in run 1927 and 64/1 in run 2155. All three Cavebots episodes recorded five startup misses.

Latest investigation: No saved instrumented gameplay run was found. Replaying run 2155 on the reconstructed 200 ms grid accounts for all 65 misses. Cavebots' 1.099712 s first capture covered five deadlines from 0.400 through 1.200 s. Its preceding decision spanned 58 other deadlines. The 45.400 s deadline remains unattributed because the measured decision ended 0.151 ms earlier and no other measured span covered it. Asteroid Capitalist's 163.200 s deadline fell within the 163.136693–163.213351 s decision span. The adjacent screenshots show the Cavebots title screen at startup, a dig rejection near 45.400 s, and active Asteroid Capitalist play. They establish scene context only. The closest comparison, V8.1 run 2119, had identical recorded benchmark settings and different source provenance. Cavebots went from 46 to 64 misses and Asteroid Capitalist from 2 to 1, for an increase from 48 to 65 across the two games. The supplied V8.0 runs recorded 8/0 and 12/0 misses respectively. All four Cavebots episodes had five startup misses.

**Cause assessment**

Previously established: The first Cavebots capture occupied the serial observation path across five deadlines. For 59 other deadlines across the two games, the preceding decision was still in progress after capture had used part of the same scheduling interval. The saved traces lack timings for individual decision phases. A separate reporting gap exists in the current implementation. R-04 ignores the explicit runtime.decision_timing event and drops the enclosing agent.decision span whenever named subphases are present. A deadline between named subphases can therefore be reported as unresolved even when the enclosing decision is measured.

Latest investigation: The first Cavebots capture occupied the serial observation path across five deadlines. For 59 other deadlines, the preceding decision was still running after screenshot capture had consumed part of the same scheduling interval. Historical decision phase durations lack absolute start and end times, so replay cannot identify the overlapping subphase. The current implementation emits CPU, recognition, and hybrid arbitration spans, and R-04 now falls back to the enclosing runtime.decision_timing span. R-04 still groups results by gap event and omits individual tick and deadline records. It also leaves existing boundary-wait and pre-capture timestamps out of attribution.

**Confidence**

Previously established: High for the startup overrun, the reconstructed phase overlaps and the current reporting gap. Low for the slow operation within the cold capture and for attribution to CPU assessment, visual recognition, arbitration or other runtime work during the steady-state misses.

Latest investigation: High for the historical capture and decision overlaps, the unattributed 45.400 s deadline, and the saved comparison counts. The operation responsible for the cold capture delay and the decision work responsible for the steady-state misses remain unconfirmed.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The authoritative V8.1 roadmap explicitly retains V81-02 under investigation and identifies other issues as the progression blockers. The cadence misses are confirmed, while attribution to specific decision subphases and evidence of a reduction are still pending. V81-04 remains the startup evidence alias. This is a proposal only.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

Previously established: The three supplied runs predate the phase instrumentation. They cannot resolve the historical decision work or validate a post-correction speedup. The 45.400 s Cavebots deadline remains outside the recorded spans.

Latest investigation: The saved runs predate absolute phase instrumentation, so per-boundary attribution in an instrumented gameplay run and a post-correction reduction remain unverified. The 45.400 s Cavebots deadline still has no measured phase covering it.

**Proposed change**

Previously established: Join runtime.decision_timing and the named hybrid spans by episode and observation. Prefer a named phase at each skipped deadline and fall back to the enclosing measured decision span when no named phase covers it. Record the skipped tick, its monotonic deadline and any unresolved gap explicitly. For the startup alias, time CDP session creation, the screenshot request, PNG normalization and file persistence separately. Test moving one-time CDP initialization before episode timing if it accounts for the cold delay. Use the measured steady-state spans to choose a runtime optimization.

Latest investigation: Have R-04 emit one record per skipped tick with its monotonic deadline, clock source, adjacent observation IDs, overlapping measured spans, and explicit unresolved status when no span covers it. Use the recorded boundary-wait and pre-capture spans where available, and retain the enclosing decision fallback. For the startup alias, time CDP session creation, the screenshot request, PNG decode and normalization, and persistence separately. If CDP session creation accounts for the delay, initialize it before the episode clock starts. Use a saved instrumented baseline to identify the steady-state phase to optimize.

**Regression test**

Previously established: Recomputed the counts and phase overlaps from the saved traces. An in-memory check reproduced unresolved attribution for both a standalone runtime.decision_timing span and a deadline between named hybrid subphases inside a measured decision. A regression test should expect the decision fallback for both cases and verify named-phase precedence and explicit unresolved output. No files were modified and no gameplay was run.

Latest investigation: Replayed the four saved runs in memory and inspected the three screenshots tied to the cited intervals. All six focused scheduling tests passed, including the standalone decision timing and between-subphase fallback cases. No gameplay ran and no files were modified.

**Acceptance criteria**

Previously established: Account for all 65 historical deadlines individually, preserving five startup overlaps, 59 decision overlaps and one explicit unresolved result. In a future matched instrumented comparison, demonstrate fewer than five Cavebots startup misses and fewer than 59 Cavebots steady-state misses, with at most one Asteroid Capitalist miss and zero decision timeouts. Show that the measured phase targeted by the correction also improves. Keep the 200 ms grid and benchmark configuration fixed.

Latest investigation: Historical replay must emit 65 individual records with five startup capture overlaps, 59 enclosing decision overlaps, and one explicit unresolved result. An offline fixture should verify named-phase precedence, decision fallback, boundary-wait attribution, and explicit unresolved output across a multi-tick gap. For a speedup claim, require a matched instrumented before-and-after comparison with the 200 ms cadence, 300 s duration, seed 67, headless mode, and model profile fixed. Show fewer Cavebots misses in the phase targeted, fewer total misses across the two games, no increase in Asteroid Capitalist misses, zero decision timeouts, and a reduction in the targeted phase's measured latency.

**Investigation History**

```json
[
  {
    "fingerprint": null,
    "recorded_at": "2026-12-02T11:17:23Z",
    "result": {
      "status": "incomplete",
      "confirmed_evidence": "Run 2155 recorded 65 misses on the 200 ms grid and zero decision timeouts. In Cavebots, the 1.099712 s first capture covered five deadlines from 0.4 through 1.2 s. Another 58 deadlines overlapped the preceding decision. At 45.400 s, the recorded decision span ended 0.151 ms before the deadline, leaving one miss unresolved. The Asteroid Capitalist deadline at 163.200 s fell inside the 163.136693–163.213351 s decision span after a 134.913 ms capture. In Cavebots, the median capture and decision latencies preceding the 59 steady-state misses were 132.263 ms and 61.981 ms. The corresponding medians for other steady-state decisions were 105.698 ms and 58.425 ms. The saved screenshots show the Cavebots title screen at startup, an in-game dig rejection near the unresolved tick, and active play near the Asteroid Capitalist miss. The screenshots establish scene context. Under the same 300 s, seed 67, headless, GPT-6-Luna medium and 200 ms settings, the Cavebots/Asteroid Capitalist counts were 8/0 in run 1814, 12/0 in run 1927 and 64/1 in run 2155. All three Cavebots episodes recorded five startup misses.",
      "root_cause": "The first Cavebots capture occupied the serial observation path across five deadlines. For 59 other deadlines across the two games, the preceding decision was still in progress after capture had used part of the same scheduling interval. The saved traces lack timings for individual decision phases. A separate reporting gap exists in the current implementation. R-04 ignores the explicit runtime.decision_timing event and drops the enclosing agent.decision span whenever named subphases are present. A deadline between named subphases can therefore be reported as unresolved even when the enclosing decision is measured.",
      "confidence": "High for the startup overrun, the reconstructed phase overlaps and the current reporting gap. Low for the slow operation within the cold capture and for attribution to CPU assessment, visual recognition, arbitration or other runtime work during the steady-state misses.",
      "source": "Run 2155 R-01 and R-04, [Cavebots startup capture](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:5), [Cavebots unresolved boundary](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:1380), [Asteroid Capitalist boundary](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_asteroid_capitalist/trace.jsonl:4920), [capture implementation](/home/zodrak/gca/env/browser_manager.py:165), [decision timing event](/home/zodrak/gca/gca/gga_benchmark.py:1491), [R-04 attribution](/home/zodrak/gca/tools/abti/scheduling.py:16) and the supplied reference runs 1814 and 1927.",
      "correction": "Join runtime.decision_timing and the named hybrid spans by episode and observation. Prefer a named phase at each skipped deadline and fall back to the enclosing measured decision span when no named phase covers it. Record the skipped tick, its monotonic deadline and any unresolved gap explicitly. For the startup alias, time CDP session creation, the screenshot request, PNG normalization and file persistence separately. Test moving one-time CDP initialization before episode timing if it accounts for the cold delay. Use the measured steady-state spans to choose a runtime optimization.",
      "test": "Recomputed the counts and phase overlaps from the saved traces. An in-memory check reproduced unresolved attribution for both a standalone runtime.decision_timing span and a deadline between named hybrid subphases inside a measured decision. A regression test should expect the decision fallback for both cases and verify named-phase precedence and explicit unresolved output. No files were modified and no gameplay was run.",
      "acceptance": "Account for all 65 historical deadlines individually, preserving five startup overlaps, 59 decision overlaps and one explicit unresolved result. In a future matched instrumented comparison, demonstrate fewer than five Cavebots startup misses and fewer than 59 Cavebots steady-state misses, with at most one Asteroid Capitalist miss and zero decision timeouts. Show that the measured phase targeted by the correction also improves. Keep the 200 ms grid and benchmark configuration fixed.",
      "updated_classification": "V81-02 remains INVESTIGATION / medium, F7, investigating and non-blocking. V81-04 remains the alias for the confirmed Cavebots startup overrun.",
      "uncertainties": "The three supplied runs predate the phase instrumentation. They cannot resolve the historical decision work or validate a post-correction speedup. The 45.400 s Cavebots deadline remains outside the recorded spans."
    }
  }
]
```

### V81-03 — Asteroid Capitalist and Cavebots score regressions

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

Run 20261201_2155 completed with 4/4 scoring coverage and scored 0.086359, down 0.038369 from the compatible V8.0-corrected reference run and 0.063701 from the compatible V8.0 reference run. Asteroid Capitalist fell from 640 to 300 against both references. Cavebots fell from 223 and 286, respectively, to 165. The run passed the action-starvation and lifecycle-ownership checks.

**Source**

docs/abti-issues.md#v81-03, docs/experiments/V8.1.md, run 20261201_2155 controlled comparisons with runs 20261201_1927 and 20261201_1814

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

Unresolved. The compatible runs establish the score differences. The supplied comparisons do not isolate a causal contribution from any specific harness change.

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

### V81-07 — Off Line background strategic inference timeout

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5

**Affected games**

Off Line

**Evidence**

The V8.1 experiment documents one Off Line background inference timeout separate from the seven coaching parse failures. M-05 flagged an Off Line inference latency outlier. The benchmark completed with zero gameplay decision timeouts and zero execution errors.

**Source**

docs/abti-issues.md#v81-01, docs/experiments/V8.1.md, run 20261201_2155 checks R-06 and M-05 and Off Line event 73a41ee762a54bcea9ca46caa790dd3b

**Roadmap milestone**

Unresolved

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

Unresolved. The supplied evidence identifies a background request timeout. It leaves the source of the delay and its effect on strategic intervention unverified.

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

### V81-08 — Proposal freshness could not be verified

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Run-wide check. Per-game distribution was unavailable.

**Evidence**

F5-03 verified zero of 44 eligible proposals and established zero violations. Request and proposal lifecycle reconciliation passed. The separately documented stale-guidance visual-finding defect is covered by V81-05.

**Source**

Run 20261201_2155 checks F5-03 and R-07, docs/experiments/V8.1.md

**Roadmap milestone**

Unresolved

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

Unresolved. The supplied check summary does not identify which telemetry or correlation data prevented verification.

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

### V81-09 — First objective commitment exceeded the latency threshold

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F1, F5

**Affected games**

At least one of the four practice games. The supplied check does not name the affected episodes.

**Evidence**

E-04 warned on the 60 s threshold for first committed objective. F1-01 verified that all four episodes eventually committed a nonempty primary objective. The evidence package gives no per-episode commit times or downstream impact. V8.5 explicitly measures initialization latency.

**Source**

Run 20261201_2155 checks E-04 and F1-01, docs/roadmap.md V8.5 scope and acceptance

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.5

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The supplied evidence cannot distinguish delays in inference, objective validation, or commitment.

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
