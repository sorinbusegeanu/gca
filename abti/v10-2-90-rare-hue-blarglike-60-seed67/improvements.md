# Improvements

Prioritized by expected normalized-score impact, progression blocking, severity, then stable issue ID. Impact is qualitative unless matched benchmark evidence is cited.

**Counts by category**

DEFECT (1), INVESTIGATION (3)

**Counts by severity**

high (1), medium (3)

**Counts by target version**

Unresolved (3), V10.2.90-lumine2-cpu-rare-hue-proposals (1)

## Current-version corrections

### R12-action-accounting — Effective action totals disagree with traced decisions and completions

**Consolidated issue IDs**

R12-action-accounting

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

blarglike

**Trace evidence**

R-12 reports 566 effective actions, versus 285 traced completed actions and 286 selected action decisions. It also reports 87 completed executions without physical dispatch. The reported accounting faults are a 281-action difference from traced completions and an effective-action total exceeding selected action decisions. No event IDs or repository source references were supplied for these totals.

**Source functions**

`gca/gga_official_benchmark.py`: `_read_official_run`, especially the `completed_execution_ids`, `accepted_atomic_actions`, and `effective_actions` calculations (lines 768–778). `gca/benchmark_results.py`: `aggregate_gga_metrics` sums per-game effective actions. Existing test seam: `tests/test_gga_official_runtime.py`, `test_official_result_uses_persisted_agent_metrics_when_model_trace_events_are_absent`.

**Root cause**

`_read_official_run` adds unique completed execution IDs from trace feedback to accepted atomic steps from the official runner. These are overlapping representations of action activity, so the sum double-counts. The aggregate should use trace completion records when present and use accepted steps only as a fallback when completion feedback is unavailable.

**Roadmap milestone**

Unresolved

**Recommended target version**

V10.2.90-lumine2-cpu-rare-hue-proposals

**Classification rationale**

