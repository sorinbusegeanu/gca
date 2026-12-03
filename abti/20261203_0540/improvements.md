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

### V81-05 — Missing positive lifecycle confirmation and unconfirmed recovery

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, and Off Line

**Evidence**

All four episodes scored, yet lifecycle telemetry recorded zero confirmed active gameplay, zero recognized signatures, and zero successful recovery transitions. Uncertainty occupied 95.06% to 100% of each episode. Off Line recorded one recovery exhaustion and spent 2.74% of sampled time in that state, compared with 97.46% in historical run 20261201_2155. E-02 reports a warning with a stated threshold of 25%, which the supplied per-game durations do not explain.

**Source**

Run 20261203_0540 episode `screenshots`, `model_responses.jsonl` and `trace.jsonl`, plus [deterministic-evidence.json](/home/zodrak/gca/data/experiments/V8.1b-control-run2/20261203_0540/abti/deterministic-evidence.json). [Hybrid request routing](/home/zodrak/gca/harnesses/hybrid.py:3514), [response handling](/home/zodrak/gca/harnesses/hybrid.py:4026), [lifecycle caller](/home/zodrak/gca/harnesses/hybrid.py:2070), [state selection](/home/zodrak/gca/harnesses/lifecycle.py:695), [E-02 predicate](/home/zodrak/gca/tools/abti/checks.py:404), [sampled duration](/home/zodrak/gca/tools/abti/runtime_evidence.py:46), [V8.1 acceptance](/home/zodrak/gca/docs/roadmap.md:228).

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

In run 20261203_0540, screenshots show active play in Asteroid Capitalist observation 101 (20.500 s), Blarglike 152 (30.680 s), Cavebots 141 (31.529 s), and Off Line 21 (4.425 s). The completed model responses describe the visible gameplay in `situation`. The first decision after each response still recorded `uncertain` or, for Off Line, `recovery_exhausted`. Off Line shows the failure after confirmed dispatch. Space was sent at 0.403 s, observation 7 already shows live play with score 7, and the lifecycle manager still reported `title` and retried Space. It entered exhaustion at observation 21 while the frame showed live play at score 24. A later recovery macro sent Space at 29.203 s, and observation 149 shows live play again while the trace records `uncertain` and releases ownership through the watchdog. E-02 warned on recovery-program success: 0/7 for Asteroid Capitalist, 0/13 for Blarglike, and 0/12 for Cavebots. Its rule warns below 20% success with at least three confirmed recovery-program attempts. Off Line triggered neither branch. It had 0/2 program successes and 8.2022 exhausted seconds from 4.4251 to 12.6273 s, divided by 299.5881 sampled lifecycle seconds, or 2.74%. The report displays only the separate 25% duration threshold and omits affected games because the check passes no occurrences to the result builder.

**Cause assessment**

The failure is at the handoff from model recognition to lifecycle input. V8.1b always schedules `minimal_coaching`, including during startup and recovery. Its response schema carries visual observations as prose in `situation`, and response handling validates `visual_findings` only for full V8.1 coaching or a typed `lifecycle_recovery` request. Consequently, the descriptions in this run cannot seed active signatures. The hybrid caller also leaves `positive_gameplay_evidence` at its default false, and the OCR classifier has no active-state rule. With no qualifying active input, dispatch verification holds the prior state during the grace period and can fall back to uncertainty or exhaust retries. The manager already has an active transition path for qualifying current-frame evidence.

**Confidence**

High. The saved screenshots, completed responses and trace decisions identify the missing handoff in scored play and after confirmed input. Applying the implementation's E-02 predicate to the persisted rows reproduces the three triggering games exactly.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The benchmarked response mode bypasses typed lifecycle evidence needed by an implemented V8.1 capability. The authoritative roadmap explicitly makes V81-05 closure a progression gate and assigns visual lifecycle confirmation and bounded recovery to V8.1. This classification is a proposal.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

