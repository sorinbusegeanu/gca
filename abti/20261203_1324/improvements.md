# Improvements

**Counts by category**

CAPABILITY_GAP (1), DEFECT (1), INVESTIGATION (7)

**Counts by severity**

high (2), low (2), medium (5)

**Counts by target version**

Unresolved (7), V8.1 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle confirmation and recovery exhaustion

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Asteroid Capitalist spent 82.77% in uncertain lifecycle state, Blarglike 99.74% uncertain, and Cavebots 100% uncertain; none recorded active gameplay time. Off Line spent 98.6% in recovery_exhausted and ABTI E-02 reports exhaustion for 295.409/299.600 seconds. The register says V81-05 remains open pending positive active evidence, bounded recovery, and CPU fallback under uncertainty.

**Source**

Run `data/experiments/V8.3/20261203_1324`, Off Line episode `20261203_1324_r01_off_line`: `agent_observations/observation_000000.png`, `observation_000021.png`, `model_responses.jsonl`, `inputs.jsonl`, `decisions.jsonl`, and `trace.jsonl`. In `harnesses/lifecycle.py`, `_consume_ocr` retains OCR while its perceptual-hash distance is at most 0.12 (lines 583–609); the startup-hash title fallback is in `observe` (around lines 805–838); retry exhaustion and state-dependent CPU eligibility are around lines 907–978. In `harnesses/hybrid.py`, lifecycle ownership arbitration and fallback to the CPU plan are around lines 3413–3482. The authoritative V8.1 acceptance criteria are in `docs/roadmap.md` lines 226–231; the issue remains open in `docs/abti-issues.md` lines 37–58.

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

In Off Line, the saved startup screenshot shows “press space to start.” The initial lifecycle response arrived 5.76 seconds after its request and classified only the title screen, with a Space action. The trace records three dispatched Space attempts, then `recovery_exhausted` at 4.41 seconds. Observation 21 at that time visibly shows gameplay underway (score 23), while the lifecycle decision still reports “unchanged startup frame.” CPU actions are dispatched and completed from that observation onward. In Blarglike, the supplied trace likewise shows CPU resuming after lifecycle state becomes uncertain. The Off Line trace confirms three attempts, despite the supplied E-02 summary saying zero; that counter discrepancy remains unresolved.

**Cause assessment**

For Off Line, the startup-state guard appears to mistake a changed gameplay frame for an unchanged startup frame: the saved screenshot changes from the title to active play, but lifecycle remains `title` and exhausts its three-attempt limit. The delayed lifecycle response reinforces the stale title classification and contains no active finding. The runtime resumes ordinary CPU actions after exhaustion; it also resumes them in uncertain state when no lifecycle action or recovery owns the slot. The trace and implementation establish this Off Line mechanism, but do not establish the specific evidence failure for every other affected game.

**Confidence**

High for Off Line recovery exhaustion and CPU fallback; medium for the stale perceptual-hash explanation because the saved trace does not expose the hash values or OCR source used at observation 21. Incomplete for the separate active-confirmation causes in Asteroid Capitalist, Blarglike, and Cavebots.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F2", "F7"], "justification": "The V8.1 roadmap explicitly covers visual lifecycle recognition, bounded recovery, uncertainty fallback, and marks V81-05 acceptance as a progression blocker. This run confirms the blocker remains: Off Line visibly enters gameplay without active lifecycle confirmation, and evidence for all affected games is not yet resolved.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

The Off Line trace supports a likely perceptual-hash collision or stale startup evidence, but does not log the comparison values needed to prove which guard kept `title` active. The current artifacts examined do not identify the distinct cause in Asteroid Capitalist, Blarglike, and Cavebots. The E-02 count of zero attempts conflicts with three dispatched, trace-confirmed Space presses.

**Proposed change**

Review the startup title guard and its perceptual-hash comparison so a changed gameplay frame cannot keep stale title evidence alive. Use frame-change or other agent-visible transition evidence to invalidate the startup classification, then allow a current active finding to promote the state. Keep lifecycle recovery bounded; once uncertain, exhausted, or no longer visibly actionable, allow ordinary CPU decisions and input dispatch. Reconcile the E-02 attempt count against the trace before updating the issue evidence.

**Regression test**

No tests or gameplay were run, as requested. Acceptance should be demonstrated in a successful standard four-game 300-second benchmark: Off Line must transition from the visible title to confirmed active state after its start input; recovery must remain within its configured bound (at most three attempts for the current retry limit); and uncertain state must permit an ordinary CPU decision to dispatch and complete. Record the state transitions, dispatches, and post-dispatch screenshots in the run artifacts.

