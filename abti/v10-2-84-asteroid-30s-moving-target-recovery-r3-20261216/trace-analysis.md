# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `{"count": 1, "samples": [{"actual": "Lumine2-EN", "expected": "gpt-6-luna", "field": "model"}]}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["asteroid_capitalist"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-84-asteroid-30s-moving-target-recovery-r3-20261216_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.83-lumine2-lifecycle-candidate-fix"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V1"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 1101, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 2, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 16, "inference_events": {"count": 16, "samples": [{"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 1.732792413997231, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004970723006408662, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.8092574039765168, "lumine_server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 4.8, "execution_history_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "http_request_latency_s": 1.0519323949993122, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004028127004858106, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.0858539899927564, "lumine_server_confirmed_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "lumine_server_confirmed_observation_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:96", "observation_index": 22, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "request_observation_indices": {"count": 1, "samples": [22]}, "server_confirmed_execution_indices": {"count": 8, "samples": [14, 15, 16, 17, 18]}, "server_confirmed_observation_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 6.0, "execution_history_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "http_request_latency_s": 0.7482592629967257, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004498594003962353, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.7688607980089728, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [13, 23, 24, 25, 26]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:120", "observation_index": 27, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "request_observation_indices": {"count": 1, "samples": [27]}, "server_confirmed_execution_indices": {"count": 5, "samples": [13, 23, 24, 25, 26]}, "server_confirmed_observation_indices": {"count": 6, "samples": [13, 23, 24, 25, 26]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 6.8, "execution_history_indices": {"count": 3, "samples": [22, 28, 29]}, "http_request_latency_s": 0.5200234289804939, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004123646998777986, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.5327142030000687, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [22, 28, 29]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:136", "observation_index": 30, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [22, 28, 29]}, "request_observation_indices": {"count": 1, "samples": [30]}, "server_confirmed_execution_indices": {"count": 3, "samples": [22, 28, 29]}, "server_confirmed_observation_indices": {"count": 4, "samples": [22, 28, 29, 30]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.4, "execution_history_indices": {"count": 2, "samples": [27, 31]}, "http_request_latency_s": 0.4212230490229558, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0043816530087497085, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.42979027598630637, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [27, 31]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [27, 31, 32]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:148", "observation_index": 32, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [27, 31]}, "request_observation_indices": {"count": 1, "samples": [32]}, "server_confirmed_execution_indices": {"count": 2, "samples": [27, 31]}, "server_confirmed_observation_indices": {"count": 3, "samples": [27, 31, 32]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 16, "owner_transitions": {"count": 5, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:asteroid_capitalist:56", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:256", "reason": "prolonged_unproductive_inactivity", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:356", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:456", "reason": "prolonged_unproductive_inactivity", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:556", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 1065360, "dropped": 0, "dropped_essential": 0, "events": 1071, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0006842190050520003, "instrumentation_overhead_s": 0.0479294782562647, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 71, "saturation": 0, "serialization_s": 0.020377797773107886, "total_instrumentation_overhead_s": 0.0479294782562647, "trace_bytes": 1065360, "trace_writer": {"bytes_written": 1065360, "dropped": 0, "dropped_essential": 0, "events": 1071, "flush_complete": true, "flush_duration_s": 0.0006842190050520003, "instrumentation_overhead_s": 0.0479294782562647, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 71, "saturation": 0, "serialization_s": 0.020377797773107886, "total_instrumentation_overhead_s": 0.0479294782562647, "trace_bytes": 1065360, "write_errors": 0, "writer_busy_s": 0.05856253256206401, "writer_terminated": true, "written": 1071}, "write_errors": 0, "writer_busy_s": 0.05856253256206401, "writer_terminated": true, "written": 1071}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 133, "mean_s": 0.049464, "p95_s": 0.0517, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 64, "mean_s": 0.026393582763830636, "p95_s": 0.031057749001774937, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 133, "mean_s": 0.10685, "p95_s": 0.2606, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 16, "trace_errors": 16}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `30a1fa624ddc413fbb0cecef17f4f245` at `2.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `32e987eb0aad40eb9a2b7a60e8b62dad` at `4.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4fe0c2987ae547179cb1741ee2c52b08` at `6.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `572f66e4692c43d087c372e2442b2f02` at `6.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c3cebfd2842841b3a52c04457084094a` at `7.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `057de4a9931f41ceac19aeb4b09f48f9` at `8.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `87868443569a436db3c09f6691ddfc7d` at `8.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b6414488df4c4165a660314fbb4a881d` at `9.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e3e9c64a881946eab6b31d8bfde98a0f` at `9.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6ee80553626a474ab5f9e5b616d2cd9e` at `10.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1f79a5a14a5d43c197084dd63262a234` at `11.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `93639e4e65b34e7da4f0444fb27529eb` at `11.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 15, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 16, "valid_empty_actions": 13}`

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

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"effective_actions": 118, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 40}, {"completed_actions": 105, "game": "asteroid_capitalist", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 40}]}, "asteroid_capitalist": {"completed_actions": 105, "completed_programs": 24, "completed_without_physical_dispatch": 0, "cpu_opportunities": 64, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 27, "effective_actions": 118, "physical_inputs": 27, "selected_action_decisions": 40, "selected_decisions": 64}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 24, "started": 27}, "terminal_executions": 24}`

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
Value: `{"episodes": {"v10-2-84-asteroid-30s-moving-target-recovery-r3-20261216_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 64 | 126.955 | 0.026393582763830636 / 0.031057749001774937 | 0 / 63 | 63 / 0 | 0 | 0 | 63 / 0 | 3 | 0.17823761998442933 / 0.17823761998442933 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 63 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 1, "lumine2-cpu-recovery": 2}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 64 | 0.026393582763830636 / 0.031057749001774937 | 0 / 63 | 63 / 0 | 63 / 0 | 3 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 63 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/63 | 0.0% | no attributable action-effect or objective-progress evidence (63) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 64 | 0 / 0 | 27 | 1 | 0.0 | 0 |
| 30.0–30.247034176980378 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `4b372b88b37d44f78ab829a3b46f4b22` |
| 1.2 | 0 | 0 | 0.0 | 0 | `bff2475452dd49f59dd7b94678474d86` |
| 2.2 | 0 | 0 | 0.0 | 0 | `869bb0a0a65a4110971d9575f8a7c873` |
| 3.4 | 0 | 0 | 0.0 | 0 | `f99e79f74ff84b86813641f72ee3c9a5` |
| 4.4 | 0 | 0 | 0.0 | 0 | `c7956c4c961640ac82edfcc0e2876fb5` |
| 5.6 | 0 | 0 | 0.0 | 0 | `9aba7352ff2b43af941fc37c30ae31f0` |
| 6.8 | 0 | 0 | 0.0 | 0 | `57036e2c34e248abab47d4eaeb39a173` |
| 8.4 | 0 | 0 | 0.0 | 0 | `c36815dba4e2466ebeda7e9f3c46e350` |
| 9.8 | 0 | 0 | 0.0 | 0 | `894d43e079fa42948815647192737fe3` |
| 11.4 | 0 | 0 | 0.0 | 0 | `f0dc8e9e68454b10ac53c149519cc922` |
| 12.8 | 0 | 0 | 0.0 | 0 | `d24b000134ba44f5b49cca3900b7fa79` |
| 13.8 | 0 | 0 | 0.0 | 0 | `729fb35a42634dcdbabfad44e2cd608c` |
| 14.8 | 0 | 0 | 0.0 | 0 | `8b5253a9a8ef4ababd42b4cee7d10c8a` |
| 15.8 | 0 | 0 | 0.0 | 0 | `37aae664e24e4cfba2e78ecc4d21f466` |
| 16.8 | 0 | 0 | 0.0 | 0 | `c8f8b34968664bc6a70b0513216cd1cd` |
| 17.8 | 0 | 0 | 0.0 | 0 | `c13f4b7e6b5e4821a2402f2185b9f51d` |
| 19.0 | 0 | 0 | 0.0 | 0 | `b58d895ab03e41038a2338f9add839cc` |
| 20.0 | 0 | 0 | 0.0 | 0 | `1db23417161b4ac0a5b95b9ad537ee95` |
| 21.0 | 0 | 0 | 0.0 | 0 | `2f278cf06a6644ed85d4e668b7ad1948` |
| 22.2 | 0 | 0 | 0.0 | 0 | `955df280ee0b4854966c78751b2db134` |
| 23.2 | 0 | 0 | 0.0 | 0 | `bd7fd257245d4836b5566ef3cd4f07a8` |
| 24.2 | 0 | 0 | 0.0 | 0 | `bb1ca34378294bfba5e307b90924f333` |
| 25.2 | 0 | 0 | 0.0 | 0 | `0f1befb8270c4f39945d25b05f3ad1db` |
| 26.2 | 0 | 0 | 0.0 | 0 | `1240a654ab1a416eb0ad26d5b5511221` |
| 27.2 | 0 | 0 | 0.0 | 0 | `a9695ada5df946949af1b423445254f8` |
| 28.4 | 0 | 0 | 0.0 | 0 | `62887af42e7a47d386e93b57eddfb4d5` |
| 29.4 | 0 | 0 | 0.0 | 0 | `df839bbb0e764105b1c9701ecdc1af0e` |
| 30.0 | 0 | 0 | 0.0 | 0 | `41a3b65c5a434c5f93c0b32ccbd2f2e3` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=63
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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 53 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=53.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — v10-2-84-asteroid-30s-moving-target-recovery-r3-20261216_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: 91fc11b2ad7446708347d912ea750806
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 10 times through 2.0s; refs: a6f06dd1d60545499af8d5501e93c6f9, 77d296cb023749dab1be753becb865cb, 0e6b896aa6aa44cbad35c26ad683333f, +7 trace refs
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dca164c946fb4834a157880a8ec2369e
- **2.20s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:44; state="title"; refs: 83624ed76c60471c8958134e12487819
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:44; action={"params": {"x": 794, "y": 629}, "tool": "click"}; visual=unclear; refs: 3143a294845e4319aa987ea0daca40e1
- **2.40s | G4** Physical input dispatched: click; action={"action": "click", "x": 794, "y": 629}; refs: cd09c6552d614534b00505491bb7427c
- **2.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 510fde982f70474f95cda4fc05cf403f
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:48; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 2 times through 2.6s; refs: e48c8bf6348c49619202481f8450ba23, a4251f7981574401aac262a560044d44
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ef6557e64744a4789bafe1467f98b40
- **2.80s | G2** Lifecycle title->active; obs=gga-1:asteroid_capitalist:56; state="active"; refs: f93bf1a655f74509a9e6948b495ad52d
- **11.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 629}, {"buttons": [], "duration_ms":; visual=unclear; refs: 47fcfcfa4220496ebc2181f0662ce3c1
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 66d22564bec84b27a801cab7ea6f7bed
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a92f63217444eea9c05b5479635e541
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 570c9c2abb114f1aaad62154219e2934
- **13.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 260}; refs: 0650b2192e27479dbcd6e195e65035a3
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 939ab8414a584db1a78a177fd9143c9a
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0054488fe7414000a69d9563781287e6
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59f6057c4b7d45ff92b176f876688a2c
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6f566bf4538b496cb65248d79f50d0cb
- **13.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10ce81ab75a045458b455422c102f4bc
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf5d9a378fc7469dbdc6e39e16017368
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9f96b032d9c4cb7958a84d2cb3e9f3d
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cd1142b6f14b471f8d52584a437cb07a
- **13.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c78e621a128431e9dc4fe385dec1d1f
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 12d7b283eb0f4de5848fb2d1a7ccf79c
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2701c4da57dd46d98282ee5f0e804d77
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7f375fa5ddab4ddc8d671b39953a804e
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01a77c4b4f624eca98af18366e9099de
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 373358678a124ec6a1c29e8114332252
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b3d65f2c15c4c83ae71c0f3ff3eee7b
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fb74711e759e411497828adb614f075a
- **14.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cac532c9621746fc8bda5613bdf7d929
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a52cf7b470a4a2983c02107f3dbf9f4
- **14.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26c9f35a6f3f48d7b7f10caefd06868c
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8c38c24e0e704baaa6b8ad4a18bfed1d
- **15.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9f889a37f884b73b9533908e2273615
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4cca2931f830471597cfe11f9e8b2d81
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1cfea02581b24e13ab971befb83da644
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9e3e73cf1b944e9b83965ffd5c2d8d0a
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf79ab81a92d4b85a46e06ee92ef6171
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c74930e8d4144aa9650556e80e96e69
- **15.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 528d82ad0d0d40bd9b159d3f4a398cc3
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f6b7655cb02f4b0780869279c6be9e66
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b2b8b7afdac40b7974d5de4c62e15c0
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9cc21b4194084e889f36c7960429a48d
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff8af6a7ca484866a781d56677df841e
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 29411125426041e392f9015c85352e76
- **16.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 648ca182ab5346a695a0daf0acc654e0
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 524f3430338047d89c8fd53aa39ee347
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ec367d4ca2a4331bc91e9965734e248
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b4d5a795a1ca4e8f81729de9b07a6254
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 77880a2a32dd496ab56cc34310e78006
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b642684cfd99498ebf31c9c6809a977e
- **16.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c574071c099f4ce0beacf7b47129f179
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 54c47b186c394abc9e4bc42faa00fb7d
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ccc0ed8b5eec4db688e81298aecafb05
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e315707964aa47ef801ced59f6556ae7
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73859ef498b64f6cab81cd3a9e218694
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 88e5fa5c89114fb385f060edb03e45cd
- **17.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dcaf12943b19413baa9c8890f927f369
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3981e0836fb404c8faea9cd9b0bb814
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2f42369c73c48778152b191abb17618
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 22.8s; refs: 4fa1e782db884fb1aab4c389bad4281d, e846e644fd51468fa7d9c8a769f55000
- **17.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75f8de73623f4fd5a18e5152a67e314b
- **18.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6a271eac6a34257b3e278b00407974a
- **23.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 460}; refs: ed42cca285464528bb1f5c5de8b2c2ab
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58f4816ca97348ac8e32edd5cfb78546
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21833c1a3f7f4932a8243ce82a0be87a
- **23.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab657f109d52469db4d6b116187e58dd
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cfac3b0ee123480b987fc59d822c5cdc
- **23.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87ee60149c5d42248a919a3856304c8a
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa395d8d481f420a9f2b29277ee8c68d
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a44aef2d563a4f02813e627e3ee346d4
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 82d9853373664b0b9e5744d666179888
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37b566cc8ccd4700a6dbdab545f89c0e
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2852495b926d4af9a570abfb6031bf85
- **24.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92233eedbba645cba15b7bb9d817dd20
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 77d29eb709be4b578c19cdd0cb966902
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb3d086803344ed9ad55b75a2cb3a7f1
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e78c4adacf34e69904c4d1522474038
- **24.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1fb408863ab14358832f8c78a95b9c30
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d44d8096629644a3bbd3dbc88f0372c4
- **24.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c93f60ea4be542f2ad153db8e8e382c5
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1653ca6b252341e29cd47d85e851d6a8
- **24.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c5fa539c0274c99bfe6e379d62b9bb8
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2820b60a4c92401fa639eb9effc4d5fc
- **25.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27141981bc39473195116b50c46f545d
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92390999b96f4513bb4e5455398c2340
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a777d3a099f04b6181302b1c9c4b9226
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 03b823a8ff0b48209d049effbb91e99d
- **25.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 602ca05958dd4d9285421414c2fd44f3
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee2262db860b4f73b1fca859958727a0
- **25.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: afea87a7d51f49008d45d5f4658e917a
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 528a2a67f76d4b0bab1466911e1b80e1
- **25.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 279fb18019e443898038b09557db024e
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 026a2309e1a24de68a2e015cd2366b59
- **26.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec120edb20a7496fafc0b4ecc1f2f10d
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f7f19d55198e4bf29b77d8f63f3829c1
- **26.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81a8695cb24b470fabf99954dbd0d731
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8dbe3b63cfa64fa09ef8aea9eeb08a1b
- **26.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 66f6e0c2101c4a5687980c99d0d00c3e
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a38f4c8e0a22485a8a549cf3d0eb0100
- **26.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b082ccd51fa44cb0a66dd699cf302a66
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da6a8bef16ae406d82637bc2224f475b
- **26.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88469ef1f82440d3a3c32bd6889adc41
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c4269d24b4d44a50b0c5aa33a2d8c1a9
- **27.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f24aef1914a64785be2b200c396aa524
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4dc5164808854eb0891791b1254f08d8
- **27.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73174b75dff944b8abbf0c209904d2b9
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6a932229dc7d47379d32dcdb8f1364aa
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c090e4c4e6dc4525ac763dd03231f845
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e458e2692d94b4cbc4e0ba2df1d6a2b
- **27.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f0730ef41b648d8a206dbbc23606408
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 08a20b11cecc489e9cde08b026815191
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f0b1b689aaf493283529c3ac39c8924
- **28.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e51ebf6c6bbf445da9e206f2440eee1f
- **30.25s | G4** Inputs released during interruption; refs: 78c9844ce8514851aa4a813bcfd371a4

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 1, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `57.045s`; investigation duration this resume: `289.618s`; cumulative investigation duration: `289.619s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1348.9s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V81-02 | complete | complete | 93.98 | 200.0 |  |
| V81-05 | complete | complete | 64.001 | 200.0 |  |
| R-05-decision-timeouts | incomplete | incomplete | 65.99 | 200.0 |  |
| ABTI-R12-action-accounting | incomplete | incomplete | 65.648 | 200.0 |  |
| G3-visual-quality-not-assessed | deferred | None | N/A | N/A |  |

Codex reported 5 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


