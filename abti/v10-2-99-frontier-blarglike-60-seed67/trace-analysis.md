# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.99-lumine2-cpu-frontier-navigation", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 14.553747023455799, "source_observations_complete": true, "updates": 194}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9575bb5f15474bc29fd1e4dff9419e6d` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f995088d42ec44108e8878c6b4d37921` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `654285b0975c4e3b85606a3ce5d9535e` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `114b4e54554c48e5bb5d17fa93525fd2` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `018ae32facdb43a1b7bcc82e322ae357` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b097693cae54405195d3d78d5212b8e9` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cf4213ce915d456fa10bd0c8f3574390` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8f323a6bbd544275ab21b3b0641e11b3` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bf089757c8d24692bf19b384496e0b46` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a36cb1257abd46e5bccf404149df9b06` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b612032eeede4400897d486c1aa898e2` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `84bb57312c194f14a1e061c2ba707744` at `3.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 117, "motion_identity_observations": 117, "physical_input_events": 197, "semantic_identity_observations": 0, "spatial_updates": 194}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bf089757c8d24692bf19b384496e0b46` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `15b6ccdcf590410791db94a68141e57d` at `4.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a25e05a860a84c9495f436da89a977ea` at `4.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e71d02ac421e48b69e95165842c62a1b` at `5.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f0622087b5fe4958804ce53c8cfad023` at `5.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dfc64a023ac241198715d43d1c03d111` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `516281525f3745b0bef02283b14bad13` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ae34149a1aa74d16b0d494d5bc41b7b4` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `84d0999e99214639852664a0161958d0` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed0d1f773d4841b8aed230dbc215a5b3` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2dfcee592eb84352bb5be2dbd27b7beb` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c0fbad4425ea40e6b8a780ec009cba86` at `6.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-99-frontier-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.95-lumine2-cpu-quoted-restart-prompts"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4118, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 41, "inference_events": {"count": 41, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8162227319844533, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009971882012905553, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 2, "samples": [6, 7]}, "http_request_latency_s": 0.3655261289968621, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004485203011427075, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 7, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 8, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [6, 7]}, "request_observation_indices": {"count": 1, "samples": [8]}, "server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 9]}, "http_request_latency_s": 0.3737191019754391, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0056202700070571154, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 9, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 10, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 9]}, "request_observation_indices": {"count": 1, "samples": [10]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [8, 11]}, "http_request_latency_s": 0.3791128050070256, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005055867019109428, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 11, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 12, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [8, 11]}, "request_observation_indices": {"count": 1, "samples": [12]}, "server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [10, 13]}, "http_request_latency_s": 0.3966165130259469, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005459658015752211, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 14, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [10, 13]}, "request_observation_indices": {"count": 1, "samples": [14]}, "server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 41, "owner_transitions": {"count": 7, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:312", "reason": "lifecycle_failure", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:440", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:676", "reason": "lifecycle_failure", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:784", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 9133951, "dropped": 0, "dropped_essential": 0, "events": 4058, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0020320350013207644, "instrumentation_overhead_s": 0.5088261241908185, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 272, "saturation": 0, "serialization_s": 0.09719386912183836, "total_instrumentation_overhead_s": 0.5088261241908185, "trace_bytes": 9133951, "trace_writer": {"bytes_written": 9133951, "dropped": 0, "dropped_essential": 0, "events": 4058, "flush_complete": true, "flush_duration_s": 0.0020320350013207644, "instrumentation_overhead_s": 0.5088261241908185, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 272, "saturation": 0, "serialization_s": 0.09719386912183836, "total_instrumentation_overhead_s": 0.5088261241908185, "trace_bytes": 9133951, "write_errors": 0, "writer_busy_s": 0.2636970782186836, "writer_terminated": true, "written": 4058}, "write_errors": 0, "writer_busy_s": 0.2636970782186836, "writer_terminated": true, "written": 4058}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 289, "mean_s": 0.068169, "p95_s": 0.0763, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 289, "mean_s": 0.07122777578826578, "p95_s": 0.1088046960067004, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 289, "mean_s": 0.155057, "p95_s": 0.1971, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 4, "trace_errors": 4}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7697a30988ed4d569fa405a731298a4e` at `22.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a0161c4268542aa89585e665bd9f4fd` at `26.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `04ad836d0ae84d86ad693325ea71b3b1` at `39.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0624bc85c1de477294ec7b782fbcca0b` at `56.0s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 41, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 41, "successful_responses": 11, "valid_empty_actions": 30, "valid_empty_requests": 30}`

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
Value: `{"blarglike": {"decision_count": 289, "lifecycle_owner_samples": 289, "lifecycle_samples": 289, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 286, "completed_execution_ids": {"count": 286, "samples": ["00635874be074e12a86a12b779af2b33", "01a23d6d5c85401780fc4563a408034e", "065a9daa741f49a0a6f84520ebdb2859", "06d85e48ce0544d38ae933a89f1053e6", "07b56ac5adc74c1eaba70c2fc5698c60"]}, "completed_programs": 2, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 91, "samples": ["06d85e48ce0544d38ae933a89f1053e6", "0a4e7f32b2164037b882369e6637953a", "0bfa68e4f8b2435281af00d975514825", "0cd7be80b5b3443782cd16e74c47835e", "0e2b00b582c44ea5878d602149d0388d"]}, "cpu_opportunities": 194, "cpu_suppressed_by_lifecycle": 194, "dispatched_actions": 195, "effective_actions": 286, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 195, "samples": ["00635874be074e12a86a12b779af2b33", "01a23d6d5c85401780fc4563a408034e", "065a9daa741f49a0a6f84520ebdb2859", "07b56ac5adc74c1eaba70c2fc5698c60", "081e20e8399b471bbd0b329c916da162"]}, "physical_inputs": 197, "selected_action_decisions": 287, "selected_decisions": 289, "selected_execution_ids": {"count": 287, "samples": ["00635874be074e12a86a12b779af2b33", "01a23d6d5c85401780fc4563a408034e", "065a9daa741f49a0a6f84520ebdb2859", "06d85e48ce0544d38ae933a89f1053e6", "07b56ac5adc74c1eaba70c2fc5698c60"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 2, "started": 2}, "terminal_executions": 2}`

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
Value: `{"blarglike": {"fraction": 0.22818791946308736, "lifecycle_s": 59.599999999999994, "observed_s": 13.600000000000005}}`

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
Value: `{"episodes": {"v10-2-99-frontier-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 289 | 219.178 | 0.07122777578826578 / 0.1088046960067004 | 287 / 0 | 287 / 0 | 0 | 0 | 287 / 0 | 193 | 0.18629329527382632 / 0.20985820901114494 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 287 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 193}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 289 | 0.07122777578826578 / 0.1088046960067004 | 287 / 0 | 287 / 0 | 287 / 0 | 193 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 287 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/287 | 0.0% | no attributable action-effect or objective-progress evidence (287) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 144 | 0 / 0 | 106 | 102 | 1.0 | 0 |
| 30.0–60.0 | 145 | 0 / 0 | 91 | 91 | 0.0 | 0 |
| 60.0–79.11363382698619 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `a14a553c52fe4e9d89dadd4c2388503c` |
| 1.2 | 0 | 0 | 0.0 | 0 | `fbad5754849d4c60b511068975e6b4b9` |
| 2.4 | 1 | 1 | 0.0 | 1 | `249ab104f7694865a87fac5fe51a504f` |
| 3.4 | 1 | 1 | 0.0 | 0 | `615be84f66214cf5a4494c7490c92b56` |
| 4.4 | 1 | 1 | 0.0 | 0 | `3d5b5f1cba3442a98fc61584069e6aec` |
| 5.4 | 1 | 1 | 0.0 | 0 | `75857c5132114ede840b644c3513b694` |
| 6.4 | 1 | 1 | 0.0 | 0 | `a556e276310a480abf2009cda8e50eb4` |
| 7.4 | 1 | 1 | 0.0 | 0 | `1a10db3316554aff9f5b14263c3b6b38` |
| 8.4 | 1 | 1 | 0.0 | 0 | `6ad99634a6d84173a80155247207b839` |
| 9.4 | 1 | 1 | 0.0 | 0 | `d38635fef2e846e093f4bb7efa80ae6d` |
| 10.6 | 1 | 1 | 0.0 | 0 | `07a551f4ccf24232ab77dacf54eed456` |
| 11.6 | 1 | 1 | 0.0 | 0 | `2d427d4c89704971bcdf157c4fa88e81` |
| 12.6 | 1 | 1 | 0.0 | 0 | `89e7fa62762b451b8d62af06200eb64e` |
| 13.6 | 1 | 1 | 0.0 | 0 | `c9df2da91ae940e49aaa27375566dd33` |
| 14.6 | 1 | 1 | 0.0 | 0 | `0c759a074e34463dae805f0cd5afed15` |
| 15.6 | 1 | 1 | 0.0 | 0 | `b20619db12294a73a5df355b1afca3f0` |
| 16.6 | 0 | 1 | 0.0 | -1 | `284b161f11b1479eb8f0635316d0c9bd` |
| 17.6 | 0 | 1 | 0.0 | 0 | `52191db830bf4506b5da10cd2a7975a5` |
| 18.6 | 0 | 1 | 0.0 | 0 | `e7d621dc014d4208b18608c78afd345e` |
| 19.6 | 0 | 1 | 0.0 | 0 | `0f0f2db7025c430d9a2b2360a9417254` |
| 20.6 | 0 | 1 | 0.0 | 0 | `7f6cba6f4c9c4508bb2fc88136ab1624` |
| 21.6 | 0 | 1 | 0.0 | 0 | `35458d5e62d5489c9bf841268558f656` |
| 22.8 | 1 | 1 | 0.0 | 1 | `442e871efc1f4adeaa5a6fe3658452fa` |
| 23.8 | 1 | 1 | 0.0 | 0 | `f6dfa7065e3149f7bad3bc834595fd65` |
| 24.8 | 1 | 1 | 0.0 | 0 | `866ecba904d547459f9c553025a077fb` |
| 25.8 | 1 | 1 | 0.0 | 0 | `1525becaeec847dd9f4b2512a26a3578` |
| 27.0 | 1 | 1 | 0.0 | 0 | `0403b00596e54cd68c2902137c660b4b` |
| 28.0 | 1 | 1 | 0.0 | 0 | `400c4efe913047a882bc703a8adf858f` |
| 29.0 | 1 | 1 | 0.0 | 0 | `e0c6219bfcb7414591ed286c56527782` |
| 30.2 | 1 | 1 | 0.0 | 0 | `e1ab9cb5f01342e796f102a7549b2968` |
| 31.4 | 1 | 1 | 0.0 | 0 | `311f5151bab54c3487dc48dec6a952f1` |
| 32.4 | 1 | 1 | 0.0 | 0 | `42ba40f87da74c72ae677444d2e3b4ed` |
| 33.4 | 1 | 1 | 0.0 | 0 | `4d7a95f727b646279ce14ae9978e071c` |
| 34.4 | 0 | 1 | 0.0 | -1 | `867665ea3c51418d8ca5036ade041007` |
| 35.4 | 0 | 1 | 0.0 | 0 | `109efb825dbb4f0e84a40b65a32cf3d2` |
| 36.4 | 0 | 1 | 0.0 | 0 | `cfadd137520148b5992756a3878eacf1` |
| 37.4 | 0 | 1 | 0.0 | 0 | `aaf0caad4c954ac6a8bf31706670e8cb` |
| 38.4 | 0 | 1 | 0.0 | 0 | `8c0cbb6cb36e4bdd800251f873f711c8` |
| 39.6 | 0 | 1 | 0.0 | 0 | `3407917d179c458bb72b76860b37fd59` |
| 40.6 | 1 | 1 | 0.0 | 1 | `b1475633ee464953b2436bea71ead55a` |
| 41.6 | 1 | 1 | 0.0 | 0 | `30a3ca30aba54ab5ad6209ee5a09666f` |
| 42.8 | 1 | 1 | 0.0 | 0 | `d0b233a5bad14aea96d5ba7e2e3c95c8` |
| 43.8 | 1 | 1 | 0.0 | 0 | `7318114752da4b5296bfa5a735be2c8d` |
| 45.0 | 1 | 1 | 0.0 | 0 | `8a51c5d220bc4ce3bc50b8798640dfc1` |
| 46.0 | 1 | 1 | 0.0 | 0 | `aac1f44ab49c46778f64f5a890d4db85` |
| 47.0 | 1 | 1 | 0.0 | 0 | `17ba0de72d844173a79920b3c69ca098` |
| 48.0 | 1 | 1 | 0.0 | 0 | `2f291d10b6b947a884d55b7893b08412` |
| 49.0 | 1 | 1 | 0.0 | 0 | `b144269ba0b541de82eb96aa3288c38e` |
| 50.0 | 1 | 1 | 0.0 | 0 | `dc81b5e55f184fe39b5d9fe749255a58` |
| 51.0 | 0 | 1 | 0.0 | -1 | `01d9c736144f464c9a6103de8c4bc0a1` |
| 52.0 | 0 | 1 | 0.0 | 0 | `837ea3879ffb409f9ca8061279eda003` |
| 53.0 | 0 | 1 | 0.0 | 0 | `0c916675a77b4b69aa9d6153a9670a89` |
| 54.0 | 0 | 1 | 0.0 | 0 | `2580c34a4c544c4e9fee99f0e684474b` |
| 55.0 | 0 | 1 | 0.0 | 0 | `fac4562fd36d49dc94accd07ea6ca1c4` |
| 56.0 | 0 | 1 | 0.0 | 0 | `dc715c8094ac4eef8ba09d6ebb0bc0f7` |
| 57.2 | 1 | 1 | 0.0 | 1 | `8f87217ecc154b08a8562030ca2b705a` |
| 58.2 | 1 | 1 | 0.0 | 0 | `aaea36cb06744425b813cfe270f6950a` |
| 59.2 | 1 | 1 | 0.0 | 0 | `b8ce82f57187412a9eab3868d1325a26` |
| 60.0 | 1 | 1 | 0.0 | 0 | `65add64928d443968d78c1c58c268bc6` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=287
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
| blarglike | 198 | 5 | 68 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 33 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=33.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-99-frontier-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 7ee4e9f7f5f84160abe563052b72020e
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: a5ccb2275690482cb62dca60e2d1f29f
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f6a8fbc3a2247a2b61e2c31236908f7
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 1cbf59886ffc49f592dc3c905b328e65
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 557dda5f8d4e4576aa93c370e4f27384
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6b8afdb3543045e3b901b0841874af0e
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 752369bd385e40e099cb120f63d48a91, 35cec3ddffc54113b657c65e6013e954, 316258e9caeb43fa830e985995bd0aee
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04e56fd4f8c44575be0ee0c271d2fb91
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: 09680bada3a74b1ab56bba0777a129c1
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.6s; refs: e05c54a0c0f44956ba5f28de5e403550, f4e7f4c39cc2462990a21ebe7a1cdedd
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9575bb5f15474bc29fd1e4dff9419e6d
- **1.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5ae8e2d933cd4cfaaebe92e7fdb8cfce
- **1.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 103d6f8600e741e79f1788bb46286b21
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f995088d42ec44108e8878c6b4d37921
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:36; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.0s; refs: b4a41e04206f4598a2edc5bea3df0ce9, 69aeee0ee97f4ba19bd9a9b1265c0288
- **2.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2ee404e6811c41119046d3460929ca22
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.18, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.18; entities=[]; refs: 114b4e54554c48e5bb5d17fa93525fd2
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:44; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.4s; refs: 0662873106d9498fbb5aecb11234fda3, 64597e73aaa44373a0173d4a24b01362
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.56, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.56; entities=[]; refs: 018ae32facdb43a1b7bcc82e322ae357
- **2.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 648981950aa646fc84d640d2eff004b9
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.40, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.4; entities=[]; refs: b097693cae54405195d3d78d5212b8e9
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:52; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.2s; refs: 25eb6bd8cdc44bdfacf2dff11100e268, 6cd28a3b8ff743d39930decad91fe8de, afad850f562a47c3989c79d8758fefcc, +1 trace refs
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.40, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.4; entities=[]; refs: cf4213ce915d456fa10bd0c8f3574390
- **2.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 57d2eec42baf4916b32db7362bc16326
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.39, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.39; entities=[]; refs: 8f323a6bbd544275ab21b3b0641e11b3
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.74, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.74; entities=[]; refs: bf089757c8d24692bf19b384496e0b46
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.5; entities=[]; refs: a36cb1257abd46e5bccf404149df9b06
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:68; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 7.8s; refs: 50ca34c8c1dc4bb2a55674e39ae1ee7f, 523e82f28208457b83bea90b81caeea9, ccd20688b77c4da29e1069a1f4f5eed9, +20 trace refs
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.5; entities=[]; refs: b612032eeede4400897d486c1aa898e2
- **3.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 65a06198a598464c8357714091d7bfde
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.50, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.5; entities=[]; refs: 87d012a3cd43458880e174e107f18fdb
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.58, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.58; entities=[]; refs: f7e91937936246458abec85e02541df3
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:105, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:105"; player_identity_confidence=0.53; entities=[]; refs: 88969648b5fe4c39a5916ef46c3ac96b
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:105, identity=0.53, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:105"; player_identity_confidence=0.53; entities=[]; refs: c5bd25c573f84b2d83abf0fb7f24c286
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:192, identity=0.68, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:192"; player_identity_confidence=0.68; entities=[]; refs: 15b6ccdcf590410791db94a68141e57d
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:192, identity=0.76, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:192"; player_identity_confidence=0.76; entities=[]; refs: a25e05a860a84c9495f436da89a977ea
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:192, identity=0.81, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:192"; player_identity_confidence=0.81; entities=[]; refs: e71d02ac421e48b69e95165842c62a1b
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:192, identity=0.84, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:192"; player_identity_confidence=0.84; entities=[]; refs: f0622087b5fe4958804ce53c8cfad023
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:192, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:192"; player_identity_confidence=0.86; entities=[]; refs: dfc64a023ac241198715d43d1c03d111
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.86; entities=[]; refs: 516281525f3745b0bef02283b14bad13
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: ae34149a1aa74d16b0d494d5bc41b7b4
- **6.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:262, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_track_id="cpu-provisional:gga-1:blarglike:262"; player_identity_confidence=0.86; entities=[]; refs: 2dfcee592eb84352bb5be2dbd27b7beb
- **6.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:274, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:132; player_track_id="cpu-provisional:gga-1:blarglike:274"; player_identity_confidence=0.86; entities=[]; refs: c0fbad4425ea40e6b8a780ec009cba86
- **6.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:283, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:136; player_track_id="cpu-provisional:gga-1:blarglike:283"; player_identity_confidence=0.86; entities=[]; refs: 66c574ace79c4660808d7e0a6a187a47
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:293, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:293"; player_identity_confidence=0.86; entities=[]; refs: e00677728f75433b973bf3a453f4345f
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: b0611ecd18fb48b9b1c16f1d369c1fde
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: 4c79caac42474721b757f242fe7d9b6b
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: b125cfe7dade45fda1b31439834630ca
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:330, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:330"; player_identity_confidence=0.86; entities=[]; refs: 1e88a5fa5655414992253d6b903703ea
- **8.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["down"], "mouse_endpoint": [800, 500], "release_at_end": false, "slic; refs: 73f51e037e354cc4aa4dc2fdeefa4093
- **8.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65a02cc078cf4116a5690f93ddc73a73
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d4d6c5a3a4047dfb3cf4dc942b6f38e
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:341, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:341"; player_identity_confidence=0.86; entities=[]; refs: 863a85328d104197968c65467afdbb6d
- **8.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35f0ef63d0044813b2f851e090818356
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 12.6s; refs: 57068d73a1ae47d4ad1fc9158e8ff54f, c0d05edc6d6c4022bd96d759d6c9aefd, 254ba45d0556427997557b32e52f30d6, +18 trace refs
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:349, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:349"; player_identity_confidence=0.86; entities=[]; refs: 22f618fbbb5a40fa832e04e0e6a90ca9
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 624ddf3f4297491cbebc951c414ca5e5
- **8.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ebcee5ed908d4476a557338dda93a299
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:361, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:361"; player_identity_confidence=0.86; entities=[]; refs: a3a64375246b4f79aef6a29047d040e2
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: 90d29f13a35e4b2da766d9472d2ecd9e
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: 46d65bc277424a22bdff3330eb305396
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:394, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:394"; player_identity_confidence=0.86; entities=[]; refs: 60906309a8dc408ba5b855f549fe2236
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:405, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:405"; player_identity_confidence=0.86; entities=[]; refs: 0449b194df2041afb89954410fdb0a6b
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:414, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:414"; player_identity_confidence=0.86; entities=[]; refs: 4da44ed278fa433c95e8547df10f68d3
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:423, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:423"; player_identity_confidence=0.86; entities=[]; refs: 0d09e1cc2cd74abe899a213e4da1d618
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: 13ed37e4c03f4bbfb19dffa4e8d4de06
- **10.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:212; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: ab5e1d20c25d4780b733a048be180ddf
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:461, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:461"; player_identity_confidence=0.86; entities=[]; refs: 981c7a7a1be548a6b02fb288ca33dc9b
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:470, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:470"; player_identity_confidence=0.86; entities=[]; refs: 31010f6f81ba445391963fc1fc05b640
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:479, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:479"; player_identity_confidence=0.86; entities=[]; refs: 895f4d31436344e2be50e399fa4a61ed
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:489, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:489"; player_identity_confidence=0.86; entities=[]; refs: 825d25907b3c44f2bd423d51ac6fe6f8
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: 7f28a653f790463385d06606a3930eda
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: af2cab2e325c41bcb50036bcff43ec4a
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:519, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:519"; player_identity_confidence=0.86; entities=[]; refs: e4871b1aa41d48de97a22f4d5a49958e
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:529, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:529"; player_identity_confidence=0.86; entities=[]; refs: ef65cc5bf55f43a5a19b9c745f5a2edd
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 25bcd130955f4929b648297fcbe690f6
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:539, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:539"; player_identity_confidence=0.86; entities=[]; refs: e27bf3f10dd744d5b9e1706e610aa638
- **13.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["down"], "mouse_endpoint": [800, 500], "release_at_end": false, "slic; refs: 47fc45128143440a9aba48028f268e4f
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54954efea8cc4627b93b511987223ab5
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f11bef99e7347c3a7b369bf68cb8234
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:546, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:546"; player_identity_confidence=0.86; entities=[]; refs: de407f02a2324214a61792fdfc7b1e0c
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4781dfe80f384c84ba4642a63cae18af
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:264; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 14.2s; refs: 97780ed7450d499483b2d13c82a9ac30, 0001e9f9cce94682b27585ad10647d23, 47b1abb98b5c470491609af6f5618b30, +3 trace refs
- **13.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:264; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: f103d9eccb0c44f7a79c2545d374b974
- **13.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d877a19cb46540be814b8069c34eb0b2
- **13.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: efac53cf62324c8693006c3f5925e4d2
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: 3733103e6ce442368aa1c6f703ac9411
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: 96525910c2cf4b7995480926518a4f47
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:232, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:232"; player_identity_confidence=0.88; entities=[]; refs: be044390ea40495988ff1e82dbb49940
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 15.4s; refs: 55e4ec63d96342b5a8a0ba7249e2655d, 9accdd0270994bea9f690d0b3aaf00d9, cf9ac94613d04eb2880e9b9beeaa5b1a, +3 trace refs
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:622, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:622"; player_identity_confidence=0.88; entities=[]; refs: 8bcb99c1f0ff4c9080c8bc562fcd0c23
- **14.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d3a2a3a85ddc43eeaed9b18bf88ed997
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:633, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:633"; player_identity_confidence=0.88; entities=[]; refs: 0276020e990a4417a448b5d95495f2d5
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:644, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:644"; player_identity_confidence=0.88; entities=[]; refs: d0500be67e934f70974d8af58d81e771
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:656, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:656"; player_identity_confidence=0.88; entities=[]; refs: 9f571eea7c0943199f992bc689d612d9
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:668, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:668"; player_identity_confidence=0.88; entities=[]; refs: 55ebe15935df419b8511e4505839fc6f
- **15.60s | G2** Lifecycle active->failure; obs=gga-1:blarglike:312; state="failure"; refs: 1b8832ad53e14ec3a77706064e11ec7d
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 67b2edf60c2c4c828ae2e63fd3f50806
- **15.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 5cad3d14e0a243b4be962c63d870d15d
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 31 times through 21.8s; refs: d406bec3e7044469a393e59f1811bc31, d0555c3a5a124b94887c2138675072db, aabf3c3c561445fe9b3245a18eec7494, +28 trace refs
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d232cef064d403aac862adb132c1ec3
- **16.80s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:336; state="uncertain"; refs: 0e2df1b2e43c455e98cd0d9f3d8a909f
- **22.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:440; state="active"; refs: 59affd80a77647e2b3e04ace14909f9f
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:440; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 15ed7d8e1fd64fc88da0dc28143484b0
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4529e2d884414d0c812cf269258c7264
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:448; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 22.6s; refs: ae4595ad667a4599b579d33a8e5104b6, a5b07490f0504e2184517e40df8a2363
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 31fb13d7010f4c3eb89e6b0cba929aba
- **22.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: fde16fbfb63a4cd5b4ca702dc5978ad8
- **22.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 919037ec004a4060aba1ce89fc30d30d
- **22.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:832, identity=0.20, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:452; player_track_id="cpu-provisional:gga-1:blarglike:832"; player_identity_confidence=0.2; entities=[]; refs: 9764bb3ef1bf456cb960a94300eabec4
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:456; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 23.0s; refs: c5e85354b6d542b9b541671425f1705b, b9a9227a88f0448d99443b23587657ed
- **22.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:832, identity=0.67, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:456; player_track_id="cpu-provisional:gga-1:blarglike:832"; player_identity_confidence=0.67; entities=[]; refs: cfebf0e1154040c38f948b556b43bcfa
- **23.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e63e36c6fd3046ec83b9c8a4c07babc5
- **23.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:832, identity=0.81, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:460; player_track_id="cpu-provisional:gga-1:blarglike:832"; player_identity_confidence=0.81; entities=[]; refs: 917c060cb65843ed9bfd68cec4e8187b
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:464; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 15 times through 26.0s; refs: 5b95e77a9cce4bdbb2cf82b43e402904, cd1b83dcf6f847a6b7cea99d575a9df7, 2621c3a6c4e848c689bb856ffee3938c, +12 trace refs
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:832, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:832"; player_identity_confidence=0.52; entities=[]; refs: 17f4e83a165140278c263f4b7675ea9a
- **23.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: f51a5c0a380c4f6e894209ad35bb8324
- **23.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:832, identity=0.67, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:468; player_track_id="cpu-provisional:gga-1:blarglike:832"; player_identity_confidence=0.67; entities=[]; refs: 96591e1da83d4e37814a6f2f82bc19d3
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1529be50f9d748dd8ae511abe98ac030
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1065, identity=0.80, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:1065"; player_identity_confidence=0.8; entities=[]; refs: 4ffdc99f96e04fb5b27860514fe5e96b
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1065, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:1065"; player_identity_confidence=0.86; entities=[]; refs: 3f689ca943014c1194a5a6cb396fd2d6
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1065, identity=0.89, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:1065"; player_identity_confidence=0.89; entities=[]; refs: 18a38be289e84b2eaeb9558582352c24
- **24.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1065, identity=0.91, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:488; player_track_id="cpu-provisional:gga-1:blarglike:1065"; player_identity_confidence=0.91; entities=[]; refs: 6352aa5956f546a787158494d647531a
- **24.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1065, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:492; player_track_id="cpu-provisional:gga-1:blarglike:1065"; player_identity_confidence=0.93; entities=[]; refs: b94474c52f254041b3ea2ae466270561
- **24.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1065, identity=0.94, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:496; player_track_id="cpu-provisional:gga-1:blarglike:1065"; player_identity_confidence=0.94; entities=[]; refs: 01541edade1140258a59067919b11b67
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1065, identity=0.94, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:1065"; player_identity_confidence=0.94; entities=[]; refs: d11bdb6ca7a6469eb46f47537be19f21
- **25.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1065, identity=0.94, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:508; player_track_id="cpu-provisional:gga-1:blarglike:1065"; player_identity_confidence=0.94; entities=[]; refs: 49ff0f34f6824d3b95f2507d21b437c8
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1162, identity=0.94, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:1162"; player_identity_confidence=0.94; entities=[]; refs: 4a8d4818fd9b47cb9159787e0c01642e
- **26.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1171, identity=0.94, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:520; player_track_id="cpu-provisional:gga-1:blarglike:1171"; player_identity_confidence=0.94; entities=[]; refs: 750ecb9a5cee4a768b8552234d5c57c7
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 26904318bc7c4ee684a3e4fc235eb4dc
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1065, identity=0.94, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:1065"; player_identity_confidence=0.94; entities=[]; refs: aea031c9a77749ce88dc89e83ec58038
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc8e21afd9a540ddbfc3c8632efc5a23
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:532; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 33.6s; refs: f03ff9b414f447e5bf8fa1a9dd001a7b, 0805a667235841ecaed8a312aae87929, 872ab3a8ac3f429a814fc75723768eb7, +31 trace refs
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1195, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:1195"; player_identity_confidence=0.95; entities=[]; refs: 52bd063b546e4a77b017cc7247ff3f31
- **26.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5614942e55894948b823b3875aa6707c
- **26.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1207, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:536; player_track_id="cpu-provisional:gga-1:blarglike:1207"; player_identity_confidence=0.95; entities=[]; refs: 250eae0d40174b60864f9869ce31d455
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1218, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:1218"; player_identity_confidence=0.95; entities=[]; refs: 62cfeebe386745e092507df12900a6ac
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1227, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:1227"; player_identity_confidence=0.95; entities=[]; refs: 2c76aac97e2c496191642c5ae4f57500
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1236, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:1236"; player_identity_confidence=0.95; entities=[]; refs: 165dd66f8f1343b7b5e60f349046e73f
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1245, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:1245"; player_identity_confidence=0.95; entities=[]; refs: 063a32912e3a472b9d7486aa03328392
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1207, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:1207"; player_identity_confidence=0.95; entities=[]; refs: b3740d51d54240d98e1ba6d60de15257
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1269, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:1269"; player_identity_confidence=0.95; entities=[]; refs: 40f1d450e5cf4fd88cf72280eec1bfd6
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1207, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:1207"; player_identity_confidence=0.95; entities=[]; refs: 2b72bcec402f45ddb7ce222e8bf0de80
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1288, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:1288"; player_identity_confidence=0.95; entities=[]; refs: d4640d81f8c54cd3bf3c76610c0cb65a
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1296, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:1296"; player_identity_confidence=0.95; entities=[]; refs: d0e91fa7cd884161910a239a585eaa4f
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1309, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:1309"; player_identity_confidence=0.95; entities=[]; refs: 36bfddd1cb35435899d59d938b62f865
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1320, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:1320"; player_identity_confidence=0.95; entities=[]; refs: b190d80161fc428688f2da70bf849d96
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1331, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:1331"; player_identity_confidence=0.95; entities=[]; refs: 63e9ba53721b430988620de4a564cf6c
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1343, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:1343"; player_identity_confidence=0.95; entities=[]; refs: 251f0add804646da89211655818986c8
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1355, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:1355"; player_identity_confidence=0.95; entities=[]; refs: 696529d564174a03a4ae41704b07d726
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1366, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:1366"; player_identity_confidence=0.95; entities=[]; refs: 8c9554e94746413b8c99ff92c0f5292d
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1378, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:1378"; player_identity_confidence=0.95; entities=[]; refs: bf3ae2186e57404e8bcf8115eac13ecd
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1387, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:1387"; player_identity_confidence=0.95; entities=[]; refs: 35c65f19aae34093a33e45d4cb051de8
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1343, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:1343"; player_identity_confidence=0.95; entities=[]; refs: 9add6411d2d54a44a7ea670df5391059
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1343, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:1343"; player_identity_confidence=0.95; entities=[]; refs: 2387ab1765f94d4d9edf8a7f9bf3117c
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1343, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:1343"; player_identity_confidence=0.95; entities=[]; refs: 07066b100b434fc5939b5e4b434ebffd
- **31.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1415, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:632; player_track_id="cpu-provisional:gga-1:blarglike:1415"; player_identity_confidence=0.95; entities=[]; refs: ce08ac20c37643c9a317412d4ae803fb
- **31.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1424, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:636; player_track_id="cpu-provisional:gga-1:blarglike:1424"; player_identity_confidence=0.95; entities=[]; refs: f788ae4107a043c68482a71ebc8751a8
- **32.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1433, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:640; player_track_id="cpu-provisional:gga-1:blarglike:1433"; player_identity_confidence=0.95; entities=[]; refs: 6c90393fe9f44779adb522e43ef303b4
- **32.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1445, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:644; player_track_id="cpu-provisional:gga-1:blarglike:1445"; player_identity_confidence=0.95; entities=[]; refs: 66350363ecdb481bad1ec3fe845997ef
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1456, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:1456"; player_identity_confidence=0.95; entities=[]; refs: f7d1f44d80e14384ba2f9c6a2774ac58
- **32.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1445, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:652; player_track_id="cpu-provisional:gga-1:blarglike:1445"; player_identity_confidence=0.95; entities=[]; refs: 1f82fed327054638a96d2296c03336d5
- **32.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1474, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:656; player_track_id="cpu-provisional:gga-1:blarglike:1474"; player_identity_confidence=0.95; entities=[]; refs: 40007aefcbcc44de9e8dcf678433c744
- **33.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1485, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:660; player_track_id="cpu-provisional:gga-1:blarglike:1485"; player_identity_confidence=0.95; entities=[]; refs: 271a200865ba4e61a0623000f74699ac
- **33.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1493, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:664; player_track_id="cpu-provisional:gga-1:blarglike:1493"; player_identity_confidence=0.95; entities=[]; refs: 241289f594fe4570b34e62c93fdf658f
- **33.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1501, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:668; player_track_id="cpu-provisional:gga-1:blarglike:1501"; player_identity_confidence=0.95; entities=[]; refs: fb30fbf91629403d92a8b3cf71406376
- **33.80s | G2** Lifecycle active->failure; obs=gga-1:blarglike:676; state="failure"; refs: 265125f9b5c64092b2dcffe3a4371700
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:676; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 8c916b889a1d4cd2b5e062ee0bc8a117
- **34.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: a0b692eb0ada44c4bfe86c7610d8eee4
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:680; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 39.0s; refs: b30d055d64354fe78a83d46f651db30d, 0aa8e3a65d604217adc59db2d00ebe43, c6dbe5082b4a47e991900f6cbba443f9, +23 trace refs
- **34.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9ed23923076458aacd0b4aa5e2935d8
- **35.00s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:700; state="uncertain"; refs: 5cb2aad2a4be496aba1028fedf501337
- **39.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:784; state="active"; refs: cc7a6984ca2b440797ab473b40d08abe
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:784; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 5aad158e9d594cedbfbebb950b96967e
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2f3d5178c01e4b159e1b4e8c6e295581
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 39.8s; refs: 4202743a96ce49e9a01abff7b7cfa28d, 833caf6fead744308e5f154ed2709b70
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 755dc93b27f747c2bdff544eeb3b2287
- **39.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 9687783f270d40b39bf3dc052f75bf5d
- **39.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e956596d37334772a5df3c9ecd5a9387
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:800; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 51 times through 50.4s; refs: 612888534c254314b7aaa5abc55bd102, 0325b9686df7412d998be9f6ce27d0ac, 403f43c04a3048909f8a036baa07cf8e, +48 trace refs
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 970f2fbf206c4c82bb503598c9ec6d4b
- **40.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ee4ad0ee4732469cba11300c7d032caf
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1758, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:1758"; player_identity_confidence=0.0; entities=[]; refs: 9d2ca48ca6914d6aaf9eaa03d6e95da4
- **40.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1758, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:808; player_track_id="cpu-provisional:gga-1:blarglike:1758"; player_identity_confidence=0.0; entities=[]; refs: 7daf32aeb1bf4ff7aa6b9ca70e55f6a7
- **40.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1758, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:812; player_track_id="cpu-provisional:gga-1:blarglike:1758"; player_identity_confidence=0.0; entities=[]; refs: d58b5e91f30f48a7a4fb73f8ab849aa8
- **40.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1830, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:816; player_track_id="cpu-provisional:gga-1:blarglike:1830"; player_identity_confidence=0.38; entities=[]; refs: 84baa9764dcd4fb4b7cb6378901a495b
- **41.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1830, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:820; player_track_id="cpu-provisional:gga-1:blarglike:1830"; player_identity_confidence=0.48; entities=[]; refs: 5305c83bf077496a9b7319c2eff08f3b
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1858, identity=0.82, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:1858"; player_identity_confidence=0.82; entities=[]; refs: 99d49d2f9f0549f3a625cdd6dd378eb3
- **41.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1858, identity=0.82, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:828; player_track_id="cpu-provisional:gga-1:blarglike:1858"; player_identity_confidence=0.82; entities=[]; refs: b842345fff0042f78ef82505fab06552
- **41.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1858, identity=0.65, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:832; player_track_id="cpu-provisional:gga-1:blarglike:1858"; player_identity_confidence=0.65; entities=[]; refs: fe3319327610487c97f75c6cf3e31955
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4ba6f958ae0748dd9c09a277e789af65
- **42.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1856, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:840; player_track_id="cpu-provisional:gga-1:blarglike:1856"; player_identity_confidence=0.64; entities=[]; refs: ca8fa4da856946ff962600437f982b84
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1856, identity=0.61, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:1856"; player_identity_confidence=0.61; entities=[]; refs: 2f52dfe404364da090b7d49100bf56c4
- **42.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1856, identity=0.64, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:852; player_track_id="cpu-provisional:gga-1:blarglike:1856"; player_identity_confidence=0.64; entities=[]; refs: 4587ae884626449a8623df597ae72ce8
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 20e8e4c4d8c24fc4ba0127f079d94242
- **43.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:860; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 74dd7862b58248f1820692b5b238a201
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4a85e9d550724f73a2193947cc4530ae
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4e44a9c5ad774edaabdbfe2807fba7ef
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f3e19073e995450681c50b0323cac4e0
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 87e856ab285545dab7c52176289abe8a
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6357551d6c0f4f6b912b2f786f668380
- **44.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:892; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.3; entities=[]; refs: 4e7d4886e9dc4a5ea7943005ef5cc7d4
- **44.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1946, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:896; player_track_id="cpu-provisional:gga-1:blarglike:1946"; player_identity_confidence=0.3; entities=[]; refs: 2c594e5c7eed408e8e3e57c280b291a6
- **45.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2009, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:904; player_track_id="cpu-provisional:gga-1:blarglike:2009"; player_identity_confidence=0.3; entities=[]; refs: 8037bdcc10ec4ce3b08b385bfd2b88b9
- **45.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2018, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:908; player_track_id="cpu-provisional:gga-1:blarglike:2018"; player_identity_confidence=0.3; entities=[]; refs: 96e1badbfacb449ca9d3aad5a172c575
- **45.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2030, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:912; player_track_id="cpu-provisional:gga-1:blarglike:2030"; player_identity_confidence=0.3; entities=[]; refs: 6d207ece441244218d062d9b45fe6993
- **45.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2038, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:916; player_track_id="cpu-provisional:gga-1:blarglike:2038"; player_identity_confidence=0.3; entities=[]; refs: b78ac3f993be4975bf34b5dbfb256dba
- **46.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2046, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:920; player_track_id="cpu-provisional:gga-1:blarglike:2046"; player_identity_confidence=0.3; entities=[]; refs: cd913c7081e64cfdb10717bf2d1186ed
- **46.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2058, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:924; player_track_id="cpu-provisional:gga-1:blarglike:2058"; player_identity_confidence=0.3; entities=[]; refs: a8fbdd205c0d4410a3a617ad1d190698
- **46.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2069, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:928; player_track_id="cpu-provisional:gga-1:blarglike:2069"; player_identity_confidence=0.3; entities=[]; refs: b641797011ed49659d624f62bee149d4
- **46.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2081, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:932; player_track_id="cpu-provisional:gga-1:blarglike:2081"; player_identity_confidence=0.3; entities=[]; refs: 2c0f1fda39ee4d3abab513a4c4d6e9d9
- **46.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2092, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:936; player_track_id="cpu-provisional:gga-1:blarglike:2092"; player_identity_confidence=0.3; entities=[]; refs: f76a5822766445a6aa533c402f5b01ab
- **47.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2106, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:940; player_track_id="cpu-provisional:gga-1:blarglike:2106"; player_identity_confidence=0.3; entities=[]; refs: dc9918bf961740a087a6a80b5fedd18e
- **47.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2117, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:944; player_track_id="cpu-provisional:gga-1:blarglike:2117"; player_identity_confidence=0.3; entities=[]; refs: 6a3c228d42e14be8b5852f655fccce6e
- **47.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2069, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:948; player_track_id="cpu-provisional:gga-1:blarglike:2069"; player_identity_confidence=0.3; entities=[]; refs: f3e71a3831bc4fe09b715ee0e2b772c8
- **47.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2136, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:952; player_track_id="cpu-provisional:gga-1:blarglike:2136"; player_identity_confidence=0.3; entities=[]; refs: 9ba4909cd5a847d08ed05508339e32ad
- **47.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2069, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:956; player_track_id="cpu-provisional:gga-1:blarglike:2069"; player_identity_confidence=0.3; entities=[]; refs: 47ce827e83f3428db572290815154912
- **48.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2069, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:960; player_track_id="cpu-provisional:gga-1:blarglike:2069"; player_identity_confidence=0.3; entities=[]; refs: 0476bc4caae844b3a027010397a310e8
- **48.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2158, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:964; player_track_id="cpu-provisional:gga-1:blarglike:2158"; player_identity_confidence=0.3; entities=[]; refs: a5d51d168be346e5a0779790b27b6eef
- **48.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2168, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:968; player_track_id="cpu-provisional:gga-1:blarglike:2168"; player_identity_confidence=0.3; entities=[]; refs: 6a8056781ff64fa9b204f409965b1f60
- **48.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2177, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:972; player_track_id="cpu-provisional:gga-1:blarglike:2177"; player_identity_confidence=0.3; entities=[]; refs: bec8a099861e41219332ef2efbb6ab5a
- **48.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2186, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:976; player_track_id="cpu-provisional:gga-1:blarglike:2186"; player_identity_confidence=0.3; entities=[]; refs: b48a8a3a2c3c4523ad86d8f1254eb69f
- **49.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2198, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:980; player_track_id="cpu-provisional:gga-1:blarglike:2198"; player_identity_confidence=0.3; entities=[]; refs: d1928fb252c749ee91c4eacc4cee689d
- **49.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2209, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:984; player_track_id="cpu-provisional:gga-1:blarglike:2209"; player_identity_confidence=0.3; entities=[]; refs: d796bb174ed84a55b2fa8926cedb7848
- **49.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2198, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:988; player_track_id="cpu-provisional:gga-1:blarglike:2198"; player_identity_confidence=0.3; entities=[]; refs: 3e0d6a6b29564e919ec9a2a0aae13d8c
- **49.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2227, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:992; player_track_id="cpu-provisional:gga-1:blarglike:2227"; player_identity_confidence=0.3; entities=[]; refs: 7bea50a19c6c4d528eb46e1263569e76
- **49.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2238, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:996; player_track_id="cpu-provisional:gga-1:blarglike:2238"; player_identity_confidence=0.3; entities=[]; refs: e046ba4c0a224fc68d07749b128529d8
- **50.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2246, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1000; player_track_id="cpu-provisional:gga-1:blarglike:2246"; player_identity_confidence=0.3; entities=[]; refs: 7c402e9a0c7040b2b35dac3576a4e009
- **50.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2254, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1004; player_track_id="cpu-provisional:gga-1:blarglike:2254"; player_identity_confidence=0.3; entities=[]; refs: ddbce59aea604b0982ed61be1f87555f
- **50.60s | G2** Lifecycle active->failure; obs=gga-1:blarglike:1012; state="failure"; refs: 2bb6fac4bb5d4b249fa184e53a8d9640
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: df0ecfb3b4d84e1390f567beb49b058a
- **50.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 48330e29c0b940459d57a1c952fb3214
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1016; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 55.8s; refs: 8d493f49b7224ff3ae16abfdb41e62d0, 7ddda764a28344109d80dd9e150186ee, 1ef1f8c7017a40848ced1a5740b457ec, +23 trace refs
- **51.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44e3d7fb984d4c4b864a9e3e23db8847
- **51.80s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:1036; state="uncertain"; refs: fbddc953305d4def9763708325c53219
- **56.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1120; state="active"; refs: a4ce549e0cb149bdabab8d4c270cf7e8
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1120; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: cba9111f408c4251afc5e78ad6f72d53
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3a62ab26cba549cb8e7ba17ae68d4057
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1128; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 56.6s; refs: 83920af7b3bb43be8ce7a6137325f483, c140b37ad5f04a6283bf44276af90931
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9f65c07b102f423884b5c3ba8a098806
- **56.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a8a783cc7b6749169cfb12fc154ef860
- **56.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 971f43b9ab224ed3abdef074c2a6d6bd
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1136; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 59.8s; refs: 01a2a3278903411c889d7e2be20fa9c5, a120867f77d4465397ec9f05ad537949, f124313e16c949bda9d1dad367770a04, +13 trace refs
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ffdd4e972caa43f6bd84b559eb4f8371
- **57.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7f23197d302944b4af35c7d5c895e5d9
- **57.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2506, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1140; player_track_id="cpu-provisional:gga-1:blarglike:2506"; player_identity_confidence=0.0; entities=[]; refs: f542ea51a31d4a4dbf61c42e3aa10419
- **57.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2506, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1144; player_track_id="cpu-provisional:gga-1:blarglike:2506"; player_identity_confidence=0.0; entities=[]; refs: 10b2b5d05a434e40a6faf3af8226aea9
- **57.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2506, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1148; player_track_id="cpu-provisional:gga-1:blarglike:2506"; player_identity_confidence=0.0; entities=[]; refs: ff0105d085ac4774931c5608559b0bc3
- **57.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2578, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1152; player_track_id="cpu-provisional:gga-1:blarglike:2578"; player_identity_confidence=0.38; entities=[]; refs: ac3236fce1f24a26a89108bf35f9f5b3
- **57.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2578, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1156; player_track_id="cpu-provisional:gga-1:blarglike:2578"; player_identity_confidence=0.48; entities=[]; refs: 807c4cb3fee94a91b6dd97ebea53fbfe
- **58.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2606, identity=0.82, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1160; player_track_id="cpu-provisional:gga-1:blarglike:2606"; player_identity_confidence=0.82; entities=[]; refs: 17d059cff2c14a869e42c24382043dcd
- **58.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2606, identity=0.82, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1164; player_track_id="cpu-provisional:gga-1:blarglike:2606"; player_identity_confidence=0.82; entities=[]; refs: 910eb15df1a849dcb58dc24985289b9c
- **58.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2606, identity=0.65, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1168; player_track_id="cpu-provisional:gga-1:blarglike:2606"; player_identity_confidence=0.65; entities=[]; refs: f5a031f4e490437684c1388ff755ff44
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9a82ac601dc0486db83649b507689602
- **58.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2604, identity=0.64, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1176; player_track_id="cpu-provisional:gga-1:blarglike:2604"; player_identity_confidence=0.64; entities=[]; refs: bd4dffac34fa4e56ac06e6ab12208a20
- **59.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2604, identity=0.61, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1180; player_track_id="cpu-provisional:gga-1:blarglike:2604"; player_identity_confidence=0.61; entities=[]; refs: 0df5758b5c9344cea07e6756f46e4557
- **59.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2650, identity=0.61, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1184; player_track_id="cpu-provisional:gga-1:blarglike:2650"; player_identity_confidence=0.61; entities=[]; refs: deea251303584bdab099a23eb7a4c3f0
- **59.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2659, identity=0.61, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1188; player_track_id="cpu-provisional:gga-1:blarglike:2659"; player_identity_confidence=0.61; entities=[]; refs: 4c21bbb9a8a4408aad11ac3ba9155bd3
- **59.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2668, identity=0.61, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1192; player_track_id="cpu-provisional:gga-1:blarglike:2668"; player_identity_confidence=0.61; entities=[]; refs: ab01442e6eb04f819027d48d33e5d4d4
- **79.11s | G4** Inputs released during interruption; refs: 980548a26da1497b80f2674ca60be44b

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `43.544s`; investigation duration this resume: `60.606s`; cumulative investigation duration: `60.607s`; per-issue limit: `30s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `45.862s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:long_inter_dispatch_gap | timed_out | timed_out | 30.334 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |
| blarglike:visual_quality_not_assessed | timed_out | timed_out | 30.273 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |

Codex reported 2 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


