# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.101-lumine2-cpu-persistent-frontier-routing", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 14.601253991713747, "source_observations_complete": true, "updates": 203}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8f1b26b122964cd5a77d51e333f6da69` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5ae60fe02ff147a5b4e1db6c735c65bc` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `93e23ddb64e442b8a541fffe9cb218f6` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c2bf4a543f1a420e815ea73ae857996d` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `813fef90c98f4b4fb340ad7b0529e4dd` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `11f6b7629f0c4301a100e7905f1e2b2c` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `888ace1724b343c0b2ea8c8d2af0c596` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0cf1428fafdf44f096dc959429e5a5ef` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2875a1b6fd1e4292a96a6f906807d634` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `62f834c0e1b54a52befdc3fa5fe0c1a7` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b114921cef474d11b6862c09fce54db1` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6df95d7f1907432fa85d719cde322083` at `3.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 58, "motion_identity_observations": 58, "physical_input_events": 206, "semantic_identity_observations": 0, "spatial_updates": 203}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2875a1b6fd1e4292a96a6f906807d634` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `11d8874711104f4b9d260d1e1020f9cb` at `4.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3086f81a5a174741a686e548797c1055` at `4.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `41385eb060174c118c505a91ae3df2e5` at `5.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4c0aab5d585448ec87081a4daab16ba5` at `5.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `49fd20a4630c4965965340cbc18c07e2` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dca4ff620e734b1ca4f378de1da4731e` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cdbf6717907a4b959370ef935b2a225b` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `351a322f43f84a3496844a2141f4d94b` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3486af4d6a3545a88ec666e5d6fe64a8` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d654f31c79c84d369780150323528806` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `84a70afc2b864fba8bd72fa03e9a3597` at `6.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-101-persistent-frontier-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.100-lumine2-cpu-frontier-arbitration"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4649, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 45, "inference_events": {"count": 45, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8122855739784427, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010217586008366197, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 2, "samples": [6, 7]}, "http_request_latency_s": 0.365689622994978, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004486902005737647, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 7, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 8, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [6, 7]}, "request_observation_indices": {"count": 1, "samples": [8]}, "server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 9]}, "http_request_latency_s": 0.37476774500100873, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007749973010504618, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 9, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 10, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 9]}, "request_observation_indices": {"count": 1, "samples": [10]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [8, 11]}, "http_request_latency_s": 0.38003596701310016, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005457429011585191, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 11, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 12, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [8, 11]}, "request_observation_indices": {"count": 1, "samples": [12]}, "server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [10, 13]}, "http_request_latency_s": 0.3868722410115879, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00833582499762997, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 14, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [10, 13]}, "request_observation_indices": {"count": 1, "samples": [14]}, "server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 45, "owner_transitions": {"count": 7, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:312", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:420", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:648", "reason": "lifecycle_failure", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:744", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 10105308, "dropped": 0, "dropped_essential": 0, "events": 4589, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0022281419951468706, "instrumentation_overhead_s": 0.5521508590027224, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 290, "saturation": 0, "serialization_s": 0.10719350972794928, "total_instrumentation_overhead_s": 0.5521508590027224, "trace_bytes": 10105308, "trace_writer": {"bytes_written": 10105308, "dropped": 0, "dropped_essential": 0, "events": 4589, "flush_complete": true, "flush_duration_s": 0.0022281419951468706, "instrumentation_overhead_s": 0.5521508590027224, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 290, "saturation": 0, "serialization_s": 0.10719350972794928, "total_instrumentation_overhead_s": 0.5521508590027224, "trace_bytes": 10105308, "write_errors": 0, "writer_busy_s": 0.3007272316608578, "writer_terminated": true, "written": 4589}, "write_errors": 0, "writer_busy_s": 0.3007272316608578, "writer_terminated": true, "written": 4589}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 290, "mean_s": 0.067923, "p95_s": 0.0758, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 290, "mean_s": 0.07251911361737916, "p95_s": 0.11144809500547126, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 290, "mean_s": 0.155974, "p95_s": 0.1989, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 4, "trace_errors": 4}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b5f8bbe979e049a58e06c6772df375bd` at `21.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `752f410d7fdc4fddad55564c801a3659` at `37.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2e0551fd2938448a9306db1b617231c6` at `54.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b75d31a0389e4ae0af483ce72b5fc9dd` at `57.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 44, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 45, "successful_responses": 15, "valid_empty_actions": 29, "valid_empty_requests": 29}`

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

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 287, "completed_execution_ids": {"count": 287, "samples": ["0168a7d8621e4ff098c56daaa7e8a39c", "01b4c79dd5f248b9a99ebd7006dcc5af", "0283092ba9214e76a17c2923890453e2", "065a631be5a4403a9a7194f62b5f9901", "0689e649f2d34ddfadf68dd1f805af63"]}, "completed_programs": 2, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 83, "samples": ["0168a7d8621e4ff098c56daaa7e8a39c", "065a631be5a4403a9a7194f62b5f9901", "0dd1d221ee5849e481dc39081129fa71", "12e1bc47b901487284da3342213740f0", "1403ae9935704223a2ff71611d88a9e6"]}, "cpu_opportunities": 203, "cpu_suppressed_by_lifecycle": 203, "dispatched_actions": 204, "effective_actions": 287, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 204, "samples": ["01b4c79dd5f248b9a99ebd7006dcc5af", "0283092ba9214e76a17c2923890453e2", "0689e649f2d34ddfadf68dd1f805af63", "06db2a8bf93c4a1fa525b79957d64dee", "08e20007b398485cb10bad669d2ac0d5"]}, "physical_inputs": 206, "selected_action_decisions": 288, "selected_decisions": 290, "selected_execution_ids": {"count": 288, "samples": ["0168a7d8621e4ff098c56daaa7e8a39c", "01b4c79dd5f248b9a99ebd7006dcc5af", "0283092ba9214e76a17c2923890453e2", "065a631be5a4403a9a7194f62b5f9901", "0689e649f2d34ddfadf68dd1f805af63"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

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
Value: `{"blarglike": {"fraction": 0.2013422818791947, "lifecycle_s": 59.599999999999994, "observed_s": 12.000000000000004}}`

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
Value: `{"episodes": {"v10-2-101-persistent-frontier-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 290 | 220.202 | 0.07251911361737916 / 0.11144809500547126 | 288 / 0 | 288 / 0 | 0 | 0 | 288 / 0 | 202 | 0.1838546209162652 / 0.20242176100146025 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 288 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 202}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 290 | 0.07251911361737916 / 0.11144809500547126 | 288 / 0 | 288 / 0 | 288 / 0 | 202 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 288 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/288 | 0.0% | no attributable action-effect or objective-progress evidence (288) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 145 | 0 / 0 | 113 | 109 | 1.0 | 0 |
| 30.0–60.0 | 145 | 0 / 0 | 93 | 93 | 0.0 | 0 |
| 60.0–79.01821285500773 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `911c5c4c41004bc28640792f9de7900e` |
| 1.2 | 0 | 0 | 0.0 | 0 | `63157c983b7747bba2c41077471a9a00` |
| 2.4 | 1 | 1 | 0.0 | 1 | `3413c3e4478f42bfb95c7803194e79ae` |
| 3.4 | 1 | 1 | 0.0 | 0 | `5fabe612d5d04449acf99616cde08ea9` |
| 4.4 | 1 | 1 | 0.0 | 0 | `40af422d15684b87a8c57739943da178` |
| 5.4 | 1 | 1 | 0.0 | 0 | `032776af445f4972806cc73aa8c1e16d` |
| 6.4 | 1 | 1 | 0.0 | 0 | `ba8efbe5848744c7a7f3d8770f91b424` |
| 7.4 | 1 | 1 | 0.0 | 0 | `f0cd7482b551435787b147dd90e007c1` |
| 8.4 | 1 | 1 | 0.0 | 0 | `ad0e3d81cd8944beaa9c5d399eb1ac3f` |
| 9.4 | 1 | 1 | 0.0 | 0 | `9b5ec10284054838aea02df75a519b37` |
| 10.4 | 1 | 1 | 0.0 | 0 | `cb8b6546486f4884b5cf0800e59d56d0` |
| 11.4 | 1 | 1 | 0.0 | 0 | `f088fc003baa4d9f99c57fa5236b7968` |
| 12.4 | 1 | 1 | 0.0 | 0 | `5c3c3b32e5a84dafb955a6fc5c14a1f1` |
| 13.4 | 1 | 1 | 0.0 | 0 | `0e79f05d09204ecfbc976a41c91368fc` |
| 14.4 | 1 | 1 | 0.0 | 0 | `f5f7a0b87c7c4afb91305f6adc49296e` |
| 15.4 | 1 | 1 | 0.0 | 0 | `aa3ab867c2264c6fb7d94ef81f3c340a` |
| 16.4 | 0 | 1 | 0.0 | -1 | `953577da16524489aeddc45b0dd14d96` |
| 17.4 | 0 | 1 | 0.0 | 0 | `d827dcb2115e4fdb83db2f32010e16ad` |
| 18.4 | 0 | 1 | 0.0 | 0 | `5d9633fc847e450eb0dc14654253cab9` |
| 19.4 | 0 | 1 | 0.0 | 0 | `af417854122a49ed93ac43ab5cf0430a` |
| 20.4 | 0 | 1 | 0.0 | 0 | `ae7e8af5273c42fe9c2b2135e0ee42f0` |
| 21.6 | 1 | 1 | 0.0 | 1 | `d5641181fefc4085a4efee19eb3ba642` |
| 22.6 | 1 | 1 | 0.0 | 0 | `43467769bff748488b7bd1f311ebc495` |
| 23.6 | 1 | 1 | 0.0 | 0 | `4c06f8c5e79a4754a0309f7012d4bb6e` |
| 24.8 | 1 | 1 | 0.0 | 0 | `fc4a63c2cc044efab8e50e5f28f64667` |
| 25.8 | 1 | 1 | 0.0 | 0 | `1f23c74772fe4126bfca24bf9eb730fd` |
| 27.0 | 1 | 1 | 0.0 | 0 | `65690181414e447084804580ea865db9` |
| 28.0 | 1 | 1 | 0.0 | 0 | `46511ce37fae4fdea71c5946514310bc` |
| 29.0 | 1 | 1 | 0.0 | 0 | `a7999aba0b7a4616af330a1acaac7462` |
| 30.0 | 1 | 1 | 0.0 | 0 | `d12f0130fce2472cb226217cc06fb6aa` |
| 31.0 | 1 | 1 | 0.0 | 0 | `659405238030434f8e24e308216a2fa9` |
| 32.0 | 1 | 1 | 0.0 | 0 | `8d99909b8f1e4b64b7d2fe76d79edacc` |
| 33.0 | 0 | 1 | 0.0 | -1 | `5916c04bd8d14fcdba64eec9cb508785` |
| 34.0 | 0 | 1 | 0.0 | 0 | `5a662087ad074acdb1decbc02d8da4fe` |
| 35.0 | 0 | 1 | 0.0 | 0 | `ae4cc072fa20496baa7134796ab71692` |
| 36.0 | 0 | 1 | 0.0 | 0 | `0bb3e9f6690a4d24a461f66252467825` |
| 37.0 | 0 | 1 | 0.0 | 0 | `832eda8fbf1b4aefb26480f822bf76fe` |
| 38.2 | 1 | 1 | 0.0 | 1 | `40280066fd974e1a8127ebd12ce212ac` |
| 39.2 | 1 | 1 | 0.0 | 0 | `4c65fd87d26548089854a66c1e9b3427` |
| 40.2 | 1 | 1 | 0.0 | 0 | `205d3aeee03d400693df15fa52931ad4` |
| 41.4 | 1 | 1 | 0.0 | 0 | `923a8b5b6b084801b9ebb2c49413e161` |
| 42.4 | 1 | 1 | 0.0 | 0 | `91cc24fb53d8431781b84a198a138ee8` |
| 43.6 | 1 | 1 | 0.0 | 0 | `dc934f6f1b00428eb303b7331050eb68` |
| 44.6 | 1 | 1 | 0.0 | 0 | `b159635d49914840b50a8959d0a6634a` |
| 45.6 | 1 | 1 | 0.0 | 0 | `4ea539b05da24e2295e685648d1e81ee` |
| 46.6 | 1 | 1 | 0.0 | 0 | `cd301deac1424cf285bd93c744b11fd8` |
| 47.6 | 1 | 1 | 0.0 | 0 | `13cb91d5b2074959b2bf349606f1d0cc` |
| 48.6 | 1 | 1 | 0.0 | 0 | `a88e86db6dee4a7ea15d5888a34a89f0` |
| 49.6 | 0 | 1 | 0.0 | -1 | `4c694780dd844cce87296a5f055a8d32` |
| 50.6 | 0 | 1 | 0.0 | 0 | `9bec20c4b571400da35161f6c6a6beef` |
| 51.6 | 0 | 1 | 0.0 | 0 | `63f5e295d8de4c6ca923e2b6bd8cc902` |
| 52.6 | 0 | 1 | 0.0 | 0 | `81f3b933e4a74f8db9b714cb1b245307` |
| 53.6 | 0 | 1 | 0.0 | 0 | `c5f3e977ec144ab09630ffc077995aa5` |
| 54.8 | 1 | 1 | 0.0 | 1 | `2a6b795e90794b84a4e98003919aeeb4` |
| 55.8 | 1 | 1 | 0.0 | 0 | `eb638033cac74ac28ac3143c212b9abf` |
| 56.8 | 1 | 1 | 0.0 | 0 | `ccc43b7ea1fd483aa756bc8f6eb13277` |
| 58.0 | 1 | 1 | 0.0 | 0 | `adb3a804028e4aa4ae7a0e8194cc5658` |
| 59.0 | 1 | 1 | 0.0 | 0 | `f1d757feb7334b03853138413c7f845d` |
| 60.0 | 1 | 1 | 0.0 | 0 | `325da30db6fd49caa2c90377ed1cdd0f` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=288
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
| blarglike | 207 | 5 | 60 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 34 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=34.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-101-persistent-frontier-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: b161698748ec4834acd9c6014e81b24d
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 837eb1725a454b1f94caca9638c64d0a
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92fb903a2ae543178913aea72e2b91bc
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 53372e0df85d459c83b24670c1399220
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4ec8256a1b9d4fbb9b94ddd7a5922f2a
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 76dfe35d7625493fbbd4cb8400862251
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 7e69090afc4f4c2eb2654fd8e6b24157, bab057b370444a95970ddd1a777e1dde, ccbbd159e2b64c48a39c86da2e1c8f46
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e9f157a88444d3e99f51d2731933fe6
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: c13eb128be994343bb380d5f6c6f8b67
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.6s; refs: 7c9527fe09e5459cbb8022f2dffc79ab, ceb7f9d78a9a4e23a60092fde5b77f06
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8f1b26b122964cd5a77d51e333f6da69
- **1.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1461bdb638904dd3b72b634db76bfbef
- **1.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1ad751b32d324ae5a4984d21714b84e2
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5ae60fe02ff147a5b4e1db6c735c65bc
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:36; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.0s; refs: cbbae73c890b43abb0f43fa1a22242dc, 4144d62f7e034216be53468989b63489
- **2.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 32d763a2dd3c4e9d8a5e1ad1c8483140
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.18, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.18; entities=[]; refs: c2bf4a543f1a420e815ea73ae857996d
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:44; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.4s; refs: 8e072f02c36a48e2a0acccb066d48a58, e8b9a42539574b39af9740042869688d
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.56, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.56; entities=[]; refs: 813fef90c98f4b4fb340ad7b0529e4dd
- **2.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a2e3832ac2e2436a94df57871a8f823f
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.38, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.38; entities=[]; refs: 11f6b7629f0c4301a100e7905f1e2b2c
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:52; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.2s; refs: f6e89f9db8d24c99809e327145265190, 6469909737864419b15be535ad3d7d06, 162a8d752c34450e9d0d3abfdf38b580, +1 trace refs
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:48, identity=0.38, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:48"; player_identity_confidence=0.38; entities=[]; refs: 888ace1724b343c0b2ea8c8d2af0c596
- **2.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 45564f77cad74c3fb2ad73dde339a522
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.40, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.4; entities=[]; refs: 0cf1428fafdf44f096dc959429e5a5ef
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.75, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.75; entities=[]; refs: 2875a1b6fd1e4292a96a6f906807d634
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.51; entities=[]; refs: 62f834c0e1b54a52befdc3fa5fe0c1a7
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:68; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 4.8s; refs: deda09d3b7b94bfe8341f85d3fc2a091, 73bafbd79ad940ff827fb6017bf14e28, 239bb85f42b74ecea919909e2d5686ca, +5 trace refs
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.51; entities=[]; refs: b114921cef474d11b6862c09fce54db1
- **3.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 30e48378b82c4dd6bcb621947de82643
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.51; entities=[]; refs: 6df95d7f1907432fa85d719cde322083
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.51; entities=[]; refs: 972dd942c1db4ef688aec09fc9de1761
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1, identity=0.56, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:1"; player_identity_confidence=0.56; entities=[]; refs: efb2d46494db492c974b4a52015e98a6
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:105, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:105"; player_identity_confidence=0.53; entities=[]; refs: c9c9ae2c72024d57a2c6a85939cf55e4
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:105, identity=0.53, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:105"; player_identity_confidence=0.53; entities=[]; refs: 06001f7e98c54b3ba887313f59b1360b
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.68, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.68; entities=[]; refs: 11d8874711104f4b9d260d1e1020f9cb
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.76, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.76; entities=[]; refs: 3086f81a5a174741a686e548797c1055
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:100; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 5.4s; refs: 24266f71727e457fbd9027ef9ce2ffdf, 45b810cddd8f414bbaf4985d5fa26c8d, 61fff23608f4490b919c5cae8e613399
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.81, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.81; entities=[]; refs: 41385eb060174c118c505a91ae3df2e5
- **5.20s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowLeft"}; refs: fbbbfca93aa24129a6272baa38c784f3
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.82, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.82; entities=[]; refs: 4c0aab5d585448ec87081a4daab16ba5
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.85, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.85; entities=[]; refs: 49fd20a4630c4965965340cbc18c07e2
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 22ae0f80f909499aa1df4896a59ca1d6
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.87, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.87; entities=[]; refs: dca4ff620e734b1ca4f378de1da4731e
- **5.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": [], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_inde; refs: 8799a7a0cafd4e1ca10756ba38a00254
- **5.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74aa94ccb78e4b11ac5fb95935238096
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ba9208b5b3546b38599ef84292aa0d2
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:193, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:193"; player_identity_confidence=0.88; entities=[]; refs: cdbf6717907a4b959370ef935b2a225b
- **6.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 597d5ac0746e4ae3a2020d4b17a2c94a
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:120; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 6.8s; refs: 6d82c75943e249c9a25baf4220daabea, d27a5137284d4a688b78a779a4dbef24, d0fe4f085bea4bd0ae029ded19185804, +2 trace refs
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:249, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:249"; player_identity_confidence=0.9; entities=[]; refs: 351a322f43f84a3496844a2141f4d94b
- **6.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: 8591d0725c164e9187f0149311f246d7
- **6.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 073ecf741d5243a8944e70fbc4ea5bbd
- **6.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:258, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:124; player_track_id="cpu-provisional:gga-1:blarglike:258"; player_identity_confidence=0.9; entities=[]; refs: 3486af4d6a3545a88ec666e5d6fe64a8
- **6.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:258, identity=0.90, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:128; player_track_id="cpu-provisional:gga-1:blarglike:258"; player_identity_confidence=0.9; entities=[]; refs: d654f31c79c84d369780150323528806
- **6.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:258, identity=0.90, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:132; player_track_id="cpu-provisional:gga-1:blarglike:258"; player_identity_confidence=0.9; entities=[]; refs: 84a70afc2b864fba8bd72fa03e9a3597
- **6.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:136; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3ec8529ca75f498c95e34244e439ba3e
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:140; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 35 times through 13.8s; refs: eafc1d07b97f46bab2932d06d781ad18, 717681adf13d4092b5fc2d401fa1cc70, 85696750c737434e9c30c6503948b78a, +32 trace refs
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b9f940ed91214d50b7018bc8dffe683c
- **7.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e6aa4a4731844e98886652b8315cb614
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3c3475e6e1e54eb68aa78c624c877d6f
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 94065242fc1f4ce68f88facaea254854
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b6ac1195ccad450e91948e5839af44e3
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e6bc7f6e598f46b194be1ee6d465d2f9
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: 9f8595bef70343e99aaa389e607ab123
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: 864d75c4816f4ff3b9a55e2622046c77
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: 195b36e2c5854a96a06ef8c258706ae5
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: 3431d4de34474243aee303bdafe533e9
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: be3bf42f30b14a9d97223844d138b6dc
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: 153f859ed2f94a878a13a3d2febc7f99
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: b8ac420b180c47379a29111d8813e56d
- **10.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:212; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: b6938c07aa5848858736b2886fa86204
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: d39d740c20bc4aeb9150c2145b788fed
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: 8961063493a34ba7a525119012b138ad
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: ec4a1f10514d4391b6be62ca39652d0f
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: f18f2b10dc62448da1dacb8266b2f5f5
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: ba707e88db2a40559835b45b4763ea14
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: 01a11b68291a434f80f286004c3f04ab
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: 3273f7873906421db21edb5c0c700f0a
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: 62c989eb07ac45be9fc57ac60af81db1
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: 7d2ca055b88d4e9b929a1eb2fa1c2ce0
- **13.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:264; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: 0535f4ab3a3c4ba6bfa0679e047aabf3
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: acff4541e94b462daa8a461aa72cc590
- **13.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:276; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: a72abaa747ca445cbc232afa217e8be4
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 117cb0fd054a4c6892e25046206608bb
- **14.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.19, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:280; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.19; entities=[]; refs: 7ede841bd5c045a98df9f2ecaa390b66
- **14.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": [], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_inde; refs: 3ab41d03f67d405286ac98dc9f89fdf8
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed8c32ebfbaa431f8de76f503f7b92c6
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b42a7f9b681f4ccab2d2ddd3da761c5c
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.24, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.24; entities=[]; refs: f031c17c6efb4010b631d138650f84ef
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c409b317ec6e4b129179a6759d29d83e
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 15.4s; refs: 1d5f5903dcb24d02bdee3e86062ad8d8, 69dc8d4b9d5540279fee1d6b08396139, 2392ac2ab63e40648dec86a60a8c25ec, +3 trace refs
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.31; entities=[]; refs: 077b998b6ddf43d3bda66e9d684e800b
- **14.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b0d3bc19de344c99a378da1045238bfc
- **14.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0965a08b96ac46beabfd1f400eefd801
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:339, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:339"; player_identity_confidence=0.31; entities=[]; refs: b297515f8a4f4b6cb0d61fd296e1d2e7
- **15.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:312; state="success"; refs: d060c8ae89fd4fcca9f9117cacbb1a71
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 3493d77bbcaf4a5d9ff22c721021de70
- **15.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4c839f012159492c9e9f4b8a612713bd
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 20.8s; refs: 39d4588156af4ca494edd8d4f8ed1a4d, 59ec9aff004247a7a67cf23365d874f3, 8a8dfb4dcfa341d68af00e7107161da3, +23 trace refs
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a7e80d7e5a4496eb75fe179bb016dd0
- **16.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:336; state="uncertain"; refs: e58b5b860aa8491f8c2ec997ea2ec6be
- **21.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:420; state="active"; refs: 8f6159661e4740949df934dfaa70e770
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:420; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 43575ecdecfb44508c80d1026f6c1da4
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 67aae7b45a91412da9bc4322609f7639
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:428; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 21.6s; refs: 533c1eccce444f8396c90156e2d620a3, 3da26be2315b46f19d827ea4c863d033
- **21.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:428; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 79ecab46e4f04d76857703bd525d3d28
- **21.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 144ea9bc0d4941448af530f8c33c9005
- **21.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4a073c0852f7471d92deb76b7cbd465e
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:436; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 22.4s; refs: 27fe95badb12473e9ad02900e7e3556b, 4bc598ea8ef142cba325241f65d19994, 50772ce8f3a44302b9d2c60bb124cf79, +1 trace refs
- **22.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c25725a512c74387b8e092c0ff06a292
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8294a144942b41fcb10afa07fcdb02e2
- **22.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:858, identity=0.56, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:444; player_track_id="cpu-provisional:gga-1:blarglike:858"; player_identity_confidence=0.56; entities=[]; refs: 646cc0e0a75a49ae959b4b6f78ce2fea
- **22.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.91, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:448; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.91; entities=[]; refs: 9b2f4512bda04d38953af5bc4d940641
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:452; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 24.8s; refs: cdb4995499034e2d9574ea30188dc787, 5ca5098948634e2bb41bd4c3190b9780, a6a44a0698c84fb2aace25cf831b3261, +8 trace refs
- **22.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.94, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:452; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.94; entities=[]; refs: 19895c1efd0548f9b6ce64ebdfee19db
- **22.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: dd1cece42c4c4b938d7bb9c9eaa103f7
- **23.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.95, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:460; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.95; entities=[]; refs: 0d14b4aeaf3c43a980d6048e28b33d02
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.96, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.96; entities=[]; refs: 6bedb38ee26f4353889353b8d09f03f8
- **23.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.97, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:468; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.97; entities=[]; refs: 5c34acc8962e4bf4b495f219009999ae
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.97, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.97; entities=[]; refs: 272b28997f2447f29baa7dabd1d349eb
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.97, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.97; entities=[]; refs: 7280581e8d174a0b93f5ef6031b81539
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.98, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.98; entities=[]; refs: 6a12281980d540f9b93ad1be60d74f67
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.98, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.98; entities=[]; refs: f70228ff3622464aa7dfd391048034d4
- **24.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.98, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:492; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.98; entities=[]; refs: 77b8738cd8de47c19a2d41b6186ef8da
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 17e2e21286934b10b03c12429aa156fa
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 25.2s; refs: 13c8230afad5418a84bcc5427307bd82, 6ba43a7f140149dca988c9cccc37311f
- **25.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.98, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:500; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.98; entities=[]; refs: 36f674480179427aac7dd9650045143b
- **25.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 45191916fb8c42899c9086487215c407
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.98, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.98; entities=[]; refs: a2bcca0b7f954f17a08451bccb5089c3
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:508; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 32.2s; refs: 3e66000af0d94cd1bc64e15c756d834b, e30674d1e19f430f991d2c5cf57dec0d, 8b144742f2fc4c40aa2bcd6aa60c6f5a, +31 trace refs
- **25.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: c035689b809945f0979ddaec0324680b
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.98, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.98; entities=[]; refs: 77ac9a0d359f42dabac078e10ac2fd89
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: d2707e1398fd44358eb355b7e5c11906
- **26.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:520; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 03017105c66c4d029f143d7d2e99bcd1
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 470d2eb144c8493fbbcd54cbcc14b3a8
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: cf3980d59a83445b88ed6659b4bce756
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: e55e305bd5684204b7323e21a7165eac
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 9c3a5a362ab74c5eb518f4081e2e0c8c
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 2d7a708a783f493095002892f40f7a4a
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 94c30648199e4033b455f9cc31ffcd13
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: efeef25917424937a967dcefc22ac692
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: b8963084bf0c4c5caa1349f325f9b509
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 1f35601f125545648053b3386a9b8aad
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 1d22505400dc47c79937953d1bfc7c5c
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 45748a016d4647faae4dccbc978a25ec
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: b44d429eccfb4ba6859089c7575c669f
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 84a6bf25712f431c8f6e5b8791e18f4a
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 44634038535b4f82ad5c8ee1fdd3419a
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 871d243d8dee42338b4187bffde56063
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: a6fe8746f9de463fbdb2bbe0a8ecd2a7
- **31.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:887, identity=0.99, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:632; player_track_id="cpu-provisional:gga-1:blarglike:887"; player_identity_confidence=0.99; entities=[]; refs: 004e03cbf4304cea9d89e1896c899d7c
- **32.40s | G2** Lifecycle active->failure; obs=gga-1:blarglike:648; state="failure"; refs: 5a2462ef19ca49a5a0147fad84774c57
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 75a2845911b041e89c539a91c21280c5
- **32.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: e17991fd119245078b6cc7de990e8d85
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 23 times through 37.0s; refs: 8bf919ae70b34c638be4f0dcd1235e36, 6aa004e663af4db4b9000b7d2e9b8895, ad07c30292514b749e8c20e5bc37ce6e, +20 trace refs
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58f9df5cdd09409791447f8bc3c7fa24
- **33.60s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:672; state="uncertain"; refs: 399b11f70c204ce48d66600db6468b83
- **37.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:744; state="active"; refs: dc2ff3ea5b08479fa1d26fcb4bfd6e79
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: b37354e1838a4fd6ae65cceb49fc8236
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2c13085135be4bf6a8c11fd0f6e2f660
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 48.4s; refs: b35c18f000c94a569502ac84dfe664fb, 3b572d5836614986a0fd12b2315c1195, 4f05262940c9437eb5a8a542abd7db29, +50 trace refs
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1a82d704ba8a40479b2f17f530bc0b39
- **37.80s | G4** Physical input dispatched: ArrowLeft; action={"_behavior_expected_effect": "complete advance gameplay", "_behavior_objective": "advance gameplay", "_behavior_objecti; refs: b211295010bd4055b5e8767fa9f6b666
- **37.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 62265bcc9cbd434eaf619ad77d6d5cd3
- **37.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1459, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:756; player_track_id="cpu-provisional:gga-1:blarglike:1459"; player_identity_confidence=0.0; entities=[]; refs: 7062c9911e934775907a856521c4c63d
- **38.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1459, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:760; player_track_id="cpu-provisional:gga-1:blarglike:1459"; player_identity_confidence=0.0; entities=[]; refs: 7a655092ebd543d693778907ae96efaf
- **38.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1594, identity=0.37, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:764; player_track_id="cpu-provisional:gga-1:blarglike:1594"; player_identity_confidence=0.37; entities=[]; refs: 4ff98b7e80fe49179167a21138f69f85
- **38.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1594, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:768; player_track_id="cpu-provisional:gga-1:blarglike:1594"; player_identity_confidence=0.17; entities=[]; refs: 400c3198fad44a638c53042c5b184da9
- **38.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1641, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:776; player_track_id="cpu-provisional:gga-1:blarglike:1641"; player_identity_confidence=0.0; entities=[]; refs: ec3cd6bbaf4d4ef9b4c173230b98cac6
- **39.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1641, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:780; player_track_id="cpu-provisional:gga-1:blarglike:1641"; player_identity_confidence=0.0; entities=[]; refs: f225d4e2e37249ca988bbf13f1ec914c
- **39.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1659, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:784; player_track_id="cpu-provisional:gga-1:blarglike:1659"; player_identity_confidence=0.0; entities=[]; refs: 544df3da5eae4420868abff7d6860eec
- **39.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1598, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:788; player_track_id="cpu-provisional:gga-1:blarglike:1598"; player_identity_confidence=0.46; entities=[]; refs: 83ec5e03a1d24c9490be0948f33c3eca
- **39.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:792; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: feca4a6a874f4e3c852036b2c1587a32
- **39.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1678, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:796; player_track_id="cpu-provisional:gga-1:blarglike:1678"; player_identity_confidence=0.46; entities=[]; refs: fc0ba4bd761c492ca8e4b49d4448c1cc
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 76ab84c392eb44078fa5c07ec88344fe
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 68a290d583374453ae805d78a3264c40
- **41.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1719, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:820; player_track_id="cpu-provisional:gga-1:blarglike:1719"; player_identity_confidence=0.46; entities=[]; refs: 5abbfaca80d940ecb27837c7f399762d
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1729, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:1729"; player_identity_confidence=0.46; entities=[]; refs: 006a801e7ff14d8babbf8ec2ec8e3df6
- **41.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1738, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:828; player_track_id="cpu-provisional:gga-1:blarglike:1738"; player_identity_confidence=0.46; entities=[]; refs: d323b96035fb41debbbe99e4a5fb6a1d
- **41.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:832; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: a52c8ff00c644187b3a43084f7c903c0
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: ab48bbdbc9494b48994f37c050e7c2ed
- **42.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:840; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 797007b1dd6e4b078a7852876b9144f3
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: ed0713b612434d0fbc8a35b81727f382
- **42.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1790, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:848; player_track_id="cpu-provisional:gga-1:blarglike:1790"; player_identity_confidence=0.46; entities=[]; refs: b073b736d6644b849daffdd66eaf13cc
- **42.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1799, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:852; player_track_id="cpu-provisional:gga-1:blarglike:1799"; player_identity_confidence=0.46; entities=[]; refs: ba83722f45ce48d2b93015b7f575e327
- **42.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1808, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:856; player_track_id="cpu-provisional:gga-1:blarglike:1808"; player_identity_confidence=0.46; entities=[]; refs: fc23de0884b4453a90948a60e6e72881
- **43.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:864; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 6830c70df1f043718bbdf56751363ad0
- **43.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:868; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: d668bf5d9d9d4bf6a81ed85c9ed212fe
- **43.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:872; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 9007ddd4db654ff1a6694d1081990f6b
- **43.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1840, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:876; player_track_id="cpu-provisional:gga-1:blarglike:1840"; player_identity_confidence=0.46; entities=[]; refs: 7ff48862373b41adb44294456a18fc5e
- **44.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1852, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:880; player_track_id="cpu-provisional:gga-1:blarglike:1852"; player_identity_confidence=0.46; entities=[]; refs: 4551ed0597ce40bd902e4ae5f877906d
- **44.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1863, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:884; player_track_id="cpu-provisional:gga-1:blarglike:1863"; player_identity_confidence=0.46; entities=[]; refs: cebf6235bfaa43e2b0a26d75e4127b6e
- **44.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1874, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:888; player_track_id="cpu-provisional:gga-1:blarglike:1874"; player_identity_confidence=0.46; entities=[]; refs: 1882cca04b074010af74ecb8a17d4435
- **44.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:892; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 93614d8c3b284da1942c210fcd8bdd80
- **44.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:896; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 9d2e2a00f838448091870c6aed06ff2e
- **45.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:900; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: ca77ec84c8b04b7b91f5f764ccd1eb1e
- **45.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:904; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: da0f4b5613b748f9860c5cf58bdea8bc
- **45.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1927, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:908; player_track_id="cpu-provisional:gga-1:blarglike:1927"; player_identity_confidence=0.46; entities=[]; refs: 3a09e425dc224b4090b96725bc203f2d
- **45.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1936, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:912; player_track_id="cpu-provisional:gga-1:blarglike:1936"; player_identity_confidence=0.46; entities=[]; refs: 028eb1661ff74522a45acd9b79c86940
- **45.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1947, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:916; player_track_id="cpu-provisional:gga-1:blarglike:1947"; player_identity_confidence=0.46; entities=[]; refs: 81183ee2cc12413a8ac06be5559a8299
- **46.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:920; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 0d09c4444a9c489398ac6f1ec4e013dd
- **46.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:924; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: e2ad765d649c4f4081b72ffbae6ecc21
- **46.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:928; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: a012304c2695435bae548648883cb619
- **46.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:932; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 75a114a295d04ca0910d4f98f6db0367
- **46.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1978, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:936; player_track_id="cpu-provisional:gga-1:blarglike:1978"; player_identity_confidence=0.46; entities=[]; refs: 1bf551c2572646c8af5bed9e24d39b8f
- **47.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1989, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:940; player_track_id="cpu-provisional:gga-1:blarglike:1989"; player_identity_confidence=0.46; entities=[]; refs: fd9d70c8187a49a39915d40c577bd0cc
- **47.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2001, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:944; player_track_id="cpu-provisional:gga-1:blarglike:2001"; player_identity_confidence=0.46; entities=[]; refs: 63e4e99843954245a6ae2873ff948993
- **47.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2013, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:948; player_track_id="cpu-provisional:gga-1:blarglike:2013"; player_identity_confidence=0.46; entities=[]; refs: 67b2a19190894790bb5dc83b4e549efb
- **47.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:952; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 4d4c1419b3b94381995732fcfd0f9c56
- **47.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:956; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: 0cb239a6c55c4d2d89738052f573dd79
- **48.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:960; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: f2a5abd316a946b6b0237ba2384ae0f9
- **48.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1669, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:964; player_track_id="cpu-provisional:gga-1:blarglike:1669"; player_identity_confidence=0.46; entities=[]; refs: aeb17ef82adb4b6f9a39cf25a2c79d38
- **48.60s | G2** Lifecycle active->failure; obs=gga-1:blarglike:972; state="failure"; refs: 7a085e45b7d14ad3a86f70b16d0c680b
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:972; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 2922b96dadf74f51bb6ebf5d9459718c
- **48.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 28052045436745abaf0427776a6a0fc2
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:976; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 53.8s; refs: 91159664b017438bb112fa6d9d9f7f3b, 4c1bfd4e4f614aa7bac83818d4831d6b, 55c8f529a150432ba93290b9c4092f8c, +23 trace refs
- **49.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 080266a54d0144118da2c0fc41b56fab
- **49.80s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:996; state="uncertain"; refs: 74d802aad00e42c591fc67a710ef958f
- **54.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1080; state="active"; refs: 70f2d19bf0da4950ba503eef2a98cd32
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1080; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 973c4ac4919846439784651496d53f41
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 01a041d27e0e48cd9bb3a44fb32104b0
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1088; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 57.4s; refs: 1230509bf2484237bec63447920d764f, 628aa7ed028547d5b205069b037e35ee, 393b8d83ca7143b8b83b0725cb043c6d, +13 trace refs
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5d63000ccd1f435e8ed679a03950383e
- **54.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6b24e28c56d24d67b4e663513bfd32eb
- **54.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ddf7be71e46e4fddab9688671a2ae192
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 916e39ffa68d4062a039e5f2336eb2c3
- **55.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2309, identity=0.32, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1100; player_track_id="cpu-provisional:gga-1:blarglike:2309"; player_identity_confidence=0.32; entities=[]; refs: 6620fd71e0b84eabb05997f9ff114b67
- **55.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2309, identity=0.16, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1104; player_track_id="cpu-provisional:gga-1:blarglike:2309"; player_identity_confidence=0.16; entities=[]; refs: 73f37a3dd5144ed2a2d7939db529663f
- **55.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2309, identity=0.16, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1108; player_track_id="cpu-provisional:gga-1:blarglike:2309"; player_identity_confidence=0.16; entities=[]; refs: aedd40b940324f65959d76682fcd5733
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ccccd6db001a4afb964ff03bc370503f
- **55.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2394, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1116; player_track_id="cpu-provisional:gga-1:blarglike:2394"; player_identity_confidence=0.0; entities=[]; refs: f7f5930aabd143c99954f6d61fb98075
- **56.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2394, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1120; player_track_id="cpu-provisional:gga-1:blarglike:2394"; player_identity_confidence=0.0; entities=[]; refs: b7146fdb8c664ddf9fecf50137d99747
- **56.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2394, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1124; player_track_id="cpu-provisional:gga-1:blarglike:2394"; player_identity_confidence=0.0; entities=[]; refs: 8c1072d0aecd480d91f4a53f6fec5cad
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5579775beb324432b8d035a1752d498a
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 877f2b2aa2894e6fab7e78558b3b5378
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3bf67929cfb24be687d164e25236a111
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1152; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 9eb0d152301b437f96bb0697363d5d9b
- **58.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b6df62e2b2c46ec9c6f79565bd2ef86
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1160; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 59.8s; refs: 55a35a9f080847e58dc0e4d6bbc62011, 3f4efcf879f74417b1033f8618dfccaa, 6a77a25477a84da29038a5c4a7a322cd, +7 trace refs
- **58.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 57134d127b8e4fbb8a26bf72a40ed1fa
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 53c36190473a4812a158fa516323f210
- **58.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2483, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1172; player_track_id="cpu-provisional:gga-1:blarglike:2483"; player_identity_confidence=0.0; entities=[]; refs: 2acad26040464e5aaaafb39449c8a90f
- **58.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2483, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1176; player_track_id="cpu-provisional:gga-1:blarglike:2483"; player_identity_confidence=0.0; entities=[]; refs: 2b1e68c96298440baf7082dc875a5c2f
- **59.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2483, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1180; player_track_id="cpu-provisional:gga-1:blarglike:2483"; player_identity_confidence=0.0; entities=[]; refs: b270964cfb3446949409e89efc98eb90
- **59.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2483, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1184; player_track_id="cpu-provisional:gga-1:blarglike:2483"; player_identity_confidence=0.0; entities=[]; refs: bbd2ac65aa9440e0a55949a8c2a9d7d7
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ae457a6b40564da4931574bbdd23bb16
- **79.02s | G4** Inputs released during interruption; refs: e8abb3bcea6d495a97e9d55a4d6deadf

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 1, "failed": 0, "incomplete": 0, "timed_out": 2, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 2}

Classification freshness: `current`; classification duration: `45.626s`; investigation duration this resume: `60.537s`; cumulative investigation duration: `60.537s`; per-issue limit: `30s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `43.811s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| BLARGLIKE-IDENTITY-UNRESOLVED | timed_out | timed_out | 30.261 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |
| BLARGLIKE-LONG-DISPATCH-GAPS | timed_out | timed_out | 30.276 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |
| BLARGLIKE-BEHAVIOR-VISUAL-EVIDENCE | deferred | None | N/A | N/A |  |

Codex reported 3 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


