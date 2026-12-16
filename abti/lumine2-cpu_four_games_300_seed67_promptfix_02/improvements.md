# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (3)

**Counts by severity**

high (1), low (1), medium (3)

**Counts by target version**

Unresolved (5)

## Current-version corrections

### R-05 — Frequent decision timeouts

**Consolidated issue IDs**

R-05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

366 decision timeouts are reported across the four episodes (Asteroid Capitalist 126, Blarglike 85, Cavebots 117, Off Line 38). R-05 supplies sample event IDs including 2b854af000ea47f5bc323f16e2c0ded7 and d44fab4989d64766b8b819514ede7860. R-02 reports decision latency mean 0.072s and p95 0.394s for 4,321 measured decisions; those aggregate timings do not identify the cause of the timeout events.

**Source functions**

`agents/gga_adapter.py`: `GGAAdapter.step` (decision wait/timeout and late-result handling, around lines 1648–1875), `_decide` (1290), `_lumine_late_result_allowed` and `_lumine_late_state_unchanged` (1379–1392), and `_pending_lumine_fallback` (1405–1447). Trace IDs and lines are listed in confirmed_evidence. Screenshot: `episodes/lumine2-cpu_four_games_300_seed67_promptfix_02_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000004.jpg`; it does not establish the second sample's action quality.

**Root cause**

Confirmed for the second sample: the decision wait is capped at 0.2 s, while Lumine inference took 1.028 s; the late proposal is discarded because it exceeds `_LUMINE_LATE_RESULT_WINDOW_S` (0.4 s). The first sample also timed out in that wait but eventually returned a valid empty action, so it does not establish a lost valid action. This explains the two sampled events only; it does not establish the cause or dispatch impact of all 366 reported timeouts.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "One sampled timeout demonstrably discards a non-empty late proposal because it exceeds the 0.4 s age window. The other sampled timeout returns an empty proposal, so evidence supports a bounded F7 defect rather than attributing every reported timeout to this cause.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "V10.2.72-lumine2-cpu"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Retain the short decision timeout for responsive fallback, but allow a late non-empty proposal to be considered against the newest observation when its scene and input state are still valid. Revalidate before dispatch and discard stale proposals; emit explicit rejection reasons and correlate the timeout, late proposal, and any dispatch by observation/proposal/execution IDs. Do not treat a non-empty model response alone as evidence of a useful gameplay action.

**Regression test**

Add deterministic `GGAAdapter.step` regressions with a 0.2 s decision budget: (1) a late empty proposal produces no lost-action claim; (2) a 1.028 s non-empty proposal for an unchanged scene is revalidated and dispatched once; (3) the same proposal after scene/input change is discarded; (4) verify fallback remains bounded and stale proposals never dispatch. Assert trace correlation and rejection reason in each case.

**Measurable acceptance criteria**

In regression fixtures, an unchanged-scene late executable proposal reaches exactly one physical dispatch after current-observation revalidation; an empty proposal produces none; and a stale-scene proposal produces none with an explicit stale rejection. On a retained runtime sample, timeout, proposal, and dispatch/rejection are trace-correlated. The investigation does not claim this fixes all 366 timeout counts or improves benchmark score.

**Remaining uncertainties**

Previously established: For the second sample, the combined discard reason does not reveal whether the scene/input state was also considered changed; the measured 1.028 s latency independently exceeds the 0.4 s cutoff. No exact pre/post screenshot pair supports semantic action assessment. The two supplied samples cannot establish dispatch outcomes or causes for the remaining reported timeout events.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### R-12 — Effective-action counts exceed selected action decisions

**Consolidated issue IDs**

R-12

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike

**Trace evidence**

ABTI R-12 reports 1,155 effective actions versus 902 selected action decisions in Asteroid Capitalist, and 1,146 versus 902 in Blarglike. It supplies no event IDs for these accounting mismatches. Action counts alone do not establish a gameplay defect or identify which metric is miscounted.

