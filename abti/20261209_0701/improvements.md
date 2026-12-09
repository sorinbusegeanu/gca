# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (4)

**Counts by severity**

high (1), medium (4)

**Counts by target version**

Unresolved (5)

## Current-version corrections

### V10245-03 — Action selection continues after the game reports mission success

**Consolidated issue IDs**

V10245-03

**Related findings / functional areas / groups**

blarglike:visually_inappropriate_behaviour

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

At observation gga-1:blarglike:996, the screenshot shows Battery 0 and “MISSION SUCCESS,” while CPU selected a follow_target flower behavior and a physical execution is paired with frame 1000. The evidence does not show whether this action changed the terminal state or affected scoring.

**Source functions**

`harnesses/lifecycle.py`: `VisualLifecycleManager.classify_text`, `_consume_ocr`, and `observe`; `harnesses/hybrid.py`: lifecycle arbitration around `lifecycle_control` and selected-plan suppression (approximately lines 5696–5771). Trace events `b53570beff094255858723745941ac68`, `43becda6e5384a8ea3e11d0bd879152b`, and `6d6fceba83cc4aba95d2c64ca646ee8d`; observations `gga-1:blarglike:996` and `gga-1:blarglike:1000`.

**Root cause**

Confirmed runtime gating failure: terminal success was visible in the exact pre-action observation, yet lifecycle remained `active` and the CPU action was dispatched. The trace does not establish why recognition failed: the decision marks capture timing uncertain, and its lifecycle evidence contains no OCR success finding. `VisualLifecycleManager.classify_text` recognizes success text and `VisualLifecycleManager.observe` has freshness and timestamp gates; the available trace does not show whether OCR missed the text or its evidence was rejected by those gates. `HybridHarness` decision arbitration uses `lifecycle_decision.control_required` to suppress CPU actions, so the active classification left the CPU plan eligible for dispatch.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F2", "F7"], "justification": "A non-lifecycle action was physically dispatched despite visible terminal success in its exact pre-action observation. This is a runtime terminal-gating defect within the current version; the trace does not prove an effect on score or terminal outcome.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "V10.2.45"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Make current-observation terminal recognition a hard action gate: when success/failure is recognized from the same observation used for selection, clear or replace the CPU plan before dispatch. Preserve the freshness and provenance requirements; when capture uncertainty prevents confirmation, add a conservative terminal-text safeguard or explicit uncertain-state no-op policy so a visibly terminal screen cannot fall through to ordinary gameplay actions. Emit trace evidence for the recognized terminal signal, gate outcome, and suppression reason.

**Regression test**

Add a regression to `tests/test_v81_lifecycle.py` and/or a hybrid dispatch test: provide an observation whose screenshot/OCR contains `MISSION SUCCESS`, then offer a non-empty CPU action. Assert lifecycle classifies success for that current observation, `lifecycle_control` owns the action slot, no CPU physical input is dispatched, and the trace records the suppression reason. Add a stale or unrelated-frame control case to verify the safeguard does not accept non-current OCR as terminal evidence.

**Measurable acceptance criteria**

The synthetic same-observation success case yields zero CPU physical dispatches and a terminal lifecycle decision; stale-frame terminal text does not silently trigger the current-frame success path. On a retained or new benchmark trace, every current-frame OCR-confirmed success/failure decision has no subsequent non-lifecycle CPU dispatch sourced from that observation. Score impact remains unvalidated until a benchmark runs.

**Remaining uncertainties**

The trace does not reveal whether OCR failed to recognize `MISSION SUCCESS` or whether timestamp uncertainty made its OCR result ineligible. The post-dispatch screenshot still shows success but cannot establish action impact or scoring causality.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V10245-01 — Reusable behavior outcomes remain unverified despite repeated dispatches

**Consolidated issue IDs**

V10245-01, V10245-02

**Related findings / functional areas / groups**

blarglike:reusable_behavior_effect_unverified

**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F6, F8, F9, F1, F5

**Functional groups**

G2, G3, G5, G6, G1

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The run reports 25 behavior candidates, 6 CPU selections, 14 dispatched candidates, and zero progress/completion outcomes. At observation gga-1:blarglike:624, follow_path was selected and dispatched; the supplied frames show the player against a wall with the game’s wall-collision message. Other selected behaviors have supplied before/after frames, but these short windows do not establish target progress. The earlier finding blarglike:reusable_behavior_effect_unverified is retained under this valid issue ID.

The episode scored raw 1 and normalized 0.0. The supplied frames show battery falling from 32 at frame 624 to 15 at 692, 3 at 740, and 0 at 996 while nutrients and floor remain 1. At frame 996 the game reports mission success, but the objective of reaching the stairs and progressing floors was not achieved. The compatible V10.2.44 episode scored 0.0011098779134295228.

**Source functions**

episodes/gga-1:blarglike/trace.jsonl events f5e4d9123ea04f1cb004d6045712b1af and e3a9d23dc8624ff8a0463dfd53d9a620; supplied screenshot pairs for observations gga-1:blarglike:624, :692, :740, :900, :996, and :1112; roadmap V10.2.45 evidence package

Artifact root /home/zodrak/gca/data/experiments/V10.2.45/20261209_0701. Retrieved trace lines 2857–2862 and 3264–3268 from episodes/20261209_0701_r01_01_blarglike_blarglike/trace.jsonl and inspected the six referenced screenshots, including frame 996 and frame 1000 from the supplied component-decision window. No source files were referenced in the index; none were used.

**Root cause**