Recognition coverage and confirmation latency after the proposed correction remain unvalidated across full episodes. The investigation verified the failure on saved frames and traces. No gameplay was run and no files or register entries were changed.

**Proposed change**

Route bounded lifecycle inspection requests from V8.1b during startup, unresolved play and post-dispatch verification. Validate screenshot-localized lifecycle findings, learn them from the source frame, and require a qualifying match on the current frame before applying the state. For recovery credit, link that fresh active match to its confirmed preceding dispatch. Keep ordinary CPU selection available during uncertainty outside bounded recovery ownership. Have E-02 report the triggering branch and affected game with its numerator, denominator and threshold.

**Regression test**

Replay the cited screenshots and dispatch records offline through the hybrid request, response, recognition and lifecycle path. Cover visible active play, Off Line title to gameplay, a persistent title, an ambiguous frame and a stale pre-dispatch active frame. Exercise E-02 on the saved rows and separate fixtures at, below and above the duration and success thresholds. This investigation used saved artifacts, code inspection and the persisted-row predicate check.

**Acceptance criteria**

All four active replay cases record `active` at the first decision with qualifying current-frame evidence. The Off Line recovery replay records exactly one dispatch-linked success and schedules zero repeat start inputs after confirmation. Persistent title, ambiguous and stale-frame cases record zero false active transitions, retries stay within the configured bound, and unowned uncertainty permits CPU actions. E-02 identifies Asteroid Capitalist, Blarglike and Cavebots as success-rate triggers on the original rows, identifies no duration trigger, and exposes both threshold rules and their denominators.

### V81-06 — Recognized rejection cues did not yield penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Historical run 20261201_2155 recorded three learned invalid-dig signatures and 538 decision-level rejection matches without a penalty. The current run recorded zero recognized signatures and zero action rejections across all four games. F9-04 had zero eligible samples, and E-03 had insufficient evidence. The attribution correction remains unverified by this run.

**Source**

Historical Cavebots trace sequences 3432 and 5100 for the learned templates, 6750 for mousedown, and 6751, 6760 and 6770 for screenshot captures 1035–1037. Current implementation in harnesses/lifecycle.py at select_causal_dispatch and RejectionFeedback, and harnesses/hybrid.py at cue attribution and pre-selection penalty application. Saved replay in tests/test_v81_lifecycle.py at line 307. Milestone and blocker status in docs/roadmap.md at lines 228–233.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

Yes, in read-only replay. In Cavebots run 20261201_2155, screenshot 1035 has no warning, 1036 shows “Error: can't dig here,” and 1037 still shows it. With templates learned before that interval, the current matcher detected one fresh onset at frame 1036. It attributed the cue to execution eef212c913ea4e56a35ce9098f728449, the unique matching left-button click_hold at (800, 630), dispatched 158 ms before capture started. The normalized click candidate at (0.50, 0.70) received a 0.8 penalty. A left click at another target, a right click at the same target, and a movement action received zero rejection penalty. In the paired CPU selection test, the penalty changed selection from the target to the alternative.

**Cause assessment**

The click versus click_hold identity mismatch is causal for this replay. Removing only their shared identity yielded zero matching dispatches with the same screenshots, hints and dispatch records. The current code normalizes both to the same button and target-region identity for attribution and candidate penalties. The historical trace itself recorded zero signature matches at the replayed onset, so the historical recognition failure at that frame remains a separate unresolved factor.

**Confidence**

High for the saved-frame replay and the specific effect of identity normalization. The evidence is insufficient to explain all 538 historical decision-level matches or confirm the correction in the current benchmark.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap explicitly assigns rejection attribution and matching-action selection to V8.1 and retains V81-06 as a progression blocker pending ABTI and benchmark validation. V8.3 builds on that capability as a follow-on.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

