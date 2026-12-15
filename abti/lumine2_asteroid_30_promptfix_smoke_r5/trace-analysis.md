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
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_asteroid_30_promptfix_smoke_r5_r01"}]}}`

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
Value: `{"event_count": 750, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_attempts": 69, "inference_events": {"count": 69, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2618213000096148, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.011250531999394298, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2736049110098975, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.14895779400831088, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007603363002999686, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15682135900715366, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.16730693400313612, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0054300820047501475, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17300478399556596, "observation_id": "gga-1:asteroid_capitalist:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.1666737949999515, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005546241998672485, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1724526479956694, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.16660032600339036, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005282583995722234, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17215093699633144, "observation_id": "gga-1:asteroid_capitalist:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 69, "tokens": null}, "bytes_written": 968234, "dropped": 0, "dropped_essential": 0, "events": 731, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0005748480034526438, "instrumentation_overhead_s": 0.03564903629012406, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 70, "saturation": 0, "serialization_s": 0.013923397942562588, "total_instrumentation_overhead_s": 0.03564903629012406, "trace_bytes": 968234, "trace_writer": {"bytes_written": 968234, "dropped": 0, "dropped_essential": 0, "events": 731, "flush_complete": true, "flush_duration_s": 0.0005748480034526438, "instrumentation_overhead_s": 0.03564903629012406, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 70, "saturation": 0, "serialization_s": 0.013923397942562588, "total_instrumentation_overhead_s": 0.03564903629012406, "trace_bytes": 968234, "write_errors": 0, "writer_busy_s": 0.037621877127094194, "writer_terminated": true, "written": 731}, "write_errors": 0, "writer_busy_s": 0.037621877127094194, "writer_terminated": true, "written": 731}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 81, "mean_s": 0.057399, "p95_s": 0.0675, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 65, "mean_s": 0.19529138406080446, "p95_s": 0.3953448109969031, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 81, "mean_s": 0.212569, "p95_s": 0.2606, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 9, "trace_errors": 9}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4570d818d5a44edaae28832f4650d2fe` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e0b899d180274af99cefdba48cf2cd40` at `4.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1a377f5fb26e417aba19eebb6b86fdbc` at `5.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `25f5cbdc77f64f3b9176fe4f1a63d5e7` at `13.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `89c35dbbe7394e439219165d4beb8b5d` at `17.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `78816a2d0931461d9dbc55c41770635f` at `21.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3f57682b53b84fa9ade59c0ed633dcf1` at `22.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `9ed6701e5ef24df2aae6907b73dcc098` at `24.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `fde0f26a68d94bca94d100170f1a60c5` at `25.8s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 69, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 69, "valid_empty_actions": 29}`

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
Value: `{"asteroid_capitalist": {"decision_count": 65, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 0, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 65, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 7, "effective_actions": 0, "physical_inputs": 146, "selected_action_decisions": 65, "selected_decisions": 65}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {"started": 65}, "terminal_executions": 0}`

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
Value: `{"episodes": {"lumine2_asteroid_30_promptfix_smoke_r5_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 65 | 117.101 | 0.19529138406080446 / 0.3953448109969031 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 7}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 65 | 0.19529138406080446 / 0.3953448109969031 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 65 | 0 / 0 | 146 | 0 | 0.0 | 0 |
| 30.0–33.30449258298904 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `d68a46ad5bd843ba9ee40f3ef7cb422a` |
| 1.8 | 0 | 0 | 0.0 | 0 | `14242c26e1de4a31905ea600259092c0` |
| 3.8 | 0 | 0 | 0.0 | 0 | `8e8e43ccb31844a78678f9795c6cc9f1` |
| 5.6 | 0 | 0 | 0.0 | 0 | `d93771974d1340efbc6dfd0bf0d7ee30` |
| 7.4 | 0 | 0 | 0.0 | 0 | `603c62a5e5814e63919acab8bd054900` |
| 9.4 | 0 | 0 | 0.0 | 0 | `b4e211d41b6543338f17baf6d36ef967` |
| 11.4 | 0 | 0 | 0.0 | 0 | `d173a0934e8c4ad9accc1ac2acb1427c` |
| 13.4 | 0 | 0 | 0.0 | 0 | `b83cb38c674d425fa04d4c2d82c15a48` |
| 15.0 | 0 | 0 | 0.0 | 0 | `81bc99f4a5c84f49a70e217329821451` |
| 17.0 | 0 | 0 | 0.0 | 0 | `c2fd2d96d8cd435dba2c572178a56542` |
| 18.8 | 0 | 0 | 0.0 | 0 | `1f6afb1180a642748bacb7c5649c32ac` |
| 20.8 | 0 | 0 | 0.0 | 0 | `37ef5a627f4c4835976a3a1cef5c0ea0` |
| 22.6 | 0 | 0 | 0.0 | 0 | `7714003283e74e3eb692a4f1e8962e35` |
| 24.4 | 0 | 0 | 0.0 | 0 | `cb69c34a73604496a30e94de5b3fe21d` |
| 26.2 | 0 | 0 | 0.0 | 0 | `6865cd23aab546fdacb4f4dc9fa5ec3a` |
| 27.8 | 0 | 0 | 0.0 | 0 | `b58e7bbfc7fd4adf9124b00da4134367` |
| 29.8 | 0 | 0 | 0.0 | 0 | `102176852079491abc8b7c9d4d8d32e0` |
| 30.0 | 0 | 0 | 0.0 | 0 | `54a66a3ba833409d9b668540a9df0466` |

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 42 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=42.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_asteroid_30_promptfix_smoke_r5_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 3.8s; refs: 287c1d697bd545439fd0e20294baf2a8, a147c1554a09454a958c5731efeed497, d44a2a6849ab4aa799e2a530dd0e9b29, +6 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b24098bb3ff1482cb2dc489e027415bd
- **4.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42bf739cf3604e5fa87b54150f829305
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 568}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3bfec67d899e46dbb5496c85952d24cc
- **5.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 603}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31ac827ed135474896c58b3fb8e49f5f
- **6.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 614}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a1bbcf189a84a01819ce6bebbc777ce
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 608}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea90ed8fed8642a8bb4b8b180b41f218
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 591}, {"buttons": [], "duration_ms":; visual=unclear; refs: fab94ad33a2c4872899f73175cb53ef1
- **7.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 577}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00df4d1efc9c44939a4211e48e597ce9
- **7.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f4738319d6744d38a7a6c985131f9cf
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd6e05d4e46244dc8c973d14d04e1a80
- **8.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7b452344dfa0426d99c236de406211d2
- **9.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [756, 563], "release_at_end": false, "star; refs: 41e58ab9e9714f7b8f64644a5ae8d8a3
- **9.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 12.6s; refs: a42b8218ef0d42c2a797b1ddf841419c, 46fc969a5a89462eae5cbdb07bbf9f59, 3c42d8c012a745f9a0f5b6e50232157c, +7 trace refs
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: 26d91bfb7f2b43199b4f41df282831d8
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 570}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2f1b0030c034076973ef02341c30143
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 570}, {"buttons": [], "duration_ms":; visual=unclear; refs: dd07a83f58184836a4f9044ab9fc2bce
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 577}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9b5419b18177475c94f7737a9f3c64c4
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 594}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02188cf8a76a44aaaa338d54a4f8a838
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 718, "y": 586}, {"buttons": [], "duration_ms":; visual=unclear; refs: 04c53b5919e84f2fb6b8d7a5225c31c2
- **16.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: 65cdaf03fd7d497b917a524ec47006d6
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9f7beda95fd4283b25142709dea7063
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 708, "y": 594}, {"buttons": [], "duration_ms":; visual=unclear; refs: b306f51f8b1f4f4b9bbb0fe16d02093d
- **17.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 702, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8824de7bf17e493c862b057856ee88a0
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: e7d221248ab34959a15b4e25ccc9fc4b
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 558}, {"buttons": ["left"], "duratio; visual=unclear; refs: 4b5c21fce2b347668f19c686b7faf68a
- **18.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [698, 528], "release_at_end": false, "star; refs: de351883f06542a5a2bf7ac3fc8c7e18
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 701, "y": 564}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f4529a0a1f644bd86009ae4100f68a5
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 561}, {"buttons": [], "duration_ms":; visual=unclear; refs: be76c7858e824872b7ed60eb02971da0
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 561}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 20.0s; refs: e5534ce7969b4d3f9bf0ce6ea1b9b8dd, 612f56fc097f45f9b8ada9ef36213196
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf7406dd0bc24b7d98f8fd79e3335758
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 709, "y": 559}, {"buttons": [], "duration_ms":; visual=unclear; refs: aac336e7c2784e9ab54e69e5864bc3b6
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 728, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5574d4fac7e84dc9ae7d8a372864e05d
- **22.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ff012571cd94bf78fda3560f223e2f5
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 610}, {"buttons": [], "duration_ms":; visual=unclear; refs: 01607c508f344d29a1d2446beb628ce3
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 627}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ac2983d748949959fe6bcfab6092b71
- **23.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 605}, {"buttons": [], "duration_ms":; visual=unclear; refs: cf3f2945713049dd941d79109d89b7ce
- **24.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 591}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63cb153ac85e4a99844e74aef52f05b1
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 598}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70a14e76d70a4c96b351dadb5509b32c
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:504; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 802, "y": 598}, {"buttons": ["left"], "d; visual=unclear; refs: 6586f1627f61482088220d943b5a675a
- **25.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [802, 598], "release_at_end": false, "star; refs: 4833b2bfc3554207b3ed932427eb6bd2
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 598}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 27.0s; refs: eb5870b81d73450f86a2915a769494cf, c0eb2e407b90404e8fcd770b98e367f9, b9729fae7bb34ba1959a52fbf758e9ee
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 802, "y": 598}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 28.2s; refs: 72b34f1811c8439e98c4e472f7ba601e, e183ada19e974b9ab36417b72e1297e7, b3afd98c7d964379b4b1f672c203f0ad
- **27.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [802, 598], "release_at_end": false, "start_f; refs: 02a8c4ffd32d4389914965f735d36464
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 802, "y": 598}, {"buttons": [], "duration_m; visual=unclear; refs: c028ccc4d1d34ecf80a1f95f061358e5
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 598}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 29.4s; refs: 04735a794c6e4a2fad442018987d82d1, 174e16498d294c25842bd6cfae2d7922
- **29.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 598}, {"buttons": [], "duration_ms":; visual=unclear; refs: 939bb86d44004be58c8f5d9ce89746c3
- **33.30s | G4** Inputs released during interruption; refs: 01fa39795ec94f979aed3b81d7ef9b9c

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `31.002s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1468.99s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| asteroid_capitalist:long_inter_dispatch_gap | deferred | None | N/A | N/A |  |
| asteroid_capitalist:visual_quality_not_assessed | deferred | None | N/A | N/A |  |

Codex reported 2 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


