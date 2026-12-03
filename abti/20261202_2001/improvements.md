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

V8.1f recorded zero confirmed active gameplay time, zero recognized signatures, and zero successful lifecycle transitions in all four games despite 4/4 scoring. Lifecycle state was uncertain for 94.66% to 100% of each episode. Off Line recorded one recovery exhaustion, with 3.14% of sampled time in that state, compared with 97.46% in historical run 20261201_2155. Both E-01 and E-02 warned.

**Source**

Off Line [trace](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_off_line/trace.jsonl:24), [exhaustion](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_off_line/trace.jsonl:133), [wait macro](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_off_line/trace.jsonl:551), [restart and CPU handoff](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_off_line/trace.jsonl:1570), [first active frame](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_off_line/screenshots/observation_000002.png), [post-restart active frame](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_off_line/screenshots/observation_000198.png). Implementation [request routing](/home/zodrak/gca/harnesses/hybrid.py:3514), [schema](/home/zodrak/gca/harnesses/hybrid.py:615), [state handoff](/home/zodrak/gca/harnesses/hybrid.py:2071), [recovery applicability](/home/zodrak/gca/harnesses/hybrid.py:2193), [state transition](/home/zodrak/gca/harnesses/lifecycle.py:695), [recovery success](/home/zodrak/gca/harnesses/lifecycle.py:820). [V8.1 acceptance](/home/zodrak/gca/docs/roadmap.md:228).

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V9

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Off Line entered visible gameplay after the first Space keydown at 0.403 s. Frame 2 at 0.613 s shows the playfield and a live HUD, but the runtime retained title, sent two more Space presses, and entered recovery_exhausted at 4.413 s while frame 21 still showed gameplay. CPU decisions resumed on that same decision. At 13.801 s a wait-only macro took lifecycle ownership on the visible title screen. Its source was frame 21, where the model had advised staying on the green line. The macro dispatched no recovery input and the title persisted. At 39.602 s a later Space macro physically dispatched, and frame 198 at 39.812 s shows gameplay again. The runtime still reported uncertain under bounded transition verification, but the ownership watchdog let an ordinary ArrowUp decision dispatch. All four V8.1f episodes had no lifecycle-specific model responses, visual findings, or signature-learning events. The supplied V8.1e and V8.1b Off Line traces show the same startup retry and exhaustion sequence.

**Cause assessment**

Positive evidence is lost before state arbitration. V8.1f schedules only minimal_coaching, whose schema carries no lifecycle state or visual findings. Among the minimal modes, only V8.1c routes to the lifecycle-specific request, which can feed the signature learner. The hybrid caller also leaves positive_gameplay_evidence at its default false, and OCR only classifies non-active states. The manager therefore has no positive signal to consume on the inspected gameplay frames. Confirmed physical dispatch starts verification, but successful transition requires a subsequent active classification. A separate arbitration defect allows ordinary coaching macros to take recovery ownership when the stored episode, scene and lifecycle context match, even without a validated recovery action or a current visual cue. That allowed a wait generated on a gameplay frame to run as recovery on the later title screen.

**Confidence**

High for the missing evidence path, the stale wait taking recovery ownership, and the two visually confirmed starts in Off Line. The proposed correction still needs end-to-end verification.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "The V8.1f request routing bypasses the existing visual lifecycle evidence contract, and recovery arbitration can grant ownership to an inapplicable coaching macro. The authoritative V8.1 acceptance explicitly names V81-05 as a progression blocker. This classification is a proposal only.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The artifacts establish the missed state transition and show that bounded physical recovery and CPU handoff can occur. Confirmation of the corrected end-to-end behavior requires replay after implementation. The saved trace does not distinguish whether OCR was unavailable, returned no usable title text, or discarded a stale result when the title reappeared. The run recorded a dirty source tree, so the inspected checkout cannot establish byte-for-byte source identity.



**Proposed change**

Route a bounded, asynchronous lifecycle-specific request in V8.1f when a start or recovery needs verification or when lifecycle state remains uncertain. Reuse validated screenshot findings and CPU signature matching to provide observation-linked active evidence on the current frame. Keep outcome verification running after input ownership returns to the CPU. Require a fresh visible cue and a validated public transition input before a recovery proposal may take ownership, and make wait-only coaching ineligible. Release ownership on confirmation, expiry, or failure, and record the dispatch and confirming observation separately.

**Regression test**

