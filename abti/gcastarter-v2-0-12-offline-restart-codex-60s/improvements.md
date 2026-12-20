# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (4)

**Counts by severity**

low (1), medium (3)

**Counts by target version**

Unresolved (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### OFFLINE-LIFECYCLE-UNCERTAINTY — Lifecycle state remains unknown throughout the episode

**Consolidated issue IDs**

OFFLINE-LIFECYCLE-UNCERTAINTY

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

Off Line

**Trace evidence**

ABTI check E-01 reports uncertain/unknown lifecycle state for 58.2 of 58.2 observed seconds. G2 diagnostics report missing runtime gate diagnostics, zero lifecycle transitions, and no lifecycle state counts. The evidence does not establish whether this reflects a runtime contract failure or unavailable lifecycle instrumentation.

**Source functions**

`agents/gga_adapter.py`, `_emit_agent_decision_event` (reads `hybrid_trace.lifecycle.state`, defaults to `unknown`). Relevant evidence: episode trace `episodes/gcastarter-v2-0-12-offline-restart-codex-60s_r01_01_off_line_off_line/trace.jsonl`, event IDs `aa826c8766ce43479d54ac975a148902` and `564be62b28e04935903868ac2112bdcc`, observations `gga-1:off_line:32` and `gga-1:off_line:36`.

**Root cause**

The retained trace and adapter code establish that lifecycle state was missing from the decision trace representation and that the emitter masks this absence as `unknown`. They do not establish whether the runtime lifecycle classifier failed to classify state or classified it somewhere not exposed through `hybrid_trace`. The investigation question therefore remains unresolved between runtime classification failure and omitted lifecycle/gate instrumentation.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The evidence proves a lifecycle telemetry gap and an unknown fallback in the decision emitter, but cannot establish whether the runtime classifier failed. Retain investigation status; the supplied authoritative roadmap association is V8.8.9.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument the lifecycle decision boundary so each observation records the classifier’s state, confidence/evidence status, and runtime-gate outcome in authoritative trace data. Preserve a distinct `unavailable` or `not_emitted` value when state cannot be obtained instead of conflating it with a classified `unknown`; correlate lifecycle evidence to the observation ID. This would distinguish classification failure from missing adapter instrumentation.

**Regression test**

Add an adapter trace-emission regression test covering: (1) a lifecycle state supplied by the runtime is recorded unchanged; (2) absent lifecycle data is explicitly recorded as unavailable rather than as a classifier-produced unknown; and (3) a lifecycle/gate result is correlated to the originating observation. Add a synthetic trace-analysis case verifying that unavailable telemetry is not counted as a classifier’s unknown state.

**Measurable acceptance criteria**

In a retained trace, every lifecycle-enabled decision has an observation-correlated classification result or an explicit unavailable reason, and the runtime-gate result is recorded. Synthetic analysis must report unavailable instrumentation separately from classified unknown. This issue remains unresolved until such evidence or equivalent runtime diagnostics distinguishes the two cases.

**Remaining uncertainties**

Previously established: No exact pre/post screenshots were supplied in the compact evidence index, so no semantic decision assessment is supported. The trace lacks lifecycle transition and episode-end records, but this absence alone cannot prove a runtime classifier failure. No persistent register was changed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### OFFLINE-LONG-DISPATCH-GAP — Two long gaps between physical action dispatches

**Consolidated issue IDs**

OFFLINE-LONG-DISPATCH-GAP

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

Off Line

**Trace evidence**

ABTI reports two inter-dispatch gaps over one second and a maximum gap of 32.4 seconds. The finding recommends checking whether a held action spans the gaps, but the supplied evidence does not include the underlying dispatch/action sequence needed to distinguish intentional holds from periods without input. Trace references: 4a8396c160814e648cc20a758bc06bcf, a0f1802302764e639ec531858ce08fbe, 9372411720d5493bb4db1a555556358b, a49a24bfa7b8465bb03ab5c558cfb86c.

**Source functions**

Trace: `episodes/gcastarter-v2-0-12-offline-restart-codex-60s_r01_01_off_line_off_line/trace.jsonl`, referenced lines 31, 1167, 1364, and 1403 (with associated decision events at 1166 and 1402). No source files or source-function references were supplied in the compact index, so source functions remain unresolved. No screenshots are indexed.

**Root cause**

Unresolved. The supplied dispatch events show no explicit release at the end of the referenced action chunks, but do not show intervening key-up/key-down state or scheduler decisions. They cannot distinguish a maintained hold from waiting or suppression of executable actions.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The trace establishes sparse dispatch intervals and short action chunks, but cannot establish whether inputs remained held or executable actions were awaited or suppressed. No source function or supported roadmap association is provided.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Before changing action selection, make the runtime evidence distinguish maintained key state from idle time: record bounded key-down/key-up or held-state intervals linked to execution_id, and record whether an action opportunity was selected, suppressed, or waiting during dispatch gaps. If follow-up evidence confirms uncommanded idle time, correct the decision or scheduling path so an executable action is dispatched; if it confirms a maintained hold, preserve that behavior and report hold coverage separately from dispatch gaps.

**Regression test**

Add a trace-driven regression test with three cases: a held key whose recorded down/up interval spans a dispatch gap; an interval with no held key and no executable action; and an interval where an executable action was selected but suppressed or delayed. Assert that the evidence classifies these cases separately and links each interval to its execution and observation IDs. This is a proposed test; no files were changed and no tests were run.

**Measurable acceptance criteria**

For the reproduced trace sequence, account for every interval greater than 1 second between dispatch batches with explicit held-state coverage or an explicit waiting/suppression classification. The interval count and maximum duration must agree with the authoritative trace timestamps. A correction to dispatch behavior should additionally pass the regression cases and demonstrate zero unexplained intervals over 1 second in the targeted trace replay; gameplay-score impact remains unvalidated without a benchmark.

**Remaining uncertainties**

Previously established: The compact index contains no screenshots, held-key state transitions, decision windows for the full gaps, or source references. The indexed finding reports two gaps, but the four cited timestamps yield three successive intervals above one second; the authoritative trace should resolve the counting discrepancy before reclassification. No semantic decision assessment is supported without exact pre/post screenshots and trace evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V889-04 — Action accounting does not reconcile completed feedback with selected decisions

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Off Line

**Trace evidence**

ABTI check R-12 failed: 149 completed actions exceed 143 selected action decisions; 134 completed actions lack physical dispatch, and the effective action total is 142. The check reports two accounting faults, but the supplied evidence does not establish whether the discrepancy comes from runtime behavior, event correlation, or aggregation. Relevant trace evidence references: 4a8396c160814e648cc20a758bc06bcf, a0f1802302764e639ec531858ce08fbe, 9372411720d5493bb4db1a555556358b, a49a24bfa7b8465bb03ab5c558cfb86c.

**Source functions**

`tools/abti/runtime_evidence.py`: `episode_runtime` counts completed feedback records at lines 139–140 and 242–243, builds distinct execution-ID sets at 141–148, and computes completed programs without physical dispatch at 252–253. `tools/abti/checks.py`: R-12 compares these unlike counts at 1360–1383. `agents/gga_adapter.py`: `_trace_observation` emits each outcome execution event as `action.execution_feedback` at 1185–1205. Trace references and observations are listed in `confirmed_evidence`.

**Root cause**

Part of the discrepancy is an accounting-definition mismatch: `episode_runtime` uses the number of completed feedback records for `completed_actions`, but uses distinct execution IDs for `completed_execution_ids`; R-12 then compares that record count directly with decision count and effective-action count. The supplied trace lines do not identify which six feedback records exceed the 143 decisions, nor do they show why the 134 completed programs lack physical dispatch. The aggregate says their execution IDs matched selected decisions, but that does not establish why dispatch was absent. The exact investigation question is therefore only partly resolved.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7", "F8"], "justification": "A counting inconsistency is confirmed in ABTI source, but the allowed compact trace references do not identify the six feedback records or establish why 134 completed programs had no physical dispatch. The milestone cannot be assigned from the supplied candidate association.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Count completed actions by distinct execution ID, after defining which terminal event represents one completed action. Reconcile completed programs, feedback records, selected decisions, and physical dispatches on that identity; separately classify valid nonphysical completions and executions that should have dispatched but did not. Avoid treating repeated feedback records for one execution as separate completed actions.

**Regression test**

Add a synthetic trace regression fixture with 143 selected decisions, 149 completed feedback records, and 142 distinct completed execution IDs; assert R-12 does not report 149 distinct completions. Add separate cases for repeated feedback on one execution, a selected completion with no physical dispatch, a valid nonphysical completion, and an unmatched completion. Assert the report preserves record counts for diagnostics while using unique execution identities for reconciliation.

**Measurable acceptance criteria**

On the retained artifact, report 149 feedback records separately from 142 distinct completed execution IDs; identify the exact feedback event IDs and execution IDs responsible for any excess records; account for each of the 134 no-dispatch completed programs as either an explicitly valid nonphysical completion or a dispatch defect. R-12 must compare like-for-like identities and flag any unexplained missing dispatch. No gameplay or score change is required to accept the accounting correction.

**Remaining uncertainties**

The compact index provides no completion-event IDs for the six excess feedback records, and no cited lines for any of the 134 completed programs without physical dispatch. No screenshots were supplied, so no semantic decision assessment is supported. Exact per-event attribution requires additional targeted trace references, which this investigation did not retrieve under the instruction to inspect only indexed references.

### OFFLINE-VISUAL-BEHAVIOR-ASSESSMENT — Reusable behavior outcome quality was not visually assessed

**Consolidated issue IDs**

OFFLINE-VISUAL-BEHAVIOR-ASSESSMENT

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

Off Line

**Trace evidence**

ABTI reports 285 behavior transitions but zero reusable-behavior candidates, CPU-selected behaviors, or sampled visual assessments. Its finding recommends screenshot assessment before a policy change. No candidate availability, selection, arbitration, physical dispatch, or progress window is supplied, so no behavior's effectiveness can be judged.

**Source functions**

Trace: episodes/gcastarter-v2-0-12-offline-restart-codex-60s_r01_01_off_line_off_line/trace.jsonl, events aa826c8766ce43479d54ac975a148902, 8c8d56bce9734a84abd5d13b7adca143, 42006ce7540e4293957475764c8c6720, and af3d82df1adc4433b975d127ab09ed8b. The compact index supplied no source file references, so source functions are Unresolved.

**Root cause**

The supplied evidence and retrieved trace lines do not include candidate availability or arbitration records sufficient to answer whether reusable behavior candidates were available. They do show that the sampled CPU executions were not attributed to a candidate or macro. The Space action appears to have started the game; the evidence does not establish a reusable behavior's outcome quality.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F7"], "justification": "The sampled executions have null candidate IDs, but the evidence does not show whether reusable candidates were available or provide outcome windows for a selected reusable behavior. The investigation question is only partially resolved; a defect or roadmap association is unsupported.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Instrument candidate opportunity, availability, arbitration outcome, selection, and candidate_id through dispatch and completion, including an explicit reason when no candidate is available or selected. Retain exact pre-action and post-execution screenshots and link them to the execution and observation IDs. Assess reusable behavior outcomes only for those linked windows before proposing a policy change.

**Regression test**

Add trace-level regression cases for: candidate available and selected; candidate available but not selected with arbitration reason; no candidate available with explicit status; and selected candidate dispatched/completed with linked pre/post observations. Verify candidate identity survives decision, execution, dispatch, and feedback, and that missing screenshot links yield inconclusive assessment rather than a quality judgment.

**Measurable acceptance criteria**

For every sampled CPU behavior decision, trace records candidate availability and arbitration status, with an explicit null reason when none is available or selected. For every selected reusable behavior, its execution links exact pre-action and post-execution screenshots and a completion outcome. Regression cases pass for all four scenarios. Do not classify behavior effectiveness without a linked visual window.

**Remaining uncertainties**

Previously established: Candidate availability, arbitration details, and the reason candidate_id is null are not established. The screenshot transition from the start prompt at observation 32 to gameplay at observation 40 is consistent with the dispatched Space action starting the game, but the exact transition timing is not captured by a supplied screenshot at the dispatch boundary. No source function can be named from the provided references.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 285 | 0 | 0 |

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=285.
