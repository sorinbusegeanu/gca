# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.102-lumine2-cpu-success-banner-precedence", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 14.915831998223439, "source_observations_complete": true, "updates": 258}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cf5ba292d7414e0d938e08a5f6e2b813` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cfd3bb985f5d4c03ad5c7ed8cfad1a5f` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2ef29bfaeef0495baf3a4e97bdb8c1bd` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e50d74a1407a4ea6afdd9249c2d19469` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7e24d8cf00e1492f8e0762dcc17c99d4` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `53a46ed9798b462e8e4cb2ec73247743` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5c5d51fc4ddf46ecb2551a613395253e` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1aceb496f7304ea8ab7f752eb0e5c609` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0b4ea4d3abee4ec9b82f891d5042f4cb` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4dd7abfd1f7f4df68590a08c59b4ead6` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `03ce57242a004244a9f0c12e5574f072` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `94fe6ab4456b45179a9ebe927eeb91ee` at `3.4s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 12, "motion_identity_observations": 12, "physical_input_events": 267, "semantic_identity_observations": 0, "spatial_updates": 258}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e2d1544b5ce140869826362d68ae7f29` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `86273d9eec0d403caf28a9ebf04f77b0` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6f4e00096fc84854852d30bef13a1e82` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bee29750c51448df886b00e8784a8544` at `28.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cc9fd01fc3f546bc815296a7344c262c` at `28.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `43308b4fdba14a3c90a105fd0a785914` at `28.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a8d96343e1f4523a68487b555171850` at `40.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fafbd54082db4decada3f2143a54e381` at `40.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6a2fddbe42cc42858eb4790613950ee8` at `40.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ddc59ea6dee74ff38fcbff6f465da4b9` at `52.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `34cb6fcb17fd4ab8bca66e104c01e48b` at `53.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `44a8eae992094a34ad361b2d02749b3c` at `53.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-102-success-banner-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.101-lumine2-cpu-persistent-frontier-routing"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5106, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 69, "inference_events": {"count": 69, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8273063730157446, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00765742699149996, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 3, "samples": [6, 7, 8]}, "http_request_latency_s": 0.47801202500704676, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00506477800081484, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 10]}, "http_request_latency_s": 0.37497155598248355, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0065458549943286926, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.38293593999696895, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007200536987511441, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.4, "execution_history_indices": {"count": 3, "samples": [11, 14, 15]}, "http_request_latency_s": 1.176358764001634, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006892676989082247, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 15, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [11, 14, 15, 16]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:68", "observation_index": 16, "raw_output": "<|thought_start|>Once the game begins, the top of the screen shows nutrients, floor number, and score. The yellow passage in the center probably leads outside, which is what I want to leave through. I need to collect nutrients in these small rooms first, then leave from the yellow passage once I have gathered enough nutrients. To learn the exact location of the exit outside, I plan to first move counterclockwise and collect nutrients along the way, looking for the passage outside while searching", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [11, 14, 15]}, "request_observation_indices": {"count": 1, "samples": [16]}, "server_confirmed_execution_indices": {"count": 3, "samples": [11, 14, 15]}, "server_confirmed_observation_indices": {"count": 4, "samples": [11, 14, 15, 16]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 69, "owner_transitions": {"count": 9, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:264", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:292", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:512", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:540", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 11789403, "dropped": 0, "dropped_essential": 0, "events": 5044, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00224026499199681, "instrumentation_overhead_s": 0.6729905740066897, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 298, "saturation": 0, "serialization_s": 0.118336057261331, "total_instrumentation_overhead_s": 0.6729905740066897, "trace_bytes": 11789403, "trace_writer": {"bytes_written": 11789403, "dropped": 0, "dropped_essential": 0, "events": 5044, "flush_complete": true, "flush_duration_s": 0.00224026499199681, "instrumentation_overhead_s": 0.6729905740066897, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 298, "saturation": 0, "serialization_s": 0.118336057261331, "total_instrumentation_overhead_s": 0.6729905740066897, "trace_bytes": 11789403, "write_errors": 0, "writer_busy_s": 0.3032678365125321, "writer_terminated": true, "written": 5044}, "write_errors": 0, "writer_busy_s": 0.3032678365125321, "writer_terminated": true, "written": 5044}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.068234, "p95_s": 0.0765, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.07387556244302194, "p95_s": 0.10910262202378362, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.157885, "p95_s": 0.1962, "threshold_s": 2.0}`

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
Value: `{"actual_timeouts": 0, "completed_requests": 69, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 69, "successful_responses": 25, "valid_empty_actions": 44, "valid_empty_requests": 44}`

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
Value: `{"blarglike": {"decision_count": 296, "lifecycle_owner_samples": 296, "lifecycle_samples": 296, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 295, "completed_execution_ids": {"count": 295, "samples": ["00e8eb974e8947f89b095d52df75311b", "014d7ac5f7b4405ba418a3f48b177213", "01a81edb75504baca502602cc89a7803", "0237f78c352c4be5809dfe29654cfb1a", "028fd4ba0f574661a4fc036540f4066b"]}, "completed_programs": null, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 28, "samples": ["00e8eb974e8947f89b095d52df75311b", "087745ad95864fd084dd2e4219b010a1", "0c932f5d4cc64a4bb49a943084d44793", "0fd023367ef74436be68948b98ae4b9e", "2746b8baacb94d7e830d0e75da8a6039"]}, "cpu_opportunities": 268, "cpu_suppressed_by_lifecycle": 268, "dispatched_actions": 267, "effective_actions": 295, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 267, "samples": ["014d7ac5f7b4405ba418a3f48b177213", "01a81edb75504baca502602cc89a7803", "0237f78c352c4be5809dfe29654cfb1a", "028fd4ba0f574661a4fc036540f4066b", "03e8b2de6ae84cc4857acee2636be3f3"]}, "physical_inputs": 267, "selected_action_decisions": 296, "selected_decisions": 296, "selected_execution_ids": {"count": 296, "samples": ["00e8eb974e8947f89b095d52df75311b", "014d7ac5f7b4405ba418a3f48b177213", "01a81edb75504baca502602cc89a7803", "0237f78c352c4be5809dfe29654cfb1a", "028fd4ba0f574661a4fc036540f4066b"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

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
Value: `{"episodes": {"v10-2-102-success-banner-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 296 | 225.974 | 0.07387556244302194 / 0.10910262202378362 | 296 / 0 | 296 / 0 | 0 | 0 | 296 / 0 | 267 | 0.17561913009781796 / 0.19488386099692434 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 296 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 267}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 296 | 0.07387556244302194 / 0.10910262202378362 | 296 / 0 | 296 / 0 | 296 / 0 | 267 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 296 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/296 | 0.0% | no attributable action-effect or objective-progress evidence (296) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 147 | 0 / 0 | 135 | 135 | 0.0 | 0 |
| 60.0–78.59297473100014 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `3bc93913c8f449c1a73c42881c172765` |
| 1.2 | 0 | 0 | 0.0 | 0 | `c11e38fc6b55471ba2907cd9564af3db` |
| 2.2 | 0 | 0 | 0.0 | 0 | `fabb8f0bddde4b90ba7651e760542816` |
| 3.2 | 1 | 1 | 0.0 | 1 | `f2d60ae10055432daa610eb0be417eda` |
| 4.2 | 1 | 1 | 0.0 | 0 | `8f3b59e4616f43a09cd4b2fd052c1801` |
| 5.2 | 1 | 1 | 0.0 | 0 | `3f32573335ca4758ab7c7c5d334b821f` |
| 6.2 | 1 | 1 | 0.0 | 0 | `7f3acdd2486048c3b19fb02b2471d94c` |
| 7.2 | 1 | 1 | 0.0 | 0 | `28869170304f481d88da1483b8c4ffe2` |
| 8.2 | 1 | 1 | 0.0 | 0 | `65b1285d689a4ec3a2c0d3dde5ac7d73` |
| 9.2 | 1 | 1 | 0.0 | 0 | `5a2621bacb6e49a3ad57109fb3c0391a` |
| 10.2 | 1 | 1 | 0.0 | 0 | `96f0e1ec01894c9eafcb3ded4192ac15` |
| 11.2 | 1 | 1 | 0.0 | 0 | `2a9f21ee3457403cabb5ac7c8caaaf8d` |
| 12.2 | 1 | 1 | 0.0 | 0 | `394e7a8c01e74a1a843eaafdf8b95c7a` |
| 13.2 | 1 | 1 | 0.0 | 0 | `8ae7f482ccc64bf893e526c834fcd90d` |
| 14.2 | 0 | 1 | 0.0 | -1 | `1ecfa3740b664e2991c45a8c19ef989f` |
| 15.2 | 1 | 1 | 0.0 | 1 | `09e0b814ed6d48aaacf2eeb91a642715` |
| 16.2 | 1 | 1 | 0.0 | 0 | `25cd778cd6a442a9b4025c6fa8d34403` |
| 17.2 | 1 | 1 | 0.0 | 0 | `7ae16aa695f440a5af512bf5ef5e6cbb` |
| 18.2 | 1 | 1 | 0.0 | 0 | `af8de5db9fbe4bccb33245cade2153c1` |
| 19.2 | 1 | 1 | 0.0 | 0 | `c28e5db8dd654c34a458b5c73a82d711` |
| 20.2 | 1 | 1 | 0.0 | 0 | `f86a39c37af54ee8a368695d0a5b7309` |
| 21.2 | 1 | 1 | 0.0 | 0 | `a4dd4a7fcf4d4f849b3251b3748fbf52` |
| 22.2 | 1 | 1 | 0.0 | 0 | `1a91fa82d29e4ccea5be454f4d00d6ca` |
| 23.2 | 1 | 1 | 0.0 | 0 | `10221e34a1bb4fc095d111c25851f3dd` |
| 24.2 | 1 | 1 | 0.0 | 0 | `bf2d7c39df454e6a8dedc5e0fbfde983` |
| 25.2 | 1 | 1 | 0.0 | 0 | `4769fb60a8b143538b9a1eb4596a31a3` |
| 26.2 | 0 | 1 | 0.0 | -1 | `32db9fef273e4990a1bc094f3f61d7e6` |
| 27.2 | 1 | 1 | 0.0 | 1 | `50645abfb5384073910a9161813e104d` |
| 28.2 | 1 | 1 | 0.0 | 0 | `c1149d27a2a54dd2a8e28d7787808d1b` |
| 29.2 | 1 | 1 | 0.0 | 0 | `f8d500cfadb545f4a02e968fa8e76553` |
| 30.2 | 1 | 1 | 0.0 | 0 | `401c04c7769740d18fd25a12d974fb3a` |
| 31.4 | 1 | 1 | 0.0 | 0 | `e92ef9453e2c44d2887c755c52944a2c` |
| 32.4 | 1 | 1 | 0.0 | 0 | `51ffbf217d8041f98083fe6850d5ee5d` |
| 33.4 | 1 | 1 | 0.0 | 0 | `e8efafe607184548a895633aeaf9ecfb` |
| 34.4 | 1 | 1 | 0.0 | 0 | `08110f7ab80d4089a835c669f7335a1e` |
| 35.4 | 1 | 1 | 0.0 | 0 | `5d7aa85d97aa41d296268744d851e37b` |
| 36.4 | 1 | 1 | 0.0 | 0 | `0b8c4f5e4061427bb09702b248db66ed` |
| 37.4 | 1 | 1 | 0.0 | 0 | `a93409ef243042cb86cbf2d44afd2b05` |
| 38.4 | 0 | 1 | 0.0 | -1 | `6464317dc53f4a8ebefec178f338c5ba` |
| 39.4 | 0 | 1 | 0.0 | 0 | `1174df4dc385489e995b892422a7eb8f` |
| 40.4 | 1 | 1 | 0.0 | 1 | `b233f52d61ef4e33ab983b1f2773cd25` |
| 41.4 | 1 | 1 | 0.0 | 0 | `aaeb015ee0554f90870eab637ab0e265` |
| 42.4 | 1 | 1 | 0.0 | 0 | `9ab2a26a2afc4795abe131d52fdcd4c7` |
| 43.6 | 1 | 1 | 0.0 | 0 | `c6ac5748787c40ea880246b917d703be` |
| 44.6 | 1 | 1 | 0.0 | 0 | `5e1f62ed93e248f9ac7dfcec999fdc10` |
| 45.6 | 1 | 1 | 0.0 | 0 | `64ccbf39b02d4285ad9051783fa2da57` |
| 46.6 | 1 | 1 | 0.0 | 0 | `e288dbf3641241009ac1c701826a06a2` |
| 47.6 | 1 | 1 | 0.0 | 0 | `7166c9d045854e9a821293e7a425a5f2` |
| 48.6 | 1 | 1 | 0.0 | 0 | `28f1a61415a74c24aadc090a6e189d6a` |
| 49.6 | 1 | 1 | 0.0 | 0 | `270419c107e249128819d552f8839426` |
| 50.6 | 0 | 1 | 0.0 | -1 | `392b74b7f5a44b89ad162d8c8376bb2f` |
| 51.6 | 0 | 1 | 0.0 | 0 | `4fd962c7a9c94199b139f0a250b8c23e` |
| 52.6 | 1 | 1 | 0.0 | 1 | `0cee58797df84575bf32070e7b8fca23` |
| 53.6 | 1 | 1 | 0.0 | 0 | `53c06b53fbe144f48fd46b49448dbed4` |
| 54.6 | 1 | 1 | 0.0 | 0 | `effc578b7eaa4875ad4bf8ca6caae5ac` |
| 55.8 | 1 | 1 | 0.0 | 0 | `c6ac55464d504b0187dfd65fe60ab0ae` |
| 56.8 | 1 | 1 | 0.0 | 0 | `597b92c7e5934c88990a1790eb59d509` |
| 57.8 | 1 | 1 | 0.0 | 0 | `2ea54e3d305b49458fb3512f2292b06b` |
| 58.8 | 1 | 1 | 0.0 | 0 | `90d5ca02bcbc4d45bae796ab08982a2e` |
| 59.8 | 1 | 1 | 0.0 | 0 | `a1e4e545fbf14644b5a9bdb9ee74b1fa` |
| 60.0 | 1 | 1 | 0.0 | 0 | `4c0218681bf14713838bd43945f0020f` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=296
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
| blarglike | 263 | 5 | 4 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 27 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=27.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-102-success-banner-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 04857c14ada74b9f96d386cee384a83b
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 01fd8dd755954db493c2debb3f70d6d2
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df8d026a088441c3ac3f0fba9521012d
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: c116f62b68944e868d84110a88b900bb
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7043d4a3b2344429b4f587e8ee899627
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3c847e19aafe42eaa3f9a13a9c629594
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: e3f02d1c7b994ac8bb7e53aff4f97b98, 9a6fd96da9684f2aa530cc51f0dbf6c2, 305fd9cab2274f389abb90a7931a4cf9
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e3cee4ec8024274974ad661fa036010
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: 5c88adc2f9d34dcbb8b3285401266f9d
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.4s; refs: 6f20324ca21249bb9612ec92eb5b4f83, bc5cf43ca96249fba781411ff6e4af8f
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: cf5ba292d7414e0d938e08a5f6e2b813
- **1.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 42bfb0ec66b94ea8b7aef283ac1b17d0
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5763dd4786bb48189f7dc49f1ccf7ce1
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: cfd3bb985f5d4c03ad5c7ed8cfad1a5f
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: a29f367e56e34fadb45ac46b1e8a9069, dce5d3629aa948619107a36ed17c7e35
- **1.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.38; entities=[]; refs: 2ef29bfaeef0495baf3a4e97bdb8c1bd
- **1.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 3894734c467649d18700c344fbfaa8f9
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.32, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.32; entities=[]; refs: e50d74a1407a4ea6afdd9249c2d19469
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 6fc7fb67cc4e425f959637434a9cd659, 8228e54cab0649d98e2eb12392210f26
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.32, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.32; entities=[]; refs: 7e24d8cf00e1492f8e0762dcc17c99d4
- **2.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: bb004e64d8794096aa2aa408aaa69e57
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.51; entities=[]; refs: 53a46ed9798b462e8e4cb2ec73247743
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 13.0s; refs: 82639c82aec044868b797bbcb2d4e294, 671493878ffc4cb39dd309c5c239d3ed, c24a8a6f8d9f42c7b3329a69b34de598, +51 trace refs
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.51; entities=[]; refs: 5c5d51fc4ddf46ecb2551a613395253e
- **2.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 78c57fe03bff4ab985218869ddc3a8fb
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.51; entities=[]; refs: 1aceb496f7304ea8ab7f752eb0e5c609
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:83, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:83"; player_identity_confidence=0.53; entities=[]; refs: 0b4ea4d3abee4ec9b82f891d5042f4cb
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:83, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:83"; player_identity_confidence=0.53; entities=[]; refs: 4dd7abfd1f7f4df68590a08c59b4ead6
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.49, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.49; entities=[]; refs: 03ce57242a004244a9f0c12e5574f072
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.49, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.49; entities=[]; refs: 94fe6ab4456b45179a9ebe927eeb91ee
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.52, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.52; entities=[]; refs: 6e990f613c4e4a6796efa2b0add6aa7b
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.52; entities=[]; refs: a4bb7a0058de4afca5f7257a991220ad
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.52; entities=[]; refs: a48768c667e349f1b57d95648164721e
- **4.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 638fdcccb4534ca6b723754681a9ba3f
- **4.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:92; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6e2cf31f09c247c6939a2135b8ae7713
- **4.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:96; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: aa750b2f12f94815987128ac8b4a0f95
- **5.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f6e044c9d17540898feb32a7d94e3919
- **5.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 74892acc455c40fd991451b8d0dd944e
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7754a86291f9410ca29097453b736e82
- **5.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d8980a5aaefe42c383275ec61b79237b
- **6.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:124; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ea5eed6d166d4e18976433b934514104
- **6.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bbc0175167e44dc29e13ebd101ae253d
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a6f099b1fbf244f7a2fae33eb82a5c69
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 678fb7caea4044c5b2a994de48f217ba
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f5395f16c6c6403ea4083f59bfc3c014
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e77756ccacc5426c9d1156adc51f70fb
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0569f722af41487e9e7a9f4e2d84d7d1
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c3c063cbc21b419b859e36589f337ed5
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9cd22420d8d34445862a546776e20c66
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c812ef8786ca42aca4943d76f557ebf2
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c7b505184751458e9fa7ee2443020597
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a70caafba46c43daa9f2d642778b906c
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c790a597bb8f45939a02c99249b8b780
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 61c875749b8346eea012cbabc21c8822
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: db3e925a0b0b48958e4cc958acbee803
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9725467400ed451db686fa033e262829
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5cd1d6e1df434d319336ef413b7b3af5
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3ef8fbacfeea44afaea9bf1e591cd01b
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4a550df6bc584b1181c3dd2bd2780c31
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 509cc886833d4f3a93304e40144f2ace
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e718dacd50a243478419af78cd0385c1
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 09176882ec4145f4bd6ce85e58f8016b
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7320f6bd45e44b70889b577afb2a800b
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d96773e3951b4d4db12d4dc0c9ba40bc
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 75d9ba692a354a7b8b272ba991a628e0
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ee61881b64cd4111aa1d63a750bd2926
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 402ddc5e80234dd3acd16aa8654b4a95
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f11626f7430347ec8dc985044477a698
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7b964365c30e4f108bab4b699232101a
- **13.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:264; state="success"; refs: 7b8cd305eb914fb4ba343ff7a530f7d9
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:264; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: ca657ccb90464727a2f0dfab71521032
- **13.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: f481aa20e32f4e34827f641582e930cc
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 14.4s; refs: 00bbc435a07d433799eb56f9013d2410, 4a273914c29840e3864d44d961d6c3ba, ebd07b47b8634384b03c805f6053c656, +3 trace refs
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2a6e8bf4f2e421098c64ac281470ca0
- **14.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: b5cf1f404f8e496688f7a24c9f56b5c5
- **14.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:292; state="active"; refs: 84bba1d7afec449ea34d7992fa93ef65
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:292; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 15.6s; refs: d962e894da954bc5a3ceab568f8ea078, 31d9e8a3e63c4d24b8699f1b636a9fee, 7ef04f96cb5b45b39cf4500d48180d6a, +3 trace refs
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 44e5a8eee71c404a8cd87961648b9ce9
- **14.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0f672b2bd99343f9a76c5f414a6eaf46
- **14.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f0673a0de9524a588198ee98efa88f02
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:678, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:678"; player_identity_confidence=0.31; entities=[]; refs: 72cb3bd6797044229fa0a5503cacdd61
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:678, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:678"; player_identity_confidence=0.14; entities=[]; refs: 38570c4de14644feadc9b94e5e9e8068
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:667, identity=0.36, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:667"; player_identity_confidence=0.36; entities=[]; refs: 3d924d33d82b4184b0318cc2d295e900
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:667, identity=0.60, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:667"; player_identity_confidence=0.6; entities=[]; refs: e6a1710a2de144a29e0ed0c4220f4582
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:667, identity=0.82, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:667"; player_identity_confidence=0.82; entities=[]; refs: e2d1544b5ce140869826362d68ae7f29
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 16.2s; refs: 935498019f784de695a2939fe67dda8d, 731876f309e14eca8a0cd46e08f1075e, 147073fbf5b14097be500efce766373d
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:667, identity=0.81, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:667"; player_identity_confidence=0.81; entities=[]; refs: 86273d9eec0d403caf28a9ebf04f77b0
- **16.00s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: b3780918075d491690256747d103a908
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:667, identity=0.81, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:667"; player_identity_confidence=0.81; entities=[]; refs: 6f4e00096fc84854852d30bef13a1e82
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d05d349d066b4f8b8f8c484d1f928213
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:328; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 46 times through 25.4s; refs: 4c6c7e4d532e4f2a9c804509611556d7, 4cf2944f226645babd1da15fd27ce71c, cb6eef155fe24bfdb21d70de22fe029f, +43 trace refs
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 539a4ce58906421281fb86657becee64
- **16.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 85aa5e921050499d9faa3fb828cf1084
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6c32257005414506a210632f3936e80d
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 99917a47f9b64474a3258f66c90f3bdf
- **18.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:368; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d6d5f27666fa4f95b06836ae792f6833
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8ea87a225c5b4957aa30db54e35fe1dc
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b5a5497896e94b228df2e43fc342c552
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3a01c14e68ed4b6b966bf4aeee7c2508
- **20.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:404; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 77c3362711c54acaac18b0581281412c
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 48a2f0f15b3545a08c92ec14a77ac237
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e08ff17885df4026a109933d338031dd
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 15d672b839ac40a09e0875109619bd25
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d56234eff2474f85bebd02bbb8349bc1
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ea268befe52c4f6c8b6fb6a9105052f4
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3ed4574e8bd0407b93486054929ce4f3
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5f700246a01e4d2ab8d3c888f93296de
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 096dc1cc48d14c80bef1b8d28b661cc6
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4b2be30b1ec540cba0182e1053a7ade1
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 11423e3310384fbe85e8f7d72fcbc565
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7b5ee094b5ca4788a7d20e6d58b4ca1f
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: cb4d8ecebec24d4f82399a2874486417
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 789ff757b3d84d0f90abb4872c17b642
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 859d080c4e40485c9e3eb22b3b8cbfe9
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 214052ab714741dea59d6e191c302da1
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 21aa9048fafb4a4eb996816c16565738
- **25.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:512; state="success"; refs: f1e0aedc44db4bf4bb97eac75a221e7d
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 4e6cece9894e4948ac58cc763503f2a0
- **25.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: efa2fc1c1597418a88773e2cee5138a0
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:516; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 26.8s; refs: de342911e94548f09c88af48a1fde715, 2320aaa0679f4c7facf99b1e26278189, d3b431586202462a994564b180a3d045, +3 trace refs
- **26.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 480debef11244aeab9ab6916d0aaaf4c
- **26.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:536; state="uncertain"; refs: 670b56ce663a4f7da50545a4dc773c46
- **27.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:540; state="active"; refs: 2f065cc40e3f47d7b923b0b41cbd73fb
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 28.0s; refs: e6fcb9b1916649b9937bf888b03f0c93, 7408bd5aef2947bd97cc0d3ea14ff7bf, 73cf287aa6054ac3a3e475843093d276, +3 trace refs
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 02bbd4d6206b4e3294f3bde58a018434
- **27.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6d88a65cd16f49dc8ea22c255a3a0205
- **27.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b98b93a523e14b87b4d904c2298a0069
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=7; refs: 8d11b591d76f4112b3f82d2c83f214f5
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: fc9fa0d4523047d4855c97a4dab8ca81
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1252, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:1252"; player_identity_confidence=0.38; entities=[]; refs: ba59407e8a0946f28f4edef5225bac07
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1252, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:1252"; player_identity_confidence=0.0; entities=[]; refs: 32b39543ebec4dd39a0b3de0c367e29e
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1269, identity=0.80, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:1269"; player_identity_confidence=0.8; entities=[]; refs: bee29750c51448df886b00e8784a8544
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:564; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 28.6s; refs: bb3e4757441b4978b02cf0f2ca8c34a4, 27b7218099964ed4bb2526199975c134, 21b31d12bba14d049b11a80912fa7f8f
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1269, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:1269"; player_identity_confidence=0.79; entities=[]; refs: cc9fd01fc3f546bc815296a7344c262c
- **28.40s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: ce9104bf9f704b62b9ca91ca54b31995
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1269, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:1269"; player_identity_confidence=0.79; entities=[]; refs: 43308b4fdba14a3c90a105fd0a785914
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 19730a66e91541bfb7662f0d1fe27e70
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:576; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 45 times through 37.8s; refs: 2a6b264a094a4887b4e6a4c2d7f3348b, 49fd208906d549a3aecc2296f05c2be1, 1ef53cc7d19c4dffb5a469632766e20e, +42 trace refs
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 22d7eaad5e944419bff8f42c3fa187dd
- **29.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 507e488db9054bfca7a07d7a361e4c45
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 228888f7bcf74fe68750e587847e0f84
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ba78bdd4ca5540b4b4d748406fce059d
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 796c3fb4c4ae471b8459d4398f60c9ab
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8668f2c922324d4ebad5fc623b277611
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3c2da5e0bf684693b2d42946953c64ec
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8ffb117bd8bd4b7996f126da08e9a77e
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8ce8514f63794fd5aab595855e4a9daa
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0d03f5e506a447fea20be1415e0b986e
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 19c99d0b17614fd1b29ff5a40ea936dc
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 12120a80e76a47c3b9e42085e5d36ae6
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6cc6cdf9342c4fc6b2420035f49f4fec
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 875f43e7e5dd44a6a0a05c1763e032a9
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 932bd70214bd46ab9b3234230766b1f8
- **38.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:760; state="success"; refs: 70f5a92e78664c89bb99232753b4e9c6
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 6398b2b7a7d84d179f85ee677687e3ec
- **38.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 6f35b84a951d46b8b9609e640646dbc2
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 39.2s; refs: 05412477c98b40de91911b50a29d3d40, f5d9b6d71e6b42bbae372b3cb0b33052, 9748649d37434099aca49cef5fbb5a1a, +3 trace refs
- **38.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 55372cc9a0f944bcbe15962c3bae5081
- **39.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:784; state="uncertain"; refs: 3e6c3d3050d24b92a8740c573246fa80
- **39.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:788; state="active"; refs: f7942a519d3c449397563217ef5b04ed
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:788; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 40.4s; refs: 51330295997e44108814820be2aacb02, a4959bd29f434d5b908307a38b867ed1, de62dbf23de5493ca49363531db0a8ee, +3 trace refs
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f4c808406f1141369cd49616399ea55e
- **39.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 74d2abcba46a46ab997b468d7e5495bc
- **39.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: deff9d3b460d4b5c9ea3aafc61298e7f
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=7; refs: b38ff873fb794a6f9259cf2e3ba1db15
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 810eb939894e4b23bfb31ba2299d352f
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1828, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:1828"; player_identity_confidence=0.38; entities=[]; refs: 874c2c3bb2ef4bf28d0b7627ebc997c4
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1828, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:1828"; player_identity_confidence=0.0; entities=[]; refs: 0465b780dbc5436093c71edb486b24f6
- **40.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1845, identity=0.80, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:808; player_track_id="cpu-provisional:gga-1:blarglike:1845"; player_identity_confidence=0.8; entities=[]; refs: 8a8d96343e1f4523a68487b555171850
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:812; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 41.0s; refs: 3579c2ef83a142b7bcc7e6f77f822fec, a3e150b5122849eda9e0e5caa931dbd0, f94d02e167814320bf28a1627bc4854f
- **40.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1845, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:812; player_track_id="cpu-provisional:gga-1:blarglike:1845"; player_identity_confidence=0.79; entities=[]; refs: fafbd54082db4decada3f2143a54e381
- **40.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: bf43bcead2f640729d12839e3353d781
- **40.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1845, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:816; player_track_id="cpu-provisional:gga-1:blarglike:1845"; player_identity_confidence=0.79; entities=[]; refs: 6a2fddbe42cc42858eb4790613950ee8
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c830d0676dcb4e40b7f1a6fcf73fc940
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:824; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 45 times through 50.2s; refs: d22d6ad808114bb2832699859044ee16, 2d04aa5545a6497f819b6d29594f7324, 5458011522a94f3785b42b3005b3644e, +42 trace refs
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7d60c3a847194f2f8ddc4b9abf21c4bd
- **41.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6f9683bb2c124383b1b910b577fb122a
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 46ca086650774e3cba264e719a9e488d
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2a23cea8375c4920ab69bb8fc45d2a6f
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d2075fd65eef4dbc9962d29f062587cd
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ee66410f36524c4ebff3a34827bdb377
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: db92c4dca66543e7b2f46fb535489950
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9e61854e9aa94503a39e2769b11a763b
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 79a0bf42d6724a8f8bbd59a6e3058779
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 95b2262f673f4a09ab48001f02146508
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: db628a7a5da546ebae6e1d85242fa7c7
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b41de81e7d184c4780f2e007f96aa7dd
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ff533ab38b964e668871498d8456a681
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5f5f5e98c6844001b2be2374820e0713
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4f99721b7e2442258f3e70bebbb3571e
- **50.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:1008; state="success"; refs: a80d73688f6f4ea4bebb210ab6b8b912
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 4892854931234e3b82622a1be5be7bb4
- **50.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 3b9272f35e3f49cba648f63cea0002d7
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 51.6s; refs: 6954e68d9eec4bab9daa524fe51594c9, ea0245da1aee41c4a59629bf465285b8, a906c4d29b314118a8c791b55a585476, +3 trace refs
- **50.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 618d8cfbc3dc488588bff1309bf5d808
- **51.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1032; state="uncertain"; refs: fc0862cd4a624d65b6d1cbda770d419c
- **51.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1036; state="active"; refs: 9d37acbbb56e43918319a98dfd2412b1
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1036; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 52.8s; refs: 580d0c7906f441c389c6d973accc915c, 4d1620506af742f68208a761dd000686, b4f8ea28cfdb433c908b978dba62e1cc, +3 trace refs
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4007420c60004e358cde4e3be3ca8f7c
- **52.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 48a393fdf07643d5833b806c5199fe38
- **52.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 218e9620a6ea4fe6b96492cd60a2aca9
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=7; refs: aa1e41ad083648d28c4089f4d5cddb61
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1716e48f3c8c4cdb907b5fd618f0ae4c
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2405, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:2405"; player_identity_confidence=0.38; entities=[]; refs: efc286bf2b5b4ec18519be4f78bbcad0
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2405, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:2405"; player_identity_confidence=0.0; entities=[]; refs: d4ef8f4b3b9842b8bc1dc3976aeefef2
- **52.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2422, identity=0.80, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1056; player_track_id="cpu-provisional:gga-1:blarglike:2422"; player_identity_confidence=0.8; entities=[]; refs: ddc59ea6dee74ff38fcbff6f465da4b9
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1060; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 53.4s; refs: 16af6f53f81c432ba7fa8688383fdbb7, 0096cb8464c640f3be8e82d3ec354b51, cf6e3a52a77f409396959b73fa9e20c8
- **53.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2422, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1060; player_track_id="cpu-provisional:gga-1:blarglike:2422"; player_identity_confidence=0.79; entities=[]; refs: 34cb6fcb17fd4ab8bca66e104c01e48b
- **53.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: ea3a006872334399b44dc23a71e811d7
- **53.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2422, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1064; player_track_id="cpu-provisional:gga-1:blarglike:2422"; player_identity_confidence=0.79; entities=[]; refs: 44a8eae992094a34ad361b2d02749b3c
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2ebc9ec649b840dcbae76a5ac8915113
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1072; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 31 times through 59.8s; refs: ec751e1bcf994a3b94ecdbfd92579686, e4a6ac6f7bec47968090203594b4e44e, 1eab926f4a584d57bd9addbee66185e7, +28 trace refs
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 175285bbad534294a6a1711da5234dea
- **53.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a7ed068c274c42489983b0d902992421
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6d14afa79b044e8ab8200715fc379449
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f238218262054e65bc4ceac2bbfb93d6
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c92092dd0d7943efb925c979fc64fd4a
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 146f022634df47b9a95a14b172d312a5
- **57.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1144; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9cf5c4cbdc6248b5bfcfe7463291908b
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 208d25271a964386894d4a483276f285
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2d50cd8dc1d747ad9d7d262a3820c658
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1a4db0da4e614236a1a17ee0a4347544
- **78.59s | G4** Inputs released during interruption; refs: 6b34048f930644d4b830202a8ffdc650

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `33.54s`; investigation duration this resume: `60.547s`; cumulative investigation duration: `60.548s`; per-issue limit: `30s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `55.856s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:player_identity_unresolved | timed_out | timed_out | 30.274 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |
| blarglike:visual_quality_not_assessed | timed_out | timed_out | 30.274 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |

Codex reported 2 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


