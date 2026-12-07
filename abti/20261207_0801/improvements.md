# Improvements

**Counts by category**

CAPABILITY_GAP (6), DEFECT (10), INVESTIGATION (5), OPTIMIZATION (1)

**Counts by severity**

critical (3), high (14), medium (5)

**Counts by target version**

Unresolved (2), V10 (1), V8.1 (4), V8.2 (3), V8.3 (1), V8.7 (3), V8.8.3 (3), V8.8.9 (5)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V81-05 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Historically all four games, especially Off Line; current run Off Line

**Evidence**

Current E-01 reports uncertain/unknown lifecycle state for 35.6 of 59.4 seconds (59.9%). The run has 17 lifecycle transitions and 48 CPU suppressions by lifecycle, while active gameplay time is reported as zero. Historical register evidence also records absent active confirmation and recovery exhaustion.

**Source**

Current artifact: data/experiments/V10.2/20261207_0801/episodes/20261207_0801_r01_01_off_line_off_line/trace.jsonl, especially observations/decisions around 0.4–0.8 s, 4.2–5.8 s, and 59.4–59.8 s; implementation: harnesses/lifecycle.py lifecycle OCR and control_required logic, and harnesses/hybrid.py lifecycle arbitration. Authoritative roadmap: docs/roadmap.md.

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**



**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In Off Line’s current trace, observation.available marks frames as capture_timestamp_uncertain=true from the first observed frame through episode end. Screenshots are retained only selectively in the artifact; most observations have screenshot=null. Lifecycle evidence alternates between title and uncertain, with repeated “no positive gameplay or lifecycle evidence”; OCR sometimes recognizes title on a source frame roughly 0.4 seconds old. On uncertain observations with no lifecycle action, control_required=false and hybrid.cpu_suppressed_by_lifecycle=false: e.g. at 5.6 s a CPU mouse_move is selected, and at 4.2 s an ArrowRight press is selected. On title observations, lifecycle recovery owns the slot and can suppress the CPU action; when its ownership watchdog expires, ordinary CPU execution resumes. Thus ordinary CPU decisions are permitted during uncertainty, but not while a lifecycle transition/recovery action or its ownership is active. The reported 48 suppressions include lifecycle-controlled non-uncertain states and do not establish that uncertainty itself caused suppression.

**Cause assessment**

Prolonged uncertainty is driven by a lack of current positive gameplay evidence in the lifecycle classifier combined with uncertain capture provenance: the official GGA frame adapter labels delivered capture timestamps uncertain, and the trace retains only selected screenshots. The classifier consequently stays uncertain unless OCR or other positive evidence establishes a state; delayed title OCR can temporarily reassert title. Uncertainty alone does not gate ordinary CPU actions. Suppression occurs when lifecycle control is independently required by title/recovery evidence, with a bounded ownership watchdog returning execution to gameplay.

**Confidence**

High for the CPU gating behavior and trace evidence; medium-high for the cause of persistent uncertainty. The implementation path and representative trace intervals agree, but selective screenshot retention prevents a full visual audit of every uncertain interval.

**Updated classification proposal**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The investigation resolves the specific uncertainty-versus-CPU-gating question: uncertainty alone permits CPU decisions. Current trace still lacks positive active-state confirmation and the run is a single-game nonstandard profile; the authoritative roadmap provides no supported association for this lifecycle evidence correction. No roadmap scope or persistent classification is changed.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Remaining uncertainties**

The artifact’s selective screenshot retention prevents confirming the exact visual state in every uncertain interval. This run does not validate active-state confirmation, generalization to the other games, or full acceptance under the standard benchmark protocol.

**Proposed change**

No correction is established as necessary for the specific claim that uncertainty permits CPU decisions. For the unresolved lifecycle evidence gap, improve capture provenance at the official GGA adapter boundary so valid frame capture timestamps are not marked uncertain; retain or emit bounded screenshot references for lifecycle evidence; and ensure gameplay-positive evidence can confirm active state when supported. Keep CPU fallback enabled when state is only uncertain and no lifecycle action is pending. Treat this as a proposal; the investigation did not modify code or the persistent register.