Run 20261203_0540 had zero eligible cues, so it cannot confirm runtime acceptance. The replay used historical screenshots and recorded inputs with the current recognizer, attribution code and CPU selector. It establishes the requested conditional behavior for this saved onset.

**Proposed change**

Retain the implemented shared click and click_hold identity for both dispatch matching and penalty lookup. Bind each fresh cue to one eligible physical execution and scope the resulting penalty to the same scene, button and target region. The hybrid path supplies the penalty at the next eligible CPU selection.

**Regression test**

Six focused offline tests passed, covering saved-frame recognition and selection, dispatch ambiguity, and coordinate normalization. An additional in-memory replay verified the exact penalty map for the target and three unrelated controls, confirmed expiry, and showed that removing the identity alias eliminates the dispatch match.

**Acceptance criteria**

A saved cue-free, onset and persistence sequence must produce one onset and one attribution to the uniquely supported dispatch within the two-second window. The first cue must yield exactly 0.8 for the matching candidate and zero for every unrelated control, change the paired CPU selection away from the target, add no penalty on persistence, and expire after 30 seconds. Competing matching executions must yield zero attribution and zero penalty. Offline acceptance passed. Roadmap closure still requires a benchmark with at least one eligible cue, verified dispatch attribution in E-03 and F9-04, and a penalty trace showing the expected selection effect.

### V81-01 — Coaching duration omission

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, and Off Line in the historical register

**Evidence**

Historical run 20261201_2155 recorded seven replies without trial_duration_s and a separate Off Line request timeout. The register marks the contract correction implemented. The current evidence identifies no response with that omission and provides no replay results for the seven historical payloads.

**Source**

Issue register V81-01. Run 20261203_0540, response configuration and R-06.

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

The historical response contract did not handle omitted trial_duration_s. The recorded correction defaults omission to null and uses the explorer's configured trial duration.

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

### V81-02 — Missed decision boundaries and capture timing

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist and Cavebots in the supplied event examples. R-04 reports a suite-wide total.

**Evidence**

R-04 counted 98 missed boundaries. R-01 flagged one Cavebots capture sample at episode time 1.3064 s as invalid or over 0.500 s. A missed boundary followed at about 1.4008 s. The historical register links five missed Cavebots boundaries to a 1.099712 s initial capture and tracks that startup evidence under the V81-04 alias. Current decision latency, observation-to-action latency, and action starvation checks passed.

**Source**

Run 20261203_0540 raw traces, matched by recorded deadline and adjacent observation ID. Cavebots startup uses observation event 8908d07757a245bd8635c540fc546c5c and gap event 56246852b11e44b2baf6fd1d6d2e684e. Historical startup uses event 22ce91f4f6b24054804ac1df53825c72 and the two supplied reference traces. [Cavebots trace](/home/zodrak/gca/data/experiments/V8.1b-control-run2/20261203_0540/episodes/20261203_0540_r01_cavebots/trace.jsonl:5) · [Asteroid Capitalist trace](/home/zodrak/gca/data/experiments/V8.1b-control-run2/20261203_0540/episodes/20261203_0540_r01_asteroid_capitalist/trace.jsonl) · [Cavebots startup screenshot](/home/zodrak/gca/data/experiments/V8.1b-control-run2/20261203_0540/episodes/20261203_0540_r01_cavebots/screenshots/observation_000000.png) · [Historical gap](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:9) · [ABTI timing attribution](/home/zodrak/gca/tools/abti/scheduling.py:59) · [Decision loop](/home/zodrak/gca/gca/gga_benchmark.py:1609) · [Browser capture](/home/zodrak/gca/env/browser_manager.py:165) · [Roadmap](/home/zodrak/gca/docs/roadmap.md:316)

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

The raw traces contain 94 gap records covering 98 skipped boundaries. Timing spans account for 91 skips, and seven remain unattributed to a blocking operation. The lists use skipped tick indices on the recorded 200 ms grid. Multiply a tick by 0.2 s for its episode deadline.

