# Improvements

**Counts by category**

CAPABILITY_GAP (4), DEFECT (2), INVESTIGATION (2)

**Counts by severity**

critical (1), high (5), medium (2)

**Counts by target version**

Unresolved (2), V10 (1), V8.8.7 (3), V8.8.9 (2)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

### V889-02 — Lifecycle remains uncertain despite interactive gameplay

**Category**

CAPABILITY_GAP

**Severity**

critical

**Functional areas**

F2, F7

**Affected games**

Off Line

**Evidence**

E-01 reports uncertain/unknown lifecycle for 58.2 of 59.4 seconds (97.98%). E-02 shows no recovery exhaustion, but does not establish active gameplay. The register records the issue as open pending live validation of lifecycle confirmation and CPU fallback.

**Source**

`data/experiments/V10.2/20261207_0708/episodes/20261207_0708_r01_01_off_line_off_line/trace.jsonl` (start dispatch at 0.6 s; repeated uncertain captures and lifecycle decisions through 4.8 s); retained `frame-000000108.jpg` and `frame-000000412.jpg`; `harnesses/lifecycle.py` (activity streak and post-dispatch confirmation logic, approximately lines 1562–1610 and 1700–1745).

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V10

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the episode trace, the 50 ms Space start input was physically dispatched at 0.6 s. Subsequent observations are repeatedly marked `capture_timestamp_uncertain: true`; lifecycle decisions remain `title` through 1.4 s, then `uncertain` with “no positive gameplay or lifecycle evidence.” Retained screenshots show the title/start text at frame 108, while later frames show the active playfield with moving objects and player, despite the lifecycle remaining uncertain. The gameplay score changing in evaluator records is excluded from agent-visible confirmation.

**Cause assessment**

The official GGA frame-delivery path marks captures timestamp-uncertain. The lifecycle code requires certain, post-dispatch evidence for visual-activity confirmation, and explicit title evidence resets the activity streak. In this episode, the persistent title/start text therefore prevented visual activity from confirming active play; once title evidence stopped determining state, uncertain capture timing still blocked confirmation. This explains the failure in this episode, but does not establish whether the same adapter behavior occurs in other runs.

**Confidence**

High for the mechanism in this episode; not confirmed across runs. Evidence: episode trace events around 0.4–4.8 s, the retained screenshots, and `harnesses/lifecycle.py` activity and confirmation gates.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "A concrete runtime evidence/provenance interaction prevented confirmation in this episode. The authoritative roadmap does not associate this official GGA timestamp and lifecycle interaction with a specific milestone; V10 is spatial modelling, so assigning it would be unsupported. The finding remains progression-blocking until live lifecycle confirmation is demonstrated.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The read-only evidence confirms the episode’s failure mechanism but cannot establish whether the timestamp source is wrong for all official GGA frames, or whether another run reproduces it. This is an investigation proposal only; the persistent issue register is unchanged.

**Proposed change**

Correct the official GGA observation timestamp provenance so a delivered frame can be ordered relative to accepted input, or let the lifecycle verifier confirm play from multiple distinct, agent-visible post-input playfield frames despite persistent title text, while retaining explicit terminal-state precedence. Keep evaluator scores out of the gameplay agent’s evidence.

**Regression test**

Read-only investigation only. No gameplay or tests were run. The episode’s visible playfield and timestamp uncertainty support the diagnosis; the screenshot and trace do not establish whether timestamp uncertainty alone would block confirmation after title text disappears.

**Acceptance criteria**

On a retained or new episode where input starts play but title text persists, the agent must classify active within 2 seconds of the first post-input screenshot that visibly shows gameplay, with evidence citing that observation and without evaluator data. Lifecycle uncertainty must then remain below 50% of observed episode time in the applicable benchmark. Separately verify that an uncertain timestamp alone does not falsely confirm a transition when the screenshot remains on the title screen.

### V10-01 — Spatial model gameplay effectiveness and player tracking remain unverified

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F2, F3, F8

**Affected games**

Off Line

**Evidence**

S-01 passed spatial update timing and public-observation provenance checks, while explicitly not establishing visual accuracy. S-02 supports runtime player identity based on six input-to-motion observations but says accuracy requires annotated fixtures. The authoritative roadmap records V10 acceptance as open due to prior absence of player tracks/navigation paths and below-reference score; this run does not provide a compatible standard benchmark or held-out transfer evidence.

