# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (2), low (1), medium (1)

**Counts by target version**

Unresolved (3), V10.2.34 (1)

## Current-version corrections

### V10.2.34-01 — CPU-selected reusable behavior fails before arbitration

**Consolidated issue IDs**

V10.2.34-01

**Related findings / functional areas / groups**

blarglike:reusable_behavior_decision_failed_before_arbitration

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F7, F9

**Functional groups**

G4, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

At observation `gga-1:blarglike:604`, CPU selected `follow_target` candidate `action:semantic:behavior:follow_target:flower_patch:begin_run:entity:2623540d0d:flower_patch:131` (event `c16373831c43457c94b81455b2df1510`). Final arbitration event `875f2d95302e41829196fd59cbaeb0fd` records `decision_failed_before_final_arbitration`; the supplied finding identifies `AttributeError: 'ControllerProposal' object has no attribute 'reason'`. No dispatch or outcome followed.

**Source functions**

`harnesses/hybrid.py`: `_proposal_selection_reason` (lines 233–238) and `HybridHarness.decide` behavior selection trace branch (line 4654). `harnesses/runtime.py`: `ControllerProposal` (lines 16–36). Existing regression test: `tests/test_hybrid.py::test_behavior_selection_trace_uses_declared_controller_decision_note` (lines 2756–2765). Roadmap label: `V10 — Spatial understanding and world modelling` (`docs/roadmap.md`).

**Root cause**

The failing decision-selection branch is the reusable behavior selection trace emission in `HybridHarness.decide`: its `behavior.lifecycle` payload obtains `selection_reason` from the CPU proposal. `ControllerProposal` declares `decision` but no `reason` field (`harnesses/runtime.py`, class `ControllerProposal`). The appropriate rationale contract is `proposal.decision.note`; the helper should safely read that field and return an empty string when absent or non-string. The available checkout already routes the trace emission through `_proposal_selection_reason`, which uses `getattr` and falls back to `decision.note`, so the failing artifact and current source do not represent the same effective implementation. The historical failing expression/revision cannot be confirmed from the supplied evidence.

**Roadmap milestone**

V10

**Recommended target version**

V10.2.34

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F9"], "justification": "The benchmark records a decision failure after CPU behavior selection and before arbitration or dispatch. The affected behavior-selection trace branch is within the V10 milestone; the current source contains a likely correction, but the recorded failure remains unresolved for the artifact revision until a matching implementation and regression evidence are confirmed.", "roadmap_milestone": "V10 — Spatial understanding and world modelling", "severity": "high", "target_version": "V10.2.34"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Keep the selection trace branch calling `_proposal_selection_reason(cpu)` and use `cpu.decision.note` as the declared rationale source; do not add a `reason` field to `ControllerProposal` solely to satisfy this consumer. Ensure the helper tolerates missing, null, or non-string notes. Verify that the benchmark revision actually includes this implementation, since it is present in the inspected checkout but the trace records the earlier failure.

**Regression test**

The existing `test_behavior_selection_trace_uses_declared_controller_decision_note` covers using `Decision.note`. Extend regression coverage for absent and non-string notes and verify behavior selection proceeds without raising. Tests were not run, consistent with the read-only investigation request.

**Measurable acceptance criteria**

In deterministic tests, selection with `ControllerProposal` instances lacking a `reason` attribute must not raise; a string `decision.note` is emitted as `selection_reason`, otherwise the value is empty. In a subsequent relevant benchmark trace, the selected behavior must reach arbitration without this AttributeError, with zero occurrences of this failure and traceable dispatch or an explicit arbitration outcome for the candidate. This investigation did not run a benchmark, so gameplay impact remains unvalidated.

**Remaining uncertainties**

The two referenced screenshots are listed, but no action was dispatched from the failed decision, so there is no exact pre/post action pair supporting a semantic decision-quality assessment. The current source differs from the failure implied by the artifact; the artifact's exact source revision is unavailable. The issue's causal gameplay or score effect is not established.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10.2.34-02 — Long action starvation gap during owned lifecycle

**Consolidated issue IDs**

V10.2.34-02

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

blarglike

**Trace evidence**