Asteroid Capitalist, 9 skips. Recognition covered tick 232. Hybrid arbitration covered 480, 683, 813, 901, 1189, 1257. The enclosing decision timing covered 235, 456.

Cavebots, 89 skips. Startup capture covered ticks 2–6. CPU assessment and selection covered 131. Recognition covered 133, 137, 139, 141, 144, 146, 149, 151, 153, 160, 171, 175, 181, 183, 185, 187, 189, 191, 195, 202, 205, 208, 210, 214, 217, 222, 224, 226, 228, 286, 291, 312, 321, 325, 331, 349, 388, 399, 412, 428, 491, 642, 727, 1196, 1233, 1250, 1274, 1316, 1333, 1382, 1385, 1394, 1413, 1458, 1460. Hybrid arbitration covered 197, 212, 233, 289, 356, 386, 415, 489, 536, 588, 694, 744, 809, 1207, 1248, 1331, 1431. The enclosing decision timing covered 645, 749, 1338, 1433. Unattributed ticks were 162, 318, 405, 746, 1216, 1222, 1404, at Cavebots trace lines 1318, 2460, 3174, 6230, 10196, 10244, 11783 respectively. Blarglike and Off Line recorded no skips.

Cavebots startup was a valid 1.105382 s R-01 sample above the 0.500 s threshold. The capture call ran from episode time 0.201049 to 1.306031 s and crossed all five deadlines from 0.400 to 1.200 s. Archive persistence added 0.399 ms. The first decision completed at 1.354486 s, and the gap record at 1.400786 s reports five skips. The first two saved frames are byte-identical and show the title menu. The same five startup skips recur in both supplied reference runs and in the V81-04 alias run, which logged a 1.099712 s first capture.

**Cause assessment**

The benchmark waits for the first browser capture before making a decision, so the long Cavebots capture call directly accounts for five skips. For the other 86 attributed skips, the deadline fell inside measured recognition, hybrid arbitration, CPU assessment and selection, or the enclosing decision span. For each of the seven unresolved Cavebots ticks, the standalone decision ended 0.188–0.773 ms before the deadline, the agent.decision event was stamped 0.053–0.661 ms after it, and the next capture began 200.327–201.586 ms after it. The runtime waits for the next grid boundary after processing the decision, which explains the one-period rollover. The recorded interval does not isolate the operation that consumed the remaining time. Action execution overlapped six of the seven deadlines, but those timestamps alone do not establish that the actions blocked the decision loop.

**Confidence**

High for the 98-boundary accounting, the five startup capture misses, and the recorded phase overlaps. High that the seven remaining deadlines crossed the interval between decision completion and decision-event emission. The individual blocking operations and the browser capture subphase responsible for the startup delay remain unconfirmed.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The authoritative roadmap explicitly associates V81-02 with V8.1 and keeps it under investigation. The traces confirm a recurring cadence issue, with seven skips still lacking an operation-level attribution. The roadmap identifies V81-05 and V81-06 as the V8.1 progression blockers.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The trace records the whole browser capture call but lacks its internal timing breakdown. The seven post-decision gaps lack spans that identify the blocking operation. No timing improvement was measured. This read-only classification proposal did not change the persistent register.

**Proposed change**

Add monotonic spans for CDP session creation, the screenshot request, image processing and the initial write. Also record the post-decision spans for validation, trace serialization and writing, input handoff, and the grid wait request and wake-up. Include the selected target deadline and the timing record ID for each attributed skip. Then shorten or move the measured blocking work off the cadence path where feasible, while preserving input ownership, the 200 ms grid, and the episode clock.

**Regression test**

Read-only trace replay reproduced 94 records and 98 skips, with 91 timing attributions and seven explicit unresolved results. For the correction, use a fake clock to test a startup capture spanning five deadlines and a decision that returns just before a deadline but finishes post-decision work just after it. Include concurrent action execution that overlaps without blocking, and verify that a missing timing span produces an explicit unresolved result.

