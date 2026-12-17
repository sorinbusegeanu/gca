# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "gamescaling", "benchmark_version": "V10.2.107-gamescaling-continuous-inference", "duration_override_s": 30.0, "duration_s_per_game": 30.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gamescaling", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: INSUFFICIENT_EVIDENCE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: No spatial.world_state trace events were recorded.

### S-02 — Validated player identity evidence: INSUFFICIENT_EVIDENCE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No input-grounded spatial identity events were recorded.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-107-gamescaling-blarglike-30-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.96-gamescaling-direct-fresh-proposals"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 2149, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_visual_assessments": 0, "inference_attempts": 68, "inference_calls": 68, "inference_failures": 0, "model_calls": 68, "owner_transitions": {"count": 3, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_cpu_gameplay", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:376", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:404", "reason": "continuous_cpu_gameplay", "to": "cpu-selection"}]}}, "bytes_written": 3970401, "dropped": 0, "dropped_essential": 0, "events": 2117, "finalized": true, "flush_complete": true, "flush_duration_s": 9.91369888652116e-05, "instrumentation_overhead_s": 0.11811296205269173, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 74, "saturation": 0, "serialization_s": 0.04584585136035457, "total_instrumentation_overhead_s": 0.11811296205269173, "trace_bytes": 3970401, "trace_writer": {"bytes_written": 3970401, "dropped": 0, "dropped_essential": 0, "events": 2117, "flush_complete": true, "flush_duration_s": 9.91369888652116e-05, "instrumentation_overhead_s": 0.11811296205269173, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 74, "saturation": 0, "serialization_s": 0.04584585136035457, "total_instrumentation_overhead_s": 0.11811296205269173, "trace_bytes": 3970401, "write_errors": 0, "writer_busy_s": 0.17487968792556785, "writer_terminated": true, "written": 2117}, "write_errors": 0, "writer_busy_s": 0.17487968792556785, "writer_terminated": true, "written": 2117}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.077883, "p95_s": 0.0888, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.0025225652896661635, "p95_s": 0.0039273250149562955, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 149, "mean_s": 0.099683, "p95_s": 0.1165, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: INSUFFICIENT_EVIDENCE
Expected: Model inference and response parsing complete successfully.
Observed: No inference lifecycle evidence.
Value: `{"actual_timeouts": 0, "completed_requests": 0, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 0, "successful_responses": 0, "valid_empty_actions": 0, "valid_empty_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: NOT_APPLICABLE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Tactical inference is explicitly disabled in this configuration.

### T-05 — Tactical decision influence and outcome evidence: NOT_APPLICABLE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Tactical inference is explicitly disabled in this configuration.

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: INSUFFICIENT_EVIDENCE
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Lifecycle evidence not available.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 0, "responses": 0, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": {"count": 0, "samples": []}, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: PASS
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 149, "lifecycle_owner_samples": 149, "lifecycle_samples": 149, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 101, "completed_execution_ids": {"count": 101, "samples": ["0089b0f9f4814a2aa8675037701e5d1d", "0134193ce70e415fa0883cbd9c9c29b8", "0bc6ebc4dbaa405d93a78476b28b0b60", "0f24082cebbc419197370c83adf07467", "1585b25a560e4c489d35a6ce02bbee6c"]}, "completed_programs": 42, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 10, "samples": ["0bc6ebc4dbaa405d93a78476b28b0b60", "2bf275c24c12415f98a905a3f8a728c0", "2f8eb233a7ee4e3b8f9fded5edaff415", "51e2f3bc5c36465ea2a16bdfe206b04b", "6fe507ea3bcc40b49f8e6449b332edf4"]}, "cpu_opportunities": 49, "cpu_suppressed_by_lifecycle": 49, "dispatched_actions": 94, "effective_actions": 101, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 94, "samples": ["0089b0f9f4814a2aa8675037701e5d1d", "0134193ce70e415fa0883cbd9c9c29b8", "0f24082cebbc419197370c83adf07467", "1585b25a560e4c489d35a6ce02bbee6c", "15e8c90cd1cd4494ae69694ecd648c93"]}, "physical_inputs": 1077, "selected_action_decisions": 104, "selected_decisions": 149, "selected_execution_ids": {"count": 104, "samples": ["0089b0f9f4814a2aa8675037701e5d1d", "0134193ce70e415fa0883cbd9c9c29b8", "0bc6ebc4dbaa405d93a78476b28b0b60", "0f24082cebbc419197370c83adf07467", "1585b25a560e4c489d35a6ce02bbee6c"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 42, "started": 45}, "terminal_executions": 42}`