**Regression test**

On a saved trace or synthetic replay, assert that an uncertain observation with no pending lifecycle action has control_required=false, cpu_suppressed_by_lifecycle=false, and the selected CPU action matches the ordinary CPU selection. Separately assert that title/recovery evidence can claim the action slot, and that bounded ownership expiry restores CPU dispatch. In a later authorized standard run, measure uncertain-state seconds, ordinary CPU dispatch rate during uncertain periods, lifecycle-owned seconds, and active confirmation; verify uncertainty does not suppress otherwise eligible CPU decisions.

**Acceptance criteria**

Measurable acceptance: across a successful standard benchmark trace, uncertain observations with no pending lifecycle action have zero lifecycle-caused CPU suppressions and at least one eligible ordinary CPU action is dispatched; lifecycle-owned dispatches are limited to evidenced transitions and bounded recovery; positive active evidence yields active state. Report uncertain seconds and lifecycle-owned seconds from trace selectors. This issue’s historical positive-active confirmation requirement remains unverified by the current single-game run.

### V889-01 — Stagnation may end CPU action trials and cancel execution

**Category**

DEFECT

**Severity**

critical

**Functional areas**

F7, F9

**Affected games**

Historically all four games; current run Off Line

**Evidence**

Historical register evidence records 5,984 stagnation-driven trial ends and 5,955 of 5,971 cancellations in one trace. Current run has 29 completed programs, 31 started and zero canceled fraction among terminal executions (R-13); that does not directly validate CPU action trial behavior.

**Source**

Issue register V889-01; current check R-13 and action accounting R-12

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V12

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical cancellation behavior was corrected in code, but current evidence does not exercise the same CPU trial lifecycle sufficiently to confirm the fix.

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

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Historically all four games; current run Off Line

**Evidence**

Current E-01 reports 59.9% uncertain/unknown lifecycle time and per-game active gameplay time of zero. This reinforces the existing lifecycle issue V81-05; both IDs describe the same unresolved cause and should be consolidated under V81-05.

**Source**

Issue register V889-02; current check E-01 and per-game lifecycle metrics

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

failed

**Confirmed evidence**

Unavailable

**Cause assessment**

Active gameplay confirmation and safe handling of uncertain lifecycle state are not established by this run.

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

### V883-01 — Objective and indicator discovery does not produce validated reward learning

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Historically all four games; current run Off Line

**Evidence**

Current run records no objective reward events or indicator discoveries (V82-01: 0 discoveries; V82-02–10 have no qualifying records). E-04 shows a committed objective at 31.43 seconds, but E-05 reports validated objective and actionable guidance delays of about 31.2 seconds. Historical register traces identify response validation/adapter issues; later fixes remain live-unverified.

**Source**

Read-only trace inspection: `data/experiments/V10.2/20261207_0801/episodes/20261207_0801_r01_01_off_line_off_line/trace.jsonl` (objective initialized at 31.43s; no reward-pipeline events); `data/experiments/V9/20261206_local-score-validation2/episodes/*/trace.jsonl` (accepted registrations and the two Off Line title-state skips). Implementation inspected in `harnesses/hybrid.py` (measurement, attribution, and learning emission path), `harnesses/rewards.py` (asynchronous measurement and lifecycle applicability), and `harnesses/cpu/adaptive_explorer.py` (eligibility gates for learning). Roadmap association checked in `docs/roadmap.md`, V8.2.

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

The current V10.2 run is a single Off Line episode and has no discovery, measurement, reward, or learning events. In the four-game V9 reference, all four games have accepted indicator proposals: Off Line 2/2, Cavebots 3/3, Asteroid Capitalist 2/2, and Blarglike 4/4. However, downstream evidence is absent: Off Line records two measurement skips at 52.4s because lifecycle state was `title`; the other three episodes record no measurement, reward, attribution, or learning events. Thus, valid proposals were registered, but the reference does not show them completing the pipeline.

