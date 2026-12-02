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

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

V8.1b recorded zero confirmed active gameplay time, zero recognized signatures, and zero successful recovery transitions in all four games despite four finite scores. Lifecycle state was uncertain for 95.53% to 100% of each episode. All four games recorded an ownership timeout. Off Line recorded one recovery exhaustion and spent 2.67% of its episode in that state, compared with 97.46% in the prior V8.1 run. The register preserves the progression blocker against V8.1 lifecycle acceptance.

**Source**

[V8.1b run artifacts](/home/zodrak/gca/data/experiments/V8.1b/20261202_1214/episodes) (`model_requests.jsonl`, `model_responses.jsonl`, `trace.jsonl`, and the cited observation PNGs). [Minimal schema](/home/zodrak/gca/harnesses/hybrid.py:594), [recovery arbitration](/home/zodrak/gca/harnesses/hybrid.py:1993), [finding intake](/home/zodrak/gca/harnesses/hybrid.py:3805), [retry reset](/home/zodrak/gca/harnesses/lifecycle.py:644), [lifecycle state machine](/home/zodrak/gca/harnesses/lifecycle.py:681), and [roadmap gate](/home/zodrak/gca/docs/roadmap.md:228).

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

Positive evidence stopped at the V8.1b response contract. All 117 saved requests used `minimal_coaching`. Completed responses explicitly described active gameplay in Asteroid Capitalist (observation 50, 10.296 s), Blarglike (51, 10.491 s), Cavebots (40, 11.347 s), and Off Line (21, 4.423 s). The corresponding screenshots show gameplay. Each response placed the evidence in `situation`. The traces contain zero learned or recognized signatures.

Asteroid Capitalist stayed `uncertain`. It dispatched 10 recovery programs, and the first watchdog release was at 93.471 s (trace line 3654). Blarglike dispatched its public `R` start action, went `title → uncertain` at 1.673 s, and dispatched 10 recovery programs. Its first watchdog release followed an `R` recovery macro at 25.264 s (line 1034). Cavebots stayed `uncertain`, dispatched eight recovery programs, and first released ownership at 62.312 s after a click macro completed (line 2525). All three ended `uncertain` with CPU control and zero retry exhaustions.

Off Line dispatched Space at 0.403, 1.802, and 3.203 s. Observations 7 and 14 already show gameplay when the second and third presses were selected. Observation 21 still shows gameplay when the third attempt's verification grace elapsed and the manager entered `recovery_exhausted` at 4.423 s (line 134). At 12.224 s, a delayed ArrowRight macro from that active frame was admitted as a recovery alternative while the current frame showed ‘press space to start’. Admission reset the retry counters. The macro dispatched at 12.402 s, the manager returned to `title` for verification at 12.424 s, the watchdog released ownership at 12.624 s, and the state became `uncertain` at 13.624 s (lines 457–503). A later Space macro entered visible gameplay again by observation 98, which was still recorded as `uncertain`.

**Cause assessment**

The minimal coach schema has no typed lifecycle finding, and the hybrid handler stages visual findings only for full V8.1 coaching or a dedicated lifecycle-recovery request. The positive descriptions therefore never reached finding validation, signature storage, or matching. The hybrid observe call also supplies no explicit gameplay confirmation, and lifecycle OCR has no `active` classification. Separately, recovery arbitration can grant an ordinary coaching macro lifecycle ownership based on matching request context without positive evidence that recovery is currently needed. Each admitted alternative resets the retry counters, which explains why cumulative program counts can exceed the three-attempt limit. Off Line hit that limit on three confirmed startup dispatches because verification never recognized the active frames.

**Confidence**

High. Saved request schemas, raw responses, source screenshots, dispatches, trace transitions, and the implementation agree on the failure path.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The selected V8.1b contract bypassed the implemented lifecycle evidence path and allowed ordinary coaching macros to reopen recovery. Roadmap Revision 2.0 explicitly assigns lifecycle confirmation and bounded recovery to V8.1 and names V81-05 as a progression blocker.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The run records a dirty source tree. The saved schemas and traces independently establish the observed behavior. The proposed correction and acceptance checks remain unvalidated. This investigation was read-only and the classification is a proposal.

**Proposed change**