{"blocks_progression": false, "category": "DEFECT", "functions": ["F7"], "justification": "The defect is in official-run action accounting within real-time execution reporting. The roadmap has no confirmed milestone label for this narrow aggregation correction, so the milestone remains Unresolved.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "V10.2.90-lumine2-cpu-rare-hue-proposals"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

In `_read_official_run`, make completed trace execution IDs authoritative whenever action completion feedback exists; use accepted atomic steps only when no completion feedback is available. Keep one documented counting unit for a successfully completed high-level action and do not add both sources.

**Regression test**

Extend `tests/test_gga_official_runtime.py` with a fixture containing a completed execution feedback record and a matching accepted atomic step; assert effective_actions is 1, not 2. Also assert that accepted steps remain the fallback count when the trace has no completion feedback, and that skip/sequence steps remain excluded.

**Measurable acceptance criteria**

For fixtures with completion feedback, effective_actions equals the number of unique completed execution IDs and is not increased by accepted steps. With no completion feedback, the existing accepted-step fallback applies. On a retained run, effective_actions reconciles to one authoritative source and does not exceed selected action decisions due to source addition; do not claim gameplay score impact from this accounting fix.

**Remaining uncertainties**

The issue package states 87 completed executions had no physical dispatch, but this investigation did not establish why those executions lack dispatch. That does not change the confirmed double-counting producer. No causal gameplay effect is established, and no semantic action-quality assessment is supported or needed for this accounting issue.

## Future roadmap capabilities

No issues recorded.

## Optimization opportunities

No issues recorded.

## Required investigations

### blarglike:player_identity_unresolved — Spatial model does not establish player position

**Consolidated issue IDs**

blarglike:player_identity_unresolved

**Related findings / functional areas / groups**

blarglike:player_identity_unresolved

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

high

**Functional areas**

F2, F3, F4

**Functional groups**

G2, G3

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Spatial modeling was enabled and updated 201 times. The finding cites events df083a3839574d9281f98277707f9269, c5bac0e238c64df1b77d419ec4b3dc16, 74b3175f8f2441b483aa25db7f86772a, and 5001c06906e24c90aa495be140a0aba7. Diagnostics report no player track or position and identity provenance as insufficient input-motion evidence, despite 150 confirmed identity observations. The run scored 0.0; the compatible V10.2.88 run also scored 0.0, so score impact is not demonstrated.

**Source functions**

harnesses/cpu/tracking.py: provisional visual tracking update; agents/lumine2_cpu.py: spatial-controller snapshot-to-entity lookup and candidate update; tests/test_spatial_world_model.py. Spatial event IDs and observation IDs are listed in confirmed_evidence.

**Root cause**

Partially resolved. In the cited observations the identity model rejected all candidates: identity_diagnostics reports no accepted semantic claims and confirmation_reason=no_validated_semantic_or_motion_evidence; sampled provisional tracks have unknown role and insufficient repeated motion responses. The broader 35/201 identity-confirmed-but-position-unavailable cases are consistent with the spatial consumer requiring the confirmed track ID to resolve to a tracked entity, but the cited four events do not establish why those entity matches are missing. The issue evidence’s statement that 150 confirmed observations fail to produce positions is contradicted by the trace aggregate: all 150 confirmed observations have positions.

**Roadmap milestone**

V10

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F2", "F3", "F4"], "justification": "The evidence exposes a narrower identity-to-position coverage gap in 35 observations, while the cited events themselves have no confirmed identity and the trace does not establish the cause of the 35 missing positions. A corrective defect classification and patch version are not yet supported.", "roadmap_milestone": "V10", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

First separate identity-confirmation coverage from position-availability coverage in the ABTI finding so its denominator and claim match the trace. For the 35 confirmed-but-unpositioned observations, trace a bounded diagnostic reason at the snapshot-to-entity join (missing ID, stale entity, or confidence/freshness rejection). Ensure candidate generation receives only a fresh position for the confirmed identity, and preserve explicit unavailable status when the entity cannot be resolved. Do not relax identity confirmation from provisional object counts.

**Regression test**

Extend tests/test_spatial_world_model.py with cases for (1) confirmed identity whose track resolves to a fresh entity and grounds candidates, (2) confirmed identity whose entity is missing or stale and does not ground candidates while reporting a specific reason, and (3) unconfirmed provisional tracks never grounding candidates. Add an ABTI fixture reproducing the observed 150/35/16 breakdown and asserting position availability is reported separately from identity confirmation.

**Measurable acceptance criteria**

On a retained trace fixture, the three identity/position groups are counted independently and the four cited observations are classified as identity-unconfirmed. In a benchmark rerun, every available player position must reference the confirmed track and satisfy the configured freshness rule; every confirmed identity without a usable position must carry a specific join/freshness reason. Candidate generation must never consume provisional identity or stale/unmatched position. Gameplay-score impact remains unvalidated until benchmarked.

**Remaining uncertainties**

Previously established: The four supplied screenshot paths correspond to early observations, not the four late cited spatial observations; they were not used to infer identity or candidate quality. The trace index did not supply screenshots for observations :1176, :1184, :1188, or :1192, and candidate-consumer behavior at those exact observations is inferred from the source path rather than a per-observation candidate trace. The 35 missing-position observations need targeted inspection of their individual track IDs and source observations to distinguish entity matching, freshness, and confidence causes. No causal gameplay outcome is established.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

### blarglike:long_inter_dispatch_gap — Long gaps between physical action dispatches

**Consolidated issue IDs**

blarglike:long_inter_dispatch_gap

**Related findings / functional areas / groups**

blarglike:long_inter_dispatch_gap

**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F4, F7

**Functional groups**

G3, G4

**Expected normalized-score impact (qualitative)**

high_potential

**Affected games**

blarglike

**Trace evidence**

Three inter-dispatch gaps exceeded one second; the maximum was 5.8 seconds. The finding cites events 22f6180b512c4135b20a3c7511e76b3a, 435cbde1ff1c48fa913c9ad7859576fd, 667790378d764921ad73a4a72768ddd1, 6a0fdd912ecc45c38f48f1fde583b95c, 4c9b540ddbc6434e87949a93a86c6f88, and 97692739229c4492aa605d27e4505001. The supplied analysis does not establish whether a held action spanned the gaps or whether an executable action was suppressed.

**Source functions**

`env/action_executor.py::_execute_press_key` releases the key after its hold duration. `agents/lumine2_cpu.py` lifecycle proposal handling (around lines 1292–1302) emits a 200 ms wait when lifecycle ownership has no action, and records release intent on owner change. `agents/gga_adapter.py` lifecycle handling (around line 1544) also constructs a wait with `release_inputs: true`.

**Root cause**

Repeated lifecycle-owned wait decisions account for the gaps. The trace does not establish why the lifecycle remained in success/uncertain states or whether an alternate executable action should have been selected, so a gameplay defect is not confirmed.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F4", "F7"], "justification": "The evidence resolves the mechanism behind the gaps as repeated wait decisions, but does not show that an available executable action was suppressed or that the waits were harmful. Keep the issue investigative pending evidence of an eligible action during lifecycle ownership.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

complete

**Recommended correction**

If later evidence confirms these waits suppress a usable gameplay action, change lifecycle handling so prolonged success/uncertain states trigger bounded reassessment and resume eligible CPU action selection after lifecycle ownership is no longer required. Preserve input release on ownership changes.

**Regression test**

Add a focused trace-driven regression test with lifecycle states and decisions matching each observed gap. Assert that a 50 ms `press_key` releases its key, that repeated wait decisions do not count as sustained physical input, that ownership-change waits release inputs, and that eligible actions resume once lifecycle gating ends. Include a case where no action is eligible and verify safe waiting remains possible.

**Measurable acceptance criteria**

For the three reproduced trace patterns, report the decision sequence and held-input state across each dispatch gap. Pass when no key remains physically held beyond the requested 50 ms press, owner changes release held input, and—when the lifecycle is active and an eligible action exists—no more than one 200 ms wait occurs before that action is selected. Confirm from trace evidence; gameplay score impact remains unvalidated.

**Remaining uncertainties**

The compact evidence and bounded trace inspection do not establish lifecycle-manager rationale for the long success/uncertain periods or whether any executable action was eligible during them. Screenshot paths referenced by decisions include `episodes/v10-2-90-rare-hue-blarglike-60-seed67_r01_01_blarglike_blarglike/screenshots/frame-000000308.jpg`, `frame-000000424.jpg`, `frame-000000688.jpg`, `frame-000000804.jpg`, `frame-000001068.jpg`, and `frame-000001184.jpg`; visual assessment is not needed to resolve held input versus wait decisions. The 7.2-second trace timestamp span and 5.8-second gameplay-time span differ; the supplied finding describes the latter.

### R05-decision-timeouts — Decision timeouts occurred during the episode

**Consolidated issue IDs**

R05-decision-timeouts

**Related findings / functional areas / groups**



**Category (proposed; persistent register update still requires approval)**

INVESTIGATION

**Severity**

medium

**Functional areas**

F7

**Functional groups**

G4

**Expected normalized-score impact (qualitative)**

unknown

**Affected games**

blarglike

**Trace evidence**

Five decision timeouts are reported. R-05 cites events 911a1348567d410c92cdc526412b27dd, 8a170c5274604e698e39e74d171930ea, 3ec9863e68034d27839b138c7b9938b5, 2a37df72cfa449239040768442c66387, and 5711007a07fe4619904c44540eea921e. R-06 reports no actual inference timeouts or failed requests, so the supplied evidence does not identify the cause of the decision deadline misses.

**Source functions**

`agents/gga_adapter.py`, `GGAAgentAdapter.step` (pending-decision handling and `future.result` timeout path; around lines 1896–2021), and `_decide` (decision work invoked by the future). Trace: `episodes/v10-2-90-rare-hue-blarglike-60-seed67_r01_01_blarglike_blarglike/trace.jsonl`; cited timeout lines 1395, 1653, 2601, 2859, 3819, with corresponding timing lines 1399, 1657, 2605, 2863, 3823. Screenshot paths supplied for observations 308 and 488 were not needed to answer this timing question.

**Root cause**

Unresolved at phase level. In `GGAAgentAdapter.step`, `future.result(timeout=self.decision_timeout_s)` expires while awaiting `_decide(observation)` and records the timeout. The available timing evidence assigns the elapsed time to no decision phase, so it cannot distinguish inference wait from CPU decision work, scheduling, or other work inside the decision future. R-06’s absence of actual inference timeouts is compatible with requests completing late; it does not identify the phase responsible for the adapter deadline miss.

**Roadmap milestone**

Unresolved

**Recommended target version**

Unresolved

**Classification rationale**

{"blocks_progression": false, "category": "INVESTIGATION", "functions": ["F7"], "justification": "The evidence confirms five adapter deadline misses and late decision completions, but phase timing is uninstrumented and cannot support defect attribution or a roadmap milestone. Propose a phase-attribution investigation; do not change the persistent register.", "roadmap_milestone": "Unresolved", "severity": "medium", "target_version": "Unresolved"}

**Blocks progression**

False

**Investigation status**

incomplete

**Recommended correction**

Add bounded per-observation timing at the `_decide` boundary and its material subphases, including CPU proposal work, inference wait, scheduling/queue delay, and result handling. Correlate every phase record to the observation ID and decision future, and emit a terminal phase breakdown on both on-time and late completion. Preserve timeout and late-completion status separately so a completed inference request cannot obscure an adapter deadline miss.

**Regression test**

Add a deterministic adapter regression test with controllable delayed decision futures: verify a decision completing after the configured budget emits one timeout, a late completion with its observation correlation, and non-overlapping phase timings whose sum accounts for measured decision latency within a documented tolerance. Include a case where inference completes successfully after the adapter deadline and confirm it is classified as a decision timeout, not an inference timeout. Tests were not run during this read-only investigation.

**Measurable acceptance criteria**

On a controlled delayed-future test, the trace identifies the phase consuming the delay for every decision and its phase durations reconcile to total decision latency within 10 ms or 5%, whichever is larger. In a matched four-game benchmark, report decision timeouts separately from inference failures; acceptance for a corrective change is zero decision timeouts in the affected episode under the same 0.2 s deadline, with timing coverage for at least 99% of decisions. Gameplay performance remains unvalidated until benchmarked.

**Remaining uncertainties**

Previously established: The supplied trace does not expose the awaited future’s internal phase timings at timeout. Reported Lumine HTTP latency fields and late inference-attempt records show inference activity but do not prove that inference consumed the entire decision budget, particularly because decision and inference latency fields are not reconciled. Screenshots were not inspected because no semantic-decision assessment was necessary.

Validation gap: Completion validation: completed investigation lacks a repository source reference with a function or line

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 35 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=35.
