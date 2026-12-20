# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2), INVESTIGATION (1)

**Counts by severity**

low (1), medium (2)

**Counts by target version**

Unresolved (3)

## Current-version corrections

### GCA-V2013-01 — Action accounting does not reconcile completed actions with selected decisions

**Consolidated issue IDs**

GCA-V2013-01, GCA-V2013-02

**Related findings / functional areas / groups**

off_line:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

off_line

**Trace evidence**

ABTI R-12 reports 155 completed actions but 137 selected action decisions, and 136 effective actions. It also reports 116 completed actions without physical dispatch. These totals conflict, but do not establish whether runtime execution, trace feedback, or metric accounting is the cause. No exact event IDs or source function/line references were supplied for this check.

Finding off_line:long_inter_dispatch_gap records six gaps over one second, with referenced trace event IDs f4b9a241b0c9401e8ec487afc8ebf6eb, e4c5069d2c0b45b2b7f1ccbbf828d1e6, 656e6e54640b428f9bf95a392fc87fa5, 76b9106362cb43fb90a85f5a9fc7b1e3, fd20eb508f8e? Evidence supplied IDs include fd20eb4521314a72856b92fe42a2af51, a4e1786332d746118a63dfd0f4749444, c5a5f735f48b407d8269b757fa242bbe, and c8108462dd4b49e2bb355a08e9d71eff. The longest reported gap is 20.8 seconds. The evidence does not say whether a held action spans these gaps.

**Source functions**

`tools/abti/runtime_evidence.py::episode_runtime` counts every completed feedback row for `completed_actions`, separately collects completed programs, and compares execution IDs to physical-input execution IDs. `tools/abti/checks.py` action-accounting section in `_runtime_checks` compares those row counts to selected decisions and effective actions. Trace examples: event IDs `1409704b68a9455fa2cf40e2698cc852` and `58de6e62ae364f399d7544bf010a57fa` for execution `f4297456aa72445dac50dd6a78c972e0`; decision event `7c2c9e6b74354499945d4a2ac5f564b6` for observation `gga-1:off_line:56`; dispatch events `c8108462dd4b49e2bb355a08e9d71eff` and `b887422b8c384113b7e3dc45094d7941` for the same execution `ba667f5d8643456b9ea966235f6e9965`. Additional supplied trace records show `0a8b42695fa447e09b8b5e6268d42865` and `3441fccecdfb406cb3b5786d046695ed` as running feedback records. Trace path: `episodes/gcastarter-v2-0-13-offline-restart-codex-60s_r01_01_off_line_off_line/trace.jsonl`.

Artifact trace: `episodes/gcastarter-v2-0-13-offline-restart-codex-60s_r01_01_off_line_off_line/trace.jsonl`, cited event IDs above. Trace labels identify `gcastarter_cpu_script`, `gcastarter_lifecycle_script`, and `gcastarter.script_arbitration`; implementation source functions are unavailable from the supplied artifact references.

**Root cause**

The accounting path counts completed feedback rows rather than unique completed execution IDs, so repeated completion feedback makes `completed_actions` 155 despite only 137 selected execution IDs. The effective-action figure aligns with 136 completed `action.execution` records. The 20 dispatched actions is a distinct-execution-ID count; 1,056 is the physical input-event count. The 116 no-dispatch figure is a cross-event identity comparison whose meaning is not established for program completions. This identifies an accounting/reporting defect; it does not demonstrate a runtime action-execution failure.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The trace and source confirm an ABTI accounting defect: repeated completed feedback records are counted as completed actions, producing a misleading discrepancy. The evidence does not support associating this with an authoritative roadmap milestone or asserting the 116 records represent runtime failure.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V2.0.13-GCA-Starter"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

In ABTI runtime accounting, report feedback-record count separately from completed execution count. Derive completed actions from unique terminal execution IDs with a documented precedence rule for `action.execution` and `action.execution_feedback`; do not sum repeated feedback observations. Treat physical input events, distinct dispatched execution IDs, and completed programs as separate measures. Flag a completed execution with no dispatch only when the execution contract requires physical input, or mark the result inconclusive when that contract is unavailable. Preserve the raw counts for auditability.