**Source functions**

gca/gga_benchmark.py::_replace_program (successful completion and effective_actions increment near line 2379); tools/abti/runtime_evidence.py::episode_runtime (selected_action_decisions calculation near lines 41–45 and completed feedback accounting near lines 145–179); tools/abti/checks.py action accounting check near lines 1294–1306.

**Root cause**

Confirmed metric-definition mismatch in the R-12 comparison: effective_actions counts completed action items, whereas selected_action_decisions counts non-skip decisions. Comparing these totals as if they counted the same unit produces a false accounting fault. The precise contribution of each action item to the run totals remains unreconciled because the runtime does not trace the metric increment at action-item granularity.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The R-12 validation compares metrics with different units and can report a false fault. A small accounting/check correction is appropriate within the current version; the evidence does not establish a gameplay decision defect or score impact.", "roadmap_milestone": "V10", "severity": "low", "target_version": "V10.2.72-lumine2-cpu"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Correct R-12 to compare like units. Either rename/document effective_actions as completed action items and remove the invalid upper-bound check against selected decisions, or add bounded trace evidence for each increment containing action-item index, execution_id, source observation_id, and completion state, then report completed action items separately from selected decisions and completed commands. Do not infer that counts above selected decisions indicate a gameplay defect.

**Regression test**

Add focused synthetic tests to tools/abti/runtime_evidence.py/checks covering one selected decision with a multi-item sequence, multiple decisions while one execution remains active, a skipped decision, and failed/cancelled items. Assert that selected decisions count decisions, completed action items count successful item completions, and the action-accounting check does not fail solely because completed items exceed selected decisions. With per-item trace evidence added, assert every effective_actions increment maps to exactly one completed item identity.

**Measurable acceptance criteria**

For synthetic traces, every successful action-item completion contributes exactly one to the completed-action-item metric; failures, cancellations, and running feedback contribute zero. Selected-action decisions remain independently counted. R-12 no longer reports a mismatch based only on completed action items exceeding selected decisions. For a retained benchmark trace after instrumentation, per-item completion identities reconcile exactly to the effective-action total for each game, with no duplicate or missing identities.

**Remaining uncertainties**

Previously established: Trace evidence does not associate each effective_actions increment with a unique action item, so the exact run-level mapping for the reported totals remains unknown. The supplied screenshots are unrelated to this accounting question and were not used for semantic decision assessment.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### R-09 — Action starvation during valid-action windows

**Consolidated issue IDs**

R-09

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

Blarglike, Cavebots

**Trace evidence**

ABTI reports 8 starvation windows. Examples: event 4f751ecb1f664e8680469b3da0eecbc2 at Blarglike 56.2s (observations gga-1:blarglike:1124–1396; 14.0s), and event 1e08b9d8dc97485993d346b8bd3b5e13 at Cavebots 128.0s (observations gga-1:cavebots:2560–3024; 23.6s). The run also recorded 366 decision timeouts, but supplied evidence does not connect those timeouts to these windows.

**Source functions**

Read-only inspection of `tools/abti/runtime_evidence.py::episode_runtime`, `agents/gga_adapter.py::_sequence_step`, `canonical_actions_to_gga`, `_tool_action`, and `_trace_observation`. Trace paths: `episodes/lumine2-cpu_four_games_300_seed67_promptfix_02_r01_02_blarglike_blarglike/trace.jsonl` and `episodes/lumine2-cpu_four_games_300_seed67_promptfix_02_r01_03_cavebots_cavebots/trace.jsonl` under the artifact root. Referenced screenshots include Blarglike frames `frame-000001396.jpg`, `frame-000001472.jpg`, and `frame-000001652.jpg`; Cavebots frames `frame-000002560.jpg`, `frame-000003024.jpg`, `frame-000003612.jpg`, `frame-000004372.jpg`, `frame-000005016.jpg`, `frame-000005344.jpg`, `frame-000005648.jpg`, and `frame-000005808.jpg`, all in their respective episode `screenshots/` directories. The first Blarglike decision’s screenshot reference is absent. No semantic decision-quality or causal outcome assessment is supported by this evidence.