**Cause assessment**

Not confirmed. The evidence supports a validation gap: proposal registration is established, but no compatible post-registration measurement-to-learning chain is recorded. In Off Line, the observed measurement opportunity was explicitly rejected because the game was in the title state. The evidence does not establish why downstream events are absent in the other episodes or whether the implementation itself is defective.

**Confidence**

High that the supplied artifacts do not demonstrate end-to-end reward learning; low on the underlying runtime cause.

**Updated classification proposal**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F8", "F9"], "justification": "V8.2 is the roadmap milestone for objective-aligned reward extraction and learning. The current and reference artifacts do not validate the complete pipeline, but they also do not isolate a code defect; retain the investigation as blocking until a compatible run establishes or refutes end-to-end operation.", "roadmap_milestone": "V8.2", "severity": "medium", "target_version": "V8.2"}

**Remaining uncertainties**

The V10.2 run is not a compatible validation profile, and the V9 traces provide no downstream measurements for three games without recording why. The cause of those missing records and whether a corrected runtime path works remain unverified. This is an investigation proposal only; no persistent register was changed.

**Proposed change**

No code correction is justified by these artifacts alone. Obtain a compatible run with an accepted indicator registered while gameplay is active, then trace its observation through a valid measurement, a reward attributed to an eligible physical dispatch, and an applied CPU learning update. If that chain stops, correct the first failed transition and retain trace evidence for its request, observation, indicator, execution, reward, and candidate IDs.

**Regression test**

No tests or gameplay were run, per the read-only investigation request. Confirmation requires a compatible benchmark artifact with at least one valid indicator measurement, one attributed reward referencing an eligible physical execution, and one corresponding learning update; verify duplicate prevention and evaluator isolation in the same trace.

**Acceptance criteria**

Confirm end-to-end operation with trace-backed counts of at least 1 valid proposal, 1 valid measurement, 1 attributed reward tied to a recorded physical dispatch, and 1 applied learning update tied to that reward and candidate. Confirm the reward is applied no more than once and contains no evaluator-only data. If no qualifying opportunity occurs, report the result as inconclusive rather than a pass.

### V883-02 — Lifecycle evidence may be stale or insufficient across episodes

**Category**

DEFECT

**Severity**

high

**Functional areas**

F2, F7

**Affected games**

Historically Off Line and cross-game runtime; current run Off Line

**Evidence**

Current run has substantial uncertain lifecycle time (E-01) and zero active gameplay seconds in per-game metrics. It does not show whether stale cross-episode OCR was the cause. Historical register evidence documents stale OCR acceptance and subsequent code correction, with live verification pending.

**Source**

Issue register V883-02; current run check E-01 and per-game metrics

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Current evidence confirms lifecycle uncertainty but does not identify its source or establish cross-episode freshness behavior.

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

### V886-01 — Objective regression protection and reward influence remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F8, F9

**Affected games**

Historically all games; current run Off Line

**Evidence**

Current run reports zero objective reward events, zero learning updates and no directional alignment pairs (V82-04–10). The score is 0.06018, but this custom run is not compatible with the references and cannot establish a regression or improvement.

**Source**

Issue register V886-01; current checks V82-04–10 and B-04

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No objective reward evidence was produced, preventing assessment of whether objective progress influences action selection.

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

### V886-02 — Rejection eligibility impact remains unverified

**Category**

DEFECT

**Severity**

high

**Functional areas**

F4, F7, F9

**Affected games**

Historically all games, with rejection evidence in Cavebots; current run Off Line

**Evidence**

The register records a correction to centralize finite scoring and rejection eligibility, but live rejection effect remains unverified. Current run has zero rejection events and no opportunity to assess selection impact.

**Source**

Issue register V886-02; current run per-game rejection metrics

**Roadmap milestone**

V8.3

**Candidate future roadmap associations**

V8.3

**Target version**

V8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection event was observed to verify that ineligible candidates are excluded from selection.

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

### V886-03 — Visual difference is not confirmed action-effect evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F3, F4, F8, F9

