# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (1)

**Counts by severity**

high (1), medium (1)

**Counts by target version**

Unresolved (2)

## Current-version corrections

### UNASSIGNED-R05 — Two decision timeouts during the episode

**Consolidated issue IDs**

UNASSIGNED-R05

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-05 reports two decision timeouts at event IDs 232fcf1c218a451a9982733ea53dc763 (43.2 s) and c463ef584389437182749f289018e033 (47.8 s). The supplied summary does not identify the timed-out decision stage or establish a gameplay effect. No execution errors were reported.

**Source functions**

`agents/gga_adapter.py`: `GGAAdapter.step` around lines 2096–2125 handles the `FutureTimeout` and emits `runtime.decision_timeout`; `_pending_cpu_fallback` around lines 1599–1645 repeats the previous CPU action or returns a wait when CPU lifecycle owns control. The trace’s post-timeout decisions are sequences 3006 and 3339.

**Root cause**

Confirmed adapter fallback defect: the synchronous `_decide(observation)` future exceeds the decision budget in `GGAAdapter.step`; the timeout handler calls `_pending_cpu_fallback`, which reuses the previous CPU action or returns a lifecycle-owner wait. It does not dispatch the CPU candidate already selected by arbitration for the current observation. In both cited cases the result is a release-input wait, leaving the current selected CPU action without a correlated physical dispatch.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F5", "F7"], "justification": "The adapter’s runtime timeout fallback drops a current CPU-selected action in the affected CPU lifecycle path. This is a bounded runtime reliability defect; the evidence does not establish a progression block or score impact.", "roadmap_milestone": "V9 — Official Kaggle GGA runtime integration (F1–F9 execution foundation)", "severity": "medium", "target_version": "V10.2.95-lumine2-cpu-quoted-restart-prompts"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

In the CPU lifecycle timeout path, return and dispatch the current observation’s selected, grounded CPU proposal when it is available, rather than falling back to the previous execution or an unconditional wait. Preserve observation/candidate identity through the resulting action and only record physical execution after an `input.dispatched` confirmation.

**Regression test**

Add an adapter regression that delays `_decide` beyond the 0.2 s budget while CPU lifecycle ownership is active and a grounded current-observation candidate is selected. Assert the returned action matches that candidate, retains its observation/candidate IDs, and is physically dispatched; also assert the timeout path does not emit an input-releasing wait in place of that available candidate. Cover both ArrowRight-like and ArrowLeft-like selected candidates or parameterize the direction.

**Measurable acceptance criteria**

In the timeout regression, 100% of cases with an available selected CPU candidate dispatch that candidate for the same observation, with zero fallback waits suppressing it. A timeout without a selected candidate may use the existing safe fallback, and no action is counted as physically dispatched without a matching `input.dispatched` trace event. No gameplay validation was run for this read-only investigation.

**Remaining uncertainties**

Previously established: The trace confirms that neither selected candidate was physically dispatched from its source observation, but it does not establish whether a later action produced the same gameplay effect. No causal gameplay outcome or score impact is inferred. Screenshots are identified by exact observation but were not used to assess decision semantics.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### blarglike:long_inter_dispatch_gap — Long gaps between physical action dispatches

**Consolidated issue IDs**

blarglike:long_inter_dispatch_gap, UNASSIGNED-R12

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F4, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Four inter-dispatch gaps exceeded 1 second; the maximum was 5.8 seconds. The supplied evidence does not establish whether an input remained held during those gaps or why dispatch paused. Finding references: 9b4692e70b4e42b8bd3e9dab71019b41, 14795aa1e95e4f3f91b2761d1a4f3fd6, c20b6e577a544f19aa151f60e50aede7, c49a723dc26e42c09d7111949d8d1c11, ad117acc12134b35b98038f503f41ca3, 20264d3b0f914542a0550dc2fc270948, 08a380cb632042fc8a1f248696226e60, d05f02a3366d4a2fbccea5daf4d62c11. The run scored raw 1 / normalized 0.0; that score alone does not establish the gaps’ cause or effect.