The supplied evidence confirms repeated dispatches without recorded progress, but does not establish whether behavior selection, target localization, action duration, or outcome attribution caused the pattern. The required repository source references were not supplied.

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

For a future corrective change, gate resource-following and path-following selections on a fresh, usable target or current route, and prioritize verified stairs progression when the battery reserve is low. Emit a traceable reason when navigation is blocked or no route/target is actionable, then replan from the latest observation. Treat this as a proposal: the current evidence does not identify a confirmed source defect or authorize a register change.

**Regression test**

Add a recorded-evidence regression fixture around the :624 and :692 decision contexts. Verify that an unavailable visual assessment or stale/unverified target does not count as successful navigation; low-battery decisions must either select a currently supported resource/stairs route or emit a blocked/replan reason. Do not claim gameplay improvement from this fixture alone.

**Measurable acceptance criteria**

In the regression fixture, every selected navigation/resource behavior has a fresh supporting route or target, and unavailable visual assessment is not recorded as progress. In a later matched blarglike validation, require floor progression beyond 1 with nutrients preserved and battery replenishment/progress events attributable to confirmed actions; report normalized score and per-episode evidence. The current investigation provides no validation result.

**Remaining uncertainties**

Unavailable

### V10245-04 — Strategic guidance has no attributed objective progress

**Consolidated issue IDs**

V10245-04

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F1, F5, F8, F9

**Functional groups**

G1, G3, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

E-06 reports 87 applicable guidance events and zero followed by attributed progress. The run reports 32 objective reward events, 13 attributed rewards, and 13 learning updates, so the zero guidance association does not by itself prove the reward pipeline failed. The report explicitly describes the association as temporal, not causal.

**Source functions**

Artifact: /home/zodrak/gca/data/experiments/V10.2.45/20261209_0701/episodes/20261209_0701_r01_01_blarglike_blarglike/trace.jsonl, sequences 485, 502, and 519. Source-function references were not supplied in the artifact index, so the producing functions could not be confirmed within the permitted evidence scope.

**Root cause**

Partially resolved: the sampled guidance was recorded as accepted/applicable but made no candidate-score or action-selection change. Whether any of the other applicable guidance events influenced CPU selections, or whether any resulting objective changes were captured by attributed-reward indicators, remains unresolved. Temporal reward events elsewhere in the episode do not establish that connection.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F1", "F5", "F8", "F9"], "justification": "The evidence resolves the sampled events but does not establish behavior across all 87 guidance events or confirm the reward-attribution path. No defect or authoritative roadmap milestone is established.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

For each guidance request and subsequent CPU decision, preserve a trace-linked comparison of candidate scores, selected action, counterfactual action, and whether guidance changed either. Link objective-reward indicators to the same guidance request and selected action only when the trace establishes that chain; otherwise retain an explicit unattributed or unresolved state. Avoid treating accepted/applicable guidance as evidence of influence.

**Regression test**

Add a regression test with trace fixtures for: accepted guidance that leaves candidate scores and selection unchanged; guidance that changes selection followed by a linked attributed objective reward; and objective rewards with no supported guidance/action link. Assert that only the second case counts as guidance-associated attributed progress, while the other cases remain no-influence or unresolved as appropriate.

**Measurable acceptance criteria**

On retained traces, report guidance influence separately from guidance acceptance: count selection changes only when the selected action differs from its recorded counterfactual or a documented score change is tied to the decision. Count attributed objective progress only when the trace links it to that guidance/action within the configured horizon. The three cited events must count as no selection influence; unlinked reward events must not increase attributed-progress counts. Validate these criteria against synthetic fixtures and a retained artifact before reclassifying the issue.

**Remaining uncertainties**

Previously established: No exact pre/post screenshots are indexed for observations 116, 120, or 124; no producer source files are referenced; and the supplied deterministic index does not provide a complete per-guidance selection-to-reward chain. The observed zero association therefore does not prove a reward-pipeline defect or establish that all guidance was ineffective.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V10245-05 — Tactical recommendations rarely change the selected action

**Consolidated issue IDs**

V10245-05

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

medium

**Functional areas**

F5, F7, F8

**Functional groups**

G3, G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

T-05 reports 292 recommendations, 9 CPU agreements, 1 selected recommendation, 0 changed CPU decisions, and 1 dispatch. The provided tactical window at observation gga-1:blarglike:76 says the recommendation was rejected without an execution outcome, so its appropriateness cannot be judged from that window.

**Source functions**

T-05 and component decision window for observation gga-1:blarglike:76 in the supplied V10.2.45 evidence

**Root cause**

The supplied aggregate does not establish whether recommendations were unsuitable, stale, or correctly rejected by arbitration. No tactical pre/post action pair for the listed window is supplied as a judgment basis.

**Roadmap milestone**

V8.7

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

### V10245-06 — Long model inference delays strategic responses

**Consolidated issue IDs**

V10245-06

**Related findings / functional areas / groups**



**Category**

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

blarglike

**Trace evidence**

Three completed inference calls have a median latency of 28.587 seconds and p95 of 34.781 seconds. One of four requests failed; its event is at elapsed gameplay time 79.97 seconds, after the 60-second episode duration. The episode still recorded 268 effective actions and no decision timeouts.

**Source functions**

Run metrics, M-05, and R-06 evidence in the supplied V10.2.45 ABTI report

**Root cause**

The evidence establishes long inference latency and one post-episode failure, but not a resulting in-episode score loss or execution defect.

**Roadmap milestone**

V12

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
| blarglike | 25 | 6 | 6 | 14 | 0 | 6 / 80 | 23 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=7; assessment_returned_unclear=10; not_sampled_within_assessment_budget=57.