Route startup verification and unresolved lifecycle events, including initial `uncertain`, through the existing typed lifecycle request. Accept actionless active findings with screenshot provenance, learn them independently of coaching freshness, and require a current-frame match before committing `active`. Require a current actionable cue and a validated public control before granting recovery ownership. Treat uncorroborated startup inference as provisional after the first dispatch, and prevent ordinary coaching macros from resetting the recovery budget.

**Regression test**

Replay the cited saved frames and dispatch events offline with fixture responses for the typed contract. Exercise a delayed active finding, a stale ArrowRight proposal arriving on the Off Line title frame, and an unchanged title with three confirmed attempts. Assert finding intake, signature learning, current-frame recognition, lifecycle transition, input ownership, and retry accounting.

**Acceptance criteria**

All four verified active fixtures produce `active` through current-frame recognition with no lifecycle-owned input. Off Line returns control after its first confirmed start on a matching active frame, with zero further startup Space presses or exhaustion in that interval. The stale ArrowRight proposal acquires no recovery ownership and resets no counters. An unchanged actionable title exhausts once after three confirmed attempts and the one-second verification grace. Uncertain frames without an applicable recovery action permit CPU selection. Benchmark acceptance remains subject to the V8.1 roadmap gate.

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

V8.1 recorded three invalid-dig signatures and 538 decision-level rejection matches without a recorded penalty. V8.1b recorded zero recognized signatures and zero action rejections across the suite. F9-04 verified zero eligible samples and E-03 lacked attribution evidence, so the previously observed failure could not be retested. The register preserves the progression blocker against V8.1 rejection-feedback acceptance.

**Source**

[V8.1 Cavebots mousedown](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:6750), [onset frame](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/observations/observation_001036.png), [saved replay test](/home/zodrak/gca/tests/test_v81_lifecycle.py:307), [action identity](/home/zodrak/gca/harnesses/lifecycle.py:901), [runtime penalty application](/home/zodrak/gca/harnesses/hybrid.py:1767), [V8.1b F9-04 and E-03 evidence](/home/zodrak/gca/data/experiments/V8.1b/20261202_1214/abti/deterministic-evidence.json:63509), [V8.1 acceptance](/home/zodrak/gca/docs/roadmap.md:233).

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3, V8.6

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Yes in offline replay. In saved V8.1 Cavebots frames, the invalid-dig notice is absent at observation 1035, appears at 1036 (218.309 s), and persists at 1037. The left-button hold at (800, 630) began 158.3 ms before the onset frame’s capture request. ArrowRight was dispatched 1.4 ms after that request and falls outside the replay’s attribution window. The replay attributed the onset to one execution, applied a 0.8 penalty only to the matching left-click candidate, and changed the controlled CPU selection to another target. A left click at another target, a right click at the same target, and ArrowRight received zero rejection penalty. The persistent frame produced no second onset. V8.1b had zero recorded cue onsets and zero eligible attribution samples, so the runtime outcome remains unverified.

**Cause assessment**

The historical action hint used `click` while Cavebots dispatched `click_hold`. Current code maps both to the same button and target identity for dispatch attribution and candidate penalties. That resolves the mismatch exercised by the replay. The available evidence leaves the cause of the other historical missed penalties and the absence of a recognized onset in V8.1b open.

**Confidence**

High for target-specific suppression in the saved replay and for the identity mismatch as a historical failure mode. Runtime confirmation is unavailable. The replay assigns scene IDs to the saved dispatches and drives recognition, attribution, and CPU selection directly.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "Roadmap Revision 2.0 explicitly makes matching-action rejection effectiveness a V8.1 progression gate. V8.3 and V8.6 depend on that evidence. The offline replay supports the correction and V8.1b supplies zero eligible runtime samples. This classification is a proposal only.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The saved replay confirms one target-specific selection change in a controlled candidate pool. The saved V8.1b evidence cannot establish the result through the normal runtime path.

**Proposed change**

Retain the shared `click` and `click_hold` identity keyed by scene, button, and target region. Carry the cue’s observation ID and attributed execution ID into the penalty trace so ABTI can verify the chain through the next eligible CPU selection. Preserve zero rejection penalties when the preceding dispatch is ambiguous.

