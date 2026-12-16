# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (1), low (1), medium (2)

**Counts by target version**

Unresolved (4)

## Current-version corrections

### V10.2.76-B01 — Benchmark model does not match the declared reference profile

**Consolidated issue IDs**

V10.2.76-B01

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

low

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

Check B-01 reports actual model Lumine2-EN where the expected model is gpt-6-luna. The run configuration identifies the Lumine2 HTTP API and labels the run V10.2.76-lumine2-cpu-verified-recovery. Reference comparisons are explicitly marked invalid_current_configuration, so their score deltas do not establish a regression against a compatible baseline.

**Source functions**

tools/abti/checks.py::_profile_mismatches; gca/gga_benchmark.py::_VERSION_EXECUTION_PROFILES and _version_execution_profile. The run configuration is data/experiments/V10.2.76-lumine2-cpu-verified-recovery/lumine2-cpu_four_games_300_seed67_verified_recovery_01/config.json. The comparison classification is produced in tools/abti/analysis.py by the reference-comparison analysis. Existing regression coverage for Lumine profiles is in tests/test_abti.py::test_lumine_standalone_profile_uses_configured_model_duration_and_runtime.

**Root cause**

Confirmed B-01 profile-selection defect: it recognizes Lumine profiles by suffix instead of resolving the exact registered execution profile. The check therefore treats this explicitly named Lumine2 CPU profile as the standard GPT reference profile. The run's declared model is consistent with its Lumine profile; the B-01 model mismatch is a false positive. This does not make comparisons against GPT-6-Luna reference runs compatible: those comparisons remain invalid across models.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The check's version-suffix heuristic causes a reproducible false positive for an explicitly registered Lumine profile. The correction is localized to benchmark-profile validation; no gameplay regression or roadmap capability milestone is established.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "V10.2.76-lumine2-cpu-verified-recovery"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Resolve profile expectations from the exact registered version via _version_execution_profile(), then apply the profile's agent/backend and configured Lumine model expectation regardless of descriptive version suffix. Preserve failure when the run's configured Lumine model differs from its own profile. Keep reference compatibility checks model-aware so GPT-6-Luna comparisons remain invalid_current_configuration when model identities differ.

**Regression test**

Extend tests/test_abti.py with a V10.2.76-lumine2-cpu-verified-recovery configuration declaring Lumine2-EN and assert _profile_mismatches(config) == []. Add a companion case with a mismatched configured Lumine model and assert B-01 fails; retain a standard GPT profile case asserting the reference model is still required. Exercise reference comparison classification to ensure the fix does not mark Lumine2-versus-GPT-6-Luna runs as controlled comparisons.

**Measurable acceptance criteria**

For the V10.2.76 Lumine profile, B-01 passes when config.model matches config.lumine2.model and fails when they disagree; standard GPT reference profiles continue requiring gpt-6-luna. Cross-model reference comparisons remain marked incompatible. No gameplay score claim follows from this configuration-check correction.

**Remaining uncertainties**

Previously established: No trace event, observation ID, or screenshot is relevant to this configuration-validation question; no gameplay decision was assessed. The supplied index provides no trace IDs for B-01, and no screenshot was inspected. The comparison classification remains appropriate for different-model references even after correcting B-01. This is an investigation proposal only; the persistent issue register was not changed.

Validation gap: Completion validation: completed investigation lacks an exact trace event or observation reference

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### R09-01 — Prolonged gaps between actions and repeated decision timeouts

**Consolidated issue IDs**

R09-01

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

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

The run records 635 decision timeouts and R-09 reports 18 action-starvation gaps, including 10.6s, 9.8s, and 9.4s gaps in Asteroid Capitalist and 8.0s and 11.0s gaps in Blarglike. The supplied examples include event IDs 694045b9f7d34c0ebbaea6233e96a8ef and 5a36ae825bb3469bbfb54db84341127a. R-05 also reports 635 trace errors/timeouts; the examples include f563a5f24d8c48bfb34636082d9991ea. Evidence does not establish whether timeouts, waiting decisions, or another path caused the gaps.

**Source functions**

Artifact traces: episodes/lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl (lines 145, 261–266, 279; representative IDs 694045b9f7d34c0ebbaea6233e96a8ef and 5e2819a8d4a3443389f33de33195f9f2); episodes/lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_02_blarglike_blarglike/trace.jsonl (line 4317, ID 5a36ae825bb3469bbfb54db84341127a). Source: agents/gga_adapter.py::_pending_lumine_fallback (around line 1408) and GgaAdapter.step FutureTimeout handler (around line 1788). The supplied screenshot paths are frame-000000004.jpg, frame-000000104.jpg, and frame-000000308.jpg under the Asteroid Capitalist episode screenshots directory; these do not provide exact screenshots for the retrieved observation IDs, so no semantic visual assessment is made.

