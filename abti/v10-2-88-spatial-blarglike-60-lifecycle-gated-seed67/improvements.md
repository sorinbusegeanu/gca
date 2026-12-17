# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (1)

**Counts by severity**

high (1), medium (2)

**Counts by target version**

Unresolved (3)

## Current-version corrections

### blarglike:long_inter_dispatch_gap — Three long gaps between physical dispatches

**Consolidated issue IDs**

blarglike:long_inter_dispatch_gap, blarglike:action_accounting_mismatch

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

DEFECT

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

The 60-second episode reports three inter-dispatch gaps over 1 second and three gameplay interruptions. ABTI supplies events 0f4fffb838e94ef5b00327d69923818f, 31067a6e5fd542769bdd90799b9b8093, 5949ef277b094155a4a85cbbc6f7afff, cd0f9027dab04e6cb3c08c5467796c7c, 6e434abc284648acb3a89ffe5cdcf017, and 7859b8471ca644aeb79f23320dd4aa2e. It recommends checking for confirmed held input across each gap; that evidence is not included here.

ABTI R-12 reports 581 effective actions versus 290 traced completed actions, a delta of 291; effective actions also exceed 291 selected action decisions. It reports 207 physical inputs and 83 completed executions without physical dispatch. These totals establish an accounting inconsistency but do not identify its source.

**Source functions**

agents/gga_adapter.py: GgaAdapter._pending_cpu_fallback (around line 1528), which chooses the wait/release fallback; GgaAdapter.step timeout handling (around line 2017), which invokes it after FutureTimeout. agents/gga_adapter.py: _physical_input_events (around line 276) and GgaAdapter._trace_observation (around line 1135) establish that dispatch evidence is emitted for physical input events.

`gca/gga_benchmark.py::_execute_program` increments `execution_metrics["effective_actions"]` once after successful execution (line 2529); the episode result copies that value at line 4475. `tools/abti/runtime_evidence.py` counts completion feedback events for `completed_actions`; `tools/abti/checks.py` compares that trace-derived count with effective actions and selected decisions. Evidence: trace event IDs `a490d3f5343947f3951b5db8447d4115`, `0f4fffb838e94ef5b00327d69923818f`, `aabd736a5e9e4d1d9ec9e27bc23726fc`; `065bcbe4a0b648639fbdd7376c6644a5`, `31067a6e5fd542769bdd90799b9b8093`, `ec482c306923490188bf301c44d420c7`; `356c489f04314d4a98011587ab0efc5a`, `5949ef277b094155a4a85cbbc6f7afff`, `56dddf80c80345f397093ebc29300895`; and `40cb3021447b421b8751b311ebdc9123`, `cd0f9027dab04e6cb3c08c5467796c7c`, `15f58fba27c348fa867cfcb2f0c2951d`. Referenced screenshots: `episodes/v10-2-88-spatial-blarglike-60-lifecycle-gated-seed67_r01_01_blarglike_blarglike/screenshots/frame-000000256.jpg`, `.../frame-000000592.jpg`, and `.../frame-000000704.jpg`.

**Root cause**

Decision timeouts at observations 364, 696, and 1028 route through the pending CPU fallback, which returns a 200 ms wait with release_inputs=true when CPU lifecycle ownership is active and the previous execution is not a single reusable CPU action. That fallback suppresses physical action during the gaps. The following CPU action dispatches show gameplay resumes, but do not establish any score effect.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The evidence confirms the timeout fallback deliberately emits wait/release during all three gaps, while the CPU arbitration records an available selected action at the first gap. This supports a runtime execution defect in F7. No authoritative roadmap association for this issue was supplied, so the milestone remains Unresolved; the classification is a proposal and does not update the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.88-lumine2-cpu-spatial-feedback"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For an active CPU lifecycle, preserve and dispatch the latest eligible grounded CPU action while the strategic decision is pending. Use the wait-and-release fallback only when no safe eligible CPU action exists, and trace that no-action case explicitly. Keep the pending-decision timeout separate from the action-execution outcome.

Instrument the metric boundary with a bounded trace record containing the before/after counter, execution ID, command index, and completion state; reconcile the exported counter against the unique completed high-level execution IDs. Ensure counter initialization and aggregation occur once per episode and count only successful command completions. Do not adjust the counter to force agreement with physical dispatches, since valid commands may complete without physical dispatch.