**Regression test**

Two focused tests passed, including the saved Cavebots replay. An in-memory extension verified the exact target-only penalty map with a different target, a different button, and ArrowRight in the candidate pool. The remaining integration test is to feed the same frames and recorded input timing through the normal hybrid decision path and compare CPU selection with feedback enabled and disabled.

**Acceptance criteria**

For at least one eligible Cavebots onset, record exactly one onset, one uniquely supported preceding dispatch, and one initial 0.8 rejection penalty on the matching same-scene candidate. Against the same candidate state with feedback disabled, the matching action must lose the next eligible CPU selection and every unrelated candidate must receive zero rejection penalty. The persistent frame must add zero attributions. ABTI and benchmark evidence must demonstrate the runtime chain before progression.

### V81-01 — Coaching duration omission

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line in the historical run

**Evidence**

Seven historical coaching responses omitted trial_duration_s. The register marks the fallback implemented and requires the seven saved payloads to retain coaching, with field diagnostics for malformed values. The supplied V8.1b evidence does not identify a recurrence or include results for that replay. The register also records a separate historical Off Line request timeout.

**Source**

ABTI register V81-01 for run 20261201_2155. Run 20261202_1214 response-contract metadata and R-06 evidence.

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

The historical coaching response contract did not tolerate an omitted duration. The implemented fallback defaults omission to null and uses the explorer's configured trial duration.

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

### V81-02 — Decision boundary overruns, including Cavebots startup capture

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots in the supplied trace references

**Evidence**

V8.1b missed 91 decision boundaries suite-wide. R-01 flags one Cavebots startup capture sample as invalid or above 0.500 s at elapsed 1.307 s. R-04 references a nearby missed boundary at 1.400 s. The prior V8.1 run recorded 64 missed boundaries in Cavebots, including five after a 1.099712 s initial capture, and one in Asteroid Capitalist. V81-04 remains an alias under this issue. V8.1b reported zero decision deadline timeouts.

**Source**

Saved episode JSONL traces and the Cavebots startup PNGs from runs 20261202_1214, 20261201_2155, and 20261201_1814. I reran the existing R-04 attribution function in memory and checked the gap windows against raw monotonic timestamps. R-04 currently matches capture, persistence, and decision spans. It lacks scheduler-wait and input-handoff spans. [R-04 attribution](/home/zodrak/gca/tools/abti/scheduling.py:17) · [Roadmap](/home/zodrak/gca/docs/roadmap.md:316)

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

The V8.1b traces contain 87 gap events covering 91 missed 200 ms boundaries. Cavebots accounts for 83, Asteroid Capitalist for 7, Blarglike for 1, and Off Line for 0. The lists below use missed tick indices on the episode clock. Multiply a tick by 0.2 s to obtain its scheduled deadline.

Cavebots startup capture spans ticks 2–6 (0.400–1.200 s). The capture call ran from 0.201243 to 1.306436 s, with persistence complete at 1.306800 s. The first decision finished at 1.358318 s, and capture resumed on tick 7. R-01 recorded a valid 1.105558 s sample above its 0.500 s threshold. The first two saved V8.1b frames and the first V8.1 frame are byte-identical and show the Cavebots title menu. [V8.1b startup trace](/home/zodrak/gca/data/experiments/V8.1b/20261202_1214/episodes/20261202_1214_r01_cavebots/trace.jsonl:5) · [Startup screenshot](/home/zodrak/gca/data/experiments/V8.1b/20261202_1214/episodes/20261202_1214_r01_cavebots/screenshots/observation_000000.png)

Cavebots recognition spans ticks 18, 30, 33, 36, 38, 46, 51, 54, 57, 60, 62, 64, 68, 70, 72, 75, 79, 82, 87, 91, 103, 144, 185, 234, 266, 309, 386, 389, 403, 696, 699, 713, 719, 721, 731, 738, 754, 795, 965, 984, 986, 1071, 1075, 1083, 1110, 1129, 1136, 1175, 1212, 1231, 1238, 1312. Hybrid arbitration spans ticks 25, 27, 97, 183, 237, 307, 350, 392, 456, 559, 742, 793, 830, 843, 895, 963, 999, 1272, 1292, 1317. Six ticks remain unresolved at the operation level: 394, 702, 709, 1065, 1151, 1261. For all six, the decision result preceded the boundary by 0.14–0.83 ms, the `agent.decision` event was stamped 0.09–0.52 ms after it, and the next capture started about 201 ms after it. A background macro wait overlapped tick 702 and a click hold overlapped tick 1261. The trace does not establish either action as a blocking dependency. [Cavebots trace](/home/zodrak/gca/data/experiments/V8.1b/20261202_1214/episodes/20261202_1214_r01_cavebots/trace.jsonl:3216)

