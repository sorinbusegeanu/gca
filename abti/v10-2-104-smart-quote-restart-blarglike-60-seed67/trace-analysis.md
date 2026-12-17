# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.104-lumine2-cpu-smart-quote-restart-dispatch", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 13.716646993998438, "source_observations_complete": true, "updates": 216}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e7180afd1ad149feac35385d90895ee7` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `032631a6587f4a159cc3e84c157de7af` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e5673ea739274950a550889a698611bd` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `db8afe798d6c41b4a2ee83039c918336` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `db00a40f8ac9414e9a8fd1249f0daef3` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f57dd90410534694b5628b19ae5aa029` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4ddd054ea43e41a7941dfc04c9c7a33c` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f70635896710448580714d365e700257` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3545787580f04bb6bf270f8c4670023a` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `140fdb3d3bbc4cf78daf27d2207c2a3f` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1e2fd629f81547f4a6f8fe4e7638b98b` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9a938e07313847809d327dd53a097899` at `3.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 38, "motion_identity_observations": 38, "physical_input_events": 221, "semantic_identity_observations": 0, "spatial_updates": 216}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3545787580f04bb6bf270f8c4670023a` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `140fdb3d3bbc4cf78daf27d2207c2a3f` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1e2fd629f81547f4a6f8fe4e7638b98b` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9a938e07313847809d327dd53a097899` at `3.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8caeaf25a8454188afc4acc8e7092931` at `4.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a258ecf863724bfca071a0efc10ba597` at `5.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5347b9c6da2b4027b8d25b300c5a5685` at `5.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `520b69de618247ceafdd0f37a0604f9b` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9b321a4a1d684e5fbc7bff9aae91d79e` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e46664b8df3f4d01b8bf712875093651` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dd322ac56bc14677a3090340e7a86e9f` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c63c77ca98b34b2a8771b611f918d109` at `6.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-104-smart-quote-restart-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.003329633740288568, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.003329633740288568, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.103-lumine2-cpu-clear-visual-association"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4838, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 53, "inference_events": {"count": 53, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8212453649903182, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009021901991218328, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>-10 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 2, "samples": [6, 7]}, "http_request_latency_s": 0.3794763109763153, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0038441490032710135, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 7, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 8, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [6, 7]}, "request_observation_indices": {"count": 1, "samples": [8]}, "server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 9]}, "http_request_latency_s": 0.37483880200306885, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0050763830076903105, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 9, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 10, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 9]}, "request_observation_indices": {"count": 1, "samples": [10]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [8, 11]}, "http_request_latency_s": 0.3790384290041402, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006273831008002162, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 11, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 12, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [8, 11]}, "request_observation_indices": {"count": 1, "samples": [12]}, "server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [10, 13]}, "http_request_latency_s": 0.3837903619860299, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006094795011449605, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 14, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [10, 13]}, "request_observation_indices": {"count": 1, "samples": [14]}, "server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 53, "owner_transitions": {"count": 6, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:312", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:420", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:736", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:832", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 10720431, "dropped": 0, "dropped_essential": 0, "events": 4778, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0019375979900360107, "instrumentation_overhead_s": 0.5719360342482105, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 289, "saturation": 0, "serialization_s": 0.1123643523606006, "total_instrumentation_overhead_s": 0.5719360342482105, "trace_bytes": 10720431, "trace_writer": {"bytes_written": 10720431, "dropped": 0, "dropped_essential": 0, "events": 4778, "flush_complete": true, "flush_duration_s": 0.0019375979900360107, "instrumentation_overhead_s": 0.5719360342482105, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 289, "saturation": 0, "serialization_s": 0.1123643523606006, "total_instrumentation_overhead_s": 0.5719360342482105, "trace_bytes": 10720431, "write_errors": 0, "writer_busy_s": 0.30117258382961154, "writer_terminated": true, "written": 4778}, "write_errors": 0, "writer_busy_s": 0.30117258382961154, "writer_terminated": true, "written": 4778}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 288, "mean_s": 0.068286, "p95_s": 0.0771, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 288, "mean_s": 0.07314521716671152, "p95_s": 0.10936861200025305, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 288, "mean_s": 0.157453, "p95_s": 0.196, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 3, "trace_errors": 3}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0bb4d5216bab43a4a7e2d7a397df2aa0` at `21.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `78ee6f1b4cdc4031afed2e82ef6c80a5` at `24.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1ff7b1a765f84d1689ed4798b45b501b` at `41.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 53, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 53, "successful_responses": 29, "valid_empty_actions": 24, "valid_empty_requests": 24}`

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
Value: `{"blarglike": {"decision_count": 288, "lifecycle_owner_samples": 288, "lifecycle_samples": 288, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 283, "completed_execution_ids": {"count": 283, "samples": ["00bbdf0d8cde4b97a89a63b18c14532d", "0296ea05ebba43f78210cbc5114d8d59", "032da2f922ef4048a648c83eabf7ca5b", "0447cfe21ac14de2a36cd36ecda5026a", "05680a5b0e904d40b7a8fe64a7590cf0"]}, "completed_programs": 4, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 67, "samples": ["00bbdf0d8cde4b97a89a63b18c14532d", "071b17f018e842759f5c795b1ebe9a5e", "07cafe021fc641e6a3837c056116ab7c", "0a281d57efee448992b2d2098a9f93dc", "0a510d4c23ef4643ba99b0c257ecd6f4"]}, "cpu_opportunities": 212, "cpu_suppressed_by_lifecycle": 212, "dispatched_actions": 216, "effective_actions": 283, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 216, "samples": ["0296ea05ebba43f78210cbc5114d8d59", "032da2f922ef4048a648c83eabf7ca5b", "0447cfe21ac14de2a36cd36ecda5026a", "05680a5b0e904d40b7a8fe64a7590cf0", "066e600ba0d84056b0d5ee983a65a126"]}, "physical_inputs": 221, "selected_action_decisions": 284, "selected_decisions": 288, "selected_execution_ids": {"count": 284, "samples": ["00bbdf0d8cde4b97a89a63b18c14532d", "0296ea05ebba43f78210cbc5114d8d59", "032da2f922ef4048a648c83eabf7ca5b", "0447cfe21ac14de2a36cd36ecda5026a", "05680a5b0e904d40b7a8fe64a7590cf0"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 4, "started": 4}, "terminal_executions": 4}`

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
Value: `{"blarglike": {"fraction": 0.15100671140939592, "lifecycle_s": 59.599999999999994, "observed_s": 8.999999999999996}}`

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
Value: `{"episodes": {"v10-2-104-smart-quote-restart-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 288 | 218.46 | 0.07314521716671152 / 0.10936861200025305 | 284 / 0 | 284 / 0 | 0 | 0 | 284 / 0 | 212 | 0.18653625977842822 / 0.2591956879768986 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 284 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 212}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 288 | 0.07314521716671152 / 0.10936861200025305 | 284 / 0 | 284 / 0 | 284 / 0 | 212 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 284 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/284 | 0.0% | no attributable action-effect or objective-progress evidence (284) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 143 | 0 / 0 | 111 | 102 | 4.0 | 0 |
| 30.0–60.0 | 145 | 0 / 0 | 110 | 110 | -4.0 | 0 |
| 60.0–79.09897774801357 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `6a005872e78946348a14e2776d17aff5` |
| 1.2 | 0 | 0 | 0.0 | 0 | `cbf577d20e6b47ba898b998cf9ea5009` |
| 2.4 | 1 | 1 | 0.0 | 1 | `6b9a0985219f4f70897676a3670279da` |
| 3.4 | 1 | 1 | 0.0 | 0 | `af8f6083b69544b696fbcb71a49a0277` |
| 4.4 | 1 | 1 | 0.0 | 0 | `b1c8d5f5f3b44c5f96fd1db023e4273e` |
| 5.4 | 1 | 1 | 0.0 | 0 | `77f4604aac06406e9cce8dea7f912019` |
| 6.4 | 1 | 1 | 0.0 | 0 | `a9af592475a54f04a2a80cb3325f5b0b` |
| 7.4 | 1 | 1 | 0.0 | 0 | `b43dd1556ea64fd58a8d00c2571f90c2` |
| 8.4 | 1 | 1 | 0.0 | 0 | `2926292ee18340a2abfa8f638a52abe1` |
| 9.6 | 2 | 2 | 0.0011098779134295228 | 1 | `aa08fbb43be641fe89a2425ab1d16e9c` |
| 10.6 | 2 | 2 | 0.0011098779134295228 | 0 | `538bc108964a47a5b51ea4ea0ac4b3ab` |
| 11.6 | 2 | 2 | 0.0011098779134295228 | 0 | `bcb8a645be5d46da8757903609a7362d` |
| 12.6 | 2 | 2 | 0.0011098779134295228 | 0 | `8253916dee0945efb7cede4e64f5d34d` |
| 13.6 | 2 | 2 | 0.0011098779134295228 | 0 | `7796832379ee431784e24c68c6af35dc` |
| 14.6 | 2 | 2 | 0.0011098779134295228 | 0 | `95a3d986050e469baf5c15a669973414` |
| 15.6 | 2 | 2 | 0.0011098779134295228 | 0 | `1c896cab158248dd8f68a52377e617aa` |
| 16.6 | 0 | 2 | 0.0011098779134295228 | -2 | `3f2d065c04654623971163e402984cf5` |
| 17.6 | 0 | 2 | 0.0011098779134295228 | 0 | `401818713b084788a3379a44cb5dc60f` |
| 18.6 | 0 | 2 | 0.0011098779134295228 | 0 | `e6075f116e234fb6a28ad112ec20d8a7` |
| 19.6 | 0 | 2 | 0.0011098779134295228 | 0 | `db3f0ad99be54891937271902f561911` |
| 20.6 | 0 | 2 | 0.0011098779134295228 | 0 | `a1fd4a90cb7146fdae518756f15a1b9b` |
| 21.8 | 1 | 2 | 0.0011098779134295228 | 1 | `81b9a09c39cf4f1e8883f604bd724985` |
| 22.8 | 1 | 2 | 0.0011098779134295228 | 0 | `ee49f6e32eff4e9c9dc1084d6c0b3206` |
| 23.8 | 2 | 2 | 0.0011098779134295228 | 1 | `d7e115f1d868425e92dd488e008f8b60` |
| 25.0 | 2 | 2 | 0.0011098779134295228 | 0 | `bd0bde14566149af81870c3cc3da1cc0` |
| 26.0 | 4 | 4 | 0.003329633740288568 | 2 | `0c9ce8defdc245159946bba07c780293` |
| 27.0 | 4 | 4 | 0.003329633740288568 | 0 | `61343ee8f8d0484f87cc83f22e2b219b` |
| 28.2 | 4 | 4 | 0.003329633740288568 | 0 | `37ef4fe74c6849be9a3457b42e100fc2` |
| 29.4 | 4 | 4 | 0.003329633740288568 | 0 | `25d10b53a7bf4162aa3c922a20d4700b` |
| 30.4 | 4 | 4 | 0.003329633740288568 | 0 | `c468c238de274382ac920a6de47055f6` |
| 31.6 | 4 | 4 | 0.003329633740288568 | 0 | `f6d95de9992a4234af8a158e19918c82` |
| 32.6 | 4 | 4 | 0.003329633740288568 | 0 | `2074a0fa5c8544bea029e26186f90dc5` |
| 33.6 | 4 | 4 | 0.003329633740288568 | 0 | `1342acee666744ccbf691f238f5dacac` |
| 34.6 | 4 | 4 | 0.003329633740288568 | 0 | `4be243f667534d938b02f40117896931` |
| 35.6 | 4 | 4 | 0.003329633740288568 | 0 | `30a22ebeabe546a9a1aa906ef5134715` |
| 36.6 | 4 | 4 | 0.003329633740288568 | 0 | `7cf06d546e274877ad92bda7c6cd403f` |
| 37.6 | 0 | 4 | 0.003329633740288568 | -4 | `ffb998e09c5e4f3bb17e5bd071e5e176` |
| 38.6 | 0 | 4 | 0.003329633740288568 | 0 | `126dbde9eab04e7e9cab742ad007edd1` |
| 39.6 | 0 | 4 | 0.003329633740288568 | 0 | `93a5c6fa631d4a47b064e5bcf249d71d` |
| 40.6 | 0 | 4 | 0.003329633740288568 | 0 | `c4b89e66b39b481497315cb5b0dbe050` |
| 41.6 | 0 | 4 | 0.003329633740288568 | 0 | `da09c96ec7af42ebaa905f06400d826c` |
| 42.8 | 1 | 4 | 0.003329633740288568 | 1 | `ac9bc7343c4f4caebc4d25fec617e32a` |
| 43.8 | 1 | 4 | 0.003329633740288568 | 0 | `5dbbc2f98d854972aaefd010b548736c` |
| 44.8 | 2 | 4 | 0.003329633740288568 | 1 | `8a806bfcc4654430a52dd85d01c72029` |
| 46.0 | 4 | 4 | 0.003329633740288568 | 2 | `0ef98144dec4479495235ab5e95a10f1` |
| 47.0 | 4 | 4 | 0.003329633740288568 | 0 | `af1a237b95f14d74b7ae3c294a7a142f` |
| 48.2 | 4 | 4 | 0.003329633740288568 | 0 | `aa8f9f1641ea41b7afa3d2792f5231eb` |
| 49.4 | 4 | 4 | 0.003329633740288568 | 0 | `20a1c189ca12436f90eac0c847f22bbb` |
| 50.4 | 4 | 4 | 0.003329633740288568 | 0 | `ba1450142b964f2cbbaa3e95b0047f4b` |
| 51.4 | 4 | 4 | 0.003329633740288568 | 0 | `928248da07ac4e07b6ff55eeb4b7aaf5` |
| 52.4 | 4 | 4 | 0.003329633740288568 | 0 | `8b654460290645f3b4a3c555726759a6` |
| 53.4 | 4 | 4 | 0.003329633740288568 | 0 | `4bf27b540c3b48ff88986d74263a9ad3` |
| 54.4 | 4 | 4 | 0.003329633740288568 | 0 | `f41bc967aa8e44c7a7088005021a40a2` |
| 55.4 | 4 | 4 | 0.003329633740288568 | 0 | `49901335736e454e8c2a03358679c21a` |
| 56.4 | 4 | 4 | 0.003329633740288568 | 0 | `4e20931459944fb59b323eec02e9e1c5` |
| 57.4 | 4 | 4 | 0.003329633740288568 | 0 | `9fc51b75305043258624647774f3675f` |
| 58.4 | 0 | 4 | 0.003329633740288568 | -4 | `f5090ffc8b2149bfa8d8a15548d898cd` |
| 59.4 | 0 | 4 | 0.003329633740288568 | 0 | `6d45bfcc5e82407a89672e5c0686bf65` |
| 60.0 | 0 | 4 | 0.003329633740288568 | 0 | `b48398b9b1d24795a669ce8e10ca17ea` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=284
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
| blarglike | 219 | 5 | 46 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 39 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=39.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-104-smart-quote-restart-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 29b320ddcf484870893fa24194c7bfd7
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 135256973c534a50a1b681c0e2caed8d
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f32eb59d3c02450aa4ddcccbdbc4b73d
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: edcdd1b1196b494aa47d69a5666d04b2
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 83b35e82a2f74d0e98d99ca0d19be56f
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 55093c8f34554fff83ee6406c59ae992
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 42ebd4e2556d4dd5bea5c0b1a54e213f, 12f9b7e17685410bb92a341670ee1126, 21c3a68a5a914fca9816daca6e407402
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa84689f2fc74cc6bf6663bc34073b57
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: 76ea2a7deef1491498eff493d7c16ce8
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.6s; refs: cc29aaa7aba2426aa242d7b38fb35fb6, 96705eed9a6646bd9acb90f412fee5fe
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e7180afd1ad149feac35385d90895ee7
- **1.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 07d3f27c6a634469a5d230becdc35ea7
- **1.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ba1ad184becf425889fed8df62b167ed
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 032631a6587f4a159cc3e84c157de7af
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:36; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.0s; refs: 2104e283eea04cd38fd27bd214b9b883, 1b0dfd01c375484081ce58dc6f478600
- **2.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 9c63e84e1b1a4fca8717008ebc857b1a
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.18, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.18; entities=[]; refs: db8afe798d6c41b4a2ee83039c918336
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:44; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.4s; refs: daba15411c5941df91e3404bbfc21e26, 7d6ca1d5658f43cbb6f11896ef3b349a
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.43, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.43; entities=[]; refs: db00a40f8ac9414e9a8fd1249f0daef3
- **2.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 038fb6b3421d445d96ba91301860fc90
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.34, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.34; entities=[]; refs: f57dd90410534694b5628b19ae5aa029
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:52; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 3.8s; refs: 7b1e3e9ac43f48c1b56392258fa9d905, 8cc38b14b25d4ec3a0f5a1b3052e4a4b, cac7f9149d3840ccb974b31257abc01f, +4 trace refs
- **2.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 1645da22153040758362af6f3ccde315
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.33, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.33; entities=[]; refs: f70635896710448580714d365e700257
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.69, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.69; entities=[]; refs: 3545787580f04bb6bf270f8c4670023a
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.64; entities=[]; refs: 140fdb3d3bbc4cf78daf27d2207c2a3f
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.64; entities=[]; refs: 1e2fd629f81547f4a6f8fe4e7638b98b
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.64; entities=[]; refs: 9a938e07313847809d327dd53a097899
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.52; entities=[]; refs: 8a42efe7af224d3b94362504f87301c5
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:80; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 5.0s; refs: 76b850542fe246acbd1200c76187a48b, 4bed2abcc7624b50b1294b4f29de3543, 0b6e712a09f045f3b072d9ebd378eeb0, +3 trace refs
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.63, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.63; entities=[]; refs: 8caeaf25a8454188afc4acc8e7092931
- **4.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5abb89b503d141a28be1bf7ed42629c3
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.58, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.58; entities=[]; refs: 32dd9134053148d0b30cc3ed581472cc
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.58, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.58; entities=[]; refs: e5ba6214f9c2456198fa9ac7bd36830d
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:152, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:152"; player_identity_confidence=0.53; entities=[]; refs: 3d1613e38dc44c8798378bc5061ca93e
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:152, identity=0.66, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:152"; player_identity_confidence=0.66; entities=[]; refs: a258ecf863724bfca071a0efc10ba597
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 75df740c14ac4dc8a001c5a104fd6011
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:152, identity=0.73, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:152"; player_identity_confidence=0.73; entities=[]; refs: 5347b9c6da2b4027b8d25b300c5a5685
- **5.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["down"], "mouse_endpoint": [800, 500], "release_at_end": false, "slic; refs: bbad72cf32a945ccb4631bf85b242276
- **5.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1c26f308a2c4319bb8507ec9afaa471
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa1f94f8a4214b4c86eaa37b10af673d
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:152, identity=0.78, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:152"; player_identity_confidence=0.78; entities=[]; refs: 520b69de618247ceafdd0f37a0604f9b
- **5.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f20f446aee042fdb292c2c4743eadaf
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: c48f44429be14cb8ba8cf721f69f1fa8
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:152, identity=0.81, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:152"; player_identity_confidence=0.81; entities=[]; refs: 9b321a4a1d684e5fbc7bff9aae91d79e
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19225d285bc44c7ebd5f13e7cf6e69ee
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f2b888bfcb94a2e87c1931c14c168d2
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:152, identity=0.84, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:152"; player_identity_confidence=0.84; entities=[]; refs: e46664b8df3f4d01b8bf712875093651
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 453bbd866b7647b2809c298d13911386
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:120; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 5988c3093c15458e981b5d13bd0d511f
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:170, identity=0.85, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:170"; player_identity_confidence=0.85; entities=[]; refs: dd322ac56bc14677a3090340e7a86e9f
- **6.20s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowLeft"}; refs: 3e751978b3b64daab6bfdf83e1cb1734
- **6.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 99025815498d4c6faa27ec7334ae3f69
- **6.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: e41d53bdaed44458919bcb9af3c7e940
- **6.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:170, identity=0.85, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:124; player_track_id="cpu-provisional:gga-1:blarglike:170"; player_identity_confidence=0.85; entities=[]; refs: c63c77ca98b34b2a8771b611f918d109
- **6.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["down"], "mouse_endpoint": [800, 500], "release_at_end": false, "slic; refs: 412b537bab2d411e8d5ba46a879ebc59
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c707f8990c304c03a195483b4cee1781
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9293098f8ca5457a9094099ed0fc4014
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1acee0ba691471a879e40d50b798865
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:132; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 7704fd8fe4a24df286e6c4bff7f42ee5
- **6.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:170, identity=0.87, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:132; player_track_id="cpu-provisional:gga-1:blarglike:170"; player_identity_confidence=0.87; entities=[]; refs: fc550f6b01e647299efcb1819992fa28
- **6.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: f6ee10cb3306471c99d8772bb9f24366
- **6.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c0b0f9ebd9d84e1db1759c3e70c806b5
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: a8845e0d58a64afb9a6ac86ba005978d
- **6.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:170, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:136; player_track_id="cpu-provisional:gga-1:blarglike:170"; player_identity_confidence=0.88; entities=[]; refs: 4cc5a8c3a2f841c4b471ee61d07386af
- **7.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": [], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_inde; refs: 3e6416286bca45deb9075711ac7604e8
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c64dd9e5c86040ddaed5c87da7966cc6
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eee4526c0729416882a4222dfd4d5f41
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:170, identity=0.89, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:170"; player_identity_confidence=0.89; entities=[]; refs: 2b8b04a8ddd24dd99c13c3ed3f9b4a34
- **7.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47345be3319d43cb92460eefac2d7248
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:144; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 1f7f94b9b1f148afae75d7e8719354f5
- **7.40s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: 614ff861dd4d410197130373cc80ed11
- **7.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 911356cb2fb9444c8d2ac8a2fec582c1
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:148; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 8.0s; refs: 6f991d64cf2648a8b2e933c4f01a1f31, ac5249ee6a124c1595a4c4bd2a343b80, 61297520144940b38f1223bc35de2702, +1 trace refs
- **7.60s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowLeft"}; refs: bba3131a9bf84d7ca67a54b4d1312019
- **7.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:170, identity=0.89, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:152; player_track_id="cpu-provisional:gga-1:blarglike:170"; player_identity_confidence=0.89; entities=[]; refs: ef7d91dec69d41a4a98a8fffa99b3999
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:170, identity=0.89, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:170"; player_identity_confidence=0.89; entities=[]; refs: 2a7c508af49546d6884b3a79eb980683
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 18f5c356a13144ba9a0b79e435a35613
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:164; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 36 times through 15.4s; refs: b51d720f263240ada0a599dd15e06b0f, 40acdfb78bc64219a13ea8aeb723e261, 11f22410a95045179aa93e3ea6c6a86d, +33 trace refs
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f720c81632c64add9d63c00f5df923d1
- **8.40s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete advance gameplay", "_behavior_objective": "advance gameplay", "_behavior_objecti; refs: d1cd73a100f14b0b8e7aca3ac7e9e717
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 434d17865de94542b77412f86a3d62e4
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e255c36b4dec41a19e162e53c59bc22a
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e2f8387e40834d588f17e10b748c2083
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 27f8450b9cdc4dd7895bdc61072e1aae
- **10.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:208; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e7decd98194a4ac19ec3206bd2cffb9f
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 09092100bec74f8d855126afcf5ce1dd
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 316f0bcbe6714d3f9fa3952013b91383
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 260eb43e579a47069601b4941f9123fb
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e0382a459b5f4232aab64f9ee82c9cbb
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 199b2df75eff4993ae8b5a817437089a
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a40aaaebd4ca44279eb0610b3f0aed89
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 07815a3d91f04ffe8ff964c643c3bd20
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1420f601d52343a2bd6eec69d4fa5bcb
- **15.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:312; state="success"; refs: 9cf0f21d63d74eba9824ca6b6c4a1cc2
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: dd1c347948b64db4a9ab28996192fdd9
- **15.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b5f30cecf05647358ccd17fdd3309d98
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 20.8s; refs: 8761f489079c4d5fa356a26e7ecaada8, 1f69c46a3c634c88a9372a04bea4c61b, cdc170f2c2f4497780a6ac3e056dbdeb, +23 trace refs
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d74c4eb1c314c518708cbeef91870ad
- **16.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:336; state="uncertain"; refs: c944c3393ea745a7b4f583d56d88a695
- **21.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:420; state="active"; refs: 6c8df2bac2044327b0364bde595723b1
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:420; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 98deb3b71ab74a1aab8f01522a199c8e
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:428; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 22.4s; refs: 9376ea7cff5249b389124d64fdafbd4a, d9c59e5711744d6d9ae1533cac8d8a2f, 8a9a16a11e7348d49b6db231833ad56a, +3 trace refs
- **21.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9dd63fcb940d48f0a5a2c7e5d21f48e8
- **21.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4c54aba48b46469db47c5fc08fb41c35
- **21.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:324, identity=0.33, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:436; player_track_id="cpu-provisional:gga-1:blarglike:324"; player_identity_confidence=0.33; entities=[]; refs: 3c95984a4a74440e83bec4bd85f99d94
- **22.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:324, identity=0.67, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:440; player_track_id="cpu-provisional:gga-1:blarglike:324"; player_identity_confidence=0.67; entities=[]; refs: a5d9bc1d835f4749bcd7c0c36b32386d
- **22.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:324, identity=1.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:444; player_track_id="cpu-provisional:gga-1:blarglike:324"; player_identity_confidence=1.0; entities=[]; refs: 8d935fafd7974762b4c0f4fd7b663232
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:452; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 23.0s; refs: 1100f6fdc6374a4e82f921bae90e9d65, a53a7fbadd7b4d5cbb337c45e11fed9e, 1df4e100ca524923903bcde701cc3082
- **22.80s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowLeft"}; refs: 49c4e89739a241b299ab160c76ac3ce1
- **23.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:324, identity=0.92, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:460; player_track_id="cpu-provisional:gga-1:blarglike:324"; player_identity_confidence=0.92; entities=[]; refs: 7c92d5b50d2244a7ad88ed5e1dee61cf
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:464; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 24.0s; refs: 825ee664737e4894a8574165d3151a10, 1be58974ebcd4ca9b731bcd3ecb172e3, 6fd6c4026a9f45eba67115ec19f8d856, +2 trace refs
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:324, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:324"; player_identity_confidence=0.86; entities=[]; refs: fbbb76ed0086449da44e6cd315afe5f0
- **23.40s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: 1d42ecf11b404d42be8d89aee6f3918d
- **23.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:324, identity=0.84, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:468; player_track_id="cpu-provisional:gga-1:blarglike:324"; player_identity_confidence=0.84; entities=[]; refs: 00b0c040d67e47a69424b77ecadbbb43
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:324, identity=0.84, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:324"; player_identity_confidence=0.84; entities=[]; refs: bd93d9d9e7794cda8b274a16652b55d6
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2f46ce19b02649c8827585b12b6c1645
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:484; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 24.4s; refs: ff948423858b41cfa66cd7f83c2fa518, 356933e611d4443388c293a064d2d349
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b3c639075eea47e69ced89447d84dfd1
- **24.40s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete advance gameplay", "_behavior_objective": "advance gameplay", "_behavior_objecti; refs: 4d6997058e304b9db05f392e0f81c1e2
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:492; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 8ce7e17022084ce4bc0b63ed5f58447e
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0fcabcc71e848488036a4fad5e4a111
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 56 times through 36.6s; refs: cb91475d389b414db8eb39d4d98868f5, 868a65c028be42dc97adc6c9b3244197, 71823efc710c4d07b8578a8d01273b5a, +53 trace refs
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: aadfb0ebb31641c8ad687b12a1b5a924
- **25.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c47c2dc0fb0d4aba9a7e49a359a68dd2
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 36d7c438f11041028cc5c50cd5c9f513
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7c57575fd26241d0a9611bfb96969a06
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0f9fa99270634c909511fcc642f8ffc4
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ea5d2531415949fb9f01ae792db1de39
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: db288657206146ac9d917dff9604e617
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1e022dd21c154ac2a2eb380f649cfb97
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1b134eb8243746c9ad4193847207a91d
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 59d225d19a79479d8a40461c22b9731c
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e2e4367f080c4796bc5f71ce94c8151d
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4945769ead9e4640857eedd86b5fe8b0
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d9face38839a484ea6105129b943d327
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 04838807d9394c61aaedbeadb0a18876
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d52454af0884452ebbc005a92c29c9bb
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ddf7b48386614e42ba1fd82d871bab3b
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bb9ad2681180474ba6f54308f33fb7a9
- **36.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:736; state="success"; refs: c2c4ecb589bb4c4cbf97eeedc23e35b5
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:736; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: c80a2537793c4ac3b8c739fb3a63522b
- **37.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 64cae8200de146a887e2c6287e32c42d
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:740; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 23 times through 41.4s; refs: 28540c65dd654b069433431f92e1b695, 141d5fc17efd42208cc6b73bb9b14c96, 0d6e633db3af4a6abeed30922ea4f12c, +20 trace refs
- **37.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 700f676c07cf441fb5488148c18f2f19
- **38.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:760; state="uncertain"; refs: aaf056cb9cdc4f4bafc761c49a1dfe10
- **41.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:832; state="active"; refs: a5d78f27d5a44fa4a33fb27dfa97ef41
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:832; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 15ca25f24f9341758f2323bc891e7cff
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:840; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 43.0s; refs: 7890f9ef43d845769a0183f13aa8dbbe, 051502a37fa241cfa5db5d3a0f679868, 05e70bb0e8a74b2b962309fd04617e30, +3 trace refs
- **42.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 31aef09a7e2b4c1a8bcc23e8e6e2ade7
- **42.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 123e6a6f137340f69a7ba4cf545f9e9e
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:530, identity=0.33, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:530"; player_identity_confidence=0.33; entities=[]; refs: 0c7cadb1773142c0800579ce36a6c829
- **42.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:530, identity=0.35, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:848; player_track_id="cpu-provisional:gga-1:blarglike:530"; player_identity_confidence=0.35; entities=[]; refs: 297ec817cf1f4695822edac9f6510996
- **42.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:530, identity=0.16, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:852; player_track_id="cpu-provisional:gga-1:blarglike:530"; player_identity_confidence=0.16; entities=[]; refs: 666cf44c442940cbbd868035cfa490e9
- **42.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:561, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:856; player_track_id="cpu-provisional:gga-1:blarglike:561"; player_identity_confidence=0.5; entities=[]; refs: cf8db5ea24894b74beb73d7d4d2fa8de
- **43.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:561, identity=0.83, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:860; player_track_id="cpu-provisional:gga-1:blarglike:561"; player_identity_confidence=0.83; entities=[]; refs: c997dafcf7144ee98f6b4f31e4d37548
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:864; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 43.6s; refs: 5bc453b0330b494b89a3493482bf5b76, 47be8216eefc44a7b5968a286ac7c383, cdf381cb55b241ba824ab74584a0bf73
- **43.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:561, identity=0.87, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:864; player_track_id="cpu-provisional:gga-1:blarglike:561"; player_identity_confidence=0.87; entities=[]; refs: 618af812d5264b388180d842e8b8fd45
- **43.40s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowLeft"}; refs: 69f6a5fa13bf4c74afddd068fc735326
- **43.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:561, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:872; player_track_id="cpu-provisional:gga-1:blarglike:561"; player_identity_confidence=0.86; entities=[]; refs: 7c4d672375b8483ba1e2fa9b84ad838a
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 44.6s; refs: 2590d76919c443fdbef788a016d6df90, 2e252fa32c4943a3aad8e29c6bf035eb, 56b3374d5f8e44fabfedfd31f6b76d93, +2 trace refs
- **43.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:561, identity=0.80, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:876; player_track_id="cpu-provisional:gga-1:blarglike:561"; player_identity_confidence=0.8; entities=[]; refs: 5dc891ed2ca54435a6cd6425b3592577
- **44.00s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: 9d5306cdf8f2485d842bdae078d1f77d
- **44.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:561, identity=0.81, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:880; player_track_id="cpu-provisional:gga-1:blarglike:561"; player_identity_confidence=0.81; entities=[]; refs: 8d45d56172e342ba963a63192f92962e
- **44.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:561, identity=0.81, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:884; player_track_id="cpu-provisional:gga-1:blarglike:561"; player_identity_confidence=0.81; entities=[]; refs: 564a971de93b4e14b67a451920551058
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 56df877324a543f192645f52ca6f7846
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 60 times through 57.2s; refs: 53ae65d93cbb4572b9d4b6c9f45dcbff, 70088a87ac7c44c494a62285111b9162, 33ecfd3729aa44b2bb9052941bd70c30, +57 trace refs
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 55adf4f02d4e4713aa542222ddb13207
- **45.00s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete advance gameplay", "_behavior_objective": "advance gameplay", "_behavior_objecti; refs: 3e9c1db06de94286bbb4b9920d1cbb0f
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 084d3767d72c45608bf45104e35299ff
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bec258e179604ced90abe342931b3938
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: dfd7c3edb17d47a6860593cf3168d01d
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0fe7e5339560486595dbbd7f5c93e015
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2bf51ecabf8d4d5285fbf8f65467eee7
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 85b4654a74af45fa9510d30efa3e367c
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0dd2c9451ad74b72912264ed27dd3f34
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6db5951cbbc641e28ab4c358b59e7ad5
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8dc7780a8edb41a090171177e1490d5c
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 01dd94d4016042b8949ea04eae3e9e90
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3576d8a03c004c34b6f38d315d763b38
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2224cf0d86b545c6b5941800af355cc2
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 37b45047be934a39bd9619f29b94a2e9
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d8fec3711d924b1aae38d499425a2a47
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 90f46d7adddb41e28baa6eee576f34c5
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 300ba45fe33441cdbe72e7fcd3a1c376
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 70e91272afb649f1bf2c166e0d9475cf
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4b03b89e75304e029b82b5065de4301c
- **57.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:1148; state="success"; refs: bf622001a61b472d8abf2ab7577751dd
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1148; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 15ce57bf3b5c4c0b821f44204d8551a5
- **57.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: af36e4e9046f4de3b82136cef2338720
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1152; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 12 times through 59.8s; refs: 0c500cc4ce784720b98a2d3d33d66b2e, 2248d24135824d9da1050d32221f6120, 8bda47c311454d729f13a392d4934c7d, +9 trace refs
- **57.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1c54db1a9a44bcd9c9984a733205350
- **58.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1172; state="uncertain"; refs: a395f82a10c84689bea677006db38c1c
- **79.10s | G4** Inputs released during interruption; refs: 0d4bfa093509496ba2e37b792b0c8796

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 1, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `35.504s`; investigation duration this resume: `60.536s`; cumulative investigation duration: `60.536s`; per-issue limit: `30s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `53.91s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:player_identity_unresolved | timed_out | timed_out | 30.263 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |
| blarglike:long_inter_dispatch_gap | timed_out | timed_out | 30.273 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |
| blarglike:visual_quality_not_assessed | deferred | None | N/A | N/A |  |

Codex reported 3 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


