# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (7)

**Counts by severity**

high (4), medium (3)

**Counts by target version**

Unresolved (7)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### NEW-BLARGLIKE-STARVATION — Blarglike has two prolonged action-starvation windows

**Consolidated issue IDs**

NEW-BLARGLIKE-STARVATION

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed, blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

R-09 records gaps of 12.0 s and 8.4 s: observations gga-1:blarglike:16–252 and gga-1:blarglike:264–424; event IDs fd902dbfe7d6498aa23e8ef9d3d4da67 and d578e96782ab437b87b1e95b5302c9bd. The first has no preceding execution; the second references execution 813fef3fa32948a98f46259392abe556. Both are marked lifecycle_owned=false. The evidence does not identify why valid proposals did not result in dispatch.

**Source functions**

Trace: episodes/lumine2_four_games_60_seed67_dynamic_prompt_01_r01_02_blarglike_blarglike/trace.jsonl; relevant events fd902dbfe7d6498aa23e8ef9d3d4da67, 2c5cc41de65647d1b1b660fd08f3f578, c714fa37ebe14ea497d0c191f3bedce3, d578e96782ab437b87b1e95b5302c9bd, 217d35f8274b4879910fde94ec9a2467 and 45b381d3e1fd42d2b56b4d6293d6210d. Observations: gga-1:blarglike:16, :252, :264 and :424. Screenshots: episodes/lumine2_four_games_60_seed67_dynamic_prompt_01_r01_02_blarglike_blarglike/screenshots/frame-000000016.jpg, frame-000000252.jpg, frame-000000264.jpg and frame-000000424.jpg. Relevant source functions: agents/gga_adapter.py::_physical_input_events and agents/gga_adapter.py::canonical_actions_to_gga.

**Root cause**

The immediate shared cause is that the decision stream repeatedly supplied sequences containing no key or button input, so there was nothing to dispatch. The adapter’s canonical_actions_to_gga translates sequences, while _physical_input_events records physical dispatches for actual keys, buttons, movement or scroll. The underlying reason the decision policy chose neutral actions despite the visible start prompt remains unestablished.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The trace establishes delayed actionability in the decision output, but does not establish the policy-level cause or an implementation defect to patch. The authoritative roadmap milestone cannot be supported from the supplied evidence.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Investigate the decision-policy path that emits repeated empty sequences while the observed screen displays a start prompt. If confirmed as a runtime defect, ensure a visible actionable prompt does not repeatedly yield neutral proposals; retain dispatch-side checks that only count actual input as dispatched.

**Regression test**

Add a trace-backed regression using the two retained pre-action screenshots and deterministic decision fixtures: verify that a start-prompt state does not produce repeated neutral sequences, and that every reported dispatch has a corresponding non-neutral action and input.dispatched event. Include a neutral-action control case to confirm it is not falsely counted as dispatched.

**Measurable acceptance criteria**

On both reproduced decision fixtures, the start prompt produces an executable key action within the next decision; no more than one consecutive neutral proposal occurs while that prompt remains visible. Every executable proposal has a matching dispatch record, and neutral proposals produce none. Measure the proposal-to-first-dispatch interval and require it to be at most one decision interval.

**Remaining uncertainties**

Previously established: No exact post-action screenshot was supplied for the Enter and S dispatches, so semantic decision quality and gameplay effect are not assessed. The evidence does not explain why the model produced neutral actions or establish whether this is a policy defect versus inconclusive model behavior.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V81-02 — Decision-boundary misses and timeouts remain unexplained

**Consolidated issue IDs**

V81-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

All four games; this run records 148 decision timeouts, including 43 in asteroid_capitalist, 22 in blarglike, 56 in cavebots, and 27 in off_line.

**Trace evidence**

R-05 reports 148 decision timeouts and zero execution errors; R-04 reports zero missed boundaries. Decision timeouts are therefore observed, but this evidence does not attribute them to a phase or establish their effect on gameplay. The register identifies V81-02 as the existing investigation for decision-boundary overruns.

**Source functions**

Read-only inspection of `episodes/*/trace.jsonl` and `agents/gga_adapter.py`. Representative trace evidence: asteroid_capitalist event `ec9e9e7e2a1747cca48dbfe2e79a107d` / observation `gga-1:asteroid_capitalist:8` with inference attempt `cc12e9afbe804aef8f47cd6fb7e06b47`; asteroid_capitalist timeout `36f368f88d404897afbf38bb337987ab` / observation `gga-1:asteroid_capitalist:44` with late-result discard `1d903aa741d849ceadebcb582f2d2f4c`; blarglike timeout `43ca47771df1434585345b2932a8af31` / observation `gga-1:blarglike:8`; cavebots timeout `9eb9c372813a42feb6c27dcd1e72c1b0` / observation `gga-1:cavebots:8`; off_line timeout `c46d029cf69e44249f24958daff1bb78` / observation `gga-1:off_line:40`. Source functions: `GGAAgentAdapter.step`, `_decide`, `_emit_decision_timing`, `_pending_lumine_fallback` in `agents/gga_adapter.py`.