**Affected games**

Historically all games; current run Off Line

**Evidence**

Current spatial checks establish update cadence and input-grounded identity evidence, but S-01 explicitly does not establish visual accuracy. S-02 reports one confirmed identity observation and says accuracy requires annotated fixtures. No objective reward or valid indicator evidence was recorded.

**Source**

Issue register V886-03; current checks S-01, S-02 and V82-01–10

**Roadmap milestone**

V10

**Candidate future roadmap associations**

V10

**Target version**

V10

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run lacks annotated accuracy validation and repeated, uniquely dispatched entity-effect evidence.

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

### V887-01 — Objective indicator measurement and reward learning remain absent

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Historically all games; current run Off Line

**Evidence**

Current run produced zero indicator discoveries and zero measurement, reward, attribution or learning records across V82-01–10. The objective was committed, but the run provides no evidence of indicator-to-reward flow.

**Source**

Issue register V887-01; current checks V82-01–10 and E-04

**Roadmap milestone**

V8.2

**Candidate future roadmap associations**

V8.2

**Target version**

V8.2

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The current run did not exercise a successful objective indicator extraction and attribution path.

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

### V887-02 — Focused strategic requests may crowd out routine coaching

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7

**Affected games**

Historically all games; current run Off Line

**Evidence**

The current run has five model calls and zero inference errors, but the supplied evidence does not provide a request mix by purpose. It cannot verify or clear the historical fairness concern.

**Source**

Issue register V887-02; current run inference metrics

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Current evidence lacks request-purpose scheduling counts needed to assess whether routine coaching receives fair access.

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

### V887-03 — Diagnostic responses may replace or expire persistent gameplay guidance

**Category**

DEFECT

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

Historically all games; current run Off Line

**Evidence**

Current E-06 finds 0 of 44 applicable guidance events followed by attributed progress. The check states this is temporal association only, so it does not prove guidance caused or failed to cause progress. Current evidence lacks direct persistent-guidance replacement/expiry lifecycle validation.

**Source**

Issue register V887-03; current check E-06

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**



**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The run provides no attributable progress outcomes and no direct evidence resolving guidance retention and replacement behavior.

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

### V889-03 — Discovered objective indicators receive no measurements or rewards

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Historically all four games; current run Off Line

**Evidence**

Current run has zero indicator discoveries, measurements, reward events, attribution and learning updates (V82-01–10). This is the same unresolved measurement/reward pipeline cause tracked by V883-01 and V887-01; consolidate these records rather than create separate causes.

**Source**

Issue register V889-03; current checks V82-01–10

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No end-to-end indicator measurement and reward attribution path was observed; current run cannot determine which stage failed.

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

### V889-04 — Historical opportunity, tactical influence and action lifecycle reconciliation gaps

**Category**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Affected games**

Historically all four games; current run Off Line

**Evidence**

Current trace reports 5 requests and 4 responses with one unmatched terminal state (R-07); the missing terminal is an inference response or terminal event. Action accounting has zero faults (R-12), and tactical influence is separately reported. Current evidence does not show a repeated action accounting discrepancy.

**Source**

Issue register V889-04; current checks R-07 and R-12

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**



**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

One inference request lacks a matching response or terminal record; the historical broader accounting issue was corrected but this lifecycle gap remains.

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

### V889-05 — Tactical recommendations lack attributable outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Historically all four games; current run Off Line

**Evidence**

Current T-04 shows 139 successful tactical requests and 138 recommendations; T-05 reports 50 changed CPU decisions and 103 dispatches but zero outcomes. This establishes decision influence without evidence of beneficial or adverse outcomes. It is an extension of the historically unresolved outcome-learning issue.

**Source**

Issue register V889-05; current checks T-04 and T-05

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.8.8

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Recommendation-to-dispatch influence is recorded, but attributed outcome evidence is absent.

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

### B-01-20261207 — Custom one-game run is not a standard benchmark comparison

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

