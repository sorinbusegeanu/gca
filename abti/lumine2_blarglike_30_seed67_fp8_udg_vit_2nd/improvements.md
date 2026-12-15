# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), OPTIMIZATION (1)

**Counts by severity**

high (2)

**Counts by target version**

Unresolved (2)

## Current-version corrections

### LUM2-01 — Valid action proposals are followed by prolonged action starvation

**Consolidated issue IDs**

LUM2-01, LUM2-03

**Related findings / functional areas / groups**

blarglike:visual_quality_not_assessed

**Category (proposed; persistent register update still requires approval)**

DEFECT

**Severity**

high

**Functional areas**

F7, F8

**Functional groups**

G4, G5

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

R-09 reports a 29.0-second gap from 0.8s to 29.8s despite valid proposals, with no preceding execution; the first observation is gga-1:blarglike:16 and the last is gga-1:blarglike:596. G4 records 73 decisions, 72 executions still running, zero terminal executions, and zero completed actions. Event 1f6518458ae34c2b8d8784494ed13284 marks the starvation finding. Lifecycle and dispatch reconciliation are incomplete, so the cause is not established.

R-05 records two decision timeouts, at elapsed gameplay times 0.4s and 6.6s, with event IDs 329ea69e9b49490eaea4b911d88fd516 and 023544b290ae4e0286709e031ae01d7f. The run summary reports 2 timeouts, while R-02 latency is within its threshold and R-06 reports 74 completed requests with no failed requests or parse failures.

**Source functions**

Source functions in `agents/gga_adapter.py`: `_physical_input_events` (around line 267) only derives physical input events from key/button input, mouse move actions, or wheel input; `_action_outcome` (around line 413) sets `actual_input` from the derived dispatch list; `canonical_actions_to_gga` (around line 694) converts Lumine chunks into a sequence; `OfficialGGAAdapter.step` (around line 1605) processes each observation and schedules decisions. These functions support the distinction between an empty proposal and physical dispatch, but do not establish lifecycle ownership for this artifact.

Trace IDs: 329ea69e9b49490eaea4b911d88fd516, 023544b290ae4e0286709e031ae01d7f; related trace event IDs: c1056f9cea81492a851a23a07f1a8ab9, 10823c4ed9d247a5bd263b4a4a09e74e, 1f6518458ae34c2b8d8784494ed13284, b5381bd9f0bf46ec99116f20f2b3af1d. Source functions: `GGAAgentAdapter.step` (200ms future wait and timeout emission, `agents/gga_adapter.py`), `_pending_lumine_fallback` (fallback dispatch), `_lumine_late_result_allowed` and the pending-future completion path (late-result acceptance/discard). The supplied screenshot path is `episodes/lumine2_blarglike_30_seed67_fp8_udg_vit_2nd_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg`; no semantic decision-quality conclusion is drawn from it.

**Root cause**

The cited evidence does not support a physical action dispatch at the start of the gap: the proposed sequence contains no key or button input, and feedback explicitly reports `actual_input: false`. The last cited decision is another valid empty action. Thus the gap is explained by repeated empty model outputs, not by a demonstrated execution or lifecycle transition suppressing later actions. The `running` feedback states do not establish that an execution owned the lifecycle or blocked later decisions; lifecycle telemetry is absent, so the exact relationship between those states and the subsequent decisions remains unproven.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": true, "category": "DEFECT", "functions": ["F7", "F8"], "justification": "The runtime represents a valid empty Lumine result as a sequence instead of a no-op, while the evidence does not establish the proposed lifecycle-blocking cause. Correct no-op representation and lifecycle telemetry in the current runtime; the authoritative roadmap associates official GGA runtime integration with V9. This is a proposal only and does not alter the persistent register.", "roadmap_milestone": "V9 official GGA runtime integration", "severity": "high", "target_version": "V10.2.65-lumine2"}

**Blocks progression**

True

**Investigation status**

incomplete

**Recommended correction**

Treat a Lumine chunk whose steps contain no keys, buttons, or wheel input as a no-op (`skip`) rather than submitting a neutral sequence. Keep no-op decisions distinct from started physical executions in trace lifecycle reporting. Do not change the empty proposal into a scripted gameplay action; the agent must supply a non-empty decision to dispatch input.

No gameplay correction to timeout handling is supported by this evidence: the asynchronous future continues after the wait expires, and the adapter applies its fallback/late-result policy. Preserve that behavior. If eliminating these timeout records is desired, tune the Lumine decision budget only after measuring its latency distribution and acceptable synchronous step latency; increasing the budget alone would not correct the observed empty-action interval.

**Regression test**

Add regression coverage for a six-step Lumine chunk with empty keys/buttons and zero wheel: conversion must produce no physical sequence dispatch, `_action_outcome` must report `actual_input: false`, and the trace must not represent it as a started physical execution. Add a repeated-empty-decision case to verify that each later observation can still be decided and that no lifecycle owner or suppression is inferred solely from a running feedback sample. Tests were not run; this investigation was read-only.

Add an adapter regression using controlled decision futures: one resolving after 0.2s but within 0.4s must emit one decision-timeout event, use the pending fallback, and accept the late result when state is unchanged; one resolving after 0.4s must emit the timeout and discard the late result without cancelling the future or reporting an execution error. Assert event-to-observation correlation and that timeout handling does not itself cancel an active execution.

