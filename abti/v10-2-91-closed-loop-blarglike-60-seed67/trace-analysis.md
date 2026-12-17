# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.91-lumine2-cpu-closed-loop-feedback", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 14.316446002339944, "source_observations_complete": true, "updates": 234}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5b798691c505422fb00eb485ed96456e` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0ecff4442fe04a869ea4aaf6c1d3e02a` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f169ebaa8dd64aadbfcaca36802b913c` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ae5bfff1233d4b798925a8523aa019c7` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8dd6a8be719c488f93137bb00bb021aa` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c51f762f29224103977ed3aa8a7bf065` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a89c1835ac8246e4ae4fec3476a95eb9` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8e9f8749a3fb439a8a449cde7f0ff4fd` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6714cfcdbc5f42e3b07c537be2d3d100` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0dfbb5085ab242deb76edeae6a78fc65` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8f9b81392bff4d279a036b64fa5f3048` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bf65561d5c0b4bd79012d8af52950cde` at `3.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 8, "motion_identity_observations": 8, "physical_input_events": 241, "semantic_identity_observations": 0, "spatial_updates": 234}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ae5bfff1233d4b798925a8523aa019c7` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8dd6a8be719c488f93137bb00bb021aa` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a89c1835ac8246e4ae4fec3476a95eb9` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8e9f8749a3fb439a8a449cde7f0ff4fd` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6714cfcdbc5f42e3b07c537be2d3d100` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0d1bc773cc374b0681f95aba491db1e1` at `47.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b38f4225aaf7463da7dc9db30ecbb837` at `47.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9b906bd376184a8bb14ed3268272e786` at `47.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-91-closed-loop-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.90-lumine2-cpu-rare-hue-proposals"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4539, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 63, "inference_events": {"count": 63, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8154494189948309, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010030837001977488, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 2, "samples": [6, 7]}, "http_request_latency_s": 0.365363568009343, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.003679819987155497, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 7, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 8, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [6, 7]}, "request_observation_indices": {"count": 1, "samples": [8]}, "server_confirmed_execution_indices": {"count": 2, "samples": [6, 7]}, "server_confirmed_observation_indices": {"count": 3, "samples": [6, 7, 8]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 9]}, "http_request_latency_s": 0.3732434550183825, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005312677007168531, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 9, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 10, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 9]}, "request_observation_indices": {"count": 1, "samples": [10]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 9]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 9, 10]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [8, 11]}, "http_request_latency_s": 0.37893014500150457, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005137127009220421, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 11, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 12, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [8, 11]}, "request_observation_indices": {"count": 1, "samples": [12]}, "server_confirmed_execution_indices": {"count": 2, "samples": [8, 11]}, "server_confirmed_observation_indices": {"count": 3, "samples": [8, 11, 12]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [10, 13]}, "http_request_latency_s": 0.386513666016981, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006847819982795045, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 14, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [10, 13]}, "request_observation_indices": {"count": 1, "samples": [14]}, "server_confirmed_execution_indices": {"count": 2, "samples": [10, 13]}, "server_confirmed_observation_indices": {"count": 3, "samples": [10, 13, 14]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 63, "owner_transitions": {"count": 9, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:268", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:376", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:648", "reason": "lifecycle_success", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:676", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 10456230, "dropped": 0, "dropped_essential": 0, "events": 4478, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0018910009821411222, "instrumentation_overhead_s": 0.5973433688923251, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 252, "saturation": 0, "serialization_s": 0.11320912177325226, "total_instrumentation_overhead_s": 0.5973433688923251, "trace_bytes": 10456230, "trace_writer": {"bytes_written": 10456230, "dropped": 0, "dropped_essential": 0, "events": 4478, "flush_complete": true, "flush_duration_s": 0.0018910009821411222, "instrumentation_overhead_s": 0.5973433688923251, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 252, "saturation": 0, "serialization_s": 0.11320912177325226, "total_instrumentation_overhead_s": 0.5973433688923251, "trace_bytes": 10456230, "write_errors": 0, "writer_busy_s": 0.3000411045504734, "writer_terminated": true, "written": 4478}, "write_errors": 0, "writer_busy_s": 0.3000411045504734, "writer_terminated": true, "written": 4478}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 292, "mean_s": 0.067896, "p95_s": 0.0767, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 292, "mean_s": 0.07243305262280246, "p95_s": 0.10858139101765119, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 292, "mean_s": 0.156439, "p95_s": 0.194, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 2, "trace_errors": 2}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d293bcd7c9034b78a6610c73a41c9908` at `18.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `60921efd808743108a60687232bac9ec` at `22.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 62, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 63, "successful_responses": 7, "valid_empty_actions": 55, "valid_empty_requests": 55}`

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
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 291, "delta": 292, "effective_actions": 583, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}, {"effective_actions": 583, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 292}]}, "blarglike": {"completed_actions": 291, "completed_execution_ids": {"count": 291, "samples": ["014a15b265184dfd946ef2444a06dd19", "01ee2d859f204c798d2b8da065eb4a17", "02389b387e3d4923b97b1bfada35b27d", "03fe7c69b99f4727b72c4bbef7dcfb18", "04667818a56f427697e05bc251c4263b"]}, "completed_programs": null, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 50, "samples": ["04667818a56f427697e05bc251c4263b", "04927c9c6ab6475f9e8e8a8dedd0728d", "117a8a4dd9004e9e9b95c0a94fc269ac", "16d6e21deaf640718eada8a247e46e6f", "24cd9727533c4b7bb2108e8edf25efe6"]}, "cpu_opportunities": 242, "cpu_suppressed_by_lifecycle": 242, "dispatched_actions": 241, "effective_actions": 583, "effective_minus_traced_completed": 292, "physical_execution_ids": {"count": 241, "samples": ["014a15b265184dfd946ef2444a06dd19", "01ee2d859f204c798d2b8da065eb4a17", "02389b387e3d4923b97b1bfada35b27d", "03fe7c69b99f4727b72c4bbef7dcfb18", "0498bd3235604949b1cc447d027cb6d0"]}, "physical_inputs": 241, "selected_action_decisions": 292, "selected_decisions": 292, "selected_execution_ids": {"count": 292, "samples": ["014a15b265184dfd946ef2444a06dd19", "01ee2d859f204c798d2b8da065eb4a17", "02389b387e3d4923b97b1bfada35b27d", "03fe7c69b99f4727b72c4bbef7dcfb18", "04667818a56f427697e05bc251c4263b"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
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
Value: `{"blarglike": {"fraction": 0.08053691275167778, "lifecycle_s": 59.599999999999994, "observed_s": 4.799999999999995}}`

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
Value: `{"episodes": {"v10-2-91-closed-loop-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 292 | 221.72 | 0.07243305262280246 / 0.10858139101765119 | 292 / 0 | 292 / 0 | 0 | 0 | 292 / 0 | 241 | 0.18132551042319572 / 0.20765454598586075 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 241}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 292 | 0.07243305262280246 / 0.10858139101765119 | 292 / 0 | 292 / 0 | 292 / 0 | 241 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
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
| 0.0–30.0 | 144 | 0 / 0 | 111 | 111 | 1.0 | 0 |
| 30.0–60.0 | 148 | 0 / 0 | 130 | 130 | 0.0 | 0 |
| 60.0–79.01849207299529 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `e98c36e892a147b384daa864dcdeda4d` |
| 1.2 | 0 | 0 | 0.0 | 0 | `6c6b83424ef64138bb92cfa9b79a3735` |
| 2.4 | 1 | 1 | 0.0 | 1 | `2174a5a346254fc28504b5caca79bc63` |
| 3.4 | 1 | 1 | 0.0 | 0 | `8483d23eaa4d4361ab4ea54479ce8318` |
| 4.4 | 1 | 1 | 0.0 | 0 | `fd14c963e0e4413a8dd30df1922d3ac1` |
| 5.4 | 1 | 1 | 0.0 | 0 | `7399ead441dc49bea50dd7ce4b06e0bf` |
| 6.4 | 1 | 1 | 0.0 | 0 | `4c45f5ac8f1943aca8dae2f883ee020d` |
| 7.4 | 1 | 1 | 0.0 | 0 | `a7d28afa83344533b743459c5f5d8886` |
| 8.4 | 1 | 1 | 0.0 | 0 | `7bf3e5dd19684586b9a3e69c135bbee3` |
| 9.6 | 1 | 1 | 0.0 | 0 | `78f839273dc94cbabe11fcf57bb68b08` |
| 10.6 | 1 | 1 | 0.0 | 0 | `b8e238c33cf84d58a4ec44a0b6d387ff` |
| 11.6 | 1 | 1 | 0.0 | 0 | `1b7c70500fa54facaee10353f3073e30` |
| 12.6 | 1 | 1 | 0.0 | 0 | `31518dc3dc9942bf8c746b6f0553b59a` |
| 13.6 | 0 | 1 | 0.0 | -1 | `c6761c7271e34a36ab4eabc2288c6fdf` |
| 14.6 | 0 | 1 | 0.0 | 0 | `8a4ab9a154554ce6a52657babb1906ef` |
| 15.6 | 0 | 1 | 0.0 | 0 | `f92b765552a8424686ccaa4d08a4db2c` |
| 16.6 | 0 | 1 | 0.0 | 0 | `86da8944537a4de5b5d6683088ff60be` |
| 17.6 | 0 | 1 | 0.0 | 0 | `4374d1c62e9d4722a30d34949188e379` |
| 18.6 | 0 | 1 | 0.0 | 0 | `d839b2aa3c83466fb80f6afd643999cb` |
| 19.8 | 1 | 1 | 0.0 | 1 | `c67acc2d38b34aabbef008f8a68a8e69` |
| 20.8 | 1 | 1 | 0.0 | 0 | `02ea98305bee4d8ca1050645cec6d178` |
| 21.8 | 1 | 1 | 0.0 | 0 | `e3144ae7fcaf4f1ca692bd4f84664f9a` |
| 23.0 | 1 | 1 | 0.0 | 0 | `2690d2fd9cd340d1b6794e0c692a3457` |
| 24.0 | 1 | 1 | 0.0 | 0 | `134a11efd08146259e593b563c8bc171` |
| 25.2 | 1 | 1 | 0.0 | 0 | `4e9522c3c9624d1dbddb301de3cfebd3` |
| 26.2 | 1 | 1 | 0.0 | 0 | `35119cfd1f004ef48bfa439af87e8afc` |
| 27.2 | 1 | 1 | 0.0 | 0 | `1d7be7ca109c465eaffd7939b3756d1f` |
| 28.2 | 1 | 1 | 0.0 | 0 | `8241cd4f610544d986d1a67983bbda33` |
| 29.2 | 1 | 1 | 0.0 | 0 | `49caf3e82b554f9f99ddb67cc089d6be` |
| 30.2 | 1 | 1 | 0.0 | 0 | `ee91f975493e42e2802ff900f6fce390` |
| 31.2 | 1 | 1 | 0.0 | 0 | `c68ca7a15bd645bb8311b3967c42a339` |
| 32.2 | 1 | 1 | 0.0 | 0 | `c23ffa58dac94862b7955201ccf5b42b` |
| 33.2 | 0 | 1 | 0.0 | -1 | `61c84c413ba748a2a95a0ce79dedb7e1` |
| 34.4 | 1 | 1 | 0.0 | 1 | `686495e40ccb40f38fadd6ec5edb4db1` |
| 35.4 | 1 | 1 | 0.0 | 0 | `f73c01d554b74eeea63f75095bd194d8` |
| 36.4 | 1 | 1 | 0.0 | 0 | `4bfaf8961b5044a8a49e31b8b129ba24` |
| 37.4 | 1 | 1 | 0.0 | 0 | `11c4b7f7c46d44369ccf767bd1b99e24` |
| 38.4 | 1 | 1 | 0.0 | 0 | `b3e4ccbb97bc4a97b238de98f46375a5` |
| 39.4 | 1 | 1 | 0.0 | 0 | `a62abe85f1a741aca2ff4b7d09e75395` |
| 40.4 | 1 | 1 | 0.0 | 0 | `ab90dcf648ef4d638f3945aece261a42` |
| 41.4 | 1 | 1 | 0.0 | 0 | `11d22932e5bc41baab230623c304d2e4` |
| 42.4 | 1 | 1 | 0.0 | 0 | `e089eb8a24834cec8d3a23afff9fb4a0` |
| 43.4 | 1 | 1 | 0.0 | 0 | `6a05f78628f74fb6813ea62aa4707ec5` |
| 44.6 | 1 | 1 | 0.0 | 0 | `97138a5a478a47a38d5cedf5fd074313` |
| 45.6 | 0 | 1 | 0.0 | -1 | `bab2e45ea8ad49c198d11899206a113b` |
| 46.6 | 1 | 1 | 0.0 | 1 | `4a370d15a52847d58274859ddb07918e` |
| 47.6 | 1 | 1 | 0.0 | 0 | `e4888d5ed75f4a36b7e58e0be5c02f07` |
| 48.6 | 1 | 1 | 0.0 | 0 | `25d095d7d07146da851a89b8e6e37a5f` |
| 49.6 | 1 | 1 | 0.0 | 0 | `f517245da0d84597a0c31782e17571c3` |
| 50.6 | 1 | 1 | 0.0 | 0 | `0684edf060a944b8a971b2337f65e61d` |
| 51.6 | 1 | 1 | 0.0 | 0 | `6f969372da704784b2ce79cb2e55bfcb` |
| 52.6 | 1 | 1 | 0.0 | 0 | `f5c6fce1c3244b58a3e3467100f49d68` |
| 53.6 | 1 | 1 | 0.0 | 0 | `9f7b97187bf8410796dbbef1a950ee4e` |
| 54.6 | 1 | 1 | 0.0 | 0 | `8c4fe1ee924e4ba5a52481cfa91ddd81` |
| 55.6 | 1 | 1 | 0.0 | 0 | `59e135d1e18d46a2b9fff7987f38a572` |
| 56.6 | 1 | 1 | 0.0 | 0 | `1dee26b1e25049a7a87116a2d29de488` |
| 57.6 | 0 | 1 | 0.0 | -1 | `a678dc7b66834b23a1be3789b09c8fee` |
| 58.6 | 1 | 1 | 0.0 | 1 | `a85f1b332464418fa67f9b53af25dc31` |
| 59.6 | 1 | 1 | 0.0 | 0 | `b66146c95b0849f9b02b716c98cb8582` |
| 60.0 | 1 | 1 | 0.0 | 0 | `07c1c9fd404d4a61b261e45491298fb1` |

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
| blarglike | 239 | 5 | 24 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 19 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=19.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-91-closed-loop-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 60f087f280424a5ba8c50ae180f1217a
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 71f83827e6c2428fa73cce8cec725403
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29cb37d0dda346448f651486c4bd0e54
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 38f50f136eb344a591d5f990eef3e2f4
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ddcfcf86c27a4ce980cd3f75cebc81eb
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 856b7417602d489b8848578abd306455
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 3d967b3af1bf421782abeaf7fb037728, 328b3e6eac494715addc2a0377f1e1f6, c05ade51cb154ca9ba7ecc589005bf77
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47310e62395a43beba9e6ce016ce2e6b
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: cba0a4249f114dcabff6551b516287b7
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 59 times through 13.2s; refs: 0368de6d0ae443edbfeb74e594cb2c3e, 027a6ded55274800865393598a0fc659, 0210abceec504835abf2c349852aac0d, +56 trace refs
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5b798691c505422fb00eb485ed96456e
- **1.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 1956068f72054c82b71b294185bad2d3
- **1.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3b68d7d257e74eacbedf208c066d09c4
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0ecff4442fe04a869ea4aaf6c1d3e02a
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.26, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.26; entities=[]; refs: f169ebaa8dd64aadbfcaca36802b913c
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.69, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.69; entities=[]; refs: ae5bfff1233d4b798925a8523aa019c7
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.68, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.68; entities=[]; refs: 8dd6a8be719c488f93137bb00bb021aa
- **2.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:48; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c51f762f29224103977ed3aa8a7bf065
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:54, identity=0.65, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:54"; player_identity_confidence=0.65; entities=[]; refs: a89c1835ac8246e4ae4fec3476a95eb9
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:54, identity=0.66, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:54"; player_identity_confidence=0.66; entities=[]; refs: 8e9f8749a3fb439a8a449cde7f0ff4fd
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:54, identity=0.65, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:54"; player_identity_confidence=0.65; entities=[]; refs: 6714cfcdbc5f42e3b07c537be2d3d100
- **3.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0dfbb5085ab242deb76edeae6a78fc65
- **3.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:68; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8f9b81392bff4d279a036b64fa5f3048
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:98, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:98"; player_identity_confidence=0.48; entities=[]; refs: bf65561d5c0b4bd79012d8af52950cde
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:98, identity=0.48, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:98"; player_identity_confidence=0.48; entities=[]; refs: 6eff054a4b0445189314bb63c7fe2f48
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 285d9c8879874f87909aed50710f901a
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 869340f4dc5f46cc9b2a0922d79c6f2f
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: ee752e4b75c74816831a22c2b03b0a33
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: a7145da717e84615b6358c110e8d15fd
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 82092757c1f34686bbbb40ecd7c417fa
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b4e6512cad1d423fb2839e1864d0c273
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: dc0323e3a29447cdb98ae41d0400dde8
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: f1c256db619348de91fa6521fade39cb
- **6.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:124; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 34d45b9bdaf44874b7a8d7dfc5831b17
- **6.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 4970725ee1d94aaf90ac0543e960e453
- **6.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:132; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 4c6a18c44efc492fad6941fe77bedb3f
- **6.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:136; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: ad95f8aced544ec7a1bf273e6d0a4640
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 878eea2de959444fb661b20210ad532f
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 383306019dfd41e782f0f9b2af8e6905
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 36f278a8464d4b36a8f360b9dab58351
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: e6e04ef02ff14737968dcbef80c4a90c
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: d97309dba1eb47568490cff18a73bb1b
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 4f6565c4c80a49caa935279717aadba4
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 068223d6ee944437a8b5ba96ea2ce181
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 11178a839f4f4f67979a7a87436545f8
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 888fdeffb9884cca9d3bb29d6ab3daef
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 86428e1372ab4aaab4a82c64accd9d40
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 618e7a9fb7544ae8a69c641239fa7252
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 1a1cc4c9234f42faa8fab9049c7c26d5
- **10.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:208; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: a86a041dda5f4313a51878ea999a7144
- **10.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:212; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 24f7ab5d80354965a0c9061eed244466
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 714b7f5b061245db8536dba9fbf5cea4
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 71aeb373cbe54ff19303cf6b7fc53d22
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: dd56ea16d9ef4380a27769eed5330a1a
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 3078f801e2de404e9a9e7a6ba3af0ca0
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 8b94a8f571af4d2a9a2c3a8f552cdb30
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 8633503246dd484b8af6de758eefe679
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 3c8462af622b444cb5214ce9573b6301
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: c0932c3adb334bb39afc1fdeb7ec16bc
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: 078ef115ad114399a18971be8ad8cb9c
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:134, identity=0.12, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:134"; player_identity_confidence=0.12; entities=[]; refs: ff89b5c612044cfca3d07b79c9a704d1
- **13.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:268; state="success"; refs: 10a39d925e734440bb5ced96dfdda66b
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: c5674160e6c0446c8f6dc397e56883e7
- **13.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: bfd6467232314283aed7c05ee020e816
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 18.6s; refs: e924b53a4f724355a2fcb5d0a51cbbc7, dc8a1349b7fe44018c756d729a890405, a7b1c61c521746c5a71b3a18a1c5a57f, +23 trace refs
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f12b3a5bccc04c379f8979ee6fd9e360
- **14.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:292; state="uncertain"; refs: 47167e4e0a5949d683c0deaf6d30845c
- **18.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:376; state="active"; refs: d9b8d9a123f6459cb5d893ac350aa13b
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:376; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 2980c232300049eba3c192a59cadbb7b
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d5e6ec8bf4bc439ca169ec9a4386026a
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:384; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 22.2s; refs: 64283d4f8a8b4ab5868225557bddd659, 0bc4f0197cac4b5099f9ff5f3e597286, 715502f38d1f4fce8d4ee72bf54bb94c, +13 trace refs
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 58fa4ea9a3bf41f2932c87d991a08ab4
- **19.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 112b0843909e4944ab93d2296f0ef4f3
- **19.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 95bb2757c0b44c649dc909ed0f72fd17
- **19.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:392; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 19b75b9e06eb48dab83519a303dd8c52
- **19.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:850, identity=0.32, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:396; player_track_id="cpu-provisional:gga-1:blarglike:850"; player_identity_confidence=0.32; entities=[]; refs: ed4df423209242f4985fe45f4172991e
- **20.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:850, identity=0.16, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:400; player_track_id="cpu-provisional:gga-1:blarglike:850"; player_identity_confidence=0.16; entities=[]; refs: 5837760c21d5406b989b2ea5807e9a0a
- **20.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:850, identity=0.16, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:404; player_track_id="cpu-provisional:gga-1:blarglike:850"; player_identity_confidence=0.16; entities=[]; refs: 6326b975ed8d48078a4825b0141eadc7
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e261be92a1ba49fa97c0df694d283735
- **20.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:935, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:412; player_track_id="cpu-provisional:gga-1:blarglike:935"; player_identity_confidence=0.0; entities=[]; refs: bf7a2bb9b9144e12baa70493aa818e7e
- **20.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:935, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:416; player_track_id="cpu-provisional:gga-1:blarglike:935"; player_identity_confidence=0.0; entities=[]; refs: ebd4628075f24a65ad68cb11350d8dce
- **21.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:935, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:420; player_track_id="cpu-provisional:gga-1:blarglike:935"; player_identity_confidence=0.0; entities=[]; refs: 6960461d37a34e6dab3dea7dfbc16f6f
- **21.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:428; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 24903857ba8241bd913d24e621cf7074
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 933fb961d23f4c8582376eb20fcdb5e1
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: af5b56e064d6422daff0db675d9cf567
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:448; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 5f47b4818004467f8786b3fb5699df06
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d4590e32f50498c87b59e9327b51333
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:456; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 47 times through 32.2s; refs: 281740e21132486fa725d5bcd7fc5fc7, d66598e77478489a9383327a06963b23, 27db1dea81d64bf0a3c4ebd722952d7e, +44 trace refs
- **23.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 490f6af0b4af4188a6f9e1169492cc86
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: da68ed4d00234835a3db5dec2bd659e0
- **23.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1024, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:468; player_track_id="cpu-provisional:gga-1:blarglike:1024"; player_identity_confidence=0.0; entities=[]; refs: b27c94309a0e443ba3477f906b1e3347
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1024, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:1024"; player_identity_confidence=0.0; entities=[]; refs: 139ebfd1e01d4a47954477a765da483e
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1024, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:1024"; player_identity_confidence=0.0; entities=[]; refs: b5bdc0be45df49c693b4aaf3c8706f70
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1024, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:1024"; player_identity_confidence=0.0; entities=[]; refs: 6067a13e0bc14f4eae9d40979e25feed
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: dd1a5a4ab24449ffa1412c1b0e4ee2b6
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f742f762ab4f4eeabad4fcf954878fe0
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 63e1965ed31b4e09be079b9bf3aa99ae
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8507969c7ea4467aa68ea17696018d3c
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1137, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:1137"; player_identity_confidence=0.17; entities=[]; refs: fda95254a9f74add914d35db64509b40
- **26.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1137, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:520; player_track_id="cpu-provisional:gga-1:blarglike:1137"; player_identity_confidence=0.17; entities=[]; refs: 56e6dfb440bd4cd78aab599ced6d05b2
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1137, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:1137"; player_identity_confidence=0.17; entities=[]; refs: becd2f643e9f44aeb124878ba6a50681
- **26.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1137, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:528; player_track_id="cpu-provisional:gga-1:blarglike:1137"; player_identity_confidence=0.17; entities=[]; refs: 3d7735f803b1469da66a8d2c05dcc319
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1209, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:1209"; player_identity_confidence=0.17; entities=[]; refs: 928662fb92574a2da69d6962f67b9e1b
- **26.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1209, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:536; player_track_id="cpu-provisional:gga-1:blarglike:1209"; player_identity_confidence=0.17; entities=[]; refs: 7884c27855d74540b66ea8ff685abc36
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1209, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:1209"; player_identity_confidence=0.17; entities=[]; refs: 5cde33d5dfbc4fdebbfcb0cea512551d
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6cabfb150da648bda82906737d5768e0
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1137, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:1137"; player_identity_confidence=0.17; entities=[]; refs: 027bd0e2fa5a46a78597c946b586030b
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1137, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:1137"; player_identity_confidence=0.17; entities=[]; refs: 857181dc3aae475d88668581bf9b0094
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1137, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:1137"; player_identity_confidence=0.17; entities=[]; refs: 328f98fe08fa41bca7968c27dc668f18
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1254, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:1254"; player_identity_confidence=0.17; entities=[]; refs: 0c137e3703944c6bb45f99e9dabe8017
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1254, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:1254"; player_identity_confidence=0.0; entities=[]; refs: a6d421929b114732a65b7b4c31f2437d
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1284, identity=0.11, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:1284"; player_identity_confidence=0.11; entities=[]; refs: 7a42261428564bf4ac2ad91e3bd62342
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1297, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:1297"; player_identity_confidence=0.17; entities=[]; refs: e1ea9ac72a414d52a799f4867715af3b
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1308, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:1308"; player_identity_confidence=0.17; entities=[]; refs: faacc7d3a6634b49b41eca0419571ebd
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1319, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:1319"; player_identity_confidence=0.17; entities=[]; refs: 7307ce86939d49429573004704718c1a
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1319, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:1319"; player_identity_confidence=0.17; entities=[]; refs: 90b316be5aac471dbc490790521cd7c6
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1319, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:1319"; player_identity_confidence=0.17; entities=[]; refs: 1678f93378924355bf4217668f430398
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1344, identity=0.11, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:1344"; player_identity_confidence=0.11; entities=[]; refs: c84a2a9ddff04f1a8281f8f796f22158
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1344, identity=0.11, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:1344"; player_identity_confidence=0.11; entities=[]; refs: 02cd47f1f807436fb73a800bc734eacb
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1363, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:1363"; player_identity_confidence=0.17; entities=[]; refs: 05daa10c9c1f4faf838c8ec64454cd21
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1374, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:1374"; player_identity_confidence=0.17; entities=[]; refs: 6d772d9f90d2444fb7407f4862ce9ec3
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1383, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:1383"; player_identity_confidence=0.17; entities=[]; refs: bd14e64d25494ffb977fc5caf784e7be
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1392, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:1392"; player_identity_confidence=0.17; entities=[]; refs: 085654d1cda04e7abf7d3d228fa4af3e
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1392, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:1392"; player_identity_confidence=0.17; entities=[]; refs: 63afc802c34a4ac9a890107426f78912
- **31.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1392, identity=0.17, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:620; player_track_id="cpu-provisional:gga-1:blarglike:1392"; player_identity_confidence=0.17; entities=[]; refs: 5770fdd0642040eb84dda50a6717aa6c
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1418, identity=0.11, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:1418"; player_identity_confidence=0.11; entities=[]; refs: 19786104c7af4da295e5df40da150517
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1429, identity=0.11, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:1429"; player_identity_confidence=0.11; entities=[]; refs: b530c6d6922a4e9da0d041e28651e919
- **31.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1438, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:632; player_track_id="cpu-provisional:gga-1:blarglike:1438"; player_identity_confidence=0.0; entities=[]; refs: 50ca8986b2b047f0b35221f30e52c50a
- **31.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1438, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:636; player_track_id="cpu-provisional:gga-1:blarglike:1438"; player_identity_confidence=0.0; entities=[]; refs: 29ba9cad1bbb407792fbb8b627cc726b
- **32.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1438, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:640; player_track_id="cpu-provisional:gga-1:blarglike:1438"; player_identity_confidence=0.0; entities=[]; refs: d210cd0d8bb446f2b8f80b177cc5a59b
- **32.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:648; state="success"; refs: 77fdf14149474bfa884ed79c063ca3c1
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b9eafc8be94e4ddd93eeac7e059f9f55
- **32.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d0af7410bd9943e586a6ff4999a220ce
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 33.6s; refs: ac71e37b0d7f4d4c957de7ee217f3ac0, 0fb7682cd0c642589bd4e00d6e39be18, db9b7a01002f4bc8bc44f877851e4d3e, +3 trace refs
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29d87cb744a1433f9faf8be80b11dad7
- **33.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:672; state="uncertain"; refs: 4d9e201edc2641e1a4b76bfcf00ca879
- **33.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:676; state="active"; refs: 154df7dcd4014947973b2b204d60179c
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:676; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 44.6s; refs: 22bdd11f664b4b978cc6a9825a10e111, 32daf06f3c424a7eb995701db774a628, 0c9d88f595bb49a29c4f02bfc64b95c3, +50 trace refs
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3b73ac2219874dd4b0de55495cc4501f
- **34.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 95498e8386b84d659037af93f715794b
- **34.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a61874cdf5fa45c794bfffea0f0e3689
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 008b1911724d4bfb9a9eb6ac263f9a68
- **34.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1488, identity=0.33, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:688; player_track_id="cpu-provisional:gga-1:blarglike:1488"; player_identity_confidence=0.33; entities=[]; refs: f032b665165741ae8968305ab8224357
- **34.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1509, identity=0.48, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:692; player_track_id="cpu-provisional:gga-1:blarglike:1509"; player_identity_confidence=0.48; entities=[]; refs: 9642e682c48944659dd1ac80d2c46acd
- **34.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1586, identity=0.50, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:696; player_track_id="cpu-provisional:gga-1:blarglike:1586"; player_identity_confidence=0.5; entities=[]; refs: 4fbb857bfe124872895929cfa72eca63
- **35.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1586, identity=0.35, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:700; player_track_id="cpu-provisional:gga-1:blarglike:1586"; player_identity_confidence=0.35; entities=[]; refs: 3aa7f084b074446382da2708217f6441
- **35.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1586, identity=0.35, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:704; player_track_id="cpu-provisional:gga-1:blarglike:1586"; player_identity_confidence=0.35; entities=[]; refs: 09cb0c8836a54cd986b904435c014658
- **35.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:708; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 93aee2741f2a4776aa1fb548af512bcc
- **35.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:716; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 7714673886174b65841f0d11a929c1bb
- **36.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:728; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 4bbed17a94f348d4ae28a49cf462cf4e
- **36.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1679, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:732; player_track_id="cpu-provisional:gga-1:blarglike:1679"; player_identity_confidence=0.31; entities=[]; refs: ec517a5888e54fb5a3a206af90ff5b21
- **36.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1688, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:736; player_track_id="cpu-provisional:gga-1:blarglike:1688"; player_identity_confidence=0.31; entities=[]; refs: 1342d0db082a49b8b7e52a99ffc5b5da
- **37.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:740; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 11fef41d1abc4ea690a671c0b74edf7b
- **37.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:744; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: c81bd659f1aa40b0b03b8d812f3e0fb6
- **37.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:752; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: f6b58f3075da456aac07faacb185eb65
- **37.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1730, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:756; player_track_id="cpu-provisional:gga-1:blarglike:1730"; player_identity_confidence=0.31; entities=[]; refs: ee30bec81b734ddfa09c911140d9af7a
- **38.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1743, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:760; player_track_id="cpu-provisional:gga-1:blarglike:1743"; player_identity_confidence=0.31; entities=[]; refs: 530a1314ac3e45389b2bd3504016a714
- **38.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1753, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:764; player_track_id="cpu-provisional:gga-1:blarglike:1753"; player_identity_confidence=0.31; entities=[]; refs: 05b6e88263854fcdbbf0bde7bbde5fe0
- **38.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1762, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:768; player_track_id="cpu-provisional:gga-1:blarglike:1762"; player_identity_confidence=0.31; entities=[]; refs: 746594bed6a842b29ae172fd089a7665
- **38.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:772; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 18402760be46479994a301caa35d2d3d
- **38.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:776; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: af775765cc6444adb852eb478275c6ea
- **39.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:784; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: cad41b6ec05c458abef7cb50cf57817d
- **39.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1800, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:788; player_track_id="cpu-provisional:gga-1:blarglike:1800"; player_identity_confidence=0.31; entities=[]; refs: 4765faacaee7493e97a3e9cc263c69f3
- **39.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1813, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:792; player_track_id="cpu-provisional:gga-1:blarglike:1813"; player_identity_confidence=0.31; entities=[]; refs: 24a13b98b495424bb055945864c91ff0
- **39.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1821, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:796; player_track_id="cpu-provisional:gga-1:blarglike:1821"; player_identity_confidence=0.31; entities=[]; refs: 02ce9c2f4f1143a09abb72353d2be070
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 13991193468a4206bddc6ef946a7ac36
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 7ce296d2325445359a50198057e64460
- **40.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1875, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:816; player_track_id="cpu-provisional:gga-1:blarglike:1875"; player_identity_confidence=0.31; entities=[]; refs: 94aab7121ed54a4d987f224248f8e964
- **41.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1889, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:820; player_track_id="cpu-provisional:gga-1:blarglike:1889"; player_identity_confidence=0.31; entities=[]; refs: 6c28e4d3d59b4fb080ba5c3b83a1ad12
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1900, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:1900"; player_identity_confidence=0.31; entities=[]; refs: 435ab203e5ce437c92503f772fdbd680
- **41.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1913, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:828; player_track_id="cpu-provisional:gga-1:blarglike:1913"; player_identity_confidence=0.31; entities=[]; refs: 331984345f504f52b9f33501cea02834
- **41.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:832; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 04071ac6485b4eb394089ba4a9b838be
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 695d399d1cff4e9e925f10f0cdfb43ba
- **42.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1948, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:848; player_track_id="cpu-provisional:gga-1:blarglike:1948"; player_identity_confidence=0.31; entities=[]; refs: 608675d52ee24734bc8fd7de74c5daef
- **42.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1957, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:852; player_track_id="cpu-provisional:gga-1:blarglike:1957"; player_identity_confidence=0.31; entities=[]; refs: f51b6653fde4432681cf94369cff1e8d
- **42.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1966, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:856; player_track_id="cpu-provisional:gga-1:blarglike:1966"; player_identity_confidence=0.31; entities=[]; refs: e89933a7e5a74b0895ebe1fbc954166c
- **43.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:860; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: ca48addc14e74517bfb29878d1042796
- **43.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:864; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: eb3cc3e38baa4ddabfb278c546062088
- **43.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2015, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:876; player_track_id="cpu-provisional:gga-1:blarglike:2015"; player_identity_confidence=0.31; entities=[]; refs: ecfbfb11db3d45dab499359962b7f786
- **44.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2023, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:880; player_track_id="cpu-provisional:gga-1:blarglike:2023"; player_identity_confidence=0.31; entities=[]; refs: 3b1257a212764815a85918a159f86de0
- **44.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1621, identity=0.31, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:888; player_track_id="cpu-provisional:gga-1:blarglike:1621"; player_identity_confidence=0.31; entities=[]; refs: 843faa266f7549fe89c3df1551acfd00
- **44.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:896; state="success"; refs: 509cf1e6383541cb8d48e2d37a60834d
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 872c775cac5d423e8f6ad90bdb189e66
- **45.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: dd779df0dc6e4f108758f1b13227184c
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:900; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 46.0s; refs: 45f29b7d3702480794faf43e17845f31, 3c986e0d04e9456699ab646bf32495ce, 37fbb4a07f2247d4bc7d5617444ab86e, +3 trace refs
- **45.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d1e6425659a4e65bcf9352fb90c6d6e
- **46.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:920; state="uncertain"; refs: 9ae283993b1f4b7fb439cb1e1706961c
- **46.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:924; state="active"; refs: 8a24d2ca2729487687ddf0dc8db31a95
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:924; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 56.8s; refs: 6d345cc12ca343089f3777b92eaa8000, 7b123df5b5044b1c96653d4486d0534d, 2d3b880cf30f4cd68629d2276757ce41, +51 trace refs
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ddf5c31973eb4b25872cb8606f8e9bc9
- **46.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 5855376638a444409096559a25e68c42
- **46.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 637d7907bddf41c9bc255e602b1b1389
- **46.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2123, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:928; player_track_id="cpu-provisional:gga-1:blarglike:2123"; player_identity_confidence=0.31; entities=[]; refs: 33489c92f6d048c1a3e95d0d9a579cee
- **46.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2123, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:932; player_track_id="cpu-provisional:gga-1:blarglike:2123"; player_identity_confidence=0.14; entities=[]; refs: 1b499029533142cdaba1688576243ed2
- **46.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2104, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:936; player_track_id="cpu-provisional:gga-1:blarglike:2104"; player_identity_confidence=0.38; entities=[]; refs: e7521430df3043c8b1c172d6948419d5
- **47.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2104, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:940; player_track_id="cpu-provisional:gga-1:blarglike:2104"; player_identity_confidence=0.0; entities=[]; refs: 36f1f8393d1040229b0a2b16739399ca
- **47.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2120, identity=0.80, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:944; player_track_id="cpu-provisional:gga-1:blarglike:2120"; player_identity_confidence=0.8; entities=[]; refs: 0d1bc773cc374b0681f95aba491db1e1
- **47.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2120, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:948; player_track_id="cpu-provisional:gga-1:blarglike:2120"; player_identity_confidence=0.79; entities=[]; refs: b38f4225aaf7463da7dc9db30ecbb837
- **47.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2120, identity=0.79, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:952; player_track_id="cpu-provisional:gga-1:blarglike:2120"; player_identity_confidence=0.79; entities=[]; refs: 9b906bd376184a8bb14ed3268272e786
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0bca3de87f434e74a32858ccc61b0016
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 75e6e97a98234b3aabdf05ecd539b0fe
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8b8c504fbc1649b682fd59969f331a6d
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b399b5f843754e90a386b3cc267d41c7
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4b95c08fb79847199bbc9d4ca4ab0b9f
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ce39894ec4cd4e4db019754d1dd22e36
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a1adca6107e245fb8687a79b05ed0604
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 29915455eb744947b76bbc51352d364e
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 52e40e78785c4736ac575a262df72079
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2a8a8f1578a241239d02f31c39a7e160
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: fac0ad70f65345aeb3c97fb14948b89d
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c533ea628d144998854b5735b0e8a339
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1dd8de90d8b7420a83d7d5a88fcc3f95
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 84c1c71ab9c448eab2e4c1ef2bf801f5
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 55fc65137784414e8d959287d0f864d7
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b03216f6cb4a4e7ebc399d54631b03d8
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4a6600e8ee934e87aab2b25611c7dd46
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4ee817c714bc484a885006e7d59e5edd
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 43bc5b0b093e4133b72a837a69810d69
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3c22709278624dc0aafacad9cd4594a4
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3a3abec4fbb24bca81eda76d06040bfd
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4278c5494ad447c79f28d073ab84bffa
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e2c0b7b3ce8c425c99132c804c1fa51e
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e4a7686b97f54730bb94951675810556
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bf8d40cc97d64e84a72cd2c02af798eb
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 71eb320352144f4a985501bd6740ffe9
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a397982e22364be18bc9004acbfbd7ba
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 10dc203fba5a43e98a842fbb0b05e6b5
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1eeb31526c2649dfab4fa8626852ad47
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ce75dea2ce184180b0b1fe0c043820fd
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e43096fb5bf243f89f7bf4adee8d23b8
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e97f4fc672bf4fbe9a42f69d7458dbfa
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1ca7d65995ac4db1b840be5720fbbca0
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: d6f33f8c9f8f4c6589a39876ab8aaa91
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: eacda8e73b154fd99176d26c5927b0fa
- **57.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1140; state="success"; refs: 62904321f83547f7b1fc2af274ec8468
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1140; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 70593bc21d814909b2e40667b8af3343
- **57.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: ae0c088538eb401d86ba301ff2c8f6ad
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1144; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 58.2s; refs: c683772746534d0d8b612f4783229b97, 6d0d4a8aa93946e4a64aaf5321c93316, ed6e05d6548e4db7ab2be6cab48ce7f8, +3 trace refs
- **57.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 992a2ab005034513aca81352df65d9a9
- **58.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1164; state="uncertain"; refs: ccc08d529ea4400fb8805d9c5290d519
- **58.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1168; state="active"; refs: ef45186984f64258b17826026bac76fa
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1168; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 59.8s; refs: a0ffd7c0132a47f397c51538f9164cd2, 85e71f705b1545fea92c8f99d29e0534, 7dd5d1475762467d85b9fd9af979fa1d, +5 trace refs
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9a279f0c3f1f46b1be08a9ba091dc298
- **58.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: bc95223bf42f4ed1a19b986426642b99
- **58.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 50bcf3f27ba843caa1afe34a2d643f1d
- **58.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2703, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:1172; player_track_id="cpu-provisional:gga-1:blarglike:2703"; player_identity_confidence=0.31; entities=[]; refs: 83fdb57267b2448db85031a9432d9393
- **58.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2703, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1176; player_track_id="cpu-provisional:gga-1:blarglike:2703"; player_identity_confidence=0.14; entities=[]; refs: c273b03bce1242aa860a39ef49c8585e
- **59.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2685, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1180; player_track_id="cpu-provisional:gga-1:blarglike:2685"; player_identity_confidence=0.38; entities=[]; refs: 90b697335a54439dafcc860139a551a9
- **59.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2659, identity=0.45, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1184; player_track_id="cpu-provisional:gga-1:blarglike:2659"; player_identity_confidence=0.45; entities=[]; refs: 54200fee936d43a2a692aa98f555e098
- **59.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2659, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1188; player_track_id="cpu-provisional:gga-1:blarglike:2659"; player_identity_confidence=0.0; entities=[]; refs: 9db9488565cc4202bf0116bc6c85699b
- **59.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2653, identity=0.43, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1192; player_track_id="cpu-provisional:gga-1:blarglike:2653"; player_identity_confidence=0.43; entities=[]; refs: a7e0a8344fa64db896215671dca1a24f
- **79.02s | G4** Inputs released during interruption; refs: 57aa3fc5d91e43f498439633713f5d4b

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `31.638s`; investigation duration this resume: `216.317s`; cumulative investigation duration: `216.318s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1388.262s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10291-01 | incomplete | incomplete | 79.682 | 200.0 |  |
| V10291-02 | incomplete | incomplete | 60.205 | 200.0 |  |
| V10291-03 | incomplete | incomplete | 76.431 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


