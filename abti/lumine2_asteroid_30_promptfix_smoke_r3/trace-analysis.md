# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2", "benchmark_version": "V10.2.71-lumine2", "duration_override_s": 30.0, "duration_s_per_game": 30.0, "games": {"count": 1, "samples": ["asteroid_capitalist"]}, "headless": true, "model": "Lumine2-EN", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_asteroid_30_promptfix_smoke_r3_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V10.2.65-lumine2"}, {"classification": "historical_context", "compatible": false, "reference": "V1"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 724, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_attempts": 68, "inference_events": {"count": 68, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2660505640087649, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.011069544008933008, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2776697509980295, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.16408075900108088, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0072894749901024625, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17204477300401777, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|action_start|>35 -5 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.15926683800353203, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005245667998678982, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16479444201104343, "observation_id": "gga-1:asteroid_capitalist:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.17263225599890575, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009587011998519301, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.18249340800684877, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 3, "raw_output": "<|action_start|>-25 25 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 1.0323805609950796, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005137913991347887, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.0377669570007129, "observation_id": "gga-1:asteroid_capitalist:44", "observation_index": 4, "raw_output": "<|thought_start|>I see the text on the opening screen: “Our solar system has been emptied of valuable minerals, and resources are getting scarce. Venture capitalists have hired every available space mining company to travel across the galaxy and find resources. This hunt for profit has sparked a lawless war at the outer edges of our galaxy. You are the sole solicitor for one of these mining companies, and must survive your trip back to our solar system. The company is willing to pay a bounty for", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 68, "tokens": null}, "bytes_written": 920833, "dropped": 0, "dropped_essential": 0, "events": 705, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0006418269913410768, "instrumentation_overhead_s": 0.032803123991470784, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 68, "saturation": 0, "serialization_s": 0.013576885088696145, "total_instrumentation_overhead_s": 0.032803123991470784, "trace_bytes": 920833, "trace_writer": {"bytes_written": 920833, "dropped": 0, "dropped_essential": 0, "events": 705, "flush_complete": true, "flush_duration_s": 0.0006418269913410768, "instrumentation_overhead_s": 0.032803123991470784, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 68, "saturation": 0, "serialization_s": 0.013576885088696145, "total_instrumentation_overhead_s": 0.032803123991470784, "trace_bytes": 920833, "write_errors": 0, "writer_busy_s": 0.03536901899497025, "writer_terminated": true, "written": 705}, "write_errors": 0, "writer_busy_s": 0.03536901899497025, "writer_terminated": true, "written": 705}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 81, "mean_s": 0.059288, "p95_s": 0.0676, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 64, "mean_s": 0.19963895046930702, "p95_s": 0.39640082100231666, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 81, "mean_s": 0.216057, "p95_s": 0.269, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 9, "trace_errors": 9}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `631b00005a1e4121b83a35fdebc5bfbc` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `09cd7b119bae4b01a23b6f1ecfe46f41` at `2.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `91879e1bb4b04fb3833e70152d8d6462` at `3.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d4f5925662b440409f5d5468d957f4cf` at `11.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `9551ea96885e4f6bbab969665722106f` at `11.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0f8962dff5af4bb88e2151f657240093` at `12.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b4b6a502c365458dbaabb8d7205a55e2` at `19.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d1853e45ffdb4d82a0e4270089f6ba5d` at `27.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e1ec9272f7694bfe873d09465d60d0ec` at `28.0s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 68, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 68, "valid_empty_actions": 7}`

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

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 64, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 0, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 64, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 12, "effective_actions": 0, "physical_inputs": 125, "selected_action_decisions": 64, "selected_decisions": 64}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {"started": 64}, "terminal_executions": 0}`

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

### E-01 — Lifecycle uncertainty: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{}`