**Root cause**

Attribution is to the asynchronous GCA decision call as a whole, not a narrower model phase: `GGAAgentAdapter.step` waits on `future.result(timeout=decision_timeout_s)` while `_decide` awaits the harness decision, and Lumine inference attempts are recorded for 147 timeouts. The trace does not split the 200 ms budget into prompt composition, inference, and other harness work, so the exact subphase remains unresolved. On timeout, the adapter may return a Lumine fallback or skip; the trace contains no same-observation dispatch for the timed-out decisions. Late results may be discarded when too slow or when state changes.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The responsible decision call is identified and timed-out observations have no matching action dispatch, but the trace lacks subphase timing and cannot establish whether prior held inputs preserved gameplay action. Further phase instrumentation and action continuity evidence are needed before classifying this as a defect.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Instrument decision subphases with bounded start/end timings tied to the observation ID, including prompt composition, inference, harness post-processing, and timeout status. Make the timeout path explicitly record whether it returned a fallback or skip and correlate any resulting action dispatch to the timed-out observation. Preserve the existing deadline unless measured phase evidence justifies changing it.

**Regression test**

Add deterministic adapter tests with controlled delayed harness/inference futures: one completes within budget, one times out with no prior action, one times out with a valid prior Lumine action, and one completes late after a state change. Assert phase timings and terminal status correlate to the correct observation; fallback/skip outcome is explicit; no stale result dispatches after timeout or state change. This investigation did not run tests.

**Measurable acceptance criteria**

In a controlled trace, every timeout has a correlated phase timing or an explicit `unattributed` duration, a recorded fallback/skip outcome, and an explicit dispatch/no-dispatch terminal record. In the four-game fixed-seed benchmark, report timeout count and per-phase attribution; claim reduced lost actions only when timed-out observations with no action dispatch decrease and held-action continuity is accounted for. Do not infer gameplay-score causality from timeout count or score change alone.

**Remaining uncertainties**

Previously established: The screenshot supplied is for a different Blarglike frame and does not provide exact pre/post evidence for any timed-out decision, so semantic decision quality and causal gameplay effect are not assessed. No decision assessments are included. The 200 ms timeout may be caused by inference or other work inside `_decide`; trace evidence does not distinguish those subphases. The trace shows no dispatch correlated to the timed-out observation, but does not prove that gameplay input ceased if a prior action remained held. No files were changed and no gameplay was run.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

### V81-05 — Lifecycle confirmation and recovery effectiveness remain open

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

All four games

**Trace evidence**

The current run reports missing lifecycle telemetry for every game under R-11; no positive or negative lifecycle conclusion can be drawn. The supplied issue register records V81-05 as unresolved pending live confirmation and bounded recovery evidence.

**Source functions**

Supplied ABTI R-11 results and artifact index for /home/zodrak/gca/data/experiments/V10.2.68-lumine2/lumine2_four_games_60_seed67_dynamic_prompt_01. Source references are empty; no source function was identified or inspected. Memory context used: MEMORY.md:300-319.

**Root cause**

Unresolved. Lifecycle telemetry is absent, so the implementation’s behavior cannot be assessed from this run. The screenshot does not substitute for lifecycle trace evidence.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The supplied evidence confirms missing lifecycle telemetry but cannot determine whether lifecycle confirmation, bounded recovery, or CPU fallback works. Retain the investigation classification pending a successful benchmark with correlated trace evidence.", "roadmap_milestone": "V8.1", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Add bounded authoritative lifecycle events at the runtime state-transition boundary, correlated to episode and observation IDs. Record the evidence and chosen state for positive active confirmation, recovery instruction applicability and attempt count/bound, uncertainty, and CPU fallback selection. Preserve ordinary CPU decisions when lifecycle state remains uncertain.

**Regression test**

Regression coverage should use synthetic traces for: positive active evidence producing active state; visible applicable recovery instructions producing recovery with a finite bound; recovery exhaustion followed by CPU fallback under uncertainty; and absent/ambiguous lifecycle evidence preserving ordinary CPU decisions. Verify event correlation and bounded event volume in each case.

**Measurable acceptance criteria**

A successful benchmark trace must show, with event and observation IDs, (1) positive active evidence followed by active-state confirmation, (2) applicable visible recovery instructions followed by recovery whose attempts do not exceed the configured bound, and (3) an uncertain lifecycle state followed by an ordinary CPU decision. R-11 must report lifecycle samples for each episode where lifecycle opportunities occur. This issue remains unresolved until such trace evidence exists.

**Remaining uncertainties**

Previously established: No lifecycle event IDs, lifecycle observation IDs, or source-file references were supplied. The four trace files were identified by episode ID in the evidence index; only indexed evidence and the referenced screenshot were considered. The screenshot is visual context only and does not support a semantic decision assessment. No decision assessments are included because exact pre/post screenshots and linked lifecycle decision traces are unavailable.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

