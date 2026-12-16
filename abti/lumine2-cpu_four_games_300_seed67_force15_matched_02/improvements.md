# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (4)

**Counts by severity**

high (3), medium (2)

**Counts by target version**

Unresolved (5)

## Current-version corrections

### V889-04 — Effective-action accounting exceeds selected action decisions

**Consolidated issue IDs**

V889-04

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

Asteroid Capitalist, Blarglike

**Trace evidence**

R-12 reports 1,287 effective actions versus 943 selected action decisions in Asteroid Capitalist, and 257 versus 175 in Blarglike. The trace summary also reports 1,613 started, 294 completed, and 23 interrupted executions. These aggregate counters do not identify which event classes or counting units produce the mismatch.

**Source functions**

`tools/abti/runtime_evidence.py::episode_runtime` (selected decision count); `gca/gga_official_benchmark.py` (unique completed execution IDs and accepted atomic steps); `tools/abti/checks.py` R-12 accounting comparison. Trace evidence: Asteroid decision `a1e5bb1718854314b78680c95a4453a7`, observation `gga-1:asteroid_capitalist:312`, execution `df3d24195dc7442cb565d8c0314f666e`; Blarglike decision `c166e75c-3ed2-4a8f-a4ab-bc57d2f79f12`, observation `gga-1:blarglike:40`.

**Root cause**

Confirmed defect in the R-12 comparison: action-command counts (including atomic sequence steps) are compared against counts of selected decision events. They are not comparable units, so the reported exceedances do not demonstrate an accounting fault. The supplied counts do not establish whether benchmark effective-action totals themselves are correct in every event case.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The false positive is in evidence accounting and classification, not demonstrated gameplay behavior. V8.8.9 is an authoritative roadmap label covering evidence accounting; the current benchmark version is suitable for a corrective patch. This proposal does not update the persistent register.", "roadmap_milestone": "V8.8.9", "severity": "medium", "target_version": "V10.2.74-lumine2-cpu-force15"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

Correct R-12 to compare like units. Either report selected non-skip decisions and effective action commands separately without asserting one must be at least the other, or derive selected action commands by expanding each selected action according to the benchmark’s counting rules and correlating them to completion/acceptance events. Retain diagnostics for unmatched or duplicate execution IDs and steps.

**Regression test**

Add focused tests for `tools.abti.checks` R-12 using synthetic trace evidence: one selected multi-step sequence with one program completion and several accepted atomic steps must not be flagged as an accounting fault merely because command count exceeds decision count; equal-unit counts with a true unmatched excess must still be reported. Verify the existing four-game summary continues to expose both measures distinctly.

**Measurable acceptance criteria**

On the retained V10.2.74 artifact, R-12 must no longer classify the Asteroid Capitalist 1,287-versus-943 and Blarglike 257-versus-175 difference alone as an accounting fault. It must label the measures and units clearly, and still detect a deliberately injected same-unit unmatched action excess in the regression test. No gameplay rerun is needed for this accounting correction.

**Remaining uncertainties**

This resolves why the compared totals differ: they count decisions versus action commands. The trace samples establish that selected sequences contain multiple steps, but do not provide a complete per-game reconciliation proving every counted completion or accepted step is valid. No semantic action-quality assessment is warranted from the supplied exact screenshot/trace evidence.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### V81-02 — Decision delays and long action gaps remain unattributed

**Consolidated issue IDs**

V81-02

**Related findings / functional areas / groups**

cavebots:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots

**Trace evidence**

The run reports 320 decision timeouts and R-09 reports eight action-starvation windows, including a 243.6-second Blarglike gap (observations gga-1:blarglike:1124–5996). G4 also reports 31 inter-dispatch gaps over one second in Asteroid Capitalist and 40 in Cavebots, with maximum gaps of 11.0 and 19.4 seconds. Existing findings cite events e5db5c396e5e4847ac4efeaad12e6934 and 5747b65522284fcca18b280ca1096136 among others. The evidence does not establish whether gaps came from timeouts, waiting actions, suppressed dispatch, or another cause.