**Regression test**

Add a deterministic adapter regression fixture with an active CPU lifecycle, a decision future that exceeds its 0.2 s budget, and an eligible grounded CPU action. Assert the pending path dispatches that action without selecting wait/release_inputs; assert the no-eligible-action case selects wait/release and emits explicit no-action evidence. Verify both paths reconcile dispatch and execution IDs.

Add a regression test that runs a sequence containing successful commands, failed commands, cancelled commands, and a completed command without physical input; assert that `effective_actions` equals the number of successful high-level command completions and matches unique completed execution IDs. Add a result serialization/aggregation test proving the completion counter is not combined with selected decision counts.

**Measurable acceptance criteria**

In the deterministic regression, the active-CPU timeout path dispatches the eligible action within one runtime step and does not report an empty held state caused by wait/release. In a matched 60-second Blarglike rerun with ABTI, observe zero unexplained inter-dispatch gaps over 1 second while an eligible CPU action exists; report any gaps with no eligible action separately. Do not claim score improvement unless measured.

For a retained trace and exported episode result, `effective_actions` must equal the number of unique completed high-level command executions, with zero delta; failed and cancelled commands contribute zero. The trace must let the reconciliation identify each counted execution. Preserve the distinction between completed commands and physical dispatches.

**Remaining uncertainties**

Previously established: The trace establishes the fallback decisions, empty held state, and dispatch timing. It does not prove exact browser keyup timestamps or whether the gameplay score was reduced by these gaps. No screenshot-based semantic decision assessment was performed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### blarglike:decision_timeouts — Three decision timeouts during the episode

**Consolidated issue IDs**

blarglike:decision_timeouts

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

blarglike

**Trace evidence**

R-05 reports three decision timeouts, with events f97e582fe18940a8b574aa7227452424, bcffafcf291048d88fec4693aa7d56df, and 4d8a1476b28243a7a2d671b2a78a22b3 at 18.2s, 34.8s, and 51.4s. The run reports zero execution errors and 45 completed inference requests, but the supplied evidence does not link each timeout to its decision phase or physical action outcome.

**Source functions**

agents/gga_adapter.py: GGAAdapter.step (1854; timeout handling around 2006–2040), _pending_cpu_fallback (1528), and _pending_lumine_fallback (1611). Relevant policy source: agents/lumine2_cpu.py, _arbitration_proposal. Roadmap milestone label: V10 — Spatial understanding and world modelling (docs/roadmap.md:517).

**Root cause**

The timeout branch in GGAAdapter.step records the timeout and selects a pending fallback instead of dispatching the grounded CPU candidate already recorded by arbitration. In the CPU lifecycle-owner fallback, _pending_cpu_fallback repeats a prior single CPU action when available; otherwise it deliberately returns a release-inputs wait. In these three cases that fallback produced a completed no-input execution. Thus each timeout suppressed physical dispatch for that decision, while the original decision completed late in the background. This establishes the runtime behavior and likely defect mechanism; it does not establish a score consequence or prove that the selected candidate would have improved gameplay.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The trace confirms repeated timed-out decisions became no-input waits even when arbitration recorded a grounded CPU candidate, so dispatch was suppressed. The proposed correction fits the existing V10 runtime/CPU arbitration scope. No evidence establishes a score effect or progression block, and the proposal does not modify the persistent issue register.", "roadmap_milestone": "V10 — Spatial understanding and world modelling", "severity": "medium", "target_version": "V10.2.88-lumine2-cpu-spatial-feedback"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

On decision-budget expiry, pass the current observation's grounded CPU arbitration proposal into the fallback path and dispatch that proposal when it remains valid for that observation. Keep the release-inputs wait only when no valid candidate exists. Record an explicit fallback reason and correlate the dispatched execution with the timeout observation so traces distinguish candidate dispatch from a neutral wait.

**Regression test**

Add a focused GGAAdapter regression that forces the decision future past the 0.2 s budget while CPU arbitration has a grounded candidate. Assert the timeout event correlates to the observation, the candidate is dispatched with that observation identity, and feedback reports physical input. Add the no-candidate case asserting a release-inputs wait with actual_input=false. Also assert the late decision is handled without duplicate dispatch. Do not use gameplay execution as part of this read-only investigation.

