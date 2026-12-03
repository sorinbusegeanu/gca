# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (2), INVESTIGATION (3)

**Counts by severity**

high (3), medium (3)

**Counts by target version**

Unresolved (1), V8.1 (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Missing positive lifecycle confirmation and exhausted recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

All four games, especially Off Line for recovery exhaustion

**Evidence**

All four episodes scored, yet lifecycle telemetry reported zero confirmed active gameplay seconds and zero recognized signatures per game. Uncertainty covered 97.74% to 100% of each episode. Blarglike, Cavebots and Off Line recorded recovery attempts and ownership timeouts, with zero successful transitions. Off Line recorded one exhaustion and spent 0.19% of sampled time exhausted, compared with 97.46% in the historical run. R-09 and R-10 pass.

**Source**

Run 20261202_1850, per-episode model_responses.jsonl, observations.jsonl, screenshots, and trace.jsonl. Decision or dispatch anchors are Asteroid Capitalist line 434, Blarglike lines 11, 49 and 834, Cavebots lines 2927, 3898 and 3928, and Off Line lines 11, 24, 52, 92, 125 and 187. The two supplied V8.1b reference runs also used minimal coaching without visual findings. [Request routing](/home/zodrak/gca/harnesses/hybrid.py:3514) · [Response schema](/home/zodrak/gca/harnesses/hybrid.py:614) · [Finding ingestion](/home/zodrak/gca/harnesses/hybrid.py:4026) · [Recovery arbitration](/home/zodrak/gca/harnesses/hybrid.py:2193) · [Lifecycle verification](/home/zodrak/gca/harnesses/lifecycle.py:681) · [Roadmap](/home/zodrak/gca/docs/roadmap.md:228)

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

All 117 non-cancelled V8.1d responses used minimal_coaching and contained no visual_findings. Asteroid Capitalist observation 50 shows the ship and enemies, and the coach describes them, while the corresponding decision remains uncertain. In Blarglike, R dispatched at 0.412 s and the dungeon appeared, but the manager left title for uncertain. A later ArrowDown navigation macro was counted as recovery while the lifecycle state was uncertain. In Cavebots, a recovery click dismissed the Credits screen and returned to the title. The PLAY click at 88.277 s then opened the battlefield by 89.119 s, while the manager still reported uncertain. In Off Line, Space dispatched at 0.402 s and gameplay was visible by 0.610 s. I recomputed the runtime perceptual hash and found the same value, ff818181818181ff, on the title and on the live frames used for the two retries. Those retries dispatched at 1.802 s and 3.202 s. The manager reported recovery_exhausted at 4.226 s while the screenshot still showed the playfield.

**Cause assessment**

Positive evidence stops at the V8.1d coaching response boundary. The scheduler always selects minimal_coaching, whose strict schema has no lifecycle finding field. The parser only stages visual findings for full V8.1 coaching or a typed lifecycle_recovery response. The runtime calls lifecycle observation without explicit positive gameplay evidence, and OCR classification has no active case. The coach can describe gameplay or choose a working start action, but the lifecycle manager cannot use that description to confirm a fresh post-dispatch frame. Its recovery arbitration can also count an ordinary coaching macro as recovery when the uncertain context still matches. In Off Line, a title/playfield hash collision kept the public start fallback eligible until three confirmed dispatches exhausted the retry budget.

**Confidence**

High. The recorded response types, schema and parser routing establish where the evidence stops. Input timestamps and subsequent screenshots establish that some start and recovery inputs changed the screen without lifecycle confirmation. The Off Line hash collision was reproduced directly from the saved screenshots.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "V8.1d bypasses the structured evidence path required by the implemented V8.1 lifecycle capability, and Off Line demonstrates false exhaustion after visible gameplay entry. The authoritative roadmap explicitly assigns V81-05 to V8.1 and makes its acceptance a progression gate. This is a proposed classification only.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The trace does not establish why optional OCR produced no usable cue in the sampled frames or the visual effect of every individual recovery input. The run recorded a dirty source tree, so source-line references are to the inspected checkout. The saved request types, response payloads, screenshots and decision evidence independently corroborate the diagnosed paths.

**Proposed change**

Keep ordinary V8.1d coaching compact and reuse the typed lifecycle request for startup, post-dispatch verification and unresolved uncertainty, including uncertainty before any recovery attempt. Pass localized findings through the existing learner and require corroboration on a current frame before changing lifecycle state. For recovery success, that frame must follow the confirmed physical dispatch. Require a fresh, applicable visual cue before granting recovery ownership or retrying a start action. Use the startup hash only to help find candidate frames. Release ownership on confirmation or at the configured bound and leave CPU decisions available when evidence is inconclusive. Trace finding validation, learning, matching and transition outcomes against request, observation and dispatch IDs.

**Regression test**

Replay the saved intervals offline with stubbed typed responses and recorded dispatch and capture timestamps. Cover Asteroid Capitalist observation 50, Blarglike startup and the ArrowDown macro, Cavebots Credits to title to battlefield, and Off Line observations 0–34. Include a pre-dispatch active frame, a late response whose anchor fails to match the current frame, the Off Line hash collision, and an ambiguous frame with a legal CPU action. During this investigation I inspected the saved artifacts and recomputed hashes in memory. No gameplay ran and no files were modified.

**Acceptance criteria**

Every annotated active fixture enters active on the first eligible decision after validated evidence is available. Each replayed recovery with a confirmed dispatch and a corroborated post-dispatch active frame records exactly one successful transition and releases ownership on that decision. Cavebots returning to title remains an intermediate state. In the Off Line replay, the first Space press confirms gameplay with zero repeat Space dispatches before the title visibly returns and zero exhaustion in that interval. Ordinary navigation under uncertainty consumes zero recovery attempts. Unconfirmed recovery respects the configured retry and ownership bounds and returns control to CPU. An authorized follow-up standard benchmark must satisfy the V8.1 lifecycle acceptance criteria and pass ABTI E-01, E-02, R-09 and R-10.

### V81-06 — Recognized rejection cues do not yield penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

The historical Cavebots run logged three invalid-dig signatures and 538 decision-level rejection matches with zero penalties. The register records an implemented shared identity for click and click_hold. The current run recorded zero recognized signatures and zero action rejections, so F9-04 had zero eligible samples and E-03 lacked attribution evidence. The historical defect remains open pending a qualifying validation case.

**Source**

[Historical dispatch and onset trace](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:6750), [onset screenshot](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/observations/observation_001036.png), [shared action identity](/home/zodrak/gca/harnesses/lifecycle.py:901), [runtime penalty application](/home/zodrak/gca/harnesses/hybrid.py:1963), [V81-06 register](/home/zodrak/gca/docs/abti-issues.md:47), [roadmap acceptance](/home/zodrak/gca/docs/roadmap.md:233).

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3, V8.6

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

Yes. In the saved Cavebots replay, frame 1035 had no rejection banner, frame 1036 showed “Error: can't dig here,” and frame 1037 retained the cue without triggering a second onset. Two templates learned from earlier frames identified one eligible execution, eef212c913ea4e56a35ce9098f728449. Its left-button click_hold at (800, 630) was dispatched 158 ms before frame 1036's capture start. The replay assigned a penalty of 0.8 only to the matching candidate in region 25:35. CPU selection switched to the alternative. A different target, a right click at the same target, and a keyboard action received zero rejection penalty.

**Cause assessment**

The documented historical mismatch was between the learned click hint and the dispatched click_hold. The current implementation canonicalizes both to the same button and target identity for dispatch attribution and candidate penalties. The historical decision at frame 1036 also logged no recognized signature despite the visible banner. The replay recognized it using templates from earlier frames. The full explanation for the historical zero penalties remains open.

**Confidence**

High for the offline replay result and the shared-identity correction. The runtime assigned 0.95 attribution confidence to the unique dispatch. The evidence does not establish how much the historical identity mismatch contributed to the aggregate absence of penalties.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap explicitly assigns visible rejection attribution and target-only selection changes to V8.1 and names V81-06 as a progression blocker. The replay satisfies the offline criterion. Benchmark confirmation remains outstanding, so this proposal retains the existing classification and blocker.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The current run and both supplied reference runs contained no recognized visual signatures or attributed rejections in their Cavebots traces. The positive replay used historical screenshots and dispatch timestamps with the current recognition, attribution, and CPU selection components. It confirms the requested replay behavior while leaving live benchmark behavior and the remaining historical causes unresolved.

**Proposed change**

Retain the implemented click and click_hold canonicalization in both attribution and penalty lookup. Require a fresh cue and a unique compatible physical dispatch, then scope the penalty to the matched scene, button, and target region. The passing replay supports the existing correction.

**Regression test**

Three targeted tests passed with pytest capture and caching disabled. The saved-frame replay rebuilt visual memory from frames 393 and 653, replayed frames 1035–1037 with recorded dispatch timestamps, and compared CPU selection with and without the penalty. An additional in-memory check verified the exact penalty map against the different-target, different-button, keyboard, and different-scene controls. No files were modified and no gameplay was run. [Replay test](/home/zodrak/gca/tests/test_v81_lifecycle.py:307).

**Acceptance criteria**

Offline acceptance passed with one onset, one attributed physical execution, exactly one candidate penalized by 0.8, a switch to the unpenalized alternative, zero penalties for unrelated controls, no repeated onset on the persistent frame, and an empty penalty map after the 30-second expiry. For progression, the roadmap also requires benchmark validation. A qualifying benchmark case must show a fresh cue, its unique dispatch, a target-only penalty, and a changed selection when that target would otherwise win.

### V81-01 — Coaching duration omission

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line (historical)

**Evidence**

Seven historical responses omitted trial_duration_s. The register records an implemented fix that defaults omission to null and uses the explorer's configured duration. Run 20261202_1850 provides no payload-level evidence of recurrence or of the saved-payload acceptance check. The historical Off Line inference timeout was a separate event.

**Source**

[Historical ABTI evidence](/home/zodrak/gca/abti/20261201_2155/improvements.md:19), [saved payloads](/home/zodrak/gca/tests/fixtures/v81_missing_trial_duration.json), [normalization](/home/zodrak/gca/harnesses/hybrid.py:478), [duration validation](/home/zodrak/gca/harnesses/hybrid.py:376), [explorer fallback](/home/zodrak/gca/harnesses/cpu/adaptive_explorer.py:363), [roadmap](/home/zodrak/gca/docs/roadmap.md:316).

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

complete

**Confirmed evidence**

Yes. All 7 original responses from run 20261201_2155 matched the saved fixtures and retained coaching through the current V8.1 proposal handler. The explorer used the configured duration at all three adaptive levels, passing 21/21 checks at 0.2, 0.4, and 0.8 seconds. All 11 malformed values tested were rejected with `trial_duration_s must be null, 0.2, 0.4, or 0.8`.

**Cause assessment**

The historical validator rejected the entire coaching response when `trial_duration_s` was absent. The current V8.1 handler fills the omitted field with null before validation, and the explorer keeps the configured duration for the selected action's adaptive level.

**Confidence**

High. The offline replay used the exact archived responses, the original request candidate lists, and the run's saved explorer configuration.

**Updated classification proposal**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F5", "F9"], "justification": "The historical omission discarded whole coaching responses. The roadmap explicitly associates V81-01 with V8.1, and the register records it as nonblocking. The implemented correction passed offline acceptance.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The replay verified proposal construction and explorer trial selection. Benchmark-time verification remains pending.

**Proposed change**

Retain the implemented fix. Keep the V8.1 duration field optional, normalize omission to null, resolve null using the explorer's configured adaptive duration, and reject supplied invalid values with a diagnostic naming the field.

**Regression test**

Replayed the seven archived responses in memory with a stubbed model backend and fed the resulting guidance to the CPU explorer. Tested invalid numbers, booleans, a numeric string, containers, NaN, and infinities. The targeted schema and parser regression test also passed.

**Acceptance criteria**

Offline acceptance met. Coaching retained in 7/7 responses, configured duration selected in 21/21 explorer checks, and the field-specific diagnostic returned in 11/11 malformed-value checks.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision boundary overruns, including the Cavebots startup capture

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots and Asteroid Capitalist in the supplied event examples

**Evidence**

R-04 reports 102 missed boundaries across the run. R-01 flags one Cavebots capture sample near the startup miss, at about 1.30 s and 1.40 s of gameplay respectively. Cavebots also has later miss clusters. Historically, Cavebots missed 64 boundaries, including five after a 1.099712 s startup capture, and Asteroid Capitalist missed one. V81-04 is an alias for the historical startup evidence.

**Source**

[Cavebots startup trace](/home/zodrak/gca/data/experiments/V8.1d/20261202_1850/episodes/20261202_1850_r01_cavebots/trace.jsonl:5), [Cavebots unresolved example](/home/zodrak/gca/data/experiments/V8.1d/20261202_1850/episodes/20261202_1850_r01_cavebots/trace.jsonl:4098), [Asteroid Capitalist trace](/home/zodrak/gca/data/experiments/V8.1d/20261202_1850/episodes/20261202_1850_r01_asteroid_capitalist/trace.jsonl:858), [startup screenshot](/home/zodrak/gca/data/experiments/V8.1d/20261202_1850/episodes/20261202_1850_r01_cavebots/screenshots/observation_000000.png), [historical startup trace](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:9), [scheduler](/home/zodrak/gca/gca/gga_benchmark.py:1257), [dispatch grid wait](/home/zodrak/gca/gca/gga_benchmark.py:1673), [capture implementation](/home/zodrak/gca/env/browser_manager.py:165), [R-04 attribution](/home/zodrak/gca/tools/abti/scheduling.py:73), [issue register](/home/zodrak/gca/docs/abti-issues.md:23), [roadmap](/home/zodrak/gca/docs/roadmap.md:316).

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

Run 20261202_1850 recorded 102 skipped 200 ms boundaries in 98 events. Matching each recorded deadline to the adjacent observations gives 93 overlaps with measured work, one overlap with the broader decision-record interval, and eight skips without a measured blocking span.

Cavebots startup accounts for five skips. Event 489c1b9e0a1f450094bce85768c74ba6 was emitted at 1.400 s and reports ticks 2–6, due at 0.4, 0.6, 0.8, 1.0, and 1.2 s. All five deadlines fell within observation :0's capture call, from 121046.617802 to 121047.719494 on the monotonic clock. The call took 1.101692 s and the subsequent episode screenshot persistence took 0.417 ms. Both adjacent screenshots show the Cavebots main menu. The two supplied reference runs each show the same five startup skips, as does historical event 22ce91f4f6b24054804ac1df53825c72.

The following numbers are observation ID suffixes on the miss events. Each identifies one skipped deadline except startup :1, which identifies five. Cavebots visual recognition covered 68 skips at :440, :441, :449, :454, :468, :602, :603, :608, :611, :905, :924, :928, :929, :944, :947, :1036, :1038, :1044, :1049, :1050, :1052, :1056, :1060, :1061, :1069, :1073, :1076, :1080, :1082, :1084, :1085, :1095, :1096, :1097, :1101, :1102, :1104, :1105, :1109, :1111, :1112, :1115, :1116, :1118, :1119, :1121, :1122, :1126, :1128, :1129, :1139, :1141, :1142, :1144, :1149, :1185, :1243, :1244, :1245, :1246, :1248, :1252, :1278, :1281, :1303, :1317, :1329, and :1353. Hybrid arbitration covered Cavebots :649, :783, :849, :1137, and :1198, and Asteroid Capitalist :104, :126, and :433. The measured runtime decision interval covered Cavebots :438, :600, :939, :952, :1037, :1046, :1079, :1088, :1103, :1154, :1183, and :1237. R-04 also labels Cavebots :1265 as decision overlap, but the runtime decision returned 0.073 ms before tick 1358 and the broader agent.decision timestamp extended 0.052 ms past it. The trace localizes that skip to the post-decision transition without identifying the exact operation.

The eight R-04 unresolved skips are Cavebots :457 (tick 468), :1035 (1064), :1043 (1076), :1077 (1122), :1106 (1166), :1148 (1226), :1162 (1243), and :1251 (1342). The measured decision returned 0.159–0.844 ms before each deadline, and the next capture loop started 200.444–214.089 ms after it. For seven of the eight, the agent.decision record was emitted after the deadline. At :1148 it was emitted 0.020 ms before the deadline. The records time individual input events, but lack a blocking span for the scheduler handoff.

**Cause assessment**

The benchmark serializes screenshot acquisition with the decision loop, so the first Cavebots capture prevented the loop from servicing five deadlines. For the later attributed skips, recognition, arbitration, or the enclosing runtime decision was still in progress when the next deadline arrived. The loop then waits for a strictly future boundary before dispatch. That behavior also fits the nine skips near decision return, including :1265. The traces omit when the grid wait was entered and which target it chose, so the precise work that consumed the remaining slack is unresolved.

**Confidence**

High for the startup capture and the 88 later measured overlaps. Moderate that the post-decision path reached the grid wait too late for the nine near-deadline cases. The exact operation in those cases and the slow operation inside the startup capture call remain unconfirmed.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The authoritative roadmap explicitly retains V81-02 under V8.1, and the register associates it with F7. The saved traces confirm a recurring startup overrun and later cadence losses, with nine exact post-decision attributions pending. This is a classification proposal.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The screenshots identify the scene at startup. The trace cannot distinguish browser capture time from the other work inside the screenshotter, and it lacks the timestamps needed to assign the nine post-decision skips to exact operations. No gameplay was run or files modified.

**Proposed change**

Emit one attribution record per skipped deadline with the previous observation ID, absolute deadline, and measured span or explicit unresolved reason. Use runtime.decision_timing for decision return and label the subsequent interval separately. Record monotonic start and end times for decision logging, awaited input release or cancellation, and grid wait entry and wake-up, including the grid target chosen. Break the first capture into CDP session setup, browser capture, decoding and normalization, and file writing. Use those timings to identify which startup work can be moved before the gameplay clock and where the steady-state loop needs more deadline slack.

**Regression test**

Read-only replay of the saved trace intervals reproduced the 102 skips and the R-04 phase labels. For the proposed correction, add fake-clock regression cases for five deadlines inside the first capture, decisions returning just before and just after a deadline, and a span with missing timing. Check the scheduled target and attribution for each deadline.

**Acceptance criteria**

On replay, account for all 102 saved deadlines exactly once, preserving the five startup ticks and explicitly identifying all nine post-decision cases whose exact operation remains unresolved. In newly instrumented traces, every skipped deadline must carry a measured span or a specific reason it remains unresolved. Claim a speedup only after a matched 300-second, seed-67, headless benchmark shows fewer skipped boundaries in the phase the correction targets. For the startup correction, the measurable target is zero Cavebots skips during the first capture, down from five.

### V81-03 — Score regressions across compatible references

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots and Off Line in the current run; Asteroid Capitalist and Cavebots historically

**Evidence**

Run 20261202_1850 scored 0.130574 with 4/4 coverage. Against the compatible V8.1b benchmark reference, the aggregate fell by 0.038382, with Cavebots down 0.141667 and Off Line down 0.014085 in normalized score. Asteroid Capitalist was unchanged. Against the compatible V8.1b-control reference, the aggregate rose by 0.026866 and all four games improved. The register records earlier Asteroid Capitalist and Cavebots regressions against V8.0-corrected.

**Source**

docs/abti-issues.md, V81-03; run 20261202_1850, compatible references and per-game regressions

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

Unresolved. The observed score change depends on the reference, and the supplied evidence does not attribute either current per-game decline to a specific behavior or defect.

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

### V81-07 — Cavebots inference warning at episode shutdown

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Cavebots

**Evidence**

R-06 cites five Cavebots events clustered at 300.3109–300.3111 s in a 300 s episode. The check covers inference failures, unexpected cancellations and parsing failures. The run reports zero decision timeouts and execution errors, and R-07 passes request and proposal reconciliation.

**Source**

Run 20261202_1850, R-05 through R-07 and the Cavebots episode trace references in R-06

**Roadmap milestone**

Unresolved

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

Unresolved. The timing is consistent with episode-end cleanup. The supplied check summary lacks the event subtypes and terminal reasons needed to establish the cause.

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
