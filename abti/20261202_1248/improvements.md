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

All four games, especially Off Line

**Evidence**

Run 20261202_1248 recorded zero confirmed active gameplay seconds, zero recognized signatures, and zero successful recovery transitions in every game, despite all four episodes scoring. Lifecycle uncertainty occupied 97.06% to 100% of each episode. Off Line recorded one exhaustion and spent 1.14% of sampled time exhausted, versus 97.46% in run 20261201_2155. R-09 and R-10 passed in the current run.

**Source**

Run 20261202_1248 `results.json`, per-episode `model_responses.jsonl`, and agent observation PNGs. Off Line `trace.jsonl` sequences 9–331, 1026–1046, and 12400. Asteroid Capitalist `trace.jsonl` sequences 3120–3129. [Response adapter](/home/zodrak/gca/harnesses/hybrid.py:483), [finding validator](/home/zodrak/gca/harnesses/hybrid.py:731), [recovery arbitration](/home/zodrak/gca/harnesses/hybrid.py:1993), [matcher](/home/zodrak/gca/harnesses/lifecycle.py:211), [lifecycle transition](/home/zodrak/gca/harnesses/lifecycle.py:681), and [roadmap](/home/zodrak/gca/docs/roadmap.md:228).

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

Positive evidence was present in both the screenshots and the model responses. Asteroid Capitalist observation 320 shows live combat. Its response reported state `active` with finding label `Active gameplay`, which the runtime logged as an unknown lifecycle label. Off Line observation 147 shows the live playfield. Its response also reported `active`, but the adapter rejected its 33-word evidence before finding validation. Across the four episodes, the saved counters show 70 unknown-label finding rejections and zero signatures learned. In Off Line, Space dispatched at 0.403 s on the visible start prompt, and observation 2 at 0.625 s shows the playfield. The manager kept `title`, retried at observations 7 and 14 while play was visible, and declared exhaustion at observation 21 while play was still visible. Recovery was applicable again at 24.603 s. Space dispatched against a visible title screen and observation 123 shows the restarted playfield, with lifecycle still `uncertain` and CPU steering selected. CPU also resumed by observation 44 after the startup recovery window. Applicability was mixed across games. At 73.690 s Asteroid Capitalist gave lifecycle ownership to a macro from observation 320 even though its response said `active`, and nearby observation 366 still shows live combat. The macro physically moved the pointer at 73.986 s.

**Cause assessment**

Evidence is lost chiefly between the model response and signature learning. The V8.1c schema permits free-text finding labels, while the validator uses exact canonical strings and two lowercase aliases. The adapter also rejects whole responses over 30 words even though the schema permits 300 characters. The top-level `state` becomes coaching context and supplies no direct active-state signal to the lifecycle manager. With an empty signature store, recognition could supply no match and the startup transition stayed unverified. Recovery arbitration checks the request's recorded lifecycle context, so a macro returned with `state: active` can still take lifecycle ownership while the runtime remains uncertain.

**Confidence**

High for the recorded evidence loss and recovery behavior in the inspected intervals. An isolated matcher check also showed that label normalization alone is insufficient. The Off Line title template matched the later title frame and rejected the restarted playfield, while the broad active crop from observation 147 also matched title observation 96 at 0.9528 similarity against the 0.95 threshold.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The shipped response contract discards valid lifecycle evidence and can grant recovery ownership during visible active play. The authoritative roadmap explicitly assigns lifecycle confirmation, bounded recovery, and CPU fallback to V8.1 and names V81-05 as a progression gate.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The saved evidence establishes the failure path and representative recovery outcomes. Matcher accuracy across all games and corrected benchmark behavior remain unverified. The classification is a proposal.

**Proposed change**

Use the same canonical lifecycle enum in the response schema and validator, normalize known historical aliases, and align the evidence length limits through the coaching adapter. Retain valid localized findings independently of coaching and macro validation. Require discriminative current-frame evidence for `active`, using localized anchors and negative title/overlay checks before accepting broad matches. Treat an `active` response as evidence only for the recovery path. Require a fresh applicable cue before granting a recovery macro ownership, count confirmed dispatches, and return input ownership to CPU on the first eligible decision after verification, timeout, or exhaustion.

