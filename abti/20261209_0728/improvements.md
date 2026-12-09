# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1)

**Counts by severity**

high (1)

**Counts by target version**

V10.2.48 (1)

## Current-version corrections

### V10248-01 — Reusable behaviors retain the completed title-screen objective during active play

**Consolidated issue IDs**

V10248-01, V10248-02

**Related findings / functional areas / groups**

blarglike:reusable_behavior_effect_unverified

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F1, F3, F6, F9, F5, F8

**Functional groups**

G1, G2, G3, G6, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

At observations gga-1:blarglike:624, :632, :700, :720, and :972, CPU-selected reusable behaviors still name the objective as “The game is at its title screen; press any key to begin before play,” while the supplied screenshots show active gameplay. The behavior pipeline reported 19 candidates, 7 CPU selections, 5 physical dispatches, and zero progress/completion outcomes. Examples: selection events 3605dd50c8e549728c25105f0e4982ac, 0528dbba41314bc1b3375d40fac45d91, 5eb71ee53a264a7581958f88ff5bb8b7, bbc5daa9d44541deb2e4de9b3b894dcb, and 348342b3e5e54698984ad13dcfd5535e. The paired frames show unchanged player position after the first selected ArrowDown, movement after later actions, and no demonstrated objective completion; those outcomes do not establish the behavior’s causal effect.

V10.2.48 scored 0.0011098779134295228 (raw 2), matching V10.2.47 but below the historical V10.2 score of 0.1120976692563818. This is a single-game, single-episode result and does not establish a cause. Active-play screenshots show battery declining while score remains 1 across several supplied windows.

**Source functions**

Trace: `episodes/20261209_0728_r01_01_blarglike_blarglike/trace.jsonl`, lines 453–455 for initial objective commit, line 2737 for candidate pool, lines 2740–2741 for selection, and line 2761 for physical dispatch. Key observation IDs: gga-1:blarglike:8, :624, :632, :700, :720, :972. Screenshot inspected: `episodes/20261209_0728_r01_01_blarglike_blarglike/screenshots/frame-000000624.jpg`; other supplied screenshot references: `.../frame-000000632.jpg`, `.../frame-000000700.jpg`, `.../frame-000000720.jpg`. Source functions: `HybridHarness._advance_lifecycle_entry_objective` (`harnesses/hybrid.py`), its lifecycle decision caller in the observation path, the late-objective initialization branch in the strategic update commit path, `_refresh_objective_dependents`, and `AdaptiveExplorer.update_visual_candidates` (`harnesses/cpu/adaptive_explorer.py`). Objective helper: `advance_lifecycle_entry_objective` (`harnesses/objectives.py`).

V10.2.48 trace: episodes/20261209_0728_r01_01_blarglike_blarglike/trace.jsonl, lines 2740–2741 and 2793; strategy influence event at line 467. Relevant functions: harnesses/cpu/behaviors.py::follow_target and behavior dispatch; harnesses/cpu/adaptive_explorer.py::_add_behavior_candidates (behavior candidate generation); harnesses/hybrid.py behavior candidate selection and ranking. These source functions generate/dispatch behaviors and rank candidates; the trace itself confirms the stale objective and selection.

**Root cause**

The handoff is intended to occur in `HybridHarness._advance_lifecycle_entry_objective` after a confirmed transition to active play, with a late-initialization fallback in the strategic update commit path. Candidate construction in `AdaptiveExplorer.update_visual_candidates` reads `_current_objective_id` and `gameplay_context.objective` as supplied and does not independently retire a completed lifecycle entry objective. The trace shows no subsequent objective-state change in the targeted evidence and candidates still use `begin_run`; it does not identify whether lifecycle recognition missed the transition, the late-initialization condition did not run, or a later objective-model merge restored the entry objective. Outcome linkage beyond the cited selection/dispatch windows is also not proven by this targeted inspection.

**Roadmap milestone**

V10

**Recommended target version**

V10.2.48

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F3", "F6", "F9"], "justification": "The trace and screenshot directly confirm a completed title-screen objective is attached to behavior candidates selected during active play. The exact failed handoff branch remains unresolved, so the correction should target lifecycle/objective commit ordering and merge preservation without claiming a narrower root cause.", "roadmap_milestone": "V10", "severity": "high", "target_version": "V10.2.48"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Make the objective handoff authoritative and monotonic: whenever a validated objective model is committed while the latest same-episode lifecycle state is active, retire a lifecycle-entry intermediate objective before storing or exposing that model. Ensure subsequent objective merges cannot restore a completed entry objective, and pass the resulting current objective ID and text together into candidate generation. Emit trace evidence containing prior/current objective IDs, transition source, and whether a later commit was rejected or normalized.

Invalidate or suppress candidates whose objective/lifecycle prerequisites no longer match the current observation. In particular, a begin_run behavior must not remain eligible after active gameplay is visible. Log the prerequisite and rejection reason so stale candidates can be distinguished from valid target following. Compare current and historical runs under a verified compatible protocol before attributing the overall score gap.

**Regression test**

Add focused regression coverage for both orderings: (1) active transition precedes objective-model initialization, and (2) model initialization precedes active transition. In each case assert the entry objective is completed exactly once, the current objective advances to the next intermediate or primary objective, a subsequent strategic merge cannot restore the entry objective, and generated reusable candidates carry the current ID/text. Also assert a non-lifecycle objective is not auto-completed. Do not run gameplay for this investigation.

Add a regression test with an active-game observation and a stale begin_run follow_target candidate: assert it is rejected and cannot be selected. Add a positive case showing begin_run remains eligible at a verified title screen. Validate both against the candidate generation and CPU ranking path.

**Measurable acceptance criteria**

For both initialization/transition orderings, a trace-backed unit test demonstrates that after confirmed active play no newly generated behavior candidate or CPU selection carries a completed lifecycle-entry objective ID or text; objective advancement is recorded once and later merges preserve it. Outcome tracking must emit a candidate-correlated progress/completed/failed/unknown terminal record or explicitly identify the candidate as still pending at episode end. Gameplay score impact remains unvalidated until a separately authorized benchmark runs.

In the stale-candidate regression case, zero begin_run candidates are selectable once active-play evidence is present, and a specific rejection reason is emitted. In a controlled, protocol-matched blarglike benchmark, record per-run raw and normalized scores and trace-linked objective progress; claim score improvement only if the predeclared comparison shows improvement across repeated episodes without reduced scoring coverage.

**Remaining uncertainties**

The targeted trace inspection did not establish which transition/commit branch failed, nor did it inspect every candidate outcome through episode end. The listed later observations are retained as supplied evidence; their complete lifecycle chains were not independently retrieved. No causal gameplay effect is inferred from the action outcomes or score.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

No issues recorded.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 19 | 7 | 7 | 9 | 0 | 5 / 66 | 19 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=15; assessment_returned_unclear=2; confirmed_execution_not_linked_to_decision=4; not_sampled_within_assessment_budget=44.