### V883-01 — Objective and indicator discovery effectiveness remains unverified

**Consolidated issue IDs**

V883-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

All four games

**Trace evidence**

Objective reward mode is disabled and the objective pipeline is not observed in this run. The supplied issue register leaves V883-01 open pending evidence of valid objective commit, indicator tracking, reward attribution, and learning.

**Source functions**

Artifact: data/experiments/V10.2.68-lumine2/lumine2_four_games_60_seed67_dynamic_prompt_01/abti/deterministic-evidence.json, objective_reward_pipeline entries for all four games. No objective trace event IDs, observation IDs, or screenshot paths were recorded. Relevant production functions: HybridController.__init__ in harnesses/hybrid.py (mode configuration); HybridController’s observation path around objective_reward_engine.observe and reward.indicator_measurement emission (around lines 3928–4014); reward and learning event handling (around lines 4066–4189); AdaptiveExplorer.apply_objective_reward in harnesses/cpu/adaptive_explorer.py (eligibility checks and statistic update).

**Root cause**

For these runs, the objective and reward path was disabled, so objective commit, indicator tracking, attribution, and learning were not exercised. This establishes an evidence gap, not a defect in the enabled production path. Whether that path works remains unresolved.

**Roadmap milestone**

V8.8.3

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The only examined applicable development runs have objective reward mode disabled. No enabled-run evidence establishes a defect or demonstrates the full production path. Keep the issue open; do not classify it as a defect or assign a roadmap milestone based on absent evidence.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Run a read-only investigation against an applicable artifact produced with objective_reward_mode=observe, learn, or coach. If none exists, a future explicitly authorized enabled run should emit bounded trace evidence linking objective proposal, validation and commit; indicator registration and valid measurement; reward attribution to candidate, trial and physical dispatch; and the resulting learning update or rejection reason. Keep this investigation open until that evidence exists.

**Regression test**

Regression test the enabled path with synthetic observations and a valid indicator: assert objective commit and indicator registration, a valid measurement, reward attribution with required provenance, and exactly one learning update. Also assert that missing provenance, below-threshold confidence, duplicate events, and disabled mode do not update learning. Verify emitted trace events correlate to the source observation and dispatch. No tests were run.

**Measurable acceptance criteria**

On an enabled applicable run, trace evidence must show at least one committed objective, one registered indicator with a valid measurement, one reward attributed to eligible executed provenance, and one corresponding learning update; each stage must share resolvable event/observation/dispatch identifiers. The regression test must pass the positive case and rejection cases, with duplicate delivery producing no additional update. No gameplay score claim is supported by this investigation.

**Remaining uncertainties**

No enabled run, objective trace IDs, or screenshots were provided or found in the referenced artifacts. Exact runtime configuration provenance for the disabled mode and behavior under an enabled mode remain unverified.

### V81-06 — Rejection penalty attribution has no fresh runtime confirmation

**Consolidated issue IDs**

V81-06

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F4, F8, F9

**Functional groups**

G2, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

cavebots

**Trace evidence**

The current evidence does not report a rejection cue, attributed dispatch, or penalty outcome. The supplied issue register says V81-06 remains open until a fresh runtime onset verifies target-specific penalty behavior and its effect on the next CPU choice.

**Source functions**

Supplied docs/abti-issues.md, V81-06 entry. No current rejection event or implementation function reference was supplied.

**Root cause**

Unresolved: this run provides no eligible rejection-onset evidence to assess the implementation.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### V883-04 — Decision timing attribution remains unverified for this run

**Consolidated issue IDs**

V883-04

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

cavebots

**Trace evidence**

The supplied current-run R-04 result reports zero missed boundaries, while R-05 reports 56 decision timeouts for cavebots. The evidence does not provide phase timings or event IDs for those timeouts. The register’s V883-04 concerns timing attribution and remains open pending trace evidence identifying the dominant cause.

**Source functions**

Supplied ABTI R-04/R-05 results; docs/abti-issues.md, V883-04 entry. No timeout event IDs or implementation function references were supplied.

**Root cause**

Unresolved: the available metrics do not attribute cavebots timeouts to a specific phase.

**Roadmap milestone**

V8.8.3

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### V889-01 — Historical CPU-action cancellation issue lacks current recurrence evidence

**Consolidated issue IDs**

V889-01

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F9

**Functional groups**

G4, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

All four games

**Trace evidence**

The supplied register records V889-01 as a prior issue corrected in code but awaiting live confirmation. In this run R-13 passes with a cancelled fraction of 0.0; terminal execution records are too sparse to confirm the correction’s gameplay behavior or establish recurrence.

**Source functions**

Supplied ABTI R-13 result; docs/abti-issues.md, V889-01 entry. No current cancellation event IDs or implementation function references were supplied.

**Root cause**

No recurrence is demonstrated. The available run also does not provide enough terminal execution evidence to close the prior validation question.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

deferred

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 106 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 35 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 77 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 53 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=106.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=35.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=77.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=53.