Extend the existing production recovery test to exercise V8.1f through request routing, response validation, signature learning, matching and arbitration. Replay saved Off Line frames 0–21, 67–80 and 195–201 with recorded dispatch timing. Include a delayed finding, a pre-dispatch active-looking frame, a stale wait-only proposal, and unchanged title frames. Use the saved Cavebots and Asteroid Capitalist gameplay frames to cover positive confirmation outside Off Line. No gameplay or tests were run during this read-only investigation.

**Acceptance criteria**

When the replay provides validated active evidence on frame 2 or 198, transition to active on that decision, record exactly one success for the corresponding dispatched Space press, and issue zero further lifecycle retries for that attempt. A pre-dispatch frame, a wait-only macro, and an unchanged title yield zero recovery successes. A stale or wait-only proposal owns zero decision slots. Unchanged title fixtures stop after at most three attempts per unchanged cue and return ownership by the configured five-second watchdog, subject to one decision interval. On every uncertain decision with no applicable recovery owner, the ordinary CPU path remains eligible, including the first decision after release.

### V81-06 — Recognized rejection cues do not yield attributable penalties

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

Run 20261201_2155 recorded three learned invalid-dig signatures and 538 decision-level rejection matches without a penalty. V8.1f recorded zero recognized signatures and zero action rejections across the suite. F9-04 and E-03 had insufficient evidence, so this run leaves the historical attribution issue open.

**Source**

Historical Cavebots trace events 4a03834879c041f69bf7d2aa98a08141 (button down) and 60bb5ee03c6b4d178a152b50a88f3f53 (cue observation). [Trace](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/trace.jsonl:6750) · [Before cue](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/observations/observation_001035.png) · [Cue onset](/home/zodrak/gca/data/experiments/V8.1/20261201_2155/episodes/20261201_2155_r01_cavebots/observations/observation_001036.png) · [Dispatch filter](/home/zodrak/gca/harnesses/lifecycle.py:395) · [Hybrid attribution](/home/zodrak/gca/harnesses/hybrid.py:2114) · [Replay test](/home/zodrak/gca/tests/test_v81_lifecycle.py:307) · [Roadmap](/home/zodrak/gca/docs/roadmap.md:230)

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

Yes in offline replay. In Cavebots run 20261201_2155, frame 1035 has no warning, frame 1036 at 218.309 s shows “Error: can't dig here”, and recognition persists in frame 1037 without counting a second onset. The replay linked the fresh cue to exactly one recorded left-button down at (800, 630), 158.3 ms before capture, under execution eef212c913ea4e56a35ce9098f728449. The matching normalized click target received a 0.8 penalty in region 25:35. A different click target and ArrowRight received zero, and the seeded CPU selector chose the alternative. V8.1f and the two supplied reference runs contained zero Cavebots rejection onsets or attributed penalties, leaving current benchmark behavior unverified.

**Cause assessment**

The historical click hint and physical click_hold dispatch used different action identities. The current implementation canonicalizes both to click, which resolves the identity mismatch in the saved replay. A separate ambiguity defect remains in the current hybrid path. It keeps only per-hint singleton results, so a hint supporting two dispatches contributes nothing. A competing hint supporting one dispatch can then appear uniquely supported. A read-only check with the two recorded hints and three synthetic dispatch records reproduced that candidate pattern.

**Confidence**

High for the canonical identity fix, target-only suppression in the saved replay, and the ambiguity defect in the current selection logic. The available evidence cannot establish every cause of the historical zero penalties or whether the ambiguity defect occurred during gameplay.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "V8.1 explicitly requires confirmed rejection cues to be attributable and to change only matching action selection. It names V81-06 as a progression blocker. V8.3 depends on V8.1 attribution for broader contextual learning. This classification is a proposal.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The saved positive replay exercises current components with historical artifacts. V8.1f provides no eligible onset to verify the full runtime path or suppression in a fresh benchmark. Historical decision-level matches include repeated detections and do not establish independent cue onsets.



**Proposed change**

Keep the canonical click identity. In the hybrid attribution path, collect all eligible physical actions across applicable hints and deduplicate repeated references to the same dispatched action. Attribute the fresh cue only when exactly one distinct action remains. Leave ambiguous onsets explicitly unattributed with zero rejection penalties. Apply confirmed penalties by scene, canonical action, and target region at the next eligible CPU selection.

**Regression test**

Five focused read-only tests passed, including saved-frame replay, adapted dispatch matching, same-target ambiguity, and duplicate attribution. Add a hybrid-path regression that replays frames 1035–1037 with their timestamped inputs, then repeats the onset with one matching dispatch for one hint and two for the competing hint. Check the actual attribution record and next CPU selection in both cases.