**Root cause**

Partially confirmed: decision timeout handling can substitute a short neutral Lumine chunk while a proposal remains pending (agents/gga_adapter.py::_pending_lumine_fallback and the FutureTimeout path in step). A timeout is evidenced within an Asteroid Capitalist gap, but ongoing decisions/actions occur within that same broader interval; timeout is therefore insufficient as the sole explanation. The Blarglike cited proposal is an empty action, which dispatches no meaningful input by design. Trace counts disagree about timeout totals, and the compact examples do not establish each gap's precise cause. No single root cause is confirmed for all R-09 gaps.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F7"], "justification": "Evidence confirms multiple plausible mechanisms and a timeout within one sampled window, but does not establish causes for all 18 gaps or resolve the timeout-count inconsistency. A DEFECT classification and authoritative roadmap milestone are therefore unsupported.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Instrument and correct the action starvation accounting at the boundary: classify every observation interval as (a) held action actively executing, (b) intentional empty/wait proposal, (c) decision pending with fallback action, (d) timeout with fallback, or (e) no dispatch despite an executable proposal. Ensure timeout and proposal totals derive from the same authoritative trace stream. If a timeout path leaves no active held action, dispatch a bounded neutral/recovery action promptly and resume decision polling; if the model intentionally proposes empty input, retain that semantic decision but mark it separately from successful gameplay input.

**Regression test**

Add deterministic unit tests for the GgaAdapter.step timeout path, including pending Lumine state with fallback dispatch, a successful empty-action proposal, a completed actionable proposal, and tool rejection of fallback. Add a trace-window regression test that joins agent.decision, runtime.decision_timeout, runtime.lumine_fallback, action.execution_feedback, and input.dispatched by observation_id/execution_id and verifies exactly one exclusive cause label per interval, with count reconciliation against R-05/R-09 summaries.

**Measurable acceptance criteria**

On a retained fixture containing the cited patterns, all 18 R-09 windows must receive a cause label supported by correlated trace events, with no unexplained interval over 1.0s; decision timeout totals reported by deterministic analysis, R-05, and trace summary must match. In a subsequent standard benchmark, report the number and maximum duration of intervals without a successful high-level action, separately counting intentional empty proposals and active held actions; acceptance is zero unexplained starvation gaps over 1.0s and no timeout-only attribution absent an observed timeout correlation.

**Remaining uncertainties**

Previously established: The compact evidence does not contain trace excerpts for all 18 gaps, the exact start/end dispatch events for each sampled window, or a consistent authoritative timeout count. The source behavior of the fallback is confirmed, but whether neutral chunks count as successful high-level actions under the R-09 detector is not established. Screenshots provided are not exact pre/post evidence for the cited decisions.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V81-05 — Lifecycle uncertainty remains during gameplay

**Consolidated issue IDs**

V81-05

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

Asteroid Capitalist

**Trace evidence**

The lifecycle summary reports 15.6 seconds in uncertain state, but says runtime gate diagnostics are missing. Event d242e11a8f354ac49cc030b98b7aea9e is cited for the uncertainty finding. The supplied evidence does not identify which confirmation gate rejected or lacked evidence.

**Source functions**

Trace: `episodes/lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl`, event `d242e11a8f354ac49cc030b98b7aea9e`, observations `gga-1:asteroid_capitalist:4` and `gga-1:asteroid_capitalist:308`, and post-observation dispatch events at elapsed gameplay 15.95 seconds. Source decision logic: `harnesses/lifecycle.py`, `VisualLifecycleManager.observe` (around lines 1378–2337), including the `confirmed_input_interval`, activity confirmation, and rejection-gate construction. Trace emission location: `harnesses/hybrid.py` lifecycle evidence block around lines 4830–4855.

**Root cause**

The available evidence supports a missing confirmed post-input transition: the retained observations precede the first physical dispatch, and both still show the title. The lifecycle logic in `VisualLifecycleManager.observe` requires a confirmed input interval and positive current gameplay evidence, or two distinct post-dispatch frames that differ from the title reference. However, this run does not retain the `confirmation_gates` snapshot or rejection list for the cited transition, so the exact rejecting gate cannot be confirmed. The click recorded after frame 308 also appears below the Play button, but the retained evidence does not show its post-action result; its effect is unresolved.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F2", "F7"], "justification": "The evidence resolves that neither retained frame confirms active gameplay and indicates no confirmed start input before the later title-screen observation. The exact rejecting gate is not recorded, so a specific defect classification or corrective target version is unsupported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