Asteroid Capitalist hybrid arbitration spans ticks 103, 464, 569, and recognition spans tick 1265. Ticks 608 and 1432 fell in the macro handoff interval between the decision result and the next capture. The decisions finished 7.88 and 4.71 ms before the deadlines, old-input key releases were dispatched 7.62–8.64 and 29.88–30.65 ms after them, and the new macros started about 244 and 241 ms after them. Tick 1441 has the same near-boundary pattern as the six unresolved Cavebots ticks. The previous macro had already terminated about 0.59 ms before that boundary. Blarglike tick 900 fell in recognition after a 155.36 ms capture, and its decision completed about 4.5 ms after the deadline. No V8.1b trace emitted a decision-timeout event. [Asteroid Capitalist trace](/home/zodrak/gca/data/experiments/V8.1b/20261202_1214/episodes/20261202_1214_r01_asteroid_capitalist/trace.jsonl:4813) · [Blarglike trace](/home/zodrak/gca/data/experiments/V8.1b/20261202_1214/episodes/20261202_1214_r01_blarglike/trace.jsonl:7660)

The V8.1 reference repeats the five Cavebots startup misses at ticks 2–6 after a 1.099712 s initial capture. The enclosing decision interval accounts for 58 more Cavebots ticks and Asteroid Capitalist tick 816. Cavebots tick 227 falls between decision completion and decision-event emission, with an overlapping action whose blocking role is unresolved. In the V8.0 reference, Cavebots ticks 2–6 also fell in startup capture, which took 1.083586 s. Cavebots ticks 1002, 1099, 1364 and Blarglike tick 7 fell within their decision intervals. [V8.1 baseline startup](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:5) · [V8.1 unresolved tick](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:1380) · [V8.0 baseline startup](/home/zodrak/gca/data/experiments/V8.0/20261201_1814/episodes/20261201_1814_r01_cavebots/trace.jsonl:5)

**Cause assessment**

The loop awaits screenshot capture and decision work before it can service the next observation. It also runs boundary waits and input handoff on that path. The first Cavebots capture blocked it across five deadlines. Recognition or hybrid arbitration was still running at 77 other V8.1b deadlines, after capture had already consumed part of the same 200 ms budget. Two Asteroid Capitalist deadlines fell during macro handoff. For the seven remaining V8.1b deadlines, the trace brackets the miss between the decision result and the next capture. The scheduler waits for a strictly future boundary, so reaching the wait just after a deadline can add almost 200 ms. The actual wait-entry timestamp and selected deadline are missing for those seven cases. [Benchmark loop](/home/zodrak/gca/gca/gga_benchmark.py:1243) · [Boundary calculation](/home/zodrak/gca/gga.py:117) · [Hybrid decision phases](/home/zodrak/gca/harnesses/hybrid.py:2588)

**Confidence**

High for the five startup capture overlaps and 77 named decision-phase overlaps. High for locating two misses in the macro handoff interval, with moderate confidence about the individual operations within that interval. The seven post-decision gaps in V8.1b and the one in V8.1 have evidence for the surrounding interval, with insufficient evidence to identify the exact blocking operation.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The roadmap explicitly associates V81-02 with V8.1 and lists V81-05 and V81-06 as the progression blockers. The startup and phase overlaps are established, while several post-decision intervals and the internal browser capture delay still lack operation-level attribution. This classification is a proposal.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The capture span includes CDP session acquisition if needed, the screenshot RPC, decode and normalization, and the browser manager's file write. Saved timings cannot distinguish those costs. The seven V8.1b post-decision gaps and V8.1 Cavebots tick 227 lack wait-entry and handoff-operation spans. Historical attribution uses a reconstructed monotonic grid. The proposed changes have no measured performance result.

