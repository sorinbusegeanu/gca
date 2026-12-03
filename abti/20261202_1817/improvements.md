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

All four games, with recovery exhaustion observed in Off Line

**Evidence**

All four episodes recorded zero confirmed active gameplay, zero recognized signatures and zero successful recovery transitions despite 4/4 scoring and 3,896 completed high-level actions. Uncertainty occupied 98.13–100% of each episode, and each recorded one ownership timeout. Off Line recorded one exhaustion covering 0.07% of the episode. E-02 emitted a warning with a stated 25% threshold, and the supplied per-game fractions leave that warning unexplained. The historical Off Line run recorded 97.46% exhaustion, and the register records an implemented parser fix for earlier active-state response variants.

**Source**

[Off Line startup and exhaustion](/home/zodrak/gca/data/experiments/V8.1b-control/20261202_1817/episodes/20261202_1817_r01_off_line/trace.jsonl:11), [first active frame](/home/zodrak/gca/data/experiments/V8.1b-control/20261202_1817/episodes/20261202_1817_r01_off_line/screenshots/observation_000002.png), [Off Line recovery at 30 s](/home/zodrak/gca/data/experiments/V8.1b-control/20261202_1817/episodes/20261202_1817_r01_off_line/trace.jsonl:1226), [Asteroid Capitalist](/home/zodrak/gca/data/experiments/V8.1b-control/20261202_1817/episodes/20261202_1817_r01_asteroid_capitalist/trace.jsonl:437), [Blarglike](/home/zodrak/gca/data/experiments/V8.1b-control/20261202_1817/episodes/20261202_1817_r01_blarglike/trace.jsonl:415), [Cavebots](/home/zodrak/gca/data/experiments/V8.1b-control/20261202_1817/episodes/20261202_1817_r01_cavebots/trace.jsonl:431), [V8.1c reference response](/home/zodrak/gca/data/experiments/V8.1c/20261202_1248/episodes/20261202_1248_r01_off_line/model_responses.jsonl:4), [finding validation](/home/zodrak/gca/harnesses/hybrid.py:758), [response routing](/home/zodrak/gca/harnesses/hybrid.py:4026), [tracker inputs](/home/zodrak/gca/harnesses/hybrid.py:2081), [transition logic](/home/zodrak/gca/harnesses/lifecycle.py:695), [E-02 logic](/home/zodrak/gca/tools/abti/checks.py:404), [V8.1 roadmap gate](/home/zodrak/gca/docs/roadmap.md:233).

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

Active-play cues were visible in all four games. Asteroid Capitalist observation 50 showed ships and the lives HUD, Blarglike 51 showed the player in the dungeon with a battery HUD, Cavebots 48 showed the battle map and resource HUD, and Off Line 21 showed the live playfield at score 24. The corresponding coaching responses described these cues in `situation`. The decisions had no recognized signatures and reported `uncertain` in the first three games and `recovery_exhausted` in Off Line.

Off Line’s first bounded Space dispatch at 0.4022 s visibly started play. Observations 0–1 show the title prompt and observation 2 at 0.6096 s shows the player on the line at score 1. The tracker still reported `title`. The next two Space taps were sent during active play. At 4.4096 s the tracker exhausted its three retries while the live playfield showed score 24. The lifecycle-owned Space macro at 4.6024 s ran while play was already active, with scores 24 → 25 → 26 across observations 21–23. The second counted recovery program tapped ArrowLeft at 30.0024 s against the title screen. Observations 148–156 were byte-identical through 31.4282 s. A separate coaching macro outside lifecycle ownership visibly restarted play around 19 s, between observations 94 and 95.

E-02 warned because its second condition checks for less than 20% success after at least three recovery-program attempts. Asteroid Capitalist, Blarglike and Cavebots met that condition. Off Line’s 0.07% exhaustion fraction was below the 25% duration threshold. The warning text names only the duration threshold.

**Cause assessment**