**Regression test**

Read-only inspection and in-memory checks used saved responses and agent screenshots with the existing validator and matcher. For regression coverage, replay Off Line observations 0, 2, 7, 14, 21, 96, 122, 123, and 147 with their recorded input timestamps. Replay Asteroid Capitalist observations 320 and 366 with the recorded active response and macro. Assert the accepted finding, learn outcome, match, lifecycle transition, physical dispatch, and CPU ownership at each relevant boundary.

**Acceptance criteria**

On the saved cases, confirm `active` within the 1 s verification window after applicable Space dispatches, with zero extra Space retries or exhaustion after playfield confirmation. Record zero false `active` matches on title frames and zero lifecycle-owned macros from active responses. Cue-free uncertainty must permit ordinary CPU decisions, with ownership returned on the first eligible decision after bounded recovery. Keep R-09 and R-10 passing. Close the roadmap gate only after the corrected path also demonstrates these outcomes in the required benchmark validation.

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

Run 20261201_2155 logged three learned invalid-dig signatures and 538 decision-level rejection matches in Cavebots with zero penalties. Run 20261202_1248 recorded zero action rejections, and F9-04 and E-03 had insufficient evidence. The current run leaves the registered attribution acceptance test unverified.

**Source**

[Cavebots trace at dispatch](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:6750), [onset screenshot](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/observations/observation_001036.png), [replay test](/home/zodrak/gca/tests/test_v81_lifecycle.py:307), [action identity](/home/zodrak/gca/harnesses/lifecycle.py:902), [penalty trace](/home/zodrak/gca/harnesses/hybrid.py:1774), [roadmap acceptance](/home/zodrak/gca/docs/roadmap.md:233).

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

Yes in offline replay. In Cavebots run 20261201_2155, “Error: can’t dig here” is absent at observation 1035, first visible at 1036 (218.309 s), and still visible at 1037. The replay attributed the onset to one left-button click_hold at (800, 630), dispatched 158.3 ms before capture started. ArrowRight was dispatched 1.4 ms after capture started and was excluded. The replay applied a 0.8 penalty only to the matching left-click candidate and changed the controlled CPU selection to a different target. A click at another target, a right-click at the same target, and ArrowRight each received zero rejection penalty. The persistent cue produced no second onset.

**Cause assessment**

The historical cue hint used click, while Cavebots dispatched click_hold. Comparing those action types literally can discard the correct dispatch. The current implementation gives both the same identity for attribution and penalties, scoped by scene, button, and normalized target region.

**Confidence**

High for target-specific suppression in the saved replay and for the click versus click_hold mismatch as a historical failure mode. The cause of the remaining historical missed penalties is unconfirmed.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The authoritative roadmap explicitly makes V81-06 a V8.1 progression blocker. The controlled replay verifies the correction for one eligible onset. Runtime acceptance remains open. This classification is a proposal only.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The Cavebots traces for 20261202_1248 and reference run 20261202_1214 contain no recorded rejection cue onset to verify the runtime chain. F9-04 and E-03 have zero eligible samples in 20261202_1248.

**Proposed change**

Retain the shared click and click_hold identity and require a unique, same-scene dispatch preceding capture. Carry the originating cue observation ID and attributed execution ID into the penalty event so ABTI can link the cue to the affected candidate and the next eligible CPU decision.

**Regression test**

Five focused offline tests passed. An in-memory extension asserted the exact target-only penalty map with a different target, a different button, and ArrowRight as controls. The saved onset test supplies scene IDs and invokes recognition, attribution, and CPU selection directly. No files were modified and no gameplay was run.

**Acceptance criteria**

For at least one fresh Cavebots cue through the normal hybrid decision path, record one onset linked to one uniquely supported physical dispatch. The first penalty map must assign 0.8 to the matching candidate and zero to every unrelated candidate. With identical CPU candidate state, the matching action must win with feedback disabled and lose the next eligible CPU decision with feedback enabled. A persistent cue and an ambiguous dispatch must each add zero attributions. Confirm the chain in ABTI and benchmark evidence before progression.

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