**Acceptance criteria**

The positive replay emits exactly one confirmed attribution to eef212c913ea4e56a35ce9098f728449 and applies 0.8 only to the matching target on the next eligible CPU decision. Unrelated candidates receive zero rejection penalty, frame 1037 adds zero attributions, and suppression expires after 30 s or ceases to apply outside the scene. The competing-hints replay emits one explicit unattributed onset and zero penalties. Before closing the progression blocker, standard benchmark evidence must include at least one eligible fresh onset, passing F9-04 and E-03 with nonzero coverage, and show that the penalty changes selection only for the matching target.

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

Previously observed in run 20261201_2155. Seven coaching responses omitted trial_duration_s. The register marks the correction implemented. The supplied V8.1f evidence does not show a recurrence or record the saved-payload acceptance results.

**Source**

docs/abti-issues.md, V81-01. V8.1f run 20261202_2001, R-06.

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

The historical coaching contract lacked a default for an omitted trial_duration_s. The implemented contract defaults the field to null and uses the explorer's configured trial duration.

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

### V81-02 — Decision boundary overruns and startup capture latency

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Cavebots, Asteroid Capitalist

**Evidence**

V8.1f recorded 85 missed decision boundaries across the suite. Supplied R-04 examples identify Cavebots and Asteroid Capitalist. R-01 flagged one invalid or over-500 ms Cavebots capture at 1.3135 s, followed by a missed boundary at about 1.4003 s. Run 20261201_2155 previously recorded 64 Cavebots misses and one Asteroid Capitalist miss, including five Cavebots misses after its initial 1.099712 s capture. The register consolidates startup capture evidence under V81-02 and treats V81-04 as an alias.

**Source**

V8.1f run 20261202_2001 [Cavebots trace](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_cavebots/trace.jsonl:6), [Cavebots unresolved interval](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_cavebots/trace.jsonl:8866), [Asteroid Capitalist handoff interval](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_asteroid_capitalist/trace.jsonl:4239), and [first Cavebots screenshot](/home/zodrak/gca/data/experiments/V8.1f/20261202_2001/episodes/20261202_2001_r01_cavebots/screenshots/observation_000000.png). Run source revision 3023191cbd4bbeb1637799582b2bf2b328707d20, especially gca/gga_benchmark.py at the capture loop and post-decision action wait. See also [R-04 attribution](/home/zodrak/gca/tools/abti/scheduling.py:59), [grid calculation](/home/zodrak/gca/gca/gga.py:117), [V81-02 register](/home/zodrak/gca/docs/abti-issues.md:23), and [roadmap](/home/zodrak/gca/docs/roadmap.md:316).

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

V8.1f run 20261202_2001 recorded 85 skipped 200 ms boundaries in 81 events. Cavebots accounted for 80 and Asteroid Capitalist for 5. The IDs below are observation suffixes on the miss events.

- Startup capture, 5. Cavebots :1 reported five skips at 1.400297 s. The first capture ran from 0.200501 to 1.313070 s and covered all five skipped deadlines, 0.4 through 1.2 s. The R-01 sample was a valid 1.112973 s capture-through-persistence measurement. Archive persistence added about 0.4 ms, and the saved frame shows the Cavebots menu. The same five startup deadlines fell inside capture in the V8.1e and V8.1b references. Run 20261201_2155 also recorded five startup skips after a 1.099712 s first capture.
- Decision work, 68. Cavebots had 49 deadlines inside recognition, 11 inside hybrid arbitration (:73, :137, :222, :959, :1050, :1061, :1107, :1125, :1156, :1216, :1372), and 5 inside the enclosing decision interval between named phases (:223, :1113, :1141, :1157, :1172). Asteroid Capitalist had 3 inside hybrid arbitration (:206, :484, :605). No steady-state capture or archive-persistence span crossed a skipped deadline.
- Post-decision scheduling, 8. For Cavebots :546, :963, :1062, :1115, :1117, :1133, :1142 and :1177, the decision returned 0.32–0.61 ms before the deadline, but synchronous decision recording was still underway at the deadline. The subsequent strict-next-boundary wait explains why capture resumed one grid period later, 200.41–201.33 ms after the missed deadline.
- Lifecycle macro handoff, 3. Cavebots :435 and Asteroid Capitalist :534 and :650 show a lifecycle macro selection followed by prior-input release or cancellation after the skipped deadline. The macro started 236–247 ms after the missed deadline, immediately before the next capture. The handoff and grid wait explain the sequence. The trace lacks start and end timestamps for the individual handoff operations and the wait.
- Unresolved, 1. Cavebots :1011 missed 209.6 s. Decision recording emitted 0.005 ms before the deadline, prior-owner key releases occurred about 206–207 ms after it, and capture started 207.29 ms after it. The timestamps fit a wait that selected the following slot, but the record also permits a late wake or another unmeasured delay. The selected wait target is unavailable.