In the control run, positive evidence dropped out between observation and signature creation. The V8.1b minimal-coaching response described active play in free text. The hybrid adapter extracts typed `visual_findings` only for full V8.1 coaching or a dedicated lifecycle-recovery request, and its call to `LifecycleManager.observe` supplies no explicit positive-gameplay evidence. OCR classification can identify several non-active states but has no active classification. With no active input, the tracker retained its bootstrap title state during verification, retried Space and exhausted its budget even though the first press had started the game. The V8.1c reference also shows an upstream failure for a concrete Off Line response: observation 147 supplied top-level `state: active` and a finding labeled `Active gameplay`. The adapter uses top-level state in goal text, and the finding validator’s case-sensitive alias handling rejects that label before matching.

**Confidence**

High for the control-run evidence drop and the visible outcomes around Off Line’s bounded dispatches. The trace and screenshot sequence establish that active evidence never reached the transition logic in the inspected intervals.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The confirmed failure is in the V8.1 lifecycle path from visual evidence to dispatch verification. The authoritative roadmap explicitly names V81-05 as a progression blocker and assigns bounded lifecycle signatures and recovery verification to V8.1. V9 builds on those capabilities. This classification is a proposal.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The saved frames establish the visible outcomes but do not identify an internal game handler’s response to a tap during active play. The control run records a dirty source tree. The diagnosis is grounded in the saved responses and traces and in the relevant routing checked against the recorded base revision. The proposed correction and acceptance criteria have not been validated.

**Proposed change**

Route screenshot-grounded lifecycle findings from minimal coaching into the existing signature learner, retain their source observation, and normalize supported aliases case-insensitively. During recovery, confirm `active` from a current, post-dispatch visual cue. Before issuing another start or restart input, require a current applicable cue and let the ownership watchdog return ambiguous frames to CPU play. Update E-02 to identify the condition and games that triggered it.

**Regression test**

Replay the saved active observations through response validation, signature learning, current-frame recognition and lifecycle observation. Replay Off Line’s title-to-play and unchanged-title windows with their recorded input and capture timestamps. Include a stale pre-dispatch frame and an ambiguous frame. Exercise E-02 with the recorded recovery fractions and attempt counts. This investigation used read-only inspection.

**Acceptance criteria**

Each of the four saved active-play fixtures yields a recognized `active` signature and an active transition on the first eligible observation after the finding is learned. In the Off Line startup replay, post-dispatch visual confirmation arrives within the configured one-second verification window, records exactly one recovery success and suppresses the two redundant Space retries. The unchanged-title window records zero recovery successes, stays within the configured retry and ownership bounds, and releases CPU control on uncertainty. E-02 identifies the low-success trigger for the three qualifying games and reports no duration breach for Off Line.

### V81-06 — Rejection attribution and penalty delivery remain unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots (historical)

**Evidence**

Historical Cavebots evidence includes three invalid-dig signatures, 538 decision-level rejection matches and zero recorded penalties. The register records a correction that gives click and click_hold the same identity for attribution and penalties. The current run recorded zero recognized signatures and zero rejections across all four games, leaving F9-04 and E-03 without eligible evidence to verify penalty delivery.

**Source**

Historical Cavebots trace, input event 4a03834879c041f69bf7d2aa98a08141 and capture event 60bb5ee03c6b4d178a152b50a88f3f53. [Trace](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:6750) · [Cue screenshot](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/observations/observation_001036.png) · [Penalty delivery](/home/zodrak/gca/harnesses/hybrid.py:1963) · [CPU selection](/home/zodrak/gca/harnesses/cpu/adaptive_explorer.py:501) · [Roadmap](/home/zodrak/gca/docs/roadmap.md:228)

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

Yes. In the offline Cavebots replay, “Error: can't dig here” was absent at observation 1035, appeared at 1036, and persisted at 1037 without generating another onset. The current harness attributed the onset to execution eef212c913ea4e56a35ce9098f728449 with recorded attribution certainty 0.95. Its left-button click_hold at (800, 630) preceded capture by 158 ms. On observation 1037, the harness applied a 0.8 penalty only to the matching click candidate in region 25:35. The unrelated click and movement key received no penalty. Adding a second matching dispatch produced one unattributed cue and zero penalties.

