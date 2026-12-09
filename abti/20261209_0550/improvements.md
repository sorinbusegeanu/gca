# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (2), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V887-01 — Objective indicators do not produce measurements or reward learning

**Consolidated issue IDs**

V887-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

medium

**Functional areas**

F1, F2, F8, F9

**Functional groups**

G1, G2, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

The objective pipeline reports one discovery attempt, four proposed and accepted definitions, but zero registered indicator definitions, measurements, rewards, or learning updates. The attempt was cancelled because the objective model was unavailable. V82-01 through V82-10 provide no measurement or attribution evidence. The supplied data does not establish whether cancellation explains the empty registry or whether another stage failed.

**Source functions**

harnesses/hybrid.py:9978-9983 (request-type field scoping), :10324-10356 (indicator registration and reward.indicators_discovered emission), :11516-11582 (indicator validation and acceptance), :11879 (staging accepted indicators). Relevant artifact: episodes/20261209_0550_r01_01_blarglike_blarglike/trace.jsonl. Indexed screenshots: episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg (observation gga-1:blarglike:8) and frame-000001196.jpg (observation gga-1:blarglike:1196); neither is the accepted-definition source observation gga-1:blarglike:160.

**Root cause**

Confirmed code-path defect: the response adapter validates and stages progress_indicators from entity_discovery, but HybridHarness._commit_strategic_update scopes entity_discovery updates to visual_entity_descriptions only. It therefore removes those accepted indicators before the registration block can call objective_reward_engine.register. Cancellation explains why the later indicator_discovery request supplied no alternative definitions, but not why the four accepted entity_discovery definitions were discarded.

**Roadmap milestone**

V8.8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F1", "F8", "F9"], "justification": "Accepted objective indicator definitions are discarded before registration, blocking the measurement and reward-learning pipeline in this configuration. V10 is the authoritative spatial understanding and world modelling roadmap milestone. The current patch version is the appropriate target for this corrective scope; gameplay impact remains unvalidated.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "V10.2.40"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Preserve progress_indicators from entity_discovery through _commit_strategic_update when objective reward collection is enabled, consistent with the existing validation and registration path. Keep the objective_reward_mode disabled filter. Alternatively, route accepted definitions through a registration path before applying entity-only scoping.

**Regression test**

Add a focused regression test for _commit_strategic_update using an entity_discovery proposal with one valid progress indicator and objective_reward_mode='coach'. Assert the indicator survives scoping, enters objective_reward_engine.indicators, and emits reward.indicators_discovered. Then supply a supported synthetic observation and assert the registered indicator is measured. Include a disabled-mode case confirming indicators remain filtered.

**Measurable acceptance criteria**

The focused regression passes for enabled and disabled modes. In a retained trace from the supported run configuration, an accepted entity_discovery indicator is followed by reward.indicators_discovered with registered_count greater than zero, then at least one valid reward.indicator_measurement for that registered ID. For learning acceptance, additionally require a separately evidenced attributed execution and applied learning update; do not infer score causality from these events.

**Remaining uncertainties**

The indexed screenshot evidence does not include observation gga-1:blarglike:160, so the four proposed definitions cannot be judged visually here. The exact indicator_discovery request was cancelled before response; this run cannot establish whether that response would have produced valid definitions. No semantic decision quality, measurement validity, reward attribution, learning update, or score causality is established by this investigation.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V886-01 — Objective progress and reward do not influence CPU selection

**Consolidated issue IDs**

V886-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Score remained raw 1 / normalized 0.0, with Nutrients: 1 and Floor: 1 in the supplied late screenshots. The benchmark reports 0 objective reward events and 0 objective-learning updates; E-06 reports 0/77 guidance events followed by attributed progress. This does not establish whether objective evidence was unavailable, extraction failed, or selection failed to use it. Comparable V10.2.39 score was 0.002220; one episode cannot establish a regression cause.

**Source functions**

Artifact evidence: `episodes/20261209_0550_r01_01_blarglike_blarglike/trace.jsonl` lines 13, 622, 632, 683, 2250, 2274, 3043, 645; screenshots `episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000000152.jpg` and `frame-000001196.jpg`; `abti/deterministic-evidence.json` objective_reward_pipeline.blarglike. Relevant source functions: `HybridHarness._select_v81c_request_type`, `HybridHarness._emit_indicator_discovery_eligibility`, the strategic proposal commit/indicator registration block in `HybridHarness`, and `AdaptiveExplorer.apply_objective_reward`.

**Root cause**