**Source functions**

Artifact root `data/experiments/V10.2.74-lumine2-cpu-force15/lumine2-cpu_four_games_300_seed67_force15_matched_02`. Trace references: Blarglike events 8adeb403f5ab48a5a6e0618717436606, ebbb4eca38414b4784691143c5efa8e0, 99979e1725ba463ca1dd1929c13ae8f0, ba191769693c49ea88b26196de40fe5f; observations gga-1:blarglike:1124 and gga-1:blarglike:5996. Cavebots events 8336bc4c76df4365b73366062052ba55, ba7688377ccc4307a1954adaf7bfb1d5, 0cafb19adf9e490aac711c17ed89d1d5; observations gga-1:cavebots:2108 and gga-1:cavebots:2272. Asteroid Capitalist events eab57d693e6641d0b8e4ae0dee77a70b, a1e5bb1718854314b78680c95a4453a7, e5db5c396e5e4847ac4efeaad12e6934, 5e7b95a57e3341a2ad322e2000b77ae2; observations gga-1:asteroid_capitalist:104 and gga-1:asteroid_capitalist:312. Relevant source function: `agents.gga_adapter.GGAAdapter._decide` (around lines 1817–1862) returns skip on decision failure or when no CPU action is available. The observed Blarglike decisions are marked selected mode `cpu`; the exact skip-producing branch was not established from the retrieved trace alone. Cavebots screenshot path: `episodes/lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_03_cavebots_cavebots/screenshots/frame-000002108.jpg`. Asteroid Capitalist screenshot path: `episodes/lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000312.jpg`.

**Root cause**

Partially confirmed: the 243.6-second Blarglike interval was sustained by repeated CPU `skip` decisions despite ongoing observations; an action had completed with `d` held at the start, but continuous hold across the full interval is unproven. Cavebots had a valid but physically empty sequence followed by a later action, with no held input evidenced in the inspected feedback. Asteroid Capitalist attribution and the remaining cited windows are unresolved from the retrieved evidence. The 320 timeout count does not by itself attribute these gaps to timeouts.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "Blarglike skip decisions and Cavebots empty-action execution are partially attributed, but held-input continuity and the Asteroid Capitalist gap remain unresolved. This read-only investigation does not authorize a register change or versioned correction.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Instrument and correct the CPU decision path so each opportunity that selects `skip` records a bounded reason, action availability, lifecycle suppression status, and held-input state before and after execution. Ensure long-lived held inputs are explicitly released or renewed under an observation-backed policy. For empty action sequences, report them as no-op decisions and avoid treating them as executable progress. Preserve event links among observation, selected decision, execution, physical dispatch, and release.

**Regression test**

Add focused trace-driven regressions for: (1) repeated CPU skip decisions with observations continuing and an input held before the interval, verifying whether the hold is preserved or released and recording the reason; (2) an all-empty sequence followed by a later executable action, asserting no held input is inferred; and (3) an inter-dispatch gap with a decision timeout, ensuring timeout versus skip versus wait is separately attributed. Use the cited windows as fixtures and verify all gap boundaries reconcile to a decision/execution/held-input record.

**Measurable acceptance criteria**

For every skipped boundary in the cited starvation windows, the trace identifies the decision status and reason, any execution or lifecycle suppression, and held keys/buttons at interval start and end; missing attribution is explicitly labeled unresolved. The Blarglike fixture must distinguish a continuous `d` hold from an unobserved release, Cavebots must register its empty sequence as a no-op without claiming a held action, and Asteroid Capitalist must account for the gap's execution state. Reduce the count of unattributed skipped boundaries from the current cited set to zero before claiming an attribution fix; benchmarked speed improvement requires a later controlled run.

**Remaining uncertainties**