R-09 and R-10 report a 22.2-second gap from 37.6s to 59.8s with valid action proposals, owned by lifecycle; observations span `gga-1:blarglike:752` to `gga-1:blarglike:1196`, following execution `06b7d1b8d9644ce7be77d17d8ed9af49`. The episode had 131 CPU opportunities suppressed by lifecycle and only 23.2 seconds of active gameplay in 59.4 seconds of lifecycle time.

**Source functions**

The artifact index supplies no source_files and no source function or line. Source function attribution is unresolved. Trace evidence: lifecycle.evidence event 992e84f0216043989dee092740b618f3; agent.decision event 442aa00ea7cb4f199beb3febe134042f; lifecycle.source_recognition event 70d3cbae3bf641da9bd5b089cb589adc. Screenshots: episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000608.jpg and episodes/20261208_2058_r01_01_blarglike_blarglike/screenshots/frame-000000752.jpg.

**Root cause**

The lifecycle transitioned from active to success after visual/OCR recognition of the mission-success overlay. The terminal-overlay protection then retained success and suppressed CPU dispatch through the interval. This explains which state and transition prevented dispatch. Available evidence does not establish a runtime lifecycle defect; the ABTI starvation finding appears to count post-success CPU proposals as actionable starvation.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The requested lifecycle question is answered: active->success at 37.4s, followed by protected terminal-state ownership. Evidence does not support a gameplay runtime defect; the likely remaining issue is ABTI check classification, whose source implementation and roadmap association are not available in the supplied artifact references.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Review the ABTI R-09/R-10 classification so lifecycle-owned gaps after explicit success or another protected terminal state are not counted as action starvation solely because CPU proposals exist. Preserve starvation findings for lifecycle ownership that suppresses actions while the episode remains active. Source-level implementation location remains unverified from the supplied artifact references.

**Regression test**

Add a regression test using a compact synthetic trace with active->success, explicit terminal-overlay evidence, and CPU proposals during the protected terminal state; verify R-09/R-10 do not report actionable starvation. Add a paired active-state case with the same suppressed proposals and verify the starvation checks still fail.

**Measurable acceptance criteria**

For a retained trace where terminal success is explicitly supported by the exact observation screenshot and lifecycle evidence, R-09/R-10 must not count post-transition proposals as actionable starvation. For an otherwise equivalent active lifecycle trace, the checks must continue to detect prolonged suppression. Confirm with a retained benchmark artifact before changing the persistent classification.

**Remaining uncertainties**

Previously established: The supplied artifact index has no source file references, so source function attribution and confirmation of the R-09/R-10 predicate logic remain unresolved. The overlay and trace strongly support genuine terminal success, but the ABTI check should be verified against its source and a retained artifact before altering the persistent issue register.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V10.2.34-03 — Strategic guidance produced no associated objective progress

**Consolidated issue IDs**

V10.2.34-03

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F8, F9

**Functional groups**

G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

E-06 reports 85 applicable guidance events and zero guidance-followed-by-attributed-progress associations over a 20-second horizon. The run records 148 indicator measurements but zero objective reward events or attributed rewards; this does not establish whether guidance was poor, execution prevented progress, or reward attribution lacked evidence.

**Source functions**

ABTI check E-06 and functional diagnostics G5; cited guidance events include `5dc79c44f4c7401ca88776e0149752bd` and `6d6f35a7d2874350ae1a56552eca8c5d`.

**Root cause**

Unresolved: the supplied evidence has no attributed progress events with which to distinguish strategic quality from execution or measurement/attribution limitations.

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

### V10.2.34-04 — One strategic inference request failed

**Consolidated issue IDs**

V10.2.34-04

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

low

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-06 records one failed request, with four of five requests completed; the cited event occurred at elapsed gameplay time 81.516s, after the configured 60-second episode duration. The supplied check does not show that this failure affected an in-episode decision.

**Source functions**

ABTI check R-06; event `b9d498f79d524ca386300f0af740c3c6`.

**Root cause**

The supplied evidence records a failed request but does not identify its failure cause; its timestamp is post-episode.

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

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 2 | 1 | 0 | 0 | 0 | 3 / 51 | 9 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=17; assessment_returned_unclear=4; confirmed_execution_not_linked_to_decision=30; not_sampled_within_assessment_budget=27.
