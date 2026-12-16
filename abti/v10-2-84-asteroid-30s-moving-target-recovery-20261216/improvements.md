# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (2)

**Counts by severity**

high (1), medium (1)

**Counts by target version**

Unresolved (2)

## Current-version corrections

### V10.2.84-AST-01 — Zero effective actions and zero score; physical dispatch cause unresolved

**Consolidated issue IDs**

V10.2.84-AST-01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

asteroid_capitalist

**Trace evidence**

The 30-second episode scored 0/1 normalized. Metrics report 0 effective actions, 0 physical inputs, and 0 execution errors. Functional diagnostics report 149 G2 events but no decision count, no selected CPU decisions, and no confirmed physical actions. The single G4 event does not establish why actions were not dispatched.

**Source functions**

`agents/types.py::Observation` is declared `@dataclass(frozen=True, slots=True)`. `agents/lumine2_cpu.py::_...` CPU visual-target assessment reads/updates visual results and at lines 601-603 mutates a missing `visual_results` dict; `_rank_visual_mouse_candidate` consumes it at lines 614 onward. Trace fields and event IDs above are from the authoritative episode JSONL.

**Root cause**

Confirmed first break: Lumine2 CPU's visual-target assessment attempts to assign `visual_results` to the frozen `Observation` dataclass. The exception is caught by the official runtime as a decision failure and converted to a skip action. Thus the 149-observation chain stops at CPU assessment before Lumine inference, action selection/arbitration, physical dispatch, or completion feedback. The zero physical inputs are downstream of this failure; evidence does not establish any independent dispatch defect.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "A reproducible runtime defect is directly evidenced and source-confirmed as the first stop in the action chain. The supplied candidate roadmap associations are empty, so no authoritative roadmap milestone can be assigned; retain Unresolved. The corrective patch may target the current benchmark version, but this read-only investigation does not change the persistent issue register.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "V10.2.84-lumine2-gameplay-recovery"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Make visual assessment results part of an explicit mutable side channel or immutable observation replacement returned by the assessment stage; do not assign undeclared fields to `Observation`. Ensure the CPU assessment and candidate ranking receive the same observation-scoped results, and preserve the existing error boundary so genuine assessment failures remain observable.

**Regression test**

Add a regression test using the frozen, slotted `Observation` type with the Lumine2 CPU assessment enabled. Assert assessment completes without `FrozenInstanceError`, target results are associated with the current observation, and candidate ranking can consume those results. Add a runtime integration assertion that this assessment failure does not silently yield a skip when valid results are available.

**Measurable acceptance criteria**

On deterministic fixture frames, CPU assessment completes for every applicable observation without `FrozenInstanceError`; produced targets are keyed to their source observation; candidate ranking receives those targets; and a bounded integration trace contains the subsequent Lumine request/response and selected action. For a matched 30-second reproduction, require at least one successfully dispatched physical action and zero `gca_decision` failures attributable to visual-results mutation. Gameplay score remains unvalidated until benchmark rerun.

**Remaining uncertainties**

Previously established: The trace demonstrates the first failure and that downstream model/action/dispatch events are absent. It does not show whether fixing this error alone will yield a valid Lumine action, successful physical dispatch, or positive score; those require a corrective run and benchmark. Screenshot evidence was not visually assessed because no semantic decision-quality claim was needed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V10.2.84-AST-02 — Benchmark profile check reports a model mismatch

**Consolidated issue IDs**

V10.2.84-AST-02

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

asteroid_capitalist

**Trace evidence**

Check B-01 fails because the actual model is Lumine2-EN while the check expects gpt-6-luna. The run explicitly identifies the agent as lumine2 and the benchmark version as V10.2.84-lumine2-gameplay-recovery; the supplied evidence does not establish whether B-01 applied the wrong profile expectation or the run used an unintended configuration.

**Source functions**

`tools/abti/checks.py::_profile_mismatches` (lines 120–150); `tools/abti/checks.py::run_checks` (lines 675–677); `gca/gga_benchmark.py` (lines 1021–1024); `docs/roadmap.md` revision 2.79 and V9 milestone heading.

**Root cause**

B-01’s Lumine2-profile branch in `tools/abti/checks.py::_profile_mismatches` only recognizes V10.2 versions ending exactly in `-lumine2` or `-lumine2-cpu`. This registered version ends in `-gameplay-recovery`, so it falls through to the generic default expectation of `gpt-6-luna`. The run’s recorded model matches its registered profile; the check’s suffix gate is at fault.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The defect is in benchmark profile validation for a registered official Lumine2 runtime configuration. The benchmark can still execute, but its configuration-validity result is incorrect.", "roadmap_milestone": "V9 — Official Kaggle GGA runtime integration (F1–F9 execution foundation)", "severity": "low", "target_version": "V10.2.84-lumine2-gameplay-recovery"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Resolve the version through `_version_execution_profile` and identify Lumine2 profiles from their registered agent/backend metadata (or explicitly support descriptive Lumine2 suffixes), rather than requiring only the two current terminal suffixes. Keep generic GPT profiles on the `gpt-6-luna` expectation.

**Regression test**

Add regression coverage for `_profile_mismatches` using the recorded V10.2.84 config and assert B-01 has no mismatch for `agent=lumine2`, backend `official Lumine 2 HTTP API`, and model `Lumine2-EN`. Also assert the sibling CPU-assisted descriptive-suffix profile resolves its registered expected model, and a generic GPT profile still expects `gpt-6-luna`.

**Measurable acceptance criteria**

For the recorded V10.2.84 Lumine2 config, B-01 reports PASS with no model mismatch; changing the configured model away from the registered Lumine2 model produces a mismatch. Generic GPT profile checks remain unchanged. Confirm through targeted check tests and ABTI analysis of a retained fixture; gameplay is not required for this configuration-check correction.

**Remaining uncertainties**

Previously established: No source code was changed and no tests were run, per the read-only request. The deterministic evidence identifies the config and mismatch; the trace does not establish the check’s internal decision beyond what the inspected source confirms. No semantic gameplay decision was assessed. The trace file is `episodes/v10-2-84-asteroid-30s-moving-target-recovery-20261216_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl`; its episode/run identifier is `v10-2-84-asteroid-30s-moving-target-recovery-20261216_r01_01_asteroid_capitalist`. B-01 has no event or observation ID because it is computed from run configuration. No screenshot paths support or are needed for this profile-validation finding.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 0 | 0 | 0 |

### asteroid_capitalist evidence details