**Acceptance criteria**

Close V81-05 only when a successful benchmark records positive active evidence and active lifecycle state where play is visible, bounded recovery where instructions visibly apply, and completed ordinary CPU actions while state is uncertain. Resolve the Off Line trace/E-02 attempt-count discrepancy. The current run does not meet that acceptance.

### V81-06 — Rejection cue attribution and penalty effect

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Cavebots

**Evidence**

This run records zero action rejections across all games, and F9-04 has insufficient evidence with zero eligible samples. Prior register V81-06 remains open because the partial V8.1b run had no rejection onset; runtime validation of cue attribution, penalty application, duplicate prevention, and changed CPU selection is still pending.

**Source**

Inspected Cavebots trace around observations 551–569 in data/experiments/V8.3/20261203_1324/episodes/20261203_1324_r01_cavebots/trace.jsonl; viewed agent_observations/observation_000553.png; inspected dispatch collection, attribution, and penalty code in harnesses/lifecycle.py and harnesses/hybrid.py, plus CPU penalty selection in harnesses/cpu/adaptive_explorer.py. The register and roadmap identify V81-06 as an open V8.1 progression blocker.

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

Read-only inspection found a clear rejection cue in Cavebots agent observation 553: “Error: can’t dig here” above an “Unreachable block.” A click-hold at observation 552 preceded it. The cue was recognized in decisions 567–569, but each signature retained source observation 553 and had no associated action. Those decisions recorded no action rejection. Their penalty-effect records show candidate selection changes, but the penalized candidates were already present before the cue, so this does not confirm a cue-caused penalty or selection change. The current run therefore does not establish the requested end-to-end behavior.

**Cause assessment**

Likely stale cue attribution: the delayed recognition retains the cue’s original observation ID, while the attribution path in harnesses/hybrid.py selects eligible dispatches using the current observation’s capture time. At recognition, that can associate an old cue with later actions or leave multiple eligible dispatches ambiguous. The run’s trace does not establish which dispatches the attribution path considered at cue onset, so this remains a supported hypothesis rather than a confirmed runtime cause.

**Confidence**

Medium for the stale-observation mismatch as a likely cause; high that this run does not confirm a target-specific penalty, duplicate prevention, or cue-driven CPU selection change.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F4", "F8", "F9"], "justification": "The V8.1 roadmap explicitly includes cue-to-dispatch correlation and contextual penalty effects, and its acceptance requires confirmed rejection to change matching action selection. V81-06 remains an open progression blocker; this investigation does not change the persistent register.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "V8.1"}

**Remaining uncertainties**

No fresh cue-onset-to-penalty runtime chain is present. The trace shows delayed recognition of the screenshot-553 cue, but does not provide enough direct evidence to prove the attribution timestamp mismatch caused the missing penalty. Persistent-cue duplicate prevention and causal CPU-selection change remain unverified.

**Proposed change**

Preserve the cue’s source observation and capture timestamp through recognition. Resolve causal dispatches against that source timestamp, require exactly one supported physical dispatch across all hints, then apply one target-specific 0.8 penalty keyed by cue onset/dispatch. Do not penalize on persistent observations; expose the attributed penalty and counterfactual selection in trace evidence.

**Regression test**

Use a saved or synthetic trace fixture with the observation-553 cue and its preceding dispatch, followed by later unrelated clicks before recognition. Confirm attribution selects only the source-time dispatch; repeated presentations of the same cue add no penalty; unrelated candidates remain at zero penalty; and the next eligible CPU selection differs from the unpenalized counterfactual. No tests or gameplay were run for this investigation.

**Acceptance criteria**

For one fresh, uniquely supported rejection onset, trace evidence must link cue source observation and capture time to exactly one preceding physical dispatch, record exactly one 0.8 penalty for that target, show zero penalty for unrelated candidates, show no additional penalty while the cue persists, and show the next eligible CPU choice differs from its unpenalized counterfactual. Verify the full chain in a fresh runtime trace before closing V81-06.

## Optimization opportunities

No issues recorded.

## Required investigations

### ABTI-B03 — Score normalization or aggregate calculation mismatch

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

ABTI B-03 fails, stating score normalization or aggregate does not match the official calculation. The run reports aggregate 0.13045 and 4/4 scored coverage, but the supplied check has no detailed evidence identifying which score or calculation is incorrect.

**Source**

Read-only inspection of `tools/abti/checks.py` (B-03 comparison), `gca/gga.py` (normalization and unweighted mean), `gca/gga_benchmark.py` (`_mean` and results serialization), `data/experiments/V8.3/20261203_1324/results.json`, and `docs/roadmap.md`. No gameplay, screenshots, tests, or file modifications were needed for this numerical question.

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