**Cause assessment**

The documented historical click versus click_hold mismatch is corrected by a shared action identity. A separate selection defect was reproduced: normal unguided exploration assigns unseen candidates an infinite score, so subtracting 0.8 can leave the rejected target selected. With finite scores, the same penalty changed selection to an unpenalized alternative.

**Confidence**

High for attribution, target-only penalty delivery, and the unseen-candidate selection defect in the current code. The historical identity mismatch explains a failure mode. Its contribution to the full historical absence of penalties remains unresolved.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "V8.1 explicitly owns cue attribution and matching-action suppression and names V81-06 as a progression blocker. V8.3 depends on this capability. The replay confirms delivery, and the unseen-candidate selection defect and benchmark validation gate remain open. This is a proposed classification.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

Run 20261202_1817 had zero eligible cue samples for E-03 and F9-04. The saved-interval replay answers the offline question. Benchmark confirmation and the full historical explanation remain open.

**Proposed change**

When an unpenalized alternative is eligible, keep candidates with an active rejection penalty of at least 0.75 out of normal unguided selection, including unseen candidates. Reuse the existing exploration threshold and least-penalized fallback when every candidate is suppressed.

**Regression test**

Four focused tests passed. An in-memory HybridHarness replay also verified penalty delivery, the feedback-disabled control, a competing-dispatch control, and selection with seeded finite scores. The replay restored recorded scene 3, used a controlled candidate pool, and disabled OCR and model calls. No files were modified and no gameplay ran.

**Acceptance criteria**

Replay the same three frames and dispatch interval. Require exactly one attribution to the recorded execution and a next-selection penalty map containing only the matching target at 0.8. In a paired unseen-candidate test where the control selects the target, require feedback to select an unpenalized alternative. Require zero added attributions from the persistent frame and zero penalties when a second matching dispatch makes the onset ambiguous. Roadmap closure also requires eligible benchmark evidence for E-03 and F9-04.

### V81-01 — Coaching duration omission fix awaits acceptance evidence

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F9

**Affected games**

Asteroid Capitalist, Blarglike, Off Line (historical)

**Evidence**

Run 20261201_2155 had seven coaching responses that omitted trial_duration_s. The register records an implemented fix that uses the explorer's configured duration when the field is omitted. Run 20261202_1817 supplies no payload-level evidence confirming acceptance or recurrence. The historical Off Line request timeout was a separate event.

**Source**

Run 20261201_2155 `model_responses.jsonl` and `trace.jsonl` for Asteroid Capitalist (observation 0), Blarglike (0, 218, 328, 433), and Off Line (0, 553). [V8.1 parser](/home/zodrak/gca/harnesses/hybrid.py:478), [explorer duration selection](/home/zodrak/gca/harnesses/cpu/adaptive_explorer.py:363), [regression test](/home/zodrak/gca/tests/test_v7_strategy.py:130), [roadmap](/home/zodrak/gca/docs/roadmap.md:316).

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

Yes. All seven exact saved responses from run 20261201_2155 retained coaching in an offline replay through the current V8.1 proposal handler. The explorer kept its configured trial duration in all 21 checks: 0.2 s at the initial level, and 0.4 s and 0.8 s at the two existing adaptive levels. All 11 malformed values tested raised a diagnostic naming `trial_duration_s`. The three Blarglike parse failures in control run 20261202_1817 reported `invalid situation`.

**Cause assessment**

The historical coaching validator required `trial_duration_s`. Without the current normalization, all seven saved responses fail the required-field check with `missing: trial_duration_s`. The current V8.1 handler fills an omitted value with null before validation. The explorer treats null as no duration override and keeps the configured horizon for the selected action's current level.

**Confidence**

High. All seven raw responses matched the saved fixtures and historical failure request IDs. The in-memory replay used the candidate lists from the original requests.