Partially localized, ultimate cause unresolved. The pipeline stopped before measurement: accepted discovery proposals did not yield any registered indicators. Source function `HybridHarness._select_v81c_request_type` can select indicator discovery, and the registration path in `HybridHarness` commits parsed `progress_indicators` to `ObjectiveRewardEngine` and emits `reward.indicators_discovered`. The supplied trace evidence does not show that registration event or its failure reason, so it cannot distinguish cancellation/stale proposal, commit-path omission, or another registration failure. With no reward records, `AdaptiveExplorer.apply_objective_reward` had no objective signal to apply to CPU selection. Strategic guidance’s lack of selection influence is separately confirmed at line 645, but is not established as the cause of missing objective measurements.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The missing stage is narrowed to discovery-to-registration, but trace evidence does not establish why registration did not occur or confirm a defective function. Keep as investigation pending a request-linked terminal event and source-backed failure cause; V10 is the supplied authoritative milestone and no corrective version is justified yet.", "roadmap_milestone": "V10", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Instrument and repair the discovery-to-registration handoff: preserve request/proposal IDs and emit a terminal trace outcome for every selected indicator-discovery request, including cancellation, staleness, validation, commit, registration count and reason. Ensure valid returned definitions reach the commit registration block and that the next observations are measured. Once measurements and attributable rewards exist, verify `AdaptiveExplorer.apply_objective_reward` updates the matching candidate/context statistics and affects a later ranking. Do not assign an unlinked score or HUD change to a candidate.

**Regression test**

Add focused tests for the strategic proposal lifecycle: accepted indicator definitions must be registered on commit; cancelled or stale proposals must produce an explicit terminal outcome and no registration; invalid definitions must report validation reasons; a registered HUD indicator must produce a measurement on subsequent observations; and a valid, uniquely attributed reward must update the matching CPU candidate exactly once and alter its later ranking when the test fixture makes that candidate’s objective value distinguishable. Include a case where another strategic request is selected and confirm the discovery request remains observable as pending or reaches a recorded terminal outcome.

**Measurable acceptance criteria**

In a retained blarglike trace, every selected indicator-discovery request has a terminal outcome linked to its request and observation. When valid definitions are accepted and committed, the trace records at least one registered indicator and subsequent measurement; when a visible indicator changes with sufficient confidence, it records an attributable objective reward, and the corresponding CPU learning event records candidate identity and an applied update. A deterministic regression test proves duplicate delivery applies at most once and a later CPU ranking changes in the expected direction. Report gameplay score impact as unvalidated until a benchmark runs; score movement alone does not prove causality.

**Remaining uncertainties**

Previously established: The supplied artifact index’s `analysis.json` reference was not present at the referenced location, so the available deterministic evidence and indexed trace records were used. The event at line 2250 is for `entity_discovery`, not the later selected `indicator_discovery` request; its four accepted definitions do not prove the objective indicator registry received them. There is no indexed CPU decision window, so the indexed screenshots and trace do not support a semantic judgment about individual CPU actions or causal attribution of the static objective HUD.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V886-03 — Spatial and action-effect evidence does not establish reliable navigation progress

**Consolidated issue IDs**

V886-03

**Related findings / functional areas / groups**



**Category**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F6, F7, F9

**Functional groups**

G2, G3, G4, G6

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Spatial updates and player identity were present (G2 reports 137 confirmed identity observations and two sampled positions), but G3 reports no reusable behavior candidates or outcomes, and no navigation path evidence is supplied. In the late screenshot sequence, the robot remains near the right side while repeated ArrowRight selections continue; the exact selections at observations gga-1:blarglike:1056, :1076, :1084, and :1092 are recorded under events 0b8399560c45475aaf819361c042d098, 3c921439d31e44478460121a7496e13b, 8bc46162520047c5aa4a065e2b091169, and cb01215378f44908a243991f22c648e7. Associated screenshots show no clear robot displacement across the supplied pairs. This establishes ineffective repeated behavior in those windows, but not whether perception, spatial planning, or CPU scoring caused it.

**Source functions**

docs/abti-issues.md:22; docs/roadmap.md:465-471; supplied trace events above and observation IDs. Producer function/line is not identified in the supplied evidence.

**Root cause**

Repeated rightward CPU actions appear ineffective after the robot reaches the right side; evidence does not isolate the component that should change the decision.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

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

### V889-04 — Tactical influence and physical-outcome accounting remains inconsistent

**Consolidated issue IDs**

V889-04

**Related findings / functional areas / groups**



**Category**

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

blarglike

**Trace evidence**

T-05 reports 293 recommendations, one selected recommendation and one changed CPU decision, but two dispatched actions and zero outcomes; all 296 tactical requests succeeded. Supplied late windows show CPU-selected ArrowRight actions physically dispatched and completed, with screenshots, while the window labels say the recommendation was rejected without an execution outcome. This supports a mismatch in the sampled attribution/accounting, but does not identify whether the defect is in tactical decision correlation, window construction, or totals.

**Source functions**

docs/abti-issues.md:31; supplied T-05 summary and events f70a1474cfd4436e839e26c3afd502f4, 20e09c0169d64d8bb8a1721eb3027517, 3c921439d31e44478460121a7496e13b, 8bc46162520047c5aa4a065e2b091169, and cb01215378f44908a243991f22c648e7. The supplied evidence does not name the relevant implementation function or line.

**Root cause**

Unresolved attribution mismatch: the sampled decisions have physical executions, while deterministic tactical outcome totals remain zero.

**Roadmap milestone**

V8.8.9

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

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 46 | 14 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=2; not_sampled_within_assessment_budget=31.
