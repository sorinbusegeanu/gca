# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (3)

**Counts by severity**

high (2), medium (3)

**Counts by target version**

Unresolved (5)

## Current-version corrections

### V81-02 — Long inter-dispatch gaps during gameplay

**Consolidated issue IDs**

V81-02

**Related findings / functional areas / groups**

asteroid_capitalist:visual_quality_not_assessed, asteroid_capitalist:long_inter_dispatch_gap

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

asteroid_capitalist

**Trace evidence**

Two inter-dispatch gaps over one second and two gameplay interruptions are reported. The finding references events cd09c6552d614534b00505491bb7427c, 0650b2192e27479dbcd6e195e65035a3, ed0fe0d09d10405797d86669ce6dd1c5, and ed42cca285464528bb1f5c5de8b2c2ab. The supplied evidence does not establish whether a confirmed held action spanned the gaps or whether an executable action was suppressed.

**Source functions**

`agents/lumine2_cpu.py`: `_monitor` (lifecycle ownership, recovery proposal, and wait fallback), `_intentional_lumine_wait` (held-input checks), `_set_owner` / lifecycle takeover path. `gca/gga_benchmark.py`: `_decision_tick` reports missed decision boundaries; the decision loop snapshots executor-held inputs before capture. Trace evidence is authoritative for observed dispatches and feedback.

**Root cause**

The first long dispatch gap spans an input that the trace confirms was held: the lifecycle click leaves the left mouse button down, and intervening lifecycle wait decisions have `release_inputs:false`. The recovery takeover eventually dispatches ArrowLeft, but the cited evidence does not show an explicit mouse-up transition at that ownership change. The later recovery dispatch intervals are repeated short 200 ms key actions; they do not establish a continuously held ArrowLeft across the multi-second gaps. The cited decision records contain executable recovery actions, so suppression or a wait decision is not the cause of these particular gaps. Confirmed defect is the lifecycle click's held-button cleanup/ownership transition; attribution of the separate gaps between recovery key taps remains unresolved without release/held-state evidence at their boundaries.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7"], "justification": "Trace confirms the lifecycle click remains physically held while lifecycle waits explicitly preserve inputs, establishing an input-cleanup defect in existing lifecycle/ownership behavior. V8.1 is the authoritative lifecycle milestone. The later recovery-tap intervals remain unresolved and should not be included in the confirmed defect scope.", "roadmap_milestone": "V8.1", "severity": "medium", "target_version": "V10.2.84-lumine2-gameplay-recovery"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

On lifecycle ownership transfer, explicitly release every held key and mouse button before issuing a wait or changing controllers, including the Play-click-to-gameplay transition. Preserve the existing 200 ms recovery hold-and-release sequence. Add bounded trace evidence for the prior and resulting held-input sets and the release dispatch associated with each ownership transition; avoid treating a completed click's `mousedown` feedback as proof that the button is released.

**Regression test**

Add a regression test in `tests/test_lumine2_cpu.py` that feeds a lifecycle Play click with confirmed held left button, advances through lifecycle wait/active transition, and asserts a mouse-up/release is dispatched before the next owner can act. Cover recovery sequences by asserting a 200 ms ArrowLeft hold is followed by an empty-input release and that consecutive recovery observations do not leave the key held. Use synthetic observations and executor state; do not require gameplay.

**Measurable acceptance criteria**

For the lifecycle-to-gameplay transition, trace evidence shows the held-button set becomes empty before ownership changes or a subsequent action is scheduled. In regression fixtures, every ownership transfer clears all held inputs and every bounded recovery key press has a corresponding release within 250 ms. In a later matched benchmark, report the count and duration of confirmed held-input spans across dispatch gaps; do not claim a speedup or gameplay-score gain without measured comparison.

**Remaining uncertainties**

No screenshots were supplied for this issue (`screenshots:[]`); semantic decision quality and visual appropriateness are therefore not assessed. Relevant screenshot references in the trace are frame 44 at `episodes/v10-2-84-asteroid-30s-moving-target-recovery-r3-20261216_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000044.jpg`, frame 256 at `.../screenshots/frame-000000256.jpg`, frame 352 at `.../screenshots/frame-000000352.jpg`, and frame 456 at `.../screenshots/frame-000000456.jpg`. The exact physical release timing for the later ArrowLeft recovery taps is not established by the supplied event index. This is a proposal only; the persistent issue register is unchanged.

### ABTI-R12-action-accounting — Action accounting exceeds selected non-skip decisions

**Consolidated issue IDs**

ABTI-R12-action-accounting

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

R-12 reports 118 effective actions and 105 completed-action feedback records against 40 selected action decisions; it also reports 27 dispatched actions, 27 physical inputs, and 24 completed programs. The evidence provides no event IDs for the two accounting faults, so the mismatch alone does not establish whether the metric or the underlying trace interpretation is wrong.

**Source functions**

