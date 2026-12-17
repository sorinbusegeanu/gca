# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.92-lumine2-cpu-preserved-action-coverage", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 15.409457992063835, "source_observations_complete": true, "updates": 70}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1c337194c7eb48db9f3dacc0aaac68a2` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e1c2b93df6fd4041a93b9b8570af1130` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6b7654907e5a4e1ebb1a94c2228b0ef1` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0fe7e3b6ee57428b95accb72ae708be5` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dc0a32db2cde447a80dde7dfec96eb1b` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a9ba2210332647daa149fd8ed195face` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e942834c43e74071a43c164fbf8da302` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4b5b3e9f92bd42f084d96d12b650e6a6` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `286b5b2eb2ea44afad6488e46e8f37a2` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9fe3f097fd3e4c9497cbe87a97ebed5c` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0e03ba72116944cca36493ad9bb13857` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1c93fa20daa644b09364c9812d6424e4` at `3.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 55, "motion_identity_observations": 55, "physical_input_events": 73, "semantic_identity_observations": 0, "spatial_updates": 70}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `286b5b2eb2ea44afad6488e46e8f37a2` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d04ffed0befb4e919c0ce787bec50533` at `4.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `179ca6b20e584a5db3c229b601725c92` at `4.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4d9c649114cd4461b76fd7179f3ce386` at `5.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2c2ca8d5a67941fd9de25dd88c6029ef` at `5.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `384eed3b96cd4a2cac7fad901f374fe4` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dc5b71fa315a4a1ba8b9169e8f16eebe` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `595209c906bd45218d926e6e6942f6ef` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8ce06c8f36b5495080f6aa0057b74add` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `400914fff3394439b426a191b7aed7e5` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2cb8839ce57b4413a944df140e1aedb4` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `908e276fd92d4b9091cc315601e45ee5` at `6.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-92-action-coverage-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.91-lumine2-cpu-closed-loop-feedback"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 3179, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 26, "inference_events": {"count": 26, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 1.0111216599761974, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009355140005936846, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "execution_history_indices": {"count": 3, "samples": [6, 7, 8]}, "http_request_latency_s": 0.48845851700752974, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00669785201898776, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:44", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.6, "execution_history_indices": {"count": 2, "samples": [5, 10]}, "http_request_latency_s": 0.37776797101832926, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006018051004502922, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:52", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.0, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.380198479979299, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004820903996005654, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:60", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.4, "execution_history_indices": {"count": 2, "samples": [11, 14]}, "http_request_latency_s": 0.40386814199155197, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007517396006733179, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:68", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [11, 14]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 26, "owner_transitions": {"count": 2, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:312", "reason": "lifecycle_success", "to": "cpu-lifecycle"}]}, "tokens": null}, "bytes_written": 5047505, "dropped": 0, "dropped_essential": 0, "events": 3117, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0022676219814457, "instrumentation_overhead_s": 0.2381151774607133, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 300, "saturation": 0, "serialization_s": 0.06650644473847933, "total_instrumentation_overhead_s": 0.2381151774607133, "trace_bytes": 5047505, "trace_writer": {"bytes_written": 5047505, "dropped": 0, "dropped_essential": 0, "events": 3117, "flush_complete": true, "flush_duration_s": 0.0022676219814457, "instrumentation_overhead_s": 0.2381151774607133, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 300, "saturation": 0, "serialization_s": 0.06650644473847933, "total_instrumentation_overhead_s": 0.2381151774607133, "trace_bytes": 5047505, "write_errors": 0, "writer_busy_s": 0.1968463997473009, "writer_terminated": true, "written": 3117}, "write_errors": 0, "writer_busy_s": 0.1968463997473009, "writer_terminated": true, "written": 3117}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.067927, "p95_s": 0.0779, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.06550445868787996, "p95_s": 0.09145156299928203, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.148623, "p95_s": 0.1796, "threshold_s": 2.0}`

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
Value: `{"actual_timeouts": 0, "completed_requests": 26, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 26, "successful_responses": 7, "valid_empty_actions": 19, "valid_empty_requests": 19}`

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
Value: `{"blarglike": {"decision_count": 298, "lifecycle_owner_samples": 298, "lifecycle_samples": 298, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 292, "delta": 288, "effective_actions": 580, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}, {"effective_actions": 580, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 293}]}, "blarglike": {"completed_actions": 292, "completed_execution_ids": {"count": 292, "samples": ["0076cb48def24695a3c3a1b9c1a7b23c", "01777395448a46bc9d416dfebc0a79f4", "036321c0d25441f39f83094e5414a9f0", "04296e7c80b04bea866d73bf1ed7a782", "055ba9b097224c05ace4841e1ec2dd44"]}, "completed_programs": 5, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 225, "samples": ["0076cb48def24695a3c3a1b9c1a7b23c", "01777395448a46bc9d416dfebc0a79f4", "04296e7c80b04bea866d73bf1ed7a782", "056465331e0340b6b9fbc0c2c11b38cf", "0642d3898ab6473f8f4c49651b58e9c0"]}, "cpu_opportunities": 62, "cpu_suppressed_by_lifecycle": 62, "dispatched_actions": 67, "effective_actions": 580, "effective_minus_traced_completed": 288, "physical_execution_ids": {"count": 67, "samples": ["036321c0d25441f39f83094e5414a9f0", "055ba9b097224c05ace4841e1ec2dd44", "062b98f27df44a56be5f8f0852dcf76f", "08b95a7447f443cc88200e4724c6d6ee", "0c75d7908a4945b4913a034f714b7661"]}, "physical_inputs": 73, "selected_action_decisions": 293, "selected_decisions": 298, "selected_execution_ids": {"count": 293, "samples": ["0076cb48def24695a3c3a1b9c1a7b23c", "01777395448a46bc9d416dfebc0a79f4", "036321c0d25441f39f83094e5414a9f0", "04296e7c80b04bea866d73bf1ed7a782", "055ba9b097224c05ace4841e1ec2dd44"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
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
Value: `{"blarglike": {"fraction": 0.0, "lifecycle_s": 59.599999999999994, "observed_s": 0}}`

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
Value: `{"episodes": {"v10-2-92-action-coverage-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 298 | 226.324 | 0.06550445868787996 / 0.09145156299928203 | 293 / 0 | 293 / 0 | 0 | 0 | 293 / 0 | 62 | 0.18176700168987736 / 0.23994306701933965 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 293 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 62}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.06550445868787996 / 0.09145156299928203 | 293 / 0 | 293 / 0 | 293 / 0 | 62 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 293 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/293 | 0.0% | no attributable action-effect or objective-progress evidence (293) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 0 / 0 | 73 | 62 | 1.0 | 0 |
| 30.0–60.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 60.0–79.00173748799716 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `9598aa42bf784b32a79c67bc3cfd37a1` |
| 1.2 | 0 | 0 | 0.0 | 0 | `ab4121098ef04a73a795d1495c27e359` |
| 2.4 | 1 | 1 | 0.0 | 1 | `4fa7d99e264d4cc2bb66c94e4381d1f6` |
| 3.4 | 1 | 1 | 0.0 | 0 | `bbb6e0f4b127484a9eef78536b99eb9c` |
| 4.4 | 1 | 1 | 0.0 | 0 | `8877aa0e9164484ca9a1b6fc8c064700` |
| 5.4 | 1 | 1 | 0.0 | 0 | `9caa66c963fb49ffb588f15792f92319` |
| 6.4 | 1 | 1 | 0.0 | 0 | `8e34c263cc5741a5bb5822d43bc8b2d8` |
| 7.4 | 1 | 1 | 0.0 | 0 | `1adddb74aa344189835888f185343d44` |
| 8.4 | 1 | 1 | 0.0 | 0 | `d164db5813564518b45feec410184e17` |
| 9.4 | 1 | 1 | 0.0 | 0 | `5fdd767fe4394f258c9ad730796546f0` |
| 10.4 | 1 | 1 | 0.0 | 0 | `a07c4c0af94e47509cb78b28d44c67f3` |
| 11.4 | 1 | 1 | 0.0 | 0 | `3b5b1d1d40be4e649d5f522c5b107e89` |
| 12.4 | 1 | 1 | 0.0 | 0 | `030e5a40009b4a64ab93c5d93f7fc91e` |
| 13.4 | 1 | 1 | 0.0 | 0 | `5cab11a96d524b05bfeb180ff61d620e` |
| 14.4 | 1 | 1 | 0.0 | 0 | `aa6120e44c374754909c4ffca3b15cae` |
| 15.4 | 1 | 1 | 0.0 | 0 | `d00d114bdca54787904d2acb7abacfeb` |
| 16.4 | 1 | 1 | 0.0 | 0 | `00a97db19e864587a9d5fbe28bb324ec` |
| 17.4 | 1 | 1 | 0.0 | 0 | `4b50d67190244c01848a2dea5352efea` |
| 18.4 | 1 | 1 | 0.0 | 0 | `a4944e427bbf4142b7992f760a2ccd59` |
| 19.4 | 1 | 1 | 0.0 | 0 | `1faa5f89be4f45ac930ad5ba525d1059` |
| 20.4 | 1 | 1 | 0.0 | 0 | `8b9cbd24b6494c549b70e7c66ae81037` |
| 21.4 | 1 | 1 | 0.0 | 0 | `654702fd907d46d4bcb8effa53c5ac59` |
| 22.4 | 1 | 1 | 0.0 | 0 | `e29ae418d64d4563be5cdda293aba722` |
| 23.4 | 1 | 1 | 0.0 | 0 | `b0f580e66dcb41639a5ffe667967ff0f` |
| 24.4 | 1 | 1 | 0.0 | 0 | `2fcc1e7764304a3dab93f0093083f271` |
| 25.4 | 1 | 1 | 0.0 | 0 | `f1d561f2e60641b78589b3127c9380c4` |
| 26.4 | 1 | 1 | 0.0 | 0 | `98ead239a8884dc3844988d8c527c1b5` |
| 27.4 | 1 | 1 | 0.0 | 0 | `f2a47c89d3a5477c840fb90e75c8e9b3` |
| 28.4 | 1 | 1 | 0.0 | 0 | `3d5040b3b18a4deba244a813b133a879` |
| 29.4 | 1 | 1 | 0.0 | 0 | `23d72e61455f4270bd77130bff39cc30` |
| 30.4 | 1 | 1 | 0.0 | 0 | `cb502856aa3748daa5146c5db072385b` |
| 31.4 | 1 | 1 | 0.0 | 0 | `8f2eb473692e4cc2ad9d59e7fa49b1bf` |
| 32.4 | 1 | 1 | 0.0 | 0 | `12794bf7288c4f02af02a27cf5733461` |
| 33.4 | 1 | 1 | 0.0 | 0 | `1952f5bd4e92463b8b08bb318f5d0b4e` |
| 34.4 | 1 | 1 | 0.0 | 0 | `5048534e03894c38b2811f80eaf19625` |
| 35.4 | 1 | 1 | 0.0 | 0 | `90ae67df96cc41bd823360145050b9b2` |
| 36.4 | 1 | 1 | 0.0 | 0 | `e0f49df5d3dd4e8998ef540740802003` |
| 37.4 | 1 | 1 | 0.0 | 0 | `67b66e31cb9b4e59872ba5c493bd1616` |
| 38.4 | 1 | 1 | 0.0 | 0 | `c30c2b8bdc8a42b389c859b3ecf6d39b` |
| 39.4 | 1 | 1 | 0.0 | 0 | `efc06460b30843d791261219dfd5a703` |
| 40.4 | 1 | 1 | 0.0 | 0 | `a92f17ab9ccb4a3fb37bb6dff76e2b8e` |
| 41.4 | 1 | 1 | 0.0 | 0 | `84d78041d6bd40c99773034dfd81af45` |
| 42.4 | 1 | 1 | 0.0 | 0 | `5dba06ef7a13432b9c04f659796cb7ec` |
| 43.4 | 1 | 1 | 0.0 | 0 | `694020f4d3f349d4a174ff4b595e588e` |
| 44.4 | 1 | 1 | 0.0 | 0 | `62c1fb8444064978a7794c3669f94a4b` |
| 45.4 | 1 | 1 | 0.0 | 0 | `7198fa31123e4f42b5455d7d13a05ab5` |
| 46.4 | 1 | 1 | 0.0 | 0 | `1892339cfdc548a2a00211925aa11108` |
| 47.4 | 1 | 1 | 0.0 | 0 | `027a8dd33fcb4be495aa5f67b1244350` |
| 48.4 | 1 | 1 | 0.0 | 0 | `cfee1c98f80842f5af8df2daa0e35de1` |
| 49.4 | 1 | 1 | 0.0 | 0 | `9592feee7623466eb6c085b70d0492a9` |
| 50.4 | 1 | 1 | 0.0 | 0 | `136796bf49de4b6e8d5470d25af60036` |
| 51.4 | 1 | 1 | 0.0 | 0 | `7909b2d6f3334357acd35dc3a05f7dd6` |
| 52.4 | 1 | 1 | 0.0 | 0 | `cca01184d6664bc098465aa658225c30` |
| 53.4 | 1 | 1 | 0.0 | 0 | `0f55973774dd43ebbbed520677e92f29` |
| 54.4 | 1 | 1 | 0.0 | 0 | `9f3876e130044a359da36b6dacbeedce` |
| 55.4 | 1 | 1 | 0.0 | 0 | `4705a16f7b2946c5b9b166de2ff1f67f` |
| 56.4 | 1 | 1 | 0.0 | 0 | `01eb627c689c4113b30fbbce8d6d7e8c` |
| 57.4 | 1 | 1 | 0.0 | 0 | `a7df868599ae49ccbe366d3948c15c28` |
| 58.4 | 1 | 1 | 0.0 | 0 | `d0088899163640d2a56ba75223ce7a37` |
| 59.4 | 1 | 1 | 0.0 | 0 | `a0a7d6a73c084689a6ae9d0973a6af50` |
| 60.0 | 1 | 1 | 0.0 | 0 | `1d726fed27b845488aeb3b50452e225b` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=293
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
| blarglike | 71 | 5 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 25 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=25.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-92-action-coverage-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 56d9f647a2284aad9db80076ab9bd1d0
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 5aa24fa9e95b4687bc8d88b17374a5f4
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dee4282ccb264d45ad886bf6e7856920
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 84e7ad46061c4b3386da2c7ec729ad44
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 480486db91fe43599b80624b23fc5788
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6c73627ca1ba4f07a0860f1f64d6ee36
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: bb789e2201e04b5ea1d60b8dd0db40ed, 6f17b897bedc4d1a8921236a8c6df825, 83685918b50f42309732f000786dca89
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d6aadd3772949c3878079b8be9e87ef
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: a7b970b8ca8c400c8e170c32b35311f2
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.6s; refs: 52cb7e988d8c43cd8368e7401669d999, 08c1689d69e54753ab99696f7c4192a7
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1c337194c7eb48db9f3dacc0aaac68a2
- **1.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 96b14f474b0c4ceabac55abb7c561fed
- **1.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 354e2fc9488148a2a89b64a66f98d388
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e1c2b93df6fd4041a93b9b8570af1130
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:36; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.0s; refs: a3e41616c67146ab90c1de8df3540867, 58caedd2e3234bb6a81abd07b4a3d22d
- **2.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0c0ca0ccac1447a8b8965eb462540c3c
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.18, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.18; entities=[]; refs: 0fe7e3b6ee57428b95accb72ae708be5
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:44; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.4s; refs: 583b8226b30f485f95c90f87d73b3cd8, 0af9046bdfcb48ce84f5eca46c09bc24
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.56, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.56; entities=[]; refs: dc0a32db2cde447a80dde7dfec96eb1b
- **2.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ea12622993f34bf1bb55418d75d63635
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.38, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.38; entities=[]; refs: a9ba2210332647daa149fd8ed195face
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:52; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.2s; refs: c275a161bb2d4572a1a83b6335678e23, a0bf1d63b5474b5bb84d6d20c166f103, a750c1b0616442bda72c7c9b416d4bd9, +1 trace refs
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.38, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.38; entities=[]; refs: e942834c43e74071a43c164fbf8da302
- **2.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: ee87054868fc4de6b94c2847b57a2bf0
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.40, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.4; entities=[]; refs: 4b5b3e9f92bd42f084d96d12b650e6a6
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.75, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.75; entities=[]; refs: 286b5b2eb2ea44afad6488e46e8f37a2
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.51; entities=[]; refs: 9fe3f097fd3e4c9497cbe87a97ebed5c
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:68; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 7.8s; refs: 811866cb042440189ebe3a46aa3a928f, bdfd0d039b1d41b0aa81d54eb68fd1c5, f919be3dc1554d84bd1972d5ea9d80ac, +20 trace refs
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.51; entities=[]; refs: 0e03ba72116944cca36493ad9bb13857
- **3.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2f6a1996477a4c02b8c8aa420c6efa3f
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.51; entities=[]; refs: 1c93fa20daa644b09364c9812d6424e4
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.51; entities=[]; refs: 862d3892e66b4195bce9950acc1b6921
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.58, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.58; entities=[]; refs: cdfbaeed0ad943319d0a22e900ecfb7b
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:105, identity=0.52, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:105"; player_identity_confidence=0.52; entities=[]; refs: 7e9e3c31ac404f06aa839d133937dc66
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:105, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:105"; player_identity_confidence=0.52; entities=[]; refs: 787436d2d1504843be99587a87c1555d
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.68, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.68; entities=[]; refs: d04ffed0befb4e919c0ce787bec50533
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.76, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.76; entities=[]; refs: 179ca6b20e584a5db3c229b601725c92
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.81, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.81; entities=[]; refs: 4d9c649114cd4461b76fd7179f3ce386
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.84, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.84; entities=[]; refs: 2c2ca8d5a67941fd9de25dd88c6029ef
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.86; entities=[]; refs: 384eed3b96cd4a2cac7fad901f374fe4
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.86; entities=[]; refs: dc5b71fa315a4a1ba8b9169e8f16eebe
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: 595209c906bd45218d926e6e6942f6ef
- **6.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:263, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_track_id="cpu-provisional:gga-1:blarglike:263"; player_identity_confidence=0.86; entities=[]; refs: 2cb8839ce57b4413a944df140e1aedb4
- **6.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:275, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:132; player_track_id="cpu-provisional:gga-1:blarglike:275"; player_identity_confidence=0.86; entities=[]; refs: 908e276fd92d4b9091cc315601e45ee5
- **6.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:284, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:136; player_track_id="cpu-provisional:gga-1:blarglike:284"; player_identity_confidence=0.86; entities=[]; refs: ef4a16e6516f48718ebb62dcf46e3bd7
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:294, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:294"; player_identity_confidence=0.86; entities=[]; refs: 09c31ab54eed4632b0c86a71ebe003bf
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: e90771d48a7345128709de1cfbacef63
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: 005db4a887c8425288011cb83f85ab7b
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 3f081159c9324819879a2404080e059e
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:331, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:331"; player_identity_confidence=0.86; entities=[]; refs: 0025a5133df4472b87d3f0e92e14da78
- **8.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["down"], "mouse_endpoint": [800, 500], "release_at_end": false, "slic; refs: 36647c37870b46299bdfdf54fd090122
- **8.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 777bae255fcb467c90ac70f374753252
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18c4f176b4554f36a191d446716f4cd8
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:342, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:342"; player_identity_confidence=0.86; entities=[]; refs: 33768c581cb44ef08a13f6c18339143a
- **8.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b878654dd0f4ea6ae203127b1367aeb
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 9.6s; refs: cdad1c1999564cac93b289e78f1ab81e, a747fa1789ee44f9bc676f1a30805c17, 4c9bf8ef3659431298826536b2501383, +4 trace refs
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:350, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:350"; player_identity_confidence=0.86; entities=[]; refs: 47b075e22b8c4a64b3e76328439bfe28
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d218e34d7ed144b2a38f3cf055d564cd
- **8.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 85347b9f4d5e4d7ba82cae3313c747fd
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:362, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:362"; player_identity_confidence=0.86; entities=[]; refs: 82c8652685f9464c9c7875e73fbcaa9e
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: 37d1d27dcb7342178213667139c587e9
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: 5058198f15514676afa219a34b768402
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:391, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:391"; player_identity_confidence=0.86; entities=[]; refs: 97742e549a5a43c68303308878b9cbbe
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:401, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:401"; player_identity_confidence=0.86; entities=[]; refs: 5a6c4de720b141499ec66060cfab83d8
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: dcbab2b062d34dc0b12119783fcc9500
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:410, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:410"; player_identity_confidence=0.86; entities=[]; refs: 19762f179eab4818a538213c38cd86bc
- **10.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["down"], "mouse_endpoint": [800, 500], "release_at_end": false, "slic; refs: 4dda36fc1f3b44c9b3ff1b5b67d02bc9
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9046b81331194b1e8c771c971960c365
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 266ffacf22b548db8d7dfd09c830ebc8
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:419, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:419"; player_identity_confidence=0.86; entities=[]; refs: c2c979e9ac40415dbc56199ffdc60acd
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4867c45b2c04589b3e1e0bdeb337ca4
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:204; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 11.4s; refs: fb6386bed0a94cba820f12b0449d10b4, 40a1d9c78bdf4456a43d1611a78ba285, b3a770b5839548588f1bf78a1f808d11, +4 trace refs
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: 3ac56ea654264013a6cea16e38d345e1
- **10.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7b4e2ec386a64e58baeca15ee45fd5c4
- **10.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8098baa78c594a689236b98f6a3005fb
- **10.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:208; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: 2b13a1f3f76c4702ae44940d3f6636a6
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: 58a98e3eeec748dea12e05c07698d72f
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:467, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:467"; player_identity_confidence=0.86; entities=[]; refs: d2bc6433da5a4e4f9660bdfbcef088f5
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:476, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:476"; player_identity_confidence=0.86; entities=[]; refs: cab5d34104b4450faa48027306d27886
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:487, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:487"; player_identity_confidence=0.86; entities=[]; refs: ff56152fddd1412487fe6361932a0953
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6beb9ae58930484f9a5d6d90b71be54c
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:497, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:497"; player_identity_confidence=0.86; entities=[]; refs: 3874ef8f4b124e33a8991e3b50144b12
- **11.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": [], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_inde; refs: a0d3af36e084475e9fe65fb64777bae7
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7466b8b61e58414d93d4d11e8068f272
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:236; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1dcc3da19018482185909b0fd59f4c63
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: cae11c6a0d14429ca7963c19a2db49e3
- **12.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb511973251e484885481fe6e1b7376a
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:240; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 13.8s; refs: b1e59aab738b47d29a779024f164485b, 09abf06f71c848f89e07e183def0043f, d9f7777b9ba74fa9bbcd947181f12d56, +7 trace refs
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: 94bcff2a12394f538a1d867f6cdd60da
- **12.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 32dd42ccae69431aaab61ac583ee85d4
- **12.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d46467edb7cc4125ac83e5e45891342b
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:527, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:527"; player_identity_confidence=0.86; entities=[]; refs: 22689fc8ed704949a3449cae5e184ba1
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:537, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:537"; player_identity_confidence=0.86; entities=[]; refs: 3aea019841cb453ebe5f464f36cfdb8e
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:547, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:547"; player_identity_confidence=0.86; entities=[]; refs: c39cfad4fdd445a8981d4ac4e80bde1f
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:554, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:554"; player_identity_confidence=0.86; entities=[]; refs: 5b473f91281d407d8ead19cfa5c71225
- **13.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:264; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: b2396fde080f43bb9a6b8326180fcf70
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: 05aa5986d7ac4463b35867ec58e95dfa
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: dde337d75b97438db0ea43df224d6785
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: b78f3d59530f48dc82ad34f2992336c9
- **14.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["down"], "mouse_endpoint": [800, 500], "release_at_end": false, "slic; refs: 7d63502b184e4f6ca09571e6f806b46f
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ae95ab95e354b6f862e20977e75a52f
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02248c1df12147b0bab092ca6e4284df
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:233, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:233"; player_identity_confidence=0.88; entities=[]; refs: f4c06f46656647cebcb6ccdabd1df21e
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b096c260b0dd4223b6ec03367dc56bd4
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: aa957d45a7724279b0c5c5e77835a7db
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:630, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:630"; player_identity_confidence=0.88; entities=[]; refs: 0693decaefad4e47b03e41e89f5cbb64
- **14.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 47baa492319d45c7a3241b011fde59bb
- **14.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 46223958a3d748d4b0e43cd366f95631
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6a40136d38214181b8389e1fa14a08c5
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:641, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:641"; player_identity_confidence=0.88; entities=[]; refs: 76c2196718fe46869f2ae7b483c39eac
- **14.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": [], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_inde; refs: ef56e3cfd8fd4e83a5115f15b9fa60da
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0012ecfdae84cd7a753a78ea8656a2b
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ac6bdf39f2b4038a2f5bc9e9e5f11a3
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:652, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:652"; player_identity_confidence=0.88; entities=[]; refs: 3692c82a394c4922bcb4ea51d6ad62c8
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa42fcce79c44b4cb8a7be46f0072cec
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 15.4s; refs: 770d5eff52bf41b583e9942a6fd1a94f, e68b4da16d28454390e852f2a2d778a4, 85c00cf5aae14b5fa604d5d11f31382e
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:664, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:664"; player_identity_confidence=0.88; entities=[]; refs: d6a4e8fa6ce54085b7c83b3d0fa9ff8c
- **15.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2ac2ad9ec164489b8f22c6c1beedd16c
- **15.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9b6365967449413399e55715320ad005
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:676, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:676"; player_identity_confidence=0.88; entities=[]; refs: 730906bfdff04622816fca10ed2e1cda
- **15.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:312; state="success"; refs: a0f03a5b14984114b4ba2010b7461ed4
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 2fbbc5d5dee14051b4065eb26313269d
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9386f4f02774850814add10b5ccd134
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 221 times through 59.8s; refs: bab1e56bc51343fbb9dcf286013df619, 4253fdd669b24cc8a9e91b63ee35ac0d, 2344ee54db054b8089a209e5c22f8fe7, +218 trace refs
- **79.00s | G4** Inputs released during interruption; refs: 780346cc6c0b40efbf270f44c91f56bb

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 1, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `23.878s`; investigation duration this resume: `204.425s`; cumulative investigation duration: `204.425s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1324.362s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-R12-01 | complete | complete | 151.626 | 200.0 |  |
| blarglike:visual_quality_not_assessed | incomplete | incomplete | 52.799 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