### E-02 — Recovery exhaustion: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{}`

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
Value: `{"episodes": {"lumine2_asteroid_30_promptfix_smoke_r3_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 64 | 111.9 | 0.19963895046930702 / 0.39640082100231666 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 12}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 64 | 0.19963895046930702 / 0.39640082100231666 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 64 | 0 / 0 | 125 | 0 | 0.0 | 0 |
| 30.0–34.316221615008544 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `d21518aad54140e3acba305df8e0b21e` |
| 1.8 | 0 | 0 | 0.0 | 0 | `2b32f1b2ee5049ed82736fb4a444b532` |
| 3.2 | 0 | 0 | 0.0 | 0 | `8adabeb7acfc415aa8fd1fcbb3d95385` |
| 5.0 | 0 | 0 | 0.0 | 0 | `1dd969659d694ae1b5e192e32ca735de` |
| 7.0 | 0 | 0 | 0.0 | 0 | `d34a6c9627d84b72a10637f1aa33ef75` |
| 9.0 | 0 | 0 | 0.0 | 0 | `80d0797a83824bb9bf6011cfb2be25d4` |
| 11.0 | 0 | 0 | 0.0 | 0 | `23d5410bcc98433290c51442fa69c0e7` |
| 12.6 | 0 | 0 | 0.0 | 0 | `374d9079034b47439db4d4a00fcac05b` |
| 14.4 | 0 | 0 | 0.0 | 0 | `44ec18575aeb418a9ec1c3671d7e8980` |
| 16.4 | 0 | 0 | 0.0 | 0 | `5fa8bc388608442f986d4d8cd76a2d5e` |
| 18.4 | 0 | 0 | 0.0 | 0 | `c80552c6e1414af0b4e5d3e58bcd7ccc` |
| 20.2 | 0 | 0 | 0.0 | 0 | `c780a0472dee431bac7dfb9202a7a881` |
| 22.2 | 0 | 0 | 0.0 | 0 | `9eced847c7ee4665b984363a4f7599e0` |
| 24.2 | 0 | 0 | 0.0 | 0 | `1b76685cd86d4157a2bc65d821539484` |
| 26.2 | 0 | 0 | 0.0 | 0 | `ad8e72b2c6bb48c694a9ac2662b7a025` |
| 28.0 | 0 | 0 | 0.0 | 0 | `122b47fc9abd4b74a32afe8c09ce0ef9` |
| 29.6 | 0 | 0 | 0.0 | 0 | `86da861ed4684ae7851b7bd89182da7c` |
| 30.0 | 0 | 0 | 0.0 | 0 | `d973c71c70f5423eaa6687201222f377` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| asteroid_capitalist | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| asteroid_capitalist | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 61 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=61.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_asteroid_30_promptfix_smoke_r3_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c6f56695d8543a0b53eb25ac5f4ce7e
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 397effbf50344d7685a2022f0cdc2991
- **1.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 499}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60d01d1a538643bca75674413c5c30a3
- **1.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 499}, {"buttons": [], "duration_ms":; visual=unclear; refs: 25a5b90bdb894773aff682910a713dc0
- **1.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3e8953535c4c4710805c54898807d2cf
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: 388dc71b664f4e92bb9920cad71961a0
- **3.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9077ab2378b453bb165a39abbe0bf4f
- **4.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 559}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30c0bc9d22354801a12092c692fcab9c
- **4.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0259dd358b54d5b8971e7f488a4571c
- **5.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 537}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b8537a0fef1430887e23f7c9e0f2b1b
- **5.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea0ef5a331ad448a836567a6c904332a
- **5.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: 86f14a4be69c4cabab39c5b1ff3cca35
- **6.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: e89fa34af40149098faafba5e92db6e4
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: 64d5f8eadd0641f99f28afc539d2b5be
- **7.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [762, 533], "release_at_end": false, "star; refs: 7375e541690349a5bb2d06c15cb780e0
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:140; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 762, "y": 533}, {"buttons": ["left"], "d; visual=unclear; refs: 587f66228c164017a8989e770eff4ba7
- **7.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c46a682a1ae42ada19f5e70954865d4
- **7.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21a1aec926e441ba8219d4698ecf2ab6
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: 644f8b5e1de744e9839e5cea8292cfda
- **8.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e836a55a83c4e578447ecc7e5e92cc2
- **9.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9becebef298a4165ad230c57d850b9bc
- **9.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bf0cc8a81a44f949886acfa7ec11908
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: 709d8896f8df4585ad66b0484c237fa8
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 527}, {"buttons": ["left"], "duratio; visual=unclear; refs: 199703253ea842ccb837ca992e65572b
- **10.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [744, 527], "release_at_end": false, "star; refs: 05c6eb13d6ba41c483fc26f7fa36febb
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1055f79374094ecea44b6d5b82d4cdfc
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 553}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9eeef068157145399e503b320ecd071c
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 535}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d46466ef567423f8cc6e20f10c96ca3
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: 62afd79400a0457ab3bb3951c99c5977
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 548}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0d972307a7d4b49936d1dbb0ce8a347
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: f88f9f4859a04a69a207fd3ac7e906c7
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90b30743502244f4ab3a47a194277fb6
- **14.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [688, 547], "release_at_end": false, "star; refs: aff9f6bd09ef41cd9c93bd420962d487
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:288; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 688, "y": 547}, {"buttons": ["left"], "d; visual=unclear; refs: ac1e935d153b4d80ae881926df3a6610
- **14.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 554}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5ca0dbea29447dbafb98db05577a9d7
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 713, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: d71ae4f10f75453b8f287d664ec0641b
- **15.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 624, "y": 578}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67a56458bac748edab3cccfd5a4dfe54
- **16.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: da95efc1ffdf4f9ab32d0a32f7da3681
- **16.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 553}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a3459797ff4410cbe88df211216341d
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c0265234d0747c0864081469512de8a
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: b13a5c495b1047a9a8515de9cfbfa152
- **17.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a73eedeb15048bf96573a400c15084f
- **18.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [703, 547], "release_at_end": false, "star; refs: df36848c34b546ac96d1526419ed800e
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:360; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 703, "y": 547}, {"buttons": [], "duratio; visual=unclear; refs: aa62b7b44dc84b6caad159c846d4b497
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 18.8s; refs: b915de3a05ed47a3b602e0327b78ef44, 019e4246eead4658aa889de9e391642f
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 548}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8836fef201ec44bb84bd2aba5dbdde85
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: 43a0a50226b843b89c31ace88d7ed0ee
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad96564ca9c64e37ab1a404be6474600
- **21.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [662, 549], "release_at_end": false, "star; refs: 2cc9e00965484627b0c0a1502ac9e4ee
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:420; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 662, "y": 549}, {"buttons": ["left"], "d; visual=unclear; refs: fac23d5ef91745a3a0d852c13c5175da
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 577}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9b9947a5fc84caaa8fc310e5e3a8f5f
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 674}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c64f0f770d347d299ac86afdd26d719
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 534, "y": 716}, {"buttons": [], "duration_ms":; visual=unclear; refs: a217b93b12c54ab98601c4ecb4f579cd
- **22.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 608, "y": 637}, {"buttons": [], "duration_ms":; visual=unclear; refs: c3c5ad03c8aa460b8ff82aab7a186a26
- **23.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 594, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: fde165bc835a4602a14c7b0f6262d401
- **23.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 641, "y": 640}, {"buttons": [], "duration_ms":; visual=unclear; refs: d47dd37eec6f4557b1fe3294f56b0ff7
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7697d9fc66c54eb3b1a113b1c2e399e0
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 656}, {"buttons": [], "duration_ms":; visual=unclear; refs: f8fbd7733ce140f88cbe39dd1ef0e847
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 645, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1d54578f117a46b18f73e61f2a016a31
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96a04da738e24f09a081b3a6b6e7d151
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 612}, {"buttons": [], "duration_ms":; visual=unclear; refs: 847c2c2919654d30a7b9a174f4ebabf5
- **25.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: 957e2c4a04b84140acf0f73587cc2049
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:524; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 636, "y": 618}, {"buttons": ["left"], "d; visual=unclear; refs: b7ebc807b8234fc28c265d21eaae9367
- **26.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [632, 653], "release_at_end": false, "star; refs: 435c2939a40c411babf1fbe1da953d65
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 636, "y": 617}, {"buttons": [], "duration_ms":; visual=unclear; refs: 382a2409bddd47c6ac4f3602714b9b82
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 624}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0e20976ba64489482428e93be9f7297
- **27.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 636, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: c084a2085b6c4d959f5a9aa23d48c770
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:576; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 653, "y": 577}, {"buttons": ["left"], "d; visual=unclear; repeated 3 times through 29.6s; refs: 9dfab5f85d194e42b47b67a956fe5b94, ae6d9f82367149f28d1e2ebed5a7e27e, 53ad0175177249c9acc43226fc210561
- **29.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [653, 577], "release_at_end": false, "star; refs: 83ebd4c53b994e97a94bed82b30f2718
- **34.32s | G4** Inputs released during interruption; refs: 31abd56332564ccabd18da043cd7bc5d

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 3, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `32.758s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1467.232s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| NEW-01 | deferred | None | N/A | N/A |  |
| NEW-02 | deferred | None | N/A | N/A |  |
| NEW-03 | deferred | None | N/A | N/A |  |

Codex reported 3 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