Check B-01 failed because the run used only Off Line; the declared standard profile expects Asteroid Capitalist, Blarglike, Cavebots and Off Line. This run is a custom 60-second subset, so its aggregate and reference deltas do not establish a standard-version comparison.

**Source**

Run 20261207_0801, config and check B-01

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**



**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

not_required

**Confirmed evidence**

Unavailable

**Cause assessment**

The benchmark was configured with a single-game subset and 60-second duration.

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

### V883-05 — Persistent rejection cues may be re-credited

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F4, F9

**Affected games**

Historically Cavebots; current run Off Line

**Evidence**

The register records a cue-deduplication correction but leaves runtime confirmation pending. Current run has zero action rejections and cannot validate persistent-cue deduplication.

**Source**

Issue register V883-05; current run per-game rejection metrics

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**

V8.3

**Target version**

V8.8.3

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No qualifying rejection cue occurred in the current evidence.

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

### V887-04 — Strategic objective and actionable guidance initialization is too slow

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Historically all games; current run Off Line

**Evidence**

Current E-05 reports objective request delay 10.05 seconds, validated objective delay 31.23 seconds and actionable guidance delay 31.23 seconds, above the stated 2, 15 and 20 second targets. E-04 reports first committed objective at 31.43 seconds.

**Source**

Issue register V887-04; current checks E-04 and E-05

**Roadmap milestone**

V8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The strategic initialization path produces validated objectives and actionable guidance after the recorded timing targets.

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

## Required investigations

### V81-06 — Recognized rejection cues do not yield validated target penalties

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F4, F8, F9

**Affected games**

Historically Cavebots; current run Off Line

**Evidence**

The register records historical rejection matches without penalties and requires a fresh cue-to-selection chain. Current Off Line reports zero action rejections, so this run provides no new opportunity evidence.

**Source**

Issue register V81-06; current run per-game rejection metrics

**Roadmap milestone**

V8.1

**Candidate future roadmap associations**

V8.3

**Target version**

V8.1

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

Historical penalty failure remains unresolved; no qualifying rejection onset occurred in this run.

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

### V883-04 — Missed-boundary cause remains unmeasured

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Affected games**

Historically Cavebots; current run Off Line

**Evidence**

Historical register evidence attributes Cavebots misses to recognition and CPU selection but leaves the issue open. Current R-04 records zero missed boundaries, so no current phase attribution is available.

**Source**

Issue register V883-04; current run check R-04

**Roadmap milestone**

V8.8.3

**Candidate future roadmap associations**



**Target version**

V8.8.3

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No missed-boundary event occurred in this run; the historical failure needs compatible reproduction to assess later corrections.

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

### F6-04-20261207 — Macro rejection evidence lacks specific reason records

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7

**Affected games**

Off Line

**Evidence**

F6-04 is INSUFFICIENT_EVIDENCE with zero qualifying records. Trace metrics report a macro rejected, one expired macro, and rejection reason counters including scene/episode invalidation, applicability failure, expiry and response parse error; the check still has no specific-reason records to assess.

**Source**

Current check F6-04 and trace writer metrics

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

The check's qualifying rejection-reason evidence was not emitted or retained for the records it needs to classify.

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

### V81-02 — Decision boundary overruns and missed-boundary attribution

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Affected games**

Historically Cavebots and Asteroid Capitalist; current run Off Line

**Evidence**

Historical register evidence records missed boundaries and phase attribution gaps. The current run has zero missed boundaries (R-04), so it neither reproduces nor resolves the historical issue.

**Source**

Issue register V81-02; current run check R-04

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

Historical cause was not established; current evidence does not reproduce the failure.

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

### V81-03 — Historical score regressions lack causal explanation

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8

**Affected games**

Historically Asteroid Capitalist and Cavebots

**Evidence**

The register records regressions against V8.0-corrected and calls for matched trace analysis. The current Off Line-only run cannot update those game findings; its reference comparisons are explicitly incompatible.

**Source**

Issue register V81-03; current run checks B-04 and references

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

No trace-backed behavioral cause was established in the supplied evidence.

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