The full set of eight R-09 starvation windows and all G4 gaps were not individually attributable using the compact references retrieved. In particular, no exact execution completion/release or timeout event was established for Asteroid Capitalist, and Blarglike's held `d` state is directly evidenced only at the interval start. No causal claim is made about gameplay outcomes.

### V889-02 — Lifecycle confirmation remains uncertain during gameplay

**Consolidated issue IDs**

V889-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F7

**Functional groups**

G2, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Cavebots

**Trace evidence**

Asteroid Capitalist has 16.4 seconds of lifecycle uncertainty; Cavebots has 2.6 seconds. Both report missing runtime gate diagnostics. The Asteroid Capitalist finding cites event 31212b67258b472b9fef08372e47fb6e. Lifecycle owner transitions are present, but the supplied data does not show the evidence accepted or rejected by the confirmation gate.

**Source functions**

`agents/lumine2_cpu.py::_build_lifecycle_decision` calls `self.lifecycle.observe`; `agents/lumine2_cpu.py::_monitor` emits `lifecycle.transition` with transition/state/observation ID only. `harnesses/lifecycle.py::VisualLifecycleManager.observe` (line 1378) is the gate implementation to inspect for the precise rejection path. Regression precedent: `tests/test_v81_lifecycle.py::test_official_frame_order_accepts_fresh_post_dispatch_ocr_hud_with_uncertain_capture`.

**Root cause**

At the cited initial transition, the current screenshot is a title screen and there is no trace-linked post-input evidence. The runtime lifecycle event omits confirmation-gate diagnostics, and its neighboring assessment does not identify evidence freshness, source, or rejection reason. This leaves the specific gate decision unobservable. The late decision timing is associated with this first uncertain state but does not demonstrate that lateness caused uncertainty.

**Roadmap milestone**

V8.8.9

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The evidence identifies the absence of demonstrated post-input evidence at the cited Asteroid Capitalist transition and a runtime diagnostic gap, but cannot attribute the state to a specific rejecting gate or establish the same mechanism in Cavebots. No persistent classification is changed.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Add bounded `confirmation_gates` diagnostics to lifecycle transition/evidence events, including the matched evidence source and observation/frame identity, freshness and ordering relative to dispatch, timestamp confidence, episode/scene match, activity streak, and explicit rejection reasons. Preserve the gate itself: only confirm active gameplay from fresh, source-valid post-dispatch evidence. Ensure the diagnostic distinguishes missing post-input evidence from evidence rejected by a specific gate.

**Regression test**

Add focused tests in `tests/test_v81_lifecycle.py` covering (1) title-screen observation without post-input evidence remains uncertain and records the missing-evidence reason; (2) a fresh post-dispatch frame with accepted active-game evidence transitions to active and records accepted gates; and (3) stale, pre-dispatch, wrong-scene, or wrong-episode evidence remains rejected with the corresponding reason. Assert emitted trace payload fields and observation/frame correlations.

**Measurable acceptance criteria**

For each lifecycle transition, trace diagnostics identify the evidence observation/frame, dispatch ordering, timestamp confidence, episode/scene match and gate outcomes; uncertain transitions name at least one concrete missing or rejected condition. The title-screen/no-post-input fixture stays uncertain, while the fresh post-dispatch accepted-evidence fixture becomes active. In retained Asteroid Capitalist and Cavebots traces, report measurable uncertainty duration and gate-reason coverage; do not claim gameplay-score improvement without a benchmark.

**Remaining uncertainties**

No Cavebots transition trace line or screenshot was included among the supplied references, and no Cavebots evidence was retrieved. The supplied artifact excerpt for Asteroid Capitalist includes only the initial transition line; absence of post-input evidence here is not proof that no such evidence occurred later. The screenshot is the exact cited observation, not a before/after pair, so no semantic action quality or causal outcome is assessed.

### V81-03 — Large score regressions lack a valid matched comparison

**Consolidated issue IDs**

V81-03

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8

**Functional groups**

G3, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

