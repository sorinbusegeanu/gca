# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

INVESTIGATION (3), OPTIMIZATION (1)

**Counts by severity**

high (3), low (1)

**Counts by target version**

Unresolved (4)

## Current-version corrections

No issues recorded.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### V887-04 — Strategic objective and guidance initialization is too slow

**Consolidated issue IDs**

V887-04

**Related findings / functional areas / groups**

blarglike:late_objective_initialization

**Category**

OPTIMIZATION

**Severity**

high

**Functional areas**

F1, F5

**Functional groups**

G1, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Validated objective arrived 20.990s after the first observation and actionable guidance at 20.992s, exceeding the supplied 15s objective and 20s guidance targets. Event 59e18b6f8026477ebd8a8c69d3cde223; first observation gga-1:blarglike:8. The validated objective was late, though the 60s episode did eventually receive it.

**Source functions**

Evidence package functional diagnostic G1; E-05.

**Root cause**

Strategic inference took 20.886s (request 77702f1fbc8b4ea2ab808275a03fcac9); scheduling and validation/commit each contributed little delay. The objective request was issued promptly but completed slowly.

**Roadmap milestone**

V8.7

**Recommended target version**

Unresolved

**Classification rationale**

Unavailable

**Blocks progression**

True

**Investigation status**

not_required

**Recommended correction**

Unavailable

**Regression test**

Unavailable

**Measurable acceptance criteria**

Unavailable

**Remaining uncertainties**

Unavailable

## Required investigations

### V887-03 — Strategic guidance has no observed objective-progress association

**Consolidated issue IDs**

V887-03, V102-01

**Related findings / functional areas / groups**

blarglike:objective_reward_unattributed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F5, F8

**Functional groups**

G3, G5

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

There were 34 applicable guidance events and 32 tracked associations, but zero were followed by attributed objective progress within the 20s window (E-06). Event d198d11b71b340af82f22b4410e53042 and observation gga-1:blarglike:81 are among the supplied evidence. The report explicitly describes temporal association only; it does not establish that guidance was followed, that progress was observable, or that guidance was ineffective. Current normalized score was 0.0 versus 0.0011098779134295228 in the compatible V10.2.22 run; the single-run difference does not identify cause.

Current normalized score was 0.0 versus 0.0011098779134295228 in compatible V10.2.22 run 20261208_1257; raw score was 1. This is a one-episode, 60s custom subset and does not support causal attribution. The historical V10.2 comparison is incompatible and not used to establish a regression cause.

**Source functions**

Artifact: `/home/zodrak/gca/data/experiments/V10.2.25/20261208_1536/episodes/20261208_1536_r01_01_blarglike_blarglike/trace.jsonl`, especially lines 1393, 1410, and 1417–1422; supplied screenshot paths above. Source functions: `tools/abti/checks.py` strategic intervention effectiveness check (guidance/progress event filtering and temporal association), and `HybridHarness` guidance influence trace emission in `harnesses/hybrid.py` (around line 5488).

Artifact configurations: data/experiments/V10.2.25/20261208_1536/config.json and data/experiments/V10.2.22/20261208_1257/config.json. Trace: data/experiments/V10.2.25/20261208_1536/episodes/20261208_1536_r01_01_blarglike_blarglike/trace.jsonl, cited by sequence and event IDs above. Screenshots: episodes/20261208_1536_r01_01_blarglike_blarglike/screenshots/frame-000001124.jpg and frame-000001188.jpg. No source function is confirmed as a cause; the compact index supplies no source-file references.

**Root cause**

Unresolved. The trace links accepted guidance to a CPU candidate and confirms its execution, but does not prove the CPU semantically followed the guidance or that objective progress in the window was measurable and attributable. The delayed objective initialization and uncredited reward measurements limit evaluation.

**Roadmap milestone**

V8.7

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F5", "F8"], "justification": "The supplied evidence answers whether candidate execution is trace-linked, but does not resolve semantic adherence or whether progress was observable and attributable. Keep the investigation open; no defect or corrective version is established.", "roadmap_milestone": "V8.7", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Keep the finding as an evidence-quality investigation. Refine the check/report to separate (1) guidance accepted, (2) candidate selection or score influence, (3) CPU decision and completed execution linked by candidate/execution IDs, (4) visible or measured objective change, and (5) beneficial reward attribution. Report missing measurement or attribution as inconclusive rather than treating it as evidence that guidance was not followed or progress did not occur. Include recommendation content/intent or a stable strategy identifier in trace evidence if needed to assess semantic compliance.