Instrument the physical-input boundary to record keydown and keyup transitions, confirmed held state with timestamps, and the execution or lifecycle reason for every interval without a dispatch. Use that evidence to correct the specific release, observation, or dispatch path responsible; the current artifact does not support selecting one safely.

**Regression test**

Add synthetic `episode_runtime` and R-12 cases with one selected execution, multiple `running` feedback records, repeated `completed` feedback records, one completed `action.execution`, and multiple physical input events sharing one execution ID. Assert one completed execution, separately reported feedback rows, selected count one, dispatched execution count one, and no false R-12 failure from duplicate feedback. Add a case for a completed non-input program to verify it is not reported as a dispatch failure without an explicit input-required contract.

Add a focused trace-backed regression with controlled sequences for (1) a key held across a delayed observation, (2) a key explicitly released during that delay, and (3) lifecycle restart during a delayed observation. Assert the recorded held-state timeline and the responsible execution path at each dispatch boundary. This is a proposed test; none was run.

**Measurable acceptance criteria**

On the retained V2.0.13 artifact, report 137 selected action executions, 136 completed executions, one nonterminal execution, 155 completion feedback records, 20 distinct dispatched execution IDs, and 1,056 physical input events as separate quantities. The accounting check must not classify 155 feedback records as 155 completed actions or mark a completion-versus-selection fault solely due repeated feedback. Any no-dispatch finding must identify its execution contract and use execution IDs, not event-row totals.

For every interval over 1.0 second, trace data identifies whether a physical key or button remained held, the exact transition time if it changed, and the responsible decision or lifecycle/dispatch path. The regression passes all three controlled sequences and reports zero intervals with unknown held state or unattributed dispatch gaps.

**Remaining uncertainties**

Previously established: The compact evidence and targeted trace inspection do not identify the exact source of the benchmark’s effective-actions metric, though its value matches the 136 completed `action.execution` records. The artifact has no screenshot references for this accounting issue; no semantic gameplay decision or causal score claim is assessed. The 116 no-dispatch count may reflect programs that can complete without physical dispatch or a mismatch in provenance identity; the supplied evidence does not resolve which.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

### GCA-V2013-04 — Gameplay lifecycle remained uncertain for the episode

**Consolidated issue IDs**

GCA-V2013-04

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

off_line

**Trace evidence**

ABTI E-01 reports uncertain/unknown lifecycle for 58.4 of 58.4 observed seconds. The per-game diagnostics report zero active gameplay seconds and 293 lifecycle samples without lifecycle state counts. At the same time, the episode completed with raw score 15. The supplied evidence does not include exact lifecycle or screenshot event IDs to determine whether the classifier violated its contract.

**Source functions**

Trace event `959a2a5bf8e54ec3937282544c4f3e16`, sequence 3064, observation `gga-1:off_line:1188`; screenshot `episodes/gcastarter-v2-0-13-offline-restart-codex-60s_r01_01_off_line_off_line/screenshots/frame-000001188.jpg`; official final frame `official_runtime/gcastarter-v2-0-13-offline-restart-codex-60s_r01_01_off_line/off_line/final.jpg`; source fallback `agents/gga_adapter.py` function emitting `lifecycle_state` at lines around 1593–1615.

**Root cause**

Partially confirmed: at the end of the episode the agent reports unknown lifecycle while the retained frame visibly shows the title/start screen. The evidence cannot show whether that state persisted for all 58.4 seconds or whether active play occurred earlier. The diagnostic uncertainty duration alone is insufficient to establish classifier failure over the whole episode.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "A retained end-of-episode title screen corresponds to a decision recorded as unknown, indicating a lifecycle evidence/classification defect at that observation. The supplied trace does not support extending that finding across the full 58.4 seconds or associating it with a roadmap milestone.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V2.0.13-GCA-Starter"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Inspect the lifecycle evidence path feeding `agents/gga_adapter.py`: preserve a supported title/start-screen state from the visual lifecycle manager in decision evidence instead of defaulting absent lifecycle data to `unknown`. Ensure sampled lifecycle evidence is emitted with observation IDs and state so duration aggregation can distinguish title, active play, and genuinely unknown observations. Do not infer earlier states from the final frame.

**Regression test**