Run 20261201_2155 recorded seven responses without trial_duration_s. The register marks the defaulting change implemented and defines acceptance as preserving coaching for all seven saved payloads while producing field diagnostics for malformed values. Run 20261202_1248 supplies no duration-field evidence.

**Source**

docs/abti-issues.md, V81-01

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

The historical parser required trial_duration_s. The registered change defaults omission to null and uses the explorer's configured trial duration.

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

### V81-02 — Missed decision boundaries and screenshot capture timing

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Evidence**

R-04 recorded 58 missed boundaries across the suite. Supplied examples cover Asteroid Capitalist, Blarglike, and Cavebots. Cavebots' startup R-01 sample was invalid or above 0.500 s and occurred near an R-04 event. Run 20261201_2155 previously recorded 64 misses in Cavebots and one in Asteroid Capitalist, including five Cavebots misses after a 1.099712 s startup capture. V81-04 is the registered alias for that startup evidence. Current decision and observation-to-action latency checks passed.

**Source**

Current raw traces under data/experiments/V8.1c/20261202_1248/episodes. Cavebots startup trace lines 5, 6, and 11 contain R-01 event f20b6e0ad7ff405aaa55df0764bd8c40 and R-04 event 57999947874c4127adb0c7268eef4ba3. Post-decision cases are Asteroid trace lines 925–928 and Cavebots lines 6561–6565. Cavebots screenshots observation_000000.png and observation_000001.png confirm the saved frame content. Reference run V8.1b/20261202_1214 independently recorded the same five startup misses during a 1.105557 s capture-through-persistence interval. Implementation references are gca/gga_benchmark.py lines 538, 1243, 1434, 1507, and 1659, tools/abti/scheduling.py line 31, and env/browser_manager.py line 165. Roadmap association is documented in docs/roadmap.md line 316 and docs/abti-issues.md line 23.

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

Run 20261202_1248 recorded 58 skipped 200 ms deadlines across 54 events. Observation numbers below identify the capture after each gap. Asteroid Capitalist had 4 misses during hybrid arbitration (:862, :903, :1104, :1410), 2 during the enclosing decision without a measured subphase (:112, :1477), 1 in the post-decision runner interval (:114), and 3 unresolved (:659, :755, :1006). Blarglike had 1 during recognition (:820). Cavebots had 5 during its first capture (reported at :1), 29 during recognition, 8 during hybrid arbitration (:32, :159, :200, :258, :316, :427, :623, :753), 3 during the enclosing decision without a measured subphase (:102, :176, :382), 1 in the post-decision runner interval (:749), and 1 unresolved (:57). Off Line had zero. No skipped deadline fell inside steady observation capture, screenshot persistence, or the named CPU phase. No miss was independently attributed to scheduler wake-up latency.

**Cause assessment**

The first Cavebots capture occupied 1.105813 s and covered all five skipped deadlines from 0.400 to 1.200 s. Persistence added 0.416 ms, and the first decision began after all five deadlines. The first two saved screenshots were byte-identical and showed the title menu. For the other measured misses, the runner serializes capture and decision work and then waits for the next grid boundary before scheduling action. Crossing a deadline on that path can defer the next capture by a full tick. ABTI reports 7 generic decision overlaps, but its fallback also reads the later agent.decision timestamp. For Asteroid :114 and Cavebots :749, the authoritative runtime decision ended 36.175 ms and 0.135 ms before the deadline, respectively. Asteroid :114 was still between decision completion and emission of the timing event after the sampler join. Cavebots :749 crossed during post-decision processing before the later agent.decision timestamp. Three unresolved Asteroid misses were followed by input release or cancellation activity and macro starts. Those events make handoff timing worth measuring, but provide no span that proves what occupied the skipped deadline.

**Confidence**