**Cause assessment**

The CPU/hybrid loop serializes capture, decision work, post-decision bookkeeping and action handoff before it starts the next observation. A long first Cavebots capture occupied five deadlines directly. During steady state, the measured decision phase or post-decision work could consume the last part of a 200 ms slot. The action wait chooses the strictly next grid boundary when it is called, so crossing the current boundary can postpone the next observation by a full slot. Three misses have additional evidence of lifecycle input handoff on that path.

**Confidence**

High for the five startup capture overlaps, the 68 decision-phase overlaps, and the eight post-decision recording crossings. Moderate for the handoff-plus-wait attribution on the three lifecycle macro cases because the component intervals were inferred from event order and the run's source. The cause of Cavebots :1011 and the component responsible for the slow first capture remain unresolved.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The authoritative roadmap explicitly tracks V81-02 under V8.1. The evidence narrows the timing causes, with one deadline and the startup capture's internal cause still unresolved. V8.1 progression gates remain assigned to V81-05 and V81-06. This classification is a proposal.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V8.1"}

**Remaining uncertainties**

The saved trace has no action-wait target or wake timestamp, detailed handoff spans, or breakdown inside the first browser capture. A phase overlapping a deadline identifies work on the control path at that instant. It does not quantify how many skips optimizing that phase would prevent. The historical comparison was limited to the startup pattern.

**Proposed change**

Record the action wait's entry, selected absolute deadline and wake time on the same monotonic clock as each skipped tick. Add start and end times for decision recording, sampler shutdown, input cancellation and release, and macro start preparation. Split initial capture timing into CDP session setup, screenshot request, image processing and writes. Keep observation scheduling independent of post-decision recording and the successor action's grid wait, while preserving grid-aligned input and exclusive ownership. Use the component timings to target the startup capture and decision work that remain on the critical path.

**Regression test**

Use a fake monotonic clock with stub capture and input execution to cover startup capture crossing five deadlines, recognition and arbitration crossings, post-decision recording straddling a deadline, lifecycle release before macro dispatch, and delayed scheduler wake. Replay saved trace intervals through the attribution check, preserving an explicit unresolved result when required timestamps are absent. This investigation used saved artifacts and source only.

**Acceptance criteria**

Reconcile all 85 saved skips to a measured interval, a stated inference, or an explicit unresolved entry. In deterministic tests, require exact skipped-deadline timestamps and expected attribution, with no double-counting or out-of-grid or overlapping successor input. Before claiming a speedup, use an authorized matched 300 s, seed 67, headless comparison under the same protocol and show fewer than 85 total skips and fewer than five Cavebots startup skips. Report the first capture-through-persistence time against the 500 ms R-01 threshold.

### V81-03 — Score regressions against compatible references

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

V8.1f scored 0.096057 with 4/4 coverage. Against V8.1e, aggregate rose by 0.002109 as Cavebots improved by 0.048333 and the other three games declined. Against V8.1b, aggregate fell by 0.072899, with declines in Cavebots of 0.185000, Off Line of 0.072983, and Asteroid Capitalist of 0.034722. Blarglike improved in that comparison. Run 20261201_2155 previously recorded Asteroid Capitalist and Cavebots declines against V8.0-corrected.

**Source**

V8.1f run 20261202_2001, compatible reference comparisons and regressions. docs/abti-issues.md, V81-03.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

False

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Unresolved. The supplied comparisons measure outcomes from individual runs and do not establish which behavior or change produced the score differences.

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

### V81-07 — Strategic inference warnings at episode shutdown

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8

**Affected games**

Asteroid Capitalist, Cavebots

**Evidence**

The supplied R-06 events cluster at 300.591 s in Asteroid Capitalist and 300.321 s in Cavebots, just after the configured 300 s gameplay duration. Request and proposal lifecycle reconciliation passed. All four games scored, with zero recorded execution errors and decision timeouts.

**Source**

V8.1f run 20261202_2001, R-06, R-07, and benchmark metrics. V81-07 is a proposed ID.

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

Unresolved. Event timing is consistent with shutdown cancellation. The generic R-06 warning leaves the event subtype and gameplay impact undetermined.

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