**Source**

S-01, S-02; roadmap V10 status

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

The supplied checks establish processing and limited input-grounded identity evidence, not spatial accuracy, navigation, gameplay benefit, or transfer.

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

### V887-01 — Objective indicators do not produce valid measurements or reward learning

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F1, F2, F8, F9

**Affected games**

Off Line

**Evidence**

V82-01 observed zero indicator discovery events; V82-02 through V82-10 had no measurement, reward, attribution, learning, or alignment samples. The register records objective-indicator measurement and reward learning as unresolved, with live verification pending.

**Source**

Episode trace: data/experiments/V10.2/20261207_0708/episodes/20261207_0708_r01_01_off_line_off_line/trace.jsonl (events 657-658, 2018-2036, 2045-2047, 3350-3364, 3369-3372, 4202-4215). Scheduler gates and coaching reservation: harnesses/hybrid.py:2619-2631, 2790-2797. V8.2 scope and acceptance: docs/roadmap.md:275-283. The issue evidence records zero V82-01 discovery events and zero downstream samples.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V8.2

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

complete

**Confirmed evidence**

In the 60-second Off Line trace, objective understanding was routed at 10.4s and committed at 30.8s (request 395585318a0a4c6eaaf1738be84da754). Entity discovery was then routed at 31.0s and completed at 50.0s. Minimal coaching occupied the next slot at 50.2s and returned at 59.2s. There is no indicator-discovery request, discovery/registration event, measurement, reward, attribution, or objective-reward learning event. The inspected screenshots show the Off Line title screen with score/high-score text, including at 10.4s, 30.8s, and 50.8s.

**Cause assessment**

The V8.1c scheduler gates indicator discovery on fewer than two strategic requests since routine coaching (harnesses/hybrid.py:2619-2631). After objective understanding and entity discovery consumed those two slots, the scheduler reserved the next slot for coaching (harnesses/hybrid.py:2792-2797). Because the strategic inference task runs serially and the requests took about 20s and 19s respectively, the 60-second episode ended before indicator discovery could be routed. The reward extraction and learning stages therefore never received an opportunity to run; this trace does not establish a failure inside those stages.

**Confidence**

High for scheduler starvation as the cause in this episode: the request sequence and absence of any indicator request or downstream events are directly recorded. The trace does not establish whether later indicator measurement, attribution, or learning would succeed once discovery runs.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "The observed failure is in strategic scheduling before V8.2 objective reward extraction and learning can execute. V8.2 is the authoritative roadmap association; the roadmap does not establish a corrective target version. This is a proposed classification only and does not update the persistent register.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Remaining uncertainties**

The title-screen screenshots show score text, but the trace does not establish whether it is suitable for a valid indicator definition or whether an active-play screenshot would expose more useful indicators. Downstream measurement, attribution, and learning behavior remains unconfirmed. No register update was made.

**Proposed change**

When the objective model is committed and the reward engine has no registered indicator, let indicator discovery bypass the two-diagnostic coaching reservation and route on the next available strategic slot. Keep registration conditional on the existing schema, objective-link, and current-observation provenance validation. Preserve trace evidence for eligibility, routing, registration, measurement, attribution, and learning so starvation can be distinguished from downstream failures.

**Regression test**

Read-only investigation only. No gameplay was run and no files were modified. The trace is sufficient to confirm scheduler starvation for this episode; it cannot validate a correction or downstream pipeline behavior.

**Acceptance criteria**

A scheduler regression case with a committed objective, no registered indicators, and two prior diagnostic requests must route indicator_discovery on the next available strategic slot rather than routine coaching. In a later authorized gameplay run, trace evidence should show a routed discovery request, at least one valid registered indicator, measurements from successive observations, and—when a measured change is attributable to a recorded physical execution—an attributed reward and one eligible learning update. Verify evaluator-only score data remains absent from gameplay reward inputs.

### V887-04 — Strategic objective and guidance initialization is too slow

**Category**

DEFECT

**Severity**

high

**Functional areas**

F1, F5

**Affected games**

Off Line

**Evidence**

E-05 reports a 10.03-second delay to the objective request, 30.61 seconds to validated objective and actionable guidance, against targets of 2, 15 and 20 seconds respectively. E-04's 30.81-second first committed objective is within its separate 60-second threshold. The issue register records initialization timing as open.