**Measurable acceptance criteria**

In a deterministic adapter test, 100 consecutive valid-empty decisions produce zero `input.dispatched` events, zero held keys/buttons, and zero physical executions reported as running; each observation reaches decision processing with no lifecycle suppression attributed to the prior no-op. On benchmark traces, a reported starvation interval must be backed by an execution/lifecycle owner or missing decision evidence, rather than counted solely from repeated valid-empty proposals. Gameplay score impact remains unvalidated until a benchmark runs.

In the controlled regression, each case emits exactly one timeout with `decision_budget_s=0.2`; the within-window result is accepted, the beyond-window result is discarded, neither path cancels the pending decision or records an execution failure, and an active execution remains unaffected. For a future benchmark investigation of the separate no-input interval, require trace evidence of a non-empty input action before claiming the interval is resolved.

**Remaining uncertainties**

Previously established: The trace excerpt does not establish whether neutral sequence submissions affected the official runtime’s internal lifecycle. The 72 intermediate execution records, complete lifecycle evidence, and any low-level mouse-position effects were not inspected; the supplied evidence reports no input-dispatch records and zero lifecycle samples. No causal gameplay outcome or score impact is claimed.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

### LUM2-02 — Lumine repeatedly returns valid empty actions

**Consolidated issue IDs**

LUM2-02

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

OPTIMIZATION

**Severity**

high

**Functional areas**

F5, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

All 74 recorded inference events completed with valid empty actions; sampled outputs are `<|action_start|>0 0 0...<|action_end|>`. The episode recorded raw score 0 and normalized score 0.0. The run is one 30-second episode, so this establishes the observed behavior but not its repeatability or cause.

**Source functions**

Trace: episodes/lumine2_blarglike_30_seed67_fp8_udg_vit_2nd_r01_01_blarglike_blarglike/trace.jsonl, inference event ea2eb86071714b828b22fdbac41def05 (sequence 15) and decision event 2437fea5c4b0497d88864e04d22e7b4f (sequence 18), both for observation gga-1:blarglike:20. Also timeout event 329ea69e9b49490eaea4b911d88fd516 and fallback event c1056f9cea81492a851a23a07f1a8ab9 for observation gga-1:blarglike:8. Screenshots: episodes/lumine2_blarglike_30_seed67_fp8_udg_vit_2nd_r01_01_blarglike_blarglike/screenshots/frame-000000016.jpg and frame-000000020.jpg. Source: agents/lumine2.py, LumineHarness decision path around prompt assembly, inference, parsing and translation; agents/lumine2_prompt.py, build_official_prompt; agents/gga_adapter.py, Lumine inference-attempt trace emission. Game evidence: games/benchmark/gga-practice/blarglike/html5game/Blarglike.js, title-screen prompt and keypress handler.

**Root cause**

The empty action at the inspected title-screen decision is inappropriate: starting the game requires a keypress. The prompt includes an instruction to start, and the trace shows successful inference followed by empty-action translation, so a translation failure is not supported by this evidence. The observed failure is model-response effectiveness on this decision. One short episode does not establish why the model returned empty actions or how often this recurs.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "OPTIMIZATION", "functions": ["F5", "F7"], "justification": "The matched screenshot, instruction and response support an ineffective decision at a start screen, but the evidence does not establish a defect in prompt construction, parsing, translation or a repeatable model failure. Keep the current classification pending replicated evidence and causal diagnosis. No persistent register change is proposed.", "roadmap_milestone": "Unresolved", "severity": "high", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Investigate model effectiveness on start screens, retaining the existing instruction to start immediately. If confirmed across repeated retained examples, add a general, observation-grounded response check for explicit start prompts so a valid empty response triggers a brief retry or reconsideration rather than silently advancing as an empty action. Do not hardcode Blarglike-specific behavior; the trace does not yet justify a prompt, parser, or model configuration change.

**Regression test**

Regression test with a retained or synthetic observation containing a clear “Press Any Key to Begin!” prompt: verify empty Lumine output is identified as no progress and leads to a retry/reconsideration path; verify a key action passes through existing translation and that ordinary scenes where no input is appropriate can still produce a no-op. Separately verify malformed responses remain distinguishable from valid empty responses.

**Measurable acceptance criteria**

Across at least 10 independently seeded start-screen decisions with matched screenshots and trace records, at least 9 produce an input that advances the start screen within two decisions; zero are silently accepted as successful empty progress while the explicit start prompt remains visible. Confirm no-op remains permitted in at least 9 of 10 test cases explicitly labeled as appropriate idle states. Re-run a fixed-budget blarglike comparison before claiming normalized-score improvement; do not infer causality from score alone.

**Remaining uncertainties**

Previously established: The screenshot and trace establish one clearly inappropriate no-op. The trace does not contain the full request payload or prove whether the model received the exact intended prompt text; configured instruction and prompt-construction source were inspected. The first timeout/fallback at observation 8 has no supplied matched retained screenshot. No post-action screenshot proving whether later actions changed game state was assessed. Repeatability and normalized-score impact remain unverified.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Required investigations

No issues recorded.

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 1 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1.