**Root cause**

Unresolved whether the coordinate-only sequences produced cursor movement that the current input telemetry does not represent, or whether they resulted in no physical input. The R-09 detector in `episode_runtime` marks non-wait proposals as opportunities without reconciling the proposal’s actual controls or execution feedback. The trace does not identify a particular decision or dispatch failure that prevented the next physical action.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The investigation confirms no held key/button bridge, but cannot distinguish cursor movement omitted from telemetry from a no-input sequence or identify a dispatch path that suppressed an action. A defect and corrective target version are therefore unsupported; the proposed correction and test target evidence reconciliation.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Before treating a proposal as an actionable opportunity, reconcile its controls and coordinates with the resulting execution feedback and dispatch events. Emit bounded evidence that distinguishes accepted cursor movement from no-op sequences and records why a selected action produced no physical input. Keep the R-09 classification provisional until this distinction is observable.

**Regression test**

Add a focused synthetic trace regression for coordinate-only sequences, empty-control sequences, held input across a gap, and a valid key/button proposal with no dispatch. Verify that only confirmed unserved physical opportunities qualify as starvation, and that held-input spans are reported separately.

**Measurable acceptance criteria**

On synthetic cases, zero false starvation classifications for gaps fully covered by confirmed held input or confirmed executed cursor movement; every unserved executable key/button proposal with a gap at or above the configured threshold is detected and linked to its decision and missing/failed dispatch evidence. On a retained artifact, each candidate window must be classified as held, cursor-executed, unserved, or inconclusive without inferring cause from score.

**Remaining uncertainties**

Coordinate-only sequence execution semantics and the meaning of `actual_input` for pointer movement remain unverified. The investigation did not inspect a visual before/after pair or establish gameplay effect. No files were modified and no gameplay was run.

### asteroid_capitalist:lifecycle_uncertainty — Lifecycle uncertainty despite active-play evidence

**Consolidated issue IDs**

asteroid_capitalist:lifecycle_uncertainty

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist

**Trace evidence**

The functional finding reports 17.0s in uncertain lifecycle state and cites event c72cd39bdc754d439b3175ecf287f5e6. The finding recommends checking the freshness/confirmation gate timeline, but that timeline and the corresponding source-valid post-input evidence are not included here.

**Source functions**

Supplied functional diagnostic G2 finding; no repository function or line reference was supplied.

**Root cause**

Unresolved lifecycle confirmation cause. Supplied evidence identifies uncertainty but omits the gate decisions needed to distinguish an implementation defect from unavailable evidence.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

**Investigation status**

failed

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

### G3-visual-quality-evidence — Behavior outcome evidence unavailable

**Consolidated issue IDs**

G3-visual-quality-evidence

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed, cavebots:visual_quality_not_assessed

**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

All four G3 diagnostics report zero reusable-behavior candidates and zero sampled visual assessments. Candidate/transition counts are 488, 235, 394, and 615 respectively, but the supplied component_decision_windows and attached_visual_evidence arrays are empty. No candidate availability, CPU selection, final arbitration, physical dispatch, or paired screenshot evidence is supplied for these windows.

**Source functions**

Supplied functional diagnostics G3 and finding IDs e45d8cb82581416fbd1f6b865e8ac768, 24e8c0f1d30b450b87636f8867aff1c7, fe35b19ecb2246af9f42e37860c54492, e2988047f9e3469ba766852d58cdf879. No repository function or line reference was supplied.

**Root cause**

The supplied evidence package contains no behavior windows or retained pre/post screenshots to judge selected behavior outcomes. Reusable behaviors are disabled in this run, so no enabled reusable-behavior implementation is shown to have failed.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

False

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 488 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 235 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 394 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 615 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=488.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=235.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=394.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=615.