### F2-02 — Screenshot freshness: NOT_APPLICABLE
Expected: Decision starts within 200 ms after capture completion.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F5-03 — Proposal freshness: NOT_APPLICABLE
Expected: Recorded acceptance age is within its configured budget.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-03 — Macro horizon: NOT_APPLICABLE
Expected: Adapted scheduled duration fits the configured macro horizon.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F7-07 — Dispatch reconciliation: NOT_APPLICABLE
Expected: Supported completed commands have a matching physical dispatch.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F9-04 — Rejection penalty attribution: NOT_APPLICABLE
Expected: Attributed rejections have plausible preceding dispatch evidence.
Observed: No qualifying failure opportunities were observed.
Value: `{"eligible": 0, "verified": 0}`

### F6-04 — Macro rejection reasons: INSUFFICIENT_EVIDENCE
Expected: Rejection and expiry records include a specific reason.
Observed: Checked rejection and expiry records for specific reasons.
Value: `{"missing_specific_reason": 0, "records": 0}`

### M-05 — Inference latency outliers: INSUFFICIENT_EVIDENCE
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 0, "games": {}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: NOT_APPLICABLE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Structured objectives are disabled for this response mode.

### E-01 — Lifecycle uncertainty: WARNING
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: blarglike: uncertain/unknown 29.600/29.600s=1.000 > 0.500 (uncertainty branch)
Value: `{"blarglike": {"fraction": 1.0, "lifecycle_s": 29.599999999999998, "observed_s": 29.599999999999998}}`
Evidence: `None` event `None` at `Nones`.

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 29.599999999999998, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 0, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: INSUFFICIENT_EVIDENCE
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{}`

### E-05 — Strategic initialization latency: INSUFFICIENT_EVIDENCE
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"v10-2-107-gamescaling-blarglike-30-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: INSUFFICIENT_EVIDENCE
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 0, "association_rate": null, "associations": {"count": 0, "samples": []}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`

### V82-01 — Indicator discovery and objective association: NOT_APPLICABLE
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Objective reward capability is disabled for this run.

### V82-02 — Indicator measurement integrity: NOT_APPLICABLE
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Objective reward capability is disabled for this run.

### V82-03 — Indicator temporal consistency: NOT_APPLICABLE
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Objective reward capability is disabled for this run.

### V82-04 — Objective reward semantics: NOT_APPLICABLE
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Objective reward capability is disabled for this run.

### V82-05 — Reward attribution: NOT_APPLICABLE
Expected: Attributed outcomes reference eligible physical executions.
Observed: Objective reward capability is disabled for this run.

### V82-06 — Objective reward learning influence: NOT_APPLICABLE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: Objective reward capability is disabled for this run.

### V82-07 — Objective reward duplicate prevention: NOT_APPLICABLE
Expected: Each reward event produces at most one learning update.
Observed: Objective reward capability is disabled for this run.

### V82-08 — Evaluator isolation: NOT_APPLICABLE
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Objective reward capability is disabled for this run.

### V82-09 — Objective extraction runtime budget: NOT_APPLICABLE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Objective reward capability is disabled for this run.

### V82-10 — Offline reward/progress alignment: NOT_APPLICABLE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Objective reward capability is disabled for this run.