complete

**Recommended correction**

Preserve conservative lifecycle confirmation. Emit the lifecycle evidence record and its `confirmation_gates` and `rejection_gates` for uncertain evaluations in this runtime trace. Ensure the title-start action is grounded to the detected Play-button location and record its physical dispatch; only confirm active after fresh post-dispatch evidence passes the existing gates. Do not infer active state from either retained title frame.

**Regression test**

Add a regression replay for this retained title-screen sequence: with no confirmed post-input dispatch, lifecycle remains uncertain and reports the failing gate; after a correctly targeted, confirmed start dispatch, two distinct fresh post-dispatch frames that show the active scene pass the existing confirmation rule and transition to active. Also assert that uncertain-state trace records include gate values and rejection reasons.

**Measurable acceptance criteria**

In the regression replay, the no-dispatch case remains uncertain and identifies its rejecting gate; the dispatched-start case records source observation IDs and fresh post-dispatch evidence for both distinct frames, reports accepted active confirmation, and transitions to active. In a future benchmark trace, every uncertain lifecycle evaluation must include its confirmation and rejection gates. Gameplay score impact remains unvalidated until a corresponding benchmark runs.

**Remaining uncertainties**

The artifact lacks runtime confirmation-gate diagnostics for the cited transition. No retained post-dispatch screenshot is supplied for the later click, so whether it activated the game cannot be determined. No causal outcome or score effect is established.

### G3-VISUAL-QUALITY — Behavior outcomes lack retained visual assessment evidence

**Consolidated issue IDs**

G3-VISUAL-QUALITY

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

Asteroid Capitalist, Blarglike, Cavebots, Off Line

**Trace evidence**

The behavior summaries report 446, 292, 368, and 288 behavior transitions respectively, but zero sampled assessment windows and zero windows with pre/post screenshots. Candidate counts and CPU-selected counts are zero in the supplied reusable-behavior summaries. These records do not establish whether individual behaviors were appropriate or effective.

**Source functions**

Artifact trace: `episodes/lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl`, lines 108, 110, 115–125. Screenshots: `.../screenshots/frame-000000088.jpg` and `.../screenshots/frame-000000104.jpg` (also indexed frames 4 and 308). Relevant source functions: `Lumine2CPUPolicy._monitor` and `Lumine2CPUPolicy.decide` in `agents/lumine2_cpu.py`; adapter action arbitration/dispatch in `agents/gga_adapter.py`.

**Root cause**

The indexed assessment event records lifecycle state and owner, but not candidate identity, behavior rationale, or a paired assessment window. The indexed arbitration/decision/dispatch evidence does expose one concrete window, where the CPU candidate was unavailable and Lumine2 controlled the action. The underlying reason for the absent CPU candidate and the cross-game absence of retained behavior assessment windows is not established by this representative evidence.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F3", "F7"], "justification": "The representative trace reveals an ineffective Lumine title-screen click, with no CPU candidate available. It does not determine why candidate evidence or reusable-behavior windows are absent across the affected games, so a defect classification, roadmap milestone, and corrective target version are not supported.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Extend bounded assessment-window evidence so each sampled window links the observation and screenshot references to CPU candidate availability and actions, Lumine candidate availability and actions, arbitration result, selected decision, physical dispatch or suppression, and a post-action observation/screenshot reference. Preserve the evidence even when the CPU candidate is unavailable; do not label a Lumine action as a CPU reusable behavior.

**Regression test**

Add a trace-fixture regression test covering (1) no CPU candidate with Lumine selected and physically dispatched, and (2) CPU candidate available but not selected. Assert each window carries its exact observation IDs, candidate/action data, arbitration outcome, dispatch linkage, and pre/post screenshot references; assert missing or undecodable references are reported as incomplete rather than silently counted as assessed behavior.

**Measurable acceptance criteria**

For a representative retained window in each of Asteroid Capitalist, Blarglike, Cavebots, and Off Line, provide a complete candidate-to-arbitration-to-dispatch record and decodable paired pre/post screenshots. Require 100% linkage for sampled windows and explicit incomplete status for any missing stage. Assess behavior appropriateness only for windows with exact paired visual evidence; report gameplay score impact separately and only after a benchmark.

**Remaining uncertainties**

Previously established: Only the Asteroid Capitalist transition was traced and visually paired. The evidence does not establish behavior availability, selection, dispatch, or progress for representative transitions in Blarglike, Cavebots, or Off Line, nor a causal relationship between the click and any score outcome.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 446 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 292 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 368 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 288 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=446.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=292.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=368.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=288.
