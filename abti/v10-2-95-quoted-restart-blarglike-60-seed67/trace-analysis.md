# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.95-lumine2-cpu-quoted-restart-prompts", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "Lumine2", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 15.220800007227808, "source_observations_complete": true, "updates": 235}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f6eb01ba23b44a28852260243a0a705a` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6977edd37142452da99a919565054692` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `27d1f44016914a20b9923a53d2e9a1c6` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ea52a5cc47394b98b51a71d3e7f0b616` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1f746f7962d04913a798df526fcbff36` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6fe3792a51854f85a1b07d035b2bda5b` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `420fe537682645a385c8c1e9b8524cf7` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `37e1deb500144ad48676bc7e096b3bb1` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `28526c31038d45b6a84a89afb2176049` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d19a11bef7114e78a046540e3a86e993` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2053c82f955e4a02ac69c2f47fce2cef` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `eb060805bfa94aecb59c54e267616b80` at `3.4s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 12, "motion_identity_observations": 12, "physical_input_events": 242, "semantic_identity_observations": 0, "spatial_updates": 235}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `04cd1b6dfa5b4353aacecbea0f3eb3dd` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e4b842f008514b34906f500f22c4a9a7` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `976d21232ea24730826e8b55543a7ef8` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f72b59b92cfc4161b5234f3f25d7bd39` at `28.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5a21f13da2944060bda50752ee42d876` at `28.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cd52b35618804e0bbe9f0f8f019c44e0` at `28.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `43332642c42941b6b8a595f6bd2e84d1` at `46.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5b31f55fabdd4545b33ec352cc7c2ef5` at `46.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ee2262e453294d3dac5c5d8317a4f5ad` at `46.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d5e9c1f01791476094802dcf334e632b` at `46.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6dc71a84fd6146aa821065acf0e323a0` at `47.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7cf68d8ec5cf46cdb5d026ddcfb9dc47` at `47.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "v10-2-95-quoted-restart-blarglike-60-seed67_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.94-lumine2-cpu-restartable-attempt-lifecycle"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4548, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 56, "inference_events": {"count": 56, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8142592220101506, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009715618973132223, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 3, "samples": [6, 7, 8]}, "http_request_latency_s": 0.48169087700080127, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.003832194983260706, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 10]}, "http_request_latency_s": 0.37475639398326166, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005032168002799153, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.3814005599997472, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009146420983597636, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [11, 14]}, "http_request_latency_s": 0.3985480160044972, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006452693021856248, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [11, 14]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 56, "owner_transitions": {"count": 9, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:24", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:264", "reason": "lifecycle_failure", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:292", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:blarglike:512", "reason": "lifecycle_failure", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:540", "reason": "continuous_active_selection", "to": "cpu-selection"}]}, "tokens": null}, "bytes_written": 10644983, "dropped": 0, "dropped_essential": 0, "events": 4487, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0027503769961185753, "instrumentation_overhead_s": 0.6103418879210949, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 295, "saturation": 0, "serialization_s": 0.10802706284448504, "total_instrumentation_overhead_s": 0.6103418879210949, "trace_bytes": 10644983, "trace_writer": {"bytes_written": 10644983, "dropped": 0, "dropped_essential": 0, "events": 4487, "flush_complete": true, "flush_duration_s": 0.0027503769961185753, "instrumentation_overhead_s": 0.6103418879210949, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 295, "saturation": 0, "serialization_s": 0.10802706284448504, "total_instrumentation_overhead_s": 0.6103418879210949, "trace_bytes": 10644983, "write_errors": 0, "writer_busy_s": 0.3097007911710534, "writer_terminated": true, "written": 4487}, "write_errors": 0, "writer_busy_s": 0.3097007911710534, "writer_terminated": true, "written": 4487}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 293, "mean_s": 0.067704, "p95_s": 0.0772, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 293, "mean_s": 0.0726849243424097, "p95_s": 0.10923541898955591, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 293, "mean_s": 0.15605, "p95_s": 0.1938, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 2, "trace_errors": 2}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `232fcf1c218a451a9982733ea53dc763` at `43.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c463ef584389437182749f289018e033` at `47.8s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"actual_timeouts": 0, "completed_requests": 55, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "pending_requests": 1, "post_episode_parse_failures": 0, "submitted_requests": 56, "successful_responses": 15, "valid_empty_actions": 40, "valid_empty_requests": 40}`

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
Value: `{"blarglike": {"decision_count": 293, "lifecycle_owner_samples": 293, "lifecycle_samples": 293, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"completed_actions": 292, "delta": 293, "effective_actions": 585, "game": "blarglike", "issue": "effective action total differs from traced completed actions"}, {"effective_actions": 585, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 293}]}, "blarglike": {"completed_actions": 292, "completed_execution_ids": {"count": 292, "samples": ["0141c7b1f8694d93893bbc028d04ad2a", "01bf0bd48fe44820843073de421d0d22", "0363cde0bfaa47d88da6cd44f6b0808d", "03c6f677dc7b4e0ea69d1dc9975b0f84", "088cb70b9bfc48f884d4dab92fbc96f5"]}, "completed_programs": null, "completed_without_physical_dispatch": 0, "completed_without_physical_dispatch_ids": {"count": 50, "samples": ["0b1ba507168d491692891713759baf77", "0bd6fd300ece46d4b537fa7d8e48b19e", "0bdccf7760b94f20881000fbc2421e72", "13b75a6118fd4060ad48805b3c18c712", "1f7ba77fa3de4eff85b4ebabb3d42571"]}, "cpu_opportunities": 243, "cpu_suppressed_by_lifecycle": 243, "dispatched_actions": 242, "effective_actions": 585, "effective_minus_traced_completed": 293, "physical_execution_ids": {"count": 242, "samples": ["0141c7b1f8694d93893bbc028d04ad2a", "01bf0bd48fe44820843073de421d0d22", "0363cde0bfaa47d88da6cd44f6b0808d", "03c6f677dc7b4e0ea69d1dc9975b0f84", "088cb70b9bfc48f884d4dab92fbc96f5"]}, "physical_inputs": 242, "selected_action_decisions": 293, "selected_decisions": 293, "selected_execution_ids": {"count": 293, "samples": ["0141c7b1f8694d93893bbc028d04ad2a", "01bf0bd48fe44820843073de421d0d22", "0363cde0bfaa47d88da6cd44f6b0808d", "03c6f677dc7b4e0ea69d1dc9975b0f84", "088cb70b9bfc48f884d4dab92fbc96f5"]}, "unmatched_completed_execution_ids": {"count": 0, "samples": []}}}`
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
Value: `{"blarglike": {"fraction": 0.08053691275167793, "lifecycle_s": 59.599999999999994, "observed_s": 4.800000000000004}}`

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
Value: `{"episodes": {"v10-2-95-quoted-restart-blarglike-60-seed67_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 293 | 223.695 | 0.0726849243424097 / 0.10923541898955591 | 293 / 0 | 293 / 0 | 0 | 0 | 293 / 0 | 242 | 0.1795663436199346 / 0.1990339719923213 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 293 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 242}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 293 | 0.0726849243424097 / 0.10923541898955591 | 293 / 0 | 293 / 0 | 293 / 0 | 242 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 293 (100.0%) |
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
| 0.0–30.0 | 146 | 0 / 0 | 129 | 129 | 1.0 | 0 |
| 30.0–60.0 | 147 | 0 / 0 | 113 | 113 | 0.0 | 0 |
| 60.0–78.58932574398932 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `0509612b677f4b2bac867f71e729bb5c` |
| 1.2 | 0 | 0 | 0.0 | 0 | `1e3db47b43c041219a27b9932c8f7685` |
| 2.2 | 0 | 0 | 0.0 | 0 | `9ce3e6a01ecb476282601de896e35a78` |
| 3.2 | 1 | 1 | 0.0 | 1 | `120cddd298194525bb5b62ad20fe2acb` |
| 4.2 | 1 | 1 | 0.0 | 0 | `a2367bb4685545fa8960130da5da1a48` |
| 5.2 | 1 | 1 | 0.0 | 0 | `2bc0e42c709941d7a69b23a9d07ec1f8` |
| 6.2 | 1 | 1 | 0.0 | 0 | `d1744f4b446b4ec282e8eab92812fd50` |
| 7.2 | 1 | 1 | 0.0 | 0 | `976dcb1f0776412bb5f32f01f8b1d84d` |
| 8.2 | 1 | 1 | 0.0 | 0 | `8157a4b627f14927b3b355c2ea719868` |
| 9.2 | 1 | 1 | 0.0 | 0 | `e1692f99364e435db6fae3875c6a4688` |
| 10.4 | 1 | 1 | 0.0 | 0 | `48840d8f90cb490da129845bda9c61ee` |
| 11.4 | 1 | 1 | 0.0 | 0 | `d8c4bc901b3e4e88bb30b8b791b6a464` |
| 12.4 | 1 | 1 | 0.0 | 0 | `390cc6f04a224a6c90d2f6ca834a0b69` |
| 13.4 | 0 | 1 | 0.0 | -1 | `a07b6bff377b4664b58353eff803c82e` |
| 14.4 | 0 | 1 | 0.0 | 0 | `da6575fade0b4cf3908a759ab1ca2fa9` |
| 15.4 | 1 | 1 | 0.0 | 1 | `00ef8a95c13f41e3a78aba3a1a7a2f94` |
| 16.4 | 1 | 1 | 0.0 | 0 | `b59d053ff97e4f81bbbb1cde3e30c2d3` |
| 17.4 | 1 | 1 | 0.0 | 0 | `84097e6cb2564c8ea6d4eec460fb2cc6` |
| 18.4 | 1 | 1 | 0.0 | 0 | `cfb4aa1a1d2544f48c57d7cd756fb8d4` |
| 19.4 | 1 | 1 | 0.0 | 0 | `36de3ba463784e3187a30224ae81084e` |
| 20.4 | 1 | 1 | 0.0 | 0 | `21c95b9b4a264d8db85f2bb23fc35a89` |
| 21.4 | 1 | 1 | 0.0 | 0 | `b1d7ba1b08e546c09e85f9c55ba706c9` |
| 22.4 | 1 | 1 | 0.0 | 0 | `6b93ccb0da824faa8ac4774154aa7686` |
| 23.4 | 1 | 1 | 0.0 | 0 | `e2587a4d5f554189b7146bbf683a970c` |
| 24.4 | 1 | 1 | 0.0 | 0 | `4a79ffed3d444894854df3e8f3608d1a` |
| 25.6 | 1 | 1 | 0.0 | 0 | `fa99f4a3a13249e7b2999d453fbb1105` |
| 26.6 | 0 | 1 | 0.0 | -1 | `ece20fdaa4b3444a8485c755ba3a2015` |
| 27.8 | 1 | 1 | 0.0 | 1 | `2554270148134f2ea041b4a98fc2ae25` |
| 28.8 | 1 | 1 | 0.0 | 0 | `52c25ffd80dd48e58ad80d374b924eb8` |
| 29.8 | 1 | 1 | 0.0 | 0 | `9f923821289549519ad721ab5066d485` |
| 30.8 | 1 | 1 | 0.0 | 0 | `7e6256ad719c4edd8c0035efe98f413d` |
| 31.8 | 1 | 1 | 0.0 | 0 | `909c3fb1aecd4c4ebf3a92c96be08889` |
| 32.8 | 1 | 1 | 0.0 | 0 | `52061178cead4673923004fe6c1aee69` |
| 33.8 | 1 | 1 | 0.0 | 0 | `62aaf24cdc864b8f8ee10169e2b2872b` |
| 34.8 | 1 | 1 | 0.0 | 0 | `0799a4b0ea034bbe8112a6f33082367f` |
| 35.8 | 1 | 1 | 0.0 | 0 | `2aeaee3d5a424b77aad1bee4c4587d69` |
| 36.8 | 1 | 1 | 0.0 | 0 | `e3fcf907b8b341758a19431add6b5e77` |
| 37.8 | 1 | 1 | 0.0 | 0 | `b9f83afcddfa4052892657c51b6a8907` |
| 38.8 | 0 | 1 | 0.0 | -1 | `d7c683c8114143c08d2b49ea9828712b` |
| 39.8 | 0 | 1 | 0.0 | 0 | `bf765dce6e7a48beb241143b3767f4a8` |
| 40.8 | 0 | 1 | 0.0 | 0 | `7b0fae8565fe4fa593543ab3aa6ef155` |
| 41.8 | 0 | 1 | 0.0 | 0 | `e55f5273c8b84beb839f7dd4a155db0c` |
| 42.8 | 0 | 1 | 0.0 | 0 | `5fa7a7ef716347b0a74e20930c2cd6af` |
| 44.0 | 1 | 1 | 0.0 | 1 | `e7c9ad46aff048f09874afb35f91046b` |
| 45.0 | 1 | 1 | 0.0 | 0 | `6341a3ae48644a6c96a42c9582811848` |
| 46.0 | 1 | 1 | 0.0 | 0 | `4ef48f00ca1f4a32ab0723da18854d93` |
| 47.0 | 1 | 1 | 0.0 | 0 | `9663a551caf04796becd9eb28c7c9106` |
| 48.2 | 1 | 1 | 0.0 | 0 | `ee0a812e2a544c9882e73ce7538b4a73` |
| 49.2 | 1 | 1 | 0.0 | 0 | `1e9cde6ae9464b84af5b8b1cc5f2d933` |
| 50.2 | 1 | 1 | 0.0 | 0 | `3b3f4dc7f91b4baf9138b982cc2063e3` |
| 51.4 | 1 | 1 | 0.0 | 0 | `8a8dc6a564104edfbb6b78fa3b4b658a` |
| 52.4 | 1 | 1 | 0.0 | 0 | `47f1cb20f48c4fb8b5b82ae64b74df17` |
| 53.4 | 1 | 1 | 0.0 | 0 | `334e94ec0d494a2080e6267e28802fc3` |
| 54.4 | 1 | 1 | 0.0 | 0 | `e0efaaf5d4fd4557b819f5af49ef5b3b` |
| 55.4 | 1 | 1 | 0.0 | 0 | `5adae0411d334c9ba85f95685f925194` |
| 56.4 | 1 | 1 | 0.0 | 0 | `8c06bcc205644873aaa46218cb01185c` |
| 57.4 | 0 | 1 | 0.0 | -1 | `66bb8567a0e849d6ad3c7685582e57d7` |
| 58.4 | 1 | 1 | 0.0 | 1 | `d36b1897c5104285b18d1fb7a2b942f7` |
| 59.4 | 1 | 1 | 0.0 | 0 | `9eb0c2b824b540e7989669259fe93cfd` |
| 60.0 | 1 | 1 | 0.0 | 0 | `0450d7004fb8490e90caa101e6a32539` |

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
| blarglike | 240 | 5 | 24 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 23 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=23.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — v10-2-95-quoted-restart-blarglike-60-seed67_r01_01_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 563717dd5cb6471fa1f9408f8209b605
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 047df02d0c754abeb798bbef859f3e7e
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b09891e7df824785b2a10385a90a8f6a
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: a1feae897ec64442b7a4c2770d3d0ba5
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 746b6a857bdd4cd98d459babc4dd7367
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b18ca93650b647719503aef77456829a
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: cdb4188f0c63477985c967b393e7c28b, e30875640f7f4e279b96bfce48b39ad0, a186eb1d05154364a670537688a6222d
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e95cf7ab7084803947061550c0737c3
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: 041718d9782a4922abdb2ef91e33f6d9
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.4s; refs: ada81b85e4ec4fbdbe60d6e343b814a2, d250bbece6364b2da89b9a1fb1bd7f00
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f6eb01ba23b44a28852260243a0a705a
- **1.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5a3ad5dcd92d4e5cab53f480bcc1ae8d
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a6a36b3703da4950a30704490d7ae511
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6977edd37142452da99a919565054692
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 5a955074bcf04c1bb5e3b7408b682bfb, 20d9af258195466e8b4d72768cb9905d
- **1.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:32; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.38; entities=[]; refs: 27d1f44016914a20b9923a53d2e9a1c6
- **1.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6b08d184e8f640bb80d1a450f18e3d5b
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.32, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.32; entities=[]; refs: ea52a5cc47394b98b51a71d3e7f0b616
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: bd972bef30024a3292a0f53992c7e6ea, c4ed5afa9e2b4da6ac00845ce80f94d4
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:38, identity=0.32, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:38"; player_identity_confidence=0.32; entities=[]; refs: 1f746f7962d04913a798df526fcbff36
- **2.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: df1325a022594369afef784577b85c3d
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.51, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.51; entities=[]; refs: 6fe3792a51854f85a1b07d035b2bda5b
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 13.0s; refs: 2269c3f9adac4bf487708b7e2b9f9506, 91957369f8944db68ae5b76ee804708e, df8fca035e2b4533a58410b502d950a1, +50 trace refs
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.51; entities=[]; refs: 420fe537682645a385c8c1e9b8524cf7
- **2.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: ce03d5755a3148c6995ea7af858f13ca
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:33, identity=0.51, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:33"; player_identity_confidence=0.51; entities=[]; refs: 37e1deb500144ad48676bc7e096b3bb1
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:83, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:83"; player_identity_confidence=0.53; entities=[]; refs: 28526c31038d45b6a84a89afb2176049
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:83, identity=0.53, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:83"; player_identity_confidence=0.53; entities=[]; refs: d19a11bef7114e78a046540e3a86e993
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.49, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.49; entities=[]; refs: 2053c82f955e4a02ac69c2f47fce2cef
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.49, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.49; entities=[]; refs: eb060805bfa94aecb59c54e267616b80
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.52, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.52; entities=[]; refs: 0826627db28443a1854db12b98c0d832
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.52; entities=[]; refs: f185f946388440eea1aed47849c5cc8f
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:75, identity=0.52, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:75"; player_identity_confidence=0.52; entities=[]; refs: 30a1ecd113ef43949d1697c122579ced
- **4.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:84; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a75a7984987142618a95011c02717e70
- **4.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:92; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2f6a5c933c5743d5924dd5b1f43b4500
- **4.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:96; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 63c7cdbe61c44fe4bd4934955bcbbadb
- **5.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:100; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 64df96e274cd4b3181f7439849cf1fdb
- **5.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:108; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 828192e2038849af8021d3abb064b7e4
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2c2987a9c7d046fe993253157fe89c18
- **5.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:116; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 930709cd7cf64f62a1731bcaa452542b
- **6.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:124; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 277efcbe3a304c759596e6f0aa7f149b
- **6.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:128; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a1c916180a0f4112a9c061b7727ed915
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7e40f8546ae845c3a28b97c32e49309f
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 63ba4eae0c274fe28d0190343ecdebda
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 513d1254625442c4960dd81308ac5c05
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4752c44301224f9290867b5803b01360
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9f338f417c0248aebb625571b5acd6c0
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6aae35d07b7c4a1c96e15b1dee39b2c0
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bd042e62921e439a90f8d3fd9394379a
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 71d02631d49f49ce8c08ce373c40da41
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 99910919a119435aab2806853f4e92e9
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a8fb5e49e5e14351b51205216ff30678
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9ef5f33782f24ba6bb2f81e3fcb00f5f
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 9353e89747b740b9b8e4a6e83caf4258
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f289e5c378ea4d08896f72dbc95f0556
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: dc17ff7183d248c396f12152e07f7899
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 17d08d3d8b7e45ea9f8cf6ff3a846fe6
- **10.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:208; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f1f13b505a6747d1be7695ceb249589e
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1a36415b02a1459bbdcb51e22483c0ad
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3542c48f67834fc697b89b28fff06ba5
- **11.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:224; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 484b3f530e81407b9fead9a8018be7a8
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: df566af414d0463095253c6ab094ccb9
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ec8013970fe648f1ab6d3732e1621c06
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b4be303d84a34e678e306c13e2992b41
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: de3aabb4bb374a8f805df9749d0d9972
- **12.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:244; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e59d5821bcf747faa6dca48abfaf6c8b
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7f7f6816ee0e4a20b053f408f0bded5c
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 00ff10a99de74752b1578cec6ab2204f
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a252339b573b4b549cb853c646db0052
- **13.20s | G2** Lifecycle active->failure; obs=gga-1:blarglike:264; state="failure"; refs: 89a280ba28a944b6b1b52ed6c282bdaa
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:264; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: afece536d17c46d6a7db2a06b70c9586
- **13.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: ad117acc12134b35b98038f503f41ca3
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 14.4s; refs: c60f22d832b649dcb187c6b324771fa3, 8c86590cba2c4b2887e52f8903ef397e, 1d6e39a5c61348428745267dcf3ef70d, +3 trace refs
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a51c423955c341fca178f2524c9ca292
- **14.40s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: 0275779fe0e541888416ae2faec83086
- **14.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:292; state="active"; refs: 7adeee32ebad48dfb7f37a543fcf8fe9
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:292; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 25.4s; refs: 165938c1f2474bfabae8a836da8b98f5, fb0a80602c034ef7b32a097f354119e6, 65092d3b8c3a4f9cb2e4451f979b5ce7, +51 trace refs
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 588b657b829e41ef8df4ac3a3b33aeff
- **14.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 20264d3b0f914542a0550dc2fc270948
- **14.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 390b9c99db384eecac74b8650b20ce55
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:669, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:669"; player_identity_confidence=0.31; entities=[]; refs: e3a7b44b6c424adcb2f693cedc212263
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:669, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:669"; player_identity_confidence=0.14; entities=[]; refs: dbaed9e9123149f4abc71b1d43799a4f
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:658, identity=0.36, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:658"; player_identity_confidence=0.36; entities=[]; refs: 568b4e44713043caacce9c346c31d4b4
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:658, identity=0.60, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:658"; player_identity_confidence=0.6; entities=[]; refs: 3efc823d830149d78ac84a289e6687cb
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:658, identity=0.82, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:658"; player_identity_confidence=0.82; entities=[]; refs: 04cd1b6dfa5b4353aacecbea0f3eb3dd
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:658, identity=0.81, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:658"; player_identity_confidence=0.81; entities=[]; refs: e4b842f008514b34906f500f22c4a9a7
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:658, identity=0.81, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:658"; player_identity_confidence=0.81; entities=[]; refs: 976d21232ea24730826e8b55543a7ef8
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c02d661fc2ea4c57b7130d8d18beab2d
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4c69f4794c314e7cb81cf2dec9bf83f2
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2d0eb90fff3e4b2cba88f258f4e4269f
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b04bf938ec7147e8bda7deac12188b9d
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 5930aa16705c4bdf9958db152b4d6c17
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: cc8aa56d00b646e89c4475afc32ac45d
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7a9bc84a00514ea29c7df82bcd1b0b42
- **18.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:364; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 05fd07255ab74420908245112969fd43
- **18.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:368; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 46fea0b610e042df937bd9ebb8993326
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c5dc994cd9164dbbaffe246d054cf85b
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3686ba1499674c84a94fa38741de8b34
- **19.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:392; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 2703c9b8fb7e4448b4d499b2f74906c0
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: a5ae4f2152634065a2413df0bf1567e7
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6faaa78a19174b64946a4a9022d19d72
- **20.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:404; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 81ee8d1870a046af9cfe112914b614fe
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e2b0b0eb41b747cb90d404a9e5d9cb02
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0af40886f7b248d181f5e25d6de71345
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: c5abd0fbc6704c5898e4b388d8b93493
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 293894a62ebd4a37ad415f478d65e410
- **21.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:428; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 24f26d9939c742499b3f7b1282f0e8c7
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 57e849a55e274cf488910c7e12d84c98
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: db1fd8aecd3c477695a5b4b0725fefc7
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 1493447e54554a21b5209341ae972310
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: e740c90c7dec4ceca48a26e7f274640d
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6ed48578b2154f00a83c3d43e5a9941c
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: f57999d474ea4613823bf807987ea245
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bd51f3c17e904420a59c6f7c7dd1e75c
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: bf9f8d7a82dd44579ae415afe2f5209f
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ca31075accae443093a7410d4d0d4ffd
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 8f4af9d4de4c4ab79d6bb5cb41866f5f
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 54659225a0d74bc286c86019718f88b2
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: fa11a5b011134853aec1e1d15f086f40
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 816cce340b0f4c98b74cf89d2bc419fe
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 0ea0845920db4ca2ab745841e7f600b7
- **25.60s | G2** Lifecycle active->failure; obs=gga-1:blarglike:512; state="failure"; refs: be0204373a3c47f69f80474dcb06e0ec
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 6644919a82f849f9949be16ba6290292
- **25.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: c20b6e577a544f19aa151f60e50aede7
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:516; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 26.8s; refs: 7f73a1b3a91940fdb9a7ec63bfade25c, 75e506f0edb94f498eab5d2a56d7ac3b, dcea53827f6a45fca201137915619bf1, +3 trace refs
- **26.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a16c2a6ee744b179654ec709db981ec
- **26.80s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:536; state="uncertain"; refs: 0148a2b69ad247d58644164e519f50b4
- **27.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:540; state="active"; refs: 191a1df752e84726bee72e692c0db317
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 37.6s; refs: 0baa78f9ccbf466d9d9176e687855a35, a2685808692c43ff8ed248f21335049d, 1914ef49848b4f6c8ced2b1011bd1d30, +50 trace refs
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 3f5fdc713c184f98af476b5ce5cab943
- **27.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c49a723dc26e42c09d7111949d8d1c11
- **27.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1d29cb8703f046a8937d6f825e75215d
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 526b27b988e84eedaea7851eb957ac5c
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1179, identity=0.33, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:1179"; player_identity_confidence=0.33; entities=[]; refs: 6856387fe62549dc9f899794bb037488
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1274, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:1274"; player_identity_confidence=0.0; entities=[]; refs: 1f8b022ac9aa42b5bdd3af1b8c1c846e
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1239, identity=0.82, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:1239"; player_identity_confidence=0.82; entities=[]; refs: f72b59b92cfc4161b5234f3f25d7bd39
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1239, identity=0.67, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:1239"; player_identity_confidence=0.67; entities=[]; refs: 5a21f13da2944060bda50752ee42d876
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1239, identity=0.67, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:1239"; player_identity_confidence=0.67; entities=[]; refs: cd52b35618804e0bbe9f0f8f019c44e0
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6b85ac405eb74d4aa585ebc315ffc0de
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7d604c22bbc7494dbc868eace2d310b4
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 7a37e87c868449e3b75506e19ab7f592
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4acce3c2232e483b98a7e640758b73b5
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: f1e51c351ff64c6f9e74bb11a234dadf
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: de3937ed903440729d058d63a7968784
- **31.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1415, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:620; player_track_id="cpu-provisional:gga-1:blarglike:1415"; player_identity_confidence=0.17; entities=[]; refs: 957a8a4de44f4fe79e198b007d346efc
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1428, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:1428"; player_identity_confidence=0.17; entities=[]; refs: c0aa98be3f42416ea86153b3eff8e7ce
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1438, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:1438"; player_identity_confidence=0.17; entities=[]; refs: 7f8f3552f27748c780f78c7bb185db76
- **31.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1447, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:632; player_track_id="cpu-provisional:gga-1:blarglike:1447"; player_identity_confidence=0.17; entities=[]; refs: b273c1d860244111b3bceab250d917a8
- **31.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:636; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: 86d8aeb2703546d69ca7d37932eac49f
- **32.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:640; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: 5deca03cfc54422f9a100effb7def282
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: 308fe4093c094d80892f9e670bc12875
- **32.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1485, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:652; player_track_id="cpu-provisional:gga-1:blarglike:1485"; player_identity_confidence=0.17; entities=[]; refs: 05abc988e149459393e3c89ad5b13b0e
- **32.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1498, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:656; player_track_id="cpu-provisional:gga-1:blarglike:1498"; player_identity_confidence=0.17; entities=[]; refs: 50facecc138c41a89167912481f4fd8f
- **33.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1506, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:660; player_track_id="cpu-provisional:gga-1:blarglike:1506"; player_identity_confidence=0.17; entities=[]; refs: 00c573acef314a71b4e4f6812043ddf2
- **33.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:664; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: 827af57f44e249fbb77817a73d20e51d
- **33.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:668; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: cbfbd17464514d85b999cc953ebf73e9
- **34.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1560, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:680; player_track_id="cpu-provisional:gga-1:blarglike:1560"; player_identity_confidence=0.17; entities=[]; refs: 4e7a909e5ee14baf966f649417c705b6
- **34.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1574, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:684; player_track_id="cpu-provisional:gga-1:blarglike:1574"; player_identity_confidence=0.17; entities=[]; refs: 27a8bc8bd89f4bc2907aedd64f1f4711
- **34.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1585, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:688; player_track_id="cpu-provisional:gga-1:blarglike:1585"; player_identity_confidence=0.17; entities=[]; refs: a620e55c6b994fddac9fefb748b383b9
- **34.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1598, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:692; player_track_id="cpu-provisional:gga-1:blarglike:1598"; player_identity_confidence=0.17; entities=[]; refs: 0efb66199dfd43e180c442f6a79513a7
- **34.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:696; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: c129fe1a09fe4bc6be4669038c0fc0a4
- **35.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:700; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: 5b189ec386f14ea7a3c0b2c37b145faf
- **35.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1633, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:712; player_track_id="cpu-provisional:gga-1:blarglike:1633"; player_identity_confidence=0.17; entities=[]; refs: 7e2f38e339ff4f76afb5584f5762c63b
- **35.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1642, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:716; player_track_id="cpu-provisional:gga-1:blarglike:1642"; player_identity_confidence=0.17; entities=[]; refs: 48d297af1476409daa3152d54608dd03
- **36.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1651, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:720; player_track_id="cpu-provisional:gga-1:blarglike:1651"; player_identity_confidence=0.17; entities=[]; refs: 0d8f017934744252bd83b10f8714decf
- **36.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:724; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: 7b036503d2de427cb5250214e41b41f0
- **36.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:728; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: 2f7d885a9bf9401fb79ab248ff7ce384
- **37.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1700, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:740; player_track_id="cpu-provisional:gga-1:blarglike:1700"; player_identity_confidence=0.17; entities=[]; refs: 7d342514c4534b649f3122746a9c76c1
- **37.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1708, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:744; player_track_id="cpu-provisional:gga-1:blarglike:1708"; player_identity_confidence=0.17; entities=[]; refs: 976ccd17d0634baba869ba410b59b283
- **37.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1306, identity=0.17, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:748; player_track_id="cpu-provisional:gga-1:blarglike:1306"; player_identity_confidence=0.17; entities=[]; refs: dc2ee353dc064c6fb44252d5ec3493b7
- **37.80s | G2** Lifecycle active->failure; obs=gga-1:blarglike:756; state="failure"; refs: 363a9206150c4a8ab3341d961f70f165
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: ea27deb6e0f74a4b9059931cb693885e
- **38.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 9b4692e70b4e42b8bd3e9dab71019b41
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 43.0s; refs: 913ef70181fb4a3d8db1953fbc668668, a061fb43091a4f8c90df3429a1bd2dcc, 16807e6c0e844ce58af639dad5a9d9f8, +23 trace refs
- **38.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b4a96988f12424b8a2267d7f0433a7b
- **39.00s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:780; state="uncertain"; refs: f9f141adb2274e9db5aa091a1cef3644
- **43.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:864; state="active"; refs: dd25882966dd443e9cce9ac6f050737e
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:864; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 2c164d5039be452a8912c1011a4aff98
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: b5ab9d55527b4de48dc8c2c024303bce
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 43.8s; refs: 7a9c93cb511944dfb1a7281773979ab1, c70bea1a8baa40cc91c7d2a60e2201c4
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 6541e9b83aec47ac949cf9d32f6b91d2
- **43.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 14795aa1e95e4f3f91b2761d1a4f3fd6
- **43.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a7fb4d6597284730ac2ca6c93525eaa0
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:880; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 47.6s; refs: 57733234a5794dbead62f52e06f79ec4, a94ab423fef0490189605499d0ce30e2, 5a4dfdf03ca14a5a8ff55cf51e32955e, +16 trace refs
- **44.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 40d28b9f71b34ab28011dde89b75d6c2
- **44.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1979, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:884; player_track_id="cpu-provisional:gga-1:blarglike:1979"; player_identity_confidence=0.0; entities=[]; refs: ef0436e855d64aab92e118718ac89fde
- **44.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1979, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:888; player_track_id="cpu-provisional:gga-1:blarglike:1979"; player_identity_confidence=0.0; entities=[]; refs: b575e2d9b8a44b4cacc74b9b1404d8ec
- **44.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:1979, identity=0.00, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:892; player_track_id="cpu-provisional:gga-1:blarglike:1979"; player_identity_confidence=0.0; entities=[]; refs: ddfb60279e12420ea0a1d622004eb6f8
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: ffb49ffc07d44b6e96f5c27ba3819ffc
- **45.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2065, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:900; player_track_id="cpu-provisional:gga-1:blarglike:2065"; player_identity_confidence=0.0; entities=[]; refs: e9e0857b35794d308197664728059417
- **45.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2068, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:904; player_track_id="cpu-provisional:gga-1:blarglike:2068"; player_identity_confidence=0.38; entities=[]; refs: 298085d8ada24b52b1700b7efd1b735a
- **45.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2068, identity=0.38, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:908; player_track_id="cpu-provisional:gga-1:blarglike:2068"; player_identity_confidence=0.38; entities=[]; refs: 43631593c2704975b02a6e2739fe8864
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 64331796c7ce4ecfaa6c7ff3f863a2bb
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 4f7691d7eac244b8bb27e08c76fe876b
- **46.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2068, identity=0.73, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:924; player_track_id="cpu-provisional:gga-1:blarglike:2068"; player_identity_confidence=0.73; entities=[]; refs: 43332642c42941b6b8a595f6bd2e84d1
- **46.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.73, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:928; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.73; entities=[]; refs: 5b31f55fabdd4545b33ec352cc7c2ef5
- **46.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2140, identity=0.73, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:932; player_track_id="cpu-provisional:gga-1:blarglike:2140"; player_identity_confidence=0.73; entities=[]; refs: ee2262e453294d3dac5c5d8317a4f5ad
- **46.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2149, identity=0.73, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:936; player_track_id="cpu-provisional:gga-1:blarglike:2149"; player_identity_confidence=0.73; entities=[]; refs: d5e9c1f01791476094802dcf334e632b
- **47.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.73, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:940; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.73; entities=[]; refs: 6dc71a84fd6146aa821065acf0e323a0
- **47.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.73, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:944; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.73; entities=[]; refs: 7cf68d8ec5cf46cdb5d026ddcfb9dc47
- **47.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:948; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 65d6cdf2fb564908be06a414b306233e
- **47.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:952; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 71cb9d7c0b73425eb0052c0455297404
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:956; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 6756af84579b4776b2147f85592b5e06
- **47.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2199, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:956; player_track_id="cpu-provisional:gga-1:blarglike:2199"; player_identity_confidence=0.46; entities=[]; refs: ad9903a3f1aa4a8b8e72434bb3311a26
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 456fca5a90ff41dd852e269021e3b27b
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:964; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 42 times through 56.6s; refs: 97d12f1b9dea4aafa95c169fdd9b7ffc, 6afe223f904f4e869197035675d6e767, 3211f080a5074b84a524968d9dd64252, +39 trace refs
- **48.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2208, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:964; player_track_id="cpu-provisional:gga-1:blarglike:2208"; player_identity_confidence=0.46; entities=[]; refs: 5baccd3101e24d1f926f91e4e0f947b8
- **48.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a3a2747237d74067bb078e2a0b740efc
- **48.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:968; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: c4a07f72d926471faef5572c9f0d8b54
- **48.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:972; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: eb56b14b818a4b6cbce5b89fdb9dabfd
- **49.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2248, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:984; player_track_id="cpu-provisional:gga-1:blarglike:2248"; player_identity_confidence=0.46; entities=[]; refs: 2ecb0c987737495480dad9483a586aeb
- **49.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2257, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:988; player_track_id="cpu-provisional:gga-1:blarglike:2257"; player_identity_confidence=0.46; entities=[]; refs: a1be854c7bba4fd4a310ee598b085d4e
- **49.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2269, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:992; player_track_id="cpu-provisional:gga-1:blarglike:2269"; player_identity_confidence=0.46; entities=[]; refs: d8579e0076fe4cd29993bd5bc8cd8fa2
- **49.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2277, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:996; player_track_id="cpu-provisional:gga-1:blarglike:2277"; player_identity_confidence=0.46; entities=[]; refs: d4a9b431535a41d29d545d012eb1d777
- **50.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1000; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 3a89647c360a4a67a42b29286607aef2
- **50.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1004; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: e78240e654fb406f96ddec48ac428e1f
- **50.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2320, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1016; player_track_id="cpu-provisional:gga-1:blarglike:2320"; player_identity_confidence=0.46; entities=[]; refs: e42368a089b142a4a0b6c6601d4f01d1
- **51.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2333, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1020; player_track_id="cpu-provisional:gga-1:blarglike:2333"; player_identity_confidence=0.46; entities=[]; refs: 2c8017cdf1004b8399edb8a526acbbf2
- **51.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2347, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1024; player_track_id="cpu-provisional:gga-1:blarglike:2347"; player_identity_confidence=0.46; entities=[]; refs: 0e730926964d4ba88de435a9cb9d2420
- **51.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1028; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 90666d9a47074f999412598710505e88
- **51.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1032; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 15d9f598b4e04a10aee5090abf48dfa7
- **51.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1036; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 4925c1e10193401f9f97908674c06661
- **52.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1040; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: c7c17e5a8b764652b422a7a5fa7030d7
- **52.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2387, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1044; player_track_id="cpu-provisional:gga-1:blarglike:2387"; player_identity_confidence=0.46; entities=[]; refs: 6931550d29314a709636c48bea5874b9
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2396, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:2396"; player_identity_confidence=0.46; entities=[]; refs: 1cb1614685194d25bd8a4cfbaedd554a
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2405, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:2405"; player_identity_confidence=0.46; entities=[]; refs: 3a1b19a96a2741e9af123b0ec77449d5
- **52.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2414, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1056; player_track_id="cpu-provisional:gga-1:blarglike:2414"; player_identity_confidence=0.46; entities=[]; refs: ef0a993835134d299d3811bb0341621e
- **53.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1060; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 5b98744157084558adc078d2ea279309
- **53.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1064; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 51654e4e3a1d4416b655afb4e533f79b
- **53.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1072; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 3a62918eeea44fe4830cb481a50a0947
- **53.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2463, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1076; player_track_id="cpu-provisional:gga-1:blarglike:2463"; player_identity_confidence=0.46; entities=[]; refs: 44256838d94c4f78b870a492dea9fe94
- **54.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2474, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1080; player_track_id="cpu-provisional:gga-1:blarglike:2474"; player_identity_confidence=0.46; entities=[]; refs: 7d8bcb3ad1154b58b0da1e8810c78997
- **54.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2482, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1084; player_track_id="cpu-provisional:gga-1:blarglike:2482"; player_identity_confidence=0.46; entities=[]; refs: 513b36b74f2244c1a20cc1bf2e13a3a8
- **54.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1088; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 94d0498f9870430ba9b5c96800b7498f
- **54.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1092; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 26e31977373344beb35b5379f1c37398
- **55.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1104; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: cd7c36ac008e481c86495a3ff2a90713
- **55.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1108; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: e65992dc13e14712a2bee8c4b2e71c56
- **55.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1116; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: f1c55b0288de4a3db82c4c83bc493fc7
- **56.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1120; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 5aa663ce121d4165ad34b73b26ceedc1
- **56.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1124; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: df6574fbb2c0496eb6f1d9a9e055e62e
- **56.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2131, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1128; player_track_id="cpu-provisional:gga-1:blarglike:2131"; player_identity_confidence=0.46; entities=[]; refs: 9afc0a8f46954e78b86178bc506df111
- **56.80s | G2** Lifecycle active->failure; obs=gga-1:blarglike:1136; state="failure"; refs: 380a730a18d7423680e9e69d4113a200
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1136; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: dcc060ec14524511b4593dfe54dfed2f
- **57.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 08a380cb632042fc8a1f248696226e60
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1140; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 58.0s; refs: e12e06b315154ac59966e791b8578f38, 04bfceb39ec4489cbc453d1a2f68dfcb, 9b7f8a76f2e64463b202e956d447c03f, +3 trace refs
- **57.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d48e418993541b4ad92d3d4b9b509d9
- **58.00s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:1160; state="uncertain"; refs: 00945f85b8224cc1b4c680623d131f01
- **58.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1164; state="active"; refs: 24b3b63357514a0fada0259dedb0f5e0
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1164; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 59.8s; refs: 4f35460289f742af8caab93a1fa74a72, 49268919d01142ca9effaedbe1d37546, ecb18bcbb78f438c919678906bde2afc, +6 trace refs
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=24 (+7 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=24; refs: 29e6ef5e679d4d6ca1cf7bea9a5fd0e1
- **58.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d05f02a3366d4a2fbccea5daf4d62c11
- **58.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3d38947c382c4f3db15c905a55989569
- **58.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2688, identity=0.31, position=unknown, entities=7 (+24 provisional); obs=gga-1:blarglike:1168; player_track_id="cpu-provisional:gga-1:blarglike:2688"; player_identity_confidence=0.31; entities=[]; refs: 5f05cc43a87c48059b4a18e0c985c212
- **58.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2688, identity=0.14, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1172; player_track_id="cpu-provisional:gga-1:blarglike:2688"; player_identity_confidence=0.14; entities=[]; refs: 72af22ac49c2454da882a69f528490f6
- **58.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2669, identity=0.38, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1176; player_track_id="cpu-provisional:gga-1:blarglike:2669"; player_identity_confidence=0.38; entities=[]; refs: 6fbc05e319654a33ac55cee7386c0691
- **59.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2643, identity=0.46, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1180; player_track_id="cpu-provisional:gga-1:blarglike:2643"; player_identity_confidence=0.46; entities=[]; refs: c32ccda02a934b4a9cacbef1f9e5a132
- **59.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2724, identity=0.47, position=unknown, entities=24 (+24 provisional); obs=gga-1:blarglike:1184; player_track_id="cpu-provisional:gga-1:blarglike:2724"; player_identity_confidence=0.47; entities=[]; refs: 39817c35b9644126b8c743f9dc42251a
- **59.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2724, identity=0.46, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1188; player_track_id="cpu-provisional:gga-1:blarglike:2724"; player_identity_confidence=0.46; entities=[]; refs: 03394eb5f8de4703807be70e8f020126
- **59.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2724, identity=0.46, position=unknown, entities=25 (+24 provisional); obs=gga-1:blarglike:1192; player_track_id="cpu-provisional:gga-1:blarglike:2724"; player_identity_confidence=0.46; entities=[]; refs: ed1f74ec59e94e579c00cdb23f206647
- **78.59s | G4** Inputs released during interruption; refs: 0fc9aeafd9544429804629d82f9bfead

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `30.362s`; investigation duration this resume: `248.167s`; cumulative investigation duration: `248.168s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1371.757s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| blarglike:long_inter_dispatch_gap | incomplete | incomplete | 93.533 | 200.0 |  |
| UNASSIGNED-R05 | incomplete | incomplete | 97.46 | 200.0 |  |
| UNASSIGNED-R12 | incomplete | incomplete | 57.175 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