Do not change gameplay policy based on this evidence. For a follow-up investigation, run matched repeated blarglike episodes under the same settings and seeds across both response modes, recording per-run score and trace-linked outcomes. Separately investigate why late floor-number measurements have confidence 0.0, and retain exact pre/post screenshots before assessing the corresponding decisions.

**Regression test**

Add a synthetic trace regression for accepted `continue` guidance with unchanged candidate, followed by a CPU decision and completed dispatch, plus a later visible or measured objective change whose reward lacks attribution. Assert the report confirms execution linkage, does not claim semantic adherence or causal benefit, and classifies progress association as inconclusive rather than a demonstrated failure. Also retain a positive case with explicitly attributed beneficial reward.

Regression test proposal: add a read-only artifact-analysis test using matched repeated-run fixtures that checks configuration comparability, reports per-run score differences and uncertainty, and refuses causal attribution without trace-linked action outcomes and exact pre/post screenshots. Add a focused reward-measurement fixture for unavailable/out-of-range floor-number extraction to verify it remains marked uncertain and is not treated as confirmed progress. No tests were run, per the read-only investigation scope.

**Measurable acceptance criteria**

For each applicable guidance event in the 20s horizon, report separately whether a CPU decision selected the linked candidate and whether its dispatch completed. Mark semantic adherence and progress inconclusive when the trace lacks intent-comparable evidence or objective measurement/attribution. Preserve the temporal-only, non-causal interpretation. The synthetic cases must pass without changing the existing 34-event/32-association raw evidence.

Report repeatability only after at least 5 matched episodes per condition with the same game, duration, seed policy, agent, and settings except the isolated factor; provide per-run scores and a confidence interval for the paired difference. Attribute a behavior only when its candidate, dispatch, execution result, objective change, and exact pre/post screenshots are trace-linked. Keep the cause unresolved if those links or a repeatable difference are absent.

**Remaining uncertainties**

Previously established: The supplied trace does not provide a comparable pre/post screenshot pair for observation `gga-1:blarglike:324` and its action outcome. The later screenshots cannot establish outcome within the guidance horizon. The `continue` response is not sufficiently specific to infer the recommendation's semantic intent. The zero attributed-progress count may reflect missing attribution or measurement rather than lack of visual progress.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V889-03 — Discovered objective indicators yield no attributed reward learning

**Consolidated issue IDs**

V889-03

**Related findings / functional areas / groups**

blarglike:late_objective_initialization, blarglike:objective_reward_unattributed

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F1, F8, F9

**Functional groups**

G1, G5, G6

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

The run registered 5 indicator definitions and recorded 55 measurements (53 valid), 15 objective rewards, but 0 attributed rewards and 0 objective-learning updates. G5 reports stop reason `reward_has_no_action_execution_or_trial_link`; V82-05 through V82-07 have insufficient evidence. Example measurement/reward evidence event IDs include 9d9fd7d930864389807e0e7a3338e25 and 76a1ac48820a4b6bb131a4623872bb7f; evidence is not enough to identify why the action/trial link is absent. The observed normalized score was 0.0, but this single run does not establish that missing attribution caused it.

**Source functions**

Artifact: `/home/zodrak/gca/data/experiments/V10.2.25/20261208_1536/episodes/20261208_1536_r01_01_blarglike_blarglike/trace.jsonl`, lines 5074, 5096, 5411, 5491; nearby trial records lines 5365–5366 and 5391–5392. Screenshot: `/home/zodrak/gca/data/experiments/V10.2.25/20261208_1536/episodes/20261208_1536_r01_01_blarglike_blarglike/screenshots/frame-000001124.jpg`. No source-file references were provided in the evidence index, so source functions cannot be confirmed under the requested inspection boundary.

**Root cause**

Unresolved. No confirmed objective changes exist in the trace to trace through attribution. For the one measured score decrease, the reward event lacks dispatch, trial, execution, candidate, and pre-action observation references; adjacent trial events alone do not prove which dispatch was eligible or where a link was lost. The evidence therefore cannot distinguish an upstream action-to-observation association gap from a later reward-attribution-stage rejection. The screenshot/pipeline lifecycle disagreement is an additional extraction signal, not proof of the attribution root cause.

**Roadmap milestone**