**Acceptance criteria**

Every skipped deadline in a trace has exactly one accounting entry with its timing record or an explicit unresolved outcome. The offline tests identify the injected blocking operations and reconcile their counts to R-04. Before claiming a speedup, demonstrate fewer misses for the targeted phase under the same benchmark protocol. For a startup correction, show fewer than the five Cavebots startup misses observed in the control, and report capture-through-persistence latency against the 0.500 s R-01 threshold.

### V81-03 — Game score regressions against compatible references

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots and Off Line in the current run. Asteroid Capitalist and Cavebots in the historical register.

**Evidence**

Run 20261203_0540 scored 0.143992 with 4/4 coverage, down 0.024964 against reference V8.1b and up 0.047935 against reference V8.1f. Against V8.1b, Cavebots fell by 0.036667 and Off Line by 0.072983. Against V8.1f, Cavebots improved and Off Line tied. Asteroid Capitalist improved against both current references. The register preserves historical regressions for Asteroid Capitalist and Cavebots against V8.0-corrected.

**Source**

Run 20261203_0540, V8.1b 20261202_1214, V8.1b-control 20261202_1817, and V8.1f 20261202_2001 run configs and the two games' trace.jsonl files. Cavebots current trace sequences 80–101, 703–719, and 1099–1129 and screenshots 000008, 000019, 000054, 000119, and 000124. V8.1b Cavebots sequences 80–104 and screenshots 000008–000011. Off Line current sequences 134–159, 6944–6953, and 11145–11312 and V8.1b sequences 134–200, 6719–6976, and 10831–11384. Off Line screenshots 000021–000027, 000799, 001310, and 001337 in the two runs corroborate play versus start-screen state. The evaluator reads and retains sampled best scores in [gga_benchmark.py](/home/zodrak/gca/gca/gga_benchmark.py:203). Lifecycle action selection and macro applicability are implemented in [lifecycle.py](/home/zodrak/gca/harnesses/lifecycle.py:715) and [hybrid.py](/home/zodrak/gca/harnesses/hybrid.py:2254). The issue association is recorded in [roadmap.md](/home/zodrak/gca/docs/roadmap.md:316).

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

Cavebots — The matched title-screen interval starts with the same CPU Play click at about 3.02 s in both runs. V8.1b was in battle by the 3.323 s evaluator sample. The current run stayed on the menu, opened the settings panel, returned to the title after an OK macro at 16.63 s, and entered battle after a Play macro at 25.63 s. Its first active evaluator sample was at 26.435 s. Both battles then stayed active through the last sample and accrued about one point per second. At roughly 170 seconds of battle age both had 170 points. The 23.112 s startup difference accounts for the sampled best-score gap of 273 versus 296. The earlier V8.1b control entered battle by 3.321 s, so the long menu stall did not recur there. V8.1f also stayed on the menu after the early CPU click, but entered battle by 7.372 s after a Play macro. V8.1f and its earlier V8.1b control both later lost their first battle around 193 s of episode time, a different outcome from the current comparison.

Off Line — The sampled best-score gap of 57 points accrued in three windows. At 4.4–6.1 s the current CPU dispatched Down+Right while V8.1b held Down. The current attempt returned to the start screen at 25 while V8.1b reached 30, opening a 5-point gap. At 155.4–162.4 s V8.1b restarted with Space and raised its best from 30 to 39, adding 9 points to the gap. The current run also dispatched Space at 161.60 s but gained no new best. At 253.2–267.7 s V8.1b restarted with Space and reached 82, adding the remaining 43 points. The current run was still showing the start screen at 262.22 s, restarted at 262.60 s, and reached 20 on that attempt. The earlier V8.1b control reached 31 and V8.1f reached 25, with neither producing the mid- or late-run gains seen in V8.1b. Lower Off Line peaks recur in the saved comparisons. A repeatable cause for the 82-point gap remains unconfirmed.

