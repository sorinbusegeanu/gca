# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.100-lumine2-cpu-frontier-arbitration", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 15.124371013371274, "source_observations_complete": true, "updates": 257}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dd2bb9253ab8475fa3ae31722bb17ac9` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9a8d6047b5a34db58734272dfc76d3e1` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2c7594c7bafb4266b563734d0df247d5` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0de27db3bb2048bdbdb7f23938b33c0c` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8ba1c5ec8ca145288fe6d573d819ccc0` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f237cb8e86394b878739c8ed0d4d476d` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4f65cb07da594470b71bb5a13bf9bd40` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cb41b870d0f046cfb308252cd6764c40` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d3c65e0c3c07457983e34a679b2ccbea` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8c71a917b4454484a0bcaae9107e5abd` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b3c82cdd9981404e99a2a25901fd2a67` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c75c535e5b8242c194cd9d03128b5766` at `3.4s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 6, "motion_identity_observations": 6, "physical_input_events": 266, "semantic_identity_observations": 0, "spatial_updates": 257}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `39da06ef119c41d78ee5614ba2ae7810` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4c90a48fe8a3463e9ad99ab887f2e551` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5c33d161a2b34239b815e15a4e4582c5` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a4809d21f514c91a5b5d33b3203f99e` at `40.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7cefa91933c148d9a6e301ddc818b0e8` at `40.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ec7e3ae8072b4f34a725ba9b3f7d5792` at `40.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-100-frontier-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.99-lumine2-cpu-frontier-navigation"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5060, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 72, "inference_events": {"count": 72, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8201875399972778, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007529583992436528, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 3, "samples": [6, 7, 8]}, "http_request_latency_s": 0.4899973880092148, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004382104001706466, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 10]}, "http_request_latency_s": 0.3776605110033415, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006181789009133354, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.38122512699919753, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006085497996537015, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [11, 14]}, "http_request_latency_s": 0.3887131529918406, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006024061993230134, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [11, 14]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 72, "owner_transitions": {"count": 9, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:264", "reason": "lifecycle_failure", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:292", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:512", "reason": "lifecycle_failure", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:540", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 11680806, "dropped": 0, "dropped_essential": 0, "events": 4999, "finalized": true, "flush_complete": true, "flush_duration_s": 0.002324973000213504, "instrumentation_overhead_s": 0.6797806489630602, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 297, "saturation": 0, "serialization_s": 0.12030439233058132, "total_instrumentation_overhead_s": 0.6797806489630602, "trace_bytes": 11680806, "trace_writer": {"bytes_written": 11680806, "dropped": 0, "dropped_essential": 0, "events": 4999, "flush_complete": true, "flush_duration_s": 0.002324973000213504, "instrumentation_overhead_s": 0.6797806489630602, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 297, "saturation": 0, "serialization_s": 0.12030439233058132, "total_instrumentation_overhead_s": 0.6797806489630602, "trace_bytes": 11680806, "write_errors": 0, "writer_busy_s": 0.32841113151516765, "writer_terminated": true, "written": 4999}, "write_errors": 0, "writer_busy_s": 0.32841113151516765, "writer_terminated": true, "written": 4999}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 295, "mean_s": 0.068188, "p95_s": 0.0768, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 295, "mean_s": 0.07350261793886233, "p95_s": 0.10851672900025733, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 295, "mean_s": 0.157735, "p95_s": 0.1958, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 72, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 72, "successful_responses": 11, "valid_empty_actions": 61, "valid_empty_requests": 61}`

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
Value: `{"blarglike": {"decision_count": 295, "lifecycle_owner_samples": 295, "lifecycle_samples": 295, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 294, "completed_execution_ids": {"count": 294, "samples": ["0079684da26d41489d614fa604088104", "00ecbf0b8ea749e0994a527707fa696c", "01009510bebc440aa1c60ab024ddf183", "015dd2b59d8d445b90c88e4634ff5549", "01cb2dc934ed4da791184c8ac1894b2e"]}, "completed_programs": null, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 28, "samples": ["00ecbf0b8ea749e0994a527707fa696c", "015dd2b59d8d445b90c88e4634ff5549", "01cb2dc934ed4da791184c8ac1894b2e", "02487e4ef22e4e91af1cf638f4f176cb", "09cb3e73b885407e8e31eb911ca17859"]}, "cpu_opportunities": 267, "cpu_suppressed_by_lifecycle": 267, "dispatched_actions": 266, "effective_actions": 294, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 266, "samples": ["0079684da26d41489d614fa604088104", "01009510bebc440aa1c60ab024ddf183", "01dd4109c0b847359ddc515b421a902c", "0271e473253b4fde87bfffcf03e5366a", "0375f87bbe264b1cb8370ef0ac6a8b63"]}, "physical_inputs": 266, "selected_action_decisions": 295, "selected_decisions": 295, "selected_execution_ids": {"count": 295, "samples": ["0079684da26d41489d614fa604088104", "00ecbf0b8ea749e0994a527707fa696c", "01009510bebc440aa1c60ab024ddf183", "015dd2b59d8d445b90c88e4634ff5549", "01cb2dc934ed4da791184c8ac1894b2e"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {}, "terminal_executions": 0}`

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

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.013422818791946144, "lifecycle_s": 59.599999999999994, "observed_s": 0.79999999999999}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.599999999999994, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"v10-2-100-frontier-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 295 | 224.008 | 0.07350261793886233 / 0.10851672900025733 | 295 / 0 | 295 / 0 | 0 | 0 | 295 / 0 | 266 | 0.17783747060905838 / 0.20289904900710098 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 295 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 266}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 295 | 0.07350261793886233 / 0.10851672900025733 | 295 / 0 | 295 / 0 | 295 / 0 | 266 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 295 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/295 | 0.0% | no attributable action-effect or objective-progress evidence (295) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 0 / 0 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 147 | 0 / 0 | 135 | 135 | 0.0 | 0 |
| 60.0–79.01504704900435 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `3f0e94342d5445708bf3a3391f104416` |
| 1.2 | 0 | 0 | 0.0 | 0 | `7ebbca438ca543319b644248ef562731` |
| 2.2 | 0 | 0 | 0.0 | 0 | `4413189311ef4e4895752f481e332deb` |
| 3.2 | 1 | 1 | 0.0 | 1 | `993d42500c0a4ff8aff85eac9a8685da` |
| 4.2 | 1 | 1 | 0.0 | 0 | `dbc35e2a889548bbbb120a5f762736a6` |
| 5.2 | 1 | 1 | 0.0 | 0 | `1bef188b4a0b4e16917f70d1e20e54f8` |
| 6.2 | 1 | 1 | 0.0 | 0 | `7e83cbfae6cb479097883d549b05b97b` |
| 7.2 | 1 | 1 | 0.0 | 0 | `09f10907fa4c41d4b991b5c4db2114f7` |
| 8.2 | 1 | 1 | 0.0 | 0 | `50f7c7b6c10e4a7da225dcc87466f6ed` |
| 9.2 | 1 | 1 | 0.0 | 0 | `08aec698c35b45fd944407419959bb6d` |
| 10.2 | 1 | 1 | 0.0 | 0 | `68489d84d6004c288fcf2395ccb9abfd` |
| 11.2 | 1 | 1 | 0.0 | 0 | `b9889e47fdaf45fea0f90a9612863ef0` |
| 12.2 | 1 | 1 | 0.0 | 0 | `a42eec4692c449318569c5b50f8ab637` |
| 13.2 | 1 | 1 | 0.0 | 0 | `0321b43fac0c44a8ac6aedc217cbbc3a` |
| 14.2 | 0 | 1 | 0.0 | -1 | `ef2783bce76f42bf8ea71bd5f8046233` |
| 15.2 | 1 | 1 | 0.0 | 1 | `0bd29e56e1524b25b0beb771bc3ac8ac` |
| 16.2 | 1 | 1 | 0.0 | 0 | `0ff1992cf7ef44c9aa7013293c37bb67` |
| 17.2 | 1 | 1 | 0.0 | 0 | `a9af81a88ba44735acff049ffa8cdb1b` |
| 18.4 | 1 | 1 | 0.0 | 0 | `d2945cdc38b44b8580b044caf4c9fcab` |
| 19.4 | 1 | 1 | 0.0 | 0 | `b506db2f29664f0994aadffec484b584` |
| 20.4 | 1 | 1 | 0.0 | 0 | `1adf6524d34f4ea79d5c59d1d20ebc74` |
| 21.4 | 1 | 1 | 0.0 | 0 | `0b533f5d51c2402c889ed8c8e850c88b` |
| 22.4 | 1 | 1 | 0.0 | 0 | `a7c6bdf229634873b38bf5ec1be0c168` |
| 23.4 | 1 | 1 | 0.0 | 0 | `098012d5894b4a78ac9b3d196c043eea` |
| 24.4 | 1 | 1 | 0.0 | 0 | `7a48219f6eca455fa4245a683e4ef56f` |
| 25.4 | 1 | 1 | 0.0 | 0 | `3553f83cd68c40a0aa186b8da7f29757` |
| 26.4 | 0 | 1 | 0.0 | -1 | `4fba101dc319485a82b8809b377e28eb` |
| 27.4 | 1 | 1 | 0.0 | 1 | `3bb61dd295e74eeaaca07db09107c85c` |
| 28.4 | 1 | 1 | 0.0 | 0 | `86b4ddecd45548278583c2745f52a58e` |
| 29.4 | 1 | 1 | 0.0 | 0 | `e4a5d009ea144c5abd66e80add2781ac` |
| 30.4 | 1 | 1 | 0.0 | 0 | `977dae5be324440ba7049dd9d22f5288` |
| 31.6 | 1 | 1 | 0.0 | 0 | `3fa38a04afe3491b9856e1c877d0618f` |
| 32.6 | 1 | 1 | 0.0 | 0 | `da5f7941f8784b359c1b83cc294f6a2b` |
| 33.6 | 1 | 1 | 0.0 | 0 | `7ac4ff70725f44ce8af2741e57b790ae` |
| 34.6 | 1 | 1 | 0.0 | 0 | `00be88624ab34878a3d2a4bb7dcc7bb2` |
| 35.6 | 1 | 1 | 0.0 | 0 | `c96154b20c1a4886b364b9d0dba4e9e7` |
| 36.6 | 1 | 1 | 0.0 | 0 | `91da6c3ebf5b4fa78f4dc25a385c2ac5` |
| 37.6 | 1 | 1 | 0.0 | 0 | `6c7e0a9b22d04761bd5f322226c76bb3` |
| 38.6 | 0 | 1 | 0.0 | -1 | `c0ca714b70214b0ab73f62d6e095c21e` |
| 39.6 | 1 | 1 | 0.0 | 1 | `26ac5d8636624882a0bec660dd6438c4` |
| 40.6 | 1 | 1 | 0.0 | 0 | `14a4a762a4374652a0c76408008f60a0` |
| 41.6 | 1 | 1 | 0.0 | 0 | `b4e29c09f49143dba8b4644a3ba29e39` |
| 42.6 | 1 | 1 | 0.0 | 0 | `9a43e205b123492ea56e49c1b7801259` |
| 43.6 | 1 | 1 | 0.0 | 0 | `47fb8e7c923a4b41adbd3ca75c00721b` |
| 44.8 | 1 | 1 | 0.0 | 0 | `7b037eb22caa400596159bd5eb4b4156` |
| 45.8 | 1 | 1 | 0.0 | 0 | `6dd19b92ea754eda9fb68a40f8439cb8` |
| 46.8 | 1 | 1 | 0.0 | 0 | `722ec01af9514ad9a69f2267db7e1540` |
| 47.8 | 1 | 1 | 0.0 | 0 | `4d326f1936b94513a91ee6484ed927af` |
| 48.8 | 1 | 1 | 0.0 | 0 | `55b90befead64c7b850d6f943edf6ee9` |
| 49.8 | 1 | 1 | 0.0 | 0 | `4441b491d8474f1b8946315cc1ea0d16` |
| 50.8 | 0 | 1 | 0.0 | -1 | `cdcd710023e34ac78a872007d1866ed9` |
| 51.8 | 0 | 1 | 0.0 | 0 | `f6b67b1e88084e98804356fb611b9622` |
| 52.8 | 1 | 1 | 0.0 | 1 | `6173e9383858459cb5fad8a731461c0c` |
| 53.8 | 1 | 1 | 0.0 | 0 | `29c15de82649443eab26f927847b0ec6` |
| 54.8 | 1 | 1 | 0.0 | 0 | `6978bd4c38af4873aca1da6a72bc5c29` |
| 55.8 | 1 | 1 | 0.0 | 0 | `269d193313a04aa4ad64e1ef3d6a8212` |
| 56.8 | 1 | 1 | 0.0 | 0 | `097f86c6bec44742959913e0a9b06002` |
| 58.0 | 1 | 1 | 0.0 | 0 | `8a060e6236f040b0bbec8891dc877d56` |
| 59.0 | 1 | 1 | 0.0 | 0 | `971c0f8b808849e1a808028770dbc20c` |
| 60.0 | 1 | 1 | 0.0 | 0 | `4fcbef1000ec44f39d84fbbd1eec4a00` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=295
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
| blarglike | 262 | 5 | 4 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 21 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=21.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-100-frontier-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 78c187c0c11f40e88d05327b31624773
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: b2023e78249f4f5b9d356cd4c143d70b
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f9671f6a0e14afa9862c6778a980298
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: b839e6f1d00c45369d3cc3f558f736d5
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 1fde0318110543f38b7d0fca201a5284
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: de7120fcd6094337970512608fe4fab9
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 4a93a837b62443e39cd1844975e0805b, e00c0a2eb96e49d99505ff5702bfe12e, f4cad7daf0a4404f9e876c581a969327
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5442f90b9094aaca2db0fa0b0f1adb3
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: e8e7c3994637403eb6fc39c7108d7723
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.4s; refs: 4f7a6df8f7d841ffa1e7bdf3f6971946, b70d0285d8f14eda8b5cd3b64009ba81
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: dd2bb9253ab8475fa3ae31722bb17ac9
- **1.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 3ae8b5f47082403ab1ce5b5fda7473bb
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 03f7238ac458460fbf85fea23379a1cf
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9a8d6047b5a34db58734272dfc76d3e1
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: df5c324cbaf14f9cb3dd3c271e7b5b3b, 627263c70d95471b940c68d245363dc6
- **1.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.38; entities=[]; refs: 2c7594c7bafb4266b563734d0df247d5
- **1.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 7ab0a0cd7c0244598a6290d92590e33e
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.32, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.32; entities=[]; refs: 0de27db3bb2048bdbdb7f23938b33c0c
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 505fb800a833431e857b664fbe043382, b064d321dd614888be6978c7a346c872
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.32, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.32; entities=[]; refs: 8ba1c5ec8ca145288fe6d573d819ccc0
- **2.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e416f9c6ff9a468fba7bf15612e72267
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.5; entities=[]; refs: f237cb8e86394b878739c8ed0d4d476d
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 13.0s; refs: 67f757d435b64b1b97225c6efa3a2127, 97506b7b97ab44debc278580f82ff903, 3850ff440cd44643878f5dfe5024b058, +51 trace refs
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.50, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.5; entities=[]; refs: 4f65cb07da594470b71bb5a13bf9bd40
- **2.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 9f1a9841a43b43219a99d58f2b76093e
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.50, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.5; entities=[]; refs: cb41b870d0f046cfb308252cd6764c40
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:83, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:83"; player_identity_confidence=0.53; entities=[]; refs: d3c65e0c3c07457983e34a679b2ccbea
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:83, identity=0.52, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:83"; player_identity_confidence=0.52; entities=[]; refs: 8c71a917b4454484a0bcaae9107e5abd
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.49, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.49; entities=[]; refs: b3c82cdd9981404e99a2a25901fd2a67
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.49, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.49; entities=[]; refs: c75c535e5b8242c194cd9d03128b5766
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.52, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.52; entities=[]; refs: 26b209a3303a4fe5b81909bbc2e06f2e
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.52; entities=[]; refs: 06dff678d5e14291a0bea0b6f07f5759
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.52; entities=[]; refs: 4fddac03fae842799703c2d5b000a193
- **4.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5d4fc2932423469eb52e2245880f8ef0
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:98, identity=0.34, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:98"; player_identity_confidence=0.34; entities=[]; refs: 5f5aa820b3f44a4dad0f401a7538856e
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:98, identity=0.34, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:98"; player_identity_confidence=0.34; entities=[]; refs: c2730665a55b47c097449d2cf8892120
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:98, identity=0.34, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:98"; player_identity_confidence=0.34; entities=[]; refs: 752ce605f46247aeb4113221e0530c49
- **5.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: dd82d27758ad4e84932a2203c49b2f40
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:98, identity=0.34, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:98"; player_identity_confidence=0.34; entities=[]; refs: b0578dca711e4c79856a952a53245388
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:98, identity=0.34, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:98"; player_identity_confidence=0.34; entities=[]; refs: 581fece5631f4e58811797740e9fdc6c
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:98, identity=0.34, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:98"; player_identity_confidence=0.34; entities=[]; refs: 66e1bed55d3145ea88e0c479080f7d20
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2331cdd0b7bb4219b9fce62d913ced29
- **6.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:124; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 017ac4f693e44647bff7287fd6ab9638
- **6.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4f33f944a7ad4af7b9342fed1047b17f
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8649936e06d54884bde4e74b24ed4c1b
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a5f21bf2f2a84f159877f1e044d6d760
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e80b332b07754ee49a4e129165523f4b
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2b394a22496f40e9bb707dd03237f0e7
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7eb2f4f8b6914fd9a4c5a73b162c2018
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5822b52c3d2a44b986a7d840e5a0f448
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4e6ff917afad461cb6eb8939fdab466b
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 293e94c3ebdd45869759ee5a8998dac1
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 40aa53b13bbf45d8a74e44b3cb701d54
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 596f50f374a84b21ad330037debe15c2
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 873e4566d7544943bc9be9cd308a5a29
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e1280f99b16a4d3f8ef6a9c77b19a028
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a12a1b9a787a497f93d98594e2c1e4f6
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2c941561135540f1bc7ba920cfc182a2
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 50b7fc606f4642eabf1b485830c1f7d8
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d0508d1804884fd794acf8e1cd1e2d16
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 481ba0f2308245cf8402518a34007940
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e7795e51586847dbb92bba634ad216fb
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ccac49f1fdd24fe1bb9b1b2d65114beb
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 108046b80bb2419894e073042eaeea48
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 70d26b0a83224c8e8573e4b60b148bfd
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 164a902b4eeb4654b76bca5233e26b8b
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7e45d67e6a0d4cd6b4b1bae17bc69f9c
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b649520f265a4c6aa7794bfc7d8a8d46
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: db11c6cbd0f54dcb8336970fd0550aef
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 85465448507440babe46a64209f912e7
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a2ca99ad461343b08ed995542cbcbbdb
- **13.20s | G2** Lifecycle active->failure; obs=gga-1:blarglike:264; state="failure"; refs: 0f0d3b167b914db690df37d2e58c0b8f
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:264; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 2bc3bb037fdb4175846553e80270a26a
- **13.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: c044d6b2aac54798b60f81bd82f75138
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 14.4s; refs: 0165ab466ed4439cb00f01492aafc672, 62d9710c879344c7835c5bbdb5fdc92c, fd0746b8f8dc43e2ab61a88548f521a3, +3 trace refs
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7c632e0a632647a5ad06b1b21eff853d
- **14.40s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: f00f597232db4aaa97b46bf603e93e36
- **14.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:292; state="active"; refs: b345ce57c4c44e21903f2a43fc3322e1
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:292; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 15.6s; refs: 935b8f310db3490d9eab63770198b649, 8128013f44584f73909d1fc992c359d9, 1c9c1ff922e0413790ef3827dbd608ad, +3 trace refs
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5f13c4f2b7f4412faf7bd788acbf4473
- **14.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: f462cc763e3c48698a0dda92de585588
- **14.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9302c4e4f4aa4754a476d3730dd2d4f1
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:675, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:675"; player_identity_confidence=0.31; entities=[]; refs: 04bffb1a9bed46a6bb92335d491aecdd
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:675, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:675"; player_identity_confidence=0.14; entities=[]; refs: 1701a8ab5a6247ca9f91fe0d2c759124
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:664, identity=0.36, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:664"; player_identity_confidence=0.36; entities=[]; refs: 5a6bb710f8654a40a28e62ead3517609
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:664, identity=0.60, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:664"; player_identity_confidence=0.6; entities=[]; refs: b0017106c57c4566a2fa51ea6dce46c4
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:664, identity=0.82, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:664"; player_identity_confidence=0.82; entities=[]; refs: 39da06ef119c41d78ee5614ba2ae7810
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 16.0s; refs: 74f54ed611994005965890fe7498b958, 14e19997c92e4e5a8e60968970ca0ced
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:664, identity=0.81, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:664"; player_identity_confidence=0.81; entities=[]; refs: 4c90a48fe8a3463e9ad99ab887f2e551
- **16.00s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: d5d5824eb6294f2196e5a2b644e9b346
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:664, identity=0.81, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:664"; player_identity_confidence=0.81; entities=[]; refs: 5c33d161a2b34239b815e15a4e4582c5
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:324; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 46 times through 25.4s; refs: 2bcf0bbec0474ce098f378dbf134b56c, 5f5cfbc343db4f39bed4ddaebf674ca1, ddf1d43500194ee2899df559f07536ec, +43 trace refs
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ce5cab6bc3fd43438188cd595ceffbde
- **16.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 1185be6810234175b92ce9892e8cda85
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4416b4a5b29d4c4a8790bf02f35cbc11
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 308ecfbd9b6644bbb085e188871c8df5
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 41c19b8c98504820a23708b58017ec21
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 065f002cd58d4650a9836fa50a3c4627
- **18.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:368; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 00809f682d8a43c886ad042689d806ef
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f654ce80e1814ffca3d84d21d7cfad11
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: af35240ce89b42648aa6182fe5b66f30
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7f08730b3cbe46b19779eddba3af26be
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7674012389ba43d9bd17d4170af3684c
- **20.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:404; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4b35bcb7c21a456bb94891bc5edbf011
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1b6a1a0bfe1d41c88e0be3cf666e8219
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0f036829e02346ca87e78a3822cb692c
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 915c477a1b77461abb13ad5353fb0da7
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e61fdb480c4240c1a581f90fa33541fe
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: eb80e393376d48d5abd91207416705b4
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e8eed348150047c7974129f987e7ade3
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 545d5a75bb764c0397694a888ac6bd11
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6ca10bb5115f47b59a6a6c8759467796
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: fb88b55e612d4b3592717e9eec758242
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 77df04ebc2314a88b1c8aac5acc62fc4
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e52a322dc43a4203a4543dd8ba8035ac
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 19cb9879d1704ad9beb50baf7d266ae8
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f6d4a386612c405db295a4e16e11c53c
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5eddf50a7355490d9c8d35f01d9b98e1
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6bd4281521c941eea4f233bb6708e7c0
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bdb83b54c72d478c9b2d09abdacc5605
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1442d23a9d8847329efe52c9876a7574
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 403b35337dce42a0b89d840fb2093aa0
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2591c35f35cb4624a7dc6f2ecf9ee978
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: dffcd3eb556445189942dda254688551
- **25.60s | G2** Lifecycle active->failure; obs=gga-1:blarglike:512; state="failure"; refs: d37a35acab5a449f9fed27de3c00f657
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 379d5df1ef3c4ccb926a0efefbab4c3f
- **25.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 85d7532dd994451698836cf51e9de971
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:516; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 26.8s; refs: 090f8bea32b94c8b8807494fd0d8bc6b, f46e0e9764ce4e46911e1a282893edd0, 148a345186814cefac7487ffc372d33b, +3 trace refs
- **26.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: afde07ec70ca4f4590d70cca4da07447
- **26.80s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:536; state="uncertain"; refs: d89cb4542fb84685a5976f343831b9b8
- **27.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:540; state="active"; refs: f5d403c2ef8b43bda7329e2511f6d1b9
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 37.8s; refs: 175d31eb90f849deae2b494d55e1e742, 2eb7e0395a91421facad4b55e4e799f1, a3b1cacb080f44ecb156beb79cf72f04, +51 trace refs
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2ce67412a112472eae4aa4fc858aacaf
- **27.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 741e0cc134ab4a0193210cc054b2c4ac
- **27.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 413d5bd7b7124e208dbf2517cae7853c
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1303, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:1303"; player_identity_confidence=0.31; entities=[]; refs: 7adc4d25fd8b4f57b283908c30e2fbf9
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1303, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:1303"; player_identity_confidence=0.14; entities=[]; refs: d7d9068c784749b7a2d436245bb931eb
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1284, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:1284"; player_identity_confidence=0.38; entities=[]; refs: 8d865b94fca24f09ab90ea771af70c80
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1258, identity=0.45, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:1258"; player_identity_confidence=0.45; entities=[]; refs: 06cf21b330204ae1b2425243ec9cf207
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1334, identity=0.47, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:1334"; player_identity_confidence=0.47; entities=[]; refs: afa71093587c4adf99b7aa692122a642
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1334, identity=0.46, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:1334"; player_identity_confidence=0.46; entities=[]; refs: b2509f65deb74af0997eb2361dd868b9
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1334, identity=0.46, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:1334"; player_identity_confidence=0.46; entities=[]; refs: 4d3579ae9ff8411eb8776a1a3d0a3bf1
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1373, identity=0.16, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:1373"; player_identity_confidence=0.16; entities=[]; refs: dfa0e36a9ce5413db2862efcfbed0ad9
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1373, identity=0.16, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:1373"; player_identity_confidence=0.16; entities=[]; refs: 7e9e772ad8684125aa638ebf5431d286
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1285, identity=0.41, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:1285"; player_identity_confidence=0.41; entities=[]; refs: 52854a70107342d384b0e116d897522e
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1285, identity=0.41, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:1285"; player_identity_confidence=0.41; entities=[]; refs: daa3020e71e945889447e89fd8bc09d1
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1285, identity=0.41, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:1285"; player_identity_confidence=0.41; entities=[]; refs: e13969fbe64f4763b792d6348998ab54
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3ea5745cbffd403f8322094edd429826
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 94285b04e9d44358a426484cc4961773
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 27daa12b1d89431291bab42d59d1432e
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c67afe0e5a3b4283b9377f46a3ccecf1
- **30.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:616; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4c571e07f4e14e1bbe7ebaf4ad2750f6
- **31.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:620; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 07b92cbe610f4bf8a69135e18af2fc42
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: fe0d61210f264f9a9d7fcab19dd30602
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c9c6d1bb50aa46b582038385c39bb00c
- **31.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:636; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3250ef4724fe45f3b109454b6734460f
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3c6f5ea3e745496887b52551acb61603
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3d3c898090bf4b238a6dcacdeccc474c
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 23d14b6e778e482196171d85aeec3e71
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 149bdb68f0ca4b23b509d2e3b646689b
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b5f76dac05ed46da81e8f4ef387ffac7
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ce8544448abc4fc6ab44c2300805f3bd
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ff666f2469bf4b53822a92b9b350879c
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 25fe774bf012422abad16a67b3dda9c4
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f4e4276a89574c928367f601a39bb6e6
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5c26464ca3584b1eadebf2ff4a3ce0f8
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 53b78a9fae1746afa1c7f49a28349a90
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ac3558f4cb764cc2b9351893c4063bab
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 14957003512a4699b969eefce306acd9
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7956b4657f6b484cb017cbbe74033bc2
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2fd61ae936794e8199ae377a8beb847d
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 638ec255eae34345a3b2efb8c6772b05
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 960c0cf207b94142ab67a1bc8f95c7f1
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1d91558a4bb448c884123e8cbb4d8352
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 606ce6778b8c4cd29c6df156b797c2b1
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d5e7fb55b1314573a9363782b2cc4fc3
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 573d98d6f07c46249132a0179edc9ffb
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 817a2d783808479899e17547de0a3baa
- **38.00s | G2** Lifecycle active->failure; obs=gga-1:blarglike:760; state="failure"; refs: 6f98fc88943f4aefbc3d94a98cc65e2a
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: d23c30abb53b4158bff38ba6f84bbb90
- **38.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: bb24e877c78b46d5b75cc0e44f126e01
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 39.2s; refs: 83937f9f8093460c91c2d024f9e4a9df, 1aa64dcb276e46ea88119a7e028db2a6, d0f6393364be490292c8ddf04f0a460d, +3 trace refs
- **38.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43b46d097e864d10abe345967a5d4d6b
- **39.20s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:784; state="uncertain"; refs: b5d28bfb948b4a78aebded2c229860fc
- **39.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:788; state="active"; refs: 816aa48d9e5d433c8394af0364fde285
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:788; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 50.2s; refs: 510d2b265ff549eea73b7eac13f3f45f, 56d2946f7f204a64ac805044b8a48cbc, c3f8b0de4461495d923495c5a1142287, +51 trace refs
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4419864326e045e1b84d2aab1122d781
- **39.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 24a153ebf23a48ff903d261a2fb75e2c
- **39.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2f6f076af09a4977a6b52f8e3c56f941
- **39.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1883, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:792; player_track_id="cpu-provisional:gga-1:blarglike:1883"; player_identity_confidence=0.31; entities=[]; refs: c8fd823351a946ce8ccfbbe7d7462486
- **39.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1883, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:796; player_track_id="cpu-provisional:gga-1:blarglike:1883"; player_identity_confidence=0.14; entities=[]; refs: 0bba6447313045a393b7f317d8975cf8
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1864, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:1864"; player_identity_confidence=0.38; entities=[]; refs: aa2cdce73c3543b8865a908bce03735e
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1864, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:1864"; player_identity_confidence=0.0; entities=[]; refs: 313907fd85744f9a988a33150a1b862f
- **40.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1880, identity=0.80, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:808; player_track_id="cpu-provisional:gga-1:blarglike:1880"; player_identity_confidence=0.8; entities=[]; refs: 8a4809d21f514c91a5b5d33b3203f99e
- **40.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1880, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:812; player_track_id="cpu-provisional:gga-1:blarglike:1880"; player_identity_confidence=0.79; entities=[]; refs: 7cefa91933c148d9a6e301ddc818b0e8
- **40.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1880, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:816; player_track_id="cpu-provisional:gga-1:blarglike:1880"; player_identity_confidence=0.79; entities=[]; refs: ec7e3ae8072b4f34a725ba9b3f7d5792
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b804a9ae0c7e4420bc555c146cd4ccd1
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6df5836f936541499187a89d9b06de50
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 06292e711a154262b1af3de5c132a2d9
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8ee3f25da0cc4b27a75c429aaf01e040
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b2d51fd344f743bd8804c32581c7d43a
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e128bc67112a486db13508dde6175fa4
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6ce090b6ce7a485685d9c3086817e41b
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e2e65e0f4121462092e39e2cd7c9ad10
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d6526014fd36481393b856c5fbe2786f
- **43.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:860; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9ee3048d08b54e36b426e450ff7fbb5a
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ab647df2aad7422cbdda67fa5954c051
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ebc708edc4cb417f998ce240188ae05a
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f2dd051e14cb4e928179a893c9f5ebc5
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 40cf6af5983344beaf4cdf6747f5f4e5
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: caa14997c2964e86be4a6f70d55f336e
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c198449122da48e78315c694a15c4f11
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 57d582961c2c45ab890b70fbd7760290
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a001866a85064144a40817b240c1bc5a
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e02958316f084669b34ec380c3795c87
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 564de5880db2403caebd6af60e80c3c4
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 22e96f43e5b644098673045c3515dd0c
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: fc16738f78a245bda52469b1bf101548
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 974eb90d2f23425b9f3385c4bbca8830
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e7a2bf69084a42c5ba7ad459e788c3fc
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8c99f8270a6c431d9237ff21a6ea2c76
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 008caf9bc47241bf82fdf584aa601fe9
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c3f3bd8aba08412791507d51ee92e942
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8d513857a94c4759b7fe1da88f175794
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: fedcb7bd58a7417e8430eac8475067ff
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ca5edc59911c43699e557bbcb5702601
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3ef7082f1f3b4afeb52f851e2506d96b
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a1a252921f5a47c7ac1842630102891e
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e1acb82a79694441850054672fc3feb3
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e3f5aa87ba2b49408c0a91052e6e4c34
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c0cbfa598d964013bd9d857b4593ac1f
- **50.40s | G2** Lifecycle active->failure; obs=gga-1:blarglike:1008; state="failure"; refs: 99230c0565a0473aaa1c809f3fcc19ee
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 31af2160dbf24497ac4c3b0952924cbd
- **50.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 87161666fc6748ddaf4c331ca2baa354
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 51.6s; refs: 0710c75579454c718398a468884800b0, 3d31582c1cec4864a3f5688dfafefd66, b6c31e19d3104db7987d23e08141c13e, +3 trace refs
- **50.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8d4f4fa5cfd48f0882cf3f4f743e544
- **51.60s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:1032; state="uncertain"; refs: 1dadeebc9cdb48af91cf9cd2765d8a19
- **51.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1036; state="active"; refs: 4399a31f06e14e8d812fffa316d72109
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1036; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 40 times through 59.8s; refs: 1dcd6e16ccdf44acbeb89fe2fda47c4c, da34093545944f108b5efd9ce8653c77, fc36aeb16b1449ee93d959b3701186ce, +37 trace refs
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4d53f2ca22e64c898f8b4dd70eeabcae
- **52.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 98b182ca8cce47d3972f3c27f1bc8fff
- **52.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e4f9f3dac4374cffbb6759970e45b6c3
- **52.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2466, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:1040; player_track_id="cpu-provisional:gga-1:blarglike:2466"; player_identity_confidence=0.31; entities=[]; refs: 052396c8ac1b4dbcb7fac4f31962ebbd
- **52.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2466, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1044; player_track_id="cpu-provisional:gga-1:blarglike:2466"; player_identity_confidence=0.14; entities=[]; refs: 0a7bd703750b4e5198f4cde222cc9cee
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2447, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:2447"; player_identity_confidence=0.38; entities=[]; refs: 362f8e9f0f774d39a133a9dca146fe60
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2422, identity=0.45, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:2422"; player_identity_confidence=0.45; entities=[]; refs: e67f7dbc9fec4ad28d8db903a9b71038
- **52.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2500, identity=0.47, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1056; player_track_id="cpu-provisional:gga-1:blarglike:2500"; player_identity_confidence=0.47; entities=[]; refs: 1e44a3c96a74463490ca85d72be0654e
- **53.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2500, identity=0.46, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1060; player_track_id="cpu-provisional:gga-1:blarglike:2500"; player_identity_confidence=0.46; entities=[]; refs: 20396f3df3ca4c199ba4ea3da79a6e86
- **53.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2500, identity=0.46, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1064; player_track_id="cpu-provisional:gga-1:blarglike:2500"; player_identity_confidence=0.46; entities=[]; refs: 1c651accebfb4665b3e64263e257b08f
- **53.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2539, identity=0.16, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1068; player_track_id="cpu-provisional:gga-1:blarglike:2539"; player_identity_confidence=0.16; entities=[]; refs: e1b7fa3f0c554266928059625841a062
- **53.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2539, identity=0.16, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1072; player_track_id="cpu-provisional:gga-1:blarglike:2539"; player_identity_confidence=0.16; entities=[]; refs: 13d8fe76e79245008b40656c7f01dbb8
- **53.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2448, identity=0.41, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1076; player_track_id="cpu-provisional:gga-1:blarglike:2448"; player_identity_confidence=0.41; entities=[]; refs: 5308f09e7a4d4ce889d6e808d91b2556
- **54.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2448, identity=0.41, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1080; player_track_id="cpu-provisional:gga-1:blarglike:2448"; player_identity_confidence=0.41; entities=[]; refs: e6c756bc0b1a4e8c8b67ce3f52326fb7
- **54.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2448, identity=0.41, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1084; player_track_id="cpu-provisional:gga-1:blarglike:2448"; player_identity_confidence=0.41; entities=[]; refs: c6c614480c724e5e945e31a2ac70ca51
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 21d43124002f4c34a3341aa388be5ed9
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bcc42daf34264c93b3ef1bdad2e43b04
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 926fc897cbed4f46b55e7fdf6861268f
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3dd1ec06edcb40f29ab6ffebf1a61261
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 17925880f2df4d6c9791981c47303fee
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ce05b12b492b4107942371b42591cd21
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1bcc92b6d6044c968fb994c214eb0768
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: be5524201c3442ee972f3f99dd3d9afc
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e5cde88980bf4da4bbcfdf9c0b69101d
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a1c4090c9d1848a19275b2ea32e78b62
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 75ca8f33189a418a8029d38b4f6270db
- **57.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1152; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a6fe990eba264516a539a8fa8f3ac48c
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4b425db7e7d34da4be952ef1fa181825
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e6bc06fd15914b9c9855a469bfed8a55
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 885cac466a544fa09bb96fe6678552de
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1981bd58dc454ebb8ba6fa2c45865083
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d3ca000a362b4c3b96d63711acef3a91
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b17a6a0620274181abe7a34c845d5203
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: aeb2fc7f2eb2449bafa56f05e2a85e98
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4af04b9c7f8c498f9e53eb9cc2f4740b
- **79.02s | G4** Inputs released during interruption; refs: f9b071b576a1400a80629e0dbfac9bcd

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `33.882s`; investigation duration this resume: `60.593s`; cumulative investigation duration: `60.593s`; per-issue limit: `30s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `55.498s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:player_identity_unresolved | timed_out | timed_out | 30.297 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |
| blarglike:visual_quality_not_assessed | timed_out | timed_out | 30.296 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |

Codex reported 2 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