`tools/abti/runtime_evidence.py:episode_runtime` (selected-action and completed-feedback counts); `tools/abti/checks.py` R-12 comparison; `gca/gga_benchmark.py` action execution completion and `effective_actions` increment (around lines 2411–2486), plus episode metric serialization (around lines 4431–4434).

**Root cause**

The R-12 comparison conflates different units. Selected decisions count decision events, while completed feedback counts executor lifecycle records and effective_actions increments when the action executor successfully completes each action it processes. A sequence decision can execute multiple action slices, so these totals are not expected to reconcile one-to-one. The evidence confirms the measurement mismatch; it does not establish that repeated records for the same slice were counted as distinct actions. The ABTI check therefore reports a fault unsupported by this cross-unit comparison.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The evidence supports a defect in the ABTI accounting check’s comparison semantics, but does not identify an authoritative roadmap milestone for this corrective work. The version is the current benchmark version supplied for this investigation.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.84-lumine2-gameplay-recovery"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Change R-12 to compare like-for-like identities and units: reconcile decision IDs to top-level execution IDs, and count executor completions by unique execution/action-slice identity. Keep physical input dispatches and completed program records as separate measures. If the trace lacks the identity needed for reconciliation, report insufficient evidence instead of failing because a slice-level total exceeds a decision-level total.

**Regression test**

Add synthetic trace regression cases to `tools/abti/runtime_evidence.py` and the R-12 check: (1) one sequence decision with multiple distinct completed action slices must not fail solely because slices exceed decisions; (2) a running and completed feedback pair for one execution must count as one completed execution; (3) duplicate completion records for the same slice must not inflate the unique completion count; and (4) an execution with no selected decision should still be flagged when identity evidence supports that mismatch.

**Measurable acceptance criteria**

On the retained V10.2.84 trace, R-12 must no longer report the 118-versus-40 or 105-versus-40 cross-unit comparisons as accounting faults. Synthetic tests must show unique execution/slice reconciliation detects a genuine orphan or duplicate while allowing multiple slices from one selected sequence. Any missing identity mapping must produce INSUFFICIENT_EVIDENCE. No gameplay or score claim is part of acceptance.

**Remaining uncertainties**

Previously established: The trace has no event-level link from each of the 118 effective-action increments to a selected decision and action slice, so it cannot determine whether those increments contain duplicate slice counts. No screenshots are supplied or required for this accounting investigation; no semantic gameplay decision was assessed.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-05 — Lifecycle uncertainty after startup

**Consolidated issue IDs**

V81-05

**Related findings / functional areas / groups**

asteroid_capitalist:lifecycle_uncertainty

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

asteroid_capitalist

**Trace evidence**

The run reports a lifecycle uncertainty finding with frequency 2 and evidence event 91fc11b2ad7446708347d912ea750806. Functional diagnostics report lifecycle samples in uncertain, title, and active states, but lifecycle gate status is missing_runtime_gate_diagnostics. Owner transitions show CPU lifecycle ownership transferring to Lumine at observation gga-1:asteroid_capitalist:56. This does not establish which confirmation gate caused the uncertainty.

**Source functions**

Trace: cited event at line 4 and associated observation, decision, and feedback at lines 2, 9, and 10 of `episodes/v10-2-84-asteroid-30s-moving-target-recovery-r3-20261216_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl`. Screenshot: `.../screenshots/frame-000000004.jpg`. Source functions: `VisualLifecycleManager._confirm_pending_dispatch` (`harnesses/lifecycle.py:1278`) and lifecycle decision logic that builds `confirmation_gates` and `rejection_gates` (`harnesses/lifecycle.py:2265-2343`).

**Root cause**

The cited event is an initial-state classification, before any lifecycle input was dispatched. It therefore could not have failed post-input confirmation. The screenshot supports a title-screen interpretation, but the trace does not record which initial title/signature/OCR/start-control check ran or why it failed. `_confirm_pending_dispatch` is not the rejecting gate for this event: there was no pending dispatched action to confirm. Root cause for the uncertain classification remains unresolved; the trace’s missing gate diagnostics prevent identifying a specific rejecting initial-state gate.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The event precedes physical input, while the supplied trace omits initial-state gate diagnostics. The screenshot supports title-screen semantics but cannot identify which recognition gate failed. Preserve the investigation classification until focused replay or added retained evidence identifies a rejecting gate.", "roadmap_milestone": "V8.8.9", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

For initial observations, persist the applicable state-recognition evidence and gate outcomes with the lifecycle transition: whether a title signature, current OCR, or explicit start-control/bootstrap condition was detected, along with source observation and timestamp validity. Keep post-dispatch freshness/confirmation checks separate and only report them when an input has actually been dispatched. Then correct the initial classifier only if replay shows a particular valid title cue was rejected or omitted.

**Regression test**

Add a read-only replay regression using the retained frame-4 screenshot and observation metadata. Assert the initial decision records the recognition evidence and gate outcomes, records that no post-dispatch confirmation was applicable, and produces a deterministic state for the observed title screen. Include a companion case where a genuinely ambiguous startup frame remains uncertain. Do not weaken post-input confirmation requirements.