### F9-05 — Contextual learning retention and trial interruption: INSUFFICIENT_EVIDENCE
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 0, "malformed": 0, "scene_transitions": 0, "trial_events": 0}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 149 | 218.036 | 0.0025225652896661635 / 0.0039273250149562955 | 0 / 104 | 104 / 0 | 0 | 0 | 104 / 0 | 49 | 0.2524497517128 / 0.2846782670239918 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 104 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 49, "gamescaling": 1}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 149 | 0.0025225652896661635 / 0.0039273250149562955 | 0 / 104 | 104 / 0 | 104 / 0 | 49 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 104 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/104 | 0.0% | no attributable action-effect or objective-progress evidence (104) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 1077 | 49 | 1.0 | 0 |
| 30.0–41.00246245099697 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `287cf707d5054367b2142b82611dd7a3` |
| 1.2 | 0 | 0 | 0.0 | 0 | `412d5c9a9ff14b828f717de21e0d55a6` |
| 2.2 | 0 | 0 | 0.0 | 0 | `df6c081483c844daa988c542e570560d` |
| 3.2 | 1 | 1 | 0.0 | 1 | `8bec55014f894a13942d625a148c1546` |
| 4.2 | 1 | 1 | 0.0 | 0 | `d77b7f67542c45a1ae56105b58d724b2` |
| 5.2 | 1 | 1 | 0.0 | 0 | `f2b0ebceadc54103b21fb2966167c6e5` |
| 6.2 | 1 | 1 | 0.0 | 0 | `87764135b2c744d7a39308702484a825` |
| 7.2 | 1 | 1 | 0.0 | 0 | `24400e6c019a47ca8fa827404a1ddb29` |
| 8.2 | 1 | 1 | 0.0 | 0 | `d6357b27fb8f4162956c1c560e461647` |
| 9.2 | 1 | 1 | 0.0 | 0 | `7d1af16298144e178458ef54ebb9dc7d` |
| 10.2 | 1 | 1 | 0.0 | 0 | `85de9e81590841ef8b9561c530329e20` |
| 11.2 | 1 | 1 | 0.0 | 0 | `b443cf8972ac47ffbe9d1f0b326c5ca0` |
| 12.2 | 1 | 1 | 0.0 | 0 | `30a5494c65f241f99dee90c5c3b505c8` |
| 13.2 | 1 | 1 | 0.0 | 0 | `76231026d82443dd94e6094872751fd5` |
| 14.2 | 1 | 1 | 0.0 | 0 | `a5cd93a500ff448da82cc5c6b27b16f6` |
| 15.2 | 1 | 1 | 0.0 | 0 | `d4491bfb145f4cea8a150785e5570653` |
| 16.2 | 1 | 1 | 0.0 | 0 | `9865874664574caa84299db357f7e9a8` |
| 17.2 | 1 | 1 | 0.0 | 0 | `f8e2f33a94bd4756a777e2d6a9aac5f6` |
| 18.2 | 1 | 1 | 0.0 | 0 | `c63188f0203d4fd6918378b0535054d0` |
| 19.2 | 0 | 1 | 0.0 | -1 | `4ce9cfe905b44a8b8e5bb555242b15fd` |
| 20.2 | 0 | 1 | 0.0 | 0 | `677bc43c503b45fe9bf7132157c1c05b` |
| 21.2 | 1 | 1 | 0.0 | 1 | `da3eda435f2f4dc7b2a38bf1696d5153` |
| 22.2 | 1 | 1 | 0.0 | 0 | `a3b5d5d62de64d8a89d705b205b38978` |
| 23.2 | 1 | 1 | 0.0 | 0 | `7992acb273d74a44bbaff38a630c6e33` |
| 24.2 | 1 | 1 | 0.0 | 0 | `e6158fab672342f8a8abce3da3372e81` |
| 25.2 | 1 | 1 | 0.0 | 0 | `dc52ee47e6d44674a2f5a218f4f6e3bd` |
| 26.2 | 1 | 1 | 0.0 | 0 | `2d4de714728f42cfb428b24f1bde6f95` |
| 27.2 | 1 | 1 | 0.0 | 0 | `092b8295ef3042bd891a8ea5250a0b52` |
| 28.2 | 1 | 1 | 0.0 | 0 | `49bac9147d534b17a1ca165007b951f8` |
| 29.2 | 1 | 1 | 0.0 | 0 | `6abc049400f145c7a3bbcd80fd50b970` |
| 30.0 | 1 | 1 | 0.0 | 0 | `4e9d9b2334024781ba8f781b1a63d502` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=104
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 111 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=111.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-107-gamescaling-blarglike-30-seed67_r01_01_blarglike_blarglike

- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: f720cf1c1e494dc8a249c1b8e85aa999
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fed4ca1089f04711845773918fbda6e9
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 2c94255e40924c2cb1601ac792077e22
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 1d113c79c725402193df98d4f8770d3f
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b4de4ad24918459a93374cf1d3b6e6d0
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: ce0aa7ea0f4d4272b921250324de0860, aec14f6987834358af4ebdf007ae5dfb, 1078f9e045e04cef9abb47a4321f0af9
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 262b2f94e38a4048b8e01684bf8867da
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.4s; refs: ad831dd7460b48908663f0201ebdf655, 3d1e9a155d764b51b9465e7599be5555
- **1.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b7330cdfbd02467e9f7dceca307a9d0a
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 30d16af97ca94ec3a6ebfaf3420e16aa
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: dd5e6693a2da42a8bd64b8e14670a792, 335b728e42d44fbb84543f4bcfc6d63b
- **1.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 03272dc6f2bc49b68378ee45c485e349
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: f6af7aea52724bc9a1149e6f8a79c73d
- **2.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ae3f8ca15e394caeab2183aa7a820f30
- **2.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21cc64a6043e4993bd7f44c695628023
- **2.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowRight"], "mouse_endpoint": [80; refs: b48e6512f3024b13a39a6f7a60d0b0c1
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5edda9ba90bc4bcf8ec59a6c30ba25ba
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a65a622ff54249c9b3e870c90e7a87f5
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65a01285a6ec48a6856a73464a72808a
- **2.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 39883d386ef542bb9b9185c23ecb3f50
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69a237e39f5f423dad418f7b00664d4b
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f28f16c4c2146da9b4f39acfc8d7ab1
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d06ba581ce5849fb936f1b7b04570749
- **3.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"], "x": 800, "y": 500}, {"buttons": [], "d; visual=unclear; refs: ec1f8d7a4c4f47768e035e92b4b8124d
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4707548626974e5c968a62bfb9db2b67
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c107002f3614a0fba288b752fe213cb
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 034edf55d0a741dbb66b44b90dd34ad7
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:68; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 4.4s; refs: 2b4e45c75cce4529b448d2f9e57256fa, 3036e4e8ad954409acea3bf6565a6660, d89b1f2c100f481b9b00a4b1d8285fda, +3 trace refs
- **3.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 219ab0f334f34bf8ab09d4a21018951b
- **3.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1c7e824222784ff8a5769bd0bd675cf9
- **4.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: cc6c9ae3186d41c59288cd1bf708ca6e
- **4.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: 8e73b78e8ecb4fdd90b93227e6afe6fd
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 044cb716819043aaa99af444c29cad92
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c3f75877cc84641b652a05ffc038936
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58c35278a64e4678979bf3e2aa5e767a
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:100; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: b36f1dfeda024eae9bec5f8a7a15eb57
- **5.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e617e7aebdf14159819e8ae55cb3dea5
- **5.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 544357b9d0514b938699338e5f85b4ee
- **5.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: 73afb235e8aa4b9da6688c49f1a1ddaf
- **5.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: abdd78f8756a4f3c9619724280310b47
- **5.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e96997c2b77439888a19f00ab7de827
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b741910cd07c42ea92275627e5bdcf61
- **5.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3de5d4d97064d9ebf5e1a4cf09005c7
- **5.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 235d925a6dd649f589e32ef148d36503
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ab75461d4fd4e4bba48cac6a123eaa1
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d3c4c11300f42ef838e7eb0fe6241f4
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a85bdfba639b4706aad6520654358d3b
- **6.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97eb9bca8bca42f6950082632816b4b7
- **6.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e2e154de72e40f2ae3080c0176a07ca
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ad8d7afb7304932927930d9eed756ad
- **6.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 381bcf75830d45b7970349b300a53936
- **6.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: f26adfebfdcb438b99ff1f00a93a0954
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26510704305c4556aec5d79ec4fd8175
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3cf243b66e094f2ca5da675047869ca3
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9fe95a2a3733466ba63835c64bda808b
- **6.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"], "x": 800, "y": 500}, {"butto; visual=unclear; refs: d1df818ed9404f8b890a17aec5d6f91f
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db8abc3c6349492fb52983ef3af07a90
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43883641e4df432abdec5926733ea9b4
- **7.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a5290ffe16b4d34a1d1480f7c3241ca
- **7.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: d09b0a713acc4f2a8cdd658b2abd14d1
- **7.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ac27d172e5142db9ac8460a602fe007
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea00c13e0e6a410db07d46e97f70e6dd
- **7.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 57f31fd030854d52886aea40bde901f5
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:152; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: bfc6fcf311fc4225941a44c8305ec87d
- **7.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: f0afccdd15134f88a5e8ba9c56090373
- **7.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 426be57776d44df2ad77f39891020cf1
- **7.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: 4096ce9081cc4d6984ab84a95155c3e8
- **8.00s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: 5bf8fc04ce5d49b1aefc72d9d8ba0a14
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d940e503334146659e90a4c2156623fc
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4648d3a7b4db48a7aa9173db143db34a
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2b64c5f1a8f4712a7368b85523c4159
- **8.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 81a91a5c1c3144cba48274c3fcfc6018
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 251a11cc429642969b8ffe4ac80082b4
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d4e4b254501404eaf8366becb1b1c23
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f49fe5f4a0a8481d941bd0834112d61b
- **8.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight", "ArrowUp"], "x": 800, "y": 500}, {"butto; visual=unclear; refs: 91fe6c0fcd0f48f79d0b4ddacd3c9d54
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 13e29a2a8c8b456b9f9907bab47fd1a0
- **8.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e2b1e6b9311422a8cfdafe1bb05ed52
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b21cf08885840a69f95eddd81086314
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:180; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 10.2s; refs: 5340c8cde0d8422aa69bf45e0dc8c67b, 767c87e5a7b942f7b4b06bad45670c1b, 86a1a7ccc6484ae68bad798e76280dac, +4 trace refs
- **9.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e1faa5b7cf6549e695bfffcb3ede41fa
- **9.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f11fdfa9dc33407c87cd4c74e747a637
- **10.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 1d9b0638c3be4119ac0dc83f28def32a
- **10.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown"], "mouse_endpoint": [800; refs: c9d860152aa046e7b036bf10fb451ba2
- **10.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 826c1677fbc64d68862ab37fcb22a06e
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9be846050ec048f4899d8020ff3ff515
- **10.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b221db34842e41ee89b0dbf336db3201
- **10.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 0d169d949d93421088c1a552fa0234be
- **11.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0eebae41e02c4447aa76b2d74b6ebb2a
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a232b039834b437a93d42a3a6d4e64f8
- **11.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 557f0ecc54084adfab2a274e3ea8a74b
- **11.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: bfa0391d023940a69d8532cae99d13f1
- **11.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdd6dd2c827942e99e070fd6d30fcae0
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:228; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f7a343062dc445ebdcb3a6499c54994
- **11.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6dea14f3de174df5a9e7dafac1a7ca7d
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e6be9b4c7224000b08c63046b99c2d8
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1eb7e4cb1a8047b787e3e1aa8a944ff7
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:240; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 12.2s; refs: c77da7162a26462fbd06af87f76ce62f, f730349dbafc45d79ee3be269775f253
- **12.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4dd26d07bf1448e6aa0736bf3998c695
- **12.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 891851738a37409c80b7280c178d5f6f
- **12.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: a4413c5257d24184a0f8f1f7bdc53e99
- **12.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowLeft"], "mouse_endpoint": [800; refs: be973cf0390f4f04a4a2b39c747ae18b
- **12.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1633926b98f941dda376ec3586c04417
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8edd16fa580c41bd87d5b963cd589af1
- **12.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a880864fa7d4c53a84beabb1ed5a6f0
- **12.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: f2253a0f412e4eda81640673c5b334e8
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ae8946fc4e3446ba3c7acbe8e098440
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 623157fbdb0e4e778979df92978d4985
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1eb1001c4c045deacf4a119e8174800
- **13.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: f9edf986ff1f4040b99c0dafefe4a9a4
- **13.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa29d8b161d0493fb0bef0e493a0da6e
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c9f7c2b1cfe406cbda739b2ccee7776
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4415eb80f6384f40b8afbfbca711a3ec
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 13.8s; refs: 7a0a4652127e40e2a4b64d0048ffb4f7, 7990cee16bbc4ae2b7ddb13fe70af00b
- **13.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 35b8c072e64440fd905629dfec78b59c
- **13.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d72033aee80044948a3f1db023bda361
- **14.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowLeft"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 83abe87bdb3b4066be5df89c03f13b55
- **14.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowLeft"], "mouse_endpoint": [800; refs: f8edc41922774df2b0db73d2ec95755d
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aac31b7076cb4e61ac2650837398db0d
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77f0866f59dd48298f04ef0fceed9108
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18f3754b32464f1fa072e31edfc94ade
- **14.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14cfd7863fed41aaa2ebbab6b06641c7
- **14.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a01e000a85846ddbf01778f849e94cf
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d02634964c7b4e0ab08374d5dc44a971
- **14.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ff6fbee4e61440e99476999a9d45f2d
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 15.2s; refs: b759400e27a640f0b59ac629d0eeb78b, a91ccc4a000e4326a9adc797f367c4b5, 46638d4871ca47438d5fc902fd2c7aa1
- **15.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f057cb372030401c9ca7feef863cfea6
- **15.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c902b771580c4ae7ac9226b4b2ea50c4
- **15.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"], "x": 800, "y": 500}, {"buttons": [], "d; visual=unclear; refs: dcd14a51c31747da95896d864d1a38f4
- **15.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowRight"], "mouse_endpoint": [80; refs: 00f7ded8288145db9f09b5c46a7f7696
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88941f0f5706448caa2f48fefd8a1cc8
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1919b8d36e804f32926f47897571911b
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfba96baeec34a9eb76832d61aa1433e
- **15.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"], "x": 800, "y": 500}, {"buttons": [], "d; visual=unclear; refs: 4912aef56ab3421395bddf8725dd0373
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9e959c17af544e98294c224ac23729d
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef2b27e5d8b646299ca95cf3aa659653
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61219f72552c4a6bbc7d238d8c456b04
- **16.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9c83d33cecf345b991bd37ec90ca7bcb
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7f91a9dfb6b4cde94729cdd08f9aa0e
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae85220f215a402b95455fb3e4fceb8b
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cac9a57caddc4890a6004891ac4b0dd5
- **16.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7fda565445046449c3a78f1b1d21f7e
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b599e7fb3c3346c9ad9413e3b9ba4f3b
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f87a38c6fda847e384d3a895d3bdd3fe
- **17.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ceb0c87f3324fc79983770a2884d26f
- **17.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: e95b99e96d4647ddb94066252da7f0cd
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cdccd169e424858a712060c0e939346
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99cd6f590453448d841cd101a54f73ec
- **17.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb260f1b46d145cf8f013ce8e86be045
- **17.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"], "x": 800, "y": 500}, {"buttons": [], "d; visual=unclear; refs: f3ce9167b33b4501a8bef890e1e71d8e
- **17.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 34b7461ed87c4657ac25e69154fd562b
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff96ea00cbf6480cb0f2a4bf4dce0a43
- **17.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0bb6649f1972414eb725aa6820288a18
- **17.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ef3c902420f4041b8774c8c97431c44
- **18.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10c34e7f084e431d847e3bdb5f3d3f50
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75542a29ce724391a626f53bffde7aa6
- **18.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 46fa2b59070b48739f1c3a1eb6c1213d
- **18.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb3f2025a33246ea9ca8232f18586283
- **18.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc6eddbdb5aa482c965715cd868cb133
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64816989a31b4e1388af17d6825b2df9
- **18.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74d2512009a1493e8b57c6642fae2b95
- **18.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"], "x": 800, "y": 500}, {"buttons": [], "d; visual=unclear; refs: 208f9e0cd3f24970804f269801581e03
- **18.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d416aef09bf4e0ab31b0e1858385169
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:376; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: e9d3e2141f8c413ebd58f5f15c7629c5
- **19.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 8e94a308088a4e9aa669cf110a5deaa0
- **19.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ced8be42c8ac429f9d45b245a2e7be54
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:380; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 20.0s; refs: 7d76f1775681474c9ccdd9c92f1f159f, dd95aa71ac1c4958a339b01e7fdc3c84, bc93210c8a80457e9d0a443ed39f1102, +3 trace refs
- **19.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5f729fd39844f55aab9832d93bc303c
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5092b117ed5d4fb28978ee0509cd97e4
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:408; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 21.8s; refs: d76cecdc1a154113ab9e6a4af5133967, 4bea384e7e3c4c268edbf07f028cd427, 43f43462493944e586e7fef038230805, +5 trace refs
- **20.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e996b71de14f4c86bc02e21251a468bf
- **20.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 929311767d414374860d1d9dd7d42099
- **22.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: cbd3434feca64746901235c1517f6731
- **22.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown"], "mouse_endpoint": [800; refs: 03966a2a01de4ff993a271e6320ea0b4
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ac5e57343d44dd6bcb8a2b4a55ab45b
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8355ba2db6034e8caf6a5233d73fcf1a
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6475c7fec17749938942ea68bcdd58b9
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:448; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 3b38c53a62174d8e85e7b08ae3a777b6
- **22.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e42a2355678846c4a58e2728d7ef23b7
- **22.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 11d11ec4739a46eabb37256dc544493b
- **22.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 072038aa1a984e42b6996ebadb1f1eaa
- **22.80s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowDown"], "mouse_endpoint": [800; refs: 175d5eb7ee0944e6b274144ff05579d0
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f3008fa8ccd4eab94b707d8adbe5b4a
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c55475b5d1548f38b5d45f767ee02da
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0894ce34d3f14a7b9c646e471ab5290b
- **23.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: dc88ac62c705431db5ab6be3d91df633
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d609b619b0246e29e74ff80b213ef5f
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 74fbbf290cac46e68521ffd8b4a8c67c
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ccdc0d381814f71b6de078fdba85038
- **23.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 1d6136b5439e4ed3b86c2c539b310096
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28090062f6714ae0afc1ed124bf76c38
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44b72a07182440ff9eea3ce30f21539b
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8679f8dd63341c6b597ad7cac6107f0
- **23.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 7d9269410570482bae46b1e8ac13ec6d
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 86c41ad6eaf2499187d4c62aec15714c
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 525d50098c124c23bde6302efd8ca7c9
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fbbd1cf08954307a16093e5d597d324
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:484; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 24.8s; refs: 0e92c0b24453414c9d2ee20bc3e700a8, 79c6f2ef36664a0a914993442530db9d, 087108fe1f5e4ddf851d2952ffd515b6, +1 trace refs
- **24.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 93c3a3bb8075453c81b0ba3a642b1235
- **24.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 66cd48187c534fa4b8672fd0f73314f5
- **25.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: fa6cc5bb6e9a4c0081e2040366074d11
- **25.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: 07c147c444314a56a66f58c7f9dcedd2
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ed87d37694a4b89a0e94c97cf51e7f1
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0232b4688ce40b6bf616396b661b893
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bde3e1bb5b6a4e34992dc4bb1fd555e1
- **25.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: d74f6ac5ecc24881a70cef1825ce5562
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd74e4b2accd45b4baf4c47e42b14b02
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: daac6cf028ec48ca9a5b5e712da5a501
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f935b7e6186b42ae8b715354556e0185
- **25.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowRight"], "x": 800, "y": 500}, {"buttons": [], "d; visual=unclear; refs: 3ce5415bdd034bbfac5a8b5d54dc686e
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ab33b4cbc84c4c5f8a04b45e1a78f42f
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66b233813fa347d28f336d789d519325
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dab96b752d204160a616eadf4e0973dc
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 26.8s; refs: e32064792a4b4fff9232b7eb37a3bb0d, 8987a977700b43909b50b4cffc174006, bf17f0f5d72f419f9e10293251ca917d, +1 trace refs
- **26.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 0e0b504e9760460399ea38be76471602
- **26.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 48f7da6ea6cb4d1081903a3efb72a8e8
- **27.00s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4636aa8a400c4defb43c2afc09a25e47
- **27.20s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowRight"], "mouse_endpoint": [80; refs: f86c4ae7cf874ff99f09955e7b8363a3
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ddbb71f00374cfd9ebb2853d146cbf5
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 190d0ad839e142c99b4f9a84d3b44f6d
- **27.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowDown"], "x": 800, "y": 500}, {"buttons": [], "du; visual=unclear; refs: 49200d8f3d1c4f4fb4c042e1a559cf39
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af9dbff6a602431fa44bc22f3f41e4ab
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 220cf57d5dbc4355958a75468406bd20
- **27.80s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0702c98820114db79aa8617ed9fcbac3
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2c0d2fb649049dea5d49e3e19023ca3
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6623639e5bae49f78e85af2c925d40a0
- **28.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6e75ee84978450a9dca6752d2c66c5e
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:564; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 3002adf27ef64b48a94cfa09cdcede6e
- **28.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 904e1d00ab334df78ca21a21dcfaf3ee
- **28.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c5501e658285478b87550670512aa249
- **28.40s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ArrowUp"], "x": 800, "y": 500}, {"buttons": [], "dura; visual=unclear; refs: fcb5786a8e454adfab47928764aae015
- **28.60s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: 27f059a707b34fda8d6c8e9381a110f0
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 779b4ce0359044268d1c6f40b59fdfec
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e2bb26fc60140e6a4821a1ca0101aa9
- **28.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb078edc8c8d48b099dd50a733d4900b
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:576; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 29.0s; refs: de8c85c514da47ef9af56a9fc9f9b132, 5ae2523d2e32421a9421f6766f25e64b
- **29.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 6c286116ecfa404dbe232c0a80227ce3
- **29.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3228a0f36b1e4429ab6e3b70cdc74a24
- **29.20s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3ba657174a654fdebf1ef92633fe969e
- **29.40s | G4** Physical input dispatched: gamescaling_chunk; action={"action": "gamescaling_chunk", "buttons": [], "gamescaling_native": true, "keys": ["ArrowUp"], "mouse_endpoint": [800, ; refs: 5aceabcb79134f3995217c04880902ec
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eae26f5b55a84fdc8917ec5240589b49
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30537f0e0b7e4d9f9a6ea11ffdf2012a
- **29.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3149feb5405416c9426869c5ea40b64
- **29.60s | G3** Final behaviour source=gamescaling; obs=gga-1:blarglike:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 084b2fd42f0649908894f2620218ee14
- **29.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa1bc2aafcfa484c8be6d12692a693c3
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fdf2a8172b4e49ca88839b461091d0c5
- **41.00s | G4** Inputs released during interruption; refs: 8177d7fd06394821a066ad2e50da1a0e

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 9; Not applicable: 6; Partial: 6; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `unavailable`; classification duration: `1.141s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `5s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `3.858s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|

Codex reported 0 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