**Measurable acceptance criteria**

Regression acceptance: in the grounded-candidate timeout case, exactly one candidate execution is dispatched for the timeout observation, with no neutral wait execution; in the no-candidate case, exactly one neutral wait is recorded; late completion causes no duplicate dispatch. Runtime acceptance on a future matched run: each timeout with a grounded candidate has a correlated physical dispatch, and timeout executions without a candidate remain explicitly marked as no-input fallbacks. Gameplay score impact remains unvalidated.

**Remaining uncertainties**

Previously established: The compact index provides no screenshot paths for observations :696 and :1028; no visual decision-quality claim is made. Trace evidence shows no physical input for the timeout fallback executions but cannot establish whether an independently held action from earlier observations was active at each instant. The traces show late decision completion but do not establish whether its eventual result was dispatched in a later decision. No regression test was run, no gameplay was run, and normalized-score impact remains unknown.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### blarglike:zero_normalized_score — Zero normalized score with cause undetermined

**Consolidated issue IDs**

blarglike:zero_normalized_score

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F4, F7

**Functional groups**

G2, G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The episode completed with raw score 1 and normalized score 0.0. Its 60-second custom subset run is not comparable to the historical references, which ABTI marks incompatible. The artifact does not establish which gameplay decisions or runtime behaviors caused the score.

**Source functions**

Trace `episodes/v10-2-88-spatial-blarglike-60-lifecycle-gated-seed67_r01_01_blarglike_blarglike/trace.jsonl`, lines 9, 16, 24, 55, and 56. Screenshots: `.../screenshots/frame-000000004.jpg`, `frame-000000008.jpg`, `frame-000000012.jpg`, and `frame-000000024.jpg`. Relevant source functions: `harnesses/lifecycle.py` startup lifecycle evidence generation (around line 2085), and `agents/lumine2_cpu.py` CPU candidate selection and lifecycle-aware arbitration (around lines 1236–1454 and 1696–1701).

**Root cause**

Unresolved. The sampled decisions show an apparent failure to start promptly: a wait, a brief `ArrowLeft`, then another wait while the prompt remains visible. The `ArrowDown` decision is labeled active although its exact screenshot still shows the prompt; this may reflect a visual transition or lifecycle misclassification, and these samples do not resolve which. No evidence here connects these decisions to the final score. The supplied action-accounting discrepancy and three error/timeout events are not enough to identify their effects on gameplay.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F4", "F7"], "justification": "The sampled evidence identifies a potentially inefficient startup decision sequence and an ambiguous active-state label, but does not establish a correctable implementation defect or causal relationship to the episode score. Preserve as investigation pending targeted trace and lifecycle validation.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For a future corrective change, inspect the startup lifecycle classifier and CPU selection path: require visually supported start evidence before treating the episode as active, and prefer a supported start input over repeated waits or an unsupported directional input while the start prompt persists. Do not treat this as a confirmed defect until broader trace evidence establishes the state mismatch and behavior.

**Regression test**

Add regression cases using retained or synthetic observations for (1) a persistent start prompt with unchanged frames, (2) an active scene whose screenshot no longer shows the prompt, and (3) an ambiguous transition frame. Assert that the controller does not remain in repeated wait cycles when a supported start action is available, and does not label the episode active solely from an ambiguous frame. Include a trace-level check tying the selected action and lifecycle state to the same observation ID.

**Measurable acceptance criteria**

Across at least 10 repeated seed-matched episodes, the start action is selected and physically dispatched within 2 seconds when the start prompt persists; no more than one consecutive wait is selected while that prompt remains unchanged and a supported start action is available. Lifecycle state must agree with independently assessed exact screenshots in at least 95% of sampled transition observations. Report raw and normalized score separately; score improvement is not accepted as causal proof without decision-level evidence.

**Remaining uncertainties**

Previously established: Only the supplied sampled trace lines and four exact screenshots were inspected. They do not show the six long-gap samples, the error/timeout event details, or the intervening decision sequence across the full episode. No semantic decision is classified effective, ineffective, or erroneous because outcome evidence around these actions is insufficient.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 16 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=16.