High for the 5 startup-capture misses, 30 recognition overlaps, 12 hybrid-arbitration overlaps, and 5 enclosing decision overlaps. High that the 2 additional ABTI decision labels fall after the actual decision result. The exact blocking operation in those two intervals and the cause of the 4 unresolved deadlines remain unconfirmed.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The roadmap explicitly retains V81-02 as a V8.1 cadence investigation. Four deadlines still lack a measured blocking phase, and the capture trace does not isolate the source of the startup delay. This is a classification proposal.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

Asteroid :659, :755, and :1006 and Cavebots :57 remain unattributed. The saved traces lack the wait-entry, wake, and handoff spans needed to confirm their causes. No gameplay was run and no files were modified.



**Proposed change**

Use runtime.decision_timing as the enclosing decision span whenever it exists for the observation. Give the later agent.decision timestamp a separate runner-phase meaning. Record monotonic spans for sampler shutdown, post-decision bookkeeping, input release and macro handoff, and grid wait. Record both the requested wake deadline and the actual wake time to distinguish selecting a later tick from waking late. Split startup capture into CDP session acquisition, screenshot request, and image processing and write. The measured subphase should determine the startup optimization.

**Regression test**

Recomputed R-04 read-only from the saved traces and checked the seven generic decision labels against the authoritative result timestamps. For the proposed correction, replay those traces and use a fake clock to exercise startup capture, post-decision work crossing a tick, entry into grid wait after a tick, late wake-up, and a gap with missing timings.

**Acceptance criteria**

Account for all 58 recorded deadlines exactly once during replay. Keep all five Cavebots startup deadlines attributed to startup capture, remove Asteroid :114 and Cavebots :749 from the decision count, and report the four unsupported deadlines as unresolved. Fake-clock tests must distinguish late arrival at the wait from late wake-up. Claim a speedup only after a matched benchmark demonstrates fewer misses in the targeted phase using the same 200 ms grid and counting rule.

### V81-03 — Score regressions against compatible references

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Cavebots and Off Line in the current comparison. Asteroid Capitalist and Cavebots in the historical comparison.

**Evidence**

Run 20261202_1248 scored 0.099990 versus 0.168956 for compatible reference V8.1b, a decline of 0.068966 with 4/4 scoring coverage. Cavebots fell from 0.493333 to 0.245000 and Off Line from 0.104994 to 0.042254. Asteroid Capitalist and Blarglike improved. The register also records earlier raw-score declines of 640 to 300 in Asteroid Capitalist and 223 to 165 in Cavebots.

**Source**

V8.1b 20261202_1214 and V8.1c 20261202_1248, episode trace.jsonl, model_responses.jsonl and saved screenshots for Cavebots and Off Line. Cavebots V8.1c decision 497bacb9475440b8be888743a991e59d, defeat sample f64b1df37d6342888f1ed56171351025 and frames 000655/000657/000714/000728. Off Line Space dispatches c8f9ba4cd67f44c5bce2c8912bd24b9e (reference) and f2af2cd317a5425c97242380d045c3a2 (current), reference peak d394a2db55074ce087afb8f68f6b71a1, and frames 001268/001286 (reference) and 001263/001282 (current). Parser and schema at harnesses/hybrid.py:480 and :621. Roadmap disposition at docs/roadmap.md:312.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.5, V8.7

**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

Cavebots: Both runs were at 136 around 139.5 s in their first difficulty-0 battle. In the preceding window, V8.1c dispatched 26 mouse-downs at (800, 337.5) versus 2 in V8.1b. V8.1c’s decision trace attributes the repeated click to a mechanics coach preference and records different CPU choices without that preference. The frames show invalid-dig feedback followed by Defeat. V8.1c’s first battle ended by 139.612 s, and a difficulty-1 battle began by 153.771 s. V8.1b stayed in its first battle and reached 296 versus V8.1c’s 147. Off Line: Aligning at the Space restart, V8.1b started at 253.204 s and was centered on the scoring line by 253.81 s. Its score reached 82 at 267.645 s. V8.1c started at 252.403 s, was already off the line at 252.81 s, and was back at the title screen by 256.62 s with a score of 1. Its 262.203 s restart also began off the line and reached 8. Neither attempt improved its earlier best of 33. The first restart pair received the same Space tap and then diverged during CPU steering.