V8.2

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "INVESTIGATION", "functions": ["F1", "F8", "F9"], "justification": "The investigation question remains unresolved: the supplied run has no confirmed objective changes, and the sole measured score decrease has no attributable action references. The trace does not identify the failing stage or support a current corrective patch version.", "roadmap_milestone": "V8.2", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

At the reward-attribution boundary, preserve and emit a bounded diagnostic for each measured change that records the candidate dispatch window, matching physical dispatch IDs, execution feedback IDs/states, trial IDs and states, pre-action observation IDs, and the specific stage/reason attribution was accepted or rejected. Keep changes unlinked and ineligible for learning when no unique valid chain is established. Separately reconcile lifecycle state with visible terminal evidence before skipping terminal indicators.

**Regression test**

Add a deterministic trace-replay regression fixture with (1) a confirmed indicator change after a uniquely linked dispatch/trial/execution, which must retain all exact IDs and become learning-eligible once other eligibility rules pass; (2) a change with no matching dispatch, which must remain unattributed and identify the earliest missing stage; (3) ambiguous overlapping trials, which must remain unlinked; and (4) terminal evidence with active lifecycle state, which must emit a lifecycle mismatch diagnostic without falsely attributing reward.

**Measurable acceptance criteria**

On replay, every confirmed change has either one internally consistent dispatch→execution→trial→reward reference chain, or a specific earliest attribution-stage rejection reason. No ambiguous or unsupported reward updates learning. The fixture must assert exact IDs and zero duplicate applications; an ABTI replay must report no unexplained confirmed-but-unattributed changes. Benchmark score improvement is not established by this evidence and is not an acceptance claim.

**Remaining uncertainties**

Previously established: The exact dispatch and execution eligible for the score change at observation `gga-1:blarglike:1168` are not established by the supplied compact evidence. Source functions remain unidentified because the evidence index contains no source-file references. Relevant memory was consulted for prior GCA attribution context; it was not used as current-run evidence.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### V102-02 — One strategic inference request failed

**Consolidated issue IDs**

V102-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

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

R-06 records one failed request among four submitted; three completed. Error event 3ab31d4687484c0bafcab2b1af6e25f3 is timestamped after the 60s episode boundary (elapsed 80.504s), with no in-episode parse failures. The evidence does not establish impact on gameplay.

**Source functions**

`agents/gga_adapter.py:1499-1524`, `GGAAdapter.terminalize_pending_inference()`: it finds the latest inference event per request and marks requests still `scheduled` or `submitted` cancelled with the explicit expected-process-exit reason, then cancels the task. The observed trace event is consistent with that code path.

**Root cause**

The request remained pending until official agent-process cleanup, which terminalized pending inference as an expected cancellation. This event does not show a transport failure or response parsing error; it is an expected episode-end cancellation recorded after the gameplay boundary.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F5", "F7"], "justification": "The event is confirmed as an expected cancellation at official agent-process exit, not an inference failure. Whether the 20.5s difference between the 60s episode duration and the recorded cleanup timestamp reflects delayed cleanup or elapsed-time semantics remains unresolved; no gameplay impact is demonstrated. This is a proposal only and does not change the persistent register.", "roadmap_milestone": "Unresolved", "severity": "low", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

No gameplay or transport correction is supported by this evidence. For reporting, classify `expected_episode_end_cancellation` separately from inference failures so this event does not inflate failed-request counts. If prompt terminalization is desired, tie pending-request cancellation to the episode deadline and verify that doing so does not cancel requests before the deadline.

**Regression test**

Add a focused lifecycle regression test: leave one inference request submitted when the episode ends, invoke terminalization, and assert exactly one `model.response` terminal state `cancelled` with failure class `expected_episode_end_cancellation`, exactly one matching cancelled capability outcome, and zero transport/parse failure counts. Verify a completed request is not rewritten as cancelled.

**Measurable acceptance criteria**

On the lifecycle regression fixture, pending-at-end requests produce one cancellation and zero inference/parse failures; completed requests remain completed. In a retained 60s episode trace, requests still pending at the episode boundary are terminalized by the episode deadline, with no duplicate terminal outcomes. This investigation does not establish a score impact.

**Remaining uncertainties**

Previously established: No trace evidence here identifies a lower-level transport error, and none is reported in the terminal event. The exact episode-boundary and process-shutdown timestamps are not established by the retrieved lines, so the cause of the later 80.504s terminalization time remains uncertain. No semantic decision assessment is warranted for this lifecycle event.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line