The aggregate is 0.078853. The supplied comparisons are explicitly classified invalid_current_configuration: the run used Lumine2-EN while the expected reference model was gpt-6-luna. The current scores are below the listed references in all four games, but the evidence does not support attributing those differences to a runtime defect or treating them as a compatible version comparison.

**Source functions**

Configuration evidence: data/experiments/V10.2.74-lumine2-cpu-force15/lumine2-cpu_four_games_300_seed67_force15_matched_02/config.json and official_agent_config.json; data/experiments/V10.2.73-lumine2-force15/lumine2_four_games_300_seed67_force15_matched_02/config.json and official_agent_config.json; incompatible reference configuration: data/experiments/V10.2/20261207_v102_submission_routing_300/config.json. Runtime functions: agents/lumine2_cpu.py:Lumine2CPUPolicy.decide and make_lumine2_cpu_policy; agents/lumine2.py:Lumine2Policy.decide and make_lumine2_policy.

**Root cause**

The comparison against V10.2 is invalid for attributing score differences to implementation because model, profile, and enabled capabilities differ. The V10.2.73 run is a substantially better-matched baseline for V10.2.74, but each configuration has only one run. Observed score differences remain associated with the agent-mode/configuration change and cannot isolate its effect from run-to-run variation.

**Roadmap milestone**

V8.1

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The evidence resolves the comparison validity question but does not confirm an implementation defect. V10.2.73 is a one-run matched configuration baseline; repeated paired runs are still needed to isolate causal implementation impact. No authoritative roadmap milestone association is supported by the supplied evidence.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Keep V10.2 comparisons labeled incompatible for causal attribution. For the implementation comparison, treat V10.2.73 as the matched baseline and run repeated paired-seed episodes for both modes with the same model service, model/profile settings, game set, duration, and benchmark configuration. Record source hashes and resolved configuration per episode; compare per-game paired score differences and report uncertainty. Do not interpret the current one-run score differences as proof of a defect.

**Regression test**

Regression test for benchmark comparison classification: configurations matching on games, duration, seed policy, model, profile, and inference settings but differing in agent mode/source must be labeled configuration-matched with causal effect unresolved when repetitions are absent; configurations with different model/profile or enabled capabilities must be labeled invalid for implementation attribution. Validate the comparison report against these three supplied artifact roots without loading full traces.

**Measurable acceptance criteria**

The comparison report identifies V10.2.73 as the relevant one-seed matched baseline and V10.2 as incompatible; it makes no causal claim from the current scores. For a later attribution, run at least five paired seeds per mode under identical resolved model/profile/runtime settings, report per-game paired normalized-score differences with 95% confidence intervals, and claim an effect only if the aggregate paired interval excludes zero. Preserve run IDs and source/config hashes.

**Remaining uncertainties**

Previously established: No semantic decision assessment is supported: the supplied screenshots do not provide exact pre/post evidence tied to a decision window, and the supplied trace samples are not paired with those screenshots. No decision-quality or causal-outcome classification is made.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

### asteroid_capitalist:visual_quality_not_assessed — Reusable-behavior outcomes lack visual assessment evidence

**Consolidated issue IDs**

asteroid_capitalist:visual_quality_not_assessed

**Related findings / functional areas / groups**



**Category**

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

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

The supplied diagnostics report zero reusable-behavior candidates, zero CPU-selected candidates, zero assessment windows, and no pre/post screenshot pairs. Behavior transition counts alone do not establish candidate availability, final arbitration, physical dispatch, or progress. The supplied evidence includes no component decision windows or attached visual evidence.

**Source functions**

Supplied ABTI functional diagnostics G3 for all four games. No decision event IDs, observation IDs for sampled behavior windows, or repository source references were supplied.

**Root cause**

Insufficient retained behavior and screenshot evidence to judge whether behaviors were available, selected, executed, or effective.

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 397 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 47 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 477 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 672 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=397.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=47.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=477.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=672.