**Proposed change**

Instrument the browser capture call by stage: CDP session acquisition, screenshot RPC, decode and normalization, and file write. Test warming the screenshot path before the episode clock starts, then capture a fresh first observation on the timed grid. In the loop, record the intended deadline, wait entry and wake, decision logging, macro validation, cancellation, and input release on one monotonic clock. Carry the intended tick through the loop so a small overrun can be serviced and recorded as late within a defined tolerance. Count genuinely expired ticks explicitly. Keep observation cadence independent of extended input cleanup while preserving exclusive input ownership and proposal freshness checks. Use the measured capture, recognition, and arbitration costs to target further latency reductions. [Browser screenshot implementation](/home/zodrak/gca/env/browser_manager.py:165) · [Runtime scheduler](/home/zodrak/gca/gca/gga_benchmark.py:538)

**Regression test**

The read-only replay of saved traces reconciled all 91 V8.1b missed ticks. For corrective validation, use a fake monotonic clock to inject a 1.105 s startup capture, recognition and arbitration overruns, a decision completing less than 1 ms before a deadline with logging crossing it, and a macro handoff that crosses the deadline during input release. Assert exact tick accounting, the selected wait deadline, no duplicate catch-up decisions, and release before the new owner dispatches. No gameplay was run and no files were changed.

**Acceptance criteria**

Every skipped tick has exactly one record with its scheduled time, the measured interval or an explicit unresolved reason, and links to adjacent observations. Offline tests reproduce the historical five-tick startup gap and verify that a corrected startup produces a fresh persisted first frame in under 200 ms with zero startup misses. Before claiming a runtime speedup, verify under the same benchmark configuration that Cavebots startup misses fall from five to zero and total misses fall below the V8.1b baseline of 91, with zero decision deadline timeouts and no input ownership violations. [Issue register acceptance](/home/zodrak/gca/docs/abti-issues.md:23)

### V81-03 — Per-game score regressions against compatible references

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist and Blarglike in V8.1b. Asteroid Capitalist and Cavebots in the historical finding.

**Evidence**

Blarglike scored 0.001110 normalized, down from 0.005549 in V8.1 and 0.002220 in V8.0. Asteroid Capitalist scored 0.076389, below V8.0's 0.111111 and above V8.1's 0.052083. Cavebots improved against both supplied references. The V8.1b aggregate was 0.168956 with 4/4 scoring coverage, above both compatible references. The register also records V8.1 raw-score drops against V8.0-corrected for Asteroid Capitalist (640 to 300) and Cavebots (223 to 165).

**Source**

Saved episode trace.jsonl, inputs.jsonl, decisions.jsonl and screenshots under V8.0/20261201_1814, V8.0-corrected/20261201_1927, V8.1/20261201_2155 and V8.1b/20261202_1214. Blarglike frames 000049 and 001222. Asteroid Capitalist frame 000900 in the corrected reference and V8.1b. Cavebots frames 000800, 000850 and 000892 in V8.1 and 000878 in the corrected reference. [Reference compatibility](/home/zodrak/gca/tools/abti/analysis.py:97), [guidance counterfactual](/home/zodrak/gca/harnesses/cpu/adaptive_explorer.py:323), [best-score selection](/home/zodrak/gca/gca/gga_benchmark.py:1905), [historical run identity](/home/zodrak/gca/docs/benchmark-results.md:68), [roadmap](/home/zodrak/gca/docs/roadmap.md:316).

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.7

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

Blarglike, 2–12 s: V8.1b dispatched 33 Down presses, versus 13 in V8.1 and 12 in V8.0. In 22 V8.1b decisions, the same-state comparison with guidance disabled selected a different action from the guided Down press. At 10.44 s, V8.1b showed a wall collision, battery 8/50 and score 1. The reference frames showed battery 31–33/50 and score 3. Both references displayed Daily Run 20261201. V8.1b displayed 20261202 and a visibly different floor layout despite the same recorded episode seed. At 245.24 s V8.1b showed the R-to-restart prompt and dispatched R at 249.46 s. V8.1 was still playing in its corresponding frame and reached 6 at 245.18 s, before its next R press.

