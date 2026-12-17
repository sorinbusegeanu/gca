# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.90-lumine2-cpu-rare-hue-proposals", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 14.891936996718869, "source_observations_complete": true, "updates": 201}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e1321e02d60d4dc08f3c0124c249b5cc` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed47978a884d4fa881a12300c314a509` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c53222e2be414480b7516a09d4530b5d` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e96a6de112634f57951fadb46f9a7b17` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `44e1f9450e1649f6b7f7fbf761ce86a8` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `97c567448db04fd090c0c8f43e69fbf9` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0e3a9ea29df34fc2b64d8a32e02cd3f4` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c582dabfc61c4820908b0eb6c40b750c` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `59e71f142f3a48508a37216d8ccdf744` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8041e474e48147edbb0a7736d5253afe` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4ceec5eea416498ca92d60195fac8fcf` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `56f915bddf5a49e2b8c71fbb3121a6b2` at `3.4s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 150, "motion_identity_observations": 150, "physical_input_events": 204, "semantic_identity_observations": 0, "spatial_updates": 201}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `44e1f9450e1649f6b7f7fbf761ce86a8` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e076e3e2e035411a97e96e16c889dfa0` at `4.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d60c135841a24a1b82b5beb6a2bba9dc` at `4.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7eb32c9720374b1cbcf9586b73590467` at `4.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `31f606cd3ab8445c96335e65a0fb65fe` at `4.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `57f8fddd50df44a7be5f02be97135e4c` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2c314996bafb4f3e98c34d823250f88f` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aef00bb7e35a47a6ac99b66d7b74958b` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e7135a0e3b5f489caa6f092fded038f7` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `26ae9ad1901845bdb447bf0f4b70de1c` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `58d7698b98d74b4d8c877db464f79c82` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3ebc42e227ea4f3098dcf4198a30a5d8` at `7.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-90-rare-hue-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.88-lumine2-cpu-spatial-feedback"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4235, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 53, "inference_events": {"count": 53, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8290668449772056, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009112873987760395, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 3, "samples": [6, 7, 8]}, "http_request_latency_s": 0.47839501398266293, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004524126008618623, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 10]}, "http_request_latency_s": 0.3781790689972695, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005689264013199136, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.3816617190022953, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005178385006729513, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [11, 14]}, "http_request_latency_s": 0.38862983597209677, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0054826159903313965, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [11, 14]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 53, "owner_transitions": {"count": 7, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:308", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:416", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:688", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:796", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 9267336, "dropped": 0, "dropped_essential": 0, "events": 4174, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0003681110101751983, "instrumentation_overhead_s": 0.535760227125138, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 193, "saturation": 0, "serialization_s": 0.10418188074254431, "total_instrumentation_overhead_s": 0.535760227125138, "trace_bytes": 9267336, "trace_writer": {"bytes_written": 9267336, "dropped": 0, "dropped_essential": 0, "events": 4174, "flush_complete": true, "flush_duration_s": 0.0003681110101751983, "instrumentation_overhead_s": 0.535760227125138, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 193, "saturation": 0, "serialization_s": 0.10418188074254431, "total_instrumentation_overhead_s": 0.535760227125138, "trace_bytes": 9267336, "write_errors": 0, "writer_busy_s": 0.2897299757460132, "writer_terminated": true, "written": 4174}, "write_errors": 0, "writer_busy_s": 0.2897299757460132, "writer_terminated": true, "written": 4174}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 291, "mean_s": 0.067297, "p95_s": 0.0755, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 291, "mean_s": 0.0729920097082274, "p95_s": 0.10752163498545997, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 291, "mean_s": 0.155766, "p95_s": 0.1969, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 5, "trace_errors": 5}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `911a1348567d410c92cdc526412b27dd` at `20.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a170c5274604e698e39e74d171930ea` at `24.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3ec9863e68034d27839b138c7b9938b5` at `39.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2a37df72cfa449239040768442c66387` at `43.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5711007a07fe4619904c44540eea921e` at `58.8s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 52, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 53, "successful_responses": 22, "valid_empty_actions": 30, "valid_empty_requests": 30}`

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
Value: `{"blarglike": {"decision_count": 291, "lifecycle_owner_samples": 291, "lifecycle_samples": 291, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 285, "delta": 281, "effective_actions": 566, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}, {"effective_actions": 566, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 286}]}, "blarglike": {"completed_actions": 285, "completed_execution_ids": {"count": 285, "samples": ["00d020d1047f402f877983754542c691", "00fec48966744ab287a36630894cd571", "02e9ef395b9c481ca50c7becc28459b8", "03661d7a8505463284202d602e50326b", "0410c119cd0b403296cd3082872b5bde"]}, "completed_programs": 5, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 87, "samples": ["00d020d1047f402f877983754542c691", "00fec48966744ab287a36630894cd571", "02e9ef395b9c481ca50c7becc28459b8", "03661d7a8505463284202d602e50326b", "085cd09d58e14be9b374a7ec533ded4e"]}, "cpu_opportunities": 194, "cpu_suppressed_by_lifecycle": 194, "dispatched_actions": 198, "effective_actions": 566, "effective_minus_traced_completed": 281, "physical_execution_ids": {"count": 198, "samples": ["0410c119cd0b403296cd3082872b5bde", "04470da000214f9c88de7d78e34b4866", "04b16dcf41244b028ad03472e39ca89b", "06946d307d854518884a16ddb9d012b3", "072fdfb9956b4b68acafe80fe58b002b"]}, "physical_inputs": 204, "selected_action_decisions": 286, "selected_decisions": 291, "selected_execution_ids": {"count": 286, "samples": ["00d020d1047f402f877983754542c691", "00fec48966744ab287a36630894cd571", "02e9ef395b9c481ca50c7becc28459b8", "03661d7a8505463284202d602e50326b", "0410c119cd0b403296cd3082872b5bde"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 5, "started": 5}, "terminal_executions": 5}`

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
Value: `{"blarglike": {"fraction": 0.21140939597315422, "lifecycle_s": 59.599999999999994, "observed_s": 12.59999999999999}}`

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
Value: `{"episodes": {"v10-2-90-rare-hue-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 291 | 220.882 | 0.0729920097082274 / 0.10752163498545997 | 286 / 0 | 286 / 0 | 0 | 0 | 286 / 0 | 193 | 0.18171033893960378 / 0.19627483299700543 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 286 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 193}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 291 | 0.0729920097082274 / 0.10752163498545997 | 286 / 0 | 286 / 0 | 286 / 0 | 193 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 286 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/286 | 0.0% | no attributable action-effect or objective-progress evidence (286) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 145 | 0 / 0 | 113 | 102 | 1.0 | 0 |
| 30.0–60.0 | 146 | 0 / 0 | 91 | 91 | 0.0 | 0 |
| 60.0–79.04678139000316 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `8c0df5454a12439b9cb3f29043d27e20` |
| 1.2 | 0 | 0 | 0.0 | 0 | `69ab418de31d454584b567cb0ba7b736` |
| 2.2 | 0 | 0 | 0.0 | 0 | `571037a828f746bd8429a3482a096f93` |
| 3.2 | 1 | 1 | 0.0 | 1 | `67b9e01b856e49dcb9cf52c6e9da8579` |
| 4.2 | 1 | 1 | 0.0 | 0 | `491d3a2e4553474394a540130022a74d` |
| 5.2 | 1 | 1 | 0.0 | 0 | `c6bfb5159b3e485b80673e1b7269ca81` |
| 6.2 | 1 | 1 | 0.0 | 0 | `6d7ae61ca4904fb99aad2490784afe93` |
| 7.2 | 1 | 1 | 0.0 | 0 | `5cad101200334603b8da416109495585` |
| 8.2 | 1 | 1 | 0.0 | 0 | `e940fbc7f3d74a25ae43fe25de64f33a` |
| 9.2 | 1 | 1 | 0.0 | 0 | `379f4827b06e4ef29abb3b694c031325` |
| 10.2 | 1 | 1 | 0.0 | 0 | `7ca55131e8a5441e90e41e13655505da` |
| 11.2 | 1 | 1 | 0.0 | 0 | `980f0c887d814a439b4dc2189f35c0e3` |
| 12.2 | 1 | 1 | 0.0 | 0 | `c5cff295f5984e538226b67330e2a765` |
| 13.2 | 1 | 1 | 0.0 | 0 | `4be981c087494271a95ed86dd04fb908` |
| 14.2 | 1 | 1 | 0.0 | 0 | `492785330f054299bdc5df77a6d1dd45` |
| 15.2 | 1 | 1 | 0.0 | 0 | `4341e84ef5d8484880924d06cd451afe` |
| 16.2 | 0 | 1 | 0.0 | -1 | `e6019585f6094656a1588fa8625c2a5c` |
| 17.2 | 0 | 1 | 0.0 | 0 | `6123772c4f4849b6985dfc37c66889f7` |
| 18.2 | 0 | 1 | 0.0 | 0 | `ffd5303ecd474e298a1770afa3acaa4a` |
| 19.2 | 0 | 1 | 0.0 | 0 | `19305623362446238674eb690ef6d5e8` |
| 20.2 | 0 | 1 | 0.0 | 0 | `2a69fd555ffd4341b522269a57628bab` |
| 21.4 | 1 | 1 | 0.0 | 1 | `39641816bd4649cc9c445f371b9d3239` |
| 22.4 | 1 | 1 | 0.0 | 0 | `6e49bac01ee84d38b6d72fedf614ecd2` |
| 23.4 | 1 | 1 | 0.0 | 0 | `7a7deeb3ea20482cbcd748a67a4c9277` |
| 24.4 | 1 | 1 | 0.0 | 0 | `88228c73dfa24cedb02f66158fdfc7bf` |
| 25.6 | 1 | 1 | 0.0 | 0 | `aca3319972a741d4b8cb7ca5b0a25187` |
| 26.8 | 1 | 1 | 0.0 | 0 | `48ac306f019b45398fce6a13f0b1126a` |
| 27.8 | 1 | 1 | 0.0 | 0 | `d80d46c17c4c44d79f2d1dcae8376c0d` |
| 28.8 | 1 | 1 | 0.0 | 0 | `b4f268317fe04e7d8e2ec02705f727bc` |
| 30.0 | 1 | 1 | 0.0 | 0 | `dcc8e4c63d7043a59d8d8ff4bd57c43c` |
| 31.0 | 1 | 1 | 0.0 | 0 | `967f12a816514cc0acb60e141431028f` |
| 32.0 | 1 | 1 | 0.0 | 0 | `f4c02e792c1d4821a81b7611a1bfa5ed` |
| 33.0 | 1 | 1 | 0.0 | 0 | `3f0342842f0a4f049bd44bb1aff67ed0` |
| 34.0 | 1 | 1 | 0.0 | 0 | `a661f9d60bb14ebb9132ab307fe4cf02` |
| 35.0 | 0 | 1 | 0.0 | -1 | `155d6d8610de4769ac0dad26b98af69f` |
| 36.0 | 0 | 1 | 0.0 | 0 | `27d95656673b4f7fbd0cf640e9ab01d9` |
| 37.0 | 0 | 1 | 0.0 | 0 | `145ffd8137b5449e9740d8223a10d903` |
| 38.0 | 0 | 1 | 0.0 | 0 | `06348ba31c7544c6bc3ed9b2b528feb6` |
| 39.0 | 0 | 1 | 0.0 | 0 | `5d553e3b21c0442cae54d5ad4dc7e85f` |
| 40.2 | 0 | 1 | 0.0 | 0 | `c4753417e5e849258d6cca8468dd1456` |
| 41.2 | 1 | 1 | 0.0 | 1 | `8c3998903b9d421fa265772727ab15c5` |
| 42.2 | 1 | 1 | 0.0 | 0 | `e5bbfd8393794333ab0311a72c2bf5b7` |
| 43.2 | 1 | 1 | 0.0 | 0 | `743d9b0a25b14118bc6dbddad9b0d131` |
| 44.4 | 1 | 1 | 0.0 | 0 | `2e96c228f6974bb09a5b1d39e5510759` |
| 45.4 | 1 | 1 | 0.0 | 0 | `2850587116464d448d4c1df7e976cc13` |
| 46.6 | 1 | 1 | 0.0 | 0 | `1c955144ac5f454bb565d678275db17e` |
| 47.6 | 1 | 1 | 0.0 | 0 | `6cf383b0287d499cbf23bca38858509e` |
| 48.6 | 1 | 1 | 0.0 | 0 | `5caf428ab0c4409db8af40e0efcd1c3c` |
| 49.6 | 1 | 1 | 0.0 | 0 | `439162c4ee9e4dd79b6b25ccb230da9b` |
| 50.6 | 1 | 1 | 0.0 | 0 | `4b5713862da34c0984cf8faf88437e8b` |
| 51.6 | 1 | 1 | 0.0 | 0 | `340c686900e9421681c89a132cf80144` |
| 52.6 | 1 | 1 | 0.0 | 0 | `50ed429821e34a179585a2774ade41ca` |
| 53.6 | 0 | 1 | 0.0 | -1 | `a354b1329a1c4d63abfbe299700fc814` |
| 54.6 | 0 | 1 | 0.0 | 0 | `8f7fa0b89ac044d9bc09f0af88e52624` |
| 55.6 | 0 | 1 | 0.0 | 0 | `6ba1aad10ccd4b9088d5615f8ee3a22e` |
| 56.6 | 0 | 1 | 0.0 | 0 | `e68910372e2a441baaaf3df432d0da2b` |
| 57.6 | 0 | 1 | 0.0 | 0 | `0e0afbe931204260b89fa5e9143655ca` |
| 58.6 | 0 | 1 | 0.0 | 0 | `b0dd565d48114349b7c38fbf16654a44` |
| 59.8 | 1 | 1 | 0.0 | 1 | `d9019dfdc6dd4500b31b5e4db2fbe4d9` |
| 60.0 | 1 | 1 | 0.0 | 0 | `a6d5de48d02744d5914227e1462a9d89` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=286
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
| blarglike | 205 | 5 | 63 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 35 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=35.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-90-rare-hue-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 65ed66ddb7bf4bcfb66a4a884703cbe2
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 3721e714bc9b4ce3a52162703b90f1d4
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1663b76ccc8444d48e96089ae3c28234
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 90b1685b6b2941e9a1d3c7809192ccf7
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4bbd021dc36a4553a7b9469ceedbdd3d
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 573e2b342d9f43869d9e7ba1ec7609e1
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 8491e638149342ff8ba11276338b1a19, 16d2bdceaabf4e90a51a31b3f1847865, 8d5b4b1c29d44e129e15fa9589194788
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d9513813fbd456da7299eb2cfb9d3fc
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: 075fee84b16a4a0bbc6ec436a9b2e94a
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 6.4s; refs: 523a4d557a934c6cb8afc3a50b6fbe31, 3cd9ff8d3a374396b74eb67a533f3a02, e1b61fa9add54634a10ae66e4f16f3d2, +24 trace refs
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e1321e02d60d4dc08f3c0124c249b5cc
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5908d7f84e5d46db83a7e4acb5ac1ee5
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ed47978a884d4fa881a12300c314a509
- **1.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.38; entities=[]; refs: c53222e2be414480b7516a09d4530b5d
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:45, identity=0.45, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:45"; player_identity_confidence=0.45; entities=[]; refs: e96a6de112634f57951fadb46f9a7b17
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:83, identity=0.68, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:83"; player_identity_confidence=0.68; entities=[]; refs: 44e1f9450e1649f6b7f7fbf761ce86a8
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:83, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:83"; player_identity_confidence=0.51; entities=[]; refs: 97c567448db04fd090c0c8f43e69fbf9
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:83, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:83"; player_identity_confidence=0.51; entities=[]; refs: 0e3a9ea29df34fc2b64d8a32e02cd3f4
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.58, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.58; entities=[]; refs: c582dabfc61c4820908b0eb6c40b750c
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.33, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.33; entities=[]; refs: 59e71f142f3a48508a37216d8ccdf744
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.59, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.59; entities=[]; refs: 8041e474e48147edbb0a7736d5253afe
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.59, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.59; entities=[]; refs: 4ceec5eea416498ca92d60195fac8fcf
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.37, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.37; entities=[]; refs: 56f915bddf5a49e2b8c71fbb3121a6b2
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.37, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.37; entities=[]; refs: 9d9de8f3d3de4329827e978bf3dd7653
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.37, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.37; entities=[]; refs: 91d92f659251448d85be6dc3f5214549
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:142, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:142"; player_identity_confidence=0.64; entities=[]; refs: e076e3e2e035411a97e96e16c889dfa0
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.48; entities=[]; refs: 1055ad6ad710488f92e9d934d42084e8
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:234, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:234"; player_identity_confidence=0.48; entities=[]; refs: 4d0d04de7cb1455493bc42e7169b362e
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:243, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:243"; player_identity_confidence=0.48; entities=[]; refs: 393bef2a4674475e8e7e31a956d62890
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 57f8fddd50df44a7be5f02be97135e4c
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 2c314996bafb4f3e98c34d823250f88f
- **6.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:285, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:124; player_track_id="cpu-provisional:gga-1:blarglike:285"; player_identity_confidence=0.48; entities=[]; refs: 3390a4e1a91e49d0927ed6567f80669e
- **6.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:296, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_track_id="cpu-provisional:gga-1:blarglike:296"; player_identity_confidence=0.48; entities=[]; refs: 11b74c5a51294179aa691f7854724cc6
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: b657f7e290c64d0989b6ae015f3bd4dd
- **6.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:305, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:132; player_track_id="cpu-provisional:gga-1:blarglike:305"; player_identity_confidence=0.48; entities=[]; refs: 700dfc9c151b4286bc42856fc9bd79b6
- **6.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": [], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_inde; refs: f5089afb75a8456f940f8c8f5a5be26d
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f03efb093b6f4ddc8e16896d4802eaec
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 26988a924bc34831ab76c0562542e51d
- **6.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:317, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:136; player_track_id="cpu-provisional:gga-1:blarglike:317"; player_identity_confidence=0.48; entities=[]; refs: f659e9c2b34b4c33a2e0940fec8dc835
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef180522ceed414aa9fbf9879b7d75a8
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:140; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9376a59e104f4035ad49d5342697a222
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 26ae9ad1901845bdb447bf0f4b70de1c
- **7.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 74b76d928a2442459dcdd0c4f0098659
- **7.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d0378b42352d416d9e267601539049b6
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 70ce71f5f4a6430c882b33e1db2c1665
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 58d7698b98d74b4d8c877db464f79c82
- **7.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["down"], "mouse_endpoint": [800, 500], "release_at_end": false, "slic; refs: 0151a217b2274d31b62df283e84c22ac
- **7.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bba545275da94b3eb12298cf2d0c23f9
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34c044217ad6459e9731fabe63c8f3e1
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 3ebc42e227ea4f3098dcf4198a30a5d8
- **7.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7978812a8ab439dbabd65664a171375
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:152; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 9.6s; refs: 4bd4b1c5b8b34ff18ed2b8790e13e8f2, de19b659378a401b84c9e1dc9426dd9f, 00f68e625e464f329460234efcb96012, +8 trace refs
- **7.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: bd1c206087c14bbeb43d2cb72e317a4f
- **7.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 80914ef1ceb84f78ab8ac37eddd24b13
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:360, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:360"; player_identity_confidence=0.48; entities=[]; refs: 9a7a29a4efe24fdc8e156c03c160e61c
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:372, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:372"; player_identity_confidence=0.48; entities=[]; refs: ee4c74a704874494a5af3b79c3982d88
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:381, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:381"; player_identity_confidence=0.48; entities=[]; refs: 118e756519f941ca843eff24002688a2
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 3f81dc6b14904f42a342c02d1aca3636
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 1f55b514c924422b9c76554d00a46496
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 56f04805ce2e4b9eb02b7bb622cb2342
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: eea3c7a1d82d4893b7a7e9e05f1b202c
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:422, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:422"; player_identity_confidence=0.48; entities=[]; refs: e2ba54dff8c446599b2f2728fa5878c5
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:435, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:435"; player_identity_confidence=0.48; entities=[]; refs: bb0acf6fbf044095b29cc270ac79ec11
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:444, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:444"; player_identity_confidence=0.48; entities=[]; refs: 433e29f629c748a38091c1fe375130bd
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: bbcab8bc0c65418287570f08b076ca78
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:453, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:453"; player_identity_confidence=0.48; entities=[]; refs: dd06b8ad5bed4a69ba10a88c72cd5fa7
- **10.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["down"], "mouse_endpoint": [800, 500], "release_at_end": false, "slic; refs: 931a1ae019d143958dd50a9241c4fcf4
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7b83a0f97b84de29656bc8d571621a9
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 508156d642384865bf585ca4631d8efb
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: d687f394fb7646f0a19069808ed4394c
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a3b8245d7044b7981205508880eca9b
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:204; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9d0ac0d4d0da46f7873b8e634639d8ee
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 2fc26efcd673447e9a9786ff61727138
- **10.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 3f1b3a94ba2d4d978fe42cf9d5103bc1
- **10.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a6e32f3518714ab09845e5533b51b4aa
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: e71f798d04f44959af0630544f500c54
- **10.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": [], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_inde; refs: 30da563af4f447b9b7cf9e2ee3619205
- **10.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90e91a23ba8c4150bcd19e37a74e5b69
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b334017924b4fb59f740a47e1fa0142
- **10.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 534a28da261a4cf6992625ff6811dc8c
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:216; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 11.4s; refs: 2b4cf4a6b6ba4235ad42f5224c8ba8a8, a71bda1468b34b45b7a8bf455340642c, 878324c9370d492885c040f396da2b0b, +1 trace refs
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:490, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:490"; player_identity_confidence=0.48; entities=[]; refs: 37802ea1a5ec4f6c99c839941bd4572f
- **11.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ab28f11f96c54d908a8d5eef1c74940e
- **11.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 73848aece54b4855ab769d44b2ae3d21
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:499, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:499"; player_identity_confidence=0.48; entities=[]; refs: bffeb2107783455ebfca3a1e7242d348
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:508, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:508"; player_identity_confidence=0.48; entities=[]; refs: 3d9ee13a84f542508c54d55998f5b044
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: e8d04fecd87942778cc90613374f83fc
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0b918af075e4ac68b9f81f37448bc86
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 9d4dd9d2e1904783b9fabba47b1f5867
- **11.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": [], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_inde; refs: 8b28989142ec419ea884ae2cae655c07
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db876c62f2bf40559861b71d1183b69c
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5096c7f7651f4c518eee84e5a17c9d4a
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8539d608d934e1ea03b451c90f9db07
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:240; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 17 times through 15.2s; refs: 2e28a9825a544e7fada9b7a6c96bb55c, a934cb17fc6148f5a56e87a513f16413, 084c6b57598246a580ad0406fa625d8a, +14 trace refs
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 271551571f064e9495568cc8fed3da76
- **12.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d013a1520dc245b3acbe4db9857d23c8
- **12.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 656d2836f1044259818f7e4efb918ba4
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:556, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:556"; player_identity_confidence=0.48; entities=[]; refs: 3ad686085ab14c8f91d16b93c92849da
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:567, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:567"; player_identity_confidence=0.48; entities=[]; refs: 94b820f64c944ca19b6f3a072204eafb
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:576, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:576"; player_identity_confidence=0.48; entities=[]; refs: 2b0558a8c32341f391aee863062c83dd
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:586, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:586"; player_identity_confidence=0.48; entities=[]; refs: 4b0794549b9c4dff9b532bc5366d9213
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: b7a9929a66804d289da64d361bf7ab1d
- **13.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:264; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 54f41bce0ff446c6ba534c526e6446ea
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:567, identity=0.45, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:567"; player_identity_confidence=0.45; entities=[]; refs: 10d63feb310f44018eedaff958b67165
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: a62b27e744954e68b648e349927214cb
- **13.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:276; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 3b6d42cdd59c497382ba792f9d82d238
- **14.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.71, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:280; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.71; entities=[]; refs: ea4b24d7f0464fd7892e80b55416b49b
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:225, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:225"; player_identity_confidence=0.64; entities=[]; refs: 51f6d35a93f04fbca98a5d7557270acc
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:664, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:664"; player_identity_confidence=0.64; entities=[]; refs: 83e3999df2054611900cf5764aa5e807
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:674, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:674"; player_identity_confidence=0.64; entities=[]; refs: a66211f786b249ecb9b51f65bdb4f53d
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:685, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:685"; player_identity_confidence=0.64; entities=[]; refs: e0517bc0c4684d16abda3f1ce70aa77f
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:696, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:696"; player_identity_confidence=0.64; entities=[]; refs: ef437f6acba045638cefadf315724177
- **15.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:308; state="success"; refs: a6a3ea976bf24cad8baa050c6d83f2b9
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: cb46d1c5ed4d4aeab981d070a3d458f9
- **15.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 22f6180b512c4135b20a3c7511e76b3a
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 20.6s; refs: b259f3a2a34f4b908c508c1b092ff762, 68eb1f8cb35048deae5101d941d8dc07, 8ef8509f3a354e9c9e290fa9a005e17a, +23 trace refs
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31b635890e3345c099cda3141012bde7
- **16.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:332; state="uncertain"; refs: d3852b5dc734475285fa8ee02cac237c
- **20.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:416; state="active"; refs: 211181d58de24f599b2e814d158048f0
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:416; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 53b85e40458a41d89044ade2fbd821a3
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: cd977efda21a439fa02638ce9b74de82
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:424; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 24.2s; refs: 86563b823118488b8193f5f13581ce41, c52471ae172143c4b7ccd8b7a9c1e160, 46d24ce3aa6a4f6a8b6e719827438891, +13 trace refs
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1fca0b0bbb744c34bd77b766a7bdc6e9
- **21.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 435cbde1ff1c48fa913c9ad7859576fd
- **21.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: caf80f8cdf9341d1890148cef2f6ea70
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9a7194356d1d4103a5bf620baaf15065
- **22.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1026, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:440; player_track_id="cpu-provisional:gga-1:blarglike:1026"; player_identity_confidence=0.5; entities=[]; refs: 28f0ec410893458ab90974c278010be6
- **22.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1026, identity=0.83, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:444; player_track_id="cpu-provisional:gga-1:blarglike:1026"; player_identity_confidence=0.83; entities=[]; refs: bd82de7989f94b5d81d34eada7050af1
- **22.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1026, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:448; player_track_id="cpu-provisional:gga-1:blarglike:1026"; player_identity_confidence=0.88; entities=[]; refs: 115e2f4434a745d4a11c1e8dba339553
- **22.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:452; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.88; entities=[]; refs: ab5ef04675bc48b5ad78d166fba5ea1d
- **22.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1081, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:456; player_track_id="cpu-provisional:gga-1:blarglike:1081"; player_identity_confidence=0.88; entities=[]; refs: d75b444ff2144e92975c0303fc26a726
- **23.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:460; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: a8e4f320574641a29c12b6e48fcf5574
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: af0e8211a82f423b88520abdd964a6c5
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1119, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:1119"; player_identity_confidence=0.88; entities=[]; refs: ebb7507b85a44771a4cb69028a2b4568
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1128, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:1128"; player_identity_confidence=0.88; entities=[]; refs: 71a6f55460d647b4b151cf41975f8b6b
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1137, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:1137"; player_identity_confidence=0.88; entities=[]; refs: 322ce2fc7e42478c82a7bed974e8d5b4
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:488; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: a67e68e106d84258b82f37066fa85700
- **24.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1146, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:488; player_track_id="cpu-provisional:gga-1:blarglike:1146"; player_identity_confidence=0.88; entities=[]; refs: 76cfe25c2f1f485e85b1f09aeffe53cc
- **24.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d274c599c29b46afaa61faab1bc1b641
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:496; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 46 times through 34.2s; refs: aa985ec644764f6788d01c0fae5f4668, aa807a9fe4fb4e9a8795361a50144e6c, 2b210682e1a74354b3ab27e085c0cac1, +43 trace refs
- **24.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:496; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 4d251c91dd6e48af8894367c65553526
- **25.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 31ee1979e01f47c69137dfd78337b62e
- **25.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:500; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 7571a05a0a494f28a133fba5c2266795
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 7a69839467eb4b4f94515b5f9ed0d709
- **25.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1185, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:508; player_track_id="cpu-provisional:gga-1:blarglike:1185"; player_identity_confidence=0.88; entities=[]; refs: 7cad032b7f2c4d5d98f34fca402c1abf
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1194, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:1194"; player_identity_confidence=0.88; entities=[]; refs: be55179827ce4f9c912ac36d9b3b7d7a
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1205, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:1205"; player_identity_confidence=0.88; entities=[]; refs: 04e09685b5f74b96aeed8196e5a71820
- **26.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:520; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: f11d44a3083546248d5a898f5d9dbe3c
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 023dcfdc7c0c49488d9c36f5471506e2
- **26.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:528; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 68e97fe71527444f8b11011e98aab0ae
- **26.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1243, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:536; player_track_id="cpu-provisional:gga-1:blarglike:1243"; player_identity_confidence=0.88; entities=[]; refs: 68a8fde877644311a3efc7994d428551
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1252, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:1252"; player_identity_confidence=0.88; entities=[]; refs: ccaa537ea72a462f8b08aa95291735b2
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1261, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:1261"; player_identity_confidence=0.88; entities=[]; refs: 39525b91167b4ba69843bcbc23af5ea4
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1272, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:1272"; player_identity_confidence=0.88; entities=[]; refs: 0f71746c57584d398bf85d033ecf9f11
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: c874b498c24c480a917a7afe2b05bfc2
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: e4fc1c501d47438b9ec9517a9e5e4437
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: a368d6bc71204109a02adf5adc96ecfd
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1312, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:1312"; player_identity_confidence=0.88; entities=[]; refs: 6a324e58e4864d47abfb0979de00876e
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1322, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:1322"; player_identity_confidence=0.88; entities=[]; refs: 76855d86914e4b38bc4b955439d0eb6b
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1335, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:1335"; player_identity_confidence=0.88; entities=[]; refs: 37e95187ce064d3981b041746ddcaad5
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 2a8583212a9f4c33b9c8e0cb028324b5
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 5d345f5b26b646099e8374f58e07d0c6
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1365, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:1365"; player_identity_confidence=0.88; entities=[]; refs: 88dd415f07f34cd1bcf37eea85861b78
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1374, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:1374"; player_identity_confidence=0.88; entities=[]; refs: 5ae18c8514564163aab3f7347c9e6340
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1383, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:1383"; player_identity_confidence=0.88; entities=[]; refs: 614ccbe2010643a6a707f15a4232dd3c
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1392, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:1392"; player_identity_confidence=0.88; entities=[]; refs: d90aa03af8374d23bb705bf4bd790b36
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: fb26922bce8a4615b85b8b3eb7b32cf0
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 06a1be3d65d244e1afc7eb71b0a76837
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 23b25efeacef430a8ac55d5835d87bb2
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1440, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:1440"; player_identity_confidence=0.88; entities=[]; refs: 5cc3ae767ecf45beb7c67342ed1cdb12
- **31.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1449, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:632; player_track_id="cpu-provisional:gga-1:blarglike:1449"; player_identity_confidence=0.88; entities=[]; refs: 5f1ffdbf69414b758abc50e70463eee6
- **31.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1459, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:636; player_track_id="cpu-provisional:gga-1:blarglike:1459"; player_identity_confidence=0.88; entities=[]; refs: dc486894f74c47599c9603d52530418e
- **32.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:640; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 985a7bdb10c64103ae0f24d1f09531e7
- **32.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:644; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 6d403a771d8043b6ad42823f005461ac
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1440, identity=0.87, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:1440"; player_identity_confidence=0.87; entities=[]; refs: e9f46063f20f4ee18306e727351c50eb
- **32.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:652; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 75a3076135fa4a6aaabd19d1c7b315af
- **32.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:656; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 652a1df7a84c46edb68e47a13cf38cc5
- **33.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.91, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:660; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.91; entities=[]; refs: ed6977f6b3714e83ad787f3b86ce3a4e
- **33.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1072, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:664; player_track_id="cpu-provisional:gga-1:blarglike:1072"; player_identity_confidence=0.9; entities=[]; refs: 66f82d4774564459bb66ae230c42c5a7
- **33.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1537, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:668; player_track_id="cpu-provisional:gga-1:blarglike:1537"; player_identity_confidence=0.9; entities=[]; refs: 601aa97de24f4a02a9ae2fc2c0ea0990
- **33.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1547, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:672; player_track_id="cpu-provisional:gga-1:blarglike:1547"; player_identity_confidence=0.9; entities=[]; refs: ec41c58becc14bd6946bc917a00f7b5d
- **33.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1558, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:676; player_track_id="cpu-provisional:gga-1:blarglike:1558"; player_identity_confidence=0.9; entities=[]; refs: e0735843935f4af98d7708853313dc69
- **34.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1569, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:680; player_track_id="cpu-provisional:gga-1:blarglike:1569"; player_identity_confidence=0.9; entities=[]; refs: 06a83dc3e5c54f48a46a488450bb48e2
- **34.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:688; state="success"; refs: 7da60af0bc6f411180c11945fa5a18bc
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:688; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: ff469d67d2aa4819b57835a4c0901caf
- **34.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 667790378d764921ad73a4a72768ddd1
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:692; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 39.6s; refs: 5e36f26bb1d041be91a77324cf1fbbcc, 883a19a0a0ba4cbea4b876aa0d8bbc89, ac154606e7a249e39f594e6f7ac7eadb, +23 trace refs
- **34.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e647cede0a41470dbba6a93f4c512b9a
- **35.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:712; state="uncertain"; refs: 500d5022de5a4ac99a167291058f545c
- **39.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:796; state="active"; refs: 43b28517dfb9414eb65ad20bde132343
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: ef846149fe4541978067302ad59d4162
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 14b17ae8795645e1805f8c68d10ee62b
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:804; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 43.2s; refs: 63558978d549441baccf36bfc6f7c6ae, 2270713a34604b47978cf541dea380e3, e8dc8f40338748cd88f66ce5cd906900, +13 trace refs
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8c87c93d05e34e87ae11fc46aa78c57a
- **40.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 6a0fdd912ecc45c38f48f1fde583b95c
- **40.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d050cd2c8b8847028c6e8e3427c655df
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e746d13907ad45b2914f4293f9280e7d
- **41.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1900, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:820; player_track_id="cpu-provisional:gga-1:blarglike:1900"; player_identity_confidence=0.5; entities=[]; refs: 01294cf0120b4f85ae648555775f3b73
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1900, identity=0.83, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:1900"; player_identity_confidence=0.83; entities=[]; refs: 47c06523eb284095bf87612ba935374b
- **41.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1900, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:828; player_track_id="cpu-provisional:gga-1:blarglike:1900"; player_identity_confidence=0.88; entities=[]; refs: 5d705a17734f40b4ad845ada3d7087ac
- **41.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:832; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.88; entities=[]; refs: ed70edfe74024ede9e6d7ef765e7314a
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1955, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:1955"; player_identity_confidence=0.88; entities=[]; refs: 59d0247af9114a1db86c8da1e0bc4af6
- **42.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:840; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 3421b96f63a648d48ca46214af19f841
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 14b887bbe3574e3fb31cb20522576aab
- **42.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1993, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:856; player_track_id="cpu-provisional:gga-1:blarglike:1993"; player_identity_confidence=0.88; entities=[]; refs: 0fb63a3270d0494e803cf28d805d06f2
- **43.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2002, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:860; player_track_id="cpu-provisional:gga-1:blarglike:2002"; player_identity_confidence=0.88; entities=[]; refs: c988a27605a24610bac9d0483a603216
- **43.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2011, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:864; player_track_id="cpu-provisional:gga-1:blarglike:2011"; player_identity_confidence=0.88; entities=[]; refs: ac81adc235d34ea68ceb5621ccd637b4
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:868; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 39f44419b373477baa940395753b0eac
- **43.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2020, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:868; player_track_id="cpu-provisional:gga-1:blarglike:2020"; player_identity_confidence=0.88; entities=[]; refs: 284028f61b7945f5b26bf59f4af39e1d
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e9074822b3b485c850518f3fbf16e4d
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 47 times through 53.2s; refs: ead416a8dbbd496f8cf4152c35647f20, 27d5bf8f371348b6b3c59fa8a6e78e3c, de99040e7eb54593b3d6ff93169265d9, +44 trace refs
- **43.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:876; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 41d996724e2a4a2e827c0d56c34a5ab4
- **44.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c6c90523eec14c7eb6e20cd96c4e84d9
- **44.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:880; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 4a027cbce3d04f8c9da2730c9d4bc1fa
- **44.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:884; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: db75fe21239f4b3c88cbddb302e0df5c
- **44.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2059, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:888; player_track_id="cpu-provisional:gga-1:blarglike:2059"; player_identity_confidence=0.88; entities=[]; refs: f0169b7b1e224bc382f1000ca92f9bbc
- **44.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2068, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:892; player_track_id="cpu-provisional:gga-1:blarglike:2068"; player_identity_confidence=0.88; entities=[]; refs: b441930c2b5a4592a0e4350f2af2d2ac
- **44.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2079, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:896; player_track_id="cpu-provisional:gga-1:blarglike:2079"; player_identity_confidence=0.88; entities=[]; refs: f375b9d9b3f641ca85465c6585fd5676
- **45.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:900; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 3112b552006b497caba52a5418998e79
- **45.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:904; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: efd3e45bd9db45dfb944ba9e150034eb
- **45.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:908; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 5a7ac65b01144d76b0dacabbac8728ce
- **45.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:912; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 0388c51672e04ab7a297cc519341088d
- **46.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2124, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:920; player_track_id="cpu-provisional:gga-1:blarglike:2124"; player_identity_confidence=0.88; entities=[]; refs: 184cc4be74b14eb6b83895a04549ccc7
- **46.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2133, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:924; player_track_id="cpu-provisional:gga-1:blarglike:2133"; player_identity_confidence=0.88; entities=[]; refs: b2ec334a39f2401791ab2c621b16a324
- **46.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2144, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:928; player_track_id="cpu-provisional:gga-1:blarglike:2144"; player_identity_confidence=0.88; entities=[]; refs: 22fdcac4ced745fca1956aeb10eb5273
- **46.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:932; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: feea200a2ed040bfa8829125a1b7f1fc
- **46.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:936; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 4eba40a8736f453e8548d40e0fefe67c
- **47.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:944; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 363ca804ae444a5781c0204813046012
- **47.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2184, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:948; player_track_id="cpu-provisional:gga-1:blarglike:2184"; player_identity_confidence=0.88; entities=[]; refs: 737cbfc7d8b345aea668ae25f8168e73
- **47.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2194, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:952; player_track_id="cpu-provisional:gga-1:blarglike:2194"; player_identity_confidence=0.88; entities=[]; refs: 34f55afcbd654870bdfe638f74cc4f91
- **47.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2207, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:956; player_track_id="cpu-provisional:gga-1:blarglike:2207"; player_identity_confidence=0.88; entities=[]; refs: f7b36183f6db47658331b7868043dda0
- **48.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:960; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: b489c455ae7449ecac82259f4d24898f
- **48.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:964; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: c2916f49f8984272bf2f28cfbff6e1ab
- **48.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2244, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:976; player_track_id="cpu-provisional:gga-1:blarglike:2244"; player_identity_confidence=0.88; entities=[]; refs: b35509e742be44c6a89b286c773bc318
- **49.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2253, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:980; player_track_id="cpu-provisional:gga-1:blarglike:2253"; player_identity_confidence=0.88; entities=[]; refs: 3e65b87b83ae4dabb83d73005e5e7312
- **49.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2262, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:984; player_track_id="cpu-provisional:gga-1:blarglike:2262"; player_identity_confidence=0.88; entities=[]; refs: caa7b9db9b8648fdace95f324c01548c
- **49.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2271, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:988; player_track_id="cpu-provisional:gga-1:blarglike:2271"; player_identity_confidence=0.88; entities=[]; refs: c494743e73d94289848eb3f9a892ba89
- **49.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:992; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 4c83cf90fb8c4ddf8e4d9f0c8088ab0b
- **49.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:996; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: cbbafff10824488395689c20ee1c77e7
- **50.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1000; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: aa0b0d8ac90243f3830bb7f9fc08169f
- **50.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1004; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: ca01c8192a864bae8b05cc0e5c754fe9
- **50.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2320, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1008; player_track_id="cpu-provisional:gga-1:blarglike:2320"; player_identity_confidence=0.88; entities=[]; refs: ad9f5076c50742aa9f8cb832579b5563
- **50.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2330, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1012; player_track_id="cpu-provisional:gga-1:blarglike:2330"; player_identity_confidence=0.88; entities=[]; refs: 9914abc8d2bb4d3e997e2403519b4ec2
- **50.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2339, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1016; player_track_id="cpu-provisional:gga-1:blarglike:2339"; player_identity_confidence=0.88; entities=[]; refs: a6b6c8d6cf664381b13366e8220df456
- **51.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2320, identity=0.84, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1020; player_track_id="cpu-provisional:gga-1:blarglike:2320"; player_identity_confidence=0.84; entities=[]; refs: bb90d6111e144c88897637d8ff1d936b
- **51.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1024; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.88; entities=[]; refs: a2b93b444e42488f9cc5bd5f00d0dc30
- **51.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1028; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.88; entities=[]; refs: bce5434c065640baafb8c6ce70c939ef
- **51.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1032; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.9; entities=[]; refs: 0424af7d80c24da6a94356b3387e86a7
- **51.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2339, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1036; player_track_id="cpu-provisional:gga-1:blarglike:2339"; player_identity_confidence=0.88; entities=[]; refs: bd7825a7477640b2b016ac093b2f1edb
- **52.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2399, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1040; player_track_id="cpu-provisional:gga-1:blarglike:2399"; player_identity_confidence=0.88; entities=[]; refs: b38e8ec3e4fc4ab1b84930c81d3ad8a5
- **52.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2409, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1044; player_track_id="cpu-provisional:gga-1:blarglike:2409"; player_identity_confidence=0.88; entities=[]; refs: 0390f3fe39d84397ac736027d505b332
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2420, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:2420"; player_identity_confidence=0.88; entities=[]; refs: 07d0de6af0fa4385877f6b17e23bbafc
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2431, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:2431"; player_identity_confidence=0.88; entities=[]; refs: dac14e6a38a949f8b816c4331be18e03
- **52.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2442, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1056; player_track_id="cpu-provisional:gga-1:blarglike:2442"; player_identity_confidence=0.88; entities=[]; refs: 9e63198ba0074086a9b71df71e3f32d0
- **53.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2453, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1060; player_track_id="cpu-provisional:gga-1:blarglike:2453"; player_identity_confidence=0.88; entities=[]; refs: dc30a9bd8ace46e7bd920b499a28b0f5
- **53.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:1068; state="success"; refs: e8459fe51af54bc1be4076dd2ab79c83
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1068; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b784d171862642bc990070fe6b6e39c1
- **53.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4c9b540ddbc6434e87949a93a86c6f88
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1072; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 58.6s; refs: c4f87c74364d4994b148e512ace69c42, 27bd5814fa144066a00f19a2460fb0d0, 74e288f7727545a6b205af94c0dd0350, +23 trace refs
- **53.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ebbc187bb1c745769e89458be5240680
- **54.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1092; state="uncertain"; refs: 3a298a0ea9614886b5d9300acf6d59d7
- **58.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1176; state="active"; refs: 01f55e5f3daf4b92b39d139a97c61fb9
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1176; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: b7c96731ccd44c36a6f2cc5767504aa4
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: df083a3839574d9281f98277707f9269
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1184; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 59.8s; refs: 0af86fd0043741a3a8567893f320e648, 0b073383b9b3456cac7a13c892ef2b94, a7d9078a27894aed833c97667ca65afe, +1 trace refs
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c5bac0e238c64df1b77d419ec4b3dc16
- **59.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 97692739229c4492aa605d27e4505001
- **59.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8a496ce1ab5543d2aa72448c1b6f496a
- **79.05s | G4** Inputs released during interruption; refs: ec2b10f6678c41c0bed36183a9fc5ff9

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `36.083s`; investigation duration this resume: `309.861s`; cumulative investigation duration: `309.861s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1369.596s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:player_identity_unresolved | incomplete | incomplete | 59.829 | 200.0 |  |
| blarglike:long_inter_dispatch_gap | complete | complete | 87.796 | 200.0 |  |
| R05-decision-timeouts | incomplete | incomplete | 68.416 | 200.0 |  |
| R12-action-accounting | complete | complete | 93.82 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


