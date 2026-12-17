# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.94-lumine2-cpu-restartable-attempt-lifecycle", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 15.301563020329922, "source_observations_complete": true, "updates": 220}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7379c87d36d6473c8a027d4a662dfbef` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ab1d3bfd1afc42f0bdbe78edb933ada5` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a00581eea64a440eaebafab9f2aa07e8` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e64ef39e14a1413c9b743d48647279d0` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `48d61abe6d524b428a41a4a795fe26c3` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1d1126d9d9214ce39a59a10f28db7832` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `feddb7ea93544158ac045e19afb4fb3f` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7bc76393842b482da3b3cf8444b5bae5` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4eb8eb21d15d46e2a49171f73118488e` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8b40d9397e1343cda4b2a02be6744337` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `79ad5ab49dde487f8cedda08d236a1ef` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e4062482c9f943e0aa1fed013be4ae7e` at `3.4s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 6, "motion_identity_observations": 6, "physical_input_events": 224, "semantic_identity_observations": 0, "spatial_updates": 220}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9ee0a6dd0a994d659a7ea9c755c1aa57` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f447d77d94bc43fc9317d4dd90e716f4` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ae91bb7aab03451d87688bf9a7094b8e` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0e392e1fc6784f878e57693e06b1e05b` at `27.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `06f2604543e54292a512f0fcc03b4f40` at `28.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `650c8dcd067e4c32bb7985012021e3e6` at `28.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-94-restartable-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.92-lumine2-cpu-preserved-action-coverage"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4384, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 53, "inference_events": {"count": 53, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.830302707006922, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008849865000229329, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 3, "samples": [6, 7, 8]}, "http_request_latency_s": 0.47936952198506333, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006264525989536196, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 10]}, "http_request_latency_s": 0.3752248019736726, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004475954017834738, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.3961498120042961, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006189374020323157, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [11, 14]}, "http_request_latency_s": 0.4029632240126375, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005487697024364024, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [11, 14]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 53, "owner_transitions": {"count": 7, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:260", "reason": "lifecycle_failure", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:288", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:508", "reason": "lifecycle_failure", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:536", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 10049031, "dropped": 0, "dropped_essential": 0, "events": 4324, "finalized": true, "flush_complete": true, "flush_duration_s": 0.002210547012509778, "instrumentation_overhead_s": 0.5591655735333916, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 246, "saturation": 0, "serialization_s": 0.10662029002560303, "total_instrumentation_overhead_s": 0.5591655735333916, "trace_bytes": 10049031, "trace_writer": {"bytes_written": 10049031, "dropped": 0, "dropped_essential": 0, "events": 4324, "flush_complete": true, "flush_duration_s": 0.002210547012509778, "instrumentation_overhead_s": 0.5591655735333916, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 246, "saturation": 0, "serialization_s": 0.10662029002560303, "total_instrumentation_overhead_s": 0.5591655735333916, "trace_bytes": 10049031, "write_errors": 0, "writer_busy_s": 0.2857694826088846, "writer_terminated": true, "written": 4324}, "write_errors": 0, "writer_busy_s": 0.2857694826088846, "writer_terminated": true, "written": 4324}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 290, "mean_s": 0.067858, "p95_s": 0.0762, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 290, "mean_s": 0.07356985458363538, "p95_s": 0.10618089200579561, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 290, "mean_s": 0.15734, "p95_s": 0.1968, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 3, "trace_errors": 3}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `21bfa0d9716640c2aedb93d7ebe9b450` at `47.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `db9105466af84cb789f3632d5f4d26b1` at `53.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `519b7c6ead524b378c0d8137971a6bee` at `57.0s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 52, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 53, "successful_responses": 12, "valid_empty_actions": 40, "valid_empty_requests": 40}`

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
Value: `{"blarglike": {"decision_count": 290, "lifecycle_owner_samples": 290, "lifecycle_samples": 290, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 289, "delta": 290, "effective_actions": 579, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}, {"effective_actions": 579, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 290}]}, "blarglike": {"completed_actions": 289, "completed_execution_ids": {"count": 289, "samples": ["00fabacf341b42e8a5156b65782b9ece", "016f77ffb4444df4b62d88ae43b6e137", "02d5d9c8e71e4fada99926316b283c91", "03ba0be8a266433fb31299853dc47de8", "0523115ef7bf487684004fdaaf6f1f43"]}, "completed_programs": null, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 65, "samples": ["016f77ffb4444df4b62d88ae43b6e137", "0774023327954a3588fb2a79dc9137ae", "09012015d5044a8095c7a549132edafd", "0c055a428ab44565bd0e23c91c465ff4", "0e8590a180f345cf83f9b6cf763b9498"]}, "cpu_opportunities": 225, "cpu_suppressed_by_lifecycle": 225, "dispatched_actions": 224, "effective_actions": 579, "effective_minus_traced_completed": 290, "physical_execution_ids": {"count": 224, "samples": ["00fabacf341b42e8a5156b65782b9ece", "02d5d9c8e71e4fada99926316b283c91", "03ba0be8a266433fb31299853dc47de8", "0523115ef7bf487684004fdaaf6f1f43", "05d1b9b1b94141ea93f2ee64f544d7e1"]}, "physical_inputs": 224, "selected_action_decisions": 290, "selected_decisions": 290, "selected_execution_ids": {"count": 290, "samples": ["00fabacf341b42e8a5156b65782b9ece", "016f77ffb4444df4b62d88ae43b6e137", "02d5d9c8e71e4fada99926316b283c91", "03ba0be8a266433fb31299853dc47de8", "0523115ef7bf487684004fdaaf6f1f43"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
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
Value: `{"blarglike": {"fraction": 0.15151515151515152, "lifecycle_s": 59.400000000000006, "observed_s": 9.000000000000002}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.400000000000006, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"v10-2-94-restartable-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 290 | 217.48 | 0.07356985458363538 / 0.10618089200579561 | 290 / 0 | 290 / 0 | 0 | 0 | 290 / 0 | 224 | 0.18120685216932284 / 0.2068286019784864 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 290 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 224}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 290 | 0.07356985458363538 / 0.10618089200579561 | 290 / 0 | 290 / 0 | 290 / 0 | 224 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 290 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/290 | 0.0% | no attributable action-effect or objective-progress evidence (290) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 0 / 0 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 142 | 0 / 0 | 93 | 93 | 0.0 | 0 |
| 60.0–80.007204205991 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `87b7188848d64eb8b45ec959ae1ddc1b` |
| 1.2 | 0 | 0 | 0.0 | 0 | `d001d887b69e45e18e61087b883b6b2c` |
| 2.2 | 0 | 0 | 0.0 | 0 | `7f48c82bcb7142ed830fbb2b0851c424` |
| 3.2 | 1 | 1 | 0.0 | 1 | `0547c49baad24efeb0a3332830ff2aa5` |
| 4.2 | 1 | 1 | 0.0 | 0 | `64d5007febf8427d9e48446231a8d962` |
| 5.2 | 1 | 1 | 0.0 | 0 | `f024a1e799464e1fa2169fcd7fe7069a` |
| 6.2 | 1 | 1 | 0.0 | 0 | `66e3c3ad91df40d2a4c00d502355442a` |
| 7.2 | 1 | 1 | 0.0 | 0 | `ca557b71f30b486e8e7344db59f3f7e5` |
| 8.2 | 1 | 1 | 0.0 | 0 | `893330b1258849e9868324a3c88d4b73` |
| 9.2 | 1 | 1 | 0.0 | 0 | `30c59e1a7c2e4b57be603f4aabf28fcd` |
| 10.2 | 1 | 1 | 0.0 | 0 | `23fbfc27e1db411e9a828ae3b6043b6f` |
| 11.2 | 1 | 1 | 0.0 | 0 | `73458f9847e44b0196de3bbca4b5eb12` |
| 12.2 | 1 | 1 | 0.0 | 0 | `3ef1d00b0e684c9b9b9de558b97e162a` |
| 13.2 | 0 | 1 | 0.0 | -1 | `a210a861e1234aa8a1fdde8d5f401c2f` |
| 14.2 | 0 | 1 | 0.0 | 0 | `8020276775084259af15f727dd10e9fa` |
| 15.2 | 1 | 1 | 0.0 | 1 | `2d52448cd12540b0bda1d35020d35735` |
| 16.2 | 1 | 1 | 0.0 | 0 | `1b3f8a098cb14c0ca2fa6633188c6660` |
| 17.2 | 1 | 1 | 0.0 | 0 | `e01f7ad360634db4b8f626949a8318c8` |
| 18.2 | 1 | 1 | 0.0 | 0 | `b338effb9d5b4360b40198205ee88218` |
| 19.2 | 1 | 1 | 0.0 | 0 | `71988c7976434e5081a1f78e2c4faeb1` |
| 20.2 | 1 | 1 | 0.0 | 0 | `772bbb4187e5417196f089115c959baf` |
| 21.4 | 1 | 1 | 0.0 | 0 | `abeea85e7c6344d083c5afd21a12d97c` |
| 22.4 | 1 | 1 | 0.0 | 0 | `40e4e9163a18446b9facea5f42b8d01d` |
| 23.4 | 1 | 1 | 0.0 | 0 | `7ceabd0a8345462e992d8e19d8dbecd1` |
| 24.4 | 1 | 1 | 0.0 | 0 | `d6f1ae28571348c6a8b950be4908c132` |
| 25.4 | 1 | 1 | 0.0 | 0 | `b68e7f9e531b4945933d1a2a1e7b72f9` |
| 26.4 | 0 | 1 | 0.0 | -1 | `74887d98c55849d3af7db9e3c7071265` |
| 27.4 | 1 | 1 | 0.0 | 1 | `e5bbe2cbad524cd3b2ba7ebcf4934ec5` |
| 28.4 | 1 | 1 | 0.0 | 0 | `757f9f4012f84e2f94c6d391908b3de0` |
| 29.4 | 1 | 1 | 0.0 | 0 | `618029b2170f43ee8af41b6c19bbad06` |
| 30.4 | 1 | 1 | 0.0 | 0 | `1a3cdd10afde467a848b3da0418491ea` |
| 31.4 | 1 | 1 | 0.0 | 0 | `6efacdbf895846f7a3c1be0868df39c6` |
| 32.4 | 1 | 1 | 0.0 | 0 | `bc90ddb7ab664ccaa0b1b5ff9def1984` |
| 33.4 | 1 | 1 | 0.0 | 0 | `a7cdd7df8941470c970244b5abfdaede` |
| 34.4 | 1 | 1 | 0.0 | 0 | `347f27135bfe412486399aff70de5932` |
| 35.6 | 1 | 1 | 0.0 | 0 | `d34f1e405a1d4b2b9bb9712c1daeed96` |
| 36.6 | 1 | 1 | 0.0 | 0 | `9ee364da45e04c3dab647b7aaa160ebf` |
| 37.6 | 1 | 1 | 0.0 | 0 | `d1187ebcadd74ec78ef5be5c2958588f` |
| 38.6 | 0 | 1 | 0.0 | -1 | `178274e4bda74351b0eee48345a505a5` |
| 39.6 | 0 | 1 | 0.0 | 0 | `a8753cc2c4ca4df084c93abb9576a317` |
| 40.6 | 0 | 1 | 0.0 | 0 | `4cba03d6909048349336009b6b611344` |
| 41.6 | 0 | 1 | 0.0 | 0 | `d4600805167f4cfcb049532ae7c0011c` |
| 42.8 | 0 | 1 | 0.0 | 0 | `2f0706e53bd840fc96f2f4ca3ef35a5d` |
| 43.8 | 0 | 1 | 0.0 | 0 | `ecd62b796df941be8374f8c443effc7b` |
| 44.8 | 0 | 1 | 0.0 | 0 | `dfa8d6dabc9448a2b5dd2ef68d9d4abe` |
| 46.0 | 0 | 1 | 0.0 | 0 | `d9dfea2f259044039fb86b4d0f03edeb` |
| 47.0 | 0 | 1 | 0.0 | 0 | `bd79c54f6d3540628b092cf21fabad34` |
| 48.2 | 1 | 1 | 0.0 | 1 | `93da879f2d0549fcb3f9321c2337c14c` |
| 49.2 | 1 | 1 | 0.0 | 0 | `5d2831d977b04db3a809d7e78ffde2b4` |
| 50.4 | 1 | 1 | 0.0 | 0 | `e736ba35216145caaeb0266110c27030` |
| 51.4 | 1 | 1 | 0.0 | 0 | `56e5d13956384d939702b366961b2f9a` |
| 52.4 | 1 | 1 | 0.0 | 0 | `029fcbc01e1a4704a83674bd7b4b20ed` |
| 53.6 | 1 | 1 | 0.0 | 0 | `73aba51009c74fd98674ecaa9f5a3e13` |
| 54.6 | 1 | 1 | 0.0 | 0 | `8dae5679a7064887b559ac128fbb6ead` |
| 55.6 | 1 | 1 | 0.0 | 0 | `ee710ed09e7e4864a6e4a21b51e41885` |
| 56.6 | 1 | 1 | 0.0 | 0 | `344be4a8173b4ecf9221322bdf1b9985` |
| 57.8 | 1 | 1 | 0.0 | 0 | `396c80670b604a049c8852bf027bc1da` |
| 58.8 | 1 | 1 | 0.0 | 0 | `b368f5680bb247da9fe61d04f85e2992` |
| 60.0 | 1 | 1 | 0.0 | 0 | `d177449137bf40518feca7814fd9eac3` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=290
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
| blarglike | 224 | 5 | 43 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 22 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=22.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-94-restartable-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 4815164c1bcf40eea23a406da5fa46b9
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 03921dddb62349a3bdaa3fd841c8f7e9
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4824c504b7ca48c688da6b25dfd597f3
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 6e782e93627b42fba9ec77de6aadfee7
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: bd651ccea1a54fc7af75d6675e5d0272
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ed9476f8b75048edb641577fe441170b
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 7b4d3df59f304fcfb711d068139f0e80, 4d8f6eed98df4232a99aee21f2cb36a6, 1069722bc6894e98acef96aa5263a6a1
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6ea4504026145bc82120e28783d9cb5
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: ea7fd4a940ba4660b636e7e7a2ee43af
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.4s; refs: d7c86fbf285d4e0f8ba9d0330da6b57a, c0a86ccc48f04b99add7fe62b311c674
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7379c87d36d6473c8a027d4a662dfbef
- **1.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 53b0f4fa557445b6ae341e006fc49f0d
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ef1657170e0341a589946e9da7515835
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ab1d3bfd1afc42f0bdbe78edb933ada5
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: f3fea1aac8d64c5083bf01d67bae0b42, 382747696a15405881899e85468d029c
- **1.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.38; entities=[]; refs: a00581eea64a440eaebafab9f2aa07e8
- **1.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: fd63e516166a408fa30c12fb6622d12f
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.32, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.32; entities=[]; refs: e64ef39e14a1413c9b743d48647279d0
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 028f5ba01e504926a341026d79e70bce, b88b47a6a9b34a4abb4488b137c02ac1
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.32, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.32; entities=[]; refs: 48d61abe6d524b428a41a4a795fe26c3
- **2.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c9ab7203a9b8424b82a4dfa52e509286
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.5; entities=[]; refs: 1d1126d9d9214ce39a59a10f28db7832
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 12.8s; refs: d589a95eb09a45d8a64c9e7151831477, b3ab11dd3ff44a4e8da870889aaf96a1, 412c25d0dc30474f953bddd044fe8999, +50 trace refs
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.50, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.5; entities=[]; refs: feddb7ea93544158ac045e19afb4fb3f
- **2.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e1497a0ea7e44da3a13e89e4add06d73
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.50, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.5; entities=[]; refs: 7bc76393842b482da3b3cf8444b5bae5
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:84, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:84"; player_identity_confidence=0.53; entities=[]; refs: 4eb8eb21d15d46e2a49171f73118488e
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:84, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:84"; player_identity_confidence=0.53; entities=[]; refs: 8b40d9397e1343cda4b2a02be6744337
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:76, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:76"; player_identity_confidence=0.5; entities=[]; refs: 79ad5ab49dde487f8cedda08d236a1ef
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:76, identity=0.50, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:76"; player_identity_confidence=0.5; entities=[]; refs: e4062482c9f943e0aa1fed013be4ae7e
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:76, identity=0.52, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:76"; player_identity_confidence=0.52; entities=[]; refs: a1d4b7c2644c4042be9ce6c2b8a50a7a
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:76, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:76"; player_identity_confidence=0.52; entities=[]; refs: eb738c90da104d318497f522e645e59e
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:76, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:76"; player_identity_confidence=0.52; entities=[]; refs: a2bc9b3971f545bfaa9d7671e2702399
- **4.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 00f5fc03314249959ebc0d89b9fe68ab
- **4.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:92; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e8c3af9970c84d059b13385fa7b15470
- **4.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:96; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2f7b1a3494b84e258c1140c64c8efd99
- **5.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 77c4122c2d604490b5f952cd4930bd8f
- **5.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ab5b4421b69d42f7b2868ad81ab7b696
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 49534a2a003a4a9eac8edc640eb7bad8
- **5.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ca7372230842462c81847bd705b79589
- **6.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:124; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b93be6a0db604496865646950aa0d280
- **6.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b8f50b6b9dc94354a601aa96b6d1ab39
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0e36f54b9012477c9f101cd06c433d47
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e6b3acaca39345ecbcfc6cd328e522f5
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4e09c1b8aa9f447db510f117fb6f1cce
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 423618cfc03443acb754a44d59f5948f
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c11b0e74f5054440a2dbe6d4a1335561
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 61f9fe28e2554d19a6a69dff052ded8a
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 39741b7a67ce434abf504cbe1a1270e8
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0d117b297e4a4063bbf7f1b50a757ed7
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 36a71a697bfc4d3792c45363faed7467
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: dba54df454454dd9a24d0342ad8024b8
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 90f1193053d149fb9cd57381c4854813
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b92fede6dc304dc2b9a9c6d6896a4396
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b03aaff8369e46d687d2a0c187442593
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 16016d67c01b487bb00d956a87847390
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 54e13cbb90d2424ab860e968213462f8
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: eb9a2b270245470ba8aef639bb406a7e
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6fe4a66628f94377ba71a94025bba45e
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: eec5cb78a6fe4771ae22d339bee19f5a
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6e62fcaac17a4f7fa45aa2316fef3198
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f306806296f847cd9967e54ba6494a70
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 846d1574ccb1425884f166fd7c06fb07
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: efdb59960fdb406d801e0bca089a7923
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5a44c0781aa041a8835552cd4df184bc
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 190577c8a7e44ae49d9b1eec307ff4c8
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e3efcc7848eb49d8a1dbdf4abbc79102
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a44bc6667bc74adbb97410d5a8a0ef6c
- **13.00s | G2** Lifecycle active->failure; obs=gga-1:blarglike:260; state="failure"; refs: 78055a84e45d47369f9d5810941a6d64
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:260; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 121af97884d5474a8588837a8ee994a1
- **13.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: dcb9cf70188d49288e54bd136e00c744
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:264; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 14.2s; refs: 55eb8d7386a74baa8bd02ad20f9c04ed, f52fe3673c444017a2beaf19c2799ee0, 81328c1e40534ac4abf2c7c8d9b5b833, +3 trace refs
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9bab12c36915479eb8a20b66b77b4a47
- **14.20s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:284; state="uncertain"; refs: 392704b71d6740d0bce4b9aa45586bce
- **14.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:288; state="active"; refs: 8152758b2ba249f68993d8bbc179442e
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 25.2s; refs: e35aec1aa4ab47bb8b62493b1c0ca3af, bf32505e50a74b758b9695738ffe464b, f1b54717eeea4cc1a933fd7934e136ed, +51 trace refs
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7823743f591142d68acf37a1c884052c
- **14.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 60c3e3fbb6b8401ab958f088743cffe9
- **14.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e888b2ca11a44388adfd3f4a17f79e88
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:674, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:674"; player_identity_confidence=0.31; entities=[]; refs: d89024ecea8946c78643a28f37fffac8
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:674, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:674"; player_identity_confidence=0.14; entities=[]; refs: a4df2824ba4d46d49ae9c778312f670b
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:663, identity=0.36, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:663"; player_identity_confidence=0.36; entities=[]; refs: 2986e29ac80d43cdb9e3fd9178a746b8
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:663, identity=0.60, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:663"; player_identity_confidence=0.6; entities=[]; refs: 7c57e76947a245a1904e5eaaf06d449a
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:663, identity=0.70, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:663"; player_identity_confidence=0.7; entities=[]; refs: 9ee0a6dd0a994d659a7ea9c755c1aa57
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:663, identity=0.73, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:663"; player_identity_confidence=0.73; entities=[]; refs: f447d77d94bc43fc9317d4dd90e716f4
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:663, identity=0.73, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:663"; player_identity_confidence=0.73; entities=[]; refs: ae91bb7aab03451d87688bf9a7094b8e
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b5630a4c2b1149c5a55a154a22b40c01
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ef542164a131469f8fe319911707a5e4
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 452218c99be04683bd8f5658c20d18d8
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 128ef15232644675a4f2905d9279a128
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 50a230018db14b6eb0a3f14f070db13c
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 35c94d2141ad43518bcb2c48ccb0000e
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8fc5e79c8cb7410690b6f3e3a11c1f25
- **17.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:352; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f7c6dc5d68684cb9b189d0523541dc67
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 943e01c8dd6e48219e90b9b6ce349f9d
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 98fed0bdbffd47ee813b851d82f601dd
- **18.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:364; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: cb5f0853e3274529bcbb976e1ff1a9b9
- **18.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:368; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d160b90c2dd343b5b71d3841249d16b1
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d3bd3f71e1274e0c9d196d99213f7212
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b127c6f69ab94f97a10cd5a1ba737e41
- **19.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:392; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ac47023be7b5466c8ba9cc1aedda40fd
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8c2a4f8a5a17473984e9910c2d54ed70
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 02e05732c48649589116d3160fc7b621
- **20.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:404; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 08bf3614e51d40b39084d0f62fbe2444
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 87361fa7187d439a9f226c3f6e1135c2
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4062fc6d7d764ed7b5dd6ed36c64bf68
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f75130b4a519461e944a9f867948b359
- **21.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:428; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 807f56094f684c86910c52f4f453aaa8
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: dee8e7e6a8f747058da0b178d28748a6
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bf5e3d9f63514afcafc24422835f23db
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7cb4bd2f52264df5a0ecdaa57cbf8da3
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b362e3e06b2a4c5a8b7aadfb48e02cab
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 508b573e93c64926979d42b82bdb6d24
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3a956f6f1dee4e36bcf00bba2d8e0cf7
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e5e5483856f84ee78b7fb0d132460cc5
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 05d0cfb3da6e4f2d8b96373d312e13c3
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 51e6d3532b584d65a8b7056f3d3a1b37
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9805374782e448549645b2d8aa51cf66
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2bf64aa2091f4454be5e057093c816a7
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 77eac2cf50d84420bdb28a80da52db01
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 82bd8f3e897541ed87f652fd8d5c9c4d
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f1883aff23704496bb9c45c50359241a
- **25.40s | G2** Lifecycle active->failure; obs=gga-1:blarglike:508; state="failure"; refs: ba31881d142e4590bc36b7e26f2497ce
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:508; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 0453f9a82a67462cb2bde02775ccc9d4
- **25.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: ac43cc01368242048931a5c05f698118
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 26.6s; refs: cc5a231af1f044558f0f551e19d673a6, 65507db76bb94857af7a0042ca8c4535, e5d1ae36601b4e3e9816253bb2ff2e37, +3 trace refs
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9cb9d59464004b93b26134a6124b4358
- **26.60s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:532; state="uncertain"; refs: af2100a1aa93497bba6576c950b3181e
- **26.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:536; state="active"; refs: d5107b5e9727423ba592738ee6af527b
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:536; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 37.4s; refs: 24d8e9f36bc14d93a3bf876ec4f9e7a4, 587a3762f6554c2fb431d1c453533dce, 40ce457f9e9744b295f8ef1a4e73ccc4, +50 trace refs
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5f07948d2c144adf80e2b1ba058c00f4
- **27.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e7294654179342bf9d998aa049dc4a6d
- **27.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d16025123459493980eaa37584a42b3c
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1252, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:1252"; player_identity_confidence=0.31; entities=[]; refs: 1b39802dcfe840259701de6f187101e2
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1252, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:1252"; player_identity_confidence=0.14; entities=[]; refs: 939b11cfcad444d68daf3d1dcde84604
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1233, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:1233"; player_identity_confidence=0.38; entities=[]; refs: 75aa5c10af0345beb2406dce43f296f3
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1233, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:1233"; player_identity_confidence=0.0; entities=[]; refs: 811143f27ad14a8093709d17c4a3e9b9
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1249, identity=0.80, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:1249"; player_identity_confidence=0.8; entities=[]; refs: 0e392e1fc6784f878e57693e06b1e05b
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1249, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:1249"; player_identity_confidence=0.79; entities=[]; refs: 06f2604543e54292a512f0fcc03b4f40
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1249, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:1249"; player_identity_confidence=0.79; entities=[]; refs: 650c8dcd067e4c32bb7985012021e3e6
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4b5fe76fcc054e8a9c39ab67805914cd
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 35e6effbdc8d4f4683c5f38086c4d10b
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2fb6a72ff8134e27974d72494278fde7
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1810dbe1a8dd4a0b982a6c155ef08f71
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 227c4750321742dcb30506d5db3875c4
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0f386fa92f2444fe8bf420ca5103a54b
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3cc6be26a86843c9a1d8f5f2350a132e
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7b97f7112f314152a634988994083e67
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f8f77a620ff74d158551b985d41b1975
- **30.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:616; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c25e2796546b4e64a71fa0de6bc031c1
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4bb08fe56a5a483397dcb02ea3f4b637
- **31.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:636; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c197258c080e4a229e63a9e7be021374
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c3bd3b4bb7c649cc9d495afedd136875
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 21c432ee7a694dea90bc10d5d2bb41f5
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1c36e8fb10de40aa84f926b1fd9dfe4f
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 150013e269734849bb02ff0e9b1f3be8
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ef08cc85f8034d0e892d091ffc697f0e
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0c613a8b47c247c0abe3b79a87d645be
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7d4f850f20344890a1b4b8e8ce570cf5
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f24cf65ab25f4f5caefa8731d22a5d46
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4882ec60aea1452685536f6df63212fb
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 32d73c2b1fb14bd891f174a0573c70b0
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f6dc76b6cd194d3e9e2208cae9a4a051
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 991ac3502a884535ac5155112fe03b49
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 95b572a7e4534d1097abf284fd77c15e
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4dcd094bbe434609b5d6f40825f82938
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b43942e3d8a34a7f988884a8b714d707
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2cb7f020c33b42cfa7427b7f0a4d4ea2
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 24046b74e03a43b1862cb10c821d565e
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 32b2f0509b1b4c86ac71877922963717
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e05db61568a94ec48d6a22273b3b2142
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e860ea60f3514be2a77c3f29c60193eb
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 466587df19dd4da9b33602bbd9800f89
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8633cd59a5414c088e615ad52598bc07
- **37.60s | G2** Lifecycle active->failure; obs=gga-1:blarglike:752; state="failure"; refs: 1fd53d9100e04de38e7722f79591bad7
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 50fe03c820eb454c809e72044e8a5ba5
- **37.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 365a4b7eebc742519b801707e9854e64
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 46 times through 47.2s; refs: 4d34c99852a54dd29c35abb7583b249a, 2c0e385197b641518afba6dc3d0af924, c0c127604d8c4bae82b8c94aa830b17b, +43 trace refs
- **38.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 240ece1b8adc40bba65feec7a679ce81
- **38.80s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:776; state="uncertain"; refs: 4d77b7bc3fcf48b4ab761017a9aca269
- **47.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:948; state="active"; refs: d2f2288357c8436f8872e271d1ee0efe
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:948; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 5d6153c147914e0ab75fa7c0a5748da7
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7a414c7c07244ee5a07db678590f325b
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:956; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 48.0s; refs: 7ebb4408430d415a835f8f53c7f08f09, 6125378d9f654ebfa6c72423f0bfa84a
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7f2f6ef98a7d4303bb09bb2c37b4a0ab
- **48.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 53eb6f50ac674e2ebe1a0a2d5b01e834
- **48.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 34e4533214b8430985c2fce0ac06c740
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 11d662627cf1426ea0d1ab28709a7e7e
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:964; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 53.0s; refs: 4f4e9745a4b94cb2bcd944b7e57b9460, 634621b00665471eb6167dbde641d6dc, ee93fa6ba328435fb06fba0186317ef2, +21 trace refs
- **48.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 115ea8fdc7124cc8a367ab23c812044f
- **48.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2167, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:968; player_track_id="cpu-provisional:gga-1:blarglike:2167"; player_identity_confidence=0.0; entities=[]; refs: 4d8b36645d704373afd1d2bb1902df70
- **48.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2167, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:972; player_track_id="cpu-provisional:gga-1:blarglike:2167"; player_identity_confidence=0.0; entities=[]; refs: 52a7911cc81d456995e315bd18ed2c96
- **48.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2244, identity=0.26, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:976; player_track_id="cpu-provisional:gga-1:blarglike:2244"; player_identity_confidence=0.26; entities=[]; refs: 9d5a42bfda7347ee997be79d8e12c165
- **49.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2244, identity=0.26, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:980; player_track_id="cpu-provisional:gga-1:blarglike:2244"; player_identity_confidence=0.26; entities=[]; refs: 65d7de4008e94233a1d23142ccfdf52a
- **49.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2244, identity=0.26, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:984; player_track_id="cpu-provisional:gga-1:blarglike:2244"; player_identity_confidence=0.26; entities=[]; refs: d0aaa8f16e83480abb8ce1eb0a21e02b
- **49.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2258, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:988; player_track_id="cpu-provisional:gga-1:blarglike:2258"; player_identity_confidence=0.3; entities=[]; refs: 7e207fec7709425f9234d493fd61d323
- **49.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2285, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:992; player_track_id="cpu-provisional:gga-1:blarglike:2285"; player_identity_confidence=0.3; entities=[]; refs: e8780552b1164d31b8a1cfc6f058fdef
- **49.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2285, identity=0.30, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:996; player_track_id="cpu-provisional:gga-1:blarglike:2285"; player_identity_confidence=0.3; entities=[]; refs: 4c9ceac635474fe89bb1fbb81997b872
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: df4ec6f621dc4a4f9359486b33a7bb73
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4adda0023f6a40da95bf050eb3a4893c
- **50.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2319, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1012; player_track_id="cpu-provisional:gga-1:blarglike:2319"; player_identity_confidence=0.3; entities=[]; refs: 4c3b3f4fd592440698e706ad8dafd1f5
- **50.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2328, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1016; player_track_id="cpu-provisional:gga-1:blarglike:2328"; player_identity_confidence=0.3; entities=[]; refs: eff80622857f43669c3752919a8d7eaf
- **51.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2337, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1020; player_track_id="cpu-provisional:gga-1:blarglike:2337"; player_identity_confidence=0.3; entities=[]; refs: 8ead4a2d68cd457c8ed42563eac3386f
- **51.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2337, identity=0.30, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1024; player_track_id="cpu-provisional:gga-1:blarglike:2337"; player_identity_confidence=0.3; entities=[]; refs: 96862cff7ebc42e6a3d46dfd811064d5
- **51.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2337, identity=0.30, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1028; player_track_id="cpu-provisional:gga-1:blarglike:2337"; player_identity_confidence=0.3; entities=[]; refs: a6abeb8637504ba1ad7e50a0d41937f8
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0c0544d6061d4ac89d38a8a9f5938756
- **51.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2365, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1036; player_track_id="cpu-provisional:gga-1:blarglike:2365"; player_identity_confidence=0.17; entities=[]; refs: f3c2c1effd2f4f4fa4a44ee8cebfb1ef
- **52.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2365, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1040; player_track_id="cpu-provisional:gga-1:blarglike:2365"; player_identity_confidence=0.17; entities=[]; refs: 7a4294cfdd6d4096b4157e49886c856a
- **52.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2365, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1044; player_track_id="cpu-provisional:gga-1:blarglike:2365"; player_identity_confidence=0.17; entities=[]; refs: 04f83a32b3b1495fb51080b61c316459
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2403, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:2403"; player_identity_confidence=0.17; entities=[]; refs: ede8a07ad9534d13b1c584c703f0681d
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2412, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:2412"; player_identity_confidence=0.17; entities=[]; refs: 862e3587b3724c7cb8eeb76a330dd3d5
- **52.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2412, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1056; player_track_id="cpu-provisional:gga-1:blarglike:2412"; player_identity_confidence=0.17; entities=[]; refs: ed33a8a3298b4eefb8f4be9e0e4e300d
- **53.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2412, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1060; player_track_id="cpu-provisional:gga-1:blarglike:2412"; player_identity_confidence=0.17; entities=[]; refs: 0d5eb6bff5744c9fbc7d2c39859d7e42
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1064; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 5cc09b59634d47d897fb351cea488d19
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9048796164164a4bbc52af51ba849718
- **53.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bbf413eb6b71451a9bb96ea9255478ee
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1072; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 17 times through 56.8s; refs: 51bdf78c4efe44a78c29ac910f9cbc5d, ab01bef5d22146c8aa1ff4bf245519b8, 3cd0e4763dd14bb7b47d9cde92ca9773, +14 trace refs
- **53.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2443, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1072; player_track_id="cpu-provisional:gga-1:blarglike:2443"; player_identity_confidence=0.17; entities=[]; refs: a62c18abef8e460ba75f870f546d7cfb
- **53.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 72d5724ea0264dd999bdd8efddc50d90
- **53.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2456, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1076; player_track_id="cpu-provisional:gga-1:blarglike:2456"; player_identity_confidence=0.17; entities=[]; refs: 1f6449abdc964cd6ab80cb428fb57b26
- **54.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2468, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1080; player_track_id="cpu-provisional:gga-1:blarglike:2468"; player_identity_confidence=0.17; entities=[]; refs: c0ecf630236f4f508aeea79481299638
- **54.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2468, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1084; player_track_id="cpu-provisional:gga-1:blarglike:2468"; player_identity_confidence=0.17; entities=[]; refs: 5252e2f2c5584f0db3d2c71428ece33e
- **54.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2468, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1088; player_track_id="cpu-provisional:gga-1:blarglike:2468"; player_identity_confidence=0.17; entities=[]; refs: a227089ac56349bd82324ba2dda1e341
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 380aa8899a05433b9f43ae46c41325b5
- **55.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2515, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1100; player_track_id="cpu-provisional:gga-1:blarglike:2515"; player_identity_confidence=0.17; entities=[]; refs: 4ca372f7f4ec4ed6a2ed6d694cbce4c0
- **55.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2528, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1104; player_track_id="cpu-provisional:gga-1:blarglike:2528"; player_identity_confidence=0.17; entities=[]; refs: 3ab7d95912ac43f7ae0d5995f0d0c3cc
- **55.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2544, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1108; player_track_id="cpu-provisional:gga-1:blarglike:2544"; player_identity_confidence=0.17; entities=[]; refs: af0af749757f4f1cbea8f4ca1d328bae
- **55.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2553, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1112; player_track_id="cpu-provisional:gga-1:blarglike:2553"; player_identity_confidence=0.17; entities=[]; refs: 38ec0dfda7ba4decaf848b038dab5e99
- **55.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2553, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1116; player_track_id="cpu-provisional:gga-1:blarglike:2553"; player_identity_confidence=0.17; entities=[]; refs: a832e9a600b14921a1e29588d7198684
- **56.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2553, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1120; player_track_id="cpu-provisional:gga-1:blarglike:2553"; player_identity_confidence=0.17; entities=[]; refs: 9c5e66a35ef641f9a1065d4cab95e5cc
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7fbd02a4604a43029e7c59aff1bd23c6
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: fcb980c6ff6e429e81f2d22a5466debf
- **56.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2596, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1132; player_track_id="cpu-provisional:gga-1:blarglike:2596"; player_identity_confidence=0.17; entities=[]; refs: d6308edde20a4a81acd5b8c456b6e23a
- **56.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2605, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1136; player_track_id="cpu-provisional:gga-1:blarglike:2605"; player_identity_confidence=0.17; entities=[]; refs: 54234d3528404ddbaaab6b7aaad137dc
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1140; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: b7ed04bc6d714b1f9dbfe84e9752ac69
- **57.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2614, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1140; player_track_id="cpu-provisional:gga-1:blarglike:2614"; player_identity_confidence=0.17; entities=[]; refs: 8f67814955694a038f71547e868a9229
- **57.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3220373bf8584afa937c4bb53e3bf9a7
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1148; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 59.6s; refs: bfed46b1b95b484f9098533fef7b4431, fddd80b9a5364c04b204f459f6ac3401, 1b0b828a60844a7d913c6eddbbaf927d, +9 trace refs
- **57.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2614, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1148; player_track_id="cpu-provisional:gga-1:blarglike:2614"; player_identity_confidence=0.17; entities=[]; refs: 97ffa5a7d5964156842f2efb3d5b2689
- **57.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 33c0b35ca1034ac8b2aa5b2808dff640
- **57.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2634, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1152; player_track_id="cpu-provisional:gga-1:blarglike:2634"; player_identity_confidence=0.0; entities=[]; refs: 05bd0941f6514e68a309e331d38afa59
- **57.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2645, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1156; player_track_id="cpu-provisional:gga-1:blarglike:2645"; player_identity_confidence=0.0; entities=[]; refs: cf41b6dcb7d543b79b187a4028ed951e
- **58.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2656, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1160; player_track_id="cpu-provisional:gga-1:blarglike:2656"; player_identity_confidence=0.17; entities=[]; refs: 8e80980f662745a5978efacd890aa67f
- **58.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2667, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1164; player_track_id="cpu-provisional:gga-1:blarglike:2667"; player_identity_confidence=0.17; entities=[]; refs: 6fecc263333148e6a8fb1f4556eecc47
- **58.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2676, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1168; player_track_id="cpu-provisional:gga-1:blarglike:2676"; player_identity_confidence=0.17; entities=[]; refs: 22c4f122c76f403a91578c0dc798ff87
- **58.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2687, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1172; player_track_id="cpu-provisional:gga-1:blarglike:2687"; player_identity_confidence=0.17; entities=[]; refs: ae701ec9388c425a9f3e1210a444304a
- **58.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2687, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1176; player_track_id="cpu-provisional:gga-1:blarglike:2687"; player_identity_confidence=0.17; entities=[]; refs: 5e2f09b2a77440ac9ae77b655069729a
- **59.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2687, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1180; player_track_id="cpu-provisional:gga-1:blarglike:2687"; player_identity_confidence=0.17; entities=[]; refs: 325b3c5412c1437588e6b86e662b1275
- **59.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2700, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1184; player_track_id="cpu-provisional:gga-1:blarglike:2700"; player_identity_confidence=0.0; entities=[]; refs: e86045666b464b3c8d9c308b6de003b9
- **80.01s | G4** Inputs released during interruption; refs: 7e42630e933a4b41b69bb1f30ccd27e3

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `65.557s`; investigation duration this resume: `230.126s`; cumulative investigation duration: `230.125s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1345.543s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10294-01 | complete | complete | 69.217 | 200.0 |  |
| V10294-02 | incomplete | incomplete | 72.444 | 200.0 |  |
| V10294-03 | incomplete | incomplete | 88.464 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


