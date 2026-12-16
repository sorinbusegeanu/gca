# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.88-lumine2-cpu-spatial-feedback", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 13.519061991246417, "source_observations_complete": true, "updates": 291}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e8231a155e034e1e9f634fffbbf061a7` at `0.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `79c27140edca4eaa815bb7a9bb7f0caf` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `59c253ba74184d629aae0a9681bdea8e` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `100ce852cc0f4681a2b6ed10d6f05418` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0c710b629e314d769821248f559cae49` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c2573ec71fac4b03a67b8ded181f0570` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bd00a038b4414f03985b51955c31f194` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a97b3dfdf04f4653bcbeff1beed90cc6` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `22258b75c1374208b419cf967538ced9` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d14964d752194f2ab45b4f772721f7a9` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f5bedaabaa1d42b2b14f01bf0ef9de68` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2c94a93c753d461f80958046818815c4` at `2.4s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 1, "motion_identity_observations": 1, "physical_input_events": 208, "semantic_identity_observations": 0, "spatial_updates": 291}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a97b3dfdf04f4653bcbeff1beed90cc6` at `1.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-88-spatial-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V10.2.85-lumine2-cpu-async-execution"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4324, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 39, "inference_events": {"count": 39, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8144006990187336, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006944002991076559, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 3, "samples": [6, 7, 8]}, "http_request_latency_s": 0.4761048769869376, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005216066987486556, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 10]}, "http_request_latency_s": 0.3762841639982071, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006054321973351762, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.3765252360026352, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005096321983728558, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [11, 14]}, "http_request_latency_s": 0.41279839898925275, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005612621986074373, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|> Down<|action_sep|> Down<|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [11, 14]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 39, "owner_transitions": {"count": 7, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:256", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:364", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:592", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:696", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 11377412, "dropped": 0, "dropped_essential": 0, "events": 4263, "finalized": true, "flush_complete": true, "flush_duration_s": 0.002605454996228218, "instrumentation_overhead_s": 0.5302829212450888, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 292, "saturation": 0, "serialization_s": 0.11089013062883168, "total_instrumentation_overhead_s": 0.5302829212450888, "trace_bytes": 11377412, "trace_writer": {"bytes_written": 11377412, "dropped": 0, "dropped_essential": 0, "events": 4263, "flush_complete": true, "flush_duration_s": 0.002605454996228218, "instrumentation_overhead_s": 0.5302829212450888, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 292, "saturation": 0, "serialization_s": 0.11089013062883168, "total_instrumentation_overhead_s": 0.5302829212450888, "trace_bytes": 11377412, "write_errors": 0, "writer_busy_s": 0.29572726297192276, "writer_terminated": true, "written": 4263}, "write_errors": 0, "writer_busy_s": 0.29572726297192276, "writer_terminated": true, "written": 4263}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 292, "mean_s": 0.068463, "p95_s": 0.0776, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 292, "mean_s": 0.04341145858610342, "p95_s": 0.08638681599404663, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 292, "mean_s": 0.1275, "p95_s": 0.18, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 3, "trace_errors": 3}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8955d263d1f6439aa5e5d7ff5a659654` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `79a279ca34cf4ed1bf2210bd62ab078a` at `34.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `91f01c8272c744cf8cfa4b02edcc9da3` at `51.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 39, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 39, "successful_responses": 31, "valid_empty_actions": 8, "valid_empty_requests": 8}`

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
Value: `{"blarglike": {"decision_count": 292, "lifecycle_owner_samples": 292, "lifecycle_samples": 292, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 291, "delta": 292, "effective_actions": 583, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}, {"effective_actions": 583, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 292}]}, "blarglike": {"completed_actions": 291, "completed_execution_ids": {"count": 291, "samples": ["002523c012dc43ed964b36a91f6d28a0", "04a5ed4a8b6c4d9d97ef71172f945fee", "050d96d2db93462b92a17fba2af92353", "05d28e16a19c4420ae4f95ddb7250232", "07a3eb913b7e4df29021ecd1225abea8"]}, "completed_programs": null, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 83, "samples": ["07a3eb913b7e4df29021ecd1225abea8", "09fed79bfa45463d907d0127a01d266e", "0ab90745c48c4638a1109ddf51d492d5", "11886d64910f4caab7073de11132765f", "161ae606571f497dbc22dfdd4c0b1195"]}, "cpu_opportunities": 209, "cpu_suppressed_by_lifecycle": 209, "dispatched_actions": 208, "effective_actions": 583, "effective_minus_traced_completed": 292, "physical_execution_ids": {"count": 208, "samples": ["002523c012dc43ed964b36a91f6d28a0", "04a5ed4a8b6c4d9d97ef71172f945fee", "050d96d2db93462b92a17fba2af92353", "05d28e16a19c4420ae4f95ddb7250232", "0b482b815a2e4780b161af900d601654"]}, "physical_inputs": 208, "selected_action_decisions": 292, "selected_decisions": 292, "selected_execution_ids": {"count": 292, "samples": ["002523c012dc43ed964b36a91f6d28a0", "04a5ed4a8b6c4d9d97ef71172f945fee", "050d96d2db93462b92a17fba2af92353", "05d28e16a19c4420ae4f95ddb7250232", "07a3eb913b7e4df29021ecd1225abea8"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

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
Value: `{"blarglike": {"fraction": 0.20469798657718116, "lifecycle_s": 59.599999999999994, "observed_s": 12.199999999999996}}`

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
Value: `{"episodes": {"v10-2-88-spatial-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 292 | 221.567 | 0.04341145858610342 / 0.08638681599404663 | 292 / 0 | 292 / 0 | 0 | 0 | 292 / 0 | 208 | 0.2128685544707528 / 0.2271383129991591 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 208}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 292 | 0.04341145858610342 / 0.08638681599404663 | 292 / 0 | 292 / 0 | 292 / 0 | 208 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/292 | 0.0% | no attributable action-effect or objective-progress evidence (292) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 0 / 0 | 115 | 115 | 1.0 | 0 |
| 30.0–60.0 | 145 | 0 / 0 | 93 | 93 | 0.0 | 0 |
| 60.0–79.07314666299499 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `866dbc6645194b1197335cf68431b05e` |
| 1.2 | 0 | 0 | 0.0 | 0 | `00ac7050dcd94830b9e8a71aab742f78` |
| 2.2 | 0 | 0 | 0.0 | 0 | `3d40532cbd9b4443901e91c18f0f9e68` |
| 3.2 | 1 | 1 | 0.0 | 1 | `130e6ec0a4f540519d6212b5413ff87c` |
| 4.2 | 1 | 1 | 0.0 | 0 | `1d0d4eb314554528b7596fa94e9dd20b` |
| 5.2 | 1 | 1 | 0.0 | 0 | `9f75c1ad5d224c75a82bdab797b0e550` |
| 6.2 | 1 | 1 | 0.0 | 0 | `3dc0f562857e4773a31141c0dc60b044` |
| 7.2 | 1 | 1 | 0.0 | 0 | `ca87f6ac96a54a5199aec851a7ed3c8e` |
| 8.2 | 1 | 1 | 0.0 | 0 | `3bf554733d0f4325984a958d7d98ca9d` |
| 9.2 | 1 | 1 | 0.0 | 0 | `04bd713a5205494faf6bba2be114acdc` |
| 10.2 | 1 | 1 | 0.0 | 0 | `ef7cba0810a240fc8e29cbaef2eca3d7` |
| 11.2 | 1 | 1 | 0.0 | 0 | `3eb947a4ed73426c95040ed39120b461` |
| 12.2 | 1 | 1 | 0.0 | 0 | `ba6be750ba83418c93eba9cb8d53e21e` |
| 13.2 | 0 | 1 | 0.0 | -1 | `c4700aace4ad4343a6213a40f3c00e9c` |
| 14.2 | 0 | 1 | 0.0 | 0 | `f557d3c10c994d549598889943309fc3` |
| 15.2 | 0 | 1 | 0.0 | 0 | `b1f80cf099ac4a189f9cb13db0a45010` |
| 16.2 | 0 | 1 | 0.0 | 0 | `1ca654e0dc5743739e09c657fe9fcd5f` |
| 17.2 | 0 | 1 | 0.0 | 0 | `edad8de35a404fa6b09a6b4cf89e8759` |
| 18.2 | 0 | 1 | 0.0 | 0 | `9f02ef33e020458f8bdd913984287420` |
| 19.4 | 1 | 1 | 0.0 | 1 | `4ac5ca04c5834eb3ab34d034835d9f98` |
| 20.4 | 1 | 1 | 0.0 | 0 | `de8d4d0a4e3e45819c3526d6a55c0a1c` |
| 21.6 | 1 | 1 | 0.0 | 0 | `34f0b2a690dc4895b823ccfd2bf7f8c7` |
| 22.6 | 1 | 1 | 0.0 | 0 | `17611b9968b74af3801564f74ae55339` |
| 23.6 | 1 | 1 | 0.0 | 0 | `c1ea0ea939ad4f6fbfb177934a1a173b` |
| 24.6 | 1 | 1 | 0.0 | 0 | `65c2dff4d5794526810a2b5c3c6dee9d` |
| 25.6 | 1 | 1 | 0.0 | 0 | `dd6bdb5ef7004399af77d374214dbb2b` |
| 26.6 | 1 | 1 | 0.0 | 0 | `e876b7338ab0463db7a4ee0d0147408d` |
| 27.6 | 1 | 1 | 0.0 | 0 | `e12d6c3780d042a39554578d3004c678` |
| 28.6 | 1 | 1 | 0.0 | 0 | `c741e8c294964e4998444ebf691cdab0` |
| 29.6 | 1 | 1 | 0.0 | 0 | `d12bb23dce8d4183a9269259f0707bec` |
| 30.6 | 0 | 1 | 0.0 | -1 | `26a092068d4c45e4a344802f50364d22` |
| 31.6 | 0 | 1 | 0.0 | 0 | `d180323307bb42f29ca5b27c723d1602` |
| 32.6 | 0 | 1 | 0.0 | 0 | `1e6a2c0dd34d4d7181a35c54954ebd6c` |
| 33.6 | 0 | 1 | 0.0 | 0 | `8055a1f873a749df876de554d29e214f` |
| 34.6 | 0 | 1 | 0.0 | 0 | `501def173892418da28ae986f7c3468c` |
| 35.8 | 1 | 1 | 0.0 | 1 | `978813f051a84698bd438610c60ae3b9` |
| 36.8 | 1 | 1 | 0.0 | 0 | `a497be427df6497691035c823544bd06` |
| 37.8 | 1 | 1 | 0.0 | 0 | `40fa011c5966429bb1c7bade40f68cad` |
| 39.0 | 1 | 1 | 0.0 | 0 | `aee7edc03a1b4dfc938ec934a7fc8ff6` |
| 40.0 | 1 | 1 | 0.0 | 0 | `1694bcacf6e64f878f828fada4e95510` |
| 41.2 | 1 | 1 | 0.0 | 0 | `79131375ab9144b5af75ebb2f35b95ff` |
| 42.2 | 1 | 1 | 0.0 | 0 | `77ab5b1b165742c58f08036c87f35962` |
| 43.2 | 1 | 1 | 0.0 | 0 | `923c6782f9bd430294fc7fa6dd378a5e` |
| 44.2 | 1 | 1 | 0.0 | 0 | `2591a4c444a74834a868087ade8a5b71` |
| 45.2 | 1 | 1 | 0.0 | 0 | `72a8ff85598c41e7a7dab2cce1db9ae4` |
| 46.2 | 1 | 1 | 0.0 | 0 | `7faea29687434536834a4de8b7454e56` |
| 47.2 | 0 | 1 | 0.0 | -1 | `038908fda69045009030794fbd239223` |
| 48.2 | 0 | 1 | 0.0 | 0 | `88d107bef01f45e488152c1c9c1756e8` |
| 49.2 | 0 | 1 | 0.0 | 0 | `d518b1e9d14d4d3e82dc052af8b75f22` |
| 50.2 | 0 | 1 | 0.0 | 0 | `05cc5c68480947ff9563b58ea233445b` |
| 51.2 | 0 | 1 | 0.0 | 0 | `ff59fe828e0f49b0bb904e05e9344f37` |
| 52.4 | 1 | 1 | 0.0 | 1 | `8504cac958ff487e9ac3b9da2190c4ad` |
| 53.4 | 1 | 1 | 0.0 | 0 | `a0e27cf60eb545a49733bb8610174245` |
| 54.4 | 1 | 1 | 0.0 | 0 | `ac7965efae0f481bacd11049e77dcb2d` |
| 55.4 | 1 | 1 | 0.0 | 0 | `97b6a5b78a454b01a0f4fbab929a9c97` |
| 56.6 | 1 | 1 | 0.0 | 0 | `538d57ae8b464dfdae7311054fdf8e0b` |
| 57.6 | 1 | 1 | 0.0 | 0 | `63fdba6987f34a9fb7a8dd727b248361` |
| 58.6 | 1 | 1 | 0.0 | 0 | `b67eee618f0c4b23a34e56fec5a28d4b` |
| 59.6 | 1 | 1 | 0.0 | 0 | `f2f78ce928374482a1fe93466311a340` |
| 60.0 | 1 | 1 | 0.0 | 0 | `a33d605bca8d42679e38c5aa934f7480` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=292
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
| blarglike | 208 | 5 | 61 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 16 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=16.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-88-spatial-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 082ddb49017f4f91a299fb1f181bf7f3
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 3c3a12a442cf421b839abd4bcf96d0ef
- **0.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:4; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e8231a155e034e1e9f634fffbbf061a7
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aea5d9704cdc4808b4709e79090dfb68
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: fe101cd063a9457e9702a2485f965cd0
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 48e139dfcbd34cdc941ab74301b30e52
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8d857200d73842fc9adbb7514a5142eb
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: d5bda2abf4c347a08de5a2d6a66bf217, 4e4adf0b68164e77919e3c73b21f4e64, 8fecc9f66f11483480218c29b1c4cd2c
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1969c9747b11489aa48fdb2ca78d9078
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 100ce852cc0f4681a2b6ed10d6f05418
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:12, identity=0.49, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:12"; player_identity_confidence=0.49; entities=[]; refs: 0c710b629e314d769821248f559cae49
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: d76d368947074fedb549c24c9ae91ace
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 58 times through 12.6s; refs: edc21ddf8bf34f64ab543b5c7d0c7690, 7462fdefb0d74dfbb95938aee33200d1, 54b7db3cf16149a0aba5e4b23dba4210, +55 trace refs
- **1.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:12, identity=0.39, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:24; player_track_id="cpu-provisional:gga-1:blarglike:12"; player_identity_confidence=0.39; entities=[]; refs: c2573ec71fac4b03a67b8ded181f0570
- **1.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9199f7d808fc44d6ad9a4988cc087bb6
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c52ab9477da646b4958b0a5ac8d9ae72
- **1.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:12, identity=0.39, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:28; player_track_id="cpu-provisional:gga-1:blarglike:12"; player_identity_confidence=0.39; entities=[]; refs: bd00a038b4414f03985b51955c31f194
- **1.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:12, identity=0.60, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_track_id="cpu-provisional:gga-1:blarglike:12"; player_identity_confidence=0.6; entities=[]; refs: a97b3dfdf04f4653bcbeff1beed90cc6
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:12, identity=0.56, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:12"; player_identity_confidence=0.56; entities=[]; refs: 22258b75c1374208b419cf967538ced9
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.43, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.43; entities=[]; refs: d14964d752194f2ab45b4f772721f7a9
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.51; entities=[]; refs: f5bedaabaa1d42b2b14f01bf0ef9de68
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.51; entities=[]; refs: 2c94a93c753d461f80958046818815c4
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.51; entities=[]; refs: 717f93800afc453aa93bbe53f90c5786
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.23, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.23; entities=[]; refs: 8fe23855760f48e8acf866cfa6be98cd
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.23, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.23; entities=[]; refs: 5456bd15e084497196b569b469411a38
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:110, identity=0.44, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:110"; player_identity_confidence=0.44; entities=[]; refs: a5ebe0e1adea450aa7146dabea9c6fc1
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:110, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:110"; player_identity_confidence=0.0; entities=[]; refs: 4c6c5f8ca82549b791427e2029b9fcd0
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 4941cf14d9cd43a8bec4726b0d7264f4
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 5d7b4c7993f74110b934a58861166c3a
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 80f4074a207a40e2912805719ba2951a
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 8152f04428e44b4f97c4a1f5696c73fe
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 3d92e80f84d3418d976f5c8979c0fb54
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 34cb476317904eadb31bb2a179a44488
- **6.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:124; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: f9221dc28d204cd4be5b15e1c02ab990
- **6.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: e7c09f617cc347d3941c9c4d2b184508
- **6.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:132; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: cbb5fca3b6a049af80f52664afc89076
- **6.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:136; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 00e67604d6004f51a884e7fd67515a60
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 1807fc0387544becb58ca83d67749ef2
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: b9b08d641fc142a3a960af4b16369b67
- **7.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:152; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 908129df2b024821a980a4a4ac4183fd
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: c861e50790de4e6abde8fa4abea43758
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: a5633a4c9901422f822752eabb7b6201
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 5bc86ed854b84a2b943bd68addeb0ca0
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: d6731a6786fa4762a9a2ec12fef54a3e
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 470c954be5f84620b07ea6270cfe9313
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 19ca9b371add4030b50a6a12f266a731
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 846740731a6042dfa818c3f9f486fe7f
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 58fe91ceac0d41d5a253b91d1220676f
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: ea452d423e864c07a5b4e9533d8d41fc
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 47bfea99f3e8449b92eef0d773a9d3f8
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 97a2f85eec3e474ca7c4ae92ac44c1c6
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: cd1453d340bc4b49becdbeb1f0a59eab
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: a5ab8efdddc14f0eab397ad2af67907e
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: e3997d3e58fc40e18f2ff92b21456db1
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 6c17b420518a45a6a0ade93e6a66087c
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 31ef05e4fa914167b6f634779735605f
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 8a264f26e7754a51a4d5dbfca0104050
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: cb1953b3cfeb4ffaba01df88bcb2be22
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 7ff799cda53d40e2b60c49897d4c3354
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: b5e6f400485a4c5192e5cbc3102a328e
- **12.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:256; state="success"; refs: b5b9a06ec93d49c2924b9a7bac0ffd69
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:256; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 1c1ae1f41a3d44dca9daab91d65b9c03
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: dc8bdcf268274556b28d6959d7ff3767
- **13.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4dcd36d1240345d2a76e7e7b33cccffb
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:260; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 18.0s; refs: 2e18a9874a8c4cbb8b792cb5f8c68ca8, c43421122ba34e4caf813cb1cfa636ad, de050290763a4a04b147e47cbdc1a521, +23 trace refs
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c1d70b4614444044882eedcdf7d11d01
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea224acf2ebb452d943e4aeb740fe027
- **13.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:264; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 6764cafba0d74a03903772562028aa3d
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 66cbb09a1d0a41fcada6f3a712b77b08
- **13.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:135, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:276; player_track_id="cpu-provisional:gga-1:blarglike:135"; player_identity_confidence=0.0; entities=[]; refs: 9f88dfd17b89483e9e6ed4aff90848eb
- **14.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:280; state="uncertain"; refs: ede18336456b493885671be4b707c27d
- **14.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:135, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:280; player_track_id="cpu-provisional:gga-1:blarglike:135"; player_identity_confidence=0.0; entities=[]; refs: 0271488e113640d18ea5880a3f259d46
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:135, identity=0.00, position=unknown, entities=24 (+5 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:135"; player_identity_confidence=0.0; entities=[]; refs: 56b31f4d968445c18ad441e43f104b6c
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:135, identity=0.00, position=unknown, entities=6 (+24 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:135"; player_identity_confidence=0.0; entities=[]; refs: 0c19822831014140bda7f2958e41a17e
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:135, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:135"; player_identity_confidence=0.0; entities=[]; refs: c8a39aae081149eeb4993dcbea9ae465
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:135, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:135"; player_identity_confidence=0.0; entities=[]; refs: c811a33bbed947839bff02a545bb9c36
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:135, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:135"; player_identity_confidence=0.0; entities=[]; refs: 20119ffe00a34c89a014226718ff3d07
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:135, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:135"; player_identity_confidence=0.0; entities=[]; refs: e2ef14b097eb44c492dc972b07c0d797
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:135, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:135"; player_identity_confidence=0.0; entities=[]; refs: fd5be9df82d24d2a824d4d0b7bc2c5af
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 05713e7d31ea460e80d79e2945b6425f
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: aa55492ec7a2473fbd7155612e8eb5a4
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 0a7d34e88d2a46e8bd9671911662a019
- **18.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:364; state="active"; refs: cfd12094acde4012abbadf144f27f7a7
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:364; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 9f24bfdbeada446fb04ddb955539e776
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:372; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 29.4s; refs: 24fe76e4bbd445f3ade6b0298d855af0, 15d4eac2d5af457eb17d0562acf6998c, 7bc96d0c00174ef4bdd5e832129df66c, +51 trace refs
- **18.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 0b1258b5e2744cffa5752bb8d72efa92
- **18.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4fe893126c254e7fbe37b77060b6da83
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 5fc4dff1fbc84055bedc35fd693c420e
- **19.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:392; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: bf618f514ec44f49836f47a367c4abf7
- **20.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:400; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 21276e98ee234478b81641aa6f76e8c6
- **20.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:408; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: ed5c5f85059b4b66b5d4438d5c158001
- **22.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:448; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 312ebfd9c0ed4853be4c3dd2e676e864
- **22.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:452; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 13f7a7e3a10f432aad99cfcc1de1bc7f
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 95bfab26f67c48f9a0cd8a400c142127
- **23.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:468; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: b5b6ee9f137d4fa8a0e861b66908d663
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 4e460953d86b4e04ae9d424a831c32e9
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 7fc733b3421d4fcdb918eecc20a46370
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: f3191ddff25d44c28a5d128ab4fc73fb
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 476e7e55bebf426083633eac1268318d
- **24.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:488; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 4b6d7b6325be4ae29d3dd74048b7bc93
- **24.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:492; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 128f472cb8cd46f3b2f204b62bb60bbc
- **24.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:496; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 8b775d071f3643cf9d0df8c724c8b918
- **25.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:500; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: ca04dd7c035d471ab874f5f4015eeafa
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: a634bd6dbff14bdca365c0b9e52e016a
- **25.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:508; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 05c3c0c1d6fc411789eb2ec4894414bf
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: dec06ce81e41473897727d5f76c746cc
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 013ff83132bb48ec9d75ad6a54b9429d
- **26.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:520; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: e9cb27df77364cf18e4e1ebadc6e59db
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: d6c56915c90149999bf9009bb05c3834
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: d9870251ac444d709233439b3d2e916f
- **26.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:536; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: fc7d6a7d72ec42ae9d37002a36bd3e15
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 22a38e7a8d52489e84196b447c43fac0
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: ae653fad5b224eba9d45a1f1beba8eaa
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 772b07cbfdaa4655a267dfd1ae2e2bf7
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: efe90ea404fa47b3b7a60a98ec825097
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: b40f621e23dc48f7b1e3bb98eb2bd75d
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: c5ef705fde1d4284bc14b85c75395532
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: bd1f44a9a3044a218e91752c993b4586
- **29.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:592; state="success"; refs: af9d0ad543294593a069d1ecef77a809
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:592; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 822e05be3b1449b3b72c9c97eaec1297
- **29.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 8440013aa5774439a12429e74960e121
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:596; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 34.6s; refs: bf1b7ca0f8354936bd9c4e649fbc5e96, 6c23c5e0e0e6423aa196a2d5d1d6de04, a45fc48ba140402e8e609fe70b8c03cd, +22 trace refs
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 424a1a70c000415288045933cf989ad2
- **30.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c04a0db65d54dc4b281ede2cc0d3ee4
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 14edb603f1844d0297f310014d368eea
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: 8cf68aab5e55403c9ffafb90028c3a78
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:599, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:599"; player_identity_confidence=0.0; entities=[]; refs: bd39ca2a9f2c4ea084e5ddcd6972f060
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1041, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:1041"; player_identity_confidence=0.0; entities=[]; refs: 69c4f1a8bdbe494dbbf8690780d0dff5
- **30.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:616; state="uncertain"; refs: 3f36beefa5d94bcea4077c16e102154f
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1041, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:1041"; player_identity_confidence=0.0; entities=[]; refs: deb28356f7464588b8d5a987dd43d7b1
- **31.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1041, identity=0.00, position=unknown, entities=25 (+5 provisional); obs=gga-1:blarglike:620; player_track_id="cpu-provisional:gga-1:blarglike:1041"; player_identity_confidence=0.0; entities=[]; refs: 2e01cff4650f484db29dee3bf57790ad
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=5 (+24 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=5; refs: 28e42240fe9244d8bed135e1d2067ebd
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: db248c653ed04fbd817735a94de92e04
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 222b9a3f121d40ee92cb6499e07c1673
- **31.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:636; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e7f8977cbb784cba919a0ce5753c4fa4
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6a0c03d983d94366b7c14d787cac0163
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: fe876a374af944a6a883d74b675a56b5
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: f1a7e23223a94b6391122be6c28db386
- **32.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:656; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 9ae61c76229641c3be975da3dfaca2e5
- **34.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:696; state="active"; refs: 349e392a3073459b834473d55ff7e64c
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:696; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: d998b7ec07bc43f4a320e9864a55de19
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:704; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 46.0s; refs: 1cce4a1fca244f2b9001cacca7751f3f, 95691b5680114961896a32a9b7648216, 6f85eb4272384e54921c04af74a09293, +50 trace refs
- **35.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: de84df7c5e4d4096a1670be1d800c978
- **35.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6a2726adfca84710b4150635529f87f2
- **36.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:720; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 98680cf0b80c4558b235c7ee3e116560
- **36.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:724; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 14ea4327ae7b43b18e2d4fe8bcc2647c
- **36.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:732; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: b745948fc01243cd926cbf3ae9e6182c
- **37.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:740; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 9a21950bac8648eaa1e995dbfe893ebd
- **39.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:780; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: cb1a5e7142b446d6b131f24fe6b099df
- **39.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:784; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 91b446edd2234d8f8e358d6739d82995
- **39.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:796; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 4b2a1474a7d34a15a9b9411d34b22718
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: ba1565769bd443d88adbf2c04934fa69
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: f1d2d64bdeca470fa640114ef62d9e11
- **40.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:808; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 4d6a6a3e326649c383c4467d126e2323
- **40.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:816; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: ae196205c3a14aeab33fb3c6ee464685
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 8b1196c7939e4b75846b5ef743a00eef
- **41.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:828; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: de42dfdab64d40f784f508403dcf99a4
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 76e543cce8bf4f5b98f792968a812367
- **42.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:840; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 50946c91fb2342dc97bad2efac5b9a2b
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 304b19b8912d45839b3c119937642c2f
- **42.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:848; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 48de9a68e8ce4b56b885b8f743267d78
- **42.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:852; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: b3e196c096a642e9a9fefdca390e9fc0
- **42.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:856; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 91faac267375465f8d646dc91140359d
- **43.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:860; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 0db654f79e6d462ca181b8af5f1f30fa
- **43.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:868; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 5b1ad3be40414c04b4a817d44f1095d6
- **43.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:872; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 60f770faf79f4374963701d0b5c513c3
- **44.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:884; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 6815c0cc189a48d6a0480cffe9715654
- **44.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:888; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 5563243dac0240e09902e169c3e93da3
- **44.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:892; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 4ceddc42eddb4e4dbba56cde777d461b
- **44.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:896; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: f2cb5037df524b7e82fdcc3a5484cf32
- **45.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:916; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: c0c1e609e00a40bba39912e08c05eb24
- **46.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:920; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 8fa6d035283c4010b4a528fd60eb4471
- **46.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:924; state="success"; refs: 0aac6cfda6d54937bdde419263978ef4
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:924; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 47bfe21a25ac4e51b0616bae2d6b9e24
- **46.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:924; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 7001b59e5c37412cbe0d280e96d57f70
- **46.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 6f7004af10044fff901158c6e65b6114
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:928; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 51.2s; refs: 514f2192f070441a9c78d4f8cb1f43a2, cdf80b5d914847a6a34bf673fe9ccf06, 0d2644757cf24341a791fd2ad4b55086, +22 trace refs
- **46.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:928; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: eadaa7ee58f94a67b198983af576113c
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 20eb97092c4b42759a4e3e70afb02f42
- **46.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:932; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: e95d5263bf4047fb8e194fb87d681917
- **46.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:936; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: 549af5a6ce0b40ab9196f694f46104f7
- **47.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:940; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.0; entities=[]; refs: fac3459673ae456c950ff53294f29a37
- **47.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1592, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:944; player_track_id="cpu-provisional:gga-1:blarglike:1592"; player_identity_confidence=0.0; entities=[]; refs: 267ed657221f4e359d0ab80a85ddc043
- **47.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:948; state="uncertain"; refs: 6222b8f9f20d404da3823208bbd73c76
- **47.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1592, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:948; player_track_id="cpu-provisional:gga-1:blarglike:1592"; player_identity_confidence=0.0; entities=[]; refs: a9c390aec4fa4e2da97df1e55364b83c
- **47.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1592, identity=0.00, position=unknown, entities=25 (+5 provisional); obs=gga-1:blarglike:952; player_track_id="cpu-provisional:gga-1:blarglike:1592"; player_identity_confidence=0.0; entities=[]; refs: 567d3c84437545278ffe7c937734b7fe
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=5 (+24 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=5; refs: 6cf4932eea80474585f5182598e89e1b
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 948e85d025b34e29a6e6fa86403fd4c6
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 46e33398c9e447268c1642f6790bd678
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8c713102b92c4721996ebad5821763d1
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0a0124a1b381464b8c63c33d1e0ef45c
- **49.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:980; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: f181e62d6f0249cbb8729ac2010ea75a
- **49.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:984; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 7bd72819a93149f99f38b60970d2cec8
- **49.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:988; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: f73d44fcdfc84a8fb73cc654c837f8be
- **51.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1028; state="active"; refs: efcff9dc75694956bbbb552470514520
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1028; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: ff8fec5e2c73418a8531eaa6016f1cec
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1036; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 40 times through 59.8s; refs: 28181375547c4639b4ff021931b399ef, fb1030f2461e4f3bb74bc39456e8c477, 2c8b2903868043daba8a9db1f743e113, +37 trace refs
- **52.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d3163a78eeb747c38fdf9bfa6b9106d2
- **52.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 55c6437482c944dfa89f86c0f10ce034
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: d9f4ce59391a4d4bb527b3af4c7c22a2
- **52.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1056; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 2fafb6ba16754710bca033c78ba749a0
- **53.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1064; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 9ce0dedf03624332aef3f680582b3553
- **53.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1072; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: f563462912bd452b80563fcca773bf84
- **55.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1108; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 6812f72254224e8cb230290d043fc1d3
- **55.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1112; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: ada6d71a500f45f88a41439fcfb09f08
- **56.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1128; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: d0a70f76af76495c90e64d362bff273c
- **56.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1132; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 862462f03c084ec59107bf4b5bea7341
- **56.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1136; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 2e92662b412b491495dacefeb88d45b7
- **57.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1140; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: a7ac3e71d7da4c27984a8171a0025c66
- **57.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1148; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 71c71be76a324d37b2ead24bb919d3ed
- **57.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1152; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 8c6474cb27594a3ab761d4dc29ee5851
- **57.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1156; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 521844735a154ffbb0f0a0340c229058
- **58.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1164; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 60a6241ba96b461baea6e422cc3821d5
- **58.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1168; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: e888f7b31b3f4c8d91b4582b33684b3b
- **58.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1172; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: ab4e6e920ac0416d8b2dbd65d0ca7b20
- **58.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1176; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 5e2b865bce9d47b7b785f0cd109988ad
- **59.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1180; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 7a410e5fbd06405c8ebcd1d004872e08
- **59.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1184; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: baa022b422e4405c880d4310cb352e05
- **59.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1716, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1188; player_track_id="cpu-provisional:gga-1:blarglike:1716"; player_identity_confidence=0.0; entities=[]; refs: 9070109eb7bd48b780f7cfcd577e9647
- **79.07s | G4** Inputs released during interruption; refs: 51cc4741679b4aebac26496aad2bb41d

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `29.197s`; investigation duration this resume: `285.783s`; cumulative investigation duration: `285.783s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1385.352s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:long_inter_dispatch_gap | incomplete | incomplete | 84.876 | 200.0 |  |
| Unresolved | incomplete | incomplete | 56.708 | 200.0 |  |
| V889-04 | complete | complete | 73.383 | 200.0 |  |
| blarglike:visual_quality_not_assessed | incomplete | incomplete | 70.816 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