**Source**

E-05 in the supplied issue evidence; retained trace at `data/experiments/V10.2/20261207_0708/episodes/20261207_0708_r01_01_off_line_off_line/trace.jsonl`; strategic request scheduling and commit paths in `harnesses/hybrid.py`. The supplied issue register and roadmap identify V887-04 under V8.8.7.

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

E-05 records an objective request at 10.03 s, validated objective at 30.61 s, and actionable guidance at 30.61 s from the first informative observation. Thus 10.03 s elapsed before the request and a further 20.58 s before objective validation; guidance followed validation by about 0.001 s. In the retained episode trace, strategic scheduling is repeatedly recorded as `task_pending` while another strategic task is busy. The provided trace excerpt does not include the objective request and response events needed to tie that busy interval to the 10.03 s wait or to account for the subsequent 20.58 s.

**Cause assessment**

The observed delay divides between late request scheduling and slow request-to-validation completion. Scheduler contention is a plausible contributor to the first interval, but the available event evidence does not establish which task held the scheduler or what consumed the request-to-validation interval. Guidance generation itself adds no measurable delay after validation in this episode.

**Confidence**

Medium for the timing split; low for the causal attribution. The E-05 measurements establish interval durations, but the relevant request/response trace events were not available to confirm their causes.

**Updated classification proposal**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F5"], "justification": "The supplied register associates this open initialization defect with V8.8.7 and F1/F5. The current evidence confirms the timing miss but does not justify reclassifying it as a V12 policy-optimization issue. This is a proposed classification only; it does not update the persistent register.", "roadmap_milestone": "V8.8.7", "severity": "high", "target_version": "V8.8.7"}

**Remaining uncertainties**

The supplied artifact evidence does not provide the correlated objective request/response/validation events for the measured episode, and the other episode trace has no matching initialization measurements. Therefore the specific cause of scheduler wait and inference/validation time remains unconfirmed.

**Proposed change**

Instrument the first informative observation through objective request eligibility, scheduler selection, inference start/completion, validation, commit, and guidance publication with correlated timestamps and request IDs. If the trace confirms that a nonessential strategic task delays initialization, give initial objective understanding priority or allow it to run independently; if request-to-validation dominates, optimize that inference/validation path. Do not infer either fix from this run alone.

**Regression test**

Using the same initialization timing definition and an instrumented repeat, verify the request is scheduled within 2 s, a validated objective is committed within 15 s, and actionable guidance is available within 20 s of the first informative observation. Record the per-stage durations and scheduler reason so any remaining excess is attributable.

**Acceptance criteria**

On an instrumented Off Line episode, emit correlated evidence for each stage and meet the 2 s request, 15 s validated-objective, and 20 s actionable-guidance targets. Confirm the outcome over repeated episodes before closing the timing issue.

### V889-05 — Tactical recommendations lack attributed outcome evidence

**Category**

CAPABILITY_GAP

**Severity**

high

**Functional areas**

F5, F7, F8, F9

**Affected games**

Off Line

**Evidence**

T-05 reports 142 recommendations, 48 changed CPU decisions, 106 dispatches, and zero outcomes. The register identifies absence of attributed tactical outcomes as an open live-effectiveness question. T-04 shows 143 successful requests with capture-to-arbitration p95 of 0.808 seconds.

**Source**

`data/experiments/V10.2/20261207_0708/episodes/20261207_0708_r01_01_off_line_off_line/trace.jsonl` (tactical records, lifecycle records, no reward or indicator records); retained `screenshots/frame-000000108.jpg`; `harnesses/hybrid.py` lines 3598–3641 and 5676–5706; `docs/roadmap.md` V8.8.9 scope.

**Roadmap milestone**

V8.8.9

**Candidate future roadmap associations**

V8.7

**Target version**

V8.8.9

**Blocks progression**

True

**Investigation status**

incomplete

**Confirmed evidence**

In the Off Line trace, 142 recommendations and 142 selection records produced 57 selected recommendations, 48 marked as changing the CPU choice, and 106 dispatch records. There are 0 `tactical.outcome`, `reward.indicator_measurement`, `reward.event`, or indicator-discovery events. The trace records 298 decisions, 292 in `uncertain` lifecycle and 6 in `title`. A retained screenshot at about 5 seconds still shows the title screen. The evaluator score changes, but it is evaluator-only evidence and cannot establish agent-attributed tactical outcomes.