Asteroid Capitalist: Aligning each best attempt to its first positive score sample, the 55–65 s window contained 25 click-hold mouse-downs in V8.0, 36 in V8.0-corrected, 5 in V8.1 and 16 in V8.1b. Around episode time 180.8 s, the corrected reference and V8.1b both showed their end-of-attempt screens, reporting $640 and $440 respectively. The lower frequency of held-fire starts is visible in both saved V8.1-family comparisons. The traces establish input dispatch and earnings, while shot effectiveness and the cause of the earnings gap remain open.

Historical Cavebots: At battle age 160–166 s, V8.1 dispatched 5 click-hold mouse-downs versus 11 in V8.0-corrected. Near battle age 165.5 s, V8.1 showed an unreachable block and the corrected run showed failed dig attempts. V8.1's first defeat was sampled at episode time 169.835 s with score 165, followed by Credits and then a second battle at 185.100 s. The corrected reference first showed defeat at 235.452 s with score 223. That is about 57 s later after accounting for the different first-active sample times.

**Cause assessment**

The comparison drops Blarglike's Daily Run identity. ABTI checks the configured protocol and profile, so two visibly different maps qualify as a controlled comparison. Separately, the recorded same-state counterfactual establishes that V8.1b coaching changed individual Blarglike action choices. Whether those choices lowered the score on a fixed map is unresolved. Asteroid Capitalist earned less during the best attempt, and Cavebots lost its first battle sooner. The inputs leading to those outcomes do not yet isolate a policy or implementation cause. The benchmark retains the best sampled score across attempts, so subsequent resets do not account for the reported drops.

**Confidence**

High for the Daily Run mismatch, recorded action-choice effect, and matched-interval outcomes. Low for attributing any score gap to a specific harness change. No score regression has been confirmed under an isolated, repeated comparison.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The authoritative roadmap explicitly retains V81-03 as a historical V8.1 investigation. The observed action and outcome differences do not establish a V8.7 intervention defect or another correction target. The classification is a proposal.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The saved episodes control the recorded seed and benchmark budget but provide one episode per variant, a different Blarglike Daily Run, and source changes beyond a clean coaching toggle. The action-selection counterfactual holds one decision state fixed. It does not provide a counterfactual gameplay trajectory or score.

**Proposed change**

Record Blarglike's Daily Run ID and initial floor identity in benchmark metadata. Use them in per-game ABTI compatibility, treating mismatched or missing identities as contextual for causal comparison and preserving the historical scores. If a matched coaching ablation reproduces the wall and restart behavior, gate start and restart advice on fresh visual confirmation and expire movement preferences contradicted by visible wall feedback. Tie any Asteroid Capitalist or Cavebots policy change to an effect reproduced under controlled conditions.

**Regression test**

Add an offline ABTI regression fixture with identical protocol settings and differing Daily Run IDs or layouts, plus matching and missing-identity cases. For later controlled validation, pair runs with the same game build, initial state, seed, model profile and budget, changing only the candidate behavior. Match Blarglike by floor and attempt, Asteroid Capitalist by attempt age, and Cavebots by battle age. Measure blocked presses and restart delay, held-fire dispatch and score gain, and first-battle survival respectively.

**Acceptance criteria**

The compatibility fixture classifies every mismatched or missing Blarglike identity as contextual and preserves historical scores. To establish persistence, use at least five matched pairs per claimed difference and require the behavioral metric and associated score or survival delta to recur in at least four pairs. If a harness defect is confirmed, require a deterministic replay fixture that fails before the correction and passes after it. This investigation used saved artifacts only.

### V81B-01 — Inference or response warnings at episode shutdown

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots in the supplied trace references

**Evidence**

All eight supplied R-06 event references fall between 300.3137 s and 300.5776 s of 300 s episodes. The check groups inference failures, unexpected cancellations, and parsing failures. Request and proposal lifecycle reconciliation passed, and the run completed with zero execution errors or decision timeouts.

**Source**

Run 20261202_1214 episode trace references in R-06 and checks R-05/R-07/M-05.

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

Unresolved. The timestamps are consistent with shutdown cancellation, but the supplied event references omit terminal reasons and response details needed to classify them.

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
