# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (1), low (1), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V10296-03 — Enabled spatial model produced no spatial world-state evidence

**Consolidated issue IDs**

V10296-03

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F2, F3

**Functional groups**

G2

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The run configuration enables spatial_world_model, autonomous_object_discovery, and robust_spatial_correlation, but checks S-01 and S-02 report no spatial.world_state events or input-grounded spatial identity events. Each game's G2 diagnostics report zero spatial snapshots and missing runtime gate diagnostics. The supplied evidence does not determine whether the capability failed, was not activated, or its evidence was not recorded.

**Source functions**

`agents/gamescaling.py:1038-1053` (`make_gamescaling_policy`) constructs the adapter without spatial components; `agents/gamescaling.py:709-730` (`GameScalingCPUAdapter.decide`) handles lifecycle decisions; `agents/gga_adapter.py:1586-1656` records the selected mode/controller. By contrast, `harnesses/hybrid.py:2059-2066` initializes spatial components and `harnesses/hybrid.py:8238-8304` submits visual frames and emits `spatial.world_state`. Artifact evidence: `abti/deterministic-evidence.json` records the selected agent/configuration and NOT_EXERCISED status; asteroid_capitalist trace lines 2, 5-7, and 57 contain the cited observation, decision, feedback, and input events.

**Root cause**

The enabled flags were recorded in benchmark configuration but were not wired into the selected GameScaling runtime. `make_gamescaling_policy` constructs `GameScalingCPUAdapter` with an `AdaptiveExplorer` and lifecycle manager only; the adapter does not construct or call a `SpatialWorldModel` or `SpatialUpdateWorker`. Spatial submission and `spatial.world_state` emission exist in the HybridHarness path, which this run did not select. Thus spatial processing did not execute in this run; the missing events reflect an agent/configuration integration gap, not evidence of a spatial algorithm failure or a trace writer failure.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F2", "F3"], "justification": "The run advertised spatial capabilities as enabled although its selected GameScaling factory does not instantiate or invoke spatial processing. This is a runtime/configuration integration defect within the existing V10 spatial scope.", "roadmap_milestone": "V10 Spatial/world modelling", "severity": "medium", "target_version": "V10.2.96-gamescaling-direct-fresh-proposals"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Make effective capability configuration agent-aware. Either wire the configured spatial worker into the GameScaling observation path and emit bounded spatial evidence for accepted snapshots, or reject/record these spatial flags as unsupported for `agent=gamescaling` until that integration exists. Do not report these capabilities as enabled for a runtime that cannot execute them.

**Regression test**

Add a regression test for `make_gamescaling_policy` with spatial capabilities enabled: deliver a valid screenshot observation and verify the adapter processes it and emits a `spatial.world_state` event correlated to that observation. Add a second case with a confirmed input dispatch and verify the resulting identity evidence preserves the dispatch provenance. Also test that unsupported agent/configuration combinations fail validation or are recorded as disabled.

**Measurable acceptance criteria**

For a diagnostic run using GameScaling with spatial capabilities declared enabled, each accepted screenshot must produce a correlated `spatial.world_state` event with finite `processing_ms`; at least one identity event must include input-dispatch provenance when confirmed input exists. If the runtime does not support spatial processing, its effective configuration and capability-health report must show disabled/unsupported rather than enabled with activation opportunities. No gameplay-score claim is established by this investigation.

**Remaining uncertainties**

No semantic decision assessment is made: the cited evidence does not establish gameplay appropriateness or causal outcome. The finding establishes that spatial processing was not invoked in this run’s selected agent path; it does not determine whether spatial modelling would work correctly after integration. No files were changed and no gameplay was run.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10296-01 — Asteroid Capitalist score regression and dispatch gaps need causal attribution

**Consolidated issue IDs**

V10296-01

**Related findings / functional areas / groups**

asteroid_capitalist:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

The compatible 300-second reference scored 0.09375 normalized versus 0.0 in run 20261217_0753. The run reports 40 inter-dispatch gaps over 1 second, a maximum gap of 9.6 seconds, and 140 confirmed physical actions. The supplied finding references are b36aa8f39ce44b0c9c6e85fdea5c276d, ae953671f3aa422fa6e62a0e342a2feb, d91c6e98d702401594140ff3d401be4f, cbc424382fc744b7ae753e78c32581fa, e76a6d396aa4478080e67e5876b39ebf, 32c9aee489534fdf98439ea1c1c19977, 9a54ba2377ee4cfba4fe472737afca87, and 35e79ae9fe1840339a55b82878728977. The evidence does not establish whether held input spans the gaps or whether a decision path suppresses executable actions.

**Source functions**

`agents/gamescaling.py`: `GamescalingController.decide` selects CPU actions only when grounded and eligible, otherwise reaches fallback; lifecycle handling selects lifecycle actions or wait. `agents/gga_adapter.py`: `_skip` converts a skip decision. Trace contains no evidence identifying an executable candidate rejected at the cited skip.

**Root cause**

The sampled gap contains a short input followed by an explicit skip, so it is not explained by a continuously confirmed held input. The trace does not establish whether the skip suppressed an available executable action or whether no eligible action existed. Root cause of the gap pattern and score regression remains unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F8"], "justification": "The sampled evidence rules out a confirmed hold across one cited gap but does not demonstrate that an executable action was suppressed or establish the cause of the broader gaps. No classification change is supported.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument each skip/wait decision with bounded reason fields stating whether a grounded executable action existed, its eligibility result, and the controller branch that selected skip/wait. Ensure a grounded eligible action is dispatched or record the explicit suppression reason. Preserve accurate held-input state through execution terminal events so dispatch gaps can be classified against actual input intervals.

