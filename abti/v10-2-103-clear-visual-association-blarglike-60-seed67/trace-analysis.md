# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.103-lumine2-cpu-clear-visual-association", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 13.676444010343403, "source_observations_complete": true, "updates": 68}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cf73d6d6c4744a8e97e7b44e85bc5222` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a043af9690764492961cfd7b64c3e0a8` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1474ef1e3d71487ea04167bbe4759b82` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ab81757ccd3449c0a87a0b5fde317cea` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a242f6be6d6c4dae83a2878eef0fe931` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7c309325712c42e4865a7f2866185793` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ae98d68e324f44098d4a5f2ab471064e` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1116214218454fad8a2cd684af88c83d` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8bf05f9267264fbeb807cc5ed51d0447` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `80a988aa017842a4b9e1268563157940` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `34c4f739669442dfaaa4484fa04064ba` at `3.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `242675700db04a20a693c84a7fd27a0a` at `3.8s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 55, "motion_identity_observations": 55, "physical_input_events": 70, "semantic_identity_observations": 0, "spatial_updates": 68}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1116214218454fad8a2cd684af88c83d` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9da92a282525425aa3d8f4a1c56296e4` at `4.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b4d6a1744e5e4c23bae20cce2a2338ae` at `4.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `394ab844ce5e40c7a33920add846de9e` at `4.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d60f4e520a6449b88359397cc303f758` at `5.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `55305aedc3d74ed6880c3ccd0f93985c` at `5.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `28a438f9d1614e33b494600edd3558d8` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0e1fb3947c9744e3bb540d3d00f3d429` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9a0e57fbb0fb46f497382b0c7848bfe5` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e29ba63e875348c3a728912e6c4e2b95` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `98379294cb7741fb96f1eea54e6557c1` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4cb7a6487aab4780ae464eed77023fa6` at `6.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-103-clear-visual-association-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.102-lumine2-cpu-success-banner-precedence"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 3394, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 25, "inference_events": {"count": 25, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8219033899949864, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.014251334010623395, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 2, "samples": [6, 7]}, "http_request_latency_s": 0.3652884099865332, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0038137220253702253, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 7, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 8, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [6, 7]}, "request_observation_indices": {"count": 1, "samples": [8]}, "server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 9]}, "http_request_latency_s": 0.38078571399091743, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008361041982425377, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 9, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 10, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 9]}, "request_observation_indices": {"count": 1, "samples": [10]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.0, "execution_history_indices": {"count": 2, "samples": [8, 11]}, "http_request_latency_s": 0.3787861479795538, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004941771010635421, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 11, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:60", "observation_index": 12, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [8, 11]}, "request_observation_indices": {"count": 1, "samples": [12]}, "server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.4, "execution_history_indices": {"count": 2, "samples": [10, 13]}, "http_request_latency_s": 0.3979310420108959, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008992317016236484, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:68", "observation_index": 14, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [10, 13]}, "request_observation_indices": {"count": 1, "samples": [14]}, "server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 25, "owner_transitions": {"count": 2, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:312", "reason": "lifecycle_success", "to": "cpu-lifecycle"}]}, "tokens": null}, "bytes_written": 5317196, "dropped": 0, "dropped_essential": 0, "events": 3332, "finalized": true, "flush_complete": true, "flush_duration_s": 0.002439289994072169, "instrumentation_overhead_s": 0.26285053745959885, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 298, "saturation": 0, "serialization_s": 0.06987572877551429, "total_instrumentation_overhead_s": 0.26285053745959885, "trace_bytes": 5317196, "trace_writer": {"bytes_written": 5317196, "dropped": 0, "dropped_essential": 0, "events": 3332, "flush_complete": true, "flush_duration_s": 0.002439289994072169, "instrumentation_overhead_s": 0.26285053745959885, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 298, "saturation": 0, "serialization_s": 0.06987572877551429, "total_instrumentation_overhead_s": 0.26285053745959885, "trace_bytes": 5317196, "write_errors": 0, "writer_busy_s": 0.20398385319276713, "writer_terminated": true, "written": 3332}, "write_errors": 0, "writer_busy_s": 0.20398385319276713, "writer_terminated": true, "written": 3332}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.067075, "p95_s": 0.0756, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.06416771648592486, "p95_s": 0.08937446499476209, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.146433, "p95_s": 0.176, "threshold_s": 2.0}`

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
Value: `{"actual_timeouts": 0, "completed_requests": 25, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 0, "post_episode_parse_failures": 0, "submitted_requests": 25, "successful_responses": 13, "valid_empty_actions": 12, "valid_empty_requests": 12}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 293, "completed_execution_ids": {"count": 293, "samples": ["006299cafaee4a0a855bf60fed6e7dc0", "00f7c02a4964404a9b61fa824f10ff7c", "01e55962d9b74e51b1cff5927aa1e609", "02708cc03e164f949658a599892016a8", "033078fbec4b419d859ced3910bbf992"]}, "completed_programs": 2, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 225, "samples": ["006299cafaee4a0a855bf60fed6e7dc0", "01e55962d9b74e51b1cff5927aa1e609", "02708cc03e164f949658a599892016a8", "033078fbec4b419d859ced3910bbf992", "0383cda75d1c402e98fd8d8a8d6ad5b9"]}, "cpu_opportunities": 66, "cpu_suppressed_by_lifecycle": 66, "dispatched_actions": 68, "effective_actions": 293, "effective_minus_traced_completed": 0, "physical_execution_ids": {"count": 68, "samples": ["00f7c02a4964404a9b61fa824f10ff7c", "04bacdd35cde49f087b5bbb9081b28b5", "091a9cb1239048e8bf2b4f0bcd50c8a7", "09c3b2411b434359b943a71f0c2d33df", "0a7372c24efe4924acd20155d61e5c1a"]}, "physical_inputs": 70, "selected_action_decisions": 294, "selected_decisions": 296, "selected_execution_ids": {"count": 294, "samples": ["006299cafaee4a0a855bf60fed6e7dc0", "00f7c02a4964404a9b61fa824f10ff7c", "01e55962d9b74e51b1cff5927aa1e609", "02708cc03e164f949658a599892016a8", "033078fbec4b419d859ced3910bbf992"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`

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
Value: `{"episodes": {"v10-2-103-clear-visual-association-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 296 | 224.577 | 0.06416771648592486 / 0.08937446499476209 | 294 / 0 | 294 / 0 | 0 | 0 | 294 / 0 | 66 | 0.18914073119804292 / 0.25487684801919386 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 294 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 66}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 296 | 0.06416771648592486 / 0.08937446499476209 | 294 / 0 | 294 / 0 | 294 / 0 | 66 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 294 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/294 | 0.0% | no attributable action-effect or objective-progress evidence (294) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 146 | 0 / 0 | 70 | 66 | 1.0 | 0 |
| 30.0–60.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 60.0–79.08191824000096 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `fbc2c5ac36b44c038ec3fbf334db9549` |
| 1.2 | 0 | 0 | 0.0 | 0 | `feac6ab25a7145568f9842d72d2deea2` |
| 2.4 | 0 | 0 | 0.0 | 0 | `777df9e7cdaa41cbb29c5a006fb377d7` |
| 3.6 | 1 | 1 | 0.0 | 1 | `01e18a77e3884bdea1c482e2a41ac588` |
| 4.6 | 1 | 1 | 0.0 | 0 | `733b0466d96b421bb3e3609f0503f005` |
| 5.6 | 1 | 1 | 0.0 | 0 | `b5109292094a48e0af0d33b011e2bd86` |
| 6.6 | 1 | 1 | 0.0 | 0 | `8c4e63f8df4042d083deef8982fc3863` |
| 7.6 | 1 | 1 | 0.0 | 0 | `906058091f0a47088a241df13d2aa21a` |
| 8.6 | 1 | 1 | 0.0 | 0 | `368c47e418664b79929108f6fed54001` |
| 9.8 | 1 | 1 | 0.0 | 0 | `d191ec19f46747fdab0febb490015586` |
| 10.8 | 1 | 1 | 0.0 | 0 | `5c9cdb3eb7f94847aa2a28772b57f05d` |
| 11.8 | 1 | 1 | 0.0 | 0 | `ed617ba956e54c66a18410e927268cd9` |
| 12.8 | 1 | 1 | 0.0 | 0 | `55154b7f16bd46989346d8944fbebaf4` |
| 13.8 | 1 | 1 | 0.0 | 0 | `a991c4c278d34b699e02b6783ec426c6` |
| 14.8 | 1 | 1 | 0.0 | 0 | `13fb55f00eee44268561892b28668062` |
| 15.8 | 1 | 1 | 0.0 | 0 | `3da6e1dfb1414c27b1c75520178771ce` |
| 16.8 | 1 | 1 | 0.0 | 0 | `439c8fb1c53a4ce895a22bdf8e83484b` |
| 17.8 | 1 | 1 | 0.0 | 0 | `d847be4397714d29b1b1f3b6af14cd0c` |
| 18.8 | 1 | 1 | 0.0 | 0 | `3c6224022fdb4ee7ab867298d2193962` |
| 19.8 | 1 | 1 | 0.0 | 0 | `70cd9529b9f947e88070fb6d712d6299` |
| 20.8 | 1 | 1 | 0.0 | 0 | `a851f6da80954977b8e1ebdb885fde01` |
| 21.8 | 1 | 1 | 0.0 | 0 | `bc9e7f71d5a445c19b985f48b527a9eb` |
| 22.8 | 1 | 1 | 0.0 | 0 | `de8c2597da19457c8d359c3a8d0b1397` |
| 23.8 | 1 | 1 | 0.0 | 0 | `326dcf2099b548e48b9894a75a285775` |
| 24.8 | 1 | 1 | 0.0 | 0 | `c494258719bd4bd48cc59826f7d3fba8` |
| 25.8 | 1 | 1 | 0.0 | 0 | `0f8fc26e2d9847bc91b6b2854e0eb29c` |
| 26.8 | 1 | 1 | 0.0 | 0 | `97bf5eb667e045e39b741944478cac3d` |
| 27.8 | 1 | 1 | 0.0 | 0 | `2ea1d79f309740dabaad129ee18c7354` |
| 28.8 | 1 | 1 | 0.0 | 0 | `acbffaa14314435db55fdaad67e38633` |
| 29.8 | 1 | 1 | 0.0 | 0 | `30a23c8ff3c94b859c5659285d8011c8` |
| 30.8 | 1 | 1 | 0.0 | 0 | `9a9ea194842047f1b517420c6899f16f` |
| 31.8 | 1 | 1 | 0.0 | 0 | `2c8b717a03554b0fae9d1e5a133c44fc` |
| 32.8 | 1 | 1 | 0.0 | 0 | `e2ea188adbbe48c7ae21a859db92c181` |
| 33.8 | 1 | 1 | 0.0 | 0 | `928828ee47f0449e933de871a138422e` |
| 34.8 | 1 | 1 | 0.0 | 0 | `939299e694dd47c5b04228e8e3143bf3` |
| 35.8 | 1 | 1 | 0.0 | 0 | `6ba9e331528043e98d99abdf87867552` |
| 36.8 | 1 | 1 | 0.0 | 0 | `0b31d2420b2246e1959763f4e5fb9dd5` |
| 37.8 | 1 | 1 | 0.0 | 0 | `2dcc0d3948a245f99799baca7c893a97` |
| 38.8 | 1 | 1 | 0.0 | 0 | `ef21f3fd19e840058a4b88a977b5025e` |
| 39.8 | 1 | 1 | 0.0 | 0 | `c7d5ec78133b4c3eaf49f33aacdf804c` |
| 40.8 | 1 | 1 | 0.0 | 0 | `82d76dfa39f64c149b95a1df8b7bfccc` |
| 41.8 | 1 | 1 | 0.0 | 0 | `7bb7f4cf5be44df3bb745b3ef5ad9c67` |
| 42.8 | 1 | 1 | 0.0 | 0 | `84e62f9a9c5d41c2b4549050484b8e39` |
| 43.8 | 1 | 1 | 0.0 | 0 | `fa443266f33b4f81a6e00c9feaa05f68` |
| 44.8 | 1 | 1 | 0.0 | 0 | `d59edb3fc7024886b2a4ad58234303ee` |
| 45.8 | 1 | 1 | 0.0 | 0 | `0fab388bd0fb4e01aa9cf9f185b0cebf` |
| 46.8 | 1 | 1 | 0.0 | 0 | `1262ff4d846046a6aaceec0956f8b8a1` |
| 47.8 | 1 | 1 | 0.0 | 0 | `2103f74d3b4841eba292c53a2d246139` |
| 48.8 | 1 | 1 | 0.0 | 0 | `ead185db434645d595754f080c356721` |
| 49.8 | 1 | 1 | 0.0 | 0 | `e34cf26dc4b44dd2b4b522a84d596cd0` |
| 50.8 | 1 | 1 | 0.0 | 0 | `2f92f1e6ea2245b786512cbb2e7f7cc9` |
| 51.8 | 1 | 1 | 0.0 | 0 | `e4710a8ebf3242cca497348b31af1914` |
| 52.8 | 1 | 1 | 0.0 | 0 | `143234cdd5f641f7a5919503778f4b8e` |
| 53.8 | 1 | 1 | 0.0 | 0 | `e267439b1b1a47a8b5a591176830a48c` |
| 54.8 | 1 | 1 | 0.0 | 0 | `d04dcc10f7ad4e158894fa0508c3220b` |
| 55.8 | 1 | 1 | 0.0 | 0 | `ae3e3365495b4ad3af7d494d183983ee` |
| 56.8 | 1 | 1 | 0.0 | 0 | `6cb815c9af6246be827ab04e905879aa` |
| 57.8 | 1 | 1 | 0.0 | 0 | `aa980b0df68647cb920058c4a9358bae` |
| 58.8 | 1 | 1 | 0.0 | 0 | `6cc701597db94274b1b3b96435262e53` |
| 59.8 | 1 | 1 | 0.0 | 0 | `d43f6b2c93854adbbecdc76df9bae93e` |
| 60.0 | 1 | 1 | 0.0 | 0 | `69fc9d3ba4cc4ccbb5e6b4861108b0aa` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=294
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
| blarglike | 69 | 5 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 18 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=18.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-103-clear-visual-association-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 9dbc41e8941b4ea6b20e3d993022534a
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: f01788bdfe2e44708822058cac5afd46
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d07964cc15a2409ea8ca6dbdabdc224d
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: c5b25ae60f804f9080cfb966ed8da877
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 5b131e3a3c98438c940b520382b14555
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 24b8e018f4c34dd4ade85a756ff5fb10
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: ddfb552fec334db29f60e809c881cc3b, 074054a419644c66bf0d353e159db9db, ea9e9a1059114f9bb84672c6f9697e40
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 37e6e35231a345e1869bc6a680517b4b
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: 85f0d584d44245ba900a360ec85ef3c6
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.6s; refs: 6a5b5e9580964ebe8bb61cb0bdba8e80, 97d96fd0937349b4a0bd9b6a0b7608af
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: cf73d6d6c4744a8e97e7b44e85bc5222
- **1.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f81bcf067fe647e6a115742ddd41a59b
- **1.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 76357cb4b461421baa51dcdd214c674b
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a043af9690764492961cfd7b64c3e0a8
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:36; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.0s; refs: 762b86ef44c7460590798c55c346bb7c, 515b58d1ee20478d9d3e2b40c2712bf0
- **2.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 12e420f9c7404af68a0796c2744d5f8a
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.18, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.18; entities=[]; refs: ab81757ccd3449c0a87a0b5fde317cea
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:44; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.4s; refs: 3ddb7eca0f004c85b4499a63b8d1bf21, 3c143759681f46acaf13f8724f5bf73c
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.43, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.43; entities=[]; refs: a242f6be6d6c4dae83a2878eef0fe931
- **2.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c989196abf094416b7bbb3ae31949f33
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:65, identity=0.34, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:65"; player_identity_confidence=0.34; entities=[]; refs: 7c309325712c42e4865a7f2866185793
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 3.2s; refs: 0212943c0dfb47e18dac00c405989b1a, 90dda888970644ecb038b50805672efb, 4bab30e0529a48f78b7df5b405359ace
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.32, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.32; entities=[]; refs: ae98d68e324f44098d4a5f2ab471064e
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: c7a935d7699e4e45a30ee92767a529bf
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.65, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.65; entities=[]; refs: 1116214218454fad8a2cd684af88c83d
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.58, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.58; entities=[]; refs: 8bf05f9267264fbeb807cc5ed51d0447
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:68; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 4.4s; refs: 11f357936be94b8ba845e1b15d86bf11, 1be800963aaa4f1ba554bcab71c8069e, d2450f0d38b94a37b06e61cb16f836f2, +3 trace refs
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.58, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.58; entities=[]; refs: 80a988aa017842a4b9e1268563157940
- **3.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ad249796a94a499d909a0d0e2a35fd0c
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.55, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.55; entities=[]; refs: 242675700db04a20a693c84a7fd27a0a
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:100, identity=0.55, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:100"; player_identity_confidence=0.55; entities=[]; refs: af23227bc44444b5896693bc65fabed2
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.39, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.39; entities=[]; refs: 28a7e78ccc2b46e7bad5f95698904bcc
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.72, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.72; entities=[]; refs: 9da92a282525425aa3d8f4a1c56296e4
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:92; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 5.0s; refs: e298bca2bc8946bc9028bdc7d3a38f55, 82cb27f33b9941959202ef2c32476244, 6eebf081bf3d49c38bf0413510ca577e
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.79, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.79; entities=[]; refs: b4d6a1744e5e4c23bae20cce2a2338ae
- **4.80s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowLeft"}; refs: 53c3a2f263f246c68884367c75ab5c6a
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.79, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.79; entities=[]; refs: 394ab844ce5e40c7a33920add846de9e
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.83, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.83; entities=[]; refs: d60f4e520a6449b88359397cc303f758
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:104; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 5.6s; refs: c6c7d8601c334267bef280b00be57beb, 79b1b9e5276046dcbd8413eecf41e3e2, c6a1d6c3b0dd4c3491ce8f9c3d41f0ca
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.86, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.86; entities=[]; refs: 55305aedc3d74ed6880c3ccd0f93985c
- **5.40s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: 429c6e46503b4c44b1f1278fc02be323
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.87, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.87; entities=[]; refs: 28a438f9d1614e33b494600edd3558d8
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.88, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.88; entities=[]; refs: 0e1fb3947c9744e3bb540d3d00f3d429
- **5.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 800, "y": 500}, {"buttons": [], "duration_; visual=unclear; refs: f8ea626fef364c78a70f0c9d6d82d99d
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.90, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.9; entities=[]; refs: 9a0e57fbb0fb46f497382b0c7848bfe5
- **6.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["up"], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_; refs: 12940af5de8141388966b481945b899b
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9cfa26882de4db9b366f7e4b495892b
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6913c4c4509c4752a41fb58ec8037c62
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.91, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.91; entities=[]; refs: e29ba63e875348c3a728912e6c4e2b95
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84bdaa14b60748e7968d5155163381a5
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:124; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 7.0s; refs: 8f1341a7aac849d58b69fbc1184ac79c, 6b2c1c973ad442458ddf2411363bc966, 13e2664abe724b8a862fba10e2a15143, +2 trace refs
- **6.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:139, identity=0.92, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:124; player_track_id="cpu-provisional:gga-1:blarglike:139"; player_identity_confidence=0.92; entities=[]; refs: 98379294cb7741fb96f1eea54e6557c1
- **6.40s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: 8acd2e83131d4d20b8977913df92ace5
- **6.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4198cb58759c4c7287d0591e0b76b6d7
- **6.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.92, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:136; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.92; entities=[]; refs: 0fd12f9c8877407b82e5e9f109b550b2
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.92, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.92; entities=[]; refs: c5c63c97a02a4bcf9455cd98946625c2
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 800, "y": 500}, {"buttons": [], "duration_; visual=unclear; refs: e12949acbb9b4057b2451cc357f7413b
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.92, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.92; entities=[]; refs: f384b939b7c7483d8f44bc8ee86de8a7
- **7.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["up"], "mouse_endpoint": [800, 500], "release_at_end": false, "slice_; refs: 2c2494ddf7404e348bb6b1392487fbd4
- **7.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b229d9465e994ed38f5779543ff583ad
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 26d5bed2af5d4944aac67b68b74b6637
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.92, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.92; entities=[]; refs: edc27b2d40a94772b61bfc2a9527b9bd
- **7.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6777055ba50f4475b765b01a5e20da71
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:152; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 39 times through 15.4s; refs: afcc9f553d2d479a820d0552ee20e0b4, f1107e8ebb234a128b3ea50df43e10c6, d36f10d9ee23428eac6798a410f95a33, +36 trace refs
- **7.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:152; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: f129946f386340e3bb76caf764cb239b
- **7.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "_navigation_route": true, "action": "press_key", "key": "ArrowUp"}; refs: 701065defe0e482f9dc25fc318f66f88
- **7.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 89d69e9275404a25a87b7eeafbc66bc4
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: c35e0687e23f48888bc98bf176cb86b9
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: 6abbe0db03184ce88e68d86685754d34
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: e5e42bbd55c9460a870cf9d19a9aad3f
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: 71b16bce5a8f43e1823afb07dc1cdfdc
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: c4374d5a073848d8b19705348f98eeec
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: ce242c21484a43a2a9e188a5870e490e
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: c1d2e5ee1950401fb5fb9bc7b9880129
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: d31266e92733437dacb9725784473caa
- **10.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:208; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: bd829cd502a649a9972026203e8259a8
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: 4ecb8f9c3d9747479cc8df58d29dd279
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: 0e0931db7851400db0d3aed6666a0d28
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: b3ca39b52f6d4e9799ff06f7c0f07e6f
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: 19809184691d437ab8ec48c1a0bb916b
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: afeec48d7d29420bb340b0e374e714fc
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: d7a4e7bd299846829ee0e51b8e4c69c9
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: bfdd3bbd093340f4ae4be1b330f451a5
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: 57301882712d42daad883c0c9e171f5b
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: faa2646ba54f4ae6ab1dca4f9b47d025
- **13.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:264; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: 7bfbe1d790c544ddbc6373b0452366e8
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: c3a8de36e2b94ae3a6f153911c4d17a3
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: 6e9b834f6e2147ea99d45de799e956ac
- **13.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:165, identity=0.93, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:276; player_track_id="cpu-provisional:gga-1:blarglike:165"; player_identity_confidence=0.93; entities=[]; refs: d0a17b7d06e648cf965e25c3beb118f8
- **15.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:312; state="success"; refs: 68867f9ce07b483a994a5e9f03042ce2
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:312; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 588c13d83531492c86d56914af76ecd1
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b821d0120fb044e996de956bd5fdb9ae
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 221 times through 59.8s; refs: 97586c2fc1974ae7a62a22a8a677c388, 6fc37b6fb1694b75a2f7603f1ee4e1c1, cfed91972af24c099c880a57e36d40d2, +218 trace refs
- **79.08s | G4** Inputs released during interruption; refs: 1de74c731865414383416dd7241919b5

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 1}

Classification freshness: `current`; classification duration: `19.356s`; investigation duration this resume: `30.237s`; cumulative investigation duration: `30.237s`; per-issue limit: `30s`; new calls: `1`; recorded calls: `1`; reused results: `0`; remaining budget: `70.336s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:visual_quality_not_assessed | timed_out | timed_out | 30.237 | 30.0 | TimeoutError: investigation exceeded 30.0s wall-clock budget |

Codex reported 1 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