**Cause assessment**

The immediate score losses came from an interrupted survival run in Cavebots and short, off-line attempts in Off Line. Cavebots has a trace-supported contributor: the coach’s preferred action repeatedly overrode alternative CPU selections despite visible invalid-dig feedback. Off Line’s compared restart pair points to steering after restart. The later Space tap visibly restarted a game that was already at the title screen. A separate response-contract mismatch is reproducible in both games: lifecycle evidence under the schema’s 300-character limit can exceed the adapter’s undocumented 30-word limit and cause the entire response to be rejected. The matched intervals do not establish that these rejections caused either score loss.

**Confidence**

High for the observed score and behavior divergences and for the reproduced parser rejection. High that coaching changed the Cavebots click selection. Unconfirmed whether removing that preference prevents defeat, which steering change would recover Off Line’s score, or how much either change would recover under controlled gameplay.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The authoritative roadmap explicitly carries V81-03 as an open V8.1 investigation, and the register assigns V8.1 as its target. The evidence supports a coach-selection effect and a separate parser defect. It leaves the gameplay effects unresolved and supplies no basis to reassign the issue to V8.5 or V8.7. This classification is a proposal.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The runs match on episode seeds and benchmark protocol, but their recorded source trees differ and their gameplay states diverged. The paired trace windows establish what happened, while the parser replay isolates only response adaptation. The counterfactual gameplay outcomes and the contribution of structured objectives remain unverified. No files or register entries were changed.

**Proposed change**

Make the lifecycle evidence prompt, schema and adapter use the same 300-character limit while retaining state, findings and macro validation. For Cavebots, test expiring a coach preference after three verified repetitions with the same visible rejection in the same context. For Off Line, test a short CPU steering trial that changes horizontal input according to the visible player-to-line offset after restart. Treat the gameplay changes as hypotheses pending a paired test.

**Regression test**

Ran a read-only call to the actual adapter with saved responses. A Cavebots reply arriving at 149.155 s (41 words, 226 characters) and an Off Line reply arriving at 202.874 s (33 words, 202 characters) both reproduced the recorded rejection. Changing only the evidence text to 30 words let each pass the adapter with its macro intact. For gameplay confirmation, use paired trials starting from the same pre-defeat battle state or the same post-Space state. Change only the Cavebots preference or the Off Line steering rule in its respective pair. Hold the game state, random seed, timing and other coach inputs fixed. Gameplay was not run.

**Acceptance criteria**

The adapter accepts both unmodified saved replies and still rejects invalid lifecycle labels and malformed findings or macros at the appropriate validation stage. A Cavebots trace fixture shows zero further coach-forced repeat clicks after the third verified same-context rejection. In controlled paired trials, the Cavebots variant improves median first-battle survival and Off Line improves median seconds on the scoring line in the first 15 seconds after Space. Each variant must also improve median best raw score versus its control, with scoring coverage retained. Record per-pair outcomes and add a regression fixture for any confirmed defect.

### V81-07 — Inference warnings at episode shutdown

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8

**Affected games**

Asteroid Capitalist and Blarglike in the supplied R-06 examples

**Evidence**

R-06 flagged inference failure, unexpected cancellation, or response parsing failure. All 12 supplied examples cluster immediately after the nominal 300 s endpoint at about 300.583 s in Asteroid Capitalist and 300.444 s in Blarglike. M-05 and R-07 passed, and the run recorded zero decision timeouts. The register separately mentions a historical Off Line request timeout. V81-07 is a proposed ID.

**Source**

Run 20261202_1248, R-06, R-07, M-05, and runtime metrics. docs/abti-issues.md, V81-01 historical timeout note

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

Unresolved. The timestamps support expected episode-end cancellation as one explanation. The supplied events lack terminal reasons and parser diagnostics, so they do not establish an inference defect or a recurrence of the duration omission.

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