**Cause assessment**

The attribution path is downstream of objective reward extraction: `hybrid.py` calls `_record_tactical_reward` only for generated `RewardEvent`s, and that function matches an event’s attributed execution IDs to recorded tactical dispatches. No reward events were generated in this episode, so the tactical attribution code had nothing to match. The trace does not establish why no indicator was discovered or whether any recommendation improved play. Repeated dispatches can also correspond to continuing trials, so dispatch count is not an outcome count.

**Confidence**

High for the immediate cause (no reward events were available to attribute); low for the upstream reason indicators were absent and for any gameplay effect.

**Updated classification proposal**

{"blocks_progression": true, "category": "CAPABILITY_GAP", "functions": ["F5", "F7", "F8", "F9"], "justification": "V8.8.9 explicitly includes periodic tactical recommendation influence for outcome collection. This trace confirms the records for selection and dispatch but has no objective reward events to support attribution or effectiveness assessment; the gap remains open.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "V8.8.9"}

**Remaining uncertainties**

The episode does not identify why indicator discovery and reward generation produced no records, nor whether tactical recommendations helped or harmed gameplay. The proposed classification is an investigation result only and does not update the persistent issue register.

**Proposed change**

Ensure an agent-visible, source-grounded objective indicator is discovered and measured, then emit reward events with attribution to eligible physical execution IDs. Preserve the recommendation request, selected candidate, CPU-preferred candidate, and dispatch linkage. Assess effect as an association against the CPU-preferred alternative; do not use evaluator-only scores for agent attribution or claim causal benefit from this trace.

**Regression test**

Read-only trace inspection only; no gameplay or tests run, as requested. The retained trace confirms the attribution prerequisite was absent, but cannot verify the proposed correction or tactical effectiveness.

**Acceptance criteria**

On a future run with applicable indicators, report counts for eligible tactical dispatches, dispatches followed by valid measurements, attributed outcomes by positive/negative/neutral/unknown class, and missing-attribution reasons. Require every emitted tactical outcome to reference an existing reward event and dispatched execution. Report selection-change and outcome coverage separately; assess effectiveness only from matched agent-visible evidence and label the result associative, not causal.

### B-01 — Benchmark configuration does not match the standard profile

**Category**

DEFECT

**Severity**

medium

**Functional areas**

F8

**Affected games**

Off Line

**Evidence**

The run used one custom game for 60 seconds; B-01 expected the four-game standard profile. It is complete for its configured scope, so B-02 passing does not make it a standard version benchmark.

**Source**

Benchmark check B-01; run configuration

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

The benchmark run was configured as a custom subset rather than the authoritative standard suite.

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

### V887-03 — Persistent guidance has no demonstrated objective-progress effectiveness

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F7, F9

**Affected games**

Off Line

**Evidence**

E-06 found 50 applicable guidance events and zero followed by attributed objective progress within 20 seconds. It explicitly reports temporal association, not causation. The register describes objective-progress effectiveness as unverified because attributed rewards were absent.

**Source**

E-06; issue register V887-03

**Roadmap milestone**

V8.8.7

**Candidate future roadmap associations**

V12

**Target version**

V8.8.7

**Blocks progression**

True

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

No attributable progress evidence was available to assess whether guidance influenced objective progress; the supplied evidence does not establish ineffective guidance as the cause.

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

### F6-04 — Macro rejection and expiry reasons are insufficiently evidenced

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F6, F7, F8

**Affected games**

Off Line

**Evidence**

F6-04 reports zero rejection/expiry records available for checking specific reasons. Trace summary separately records rejection reasons including invalid scene/episode, failed applicability, and expiry; it reports two generated macros, zero accepted, and two typed compilation successes. The register contains no matching macro-rejection issue, so this is a newly observed evidence gap.

**Source**

F6-04; trace writer agent metrics

**Roadmap milestone**

Unresolved

**Candidate future roadmap associations**

V8.0

**Target version**

Unresolved

**Blocks progression**

False

**Investigation status**

deferred

**Confirmed evidence**

Unavailable

**Cause assessment**

The summarized rejection/expiry records did not provide the records needed by F6-04 to inspect specific reasons.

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