complete

**Confirmed evidence**

In `results.json`, all four raw scores normalize to their stored per-game values using the official formula: Asteroid Capitalist 210/5760 = 0.0364583333; Blarglike (1−1)/(902−1) = 0; Cavebots 272/600 = 0.4533333333; Off Line 25/781 = 0.0320102433. Their unweighted mean is 0.1304504774861289, matching the run aggregate. The benchmark-level aggregate is 0.13045. `gga_benchmark.py` computes that value with `_mean`, which rounds to six decimal places; the resulting float omits the trailing zero. B-03 compares it to the unrounded mean with absolute and relative tolerances of 1e-7, so the 4.77e-7 rounding difference triggers the failure.

**Cause assessment**

B-03’s tolerance is tighter than the benchmark writer’s six-decimal aggregate rounding. The mismatch is in the benchmark-level aggregate comparison; no per-game normalization or run-aggregate mismatch is indicated.

**Confidence**

High. The saved result values, official normalization formula, aggregate formula, writer precision, and check tolerance account for the reported mismatch.

**Updated classification proposal**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F8"], "justification": "The ABTI scoring check rejects a correctly rounded benchmark aggregate because its tolerance is tighter than the writer’s precision. This is a low-severity validation defect; the authoritative roadmap provides no supported milestone association for correcting this generic score-check behavior.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Remaining uncertainties**

None material to identifying the mismatch. The persistent issue register was not changed.

**Proposed change**

Make B-03 account for the benchmark writer’s six-decimal rounding when comparing the top-level aggregate, or preserve the unrounded aggregate in results. Keep per-game normalization and per-run aggregate checks at their existing precision. The roadmap does not identify a milestone for this generic benchmark-check precision issue, so the association remains Unresolved.

**Regression test**

Read-only calculation confirms the four stored normalized scores and their mean match the official formulas. No tests were run, as requested.

**Acceptance criteria**

For the saved case, B-03 passes with no per-game or per-run errors when the top-level value is the six-decimal representation of the mean 0.1304504774861289. Add a deterministic check covering six-decimal rounding at its maximum expected difference (0.0000005), while still failing a value that differs beyond the documented rounding allowance.

### ABTI-E01 — Lifecycle uncertainty telemetry gap

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Evidence**

ABTI E-01 warns of lifecycle uncertainty, but its supplied evidence rows have null event, timestamp, elapsed time, episode, and artifact. Per-game lifecycle summaries show substantial uncertain time and no active gameplay in these games, but do not establish the specific E-01 recovery branch described by the check.

**Source**

Read-only inspection of `tools/abti/checks.py` E-01/E-02 calculation, the lifecycle event emission condition in `harnesses/hybrid.py`, lifecycle records in the three named episode traces, and V8.1 roadmap text. No gameplay was run and no files were modified.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

incomplete

**Confirmed evidence**

E-01 warns via the duration branch: it aggregates `lifecycle_state_seconds` for `uncertain`/`unknown` and emits per-game occurrences, which explains their missing event, time, episode, and artifact fields. The relevant traces do retain some lifecycle evidence: Asteroid Capitalist has `unknown->uncertain` at 0.236s and `uncertain->active` at 248.258s; Blarglike has `unknown->title` at 0.228s, including a `press_key r` action, then `title->uncertain` at 1.013s; Cavebots has `unknown->uncertain` at 0.238s and repeated uncertain-state evidence later. The records say “no positive gameplay or lifecycle evidence”; they do not identify a recovery-exhaustion branch. The initial trace records inspected contain no screenshot artifact path.

**Cause assessment**

The established gap is attribution in ABTI’s E-01 report: it classifies aggregate state durations, discarding episode and interval/event provenance. Runtime telemetry does capture some lifecycle transitions and uncertainty evaluations, but the logger is conditional (transition, positive gameplay evidence, or visual match), so it does not provide a continuous event stream from which all uncertain-duration intervals can be reconstructed. Evidence supports prolonged uncertainty; it does not establish that a recovery branch caused E-01.

**Confidence**

High that E-01 is triggered by aggregate uncertain/unknown duration and that report construction drops provenance; medium on complete runtime-event coverage because only targeted trace intervals were inspected. Exact causal recovery branches are unconfirmed.