**Measurable acceptance criteria**

On retained-frame replay, the title screen is classified as `title` when its visible title/start control meets the configured recognition criteria; ambiguous frames remain `uncertain`. Every initial lifecycle transition records the source observation and applicable recognition gate outcomes. Events with no preceding dispatch report no post-input confirmation rejection. Existing tests continue to prove that active confirmation requires valid post-dispatch evidence. Gameplay-score impact remains unvalidated until a benchmark is run.

**Remaining uncertainties**

The cited event cannot identify a rejected post-input frame because the decision had not sent physical input. It also does not expose the lifecycle decision’s confirmation_gates payload. The screenshot makes the uncertain state semantically questionable, but does not reveal whether a title visual signature, OCR result, or start-control condition was unavailable to the classifier. No causal gameplay outcome is established.

### G3-visual-quality-not-assessed — Selected behavior outcomes lack visual assessment evidence

**Consolidated issue IDs**

G3-visual-quality-not-assessed

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F3, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

The finding reports 53 behavior transitions and 53 selected behaviors, but zero reusable-behavior candidates, zero sampled assessment windows, and zero windows with pre/post screenshots. The supplied component_decision_windows and attached_visual_evidence arrays are empty, so there are no decision and observation IDs or image paths for judging these outcomes.

**Source functions**

tools/abti/staged.py: _classification_decision_windows and _compact_decision_window

**Root cause**

The supplied package contains no sampled decision windows or retained screenshot pairs. Effectiveness cannot be inferred from behavior selection, execution counts, or the zero evaluator score.

**Roadmap milestone**

Unresolved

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

### R-05-decision-timeouts — Repeated decision timeouts during Lumine gameplay

**Consolidated issue IDs**

R-05-decision-timeouts

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

The run reports 16 decision timeouts and R-05 cites timeout/error events, including 30a1fa624ddc413fbb0cecef17f4f245. The inference metrics also show 16 submitted requests, 15 completed requests, 13 valid empty actions, and no parse failures. This evidence does not establish the timeout trigger or whether the associated empty outputs caused missed useful actions.

**Source functions**

gca/gga_benchmark.py: decision loop around line 3538 records asyncio.TimeoutError and ends that decision path. agents/lumine2_cpu.py: Lumine2CPUPolicy.decide around lines 918-957 monitors CPU candidates and arbitrates after Lumine returns; decide_cpu_while_lumine_pending around line 927 monitors while the request is pending. The supplied artifact's timeout events cite decision_budget_s=0.2, while the inspected benchmark loop uses GGA_DECISION_LIMIT_S; the trace/source evidence available here does not reconcile those limits.

**Root cause**

The recorded timeout occurs while a Lumine decision is pending after prompt composition, but the trace does not establish the precise internal phase or trigger that exceeds the 0.2-second budget. It does establish that timeout handling supplies a state-hold fallback rather than a grounded CPU candidate, and that fallback completes without dispatching input. This supports an action-recovery gap associated with the timeout, but does not prove that any particular alternative action was useful.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The evidence answers what the recorded fallbacks did, but does not identify the internal timeout trigger or prove an available useful CPU action for each timed-out observation. Keep the issue investigatory pending phase-specific telemetry and validation. The roadmap association is not established strongly enough to assign a milestone.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument the pending Lumine call with a phase-specific timeout reason and correlate timeout fallback events, action feedback, and physical dispatch to the timed-out observation_id. At timeout, evaluate only a current-observation CPU proposal whose actions pass the existing grounding and freshness checks; dispatch it when valid, otherwise retain an explicit no-input hold. Avoid sourcing fallback actions from observation_id :0 or reusing stale coordinates without current-observation validation.

**Regression test**

Add focused tests for a Lumine decision that exceeds the budget with (1) a fresh grounded CPU candidate, which should be selected and physically dispatched with the same observation_id, and (2) no grounded candidate, which should produce an explicit no-input hold. Assert that stale candidates and late Lumine results are not dispatched, timeout phase telemetry is populated, and feedback with actual_input=false is not counted as a physical dispatch. No tests were run as part of this read-only investigation.

**Measurable acceptance criteria**

In a retained trace fixture containing 16 delayed Lumine decisions, every timeout identifies its decision phase and observation_id. Each timeout either correlates to a successful grounded CPU physical dispatch for that observation or an explicit no-valid-candidate hold; no fallback counted as dispatched may have actual_input=false. In a matched gameplay benchmark, report timeout count and grounded fallback dispatch rate, and show normalized score effects with repeated runs before claiming gameplay improvement.

**Remaining uncertainties**

Previously established: The trace does not explain what operation exhausted the 0.2-second decision budget, why the logged benchmark loop's decision limit differs, or whether its timeout events correspond one-to-one with submitted/completed inference requests. Screenshots in the compact index are not exact pre/post evidence for all timeout observations; semantic decision quality and causal score impact therefore remain unresolved.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 53 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=53.