Add a trace-backed regression fixture with a retained title-screen observation and corresponding lifecycle state; verify the emitted decision evidence preserves that state and the duration summarizer attributes the covered interval to title rather than unknown. Include a separate active-play observation and a genuinely missing-lifecycle-evidence case to ensure they remain distinct.

**Measurable acceptance criteria**

On synthetic traces, title, active, and missing/unknown observations are separately counted and sum to the covered observation duration; the title-screen fixture has zero unknown duration for its covered interval. On a retained benchmark artifact with adequate lifecycle samples, the report includes observation IDs and state counts and does not claim uncertainty for intervals supported by title or active evidence. This investigation does not validate gameplay-score impact.

**Remaining uncertainties**

Previously established: No exact lifecycle transition events or representative retained frames covering the full 58.4-second interval were identified. Thus active play versus title/lifecycle screen across the whole interval remains unresolved. No semantic gameplay decision assessment is included because exact pre/post screenshots and trace evidence for a decision-quality judgment were not available.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### GCA-V2013-03 — Selected behavior visual quality was not assessed

**Consolidated issue IDs**

GCA-V2013-03

**Related findings / functional areas / groups**

off_line:visual_quality_not_assessed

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

off_line

**Trace evidence**

The supplied finding off_line:visual_quality_not_assessed reports 274 behavior transitions, zero reusable-behavior candidate observations, and zero assessment windows with pre/post screenshots. The supplied component_decision_windows and attached_visual_evidence arrays are empty; no behavior decision event or observation IDs are available to judge specific behavior outcomes.

**Source functions**

Trace: `episodes/gcastarter-v2-0-13-offline-restart-codex-60s_r01_01_off_line_off_line/trace.jsonl`, lines 10, 14, 36, 44, 47, and 50. Screenshots: `episodes/gcastarter-v2-0-13-offline-restart-codex-60s_r01_01_off_line_off_line/screenshots/frame-000000028.jpg`, `frame-000000032.jpg`, and `frame-000000036.jpg`. Relevant runtime source is not identified by the compact evidence index; source functions were not confirmed.

**Root cause**

The supplied finding was based on an incomplete evidence index: although its sampled decision-window and visual-evidence arrays were empty, the authoritative trace contains screenshot references and exact CPU decision records. The artifact permits a limited visual review, but does not support a broad assessment of the reported 274 transitions or reusable-behavior effectiveness.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F7"], "justification": "The missing-evidence claim is partially resolved for sampled CPU decisions: exact trace IDs, observations, and three retained frames enable limited visual assessment. The evidence does not establish representative quality across the 274 transitions, identify source functions, or justify a runtime defect or roadmap association.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For future visual-quality investigations, populate each assessment window from the trace with the selected decision event, its observation ID and screenshot reference, plus the nearest retained post-action observation and screenshot. Preserve the event-to-execution linkage and mark a window inconclusive if a matching post-action frame is unavailable. This artifact supports identifying the selected behavior and reviewing the sampled frames, but no policy correction is justified by this limited evidence.

**Regression test**

Add a read-only ABTI regression fixture with a CPU-selected decision whose trace includes a screenshot reference, a later skip observation, and a subsequent retained frame. Verify that window construction returns exact event IDs, observation IDs, screenshot paths, and ordering; when a referenced screenshot is missing, verify the window is marked inconclusive. No test was run as part of this investigation.

**Measurable acceptance criteria**

On the fixture, every eligible selected behavior window resolves its exact pre-decision and post-decision screenshot references and event/observation IDs, or is explicitly marked inconclusive when evidence is missing. On a future retained artifact with at least one eligible window, an independent reviewer can assess the visual change without opening a full trace or bulk screenshot payload. Do not claim a behavior-quality rate until the eligible sample count and assessment results are reported.

**Remaining uncertainties**

Previously established: The limited frames show the start prompt unchanged at observations 28 and 32, followed by active gameplay at observation 36. The evidence does not establish the exact transition timing or prove that the selected `Space` action caused it. The six-step empty-key sequence at observation 36 cannot be judged beyond its visible association with active gameplay. No repeated-use sample was independently assessed, and the remaining transitions were not reviewed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 274 | 0 | 0 |

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=274.