**Cause assessment**

Cavebots lost scoring time before the first battle. The first Play input was physically dispatched in both runs, but only the reference entered battle at that point. The current run classified the menu as uncertain, continued CPU exploration, and recovered after visually grounded OK and Play macros. The evidence does not establish why the first click had a different effect or why the first coaching Play proposal did not execute. Off Line lost score through an earlier end to the opening attempt and shorter or later subsequent attempts. The late control comparison shows that a Space restart at a similar time was insufficient on its own to reproduce V8.1b's long attempt. No harness defect is confirmed as the cause of either score loss.

**Confidence**

High for the matched intervals and score attribution. Low for the mechanism behind the initial Cavebots transition and for any version-specific cause in Off Line. The runs match on per-game seeds and benchmark protocol, but each configuration has one recorded episode per game. The current run and original V8.1b have different source revisions and dirty-tree hashes, and V8.1f uses a different coaching contract.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The authoritative roadmap explicitly retains V81-03 as an open V8.1 investigation and names other issues as progression blockers. The sampled score gaps and their timing are established. The records do not isolate a software defect or support a different target version. This is a proposal only.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The saved traces capture dispatched input and sampled visual outcomes. They do not resolve how the browser or game handled the first Cavebots click between frames, or isolate which Off Line steering inputs produced the reference's long attempt. The five-pair comparison and pass thresholds are proposed for validation. This investigation used saved artifacts only and made no file or register changes.

**Proposed change**

For Cavebots, test a bounded visual retry of the public Play action when a fresh frame still shows the same title after the first dispatch. Verify entry into play and suppress unrelated menu clicks while the transition is pending. For Off Line, test prompt dispatch of one Space press on a visually confirmed start screen, then return control to steering as soon as play is visible. Use repeated paired comparisons to determine whether restart timing or steering accounts for the lower peaks before changing steering policy.

**Regression test**

Replay saved screenshots and dispatch records offline. For Cavebots, cover both first-click success and a title that persists and needs one retry. For Off Line, cover the start screen, active play after Space, and a return to the start screen after an attempt ends. In a separately authorized benchmark, use at least five paired repetitions per game, pin the browser and game build, model profile, seed and clean source snapshot, and vary only the correction. Record dispatch-to-visible-transition time, Cavebots score by battle age, and Off Line attempt starts, durations and peaks.

**Acceptance criteria**

In offline regression replay, Cavebots issues one bounded retry for the persistent title, issues no retry after confirmed play, and dispatches zero unrelated menu clicks while verifying the transition. Off Line issues one Space press within two decision ticks of confirmed start-screen recognition and issues zero restart presses during confirmed play. In paired gameplay, require a Cavebots battle start by 7 s in at least four of five corrected runs and battle-age scores within one point of the baseline at 30 and 120 seconds in surviving paired attempts. For Off Line, require a shorter median confirmed-start-screen wait and a nonnegative median paired best-score delta. Report the frequency of attempts reaching 39 and 82 to distinguish repeatable gains from the single reference peak.

### V81-07 — Strategic inference and request reconciliation warnings at episode end

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist

**Evidence**

R-06 flagged an inference or response-processing event at 300.5808 s. R-07 flagged unmatched lifecycle evidence about 0.8 ms later. Both events occurred after the configured 300 s episode duration. The episode completed with a score and recorded zero execution errors and zero decision timeouts.

**Source**

Run 20261203_0540, R-06 event c4ed86b841f54fe2bd0a6e11779c19ab and R-07 event 70d77d55409e47488ecb1e8e6d10da1c.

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

The two warnings may share an episode-shutdown path. The supplied check summaries do not establish a shared request ID, a cancellation reason, or the expected terminal event. They provide no specific evidence of the historical coaching duration omission.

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
