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
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 11.128053010907024, "source_observations_complete": true, "updates": 203}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8c264e5a262a4cfcaaec1fa689401667` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `720d05b7329842899c95bb318851c6b3` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `304e11f9c8ea422398516417dbeb2152` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6fb3bd9fc10049a280a0bf9534694ba2` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `07f1f69b0e274b36a499d3e7aa1b921a` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `472418514e9749f5a83dc48b28322971` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c3a402d1acc4470e9eb38d98f377b2a5` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3f25725e047b4ddfbd89d1b9895186a3` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `86db3336af8646208a8791b00c91dbed` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8ca4294c6479495ca2551aa33ce0fd63` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b55ed7364d1e469eb035d31df3e7b279` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `20522a41ddf9481b97d3e3e279498a90` at `3.4s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 13, "motion_identity_observations": 13, "physical_input_events": 207, "semantic_identity_observations": 0, "spatial_updates": 203}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `07f1f69b0e274b36a499d3e7aa1b921a` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7a3bafa426094670b01de31577928ce7` at `20.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `57c8f7b1047547ecb11eef8a778aec10` at `20.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4ffdbb3bb27c4a29ac66f6b8e6a5ee3f` at `20.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2b6386b9b3f94b6ebdcd91d0ef7e20ff` at `36.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a93b0765df8e4d9a8f05d05a117ba807` at `37.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0d2f49c8d63645a79ca8972c274c5d75` at `37.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6c4333594ab94ffbba33f1f25bb1ec7f` at `52.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ddb7f045785448b08e228418e53fbc30` at `52.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bd974d53b5d748348b5cb4667ce578cb` at `53.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2472f0455573463cb2828babb542b724` at `53.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed6104ba4d42473d8c91d9b319eb4f75` at `53.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-88-spatial-blarglike-60-lifecycle-gated-seed67_r01"}]}}`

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
Value: `{"event_count": 4235, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 46, "inference_events": {"count": 46, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.824384931998793, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008963767992099747, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 3, "samples": [6, 7, 8]}, "http_request_latency_s": 0.4937418010085821, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005034617002820596, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 10]}, "http_request_latency_s": 0.3781249879975803, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006070651987101883, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.37991805700585246, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004676654993090779, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [11, 14]}, "http_request_latency_s": 0.3871563930006232, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005571385001530871, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [11, 14]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 46, "owner_transitions": {"count": 7, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:256", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:364", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:592", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:696", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 9270680, "dropped": 0, "dropped_essential": 0, "events": 4174, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0022070150007493794, "instrumentation_overhead_s": 0.4374433555349242, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 291, "saturation": 0, "serialization_s": 0.09303296447615139, "total_instrumentation_overhead_s": 0.4374433555349242, "trace_bytes": 9270680, "trace_writer": {"bytes_written": 9270680, "dropped": 0, "dropped_essential": 0, "events": 4174, "flush_complete": true, "flush_duration_s": 0.0022070150007493794, "instrumentation_overhead_s": 0.4374433555349242, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 291, "saturation": 0, "serialization_s": 0.09303296447615139, "total_instrumentation_overhead_s": 0.4374433555349242, "trace_bytes": 9270680, "write_errors": 0, "writer_busy_s": 0.23592118243686855, "writer_terminated": true, "written": 4174}, "write_errors": 0, "writer_busy_s": 0.23592118243686855, "writer_terminated": true, "written": 4174}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 291, "mean_s": 0.068114, "p95_s": 0.076, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 291, "mean_s": 0.04268510373562488, "p95_s": 0.07780598601675592, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 291, "mean_s": 0.126243, "p95_s": 0.1712, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 3, "trace_errors": 3}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f97e582fe18940a8b574aa7227452424` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bcffafcf291048d88fec4693aa7d56df` at `34.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4d8a1476b28243a7a2d671b2a78a22b3` at `51.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 45, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 46, "successful_responses": 21, "valid_empty_actions": 24, "valid_empty_requests": 24}`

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
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 290, "delta": 291, "effective_actions": 581, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}, {"effective_actions": 581, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 291}]}, "blarglike": {"completed_actions": 290, "completed_execution_ids": {"count": 290, "samples": ["000441dc05bc4d8daef7e56519dcfeee", "03bbb4cf6e5747c0ab2f47954b100ca2", "042b064153a3458eaabd60045cd063b4", "0456535ce956465fb31d8190d8a5b99f", "05daf62ffce84668ab88e63db7d5f130"]}, "completed_programs": null, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 83, "samples": ["03bbb4cf6e5747c0ab2f47954b100ca2", "05daf62ffce84668ab88e63db7d5f130", "09028dcfe49542cab9b80fa3ac920670", "09adf4bcd40549fba1571e7fad71ce08", "0a5610cf252b400b978f805bb876359f"]}, "cpu_opportunities": 208, "cpu_suppressed_by_lifecycle": 208, "dispatched_actions": 207, "effective_actions": 581, "effective_minus_traced_completed": 291, "physical_execution_ids": {"count": 207, "samples": ["000441dc05bc4d8daef7e56519dcfeee", "042b064153a3458eaabd60045cd063b4", "0456535ce956465fb31d8190d8a5b99f", "09b8bfd96fc142fb971f219b80589ff1", "0a9bd59d74544cdb86d1db24e325aedc"]}, "physical_inputs": 207, "selected_action_decisions": 291, "selected_decisions": 291, "selected_execution_ids": {"count": 291, "samples": ["000441dc05bc4d8daef7e56519dcfeee", "03bbb4cf6e5747c0ab2f47954b100ca2", "042b064153a3458eaabd60045cd063b4", "0456535ce956465fb31d8190d8a5b99f", "05daf62ffce84668ab88e63db7d5f130"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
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
Value: `{"episodes": {"v10-2-88-spatial-blarglike-60-lifecycle-gated-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 291 | 222.322 | 0.04268510373562488 / 0.07780598601675592 | 291 / 0 | 291 / 0 | 0 | 0 | 291 / 0 | 207 | 0.21386571562790496 / 0.23032380099175498 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 291 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 207}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 291 | 0.04268510373562488 / 0.07780598601675592 | 291 / 0 | 291 / 0 | 291 / 0 | 207 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 291 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/291 | 0.0% | no attributable action-effect or objective-progress evidence (291) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 146 | 0 / 0 | 114 | 114 | 0.0 | 0 |
| 30.0–60.0 | 145 | 0 / 0 | 93 | 93 | 1.0 | 0 |
| 60.0–78.53479312401032 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `1ac13bd6bfaa4ce780b301cf6af6ea53` |
| 1.2 | 0 | 0 | 0.0 | 0 | `544979f7bb5d41d3b323a691413febbe` |
| 2.2 | 0 | 0 | 0.0 | 0 | `9f4fcb328d5547138e2c57700aaa33bd` |
| 3.2 | 1 | 1 | 0.0 | 1 | `2e331f16704b48fb96502ef3f2527b17` |
| 4.2 | 1 | 1 | 0.0 | 0 | `481192ac42ef4c39a37fc1b3e53e9245` |
| 5.2 | 1 | 1 | 0.0 | 0 | `2167aaf8abe449399151ccc26c8820ba` |
| 6.2 | 1 | 1 | 0.0 | 0 | `8e41e0815e5f40868cba459d9dc4f3c9` |
| 7.2 | 1 | 1 | 0.0 | 0 | `150661e484a94463818592cb28917dd7` |
| 8.2 | 1 | 1 | 0.0 | 0 | `61ee75a01347441eb848259b1831427a` |
| 9.2 | 1 | 1 | 0.0 | 0 | `46ce860fbb7947eba62b2e532c8608c9` |
| 10.2 | 1 | 1 | 0.0 | 0 | `95dc88301e634efd86f31b9037297868` |
| 11.2 | 1 | 1 | 0.0 | 0 | `29e473beef0146b7968a6671615491af` |
| 12.2 | 1 | 1 | 0.0 | 0 | `7478b436a4b24daaa62a3ee17f69ee66` |
| 13.2 | 0 | 1 | 0.0 | -1 | `6eb548eed6c64a8aae9f6839635e3491` |
| 14.2 | 0 | 1 | 0.0 | 0 | `7686d117b59c4322a75a09e63009139e` |
| 15.2 | 0 | 1 | 0.0 | 0 | `4b9fdef6199b48928e0980936dd70bf9` |
| 16.2 | 0 | 1 | 0.0 | 0 | `29503f9e484248e395841b1ad612324c` |
| 17.2 | 0 | 1 | 0.0 | 0 | `f7c22c15220746faa171eb921f3f9b2e` |
| 18.2 | 0 | 1 | 0.0 | 0 | `269816754ea14b449d526eabdbacb7bc` |
| 19.4 | 1 | 1 | 0.0 | 1 | `1132fe3103b94e3ea3c31ae1e3a5d192` |
| 20.4 | 1 | 1 | 0.0 | 0 | `d449b41050df430a850d1976150e15f1` |
| 21.4 | 1 | 1 | 0.0 | 0 | `ed1a34a298964f40ac0cbe7a33d23be0` |
| 22.6 | 1 | 1 | 0.0 | 0 | `8422b7d5a3554d8fb60ca640343e81dd` |
| 23.6 | 1 | 1 | 0.0 | 0 | `921c1315c8ad41828286d9e81d473742` |
| 24.8 | 1 | 1 | 0.0 | 0 | `a6bee6f723ec45368a31de620bc24c3e` |
| 25.8 | 1 | 1 | 0.0 | 0 | `5a406d7d9abc4fddaad02d6a7fc5d2bf` |
| 26.8 | 1 | 1 | 0.0 | 0 | `052fabf5679a4fa5ad4f199afeacdc51` |
| 27.8 | 1 | 1 | 0.0 | 0 | `5234e4d7af594489b9599cfdab80fea7` |
| 28.8 | 1 | 1 | 0.0 | 0 | `671a13efcd7f48e69e069b92c551259e` |
| 29.8 | 0 | 1 | 0.0 | -1 | `8d312d36a95448f6864145cb2e586136` |
| 30.8 | 0 | 1 | 0.0 | 0 | `4e6b1eb67d1f427f8a2e62c15afbfe2a` |
| 31.8 | 0 | 1 | 0.0 | 0 | `452be9d65648463dbfe6401318055ea4` |
| 32.8 | 0 | 1 | 0.0 | 0 | `b8796adca37d44ababd456919b37aac6` |
| 33.8 | 0 | 1 | 0.0 | 0 | `f1391a358c4e40f9ac8e7371326d116e` |
| 34.8 | 0 | 1 | 0.0 | 0 | `1061cf27d8264105ad67840d9f1eed9f` |
| 36.0 | 1 | 1 | 0.0 | 1 | `08ef2e43ffbf43c8a0b388de9a185650` |
| 37.0 | 1 | 1 | 0.0 | 0 | `17a0183ebc294858a33f9d4d14c69c62` |
| 38.0 | 1 | 1 | 0.0 | 0 | `9f01312ce3ad48d5957e88d21007c732` |
| 39.2 | 1 | 1 | 0.0 | 0 | `0b3a2598bf4048a0ba4b5e1096533594` |
| 40.2 | 1 | 1 | 0.0 | 0 | `ee2dd7d22b034e3990f5615cc3e663d4` |
| 41.2 | 1 | 1 | 0.0 | 0 | `d090951e9628403abb92b9bb44f7d171` |
| 42.2 | 1 | 1 | 0.0 | 0 | `2f238ad62046425fad51fdeb2983cdd1` |
| 43.2 | 1 | 1 | 0.0 | 0 | `4fee5f05d04742d8af7f07729998eed6` |
| 44.2 | 1 | 1 | 0.0 | 0 | `f95d1934dcec42c3a7e5c306f8b705ad` |
| 45.2 | 1 | 1 | 0.0 | 0 | `963d883b20004217852c4e5f48d44ad1` |
| 46.2 | 1 | 1 | 0.0 | 0 | `c32c0e98d689438f912888ba360e6be5` |
| 47.2 | 0 | 1 | 0.0 | -1 | `10f0c2102e33465bb41444e5ad1d0b10` |
| 48.2 | 0 | 1 | 0.0 | 0 | `877065287a0a408682f46195f9355320` |
| 49.2 | 0 | 1 | 0.0 | 0 | `3d88f05c73f14a96b378e7ef80d0fb09` |
| 50.2 | 0 | 1 | 0.0 | 0 | `5a839ce020434cc29857e98518c2c0f1` |
| 51.2 | 0 | 1 | 0.0 | 0 | `aafe276d0d284cbcb3c1d4451efdd7e3` |
| 52.4 | 1 | 1 | 0.0 | 1 | `639c5dc7470445dc908651e61542c092` |
| 53.4 | 1 | 1 | 0.0 | 0 | `07ba9415f5fe484787c6a8d7128da9f7` |
| 54.4 | 1 | 1 | 0.0 | 0 | `02a3c8dce9ab4fb190be8c36d2b37d4b` |
| 55.6 | 1 | 1 | 0.0 | 0 | `5b95fe85f9ea48b0b749c8a9f38c357e` |
| 56.6 | 1 | 1 | 0.0 | 0 | `7fb7299d1a6242ca9f501f73d4f75367` |
| 57.8 | 1 | 1 | 0.0 | 0 | `b865af6c8b51400d9ca0740f0dd5cfdb` |
| 58.8 | 1 | 1 | 0.0 | 0 | `de0877dfae3a4ae394e41acf98a7fec7` |
| 59.8 | 1 | 1 | 0.0 | 0 | `02e7eb81c11a4c3cb2b3d5db572dddc5` |
| 60.0 | 1 | 1 | 0.0 | 0 | `ebf1afa079164e0381dc7b2ed20e4d45` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=291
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
| blarglike | 207 | 5 | 61 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 16 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=16.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-88-spatial-blarglike-60-lifecycle-gated-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: aed6ed88bd844366b78703983a4a6d6c
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 0082f0f0eb7945d4a4ab6abfec080f34
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed24724dbcdc4761acec8072331d569f
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: d9670f92c4084e2e9d425082819b94de
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: dde04b07088342cc8681f3ea3b9680c5
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c013350250724786967b6a558639308e
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 86f4be9b6c614c1fa3c5dd940616dd47, 0cd19527f150478694a8b18a6e44d8aa, de6a25dfe0ad4f99a52d61081acf6bb4
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3587fef1a50e4cf0a46b6d39350b2033
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: 80d163b0471647db9baf6fd1dde6ae1e
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 58 times through 12.6s; refs: 9d10c74d8777454b93df216075d9b7a9, b6e8fabded7f456987be8bfda4b0f0c9, a9b36ed85466463696159a98ed69074a, +55 trace refs
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8c264e5a262a4cfcaaec1fa689401667
- **1.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f4f9cd4ebce64ff59b7451895428789f
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c17f2f07949e4b94986c6ef914835f42
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 720d05b7329842899c95bb318851c6b3
- **1.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.38; entities=[]; refs: 304e11f9c8ea422398516417dbeb2152
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:45, identity=0.45, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:45"; player_identity_confidence=0.45; entities=[]; refs: 6fb3bd9fc10049a280a0bf9534694ba2
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.68, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.68; entities=[]; refs: 07f1f69b0e274b36a499d3e7aa1b921a
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.51; entities=[]; refs: 472418514e9749f5a83dc48b28322971
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.51; entities=[]; refs: c3a402d1acc4470e9eb38d98f377b2a5
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.51; entities=[]; refs: 3f25725e047b4ddfbd89d1b9895186a3
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:114, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:114"; player_identity_confidence=0.31; entities=[]; refs: 86db3336af8646208a8791b00c91dbed
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:82, identity=0.23, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:82"; player_identity_confidence=0.23; entities=[]; refs: 8ca4294c6479495ca2551aa33ce0fd63
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:110, identity=0.44, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:110"; player_identity_confidence=0.44; entities=[]; refs: b55ed7364d1e469eb035d31df3e7b279
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:163, identity=0.30, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:163"; player_identity_confidence=0.3; entities=[]; refs: 20522a41ddf9481b97d3e3e279498a90
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: a7d504e616e943e683ef358c50546cbe
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 922eb99213cf4a9a90509091bbdff18f
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 249e63131f534c77b2497e066c67a85e
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 67343546c72540daaaba94fd44eb5e0d
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: e55d9c6036bf4d06bb569adc5c5f57ff
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: db1a16c235fe4457a6fbee732358dee3
- **6.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:124; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: b39d39c9fa7e4b3794ae58180e8a66cb
- **6.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 56598aad00744740a570a36a2d4021ca
- **6.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:132; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 863736663f2a45cd9d3cbeef3624f790
- **6.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:136; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: c9aea3559b6c41f5a04e3df18896e992
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 2b32031d70df477c86334aa64aa3ac55
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: ec7a29d3d5434ee782cf8e16e76bd9bf
- **7.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:152; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: c75909cd1cd045018b0cbd22280c7d16
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 500f947eb0534b88a26394e7c591af65
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: c242b18a2e554e3e96212e290972ea33
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 16bd6c5a772d4b41b8a702d69e1e3172
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 67b99f6ac964421897a97975359761a0
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 5d01edf8f59d4e008fd5280add18c9ca
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 033392f59d264943b2bbdc82aa8e2474
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: f72e16e54303423883a9f786c3ec0bb2
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 1e370b148489410997021427e5fab475
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 256ac8c300134b018a5344874ad79d9b
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: b52b8295735a4a7c91a91693a1cce71a
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: a44998b2a8054b3cbc375360d39caed1
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 68285d5b4fcb41d69ddeb3811da6bf1b
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: e45298bf57624d87806a0d85c6db86be
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 43e0a7ec5052459fa7cefe461f3f7591
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 1dcb93ac6af9434cb96c6b7a3e023440
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 39d22b2e208546ad839b295acd843894
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 022b41adcef04f02b866d510fc71ae72
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 4009211f64f44079b0e5fe3185791458
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.48; entities=[]; refs: 71369b9ed53e421caedd391a059b2ae7
- **12.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:256; state="success"; refs: 5e75db36652647228a71bf8d6e7bde00
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:256; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a490d3f5343947f3951b5db8447d4115
- **13.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 0f4fffb838e94ef5b00327d69923818f
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:260; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 18.0s; refs: c8b09a9d8c614816997f87a8ab10819b, e34f47433df54082bcd8d9b849847d8f, 82853793d8bd41e98ebb94a2a20280a1, +23 trace refs
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c784d9e08e23410887bad799a3b39e07
- **14.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:280; state="uncertain"; refs: 8322c85c88b3465cb328c2c093ac8a5f
- **18.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:364; state="active"; refs: 3749c6d81a1341ab91d73baf5fac3c7c
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:364; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 82e34f98e9ff409cb00d6b89f0cb8e5c
- **18.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:364; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e194ed5aee0541989dd9a8bb741c1077
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:372; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 29.4s; refs: 065bcbe4a0b648639fbdd7376c6644a5, 776ee7ad5f43421dbb5741fb9db23575, e921dff1fd42486bab0ba83cb62b53ee, +50 trace refs
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2c720feba0454811865eb38a0f24aa13
- **18.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 31067a6e5fd542769bdd90799b9b8093
- **18.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ec482c306923490188bf301c44d420c7
- **19.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:711, identity=0.23, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:380; player_track_id="cpu-provisional:gga-1:blarglike:711"; player_identity_confidence=0.23; entities=[]; refs: b164be3ea53c4121a7c8dc210243d7cc
- **19.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:722, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:384; player_track_id="cpu-provisional:gga-1:blarglike:722"; player_identity_confidence=0.0; entities=[]; refs: 04ec43aa11424ec08b67d8ceac24ad34
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:729, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:729"; player_identity_confidence=0.0; entities=[]; refs: 73932d444afe491bae094823d51a6778
- **19.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:729, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:392; player_track_id="cpu-provisional:gga-1:blarglike:729"; player_identity_confidence=0.0; entities=[]; refs: 5833842211f1426aad14136113f863b6
- **19.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:729, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:396; player_track_id="cpu-provisional:gga-1:blarglike:729"; player_identity_confidence=0.0; entities=[]; refs: 522679a35ce14426a0b5f89d8e002708
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 64e6de834eee467ea8a4b4c632f13c21
- **20.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:729, identity=1.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:404; player_track_id="cpu-provisional:gga-1:blarglike:729"; player_identity_confidence=1.0; entities=[]; refs: 7a3bafa426094670b01de31577928ce7
- **20.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:729, identity=1.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:408; player_track_id="cpu-provisional:gga-1:blarglike:729"; player_identity_confidence=1.0; entities=[]; refs: 57c8f7b1047547ecb11eef8a778aec10
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6ab7bf412f70494a8c30f0926611bc35
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0f723c201f8d4c98be9e1291cebfd61d
- **22.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:807, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:448; player_track_id="cpu-provisional:gga-1:blarglike:807"; player_identity_confidence=0.17; entities=[]; refs: 895a8499383a4e4cbe60d41cf305314d
- **22.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:807, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:452; player_track_id="cpu-provisional:gga-1:blarglike:807"; player_identity_confidence=0.17; entities=[]; refs: 5ef9ce1200854b3b9924512fb5badb4b
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9eaf0fdf8b7345728c9264ae368476b2
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bd14c30387d04082b6de3504570b7c96
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 76bb4fb4257e4de79b107cc7db3d31a6
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 23111d4068214d78b79f8e8a8629e71c
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 67c3a647f55240849d63c8c13519e6cc
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:853, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:853"; player_identity_confidence=0.17; entities=[]; refs: 3c2d4f0055804603a4b2b22dd783278d
- **24.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:853, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:488; player_track_id="cpu-provisional:gga-1:blarglike:853"; player_identity_confidence=0.17; entities=[]; refs: 7ecfdd53add24288b867fdea7a18a8d9
- **24.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:853, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:492; player_track_id="cpu-provisional:gga-1:blarglike:853"; player_identity_confidence=0.17; entities=[]; refs: 1e74eb95773247d2b325647f71f52692
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1ff1117078c047dbb9f2174374d42f95
- **25.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:870, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:500; player_track_id="cpu-provisional:gga-1:blarglike:870"; player_identity_confidence=0.31; entities=[]; refs: 400096fe6b9444fba9d8b0f51416769c
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:870, identity=0.31, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:870"; player_identity_confidence=0.31; entities=[]; refs: 7e36a6221c714062b89050a02a4eb130
- **25.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:870, identity=0.45, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:508; player_track_id="cpu-provisional:gga-1:blarglike:870"; player_identity_confidence=0.45; entities=[]; refs: a0b5ec7c86b24da6a72049f44b214294
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:870, identity=0.45, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:870"; player_identity_confidence=0.45; entities=[]; refs: 7a12f250bc5a4b76becfee211604a688
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:870, identity=0.45, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:870"; player_identity_confidence=0.45; entities=[]; refs: d1f533cc1aef4e6ab6c9dc7807778e0f
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 70c635c0461e44dfb6ea8722f6a3d963
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:908, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:908"; player_identity_confidence=0.17; entities=[]; refs: db9ade6b0f2d4f21bc4bef43966e5cf7
- **26.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:908, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:528; player_track_id="cpu-provisional:gga-1:blarglike:908"; player_identity_confidence=0.17; entities=[]; refs: 5403576d4c3d47f19a7fb976c3ddac7d
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:908, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:908"; player_identity_confidence=0.17; entities=[]; refs: 20f47441c786403594d82bd2776eb2d6
- **26.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:884, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:536; player_track_id="cpu-provisional:gga-1:blarglike:884"; player_identity_confidence=0.0; entities=[]; refs: ba65750bac0c45a4a85ec439a75a10ae
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:884, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:884"; player_identity_confidence=0.0; entities=[]; refs: 404913e1aad64340905f8a679969e5da
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:884, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:884"; player_identity_confidence=0.0; entities=[]; refs: 216d64b9c1274bd8848ecb8e635d228a
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:884, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:884"; player_identity_confidence=0.0; entities=[]; refs: 3955b336e2904679871c196ad20992b7
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bf69060417ea4a3994b049a642e9b7db
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:884, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:884"; player_identity_confidence=0.0; entities=[]; refs: 7c2141bb72eb469cb001eb3a110f1ce3
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:884, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:884"; player_identity_confidence=0.0; entities=[]; refs: 731c2f758fb140368cc6688578fa5c4c
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:884, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:884"; player_identity_confidence=0.5; entities=[]; refs: 5a2d30ea5d2241b2bafd980bafb428b7
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:884, identity=0.50, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:884"; player_identity_confidence=0.5; entities=[]; refs: 6307f51134bf4063b03bcac3513cd61f
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:884, identity=0.50, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:884"; player_identity_confidence=0.5; entities=[]; refs: e2d38e89fd51488a80a2335d79539ad5
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 744b88a49cc342e5ba7a03bb1befaa9c
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8f8da3dc1b1141d19c170f9e549b1938
- **29.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:592; state="success"; refs: 56c5c35c970c4ea98d632ae5ca9e3f8d
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:592; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 356c489f04314d4a98011587ab0efc5a
- **29.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 5949ef277b094155a4a85cbbc6f7afff
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:596; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 34.6s; refs: c259085e463c4c9284274e97282a0a45, 62639824493f43cb94d1d054392d2c24, 7d03fa6831384cde92863e229096054e, +22 trace refs
- **30.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3d0bb1981ea44dab6866facaa445f4b
- **30.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:616; state="uncertain"; refs: d5a4e94e44ed41488aced7b54e5697d3
- **34.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:696; state="active"; refs: a88ee0ea137a4bdcb9c3934059896332
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:696; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: bff993cb246c4f05abf05e71ccbcab09
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 012b618d17ee459ea4bff048d8a0e900
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:704; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 46.0s; refs: 40cb3021447b421b8751b311ebdc9123, 121e937600014d1785e9ccca397f1d6d, 3ee0f67a466e4a0f94d621891867872c, +51 trace refs
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 058ba3d06ef14669af47be70f4d59c52
- **35.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: cd0f9027dab04e6cb3c08c5467796c7c
- **35.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 15f58fba27c348fa867cfcb2f0c2951d
- **35.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1263, identity=0.23, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:712; player_track_id="cpu-provisional:gga-1:blarglike:1263"; player_identity_confidence=0.23; entities=[]; refs: 80be1c52ab424434b6f25713838cd0e0
- **35.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1274, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:716; player_track_id="cpu-provisional:gga-1:blarglike:1274"; player_identity_confidence=0.0; entities=[]; refs: 98ab6ecb917142ea8273f3e783131745
- **36.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1281, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:720; player_track_id="cpu-provisional:gga-1:blarglike:1281"; player_identity_confidence=0.0; entities=[]; refs: a55268ed3b8641769ad2bec06e4ec770
- **36.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1281, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:724; player_track_id="cpu-provisional:gga-1:blarglike:1281"; player_identity_confidence=0.0; entities=[]; refs: ff827efcbe45463d87bf083182bfb601
- **36.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1281, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:728; player_track_id="cpu-provisional:gga-1:blarglike:1281"; player_identity_confidence=0.0; entities=[]; refs: 00bb793facbe4bc89de99f857fa87b93
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 005c631020f142e291a81aca628d0297
- **36.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1281, identity=1.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:736; player_track_id="cpu-provisional:gga-1:blarglike:1281"; player_identity_confidence=1.0; entities=[]; refs: 2b6386b9b3f94b6ebdcd91d0ef7e20ff
- **37.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1281, identity=1.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:740; player_track_id="cpu-provisional:gga-1:blarglike:1281"; player_identity_confidence=1.0; entities=[]; refs: a93b0765df8e4d9a8f05d05a117ba807
- **37.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1281, identity=1.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:744; player_track_id="cpu-provisional:gga-1:blarglike:1281"; player_identity_confidence=1.0; entities=[]; refs: 0d2f49c8d63645a79ca8972c274c5d75
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2f1244e34fe045d79d944e9766426a4e
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a9d1d550c880416d87d14d6bd44c61da
- **39.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1358, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:780; player_track_id="cpu-provisional:gga-1:blarglike:1358"; player_identity_confidence=0.17; entities=[]; refs: 8f13d059be33447f8f2ed71652569b67
- **39.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1358, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:784; player_track_id="cpu-provisional:gga-1:blarglike:1358"; player_identity_confidence=0.17; entities=[]; refs: 04d6244d3dd041b69c78785ceb877ba2
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 07f9bc98eb7448bf98c8afbd7de1e278
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3a2c81e50855423183a13919aebe63cb
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: cdf4e194ba6c4f87964ab552ec8b9c22
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ff436129d0de45ba8f4def07d74cc352
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 119707139f0e4c4ebcada3d9a08ef9f0
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7c66b80b7633411688923d66bc91fe53
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8821ffa60f9c4d5aa465e72c51289258
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1420, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:1420"; player_identity_confidence=0.17; entities=[]; refs: 1241e346d4b24be5bce9f121afa4f4a6
- **41.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1420, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:828; player_track_id="cpu-provisional:gga-1:blarglike:1420"; player_identity_confidence=0.17; entities=[]; refs: 872c429734cd49e9b927bc8da2b59cf1
- **41.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1420, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:832; player_track_id="cpu-provisional:gga-1:blarglike:1420"; player_identity_confidence=0.17; entities=[]; refs: a7262c1e16c747e791e129cdae8157fb
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1420, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:1420"; player_identity_confidence=0.31; entities=[]; refs: a9c4217f63304b629b32020c13308f29
- **42.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1420, identity=0.31, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:840; player_track_id="cpu-provisional:gga-1:blarglike:1420"; player_identity_confidence=0.31; entities=[]; refs: ae56621e8be248cead24ad4cdb18d09d
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1420, identity=0.31, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:1420"; player_identity_confidence=0.31; entities=[]; refs: e3323d8c64e541279dddea1610d8bae3
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6f445e49cb0c445ea1e279dc6f65afdd
- **42.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1457, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:852; player_track_id="cpu-provisional:gga-1:blarglike:1457"; player_identity_confidence=0.17; entities=[]; refs: 5606599b8d41478aabc3fbbfa67e363f
- **42.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1457, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:856; player_track_id="cpu-provisional:gga-1:blarglike:1457"; player_identity_confidence=0.17; entities=[]; refs: 408555855fdb4af3b086047bb86b43df
- **43.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1481, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:864; player_track_id="cpu-provisional:gga-1:blarglike:1481"; player_identity_confidence=0.0; entities=[]; refs: 078b25538c484be9a92f2550ff2eb6d2
- **43.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1481, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:868; player_track_id="cpu-provisional:gga-1:blarglike:1481"; player_identity_confidence=0.0; entities=[]; refs: b944cd75a5fa42609092748cc647056e
- **43.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1481, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:872; player_track_id="cpu-provisional:gga-1:blarglike:1481"; player_identity_confidence=0.0; entities=[]; refs: 6c6e2f435dbc46f7944e3a66b164c7d8
- **44.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1481, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:880; player_track_id="cpu-provisional:gga-1:blarglike:1481"; player_identity_confidence=0.0; entities=[]; refs: a8b23ffec86546e08588374388e7599a
- **44.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1507, identity=0.32, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:884; player_track_id="cpu-provisional:gga-1:blarglike:1507"; player_identity_confidence=0.32; entities=[]; refs: fbd76b478e3e4b69ad16158834623321
- **44.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1507, identity=0.32, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:888; player_track_id="cpu-provisional:gga-1:blarglike:1507"; player_identity_confidence=0.32; entities=[]; refs: 29e89c47e40e4916bb92271a05d9eb24
- **44.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1507, identity=0.32, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:892; player_track_id="cpu-provisional:gga-1:blarglike:1507"; player_identity_confidence=0.32; entities=[]; refs: 1aa52cedfe1b4ce599f4e295f5379ec9
- **44.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1481, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:896; player_track_id="cpu-provisional:gga-1:blarglike:1481"; player_identity_confidence=0.0; entities=[]; refs: 2214d97cbf424358a75413744ec2ccec
- **45.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1481, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:900; player_track_id="cpu-provisional:gga-1:blarglike:1481"; player_identity_confidence=0.0; entities=[]; refs: 58e77298005e4f2eb947f53df1e98777
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ebef795c931e405fbcaaba8a1255978e
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 69dad89207984188bf9752b231710e76
- **45.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1165, identity=0.29, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:916; player_track_id="cpu-provisional:gga-1:blarglike:1165"; player_identity_confidence=0.29; entities=[]; refs: ff2d499c20124fa0be480f156aeaa71a
- **46.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:924; state="success"; refs: 7f8f678b33b64e689f7212a5c74e2a18
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:924; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: f7622723173b4f5fba65c840f9075194
- **46.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 6e434abc284648acb3a89ffe5cdcf017
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:928; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 51.2s; refs: 65772ff12eaa4c068c6dfcaf15567ab7, 315456889c5146e78d9804094e032e3d, 38d2019a74e64c7aaf0f04592f51db4c, +22 trace refs
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a283e6b492f242b3a68ad66ea865240d
- **47.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:948; state="uncertain"; refs: b4818800633c45ff89a940551bb830c5
- **51.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1028; state="active"; refs: 44d9bbb815e2433f9a8a6a4c7df44bd4
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1028; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: bb37a9c2717a4edfaecf37f78f0338bd
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d83600072e664e08b029455affa3409c
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1036; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 39 times through 59.8s; refs: 6714457873564b5397d1c875adc96e5a, 5b0a4a67dd524b9a94b19742ab513c6e, 19ed8608b93e4d4bb2641cd48baff1f0, +36 trace refs
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9b2b4b5c65e04f9d9edaeada2344b752
- **52.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7859b8471ca644aeb79f23320dd4aa2e
- **52.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a929d372b64d4e1e8c8d87fd881c9937
- **52.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1821, identity=0.23, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1044; player_track_id="cpu-provisional:gga-1:blarglike:1821"; player_identity_confidence=0.23; entities=[]; refs: 5f99e2212c0e43b9b14cfff6ffb1f58a
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1832, identity=0.33, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:1832"; player_identity_confidence=0.33; entities=[]; refs: 7dc4175f9aa94769bcdc9b6de7cf5d00
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1839, identity=0.67, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:1839"; player_identity_confidence=0.67; entities=[]; refs: 6c4333594ab94ffbba33f1f25bb1ec7f
- **52.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1839, identity=0.67, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1056; player_track_id="cpu-provisional:gga-1:blarglike:1839"; player_identity_confidence=0.67; entities=[]; refs: ddb7f045785448b08e228418e53fbc30
- **53.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1839, identity=0.67, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1060; player_track_id="cpu-provisional:gga-1:blarglike:1839"; player_identity_confidence=0.67; entities=[]; refs: bd974d53b5d748348b5cb4667ce578cb
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a07803f087b04b5ba63f8e1ac6e8a1b7
- **53.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1839, identity=1.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1068; player_track_id="cpu-provisional:gga-1:blarglike:1839"; player_identity_confidence=1.0; entities=[]; refs: 2472f0455573463cb2828babb542b724
- **53.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1839, identity=1.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1072; player_track_id="cpu-provisional:gga-1:blarglike:1839"; player_identity_confidence=1.0; entities=[]; refs: ed6104ba4d42473d8c91d9b319eb4f75
- **53.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1839, identity=1.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1076; player_track_id="cpu-provisional:gga-1:blarglike:1839"; player_identity_confidence=1.0; entities=[]; refs: 3d661f0c37de49baa1e1961019610aea
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: db78d83423bf4715aa11b74fd88a1ae3
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f81a55ce90274eafa8498ba941455f8a
- **55.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1916, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1112; player_track_id="cpu-provisional:gga-1:blarglike:1916"; player_identity_confidence=0.17; entities=[]; refs: 6454ac27c4254d38bdfce4a3e8c4806d
- **55.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1916, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1116; player_track_id="cpu-provisional:gga-1:blarglike:1916"; player_identity_confidence=0.17; entities=[]; refs: d3cb63bb91ae44b08128718665c6ce1a
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e1950c7b96c64a3f8102ec5fdf6a62ea
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 800c255f0117406297a241723bee258b
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 57d319583c434b8c829ab5034944751c
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: cdb952e3507f4e508b26d5da24cbe483
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4b03868117404280b99e7115d9b16808
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 241e934b759e44d08cdb54b51cf7fc41
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c744f9b5ac0a49acbdcd8cfabf64ec6e
- **58.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1978, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1160; player_track_id="cpu-provisional:gga-1:blarglike:1978"; player_identity_confidence=0.17; entities=[]; refs: cec6b5dd2621470790fd040d0595065a
- **58.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1978, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1164; player_track_id="cpu-provisional:gga-1:blarglike:1978"; player_identity_confidence=0.17; entities=[]; refs: 435def04c7944f21ab6a0e4873a4b6bf
- **58.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1978, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1168; player_track_id="cpu-provisional:gga-1:blarglike:1978"; player_identity_confidence=0.17; entities=[]; refs: 7fbf4dd566bb45e1b1443ea571bb29b3
- **58.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1978, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1172; player_track_id="cpu-provisional:gga-1:blarglike:1978"; player_identity_confidence=0.31; entities=[]; refs: 5f6c3aac5e9c43eaa44a34cbe7271159
- **58.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1978, identity=0.31, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1176; player_track_id="cpu-provisional:gga-1:blarglike:1978"; player_identity_confidence=0.31; entities=[]; refs: 9d19fdb382ba4553a3918cced1d43994
- **59.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1978, identity=0.31, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1180; player_track_id="cpu-provisional:gga-1:blarglike:1978"; player_identity_confidence=0.31; entities=[]; refs: 8a3b27762d28453784b23ae89c54efa8
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: aea587c32b244e60a1e0572603156726
- **59.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2015, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1188; player_track_id="cpu-provisional:gga-1:blarglike:2015"; player_identity_confidence=0.17; entities=[]; refs: 27b4706d16734ec4b00da39e1fe91534
- **59.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2015, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1192; player_track_id="cpu-provisional:gga-1:blarglike:2015"; player_identity_confidence=0.17; entities=[]; refs: 15e57223f26f4507b698c8cbbaafff86
- **78.53s | G4** Inputs released during interruption; refs: c99756b03f4448bc98157981a8955992

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `41.013s`; investigation duration this resume: `410.826s`; cumulative investigation duration: `410.825s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1308.565s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:long_inter_dispatch_gap | incomplete | incomplete | 149.957 | 200.0 |  |
| blarglike:action_accounting_mismatch | complete | complete | 78.258 | 200.0 |  |
| blarglike:decision_timeouts | incomplete | incomplete | 106.493 | 200.0 |  |
| blarglike:zero_normalized_score | incomplete | incomplete | 76.117 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