**Updated classification proposal**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F5", "F9"], "justification": "The roadmap explicitly associates V81-01 with V8.1. The historical defect discarded valid coaching. The implemented fix meets the saved-payload acceptance criteria offline, and the roadmap treats this issue as nonblocking.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The replay verifies proposal construction and CPU trial selection with the saved responses. Benchmark-time acceptance remains unverified. No gameplay was run and no files or register entries were changed.

**Proposed change**

The correction is already implemented. Keep duration optional in the V8.1 response schema, convert omission to null before validation, and preserve the field-specific error for supplied values outside the allowed set. Resolve the fallback in the explorer so it uses the active configuration and adaptive duration level.

**Regression test**

Replayed the seven original payloads through `HybridHarness.propose` with a stubbed backend, then supplied the returned guidance to the CPU explorer. Checked that the situation, strategy decision, expected outcomes, and reassessment conditions survived. Tested invalid numbers, booleans, a numeric string, containers, NaN, and infinities. Confirmed that the inference failure collector preserves the field diagnostic. The existing targeted pytest passed.

**Acceptance criteria**

Offline acceptance met. Coaching survived in 7/7 payloads, the selected horizon equaled the configured base horizon in 21/21 explorer checks, and 11/11 malformed values failed with `trial_duration_s must be null, 0.2, 0.4, or 0.8`.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision boundary overruns recur

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist and Cavebots in the supplied event examples

**Evidence**

R-04 counted 109 missed boundaries run-wide, with examples from Asteroid Capitalist and Cavebots. R-01 flagged one Cavebots startup capture at 1.3172 s as invalid or over 0.500 s, followed by a boundary warning at 1.4011 s. Cavebots observation-to-action p95 was 0.399953 s against a 0.200 s cadence. The register records 64 missed boundaries in Cavebots and one in Asteroid Capitalist in run 20261201_2155, including five missed boundaries after a 1.099712 s startup capture. V81-04 is an alias for the historical startup evidence.

**Source**

[Cavebots startup trace](/home/zodrak/gca/data/experiments/V8.1b-control/20261202_1817/episodes/20261202_1817_r01_cavebots/trace.jsonl:4), [startup screenshot](/home/zodrak/gca/data/experiments/V8.1b-control/20261202_1817/episodes/20261202_1817_r01_cavebots/screenshots/observation_000000.png), [Asteroid Capitalist trace](/home/zodrak/gca/data/experiments/V8.1b-control/20261202_1817/episodes/20261202_1817_r01_asteroid_capitalist/trace.jsonl:835), [R-04 attribution](/home/zodrak/gca/tools/abti/scheduling.py:31), [runtime timing](/home/zodrak/gca/gca/gga_benchmark.py:1521), [boundary wait](/home/zodrak/gca/gca/gga_benchmark.py:1673), [macro handoff](/home/zodrak/gca/gca/gga_benchmark.py:1733), [roadmap](/home/zodrak/gca/docs/roadmap.md:316), [issue register](/home/zodrak/gca/docs/abti-issues.md:23).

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

The saved traces reconcile all 109 skipped 200 ms boundaries across 105 warnings. Cavebots contributed 105 and Asteroid Capitalist contributed four. Using the recorded monotonic deadlines and the runtime’s decision-result timestamp, 96 have a measured overlap: five startup capture, 60 recognition, 22 hybrid arbitration, eight other decision work, and one CPU phase. No skipped deadline overlaps measured steady capture or post-capture screenshot persistence. The first Cavebots screenshot shows the main menu. Its capture took 1.116 s and crossed the five deadlines from 0.400 to 1.200 s. R-01’s 1.3172 s is the elapsed episode time when the image became available. Both supplied reference runs show five startup misses inside a roughly 1.105 s first capture.

**Cause assessment**