R-12 reports 585 effective actions, 292 traced completed actions, and 293 selected action decisions; it flags both differences. The trace reports 242 physical dispatches and 50 completed executions without physical dispatch. The check provides no event IDs for the mismatches, so their cause cannot be localized from supplied evidence.

**Source functions**

Trace: episodes/v10-2-95-quoted-restart-blarglike-60-seed67_r01_01_blarglike_blarglike/trace.jsonl, cited event IDs and intervening decision/feedback events. Wait actions are handled in agents/lumine2.py:221; dispatch records are emitted in agents/gga_adapter.py:1172. No source defect is established by this trace.

`gca/gga_benchmark.py::_execute_program` (increments `execution_metrics["effective_actions"]` for each completed item in `actions`); result serialization in `gca/gga_benchmark.py` reports that counter as `effective_actions`. `tools/abti/checks.py` R-12 compares it with completed feedback and selected decision counts as if the units were reconcilable. Relevant trace references: `episodes/v10-2-95-quoted-restart-blarglike-60-seed67_r01_01_blarglike_blarglike/trace.jsonl`, lines 1004–1006 and 1066–1068. Event IDs: `afece536d17c46d6a7db2a06b70c9586`, `ad117acc12134b35b98038f503f41ca3`, `b19fb4eda5c247689d2aaf921a020736`, `165938c1f2474bfabae8a836da8b98f5`, `20264d3b0f914542a0550dc2fc270948`, `390b9c99db384eecac74b8650b20ce55`. Observation IDs: `gga-1:blarglike:264`, `gga-1:blarglike:292`.

**Root cause**

The gaps were caused by repeated agent decisions of wait (duration_ms 200), whose executions completed without physical input. This explains the dispatch pauses in the cited trace. Whether those waits were inappropriate for the visible game state is unresolved; the supplied compact evidence does not establish that.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F4", "F7"], "justification": "The trace resolves the dispatch-gap mechanism as completed wait decisions and shows no confirmed input held throughout the gaps. Whether those waits were incorrect depends on visual game context not established here, so a defect classification or corrective target version is unsupported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

If follow-up screenshot review confirms the game remained actionable during repeated waits, change the wait policy to re-evaluate the latest observation and select an executable action when one is grounded in the visible state; retain waits when no grounded action is available. The current evidence alone does not justify implementing that change as a defect fix.

Reconcile R-12 using a shared unit: count successfully completed action commands by their action-level execution IDs, and compare against the sum of commands in completed executions. Keep selected decisions and completed execution counts as separate quantities. If only execution-level feedback is available, do not flag a command-count mismatch from those aggregates; report the command reconciliation as unavailable.

**Regression test**

Add a deterministic trace regression covering repeated completed wait decisions between physical dispatches: verify held input is not reported as sustained after wait feedback, every next selected executable action is either dispatched or has an explicit failure/timeout record, and active actionable observations do not lead to an unbounded wait sequence. Do not infer semantic correctness without exact pre/post screenshots.

Add a regression test for a selected decision that schedules an execution containing multiple commands: assert `effective_actions` equals the number of successfully completed commands, while completed-execution feedback remains one per execution. Add an R-12 test confirming it compares like-for-like command counts and reports insufficient evidence when command-level counts are absent.

**Measurable acceptance criteria**

On a retained or synthetic trace with an actionable observation and a grounded action, no more than two consecutive 200 ms waits occur before an executable action is selected; that action is physically dispatched or has an explicit terminal error/timeout. For intentional waits, each completion records an empty held-input state. Validate the rule against exact pre/post screenshots before applying it to gameplay.

On a synthetic trace with one selected decision, one completed execution and two successfully completed commands, report 2 effective actions and no R-12 mismatch when the traced command count is 2. When only decision and execution totals are present, report command-level reconciliation as insufficient evidence; do not classify the different-unit totals as an accounting defect.

**Remaining uncertainties**

Previously established: The provided screenshot references were not needed to establish the trace-level wait sequence and were not used for a semantic assessment. The evidence summary's stated maximum of 5.8 seconds differs from the cited pair's input_dispatch_monotonic_s interval of about 7.11 seconds; the trace timestamps support the latter calculation. No causal claim about the score is made.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 23 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=23.