**Regression test**

Add a focused regression test using a trace-backed controller fixture: (1) a confirmed short key input followed by skip must not be classified as a sustained hold; (2) a grounded eligible candidate followed by skip must emit an explicit suppression reason and fail the test unless dispatched; (3) an ineligible or absent candidate may skip with a recorded reason. No test was run during this read-only investigation.

**Measurable acceptance criteria**

For every >1 s inter-dispatch gap, traces identify whether input was confirmed held for the interval, whether an executable grounded action was available, and why no dispatch occurred. Regression tests cover held-input, executable-suppression, and no-eligible-action cases. Any gameplay score impact remains unvalidated until a matched benchmark is run.

**Remaining uncertainties**

Previously established: Only the referenced trace windows were inspected. The trace’s short-lived held-state reports establish dispatch/execution records, not continuous browser input state between observations. Exact pre/post screenshot evidence was not retrieved, so no semantic decision-quality assessment is made. The aggregate score comparison does not establish causality.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V10296-02 — Blarglike score regression and dispatch gaps need causal attribution

**Consolidated issue IDs**

V10296-02

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The compatible 300-second reference scored 0.003329633740288568 normalized versus 0.0022197558268590455 in run 20261217_0753. The run reports 13 inter-dispatch gaps over 1 second and a maximum gap of 5.6 seconds. Supplied finding references: a5b964785dfb444f9a02cf370793def9, 35de796391ba41c880ebad867409dfbc, 29ea110cadd34e558c1bd3e650bf88b7, 11ba457503734a208830de46c84b266e, 7bfd7a45859746e7b73c059926bf4b86, da07fce4addc40b2a8c3d457f831bf2f, db35f76b9f43412ca2be7f99cf7f0b61, and 9a142d3af55946eeb58d0dd46f2370aa. No causal link between gaps and score is established.

**Source functions**

No repository source function or line references were supplied; run evidence package: data/experiments/V10.2.96-gamescaling-direct-fresh-proposals/20261217_0753/abti/staged-investigation/evidence-package.json

**Root cause**

Unresolved: trace-level gap interpretation and score cause are not established by supplied evidence.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

timed_out

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### V10296-04 — Selected behavior visual outcomes were not assessed

**Consolidated issue IDs**

V10296-04

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

low

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist, blarglike, cavebots, off_line

**Trace evidence**

The G3 finding reports behavior transitions across all four games but zero sampled assessment windows and zero windows with both pre-action and post-action screenshots. Counts were 275, 1036, 1293, and 1223 transitions respectively. The supplied behavior samples contain no usable event IDs or behavior names (shown as None), and no component behavior windows or attached visual evidence were supplied. This supports an evidence gap, not a judgment that selected behaviors were ineffective.

**Source functions**

Read-only evidence: `data/experiments/V10.2.96-gamescaling-direct-fresh-proposals/20261217_0753/episodes/20261217_0753_r01_03_cavebots_cavebots/trace.jsonl` sequences 84, 90, 98, 101; screenshot `data/experiments/V10.2.96-gamescaling-direct-fresh-proposals/20261217_0753/episodes/20261217_0753_r01_03_cavebots_cavebots/screenshots/frame-000000064.jpg`. No source references or source functions were available in the compact index; no additional source file was inspected.

**Root cause**

The indexed evidence supports an assessment-coverage gap: the selected behavior windows do not provide paired exact pre/post screenshots or an interpretable behavior identity/intended effect. It demonstrates that CPU arbitration dispatched ArrowDown candidates and that a later proposal was rejected for grounding failure; it does not establish why visual assessment sampling was absent or whether the dispatched actions were effective. No source function was evidenced, so a code-level root cause is unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4", "F7"], "justification": "The requested question is only partly resolved: trace evidence identifies CPU candidate dispatch and a `grounding_failure` rejection in a cavebots example, but no paired post-action screenshot or behavior identity/intended effect supports a semantic effectiveness judgment or a specific roadmap milestone. This remains an evidence investigation, not a confirmed defect.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument a bounded sample of representative behavior decision windows at the runtime boundary. For each sampled window, retain behavior/candidate identity and intended effect; record all available candidates and arbitration selections/rejection reasons; correlate the physically dispatched action to its source observation and execution; and retain the exact pre-action and first suitable post-action screenshots. Ensure sampling reports missing screenshot pairs explicitly. This proposal requires source investigation before implementation.

**Regression test**

Add focused regression tests using synthetic trace events for: (1) available, selected, rejected, and physically dispatched candidates; (2) candidate-to-execution-to-observation correlation; and (3) valid paired screenshots versus missing/evicted references. Include a retained-artifact check verifying one representative sample can be resolved without loading a full trace. No tests were run as requested.

**Measurable acceptance criteria**

In an offline fixture, every sampled decision window reports candidate availability, arbitration outcome and reason, dispatch status, observation/execution IDs, and valid exact pre/post screenshot references or an explicit missing-evidence status. For each of the four games, collect at least 10 representative windows or all available windows if fewer than 10; report coverage as paired windows divided by sampled windows, with a measurable target of at least 90% paired valid screenshots. Keep visual judgment separate from causal outcome; require independent review of the paired images before classifying appropriateness.

**Remaining uncertainties**

Previously established: The indexed material does not establish that the ArrowDown proposals are named behaviors, what effect they intended, or the visual state after their dispatch. It does not reveal the candidate set considered at arbitration or why assessment sampling was absent. Other games' indexed screenshot pairs and arbitration windows were not used to infer behavior quality; no causal conclusion is drawn.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 275 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 1036 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1293 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 1223 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=275.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1036.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1293.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1223.