Capture and decision work share the loop that advances to the next observation. The five startup misses occurred while that loop awaited the first capture. Recognition was the largest measured overlap during steady operation. R-04 reports 11 generic decision overlaps and ten unresolved because it accepts a later agent.decision timestamp as another decision endpoint. The runtime’s result timestamp shows that Cavebots :592, :707 and :1331 actually crossed their deadlines after the result was ready. Of the resulting 13 post-result misses, three strongly implicate macro handoff: Asteroid Capitalist :101 and :239 and Cavebots :290 had an input release or cancellation near the deadline, followed by macro start just before the next loop, 233–245 ms after the skipped deadline. Cavebots :1331 crossed the deadline between decision result and the timing event emitted after frame-sampler cleanup. The exact operations responsible for the other nine remain unattributed.

**Confidence**

High for the count, startup capture and measured decision overlaps. Moderate for the three macro handoffs and the frame-sampler cleanup interval because the trace brackets those paths without recording all of their internal spans.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The roadmap explicitly retains V81-02 as a V8.1 cadence investigation. The overruns recur, and several post-result operations still lack sufficient timing evidence for a specific correction. This classification is a proposal.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The nine still unattributed are Cavebots observations :345 (71.6 s), :381 (80.2 s), :493 (105.0 s), :532 (116.4 s), :545 (119.8 s), :592 (118.2 s), :707 (142.4 s), :758 (166.2 s), and :871 (190.0 s). These times are skipped deadlines, and the IDs identify the next observed capture. The trace cannot distinguish which post-result work or scheduler delay consumed each deadline. It also cannot isolate the operation inside the first screenshot call responsible for the startup delay.

**Proposed change**

Use runtime.decision_timing as the authoritative decision interval when both events exist. Record monotonic start and end timestamps for frame-sampler cleanup, post-result validation and logging, grid wait target and actual wake, and input cancellation and release through macro scheduling. Emit one attribution record per skipped deadline with the observation IDs and an explicit unresolved reason when needed. Split first capture into CDP session setup, browser screenshot request, and decode and write so the startup fix targets the measured bottleneck.

**Regression test**

Replay the saved trace offline and assert the 109 deadlines, including the three cases where the later agent.decision timestamp extends past the actual result. Use a fake clock to exercise startup capture, a result ready just before a boundary, delayed wake, and macro handoff. Verify each case emits the correct span or an explicit unresolved reason.

**Acceptance criteria**

Offline replay accounts for 109 of 109 skipped deadlines exactly once and puts all three late-timestamp cases after decision result. Future instrumented runs provide a measured span or explicit unresolved reason for every skip. Claim a speedup only after a comparable run on the same 200 ms grid records fewer than 109 skips and shows a reduction in the targeted timing span.

### V81-03 — Score regressions across compatible references

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

The aggregate was 0.103708 with 4/4 scoring. Against V8.1b it fell by 0.065248, with declines in Asteroid Capitalist, Cavebots and Off Line and a tie in Blarglike. Against V8.1c it gained 0.003718 because Cavebots improved by 0.070000 while the other three games declined. The register also records earlier Asteroid Capitalist and Cavebots regressions against V8.0-corrected. F1-01 was inapplicable because the selected mode disables structured objectives, which limits interpretation of the missing E-04 objective initialization evidence.

**Source**

Run 20261202_1817 evidence package, controlled comparisons, regressions, F1-01 and E-04; docs/abti-issues.md, V81-03

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.2, V8.7

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The compatible single-run comparisons establish score differences. The supplied evidence does not identify the gameplay decisions or configuration changes responsible.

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

### V81-07 — Inference warning at Blarglike episode shutdown

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Affected games**

Blarglike

**Evidence**

R-06 references three events clustered at 300.446–300.447 s in a 300 s episode. The warning covers inference failures, unexpected cancellations and parsing failures. Request lifecycle reconciliation passed, and the benchmark recorded zero decision timeouts and zero execution errors. V81-07 is a proposed ID for this finding.

**Source**

Run 20261202_1817 evidence package, R-06, R-07 and Blarglike benchmark metrics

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

Unresolved. The timing is consistent with episode teardown, and the supplied event summaries do not identify the terminal reason or whether all three events refer to one request.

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