**Updated classification proposal**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "E-01’s provenance loss is confirmed in the ABTI aggregation/report path, while lifecycle state and some transitions are already recorded at runtime. V8.1 covers lifecycle management but its authoritative scope does not specifically establish E-01 interval attribution as an acceptance item; no supported roadmap association is confirmed.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The event evidence confirms initial uncertain transitions for all three games and a later active transition for Asteroid Capitalist, plus a title-to-uncertain transition for Blarglike. It does not establish every interval boundary or recovery branch behind the aggregate warnings. The inspected records provide no screenshot artifact references, so visual confirmation of those transitions is unavailable. The investigation is therefore incomplete on exact per-game branch attribution.

**Proposed change**

For each E-01 occurrence, persist episode ID, game ID, lifecycle state, interval start/end elapsed time, duration, and the trace event IDs that establish its boundaries. Emit a lifecycle event when state changes and when a recovery action is attempted, dispatched, confirmed, fails, or exhausts; link observations and screenshot artifact paths when available. Derive the E-01 warning from these intervals while retaining aggregate totals, and distinguish unobserved intervals from confirmed state time.

**Regression test**

No test was run, as requested for this read-only investigation. Validate the proposed correction offline against saved traces: every E-01 warning must link to at least one episode and trace event; interval durations must reconcile with the summary state seconds within 0.1s per episode; recovery-attempt, dispatch, outcome, and exhaustion fields must be explicit or marked unavailable.

**Acceptance criteria**

For every E-01 occurrence, the report provides non-null episode and interval provenance, lifecycle state, event IDs, and available observation/screenshot references. Summed attributed uncertain/unknown intervals reconcile to the existing per-game totals within 0.1 seconds. Recovery-branch attribution is claimed only when a trace event explicitly records that branch; otherwise it is reported as unresolved.

### ABTI-R06 — Inference, cancellation, or response parsing failures

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist, Blarglike, Off Line

**Evidence**

ABTI R-06 warns that inference failure, unexpected cancellation, or response parsing failure occurred and supplies representative events from these three episodes. Episodes still completed with zero reported execution errors and decision timeouts; the evidence does not disambiguate failure types or show impact on scores.

**Source**

Run 20261203_1324, check R-06 event references.

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V8.3

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the check groups inference failure, cancellation, and parsing failure without identifying which occurred for each event.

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

### V81-02 — Missed decision boundaries

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

ABTI R-04 reports 1,434 missed decision boundaries. The benchmark has zero decision timeouts and execution errors; aggregate observation-to-action p95 is 0.738 s. Prior register V81-02 includes V81-04 as an alias and records earlier boundary overruns.

**Source**

Run 20261203_1324, check R-04 and metrics.latency_s; docs/abti-issues.md entry V81-02.

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V8.3

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established. The supplied evidence reports missed boundaries but does not attribute them to a specific latency or scheduling cause.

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

### V81-03 — Score regressions against V8.1b

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Aggregate score is 0.13045 versus compatible V8.1b 0.168956 (delta -0.038506); all four games regressed, with deltas -0.039931, -0.001110, -0.040000, and -0.072983 respectively. Prior register V81-03 tracks score regressions; V8.1b is the compatible scored reference in the supplied evidence.

**Source**

Run 20261203_1324, references and regressions; docs/abti-issues.md entry V81-03.

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V8.3

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Not established; the benchmark identifies outcome differences but does not show their cause.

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

### V82-01 — Objective-linked indicator discovery

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F1, F2, F8

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

ABTI V82-01 warns that valid objective-linked indicator discoveries were 0/0. The response mode disables structured objectives (F1-01 is NOT_APPLICABLE), so no eligible indicator discoveries were available to assess. The register notes V8.2 gameplay validation is pending, not that this is a confirmed defect.

**Source**

Run 20261203_1324, checks V82-01 and F1-01; docs/abti-issues.md V8.2 implementation status.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No structured objective evidence was enabled for this coaching response mode, leaving the check without eligible discoveries.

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

### V82-02 — Objective reward evidence unavailable

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F1, F8, F9

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Evidence**

Checks V82-02 through V82-10 are all INSUFFICIENT_EVIDENCE; the run lists them as missing evidence. The benchmark used V8.1b-coaching and objective_reward_mode coach, while F1-01 states structured objectives are disabled for this response mode. No supplied evidence establishes measurement integrity, temporal consistency, reward semantics or attribution, learning influence, duplicate prevention, evaluator isolation, extraction latency, or reward/progress alignment.

**Source**

Run 20261203_1324, checks V82-02–V82-10, missing_evidence, and F1-01; docs/abti-issues.md V8.2 implementation status.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run did not provide eligible objective reward pipeline evidence; the checks therefore cannot establish correctness or failure.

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
