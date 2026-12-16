# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: FAIL
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Benchmark configuration does not match the declared profile or its duration is invalid.
Value: `{"count": 1, "samples": [{"actual": "Lumine2-EN", "expected": "gpt-6-luna", "field": "model"}]}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "20261216_1619_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07481151746336606, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.07481151746336606, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.76-lumine2-cpu-verified-recovery"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 67571, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 6, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 20, "inference_events": {"count": 20, "samples": [{"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 1.7419311050034594, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004967009997926652, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_sep|> W<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 13, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 4.8, "execution_history_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "http_request_latency_s": 1.1988917730050161, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004808082012459636, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 22, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "lumine_server_confirmed_observation_indices": {"count": 10, "samples": [14, 15, 16, 17, 18]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:96", "observation_index": 23, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "request_observation_indices": {"count": 1, "samples": [23]}, "server_confirmed_execution_indices": {"count": 9, "samples": [14, 15, 16, 17, 18]}, "server_confirmed_observation_indices": {"count": 10, "samples": [14, 15, 16, 17, 18]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 6.2, "execution_history_indices": {"count": 7, "samples": [13, 24, 25, 26, 27]}, "http_request_latency_s": 1.0267485590011347, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005085791985038668, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 29, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 7, "samples": [13, 24, 25, 26, 27]}, "lumine_server_confirmed_observation_indices": {"count": 8, "samples": [13, 24, 25, 26, 27]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:124", "observation_index": 30, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 7, "samples": [13, 24, 25, 26, 27]}, "request_observation_indices": {"count": 1, "samples": [30]}, "server_confirmed_execution_indices": {"count": 7, "samples": [13, 24, 25, 26, 27]}, "server_confirmed_observation_indices": {"count": 8, "samples": [13, 24, 25, 26, 27]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 7.4, "execution_history_indices": {"count": 6, "samples": [23, 31, 32, 33, 34]}, "http_request_latency_s": 0.930017198988935, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004363349988125265, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 35, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 6, "samples": [23, 31, 32, 33, 34]}, "lumine_server_confirmed_observation_indices": {"count": 7, "samples": [23, 31, 32, 33, 34]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:148", "observation_index": 36, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 6, "samples": [23, 31, 32, 33, 34]}, "request_observation_indices": {"count": 1, "samples": [36]}, "server_confirmed_execution_indices": {"count": 6, "samples": [23, 31, 32, 33, 34]}, "server_confirmed_observation_indices": {"count": 7, "samples": [23, 31, 32, 33, 34]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 8.4, "execution_history_indices": {"count": 5, "samples": [30, 37, 38, 39, 40]}, "http_request_latency_s": 0.820298159000231, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004179245996056125, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 40, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [30, 37, 38, 39, 40]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [30, 37, 38, 39, 40]}, "lumine_server_episode_id": "gga-1:asteroid_capitalist", "observation_id": "gga-1:asteroid_capitalist:168", "observation_index": 41, "raw_output": "<|action_start|>0 0 0<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_sep|> LB<|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [30, 37, 38, 39, 40]}, "request_observation_indices": {"count": 1, "samples": [41]}, "server_confirmed_execution_indices": {"count": 5, "samples": [30, 37, 38, 39, 40]}, "server_confirmed_observation_indices": {"count": 6, "samples": [30, 37, 38, 39, 40]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 19, "owner_transitions": {"count": 64, "samples": [{"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:1196", "reason": "continuous_cpu_gameplay", "to": "cpu-proposer"}, {"from": "cpu-proposer", "observation_id": "gga-1:asteroid_capitalist:1196", "reason": "continuous_cpu_proposal", "to": "cpu-arbitration"}, {"from": "cpu-arbitration", "observation_id": "gga-1:asteroid_capitalist:1200", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:1200", "reason": "continuous_cpu_gameplay", "to": "cpu-proposer"}, {"from": "cpu-proposer", "observation_id": "gga-1:asteroid_capitalist:1200", "reason": "continuous_cpu_proposal", "to": "cpu-arbitration"}]}, "tokens": null}, "bytes_written": 14263850, "dropped": 0, "dropped_essential": 0, "events": 13630, "finalized": true, "flush_complete": true, "flush_duration_s": 0.010821011004736647, "instrumentation_overhead_s": 0.5596261638274882, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1221, "saturation": 0, "serialization_s": 0.2539544318569824, "total_instrumentation_overhead_s": 0.5596261638274882, "trace_bytes": 14263850, "trace_writer": {"bytes_written": 14263850, "dropped": 0, "dropped_essential": 0, "events": 13630, "flush_complete": true, "flush_duration_s": 0.010821011004736647, "instrumentation_overhead_s": 0.5596261638274882, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1221, "saturation": 0, "serialization_s": 0.2539544318569824, "total_instrumentation_overhead_s": 0.5596261638274882, "trace_bytes": 14263850, "write_errors": 0, "writer_busy_s": 0.8726260984258261, "writer_terminated": true, "written": 13630}, "write_errors": 0, "writer_busy_s": 0.8726260984258261, "writer_terminated": true, "written": 13630}, {"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 112, "inference_events": {"count": 112, "samples": [{"elapsed_gameplay_s": 1.2, "execution_history_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.8214589459821582, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.014158233010675758, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:24", "observation_index": 5, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [5]}, "server_confirmed_execution_indices": {"count": 5, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 3, "samples": [6, 7, 8]}, "http_request_latency_s": 0.48705161598627456, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0038383009959943593, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:40", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 3, "samples": [6, 7, 8]}, "server_confirmed_observation_indices": {"count": 4, "samples": [6, 7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [5, 10]}, "http_request_latency_s": 0.37585408601444215, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004952897987095639, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:48", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [5, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [5, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [5, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.38206499099032953, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004716846015071496, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [11, 14]}, "http_request_latency_s": 0.38945784099632874, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005366052006138489, "image_source": "observation.image", "image_width": 1152, "lumine_server_acknowledged_execution_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_episode_id": "gga-1:blarglike", "observation_id": "gga-1:blarglike:64", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [11, 14]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 112, "owner_transitions": {"count": 64, "samples": [{"from": "lumine2", "observation_id": "gga-1:blarglike:5724", "reason": "continuous_cpu_gameplay", "to": "cpu-proposer"}, {"from": "cpu-proposer", "observation_id": "gga-1:blarglike:5724", "reason": "continuous_cpu_proposal", "to": "cpu-arbitration"}, {"from": "cpu-arbitration", "observation_id": "gga-1:blarglike:5728", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:5728", "reason": "continuous_cpu_gameplay", "to": "cpu-proposer"}, {"from": "cpu-proposer", "observation_id": "gga-1:blarglike:5728", "reason": "continuous_cpu_proposal", "to": "cpu-arbitration"}]}, "tokens": null}, "bytes_written": 16046473, "dropped": 0, "dropped_essential": 0, "events": 17509, "finalized": true, "flush_complete": true, "flush_duration_s": 0.008304094022605568, "instrumentation_overhead_s": 0.9157583937922027, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1395, "saturation": 0, "serialization_s": 0.2637616481515579, "total_instrumentation_overhead_s": 0.9157583937922027, "trace_bytes": 16046473, "trace_writer": {"bytes_written": 16046473, "dropped": 0, "dropped_essential": 0, "events": 17509, "flush_complete": true, "flush_duration_s": 0.008304094022605568, "instrumentation_overhead_s": 0.9157583937922027, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1395, "saturation": 0, "serialization_s": 0.2637616481515579, "total_instrumentation_overhead_s": 0.9157583937922027, "trace_bytes": 16046473, "write_errors": 0, "writer_busy_s": 0.9819445346074644, "writer_terminated": true, "written": 17509}, "write_errors": 0, "writer_busy_s": 0.9819445346074644, "writer_terminated": true, "written": 17509}, {"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 276, "inference_events": {"count": 276, "samples": [{"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 15, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 2.214140594995115, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010081101005198434, "image_source": "observation.image", "image_width": 1280, "lumine_server_acknowledged_execution_indices": {"count": 15, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 15, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 16, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:cavebots", "observation_id": "gga-1:cavebots:64", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 15, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 15, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 16, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 5.6, "execution_history_indices": {"count": 10, "samples": [16, 17, 18, 19, 20]}, "http_request_latency_s": 1.4696407980227377, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007070177001878619, "image_source": "observation.image", "image_width": 1280, "lumine_server_acknowledged_execution_indices": {"count": 25, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 10, "samples": [16, 17, 18, 19, 20]}, "lumine_server_confirmed_observation_indices": {"count": 11, "samples": [16, 17, 18, 19, 20]}, "lumine_server_episode_id": "gga-1:cavebots", "observation_id": "gga-1:cavebots:112", "observation_index": 26, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 10, "samples": [16, 17, 18, 19, 20]}, "request_observation_indices": {"count": 1, "samples": [26]}, "server_confirmed_execution_indices": {"count": 10, "samples": [16, 17, 18, 19, 20]}, "server_confirmed_observation_indices": {"count": 11, "samples": [16, 17, 18, 19, 20]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.2, "execution_history_indices": {"count": 8, "samples": [15, 27, 28, 29, 30]}, "http_request_latency_s": 1.2927940750087146, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0072840079956222326, "image_source": "observation.image", "image_width": 1280, "lumine_server_acknowledged_execution_indices": {"count": 33, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 8, "samples": [15, 27, 28, 29, 30]}, "lumine_server_confirmed_observation_indices": {"count": 9, "samples": [15, 27, 28, 29, 30]}, "lumine_server_episode_id": "gga-1:cavebots", "observation_id": "gga-1:cavebots:144", "observation_index": 34, "raw_output": "<|action_start|>-5 -25 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 8, "samples": [15, 27, 28, 29, 30]}, "request_observation_indices": {"count": 1, "samples": [34]}, "server_confirmed_execution_indices": {"count": 8, "samples": [15, 27, 28, 29, 30]}, "server_confirmed_observation_indices": {"count": 9, "samples": [15, 27, 28, 29, 30]}, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 8.6, "execution_history_indices": {"count": 7, "samples": [26, 35, 36, 37, 38]}, "http_request_latency_s": 1.1918371219944675, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0070057460106909275, "image_source": "observation.image", "image_width": 1280, "lumine_server_acknowledged_execution_indices": {"count": 40, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 7, "samples": [26, 35, 36, 37, 38]}, "lumine_server_confirmed_observation_indices": {"count": 8, "samples": [26, 35, 36, 37, 38]}, "lumine_server_episode_id": "gga-1:cavebots", "observation_id": "gga-1:cavebots:172", "observation_index": 41, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 7, "samples": [26, 35, 36, 37, 38]}, "request_observation_indices": {"count": 1, "samples": [41]}, "server_confirmed_execution_indices": {"count": 7, "samples": [26, 35, 36, 37, 38]}, "server_confirmed_observation_indices": {"count": 8, "samples": [26, 35, 36, 37, 38]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 10.0, "execution_history_indices": {"count": 7, "samples": [34, 42, 43, 44, 45]}, "http_request_latency_s": 1.1572132770088501, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006239295995328575, "image_source": "observation.image", "image_width": 1280, "lumine_server_acknowledged_execution_indices": {"count": 47, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 7, "samples": [34, 42, 43, 44, 45]}, "lumine_server_confirmed_observation_indices": {"count": 8, "samples": [34, 42, 43, 44, 45]}, "lumine_server_episode_id": "gga-1:cavebots", "observation_id": "gga-1:cavebots:200", "observation_index": 48, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 7, "samples": [34, 42, 43, 44, 45]}, "request_observation_indices": {"count": 1, "samples": [48]}, "server_confirmed_execution_indices": {"count": 7, "samples": [34, 42, 43, 44, 45]}, "server_confirmed_observation_indices": {"count": 8, "samples": [34, 42, 43, 44, 45]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 276, "owner_transitions": {"count": 64, "samples": [{"from": "cpu-arbitration", "observation_id": "gga-1:cavebots:5872", "reason": "continuous_active_selection", "to": "cpu-proposer"}, {"from": "cpu-proposer", "observation_id": "gga-1:cavebots:5872", "reason": "continuous_cpu_proposal", "to": "cpu-arbitration"}, {"from": "cpu-arbitration", "observation_id": "gga-1:cavebots:5876", "reason": "continuous_active_selection", "to": "cpu-proposer"}, {"from": "cpu-proposer", "observation_id": "gga-1:cavebots:5876", "reason": "continuous_cpu_proposal", "to": "cpu-arbitration"}, {"from": "cpu-arbitration", "observation_id": "gga-1:cavebots:5880", "reason": "continuous_active_selection", "to": "cpu-proposer"}]}, "tokens": null}, "bytes_written": 19688049, "dropped": 0, "dropped_essential": 0, "events": 20988, "finalized": true, "flush_complete": true, "flush_duration_s": 0.011122993018943816, "instrumentation_overhead_s": 1.0114911432901863, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1435, "saturation": 0, "serialization_s": 0.33571341971401125, "total_instrumentation_overhead_s": 1.0114911432901863, "trace_bytes": 19688049, "trace_writer": {"bytes_written": 19688049, "dropped": 0, "dropped_essential": 0, "events": 20988, "flush_complete": true, "flush_duration_s": 0.011122993018943816, "instrumentation_overhead_s": 1.0114911432901863, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1435, "saturation": 0, "serialization_s": 0.33571341971401125, "total_instrumentation_overhead_s": 1.0114911432901863, "trace_bytes": 19688049, "write_errors": 0, "writer_busy_s": 1.3015220188826788, "writer_terminated": true, "written": 20988}, "write_errors": 0, "writer_busy_s": 1.3015220188826788, "writer_terminated": true, "written": 20988}, {"agent_metrics": {"cpu_inactivity_recoveries": 0, "cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 569, "inference_events": {"count": 569, "samples": [{"elapsed_gameplay_s": 1.4, "execution_history_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "http_request_latency_s": 0.5680134299909696, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 8.38498817756772e-06, "image_source": "observation.image", "image_width": 640, "lumine_server_acknowledged_execution_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_observation_indices": {"count": 7, "samples": [0, 1, 2, 3, 4]}, "lumine_server_episode_id": "gga-1:off_line", "observation_id": "gga-1:off_line:28", "observation_index": 6, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "request_observation_indices": {"count": 1, "samples": [6]}, "server_confirmed_execution_indices": {"count": 6, "samples": [0, 1, 2, 3, 4]}, "server_confirmed_observation_indices": {"count": 7, "samples": [0, 1, 2, 3, 4]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "execution_history_indices": {"count": 2, "samples": [7, 8]}, "http_request_latency_s": 0.2195772920094896, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.263995939865708e-06, "image_source": "observation.image", "image_width": 640, "lumine_server_acknowledged_execution_indices": {"count": 8, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [7, 8]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [7, 8, 9]}, "lumine_server_episode_id": "gga-1:off_line", "observation_id": "gga-1:off_line:40", "observation_index": 9, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [7, 8]}, "request_observation_indices": {"count": 1, "samples": [9]}, "server_confirmed_execution_indices": {"count": 2, "samples": [7, 8]}, "server_confirmed_observation_indices": {"count": 3, "samples": [7, 8, 9]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "execution_history_indices": {"count": 2, "samples": [6, 10]}, "http_request_latency_s": 0.22281252199900337, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.254013326019049e-06, "image_source": "observation.image", "image_width": 640, "lumine_server_acknowledged_execution_indices": {"count": 10, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [6, 10]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [6, 10, 11]}, "lumine_server_episode_id": "gga-1:off_line", "observation_id": "gga-1:off_line:48", "observation_index": 11, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [6, 10]}, "request_observation_indices": {"count": 1, "samples": [11]}, "server_confirmed_execution_indices": {"count": 2, "samples": [6, 10]}, "server_confirmed_observation_indices": {"count": 3, "samples": [6, 10, 11]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "execution_history_indices": {"count": 2, "samples": [9, 12]}, "http_request_latency_s": 0.2254381790116895, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.413997082039714e-06, "image_source": "observation.image", "image_width": 640, "lumine_server_acknowledged_execution_indices": {"count": 12, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "lumine_server_episode_id": "gga-1:off_line", "observation_id": "gga-1:off_line:56", "observation_index": 13, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [9, 12]}, "request_observation_indices": {"count": 1, "samples": [13]}, "server_confirmed_execution_indices": {"count": 2, "samples": [9, 12]}, "server_confirmed_observation_indices": {"count": 3, "samples": [9, 12, 13]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.2, "execution_history_indices": {"count": 2, "samples": [11, 14]}, "http_request_latency_s": 0.22749048098921776, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.732007022947073e-06, "image_source": "observation.image", "image_width": 640, "lumine_server_acknowledged_execution_indices": {"count": 14, "samples": [0, 1, 2, 3, 4]}, "lumine_server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "lumine_server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "lumine_server_episode_id": "gga-1:off_line", "observation_id": "gga-1:off_line:64", "observation_index": 15, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "request_execution_indices": {"count": 2, "samples": [11, 14]}, "request_observation_indices": {"count": 1, "samples": [15]}, "server_confirmed_execution_indices": {"count": 2, "samples": [11, 14]}, "server_confirmed_observation_indices": {"count": 3, "samples": [11, 14, 15]}, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 569, "owner_transitions": {"count": 64, "samples": [{"from": "cpu-selection", "observation_id": "gga-1:off_line:368", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:392", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:off_line:548", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:572", "reason": "continuous_active_selection", "to": "cpu-selection"}, {"from": "cpu-selection", "observation_id": "gga-1:off_line:728", "reason": "lifecycle_title", "to": "cpu-lifecycle"}]}, "tokens": null}, "bytes_written": 15055686, "dropped": 0, "dropped_essential": 0, "events": 14244, "finalized": true, "flush_complete": true, "flush_duration_s": 0.008741346973692998, "instrumentation_overhead_s": 0.5763174105377402, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1501, "saturation": 0, "serialization_s": 0.2206687237485312, "total_instrumentation_overhead_s": 0.5763174105377402, "trace_bytes": 15055686, "trace_writer": {"bytes_written": 15055686, "dropped": 0, "dropped_essential": 0, "events": 14244, "flush_complete": true, "flush_duration_s": 0.008741346973692998, "instrumentation_overhead_s": 0.5763174105377402, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1501, "saturation": 0, "serialization_s": 0.2206687237485312, "total_instrumentation_overhead_s": 0.5763174105377402, "trace_bytes": 15055686, "write_errors": 0, "writer_busy_s": 1.010885672090808, "writer_terminated": true, "written": 14244}, "write_errors": 0, "writer_busy_s": 1.010885672090808, "writer_terminated": true, "written": 14244}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5945, "mean_s": 0.053887, "p95_s": 0.0718, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5919, "mean_s": 0.01138045339277048, "p95_s": 0.02999741499661468, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5945, "mean_s": 0.077375, "p95_s": 0.101, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 20, "trace_errors": 20}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e250f6419066432a9f52b94e951217a8` at `297.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b985812820bc4457acc47a648a51b6e9` at `18.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `db88d844ff3e470b94da2b1fc5a9d897` at `37.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `caab1d09e77b4673b583b2db00f2a1de` at `53.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fef95c300ecb4b8796a814830233bd91` at `72.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `93db532d375443f4b84d6186669c7138` at `78.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `01a9f0792b1142f0872e0f1672680e08` at `89.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5df48d3cfcfa47869f9c79b41d430cff` at `106.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cc678de15bb14869b685536e8c6fda84` at `125.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f607ac94643c4b8dbca24868228d3c58` at `141.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c3931069cfdf48c489bd811206941ce4` at `156.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4876a94c4324458abaca6fbdcddeabef` at `174.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 975, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 977, "valid_empty_actions": 760}`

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

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 32, "samples": [{"duration_s": 226.2, "end_s": 295.6, "first_observation_id": "gga-1:asteroid_capitalist:1388", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:5908", "lifecycle_owned": false, "preceding_execution_id": "982498ce8bdd4f4f9b7077d8f0608df2", "start_s": 69.4}, {"duration_s": 8.8, "end_s": 9.6, "first_observation_id": "gga-1:off_line:16", "game_id": "off_line", "last_observation_id": "gga-1:off_line:188", "lifecycle_owned": true, "preceding_execution_id": "a925628ef2854fc086fd501fa0c602d1", "start_s": 0.8}, {"duration_s": 8.8, "end_s": 18.6, "first_observation_id": "gga-1:off_line:196", "game_id": "off_line", "last_observation_id": "gga-1:off_line:368", "lifecycle_owned": true, "preceding_execution_id": "e91ad8fbfda0499c86160aea47bf51c9", "start_s": 9.8}, {"duration_s": 8.8, "end_s": 27.6, "first_observation_id": "gga-1:off_line:376", "game_id": "off_line", "last_observation_id": "gga-1:off_line:548", "lifecycle_owned": true, "preceding_execution_id": "6a6c3485ba914269965a24dc2fec8719", "start_s": 18.8}, {"duration_s": 8.8, "end_s": 36.6, "first_observation_id": "gga-1:off_line:556", "game_id": "off_line", "last_observation_id": "gga-1:off_line:728", "lifecycle_owned": true, "preceding_execution_id": "06c4d50fc8514c739bb7748cc47cd3f5", "start_s": 27.8}]}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `91d64d5e8ae24c48a147b30c7ca4e620` at `69.4s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `81d1f9f3841d4b2ab1c36d9b7acf9313` at `0.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `b5a79c41f4474a7a800eb010a3f9a668` at `9.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `9064095f1fd44fb288acf1cf740206fc` at `18.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `69e56108519f43b9bde5420101f0e489` at `27.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `9509d22ce5574761a72ff968e3f11dd0` at `36.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `6bf06478b3d348478ab51cc6001dbe02` at `45.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `289a42b3f3824cf99d377158afa4bc77` at `54.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `c0a86c9538f04fcc8cfc0a11891e0b81` at `63.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `de109dd725694d24b7fe13363eb736d8` at `72.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `a6cb432cbd7d489495ca375e8f920791` at `81.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `73798a2f3cfe4f00a07f3c5513a1eb13` at `90.8s`.

### R-10 — Lifecycle ownership: FAIL
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: Prolonged gaps with valid action proposals.
Value: `{"count": 31, "samples": [{"duration_s": 8.8, "end_s": 9.6, "first_observation_id": "gga-1:off_line:16", "game_id": "off_line", "last_observation_id": "gga-1:off_line:188", "lifecycle_owned": true, "preceding_execution_id": "a925628ef2854fc086fd501fa0c602d1", "start_s": 0.8}, {"duration_s": 8.8, "end_s": 18.6, "first_observation_id": "gga-1:off_line:196", "game_id": "off_line", "last_observation_id": "gga-1:off_line:368", "lifecycle_owned": true, "preceding_execution_id": "e91ad8fbfda0499c86160aea47bf51c9", "start_s": 9.8}, {"duration_s": 8.8, "end_s": 27.6, "first_observation_id": "gga-1:off_line:376", "game_id": "off_line", "last_observation_id": "gga-1:off_line:548", "lifecycle_owned": true, "preceding_execution_id": "6a6c3485ba914269965a24dc2fec8719", "start_s": 18.8}, {"duration_s": 8.8, "end_s": 36.6, "first_observation_id": "gga-1:off_line:556", "game_id": "off_line", "last_observation_id": "gga-1:off_line:728", "lifecycle_owned": true, "preceding_execution_id": "06c4d50fc8514c739bb7748cc47cd3f5", "start_s": 27.8}, {"duration_s": 8.8, "end_s": 45.6, "first_observation_id": "gga-1:off_line:736", "game_id": "off_line", "last_observation_id": "gga-1:off_line:908", "lifecycle_owned": true, "preceding_execution_id": "1dcaa7fe060c4c9cbc42b4771ae2e048", "start_s": 36.8}]}`
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `81d1f9f3841d4b2ab1c36d9b7acf9313` at `0.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `b5a79c41f4474a7a800eb010a3f9a668` at `9.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `9064095f1fd44fb288acf1cf740206fc` at `18.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `69e56108519f43b9bde5420101f0e489` at `27.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `9509d22ce5574761a72ff968e3f11dd0` at `36.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `6bf06478b3d348478ab51cc6001dbe02` at `45.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `289a42b3f3824cf99d377158afa4bc77` at `54.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `c0a86c9538f04fcc8cfc0a11891e0b81` at `63.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `de109dd725694d24b7fe13363eb736d8` at `72.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `a6cb432cbd7d489495ca375e8f920791` at `81.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `73798a2f3cfe4f00a07f3c5513a1eb13` at `90.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `2ca70569daf84ee5a982ae716ce01519` at `99.8s`.

### R-11 — Lifecycle telemetry completeness: WARNING
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1474, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 1448, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 1498, "lifecycle_samples": 1498, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 1499, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 5, "samples": [{"effective_actions": 2916, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 1463}, {"effective_actions": 2870, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 1427}, {"completed_actions": 1445, "game": "blarglike", "issue": "completed action feedback exceeds selected non-skip decisions", "selected_action_decisions": 1427}, {"effective_actions": 771, "game": "cavebots", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 757}, {"effective_actions": 2997, "game": "off_line", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 1499}]}, "asteroid_capitalist": {"completed_actions": 1463, "completed_programs": 11, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1474, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 312, "effective_actions": 2916, "physical_inputs": 454, "selected_action_decisions": 1463, "selected_decisions": 1474}, "blarglike": {"completed_actions": 1445, "completed_programs": 21, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1448, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 1009, "effective_actions": 2870, "physical_inputs": 1041, "selected_action_decisions": 1427, "selected_decisions": 1448}, "cavebots": {"completed_actions": 756, "completed_programs": 741, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": 1498, "dispatched_actions": 741, "effective_actions": 771, "physical_inputs": 741, "selected_action_decisions": 757, "selected_decisions": 1498}, "off_line": {"completed_actions": 1498, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": 1499, "dispatched_actions": 38, "effective_actions": 2997, "physical_inputs": 38, "selected_action_decisions": 1499, "selected_decisions": 1499}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 773, "interrupted": 6, "started": 780}, "terminal_executions": 773}`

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
Value: `{"cavebots": {"fraction": 0.010013351134846462, "lifecycle_s": 299.59999999999997, "observed_s": 3.0}, "off_line": {"fraction": 0.0, "lifecycle_s": 299.6, "observed_s": 0}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"cavebots": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.59999999999997, "observed_s": 0, "program_success_warning": false}, "off_line": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 299.6, "observed_s": 0, "program_success_warning": false}}`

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
Value: `{"episodes": {"20261216_1619_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261216_1619_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261216_1619_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "20261216_1619_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 5919 | 275.309 | 0.01138045339277048 / 0.02999741499661468 | 1709 / 4187 | 5896 / 0 | 0 | 0 | 5896 / 0 | 1325 | 0.22683750920990528 / 0.2590937179920729 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 5896 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 1321, "lumine2": 2, "lumine2-cpu-arbitration": 1, "lumine2-cpu-recovery": 3}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1474 | 0.02776815783901957 / 0.03054742800304666 | 0 / 1472 | 1472 / 0 | 1472 / 0 | 299 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1472 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/1472 | 0.0% | no attributable action-effect or objective-progress evidence (1472) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 146 | 0 / 0 | 275 | 131 | 180.0 | 0 |
| 30.0–60.0 | 144 | 0 / 0 | 133 | 118 | 250.0 | 0 |
| 60.0–90.0 | 148 | 0 / 0 | 45 | 45 | 100.0 | 0 |
| 90.0–120.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 120.0–150.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 150.0–180.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 180.0–210.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 210.0–240.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 240.0–270.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 270.0–300.0 | 136 | 0 / 0 | 1 | 1 | -530.0 | 0 |
| 300.0–300.63311063099536 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `5becade02bca426a8ae889328e5fe14c` |
| 1.2 | 0 | 0 | 0.0 | 0 | `9ab181440cae4e61bddb96fa2aaf1c7d` |
| 2.2 | 0 | 0 | 0.0 | 0 | `8b4bab163b504e228d800ba5eb8756c2` |
| 3.2 | 0 | 0 | 0.0 | 0 | `febf72182db442c8abce3d5809252588` |
| 4.2 | 0 | 0 | 0.0 | 0 | `c6874034536f4eec855c20ffa19350ff` |
| 5.2 | 0 | 0 | 0.0 | 0 | `32a48b44f1564d7bb8a1d714bd682163` |
| 6.2 | 0 | 0 | 0.0 | 0 | `f887ab60dbdf4fa39198ff9278851e38` |
| 7.2 | 0 | 0 | 0.0 | 0 | `9c07fff9396e4f89a98bc8828ed4178f` |
| 8.2 | 0 | 0 | 0.0 | 0 | `f0d2c05e894e42a5bd86c1c85df47f1c` |
| 9.2 | 0 | 0 | 0.0 | 0 | `2eda1ed03c9e47b1a0b4dc77c36d0752` |
| 10.2 | 0 | 0 | 0.0 | 0 | `4e3292589a924419920843b86506fd79` |
| 11.2 | 0 | 0 | 0.0 | 0 | `6177cf05833b499b88e5ecd8b5b119d6` |
| 12.2 | 0 | 0 | 0.0 | 0 | `fc4a5b483b834ce3b6e12102f53fff79` |
| 13.2 | 0 | 0 | 0.0 | 0 | `6bc29ef76fb444a5bd3175e45d671e6f` |
| 14.2 | 0 | 0 | 0.0 | 0 | `ef888804f7144799a460e19beda91f22` |
| 15.2 | 20 | 20 | 0.003472222222222222 | 20 | `7e9f96ab04064bbfa70f17ea9aaf6d9b` |
| 16.2 | 20 | 20 | 0.003472222222222222 | 0 | `d6071cc50f584d9eb9045082e85da525` |
| 17.2 | 20 | 20 | 0.003472222222222222 | 0 | `68450f07e46448cda8459b50d2c87a99` |
| 18.4 | 50 | 50 | 0.008680555555555556 | 30 | `42cb4cada3854c95907a15c51b1e0218` |
| 19.4 | 80 | 80 | 0.013888888888888888 | 30 | `e8ef968905de41328489571f6182e899` |
| 20.4 | 90 | 90 | 0.015625 | 10 | `4f5955556bdd4449a264c8c25c8727c2` |
| 21.4 | 90 | 90 | 0.015625 | 0 | `15db65bd16ac4289b3cd58d8833017bc` |
| 22.6 | 90 | 90 | 0.015625 | 0 | `e466ae044660405abf7d72674aba5a77` |
| 23.6 | 90 | 90 | 0.015625 | 0 | `d943195b5802478993151e7b84996ed8` |
| 24.6 | 100 | 100 | 0.017361111111111112 | 10 | `3d1c2a028f674ec7b37461426d9c7046` |
| 25.6 | 130 | 130 | 0.022569444444444444 | 30 | `adf5a16024e844abbdae973aacdb4b29` |
| 26.6 | 140 | 140 | 0.024305555555555556 | 10 | `3f74fec59a324d4f95b70f2acf3a15dd` |
| 27.6 | 140 | 140 | 0.024305555555555556 | 0 | `bf979fb000e14c3d8a9d725dbd0a8b35` |
| 28.8 | 180 | 180 | 0.03125 | 40 | `fdcd8bc2c3d94f228d5411d5fa2179f9` |
| 29.8 | 180 | 180 | 0.03125 | 0 | `2c3082c1beb64a68aee4f1c5fe9f995a` |
| 30.8 | 180 | 180 | 0.03125 | 0 | `06e7fd71e04247719060fca303d3393b` |
| 31.8 | 180 | 180 | 0.03125 | 0 | `17183525a432490eb3e57c722332b931` |
| 33.0 | 220 | 220 | 0.03819444444444445 | 40 | `8f5dd0e62e5344448dbc6fe14ff6d77b` |
| 34.0 | 240 | 240 | 0.041666666666666664 | 20 | `49321c00111e4abda52016671ee2bb3e` |
| 35.0 | 240 | 240 | 0.041666666666666664 | 0 | `4682bb7622904000ab6e7db6a491f4a0` |
| 36.0 | 280 | 280 | 0.04861111111111111 | 40 | `c57cef0036fd46fba56dfaac2c3045c7` |
| 37.0 | 280 | 280 | 0.04861111111111111 | 0 | `cc299975513c48aeaeacfb2a602c78b9` |
| 38.2 | 280 | 280 | 0.04861111111111111 | 0 | `d490482bb4f34da1a59bd45d470e4f8a` |
| 39.2 | 280 | 280 | 0.04861111111111111 | 0 | `05bd48d10c55476baba822d9f364300d` |
| 40.2 | 280 | 280 | 0.04861111111111111 | 0 | `b04a41010d5b4cb59f29a6dc72239a9c` |
| 41.2 | 290 | 290 | 0.050347222222222224 | 10 | `952603002750456d959ea43a3cc86dda` |
| 42.4 | 290 | 290 | 0.050347222222222224 | 0 | `cc56d29bd2114d0abfc67240704024f3` |
| 43.4 | 290 | 290 | 0.050347222222222224 | 0 | `814c4b6abd95409c9445c5a57daba47a` |
| 44.4 | 290 | 290 | 0.050347222222222224 | 0 | `831dc94609734f92ad0475392d231300` |
| 45.4 | 290 | 290 | 0.050347222222222224 | 0 | `58f9691db9464155ae674b664f28e492` |
| 46.4 | 290 | 290 | 0.050347222222222224 | 0 | `a025ac866aff4f5c80b644865c0b80e0` |
| 47.4 | 290 | 290 | 0.050347222222222224 | 0 | `95d7468397824aa2b8f620330f8678fb` |
| 48.6 | 290 | 290 | 0.050347222222222224 | 0 | `1e99010529f44149ad5724535a37b920` |
| 49.6 | 320 | 320 | 0.05555555555555555 | 30 | `9dc1d7811128406cbfd242ab01d4c6db` |
| 50.6 | 340 | 340 | 0.059027777777777776 | 20 | `3fb16e333c3a4d458709a9fef30568d6` |
| 51.6 | 350 | 350 | 0.06076388888888889 | 10 | `3eacb7f55b334a6d8be8a695a57e0e96` |
| 52.8 | 360 | 360 | 0.0625 | 10 | `d1f892ecd3334d4c8737c7e04e7da375` |
| 53.8 | 370 | 370 | 0.0642361111111111 | 10 | `9824dbbe48664e818e6572d151da9a46` |
| 54.8 | 390 | 390 | 0.06770833333333333 | 20 | `571d58eb253745358dbcc4a444adec54` |
| 55.8 | 390 | 390 | 0.06770833333333333 | 0 | `50d6950a5c9a4164a8b0964b6a4aa830` |
| 56.8 | 430 | 430 | 0.07465277777777778 | 40 | `df1287287eab410aa75d75e8fa0a2143` |
| 57.8 | 430 | 430 | 0.07465277777777778 | 0 | `158793e0d3e64714b54b058efa29891c` |
| 59.0 | 430 | 430 | 0.07465277777777778 | 0 | `33fe2d617be94d9a882661ffeb677ccd` |
| 60.0 | 430 | 430 | 0.07465277777777778 | 0 | `a3ffb06484b64323b1a25adbb1e77a34` |
| 61.0 | 430 | 430 | 0.07465277777777778 | 0 | `b907cd9a99b44b259cda4cfd0d3cdf6d` |
| 62.2 | 470 | 470 | 0.08159722222222222 | 40 | `15bad3fd310149c5b2cd6d25a885201a` |
| 63.2 | 500 | 500 | 0.08680555555555555 | 30 | `1a2a7c4817034b9eb0ae8e4413a767ee` |
| 64.2 | 500 | 500 | 0.08680555555555555 | 0 | `6795b895fb1d4ccba9c3fa515e07dbac` |
| 65.2 | 500 | 500 | 0.08680555555555555 | 0 | `0e72272535c34e5bbb897442857a5614` |
| 66.2 | 530 | 530 | 0.0920138888888889 | 30 | `cd96544ee105476fa3da45e2a390ac33` |
| 67.2 | 530 | 530 | 0.0920138888888889 | 0 | `a1a8656ab0894dcdba86f8719feb3cb4` |
| 68.4 | 530 | 530 | 0.0920138888888889 | 0 | `8efef03994f54c77bd4c69f28f78c8cd` |
| 69.4 | 530 | 530 | 0.0920138888888889 | 0 | `ec697ce684f34a59a303a5f0a1bf1aa7` |
| 70.4 | 530 | 530 | 0.0920138888888889 | 0 | `16c5427418ea4b7e8716ce43038ba755` |
| 71.4 | 530 | 530 | 0.0920138888888889 | 0 | `c4272dfc592b4a48b69076c93ffadf0f` |
| 72.4 | 530 | 530 | 0.0920138888888889 | 0 | `9a14073a2a5a4e24976ab73e0d555247` |
| 73.4 | 530 | 530 | 0.0920138888888889 | 0 | `6f100abd341744579e3e218ee6d8b946` |
| 74.4 | 530 | 530 | 0.0920138888888889 | 0 | `4a9bd6406a93462790568d5bdddd4d70` |
| 75.4 | 530 | 530 | 0.0920138888888889 | 0 | `b66bc37064f64876ad3e11d6cbe73369` |
| 76.4 | 530 | 530 | 0.0920138888888889 | 0 | `2b3401b8bfe04939ae017e2239f536c1` |
| 77.4 | 530 | 530 | 0.0920138888888889 | 0 | `07162ac066034e28bc7779030722bcfc` |
| 78.4 | 530 | 530 | 0.0920138888888889 | 0 | `fbc805066d3a4069886b2c3beca4be4a` |
| 79.4 | 530 | 530 | 0.0920138888888889 | 0 | `6f504afe8e174844a717743ceeed1d47` |
| 80.4 | 530 | 530 | 0.0920138888888889 | 0 | `b1084890ef11405f83bcf410621496f0` |
| 81.4 | 530 | 530 | 0.0920138888888889 | 0 | `dbf092d13070439ca4f193da349fa6bf` |
| 82.4 | 530 | 530 | 0.0920138888888889 | 0 | `924fbaed6036474888f86249349f357e` |
| 83.4 | 530 | 530 | 0.0920138888888889 | 0 | `2cd0152bf5bf43e598a859d2bb7c7667` |
| 84.4 | 530 | 530 | 0.0920138888888889 | 0 | `1bbacb311d954e39ab502a610915a412` |
| 85.4 | 530 | 530 | 0.0920138888888889 | 0 | `acfffbefa3c649c8ba7a5ecba031b109` |
| 86.4 | 530 | 530 | 0.0920138888888889 | 0 | `c7c4a84c50104c399e3caa397d92197c` |
| 87.4 | 530 | 530 | 0.0920138888888889 | 0 | `257589cfd59243768f8029f5308ee703` |
| 88.4 | 530 | 530 | 0.0920138888888889 | 0 | `3abacdbcc2cf45cf9a402a394f87f9c6` |
| 89.4 | 530 | 530 | 0.0920138888888889 | 0 | `c614ed55266d4a6c8e9673864dbfae32` |
| 90.4 | 530 | 530 | 0.0920138888888889 | 0 | `971eec293bb84674a3a7a4257a2b27e0` |
| 91.4 | 530 | 530 | 0.0920138888888889 | 0 | `4007bfa3b9134a6292350a96ff121c26` |
| 92.4 | 530 | 530 | 0.0920138888888889 | 0 | `a23754df9ddb48839aa8010c3db8fc2f` |
| 93.4 | 530 | 530 | 0.0920138888888889 | 0 | `b9d46e41c7eb42e3befd067a690aa365` |
| 94.4 | 530 | 530 | 0.0920138888888889 | 0 | `a276e8b3957947c7b405659df5907f5f` |
| 95.4 | 530 | 530 | 0.0920138888888889 | 0 | `82f8b8b2ee8f4e66b4b4ea7979d16206` |
| 96.4 | 530 | 530 | 0.0920138888888889 | 0 | `535bd5b6aec14965aa7c42ba25bc7960` |
| 97.4 | 530 | 530 | 0.0920138888888889 | 0 | `c74e4b1692c646f9b19781ee7e60ab30` |
| 98.4 | 530 | 530 | 0.0920138888888889 | 0 | `bcafe4e9aa8f48b19770a8e2acb45701` |
| 99.4 | 530 | 530 | 0.0920138888888889 | 0 | `89adcaf57bcd4f44897759c142ecfc57` |
| 100.4 | 530 | 530 | 0.0920138888888889 | 0 | `b9397cbf3ca14e9296e8f3e8971de37b` |
| 101.4 | 530 | 530 | 0.0920138888888889 | 0 | `d2696efdaefd4dfcaa6d1ff80c7a80a7` |
| 102.4 | 530 | 530 | 0.0920138888888889 | 0 | `0c18504ac1004862a40c3052f174afb6` |
| 103.4 | 530 | 530 | 0.0920138888888889 | 0 | `f4f2cc6485ba470c9853e36cd87bbf07` |
| 104.4 | 530 | 530 | 0.0920138888888889 | 0 | `8dc71f3993f84e97b63e778ddd2d1196` |
| 105.4 | 530 | 530 | 0.0920138888888889 | 0 | `e795a9058fa1430aa008b80b92e97a3f` |
| 106.4 | 530 | 530 | 0.0920138888888889 | 0 | `147ec9e5b0d04c0ba1a739662f953fde` |
| 107.4 | 530 | 530 | 0.0920138888888889 | 0 | `d9cd3b1ae736415683d27ac3ae5210e6` |
| 108.4 | 530 | 530 | 0.0920138888888889 | 0 | `550e983c71dd43ff9dd8553adbf0fa7d` |
| 109.4 | 530 | 530 | 0.0920138888888889 | 0 | `130f3556bf354dc1a8e7b957f90d51ed` |
| 110.4 | 530 | 530 | 0.0920138888888889 | 0 | `a588e769efbd42edb64884ce3f7d9fa5` |
| 111.4 | 530 | 530 | 0.0920138888888889 | 0 | `ce39ea1128ea46a199db2b7f29d550aa` |
| 112.4 | 530 | 530 | 0.0920138888888889 | 0 | `a8cf78b208194a8084914a2ffa51dd6a` |
| 113.4 | 530 | 530 | 0.0920138888888889 | 0 | `6f44540a0dfa4e7c85554fa590f4408d` |
| 114.4 | 530 | 530 | 0.0920138888888889 | 0 | `aa5a40c823994f528d6583e941db7c05` |
| 115.4 | 530 | 530 | 0.0920138888888889 | 0 | `84e33cacf5d645a49d055e846fe996af` |
| 116.4 | 530 | 530 | 0.0920138888888889 | 0 | `72fa967d1607464db700419466462ec9` |
| 117.4 | 530 | 530 | 0.0920138888888889 | 0 | `73f3332eb25847319f72606056d7abf8` |
| 118.4 | 530 | 530 | 0.0920138888888889 | 0 | `320409667a004d8296810e9fc18f10c4` |
| 119.4 | 530 | 530 | 0.0920138888888889 | 0 | `2685c7613e3a4757bb2e38c20f2f46d0` |
| 120.4 | 530 | 530 | 0.0920138888888889 | 0 | `546d8368f9d2467cb59530720a9fcc01` |
| 121.4 | 530 | 530 | 0.0920138888888889 | 0 | `0118cf054029486d94c97b518d6e1692` |
| 122.4 | 530 | 530 | 0.0920138888888889 | 0 | `cf3e1d6722d94cae95ecb341fd67f63d` |
| 123.4 | 530 | 530 | 0.0920138888888889 | 0 | `0b1e20d812b94bd4be2ad0a9b1d65ea9` |
| 124.4 | 530 | 530 | 0.0920138888888889 | 0 | `759d17a502ec401eb1c731602569a9ab` |
| 125.4 | 530 | 530 | 0.0920138888888889 | 0 | `d8d6293be4eb49a08218df6a5d5931b7` |
| 126.4 | 530 | 530 | 0.0920138888888889 | 0 | `55069a24d1e5489eb7011721ad23d5bf` |
| 127.4 | 530 | 530 | 0.0920138888888889 | 0 | `0985421bad474523bd5ca9098caf73ef` |
| 128.4 | 530 | 530 | 0.0920138888888889 | 0 | `4c38e549d5ca45f3a9d6dd0411fc3c26` |
| 129.4 | 530 | 530 | 0.0920138888888889 | 0 | `1a5ed5b4073f4ac78e73207e7879da9a` |
| 130.4 | 530 | 530 | 0.0920138888888889 | 0 | `540b030fa38c4d60a8e281b034bf86f9` |
| 131.4 | 530 | 530 | 0.0920138888888889 | 0 | `82bce7e2d2e44474bac109ad7074a8d7` |
| 132.4 | 530 | 530 | 0.0920138888888889 | 0 | `547a718e8cb0437881adbbf16ffc2b27` |
| 133.4 | 530 | 530 | 0.0920138888888889 | 0 | `73561f3588d44201bf401be8993d8b6e` |
| 134.4 | 530 | 530 | 0.0920138888888889 | 0 | `d051d9c3c07c4bb59a34c978d665df0f` |
| 135.4 | 530 | 530 | 0.0920138888888889 | 0 | `00166e7280204573859ca1fb33f65100` |
| 136.4 | 530 | 530 | 0.0920138888888889 | 0 | `56354cf4b0bf4352ba1be3a6957d675a` |
| 137.4 | 530 | 530 | 0.0920138888888889 | 0 | `f39f8bba4a5e415a96b5b24f41573c31` |
| 138.4 | 530 | 530 | 0.0920138888888889 | 0 | `97789461a3c744cd9ba6d54468df481b` |
| 139.4 | 530 | 530 | 0.0920138888888889 | 0 | `71fccdf7618a43fab2f93afff7c745c6` |
| 140.4 | 530 | 530 | 0.0920138888888889 | 0 | `92818d17dd4d4669b1ed9b391bfe165d` |
| 141.4 | 530 | 530 | 0.0920138888888889 | 0 | `298e8f01c5874d2ebe3cc4847d7b7dfd` |
| 142.4 | 530 | 530 | 0.0920138888888889 | 0 | `8d527fa77ea2469f9a51c981aa8eaa2d` |
| 143.4 | 530 | 530 | 0.0920138888888889 | 0 | `aea24b7786a04a088ba52b6faf119191` |
| 144.4 | 530 | 530 | 0.0920138888888889 | 0 | `04fdb8b70fa5429a905c94bdff6baa59` |
| 145.4 | 530 | 530 | 0.0920138888888889 | 0 | `835ea8720d6048839a5311d838c1ae06` |
| 146.4 | 530 | 530 | 0.0920138888888889 | 0 | `64f43ebdb18f463ea89b2f73df37ec06` |
| 147.4 | 530 | 530 | 0.0920138888888889 | 0 | `78e5304425094a8c8c292a2b86f5f76d` |
| 148.4 | 530 | 530 | 0.0920138888888889 | 0 | `6b14151c0dd842019af30a044ab86bf2` |
| 149.4 | 530 | 530 | 0.0920138888888889 | 0 | `0b8e20b98d91489fa22673cfecd8231b` |
| 150.4 | 530 | 530 | 0.0920138888888889 | 0 | `86278e9ac8f942fa948c3259d1b9fe1a` |
| 151.4 | 530 | 530 | 0.0920138888888889 | 0 | `5c2242d7f6314a7f9cdc29d5029eaa4a` |
| 152.4 | 530 | 530 | 0.0920138888888889 | 0 | `b3cdbc514d7a423392413c7e124d5e3c` |
| 153.4 | 530 | 530 | 0.0920138888888889 | 0 | `5f7d9c78501f4056a5950c529a9d16d1` |
| 154.4 | 530 | 530 | 0.0920138888888889 | 0 | `95098d9b788040168ab80d140f13712f` |
| 155.4 | 530 | 530 | 0.0920138888888889 | 0 | `4d5ae9248ff444ad8661d0d18e981558` |
| 156.4 | 530 | 530 | 0.0920138888888889 | 0 | `def2752facea43aeb442eb9525304cfa` |
| 157.4 | 530 | 530 | 0.0920138888888889 | 0 | `3a1d7a1f3536438f86a6d85ec0b5c8d2` |
| 158.4 | 530 | 530 | 0.0920138888888889 | 0 | `182fd5c1afc34c2b9205fdad057b3e7c` |
| 159.4 | 530 | 530 | 0.0920138888888889 | 0 | `21aa81dd8232448596f7eaca3a432b3a` |
| 160.4 | 530 | 530 | 0.0920138888888889 | 0 | `356394178660400a8d234e5b86a42306` |
| 161.4 | 530 | 530 | 0.0920138888888889 | 0 | `de9325a7ebdb4efeac3175b11e403088` |
| 162.4 | 530 | 530 | 0.0920138888888889 | 0 | `905b7421600e44cd8470ee76fc0c95cb` |
| 163.4 | 530 | 530 | 0.0920138888888889 | 0 | `ece2c56b682443cf81bdbc75be22e4e1` |
| 164.4 | 530 | 530 | 0.0920138888888889 | 0 | `8fbe1bbd944f4bd7b35dcfa549733c36` |
| 165.4 | 530 | 530 | 0.0920138888888889 | 0 | `3b3d5a13d95b4cbe949dccd64fa68896` |
| 166.4 | 530 | 530 | 0.0920138888888889 | 0 | `b73364f13880482789f5c5230de20848` |
| 167.4 | 530 | 530 | 0.0920138888888889 | 0 | `553a6834468a41ae8c993cc2656c837b` |
| 168.4 | 530 | 530 | 0.0920138888888889 | 0 | `774188c94651447b975a83a17a9cd5e3` |
| 169.4 | 530 | 530 | 0.0920138888888889 | 0 | `03b9639a11814762abd1c33ed0af3c72` |
| 170.4 | 530 | 530 | 0.0920138888888889 | 0 | `25ae477bcda74f64bcfa2d2084401780` |
| 171.4 | 530 | 530 | 0.0920138888888889 | 0 | `e4383e47cf524d2586a631b7f6f4de7f` |
| 172.4 | 530 | 530 | 0.0920138888888889 | 0 | `1a738d1b67fc440097c6d78270aa0ae4` |
| 173.4 | 530 | 530 | 0.0920138888888889 | 0 | `9f618ae3d9a441faaca70f6427717b37` |
| 174.4 | 530 | 530 | 0.0920138888888889 | 0 | `01646dbf29a14274adf29a822d02e2b9` |
| 175.4 | 530 | 530 | 0.0920138888888889 | 0 | `7299b3beab574f2f9ccde1aaabe21366` |
| 176.4 | 530 | 530 | 0.0920138888888889 | 0 | `67accb69cf1d410ab8646618a2111e56` |
| 177.4 | 530 | 530 | 0.0920138888888889 | 0 | `5918a01587df479d8c4928550316601d` |
| 178.4 | 530 | 530 | 0.0920138888888889 | 0 | `99184685db5f4212837cf2f9aaf9cbb3` |
| 179.4 | 530 | 530 | 0.0920138888888889 | 0 | `3c1bca3b591f45b38197070b395e38aa` |
| 180.4 | 530 | 530 | 0.0920138888888889 | 0 | `76811cd26e89462cb98cf23a6fa7fece` |
| 181.4 | 530 | 530 | 0.0920138888888889 | 0 | `8d10e9f472d54c929d52d4f79c4c3f39` |
| 182.4 | 530 | 530 | 0.0920138888888889 | 0 | `d91abb777187422dba2c324ab04eef72` |
| 183.4 | 530 | 530 | 0.0920138888888889 | 0 | `fab23c6948a944319e57befa5c34cf78` |
| 184.4 | 530 | 530 | 0.0920138888888889 | 0 | `e5b190211980482eb7479ae8af50d3a4` |
| 185.4 | 530 | 530 | 0.0920138888888889 | 0 | `f0e186dd1e314ef4aaf1e0e859c5c7ee` |
| 186.4 | 530 | 530 | 0.0920138888888889 | 0 | `09671b474ef1429693c021e6ff2f3cc3` |
| 187.4 | 530 | 530 | 0.0920138888888889 | 0 | `e841e766b5c94d158841ea6b5974bd46` |
| 188.4 | 530 | 530 | 0.0920138888888889 | 0 | `5c4984fbb80044f89183bdf0f88a45f2` |
| 189.4 | 530 | 530 | 0.0920138888888889 | 0 | `7e76e87f043a45f2a5b603f1cb8d8c8d` |
| 190.4 | 530 | 530 | 0.0920138888888889 | 0 | `70a6b25ff7dd4c0dade7fc333c4c849b` |
| 191.4 | 530 | 530 | 0.0920138888888889 | 0 | `f8a11beba5104a659833c3489d938493` |
| 192.4 | 530 | 530 | 0.0920138888888889 | 0 | `c81e2dbfeca9438db78a687d0807772f` |
| 193.4 | 530 | 530 | 0.0920138888888889 | 0 | `84dc008ae00a4f1f95521a9dc5f3ec98` |
| 194.4 | 530 | 530 | 0.0920138888888889 | 0 | `168a3eda74f0468e82af02811cc39f90` |
| 195.4 | 530 | 530 | 0.0920138888888889 | 0 | `20e711c327814557be65cd94eb53e03b` |
| 196.4 | 530 | 530 | 0.0920138888888889 | 0 | `30022a007ec54b5594c1bb6510665087` |
| 197.4 | 530 | 530 | 0.0920138888888889 | 0 | `0c418b63112a49a2b901a8ea78e56edd` |
| 198.4 | 530 | 530 | 0.0920138888888889 | 0 | `c16046e4a8874796a11abcc3c5f6f2ee` |
| 199.4 | 530 | 530 | 0.0920138888888889 | 0 | `415dafc881344a21bbefbb7db4bf7ea7` |
| 200.4 | 530 | 530 | 0.0920138888888889 | 0 | `900a4256ca4d420cb7b341419c57811b` |
| 201.4 | 530 | 530 | 0.0920138888888889 | 0 | `cedfefbb514a480ca63e24271bf28797` |
| 202.4 | 530 | 530 | 0.0920138888888889 | 0 | `ce733460c9da49ccabedd67ab4c9d7f9` |
| 203.4 | 530 | 530 | 0.0920138888888889 | 0 | `390215c4d8774805b58ae9e80974cd00` |
| 204.4 | 530 | 530 | 0.0920138888888889 | 0 | `2aea52f409fa41ab867bc2e90b412915` |
| 205.4 | 530 | 530 | 0.0920138888888889 | 0 | `a5c6c170e14e46f09f34a52085f4c213` |
| 206.4 | 530 | 530 | 0.0920138888888889 | 0 | `f9921ea4561e4b61947ebf20f144b90d` |
| 207.4 | 530 | 530 | 0.0920138888888889 | 0 | `909bcd9a92d14073a6ca8b1897ba1578` |
| 208.4 | 530 | 530 | 0.0920138888888889 | 0 | `41c71b57e4cb413fb70b5e9fddb00315` |
| 209.4 | 530 | 530 | 0.0920138888888889 | 0 | `323c58cfc6fa41d5bcb814ebf606e6b7` |
| 210.4 | 530 | 530 | 0.0920138888888889 | 0 | `3f2d58baa77742f6a4f9b0569022a10d` |
| 211.4 | 530 | 530 | 0.0920138888888889 | 0 | `4838bf809aa44f5286ea8af54c9a8d0a` |
| 212.4 | 530 | 530 | 0.0920138888888889 | 0 | `94faf320bb2b4fa49dd4c061fc67c2ab` |
| 213.4 | 530 | 530 | 0.0920138888888889 | 0 | `76d5da3e25b14af8af0f920769c009dc` |
| 214.4 | 530 | 530 | 0.0920138888888889 | 0 | `7ffed23c36ef4404ac3ce876b5aa864c` |
| 215.4 | 530 | 530 | 0.0920138888888889 | 0 | `4fafc3b0edbd49108c808e5a5524a4e6` |
| 216.4 | 530 | 530 | 0.0920138888888889 | 0 | `0c957e87db4042798a5d807aa1e2090d` |
| 217.4 | 530 | 530 | 0.0920138888888889 | 0 | `1585af8757fa42dba7898b6b8b5d8257` |
| 218.4 | 530 | 530 | 0.0920138888888889 | 0 | `cf616e3b849d4c2e89e3fec16412c80e` |
| 219.4 | 530 | 530 | 0.0920138888888889 | 0 | `eabc33a3308544628ebb324265c16154` |
| 220.4 | 530 | 530 | 0.0920138888888889 | 0 | `cdc5114b3584441ea7ae22094d3fe406` |
| 221.4 | 530 | 530 | 0.0920138888888889 | 0 | `4ac71c8d38224867978dc8b36d4a199b` |
| 222.4 | 530 | 530 | 0.0920138888888889 | 0 | `f89aa2d675ee4ce5a0704eae04fb88d4` |
| 223.4 | 530 | 530 | 0.0920138888888889 | 0 | `466b532be3ef48e3ba81f45a494919f8` |
| 224.4 | 530 | 530 | 0.0920138888888889 | 0 | `ff886cf2af64445d90380a0470163270` |
| 225.4 | 530 | 530 | 0.0920138888888889 | 0 | `8acbdab71b5a4c35a029551b5b8c562f` |
| 226.4 | 530 | 530 | 0.0920138888888889 | 0 | `e8d1b5f0960842889f73ae77c917282c` |
| 227.4 | 530 | 530 | 0.0920138888888889 | 0 | `4ffbc6c9e1ec4ebbb59b2f03c167d7b8` |
| 228.4 | 530 | 530 | 0.0920138888888889 | 0 | `05d8da9a23dc47beb43acb3b885a9541` |
| 229.4 | 530 | 530 | 0.0920138888888889 | 0 | `b9659afe486a4cca83985597ba2233d9` |
| 230.4 | 530 | 530 | 0.0920138888888889 | 0 | `0079c195eeae4b46864d6511d19eedce` |
| 231.4 | 530 | 530 | 0.0920138888888889 | 0 | `c19f94aedd924662b99d1db564308bd0` |
| 232.4 | 530 | 530 | 0.0920138888888889 | 0 | `9009f60f577f449890e31099f38367e8` |
| 233.4 | 530 | 530 | 0.0920138888888889 | 0 | `ff8540a98e8640feb7ef9767ece07a51` |
| 234.4 | 530 | 530 | 0.0920138888888889 | 0 | `38d601f24b8c4914ab40d17302325128` |
| 235.4 | 530 | 530 | 0.0920138888888889 | 0 | `fa907dc401f64f66b15fa22171dfd24e` |
| 236.4 | 530 | 530 | 0.0920138888888889 | 0 | `4a936397930b421dbb875427ec3bad1e` |
| 237.4 | 530 | 530 | 0.0920138888888889 | 0 | `f55d75391c994248848257ff0eb43ad4` |
| 238.4 | 530 | 530 | 0.0920138888888889 | 0 | `7462d3b26ce44be1a069311708bb9e14` |
| 239.4 | 530 | 530 | 0.0920138888888889 | 0 | `360813743b6340cc90cdb72a62a3443b` |
| 240.4 | 530 | 530 | 0.0920138888888889 | 0 | `1ff092021c8a4583b38a19b1250cd5c7` |
| 241.4 | 530 | 530 | 0.0920138888888889 | 0 | `712479dea94d4d9193e1a5153828bce9` |
| 242.4 | 530 | 530 | 0.0920138888888889 | 0 | `b2fbe20bbaed40e1aaa6cf913331ab48` |
| 243.4 | 530 | 530 | 0.0920138888888889 | 0 | `3b4904e87e964b10b1f165e6b2bf72fb` |
| 244.4 | 530 | 530 | 0.0920138888888889 | 0 | `d3a1cc28ed8a4cf9a3acc4ab97076c51` |
| 245.4 | 530 | 530 | 0.0920138888888889 | 0 | `92437c7260064c019cd7b8216b1072a5` |
| 246.4 | 530 | 530 | 0.0920138888888889 | 0 | `98ecbd3272e340c5869744f204a11188` |
| 247.4 | 530 | 530 | 0.0920138888888889 | 0 | `1607d683e90c4752b42f8fbba208eb1b` |
| 248.4 | 530 | 530 | 0.0920138888888889 | 0 | `e5cdd5dfa3df41dfa0c9936568d18636` |
| 249.4 | 530 | 530 | 0.0920138888888889 | 0 | `3edd792b7aa449c5892d10de54a575fc` |
| 250.4 | 530 | 530 | 0.0920138888888889 | 0 | `e66471b479624b88a974faa029226bc8` |
| 251.4 | 530 | 530 | 0.0920138888888889 | 0 | `51a5fdb5bf1547feb24283dce8aecac5` |
| 252.4 | 530 | 530 | 0.0920138888888889 | 0 | `451c91e05fec43118e3b48c5c5f2a274` |
| 253.4 | 530 | 530 | 0.0920138888888889 | 0 | `4179d428a36a4bac901cb03ccd036599` |
| 254.4 | 530 | 530 | 0.0920138888888889 | 0 | `85de545924644354bead869ce1f33f39` |
| 255.4 | 530 | 530 | 0.0920138888888889 | 0 | `bab77d739c474474ba8344a4da565899` |
| 256.4 | 530 | 530 | 0.0920138888888889 | 0 | `e753671ba4a54a6b811401da6c10a8f9` |
| 257.4 | 530 | 530 | 0.0920138888888889 | 0 | `ae6cbdea428e47d4bd2687ef5688e1cd` |
| 258.4 | 530 | 530 | 0.0920138888888889 | 0 | `6e4ae92a31f24729a027e9cbfdebc175` |
| 259.4 | 530 | 530 | 0.0920138888888889 | 0 | `8845683e17e04a3d8df2b5fa96d1f65d` |
| 260.4 | 530 | 530 | 0.0920138888888889 | 0 | `005913e9f4fa42369a034e7a92e88982` |
| 261.4 | 530 | 530 | 0.0920138888888889 | 0 | `7a65b8a87fc64a178822ef29878fa263` |
| 262.4 | 530 | 530 | 0.0920138888888889 | 0 | `7079b0cb5a474d858d4181ca3438179c` |
| 263.4 | 530 | 530 | 0.0920138888888889 | 0 | `15455cd3053b43a184b211bb84bae15e` |
| 264.4 | 530 | 530 | 0.0920138888888889 | 0 | `1be4ab84465c41deb60d36ad31bc2ad9` |
| 265.4 | 530 | 530 | 0.0920138888888889 | 0 | `1292f53887f84108850fb11127478201` |
| 266.4 | 530 | 530 | 0.0920138888888889 | 0 | `d159364dea2844b2bffd8b843e316767` |
| 267.4 | 530 | 530 | 0.0920138888888889 | 0 | `0e63f938eeb14876bc9595186bb86d80` |
| 268.4 | 530 | 530 | 0.0920138888888889 | 0 | `4ea8e37557c444d58aa51aa6b3f42568` |
| 269.4 | 530 | 530 | 0.0920138888888889 | 0 | `b14a775f06a4480ab5d8508e6084e6d3` |
| 270.4 | 530 | 530 | 0.0920138888888889 | 0 | `4deb40c240ca4ede845e512f10c17547` |
| 271.4 | 530 | 530 | 0.0920138888888889 | 0 | `b58e214027784bb2bfe18f9bc04b5c99` |
| 272.4 | 530 | 530 | 0.0920138888888889 | 0 | `0ae1a2bc0bce42ffb1794a5aa6a05bc8` |
| 273.4 | 530 | 530 | 0.0920138888888889 | 0 | `058fb52fb018411b8831a79e9fe1b2c9` |
| 274.4 | 530 | 530 | 0.0920138888888889 | 0 | `6eecd5d17b8c4c479facfe686ba1e9e7` |
| 275.4 | 530 | 530 | 0.0920138888888889 | 0 | `1487a96049bd4dee891356c95d8c81f1` |
| 276.4 | 530 | 530 | 0.0920138888888889 | 0 | `359dc1694bf04f69a161eed005d4a960` |
| 277.4 | 530 | 530 | 0.0920138888888889 | 0 | `49cc8def2c434063a4e67c00ab495e22` |
| 278.4 | 530 | 530 | 0.0920138888888889 | 0 | `1c0832e6a5c341c799233adf92f36987` |
| 279.4 | 530 | 530 | 0.0920138888888889 | 0 | `7a8eba5e7dcc42c38ab12036d7b6a711` |
| 280.4 | 530 | 530 | 0.0920138888888889 | 0 | `c80a037dbb7144c38eee8fe80efca6ad` |
| 281.4 | 530 | 530 | 0.0920138888888889 | 0 | `39ccf299b7d6407da1d45be6ee1106b4` |
| 282.4 | 530 | 530 | 0.0920138888888889 | 0 | `c456b0fe472949b282cad9ee0dd87433` |
| 283.4 | 530 | 530 | 0.0920138888888889 | 0 | `327d11e22e7b4c15a5808784af14696d` |
| 284.4 | 530 | 530 | 0.0920138888888889 | 0 | `e4430a2fd6b643908bff974c23b1c99b` |
| 285.4 | 530 | 530 | 0.0920138888888889 | 0 | `b6b4b51ecfab4dd0b019d788e92e1bfa` |
| 286.4 | 530 | 530 | 0.0920138888888889 | 0 | `2395e9527b3f4237a0b3b19484281630` |
| 287.4 | 530 | 530 | 0.0920138888888889 | 0 | `521152b39a534276a5da17affb26c3d9` |
| 288.4 | 530 | 530 | 0.0920138888888889 | 0 | `0d62bff3560545009df235689388306e` |
| 289.4 | 530 | 530 | 0.0920138888888889 | 0 | `fd44e3fa48c443eaa8c550603a89475d` |
| 290.4 | 530 | 530 | 0.0920138888888889 | 0 | `3dc6187553494052b7880f32c0d2e7f3` |
| 291.4 | 530 | 530 | 0.0920138888888889 | 0 | `66b4b8a9d5dd490c8345d4a861da2ec0` |
| 292.4 | 530 | 530 | 0.0920138888888889 | 0 | `497cba00d6d84863a098ad68dbb68f70` |
| 293.4 | 530 | 530 | 0.0920138888888889 | 0 | `77d691b71b8e49148cb7eed832904b14` |
| 294.4 | 530 | 530 | 0.0920138888888889 | 0 | `bf3dba609fed48bf90fddd28c170a76c` |
| 295.4 | 530 | 530 | 0.0920138888888889 | 0 | `779e47efe5f14adbacf18f9710b6fd97` |
| 296.4 | 0 | 530 | 0.0920138888888889 | -530 | `fe69b27f49414fcc9067acbc26fc169b` |
| 297.6 | 0 | 530 | 0.0920138888888889 | 0 | `e75680d30c5d440a99e5cefd605be4fe` |
| 299.6 | 0 | 530 | 0.0920138888888889 | 0 | `60cf19a09a1e40959ba3484458018038` |
| 300.0 | 0 | 530 | 0.0920138888888889 | 0 | `09adce92abcf47e29a3cbeb287e35656` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=1472
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1448 | 0.006840998987554385 / 0.03402080401428975 | 0 / 1427 | 1427 / 0 | 1427 / 0 | 988 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1427 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/1427 | 0.0% | no attributable action-effect or objective-progress evidence (1427) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 146 | 0 / 0 | 116 | 108 | 1.0 | 0 |
| 30.0–60.0 | 144 | 0 / 0 | 93 | 93 | 0.0 | 0 |
| 60.0–90.0 | 144 | 0 / 0 | 93 | 89 | 0.0 | 0 |
| 90.0–120.0 | 146 | 0 / 0 | 125 | 117 | 1.0 | 0 |
| 120.0–150.0 | 144 | 0 / 0 | 93 | 93 | 0.0 | 0 |
| 150.0–180.0 | 145 | 0 / 0 | 119 | 101 | 0.0 | 0 |
| 180.0–210.0 | 147 | 0 / 0 | 98 | 94 | -1.0 | 0 |
| 210.0–240.0 | 143 | 0 / 0 | 110 | 107 | 0.0 | 0 |
| 240.0–270.0 | 144 | 0 / 0 | 100 | 96 | 1.0 | 0 |
| 270.0–300.0 | 145 | 0 / 0 | 94 | 90 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–388.4367289399961 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `683a4df7897640cfa200b1ecbf42d10b` |
| 1.2 | 0 | 0 | 0.0 | 0 | `8b574dfa20744cf8b287156d284cc872` |
| 2.2 | 0 | 0 | 0.0 | 0 | `5f1b1fdcf4bf4383b5e8a8bc86647f49` |
| 3.2 | 1 | 1 | 0.0 | 1 | `107c79231414465fb10824ac66060e40` |
| 4.2 | 1 | 1 | 0.0 | 0 | `66957be283d6499587f73bb34ae0e7e0` |
| 5.2 | 1 | 1 | 0.0 | 0 | `489610daaced4f6da65358c73283dd5e` |
| 6.2 | 1 | 1 | 0.0 | 0 | `f6f7ec8fccb743cda80441459e013aaa` |
| 7.2 | 1 | 1 | 0.0 | 0 | `dafcd66a936540aea13a61bd1ff1915b` |
| 8.2 | 1 | 1 | 0.0 | 0 | `bb82027e1fda4d80ac68553ea725faf9` |
| 9.2 | 1 | 1 | 0.0 | 0 | `37ff826036cb4922b64ef0456949b6a3` |
| 10.2 | 1 | 1 | 0.0 | 0 | `80defd501d8748f482da770f5c65204d` |
| 11.2 | 1 | 1 | 0.0 | 0 | `75adddac16cb46f58bfc415be321b3e0` |
| 12.2 | 1 | 1 | 0.0 | 0 | `dc1dda30a089476c95ca3fc412155507` |
| 13.2 | 1 | 1 | 0.0 | 0 | `fc3165f1d4ae4a9b96a31efc8e056f2e` |
| 14.2 | 0 | 1 | 0.0 | -1 | `f57d7b3e4c824a809332f9e7af9ba4e2` |
| 15.2 | 0 | 1 | 0.0 | 0 | `33699ac5e084492f8a0daa9d1fa4ba17` |
| 16.2 | 0 | 1 | 0.0 | 0 | `48253057876c4a7e98e585e62b3b68de` |
| 17.2 | 0 | 1 | 0.0 | 0 | `54133ab174014f488aa83d31361faedf` |
| 18.2 | 0 | 1 | 0.0 | 0 | `cccadaaf0d7a40bab22c9e6bb3456762` |
| 19.4 | 1 | 1 | 0.0 | 1 | `b2e7b3bd82dd422a8b409de8310f113d` |
| 20.4 | 1 | 1 | 0.0 | 0 | `196b4a4b67b84567b82dc8a598defdb0` |
| 21.4 | 1 | 1 | 0.0 | 0 | `d54ebdc752344591a6391391f2450585` |
| 22.4 | 1 | 1 | 0.0 | 0 | `5eeabe5a240a43339ffa219e29c680c8` |
| 23.6 | 1 | 1 | 0.0 | 0 | `109674a0236c430b8c9e863fd4e83930` |
| 24.6 | 1 | 1 | 0.0 | 0 | `bd99f9fea1604e1aad7f8f3550975916` |
| 25.6 | 1 | 1 | 0.0 | 0 | `dba1d282cfb840848be22e56ccdeea2b` |
| 26.6 | 1 | 1 | 0.0 | 0 | `199db476fb2a4248bd9b693f8cbf7ad0` |
| 27.6 | 1 | 1 | 0.0 | 0 | `4ed986023f074a89aca8e9d870d61c8c` |
| 28.6 | 1 | 1 | 0.0 | 0 | `7b48614be7f64645948681a838a1cc4e` |
| 29.6 | 1 | 1 | 0.0 | 0 | `666b21b4a63440a3b1bbfc7f726a37c2` |
| 30.6 | 1 | 1 | 0.0 | 0 | `f9df79eaeef347b7b73400c3ce36279c` |
| 31.6 | 1 | 1 | 0.0 | 0 | `71017d927aff4bea86c1c2104c951d46` |
| 32.6 | 0 | 1 | 0.0 | -1 | `fe5ce01e65934a4fa122dbd349295476` |
| 33.6 | 0 | 1 | 0.0 | 0 | `655c0a1b91d34b348c808c0a2abb6b11` |
| 34.6 | 0 | 1 | 0.0 | 0 | `31704307b03a47eeb6c92e144e21cd6c` |
| 35.6 | 0 | 1 | 0.0 | 0 | `58c56156a27f4743874ac7daecdee417` |
| 36.6 | 0 | 1 | 0.0 | 0 | `3b104907f16b4db18effa557f566bcf3` |
| 37.8 | 0 | 1 | 0.0 | 0 | `751a6e88bd5c438190b2908724ed9f4e` |
| 38.8 | 1 | 1 | 0.0 | 1 | `6059bfbc9d5348f09cd8c0eae7a9c5fd` |
| 39.8 | 1 | 1 | 0.0 | 0 | `3e17d1f0120a4985b842f44fc97b45ea` |
| 40.8 | 1 | 1 | 0.0 | 0 | `1379c9f55b6c434e8b12e27f169feb68` |
| 41.8 | 1 | 1 | 0.0 | 0 | `b998834b34444c2097502851cf1c234b` |
| 43.0 | 1 | 1 | 0.0 | 0 | `fd4e8b4994c74953b2dc7ba911f0e240` |
| 44.0 | 1 | 1 | 0.0 | 0 | `9d998dd650b5447c9296784e59a0cff5` |
| 45.0 | 1 | 1 | 0.0 | 0 | `bf811fd7223d4656a3ba28c08c9ac7e9` |
| 46.0 | 1 | 1 | 0.0 | 0 | `0bbe08942d024a8490cfecf1cfdc9578` |
| 47.0 | 1 | 1 | 0.0 | 0 | `22a31c2cbd84487babd43390667e2d03` |
| 48.0 | 1 | 1 | 0.0 | 0 | `cd1ed652bcf64ccebd7f68636e261267` |
| 49.0 | 0 | 1 | 0.0 | -1 | `e59a202676284af7832b66017a2d73f0` |
| 50.0 | 0 | 1 | 0.0 | 0 | `085bf5306a5f461db49b7c61d6ef9afe` |
| 51.0 | 0 | 1 | 0.0 | 0 | `329debd77c584150b81065ae88b983e9` |
| 52.0 | 0 | 1 | 0.0 | 0 | `92930d9b37454ee4b1b17026f147807f` |
| 53.0 | 0 | 1 | 0.0 | 0 | `483ce1c0be9442848b3ca0be241da523` |
| 54.2 | 0 | 1 | 0.0 | 0 | `9704894d03dd4ccf8bbe11a3106b521a` |
| 55.2 | 1 | 1 | 0.0 | 1 | `ce86875d751c448193cadca8f3dddc31` |
| 56.2 | 1 | 1 | 0.0 | 0 | `9c88b24ca4df4a3788009730f521b11f` |
| 57.2 | 1 | 1 | 0.0 | 0 | `b2b3304c9ce0491a857792ecaf658b53` |
| 58.4 | 1 | 1 | 0.0 | 0 | `1bb39bcd2ac94b3e98be198074db7ef0` |
| 59.4 | 1 | 1 | 0.0 | 0 | `9b58d7cac88d49eab85ecd9637567194` |
| 60.4 | 1 | 1 | 0.0 | 0 | `b43360aa8a0842689e51786b782fb340` |
| 61.4 | 1 | 1 | 0.0 | 0 | `41f12c6d3c574cd89e45b2e6040af881` |
| 62.4 | 1 | 1 | 0.0 | 0 | `160a9b4b24b14624be2a6b6631ce06bc` |
| 63.4 | 1 | 1 | 0.0 | 0 | `63fbfd807a5548bcbda181da20b37f05` |
| 64.4 | 1 | 1 | 0.0 | 0 | `bc1874085d5748f0b016e842c14159df` |
| 65.4 | 1 | 1 | 0.0 | 0 | `1d419035729547799c5fa5f8eb6db2c0` |
| 66.4 | 1 | 1 | 0.0 | 0 | `3e2a50f5e8a74c8293f7e881d1a4a37f` |
| 67.4 | 1 | 1 | 0.0 | 0 | `d545f408ddbc4a97b65f22353ab6c661` |
| 68.4 | 0 | 1 | 0.0 | -1 | `9bae5963c8e14a14b1db789a8ed2445e` |
| 69.4 | 0 | 1 | 0.0 | 0 | `dbfe5207cebc4ba3ba5778cfdb09615a` |
| 70.4 | 0 | 1 | 0.0 | 0 | `cdb601f0ddf345fbaa107f06eb6c5b19` |
| 71.4 | 0 | 1 | 0.0 | 0 | `1f6cd33212c04afba2c4b62f9ff639b2` |
| 72.4 | 0 | 1 | 0.0 | 0 | `02600d457a9c4590972928cec85a0c0c` |
| 73.6 | 1 | 1 | 0.0 | 1 | `48c98957c8644d35941428e49b908cce` |
| 74.6 | 1 | 1 | 0.0 | 0 | `650d18b2f167426eb502577b6b338532` |
| 75.6 | 1 | 1 | 0.0 | 0 | `3dc3b769ba404405b8681c2864f956a4` |
| 76.6 | 1 | 1 | 0.0 | 0 | `ab8357b9f66f4569887f38f4e7ebcde2` |
| 77.6 | 1 | 1 | 0.0 | 0 | `270f251301d6497e83628e2dc7f301b8` |
| 78.8 | 1 | 1 | 0.0 | 0 | `fc3febca7e0a4950b87fb890835317f9` |
| 79.8 | 1 | 1 | 0.0 | 0 | `a87f49309ffd4452b30719160e4481b6` |
| 80.8 | 1 | 1 | 0.0 | 0 | `61b6ff657c0b4187b04aeb5feb2cc5d2` |
| 81.8 | 1 | 1 | 0.0 | 0 | `338e079a28c64750b124de743355db20` |
| 82.8 | 1 | 1 | 0.0 | 0 | `840c010e17e54c118e1fe69746b456ac` |
| 83.8 | 1 | 1 | 0.0 | 0 | `4b4cd8bfce6947ee9b3bbe9ca20fca40` |
| 84.8 | 0 | 1 | 0.0 | -1 | `a189c0054cb44dad913c49909f5c8304` |
| 85.8 | 0 | 1 | 0.0 | 0 | `0ddfa23a228a4869bad29dcc3e54d399` |
| 86.8 | 0 | 1 | 0.0 | 0 | `43479c456d3b493fa6a3f4c201534de0` |
| 87.8 | 0 | 1 | 0.0 | 0 | `a85c742dc59a40f79638d299247beda5` |
| 88.8 | 0 | 1 | 0.0 | 0 | `85b97801d6d74da8b76e3c9e1f83160b` |
| 90.0 | 1 | 1 | 0.0 | 1 | `74a8aae0b5034ed28b54bfaed07c2864` |
| 91.0 | 1 | 1 | 0.0 | 0 | `a806c9dde9364fbdbaa3ac37ff93391a` |
| 92.0 | 1 | 1 | 0.0 | 0 | `a8a8684a94774cb68dc0c9b905d9da25` |
| 93.0 | 1 | 1 | 0.0 | 0 | `57504264deaf4628ac406e879ad6dd01` |
| 94.2 | 1 | 1 | 0.0 | 0 | `9498272bb57047d79ec3a35f81577a75` |
| 95.2 | 1 | 1 | 0.0 | 0 | `432792a5287c474f8240bc5d93b9cf83` |
| 96.2 | 1 | 1 | 0.0 | 0 | `b041fcde9cd04bbcb5099633a0ea4de9` |
| 97.2 | 1 | 1 | 0.0 | 0 | `03429a95d0f7421cb81b43454bf5f907` |
| 98.2 | 1 | 1 | 0.0 | 0 | `c740c45d82ef427c872e482a583fde97` |
| 99.2 | 1 | 1 | 0.0 | 0 | `24da45bd5dea4b21a06f3bcaf22310f6` |
| 100.2 | 1 | 1 | 0.0 | 0 | `6e96302f133a42cf950c99ccb9c5cbff` |
| 101.2 | 0 | 1 | 0.0 | -1 | `8147225c046246c5a34555b8c51039f9` |
| 102.2 | 0 | 1 | 0.0 | 0 | `c22798db9eb84ec887f6f7f92adc7049` |
| 103.2 | 0 | 1 | 0.0 | 0 | `69f5decd2e0546b096b83e6e851edcd4` |
| 104.2 | 0 | 1 | 0.0 | 0 | `486038e797c44f639f0c877b8f31436e` |
| 105.2 | 0 | 1 | 0.0 | 0 | `9d9883c11e31441faf12c5d8510db2a4` |
| 106.4 | 0 | 1 | 0.0 | 0 | `aef5adbb9ea745239e9d603a0c929ec7` |
| 107.4 | 1 | 1 | 0.0 | 1 | `9bc70708875a4878845743bbe8b7da81` |
| 108.4 | 1 | 1 | 0.0 | 0 | `4e1753736c6d467e88d058cb2d5c0f1d` |
| 109.4 | 1 | 1 | 0.0 | 0 | `4ef7484641ab492a8ce33400f77c8490` |
| 110.6 | 1 | 1 | 0.0 | 0 | `10741a58c8af4f5680a9c374b0c82767` |
| 111.6 | 1 | 1 | 0.0 | 0 | `2063b3a2579b44f08bff534662f67e13` |
| 112.6 | 1 | 1 | 0.0 | 0 | `8c50e13a536840e886be15c45b2d9639` |
| 113.6 | 1 | 1 | 0.0 | 0 | `d772431fb2ae4cbbbe43e5d3863f161d` |
| 114.6 | 1 | 1 | 0.0 | 0 | `40634b15a40244a5ab4adb38f21096af` |
| 115.6 | 1 | 1 | 0.0 | 0 | `142232b932504e7db6fc7f72fb41a4a6` |
| 116.6 | 1 | 1 | 0.0 | 0 | `ff2bcb5ab9454741a09dec1a268ed66e` |
| 117.6 | 1 | 1 | 0.0 | 0 | `634759c6147848cfa1c49b62f7a152e7` |
| 118.6 | 1 | 1 | 0.0 | 0 | `10493c4f78be4efabbce6f2d31934a48` |
| 119.6 | 1 | 1 | 0.0 | 0 | `bf4a2c1b339747269df87cd981bd955e` |
| 120.6 | 0 | 1 | 0.0 | -1 | `10921e49d48948d5b2a2949f59e0caff` |
| 121.6 | 0 | 1 | 0.0 | 0 | `7825809714ce4faa894bc1a57e527001` |
| 122.6 | 0 | 1 | 0.0 | 0 | `e66a8765e70b4628a69ac0ba05bd3b9e` |
| 123.6 | 0 | 1 | 0.0 | 0 | `f57462e0a18f4550b3f56f9331760b3d` |
| 124.6 | 0 | 1 | 0.0 | 0 | `8b0a1d37d0f143e99c513c4cf1f8ee2b` |
| 125.8 | 1 | 1 | 0.0 | 1 | `32819fde002f4142b1f1702fe69ab7f8` |
| 126.8 | 1 | 1 | 0.0 | 0 | `ad444970740c41f18fe7bbf8f6668acc` |
| 127.8 | 1 | 1 | 0.0 | 0 | `55a4ad392a384acea65cba0a3d1a1ec6` |
| 128.8 | 1 | 1 | 0.0 | 0 | `9558cb5ff4a240cda90ba2577fa6bfcb` |
| 129.8 | 1 | 1 | 0.0 | 0 | `b6414cc40c524ad794f676cfc55ca78c` |
| 131.0 | 1 | 1 | 0.0 | 0 | `af2407d19f094f01b1cc13420e294db3` |
| 132.0 | 1 | 1 | 0.0 | 0 | `fd4e5ee77e234b76af48d2676ecf6de9` |
| 133.0 | 1 | 1 | 0.0 | 0 | `7995eac82b8546a38e5b2b5b98aec1a8` |
| 134.0 | 1 | 1 | 0.0 | 0 | `bd13bdedc4764c73b851ca21fcff0f24` |
| 135.0 | 1 | 1 | 0.0 | 0 | `d841888c44d44153af9850f3e212f64b` |
| 136.0 | 1 | 1 | 0.0 | 0 | `d9c3eb8864f0476fb2bf7b066668a61c` |
| 137.0 | 0 | 1 | 0.0 | -1 | `b97c02ae7cc148e2ad6c7df4848af997` |
| 138.0 | 0 | 1 | 0.0 | 0 | `989a70b97aa74584ac4543439297e00a` |
| 139.0 | 0 | 1 | 0.0 | 0 | `23545d8761664689a63ae453e238701c` |
| 140.0 | 0 | 1 | 0.0 | 0 | `87a2d777f6bb47b7a8513e3f26a5def4` |
| 141.0 | 0 | 1 | 0.0 | 0 | `ca3abdefa82746e8b2ba6f17634f8706` |
| 142.2 | 1 | 1 | 0.0 | 1 | `d8fdd1f55a1b43999f97b0d082ff5a56` |
| 143.2 | 1 | 1 | 0.0 | 0 | `4834234da1524f8689e75a8ea5f9984a` |
| 144.2 | 1 | 1 | 0.0 | 0 | `aae7139235ef41dc8ca2ca03df489de5` |
| 145.2 | 1 | 1 | 0.0 | 0 | `0e549a0be1ad44788f2c8f8bd67d8add` |
| 146.4 | 1 | 1 | 0.0 | 0 | `01e755e4a5174a78b436e23393ba6743` |
| 147.4 | 1 | 1 | 0.0 | 0 | `9518aa341b7743e4800f00e9c109d6a6` |
| 148.4 | 1 | 1 | 0.0 | 0 | `7d39baa319b6477998c4b0d65f78af1e` |
| 149.4 | 1 | 1 | 0.0 | 0 | `bcc4d0ff9b8346898559ebecf799609f` |
| 150.4 | 1 | 1 | 0.0 | 0 | `be9a51dc7bfa4f99b0906548082f3c5b` |
| 151.4 | 1 | 1 | 0.0 | 0 | `9d5b488b6ec24329a831d3fa42f5efc3` |
| 152.4 | 1 | 1 | 0.0 | 0 | `0a1f09262d064d89bf57b74cd77882e4` |
| 153.4 | 1 | 1 | 0.0 | 0 | `dfb77bd0b14b4d588ce152323e08a763` |
| 154.4 | 1 | 1 | 0.0 | 0 | `0b64564a30a449e6b1fac33b1ebb1424` |
| 155.4 | 0 | 1 | 0.0 | -1 | `73b6aa32959f4770a80b3b0800f8b05a` |
| 156.6 | 0 | 1 | 0.0 | 0 | `0cb018d5861c4e9bafeed04d7828258f` |
| 157.6 | 1 | 1 | 0.0 | 1 | `92834f5f0ac94e638ed4c24cf62f22e0` |
| 158.6 | 1 | 1 | 0.0 | 0 | `9e6d6a47565c48bfb845eada636d6989` |
| 159.6 | 1 | 1 | 0.0 | 0 | `5674d8d4ea85400dabb0a8e1fbb8c6d8` |
| 160.6 | 1 | 1 | 0.0 | 0 | `69079a0c2a7f450f877fb309cd5e513e` |
| 161.6 | 1 | 1 | 0.0 | 0 | `841d430b308a4691a2e47118798f69a4` |
| 162.6 | 1 | 1 | 0.0 | 0 | `05240ad41525447fad88418f58e4233b` |
| 163.6 | 1 | 1 | 0.0 | 0 | `1c42d6abfeec48d1b5a39d296166a869` |
| 164.6 | 1 | 1 | 0.0 | 0 | `20d2001ebabf4c8ab046e59de9fa073b` |
| 165.6 | 1 | 1 | 0.0 | 0 | `fdbdd791b8f342d3ae3ee5ae930d916a` |
| 166.6 | 1 | 1 | 0.0 | 0 | `23565d4ec21b48a0ba43f3a34ab10d81` |
| 167.6 | 1 | 1 | 0.0 | 0 | `6698e05cd58942d9bdd598fe43206a1a` |
| 168.6 | 1 | 1 | 0.0 | 0 | `b563ef435e4f45ff9ad48bd0579a050e` |
| 169.6 | 0 | 1 | 0.0 | -1 | `7f11a34d29b04e518b16919f0cf37d3f` |
| 170.6 | 0 | 1 | 0.0 | 0 | `59464c9aa57f48baa4bfa9891ffb66f0` |
| 171.6 | 0 | 1 | 0.0 | 0 | `e7ab38bc7e5043229c2e5a893f49629c` |
| 172.6 | 0 | 1 | 0.0 | 0 | `3b6ae24423ff44009306a07dbbeb4aff` |
| 173.6 | 0 | 1 | 0.0 | 0 | `398a032abc50450d9c842d175adb1959` |
| 174.6 | 0 | 1 | 0.0 | 0 | `f38fc4786807435cb459ffda9b871ffe` |
| 175.8 | 1 | 1 | 0.0 | 1 | `a84a850cc9de4f039e286c6f470c75a0` |
| 176.8 | 1 | 1 | 0.0 | 0 | `4409bb2a969240aab460d8b4c3bccd9b` |
| 177.8 | 1 | 1 | 0.0 | 0 | `7160fdb65f26408d8350ff0a97e4d36e` |
| 178.8 | 1 | 1 | 0.0 | 0 | `b97efb2ba2de43cd8e064ae54164f7f6` |
| 180.0 | 1 | 1 | 0.0 | 0 | `65341f3dfb5b45da97b9dda091b903f6` |
| 181.0 | 1 | 1 | 0.0 | 0 | `2355ddb5f521456dae8ca5429f010be1` |
| 182.0 | 1 | 1 | 0.0 | 0 | `4bb357811c1b4be5aa0cb25f6a502b3d` |
| 183.0 | 1 | 1 | 0.0 | 0 | `91c24fea00e541a1a20084dc0b9a73e1` |
| 184.0 | 1 | 1 | 0.0 | 0 | `199a4818133241019664f2ab050c8c3e` |
| 185.0 | 1 | 1 | 0.0 | 0 | `b48b604ca0ef4b8b9d32e202beacc98c` |
| 186.0 | 1 | 1 | 0.0 | 0 | `b9916654f3cc43a9b4c029d8a832f563` |
| 187.0 | 0 | 1 | 0.0 | -1 | `0c9f5f710ef74b1699a5f91b5f4c7ad4` |
| 188.0 | 0 | 1 | 0.0 | 0 | `8800eaeff1ec41b59e91c89dfafb2a6d` |
| 189.0 | 0 | 1 | 0.0 | 0 | `85682f0fab6642019e1571d29dbb0818` |
| 190.0 | 0 | 1 | 0.0 | 0 | `67afa28b5deb44f1b1f5dcbdef072d97` |
| 191.0 | 0 | 1 | 0.0 | 0 | `ddcf92d8f23c471daa3fe9114b2043a9` |
| 192.2 | 1 | 1 | 0.0 | 1 | `f9b79301d70a49ab884e51a9e8b47d71` |
| 193.2 | 1 | 1 | 0.0 | 0 | `7fc38c6a140e482c9ab7d58a9b37e301` |
| 194.2 | 1 | 1 | 0.0 | 0 | `900b56ae8a8048c590f4b498540eacff` |
| 195.2 | 1 | 1 | 0.0 | 0 | `82732ef5ec7b4a0a9782b1f896896eac` |
| 196.4 | 1 | 1 | 0.0 | 0 | `f9085e852c5040df863e5cc830a822a8` |
| 197.4 | 1 | 1 | 0.0 | 0 | `ae8fdc9d2a9c43489db9cee83ede09f1` |
| 198.4 | 1 | 1 | 0.0 | 0 | `fa0e0617dc52435ca175248437a803e7` |
| 199.4 | 1 | 1 | 0.0 | 0 | `50a27b3ea1d34bc8b5689e712e3cb106` |
| 200.4 | 1 | 1 | 0.0 | 0 | `44d8defd164e4f55be94e9ff8099fc3e` |
| 201.4 | 1 | 1 | 0.0 | 0 | `a4b58e3b3c46424ea9d24f43299cfc80` |
| 202.4 | 1 | 1 | 0.0 | 0 | `9bf55de991ef450384fd45fda2adc724` |
| 203.4 | 1 | 1 | 0.0 | 0 | `9d717b0af6bd4d07bf439fb525f7ce4c` |
| 204.4 | 1 | 1 | 0.0 | 0 | `44d40cab10134571adf64e852df0305a` |
| 205.4 | 0 | 1 | 0.0 | -1 | `4e01ee5928944a108dd135eef51a0215` |
| 206.4 | 0 | 1 | 0.0 | 0 | `596b6b83589c44569f93164aed0b5e64` |
| 207.4 | 0 | 1 | 0.0 | 0 | `59b5f18b37984066a04ebf7f543f69bb` |
| 208.4 | 0 | 1 | 0.0 | 0 | `908fe1203a854b438314ec148340713c` |
| 209.4 | 0 | 1 | 0.0 | 0 | `fa3a6fc487464c20be35041080563259` |
| 210.6 | 0 | 1 | 0.0 | 0 | `ffd82a70fa364035b70477e0c944d3b7` |
| 211.6 | 1 | 1 | 0.0 | 1 | `ee63fdeefc2047ce9c20f701fad2ed91` |
| 212.6 | 1 | 1 | 0.0 | 0 | `1a7e7656eaa6444fa8e7419c01fbd068` |
| 213.6 | 1 | 1 | 0.0 | 0 | `56d8837f12964e8185056b364e1e75a8` |
| 214.6 | 1 | 1 | 0.0 | 0 | `a04e04cbc09c41d8a92f39e7bd7d76ef` |
| 215.8 | 1 | 1 | 0.0 | 0 | `cb110e573de84e50865c4aea2d84c57c` |
| 216.8 | 1 | 1 | 0.0 | 0 | `130ca21012cc4007866b9d330d6ad1f5` |
| 217.8 | 1 | 1 | 0.0 | 0 | `3c4e5bb8264c45c3b1d78d7f36df5e0f` |
| 218.8 | 1 | 1 | 0.0 | 0 | `facd162692124e1788c76cff8ed929eb` |
| 219.8 | 1 | 1 | 0.0 | 0 | `779170fedd0f470d9f9445240e5a88db` |
| 220.8 | 1 | 1 | 0.0 | 0 | `7ff2972b72494932ad55715c0d01ff7e` |
| 221.8 | 0 | 1 | 0.0 | -1 | `026fcf9e1da841d38266ec9f0de1047c` |
| 222.8 | 0 | 1 | 0.0 | 0 | `8786725542784a2680612e1d541f882b` |
| 223.8 | 0 | 1 | 0.0 | 0 | `12fae007016b4fa699382b1dc380eef8` |
| 224.8 | 0 | 1 | 0.0 | 0 | `0d971bf5d94e476f8fe7e54ebf665de7` |
| 225.8 | 0 | 1 | 0.0 | 0 | `c4c5f9d05d254c13bc67764b0bb8f5fa` |
| 226.8 | 0 | 1 | 0.0 | 0 | `a06707dc627a48779482f76e195e9797` |
| 228.0 | 1 | 1 | 0.0 | 1 | `044b6bfc09f444789864860a7715c9d7` |
| 229.0 | 1 | 1 | 0.0 | 0 | `249087091d8644a9b1a96964520554f2` |
| 230.0 | 1 | 1 | 0.0 | 0 | `51961dcff65942a39ab919a22a0b8ade` |
| 231.2 | 1 | 1 | 0.0 | 0 | `b01ed3f574bf4f7699020a4df567ad42` |
| 232.2 | 1 | 1 | 0.0 | 0 | `7c851a92ce584bfd8d698946f2aabfab` |
| 233.2 | 1 | 1 | 0.0 | 0 | `7560d1c708124fce90d71ccbb5704c87` |
| 234.2 | 1 | 1 | 0.0 | 0 | `af20313ea09f48eb9807f97827a585ed` |
| 235.2 | 1 | 1 | 0.0 | 0 | `819cef7a2a3340ea8a47d099ff9edc9e` |
| 236.2 | 1 | 1 | 0.0 | 0 | `6920bfaea56545628a766aded0407c66` |
| 237.2 | 1 | 1 | 0.0 | 0 | `7c7853384d54417da9fe1d3bc29d4ac6` |
| 238.2 | 1 | 1 | 0.0 | 0 | `4f3c7e80805844e6b1adb12d2976b9d9` |
| 239.2 | 0 | 1 | 0.0 | -1 | `ccfb7aed41dc4f4e85b6200235c99a79` |
| 240.2 | 0 | 1 | 0.0 | 0 | `100ee324343f4294920c895514270cda` |
| 241.2 | 0 | 1 | 0.0 | 0 | `ee0c67ceeedd464f9e11bb08f8ab378b` |
| 242.2 | 0 | 1 | 0.0 | 0 | `5b8fb34565ea43f6853436241253c8fb` |
| 243.2 | 0 | 1 | 0.0 | 0 | `9618a7f0f7e5496e98330ee0c401bbd1` |
| 244.4 | 1 | 1 | 0.0 | 1 | `e02a8d10524d47e8a6a207f2f5e7f0f0` |
| 245.4 | 1 | 1 | 0.0 | 0 | `538aaf7cb282428c96791c60f5af01c7` |
| 246.4 | 1 | 1 | 0.0 | 0 | `2f411a34066d42798933c43ba04aaa15` |
| 247.6 | 1 | 1 | 0.0 | 0 | `c62b6cb9a6674499b9ab66352b6b9441` |
| 248.6 | 1 | 1 | 0.0 | 0 | `3814dd3f2bbf4110bb09dfe910ad51b7` |
| 249.6 | 1 | 1 | 0.0 | 0 | `f4713d2e2b974342bd27c514a6127094` |
| 250.6 | 1 | 1 | 0.0 | 0 | `dc460195b7cd465688472ecb599f0960` |
| 251.6 | 1 | 1 | 0.0 | 0 | `c57f2dcc88c5400abb476122205e0f88` |
| 252.6 | 1 | 1 | 0.0 | 0 | `2b35e49e93234beeafcfda26cdf5a2f2` |
| 253.6 | 1 | 1 | 0.0 | 0 | `62d33c61beda4acbb94200487a679c44` |
| 254.6 | 1 | 1 | 0.0 | 0 | `9303ada03a4f4cf8b6224f0d54b847d4` |
| 255.6 | 1 | 1 | 0.0 | 0 | `d433b23842504134bc0ae2c45c8388f3` |
| 256.6 | 1 | 1 | 0.0 | 0 | `d6dd33924e454fe6a013025436ea6302` |
| 257.6 | 0 | 1 | 0.0 | -1 | `79b1c8c2723d4211a116c5ad04831621` |
| 258.6 | 0 | 1 | 0.0 | 0 | `f3a035738cb5470a8eb10f9f2514ff7e` |
| 259.6 | 0 | 1 | 0.0 | 0 | `bfbe28a81764441db44127a03ee3d8fd` |
| 260.6 | 0 | 1 | 0.0 | 0 | `20b9d566004b4b5682ef729de05cb7cd` |
| 261.6 | 0 | 1 | 0.0 | 0 | `a3981ba19c0241959e83e3457c3e6f69` |
| 262.8 | 0 | 1 | 0.0 | 0 | `2eb517e452a74ff5a4b9b2b12e23511e` |
| 263.8 | 1 | 1 | 0.0 | 1 | `f2b1e4bd73d94892afcc69856e7745e8` |
| 264.8 | 1 | 1 | 0.0 | 0 | `71b9841e0b354080aa57994c15a9037b` |
| 265.8 | 1 | 1 | 0.0 | 0 | `106831299f554545b65cf47a4459a6e8` |
| 266.8 | 1 | 1 | 0.0 | 0 | `ebee7ff28d65442e8b473aad4daabf2a` |
| 268.0 | 1 | 1 | 0.0 | 0 | `3ce02b43d70f44c1a32da8770a2878a9` |
| 269.0 | 1 | 1 | 0.0 | 0 | `b33f383d21234b2693a8e6da7d5b22d9` |
| 270.0 | 1 | 1 | 0.0 | 0 | `bbe0591aa2b04d7a8da99bb00e357646` |
| 271.0 | 1 | 1 | 0.0 | 0 | `fea4a9d8e50c48a48ec319e4d846c90e` |
| 272.0 | 1 | 1 | 0.0 | 0 | `4b1ba1f15fd443c483af4f2f73e18588` |
| 273.0 | 1 | 1 | 0.0 | 0 | `ffa43096514c4d5fb25b6efb46fd423b` |
| 274.0 | 0 | 1 | 0.0 | -1 | `03c8a765edd2429383c715bf7b7a92e9` |
| 275.0 | 0 | 1 | 0.0 | 0 | `4f4d6315fe3447468115c6adb0f9ccbb` |
| 276.0 | 0 | 1 | 0.0 | 0 | `1a0198c595e34d6e9e5de6fb22c5cbc0` |
| 277.0 | 0 | 1 | 0.0 | 0 | `d2e5524b7af842b8af5d4366d32a1f61` |
| 278.0 | 0 | 1 | 0.0 | 0 | `5dd55664cd3643d6b130e382faa9875a` |
| 279.0 | 0 | 1 | 0.0 | 0 | `df297a78fe1b48b381199de342ba28b5` |
| 280.2 | 1 | 1 | 0.0 | 1 | `54bcd6b9ca8d4451a34fa066d4489fc3` |
| 281.2 | 1 | 1 | 0.0 | 0 | `42f945b6b97847cbaedd9232b2ba59b9` |
| 282.2 | 1 | 1 | 0.0 | 0 | `0c98ebeb50414d6485a7a0237c125a1a` |
| 283.4 | 1 | 1 | 0.0 | 0 | `4beaca5451e4429186555f48f8e03514` |
| 284.4 | 1 | 1 | 0.0 | 0 | `ec573100c94d4cb6915b6e89f5d602f8` |
| 285.4 | 1 | 1 | 0.0 | 0 | `3eb586c0f4e04aabb1eede34a1e83d58` |
| 286.4 | 1 | 1 | 0.0 | 0 | `0e054ca3413341b5a46956804c5f14e3` |
| 287.4 | 1 | 1 | 0.0 | 0 | `f09366209f3d4db2ab0a00bcfec8713f` |
| 288.4 | 1 | 1 | 0.0 | 0 | `1af6a3b67bbc4b0f9e55958136f622ee` |
| 289.4 | 1 | 1 | 0.0 | 0 | `cc6a4092c90e49ba8baebbeda7449965` |
| 290.4 | 1 | 1 | 0.0 | 0 | `5b82d2abe54b476ca179e60fe2bd762f` |
| 291.4 | 1 | 1 | 0.0 | 0 | `64dfccc81bd64ca3bba3c5c96b5f5dec` |
| 292.4 | 1 | 1 | 0.0 | 0 | `2ec83e23fb3f4198a4aa1c37d40b0372` |
| 293.4 | 0 | 1 | 0.0 | -1 | `4e6721082a274610ab4e1dc953a5d46f` |
| 294.4 | 0 | 1 | 0.0 | 0 | `36e0996fce9b491db921caf35678aeb3` |
| 295.4 | 0 | 1 | 0.0 | 0 | `6e837dfdc07943699131d4d4626458a1` |
| 296.4 | 0 | 1 | 0.0 | 0 | `9fa8c01abcbb4f88b2e0b70cdeb51d2a` |
| 297.4 | 0 | 1 | 0.0 | 0 | `693a6d4eac6d4ba3a2c857b8807f00bd` |
| 298.6 | 1 | 1 | 0.0 | 1 | `53bcff34ccec41a9a67de3d0a92202a2` |
| 299.6 | 1 | 1 | 0.0 | 0 | `af6b40147f5048de8c877cdc748690f4` |
| 300.0 | 1 | 1 | 0.0 | 0 | `bc3b69ba18b641bda85915a472ce2a83` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=1427
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1498 | 0.008455272880868548 / 0.034436813002685085 | 1483 / 15 | 1498 / 0 | 1498 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1498 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/1498 | 0.0% | no attributable action-effect or objective-progress evidence (1498) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 0 / 0 | 66 | 0 | 29.0 | 0 |
| 30.0–60.0 | 150 | 0 / 0 | 75 | 0 | 30.0 | 0 |
| 60.0–90.0 | 150 | 0 / 0 | 75 | 0 | 30.0 | 0 |
| 90.0–120.0 | 150 | 0 / 0 | 75 | 0 | 0.0 | 0 |
| 120.0–150.0 | 150 | 0 / 0 | 75 | 0 | 0.0 | 0 |
| 150.0–180.0 | 150 | 0 / 0 | 75 | 0 | 0.0 | 0 |
| 180.0–210.0 | 150 | 0 / 0 | 75 | 0 | 0.0 | 0 |
| 210.0–240.0 | 150 | 0 / 0 | 75 | 0 | 0.0 | 0 |
| 240.0–270.0 | 150 | 0 / 0 | 75 | 0 | 0.0 | 0 |
| 270.0–300.0 | 150 | 0 / 0 | 75 | 0 | 0.0 | 0 |
| 300.0–300.5454367409984 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `1eb9e68c235241b097c1718f3d8bd105` |
| 1.2 | 1 | 1 | 0.0016666666666666668 | 1 | `042d33148b6243ecba31aa238a3aa0b8` |
| 2.2 | 2 | 2 | 0.0033333333333333335 | 1 | `c334eb819919422d930de51d1e0297f8` |
| 3.2 | 3 | 3 | 0.005 | 1 | `22be871c319f4d548d046ef60b1fe886` |
| 4.4 | 4 | 4 | 0.006666666666666667 | 1 | `f7bf5733b61b491c807f00ed02c7ec3c` |
| 5.4 | 5 | 5 | 0.008333333333333333 | 1 | `cd23256c80684daa9a11c1044b24f9ef` |
| 6.4 | 6 | 6 | 0.01 | 1 | `cf8a3ab534734812b4bca7102b62da67` |
| 7.4 | 7 | 7 | 0.011666666666666667 | 1 | `623a1ea39ed641288b883e508d490921` |
| 8.4 | 8 | 8 | 0.013333333333333334 | 1 | `e07071878b8842c18aa64f648cd69bfd` |
| 9.4 | 9 | 9 | 0.015 | 1 | `9f04ac26f9bb49b485caf83eb5f222d2` |
| 10.4 | 10 | 10 | 0.016666666666666666 | 1 | `1832a34582cc4e2b84ffda585525f2f6` |
| 11.4 | 11 | 11 | 0.018333333333333333 | 1 | `c1f475636e01459b9b11cc23059f89aa` |
| 12.4 | 12 | 12 | 0.02 | 1 | `bf944fb4e05c46ac95734855f3b251d9` |
| 13.4 | 13 | 13 | 0.021666666666666667 | 1 | `b41f3e717560480a933599afb51d8db9` |
| 14.4 | 14 | 14 | 0.023333333333333334 | 1 | `4839c6e7c48f4e2b82b053abdc80f941` |
| 15.4 | 15 | 15 | 0.025 | 1 | `40c1b97d3cd04f1fa8763289703b2589` |
| 16.4 | 16 | 16 | 0.02666666666666667 | 1 | `700d807295c3413784c2926858a759ed` |
| 17.4 | 17 | 17 | 0.028333333333333332 | 1 | `01005ceebdb240b59c39819011b7aea3` |
| 18.4 | 18 | 18 | 0.03 | 1 | `6fd627b6fb7f49018fcc6ccd285a563d` |
| 19.4 | 19 | 19 | 0.03166666666666667 | 1 | `25b86062d554453c828799663984bc7f` |
| 20.4 | 20 | 20 | 0.03333333333333333 | 1 | `1419dfe96bc646f6a35d25a52e1ab29f` |
| 21.4 | 21 | 21 | 0.035 | 1 | `9bea7c7dee1546a5aa2afe8fd4aa3045` |
| 22.4 | 22 | 22 | 0.03666666666666667 | 1 | `04878db7c93f43a3b665e51fc9fc94a7` |
| 23.4 | 23 | 23 | 0.03833333333333333 | 1 | `61ccbfc7e4d24b15b011e493c54269a7` |
| 24.4 | 24 | 24 | 0.04 | 1 | `c079dcdc69354c5e8953d7bc56844169` |
| 25.4 | 25 | 25 | 0.041666666666666664 | 1 | `8ca7bd89dee94629905eb166834449ac` |
| 26.4 | 26 | 26 | 0.043333333333333335 | 1 | `361bd313bfa54ed8979d3cc1bd79aff5` |
| 27.4 | 27 | 27 | 0.045 | 1 | `0a751cb625a54cac8ba20c3b501f1781` |
| 28.4 | 28 | 28 | 0.04666666666666667 | 1 | `8d59d6cb30454426ab61f1e1723d7802` |
| 29.4 | 29 | 29 | 0.04833333333333333 | 1 | `f58a94919e814a00a246797222664897` |
| 30.4 | 30 | 30 | 0.05 | 1 | `471036fd7e48459cb73d0795f8e5c6de` |
| 31.4 | 31 | 31 | 0.051666666666666666 | 1 | `1b4e8b51b491439dac0e7a1c8b03aa32` |
| 32.4 | 32 | 32 | 0.05333333333333334 | 1 | `196a6aaa2c8143d1a50b69fbd16d7979` |
| 33.4 | 33 | 33 | 0.055 | 1 | `2d43a956853b4f96b1b0c503ea8e5867` |
| 34.4 | 34 | 34 | 0.056666666666666664 | 1 | `a24b6e3497ed4f2784b14418482bc930` |
| 35.4 | 35 | 35 | 0.058333333333333334 | 1 | `5acb56cc82b840988b96fa669ffc1736` |
| 36.4 | 36 | 36 | 0.06 | 1 | `a5df3d17e0c746bab1011d38adcee94f` |
| 37.4 | 37 | 37 | 0.06166666666666667 | 1 | `a6e43b75c5634c56a9e85d9f495e59fa` |
| 38.4 | 38 | 38 | 0.06333333333333334 | 1 | `db3bff41e1264a8eb7470c4bbbe7e783` |
| 39.4 | 39 | 39 | 0.065 | 1 | `a7cef31c896240c5a20df3d9e6d7f061` |
| 40.4 | 40 | 40 | 0.06666666666666667 | 1 | `1141c0b59ae7417a91d1b57a336e6e3e` |
| 41.4 | 41 | 41 | 0.06833333333333333 | 1 | `0a4aa58358c04fc896f0fecf735ea989` |
| 42.4 | 42 | 42 | 0.07 | 1 | `68114ebdbb0b45008e361a1e4fe350de` |
| 43.4 | 43 | 43 | 0.07166666666666667 | 1 | `03be24bb1dd540e1afe0ebf3514dbdb6` |
| 44.4 | 44 | 44 | 0.07333333333333333 | 1 | `dc94d47887b149a9af3a8dc5b988da0d` |
| 45.4 | 45 | 45 | 0.075 | 1 | `262a63c31d334053bc64939f28733c12` |
| 46.4 | 46 | 46 | 0.07666666666666666 | 1 | `cd6fc6b6004d4e6fb5a94d361b606532` |
| 47.4 | 47 | 47 | 0.07833333333333334 | 1 | `63c781d252cf4049962e65f918db9326` |
| 48.4 | 48 | 48 | 0.08 | 1 | `399b43dd4f644bf28f272ae8ae9170e0` |
| 49.4 | 49 | 49 | 0.08166666666666667 | 1 | `4dc0fef8b67d416582bcf7c64dd16d67` |
| 50.4 | 50 | 50 | 0.08333333333333333 | 1 | `d788cf55330248bd9d64aafcc3e2467e` |
| 51.4 | 51 | 51 | 0.085 | 1 | `7fdbceb2afb24bb7bf7e0c604d3fecdf` |
| 52.4 | 52 | 52 | 0.08666666666666667 | 1 | `bc5ac16ee41949089a40dd371adcc79c` |
| 53.4 | 53 | 53 | 0.08833333333333333 | 1 | `ecf24427dad94fc4bb8f2467af33ec4f` |
| 54.4 | 54 | 54 | 0.09 | 1 | `063a7e02e1d3412b90f85ca9c15cfb1b` |
| 55.4 | 55 | 55 | 0.09166666666666666 | 1 | `932f1c5f8c1946e4bd6b2fd474e64669` |
| 56.4 | 56 | 56 | 0.09333333333333334 | 1 | `c2afb843a1e24b7bacf2e00d090008d7` |
| 57.4 | 57 | 57 | 0.095 | 1 | `866c430b59da435aab6bbb78f717ddb4` |
| 58.4 | 58 | 58 | 0.09666666666666666 | 1 | `a8d34363a0544b2586547907dd614a5b` |
| 59.4 | 59 | 59 | 0.09833333333333333 | 1 | `dccc4def33784d6bad4e2d6f524f3a5a` |
| 60.4 | 60 | 60 | 0.1 | 1 | `a2be53a0714b4304a0320b6be801e72e` |
| 61.4 | 61 | 61 | 0.10166666666666667 | 1 | `65e28760056a47ee805f2c85adefa940` |
| 62.4 | 62 | 62 | 0.10333333333333333 | 1 | `6d674c6aeb2b45de955b7ba61326e72b` |
| 63.4 | 63 | 63 | 0.105 | 1 | `f6895a3e2a9943a7ba98156e7a10b7be` |
| 64.4 | 64 | 64 | 0.10666666666666667 | 1 | `d011bcacade248b7a7de5d814e13bd1b` |
| 65.4 | 65 | 65 | 0.10833333333333334 | 1 | `a4a384f5460f4699b542b0a1d775625f` |
| 66.4 | 66 | 66 | 0.11 | 1 | `c2704f61d50443aab2aa342f33b34c1c` |
| 67.4 | 67 | 67 | 0.11166666666666666 | 1 | `f7bbabc38efa48ef9c7eb56d9b4c0e5c` |
| 68.4 | 68 | 68 | 0.11333333333333333 | 1 | `dba6bb4d03c548c48f7a841bd079205c` |
| 69.4 | 69 | 69 | 0.115 | 1 | `64e8defd2f32446b9801051ff09db739` |
| 70.4 | 70 | 70 | 0.11666666666666667 | 1 | `b2da53d734d94679b27c71f425986ae6` |
| 71.4 | 71 | 71 | 0.11833333333333333 | 1 | `c4b5c22bfde74c279ed235c2c5e58c89` |
| 72.4 | 72 | 72 | 0.12 | 1 | `d19720b13b994665946f051998dd3881` |
| 73.4 | 73 | 73 | 0.12166666666666667 | 1 | `dc33d85611214eff9acc887a486c6f18` |
| 74.4 | 74 | 74 | 0.12333333333333334 | 1 | `92e3a54bab2a4f29b8aa7d1b966697ae` |
| 75.4 | 75 | 75 | 0.125 | 1 | `9a744026407645cca51c2b2530f25d44` |
| 76.4 | 76 | 76 | 0.12666666666666668 | 1 | `409acc315cfe41bda438b9049bf9e717` |
| 77.4 | 77 | 77 | 0.12833333333333333 | 1 | `5676a40079f740759db178d6b6a34a78` |
| 78.4 | 78 | 78 | 0.13 | 1 | `510ebbd264294791b30f5adef7f59fdc` |
| 79.4 | 79 | 79 | 0.13166666666666665 | 1 | `f08c1c9a8a074cf9b2d86efeeb830e0e` |
| 80.4 | 80 | 80 | 0.13333333333333333 | 1 | `17188dfbdcdd4e0f826b3a92f5e570c7` |
| 81.4 | 81 | 81 | 0.135 | 1 | `294844345843429c8ca9d3dfc83423c4` |
| 82.4 | 82 | 82 | 0.13666666666666666 | 1 | `f2b95c0e3d8748f0a511331dfbfb8091` |
| 83.4 | 83 | 83 | 0.13833333333333334 | 1 | `01ca5c78a9cd4aab8a5a87f5515b7aa2` |
| 84.4 | 84 | 84 | 0.14 | 1 | `031487c08b0e4658aa0238e8c24eb7c0` |
| 85.4 | 85 | 85 | 0.14166666666666666 | 1 | `6dd43d7e0d07469d864c16a0c01ecc9d` |
| 86.4 | 86 | 86 | 0.14333333333333334 | 1 | `d84e1c7624d44fa9ae4dfa4d5b314a1c` |
| 87.4 | 87 | 87 | 0.145 | 1 | `5b6ee158f49941ea8e251c899f5f03ea` |
| 88.4 | 88 | 88 | 0.14666666666666667 | 1 | `94b7cff048ae44069fb2593b1317e16e` |
| 89.4 | 89 | 89 | 0.14833333333333334 | 1 | `b91d27fe2c7b423b8849355c74f5e931` |
| 90.4 | 89 | 89 | 0.14833333333333334 | 0 | `d37c762072ce40849614391b8366cf6d` |
| 91.4 | 89 | 89 | 0.14833333333333334 | 0 | `da4b72c50b1d4944b448fc4b977f5cbd` |
| 92.4 | 89 | 89 | 0.14833333333333334 | 0 | `be3b411e45004cc28bc2b1ac3f50be1e` |
| 93.4 | 89 | 89 | 0.14833333333333334 | 0 | `a565bc10d74642b9bf6d4cd5dad623a3` |
| 94.4 | 89 | 89 | 0.14833333333333334 | 0 | `8f636245154f4446a60048e07e33e973` |
| 95.4 | 89 | 89 | 0.14833333333333334 | 0 | `f9568a9a4d5d40e68a1574118e4ee6a5` |
| 96.4 | 89 | 89 | 0.14833333333333334 | 0 | `b68cf8ecf77141378bf9c72c4adf3393` |
| 97.4 | 89 | 89 | 0.14833333333333334 | 0 | `e804896a8517405a871bf3fb64811cfe` |
| 98.4 | 89 | 89 | 0.14833333333333334 | 0 | `33990787bb8f4b17b7cdf5c5caef325d` |
| 99.4 | 89 | 89 | 0.14833333333333334 | 0 | `f43bb89679984d05b1a1630fab8797b0` |
| 100.4 | 89 | 89 | 0.14833333333333334 | 0 | `d063e2333e554bac99667311fa57f2a9` |
| 101.4 | 89 | 89 | 0.14833333333333334 | 0 | `3b92f105fa8346bdb87b6211ecb9f2dd` |
| 102.4 | 89 | 89 | 0.14833333333333334 | 0 | `d2254ad0b4d6436c98742417ef945de6` |
| 103.4 | 89 | 89 | 0.14833333333333334 | 0 | `148a83082e264f86911f9c3c1257480f` |
| 104.4 | 89 | 89 | 0.14833333333333334 | 0 | `8c3e53e9a66d4ca599bd814bc2ed958d` |
| 105.4 | 89 | 89 | 0.14833333333333334 | 0 | `ffa41f75fd914067ad1b2dad307e0bbf` |
| 106.4 | 89 | 89 | 0.14833333333333334 | 0 | `d8b669c016484165b6ae76cba017c4ac` |
| 107.4 | 89 | 89 | 0.14833333333333334 | 0 | `f4f58b25cc414334b137fc66c0d567c9` |
| 108.4 | 89 | 89 | 0.14833333333333334 | 0 | `f70ee0e086234b2292e60e1735049818` |
| 109.4 | 89 | 89 | 0.14833333333333334 | 0 | `f0a930d5abb140a892af8148a2ef91f2` |
| 110.4 | 89 | 89 | 0.14833333333333334 | 0 | `a7983961bee94d00a8646ddb171ebcb6` |
| 111.4 | 89 | 89 | 0.14833333333333334 | 0 | `3843d44ba84f430b91209656c0084dbb` |
| 112.4 | 89 | 89 | 0.14833333333333334 | 0 | `521f121672cb4f348963abbb0bb42fdc` |
| 113.4 | 89 | 89 | 0.14833333333333334 | 0 | `b88281a05fa5448f97c0a71a870da712` |
| 114.4 | 89 | 89 | 0.14833333333333334 | 0 | `a500e875bd0a4428b6b193c047a6f623` |
| 115.4 | 89 | 89 | 0.14833333333333334 | 0 | `2f96c9329ce545d2a9b31895dd2ed85a` |
| 116.4 | 89 | 89 | 0.14833333333333334 | 0 | `9a7e994474f5418591f15fa7a26b15fb` |
| 117.4 | 89 | 89 | 0.14833333333333334 | 0 | `fbf5a108ad2e4adc8b4793addb745330` |
| 118.4 | 89 | 89 | 0.14833333333333334 | 0 | `459fc2f164a1443eae0943b2a4e3ca96` |
| 119.4 | 89 | 89 | 0.14833333333333334 | 0 | `ffa22936137947a7a9ba7140e2a8413c` |
| 120.4 | 89 | 89 | 0.14833333333333334 | 0 | `022c66021d88477894de56e9c152b0ca` |
| 121.4 | 89 | 89 | 0.14833333333333334 | 0 | `04db04e5e80e4cc1989dfee2f24815fd` |
| 122.4 | 89 | 89 | 0.14833333333333334 | 0 | `664c935a6a604d4c8a1e47a4fa916e1a` |
| 123.4 | 89 | 89 | 0.14833333333333334 | 0 | `4e5d8e642dfa4d06a7763edc1fab15f8` |
| 124.4 | 89 | 89 | 0.14833333333333334 | 0 | `606e176e7be145b8a812328bfbc87842` |
| 125.4 | 89 | 89 | 0.14833333333333334 | 0 | `76d961ada04b4b43b99fb632ab71ba0a` |
| 126.4 | 89 | 89 | 0.14833333333333334 | 0 | `98867a3f3c1048feacc162132732ea32` |
| 127.4 | 89 | 89 | 0.14833333333333334 | 0 | `4b702beb4b204f25a80c2688dc3a562f` |
| 128.4 | 89 | 89 | 0.14833333333333334 | 0 | `4d171bc036174d50a4394d588d66205a` |
| 129.4 | 89 | 89 | 0.14833333333333334 | 0 | `82859269c81e4cb694faf59fc6e18ea9` |
| 130.4 | 89 | 89 | 0.14833333333333334 | 0 | `b32d4f37f2624f5186d51ab3f13e731e` |
| 131.4 | 89 | 89 | 0.14833333333333334 | 0 | `95bb4cf6c2a040fb8ba477563fa0a2de` |
| 132.4 | 89 | 89 | 0.14833333333333334 | 0 | `2e4db7fba84148598965202e6dc4c130` |
| 133.4 | 89 | 89 | 0.14833333333333334 | 0 | `8d95c0ca74114e728288aaff90e77f27` |
| 134.4 | 89 | 89 | 0.14833333333333334 | 0 | `2abd11e79dcc4d4b9ec673f7c462f9cf` |
| 135.4 | 89 | 89 | 0.14833333333333334 | 0 | `e2b391ebdd2a4440834cff5522a3c22c` |
| 136.4 | 89 | 89 | 0.14833333333333334 | 0 | `f50c079dd8b64c90ae1180f1875452bb` |
| 137.4 | 89 | 89 | 0.14833333333333334 | 0 | `b5cb5cf838c24cf185c42cc0fe106bf9` |
| 138.4 | 89 | 89 | 0.14833333333333334 | 0 | `54969720339a4bb5b22c78e1711a1f09` |
| 139.4 | 89 | 89 | 0.14833333333333334 | 0 | `a8f4f0a72d1349728379469f48312c2b` |
| 140.4 | 89 | 89 | 0.14833333333333334 | 0 | `eda17baf9c9b4af18ed67b67eb2249fd` |
| 141.4 | 89 | 89 | 0.14833333333333334 | 0 | `896ee893fafb436c9295e0b7b353159c` |
| 142.4 | 89 | 89 | 0.14833333333333334 | 0 | `c50b04d2d41a4f0e9a3c4a086f8d4a36` |
| 143.4 | 89 | 89 | 0.14833333333333334 | 0 | `46542afaf9dc4e7eb090f18d136cc4f4` |
| 144.4 | 89 | 89 | 0.14833333333333334 | 0 | `1ca0c47a61ed4643879621037b07da9c` |
| 145.4 | 89 | 89 | 0.14833333333333334 | 0 | `5f1422b4817a4a5c856ed2697c6b11c5` |
| 146.4 | 89 | 89 | 0.14833333333333334 | 0 | `ece59882efe74b0cadcb11b8cdc6267e` |
| 147.4 | 89 | 89 | 0.14833333333333334 | 0 | `cc6f4020213b42b69a9c5ea0523171db` |
| 148.4 | 89 | 89 | 0.14833333333333334 | 0 | `647469066f8f471ab57a44934dcd4592` |
| 149.4 | 89 | 89 | 0.14833333333333334 | 0 | `4bfdf3df19b34ee8bb14601f71d1daaf` |
| 150.4 | 89 | 89 | 0.14833333333333334 | 0 | `2638378abf8d4ec7aa2c3f97a91cba7f` |
| 151.4 | 89 | 89 | 0.14833333333333334 | 0 | `c19f8caf4e3348df89c72403367da65f` |
| 152.4 | 89 | 89 | 0.14833333333333334 | 0 | `8d1621c70a644c58a4d6568919fa675f` |
| 153.4 | 89 | 89 | 0.14833333333333334 | 0 | `e3db7cab71194c738b52456dd671b8ee` |
| 154.4 | 89 | 89 | 0.14833333333333334 | 0 | `d5726ca8c8db41ee93875f3199b9bf59` |
| 155.4 | 89 | 89 | 0.14833333333333334 | 0 | `0eb3da847ecc47c7b7c7cf26db68370e` |
| 156.4 | 89 | 89 | 0.14833333333333334 | 0 | `26b72d302137402dbc1f94f7c5145c91` |
| 157.4 | 89 | 89 | 0.14833333333333334 | 0 | `7381c342af6649cc96941e20953402a8` |
| 158.4 | 89 | 89 | 0.14833333333333334 | 0 | `115abc75b4184769ac23067d7e72d41e` |
| 159.4 | 89 | 89 | 0.14833333333333334 | 0 | `c93d62a576de4762b5ab4e950e124bae` |
| 160.4 | 89 | 89 | 0.14833333333333334 | 0 | `b794fbd4939a429b818b4f90e3bf6d28` |
| 161.4 | 89 | 89 | 0.14833333333333334 | 0 | `7c25e403e1f2467184c11996bfe21705` |
| 162.4 | 89 | 89 | 0.14833333333333334 | 0 | `66518a319d674cd58e0a1fa2373b0ca7` |
| 163.4 | 89 | 89 | 0.14833333333333334 | 0 | `d0f7b0b6a7ea4aceaee14e97ddd7c6b8` |
| 164.4 | 89 | 89 | 0.14833333333333334 | 0 | `3d8b96b7328f4fe79f932b8d25d4b748` |
| 165.4 | 89 | 89 | 0.14833333333333334 | 0 | `cadaede84eff41e289dc998e66d1ff2b` |
| 166.4 | 89 | 89 | 0.14833333333333334 | 0 | `80fd9f116cfe4e6c855d3287961cff53` |
| 167.4 | 89 | 89 | 0.14833333333333334 | 0 | `ef51baa56bed4b84a0cd38c9b5e38579` |
| 168.4 | 89 | 89 | 0.14833333333333334 | 0 | `eb38ba49e3734ffab304944b34074ef4` |
| 169.4 | 89 | 89 | 0.14833333333333334 | 0 | `37421ab58bc943bf8f56b85b00d94ec1` |
| 170.4 | 89 | 89 | 0.14833333333333334 | 0 | `932ff14e20b940cd809a5cdcbdc268d6` |
| 171.4 | 89 | 89 | 0.14833333333333334 | 0 | `ea663d1c1a6143839b9c713c3ceff0ba` |
| 172.4 | 89 | 89 | 0.14833333333333334 | 0 | `8186ca7266134290a1de1798a038e9ca` |
| 173.4 | 89 | 89 | 0.14833333333333334 | 0 | `a26b045c265643989ea41abad73e39c5` |
| 174.4 | 89 | 89 | 0.14833333333333334 | 0 | `8315d7599d864d6c917a84838ed690a3` |
| 175.4 | 89 | 89 | 0.14833333333333334 | 0 | `5c7dc305ddac46f2b183b0852672afe9` |
| 176.4 | 89 | 89 | 0.14833333333333334 | 0 | `d079e2150a874d6f93000fd9516bb9b9` |
| 177.4 | 89 | 89 | 0.14833333333333334 | 0 | `008a182ac2844744a94f6f8a316611aa` |
| 178.4 | 89 | 89 | 0.14833333333333334 | 0 | `36dc5fdc144f4b36b9f8c6b87fcebb05` |
| 179.4 | 89 | 89 | 0.14833333333333334 | 0 | `958eceb2b3ef4a6e9301b466e30b668d` |
| 180.4 | 89 | 89 | 0.14833333333333334 | 0 | `940a27fdb94d4cb6ac2626286157b6d9` |
| 181.4 | 89 | 89 | 0.14833333333333334 | 0 | `5d98dfc86aa54938b149ac495045cacc` |
| 182.4 | 89 | 89 | 0.14833333333333334 | 0 | `8084f674d1e94eac8b02f84eb241d433` |
| 183.4 | 89 | 89 | 0.14833333333333334 | 0 | `d645868941be444bb7fe87f54c4d83b9` |
| 184.4 | 89 | 89 | 0.14833333333333334 | 0 | `cdf59a7d39c1465b93eaad63f0ddf31f` |
| 185.4 | 89 | 89 | 0.14833333333333334 | 0 | `eb54833bb596408694dbe4820c8a3dae` |
| 186.4 | 89 | 89 | 0.14833333333333334 | 0 | `b6bcc9d7d595460bb09571897e0a05f1` |
| 187.4 | 89 | 89 | 0.14833333333333334 | 0 | `fff434bf45f84c11a109a612dafb398e` |
| 188.4 | 89 | 89 | 0.14833333333333334 | 0 | `027079b2e8504a31b9f3ff1839ff6c07` |
| 189.4 | 89 | 89 | 0.14833333333333334 | 0 | `9db79a02e9404a72a80ec40a64e57675` |
| 190.4 | 89 | 89 | 0.14833333333333334 | 0 | `11eb58266c444dc2bb952fff62e84fd8` |
| 191.4 | 89 | 89 | 0.14833333333333334 | 0 | `778592eea98849ac8e9a12dc51e31e40` |
| 192.4 | 89 | 89 | 0.14833333333333334 | 0 | `b0c6169395884035ba207be3350a0fcc` |
| 193.4 | 89 | 89 | 0.14833333333333334 | 0 | `25637262f5fb4fb59944ec57895ef32b` |
| 194.4 | 89 | 89 | 0.14833333333333334 | 0 | `ec7dc013753d4200aaea2334253bb2dd` |
| 195.4 | 89 | 89 | 0.14833333333333334 | 0 | `1372b48778f74eb3b332ffada16857cd` |
| 196.4 | 89 | 89 | 0.14833333333333334 | 0 | `13b53c16b80744f7a1c47452c8fc3b2d` |
| 197.4 | 89 | 89 | 0.14833333333333334 | 0 | `48baca15593044a5974ae2687a5b5d87` |
| 198.4 | 89 | 89 | 0.14833333333333334 | 0 | `d727a44e60a6419698f029ea3c746852` |
| 199.4 | 89 | 89 | 0.14833333333333334 | 0 | `4a85e22edc574e23876e845a8cd6effe` |
| 200.4 | 89 | 89 | 0.14833333333333334 | 0 | `77bff1ec6d0648d19f34317c4e4e7320` |
| 201.4 | 89 | 89 | 0.14833333333333334 | 0 | `302c489a8fe04814a3febdbd8e57694e` |
| 202.4 | 89 | 89 | 0.14833333333333334 | 0 | `c734b610e0384afe905941100cb18d1a` |
| 203.4 | 89 | 89 | 0.14833333333333334 | 0 | `bf8d04fe19bd4dbbba778911f399e638` |
| 204.4 | 89 | 89 | 0.14833333333333334 | 0 | `38dea412968b4e6f8a5e509d259e431a` |
| 205.4 | 89 | 89 | 0.14833333333333334 | 0 | `147b68b585e445be84e82f56d73f8d97` |
| 206.4 | 89 | 89 | 0.14833333333333334 | 0 | `40074ccde2414e7b8f8f04acceb597a6` |
| 207.4 | 89 | 89 | 0.14833333333333334 | 0 | `f9cd2edcd60242afb3a9ed7e5a86cdf8` |
| 208.4 | 89 | 89 | 0.14833333333333334 | 0 | `b77525dc3a904f25aa492f3349586b5e` |
| 209.4 | 89 | 89 | 0.14833333333333334 | 0 | `fe74977c09be4da78be620a47f262a5a` |
| 210.4 | 89 | 89 | 0.14833333333333334 | 0 | `ced66e8060d94d1687bf551204f1ac83` |
| 211.4 | 89 | 89 | 0.14833333333333334 | 0 | `e42dc13831dc48619c4efc6f175ff524` |
| 212.4 | 89 | 89 | 0.14833333333333334 | 0 | `0882cc9d65ea4fd79fd4ecda78aeff55` |
| 213.4 | 89 | 89 | 0.14833333333333334 | 0 | `510b5dd993f641e98d346dcf76da74b3` |
| 214.4 | 89 | 89 | 0.14833333333333334 | 0 | `991e61abc4ba41aab3cd40adf88b8bb8` |
| 215.4 | 89 | 89 | 0.14833333333333334 | 0 | `a9fd64abc4d64290bc6e8890eede33cb` |
| 216.4 | 89 | 89 | 0.14833333333333334 | 0 | `fa0bd79acac24725873594b52929e89c` |
| 217.4 | 89 | 89 | 0.14833333333333334 | 0 | `1bd107ee17604f148cb4200f650e0d49` |
| 218.4 | 89 | 89 | 0.14833333333333334 | 0 | `45fe516a78064c32aa964f6beb9ea671` |
| 219.4 | 89 | 89 | 0.14833333333333334 | 0 | `a537e339e9e746fbb21ab93c74dfdc0d` |
| 220.4 | 89 | 89 | 0.14833333333333334 | 0 | `907ecd11e8a346e19d4942ff7b7f0a5f` |
| 221.4 | 89 | 89 | 0.14833333333333334 | 0 | `0edc3fc38f1d417d913b77397bb6fa8f` |
| 222.4 | 89 | 89 | 0.14833333333333334 | 0 | `afff8478a9ce4c46b362908047c5c7f8` |
| 223.4 | 89 | 89 | 0.14833333333333334 | 0 | `6d9416030e214c2bb5845700c9f016fe` |
| 224.4 | 89 | 89 | 0.14833333333333334 | 0 | `2e2b40760f6242088457fe6a8a85845d` |
| 225.4 | 89 | 89 | 0.14833333333333334 | 0 | `17d96117b6f341a1bb3d115badd675bc` |
| 226.4 | 89 | 89 | 0.14833333333333334 | 0 | `cb2e72f99dd04559855fb8cdbfb48e2a` |
| 227.4 | 89 | 89 | 0.14833333333333334 | 0 | `104af3e7de304ab592dd16f0823e15e0` |
| 228.4 | 89 | 89 | 0.14833333333333334 | 0 | `845521b220d848d4b0f2d0392d84c30b` |
| 229.4 | 89 | 89 | 0.14833333333333334 | 0 | `72e86cf0b28e400fb56a9c52352cb07a` |
| 230.4 | 89 | 89 | 0.14833333333333334 | 0 | `bf57cb1eeca14d9ab50eb6e67deea861` |
| 231.4 | 89 | 89 | 0.14833333333333334 | 0 | `9d0023f454c74a47afc2e4c0d3e9f289` |
| 232.4 | 89 | 89 | 0.14833333333333334 | 0 | `0b9ac848c1c14de9bcfbb8bed623a614` |
| 233.4 | 89 | 89 | 0.14833333333333334 | 0 | `7f4416d3e68549b6b888d5f1b88c98ec` |
| 234.4 | 89 | 89 | 0.14833333333333334 | 0 | `a527437f497f4330bd0ca4ecb295c192` |
| 235.4 | 89 | 89 | 0.14833333333333334 | 0 | `06cd90e5bb8c4cb99d988a94beb37443` |
| 236.4 | 89 | 89 | 0.14833333333333334 | 0 | `71cc9c38a9bb4d5b9ed7ef4ea98dd774` |
| 237.4 | 89 | 89 | 0.14833333333333334 | 0 | `bbd1a1b0391c4af8a2f1a82be8fe1967` |
| 238.4 | 89 | 89 | 0.14833333333333334 | 0 | `d1c47d0fdd0d4c4b8df38634dffd1b9b` |
| 239.4 | 89 | 89 | 0.14833333333333334 | 0 | `0732d32e49004b59b624f6780b1d5a30` |
| 240.4 | 89 | 89 | 0.14833333333333334 | 0 | `f852d6ebc18c4e5980af41b4a5d5a8b5` |
| 241.4 | 89 | 89 | 0.14833333333333334 | 0 | `38c8cdffae7340f3bd4982e566d536f8` |
| 242.4 | 89 | 89 | 0.14833333333333334 | 0 | `7c49e12752a2439ba0ab8dd49dd11102` |
| 243.4 | 89 | 89 | 0.14833333333333334 | 0 | `749db952f9df4827b1d65778227ec564` |
| 244.4 | 89 | 89 | 0.14833333333333334 | 0 | `76478ebd2ca14bd58b97d8079b2891f0` |
| 245.4 | 89 | 89 | 0.14833333333333334 | 0 | `70aa6926eb99411faee5b3f712784bb7` |
| 246.4 | 89 | 89 | 0.14833333333333334 | 0 | `15ce19e2e54b467c88f1a4e73366ba81` |
| 247.4 | 89 | 89 | 0.14833333333333334 | 0 | `1837c1fcfe1c4aebaa81945d8d3a9221` |
| 248.4 | 89 | 89 | 0.14833333333333334 | 0 | `c84e00d38a854f84916f7b0f4fbf7c7e` |
| 249.4 | 89 | 89 | 0.14833333333333334 | 0 | `e9f6bff749f14eebaa016985a9b7cbea` |
| 250.4 | 89 | 89 | 0.14833333333333334 | 0 | `c993aa65762a46159a770f6463058065` |
| 251.4 | 89 | 89 | 0.14833333333333334 | 0 | `d1ea5d914a8b4f1fbff9c097a177734e` |
| 252.4 | 89 | 89 | 0.14833333333333334 | 0 | `f200c734b50843b287d60c86a78d6405` |
| 253.4 | 89 | 89 | 0.14833333333333334 | 0 | `a4fc9709aa334001b2050e3201a19deb` |
| 254.4 | 89 | 89 | 0.14833333333333334 | 0 | `6cca5e6b80d64978b49abe78d6d32c78` |
| 255.4 | 89 | 89 | 0.14833333333333334 | 0 | `d9b52b9b001e4ac69e6f455a2deb7729` |
| 256.4 | 89 | 89 | 0.14833333333333334 | 0 | `5e0ee06b44634eeca0e969e8c0046997` |
| 257.4 | 89 | 89 | 0.14833333333333334 | 0 | `381a5b2bc3524855a67ab78e00b330d1` |
| 258.4 | 89 | 89 | 0.14833333333333334 | 0 | `d99fcad1ac2741fc821169a28c1883d3` |
| 259.4 | 89 | 89 | 0.14833333333333334 | 0 | `5993a2a720ae4ad9b8266b4555787196` |
| 260.4 | 89 | 89 | 0.14833333333333334 | 0 | `0264991a991a4319bf0e55ee217e10b5` |
| 261.4 | 89 | 89 | 0.14833333333333334 | 0 | `17c83897edd24178be3c7b248aa4c210` |
| 262.4 | 89 | 89 | 0.14833333333333334 | 0 | `620dc940eceb4efb9666de19f227aece` |
| 263.4 | 89 | 89 | 0.14833333333333334 | 0 | `432a758636234898b7b47d6f728a8a70` |
| 264.4 | 89 | 89 | 0.14833333333333334 | 0 | `d34a3aa2bac84eb5a76a71b7389e6fb0` |
| 265.4 | 89 | 89 | 0.14833333333333334 | 0 | `0b28b6a70e4641978717498ba7881122` |
| 266.4 | 89 | 89 | 0.14833333333333334 | 0 | `340aa5a9cfe94357bb3bb26cd7848cf1` |
| 267.4 | 89 | 89 | 0.14833333333333334 | 0 | `a7ca34148ef140cfb06cb7f409ee6d52` |
| 268.4 | 89 | 89 | 0.14833333333333334 | 0 | `25da945b0993422295e5a0bca7258c32` |
| 269.4 | 89 | 89 | 0.14833333333333334 | 0 | `b2dc9124ccc34d0c8fc094b9125b4095` |
| 270.4 | 89 | 89 | 0.14833333333333334 | 0 | `cec52b8759404374b3c05eae113b6258` |
| 271.4 | 89 | 89 | 0.14833333333333334 | 0 | `377edebbd22146a6b85b1990b396ca0d` |
| 272.4 | 89 | 89 | 0.14833333333333334 | 0 | `7feb6a7971954369a63bf6354827a1fa` |
| 273.4 | 89 | 89 | 0.14833333333333334 | 0 | `d30f4c7ec7264421961569c42907026a` |
| 274.4 | 89 | 89 | 0.14833333333333334 | 0 | `a5bdfbc6ed4b436f9cb53a8512008905` |
| 275.4 | 89 | 89 | 0.14833333333333334 | 0 | `360348e09be74908b7ce0ca7805b6cc0` |
| 276.4 | 89 | 89 | 0.14833333333333334 | 0 | `29224e2f21e843f99844dfca68a77832` |
| 277.4 | 89 | 89 | 0.14833333333333334 | 0 | `fa0e61bdd9ff4fae892dea336d1322cf` |
| 278.4 | 89 | 89 | 0.14833333333333334 | 0 | `bb415ff58d954612a49b53f39efaf454` |
| 279.4 | 89 | 89 | 0.14833333333333334 | 0 | `6e593ef3b4424a88ae119cb586298251` |
| 280.4 | 89 | 89 | 0.14833333333333334 | 0 | `a2078e2b411542fa809723019e357359` |
| 281.4 | 89 | 89 | 0.14833333333333334 | 0 | `0a0a84c26d5b4b8e95ffd1ab672d4c86` |
| 282.4 | 89 | 89 | 0.14833333333333334 | 0 | `1f65d7c1e67d408b9ae3e6d4010347db` |
| 283.4 | 89 | 89 | 0.14833333333333334 | 0 | `0aa106f5bf124f828b1cc3df48dadb8e` |
| 284.4 | 89 | 89 | 0.14833333333333334 | 0 | `d1c7942956c24c28b09a83a5ea66c0b8` |
| 285.4 | 89 | 89 | 0.14833333333333334 | 0 | `7e094e1dd2dd4f788bcd47c367cfd996` |
| 286.4 | 89 | 89 | 0.14833333333333334 | 0 | `cab94984be0448a9aa133c19f11aac50` |
| 287.4 | 89 | 89 | 0.14833333333333334 | 0 | `f7dd3e5d59ed4c66afb771514d459efe` |
| 288.4 | 89 | 89 | 0.14833333333333334 | 0 | `494d6e2dcf344843b782bbe6474fd02f` |
| 289.4 | 89 | 89 | 0.14833333333333334 | 0 | `87fbec2d8b884d789790caafe303203b` |
| 290.4 | 89 | 89 | 0.14833333333333334 | 0 | `06cbb2e6a61d4fd8a32cb1c8c26f398c` |
| 291.4 | 89 | 89 | 0.14833333333333334 | 0 | `40a597ba0c5c40e4827a2c12120d1ee7` |
| 292.4 | 89 | 89 | 0.14833333333333334 | 0 | `697172a683c141118ee3757c4afde902` |
| 293.4 | 89 | 89 | 0.14833333333333334 | 0 | `514ba10533f34a1892f75015058f5637` |
| 294.4 | 89 | 89 | 0.14833333333333334 | 0 | `f24cdb6ee4b04acdad8ef25f32c7e2bf` |
| 295.4 | 89 | 89 | 0.14833333333333334 | 0 | `3861e8d87d0344a895e20d3befa816b3` |
| 296.4 | 89 | 89 | 0.14833333333333334 | 0 | `12f94701e41047c39df82a9b63efb331` |
| 297.4 | 89 | 89 | 0.14833333333333334 | 0 | `61defdecbfe0488589970371c9fd3f8a` |
| 298.4 | 89 | 89 | 0.14833333333333334 | 0 | `279ce3085e064136ac4fa9418def7886` |
| 299.4 | 89 | 89 | 0.14833333333333334 | 0 | `6dc826d977084653be1c9da2c949df9e` |
| 300.0 | 89 | 89 | 0.14833333333333334 | 0 | `ba9fb619e67a400c98abd1baa7099914` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=1498
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1499 | 0.0025742986441452897 / 0.0040587339899502695 | 226 / 1273 | 1499 / 0 | 1499 / 0 | 38 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1499 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/1499 | 0.0% | no attributable action-effect or objective-progress evidence (1499) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 149 | 0 / 0 | 4 | 4 | 10.0 | 0 |
| 30.0–60.0 | 150 | 0 / 0 | 3 | 3 | 18.0 | 0 |
| 60.0–90.0 | 150 | 0 / 0 | 3 | 3 | 18.0 | 0 |
| 90.0–120.0 | 150 | 0 / 0 | 4 | 4 | -36.0 | 0 |
| 120.0–150.0 | 150 | 0 / 0 | 3 | 3 | 18.0 | 0 |
| 150.0–180.0 | 150 | 0 / 0 | 3 | 3 | 18.0 | 0 |
| 180.0–210.0 | 150 | 0 / 0 | 4 | 4 | -36.0 | 0 |
| 210.0–240.0 | 150 | 0 / 0 | 5 | 5 | 18.0 | 0 |
| 240.0–270.0 | 150 | 0 / 0 | 3 | 3 | 17.0 | 0 |
| 270.0–300.0 | 150 | 0 / 0 | 6 | 6 | -31.0 | 0 |
| 300.0–300.3540294819977 | 0 | 0 / 0 | 0 | 0 | 4.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `59a7a1b5cd8a47729699d605b023f569` |
| 1.2 | 4 | 4 | 0.005121638924455826 | 4 | `b2003d60012847afa29e353c1060de65` |
| 2.2 | 10 | 10 | 0.012804097311139564 | 6 | `0f65616abe1f4b0e9bca82f2d80b7ca7` |
| 3.2 | 16 | 16 | 0.020486555697823303 | 6 | `0c3e28be18f4448c8e7b940da8c79170` |
| 4.2 | 22 | 22 | 0.028169014084507043 | 6 | `7f056feea8894fe69516fb3e8d04a03a` |
| 5.2 | 28 | 28 | 0.03585147247119078 | 6 | `445ee2e2b21a42d5bc1e50be63477039` |
| 6.2 | 34 | 34 | 0.04353393085787452 | 6 | `4a0da0a54bdc40e1841e68f543b80116` |
| 7.2 | 40 | 40 | 0.05121638924455826 | 6 | `245d89d3b13b4a1baee7f21e23df0843` |
| 8.2 | 46 | 46 | 0.058898847631242 | 6 | `dc6b3db9877449e48f3345d76197a1ef` |
| 9.2 | 46 | 46 | 0.058898847631242 | 0 | `12a1d1d47e36415bb862fd7f1acd05c1` |
| 10.2 | 4 | 46 | 0.058898847631242 | -42 | `2776512b7e4d49b89f43d02bedb4163b` |
| 11.2 | 10 | 46 | 0.058898847631242 | 6 | `53d61bfa12b14ee89c18977d4d4d4068` |
| 12.2 | 16 | 46 | 0.058898847631242 | 6 | `fd2d672e9c734ee5a2a96fe4c114a0c2` |
| 13.2 | 22 | 46 | 0.058898847631242 | 6 | `0158a89a93dc44609a3ab3521e047ba9` |
| 14.2 | 28 | 46 | 0.058898847631242 | 6 | `d802f15a3b034bbd9d4ae84060f886b7` |
| 15.2 | 34 | 46 | 0.058898847631242 | 6 | `9bda5a10269d4451a5fec32753604b3c` |
| 16.2 | 40 | 46 | 0.058898847631242 | 6 | `0aaf28fcd8f5478897a4a1803a06da10` |
| 17.2 | 46 | 46 | 0.058898847631242 | 6 | `7f78d99e72224cfabea5873f9a4bd1de` |
| 18.2 | 46 | 46 | 0.058898847631242 | 0 | `bfe42c4c10db4aa3b1517152e750ecd7` |
| 19.2 | 4 | 46 | 0.058898847631242 | -42 | `1299c8671d3a4b33be00d76d3c1d9a9b` |
| 20.2 | 10 | 46 | 0.058898847631242 | 6 | `65475e8584b14b5db2e6b8c05017edca` |
| 21.2 | 16 | 46 | 0.058898847631242 | 6 | `1a7167b4d7184240a36f43725d0c8244` |
| 22.2 | 22 | 46 | 0.058898847631242 | 6 | `6d1ebc5399374dcb825c1bf480901aa0` |
| 23.2 | 28 | 46 | 0.058898847631242 | 6 | `faf45115da5d4bfbb995477cea8e58ba` |
| 24.2 | 34 | 46 | 0.058898847631242 | 6 | `14d3f82ec087421085b29e1307df8489` |
| 25.2 | 40 | 46 | 0.058898847631242 | 6 | `4aeeb8e399434f26abf670e1b5d0e4bd` |
| 26.2 | 46 | 46 | 0.058898847631242 | 6 | `c2dc8b1fd62f4360b27439d582d14478` |
| 27.2 | 46 | 46 | 0.058898847631242 | 0 | `667fe4fbd87245a8b3eb063b857f9594` |
| 28.2 | 4 | 46 | 0.058898847631242 | -42 | `1832308ed8b646398d7c87b7c0d8cdf8` |
| 29.2 | 10 | 46 | 0.058898847631242 | 6 | `e2eb0e6bab4f436ebd086eff7eeb3191` |
| 30.2 | 16 | 46 | 0.058898847631242 | 6 | `006fa380ba124f45965159d62e587701` |
| 31.2 | 22 | 46 | 0.058898847631242 | 6 | `2f519682a92b4fa3be7771881fce3a06` |
| 32.2 | 28 | 46 | 0.058898847631242 | 6 | `d4671f49fbde448a88d0c527ade2019a` |
| 33.2 | 34 | 46 | 0.058898847631242 | 6 | `ac31d2b5c3e14a31b270095f22216c5e` |
| 34.2 | 40 | 46 | 0.058898847631242 | 6 | `41df7570ae604c68992fa9933b6b253b` |
| 35.2 | 46 | 46 | 0.058898847631242 | 6 | `c8146f11324a490c94de8451cd9254c8` |
| 36.2 | 46 | 46 | 0.058898847631242 | 0 | `16007cf49d7e4d0dbff6d1d02a22ebb7` |
| 37.2 | 4 | 46 | 0.058898847631242 | -42 | `0085967be1074515a8c54dc58c1dcf8a` |
| 38.2 | 10 | 46 | 0.058898847631242 | 6 | `3dc9809294cf481dba248b3c51fda579` |
| 39.2 | 16 | 46 | 0.058898847631242 | 6 | `6b56be0294a043c8914ac9f41d062451` |
| 40.2 | 22 | 46 | 0.058898847631242 | 6 | `557e413960d248389e9fa60e945ac432` |
| 41.2 | 28 | 46 | 0.058898847631242 | 6 | `1c963a2519494df59795eaae786effff` |
| 42.2 | 34 | 46 | 0.058898847631242 | 6 | `1aa1be64023545ecb8cffdea0ecd4650` |
| 43.2 | 40 | 46 | 0.058898847631242 | 6 | `75a244ab3d154ba296afc00d9ac0416b` |
| 44.2 | 46 | 46 | 0.058898847631242 | 6 | `0cddf605a1144f25b3378d2075439d3c` |
| 45.2 | 46 | 46 | 0.058898847631242 | 0 | `0b5250cd57e94503add644ae74add5dc` |
| 46.2 | 4 | 46 | 0.058898847631242 | -42 | `864733ce01bf43adada26e7842e44d5d` |
| 47.2 | 10 | 46 | 0.058898847631242 | 6 | `c93baed6bdfd4b808ec845e94de12122` |
| 48.2 | 16 | 46 | 0.058898847631242 | 6 | `3904a78b0f3f444c8aec235c4306f727` |
| 49.2 | 22 | 46 | 0.058898847631242 | 6 | `32d54662d03d48afba5a3a33fa7a3ae0` |
| 50.2 | 28 | 46 | 0.058898847631242 | 6 | `bd8f22e5040a48dea42b3a2b8eb30c37` |
| 51.2 | 34 | 46 | 0.058898847631242 | 6 | `c8a3e51f84f748f989cf71f9f0cd801f` |
| 52.2 | 40 | 46 | 0.058898847631242 | 6 | `f897b55d3605411ea522c837f04e9857` |
| 53.2 | 46 | 46 | 0.058898847631242 | 6 | `51b0a4b86a7a4e4caabcb2e09dcbfb3c` |
| 54.2 | 46 | 46 | 0.058898847631242 | 0 | `db742ce2692c482fb4cf74c99a3df71e` |
| 55.2 | 4 | 46 | 0.058898847631242 | -42 | `9a6b866fe9a5490abf2624e92e5e9da9` |
| 56.2 | 10 | 46 | 0.058898847631242 | 6 | `3f409e24ea514d3386288144c6940330` |
| 57.2 | 16 | 46 | 0.058898847631242 | 6 | `b5510e3d61074dbc9d81b7e1c3b15a46` |
| 58.2 | 22 | 46 | 0.058898847631242 | 6 | `c1cf9b2b36de44afbc92030a1a4f81fd` |
| 59.2 | 28 | 46 | 0.058898847631242 | 6 | `cf71c22eedaa4ef49c2a76597e1b2fba` |
| 60.2 | 34 | 46 | 0.058898847631242 | 6 | `54f72c69d94048debea97a2b335e46a9` |
| 61.2 | 40 | 46 | 0.058898847631242 | 6 | `98386536d6f0463aa5889aad6ef9bcba` |
| 62.2 | 46 | 46 | 0.058898847631242 | 6 | `4372c84a5dc148a8b80f56ec640c437a` |
| 63.2 | 46 | 46 | 0.058898847631242 | 0 | `bafef77956774ad2998bbccd9cdb21ed` |
| 64.2 | 4 | 46 | 0.058898847631242 | -42 | `8b786b81c1064e73845d9e33df78ac15` |
| 65.2 | 10 | 46 | 0.058898847631242 | 6 | `6c6999b2524844a5b87f730eab40d4c7` |
| 66.2 | 16 | 46 | 0.058898847631242 | 6 | `d47cb6eabc7b4a8cae58f62a002890a5` |
| 67.2 | 22 | 46 | 0.058898847631242 | 6 | `8098e1ed564a468da60b7995fdc2d349` |
| 68.2 | 28 | 46 | 0.058898847631242 | 6 | `368b2291e8eb43e0acacc73a4535f7bd` |
| 69.2 | 34 | 46 | 0.058898847631242 | 6 | `5052c266f70a4c05a1a12039c1db4479` |
| 70.2 | 40 | 46 | 0.058898847631242 | 6 | `9dcfd726224b415b9c4f0a8c3d88ac11` |
| 71.2 | 46 | 46 | 0.058898847631242 | 6 | `0a46a714b7614030976a549063c158b7` |
| 72.2 | 46 | 46 | 0.058898847631242 | 0 | `8ea2b3f4af9a4fdcbb76d51a298c0736` |
| 73.2 | 4 | 46 | 0.058898847631242 | -42 | `5818da9c62d048da8b4e489f7b56a526` |
| 74.2 | 10 | 46 | 0.058898847631242 | 6 | `1781c5d782f54389b2ac7933c471f6e1` |
| 75.2 | 16 | 46 | 0.058898847631242 | 6 | `709b8f474fcc4c2b9ec0f394d7306e32` |
| 76.2 | 22 | 46 | 0.058898847631242 | 6 | `f26c178b24fc457faf70c563456cb86a` |
| 77.2 | 28 | 46 | 0.058898847631242 | 6 | `316222626704459faf8c005ec3cae317` |
| 78.2 | 34 | 46 | 0.058898847631242 | 6 | `7032c62a0d5f4169b2783d10786ef8db` |
| 79.2 | 40 | 46 | 0.058898847631242 | 6 | `a2f000d9b69c4495bba353d0f7fe079b` |
| 80.2 | 46 | 46 | 0.058898847631242 | 6 | `cb9db9cb3e514f149cbf952978b36c0c` |
| 81.2 | 46 | 46 | 0.058898847631242 | 0 | `aba7dfc2ef9a40939ba0628bd4e65ff5` |
| 82.2 | 4 | 46 | 0.058898847631242 | -42 | `024fcd4a7aa04e4f85b73301a96f4318` |
| 83.2 | 10 | 46 | 0.058898847631242 | 6 | `068bc7bc155847d28935ba145fb756f8` |
| 84.2 | 16 | 46 | 0.058898847631242 | 6 | `18651235487247908c43e2d094ac1ca0` |
| 85.2 | 22 | 46 | 0.058898847631242 | 6 | `a1cdf00519cf42f5a87fe878bab92ae8` |
| 86.2 | 28 | 46 | 0.058898847631242 | 6 | `ef8aa4369a324db7b0571b982ad16c48` |
| 87.2 | 34 | 46 | 0.058898847631242 | 6 | `2eb84919953b4155aac73bc21543bdc0` |
| 88.2 | 40 | 46 | 0.058898847631242 | 6 | `945556b05609483ab239949eea5b632a` |
| 89.2 | 46 | 46 | 0.058898847631242 | 6 | `7315480d66dc4160b274bbfdfd280d44` |
| 90.2 | 46 | 46 | 0.058898847631242 | 0 | `1da490b1ac094e4da4719d4c0b29ffdf` |
| 91.2 | 4 | 46 | 0.058898847631242 | -42 | `876c775bfef84da7908151ad188cbaf5` |
| 92.2 | 10 | 46 | 0.058898847631242 | 6 | `e2a6cfc9ce5c402790c11fdabd4931b9` |
| 93.2 | 16 | 46 | 0.058898847631242 | 6 | `3b677f8c13304ccb891c0d85f7fa449e` |
| 94.2 | 22 | 46 | 0.058898847631242 | 6 | `98d0b7a9280a445dba874e8e0f142332` |
| 95.2 | 28 | 46 | 0.058898847631242 | 6 | `4178a58cf5584138af02545423c3e9fa` |
| 96.2 | 34 | 46 | 0.058898847631242 | 6 | `4bd30c27f4a04e699847ae21fd61a802` |
| 97.2 | 40 | 46 | 0.058898847631242 | 6 | `bebb9602f668492b853d3e83ec723ad4` |
| 98.2 | 46 | 46 | 0.058898847631242 | 6 | `36809efa1d804a1f8ee8b7e83da17b7a` |
| 99.2 | 46 | 46 | 0.058898847631242 | 0 | `31d4a5282c0841828c8daaf6ab8579b7` |
| 100.2 | 4 | 46 | 0.058898847631242 | -42 | `82f1f821f8d745e495f478134be770b1` |
| 101.2 | 10 | 46 | 0.058898847631242 | 6 | `84a3c24257aa4ff1ba9a135e65431a16` |
| 102.2 | 16 | 46 | 0.058898847631242 | 6 | `e9597bced05a482d9f3560809e972d2b` |
| 103.2 | 22 | 46 | 0.058898847631242 | 6 | `ef15005369c840eea49de27de7e06dab` |
| 104.2 | 28 | 46 | 0.058898847631242 | 6 | `19fe78818b4042b0bf1aeb7847f8e9ac` |
| 105.2 | 34 | 46 | 0.058898847631242 | 6 | `4669d694b7a34ea4a7b660dc4d63d9f4` |
| 106.2 | 40 | 46 | 0.058898847631242 | 6 | `01b1e7792b6848d3a842619ab4ec345a` |
| 107.2 | 46 | 46 | 0.058898847631242 | 6 | `5c941988a3304dee91b6e1e0dfb24e29` |
| 108.2 | 46 | 46 | 0.058898847631242 | 0 | `50352a14e0844833bdd0f5dd02637238` |
| 109.2 | 4 | 46 | 0.058898847631242 | -42 | `ad72e7927b2d4e81b4489dd8bd4ad71f` |
| 110.2 | 10 | 46 | 0.058898847631242 | 6 | `bc58f0265ee143b4b7b677e594de5793` |
| 111.2 | 16 | 46 | 0.058898847631242 | 6 | `492a392d86864ea4bd55b705c1372404` |
| 112.2 | 22 | 46 | 0.058898847631242 | 6 | `141d121189464d51ab8de93e5d3e126e` |
| 113.2 | 28 | 46 | 0.058898847631242 | 6 | `d3e8c671974248f0b75ee4273c2a347d` |
| 114.2 | 34 | 46 | 0.058898847631242 | 6 | `8b830924b212419ebe57f6da2aa09502` |
| 115.2 | 40 | 46 | 0.058898847631242 | 6 | `c744d23c14a34f509060998e69ce5471` |
| 116.2 | 46 | 46 | 0.058898847631242 | 6 | `1809c35fdcd649bdb504386bce07754f` |
| 117.2 | 46 | 46 | 0.058898847631242 | 0 | `0b65745846274c6d95998169ad7e62d5` |
| 118.2 | 4 | 46 | 0.058898847631242 | -42 | `1093c4176bba48b7af362f62abe14c97` |
| 119.2 | 10 | 46 | 0.058898847631242 | 6 | `90e6eec2218a4ec388f829adb9c45a9f` |
| 120.2 | 16 | 46 | 0.058898847631242 | 6 | `329ecf39fa7140ef8247a1f0e59e413d` |
| 121.2 | 22 | 46 | 0.058898847631242 | 6 | `fd58b52aae024472b20ec72c82c0b963` |
| 122.2 | 28 | 46 | 0.058898847631242 | 6 | `91e8c45fc8b1408c8ad0d87583201562` |
| 123.2 | 34 | 46 | 0.058898847631242 | 6 | `049e2bd0ac2744a0a8f3577826fcde84` |
| 124.2 | 40 | 46 | 0.058898847631242 | 6 | `f89f8b8927a545fb9939cf05380fde67` |
| 125.2 | 46 | 46 | 0.058898847631242 | 6 | `ea18df462bf5460a98b5e5fd30f5e8c0` |
| 126.2 | 46 | 46 | 0.058898847631242 | 0 | `413914e87a12467f8113ef57a8bda75a` |
| 127.2 | 4 | 46 | 0.058898847631242 | -42 | `bc3697ef1c16461eaab3f68a53072548` |
| 128.2 | 10 | 46 | 0.058898847631242 | 6 | `46fa30f71da0495fa36d08df1ee1aab2` |
| 129.2 | 16 | 46 | 0.058898847631242 | 6 | `9051bcdea8464765812aabc798353bd6` |
| 130.2 | 22 | 46 | 0.058898847631242 | 6 | `896bfba47435452f8b5eaca4144e4d65` |
| 131.2 | 28 | 46 | 0.058898847631242 | 6 | `19989c4e04a24360a95d084ade2dab3c` |
| 132.2 | 34 | 46 | 0.058898847631242 | 6 | `6015ef875bbc46329fbbb7c07f40dbc0` |
| 133.2 | 40 | 46 | 0.058898847631242 | 6 | `a654fa403c834a79af8788aaf2c5646c` |
| 134.2 | 46 | 46 | 0.058898847631242 | 6 | `1d5f427c78dd436baecaee9d7d684381` |
| 135.2 | 46 | 46 | 0.058898847631242 | 0 | `4fc3206612b04180b7ce02e8ee73ee60` |
| 136.2 | 4 | 46 | 0.058898847631242 | -42 | `7bd56dbb27f242a19b351a1c8e670f8e` |
| 137.2 | 10 | 46 | 0.058898847631242 | 6 | `f341d6a32604473e802d355f18b37ed7` |
| 138.2 | 16 | 46 | 0.058898847631242 | 6 | `6cb26707bd0e4e85a2cbc212948170b1` |
| 139.2 | 22 | 46 | 0.058898847631242 | 6 | `7d9b304cb26e4c3e8ed9283e341ecc08` |
| 140.2 | 28 | 46 | 0.058898847631242 | 6 | `03461335ff96475bb8020598b7dfb3d0` |
| 141.2 | 34 | 46 | 0.058898847631242 | 6 | `e771f35496554c85bdd4364af7a99c29` |
| 142.2 | 40 | 46 | 0.058898847631242 | 6 | `ed3ec4eac99f41298c0dfec164bd36ef` |
| 143.2 | 46 | 46 | 0.058898847631242 | 6 | `8407517fa26d4ff4b9beb78a2e2509c2` |
| 144.2 | 46 | 46 | 0.058898847631242 | 0 | `75dfb92b75dd42df8a7fd98139c8eacb` |
| 145.2 | 4 | 46 | 0.058898847631242 | -42 | `752b4bbee4934e9c8e2b4bb6546b6b56` |
| 146.2 | 10 | 46 | 0.058898847631242 | 6 | `a69b22fc98c44892a50bc2cf12ecec0f` |
| 147.2 | 16 | 46 | 0.058898847631242 | 6 | `0f5a8ecb616042f496729f9c82e47b83` |
| 148.2 | 22 | 46 | 0.058898847631242 | 6 | `ce1d242baa0341daa3623676dad967b1` |
| 149.2 | 28 | 46 | 0.058898847631242 | 6 | `40ea420def3747e4a58eca9a80cd7162` |
| 150.2 | 34 | 46 | 0.058898847631242 | 6 | `497ccd7d9d5545b9ad52b222d886b326` |
| 151.2 | 40 | 46 | 0.058898847631242 | 6 | `6404533192bb4c5d936a9c70d3dd3a93` |
| 152.2 | 46 | 46 | 0.058898847631242 | 6 | `3b5958b1d07c468ea67e0d0b3da5d6c7` |
| 153.2 | 46 | 46 | 0.058898847631242 | 0 | `d8082b3c589546fd91b784ff1a694b37` |
| 154.2 | 4 | 46 | 0.058898847631242 | -42 | `401e4bc389da486d872b720ad141116b` |
| 155.2 | 10 | 46 | 0.058898847631242 | 6 | `83e147f6ba4e41e786740e04401d5089` |
| 156.2 | 16 | 46 | 0.058898847631242 | 6 | `edd9a2195c3d4eccba00ad1d2e96f57c` |
| 157.2 | 22 | 46 | 0.058898847631242 | 6 | `8d892babb2c64151b3508c6b9f259160` |
| 158.2 | 28 | 46 | 0.058898847631242 | 6 | `4da5cb71ca024ea991fbea0096bac60d` |
| 159.2 | 34 | 46 | 0.058898847631242 | 6 | `b0b441d8318d4bf4bd643d712bd8f706` |
| 160.2 | 40 | 46 | 0.058898847631242 | 6 | `1692b91a82164205ba71e2fd06352be3` |
| 161.2 | 46 | 46 | 0.058898847631242 | 6 | `881b533ce53446b2b75db391dd448300` |
| 162.2 | 46 | 46 | 0.058898847631242 | 0 | `f038c06912e94b8a893bfc0c712d8265` |
| 163.2 | 4 | 46 | 0.058898847631242 | -42 | `2dab4b667bb84e41896a18ce72442cda` |
| 164.2 | 10 | 46 | 0.058898847631242 | 6 | `02547e5ca5c1458684ba8efcd081d29f` |
| 165.2 | 16 | 46 | 0.058898847631242 | 6 | `427f12f679574311809e8edc76d4fe4b` |
| 166.2 | 22 | 46 | 0.058898847631242 | 6 | `4fd77640b4ed41b5aaf95eb0460c4bb1` |
| 167.2 | 28 | 46 | 0.058898847631242 | 6 | `badbc50a00344cde9fa42b2139333bdc` |
| 168.2 | 34 | 46 | 0.058898847631242 | 6 | `a432be34d6474e91b935223e0cb597ec` |
| 169.2 | 40 | 46 | 0.058898847631242 | 6 | `2ab645dd8684407882c82a3b67428e06` |
| 170.2 | 46 | 46 | 0.058898847631242 | 6 | `9ffbf441883a48379517aeae0340c76a` |
| 171.2 | 46 | 46 | 0.058898847631242 | 0 | `c847acb6d0ef4b529d76db8cd78a80c7` |
| 172.2 | 4 | 46 | 0.058898847631242 | -42 | `c9eaba51593f474598d538f5f475ce70` |
| 173.2 | 10 | 46 | 0.058898847631242 | 6 | `c30708a74b4b4b059571ffe367a3b5d2` |
| 174.2 | 16 | 46 | 0.058898847631242 | 6 | `9e57734bc5eb4110a85dbb1827a0881b` |
| 175.2 | 22 | 46 | 0.058898847631242 | 6 | `32b9644bd5904feca6c51c37eb7dcc67` |
| 176.2 | 28 | 46 | 0.058898847631242 | 6 | `6b7324b1ef1c4da78c52816eff5871ac` |
| 177.2 | 34 | 46 | 0.058898847631242 | 6 | `b22ac377dfa946d7a972bde85b4a7e43` |
| 178.2 | 40 | 46 | 0.058898847631242 | 6 | `50c4ceb98edb44cba85c957525c80ed8` |
| 179.2 | 46 | 46 | 0.058898847631242 | 6 | `abba07d672d04ceebf7ab645016b558a` |
| 180.2 | 46 | 46 | 0.058898847631242 | 0 | `6b14a26b8a274d749a76bf37dceb8461` |
| 181.2 | 4 | 46 | 0.058898847631242 | -42 | `c505014e252f441fa52985479ea89f38` |
| 182.2 | 10 | 46 | 0.058898847631242 | 6 | `3b66979c1fc64eedb2171d3b91238a84` |
| 183.2 | 16 | 46 | 0.058898847631242 | 6 | `46cdd228e42341e39046750571d5cd3f` |
| 184.2 | 22 | 46 | 0.058898847631242 | 6 | `c7867fd64960463a81b87caf3d956f67` |
| 185.2 | 28 | 46 | 0.058898847631242 | 6 | `67e813c64d384b888113c0cc90187fb6` |
| 186.2 | 34 | 46 | 0.058898847631242 | 6 | `d0aac8cb3e3c416999ee50bd45ea26d3` |
| 187.2 | 40 | 46 | 0.058898847631242 | 6 | `efdcf8bd87a246c28476110b55325450` |
| 188.2 | 46 | 46 | 0.058898847631242 | 6 | `ba124805cbe246faa1669f7a91af2c58` |
| 189.2 | 46 | 46 | 0.058898847631242 | 0 | `c7facd1863b94706bd169c5c963e7512` |
| 190.2 | 4 | 46 | 0.058898847631242 | -42 | `297c4067ce3b43018e7c5341f00ef125` |
| 191.2 | 10 | 46 | 0.058898847631242 | 6 | `19dfcec65fc14802a83baa1957ffb2e5` |
| 192.2 | 16 | 46 | 0.058898847631242 | 6 | `c53aa15c8d8d40eb82a9164e3bfeadc6` |
| 193.2 | 22 | 46 | 0.058898847631242 | 6 | `01addf6097ed43119b7d8edf5498bacb` |
| 194.2 | 28 | 46 | 0.058898847631242 | 6 | `bc9b181b41464588885f214122b34179` |
| 195.2 | 34 | 46 | 0.058898847631242 | 6 | `117eb49ff32f4e88bb85109c42f9ce97` |
| 196.2 | 40 | 46 | 0.058898847631242 | 6 | `f9350e2da4fc4db7bb059183cdb4dd95` |
| 197.2 | 46 | 46 | 0.058898847631242 | 6 | `b7e996555c484f31bb15a5d99cede53c` |
| 198.2 | 46 | 46 | 0.058898847631242 | 0 | `ce1e269e3857497183250e6960d3ee5b` |
| 199.2 | 4 | 46 | 0.058898847631242 | -42 | `61eefd6e297f4b63b16a4da873ba2884` |
| 200.2 | 10 | 46 | 0.058898847631242 | 6 | `c38643503f9d428693da0324d04481d2` |
| 201.2 | 16 | 46 | 0.058898847631242 | 6 | `db4f350b2d2b4956aea1f913d61cb37d` |
| 202.2 | 22 | 46 | 0.058898847631242 | 6 | `3cc1ad21527440d89d39bce14cf2ce54` |
| 203.2 | 28 | 46 | 0.058898847631242 | 6 | `b30eedb1f8cd44448c2124816b70c906` |
| 204.2 | 34 | 46 | 0.058898847631242 | 6 | `fcee67bb839f4eb09b80837d6385d3b4` |
| 205.2 | 40 | 46 | 0.058898847631242 | 6 | `03765d68b0b344b9ad98a9abd4ffbef5` |
| 206.2 | 46 | 46 | 0.058898847631242 | 6 | `2c5c556dd73849ef98afa4b24e131d64` |
| 207.2 | 46 | 46 | 0.058898847631242 | 0 | `f900f91cdb0642a592c6fb885f5df3e4` |
| 208.2 | 4 | 46 | 0.058898847631242 | -42 | `e0ce5a398bae4ec8b86e6cff56d6d701` |
| 209.2 | 10 | 46 | 0.058898847631242 | 6 | `2ff3b8cbd8154deebf97034af6958134` |
| 210.2 | 16 | 46 | 0.058898847631242 | 6 | `cb963c873e92468f842dadd15cbb2d33` |
| 211.2 | 22 | 46 | 0.058898847631242 | 6 | `fc9200c2ff934370b1ae7e6f928d04ed` |
| 212.2 | 28 | 46 | 0.058898847631242 | 6 | `5b9aa1c32e264a77a2e78765d8cf919f` |
| 213.2 | 34 | 46 | 0.058898847631242 | 6 | `51a4e86b914f43918aee971a189c50df` |
| 214.2 | 40 | 46 | 0.058898847631242 | 6 | `f927258c01774a82a1c25718985d2736` |
| 215.2 | 46 | 46 | 0.058898847631242 | 6 | `6862e27b371341889d58bbf43a316fef` |
| 216.2 | 46 | 46 | 0.058898847631242 | 0 | `8c164d56f50d4a89ac4e977a55c2d496` |
| 217.2 | 3 | 46 | 0.058898847631242 | -43 | `644f4997ba8b4ce499593a534c62de46` |
| 218.2 | 9 | 46 | 0.058898847631242 | 6 | `0fb37faa25774c3dadc09b6a2278921d` |
| 219.2 | 15 | 46 | 0.058898847631242 | 6 | `ad144dd14f2a4ed79bdaf897d4e8fa30` |
| 220.2 | 21 | 46 | 0.058898847631242 | 6 | `10d319dfa0704b9bb59538e4e6461a67` |
| 221.2 | 27 | 46 | 0.058898847631242 | 6 | `2d303a6d16004b31b78a89c3e164320b` |
| 222.2 | 33 | 46 | 0.058898847631242 | 6 | `3b24a0e675a146a0a0856546d52511bb` |
| 223.2 | 39 | 46 | 0.058898847631242 | 6 | `ac88c3f9e62f4d6eb2a7deaa146276c9` |
| 224.2 | 45 | 46 | 0.058898847631242 | 6 | `12ae1e0094624028859c53ebc988671d` |
| 225.2 | 46 | 46 | 0.058898847631242 | 1 | `894666e4f68d412982e825963e850ea1` |
| 226.2 | 3 | 46 | 0.058898847631242 | -43 | `de1762b06d20472ca871dad8f9a0cfe0` |
| 227.2 | 9 | 46 | 0.058898847631242 | 6 | `ef89d4dec1654603ad29a947ff5e5b48` |
| 228.2 | 15 | 46 | 0.058898847631242 | 6 | `a7b179ec5c374fa5aaa67169c6765980` |
| 229.2 | 21 | 46 | 0.058898847631242 | 6 | `0703294ad90c4030b6bf7a8ae3e36357` |
| 230.2 | 27 | 46 | 0.058898847631242 | 6 | `10e53ac704ce42a183f5d982c4db33ca` |
| 231.2 | 33 | 46 | 0.058898847631242 | 6 | `444152ffc3df4532999e61c07b1469e4` |
| 232.2 | 39 | 46 | 0.058898847631242 | 6 | `b8f608d6b5914b6487fc9371fb588fe3` |
| 233.2 | 45 | 46 | 0.058898847631242 | 6 | `74eeb7b1321e4c1d979b1f53b68b7947` |
| 234.2 | 46 | 46 | 0.058898847631242 | 1 | `fdcb4d893534438897ef69300fc004aa` |
| 235.2 | 4 | 46 | 0.058898847631242 | -42 | `d2d7223e0e4140769e673a6c9d044f81` |
| 236.2 | 10 | 46 | 0.058898847631242 | 6 | `48c62e4c2e734bcd8db79ce34a422825` |
| 237.2 | 16 | 46 | 0.058898847631242 | 6 | `bb076618bf67465fb235a02945a11149` |
| 238.2 | 22 | 46 | 0.058898847631242 | 6 | `4f435ca22969438684020d55d3e1edc0` |
| 239.2 | 28 | 46 | 0.058898847631242 | 6 | `c3384baed1fd433d9c63c1edaaccab54` |
| 240.2 | 34 | 46 | 0.058898847631242 | 6 | `2cd0a03e8dee4abdada12e4f560c57a4` |
| 241.2 | 40 | 46 | 0.058898847631242 | 6 | `c7350f972c904ff79af6e627153b001e` |
| 242.2 | 46 | 46 | 0.058898847631242 | 6 | `67d788f722d44647b22f5ae8f30b52a7` |
| 243.2 | 46 | 46 | 0.058898847631242 | 0 | `b74c61c3e40e44c0bdef4ed92220a43c` |
| 244.2 | 4 | 46 | 0.058898847631242 | -42 | `1de6ca24f0b64f15abe1b2b16222b0da` |
| 245.2 | 10 | 46 | 0.058898847631242 | 6 | `96b39d80c6d1475b88c67651ef4dc936` |
| 246.2 | 16 | 46 | 0.058898847631242 | 6 | `8bb92c8e86224cd3bf568d2d872681be` |
| 247.2 | 22 | 46 | 0.058898847631242 | 6 | `52669b126e1644d9a5139762658f813f` |
| 248.2 | 28 | 46 | 0.058898847631242 | 6 | `34d1d351fee74debbd36692f5533f36a` |
| 249.2 | 34 | 46 | 0.058898847631242 | 6 | `a5c4289d8fc14d60bfc18b2b48526c28` |
| 250.2 | 40 | 46 | 0.058898847631242 | 6 | `7bb606c7507f456b89813c8c8c397e56` |
| 251.2 | 46 | 46 | 0.058898847631242 | 6 | `a9ea296d0e964cfd97c225ae0ecbc698` |
| 252.2 | 46 | 46 | 0.058898847631242 | 0 | `9f9e69fc82974fc8b171bc4d9e8568c2` |
| 253.2 | 4 | 46 | 0.058898847631242 | -42 | `6709f967d1434414a01621e16471478e` |
| 254.2 | 10 | 46 | 0.058898847631242 | 6 | `403bca2f58524c33a520c507e61badc5` |
| 255.2 | 16 | 46 | 0.058898847631242 | 6 | `06e77ee17f204cd49ed4f8c4bee2283c` |
| 256.2 | 22 | 46 | 0.058898847631242 | 6 | `1d68d98be0df4c37b24597f08ca3f5d4` |
| 257.2 | 28 | 46 | 0.058898847631242 | 6 | `19b3bb0a202d422a80222c5995ee6048` |
| 258.2 | 34 | 46 | 0.058898847631242 | 6 | `c1eb2445c49d4c2d9d8cf4cae2aafb4b` |
| 259.2 | 40 | 46 | 0.058898847631242 | 6 | `2104fa1fe45a4cf0976c1773e033f94c` |
| 260.2 | 46 | 46 | 0.058898847631242 | 6 | `0087849402834555815088c02e275e89` |
| 261.2 | 46 | 46 | 0.058898847631242 | 0 | `a599cc357f3c45e69c47e1f60139c530` |
| 262.2 | 3 | 46 | 0.058898847631242 | -43 | `92a05a05574c49109bedfd7fa7f7f529` |
| 263.2 | 9 | 46 | 0.058898847631242 | 6 | `12c4520e7b1b48cf88a8a564cf555fea` |
| 264.2 | 15 | 46 | 0.058898847631242 | 6 | `f3fed17b0a614714b2e3020250a6ab80` |
| 265.2 | 21 | 46 | 0.058898847631242 | 6 | `d7dc0b2ea5e340e784089a943e1da73c` |
| 266.2 | 27 | 46 | 0.058898847631242 | 6 | `f5b466683aab4dc69ae2b3e13eaf7d4e` |
| 267.2 | 33 | 46 | 0.058898847631242 | 6 | `6c2b80d367e7420cbd63702deb43ada7` |
| 268.2 | 39 | 46 | 0.058898847631242 | 6 | `d77eab69ce834822842ad0a03a2737dc` |
| 269.2 | 45 | 46 | 0.058898847631242 | 6 | `71857926c1db4f9bb00cb2e45ab7ab98` |
| 270.2 | 46 | 46 | 0.058898847631242 | 1 | `0edf0c7640ec4b7f8547ae74eae007c0` |
| 271.2 | 3 | 46 | 0.058898847631242 | -43 | `1313a913a3e24532ae056334b09b00ef` |
| 272.2 | 9 | 46 | 0.058898847631242 | 6 | `d83dbdb18fe1426191165e63d2950624` |
| 273.2 | 15 | 46 | 0.058898847631242 | 6 | `9e81f78a4daf4595ad0e0f636526b12c` |
| 274.2 | 21 | 46 | 0.058898847631242 | 6 | `d78ddef684204e2c80589bffe4bef56d` |
| 275.2 | 27 | 46 | 0.058898847631242 | 6 | `7cad430f901e4197a58d61357edd2adf` |
| 276.2 | 33 | 46 | 0.058898847631242 | 6 | `cc67334d43214767b1f1a6336d43e244` |
| 277.2 | 39 | 46 | 0.058898847631242 | 6 | `914c95d21aaf4ddbbd88064640a672c5` |
| 278.2 | 45 | 46 | 0.058898847631242 | 6 | `33b243521e004409809641280ece2d95` |
| 279.2 | 46 | 46 | 0.058898847631242 | 1 | `f68e90d7146143e68ecd2f62153b8e0d` |
| 280.2 | 4 | 46 | 0.058898847631242 | -42 | `83a98a19d4234754879a31701f67ab45` |
| 281.2 | 10 | 46 | 0.058898847631242 | 6 | `4561b14c355f4aa3b1835811d2ba1575` |
| 282.2 | 16 | 46 | 0.058898847631242 | 6 | `c64f1c669d6948f79eab0add4aa5ad58` |
| 283.2 | 22 | 46 | 0.058898847631242 | 6 | `b01b22e3054e4b20aa54479e68fb49d8` |
| 284.2 | 28 | 46 | 0.058898847631242 | 6 | `d36d597efcfa4bdd98f9a1db12c1c2db` |
| 285.2 | 34 | 46 | 0.058898847631242 | 6 | `a5bf3d57fb24494cb7872d695d454a83` |
| 286.2 | 40 | 46 | 0.058898847631242 | 6 | `aea075e5c1504b6180f6bf65596f5576` |
| 287.2 | 46 | 46 | 0.058898847631242 | 6 | `1ee6f003cee24515b40350e34f981c9e` |
| 288.2 | 46 | 46 | 0.058898847631242 | 0 | `31b275b1784b49fbb1836106dbe6e63f` |
| 289.2 | 4 | 46 | 0.058898847631242 | -42 | `ce72ef8914184045b83e12fb44a27f8a` |
| 290.2 | 10 | 46 | 0.058898847631242 | 6 | `e832df82d636400a819ea6f4655eb850` |
| 291.2 | 16 | 46 | 0.058898847631242 | 6 | `987d96a5bd1e42fa8ba796e74106aadd` |
| 292.2 | 22 | 46 | 0.058898847631242 | 6 | `9374ecc29a1442e0b6db217a66d4e4e6` |
| 293.2 | 28 | 46 | 0.058898847631242 | 6 | `c436f34013d547d3be3cdf7d1ea37b39` |
| 294.2 | 34 | 46 | 0.058898847631242 | 6 | `6c16acda51054e668229f457a390012e` |
| 295.2 | 40 | 46 | 0.058898847631242 | 6 | `ca80819da8af46f1919da4348299f73e` |
| 296.2 | 46 | 46 | 0.058898847631242 | 6 | `566e0207ebd34cd0b140f79fe553b035` |
| 297.2 | 46 | 46 | 0.058898847631242 | 0 | `4cdf9464e10e4dfb91a283a4384aae66` |
| 298.2 | 4 | 46 | 0.058898847631242 | -42 | `c4a18bcbd5074a758ac0409ab3a61ac6` |
| 299.2 | 10 | 46 | 0.058898847631242 | 6 | `24efc429a55e423685a624dfe341c2d1` |
| 300.0 | 14 | 46 | 0.058898847631242 | 4 | `6262d39009c94eef879ebf5dacbd452b` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=1499
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| asteroid_capitalist | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |
| blarglike | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |
| cavebots | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |
| off_line | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| asteroid_capitalist | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| blarglike | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| cavebots | 1483 | 0 | 15 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| off_line | 1273 | 226 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 327 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 120 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 1484 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 77 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=327.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=120.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=1484.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=77.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — 20261216_1619_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: 691d4c6b70d54297a061bc0cb0c793b5
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 10 times through 2.0s; refs: 4522c57c1571421d9858f9eed307561c, 080b959f933445eeb687a62b935e7cd7, 0f66c5d0126e460eb1f12c5e08da60bb, +7 trace refs
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a439e98bc8c943d5a5b04c7a7a841504
- **2.20s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:44; state="title"; refs: 4752fd8634ef4ccf8e29dbca1774d65c
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:44; action={"params": {"x": 794, "y": 629}, "tool": "click"}; visual=unclear; refs: ac9dd11c40ad4765a35a435848bfbb3e
- **2.40s | G4** Physical input dispatched: click; action={"action": "click", "x": 794, "y": 629}; refs: 8eff60284a8940598d3c300179f8b31b
- **2.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7b4a96379efc4f318d3958169d917569
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:48; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 2 times through 2.6s; refs: 7bbc9e73ff9d42d0af5ff9600ff8875f, 694f8a675dfc45f58913e5a98c83ba29
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9bfd3ad685c14169baddbb98c6b6da8e
- **2.80s | G2** Lifecycle title->active; obs=gga-1:asteroid_capitalist:56; state="active"; refs: b2b81bfd2e69425fb96fc3aa053be1ac
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:56; action={"params": {"button": "left", "hold_ms": 200, "x": 670, "x2": 670, "y": 539, "y2": 539}, "tool": "drag"}; visual=unclear; refs: a29481508e8f4a2e8b95ea332b2cc6d7
- **3.00s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:190", "_entity_semantic_role": "th; refs: 318942fccc7542dcad09a8e5fdf1145e
- **3.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e36a15f9a0bd44dea5b5486544c12ca0
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:60; action={"params": {"button": "left", "hold_ms": 200, "x": 652, "x2": 652, "y": 533, "y2": 533}, "tool": "drag"}; visual=unclear; refs: cda085dab03445a08c4ee6abd4ad0b4b
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:64; action={"params": {"button": "left", "hold_ms": 200, "x": 630, "x2": 630, "y": 528, "y2": 528}, "tool": "drag"}; visual=unclear; refs: 65a850604387400f9875ec00ccbad384
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:68; action={"params": {"button": "left", "hold_ms": 200, "x": 609, "x2": 609, "y": 522, "y2": 522}, "tool": "drag"}; visual=unclear; refs: 996dbecf476b4e748aa58e3518ef7f11
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:72; action={"params": {"button": "left", "hold_ms": 200, "x": 590, "x2": 590, "y": 516, "y2": 516}, "tool": "drag"}; visual=unclear; refs: b5442f3d34b348cb87de124288caa46d
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:76; action={"params": {"button": "left", "hold_ms": 200, "x": 569, "x2": 569, "y": 511, "y2": 511}, "tool": "drag"}; visual=unclear; refs: 5aa07046659043f69ea2d1764cc366aa
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:80; action={"params": {"button": "left", "hold_ms": 200, "x": 548, "x2": 548, "y": 504, "y2": 504}, "tool": "drag"}; visual=unclear; refs: 54a287306fae49aaae4f4ddc9fa82aa3
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:84; action={"params": {"button": "left", "hold_ms": 200, "x": 527, "x2": 527, "y": 498, "y2": 498}, "tool": "drag"}; visual=unclear; refs: cd3467013b704086bd350984ce36aab8
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:88; action={"params": {"button": "left", "hold_ms": 200, "x": 507, "x2": 507, "y": 492, "y2": 492}, "tool": "drag"}; visual=unclear; refs: 854679b113a94cf1879313657967b7bc
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:92; action={"params": {"button": "left", "hold_ms": 200, "x": 489, "x2": 489, "y": 486, "y2": 486}, "tool": "drag"}; visual=unclear; refs: 26955659242145c1bfdceb1dac807e09
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:96; action={"params": {"button": "left", "hold_ms": 200, "x": 468, "x2": 468, "y": 480, "y2": 480}, "tool": "drag"}; visual=unclear; refs: 129d9cf8ebe64002947e424791759e39
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:100; action={"params": {"button": "left", "hold_ms": 200, "x": 452, "x2": 452, "y": 475, "y2": 475}, "tool": "drag"}; visual=unclear; refs: c77b176b9c29493fa9b3342021e5f1a2
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:104; action={"params": {"button": "left", "hold_ms": 200, "x": 434, "x2": 434, "y": 471, "y2": 471}, "tool": "drag"}; visual=unclear; refs: c6425941bfc44fc39b8f74e83d357153
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:108; action={"params": {"button": "left", "hold_ms": 200, "x": 414, "x2": 414, "y": 465, "y2": 465}, "tool": "drag"}; visual=unclear; refs: ea5e060e1de24168b2a302c2e5240d12
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:112; action={"params": {"button": "left", "hold_ms": 200, "x": 393, "x2": 393, "y": 458, "y2": 458}, "tool": "drag"}; visual=unclear; refs: c27d7f6b51f8452a973b6720a3446e2c
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:116; action={"params": {"button": "left", "hold_ms": 200, "x": 375, "x2": 375, "y": 452, "y2": 452}, "tool": "drag"}; visual=unclear; refs: 89cecd2f08354a93a4b1802d8ec8418c
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:120; action={"params": {"button": "left", "hold_ms": 200, "x": 355, "x2": 355, "y": 446, "y2": 446}, "tool": "drag"}; visual=unclear; refs: 9ba9221b474844f0927175709cf7c21f
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:124; action={"params": {"button": "left", "hold_ms": 200, "x": 336, "x2": 336, "y": 441, "y2": 441}, "tool": "drag"}; visual=unclear; refs: 987a392b9de0499b926062789ba1d331
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:128; action={"params": {"button": "left", "hold_ms": 200, "x": 318, "x2": 318, "y": 435, "y2": 435}, "tool": "drag"}; visual=unclear; refs: 5fc9e1d95fae45b88b769ce17b000338
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:132; action={"params": {"button": "left", "hold_ms": 200, "x": 298, "x2": 298, "y": 430, "y2": 430}, "tool": "drag"}; visual=unclear; refs: 87564a4e1c654be185a87840ed07bb46
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:136; action={"params": {"button": "left", "hold_ms": 200, "x": 277, "x2": 277, "y": 423, "y2": 423}, "tool": "drag"}; visual=unclear; refs: 88df783bb7a74920b2d2dd2d8ffebc04
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:140; action={"params": {"button": "left", "hold_ms": 200, "x": 260, "x2": 260, "y": 421, "y2": 421}, "tool": "drag"}; visual=unclear; refs: f11b60d7539c459383c6cadc0414169b
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:144; action={"params": {"button": "left", "hold_ms": 200, "x": 237, "x2": 237, "y": 405, "y2": 405}, "tool": "drag"}; visual=unclear; refs: 18e460ffbf704913bb9086cde749d6f2
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:148; action={"params": {"button": "left", "hold_ms": 200, "x": 220, "x2": 220, "y": 407, "y2": 407}, "tool": "drag"}; visual=unclear; refs: 4a14adbd27894974955b3fa356c031db
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:152; action={"params": {"button": "left", "hold_ms": 200, "x": 202, "x2": 202, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: 7cd975215f3e47e38a72f3ffd743caf8
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:156; action={"params": {"button": "left", "hold_ms": 200, "x": 182, "x2": 182, "y": 393, "y2": 393}, "tool": "drag"}; visual=unclear; refs: 929c96ad0fdc48b283435e3156abb03b
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:160; action={"params": {"button": "left", "hold_ms": 200, "x": 162, "x2": 162, "y": 388, "y2": 388}, "tool": "drag"}; visual=unclear; refs: daf8248f7ad540378833424310296e47
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:164; action={"params": {"button": "left", "hold_ms": 200, "x": 143, "x2": 143, "y": 383, "y2": 383}, "tool": "drag"}; visual=unclear; refs: 632beef4f6c2410a91c44b3a400a04cb
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:168; action={"params": {"button": "left", "hold_ms": 200, "x": 124, "x2": 124, "y": 367, "y2": 367}, "tool": "drag"}; visual=unclear; refs: 8a5a4722844c46329881f89ecd8d4b03
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:172; action={"params": {"button": "left", "hold_ms": 200, "x": 106, "x2": 106, "y": 372, "y2": 372}, "tool": "drag"}; visual=unclear; refs: 89cebee4603b474b90679b30d4e8834d
- **8.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:176; action={"params": {"button": "left", "hold_ms": 200, "x": 86, "x2": 86, "y": 367, "y2": 367}, "tool": "drag"}; visual=unclear; refs: a656db349e0d4281b4a37e17290d7725
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:180; action={"params": {"button": "left", "hold_ms": 200, "x": 67, "x2": 67, "y": 360, "y2": 360}, "tool": "drag"}; visual=unclear; refs: 136fbf89ddf348d7a75cd2024cbb7dbe
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:184; action={"params": {"button": "left", "hold_ms": 200, "x": 49, "x2": 49, "y": 356, "y2": 356}, "tool": "drag"}; visual=unclear; refs: b509ac80576543b3811bc7cb0f287a91
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:188; action={"params": {"button": "left", "hold_ms": 200, "x": 29, "x2": 29, "y": 349, "y2": 349}, "tool": "drag"}; visual=unclear; refs: 1aef529736c142a087c9381b478cc30f
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:192; action={"params": {"button": "left", "hold_ms": 200, "x": 13, "x2": 13, "y": 334, "y2": 334}, "tool": "drag"}; visual=unclear; refs: d6b29cc5faa548f6b2eeb2e702595215
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:196; action={"params": {"button": "left", "hold_ms": 200, "x": 3, "x2": 3, "y": 328, "y2": 328}, "tool": "drag"}; visual=unclear; refs: 3524fe03c34a4f6ca88c6b3688f3e1f4
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:200; action={"params": {"button": "left", "hold_ms": 200, "x": 1164, "x2": 1164, "y": 439, "y2": 439}, "tool": "drag"}; visual=unclear; refs: e0b39644618845cfb71a357d0a3aaf4d
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:204; action={"params": {"button": "left", "hold_ms": 200, "x": 1163, "x2": 1163, "y": 429, "y2": 429}, "tool": "drag"}; visual=unclear; refs: 40479695202e4c3197cc77e26b74170c
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 67, "y": 360}, {"buttons": [], "durati; visual=unclear; refs: c4a2ae038f8248a184b804b748b27316
- **10.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "w"], "mouse_endpoint": [67, 360], "release_at_end": false, "sta; refs: cbf48d38ac564a7eb29bfd5901cb1f44
- **10.60s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 68acd20791384fffa5c5ed39c74929b9
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:212; action={"params": {"button": "left", "hold_ms": 200, "x": 1057, "x2": 1057, "y": 790, "y2": 790}, "tool": "drag"}; visual=unclear; refs: ff67867bb31f4086afc5aa69c0d61a58
- **10.80s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:317", "_entity_semantic_role": "th; refs: 2e3c58a1aceb45398c0b4ce53cf1ec79
- **10.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a976109453d04c7ba5a654b05754c270
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:216; action={"params": {"button": "left", "hold_ms": 200, "x": 1028, "x2": 1028, "y": 796, "y2": 796}, "tool": "drag"}; visual=unclear; refs: 62744b2bf0ea492b9fe9232667d2b005
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:220; action={"params": {"button": "left", "hold_ms": 200, "x": 1000, "x2": 1000, "y": 806, "y2": 806}, "tool": "drag"}; visual=unclear; refs: be78b801c9d54f59b77dbe875d047e41
- **11.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:224; action={"params": {"button": "left", "hold_ms": 200, "x": 972, "x2": 972, "y": 812, "y2": 812}, "tool": "drag"}; visual=unclear; refs: 76a1c7c451834af982a1ed14956eeb01
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:228; action={"params": {"button": "left", "hold_ms": 200, "x": 942, "x2": 942, "y": 818, "y2": 818}, "tool": "drag"}; visual=unclear; refs: 1b727a7941d348c8bad171f1dddc973a
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 67, "y": 360}, {"buttons": [], "durati; visual=unclear; refs: cd7ef998c6484273b81c5eaf7d811172
- **11.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "w"], "mouse_endpoint": [67, 360], "release_at_end": false, "sta; refs: 927eeecf437848babf428ac1db2c9998
- **11.80s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 703f83cd919b4de6a1429c1216b13c1c
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:236; action={"params": {"button": "left", "hold_ms": 200, "x": 884, "x2": 884, "y": 835, "y2": 835}, "tool": "drag"}; visual=unclear; refs: 2b7044e08aa245b992e174618084e516
- **12.00s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:317", "_entity_semantic_role": "th; refs: 2fa2676b3b104919ad5ec36cb0b566b5
- **12.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0d05dc3845d04faf944bb84fde5f13ca
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:240; action={"params": {"button": "left", "hold_ms": 200, "x": 855, "x2": 855, "y": 842, "y2": 842}, "tool": "drag"}; visual=unclear; refs: 300ec477f41a4eabb43e5718afc35383
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:244; action={"params": {"button": "left", "hold_ms": 200, "x": 826, "x2": 826, "y": 849, "y2": 849}, "tool": "drag"}; visual=unclear; refs: fc21a7da1b5a43bd889a87cca75eede3
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:248; action={"params": {"button": "left", "hold_ms": 200, "x": 797, "x2": 797, "y": 857, "y2": 857}, "tool": "drag"}; visual=unclear; refs: 7b9201b19838481ebe99e810f395a4ef
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:252; action={"params": {"button": "left", "hold_ms": 200, "x": 769, "x2": 769, "y": 861, "y2": 861}, "tool": "drag"}; visual=unclear; refs: 1296c5800eb04d6da73715154e9233f5
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:256; action={"params": {"button": "left", "hold_ms": 200, "x": 742, "x2": 742, "y": 866, "y2": 866}, "tool": "drag"}; visual=unclear; refs: a24e7fc58021495cb574660adf1ce64d
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:260; action={"params": {"button": "left", "hold_ms": 200, "x": 713, "x2": 713, "y": 869, "y2": 869}, "tool": "drag"}; visual=unclear; refs: 9a070c38a1a440bea977c8602ab1e7d5
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:264; action={"params": {"button": "left", "hold_ms": 200, "x": 686, "x2": 686, "y": 874, "y2": 874}, "tool": "drag"}; visual=unclear; refs: cc734e7a08064e7f98d180510cce79e1
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:268; action={"params": {"button": "left", "hold_ms": 200, "x": 658, "x2": 658, "y": 876, "y2": 876}, "tool": "drag"}; visual=unclear; refs: f9a71103eba148eea0ebd132fffd13e9
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:272; action={"params": {"button": "left", "hold_ms": 200, "x": 630, "x2": 630, "y": 880, "y2": 880}, "tool": "drag"}; visual=unclear; refs: 1b0f4917dcbe4ea69e1e8bebed49fac5
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:276; action={"params": {"button": "left", "hold_ms": 200, "x": 601, "x2": 601, "y": 885, "y2": 885}, "tool": "drag"}; visual=unclear; refs: bf50de333087429fa1e2198665b027e0
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:280; action={"params": {"button": "left", "hold_ms": 200, "x": 572, "x2": 572, "y": 888, "y2": 888}, "tool": "drag"}; visual=unclear; refs: aecf342c94724c32a490a95e3cdfb208
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:284; action={"params": {"button": "left", "hold_ms": 200, "x": 985, "x2": 985, "y": 351, "y2": 351}, "tool": "drag"}; visual=unclear; refs: 21d5b0ef08c64f3aa3cd0edd952353ba
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:288; action={"params": {"button": "left", "hold_ms": 200, "x": 976, "x2": 976, "y": 346, "y2": 346}, "tool": "drag"}; visual=unclear; refs: 8b51fb2db8d143b1b1eeddbeee1e7a47
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:292; action={"params": {"button": "left", "hold_ms": 200, "x": 963, "x2": 963, "y": 335, "y2": 335}, "tool": "drag"}; visual=unclear; refs: 8bcb116b439e42a3b52ad8d6624f473d
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:296; action={"params": {"button": "left", "hold_ms": 200, "x": 1359, "x2": 1359, "y": 392, "y2": 392}, "tool": "drag"}; visual=unclear; refs: 82c889747428445188e958b823212530
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:300; action={"params": {"button": "left", "hold_ms": 200, "x": 1341, "x2": 1341, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: 2639a7f6c58449d1a71e6de0fb9b3d5b
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:304; action={"params": {"button": "left", "hold_ms": 200, "x": 1323, "x2": 1323, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 7af381d507b849ffadfcad0f3ae29f7a
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:308; action={"params": {"button": "left", "hold_ms": 200, "x": 1304, "x2": 1304, "y": 422, "y2": 422}, "tool": "drag"}; visual=unclear; refs: 7aa7ea7d846841f59983755a8d2a807d
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:312; action={"params": {"button": "left", "hold_ms": 200, "x": 1287, "x2": 1287, "y": 432, "y2": 432}, "tool": "drag"}; visual=unclear; refs: 8de074d534cf44d29dd1756d82414be1
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:316; action={"params": {"button": "left", "hold_ms": 200, "x": 1270, "x2": 1270, "y": 442, "y2": 442}, "tool": "drag"}; visual=unclear; refs: 79d13766426e409b86c5a65472fee215
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:320; action={"params": {"button": "left", "hold_ms": 200, "x": 1251, "x2": 1251, "y": 451, "y2": 451}, "tool": "drag"}; visual=unclear; refs: 1630d4da5ebf41a6b31dd477a93d1b38
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:324; action={"params": {"button": "left", "hold_ms": 200, "x": 1235, "x2": 1235, "y": 459, "y2": 459}, "tool": "drag"}; visual=unclear; refs: f8ce20d373f0463ea25b4373f2ddb035
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:328; action={"params": {"button": "left", "hold_ms": 200, "x": 1217, "x2": 1217, "y": 469, "y2": 469}, "tool": "drag"}; visual=unclear; refs: 68b72682d9d94e0d8c7eeec175e3326b
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:332; action={"params": {"button": "left", "hold_ms": 200, "x": 1199, "x2": 1199, "y": 479, "y2": 479}, "tool": "drag"}; visual=unclear; refs: b011bf82cf80434eb73a86a62e57c9cc
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:336; action={"params": {"button": "left", "hold_ms": 200, "x": 1181, "x2": 1181, "y": 489, "y2": 489}, "tool": "drag"}; visual=unclear; refs: 567c4a91a4d54480aca85a2798417776
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:340; action={"params": {"button": "left", "hold_ms": 200, "x": 1164, "x2": 1164, "y": 499, "y2": 499}, "tool": "drag"}; visual=unclear; refs: 39f7b4bba0ce48cd91cd2eae562d0f3a
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:344; action={"params": {"button": "left", "hold_ms": 200, "x": 1147, "x2": 1147, "y": 507, "y2": 507}, "tool": "drag"}; visual=unclear; refs: 606c7e2b80df42adafe3b5225b02cc88
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:348; action={"params": {"button": "left", "hold_ms": 200, "x": 1129, "x2": 1129, "y": 518, "y2": 518}, "tool": "drag"}; visual=unclear; refs: bd2d64e574bc44adbae50b7957503789
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:352; action={"params": {"button": "left", "hold_ms": 200, "x": 1111, "x2": 1111, "y": 527, "y2": 527}, "tool": "drag"}; visual=unclear; refs: 7359d8387045413d938f0eaa86e69379
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:356; action={"params": {"button": "left", "hold_ms": 200, "x": 1093, "x2": 1093, "y": 537, "y2": 537}, "tool": "drag"}; visual=unclear; refs: de796c54443d429a88d775c2b65b463e
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:364; action={"params": {"button": "left", "hold_ms": 200, "x": 1061, "x2": 1061, "y": 554, "y2": 554}, "tool": "drag"}; visual=unclear; refs: ffeb4176186b4ca3955e5ecad9675af0
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:368; action={"params": {"button": "left", "hold_ms": 200, "x": 1042, "x2": 1042, "y": 565, "y2": 565}, "tool": "drag"}; visual=unclear; refs: 512b7f71a6114835b9c35da47a1b83c5
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:372; action={"params": {"button": "left", "hold_ms": 200, "x": 1023, "x2": 1023, "y": 574, "y2": 574}, "tool": "drag"}; visual=unclear; refs: 414fa7ff0f904a319b9c822de4b19f92
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:376; action={"params": {"button": "left", "hold_ms": 200, "x": 1005, "x2": 1005, "y": 584, "y2": 584}, "tool": "drag"}; visual=unclear; refs: 16086cb65ff6436dae5a5dcfe3503713
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:380; action={"params": {"button": "left", "hold_ms": 200, "x": 988, "x2": 988, "y": 594, "y2": 594}, "tool": "drag"}; visual=unclear; refs: afb72ac750ec41ed916a3e29382e8fa7
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:384; action={"params": {"button": "left", "hold_ms": 200, "x": 969, "x2": 969, "y": 603, "y2": 603}, "tool": "drag"}; visual=unclear; refs: 3e5d5c99f83d4b15af606303eec8a025
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:388; action={"params": {"button": "left", "hold_ms": 200, "x": 953, "x2": 953, "y": 612, "y2": 612}, "tool": "drag"}; visual=unclear; refs: e90d39aa624b4b87a6b893da275702b3
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:392; action={"params": {"button": "left", "hold_ms": 200, "x": 933, "x2": 933, "y": 622, "y2": 622}, "tool": "drag"}; visual=unclear; refs: a7970ec0e8d44eb48a4bba3b9dd02e86
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:396; action={"params": {"button": "left", "hold_ms": 200, "x": 918, "x2": 918, "y": 632, "y2": 632}, "tool": "drag"}; visual=unclear; refs: 6ae7f055c464468a88e227a906f3ae4d
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:400; action={"params": {"button": "left", "hold_ms": 200, "x": 899, "x2": 899, "y": 640, "y2": 640}, "tool": "drag"}; visual=unclear; refs: 858b1015cdae440bb731e44988913ed1
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:404; action={"params": {"button": "left", "hold_ms": 200, "x": 881, "x2": 881, "y": 650, "y2": 650}, "tool": "drag"}; visual=unclear; refs: c0fea83cbcd449d3987c43c7aa5250c9
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:408; action={"params": {"button": "left", "hold_ms": 200, "x": 863, "x2": 863, "y": 661, "y2": 661}, "tool": "drag"}; visual=unclear; refs: 3fadca3cdcb2410f861978237e18c675
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:412; action={"params": {"button": "left", "hold_ms": 200, "x": 200, "x2": 200, "y": 357, "y2": 357}, "tool": "drag"}; visual=unclear; refs: b535474398614c91ac72332e1ce4aacb
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:416; action={"params": {"button": "left", "hold_ms": 200, "x": 180, "x2": 180, "y": 355, "y2": 355}, "tool": "drag"}; visual=unclear; refs: 2ad1eb0b252d46d9b9676c2e17d3e36a
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:420; action={"params": {"button": "left", "hold_ms": 200, "x": 160, "x2": 160, "y": 355, "y2": 355}, "tool": "drag"}; visual=unclear; refs: 7bd602abadf94badb00d8e8cbffb2637
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:424; action={"params": {"button": "left", "hold_ms": 200, "x": 139, "x2": 139, "y": 354, "y2": 354}, "tool": "drag"}; visual=unclear; refs: 7f4e02e757d24b92b95a6ad5198839fe
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:428; action={"params": {"button": "left", "hold_ms": 200, "x": 121, "x2": 121, "y": 352, "y2": 352}, "tool": "drag"}; visual=unclear; refs: 90a263f442df423c8ef0f16fd00e2838
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:432; action={"params": {"button": "left", "hold_ms": 200, "x": 100, "x2": 100, "y": 351, "y2": 351}, "tool": "drag"}; visual=unclear; refs: fab9da672a734a559bfec5572e6b6272
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:436; action={"params": {"button": "left", "hold_ms": 200, "x": 79, "x2": 79, "y": 350, "y2": 350}, "tool": "drag"}; visual=unclear; refs: db9d4461d009472a88d5fad40a5096dc
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:444; action={"params": {"button": "left", "hold_ms": 200, "x": 40, "x2": 40, "y": 348, "y2": 348}, "tool": "drag"}; visual=unclear; refs: ad329f3fcce24a08b96ea7094ed45686
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:448; action={"params": {"button": "left", "hold_ms": 200, "x": 19, "x2": 19, "y": 346, "y2": 346}, "tool": "drag"}; visual=unclear; refs: 8ed3008918f741379e462ad81e70f991
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:452; action={"params": {"button": "left", "hold_ms": 200, "x": 8, "x2": 8, "y": 344, "y2": 344}, "tool": "drag"}; visual=unclear; refs: 15c5a4b26a604c58b848e54a2a9a7b87
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:456; action={"params": {"button": "left", "hold_ms": 200, "x": 596, "x2": 596, "y": 170, "y2": 170}, "tool": "drag"}; visual=unclear; refs: 680509b57d1c41019c097ce134847883
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:460; action={"params": {"button": "left", "hold_ms": 200, "x": 586, "x2": 586, "y": 165, "y2": 165}, "tool": "drag"}; visual=unclear; refs: 2cea883df23a4d45947412976b334fc8
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:464; action={"params": {"button": "left", "hold_ms": 200, "x": 573, "x2": 573, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: eb1e692c056442b2ae006215ed46147d
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:468; action={"params": {"button": "left", "hold_ms": 200, "x": 566, "x2": 566, "y": 153, "y2": 153}, "tool": "drag"}; visual=unclear; refs: 0df57a74cf2b4903a05039f6ddd43e71
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:472; action={"params": {"button": "left", "hold_ms": 200, "x": 556, "x2": 556, "y": 153, "y2": 153}, "tool": "drag"}; visual=unclear; refs: 8c535880f714441a9c7efd937e312036
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:476; action={"params": {"button": "left", "hold_ms": 200, "x": 544, "x2": 544, "y": 145, "y2": 145}, "tool": "drag"}; visual=unclear; refs: 862b2f829c30478abf5d4737d8dc1f99
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:480; action={"params": {"button": "left", "hold_ms": 200, "x": 673, "x2": 673, "y": 269, "y2": 269}, "tool": "drag"}; visual=unclear; refs: b00ec7d49df04331aebf7f40d7fe599a
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:484; action={"params": {"button": "left", "hold_ms": 200, "x": 656, "x2": 656, "y": 262, "y2": 262}, "tool": "drag"}; visual=unclear; refs: 62f7a278258d4b839c12ebe0b65ba8ab
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:488; action={"params": {"button": "left", "hold_ms": 200, "x": 637, "x2": 637, "y": 252, "y2": 252}, "tool": "drag"}; visual=unclear; refs: 2ac25f5ee7ae4a4aab81617941034ca8
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:492; action={"params": {"button": "left", "hold_ms": 200, "x": 619, "x2": 619, "y": 247, "y2": 247}, "tool": "drag"}; visual=unclear; refs: 400e97b189dd454a827d1887ca4b2cee
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:496; action={"params": {"button": "left", "hold_ms": 200, "x": 600, "x2": 600, "y": 237, "y2": 237}, "tool": "drag"}; visual=unclear; refs: c3f94f3b2f07496fa95af6927f1d0c64
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:500; action={"params": {"button": "left", "hold_ms": 200, "x": 582, "x2": 582, "y": 230, "y2": 230}, "tool": "drag"}; visual=unclear; refs: 70ae5c08166642e4a8d4c40669ae0ad4
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:504; action={"params": {"button": "left", "hold_ms": 200, "x": 563, "x2": 563, "y": 221, "y2": 221}, "tool": "drag"}; visual=unclear; refs: 4dd018d0e9624889b95420e65a4a992a
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:508; action={"params": {"button": "left", "hold_ms": 200, "x": 544, "x2": 544, "y": 214, "y2": 214}, "tool": "drag"}; visual=unclear; refs: bdad527cc52441eea295ba7a8ba33381
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:512; action={"params": {"button": "left", "hold_ms": 200, "x": 524, "x2": 524, "y": 205, "y2": 205}, "tool": "drag"}; visual=unclear; refs: 3a31426c011841b694eca17ee1b00bdb
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:516; action={"params": {"button": "left", "hold_ms": 200, "x": 504, "x2": 504, "y": 195, "y2": 195}, "tool": "drag"}; visual=unclear; refs: 11bed1a5fb4c481e84e25d6e1cc3aa9a
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:520; action={"params": {"button": "left", "hold_ms": 200, "x": 488, "x2": 488, "y": 188, "y2": 188}, "tool": "drag"}; visual=unclear; refs: fe15620004264e519f04c53d9d13d49b
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:524; action={"params": {"button": "left", "hold_ms": 200, "x": 469, "x2": 469, "y": 181, "y2": 181}, "tool": "drag"}; visual=unclear; refs: 90794c755ad74b2ea9c41e6e8a52de6f
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:528; action={"params": {"button": "left", "hold_ms": 200, "x": 451, "x2": 451, "y": 173, "y2": 173}, "tool": "drag"}; visual=unclear; refs: 7f7300e27f3b475dba67dde928f93c13
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:532; action={"params": {"button": "left", "hold_ms": 200, "x": 432, "x2": 432, "y": 166, "y2": 166}, "tool": "drag"}; visual=unclear; refs: 597a0e7076554d4da71b24c47dd7f70a
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:536; action={"params": {"button": "left", "hold_ms": 200, "x": 415, "x2": 415, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: 602cf5c5a01c4f97a6cce95b75c3e261
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:540; action={"params": {"button": "left", "hold_ms": 200, "x": 17, "x2": 17, "y": 565, "y2": 565}, "tool": "drag"}; visual=unclear; refs: c837655b20634714ac1723eee09cf763
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:544; action={"params": {"button": "left", "hold_ms": 200, "x": 1216, "x2": 1216, "y": 458, "y2": 458}, "tool": "drag"}; visual=unclear; refs: 2ec0fd373788461b8714b85bbd1e2a18
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:548; action={"params": {"button": "left", "hold_ms": 200, "x": 1197, "x2": 1197, "y": 451, "y2": 451}, "tool": "drag"}; visual=unclear; refs: b8e44b0578bd460196913fb7d45812e7
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:552; action={"params": {"button": "left", "hold_ms": 200, "x": 358, "x2": 358, "y": 68, "y2": 68}, "tool": "drag"}; visual=unclear; refs: 35c40e7e882a46f5841a32e09136672b
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:556; action={"params": {"button": "left", "hold_ms": 200, "x": 374, "x2": 374, "y": 39, "y2": 39}, "tool": "drag"}; visual=unclear; refs: caf79ae3d59646c19852aba5c28e3703
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:564; action={"params": {"button": "left", "hold_ms": 200, "x": 296, "x2": 296, "y": 122, "y2": 122}, "tool": "drag"}; visual=unclear; refs: 321c076d958241868c26ac9e6f39123f
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:568; action={"params": {"button": "left", "hold_ms": 200, "x": 267, "x2": 267, "y": 95, "y2": 95}, "tool": "drag"}; visual=unclear; refs: 64c5fd3d61094fdd9a916537bf01615f
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:572; action={"params": {"button": "left", "hold_ms": 200, "x": 249, "x2": 249, "y": 87, "y2": 87}, "tool": "drag"}; visual=unclear; refs: 1e70c24aba3d4daca401dc5ca5a84fe1
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:576; action={"params": {"button": "left", "hold_ms": 200, "x": 228, "x2": 228, "y": 78, "y2": 78}, "tool": "drag"}; visual=unclear; refs: 1d538547feac4b66925e7a77a3d9e078
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:580; action={"params": {"button": "left", "hold_ms": 200, "x": 316, "x2": 316, "y": 41, "y2": 41}, "tool": "drag"}; visual=unclear; refs: 1645e35b8af9494296c57e4d56ced987
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:584; action={"params": {"button": "left", "hold_ms": 200, "x": 310, "x2": 310, "y": 38, "y2": 38}, "tool": "drag"}; visual=unclear; refs: c02ad59615f84ae9ae700bca29ebfacf
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:588; action={"params": {"button": "left", "hold_ms": 200, "x": 176, "x2": 176, "y": 55, "y2": 55}, "tool": "drag"}; visual=unclear; refs: a80bc0a24e074c3e9c42bb0bc9e98444
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:592; action={"params": {"button": "left", "hold_ms": 200, "x": 156, "x2": 156, "y": 53, "y2": 53}, "tool": "drag"}; visual=unclear; refs: 4dd6a7070ea84c47b1aba07edf28d909
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:596; action={"params": {"button": "left", "hold_ms": 200, "x": 135, "x2": 135, "y": 47, "y2": 47}, "tool": "drag"}; visual=unclear; refs: 180f856eb4614fa394580c0431348b6e
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:600; action={"params": {"button": "left", "hold_ms": 200, "x": 122, "x2": 122, "y": 27, "y2": 27}, "tool": "drag"}; visual=unclear; refs: ea512e37e1f44867b57a2f4ace1bad4b
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:604; action={"params": {"button": "left", "hold_ms": 200, "x": 107, "x2": 107, "y": 23, "y2": 23}, "tool": "drag"}; visual=unclear; refs: 1939302b05ae476793754fc3ad772d68
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:608; action={"params": {"button": "left", "hold_ms": 200, "x": 255, "x2": 255, "y": 13, "y2": 13}, "tool": "drag"}; visual=unclear; refs: be112aa03b77435d871ccb648ef570e6
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:612; action={"params": {"button": "left", "hold_ms": 200, "x": 248, "x2": 248, "y": 10, "y2": 10}, "tool": "drag"}; visual=unclear; refs: e4683d5c8d744d08bcee148342aea5d5
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:616; action={"params": {"button": "left", "hold_ms": 200, "x": 242, "x2": 242, "y": 7, "y2": 7}, "tool": "drag"}; visual=unclear; refs: f55277ab69b041d1acf6d59ecb7e5c5b
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:620; action={"params": {"button": "left", "hold_ms": 200, "x": 223, "x2": 223, "y": 5, "y2": 5}, "tool": "drag"}; visual=unclear; refs: c5b6e82c2c154d4a94b825285bad2d23
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:624; action={"params": {"button": "left", "hold_ms": 200, "x": 845, "x2": 845, "y": 311, "y2": 311}, "tool": "drag"}; visual=unclear; refs: 59f9377a4a864bfda8c9c0c1c2903cd4
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:628; action={"params": {"button": "left", "hold_ms": 200, "x": 826, "x2": 826, "y": 304, "y2": 304}, "tool": "drag"}; visual=unclear; refs: 49ffe37b047a4f2a99bd0428e794d0a9
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:632; action={"params": {"button": "left", "hold_ms": 200, "x": 196, "x2": 196, "y": 2, "y2": 2}, "tool": "drag"}; visual=unclear; refs: 363fad81ada040bc9d98be959c313c78
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:636; action={"params": {"button": "left", "hold_ms": 200, "x": 791, "x2": 791, "y": 289, "y2": 289}, "tool": "drag"}; visual=unclear; refs: 4a09e463e6854bf18bb80d74ce1ca792
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:644; action={"params": {"button": "left", "hold_ms": 200, "x": 753, "x2": 753, "y": 275, "y2": 275}, "tool": "drag"}; visual=unclear; refs: cd14bffba382439192903a337f474830
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:648; action={"params": {"button": "left", "hold_ms": 200, "x": 733, "x2": 733, "y": 267, "y2": 267}, "tool": "drag"}; visual=unclear; refs: a903321226b348d8b03a12aae3049350
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:652; action={"params": {"button": "left", "hold_ms": 200, "x": 714, "x2": 714, "y": 259, "y2": 259}, "tool": "drag"}; visual=unclear; refs: 36ba0a58ef1540a893a332430d255ab5
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:656; action={"params": {"button": "left", "hold_ms": 200, "x": 694, "x2": 694, "y": 250, "y2": 250}, "tool": "drag"}; visual=unclear; refs: eafb032de5e647698c97405b2e298833
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:660; action={"params": {"button": "left", "hold_ms": 200, "x": 678, "x2": 678, "y": 242, "y2": 242}, "tool": "drag"}; visual=unclear; refs: a343082146cc45028897054ee5c00925
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:664; action={"params": {"button": "left", "hold_ms": 200, "x": 660, "x2": 660, "y": 234, "y2": 234}, "tool": "drag"}; visual=unclear; refs: ca1d63bffaa942158e3979de401a873d
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:668; action={"params": {"button": "left", "hold_ms": 200, "x": 642, "x2": 642, "y": 230, "y2": 230}, "tool": "drag"}; visual=unclear; refs: 087e3d693a3f4f9dac26ff33a2942acf
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:672; action={"params": {"button": "left", "hold_ms": 200, "x": 623, "x2": 623, "y": 224, "y2": 224}, "tool": "drag"}; visual=unclear; refs: 817a283ba7424a55a2027c6ec0a6e169
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 68dac9a94b624a66ab9af508a89d6f30
- **34.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 680}; refs: c4c510d8d31848ffbc26bd9c965aedfc
- **34.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 5e1d619e7ded45699d41b0086cf39835
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:680; action={"params": {"button": "left", "hold_ms": 200, "x": 587, "x2": 587, "y": 210, "y2": 210}, "tool": "drag"}; visual=unclear; refs: 5c09d7e35ed04663ba720c383b5d55cb
- **34.20s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:1839", "_entity_semantic_role": "t; refs: 7bae38e119d84ae4b9a1c59de225b3b7
- **34.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 78dec9d4df8d427c8c6d2e251cdf39f9
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:684; action={"params": {"button": "left", "hold_ms": 200, "x": 567, "x2": 567, "y": 201, "y2": 201}, "tool": "drag"}; visual=unclear; refs: 47ea5511195743c2a82da13ed5921553
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:688; action={"params": {"button": "left", "hold_ms": 200, "x": 549, "x2": 549, "y": 194, "y2": 194}, "tool": "drag"}; visual=unclear; refs: b07f2f93f99e4beea47fd1f50b281ba1
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:692; action={"params": {"button": "left", "hold_ms": 200, "x": 530, "x2": 530, "y": 187, "y2": 187}, "tool": "drag"}; visual=unclear; refs: 06749c47bd0a43048d4e600ef391f84c
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:696; action={"params": {"button": "left", "hold_ms": 200, "x": 511, "x2": 511, "y": 179, "y2": 179}, "tool": "drag"}; visual=unclear; refs: d8a867e0258e487aa22ada31aac183e6
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:700; action={"params": {"button": "left", "hold_ms": 200, "x": 494, "x2": 494, "y": 171, "y2": 171}, "tool": "drag"}; visual=unclear; refs: 4ab7421d69f64f6d8f9413da2446ec3d
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:704; action={"params": {"button": "left", "hold_ms": 200, "x": 474, "x2": 474, "y": 165, "y2": 165}, "tool": "drag"}; visual=unclear; refs: 19b15d343ff144d995ef7581eed4e3f0
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:708; action={"params": {"button": "left", "hold_ms": 200, "x": 456, "x2": 456, "y": 158, "y2": 158}, "tool": "drag"}; visual=unclear; refs: d6533c5d30444d8698bcaaf4925d3a56
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:712; action={"params": {"button": "left", "hold_ms": 200, "x": 438, "x2": 438, "y": 151, "y2": 151}, "tool": "drag"}; visual=unclear; refs: cf3012c5411845d1998568f48b28d9a3
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:716; action={"params": {"button": "left", "hold_ms": 200, "x": 419, "x2": 419, "y": 143, "y2": 143}, "tool": "drag"}; visual=unclear; refs: 17098fddc9a14b84aedf0d40f9839b3d
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:720; action={"params": {"button": "left", "hold_ms": 200, "x": 400, "x2": 400, "y": 136, "y2": 136}, "tool": "drag"}; visual=unclear; refs: 1235fa871e4e4b3ca965bfe742134c82
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:724; action={"params": {"button": "left", "hold_ms": 200, "x": 381, "x2": 381, "y": 128, "y2": 128}, "tool": "drag"}; visual=unclear; refs: 09864448b7d0464babfb3506780680fc
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:728; action={"params": {"button": "left", "hold_ms": 200, "x": 363, "x2": 363, "y": 121, "y2": 121}, "tool": "drag"}; visual=unclear; refs: da846372318e45639e615adaf460a470
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:732; action={"params": {"button": "left", "hold_ms": 200, "x": 344, "x2": 344, "y": 113, "y2": 113}, "tool": "drag"}; visual=unclear; refs: 2ddab521cdef481c84e4d0c31e747e18
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:736; action={"params": {"button": "left", "hold_ms": 200, "x": 326, "x2": 326, "y": 106, "y2": 106}, "tool": "drag"}; visual=unclear; refs: ad91ea2078ef4fcaa8a1559b006cf090
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:740; action={"params": {"button": "left", "hold_ms": 200, "x": 308, "x2": 308, "y": 100, "y2": 100}, "tool": "drag"}; visual=unclear; refs: 0c9c0a0759874eb6b6dcd02b8d314026
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:744; action={"params": {"button": "left", "hold_ms": 200, "x": 288, "x2": 288, "y": 92, "y2": 92}, "tool": "drag"}; visual=unclear; refs: 31ae0f668a7449be83deb7692fc3f0fd
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5c48905b292a491fb45d42b700606ba2
- **37.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 752}; refs: 241e321155854412902296ea2864bcc8
- **37.60s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 533f24f5612d4e6aaeafbe10f3e4b1dd
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:752; action={"params": {"button": "left", "hold_ms": 200, "x": 251, "x2": 251, "y": 78, "y2": 78}, "tool": "drag"}; visual=unclear; refs: 41a32000bd8f449ca183076df775593a
- **37.80s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:1839", "_entity_semantic_role": "t; refs: 88ba399447f44402a5960fe75c6610f9
- **37.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ed59f188fb9d4190a3af18bea445b53a
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:756; action={"params": {"button": "left", "hold_ms": 200, "x": 232, "x2": 232, "y": 69, "y2": 69}, "tool": "drag"}; visual=unclear; refs: 4ece3449f6914cc3aa9cc486da43ff4b
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:764; action={"params": {"button": "left", "hold_ms": 200, "x": 195, "x2": 195, "y": 55, "y2": 55}, "tool": "drag"}; visual=unclear; refs: 8ce6077f690743dea260bfe2de76d353
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:768; action={"params": {"button": "left", "hold_ms": 200, "x": 178, "x2": 178, "y": 49, "y2": 49}, "tool": "drag"}; visual=unclear; refs: 7c32737c418e41059708e04fa873b60b
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; repeated 2 times through 38.8s; refs: 8e33c38f03334d1c8fbe6320163705d6, 5810c0dfdf1148bb994c1dc81fe5716e
- **38.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 776}; refs: 1d91b8fc709e4b2482df83eaeb4b0dcc
- **38.80s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 5b9d68247260452fa8e08ed0c69ac69f
- **39.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd9801e2e65643a88ae04ee62626e779
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe94320e13fb4b2b8a3ef0ede9985a74
- **39.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 62387544d0dd453eb0c598516f501c8a
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d2a49dafc6c44bb49f68fa9945907338
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17f168cd7b1f45fbaefd41c7e6d8d9a4
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eda180e407224bdaa115e5053fadee35
- **39.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dbd6dd6395e741b5bed19cfe59390e78
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3d2fcde5207d4b0ab8cbd621a1b8661b
- **39.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d788c775285044cb9526f055d22eb2da
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8de6eee3bc549e68e143cdea855f14a
- **40.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e11ce19b4f64da48f2ee412f5e77a7a
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:800; action={"params": {"button": "left", "hold_ms": 200, "x": 667, "x2": 667, "y": 460, "y2": 460}, "tool": "drag"}; visual=unclear; refs: 12070f88ab1b4058a3ecf515b033b256
- **40.20s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:2744", "_entity_semantic_role": "t; refs: d26889f2a2c74537804b97d9473985ca
- **40.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 494b27fb3d0d47b9a81d3e203b366966
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3dfeaceac9bc4ea68531a4daccb25fe8
- **40.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 808}; refs: 67776b58dc0247db94e3cfdf26c219eb
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2844f0af0353419da7b620f04858df6e
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee835aa80aeb460e908ce8965b7e765e
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1f1a4a5e79324ca3817c114451986698
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 34640ea695254c55b3a9359801390d82
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aad0310e3bff454c8c797ef4b44e0c5f
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1777b4711f9a446485d112e84ad54d40
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c0bc9d1d6b549bb92a2091e8b57ffcb
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 52d47ea989034be798a7fde7a9b60c08
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c05c1d54b6164e7eab2210fac1cfb335
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f8ac4bdf8dc422f80ad6fed976ad397
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 68c3fcd987cf4977b4f5f6db467b120f
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2300977e9b4842e78b99fcb9aab637eb
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22ff689b4b7c4677a0779cc9a81721f0
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e3a00b750b2420a982a7c649aa6073f
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbc5f33eb4cb49b3b353061903ddd9f3
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:836; action={"params": {"button": "left", "hold_ms": 200, "x": 928, "x2": 928, "y": 802, "y2": 802}, "tool": "drag"}; visual=unclear; refs: 05b394b5e7a04ad2b209ef4fdbae471f
- **42.20s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:2886", "_entity_semantic_role": "t; refs: eb8d65e5d9f34c8a90d4b06399c885e7
- **42.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 67f207f1762c4167aa700a2c2e1560d8
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9ba8dd5aec804e9db47c99c805e73f4b
- **42.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 848}; refs: 096ae14d9afe4924ad9ecc28255191df
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2ac9d35200e4f80aea9ad81c8e2d5f6
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e3843d43ff54b3aa1f3df310379fd80
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f07f6e7ebe7649cea2119857bd612af3
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c46ef12a3c3b419c92d01626adf57287
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d71d72c666fa4d6bb36cfa0cc29afeb7
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:856; action={"params": {"button": "left", "hold_ms": 200, "x": 514, "x2": 514, "y": 449, "y2": 449}, "tool": "drag"}; visual=unclear; refs: 490bd8dd78e944a6867ff7d857f55f41
- **43.00s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:2940", "_entity_semantic_role": "t; refs: dbc2a497c94a451b8caa2204a60bb10d
- **43.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7c8270ed7ac34af592a12e3b1c72cb3f
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 706e773caa6542aabc270d1471656234
- **43.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6d7db3d9d9f4ed2bfdc0945e5c536cf
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:864; action={"params": {"button": "left", "hold_ms": 200, "x": 489, "x2": 489, "y": 446, "y2": 446}, "tool": "drag"}; visual=unclear; refs: 4ab44f28d04c473eb019f9703613d3f5
- **43.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 62e778be3df14882b2d15e00bb6976fb
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e34ed9e462974397be9dc0ceceedf96f
- **43.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 872}; refs: 332f56617c424debbf2e768fa48e9c76
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6b5c866cdb74455a69cc5b357bc55f8
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1fb355c798d64f1291032f91d677b4ab
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9814c59bf1614b3f85302083c360639e
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: de105962d685438b955624a997de2712
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 215fb92a631445b2ba6940fa30e0f772
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e62ce964e8254a0c98cf4225e2f9c879
- **44.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97cfded17247474ca5a302378ea4e025
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:884; action={"params": {"button": "left", "hold_ms": 200, "x": 1568, "x2": 1568, "y": 462, "y2": 462}, "tool": "drag"}; visual=unclear; refs: d62962ad72424c3c83a31d1227816dc5
- **44.40s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:3038", "_entity_semantic_role": "t; refs: 65f929b334e14536ab4e650630107728
- **44.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 00328b848f27450ba9685f1ab32ee6c5
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:888; action={"params": {"button": "left", "hold_ms": 200, "x": 1558, "x2": 1558, "y": 466, "y2": 466}, "tool": "drag"}; visual=unclear; refs: 28fb1fa8e179495fa504e6023874ac5b
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:892; action={"params": {"button": "left", "hold_ms": 200, "x": 95, "x2": 95, "y": 793, "y2": 793}, "tool": "drag"}; visual=unclear; refs: 0f956aecf891496d90af4d57af441c6a
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 235c1ce6da88449792118b39a067469f
- **45.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 900}; refs: 593e4234ebeb4e79946df03bf21437d6
- **45.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: b9fd537360a747629a98bb07da74fab7
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:900; action={"params": {"button": "left", "hold_ms": 200, "x": 1531, "x2": 1531, "y": 475, "y2": 475}, "tool": "drag"}; visual=unclear; refs: 3a499fa6ae91410ebf6c7b9603d7675a
- **45.20s | G4** Physical input dispatched: click_hold; action={"_candidate_key": "click:cpu-visual-target:cpu-provisional:gga-1:asteroid_capitalist:3038", "_entity_semantic_role": "t; refs: b2040918577a4358b5acb09834b27d0c
- **45.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8a39e67123254f559ccd2894362b2050
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:904; action={"params": {"button": "left", "hold_ms": 200, "x": 1520, "x2": 1520, "y": 477, "y2": 477}, "tool": "drag"}; visual=unclear; refs: 0ccec55e609e452b9652a3ad40b2f861
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:908; action={"params": {"button": "left", "hold_ms": 200, "x": 1508, "x2": 1508, "y": 480, "y2": 480}, "tool": "drag"}; visual=unclear; refs: 7ec3b795a4e444c888c8cb745238fadd
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:912; action={"params": {"button": "left", "hold_ms": 200, "x": 1497, "x2": 1497, "y": 485, "y2": 485}, "tool": "drag"}; visual=unclear; refs: 9d74a44a8f9d45fc9cc4dc485c62b5b3
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:916; action={"params": {"button": "left", "hold_ms": 200, "x": 1490, "x2": 1490, "y": 487, "y2": 487}, "tool": "drag"}; visual=unclear; refs: b4f23605d8ae44e49273de51045abd07
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:920; action={"params": {"button": "left", "hold_ms": 200, "x": 1477, "x2": 1477, "y": 491, "y2": 491}, "tool": "drag"}; visual=unclear; refs: 71a38a571269469d982bf18fd511931f
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:924; action={"params": {"button": "left", "hold_ms": 200, "x": 1563, "x2": 1563, "y": 415, "y2": 415}, "tool": "drag"}; visual=unclear; refs: a3b5db6146c74f4f97da1c73511dafa0
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:928; action={"params": {"button": "left", "hold_ms": 200, "x": 1553, "x2": 1553, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: fa6d32bf24544bb1bd92a02e3d9d922c
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:932; action={"params": {"button": "left", "hold_ms": 200, "x": 1538, "x2": 1538, "y": 404, "y2": 404}, "tool": "drag"}; visual=unclear; refs: b1bd195b2c074760a37382a01625c5d3
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:936; action={"params": {"button": "left", "hold_ms": 200, "x": 1522, "x2": 1522, "y": 389, "y2": 389}, "tool": "drag"}; visual=unclear; refs: adb8b5b0dfe24611b9f18fe257c729ac
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:940; action={"params": {"button": "left", "hold_ms": 200, "x": 1436, "x2": 1436, "y": 506, "y2": 506}, "tool": "drag"}; visual=unclear; refs: 339a8235ba354ab9af4c44c2b70773bc
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:944; action={"params": {"button": "left", "hold_ms": 200, "x": 1498, "x2": 1498, "y": 388, "y2": 388}, "tool": "drag"}; visual=unclear; refs: fd25d38c3d2348be963a90bd9683a05f
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:948; action={"params": {"button": "left", "hold_ms": 200, "x": 1489, "x2": 1489, "y": 392, "y2": 392}, "tool": "drag"}; visual=unclear; refs: 9faea20e31c148afa30cb58023bcdc2a
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:952; action={"params": {"button": "left", "hold_ms": 200, "x": 1493, "x2": 1493, "y": 416, "y2": 416}, "tool": "drag"}; visual=unclear; refs: 3747d0817f3841b986268c7d59bd1bac
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:956; action={"params": {"button": "left", "hold_ms": 200, "x": 1483, "x2": 1483, "y": 419, "y2": 419}, "tool": "drag"}; visual=unclear; refs: 8f096815fc24481b9412d9225716efd8
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:964; action={"params": {"button": "left", "hold_ms": 200, "x": 1462, "x2": 1462, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: e75da820eca14bdd82d79f88ca4f956e
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:968; action={"params": {"button": "left", "hold_ms": 200, "x": 1444, "x2": 1444, "y": 423, "y2": 423}, "tool": "drag"}; visual=unclear; refs: 783285a35c5f4f629805c8a3e2c1e11f
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:972; action={"params": {"button": "left", "hold_ms": 200, "x": 1441, "x2": 1441, "y": 412, "y2": 412}, "tool": "drag"}; visual=unclear; refs: bc68f65b2a12442196343c169340f42b
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:976; action={"params": {"button": "left", "hold_ms": 200, "x": 1432, "x2": 1432, "y": 409, "y2": 409}, "tool": "drag"}; visual=unclear; refs: bd3b42c9e4a741e08b347413f7ef759e
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:980; action={"params": {"button": "left", "hold_ms": 200, "x": 1340, "x2": 1340, "y": 536, "y2": 536}, "tool": "drag"}; visual=unclear; refs: af1c811200fb4f8b970106a10e762675
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:984; action={"params": {"button": "left", "hold_ms": 200, "x": 1330, "x2": 1330, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: 7ad4264bd8034975b6a7b52e30cf1d36
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:988; action={"params": {"button": "left", "hold_ms": 200, "x": 1319, "x2": 1319, "y": 542, "y2": 542}, "tool": "drag"}; visual=unclear; refs: ec7a5e3ab4b445f481bdfcfa7c594889
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:992; action={"params": {"button": "left", "hold_ms": 200, "x": 1309, "x2": 1309, "y": 546, "y2": 546}, "tool": "drag"}; visual=unclear; refs: 86d7e7bf5e454d71a84c2c75c6ad4bdb
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:996; action={"params": {"button": "left", "hold_ms": 200, "x": 1301, "x2": 1301, "y": 549, "y2": 549}, "tool": "drag"}; visual=unclear; refs: d381108ddd83410c9c37728084f12b28
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1000; action={"params": {"button": "left", "hold_ms": 200, "x": 1289, "x2": 1289, "y": 552, "y2": 552}, "tool": "drag"}; visual=unclear; refs: a45dc8a6882546bc91d5ea1f30424219
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1004; action={"params": {"button": "left", "hold_ms": 200, "x": 1283, "x2": 1283, "y": 556, "y2": 556}, "tool": "drag"}; visual=unclear; refs: d434af6cd0664c5799a3c3436762cdae
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1008; action={"params": {"button": "left", "hold_ms": 200, "x": 1272, "x2": 1272, "y": 560, "y2": 560}, "tool": "drag"}; visual=unclear; refs: e7a292f63883406689366259b4c762af
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1012; action={"params": {"button": "left", "hold_ms": 200, "x": 1340, "x2": 1340, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 38d2edb1762d42b5aa8deecf4214d3cc
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1016; action={"params": {"button": "left", "hold_ms": 200, "x": 1331, "x2": 1331, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 47cc79ce11d0424cba3e7f45f68af855
- **51.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1020; action={"params": {"button": "left", "hold_ms": 200, "x": 1245, "x2": 1245, "y": 568, "y2": 568}, "tool": "drag"}; visual=unclear; refs: 1a2301cc134e43f891919cd0bb95820d
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1024; action={"params": {"button": "left", "hold_ms": 200, "x": 1235, "x2": 1235, "y": 570, "y2": 570}, "tool": "drag"}; visual=unclear; refs: 968d2d3eb76147c399867489823509dd
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1028; action={"params": {"button": "left", "hold_ms": 200, "x": 1217, "x2": 1217, "y": 570, "y2": 570}, "tool": "drag"}; visual=unclear; refs: 115b54da76d3455bbf2e6d33d6905c27
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1032; action={"params": {"button": "left", "hold_ms": 200, "x": 1214, "x2": 1214, "y": 577, "y2": 577}, "tool": "drag"}; visual=unclear; refs: 00c1e86e92384bd3b9fbe88ae1c747da
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1036; action={"params": {"button": "left", "hold_ms": 200, "x": 1204, "x2": 1204, "y": 582, "y2": 582}, "tool": "drag"}; visual=unclear; refs: 0575cfc896394972ad68766f24329688
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1040; action={"params": {"button": "left", "hold_ms": 200, "x": 1272, "x2": 1272, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 4475574c234e48e496ba3c98e212f13b
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1044; action={"params": {"button": "left", "hold_ms": 200, "x": 1260, "x2": 1260, "y": 413, "y2": 413}, "tool": "drag"}; visual=unclear; refs: 84cfc74efbf94dfc82260232d3500b1b
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1048; action={"params": {"button": "left", "hold_ms": 200, "x": 1178, "x2": 1178, "y": 590, "y2": 590}, "tool": "drag"}; visual=unclear; refs: 3faee97e2c0b4c0295a127c73de8bc84
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1056; action={"params": {"button": "left", "hold_ms": 200, "x": 1159, "x2": 1159, "y": 596, "y2": 596}, "tool": "drag"}; visual=unclear; refs: 3ed43e30546b40fd8bda68ed72f7a242
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1060; action={"params": {"button": "left", "hold_ms": 200, "x": 1221, "x2": 1221, "y": 412, "y2": 412}, "tool": "drag"}; visual=unclear; refs: 691cb72ba1e44e3eb250b1f72c68890b
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1064; action={"params": {"button": "left", "hold_ms": 200, "x": 1210, "x2": 1210, "y": 412, "y2": 412}, "tool": "drag"}; visual=unclear; refs: 7a5418efad194db4a7d6c8357e8b018b
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1068; action={"params": {"button": "left", "hold_ms": 200, "x": 1132, "x2": 1132, "y": 605, "y2": 605}, "tool": "drag"}; visual=unclear; refs: c27240111a124eaaac4f23001e4cff3b
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1072; action={"params": {"button": "left", "hold_ms": 200, "x": 1181, "x2": 1181, "y": 410, "y2": 410}, "tool": "drag"}; visual=unclear; refs: 9e099462c76a4cfb9ad399055374a24c
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1076; action={"params": {"button": "left", "hold_ms": 200, "x": 1178, "x2": 1178, "y": 412, "y2": 412}, "tool": "drag"}; visual=unclear; refs: be3240f9dcf34262abf1c2485991d303
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1080; action={"params": {"button": "left", "hold_ms": 200, "x": 1233, "x2": 1233, "y": 11, "y2": 11}, "tool": "drag"}; visual=unclear; refs: 3b7dfb70941c4fd8a15c46665df34872
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1084; action={"params": {"button": "left", "hold_ms": 200, "x": 1212, "x2": 1212, "y": 11, "y2": 11}, "tool": "drag"}; visual=unclear; refs: bb5906c1f5dc482bba93f4e206096e14
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1088; action={"params": {"button": "left", "hold_ms": 200, "x": 1148, "x2": 1148, "y": 410, "y2": 410}, "tool": "drag"}; visual=unclear; refs: 708f49c6512e443699f97205b4fbe140
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1092; action={"params": {"button": "left", "hold_ms": 200, "x": 1138, "x2": 1138, "y": 410, "y2": 410}, "tool": "drag"}; visual=unclear; refs: c99c7091be0e4eceb74f2c6f205dacaa
- **54.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1096; action={"params": {"button": "left", "hold_ms": 200, "x": 1124, "x2": 1124, "y": 412, "y2": 412}, "tool": "drag"}; visual=unclear; refs: 41401a7cb8bb4856950e09faea8d54c6
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1100; action={"params": {"button": "left", "hold_ms": 200, "x": 1115, "x2": 1115, "y": 409, "y2": 409}, "tool": "drag"}; visual=unclear; refs: b6d22ac205c74a1194292aadb7abd05a
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1104; action={"params": {"button": "left", "hold_ms": 200, "x": 1111, "x2": 1111, "y": 8, "y2": 8}, "tool": "drag"}; visual=unclear; refs: 897012206ccf4db482e5cc096db51451
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1108; action={"params": {"button": "left", "hold_ms": 200, "x": 1090, "x2": 1090, "y": 7, "y2": 7}, "tool": "drag"}; visual=unclear; refs: 3d796dae174145969948155f2c7f7bf5
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1112; action={"params": {"button": "left", "hold_ms": 200, "x": 1071, "x2": 1071, "y": 7, "y2": 7}, "tool": "drag"}; visual=unclear; refs: d0182ffdebb04c41b93a5dab6b42119e
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1116; action={"params": {"button": "left", "hold_ms": 200, "x": 1051, "x2": 1051, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: de425593216e450d89ee6141a651e90b
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1120; action={"params": {"button": "left", "hold_ms": 200, "x": 1031, "x2": 1031, "y": 6, "y2": 6}, "tool": "drag"}; visual=unclear; refs: 2fde97db79b145aa8d4f90123e7db29c
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1124; action={"params": {"button": "left", "hold_ms": 200, "x": 1060, "x2": 1060, "y": 411, "y2": 411}, "tool": "drag"}; visual=unclear; refs: 96b44dc4859c49c6b32f76ca2cf35b11
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1128; action={"params": {"button": "left", "hold_ms": 200, "x": 1044, "x2": 1044, "y": 409, "y2": 409}, "tool": "drag"}; visual=unclear; refs: 89530ce837a946d2b6dc39fce0a7276c
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1132; action={"params": {"button": "left", "hold_ms": 200, "x": 1036, "x2": 1036, "y": 407, "y2": 407}, "tool": "drag"}; visual=unclear; refs: 3f9ce550d1984c1a99220562d29b376e
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1136; action={"params": {"button": "left", "hold_ms": 200, "x": 1026, "x2": 1026, "y": 408, "y2": 408}, "tool": "drag"}; visual=unclear; refs: 0b643a6d5adf4209afdfee654943499c
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1140; action={"params": {"button": "left", "hold_ms": 200, "x": 1013, "x2": 1013, "y": 406, "y2": 406}, "tool": "drag"}; visual=unclear; refs: 7416e3016e9a414b833e326cbb33449c
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1144; action={"params": {"button": "left", "hold_ms": 200, "x": 1005, "x2": 1005, "y": 406, "y2": 406}, "tool": "drag"}; visual=unclear; refs: 0a0dc9c25c7d4b18861427c5cf35df71
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1148; action={"params": {"button": "left", "hold_ms": 200, "x": 995, "x2": 995, "y": 407, "y2": 407}, "tool": "drag"}; visual=unclear; refs: cde9ddbe003540529733cc1a8c49028c
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1152; action={"params": {"button": "left", "hold_ms": 200, "x": 986, "x2": 986, "y": 406, "y2": 406}, "tool": "drag"}; visual=unclear; refs: b3afcfed41884f6abf6af07f734f909a
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1156; action={"params": {"button": "left", "hold_ms": 200, "x": 974, "x2": 974, "y": 406, "y2": 406}, "tool": "drag"}; visual=unclear; refs: e14e37c0f8154da28161c36bed106f42
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1164; action={"params": {"button": "left", "hold_ms": 200, "x": 956, "x2": 956, "y": 417, "y2": 417}, "tool": "drag"}; visual=unclear; refs: a46d16e2e62647deb7f4702c9c77fe05
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1168; action={"params": {"button": "left", "hold_ms": 200, "x": 945, "x2": 945, "y": 405, "y2": 405}, "tool": "drag"}; visual=unclear; refs: dbb069a25a9146ecb47ddf80bd263e23
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1172; action={"params": {"button": "left", "hold_ms": 200, "x": 933, "x2": 933, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: a9f55ec6ebb84ba79b38af4b9cc40551
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1176; action={"params": {"button": "left", "hold_ms": 200, "x": 924, "x2": 924, "y": 404, "y2": 404}, "tool": "drag"}; visual=unclear; refs: d1de76633261463481778b534593e15a
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1180; action={"params": {"button": "left", "hold_ms": 200, "x": 915, "x2": 915, "y": 404, "y2": 404}, "tool": "drag"}; visual=unclear; refs: e01fe668a7e04f5fba824b4e1861afe2
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1184; action={"params": {"button": "left", "hold_ms": 200, "x": 905, "x2": 905, "y": 407, "y2": 407}, "tool": "drag"}; visual=unclear; refs: 99a3440fcdb54c0688806f9bd6b39894
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1188; action={"params": {"button": "left", "hold_ms": 200, "x": 894, "x2": 894, "y": 404, "y2": 404}, "tool": "drag"}; visual=unclear; refs: cbcaa71a09134cbeb41100a514f5e840
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1192; action={"params": {"button": "left", "hold_ms": 200, "x": 673, "x2": 673, "y": 2, "y2": 2}, "tool": "drag"}; visual=unclear; refs: cf621b8c58564de3abf4b76743c23355
- **59.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1196; action={"params": {"button": "left", "hold_ms": 200, "x": 653, "x2": 653, "y": 2, "y2": 2}, "tool": "drag"}; visual=unclear; refs: 8c4622d72b4947baa3576c8c52733e52
- **60.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1200; action={"params": {"button": "left", "hold_ms": 200, "x": 867, "x2": 867, "y": 403, "y2": 403}, "tool": "drag"}; visual=unclear; refs: 87c55a1a1bfd488083de6473899fd944
- **60.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1204; action={"params": {"button": "left", "hold_ms": 200, "x": 857, "x2": 857, "y": 403, "y2": 403}, "tool": "drag"}; visual=unclear; refs: 3d605ea34d934c2c99f5128fa080d6e0
- **60.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1208; action={"params": {"button": "left", "hold_ms": 200, "x": 847, "x2": 847, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: 2ba3ab3051f04eafb381e61c1af3194c
- **60.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1212; action={"params": {"button": "left", "hold_ms": 200, "x": 835, "x2": 835, "y": 401, "y2": 401}, "tool": "drag"}; visual=unclear; refs: 0e6ed4b4aece48149e3e28c135f9c43e
- **60.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1216; action={"params": {"button": "left", "hold_ms": 200, "x": 825, "x2": 825, "y": 399, "y2": 399}, "tool": "drag"}; visual=unclear; refs: d05f126d38fd44e68dfcf6cb4016d08b
- **61.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1220; action={"params": {"button": "left", "hold_ms": 200, "x": 815, "x2": 815, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: 9872c1e207004391832ab19c97b30e36
- **61.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1224; action={"params": {"button": "left", "hold_ms": 200, "x": 804, "x2": 804, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: 53221b055f014b6c8d0cfd56421a31e3
- **61.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1228; action={"params": {"button": "left", "hold_ms": 200, "x": 793, "x2": 793, "y": 402, "y2": 402}, "tool": "drag"}; visual=unclear; refs: e20ea41bb5384914bf63cc94902369f7
- **61.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1236; action={"params": {"button": "left", "hold_ms": 200, "x": 775, "x2": 775, "y": 398, "y2": 398}, "tool": "drag"}; visual=unclear; refs: 5568a346723a4ec88480714803ea3f3a
- **62.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1240; action={"params": {"button": "left", "hold_ms": 200, "x": 764, "x2": 764, "y": 396, "y2": 396}, "tool": "drag"}; visual=unclear; refs: 60ed91bd2c654fadb6357f3a5bcb1e55
- **62.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1244; action={"params": {"button": "left", "hold_ms": 200, "x": 716, "x2": 716, "y": 742, "y2": 742}, "tool": "drag"}; visual=unclear; refs: c4ebfba1d8c34886abb90376b3cc4d1f
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1248; action={"params": {"button": "left", "hold_ms": 200, "x": 707, "x2": 707, "y": 743, "y2": 743}, "tool": "drag"}; visual=unclear; refs: 29050396387a4187a8c263ac64ee09c0
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1252; action={"params": {"button": "left", "hold_ms": 200, "x": 696, "x2": 696, "y": 747, "y2": 747}, "tool": "drag"}; visual=unclear; refs: 7a6313abfe3040b08dbb5657e276768d
- **62.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1256; action={"params": {"button": "left", "hold_ms": 200, "x": 1178, "x2": 1178, "y": 386, "y2": 386}, "tool": "drag"}; visual=unclear; refs: fbf973acfe674a46af84fd43c7b9f6a9
- **63.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1260; action={"params": {"button": "left", "hold_ms": 200, "x": 1149, "x2": 1149, "y": 392, "y2": 392}, "tool": "drag"}; visual=unclear; refs: b3b0f5425daf452493f2fa62b8087615
- **63.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1264; action={"params": {"button": "left", "hold_ms": 200, "x": 1121, "x2": 1121, "y": 398, "y2": 398}, "tool": "drag"}; visual=unclear; refs: 9fe363560d86409aac57ecff247b629b
- **63.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1268; action={"params": {"button": "left", "hold_ms": 200, "x": 1091, "x2": 1091, "y": 403, "y2": 403}, "tool": "drag"}; visual=unclear; refs: 70921e18f9194d81ad8b77292d5b9fc2
- **63.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1272; action={"params": {"button": "left", "hold_ms": 200, "x": 1061, "x2": 1061, "y": 408, "y2": 408}, "tool": "drag"}; visual=unclear; refs: b568f51ef2d64407ab5027cf935b72db
- **63.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1276; action={"params": {"button": "left", "hold_ms": 200, "x": 640, "x2": 640, "y": 767, "y2": 767}, "tool": "drag"}; visual=unclear; refs: 5a7ff5aac69b4f1d85731e14dac3cc1f
- **64.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1280; action={"params": {"button": "left", "hold_ms": 200, "x": 630, "x2": 630, "y": 769, "y2": 769}, "tool": "drag"}; visual=unclear; refs: 2b9dd4d8334047099c74137f4bfa6402
- **64.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1284; action={"params": {"button": "left", "hold_ms": 200, "x": 621, "x2": 621, "y": 773, "y2": 773}, "tool": "drag"}; visual=unclear; refs: 6aa2be5d566a46ef98ec2a711be4935f
- **64.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1288; action={"params": {"button": "left", "hold_ms": 200, "x": 611, "x2": 611, "y": 775, "y2": 775}, "tool": "drag"}; visual=unclear; refs: 3afab60c18084c8096984b762dc1c3c5
- **64.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1292; action={"params": {"button": "left", "hold_ms": 200, "x": 602, "x2": 602, "y": 779, "y2": 779}, "tool": "drag"}; visual=unclear; refs: ecd3001666544ef4a7ea8d039ceaf311
- **64.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1296; action={"params": {"button": "left", "hold_ms": 200, "x": 886, "x2": 886, "y": 442, "y2": 442}, "tool": "drag"}; visual=unclear; refs: dab0ea0874a443d9bbae120dfd896e15
- **65.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1300; action={"params": {"button": "left", "hold_ms": 200, "x": 857, "x2": 857, "y": 448, "y2": 448}, "tool": "drag"}; visual=unclear; refs: 0314eae0149442e8b3d85616a512bf85
- **65.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1304; action={"params": {"button": "left", "hold_ms": 200, "x": 574, "x2": 574, "y": 789, "y2": 789}, "tool": "drag"}; visual=unclear; refs: cdc0d513e83947d7954f76cfc903cacd
- **65.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1308; action={"params": {"button": "left", "hold_ms": 200, "x": 562, "x2": 562, "y": 789, "y2": 789}, "tool": "drag"}; visual=unclear; refs: ca8c01f215dd4730a6ea3ccf4986f041
- **65.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1312; action={"params": {"button": "left", "hold_ms": 200, "x": 547, "x2": 547, "y": 789, "y2": 789}, "tool": "drag"}; visual=unclear; refs: 1e823205fabe4825b833c335f55354ae
- **65.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1316; action={"params": {"button": "left", "hold_ms": 200, "x": 739, "x2": 739, "y": 471, "y2": 471}, "tool": "drag"}; visual=unclear; refs: 537366807874436088aac41bd17a62ee
- **66.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1320; action={"params": {"button": "left", "hold_ms": 200, "x": 710, "x2": 710, "y": 475, "y2": 475}, "tool": "drag"}; visual=unclear; refs: 795c0f3598a5478c9fd1da0fc18f8d7b
- **66.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1324; action={"params": {"button": "left", "hold_ms": 200, "x": 680, "x2": 680, "y": 481, "y2": 481}, "tool": "drag"}; visual=unclear; refs: 70e19ec6450742a6a2b462ef60f6158b
- **66.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1328; action={"params": {"button": "left", "hold_ms": 200, "x": 650, "x2": 650, "y": 487, "y2": 487}, "tool": "drag"}; visual=unclear; refs: 51d2f15ae47b43b388ea8266afdbcb22
- **66.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1332; action={"params": {"button": "left", "hold_ms": 200, "x": 622, "x2": 622, "y": 493, "y2": 493}, "tool": "drag"}; visual=unclear; refs: adec0b4bc57249f498867fc920568c70
- **66.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1336; action={"params": {"button": "left", "hold_ms": 200, "x": 592, "x2": 592, "y": 498, "y2": 498}, "tool": "drag"}; visual=unclear; refs: 0cab006e3255459a9f9deb05b3fadd28
- **67.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1340; action={"params": {"button": "left", "hold_ms": 200, "x": 562, "x2": 562, "y": 504, "y2": 504}, "tool": "drag"}; visual=unclear; refs: f843cda19012410fa88c6b066e5e5793
- **67.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1344; action={"params": {"button": "left", "hold_ms": 200, "x": 533, "x2": 533, "y": 509, "y2": 509}, "tool": "drag"}; visual=unclear; refs: 608402a1e43f46e3aa9c920c48d70593
- **67.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1348; action={"params": {"button": "left", "hold_ms": 200, "x": 502, "x2": 502, "y": 517, "y2": 517}, "tool": "drag"}; visual=unclear; refs: 9929eba292904ba2b002a80c750e59ad
- **67.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1352; action={"params": {"button": "left", "hold_ms": 200, "x": 473, "x2": 473, "y": 523, "y2": 523}, "tool": "drag"}; visual=unclear; refs: e44e6fa1a47a4948b4da00f4cddbefae
- **67.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1356; action={"params": {"button": "left", "hold_ms": 200, "x": 444, "x2": 444, "y": 528, "y2": 528}, "tool": "drag"}; visual=unclear; refs: 5320d150f10b41879a63812031d0291d
- **68.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1364; action={"params": {"button": "left", "hold_ms": 200, "x": 384, "x2": 384, "y": 540, "y2": 540}, "tool": "drag"}; visual=unclear; refs: 601daf526b2f4563ad7c14621adf5776
- **68.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1368; action={"params": {"button": "left", "hold_ms": 200, "x": 355, "x2": 355, "y": 544, "y2": 544}, "tool": "drag"}; visual=unclear; refs: 6953d61860b14909a19eb00eb5cbf42e
- **68.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1372; action={"params": {"button": "left", "hold_ms": 200, "x": 326, "x2": 326, "y": 550, "y2": 550}, "tool": "drag"}; visual=unclear; refs: 5e7da697d7384074914b258757f0fe43
- **68.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1376; action={"params": {"button": "left", "hold_ms": 200, "x": 296, "x2": 296, "y": 555, "y2": 555}, "tool": "drag"}; visual=unclear; refs: 56efa325e7f14587b4135d9c54a13e03
- **69.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1380; action={"params": {"button": "left", "hold_ms": 200, "x": 267, "x2": 267, "y": 561, "y2": 561}, "tool": "drag"}; visual=unclear; refs: a3e1089b06ec4935bb33a1702683b0a9
- **69.20s | G2** Lifecycle active->title; obs=gga-1:asteroid_capitalist:1384; state="title"; refs: d2bbdb4d52ae46238742df2950fb821e
- **69.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1384; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: a8d797af386646c1939e17fe4eb6ae46
- **69.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e1dfadd8e9d4417be5ec5bbdf55db62
- **69.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1388; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 1130 times through 295.2s; refs: 91d64d5e8ae24c48a147b30c7ca4e620, d53d83f23fa648eca4e8e7b6178906ab, 2a1a23db70194b45a0a781c8b4d07621, +1127 trace refs
- **161.20s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:3224; state="uncertain"; refs: 9a49ad9d4d384369b06b4dd764874399
- **162.20s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:3244; state="title"; refs: f699434a0c824d7d84e2c66ad492b8d9
- **167.40s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:3348; state="uncertain"; refs: 1d4c1ad0d9884522a8f71a9c1414ae1e
- **168.40s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:3368; state="title"; refs: a4ee45ba55fb43c79dc53a212f54bd58
- **185.80s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:3716; state="uncertain"; refs: 1be0b848a3c3478384da533ff722dd36
- **186.80s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:3736; state="title"; refs: 30b5d4ef2940475f9d157bad7242c88a
- **188.00s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:3760; state="uncertain"; refs: ace80ccbdc844f3c9829a47be9d1790e
- **189.00s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:3780; state="title"; refs: 57db4195ab5c46f88c5e868e540086ae
- **202.20s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:4044; state="uncertain"; refs: d93f1b83e2a94648b4f3522c2cb432f0
- **202.60s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:4052; state="title"; refs: d8c643b98d2d465384e06e65d6279acb
- **206.80s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:4136; state="uncertain"; refs: 1d6130371c984e7aad7cb25ed5aee804
- **207.80s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:4156; state="title"; refs: aecb05aa3b8d4400a47ee08f4bb077a4
- **246.00s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:4920; state="uncertain"; refs: 3154daa81ec940889d87c8e6b24bfee4
- **247.00s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:4940; state="title"; refs: e2fa3e70f4cf43df99715aa627e5b695
- **248.20s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:4964; state="uncertain"; refs: b62fa23b235b4fea83a3ef35b7bb7e19
- **249.20s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:4984; state="title"; refs: ef95a6e8386f4779b50500f01d1d1395
- **282.40s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:5648; state="uncertain"; refs: a56e3287a7104e6294822685167c22d6
- **283.40s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:5668; state="title"; refs: 7a7ad7ab9ab04418b5d36d9b5d2b0e71
- **286.80s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:5736; state="uncertain"; refs: 9965327252864328a51e561c98b96207
- **289.20s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:5784; state="title"; refs: c6d42ec7d4d546e08cd72df9fa8050bf
- **293.40s | G2** Lifecycle title->uncertain; obs=gga-1:asteroid_capitalist:5868; state="uncertain"; refs: 3222bbbcadd34f8bbfffb938ee02b3a0
- **294.40s | G2** Lifecycle uncertain->title; obs=gga-1:asteroid_capitalist:5888; state="title"; refs: 06c8dfffd18e4452810aed3fe9ac3d98
- **295.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5908; action={"params": {"x": 794, "y": 628}, "tool": "click"}; visual=unclear; refs: 2af0902ba9134a028c030af05f7f7e0e
- **295.60s | G4** Physical input dispatched: click; action={"action": "click", "x": 794, "y": 628}; refs: 6b6368502f3144d4bd77bbb359f3dc95
- **295.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3f324aa1b4d642709b33324778b45a5b
- **295.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5912; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 8 times through 297.0s; refs: fa50362e8bb546bf9873443bd3943c1a, c83a9a01ac214a2e996a4c905a127554, 80a565019254445586b15c7eba3c483e, +5 trace refs
- **295.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60866aef5eb344d581326886e5697937
- **297.20s | G2** Lifecycle title->active; obs=gga-1:asteroid_capitalist:5944; state="active"; refs: 5d3c22b001c24e1e8520a72c363c13d5
- **300.63s | G4** Inputs released during interruption; refs: 2724938b3397475fbe0752ce27743ccd

### blarglike — 20261216_1619_r01_02_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: edf2321d2c8d4dcab69809a5e8c87bcc
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 336c75d6f0394bf9ab3b7ddba212b62f
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97707fd5c22343eabb185332e2dc10db
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 07190a389aeb4347954ba37d06d45590
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1ec64452af974114b2935fcd3e0bfce3
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b8230a165e4f4f4cb4058418d314f8c7
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 3 times through 1.0s; refs: 895fbc03628641f18a847dd8c28197d0, 07cc916c8cd74e14af01cb46e84041be, d3c55411cb2c460ab9df4ed8f6461d1c
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a7efbfe14a943868d4644f2a52d3b53
- **1.20s | G2** Lifecycle title->active; obs=gga-1:blarglike:24; state="active"; refs: 7c10c68cca4b42d285f577e065fbf0ff
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:24; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 40 times through 9.0s; refs: 8405f4e1a55b41959f419c2389bc36a9, f57292b6857544a994ca511a9e8c5229, 6999cc020fa14d9cb5021394a817ee72, +37 trace refs
- **1.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4b1de8ec304245cf93e73edbca5359cd
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: f5138becc12940a397fcc56f34eacf22
- **9.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 2b6047e9e4e7411cb0eec61cfb84bbf3
- **9.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b9299a7d1bd46c2b62e1c408efd193b
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e007c5e288f24641b4d54c4f5c68b359
- **9.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3fb361f4381e491f9e0106bc075a0426
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:192; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 10.4s; refs: 76a7ea70d4654a15b40e2acbe79b6d47, 66112191190a4ee69e84972cc0c567c9, a3b284d4ea9d42c18da7ed324ad0bc10, +2 trace refs
- **9.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 340f4cb5034045a7a2527fd23a10f831
- **9.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7bafe9f0e2884af7a0d2818b9350dde2
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 5df9d8cb9459449285edbd0b7ae05627
- **10.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 645beaf80c144f7daccd2e6147593739
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fbd163b114e45b5a4606319b5ffcd18
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 425963bda1b648a6a6b0395e272948e2
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 724ded851d4f4c0ca3bb7667d2104c32
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:220; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 13.0s; refs: 162725a7a35f410c8e7d64b83c8409d1, cd010cdb5c4546dfab852fefe1676831, b5aa7cecea1e4331bd3306cf55bc8199, +8 trace refs
- **11.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7aafa68b4c2c40338274c8a5bb7401eb
- **11.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9dcec209d6b643fe8af341d50154fdeb
- **13.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:264; state="success"; refs: 04d23e48ca3e40d0943baad06099f7ba
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:264; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 99b463abb57f4746ad845bdd1b6774aa
- **13.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 46b88748376c49c79c3423f70c30899d
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 18.2s; refs: 73c69e879aad4d0f8cd470012d78d785, aadc8cdd24ed4cc4be3b9664de873e6f, e70f87c6588c4dc1a13202fbfe3f220f, +22 trace refs
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 792663f2483d4d82b3e563b8e7bad223
- **14.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: ee8f95fb781e4dc18d6e6fa7c6d3a7b3
- **18.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:368; state="active"; refs: febeabf01df545da9ca200a55d310a47
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:376; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 38 times through 26.4s; refs: 39e7eef6882e4c0184170e07a4bc5c2e, dec6455f29f3459eb7d5aae2ce71b3bc, 9b9ca36dbe0547a5ad5fb2c071786826, +35 trace refs
- **19.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: be06186d1d8b426e846a3550e5ecf305
- **19.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e8dbe8f5b75f4dda926419f14813dea6
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: bbb7208f79f847a8893cf5f6e01375a1
- **26.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d16b4575e43e477093ab5edbbd24e128
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf0c61dd41074446a68115a3dc9995e9
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2cadded47934debab6f8ffe316ea2cb
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80fe4e5a58d841ada50a99cb51d2e395
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 27.4s; refs: cb6f8305fa5a48a69df3822289e2a267, 7cecb5379f99438fa30ef11da3fa4708, e7965cd1e07b4507aff3e4f079f91d68
- **27.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e6e3de9b40d24a9e9e6a3563021d7c05
- **27.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3b5debd759264b3697689e77d618a7fa
- **27.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: e4ff087981864f5c8a80a5d7fd5c5d2d
- **27.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 01bc395a3c144857b1c600c729877a73
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 913cc0aa6c0f4259804440fc42ff30c0
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d72c1a60858a4ddd8bb523c7d0d779ca
- **28.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31bc368e4fcc43cd8e09f189e44681c1
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:560; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 31.8s; refs: e9d0e702156c4641a48b24a4f88cad4f, 9409bb6a842a48b0a08d332ac9001e98, 5bb86bbeeb9b428aaed5ba948a91b154, +17 trace refs
- **28.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f028f3fabc8e4325b72aa870aa13c0ea
- **28.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 85292810e77b4a979c9721f2d1de0d66
- **32.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:640; state="success"; refs: b7c902fa51714252b9bd19307a597fd7
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:640; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 574c06c2f7ab4f61bad0928b9e7f0f5c
- **32.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 71a0e61724e84fa9b121743f4f0d2217
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 37.2s; refs: 0cce99ff185846c5a2e41d795d47fe11, 30110cdac6c64d66aaf6d959eca6cecb, 82a4b23cb39b4314b8aee35b1f8f8244, +23 trace refs
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4abb4600e3824ded8a08c6aa5ecba420
- **33.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:664; state="uncertain"; refs: c5b31964efd341028646611631068f16
- **37.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:748; state="active"; refs: e1fcd79e99a444cd9a18257cb91fba33
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 48.4s; refs: 61e6491118d344689f255cc252ddfca1, f488712797f84bf1a01fcd7fc1f7b52a, 4e45da906371470f8167c29614468f91, +50 trace refs
- **38.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 49626756d69b48fc97b153145f3214f3
- **38.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b66cb1b4f025494fb7767b0813675efb
- **48.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:972; state="success"; refs: 16df157b3ba4416e936678db98031f56
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:972; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: e130393d65b94be5ba45770537b0ef7e
- **48.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: a12746f136884c35a7fd92e9ef59ce7a
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:976; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 53.6s; refs: 8ea172834ba14fc5b17ce4d4e98f9287, a4dedf5eb6514fbcab640910a868cf94, 3be637220c9d4f3a995404679d0bf191, +22 trace refs
- **49.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3bed6296c2b04949bb3d850512dd3cfa
- **49.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:996; state="uncertain"; refs: a00b8fe9a3cb40a4a5a27c8d292115d1
- **53.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1076; state="active"; refs: 291fe6df1b024d349fb508dbc6134715
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1084; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 39 times through 62.0s; refs: 385782fe64c74ff19684085bfd2a177a, e95e7dc0215649b3ae98fb2264098670, f0590b1503914730a83cb87202ca5fa5, +36 trace refs
- **54.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 88136faf503045a5bb4049885dcb09ac
- **54.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bd7527e28e524585968e2d61fc9f289a
- **62.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7cbe328bee2c40a5ad7ed715e5b9e489
- **62.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: df8ef044f3c244eb994a3155ff742428
- **62.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 84431d5ebdfa4c3b81589963fa4fb0ce
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6efb7a43f54747f98455a4ac5bd4f6ca
- **62.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6eea8cb99ba2495b8fdcadff015ec78e
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1252; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 63.4s; refs: 9787a29ee7464c1a9bcb7f49e3545937, 694a35cfd9354811b22aa55da0ce8896, 1244912ee9c24d8dbf99337033c777a5, +2 trace refs
- **62.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e9b7b2002c2e4c5b9ecfbf19d08a7b2b
- **62.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a37e741906dc47fa8ab7896554b88ea5
- **63.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: b52ec21c313045dea785e5d1e739c338
- **63.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a105f7d547fe4c8c9ab79c764e49e4bd
- **63.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0df95fd0b16841419834282abe83f98a
- **63.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1276; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 6cad2e4b4173432cabed572da9b31728
- **64.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d1971629b61643bf92456bb517a01630
- **64.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a712e66b4e9a4e68acb48614613c638b
- **64.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 141e5c7a20c6405c8fdd23173835cefe
- **64.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 951fcee63601413cbbc77914bcb40fb2
- **64.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1284; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 67.2s; refs: 5c00cd346c114335b8cd4a7c3d3ada3b, be26317ff2f140df93fed8e4dbbcd159, a1fd946008d14f4694cf70c1b7a929bb, +13 trace refs
- **64.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: be6eb5ff723549a49dd50a1ba3a3359e
- **67.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:1348; state="success"; refs: c1da928990a04f1eb7d42d5744066274
- **67.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1348; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 8913df7c053b441fa026ecc354c5e6c0
- **67.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: a92ef222808549c9b7206fcb68c117af
- **67.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1352; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 72.6s; refs: e417193b49b64408a5a863ce40428be8, bf27cf8204e147cc8907d6d7ee131b31, 66c5f323914844079d912b54103e29c9, +23 trace refs
- **67.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 753bc733e9114d0bbbbbbd30f59ea9b4
- **68.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1372; state="uncertain"; refs: d9fe9c73f98041c6a706bc562dd2c064
- **72.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1456; state="active"; refs: d64b1c791a32459a828b0c5475942c8c
- **73.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1464; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 84.0s; refs: 5590a5f1a6234b0fa42fe2cf545f6a99, 4f6389058260409093a5fd6c0cbda3eb, b5ac24936978435f93eb81db0f1abbbf, +50 trace refs
- **73.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 965e37e7c6cc46268afc8f4220236f2c
- **73.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b8000f77a63a4e2fb642b462255a4d71
- **78.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0be1bd7b389942de96f28e9148508ad2
- **78.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cc3acea740fa4ddeb715c97e9e5d08f4
- **84.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:1684; state="success"; refs: 7ac2606062214977ab2d03a94cf2c136
- **84.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1684; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 188786763b0d401380d87e07aff141db
- **84.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: e7c84dcb6ae6468f923a46439fc4ab23
- **84.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1688; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 89.2s; refs: deb3ce04939641c2a4020a1f32e7b93c, e01459570fae490a843d7f131469f33e, 399a31ae366e4999a51f14689247664c, +22 trace refs
- **84.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8193718c91c04e4b8b98291e263555be
- **85.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1708; state="uncertain"; refs: 0603c9f323a4492093a2851de642468e
- **89.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1788; state="active"; refs: 8e6dfdadef854f2abe3e4f67fedc6fc9
- **89.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1796; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 100.6s; refs: f7c0727d763b4947abf824c606d9430f, 22fcda8ed8c64b2b9cd45245c9ed93f4, e3c220e3fc884bd3b7644f4bb002ca7d, +51 trace refs
- **90.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 558de1e71f764ba79abc74c48462a7cc
- **90.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 99053cc265ac46638038b3e2680cfbf6
- **100.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:2016; state="success"; refs: 5b8a74b23a9a4ccf98d93f6db91d222c
- **100.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2016; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 3777821de5ac4aacbf070913a1a6ec50
- **101.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 2d610dd2df7846a0ab211bdf439f39e6
- **101.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2020; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 105.8s; refs: 131d1925b3e14a2c97d41f87f031a982, 2617eed2dff744cdaec99fbc5862c692, 6699260ae26f4eca88e3772c2ad187c8, +22 trace refs
- **101.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90b366a9922d45969f3eeb7764088486
- **102.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:2040; state="uncertain"; refs: 4514b989c1d6412baaf5d3ff51195581
- **106.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:2120; state="active"; refs: 08a31120178e46c2a45fe2f0d47f3e94
- **106.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2128; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 31 times through 112.6s; refs: 542af49ff1ec4c48a2156e54c9843935, 54b55ebb5d0d49ce89c979d9953b55d5, d297488f7b634acca3cb8d10209d7a6e, +28 trace refs
- **106.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 06d0f5896a89456e84b25abb4260ee5f
- **106.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 28a7905906ae4f6f8035afc0973c6154
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: b4647fa034c34bf3a368efe5c0637322
- **113.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: b8468bddca364a32a040ee2ec731e2eb
- **113.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce392025f726420ca6a3c59d9f70b8c7
- **113.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e7941989d642437c84113452079a41c4
- **113.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a65877cf0acc401f99cd7cd895892ff1
- **113.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2264; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 113.6s; refs: 4f510cf247b042eeb6043c1c857a5a31, 2b27dbb2da844916b297c9e71cb67879, c516de1c1f6d493a95c584b4a0cf1e4c
- **113.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5d45c43e96b64870b1274e7967b18354
- **113.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 68086853e80b4421a9019a499f6aa915
- **113.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: c8997d0e3494425da11e209ebf89ae21
- **114.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 42cad4cb56304164b9686adc5354d9d1
- **114.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 460e8e07b7924819bffe4ad7dc57fcf7
- **114.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d3cadae49d745fe84c297b9982d4977
- **114.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27adbd1100814ede8f536b16fc595610
- **114.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2284; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 119.4s; refs: 0b585b519f26494daa49d9f24a28707d, c000cb3a02d940caa8beeac6b3aa2b46, 6da063bf6dc94cbba3d4e7ca55d24da6, +24 trace refs
- **114.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 277d098a622240a19826cffd58ab70af
- **114.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 88ca0b4c245945c1983122425f47002c
- **119.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:2392; state="success"; refs: 06e25da015794d8680400487abb7f9cb
- **119.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2392; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: e0e36a3184a34f579f398761f3cce447
- **119.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 524722df77c44f309613e0121548d093
- **119.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2396; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 124.8s; refs: 80257baaee974004a90ca48adc40ff79, ce19fa64c0534c35b0ea0e337eadb476, 99a9288841944f7281f57b2ca9924e37, +23 trace refs
- **120.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c29198652084d27bdc9f142424061c4
- **120.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:2416; state="uncertain"; refs: 9d9111ebd8464f6ebfcc7c8a2f0c1bae
- **125.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:2500; state="active"; refs: 79b4ade95ce543e09dd32a60013336e3
- **125.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2508; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 136.0s; refs: 63ccea79f310427ba0500d44e0d55fa8, 1b626377fffe4c20a3ea28f10d468009, ae4b71bee4f5490cad8f26a53cb43516, +50 trace refs
- **125.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e1406b67dbb54a858277de6d3bf2a560
- **125.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 79b958e6da9e40c099a348f7ee462454
- **136.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:2724; state="success"; refs: 3efb33c21522456f9c86defbc4363ae2
- **136.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2724; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: affe733abe64484da2ab1c3769eda5cc
- **136.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 6c0dee614eb342f89b4fcdf8e2ce2bd3
- **136.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2728; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 141.2s; refs: 9591f7de10114c38b8122c6253e94da4, 1f4eb3b83e94407a942c1a66eacd8a16, 3cf0fd7955164d638a7d34e29e835575, +22 trace refs
- **136.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc16439518834293af3f111af2905131
- **137.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:2748; state="uncertain"; refs: 2420ebef94684d59810460bbafb405e5
- **141.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:2828; state="active"; refs: 34c6b42f84bc42b48a58f94dd9a949f4
- **141.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2836; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 39 times through 149.6s; refs: 5089b2d382084d4da00d3c227d2fce96, 8948bb99c521486c9074472849771aab, a2532ba205d741e081f8e224c9f4e608, +36 trace refs
- **142.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 12fa62d8dd454a528ae6886b1872b715
- **142.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f4611f20708b45a087e14c392bcc2803
- **149.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 3c3e5ddf08af47cb96878a519565cb60
- **150.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6f202c73f6d64066aed0914953ab5f0d
- **150.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4d1cae951e04655b9f736e411ba760e
- **150.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d78fd3e14557415eb6a9346188a402d8
- **150.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c999d2a71544ef98e5c003e882e1b1b
- **150.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3004; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 150.6s; refs: da17b3665c214aad963cef18b8f02708, 72e513251d914ad5ab6cd20f659086b3, 487319066bb34a7a8f0c1192d0edeb71
- **150.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 0111d0fa47164df890db30d01f4f98ef
- **150.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ca45ffd72df2462fa7568a0387152db8
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 80fd7f048cd548fcafca389f6f81e4b7
- **151.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9bf5817684674cd3849073063f069238
- **151.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f33adb85c5e4de5a76c9dc6945030c3
- **151.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f4afcc5737c467c9a7a398e26ead165
- **151.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3543d364af6480abc1d4f7c8bf3544b
- **151.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3024; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 154.6s; refs: bf4e976b54004d30aec3dc0c9c37df31, a12e47d5961e498aa83ef77cc052bcda, 729b82788da84773b3075ce30206a59d, +15 trace refs
- **151.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 68167ba552414f22aa305ad980dd07f9
- **151.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d20a28d71f6d44dda6d09f3babb5b59d
- **154.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:3096; state="success"; refs: 22ee77543a2946c88a14a4022b5f24b1
- **154.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3096; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 287fb92129e742f6bbd61f2200bed507
- **155.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: f1095935f8574466b5d0cb00e1dfc068
- **155.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3100; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 6 times through 156.0s; refs: 6f22e6977f3848f5be27c17ee48761df, a3f1618fdfad403892d38abf5967001d, 57a6d1b5cf4f41c9b0c9a630234524bc, +3 trace refs
- **155.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f048e33df8c47fab7d888e2615794ce
- **156.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:3120; state="uncertain"; refs: 9ffe6b14ce414463be38414457ac1664
- **156.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:3124; state="active"; refs: ad12f0457a484a8ab265cfd9d33ccbe3
- **156.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3132; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 32 times through 162.8s; refs: 7d366b5349774ddfa4f7de81db9fb5e5, 41df59adb45d4d89a5dc98469a1910f5, e90a5fc8fedb408fa59dc8a88661f60a, +29 trace refs
- **156.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 8332b31270c64bcaaeef6019ef2f9051
- **156.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 679fdbeb7b1e46d5b7b22f6fd9a051f8
- **163.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: ef65b879487d4d91820e5904ef63801b
- **163.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: bf6026a966354724b100f34acafeeab1
- **163.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e72de44c2f6a4918b4a56f2cd902613c
- **163.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1d177b0599e4fabb118eb6a6e1e426c
- **163.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91fdbee94bd341abb979b6dc699a781a
- **163.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3268; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 163.6s; refs: 6d9b9fa8686e4480af1f76c9081c6cad, 34ae14a95bcb44a29834828b4b5b6c8b
- **163.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4e72a61e378f4547a4033c0eb45d218b
- **163.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 523e6a14de5f44a4b30768b5808ab3e7
- **163.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 674efee1b7d7465cb560a3479741f4b6
- **164.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: fcddd02a05a34187accfc154f0a0bd57
- **164.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68faa42c09a54f4cae01ea4d7c972648
- **164.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0468d5ac41854a7497647c633b8deab2
- **164.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c3ea5f0623849998658394dded47248
- **164.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3284; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 164.4s; refs: 9b2a5d9bf21442ef804e36eb7f7fe6f5, 420bf7a17df247f7b16fd100767b2192
- **164.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9b7e8f999e574b5cadc7fff987208897
- **164.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5f3483db48ba48e89aec34632274197f
- **164.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 8539015dfa0641e099c08075251e2a7c
- **164.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9d802d88bf644e3da5fb1568228d9420
- **164.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 968042dc969c42bea69bf45b8edd619f
- **164.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8177f78855454db48ae22cb4a0f8f670
- **165.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a53aa5d151d4d9a851045a3da758284
- **165.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3300; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 165.2s; refs: 60f2b003b1644f49b06a5dbff3c281c8, b4f422c9848948518a5607b9b890adec
- **165.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 3ee1ee082aa7405394d3820294aa0bef
- **165.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b9cd360bb20f47a99297125c0d47bf01
- **165.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 7b1a5cd133d147f39893303ad5696db3
- **165.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 925c4241fef7490988d377247756e770
- **165.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e43e6cfc9bf4a4881bbbe3c545620db
- **165.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b9ac9af2d7245bab91798f1193b5a3d
- **165.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e7cdbf03c454681834a447bff982f14
- **165.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3316; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 17 times through 169.0s; refs: 85c1040b3f83475b8986ecebcfbbd17c, 022c5e98fef34ae3ae8f388c08b2918d, f298c221f2fa40b0a8e7badea798b7ca, +14 trace refs
- **166.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 815c44733bb14fbab723b893010b9771
- **166.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7b26439b235f4a019bb15e416f8a4e7b
- **169.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:3384; state="success"; refs: 8edc0a99efff4415aa73ca0a0c5e8e97
- **169.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3384; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 469bcc6ac4da4991ae03a5e736e3e9a4
- **169.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d52658b7590a4d91b754a2eb7bb9ad88
- **169.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3388; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 174.4s; refs: 817ca48094964c3bab569eb0f4b33845, 6ce2e44b7b2948f4b1c6e3dc485f3d1c, 787bfd7cbb49495f8f16181b8687fe35, +23 trace refs
- **169.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d5a758ccbe54e2b8c63fce43100277c
- **170.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:3408; state="uncertain"; refs: 34b1e52636e346348de6912e4645e289
- **174.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:3492; state="active"; refs: 5eaaa4888b10438a9336dc53a87ca7e6
- **175.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3500; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 185.8s; refs: bea3fb08e6314ca7bda9c7d0dca5ebf0, 7ff35acf32314dbbb74f58aa96c5085d, 51503fe5be7d469ebc48c1e1cae3fb48, +51 trace refs
- **175.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7ef05bd13a5a4ef28a8a4d77d0870d08
- **175.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 90e13a43ee1a407597b536a0b119555e
- **186.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:3720; state="success"; refs: 673544501f074e63b30a2fa17ea1269f
- **186.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3720; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 8d031b66fc0f4038947c98d859a4c502
- **186.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 9e71868de52449b3a076bcb98a7fb376
- **186.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3724; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 191.0s; refs: fa8a65b9e10143aeb926de7a4576a46d, db94c7b6b4554f879e365d7494f0f8fc, 057afa8b60204398a1d7d9044f486b5d, +22 trace refs
- **186.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 063c79c030eb44619853209e15f2a2e2
- **187.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:3744; state="uncertain"; refs: c239f510724b4add802d290ba491aa5e
- **191.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:3824; state="active"; refs: 2d3bd9958419411ea73f52b4704f6afa
- **191.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3832; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 38 times through 199.2s; refs: 64bf43ab3043450d89389401c73312aa, 68ee70c2a53e4412a99e871f69d07543, 16c4f9ad50c846ee9c5efd9026c426d8, +35 trace refs
- **191.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f7167ee4746d494a938cb400e082cd20
- **191.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 77ae63dfd58b4a15bf9b8bcfad59ac25
- **199.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 2c18179855214721b5aae5a1507f5b61
- **199.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 8f115cbae2894ecc980621b71b8f68b5
- **199.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2256700093014b199e1f5820bd974e73
- **199.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d860937bee5d45a0a2b7e1c9598e5a9a
- **199.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab62b7c958d54ef28c11ce2992f1a288
- **199.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3996; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 200.8s; refs: 6fb1cc04bf554d1cb8e590c06def0823, d39ec8e78c524267844fa64ef71622c8, d6ace0155a6e437f9d5f9d4502a78419, +3 trace refs
- **200.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7e3033bd7b00433286538d376eaf6ff7
- **200.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 07ce896f442d48e2b0d8ec341b8c353f
- **201.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 7efda96b5a8f4b2bad63769f1e434dda
- **201.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7f0824b79d1e413ca9abba60247b15af
- **201.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 248d3f9a02a9400d888dafb285e9ab5e
- **201.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4024; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 52974881faa641b9afdbc475d53e48cc
- **201.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 3b836010d4ae4487ab20c7853d697e40
- **201.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1abbbb31b98e47989ec50b32911ec41d
- **201.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be099e59886f4dbf97f1abe91d58580d
- **201.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e178248cc96405392cb2ec7cc30ba56
- **201.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4032; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 16 times through 204.6s; refs: 8065f904ba8f42bcbb043b1bbbf1093b, 5197d8dd26514e6e9b920d09fed6f782, 2b2ca0fa73914b5ea6b2f6cef86e301a, +13 trace refs
- **201.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3556a0a20e7647ac8af5a25ce0b1742e
- **204.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:4096; state="success"; refs: 6e65e8fbabf24f8693bf86eac6d32b16
- **204.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4096; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 18aa2860c7fc4a1081c04b1ed3ecf69d
- **205.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 5ae43e978d224850b396010165853055
- **205.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4100; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 210.0s; refs: d6f91d5170fd4269882822736d3cb93a, a45676dce69f4f4ca8eb0d41cf92cd04, 45186efce7d042e587731e045e8899cc, +23 trace refs
- **205.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95611ca06f5f465d9a6e0bc839269369
- **206.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:4120; state="uncertain"; refs: 70e59c503af54fed878fdb1771bab87b
- **210.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:4204; state="active"; refs: c9bba69d8616455ea86aa169151600e8
- **210.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4212; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 53 times through 221.4s; refs: cb3c23ed23e04159898beffa50f2b5c5, 4d5ca3f720d54475893702ac18194b5c, b3dd8d7228c04638b199f71d8dedcfb6, +50 trace refs
- **210.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: bc9b04c552a2477d9315c966d6638194
- **210.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 80bc77fbaac9486c91c0c53756e79c67
- **215.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45b12bfb86c14525853f499886459a17
- **216.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5fcf809d9a854ebbb94fb6c14e9f6d68
- **221.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:4432; state="success"; refs: 32833d2114c64326b8a6feedfb313aee
- **221.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4432; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: aa034489f8d84f3c8aa3a61935fe06e2
- **221.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 7c40e95f7cb64d3d8d84e0854ea386ef
- **221.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4436; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 226.6s; refs: 0204372f047c4934907b2f4b57e96d82, 6f004847069946e987b21533e4191318, aba7a7f8cf7f4a61876215a8276e9bdb, +22 trace refs
- **222.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b27924c7ffb4c189d97572e14d8504a
- **222.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:4456; state="uncertain"; refs: bfb392df3dcf4868bd656b660c98bcad
- **226.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:4536; state="active"; refs: b62beb48932c41db91b1fc6e6ff74a5a
- **227.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4544; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 40 times through 235.2s; refs: 864b2989ac464cfea47ed35b1a6b8f97, 72e945c0712a468f88f58f17f0100650, 6a6108647fbf457199e0a94928a7813a, +37 trace refs
- **227.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 04a2dbd9678045a4941a90b2874a5183
- **227.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fb31862a9f0f4aca9566c1ac3cffa226
- **235.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: a5b4e374277f4cde8bf9ba70f678c3d7
- **235.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a0d6c97056f9426bbe6e62372d6b2191
- **235.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07b87e16a6f8472d849f6de06eea1ad7
- **235.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bae1abaf07424bcb857f0f23f96e1557
- **235.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32131631c69d4f0c9338d5532a2370e5
- **235.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4716; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 238.0s; refs: 89c8bde0fc7241cc860c49a40144c19e, 6132a7344f664be7822cbdc7ec0557dd, 485a6f0e70f445a39762fc0bef3937bc, +9 trace refs
- **236.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f3933f434362483fa73cb7f37f8bd5ab
- **236.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 32a571d3cd2f4ffba8e25331739a041f
- **238.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:4764; state="success"; refs: 7cfcc08981fe494ca7b8c2c3e68faa5e
- **238.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4764; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: ef0a60b76d8c4c1cb970cd297cf48ffd
- **238.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: f304fa5bad9944328119efeadf6e1743
- **238.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4768; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 243.2s; refs: 25c7dbce12984dcba4fa7902caefafff, 8961073ff2fc4cc8be5827dc834dffce, 0844fb614d6c4c7b92123eaf3794966b, +22 trace refs
- **238.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8db9888cf2e04dfc807286d42a1f5791
- **239.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:4788; state="uncertain"; refs: 26adc26cb18a41c0840113bb7fa8c312
- **243.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:4868; state="active"; refs: bbaa507b7fd04ac1a67e35900f77b65e
- **243.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4876; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 35 times through 250.8s; refs: 839b847bebfc4d7791aded551edbcdf7, 99ca6213dbea4b4294a79c450e412db2, e1b7fdc9e72c4966bc3f418bc6d9abb5, +32 trace refs
- **244.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a9283469d4694bbdac50854062e6d7ca
- **244.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f19c7f2f251e453cbacbd6cdaa3b199d
- **251.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3a19e637b9d43abab1c7861d4b66ead
- **251.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 1a3f0899531b4a41ac162e87a59385c4
- **251.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2fe238511db44fbd9751670b55bebe86
- **251.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bff0288efb3d456db4b852d90c612eda
- **251.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 273e696b98d7443f98c67e9b27a704f3
- **251.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5028; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 252.4s; refs: d20b889234d241c8b50fb76036349132, 1c50157dbf304c70880c6810b8f7f6eb, 18e6337f166c43d6a59c37b9b47d8e49, +3 trace refs
- **251.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 50318f9788a94c96ae627b9fc45293cd
- **251.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 73057f291ac04f2591c0f1c0e852aa59
- **252.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6a9a56ffbdbd4fd69e59b1d5c6c9a518
- **252.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7b13d994c4a84ca78edb31e70d9f7c6d
- **252.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2339ae3984bc413d819deb3acd2981a5
- **252.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85a65abd22cc423da62f7aed2937e3ca
- **253.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6cd2d97610d4677804f046ff5d782fc
- **253.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5060; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 256.8s; refs: b236ee51e5b14c3b98b7415fca6687a5, f3ffb9ff523d4dcda07c523d2f633bd6, 0780c59de1574f20b2d25fab01668eee, +17 trace refs
- **253.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 46593f87c7444c57ba103ff54ee68c19
- **253.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 44016a532a0542168ecb41aa3c2b826e
- **257.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:5140; state="success"; refs: 9c9c73f8357b4d94b2e7da7239079101
- **257.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5140; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7f73168c9d8e4c028806526f1c80d01d
- **257.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 7f33499e2ed6443385ad6c5ec4c2548c
- **257.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5144; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 262.2s; refs: 1dc3c0c6684849c6af19d54a3038f11c, 31341050a45b472787f867f1d588c6d2, 6475cfc493f14c52b6bde30542983183, +23 trace refs
- **257.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a5bde356a144c4ba2a2be1fe2e85fda
- **258.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:5164; state="uncertain"; refs: d29b9e59cef24ded9553366cf5e3cab1
- **262.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:5248; state="active"; refs: 5c7214afefa84b3db4f76a8d1e98fd8b
- **262.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5256; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 54 times through 273.6s; refs: acdc92f5b44c47818d1e9ebe971cd99e, 18d15c710f254480b2d11a4798dfa6dc, ef1f718ed0bc4a1788c020ab7b59f5c7, +51 trace refs
- **263.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 285e004b0a6f4bc78ff94f99a4211f6c
- **263.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 38806e0d893847e694084bb68e5a324a
- **273.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:5476; state="success"; refs: 4f983343c11e4c96a9a2a43c10e1061f
- **273.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5476; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 94de6dc02dd342189254865684a33d67
- **274.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: f6ba602e5f5b472bb044ad91fbedad99
- **274.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5480; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 25 times through 278.8s; refs: 0dbe92f562074df486231e537eac71a2, ca60ea3b2c8d43598222952e60eca5cc, 04bcca42745141bcad9a5caf06d688a8, +22 trace refs
- **274.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b632a5dd5a7c468eaa7fe46f2e191037
- **275.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:5500; state="uncertain"; refs: e6e858f7928846228bba7425d66a7c7b
- **279.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:5580; state="active"; refs: 479cafaae0da45a287b4be3e86137e2b
- **279.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5588; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 38 times through 287.0s; refs: 1e45d648be4140608951b5e92edded63, dc4cdf51984941d7a670581ff5f48c0c, 2e4760750f9344c683386bf4b92c3d5c, +35 trace refs
- **279.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1f00259cbf7b48b9a2b93244a47e520b
- **279.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3951ea798ab9402191bd64b5fbda124b
- **287.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 71d6be3de63e4c3090e5f77b34d08932
- **287.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 92816a0b3a314390b1b526bcdcd294ce
- **287.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5c817a14fa143639243a9ae4c9c20c9
- **287.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49eccc6c085b49a9b51e0a0f01d6ab20
- **287.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e81ce28fe2854385872f88692a35b1fa
- **287.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5752; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 288.2s; refs: 000350a69cfe485ea76ab4beefdb6e2e, c82815de592a447db84236e8673793f5, df8ec2d1058d4685934f7f929ce8a583, +1 trace refs
- **287.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a9077887bfcf490c9f3a9faff991a571
- **287.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 93de7d4ed66546e7b8ba8c912d22cc81
- **288.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 01ba738c8bea4deca0d357ce6b311487
- **288.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: b94a14514a6d467ab743b662060ed713
- **288.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c967da1b7e34424ca53912f54169ffdb
- **288.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 51888b48af994bd79db917c85f75568d
- **288.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 140131e0302b4b678cc441129fddd966
- **288.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5776; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 292.4s; refs: 580990f04aea4d09ada96fc36828daf6, de58ba1f3b1e4e4895e30766f1d32372, 6681abb2b190478c918d2606119b049a, +16 trace refs
- **289.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1391c55f7617493db74554459c03e1a7
- **289.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8a1213db350b4857b2fe9412115b1326
- **292.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:5852; state="success"; refs: b171327ae8b843e2a0f173b438756e40
- **292.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5852; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 0baa5e475cf142dd9551f6a0165ae4bc
- **292.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 220439d4288a4314b01cb0d8640e80ec
- **292.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5856; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 26 times through 297.8s; refs: af9ec4731dde4771a1fe2623c161d428, d5d43b5ffe2d44e8b6ecd08ac764e41f, 30431fc50b124c9e86204845dfff3fab, +23 trace refs
- **293.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9866ff1af5f0489595f910684e580661
- **293.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:5876; state="uncertain"; refs: 9ac3baf375fb4083b187da5da0d115bc
- **298.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:5960; state="active"; refs: 8c6873143c9e40f8a0417462ab8360cd
- **298.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5968; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 299.8s; refs: d5df404ee5664bea9a4bb3d375db2d22, 05e69d4a49d642c0be553a51f0287036, c69079f45d31405089cb785e9cdd3473, +5 trace refs
- **298.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 3735ca21b5414197be03735d33d0628a
- **298.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 26f66a421d194975911dfe7e45da0687
- **388.44s | G4** Inputs released during interruption; refs: d0abc50617024706b1f93212358a8b24

### cavebots — 20261216_1619_r01_03_cavebots_cavebots

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:cavebots:4; state="uncertain"; refs: 7b7c2556a28142feaf0661ac94533988
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 15 times through 3.0s; refs: 238c23117ee943a4bba25c80ec63515e, 811a1302bd9a4e7c89f6c78f89dd62bf, ed76d7980c924482a03c1495e1c42d39, +12 trace refs
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96ac5a2ee01541948323c587168d74d9
- **3.20s | G2** Lifecycle uncertain->active; obs=gga-1:cavebots:64; state="active"; refs: 4b41ed17e3a142c7ae9cb97186d4f35e
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 89690a08e067440c8a3981ed7d84f5e4
- **3.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "duration": 0.2, "keys": ["ArrowLeft"], "start_frame": 72}; refs: 96d65a8e053342ca98634accd46ed41d
- **3.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55d1c75112df4e398368f77be176845a
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:72; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1e92efdf79046299aaa0bae7661785c
- **3.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d10837087d841e0803ed8b6e28e909f
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f462b50472a24d2fb6db9aad192c7509
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d170403b00c4b7b97f2b1ee0dfafbe4
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 703eb094501a442c86b1c218e95e2710
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30ecb867a9484645bc401fd9a1b3bbab
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5e69282d83dd492e924ba3e50b4d1aaf
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c2e4620f5cb45a68df92b381f7b7c22
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 392ebd2449194e8a849404ba97f939a0
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e4f1d0fcfba4d4095f6a07e955be3de
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5c8522c3b10b481e84ba32a64f5610cb
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27d28f91470c45c5bb2d81cc8c1b2825
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5162c75fe59e48c18bd4186224a3d91a
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a050623fb1e142b19edb6551167f4fd4
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 41b6cad70b0443fab2b13306ef63f839
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e21e3467a77f4aa195f0d1397cfcc240
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 610e11dfe4754b749ff6d306da50078a
- **5.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8764e801e5e497190899cba700af52e
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f62590e84dfb47839b1ab6485c4643d8
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1458ef7217e441296854bfd3f2a96a7
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b2d16d25c401459dab8ca62f8fcd06be
- **5.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14283030f7884030b16d48cff6246a89
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c11ce9e468154030bb90ea2e105f5f5b
- **6.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e450e5e13127421d96781b694f60acba
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aac4b8258bfb423fb06ef4c4781cb7ce
- **6.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e7b848627964b329a44bf05bb699fa8
- **6.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c60338472b444f33b66f1a6cae145652
- **6.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36a20290da914ba9bb07e3a49119b1ce
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c5d85d797464f90ab29854776eb5adb
- **6.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de02a475f521400ab709bdbcf41ec1fa
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e7f0fd4384f34acf850b3545c8888ffd
- **6.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2ef429d6136481683ce967a8b32df4f
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f99d2fc7c6444009bf2c00ab97eb403c
- **7.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7420ef1867d94df78fb3cf7ca4459861
- **7.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 580490edd0f041d6a4da7c89e6e57676
- **7.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74e83825f82f456b87d30589550d6306
- **7.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a9358f825d146a7877b3f65fc743430
- **7.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d352e7fe28c4fa38cd54a6110985908
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: daa63a3da49d4ecd952a7a4456727751
- **7.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 283adac661f04c18b2b5148e4b5a85da
- **7.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 119ed59708404409b846a184f5882cfe
- **7.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eaab33dfbdf34caebbaf80de85c20b36
- **7.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: aae346aee9da4be9a67cb442f1e505d3
- **8.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47c3bb0294dd49ad99b54457a8f23ccf
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 743f2c58fd584621871e37d138614455
- **8.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1048990c3ab4fdc909243708c97b7ed
- **8.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2d86229672bd450e99b2a0b87b6faf19
- **8.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50dba40c38644fafa629eb4ec7b214e3
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e131f5943a5489eb5d76cf0592517f3
- **8.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ccdfd8a7b7544cf695b0e025e02bf641
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2663945d752b41f6850bd6b7b4242678
- **8.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29ea0a4ad76c43ba9342e1a9811eca56
- **8.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 45a055f13d04453c89ea428fbea6b440
- **9.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f596fcc19c544b07aad0e626cd121ae2
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: da92b484ed654794a4db114a4805311f
- **9.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0726885304a42feb50fcd5cca56af9e
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7eb70fcace904fa3a4173bb60d5258bf
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae291f2eb05b4d23b1dbeb6d20ae4f80
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a2f74b61da134ba18db0cdebbbc9db7f
- **9.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 731c42a3fbe04a7a872e29e05bd57517
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4043c1e3474404692a7fd3bb3d9edd0
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d4fea41ba7f4450a85ec6323bcab187
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 53bd6912e3874e86b5d3c10036974a60
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 841b304c18f7463cb905489a4f75f6b9
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e79a3843f2954697957de5228d829db3
- **10.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce13243567aa4536818144d76fc1052d
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2b1ecd3d926a49c3aaec0c2a2ec98882
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 127f771e5b78414a87ce3be5ed2ab7be
- **10.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1628ca6bddc243d5adb79da8d35d9ade
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 934ca6495c144e708253fd5aff31321f
- **10.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 58fa1817282e45f5ba48b8e5834c9d6f
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d187c4177ba741e187a3c5edbd795da4
- **10.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2cb668655d8843498ee8f5ab73942d4e
- **11.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5880303cfa114e4bb89f3d963e67d05c
- **11.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 048b1b1b522641c48c42928c5d19a425
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 593e44511021407187efeaa05ed9f2c1
- **11.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e33968d69fb6433280a1527501785b89
- **11.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00e67b35fb724eecbe9248ac50695549
- **11.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 326d52ec96784f1d981e5e8299f0e29b
- **11.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 636a1dd8df9f40ff84b868e72dca25ea
- **11.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 817c890d158d4eafa24d7a2789a91d0f
- **11.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3130e92703ff4c8b8556fda7419f2e75
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7c02daea5b3d42d5a634551811bc5e10
- **12.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1787de758eb40d3aa8dae01466c7e73
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf3ba9e0623d4d978c10892a600540c1
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1c99076caa9544b8a5c7420eaff697d1
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2a61e78be15d4dbaaa733a3b0ff5584b
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f955e806ce794806acf289179c213480
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97b2f17bfd754992843a2ab3f8331225
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5073be20cd784f929e3b25efc360d1a9
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 91e94de9a4474577b96e574bee7170f2
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e961903d696c435b8d0f265bb5f34d8c
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f359a68a93bd48c18363a4897cf2424f
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51a5a9e3d47344dd87b1c93a3b304049
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7c1098eac25a43bab66522f963f3a274
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d19fe8c595414dd0a19105c9e46e0112
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79b638c9078847a1ac5a799d0c983722
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db3628acdab1414abf4c86bec43e457e
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 251a9ce1491546378ef40b053c434481
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fa71015b50244bc8b5c62b90b04f4ec
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 567a8797d6a84959b4cf73b9327492ef
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4fc1250a8eaa490aaf757b6dc321ff12
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c0999abaa01d42689e1bea3bde90d496
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7494186fa42f49048fa5607652c6cbcb
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35fdabd93a6849ceae461234805783ad
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6bc9b3ae4bd44648bf0d930b2f360d9a
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ef7879824338484f92f88883ed932016
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bbc02d1d4cca449f83a3b24c239c1715
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd5bc62c1b2f4721a9b60967e9f8ce1e
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 202dc2aa1d2b41c2bfa3e1288ea32f63
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5fbd62446b804dff93ddda8eb9727765
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f641297a39b44d0a89c57447a05240ac
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f5e17c1bfcaf4ebc81ca5781eec362b9
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 334ea1d123104b6580c12c25b09187be
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 103eeb627a5442fa94fd1f607d48d3c7
- **15.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dadcc09722b442e1802f3f8e6788d035
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c983b4d5aa44b9786910ab007bd57d5
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfdc6587d6b44936873834c0f8adc709
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e8e69c06e3004e33ae50eb0d4769ee7a
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 412f6dc8cddd4e22b62fde4e4e77b44e
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f237e35528a84d49ab834e44789aaa34
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 709de72059dc409ba3b5ad323b2543e4
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8d69aae53f554acb8f87b1fc873e983e
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f6311b9464341f1840c600eff889db3
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c20efb005a5a4a7d90c701690abd76a3
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a7d73c6422349a69606aea67feb7815
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4e5de01bca634ab091b630813d5d5f29
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed5a2de93bcc4086a3fe22539ef8cf44
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c56a05952e6e4e9caa8cb0a50f1ac128
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c7c328817c14f96be61343d036bcc44
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1fa98149d3914c5d8b8ad23c8ff88a92
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9dae91c83344ee6874f2b2d9ba131c8
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 968d079db7094311bbbd2098b1b2cbb2
- **17.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 573b69beb8494e3f9d12593bc7b9b551
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3b96015787314279aea13bc8e398a934
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ede402c47a5c48e48e631f068ae4da00
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63881874d14e4b348c297afd175b607f
- **17.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 19dc6c6ead924dd198ead829c0fde98f
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 123d8a2758c142e48c810624981d38b3
- **17.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 958b83f6881249b1a74ba4d1f97757e1
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d23bbd376e464bdf9dd8c6f5bfb8575a
- **17.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5df5e2e0a434795b99d1f9a1920f05a
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3b936ab1dcef4bafbba8928830b8f9b8
- **18.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 418477001f2c48fba8b79a6d87ce6d62
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15bb83176a914be893a33829b5f6a450
- **18.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b03435f6a37543cf83dcef208b71ab10
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ca257708ccbf465c9c7e204e9fea9259
- **18.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f2a6ad133fb48f49ebcf57b2742c129
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd5d09aa9be443e4be41302e17f11fa5
- **18.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77d47a8fa10249b2affa944e8229817e
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a218437b9c44458e89d68a418685eab9
- **18.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 051a036ce26d4727b2b0b76a0d19ad4d
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3b5480d297a4b6da38ff7362abe3896
- **19.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2f51319d0e14b7c891befc206bf2890
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 884c844e94fb4e1ab50b0d9c651e7138
- **19.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3df0290d5614209a1df8558ed824d1d
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bcb6a9ecbc124316aa424f2671404174
- **19.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6710266fe3a4d4a9a969372472b117b
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b63f7600e6fb47c4824a1cc07dd66f07
- **19.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e0059a7bbc143deb73ba4d4689b604b
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c15571e9a204e209db99f2aceb05ea2
- **19.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7a9a8d71c8c44deaf43934e488a640e
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 318e67cc7aa64ec983a6ee081a84eb0e
- **20.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63333925c0ef4ce3aa822f95443cd9bd
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e22dd151e7ca4091925e6300808db513
- **20.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04fe95b86ed8458f92e373015dd07cd2
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0c71a6b4db3f4e7eadaf8a33cda3512e
- **20.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37a9d281faba4c3f9ca4a1bf94fdcb31
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f1e3be34833435497edc53b5f767bb9
- **20.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4742a56910cc418798a448d9782bd156
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: af9c4dcfeb0840ad90365b01283329a8
- **20.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa22dad1a229430fb65361c46183853f
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76d13144538d4ae2b008442418ac2d08
- **21.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e18f64e1976b42aa8895d98796ace863
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 649e353f1800428d8bbd896681767107
- **21.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af042efc150e4ce79caad96c22468716
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5d0a2365c7445a98f683bde29a5fcc2
- **21.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb60a659a92042519a65cedcc5580adc
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ef16375e82884bd9b723edbe8541bd86
- **21.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12d1c83a5c914a5dab00b43d62d8b7bf
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc946a1637254061a4274d066a4d9850
- **21.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee23f12ff34e47d1a974fc6d1fb0ed77
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 48629b73b2d3438287112d8c74b02695
- **22.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3545b850fdb466bb4140a84c8b9e152
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1003b8f90ba14a29b26315780f9d558f
- **22.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee5e603812e440afbbaadc820a1221b0
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 21a33d3cd10f42a7b4c0e7660d722f56
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa6ab3f2ca3f4bb5805d33e9417bbba8
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 044a81ca84954fc78220cb6c3115acfa
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28d98a9b906a49f68a59846b062c626e
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 16715b0ef3584abf99bdaebcf4016840
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f5c11930aef421fac79627dfd7e6b99
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 61b4e47f4fb94fad82c160d22487a395
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63cbc44e4d6e4c198358ffe03f6cc9be
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 576f419c58a84991b8b80ecdd75c5d3b
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f9b1f86b4c2417abb9ae2ddc074ae17
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92726fd3c76640dbb59d527ac36bad93
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f69b5bd7d8c0420385b692d28d7b2787
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c4057164163841c2a7c91af0c9ea5d98
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f70e333e7544fe18910f7bea05555b9
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64a881171db14824b53977116017a761
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29e0b84e1339438faf4dd631cf255b93
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e58a6d332a634dceb79d96e586d14ed7
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a41803312cf4eb6b9a16e787ac7e3ac
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1de6fe528f704f97955e1c8a579498a3
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b57ec4090b5748d48f1984939ed91b84
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5953c1860beb4bfdb7b5ece9d5ab296d
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 109cfa08f64d490a89e532505163d917
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72f26f2672ec405b9fcab5d4d71aecfa
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c51d5904e3b43e7ba427dc2125e3fa1
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 294cac66114c4e39ae882efa7f6da72f
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2cc21e7a0d574cadb78a1586dd0492d0
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3699a7c7ede44075a653da3c701fa749
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69e65c4e1c5d4fafae508b3e47453cd7
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 21ededa36d15428e80ef1e2d1eddd6b7
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4c096387d72497b89477eb7b1d42afe
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0ed39a99ec544a49065bce9c03c392f
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af11c605a83f4d1fa08136c5d4db01cc
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 198b7555a4754ea9a9794c202065ea79
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d6c40d5bc754114bf8308742cf80ef6
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44c7f780c1a04bf690bedb4ec69bb5d6
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: daf5c2845d704d758e2aad778a6d838e
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 689f70137b55422c8f5fc7b72add92ca
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf9d43f02dfc48e88615917e5425032d
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7083141b30194ca394085882d1ecbb24
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 07d9afd465a446a0b081bbfe0148ffc1
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b5ae778ab41a4047b410f78e0c225cde
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3daadb543dad4b83ab6ea127ae8d8d36
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: beb093276af34481b33e37589812f602
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d06472c84644a3e8d1cb9a526d44248
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d03a7fec93eb4d53bdddcdc9aa179efd
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa59d9d32b4d45e69478f76967936474
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af67d6e39cba4aad88fc662d4089e868
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2dbe2baf01247c787e40f775ee9daf5
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 16dff1c612e841b498f89c42e68ac288
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01d461d5679844cf9d290cb2af14de61
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 25107eee7e084511a7da553bf365e3f9
- **27.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab56aaad2ef04d1d9b8263e4ffdb2ddb
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0ac7170034284263b5e658ff6dbd1886
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e5cbf2420b9447daf6529895adfbb93
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18d94dc151a14b789b533241bbc3afc5
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 943067acba9645d492d8d1995df13d56
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0e4b163d2844443b9e2c53d27809d751
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 77d67338dc4e42279d21eae15067a51b
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90a1780f6bdf4a40b38326b4057a8eeb
- **28.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 558b229dc25e44c58b0f7d67f2f1ba6e
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9f64d8fb49074e8ea75e16de7ed8c4a7
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4123879305c54c8d8f96535fe9e58e8e
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35807ea4bdf2442f87deb48a51b835c0
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 55c72ee16eb74234a92c57eece1e6e8b
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f842dcab27784faa80c640618c6c5ea3
- **28.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1817d811b9f94c52ba4946c27bc40b83
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1bfa9319cd3b48ac8d3e1d41a8d55f13
- **29.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e28d9ff5f68341eb94936f309b817d5f
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 91829a838817439596ab8af6feb4b6d8
- **29.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2137e6ff1c64fb198377c8260c37365
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 212f7504d3d94446965ae23546bf9adb
- **29.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0c8e0ddf3964d2ebd946cf28405dca0
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 536e21b3b8b54fb3bd8c4fbd9b5d0be2
- **29.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60a80b618b6b460da96ebde8b15b7fa4
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d8153c6b46934c6eb1dc3038e6b3e72d
- **29.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e6e8f3c29d740b1b8f7e4bdad963b4e
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1608835e27594893bbf6a012ceaac1a4
- **30.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4e158bb4ab64d1eacf45decc0e9b41d
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59745cfd02954c74bf6166bb643e430b
- **30.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d919755db78246f599aea5f50c6246b6
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 72f9bc8ee9d24432ade00eff0a80d788
- **30.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca7b175cc6604f688c27f4fad5b67e17
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 609af671df6f409cba660400bb544705
- **30.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f2b4072a5c148c3aa9f9bab5c9dcbe6
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6ad9787d53be4b538df706641a6ffc4a
- **30.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 498bf94d99a44491b2270747862c67a8
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 265a051f9f9d4680bbacb7d30127c078
- **31.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 743136fbbab6425b9d240f3b576c5a7c
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6723cf29d4b64b99aaa5f07a8741be00
- **31.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c78667542d34a3d891c5512ded6c875
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47aae260c3d142c58eebda61b9778954
- **31.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 419ef24f87b04461b503da8842f66f69
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 585da92352804527953149726d175d1b
- **31.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a21fb0815cf4cc6a3016663981db4f3
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: acc4d59dea124702bb60892dee37008d
- **31.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7169435980a749c0a860c0b355ae00fb
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 97b585f8be4b4ce8b3b9147406cf2512
- **32.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1d85254dff14474bd3fa7ffa07a9873
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d257ee50eb0d459d8d4eea6ca46af6ce
- **32.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4cd662364844654b4ae12570802d2b9
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 87a92f4031ac434893dca7eb9e2a0465
- **32.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 544eb4f931d546f086c4ee7b75b875a7
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e78f6dbb78c47668cc4ebc2175a8cbc
- **32.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2bcbdf0b5ff54430bcf395d9047b00a4
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f8e3155517c448e0ab09d31b6369b68c
- **32.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df4f0adef8c6417d8e0eefc485492679
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2e71f50baab4b59a0e322f579ce2d2e
- **33.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: faff9efd8aa240538c4289b4f0f80c30
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7aa1e565f2414e158cc95bb7cf4d31d9
- **33.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a61b6af3d3249d0ae593cc4542767ad
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db3340a3a5f64845ad4ae374d6839b81
- **33.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 407f5085b62e45adaa47000952271fce
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 49dc9d01392d462887d1809e7ab73932
- **33.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e50d673c14374dc4b0f8e06550b09c55
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53d4cf4cc0124f3fbe7d18638d0e7a83
- **33.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6fcb2809e62a4b7e9e91634ff7b2c287
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4f3a0cefe76b4bff9b889558fdd540c6
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ade7c58298e4754833df8058d5b23d5
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de6bb5ec9f7343278661812fa882646f
- **34.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 700be7304efa46e99d138ec2123fa573
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1badf1e1b3c24d2eabf6cd554e50131a
- **34.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c247d7d76fa04ef79a811f009b13ad22
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8083e6bb1061491c9f8caf25bfa9f394
- **34.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fdf389501c644082862cd77cbad2aeba
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 150ce94ab8834620b9930b3aaf61889c
- **34.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 569689d785da4003aac39b03c81eaff5
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b43c0f374a814462913153c6922ff4b1
- **35.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11e8cf9a17ce471e90c461f3c67a360d
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c6128f28fea145b693b969000c407c13
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd3929ae90bd44a694cf326699774978
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2cb9a18cc40d4d1c82cb7a6035d14026
- **35.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d109e04616314d40888b0d28931e43a9
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3ad4ecc005cf4ce8a717ce08e4917e18
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e1f777863ba4c8d91c6d54e03696e2e
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ffc9023645ae49fe8c87a789336afe7c
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dae6c733ddfd4bdea12fb8058911c151
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 575541c78721485c843843c4a16bd4ed
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00b5941e96df4609be1252a2f6c3b48f
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c4f78d9af0914cce9ec87fde6d54ef20
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 870f713a47dd4d8ea9511e16e6b4ccab
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2885d6765b234498bcd56aa0f12f2cc2
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce5323c7085a45be98150a3fb93cbfb8
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7b1cb7b4a4247308eb8e21fcd3fb658
- **36.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f60966298acb4d3db83d695fcb7dcdb5
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 372389a7b60d41b196282a9d2e60dcda
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 135cf596fe36442a909534d82c1fff7c
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f65b26573aa74daabdae2c89ffbd3adb
- **37.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 426a3ad66ebc4153922301f9749b5160
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f3425ce507974a5ca724e13d91a628bb
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f748812265c4112afeaae26aa430189
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f119c7f882f470482235f1f65900272
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 72154d5aa84d47c2a496f25c3bbfe125
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e60e666fbc474aeeb484e71347344e7b
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a758eb55007e432fbf8e87f6168bf45a
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d62bf5f78332428d96d19ef2d8f91bd7
- **37.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5c3bae012a94650a7e31709408788e9
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6afb925e11344019a3ae30c0c35a987c
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 177fe30050804abab3819f91c9012329
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20ff3b199b914db5837eea2ba7bd7413
- **38.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e99cffc3f7d742f584431d92b081f81c
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 59a994668b3442de8a961bad803e0e2c
- **38.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81d1b2c553fa43a8aeec7de0d844a91a
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05394357fdf840a0b34aff442ae77275
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2ce2396b13140c1bffbb07b5c2ba2a4
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ece625ac4814401ca3cc181284f25ed6
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e310df82d3a341c58af79d937acfb521
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e4d9b65b8824b2caf1887bf6e13ba4d
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c6354331c5c4876ae2e9e12ad705f04
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7130f78c3c954a0a82d51985695c7950
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 649cf0908a0e457ca5d7478e3852e0f4
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6afefc1fbbd449186739f49df91c0ca
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c18fd9290d64246a857d962f4bda82a
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 986e68151a894611a2775a4458f194b3
- **39.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bf25b78c890847048ba77c42d19ff8ee
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34f989b03131406dbe7e55c1ffa5e81c
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40f6323adf8e44109cbb0f0e110c7712
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 09dea2d7980741d5b4818cd2f2136b29
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1605adcf3e2b464c956e704aef908340
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7577ba9eea1a45f28b0cdfa7330decb0
- **40.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 823fd8ca653f46ea9de3a73c4b4f6e78
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3b601cfb21f74ad5b105bf92fe6e104a
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2fc9dac4c964422583c6bf8c391ceee6
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd1418a65d864f1ea3b5230d2444875e
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4099a76abce748eb94da6b2e41f17405
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e039401913954fb8816e8057f08ab0a6
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a729235427464ceba9b032090d1ab465
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2f53e44f67145fa94b33c7015a24087
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 803b997b39484684a3edd442a8ccdce8
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b154441185864686acb3b0021a3fde06
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff89efaae0554c4db3e65a28743a3733
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b0a60aa41d1c4e76a8bdbb54d709ca3d
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c92183205efb4e4080988d64d4f7b702
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 038c9ef9abbf464c898633aca39a3d30
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ad6096ffc7144a6ad16d8fdab32eebf
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef17eef0a8044806b5a44e7c65aab2e9
- **41.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f996087601c44fd381cc612d7b8d0e5f
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0740f9df5ffe472bbae168771dbe8320
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64b02bb789c644b59119d69f70b15576
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e674fe32b044bd68156f8c8a724d042
- **42.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40b3ff9de1ea4097b30473a93399d72f
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8e02652c0f6e43c8a1adbd55f8595f32
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74e8f7c82db54a899cb92094c9695845
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 24bbb2a2afb44418aad1da61610c94ea
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8a60a0fda394c74af7baafb84c8a177
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f843a5e58b7a4cd4b1b09dd46cd2b419
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3391242b58c46039fc5895c50e98e28
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b9c73f20eee422ab2566030b5ca9dba
- **43.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1cc0ce193c954968afe3ceebbfdf0757
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 26e17d709ec5438eb7da6fff01f643fb
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b76f239eb364e1584b5302b50ef60ba
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7394be7989db48c1a8e2c5b73ac1da48
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10871de100dd4eddad31ccdecff7e8e1
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 36d996ecd7364f6dbfb3b0203145c041
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a6d0cd9238d4a2484d39a2352bae1c4
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6cc65eba336142deaa0563dd3e453dac
- **43.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31d0208b4b154c12bd4772a6bf7acafe
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 548862a1d13f47a0b2e97c48bb01e76f
- **44.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67389a7eefde4a2c8c68ef3f076d7403
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a7e09d9ea3a46b2bb84c5f774692662
- **44.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e06c7bc6c0c04aa28b5232498bb08974
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6aaf61e7b9114d84b0bac2f5b67c7879
- **44.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38608f103b5345a08128fcd43b5bf549
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85732cfa520344dfb8be7e19ad6ed045
- **44.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02e2a54f031a4b80a801b5abbd630747
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ed07dc686d404a338c8c098fbc3d5ac8
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c438b4b217b0441caeb711a2a3c28737
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34d688843ad244dd84f4c141189e8af2
- **45.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e376eba235884ce5b3af3965a67bdcab
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ffde6d647f154e76adc57b7b2d582521
- **45.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11a920da62b340a89b81576618573e05
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11a7634488244803bc423f4a5ab42b5b
- **45.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 890c223a82a44173962c6487209c40c9
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dc5ae630f1dc4882ba08e36b6ca84cd1
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98675581e8ad454ca00364c5068904e4
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 88c2052476b24b9d9d5e8c380e74d095
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64109f4c23314ce2b6c1a7457b5c3fd4
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ca07cae7cdb14b9090c5aac100f9782e
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c31ea0716108404081035e336a446e0d
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 843b991e410d4c0f9abdfe506fc91fae
- **46.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 019107a19994466ba88eb2d5f168ff8c
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4728df07f2614cd48c3d8b87cc149267
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7859feec860419b84c4b0d15b16b6dd
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d13db33ec05a49c787045bed8f5659e5
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: edb25db6dc1a4664bb576470d454978b
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9c9608f257dd4107b6572a37a2838c58
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be1bea06e49f4161a4a6165d9c3293f5
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34b12ffdf9cb4192b80dff618848044e
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6fa476b17951470ea1211ec67efafd18
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 71fc1a7eb31449c6bf474eea5baff1ed
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80a27a9c71fe464cb6411d4568f7f7d2
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f043ceeb95ba46a7996798cfe108b498
- **47.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 723f709c5a7c4a398a8ae74af6092fb0
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3019d857116e42ac89fda7ac68ed0326
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f9f10392c1b47b09122ef73c945728c
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d95d158b4c84f9796cbb1d335d4a80c
- **47.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a5ea4a5bbd941c280e9f05568953e2a
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1f3057d6d052474b938ab36fafe0d7d8
- **48.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b79f14e7d1e4e519e88b5b4318e04e9
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6679290bd1f44dcbb1c778fe24b4e59a
- **48.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6dd3a1a42fb46939bd6fa79629a72b4
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f469dbf3d284473b99f821d1a8e85e4d
- **48.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 787f7d8430a942cc93a658adbf0d40a0
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 78b2acc2b88345f780face26f5c6aaff
- **48.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 101e199f691b4daf9b477c8f30583b97
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 92581e3f558f447abf5979d544b7140e
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 832b0e5ae7e34a978ce1f8eb257d6193
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7ed5bcd255d4fd49fb1fa833d99330b
- **49.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd6595688ddd491587be7ce78970c174
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8d95a87a308e46b1ae746efc5cd00ab5
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11b7331a68054abf91a0305fce2b6f55
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b28b8e7b0550434eb79c98742a01c2ec
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3e732bf03b854875a3aebc92e5f020c7
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c7e67b9f362a4e92aaf882f302c21ed3
- **49.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73b269efac88493d9005522373319b5a
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d59cd4d4cde4fa59a6ddc64f0e11aca
- **49.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52842d7450ea4d41871a8a6ce2eabb83
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9c108da0ce2347a881cc55fc61a8ea24
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f111cbd445c41118e45534225b9341b
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64d28be2cf5a4f15b4f08c6bc3d9eeb8
- **50.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79703aa7e29b4751b7e4e8dde9d2564d
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a40352d953a2488a9a0580dc73511343
- **50.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3cb02d8e3eb14f14bff13fb74abea6df
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b7a15dc1f78147f291fd1455a9d7f1cc
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 398fb6a48504403aa76ccc5b6a644e22
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cf66e0a323b447eeb713e499836a3f58
- **50.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e4176919c584e66bf67d3debe461bd7
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b54aa7db566543de98d0a2e37484457f
- **51.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a692174f040e49e183ba5bf4d76d446f
- **51.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c155c832c70a43d8bf115b3cf6e4bc35
- **51.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39bdbbe1b5014be48f2e4e14aea60c42
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 809f4e10f03248338dcd0866907d9905
- **51.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45e44f19ebd149eaa80e85088cdde3fc
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 25794f6948ef4e389ca0bd51e6db9a85
- **51.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b549b93d7e244812926b7fb128afa068
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2bac4caff99d4b27964751e9b47e4785
- **51.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b104e09b7a3a4b9e977ea629235a20d5
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fd3b608394a44c9fa34a3150aae1af16
- **52.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f8f4b4c53dc419392872c113feb0093
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 273a451c792f42a1ba84f45eb77b8aa2
- **52.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6e0ebe96e91441aa95257cd2ec2ed90
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c0e1203425be4394b7690cf480b96848
- **52.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b50ec856947749019592c038337a8dd0
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb4a6246adb54904b94a957b73b6208a
- **52.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 208ae869b7574845b8d739c779590591
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d95b069d88364791962f29ffa203ef6d
- **52.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8eb9286a05d14c54a692ce5d38cb01a2
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 78b0477123e342a2b807523c35a879fe
- **53.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4de46c6f9654655887aef05d25816b7
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0262a7f2194c43fcbe788dffd54ef2ed
- **53.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 161db39ff5e947a0a87c2e24cb738667
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1cfaf48ba4aa49a59563b5c208f1a287
- **53.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22775e71427f413eaca198f3369aa27b
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 69df34220afd47858be880aa6efecfc6
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 999fb753db974459bd90800771de1da4
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: df2ffa93ed4e4d76be44d25dff270567
- **53.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbb743bd6189454cb7463d2e26f81bec
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bd225d42b0cf4bfcb98b550ae947b7cf
- **54.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a871d5a07c84867800a017957584c46
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a644f2c37d04e43ac03da6aff166e45
- **54.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d23caa594b944469c70f432f0e2923c
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c5d2050307b84c16bfe7afa4af800579
- **54.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 108fd564159b4557a9553ddef8ae08cb
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 702586e89c4040fb9bfd444c0f749287
- **54.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2530b01bf2848e6a44fa471de375a6b
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 17f26bc05233460c89b9fc7d0b14f5f0
- **54.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 15c29d57e7034122abb08a2040561ea9
- **54.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50569ecf7ce34a9cbc36125cfd56faaa
- **55.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e04b0eb5cf0c48b1adf82ec68ac542e4
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d9812cac14e04f2e89fddf55f104ecdc
- **55.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d070da9ca284102a4a284a1b08e9028
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18629d68687b4a178518dcf4c85e553c
- **55.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44a604da9dcb428980c1358aeead4e0b
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e40c99a67d3246e2aa57f11237daa6a8
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51fc90b5e2844ae1bdb499dca6f3d642
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31a2f24c34c24ae4a1fad48c653fa7a5
- **55.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b055db51936347ddbf32f7c309abc9fc
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a7e2888352e94d0dab0db1ae1e906087
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: beb55f93721e4ce4a5bbfc6d7b5de617
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac2e0ce854b04be389246f93bbe504da
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c875e65f76cf49faabe25016c852eaaf
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 54a58d739ecf444a95c1da78b09dfbdc
- **56.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 253d7cddb7c446408e1159e3fcf26b8e
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f73d6061cc304189873372c2c8f58ac8
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 187fd9636a314164a018b28e918b0be9
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 84cf4699f42c4d6ab61effcfff64fe32
- **56.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 663d25416c0b47638807bc6ddbd49845
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 674cb531c9ad4112b76d8ba396722877
- **57.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 479edebb7b8941c981f66a633ab856fe
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 263233a52e4c483887e03098c8128d48
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98d8784fe53344569d4f2ad1cb4566bc
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44713f2f42d94fc0aa60b0477c4e55e0
- **57.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a7a3db0708c47b9aa03d37360e19e00
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: efe231ff993c4154975d9e7f5d9d1f5c
- **57.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a77bd0a94a304f259321ed969664c06d
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d420f71101a348b5bbc62a5539a369e2
- **57.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59cfdf86a6c54574848d645c848b1567
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: abfe16e5cad34c1db7dac53c954f52f3
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 176102ee19cf4af58e843a0ba07687ce
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe2e66e9227c4baab2e002d5ad37a912
- **58.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69668e7f090b4894ba1a1d8ee2aeb77b
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 95f86c54b1964330b9efa41004714bcf
- **58.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88143702d4b44f27a2ef27f87e66566a
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9058fd852d14574b4029f1b396b2727
- **58.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1f4f97440d1841c485cdb358468d8d93
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 11332727aec8463a8b7fde7b0b6033d5
- **58.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e7ed5c6fa034dc99844b5f373c3d327
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0aa900d6a04d44c09e0265ebedec1b99
- **59.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b4bae5d659a4b8c8973a9a73b504339
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 38a0f27af5c0425b927e4f9ad42eb6ac
- **59.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b57a71120c7e4e7b9f013603a24240b2
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 313bbfef94d0460a80efcf80c9b4763e
- **59.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64d9232ef8754377975991f4c6195fa9
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 72a0c858630b487dab6122f78552c6cf
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f60cccde375c4096b23410344bb993e5
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e105f6f2930a4411b13b80709864d24c
- **59.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1234a74fc12490599dbc289bce2e47a
- **59.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f20eaec56f434c16a7965c329bf71bed
- **60.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fe9459914f04401b916a67d2eddcc1e
- **60.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 56e84fa41e3b4306bce312dfaa39ccc9
- **60.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 025c25f0a8034108aaee2c294c086801
- **60.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6f08788f559946349b053adfee1dfeaf
- **60.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ebc0fb321fa849b88c5327d0d7db1926
- **60.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f79cf124db0e437ab5c73f087a88f0bf
- **60.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e1b8ab2196d48c5978133dee7b473c9
- **60.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 271e5e5643a84bd8a87603a3eb4b5950
- **60.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1188b72999f14adda5df323e9c7bb3b2
- **60.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55cd733ef8c445eebd9744464b2eb78c
- **61.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3744f06218c408d8a7c54f0e468808f
- **61.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1ab527890c7543b6a75523a9ed751951
- **61.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2904fd58bde84e458bf37c80cd14719e
- **61.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa763e3fee3c4e7db648a0ff057a436a
- **61.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60344858f95f46a881ec651c98910aa4
- **61.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 751a1b8fde1c4333be2020d47e5d6008
- **61.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a7f61b7fc6c4ac68ff61e69b38a3796
- **61.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3ee26c2102340d198da05ffeb129ec7
- **61.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e266154fe6fb4ca69be5ea19d5e19809
- **61.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a875601163af4398be027a011605ba84
- **62.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 946a5e0691f342c6bcfff18ae2c49173
- **62.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5acf45265ea74628b0af498e6ed6c872
- **62.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 798e634c253a4217ac69e30114b82bd8
- **62.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1e0b994b3900458d8667213c59866070
- **62.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1459a4cba9d64ee0a7879946da1e630c
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f5b8fd9d585c41ceae507fca13b88374
- **62.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dbeb8e2bf4024efb8bc6f99a268a04a5
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1f10a5ff3d8a46e497eda6ccceeea989
- **62.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e3e6c30961144b9aaeb5ed8ef800bf9
- **62.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72c312fce32a47efa5b4dcc7f084012f
- **63.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 450ffd310b8f4601a22982ebc7bc2e2a
- **63.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fed427b0bc5f43429fc1a6f50a4acc10
- **63.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e784ebadf6b4efca99b75c569f529e3
- **63.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: afcad87156a946758f0c80c4459a23d3
- **63.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97889dce33704b76ba95e7c2d5ff7920
- **63.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d9edb128c9514fbfa927cec46eb01bd1
- **63.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31e1fb82cae3481f9ff7fe9656785b58
- **63.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d64106a6a7ba4fcfafc0a310f79746b5
- **63.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb97c21c763c4bff87710ac3f33c646a
- **63.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f50f9001388e449393fcdb2be33ad089
- **64.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b3d83e43dda4338b1b0d29dc9e7abfe
- **64.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dbf13e5fa22f4fe3a6f8b66198f3d038
- **64.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a98884583764b98843e0b6ba9154bde
- **64.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 74ef533aff6940329d47d5080ae4af2e
- **64.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf077beef71d4103af989cd1aa834799
- **64.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4dd84a63bc9241a69f92f47168070755
- **64.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1ed53ab6ddc42d8b31ea965009a3ca6
- **64.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3579582178b54251bd8b3f8e68c5d044
- **64.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 979c615348f4478b8c6d83092bcf758c
- **64.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a7f3bc9c7a94b5894e0cbce865bc02a
- **65.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 42bc34ffe1964e9dbce4afda479a13db
- **65.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b46a15d39ebf4161bbf7dde65a3025a1
- **65.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e03df68c14044fda3047ca9b58f0899
- **65.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d43b3d49a35041d78a4963226173d3b5
- **65.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: beb2b38ad7eb40eaa75c748fce8105e8
- **65.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 424f324d45e742a9960492f7cce33edc
- **65.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ad85f28e24e435c9b7ca0bf2518ee31
- **65.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b806bd7fe40b4b0fbc16239f959aba60
- **65.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4eb330072d94401d9b86d9e74b7e94a3
- **65.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: edc4aef8ae914023a1440716ffe49d12
- **66.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4def6f625a4b46de80bab0070728733b
- **66.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a26efb9ac964c8daa2dfe83616fabfb
- **66.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d4193f0ce3b4fbf8d9e01b6bb55da16
- **66.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c4be1607e538491faf10a6de8bde5438
- **66.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd6470c7ff1b4ac78a75cf0d1bb84f5e
- **66.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f0e38e4ae5747639704bc8f81c3c31f
- **66.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c01a077dea844ac48a935ad4e86158f7
- **66.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bc304f23c78b4d37afe03f4c6891fddb
- **66.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d67187fd77f645ef9b5dc8b0f14d387a
- **66.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd66d0c03c614432abbed3524e22c814
- **67.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfd3c3577a8745fc9954ff2869c0bba2
- **67.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 10da4649b0a8403c9c11774787be5626
- **67.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f38aa2c0d674e178282c26e18c5f7ce
- **67.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad6ce396de6b4a2a90bfe416bec96827
- **67.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39ccb9feacb04d1b8c30e434371b288f
- **67.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 611610c967a74b4f91dd23114b29c009
- **67.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0306be32e5cd4272b35f886a52c93365
- **67.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f36d7b7c7154ad397c4b8e70f2d5bc3
- **67.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49ef804dbbf84637bd1fd00b8e7ca7d1
- **67.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 414219899d744119b0b67511824878bc
- **68.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 845430798d2b4145a633a896a9f8af14
- **68.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c9b627eef07429b8fe3275a577fb02f
- **68.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db9f74051b4a40588eb9f4c6f3c62fd8
- **68.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 238f27ce4f5841a8942d5da3f544f3e1
- **68.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c59416672e2b496680b69a948dc77bcf
- **68.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3cb78f2c465493dabb8c59789e602cc
- **68.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 67538a2e144e4f7683efb48ecee5c094
- **68.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1d040eec2dc34a72987d3cfa11134b7e
- **68.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0dfec9feb164d0bad15987ef1b25d13
- **68.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9490559b9829492e93fb6c93c7a4101a
- **69.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 357b6034388f4172b0d55406ffc51bd9
- **69.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7fcd6990f1ad4c2c832cb5f326f2f8d1
- **69.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6bdd07b34d7407d8ebb3f34030c0b2b
- **69.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 709b479c8d6b4ad59e9175a89815b481
- **69.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 221d24371c714e86a8132de967568ea1
- **69.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 01fbefdaca56402296c37a7fdf83e7d8
- **69.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2cb7478b038494a8ae9c17f97557416
- **69.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7372b239585b478aaebb683456c6f09b
- **69.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ea8e848536744116b2df81700de98abd
- **69.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 80799845a53a4d2bb6d231fc9d11ddef
- **70.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9286eac880454b0a84b70ec17e9862b0
- **70.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 393f7f3ff38645648290beff78eaa180
- **70.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fbefbffb554145ccbd9abe74552d01f2
- **70.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a0bfe83224cb4d1989440825a7dcf787
- **70.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b7cb1dc9cfd4645860ea69527237544
- **70.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47413732d19643719f95bf58b97b3070
- **70.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2b3d249692ae4bfaaee8b5c41a30d52e
- **70.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 76cdfef4bd7a43669429175d039a953e
- **70.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d475e9404b54aa7aafd187940709c21
- **70.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f840e2b7a1f40dfb6ccd90357c7c2fe
- **71.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 612ab4db69c4470f93e98fd0701005f4
- **71.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d18f68b7d8a74c5196c2211fae7498c1
- **71.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 722340b9be354aa6b843a828c72a4c8a
- **71.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f62664fb512e450e85107ea5c54aabcb
- **71.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2aaeabd5397b41b887bc3b974f445156
- **71.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d1fc4eb987df49e39a9a7f42be830675
- **71.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4ace2608af242e6862ff8af7ba88268
- **71.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 400e5cc6153c432bb8b70d34067059b6
- **71.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e23d5daaf514c0a8c40517a7fad51c3
- **71.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9d832c8732674bc998a3f2719310d0e2
- **72.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53ec997cf7994b5391fc82250dc0a781
- **72.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e10b56bfc26f43d8b610b35aad556118
- **72.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd72af138f7d43be924d613da4de7e29
- **72.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d04d983ea2414827bb1d0a9fbde67ec8
- **72.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8398b4b2f0f24e10a78513c51492d409
- **72.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4bfb74ecb06543168ebcf99b983e0b83
- **72.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4131fa099e664279a9ecac5249380d56
- **72.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c6b283d2d3384de195f96b6692b62a54
- **72.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed6fa4f12cdb4053aaf58e0f6e4b9df8
- **72.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fb4b6e73c8544a44a7da92487441258e
- **73.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 048dad968c8145a2bdbbe85c3fdddc3e
- **73.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fb002e0455214f29b2161d11d6b54c98
- **73.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90b2e419bf054aa4ac41de2f613f9d0b
- **73.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5e2fe2801fd41f5a4a056f2730e1de3
- **73.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be66787b19e54f1282820b0cee73782e
- **73.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fc83236076cd4dc8a7e2198842ae2ce6
- **73.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 820af43a98e04a598ffb047f501031dc
- **73.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39ccd92713bb479799ef4c3cc422ec2f
- **73.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7abb11d01f564e998f4fd9e61c48dddf
- **73.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fbc28e90e9dc48f0a39690ba08122d5e
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f877977b0105431899da03808feb237e
- **74.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9cd2a1d1d76405b87b0c11ac3769144
- **74.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7b3c717148b491db41ee1a73a09bd51
- **74.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1be83b2216974f48adde32e064a49020
- **74.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f53f2273aa39434e82d3c5e5d2112480
- **74.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce0d80240a89476fa8b7d291ee4dec2c
- **74.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ccb49c71af04a84977594f32ff6274b
- **74.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0a0501ecebcb404ea388b5ed35ada915
- **74.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5b988674fb95453087fc69762ab71d08
- **74.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 96197ce8c10e48d2b7440570d366abef
- **75.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec131d8ef48a48508f7973d8d8f5529c
- **75.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 551b332bd6ab4cc8b18aab33307133ac
- **75.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ec4d2fe2cf44e0bb2a94893e0ddaf20
- **75.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e37232d335bf417b8fcd1c767baf6082
- **75.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e31ebce8a7874fd3bed8c416a9ee324c
- **75.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8a5cacef025f4ab6b26e9332ebbddda9
- **75.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff642811b92a46f79cf896dc4a6a5356
- **75.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b848805c10464cdb8da0e1debf66b1ee
- **75.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc6aff76fb82478fabecc0bf47c75889
- **75.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 93d5ce7027e340cf9e7c281f11f6f270
- **76.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d33777aab134ade9be31e37731793aa
- **76.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8a5a18a026cd4356a75405915a6e8442
- **76.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e52c45d6c45e4700aeb79d5998a40d28
- **76.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a3ab92d2d2a04f10b99de705b0772678
- **76.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4fea2a075cce41e98faa61cc8041434f
- **76.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc2c7a0d8f36499a947bd79ebffc3a01
- **76.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6e4c3765c84428babac1638b8ba192b
- **76.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9165ef3355bf4ee7be8adbb99387bce7
- **76.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6b518596cac435ea362c912c80e5417
- **76.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86ff1a171600428ab1f4a32e102b969e
- **77.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2db699c4f884d7eaf3b2dd5c4311ed4
- **77.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0302f5c50b234b44804f66f624a8f030
- **77.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ccc2313213441038822fdfe956e6d39
- **77.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e801f76929b4524b6c1b3583cb73922
- **77.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3a0bd0d608745b0932bf0576ead9385
- **77.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f2993e5b4f3943eba56b3df756112677
- **77.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f8da1afdc824b2eaf9480cd3c1dc2b0
- **77.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 70f1cef166124fb38af277b7a6f31dbb
- **77.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4540168b1a624c1da4bcd6c854bf9a86
- **77.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 11c254ff6c4e423c9e4d0abdc1830db8
- **78.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abb65c3115244c979a2666194ea103a0
- **78.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a8f387c0bc64a589d7b96020b7aeca9
- **78.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b847a94464d845419387fe1297b2dd9a
- **78.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6fb1aa7ed68d4504869d48fc1206c88e
- **78.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 470f31d39af04bca96f2b24508006a0b
- **78.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 348da7da11ab415e949ec7a6a90c6f2e
- **78.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca1170bd03c942b292bd9e077263e7e7
- **78.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1c62cb2168cb41e4bf9de0748038f35a
- **78.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e8e59da1e6b44e418e7bd8e23a5cdcb8
- **78.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2766e66b5cfc4cd2a8fdf0e0049f899e
- **79.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b532cf2000d947448cc90a4893ae4315
- **79.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 782544fc8f09431d81b02405a7597393
- **79.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 469f6cebcf3e4a78aa6d819ac3cf8c77
- **79.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2c12588bc914d12a4730fd278029534
- **79.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2fa00db6f574fe58b0cbf4a3955c4ef
- **79.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d6d3d2ba2b1341eb98bf9ec028846c6a
- **79.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95cba2f14e0242ca8610e7e13c32b078
- **79.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1145eaf1315548fd900efd7da5a45b9a
- **79.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6be7119afdcf40a7a139b5fb8bcca157
- **79.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8280c7379992467493188e2a3c7ab312
- **80.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 92044ef29afa443381a94a3d5ddddad5
- **80.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b72161e981540898614ebad051bd691
- **80.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a112fb8a0ea462890ccdea1d6ab6ea7
- **80.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e4439738febc405780ef8a8dfc6fc5dd
- **80.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8587855a213b4ea28167af36ed3a87a0
- **80.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d30acfafa38c44faa6c0221c41df11ae
- **80.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a93e7d2c9f2443b8f7425df126a32f0
- **80.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c9f4381ce43d4329989a1a834b14d83b
- **80.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ad0478c34c4414db8f62d2be14951f7
- **80.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57946ed5b2cb4cd18cb486aa555229f5
- **81.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 19dc069997e243bfb53ffbfb14066ef3
- **81.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3027663985734c35b5facbdf035a8615
- **81.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 990c4fc987aa4017ba31f2c2ceb2a27f
- **81.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d4dedfe2a0c4a3f8b6ad9bcff801451
- **81.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac9581fc742347aaada8f5978e568733
- **81.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7ecccd32640048d5ac880ffe03dc83ff
- **81.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e3a49f4e4914abdbecdaa2cd23d8aaa
- **81.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ff42660ce9b44ebadd91b1328c24254
- **81.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 702f56e25db64a79b4ba22f61abcf4ad
- **81.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7cc9de4cb62941aaacbdb8d50621e13a
- **82.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc426a2552eb4ce69b4d3dc565d3eb64
- **82.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43dcba9ff0074f5fabd44036d3f94618
- **82.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6eaab793ddf04c39ac48bd617d3481f0
- **82.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0b444369f0234c77a83e404180c2c807
- **82.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70ef1d41701944318123c6bd5a83e91c
- **82.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1719fcac1654b59ae9722590791d269
- **82.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: faebb02a4bb24b28a776ee0d2515c6d7
- **82.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7402e8a95fe943dc8102ed655d31ab87
- **82.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f121ac582ac34ac988eb7642c215e921
- **82.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 74084c4c18ff41a2864e9b882d06f147
- **83.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa7c9bedf7344ce3b0fd26551a69b372
- **83.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bab4d586025c42e982492316f1372dc9
- **83.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06e21061e3f34e1984146c09de50322f
- **83.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6cbcdfe65fb460e9a925e68de109967
- **83.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4415ef80eac141cda7f36b586f7701ed
- **83.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3613f8cdc229464bb5e2c34d1a8dd94e
- **83.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af9736bfbb2942ed86cfa52193e749fb
- **83.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71dcc4630321415a887989777cfa6c6b
- **83.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 973d8b9db81a4272a80ce07a5bae3d56
- **83.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c75ae39d8eb44cd29762bb0419929754
- **84.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 377ea62b4e524044a91e4e1ae81a63d3
- **84.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 717b57f455394c94be4a1be685fc25d5
- **84.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 504a8f2789bb4dad89d1e9415a4d8ba8
- **84.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fb7c0eb9d18b4f50824f3a99e4bf0e73
- **84.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87435573c3fb4b10b4d809db1c36604a
- **84.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b73ac690445f49af860cfc3d28cfbe10
- **84.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8df0155ba41f4916b2ca24a99e63714f
- **84.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9b6c66a0f22f4cc0af4ad86961948d62
- **84.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba3c7b14eb5a47e7b26bb1b27ee417ef
- **84.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6adc1a28e154a31917ce136d232bef2
- **85.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f344d389584b4402bacae98cb4adbb6b
- **85.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 49a6b4351679416587e7c7bdb6d25a33
- **85.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c35d770835634f7193c0c2cd6501037b
- **85.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad8073038f6f41bd9a4e7c9cdaa83e25
- **85.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3910151f7e6e49ad90233e27204e2166
- **85.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 66edc846c09b45039cc2e9e4f8af1e18
- **85.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1cc6b8efd704278b994247071aff8d4
- **85.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ecb3cfc88339459c8d97e084d3eb62bd
- **85.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: efc22daa727d494b9544c842757c892d
- **85.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 520c7cf2ea2d4ed68aafc460adf050b4
- **86.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17936e7bdcd34678a5ae5e7ff3bb9bfa
- **86.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 318aafa1489748c2bdc65410d0f61ee9
- **86.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 72cdb1a88af34b19adb35df06a7c2825
- **86.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 00c6475e46084e6c9a8239d0be0c74a6
- **86.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0dde4335b954d44a584009c4ac8b75c
- **86.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 263df41e17dd4d3c8e6db309162b6d18
- **86.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8e921fcf88c4b69a66b0ebecf49b4d1
- **86.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7b04bc59f6814243baa94ae2c3b8350a
- **86.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b73925c2cbf9449981d187edde7c569d
- **86.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99692b6173834216b95a01bea10c0ba3
- **87.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 636ef0f3dffd432c874364dccdd6b8b1
- **87.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a5dbfec369824c0f8abd809995c1d34f
- **87.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1355fcd449e44bcb667f958460a80ae
- **87.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1b8108700464b18b7511dbcba2f681a
- **87.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01a43dada030495ea90af8cef2065dfb
- **87.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a04bf71c1b0a4d51bca97579c3e9eec1
- **87.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87f96b094dad43ae9ed77cca1d812dd6
- **87.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2c921e3124b456ea07188067ba377d5
- **87.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f660d79d3b9241a98028ab5f23f61373
- **87.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 603f35675dbd4596bdc003597767c2b9
- **88.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6aece5dff0eb47ab92d63717e8341a2e
- **88.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b0fdafed61aa4d3aab63e1e4898484e1
- **88.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5e58a4240e0447b8e3c64339c0beeb2
- **88.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 730511acc2f74fe1897f9a0e2f3b7728
- **88.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb0ae8f3a6b94a09929c4fc27bb747f7
- **88.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dfc2fc98601a4970bd5d9eea4ef2edff
- **88.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9486fc279db487baeb53b88e4b9eb60
- **88.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e7e19480b195467ab9a9199223706ff6
- **88.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4fb50fc9359b4e3fb1f0bfa36b6bc3c2
- **88.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f1b8c864c6b463d80f84bcfe856bc8f
- **89.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a501132704b04db78140bdcdffaf2ce0
- **89.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5d8f1065b5604a74b1fdbfcb0f0bc260
- **89.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eff8bdd2c3504f769e9ff0be2e417d11
- **89.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 161fe831d39a4dbc9469368089c79d25
- **89.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca4dd233bacd4297b6eb8c04f255ff7f
- **89.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: faccf2f5d99b4862963facad1d6de9f1
- **89.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e42c27a342f840ebbbd1f0f3836ad74d
- **89.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 119aadeeb133477cb0656f4ea0d28577
- **89.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc36ba8f775b4e0094805283f496cbb5
- **89.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4b78b1fcf3e14ff9867364f1642cc210
- **90.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b4caec2ba0542e1bdd4df86e9a14511
- **90.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50269ab0f8b449d1aa161d116d50bcb2
- **90.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44afa33894a94c1785c4155b7f3e307f
- **90.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 09a9084b947f4d92afa92ec30f3194d0
- **90.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0b4d961749b4823bce825b22d60614f
- **90.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ed0c2742fc84923869ed5b3106a6cb9
- **90.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6bc09c8bb364106942af57b4b93701f
- **90.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e29ccc02d8fa4d3ba4bfeaf74a1b3669
- **90.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a7d4ee3698a4d8a88b6799640ba76ed
- **90.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7a20dd2bcc247fab284786e3d304626
- **91.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: faf99ffaf8b947aa995564fff3e73e3e
- **91.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 76234310c8ac456f86f491348e9f6c6e
- **91.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a1796f268044fa69729837da3ad6e38
- **91.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c49e09e2a054bc1833ab3d8132d064c
- **91.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb184bb497524715a991d83554a35da6
- **91.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4160ba1259254e499438dbf7f3a52755
- **91.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65ff20bbbd12470c89503f5cab1eab39
- **91.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 308d718245144dfc91498b35d1e5402c
- **91.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 292507a514c24b41a34dca075a6abd23
- **91.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 77404bcd0f9b40dfb3b3aef11b0084d7
- **92.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62a12ee93edb41d0a5fbaf08dfe2f618
- **92.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 06c826aa5368417385dfb0628397c023
- **92.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 183c0013a8f04b1090c2355b04d3449e
- **92.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1cf00750890849e0aa4f25a7aa0f8ecf
- **92.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f289390a2ec4651ad0a14ad2084381e
- **92.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36cc749ee4a04e86a13d9acf78cf7eb4
- **92.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11b337bcddfe4d7da8b952ee613a81a2
- **92.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5e17d5df5b134b6087c60ee74e3ccce7
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dedadc4649284813aedd28e69d20f528
- **92.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 80db943c909a4aea85fb85fabc6e58a1
- **93.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 713bd9daf8a64b7ca18c1a8533c4f8a3
- **93.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f8765c8dc3cc48698c5a30e85ada24a3
- **93.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 991c5408c85f4058bbcc636c6ffc7101
- **93.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e394d578dfa44dbfa7fffb6431038a98
- **93.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 134e3c9616974670b5aedbdc7c165c94
- **93.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: daa46f72cb8d467287e6e151123d2e5f
- **93.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 000fe83db35d4537b8211e6904d607e7
- **93.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 151ad06fedee489eaef8bfac671c7264
- **93.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c50e5f00e4047e8ae75976398632755
- **93.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 939876d954f74efabb87bd8dea6de6ec
- **94.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0fe7831b9af4b6fbaa264b47026f815
- **94.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1387580157614022bb62bcfb09aa0cad
- **94.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3caf3691e0ca44ef9d77780ee98a4755
- **94.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a9a2311b6d4c4c0596f19667d985975e
- **94.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a23386789aa4ec69f4412ff83d947ed
- **94.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a801bf1e06e94a1f82fa6b140d7383a1
- **94.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f14aa2c91444eaa8b72942df48b2ebd
- **94.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8ab11f27766849fbbd3a858cf7edc78c
- **94.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0458cdea683146eca6c4605b93cafa65
- **94.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3851140c73b74ce18553658fbc71e6e9
- **95.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa5c6e9fa70d4852b9b312903ca70dd2
- **95.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ee3fe53394a14fd2b5bff37bcee056e1
- **95.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0261decc81c4dd88b77a6f0e8169f3c
- **95.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e828d4ec0cdc4bed93e18323025c9bcf
- **95.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d16c2d84eb84465aef60d5c21ee6af6
- **95.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 85cdd07fe0e94c75ac0da314d63b0af2
- **95.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3630bce1f555412abaf7d14e78f619bd
- **95.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b65815a57714ae5ab2c26417e0d42f0
- **95.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc13738fe03a473b94e452de01e6797c
- **95.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b4b6e25f84bf4cf4850f6a5d73819eff
- **96.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ebeff48280843dabe9e71b6b9d24ac3
- **96.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7d14d3f1213488288c038486d1ee4f5
- **96.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f794db24f7e940b799879d2226233ae7
- **96.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b8ae7e2140c64601ba3bde1054dcc357
- **96.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 800635ab09a144f3bbe6bf38eccb9e08
- **96.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d29f8a2a0d74794864829a427767eed
- **96.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f032b45f8a3b4bfbb88e5420757e9f8d
- **96.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2807c7017e59434e87dbb1b5775b89e6
- **96.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ce3b3de339a4cab94613a98e5c6a24a
- **96.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8ceb04b6ac24854b75eb5d8c9458be2
- **97.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b9164e44e404f4cab8884bd445be635
- **97.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a4c40714f750486e9eb3992d57f95857
- **97.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2dbae3ddf0994ce39e8fd41d020ed082
- **97.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53b165c6a3874f00a932859bd4b0db3c
- **97.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 589570a76c1a4831b180c4c8962f3893
- **97.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 092f2b972bab4f0cbfb551dce29867d3
- **97.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 277bdd3931734ee39ead48a47125b6f7
- **97.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e3531d64e404a8f81c7c811a0ab050b
- **97.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6052c5785a434b8993466c37821badb7
- **97.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 45c620b191b642ae9caa06a52ada2d97
- **98.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a27c22367cd347d1990546a815e2ad60
- **98.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5aff428c8baa41e1a97ba958347edf73
- **98.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58f6539086eb46cdbf4185839df12333
- **98.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 091063f7a38c4259a322120c0e0fd207
- **98.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01162423dc8a47819b77ad1b045c4579
- **98.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77be42628cfd4273bb0db49ea45c4210
- **98.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 231f0cff5f2d46a8917e9399e227d719
- **98.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 95bfbc2b253c4b1ab280acd1f2c3945a
- **98.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 466de94adb6545539ea57f216a680abc
- **98.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 012fd4a94a6f4b4bb6f76e0ab5f2064d
- **99.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd312407ffa64c6d9b0432134c77e1ff
- **99.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b4dbf2c085354c718d97af380d0e0b7d
- **99.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49199b54164645bc80406005ee32870f
- **99.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1638dcabc4fb42cd914edb1bb35aa0b6
- **99.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51b8feef7e344d23a675d5dd97cc810b
- **99.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 79be97c3de0c452caba8d9ccbf3bbdcd
- **99.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50ec637f1e2d439abfa7290b075f5410
- **99.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 27ce76d2400749c98b820280ba444373
- **99.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0fd034a349a94f3cbe054946f0c83ef9
- **99.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 30f62278f57644ecb37179aef869badf
- **100.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69ad8233e8c9470c9db35d797e6407a7
- **100.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97413f168e164baf8503d387a99bbfa0
- **100.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6fa2f91679d941848289537242144156
- **100.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: be2ea7ac4f3948bba3759ce75eb526df
- **100.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 66e81bbc868f43aab2e27d7affac5e80
- **100.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf5d1449d75c4557a09dd8b572bb4544
- **100.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63fdd88a6f754b5abae1ac93bcc1f359
- **100.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1e1b1743cc5543a2a7dcce129503a46c
- **100.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 230023e772e24027adeec26bf562c4e3
- **100.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5fcced991e244319bd0e42ebdbd82fc5
- **101.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c71906ae336e4ae099ec6ca7c18e29bd
- **101.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 790efd97514343c38524679f39d42255
- **101.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f83e8a1da884acca99e7de3c1a9984d
- **101.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10676436330a44348c7967747fc2f2f2
- **101.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 018d2a4d9f8a4e8a903b4f199c652cfa
- **101.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0673aae9d6d84ddb9f95c41f7733da3f
- **101.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fcfc050bc51640b7895bf6f0730e8c92
- **101.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee384ad39bf845459c5bcffbafe2571a
- **101.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da34df51a27d4a4e84465830ae498a3e
- **101.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e70e1cfb9aa84eef91619b63ec005279
- **102.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91aeeb24bd1b4241a97acf142c2c91e7
- **102.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b8c508da61046048fa990919a2852c2
- **102.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90f1fcea3f0c483486fd0493d2a48fba
- **102.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c56f4e40bacb4ef89eb2b3873b504b92
- **102.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ceefbb00e2da4de7af4e7dff387a8f82
- **102.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7e0abfb5bf6f45e79145a31336a65908
- **102.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95483832b76240598d064a1e08994d4e
- **102.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0e4a54f7eed442f785e89a75acddd1be
- **102.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 981bd0c2d26b449294c64a6476e142d6
- **102.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efe2c847b6294bc5969bd806e05ad18e
- **103.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd5526b130f64c4990ef59d880ef90ea
- **103.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4275ccd87cdc4d358fb5e3c852c0fbf5
- **103.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec39f8b4088747ee9006ec9bbdb8d941
- **103.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71a315d99fc94cb7af0c76cb371f6c2c
- **103.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a419281730714004ad75d25ac59ca486
- **103.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a66e4f51aa4a45dc84c67be3fdada410
- **103.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b01e9304def423d8ded24816477d331
- **103.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9b3f8429bb942c0986e4557c1b81b45
- **103.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d732f7fb9944804a8a910c1a725c950
- **103.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 62dbe69f433c4090988006aebf69ec73
- **104.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f5848070d2544eea294eca0cdb769cf
- **104.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81d9bce3ac1845908ea48d80258dfa11
- **104.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a314c56f17f43358b606aa1a50ebe63
- **104.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1f92c4ae17c24fe3b49c9425e348f26e
- **104.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b477d6a07da548848e6ab18a7503c0fd
- **104.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d75d16d56d644a4ca1dd0992ea726c5e
- **104.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 195e73f3898c4418ae443a1d572cc9bb
- **104.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 316619ec7b1240ab99866de563210452
- **104.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4fcdcb86df2846ca88790a07ff9722f4
- **104.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d766511a7c3455e9aad7e0904285101
- **105.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aceb0b366f8145ada1b74ffbb2e42494
- **105.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3adadf60908d4e0ab3323b0cb236d8e2
- **105.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24eca26091f24d9bb98959073e027d86
- **105.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7babe742d6d4802a6eb8e3c0aa13371
- **105.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7bfe325882c94d5f84839dea38c678c5
- **105.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ffdc8f0724d24a5d8c4fffbd0bce2c63
- **105.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 917a0b9e8b1b48338e1ea0f2f08b062b
- **105.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 74a498ba68a54aa2b5abdcea2469038d
- **105.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2baba0c3b814666a0a67878f1c00caf
- **105.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cea4bdf6b8a04a5bb6d02e1647ce7235
- **106.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c83d3fa778a46969bf2e672b03a8a7c
- **106.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 637d70cfc0394b879f3f67a506f92bc4
- **106.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 044aec12b2664924b47f2608611c5cdc
- **106.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7cdffd43e30547eeafec0091c47cc9bc
- **106.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc374cec6cde43f98fc21e5c47061d9e
- **106.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 040d934199bd4bd19df8c92c231dc27c
- **106.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ecb0e05c13ed4f38b3910081fd07771a
- **106.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: abb93d23004242c4a7733a47168f0833
- **106.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0dadb6e082ab43389afe4773e5b20216
- **106.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db914bb7106847969b9cc25e6f17d2a1
- **107.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7a613435bbd4593b1d8ada7c0a37942
- **107.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e9758dff30d74831816d55901d49a1e8
- **107.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 397f9205048e4a9781b28cc57eeab7bc
- **107.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4c392c2382c423ba9bd942b93ec7509
- **107.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79ec74a4be7948a690eb126e7c5ad667
- **107.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 044cdb9e724644cc84b633c8c686f456
- **107.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6252414b48f147fe9098291b83d71ffa
- **107.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe0c16194686482b98352833ef568af0
- **107.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 83430f8acb104058b125ac4793e3ff9f
- **107.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4e28cc58851243c2a87dfab35a1b5d13
- **108.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83dfc2236ca54efa8d5c62310b6947b3
- **108.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e98897b9dab34819932c2d35e620136e
- **108.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3e974d78aa94bffaa4087e90df9c17c
- **108.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: be91646bd7384b07996ea1ad9d425849
- **108.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce90ea4dcdbf406aa1b0e1e20181aa0d
- **108.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 621a2cc7982548c3bd31ca0ae55cc320
- **108.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 281d3ba16a2f400eba1a1657c9ca808a
- **108.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 17274be37fac408ba973699458615369
- **108.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aaecbc2a0203445faaed5c3271ac46d2
- **108.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46c8bf38dc9b43f9bba060ec2011c2b9
- **109.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb8f068288034dc0a99309ecaa133c83
- **109.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2992d37521d04f00a84a1ed980925ccc
- **109.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd849a0911eb49b8a1c4661bc2438f5b
- **109.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02a73edf2710444287c848328cb79343
- **109.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6e9970b197d43e99ecac61adbfc7e61
- **109.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 796ce74f22cd47aa8a4aae3de9e265c1
- **109.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d835e6e2a76d446e8b65dd6e863a2894
- **109.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1771984890e4b2f9aab09d7b18458ef
- **109.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23c1ca96aca44531928aa9ca91d44fca
- **109.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6eb8c1ae261a4d2fa8c0715ffd79ccd4
- **110.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 854ee36894824baabb0a8c1ac2f6a0db
- **110.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7935fe1996e34f3ea06ab29f9dc87db8
- **110.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 940dbff2bd9c4234ab3ff6f133dc57ab
- **110.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: db45bc7982bb4b5fa27590718b3a1b15
- **110.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22b264c91f7d4c0d9db12b849769a31c
- **110.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 426a2dc262f14c148d2f2719e1eb1031
- **110.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5dbad16254074344bed99921a640a734
- **110.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 233fee7dfbc64222b614c2136b2f2983
- **110.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9fc2045bcc964ef3a394116a7e096539
- **110.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 80bdefcbd321470aaf2fbbd5abc31384
- **111.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c02eb0bd362459b84c15e4e62ffe3ac
- **111.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 418ecfeaf4514f7682e610f2e5d1023d
- **111.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 494043d82a574a91b4dd3094e0bf724d
- **111.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c51bf8e6fe04840adfb720fde2ffc9a
- **111.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90105f16afac472fb2ce24a7d8572459
- **111.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9b5e641967214e03b19c4d08b94ad08a
- **111.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e47ef569557e4e429e37c4c16e4964f4
- **111.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 937be121750e4f89821c42d25450dc71
- **111.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e002568331d84fdfb2df3cf4c0c35f31
- **111.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 087afad15c3d4331a88865f82ebc496a
- **112.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58618f4ea2ab4b3f9f5a499f8287aadd
- **112.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c02e403c41e94f988843e02ca62d3e68
- **112.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8164705f92a5479bb35995946a765301
- **112.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: deb0bdd30b0843f58a04ffb1096b951d
- **112.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c87863f5c1fc4ef594aa37aca46a1471
- **112.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 00fe99c94748435394151815f90d3f6f
- **112.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1d3688f73d34f9385892d75e824a912
- **112.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d3db2724e91c4985b24a5742348e1485
- **112.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94b7cb4a59684625a78b0cc4cdbb4a65
- **112.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23a7d459fab4466eafcb5318126501c3
- **113.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e4044b4211884af6b47f91f895288edf
- **113.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4e27a8e43dc0446ca498a4ce6e941849
- **113.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6559d82f398476cbf74ee85196a803b
- **113.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4828c5bfbecb480ba6231b488dc980e8
- **113.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5420e81a0194d89b49561941c48184a
- **113.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ec1f84de868a48678d1ad404602c8080
- **113.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32f74956e5604340a66f9b54c9d7aa8c
- **113.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a575fd5200a0447cb5aca9dd1e732f52
- **113.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95bcef8d9a974e29879a17513bf7c062
- **113.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 46fdf5e004084f43937ef8b3b9892a65
- **114.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7da141f2df53436db4a846c4771bef0a
- **114.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7addd2f41b6247be960caf11ce7928a1
- **114.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b8ac570815e4d6195510f1b2e11fb79
- **114.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2e6784b5f8994d2b91a9d313b7eb666e
- **114.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e6f1e49b94a494c9602b16773f838df
- **114.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9b370a3714b4c96a04abdc8b3e8ac03
- **114.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92a4ee4410764b00aa15be42f6d5aa3b
- **114.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5eace947ac374e5c98c61805442aec1c
- **114.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d5572efcc9f4d4a930bad78cee89414
- **114.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44c2acdd38b347019423ea2fa37bb9e6
- **115.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60e453bf904845f3b4512c88731a2c83
- **115.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e69e92a693314475b1861cd04f3c5426
- **115.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a96446ef2e3942e0b1d28bae381d29f0
- **115.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe25902040da41b58bc9abbdb068e90e
- **115.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 67b55a475f4349859dcb6cf6047d45fe
- **115.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d26ed99e83f94f3da7b801b2044646b8
- **115.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e1837854979437e80b2d0a5e20fbc16
- **115.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 073e32a1a4f6423384d797e1d2c8753a
- **115.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45bbd0b5252945029daeb45e6399ccf1
- **115.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7835a2a2de0041c8b9d03f87f6ef923b
- **116.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21915a429fa145f28a537caf9bee4c7b
- **116.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 708109dcbb23441a94eb41a71260d8a8
- **116.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee720242d2af42149fa09d87066b2b49
- **116.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d506bf4bb61a40eebfefd285655add9a
- **116.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5cefaecf6e94c0aa6214bf651e56389
- **116.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aac74d49aa534e91a8708518e8a0e9b1
- **116.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c15475d6ffc464ca373fc00a5ab5a5b
- **116.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 98e247f42f3b4d209e329d5b1ad2fdfb
- **116.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 961681259c7748d3865005d12ed7f646
- **116.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94e8bd265c184d4e80f7f3d43343571a
- **117.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f12eb24b4abe40b4b705fb22f599aa20
- **117.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b5065fa5aad04a00830582eb7decaefe
- **117.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eca11b67b1d04e27955b4ee5b1cab952
- **117.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76e0c404d74747e1a818a87e62163b62
- **117.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f00270aee2704b4285df5f70dace0a2c
- **117.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 03e8c232ef9b422db8f60d453d62f3ba
- **117.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f66dbe9ec12487e807893c22711457f
- **117.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d9e19d3f6894b969cc4e626c6d68664
- **117.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a1d3362eb7e49ca82c6171ba9c0673b
- **117.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0d9709e8f36b42a4b1d39fc9dc8a2556
- **118.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cbfe79b983e4e36ae2b3212a19187c7
- **118.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53b1bf76c24e4be0a3814f6a34a0e8d3
- **118.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 58fd5252f2834b62a90f35f0346c6385
- **118.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7f961436b2e6470f89b6179cebd18597
- **118.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba537e49cac7457db6dcdba075fcd4da
- **118.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20ac7129207948b5bbdd01dc4e7cbb4f
- **118.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed69305fc1e745ba929433c7c0e25f46
- **118.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f714ec1313df4449bfb45e6447f61668
- **118.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9bafe87a1564671825cd1d7aa36a082
- **118.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c11fa01cde154501a41bb213ea29a2e8
- **119.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f199960b821a40f683375d8162e3204e
- **119.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: de044433daec4f34957e6ce287bf1d4b
- **119.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cbcd90ffdf4243fcb77c82d764a38706
- **119.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a1e5d6c6f164249ba8aeb796715bf3c
- **119.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f9086e915e540a7a41cf3b9b4fd3efd
- **119.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8e650b478e7346a799c6fb30d8ebff88
- **119.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 482edabd02fd455b88bd7313a72f965f
- **119.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 264fd682a8874af9974551176bf53437
- **119.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d4c98a97d0047f4a3be759a2359fee4
- **119.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9734668404b24bbdb45b7abcddc42d0f
- **120.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c80d8911703d4a288887547d6212b0b1
- **120.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d5ba203df45c47818d887a81ff18ebb1
- **120.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2cfb834928a4d9bb8de21e55a3fc1f7
- **120.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 94d2eaae8dbb47599ac52cdb6f3c7525
- **120.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ebfaf74998f34f5ebd763adc53862fe4
- **120.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6a55bde1c8b407e8e7f9b8218146d1a
- **120.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5db9bf2fe6054a08a22709f56504eb1f
- **120.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 58a2e91854154a6a9e2f322bd5282a1f
- **120.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f55f19669b4642ffa069a0615c9ea1c3
- **120.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9de7580d38e0458cb5200ddd95ae481f
- **121.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29bc031ad10c4c4b9c8bd4fc39b9f87f
- **121.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bc204e6ea32a448e81d08cdefcb7c85c
- **121.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38bc54f7df7d4d59b09af8b8c9a02438
- **121.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84d44650a1cd44a6b7551d4c87b39b02
- **121.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79562d2ebfc84b40a3f67ae0449c145d
- **121.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5accc752b76f4087af97703f4f9a1ea0
- **121.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1f19fdf278b0448aae81eb1991177e33
- **121.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7c65036402a4f0d8997228fe9e15f43
- **121.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4df29f80ccc34c82b0367f2e20031299
- **121.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f3cba919e0404c369ebc213243adcdd2
- **122.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e1926bddef542b6944ce997a68614dc
- **122.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 073e026ebc834a1eab0ccd8cdcade079
- **122.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c36a02b8ed704891aa2bd8dc8bd686b7
- **122.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fcec33901c924e7e8fa9379ba55f2e84
- **122.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70bcbd0eb4bc4a21a79d4fb93672edb1
- **122.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fcf666218966472a9f7877450332a9a9
- **122.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64f15161cc5447fab7b9bc2446468a16
- **122.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6c369a10c8f3480baf6d93ebc4bbdb10
- **122.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e8fbfd8ead2443c916eedae92989841
- **122.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7df534d965ff4dea9599cdf3bdf1351f
- **123.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb565241cac843e6a2ea43e836504514
- **123.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7f8c9c343fce465e927cfa3713d22b83
- **123.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4381faa405d740adbf094d11528a4a6c
- **123.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7a62b8909fb8438280099aa11ad8791e
- **123.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d283831b662e421c9fdbe728eb32a168
- **123.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 61543ff8a07e43708a08b01ed6575d59
- **123.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74268e3a1afc40248c4a8e7f2de0699c
- **123.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 482034a1b8594792be6bcc79ee09f541
- **123.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b2f7459bc2e411d8a4a0ff450286256
- **123.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9e11e87e3efd414d9f304ea0afbcb747
- **124.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55a66ab453cf4e0d836269853d6c5956
- **124.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7ef0e92b11045149a2422cb6672ebe3
- **124.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: feb38bcd784f442c813c19c6d8525f26
- **124.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 350956adfe2047fe9ce490bb7bdf16f1
- **124.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 79dd4fe506d64bb399564942fe110061
- **124.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 317d4ded47d5463fa5e6a3702a5ebbe8
- **124.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f7a8a446b3848cc8c41e8594f10d539
- **124.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bd4c74df8e854ec6a78b8ed9af2aabbb
- **124.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 86ebf5fe2f3e4ce797d7925a4e2f9f62
- **124.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ac2977765394456a01eb5e666e29318
- **125.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 156b03dad14440a4b2d705987609138e
- **125.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9d7fc52738d749d09582bd3ad0d41b66
- **125.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b791c69bf4b5452eb8de145f6bc2acac
- **125.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 96a1e7657dbe4f658c94de0b7ca0b12f
- **125.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 451984e744d1428ba3b4f2b4cd152c4d
- **125.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d1a5fb29a92a43f59b7c276d497893f3
- **125.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55de11744e7a498695ff36ac2e3f9391
- **125.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 823a0f919c09436d9eda47d60a7c5529
- **125.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 15fcb008d19b4f82958cc573437420a8
- **125.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: aaa7f53ab7624100bc43e370a3a412c2
- **126.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0082414d2199444587e412444fa4196d
- **126.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 40a652b37c194d47be3c62dee80fb175
- **126.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7ba51b3bf3341cb80d17b054dba68f1
- **126.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 41a5254d58944ca490da20eda5e2db9f
- **126.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f94608822854d9382cb67ec8c755c94
- **126.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb7dbff6fdcc4eb287ab6a4a75810856
- **126.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d77a5c4f1e104d828c0d287ffdc131de
- **126.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 70545e26ef0d4ea7963eca77b1c87028
- **126.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56b4021eb115403aa3d05eec36b3ea1f
- **126.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce24b61217d94064bf27e40d82304ccc
- **127.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e4eb148e9a542c9bb7e91eba8e19643
- **127.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ab0950bad4404ef4aa2d05701c96cc82
- **127.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fdae34475c14c7e8e631ab1cb110f33
- **127.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33b25f0187f04d49ad69eda5634a280d
- **127.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2085f193e17b466eb0975b28fdcf392a
- **127.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c072cbc7f2ae4b34b6151739ed89168c
- **127.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c314eb0e97c4ffbac34c06b77641ff0
- **127.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a21936fd65154aea9e171b8e6b5d1199
- **127.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef86a712530d47b080dcb15909aa7b37
- **127.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d39e66ac824d43a6a5768c57791093bb
- **128.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e01db0b07b644163ad0e49bc9a189a30
- **128.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2d34c9198264549addd0a2864f257ff
- **128.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e03ffdec46764f20b854883aa595ee9a
- **128.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b307a4e6d2f74c4f91f1cc25efbe61ea
- **128.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 447fde7c0ad34d5898152a11b046b3c8
- **128.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fde15cc1ee754aeba10467f63484dbf7
- **128.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af92b74c679a49fd8c39c57478f30c28
- **128.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 659ed3656b2142ce9c970b5bb07f0cc7
- **128.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b3e9979d7be4d039c4fbcd9fd7b4c1f
- **128.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8df4c33e8a264aee82375100dcd810ba
- **129.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04bd3191c95e4a7ebccab9ff5be8127e
- **129.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c1713723cb1b4cf7bb1ec0ad796bb76d
- **129.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 427a3f35ff494f7b8ba7d0e0ab6076d5
- **129.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d48063468db94bbdbf937cbf148a5351
- **129.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c059fee934f348578a0496f16c28cff5
- **129.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cdcf3855219c41a3ad9e2e0840f30f03
- **129.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 09287ad444e14e17abcb886c2a923f5b
- **129.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b7d7d4562134449fbec54a03e16e8081
- **129.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb8dc3bdec39425aad5fcb4a936d608c
- **129.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 29c062e790924cbfad933928c4d80bd1
- **130.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5933b963f2584c8fb39f88b8e9ad5682
- **130.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e668ef31d4214323928c5af7b2a69b5d
- **130.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca5dc40dd1a6470bb16eea03edcb4576
- **130.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c14153686327400293d4cbd5c3e1925b
- **130.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8e2038bacba4422936e7662a72748dd
- **130.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71a9c47b2a3a4d6bbc4c8a779b6bd3d3
- **130.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd24cad7acff40bc99dfa00c8fa51201
- **130.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 765c628c620343958c0cd1f35296c028
- **130.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d2cb262ad7842e491eb9f47a0ef7e76
- **130.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6e096b64d8e40ed9c2dbf2a9464f155
- **131.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5fc331bd4c5c40c4a2e4b574fbf95557
- **131.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 76e02f29d979432dbbb68110d0238c91
- **131.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 196c6e9f5e2c4fa0bb6db77235c67a73
- **131.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d135f1afa32e453bb17a4a5a61e3feda
- **131.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14f7fefd43294239906a913cfe1e8f9d
- **131.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6b8fcddea05843c7b619a1cd0f0666a0
- **131.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50b33fa2557c4ae3aa5253a7f9dd4b5f
- **131.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 427bf37d433e46eba2b66c1dea5c8c3e
- **131.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97559d15da9f4cabb1259ae1d312318d
- **131.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: edc5f2e78aa1405b870ad7f2a4bfc993
- **132.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ceb6ec45b244ab692e38aba9a8f44b4
- **132.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04d6c99ecbcd429391ce3e90d960bd3a
- **132.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6cfd6008eb4a444a806a3aa3312acc04
- **132.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f20f590292c44fb8aeba4e8d8d9fad27
- **132.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d176278020c4422a9fd10d47a44efb13
- **132.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf252f2536294d45990cd22e290023a9
- **132.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d3d8d9b936e14d2c85d9df720d3169d0
- **132.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e72a745ae9854107a884d8523547cc3a
- **132.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 829e0443479a4607aaa5f437fcb22670
- **132.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eddb101651774da8be9e6c050a44015e
- **133.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd5dba151d21489ba8bfa0f11d0f3ec2
- **133.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c77e60e804b24dc69759cb85b63c7911
- **133.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 336f2ccbde07434a808da61eaf9fa710
- **133.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9a4e3a8b78e4fc3b3d9da7ef7ae31e7
- **133.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d4a2952167e4dd8893d174aacfea344
- **133.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 04230cde95d2478494651e8e97a680ca
- **133.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90d0e173319c4b59999aaaa56b10235c
- **133.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d2a469ef8144334b068eb83a72d3088
- **133.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a12dd7d7f0440ef9c8e4c3d1a76b6f4
- **133.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b5b746ac37aa426e83d55323cdd587a7
- **134.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8817e1ecf08143909ff09e1d1acf82ce
- **134.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c66c1c0676a442e9aecadf43593d074
- **134.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 776cf3cb082040f98a564cbedcbde03e
- **134.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7fe6ef6479cd416dbbdef9f0e723bf99
- **134.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a5f4dc31f314baba50414a6ce3650d5
- **134.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd0fb4a11af7429ea0e7828bf450faea
- **134.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f5f98f13e4a42a5b5b78c457eba73e8
- **134.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 57b2255450464a5da377f191f1806eec
- **134.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db0a528d3ef9400ba9f7c369a23b72dd
- **134.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a19c077c8bfd48e3bf2e5119281634c1
- **135.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32bb76aca14d4aca872feda47a06d4d7
- **135.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f097fcdae1544044aee5722a40abe6c9
- **135.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46e4e20dfe9142758c4534c112be6ec0
- **135.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 262fe51d0cc74e50af66cf115cfd3fa7
- **135.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f506342dadcb4f8f9e8e224b77c6652f
- **135.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f6a1107f0f0d4249a87bc7a41f7ca204
- **135.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75b6ac961cb44ca7b89e331b19697583
- **135.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8464ca0320fb4d9d862485f0aea5d509
- **135.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f4eafd5e0b1495da3946e31953d86da
- **135.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d49120a329e74a2d904c9c462c7f80fe
- **136.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5edde2d46701422f9d95fa0fd98bd68e
- **136.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 280b38d5a7c24a38adb1ddb62e874058
- **136.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ebd58f790e84b2eafe9e265106e6c2d
- **136.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: eab336e365ca4cfe97a323b5b78ad25d
- **136.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c9b55fb7ffa4f3895d8936c0fae0a94
- **136.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a8db3def39b4ffcb290da45ad91f76b
- **136.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11b14baa357541018b68738aaed05816
- **136.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1743b1dfaae147228e88b6ad90ea67dc
- **136.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5deb30ad56f4bd0a4732a3ef5358bab
- **136.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4a32b196fa54fb2b3d0f07f101ba495
- **137.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6cf84bc82b71437d9648853a2840bebf
- **137.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 31639fd7a3064140b5e512ffff312ee8
- **137.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36aa69fcaa65427b8048923e11b26fd7
- **137.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34b6556ec20948259a90af223a1fc348
- **137.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04da11b539bb442f8fe89f7f15b17947
- **137.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a02d707e911d4ac3a95a612ba72d1d61
- **137.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1dd2537546d9405aa1dc6072855325f7
- **137.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e69d10a052d4d3d9484a070f6eec0e8
- **137.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38b6f3ad9b12492ba1b6aca1aaaf7601
- **137.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c5a659766e5b40e59dceeb404e09a81c
- **138.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8565b54ffc38418a947cffeca98e639e
- **138.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b462a4795c6b49008e03775a1cb310de
- **138.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e7eda0489f8406798fb284d8bf971e8
- **138.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5efc9c97d7804cef86b414da6e34f492
- **138.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99049c6588514aa493dfdaee1d334053
- **138.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e10bf4e1618f4d25b397855317849f48
- **138.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3544381a48c47bfb1d4b7a9b1f1bc38
- **138.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b19d7c2f6d674f6a84e033e1ee68f56b
- **138.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2039920699ed43848765ecdda8e6dfa7
- **138.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c55c51669f674c85b1e9517a1acc17f3
- **139.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8fe6694d412d46d0a811cb976c6d3937
- **139.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f05111938b714268b57b7f652186c80c
- **139.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2bc257a128984f37ab9f24cdd046f005
- **139.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c5299dfa41e430b8e14e2dcd025e750
- **139.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 648848dc72014905a9c373e8ca0403df
- **139.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 58966d3b7f484a29a0bb22be65f98c10
- **139.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5460e5e35a2948ea8e8c6c5cc254ea39
- **139.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c90d26c4b6c049c5924f76e8b90332aa
- **139.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 25ea995486bc4125b471cb96ff4b3233
- **139.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cd563243f30a434091a544261906e074
- **140.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52abbaa3e55f4c79a2dd3de686a098c9
- **140.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7a161040d7649e5b1f294cf0acf89e1
- **140.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6daa494af65144c38ef1e1ded70cbf4b
- **140.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 14ad84b1b85f4e259890ce6b30ca3b03
- **140.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec68690d32a644e59ba4d602de056162
- **140.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7571b35760984d278f10913948d70287
- **140.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4806fb30abd4eab82bca126e54719f0
- **140.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c1e55f759ff443ec927c7cbd5cb87f4a
- **140.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 455404b163204e6ebdbc33f6c941102c
- **140.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af6a6bb7d1614a5ca9f15dae67413a48
- **141.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8349dcb7ac944ffaa2c2429c8dd989bb
- **141.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 00cecd0e9d78465e881494618c772117
- **141.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d49744b08ba547cf9fd553a6573a3e80
- **141.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08db07e6c00242dbac9bb9fe2479dca7
- **141.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5e549649d9e426693ccd45afe56e2a7
- **141.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 667bbecb91a4412b8224c07dfde32fee
- **141.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8861d76486564259b2b4b7b8fb9c651a
- **141.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 858003d838624c1e954f8ba83f3fab5e
- **141.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: edd9a4885007486fb01cf9531ff0d7c5
- **141.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fc4827a83e8c4e6fae6452b74e5824cc
- **142.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6708fa5d0b84cf8956b883c7ca902f7
- **142.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2489447dffd24cb9a106c60cf19297db
- **142.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac3586a1883e40e48317235974170f26
- **142.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e81a7d2eb9174749a780cb21937eb8c8
- **142.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fcaf2b73cd2b4a8199605af748f7bd67
- **142.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c97b1bec94d346259d23ad13874cd994
- **142.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d739d46f1b73404faa318b7ff2f7271b
- **142.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1e54550ca910439cbba9ab4e4819c36b
- **142.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01b3aa1992af49819092ff992b8b8e5b
- **142.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fedad09dd5740acbbac1d01225604cf
- **143.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e5eb7e915aa4110b0637f85a13d1bce
- **143.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e4e32c4c8ab94db49b00d8a84199e972
- **143.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 531efe2b1c624bacb67ae9b4e75806c4
- **143.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a7f7703a9c64c17bf81288a83dc5326
- **143.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7f0bf25c38041888ac3cf91fc0a8cac
- **143.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 321cc229dc024b54837d3bd9ae7d4cb6
- **143.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0653f7fd50a24caabb8c4fe1b025e884
- **143.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d02e5db6bfd4ec6a99ba40e4becf527
- **143.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49f401817b204c809021911afc8556b9
- **143.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fe92d29b810d4deb94b52862ecb3a758
- **144.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 028a97edc0a042fc844b34c0eb4eba31
- **144.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e799c865c3942c8874945c32319163a
- **144.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 36deccbbd8024d36be7975d9d6d59127
- **144.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9168974bc2c14b5f82f4255b181e45d8
- **144.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f7b09e8ef334adbb0cc3fc3ca3d754e
- **144.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71e782a94f7c49f0899e31fda4967ead
- **144.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bd5217b90b147dfab582acf811291b4
- **144.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 22644cf2d30b4723a122442bab82d85e
- **144.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f0b4aa79ec34f8795a0e0a35fe30d54
- **144.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 78f1fd0bcd7243a3858f0adb30010317
- **145.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2bb439f326484a558eb30661cf1cf09b
- **145.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1b54d04b2064402e9a743dbb8129424a
- **145.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e838b9500b44dc59c18b4dd38553894
- **145.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 25a2967787b2466fa4e245ae9b024e0b
- **145.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b83e081a377418c8351e3d9a999c4e0
- **145.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: de1db1ec6e124cf98b8beae46b946d24
- **145.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8d33fafee93437aa0d77dd78eaf1dea
- **145.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08593f6c6f38409d9413af1a9446ea30
- **145.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f5fcf9ab06b4794ad2f7863fe2082bc
- **145.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: da7a52d1feba4202a8ac8ba7df4c82ff
- **146.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d464e0e274934d00a4d7f98300d90ede
- **146.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6ab2fc9bed74754a1b490db156734d7
- **146.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4de62e776b194ea3a351ea7f127df0f5
- **146.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c840de1be1cb487bb94234f3a31ea019
- **146.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f7aa132a08949aa8cee7bd364cf47c0
- **146.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 331e1b71051449a2829584736199096c
- **146.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35bd89b6cad1405aa1516e1a8666bd54
- **146.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e3af0e3408b3402187226d21967e5604
- **146.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 395e1684101b4d2cb5b36c4e6f024f2a
- **146.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f5b22a089d94cbd9e613856339dc1c3
- **147.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2e3ad8c53f245d79644936cdef7d95d
- **147.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c91fefd57dfe4e28b9e23763d42e46dc
- **147.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0596e3ad51f413589950be7fea17fba
- **147.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c82f1b8503554b6ba4a0251022aaf178
- **147.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6bed4ab0fde34728b2fdc50ce6527c68
- **147.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4ea4b101c3ce4242b20c17de3ab494e0
- **147.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b486ec7992946a9878944bd530dd033
- **147.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 745b6287b86540f49856b4fbebc1394b
- **147.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0968dc2c696245bda05a7c540e5c8102
- **147.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8c758008d64244aba68a3ab7c7c9d591
- **148.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f069a29eab884679ac86d45e2bda5f4e
- **148.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b79b13d4a994e36a86d52ace70cd26b
- **148.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b691b51082a4ddf9d9b1c37c80ff46e
- **148.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 12482859ad9142c5a5e9c16400cf374b
- **148.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c28b8dfcfa645fe8091f2ae50f41e49
- **148.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8540b998b0f4d18989cccef06a98fb8
- **148.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 441b5b5247794d4bbb22e15e0385d5f9
- **148.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0e1c171ac48d479fbe4fba5dccc45c36
- **148.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04b9d9940ddc4e49b59e6e98cd08fa99
- **148.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 111a2321ea4a4061a92e69ab7627c42c
- **149.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d472d98eea6441f6bd990385fe230e90
- **149.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ddb2da72c1f64bfc86176ec7144cf280
- **149.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 585685e482004895a8f36fe89490ff48
- **149.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f146b00cab94deda50f7a05452f4f24
- **149.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c97a4660386f4fc89b7821b8dd0c9d91
- **149.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 404970171d564c888e3c13f7c48a712d
- **149.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e2f2500a5124cae87293fc1486e36be
- **149.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a289a6125a84f34a449b0027dc39b11
- **149.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e08569b44d9545c1a287fe210088c10c
- **149.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a29291791bea4577b519d1f3c45826c8
- **150.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4be026809b154ec9bf5af358d786ed7f
- **150.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 438443d3865341f1b1c9f1c69a76fbd8
- **150.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 707cd8688ad54cd6baa45f06d81d9fc5
- **150.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: adbf9a9ce21e41fa8855ca0b86d70e09
- **150.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef3c235395064d70a61cf77c5e26c3d4
- **150.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3415b60ba71348b8bd65758430ca8d67
- **150.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6c633b164ee4a44be224aa3f48ed920
- **150.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4cc751b5e11c4df78ae70cdb329b700f
- **150.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4793e888790b4fa7b810899d5c0e6623
- **150.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de7f995fc39344299fbd96e2adbfd86a
- **151.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ecd5d2cb8e174e0b86fc3280c35bcda8
- **151.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d2b4967266a74f8baa151a4781a34281
- **151.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f76f9c4ec1046e0b782218fc318d010
- **151.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30e7a28be2fa448ca413e69be0f2ef69
- **151.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd309e7dfd8e4a4c831d374dcf03b3f6
- **151.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0dfd05e4ea3b4995b4ef4f04a1de1e6c
- **151.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e44457d0dbdb4c8da39ffef1e6e5b6b6
- **151.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30baec01b01d4a8aa236afd17e960bec
- **151.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 077022cb58fd4ae49fb0f6f4546a183b
- **151.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 62ea7f6d31c54fd4846957fe32e18ffe
- **152.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d68397cce4243919224e0725f433f08
- **152.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 921e34b93f13445ab3c588b66c1230ce
- **152.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 013bf3145ead4eddb2e53bbefb46b785
- **152.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8ec6fb8bbcc14bcf8e50445c427f1e32
- **152.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fe7396fcda04e82a415eaf984b5a50c
- **152.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ef196a012ac49cba9d86945203c07c5
- **152.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 642f6868a4974b219b17dbe4544b4292
- **152.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b9f69dd799c4469aaf351d0c52d4efdb
- **152.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17e7aefafb094d848badc9f17a4dcb0b
- **152.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 324d857b478f4af5b0be1a9046161343
- **153.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b80e1a586e6e45b9a9c999ae1360a796
- **153.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0f5f3b09efd0403bae789cfc7e3453e9
- **153.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f53b64544ffb48adb6287c013eb209e1
- **153.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e22421797fa545fb88ab0d2bcdc09c4d
- **153.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d59d795588654ac79d9a94546d9c2f13
- **153.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 423a038d32a841e9af4c4c44c6c3d48e
- **153.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 355699382e83473f9371b37e005d1c01
- **153.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f570075d1e0b4cf1a7f5565b9f5ed911
- **153.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7589fc4ddc764ec38060085e6ad3d940
- **153.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 347e28696c314727a50ad5ffbda60ece
- **154.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0da0061e54904956bba12bea86415d0b
- **154.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1fa58f57bca7422aa281b698b38a20d7
- **154.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6355aee195344fbaacabae90cfea9309
- **154.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: eebc149fd4c44cbe873ab3ebcae72541
- **154.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2f94d6208dc4575bce1173eabab9234
- **154.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be4d00aea6744b6091db8c211a5308a7
- **154.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8346373a10404139bf9f3641f10986ef
- **154.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 98214c55264749fe99d719c0ed5b8364
- **154.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3eca5bf37964530a70c8937a6ef86df
- **154.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8a083f3e7f7477c804d7c4ee184335b
- **155.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08a02ed51910479eb916980aa3fc8290
- **155.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 42358466d16c447aa21369c410002410
- **155.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 947ed2aa382f4bdc8c8b33bdcfec4f55
- **155.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47b4d658c83a4ff3a7736c8e949fe7fa
- **155.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a633c6d6a774b64910e264ca60d63bb
- **155.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1d94491f529b407ba0bc8b4512ad4ec3
- **155.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5690c677e93646acaffbb5cf7d04d253
- **155.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5eac88e7b69401ead5d05137dc5ffd7
- **155.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 123c017c66c2402c84317ca1c20d35f9
- **155.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: af68538ae5b1485a8438f6808529052a
- **156.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d308c909185479aa5f36bc00f64d08a
- **156.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39d9395f9b294ecba29d3ad6396fb202
- **156.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9586f2068f54f09b18b64ea8c1981d7
- **156.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 820dea74d8974b6b8e29c67b553d84d0
- **156.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a31784276fa24768a5fab5f57eb8e7c6
- **156.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc380623509049d3b0c064f2291ca76e
- **156.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02fe5322f7644d6c99f575cb6db2c240
- **156.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1d3d83b2b2a44c39b55396f4feeec420
- **156.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: edab14776fbc4683bcea4d99e607df39
- **156.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f72e21e9b024520a4dafd3a6b38554a
- **157.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16cefffc3d4c4b2eb490c3ba944e3bc1
- **157.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cf748bc79d5d4ca99737e85f926be1a8
- **157.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07fe346ae3f44e25ac89f3daa617b511
- **157.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f462de9be7e8472aa2509c60badf6326
- **157.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5317936850c24dc8b6d10b102b920343
- **157.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0cb99ed54b91438fa71c6d1c2e2f873c
- **157.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 674926b6a68e40deab01516b0ac44c55
- **157.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fac1378e1cd34141862d1a419d4e7fb9
- **157.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f0cd672c9264390944b4de0f8e3ca74
- **157.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0b6c4f53f0534b76871e81f654ecbcef
- **158.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4387d1124164c61b587c646f7cbe761
- **158.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63816a90fffb44bfaa0b4345fbc59049
- **158.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45df6bd1db544fc494c48463e3996869
- **158.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 515e44027e194c9f9851a594a334fa2b
- **158.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0deaa73de4d4941a437907064fa5bfa
- **158.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a5f9da374aa4570a7a82b552742899e
- **158.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d929ecf2da7a4ad3bfe653315a759ec0
- **158.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e3b1a6788b3d44919fb6ae255d257db1
- **158.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3115d71bb12b4c90ae846b65c49ce5c1
- **158.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8195c9ba191f4ea79771efccb03d0452
- **159.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c6059ebf0c447e1ba5760d7d4ae7163
- **159.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a62f5910105c4ffdaf3431d0ac8fabe1
- **159.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec3ff9de3ff8490c9891530b038078f9
- **159.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42f01fbf17c24bfab26333c42f63b642
- **159.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2471bbd1dcdb43768457adc4912a7092
- **159.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5be3c76afcb141f6bf5c3cea2e488e4d
- **159.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c280499cde2c4aa98d25432d176217ff
- **159.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66a6879561a14e3da81cbd7ccdd02751
- **159.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 407ae64965914bf7904244e923fb0adb
- **159.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5f80543f5526418cbb7d4e68b57e758a
- **160.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a68680306aa048beac5550dc8cb608dd
- **160.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8c8813b7e54f483b8c78cd51ae1539f8
- **160.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb31649dddcc425e93719ab8a3a7121a
- **160.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c745f0db50f4b509a1b687a9eedc6c6
- **160.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1df3b3bbfbc48b2851996d4c754079e
- **160.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c0b41d8f28e4325a913f632049aca20
- **160.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ac8956e293e4e449a7393087353f4b7
- **160.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c902cef459ad4efe82798043b1313d8a
- **160.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e503992527f24daaa3f10fe7a47cf7df
- **160.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9188fa883db2415eb24c3bf67a5e1e8b
- **161.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5d6e116ef5f48d9a23f255ab0dace9b
- **161.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ab2d1f3577b845a6b8bf6fdad1756168
- **161.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 760528cdf1624aceba91df3924f0f112
- **161.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 45972a3d595448779484f8f1916377ce
- **161.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2235dc00c1cd476c92a7d3dc8224335a
- **161.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a4d50c33a71e40f1bd1706b71c5c1717
- **161.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5b5221bd878c479ba4142b4f02adad7d
- **161.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81da1115650a4031a641af9257c78cb8
- **161.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b60c18facf25462fa27012cf204a6af5
- **161.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 19da302fbba04197ac131cd5b2793392
- **162.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f17d43026704671aca042df83c02c72
- **162.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e78ccb6cd15422881b4dbf0296fe247
- **162.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6910dc327e604ac1a171c12d20df39ea
- **162.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f6a75de583db455585d01a1c5c0048d7
- **162.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e21c3041c8f14cdf99f416f4154b2d05
- **162.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 930b5b7276c245e58b4837b2bd760e9a
- **162.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b4156ba15c7460a89e34ec52a7f5f96
- **162.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c93442bfefa4ddbb2c5bd17b2213aa2
- **162.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e04485a67ad400eb7d0cf60fd39fea7
- **162.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c59fa76d6514f4bb67bce872b201137
- **163.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f099377eaa864b5aa6d7060ca9c827fe
- **163.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 78e28e5cc1f84738b3c96e0d8bd7eb71
- **163.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c52250a0aef74b2b92a0423444d56ffb
- **163.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bec54a45a5e34880bbfa2750cde77e06
- **163.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 592dba52c1c84770a3d1dceaf6ceb5d6
- **163.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 214eff318e4d44b2b1c6b576faa41c22
- **163.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f987a5943e044dd982ff6f9644fb164
- **163.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3e5f1edebc946e6b4d7fb7e8cab3237
- **163.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f43335bdca445409c37de017377de13
- **163.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b8928b16a94941398e5c1bb046ec5e44
- **164.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 774376c73ae94710b55d0dea6c2a7a67
- **164.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf09397066444ec49ef44fd167d6c9ed
- **164.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ca9de7ccca143ae865211747fc3ecdf
- **164.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 67d8806bf0cc4c0c82d06c8d2680154e
- **164.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9fdd326e09de4e44aeb2ba99c7592e81
- **164.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 949d92642dba4974a915861f6eed46b7
- **164.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c44e263a648540578777c5b489a63284
- **164.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c602cb084c8e42f182cdcd892c191270
- **164.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ceaf8fa3fe684dcaa52bc56b77e7825e
- **164.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ffd228ba3d24b1f91be77357274bfd2
- **165.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9500e9f1f2bd461d845d3a3da1ee02ee
- **165.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c0b7481cdf9a459d87150533c07bec95
- **165.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bdca87195424193bfe66b1cd0ff1118
- **165.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa6d1332708c4d22b1ae9c72358c5769
- **165.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e12ae73b618940df90c33f5841be0893
- **165.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8ec95be58f78494786bdbb31b294c9d3
- **165.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30a1e16833e24f02ba5ca224e0a2b2e6
- **165.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6241823f00e84c91af1415112e71f34a
- **165.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 646f428e05704c358ee75b5b99a596a6
- **165.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 93ebf4be9e8e4aafae22582325aa7d2f
- **166.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc8aad12c30c4295b5e7b18b49b3e73f
- **166.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6f55b77fa6749d5b25bca8447e3fee2
- **166.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16e6fed3bc634c07b9a89379aa94bbab
- **166.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 487bd6e37fc441bdb08a7bc8716fc454
- **166.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3dea4d5bc7744d8e9705d6b24dd8ae64
- **166.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a108757380a4be2ab0fa85e275dbaa2
- **166.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 81c70fab3d4e436c98c17d6e93756f26
- **166.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 098eb0fab619470f9d3c978c611a762c
- **166.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b001f6dd24e6462e9ead99fd5eb7ff49
- **166.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 26de2006fdd0481d856958f1b5d0ee04
- **167.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14f973ffca0448c4a7b960a7326601c2
- **167.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fbf211c4b60843269c700fc3abb2c0cd
- **167.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3bea80f02e814c57b2a7d1d363269baa
- **167.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71531acbe87a432fa67999a35253d1fc
- **167.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 298ccca6f0704465a0eb36af392b11f8
- **167.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b585e8028e514b86854f3d4602678d57
- **167.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 784a5105ecdc4ce18d4de0f206394129
- **167.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8622c77de97141cc8b54cc2e1fa9a724
- **167.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c68e792e8454ad3b56e9c5ac50bb665
- **167.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3cfe52c771f94319b26b0c4044713730
- **168.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 159f9c3b756e442a9bc7bd54386c2811
- **168.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 986365c36179416bb5ed9d127390ebb1
- **168.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a99d1e1aaf9414ebdbcc1f264c60e53
- **168.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 344a37fc66bc4c589ffbae4dc2a27093
- **168.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0066a39e38294d6da679910acceee5da
- **168.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 806d126bf4cf4749adc8b83dd188ef84
- **168.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0763ca486f6e4bd992deffd6a18dd513
- **168.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 564ea0b8c390470b89bf7ab4a9fe6d14
- **168.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db3ed74b10024e348f7bae1afe48cdb3
- **168.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b8c98bda4a445f29c697b3f142725b4
- **169.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 13cbf329e3bd401c9e1993c6e43ac36b
- **169.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2e5e9b2f85514ef0897ec6058be84a64
- **169.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93db96a1e3094949b1bf7d46901520e6
- **169.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 422ae5bad58948acb623547907488128
- **169.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d303c1d3ac149e6b69822c21ce10d19
- **169.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dd4e236eabbc4b50a6b68b61addbeb45
- **169.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f2cdad21a7794c1bba9a946f0aa04fab
- **169.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ef4d716325547308090f86a240cee8d
- **169.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ce86e9e3db84575b7b3131bf2160f30
- **169.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 813e344e36ea4577a31930eee577d0af
- **170.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9da28cd070940039f7c4539a21a3096
- **170.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ce7cd33f3fe478eaceddd5e7ec766f6
- **170.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8fddbd854634d8eb26bfc321b5b37fe
- **170.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c62ad858b5c140a6bb6477735b841917
- **170.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dcff2b5865fd4bb1ab798624d3ee90ee
- **170.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 046a3fca127a4bd19f3565048b8f8df8
- **170.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a89b6e254dd4000968f315609afd300
- **170.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 947cc7b5de9345f6b2d7c3a218d8e9b6
- **170.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a93dd49d4bab410b8a39c08910d9b1af
- **170.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 535846e5deaf4172a0945786cce2a5e9
- **171.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ddc26f253d0844f0b8ea34d76e37c381
- **171.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4341085c01df46f48d3ba16531f8a67f
- **171.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7eadab189f7249d1aee8c3440c868b02
- **171.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5cc2cafb203a47f2a24e78915b844bb0
- **171.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c474e8afe86f4c1e8310e62fa2dbfd8e
- **171.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: aaae8701fe6f4d44af5294d0c8ace10a
- **171.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc985ae1cbc646c3a1a7aa96e0ade622
- **171.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9079f4da019e4babad3a83e17f7619b0
- **171.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8bd0ff0df51d4f7c80e12bd1b4999d37
- **171.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4f62ac586cb14a62b67b9c1d36de0f3f
- **172.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 656dc7e78afb41bf98220eba2631f61c
- **172.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dbe439204c9a435295fa415c5d44969d
- **172.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 201f8befbcf84bc0806842edfb4e6274
- **172.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a82f34d7743d4ee2bd4e6af0b4a0bc9e
- **172.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aff11052dbb2416d9934c062d27da59c
- **172.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f62a89a99aff4e4e995e76d67cf650ac
- **172.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9491121b25a04ee485f724676253b2ad
- **172.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cf2a64117be5429c9e09a4dc883cc1ec
- **172.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8578931b9354ccaa8ed5beb7be32b52
- **172.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2e56eb22c5747119e097c8e00ec327e
- **173.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9366257a94a942488838bbac8cc78e61
- **173.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2748a637dcfb4b09bf33a19face5b5c0
- **173.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f126362634a346da903b45df828692dc
- **173.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1b4c4c97b944d23b1297b95e0e1511f
- **173.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2b59aeccdef24bf1a9939b07e02adae1
- **173.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 10e83f9ad981477fa55e39f171433d35
- **173.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d29fbe4804c1491dbe9acad1ca44ee09
- **173.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2fcd6453cefb43099ea33e5990346483
- **173.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6cf9ce9a8c1a46a392a9e1dc957902f2
- **173.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fefde42affe1474daf73745dd2ac80a5
- **174.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed3163a72fc6478a8fa3c33a1d889b8d
- **174.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d31cda4f61ec437a9d674d051d0a3354
- **174.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc23ad96245a4dcc88451744476f9617
- **174.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b6c5f0c77e1c42a5bbb5e71ef09c0a55
- **174.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6aa107d747344e3fa70d0c52db51ea50
- **174.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02711206ac914db487f3ada2c7bdb661
- **174.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2b3c745b0a53404e8b7df2856b79cd83
- **174.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: aaa1b173cc4d4531b54fd6b327859798
- **174.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a994545b9a4c477590bb71dff2e98d00
- **174.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c8443fdaf2da4668b4fd7b33f01973be
- **175.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96d63a1ad28e4290a6505ec27fc5046b
- **175.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 624850ec044a43e7a0e1ddeeed69cfb7
- **175.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8f7cd855613246c391db189500eddbec
- **175.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 07472adb8df249d5b7980e0571c4d838
- **175.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48028e4bd7d147f6a1423dae3574df2e
- **175.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 82d334e08d2d4b29a0d7e57c71b84d2c
- **175.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c06e30c665224d5a836769a90f443989
- **175.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e12b3cedccd2494dbb3655016df1e8a5
- **175.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f01325ecd624ce7960363427252da11
- **175.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 70cb10e383b94b2dbce22a5dda32e40a
- **176.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 340007d7b71e45a29b64caf0406640bb
- **176.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 22d1e87c86b742d68d75463fe1691f8c
- **176.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d8281691b94d4cae8ed92cf3406c909c
- **176.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b18ef257c6814795a1960a6a938bc4b3
- **176.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 454763d23baf44379d6ddd2d695da545
- **176.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 724d4dc84e904c6a9e41542ba9661f9f
- **176.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df079bda7bd948e4b11129aaa9e3b906
- **176.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 82c66e63f5a9461e96bc1a1fbbdb2545
- **176.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8852e987ee484e73be5bf3d48aa9ef7b
- **176.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ab7203a466c4a63a7c4941d2619708c
- **177.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1721125f19f0449687dbb072034363a7
- **177.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ed810001043e45e88fe7ee3b527b346d
- **177.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef3223719b10427bb518d90aa5b5e9bb
- **177.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4268b22f66f4435991b3f676cc7958e
- **177.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98a32cd3e29749f2bbfc5396436acf94
- **177.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 28ba49d1109840c6a72cc1b1a9c8502b
- **177.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 931b56f98d554e6fbbabd30847f3d3b0
- **177.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5beae67d77c843b9827c7910538723c2
- **177.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 492680227f5548a2b25b9839f1d98e0f
- **177.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d53ddd9f1ce44398b143c86b2789e993
- **178.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3257b9c3decf4637bb7182b13dfaeec5
- **178.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 06305ca2775341d7a06e56eceea307c7
- **178.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fe3ca63c0d8496bbd8c5db2d835af9f
- **178.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4adec4d25ba445b6914fc537e3b25fed
- **178.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: caa17a530b2b4662849618029fcb7e79
- **178.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 178fc7ecfeda40b38406b75b9400fd30
- **178.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c6f49c8daaf4058b0c5585c355b9d22
- **178.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5d4b5c2992c54ed481cc7805431e3344
- **178.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba606ccd18bb4844affd62ce0be221d7
- **178.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e825e87cfe64edca3c5081ae99ada28
- **179.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9202e8baf724dacadbe273e67e56b20
- **179.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 467875fdc35d42b4ac7789d8a2f00967
- **179.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d49879f7228491a921b7dd7ece9e217
- **179.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca6f17584b51404dac84b41f5ae24a52
- **179.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 54b150d5a51e4870b8483ca349007a33
- **179.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 99e9296adf584440aff07f77b1a3ac8c
- **179.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e6ef9ad76ad40f28abe36a0039214c7
- **179.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3a4af35eff6d472993476736cd3bdb64
- **179.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fbf99f976c4a42a09835c31095da83c5
- **179.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 09eef60e6d044061931a7a9f7dca4221
- **180.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1e0e1e48a6f4d27ab93100768d16c4c
- **180.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fba4555342964c79a5bdb6e4eb566edb
- **180.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34843f7f1eaa4aafb257d5f7f594ddff
- **180.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b4d521d3c6904c24b3e19065d07b844e
- **180.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6c523595b654c92b6828cdd68ad4abc
- **180.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2506212df26343e98d9d99e177fa80d1
- **180.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6402e0524eca47f7a44af1e4bd5ccb3f
- **180.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7361864a06c3425fbb1be6c5c8b0b1ec
- **180.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26914d9ae2c2438aada1c56541c87f41
- **180.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7845c22cb85a485385e5b8c0f4f72dae
- **181.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 181fd2dc08e6439788834130f4e97196
- **181.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ba5cfce6c1aa4b3b8ea6d82cb182126c
- **181.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16302450a24846bf9a0e0f8658b2ad36
- **181.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7cbb66681e1241db9156e6955703af9b
- **181.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40048eecc4d34c28aa019611f243c646
- **181.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1b9fa801fb6a4110bccaccaea1ee2a36
- **181.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb663fc04a2c4da4bcf1573a92083207
- **181.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4fdde58f897645109f23269599bd15b9
- **181.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6af9a86434244efa6c66480a79493ef
- **181.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1b9ec7aaf3594e618f422645036ba048
- **182.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb5425b38c0e4d4394840d7c7e168b03
- **182.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb034aa4151548f9913e20247eb80a9c
- **182.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d62e6f534e334e7d890c49582a64b8c5
- **182.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 31073084b8864705b1b7db0308c025b9
- **182.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52cd5bd207e24186994a226b43d7eaa5
- **182.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c113ca06e17f4a208a85b5cb71e6116e
- **182.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 366f028866f642e58f1926e049a71789
- **182.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0b58ffd238e84fc4abc59a28aade08cf
- **182.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c226683be6c145889cb6feac9d38c879
- **182.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8336574e1e884bb195c6e787ad0a5251
- **183.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6795779b8b514483a89bc7c8665013cb
- **183.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f11c776ff9fa42c69a15c648cf5390a8
- **183.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04a981eb31e94bf8a804b784bcee9958
- **183.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf08be3ffab5428da762c2ef0404602f
- **183.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5beaa73cef7e4dbab67892c89649d3fa
- **183.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6ac5799531ab416781244bfe07b95912
- **183.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a046c1fdf864d9084d369e35accf7a1
- **183.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d32e337d78ed49f69e6c4353c40046b5
- **183.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3cb8c50a1d0a4026942d09a3cc176ff8
- **183.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f0f2294684ac4244a8bfafd2f5175f93
- **184.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4fdd2d90c9154b91b444c186d46b8c0e
- **184.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41a26f83beef412493ce6a3fcbfcf710
- **184.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 410c806268514981826a94c969ca1da0
- **184.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: eed9aa7293d94e238f98f471bbe49b30
- **184.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e3648d2f953446c9f6a299517ca6abc
- **184.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a915d5c74384dff97b42d6f16a1db37
- **184.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a32f96456ea043f1941fa1b75b2bbb52
- **184.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3bda6c4eb5b249f5acede4b932c694bc
- **184.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9975972fbd37494080936990e5f63e6c
- **184.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c616cdc0a1e49a684984cb5a0dcd001
- **185.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 81974702adfc4b19b07b88a795be23da
- **185.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c3f478981e4540229ecfecf7c070bf7b
- **185.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee388d75212a4e8880a4bebdcc7c6a71
- **185.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e5c523a043942fd9cf46c45c6d75830
- **185.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b652906475334b89afad58a7f986c217
- **185.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 97f4b998f0f94d958e4683efa06d9267
- **185.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ebf10bf4c0ca4c9a86e4eee3f0bf0839
- **185.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6393f58f289248aca53eae37a98d9b3a
- **185.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3c65d0336a842918124d39367ab7e8d
- **185.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fcd85584fd924fdc8e581ec7c1d05958
- **186.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5de5cf427a84932b627671da07030ca
- **186.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 026cf1e7449c4aa4b52ef571a041a953
- **186.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4fa3ecbd9ab4bfeb6539ed2a938105a
- **186.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 66d6832cca6846b09ce4d7f390d75f16
- **186.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01d478f1c466408a89907116ce87b415
- **186.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8385d112eded481190157a6a531d52b3
- **186.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b9cb4004ad77445f88e8b21b1b912977
- **186.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 94e16e200e434433b5b3318048138f2d
- **186.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e64428d0b8fa45109ec2d57bd337ac97
- **186.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a067052d2cc24b5ebf05e87b414a72cd
- **187.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a5fcaba986d47da8f9ba02e5cf516e8
- **187.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 19072c4835c64b9980fb6a43ca5aaae1
- **187.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25345f63cee243d18e74214992d07270
- **187.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e0012d4d5854ac281e900b8c02b0ab9
- **187.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2ef5f90bb12473e83b5eef3daed0e68
- **187.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 64139fc9b1f447fcaff21e07b7728a58
- **187.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6a08af5325c40a795ca21067e1834f6
- **187.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5652e80b96de4e5db74360f2c30fe678
- **187.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e773a5883f0341abb930f05590f940eb
- **187.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2206a3851d2843c19a8bd1f2ef8cd332
- **188.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 528f8cdd5e634cf1a139c28d45f65255
- **188.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c0ce3935f46452ca016be9803fb8931
- **188.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3783e99fddba4900b474f90aefea33f7
- **188.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dd86b2a2b77b4708af89aa7c14150d20
- **188.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7c26e7558724c74a8ea56dad33daa72
- **188.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f3d5ac15f8d43ef8a26c5b605569c23
- **188.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 53ff03df7b8d499ab38fd644d366fae3
- **188.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 16970b6fefc543c8ac7f3ead64549e93
- **188.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7aa597f2aa1b42bc8f9bbd1ec52c1ae8
- **188.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 00c5839f66494f18942f43ed5f09c1db
- **189.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0e914fc7fcc423a8b8bd14ece2bd9ef
- **189.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2e32d1e2929a49b6adfeacdb4878b282
- **189.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5d868fb424544deace512b3f238837f
- **189.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3578967c94f484585a1aedf2c859d15
- **189.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d0cd89efad34719b99d319bce255601
- **189.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1b192fb27f2e42fea73941b57e100a16
- **189.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff3ee2238fde4dfd9ef90d0ce53ded90
- **189.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d77cc8849fc4ff4927fc760fcc235b9
- **189.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9d5bf08b1de447aa8f70b6cead53469
- **189.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f1169d099ad7456298cce5d56fa29575
- **190.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37af26113cfc4b1fa53f26c2db88807f
- **190.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7cf75831545a4280aba073063c7da980
- **190.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 53c88e0228be49bcb6f34c611cb50bba
- **190.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a34c7e942cda4bf29a1c4b58a9550554
- **190.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 656d1f54f0d0449a88f4a92371a78860
- **190.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 007b5370eb554b2f814e1e722022a850
- **190.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f084a89838044599afdb441c45b3498
- **190.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2c69e02d39bd4f72ba8fc94739e82cea
- **190.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df5b028e817b4ed78411f5567c4dcc1c
- **190.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be0bdab18a0b44ccbcfc0e1f1634256b
- **191.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f517c4e5a8e64fa69c5eb17f1ecffe9f
- **191.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 96232342295d468e9ad40f4e00322849
- **191.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e5cfe9ed3df4f6d9906bcbb4ad068ff
- **191.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c91539f07d64282a627137580e7eb96
- **191.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1a69990047f740f5824d77fb36965160
- **191.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6482d882a8bb4702a86196daae497e93
- **191.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9327ce1050649d3bb72ab7a74303fe8
- **191.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 912f6f86e8cf4e269a70b3b8d23d6fd3
- **191.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 67a8737a32614c79b8ee65bb2b44601e
- **191.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c775160ac9bd45abb593887b990270cb
- **192.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36e17adecb414e54af147247d5b7294b
- **192.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d49f914170246ac9d420dea4e7202b0
- **192.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a226fe25d5a54a0ca5d32696aef5cb66
- **192.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3745c0c2a0494bf4a60ca5f55bff2f05
- **192.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a701841f3ce64abe9dbbcdba69ab4652
- **192.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4f6bbac23c34c339f2b54b04c50af20
- **192.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2fec093bb9d41b080b95797ce88fe72
- **192.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 48220d09e991405381db526d9cfa9863
- **192.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aedff2d17713416cb187ad8fb46aeeb8
- **192.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fcc0f6118354694850bfb1b2622ca35
- **193.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e19e6417568d41079aae2f2d72e9ed04
- **193.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b485b8a83ebb4e879371422861ee5e70
- **193.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74d90969bcc54a678037ea2f8ef5366b
- **193.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 15ed369999c8433ea01a48313c3007dd
- **193.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 737d6490a9594027a6941a060ba811fe
- **193.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 10486c9f4810431e97413c25458029e4
- **193.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02426da8449e4d2a93b200274b50a7ed
- **193.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93d2e3362c784185b356b189d6ebaae7
- **193.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ccddf33acad24657986b381872fbbc39
- **193.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 67582c91536147eebf1abfffe623fd85
- **194.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e5e0452ba514b229d04bca2ad3a96a5
- **194.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b691d2592b2495dad9d3f16155ab974
- **194.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 76e026d6b2c440aab9000dcdad6e4f4b
- **194.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e412131807324424946463a38873dd51
- **194.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e2d2872692146d2bd534ac04a1aeee0
- **194.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa21de7ed2ad41729734482ea91e473c
- **194.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34ec84d153a3440ca0a41a9c004b2ec5
- **194.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f6eb517a710d4db3889b3202665eef40
- **194.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ffd00321082b4784b8472b2aa8a1b725
- **194.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4dd1b997fe344d498670ba8921ae64b0
- **195.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 122b150fde774181a4d00f39635e01f0
- **195.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9d4e44e090194712a9d79a8d299873bf
- **195.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 659af2232e1c40e3bb6098f6e0e84d2f
- **195.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f8fd43689ab42dd9d22049d494c8964
- **195.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b0bb77797f24ae1b7e257a63108b793
- **195.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: dfb3f284e2e7478bb1a6544638ce6cda
- **195.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26a5e585162e4493aafa31ad0d8905ce
- **195.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14c267786ed74f1e93a2f91a0d53f2d2
- **195.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b40c69b84a314f9b99feb71706c80efa
- **195.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3a0857de92ae443d820707e607da9a86
- **196.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14838f14036449dca04ef47ee6ab40df
- **196.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3f056dc58264e048600456a75eafa83
- **196.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70b02366184f4d10911fc6c44c3c5d74
- **196.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 33564838ad6d4d4c8038d134a4efecb2
- **196.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2d767e8fe154d8897c8eb93c6ab3cdf
- **196.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9f2b745e7cc94da8b923c88dc819cce6
- **196.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77cbbc8143974108a351de7b2bedcce1
- **196.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c7296aace9f543cda1ba9847edb61751
- **196.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2fdbe88ff3314b39bee64b3b530f1965
- **196.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bcf0052e78e34fb7a4209e1f4307f83f
- **197.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 013fb629141d498abc8f2eb1bab78174
- **197.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a40732cbe4e94644ba3b0a28500644ec
- **197.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0086e7e282b4093acf1744f68b503c1
- **197.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98f34534330c44249bafaf538e925c5a
- **197.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5153f3e843304834991930d295fcf67f
- **197.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9f47b4cf08ab4f949b7c24fd0b7a5bb3
- **197.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d04b56540f674aed9ad5b85df507437f
- **197.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 152f6487600140a99a40b5c97f66d6b0
- **197.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86933d45e9944afcbb0bcbceb7e1917b
- **197.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1cd67237defd4a83ababf8b5da268fc1
- **198.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b942cdf6fdad48b3b5fd26b23d534201
- **198.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c17dc944b01405ca229e80ca613a026
- **198.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c280e2b798714f4d8f3d59af8c834120
- **198.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 45b262cb62804578ad6595e1cf633346
- **198.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 690329bab4144108abcfba71f54cff2f
- **198.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c77a5b42bb25423aa000ec04f1f0cd9d
- **198.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ab96e89205d44c7995f4c28d781dd16
- **198.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4a567ecac99c451dbca625689561e511
- **198.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ccecb062ed6a45bb9d15a38edad3290b
- **198.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1003d200be794cc3aaa41383061b738f
- **199.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 973d3bfb6c8a4e55af2e4f573875af1c
- **199.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7fdd194739654fca8f695992f77ceb57
- **199.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 848347459cdb4e3bacb663e2c13f35d9
- **199.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cbe2d3db443445cdb71d106e446a5788
- **199.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df7c30306b9e42cc88f14eeceed84756
- **199.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d19f2f3fa7f34546b51b9aef5ff57011
- **199.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ab7e8a057444885a3a85d5bcbe27b61
- **199.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb9c7d11567c4c90961d52d5b58963f7
- **199.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9e7a1a4c3fce4859ad303418f6856ec7
- **199.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3e36a9bdd00944678ad94ed111dd0519
- **200.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ecec515a23240398fab9847589de354
- **200.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3e595e5d57174f369614d0cc8631e8c4
- **200.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a098d26f4464cdc9f423a527c90bd3b
- **200.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a6550c373ae147f2b8fd1a7a703a6921
- **200.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 582b432c75f94e3b81ecb747ccaf76eb
- **200.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5dfff3fa0738454a813f2da1eef412d5
- **200.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8dc371ae424d4ff4abcf4c751de79298
- **200.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3b37f41323ea40baae7ca37b5da831ae
- **200.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 657db8dd90c74f909992a270c9eccc00
- **200.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93b143c74b864d4dbd843dd45802e13d
- **201.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0965cb36544040658edf7918ce81cb7f
- **201.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 636ad5e14f844e4bb8f48181e740a5f7
- **201.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1e5d328916f48ecabab7ae1741ba8d9
- **201.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e82e83a8fcab498aa61485f2fbea1853
- **201.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b42ebe99c354819a3f80afcdb8ecc14
- **201.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 59a4d6b61bed4991b44fb8a910bf963b
- **201.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75c15dfc4b914450a6982be15410e76a
- **201.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9057c5de10f84503aa08d36595314160
- **201.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e37a8a821a940a7a92e91722a0113d8
- **201.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bcdb6bac2a99408792d5780c9448ee5b
- **202.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a859b6d2f94d4bf3a060a0591e965f0b
- **202.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c8de8812e8d487092436e54107f7456
- **202.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0d1dc826b35436fa109893745e8a09e
- **202.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9bd2fa30bd0d44a4ace6e57b754f1f89
- **202.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ba232e1996e472da81af5d76b224fbb
- **202.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1acfea2d5c324aab8e13a86e1c6e31e9
- **202.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 821c68f7ac21457b8ccb32f627dff6e9
- **202.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 53e4de66008b4aa88ae96f7021553c4d
- **202.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3d9bd49b511452d98363f5a399746cd
- **202.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b6c938c3e844407806dc8d2de383a98
- **203.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8291d7520f847ac9c4e70440dd9333f
- **203.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 921a5325cbae4ec59e886074299030e5
- **203.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b160605c20e41e4a6bebd62d6419302
- **203.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f1f232dd9954bd58031df2cf9f11f52
- **203.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4621a5b7b9394ef19478a57ac761309f
- **203.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 47ac53460f494cf5a8c9e1e2de60b57a
- **203.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75aa40361ff8428fadcb473c6328cd7d
- **203.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d634b8cc00d4465b194c769d7d31171
- **203.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cd7d7b5dfd343599d64edfa44064587
- **203.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b9c4fdfd843448f4b3f7936f1bbc17d9
- **204.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a767c1739f640658c289b0b36700961
- **204.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c22cfc80368546fbb54180538cc0094a
- **204.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfb924a42bdc4add9678046ec154c098
- **204.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f249c561fad14e888d9d4832c3124d89
- **204.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2a1641416dd461c9fa354f2d475de0a
- **204.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e1b28388d8c4d46a6465caa1df654d1
- **204.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cde9e92e20b4121bb64b4fc223cf922
- **204.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cfbbf531803a4d72b195ca582ea488aa
- **204.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5030e2ebdd774f1eb3e7f1c88b8279b0
- **204.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 175b7409564f43f1b16c52d32009a342
- **205.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c549637ce7d4977ad0286ee0153ef81
- **205.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 959e25e7cf2b4cf69413710eaca30edc
- **205.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c8d84508f9c42fc9fa494534fae08bd
- **205.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33cfef81040b4250b73052802bea6621
- **205.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75a189e9ef4743a088668a3170022bae
- **205.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7998792bedbc4a96bba9d5bfad9405c4
- **205.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 052f008925c247ecbbaa0d32b05c4ede
- **205.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3dbb6b6ce2b14a04b500fdefd8647cb4
- **205.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e116f9afa9d240808556ed3aa78344a6
- **205.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b1ef5657ac514679a13ad4e708c5f5e3
- **206.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 317d9e05103f41338dc1f9175a4ea091
- **206.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ceee64b7d8b4f4680c075826b9ea479
- **206.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fb1849fc13634b4086ef897b932937d2
- **206.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c5a5809fb6ac4e3b88872e96441c2f2a
- **206.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 047c61798b934f08b613d841778c9de7
- **206.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a11dfc8d52fc48f3b3e314bc93c0414f
- **206.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 25a782342cab4eaf93866699fc365abf
- **206.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 11d985563d3b430d934f559b2cbc355d
- **206.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 917451b4d5be472aa0ff550ee40b5be4
- **206.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 827460a797284f32b5ff21c3ac0e7511
- **207.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61b45704d00b489982d9b00122fd3900
- **207.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8284f0c3250e4a22867fe34ad5319e97
- **207.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9cdf8801e6e421fa8adc8d3242beb14
- **207.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d73c6bdeacd74d74a649dfbcd29882e5
- **207.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe8f7c2224ba47058374c052b391ef60
- **207.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ba3e09f931e046cc8bdecb28d9bee8df
- **207.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8391cebe4564ebcae6ad6597e679d71
- **207.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ddb6b0d39a134c599f501795b6df089e
- **207.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9139c2e00e8c456f9486018f52d78fb2
- **207.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 206335353db34d2d8338741653a3f337
- **208.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b80d81555bdb4920859ffab05c15afb9
- **208.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c4dc9996bc7d478882858d2a2a192ff5
- **208.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22de64d0fd304cfeacbd74f62e241ff8
- **208.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 00b5f0c00c8940b897b015d989e33e31
- **208.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cbb179f5f817476eb70dd23232d3fb68
- **208.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d06b1fe66ae46afb955d4275e6cfb40
- **208.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b487e0c69e0c4192b897ce446cee5d5d
- **208.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5bf009cf661044329b33ce40a379aee4
- **208.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78d8d20b0a5443c2ab237626ccb8bb83
- **208.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fabe095cb4c47c3bac8f403a7d8953d
- **209.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce143f0700a14a30a7a09dc50e8336cc
- **209.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6ca702afb01b4caca8d29f7657e22848
- **209.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01b887815ae147ed8e94c48dbe56b9d6
- **209.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a5d9c30312942bc8ae7c18ec9db07cf
- **209.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8483e0ff6034b93bdf7e8db4493fe43
- **209.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a4554b058d5745359cd2204aa0af81e3
- **209.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9125fb8aa94940058390e1e73376c6ef
- **209.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50a55532d1264603adb8204290b43608
- **209.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7ae3a8560374202854b070f8463c607
- **209.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7cef1911b8bd4cc5b636862f61000476
- **210.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93618c25cf4447339f86a5df59b9ba51
- **210.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e9e991d043e4da1afb1e090a187f40d
- **210.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec199801874f414da52263e3730d398f
- **210.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1ff809d9228342e689f2d70ae165c248
- **210.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4cf35cdd58fa48078554e274981dbcdf
- **210.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ebca6f73ef534b92bbf730b97614cc95
- **210.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82b3a9a9d98049f19b2d57d780873e29
- **210.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3df879f65a8548a4af12949c99640166
- **210.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f29e5ccf85e14fa3a14ea1ee9d4e886a
- **210.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d7dbac549bb4b88be43760339980df8
- **211.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8f07b1d893549cf84078f87c25b69a8
- **211.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d5b7b41393894ca09bc49bc7ab435658
- **211.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be51c8cfbf5b40fabbc193bdb179a91c
- **211.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c92ff593c4f2413e8a70b3d5cfc6c4ed
- **211.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df86a0691ea347c8a99bf7b375b93f3e
- **211.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e34a441db7bd404dbf1f8c49c5a46e93
- **211.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21748279cd20486c943e89531a7915ad
- **211.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d5313bf44cdf4f16a160161802d081f9
- **211.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 13698f43930e4b1b83d7e33e8455548e
- **211.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3510a95f921d4f7eb7711d917f163dac
- **212.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a85eebd99614609840f34b9f64929d7
- **212.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9bde9ab774b641d0a7535b5b6aac8a58
- **212.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec08c3a34f504ee4ade2a2b53443b87c
- **212.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a1b14d4717de49a4b5866bc897f08477
- **212.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de306f841d574da7a3c0d79245bd8ac0
- **212.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0fe58f4e34b24edba8c3d599bc928181
- **212.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93009e1f3d6147b5be43563bda7b1846
- **212.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f1efd7d3bb534e5b9572d55988713c89
- **212.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 962f7b3c12e0496c8dca315c1157e24b
- **212.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f250be0cb75409ca314a9f1d1450b34
- **213.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be3f11e6cf0b4e11a8f08598e9dd9300
- **213.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b2e6dfe538df4301b168c2f2944cef97
- **213.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a6dcba82da4488c9c6f958b326eef57
- **213.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93f565b5f46546f780ba6f949ba49d33
- **213.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c850cb7745c148e2b0974230e05749f1
- **213.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c152ad43e1d14d25a5d8556cf78b6a65
- **213.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a4fa013e4b343ebab64dd9163c112aa
- **213.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5e66672d3554b74b6699d98fe300af1
- **213.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d3d8a92e5ba54527b58749583be89a9d
- **213.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b14ca13cd2204f0b9ec63a342ef901fc
- **214.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1bfcf5409ef14bacb78b5b1a9dc22960
- **214.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82a85206c3564709a7ab8d302a7cdfbb
- **214.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d4c4d1b253de40e39bc1541d2c4b8d32
- **214.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f02d0fd2dfdc4712b211e5acb235e20d
- **214.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e80b7b53d9d24737bfda088a6f4480c5
- **214.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8b4c49bf76104a43a16bffee76170afb
- **214.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29335b136dfd44e2a22166a9b21e2356
- **214.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cd0a4a9e44264b098659b32f2b876506
- **214.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12a72256e85c427da3d4236844b381ad
- **214.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 22ce68b010a04da98ba623a4d587f7eb
- **215.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba60068d9f7a49ec9c0d0896d8548622
- **215.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cdddbca91ae041729602cfe44441fec3
- **215.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4dbfe8d7d583454cb9edcc5f3015e89c
- **215.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d88f7b2b5aff40b8a74ef8db2d64047e
- **215.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a06c548043ae4e73b47b71a4f04c769a
- **215.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2e691b01fe784daeb6bb050a8b6dab9a
- **215.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67d90941508540f6aae9f41667300578
- **215.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9e9cb19bf3f43cb9e5ce1ccdb6a0be1
- **215.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6c7f316bdfa44fb920ea9c4e3192b91
- **215.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 26733f73ad404ad79e6a92e6b66cc4eb
- **216.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 776981d5df764cc58e1a88e4940d3d55
- **216.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd102a29f52f4e7c9fa2e66068a16346
- **216.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0dabe55f968d46eab4fcf98b70c47788
- **216.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f3577d90fade4bf1a5d4c9ed1848e10b
- **216.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8fa32e34f6bc418db068c084f5256025
- **216.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd32c889b3d24722b8a4060fd2a70afc
- **216.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29591660179e4bbdadbac10fff9294a6
- **216.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d2d3213de49a471e99a6b4ade9f76144
- **216.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4cd89a770f704c289f8ff5c3b46dbbdf
- **216.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63bfc0cea2ab4f788df2ab90018b814a
- **217.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfef22b5be054821ba3e94c3d0d9201e
- **217.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d7735d6a2e364a7f9340d287f0fac8f9
- **217.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 247c6c5de70c4dcf8dd1d41cd71c7baf
- **217.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7262106a106f4b3daafd8b22a5e2939d
- **217.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd869db514b44e07bbce1302540ad4e1
- **217.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a6400e0780834c38bac9da0fb26cd781
- **217.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb700c4bf8c6400596a5dc235ed586fb
- **217.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b18d07e2fa714e74befd26b7d1e5957d
- **217.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a89b000878604e638d1531d01591c109
- **217.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bd6ac285f5fe43a3b9455da8fadb9d4c
- **218.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4510d6d6dee941d48c5d4160c69166cc
- **218.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57baf061ffe64df3a4c9508e3d402295
- **218.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bdf177d9c1ed47b98ae00cc9c50d145d
- **218.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 65a47180a6424161b1fea7c10f3fdc3b
- **218.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1122e8e06ce34fbf83a13fd235980d61
- **218.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6daea74715cd4cee9471b20b4b75f2de
- **218.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aa31e09c6e824ab2bfcd60e9c182901b
- **218.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1fb6960c3c2f4fac83a92fa9a765c8c0
- **218.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d42100f66384484488f3c035880ecb3b
- **218.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 946f3250791a4a5487af71063b76d010
- **219.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6bca6b66934f4b9c803ba31bb927cf7a
- **219.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4a76125e36c94b9f81394f2d2b4259f8
- **219.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88555e73c5b04c229099203db99ecd3d
- **219.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d73e533a304447dbbdb98701f71439c6
- **219.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 276b47ad5af04a38acf85320dbee87cd
- **219.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d397d792a7df445d859c4ad5f8511056
- **219.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d813f55e3aa64299af6991494e02b2f4
- **219.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5d4a28734df4f31ad61bf3fdb5d6f83
- **219.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0688d4d566004611947b318e96d5614f
- **219.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 40a0cd4092be4be0b6a7d61e11cb085a
- **220.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce06940502174859a4b3dccb146cc149
- **220.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b08de52ceb5b4ec78de702efc2a072b2
- **220.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d3e6801b2a394bddb5b9e7e4f2100ad5
- **220.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e725bdec5b084f3eaf3e2d7fba8523a4
- **220.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6d1c0a294d84cfb99519dba73376acf
- **220.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 430b8d261ece48bbaecd0fd1233487a0
- **220.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a29d247c03df4e069aa02c19be7cd2f5
- **220.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7a7b28c7bed7494baa103210cd22e63a
- **220.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c98801588b4483ebfc13c501e896d54
- **220.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bec61214db4d44b0bffae51c0f8be5d0
- **221.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2c28173f0fb4eb99ddc9ae99b3332df
- **221.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 00eb0de84fec495eb1d8f32f59854e87
- **221.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d94fadf5a2940568c0940f1765c8a70
- **221.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 242cd4bb3d0844ef8ddecfd47bff23c2
- **221.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a6a40d8a5bf4c5983c53ce219cb7e92
- **221.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b908f574613148619a0115fac87980b9
- **221.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f860f158d177419eb3e01ded710a241d
- **221.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e8da14885994065b7a33e1c99e8374a
- **221.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1f9601bc7974d76b6ec3b15a31e4e8f
- **221.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bcdfded1d36e4561961f15c51ac30813
- **222.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 558e886a4f40482caf5c63eae92dd088
- **222.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2bccee5067c04c7eb0517ada0a1e31df
- **222.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6242f0ed30b472d889236c81c1dd53b
- **222.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 23e6927c37f7452bb23dd70ba76d70f2
- **222.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 61a652503c5e480299f59fe0c27092a8
- **222.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 710a25372cce4b5bab3d9f58d7d0d3d8
- **222.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47c1d032d1664c389f4f5f98e25bd7d0
- **222.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a54c5179eb1f47bbb53e532edd5728d6
- **222.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a326dc7382624022ac6438f07f4630ae
- **222.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72e8ec7c1b534020a674ae50de4accfe
- **223.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dec4fdcf09bc487cbde6a2b9b69fd39f
- **223.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 139a6efedeac4dc1ab33fd8e980c8f21
- **223.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb8f8b0ea35149b8b431db046883e4a5
- **223.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e4e87272e254212822b01cffefb6996
- **223.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd157573e8be4737a20b0b54db9ac162
- **223.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c8ee6e12501a46ae8e7c93667d9b1b2b
- **223.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a550e50bdfab43c1b73dbe1b78a67a3b
- **223.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aee609d39ef449e49c4ec5881d221cb9
- **223.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ebe217ceca944185b754bdd057703b41
- **223.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e43deaf6b72849a89d21cb7bb0a5e0bc
- **224.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d775241c954492c9d2b3864b70abf9e
- **224.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03bd28037e58458facb02bd4dfe52ca0
- **224.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 852e075048264f20ac20e81a1907e2d1
- **224.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7730ba9ceb2d4051b7aea04897a2b3da
- **224.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cac88d181a44ac7987c1a669fe331aa
- **224.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67f5615069024d87baf42ce9ee29d9e0
- **224.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 476e936f0b1b4dbb9a6884f746d10a45
- **224.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b382eb4be0cb48cbac07402e35e73489
- **224.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4defe089bc4434592f48249a5e42d6e
- **224.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a6c40b924c147ed8b40932bc8834994
- **225.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63eb6e3b49f64766b0d9c6e3c9c28287
- **225.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: da809cec5cd843b7ad18bdf1845bd58e
- **225.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a58b54ef1fe4f8592c9c16c2b50c5f8
- **225.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2edd35844fa945979dcd29c12df96300
- **225.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b101f8440bb45ab9a4a1bbf7a8cec90
- **225.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 676c70c38eb34da48887f918e8ed720f
- **225.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a871a82e9f4944f989c82a7d7884346c
- **225.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 73322e62475b4c208c9fa6935c43cadf
- **225.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87ebdf62c1c6468596f0d5e75b72299b
- **225.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9ece38d7a545430188c2f2a6e6450f31
- **226.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: efe47c8737de459a864d93a35b4bbebf
- **226.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fac5112dc6cf4583a30c48711ce6422d
- **226.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3429a283395c4fbd84355d733786c3f6
- **226.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e81f210beac74c999d0365651f5176a8
- **226.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38f36648664c47eaaf83d5f0212e726a
- **226.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2dbdaa5bcbe141808c7635254eaade51
- **226.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8d4df91ca1c4beebfb509451ec7bc06
- **226.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 080f1bb4b80740f1afe586d5eeb7bbab
- **226.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d0830fa2ac94fd3896b6df1722db2fb
- **226.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c34764acfde645848e5368c2c419f686
- **227.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e7c56f51b68b4622bd2ba42d6c316a6b
- **227.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bb853f839bd44d59afa9054a0586edb7
- **227.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f18589f501a14475b89ac5601bf8c4a2
- **227.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 533652d675924671b57bac25802e5868
- **227.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3fdaa2946d4d414fb9ca66c06e9610c9
- **227.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8264d3e003c54c36970a6bb40e599153
- **227.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 747958ed308e4822bf80e86d94b4eefc
- **227.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 667f07cdca8e410b814e90c44529d524
- **227.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9db8b99f85f4503803e869a51899bfc
- **227.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fa9ac6755f3f4b8a8341eff8f0efbb69
- **228.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2145f5d6f3044c4dbd366366179771df
- **228.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09e74d00e6b2492fbf12a6d62f5c9bea
- **228.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e632990e8c64cf3a26cc54b1ad43500
- **228.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c74c6b2770a447c08ebdbf8672ffe731
- **228.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf193cd2d22a4d8a86dad4178ed71bfb
- **228.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98cd75f37cab4746bab94b9c74b2c0bb
- **228.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65640056707246bbbe6fb550d21ed596
- **228.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6f68d5b781c641abbbeeaad8e6306b2a
- **228.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb6bdc38c9ae4b62aafccb784be738a2
- **228.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98d6aa88c147483bbdb7c43b55f78184
- **229.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 20d5b1a1eb9e48c4a90ff197ff9d153c
- **229.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 43256ad699d94453985464162436789f
- **229.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5b3f28af4e5b4ef583b2df70e6f19b2a
- **229.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fdda14152a04546bd9154bf494670ce
- **229.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0532f13b5f5c439cb82f3fb7b2ba684f
- **229.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bdb0e849a1254db78dc997afaf88cbca
- **229.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d4fd88b86ff409f9e400b81f15659ce
- **229.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: caf013493aed400f82dae6cc59c22995
- **229.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26854854519246dd9d70519ce4efa9f8
- **229.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 668c3935541d40999a96a86219972959
- **230.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1c1583db2f6424dabed6fda4c814ef9
- **230.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64c783da32ac41d2b3d9da6b9b936520
- **230.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f5c0885ac624746a1a3288e2fcac22d
- **230.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e900750542df4e3890d5eb61bee7794d
- **230.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1f9a7c23d70048078b5ce0ebe2728683
- **230.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef6cc0772aae48619c741ddce6d2c01c
- **230.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eb41ef97386047639553a57dfa633d2f
- **230.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 67957f054f514f2391ee7e1486ccf67b
- **230.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35b8eda476fb4ec79bc56575bc866887
- **230.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60e3c79dffe94a84a4202c7770c0e651
- **231.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de374c2e9bdf4f989e2830feb867cc57
- **231.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ba19d01d1f494c0db66fb34546e64c45
- **231.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b8e6de0fd0c4680a7930833f235040e
- **231.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0c0adec937d4ac385adea735acac4c5
- **231.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd1ebe65584f42bf9d304f12538f5d09
- **231.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b7b21c0045204014b1736e21ad53eb7a
- **231.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e30c3a12cbd4ac980c200eadd4ccfd1
- **231.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98c35dec033049a0af4809e0baf05bcd
- **231.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7990b54085f147d1a1b54263536b6495
- **231.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ccbf6423a67941be900a3ec80a0841eb
- **232.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f07522183ff24cb7a83223a35cde2ea8
- **232.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2cefd5a939db4555af63f9ce86db248c
- **232.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fd8357c444c496e8aa4552ef6447a9e
- **232.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4ca832f503bc49238517563768e585bc
- **232.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ad924168264e499284c445f48fe0557b
- **232.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a96ea3b7aaa4005a5e73143a82a98c0
- **232.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9be2dee5d5b6444cb7dee3ff438767bf
- **232.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b1bfd90c527b4f4c986b5a029a8c427c
- **232.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9531619c312f465a80043d7718413301
- **232.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7037f2f52f6e45dda5e265536f0184ab
- **233.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 433dcfbc04ee4f1699edcd2b545bf2bc
- **233.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 80638eae3a894595a818b9917f0b53d8
- **233.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 274567ba17f04ee5a667f8ef7c7432db
- **233.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a9f1b50b79a444c8975804bbeb63c51
- **233.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5dc1244e57ff43a7ba8bebbd2175cb40
- **233.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c11ced5ad5c346cb8be45a3f9beae4c2
- **233.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ec29722c8ef42dea14290a42f57e4d7
- **233.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f4c306466a543b198c1660f2ad0b79e
- **233.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 55ee35a2528d4e579a529a23015660b1
- **233.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 26bb6ad56b8b4bc6991f6d4b1497e5b9
- **234.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d593fe95d324a12977ce1b247a1fcef
- **234.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f13d6a3793a40d880bcc16a248f9cb7
- **234.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1542bedbe0ca4694aa7891e332f6a065
- **234.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 397f574d2d73484b8d9ba609dc5cec1d
- **234.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02fe4369f99a4c4aacb82569a080de37
- **234.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d50d06446b524867acc839457a12ef0b
- **234.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: baaa7f51225d47f4be14ef2c8a5e799d
- **234.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4b7fe53a65b8446b8ed0f55182b15da3
- **234.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b6030663d734c198ea47f06c3bed459
- **234.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2aec3ea721374aaabac61d0cb9240871
- **235.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8263bf463f6a49ad926b61f9e2d6e74d
- **235.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9b5529868d6042d4958a7ed60006b224
- **235.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03121b66834f4fd39e622a4376ec142d
- **235.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0de1a617696439bb6181c99c28d8da1
- **235.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30539b292d1e42daadc47091ad224125
- **235.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f263f282fce84d2db54e5e7a566e7491
- **235.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d186299f9e3f4fbba83db96d46ad378e
- **235.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 608f140aa71c48c5b4de8ab416808f81
- **235.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ddc7a15d4855404a8e318319600ec96f
- **235.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 303796a411984eba8b3ce92a4d83dc9e
- **236.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f57f409657143e2b64c510f125e9434
- **236.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 255bdee0b0a54087878ab83732d60434
- **236.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35d118e8fcde484cb9006b4ca4b866ab
- **236.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6b659183e9ba4c248e10b311239ca441
- **236.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9e81e00d0f049a9bbe2e78e307289cd
- **236.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 70c5ada2b7174b409dfa90ea977f7675
- **236.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb8efd43bc534be6909e0e376d4b7666
- **236.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: df89b8da66f34f4eb10d5f2025fd22ef
- **236.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d249d3fe9bb24579a454c847b63d468c
- **236.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46b304543ba3494ca5522399b47dbb9b
- **237.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d1bd0bfba8141f29a7cd564bd9d95ab
- **237.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0ff5ae3532924e939b67176302e77b34
- **237.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b390c122cbba45619e58ad0e12e93e37
- **237.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8d196751d20491a80c4d1f32551da49
- **237.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d987a6efc20c478ca8b403a04e7ed555
- **237.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5fcc94c2e5f74da9b2ca1faff127eec2
- **237.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37994e1d3c7145bcace2d9f096e0678a
- **237.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ee7d4a0e62d5498f929537acffea7f55
- **237.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b084665fdc64cc5b20d030cb840241a
- **237.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3ce4c59b5980461787a6fcf7a28b0fe1
- **238.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1b569858f0741f3b4dd1bd7d95a3126
- **238.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6cd56212006a458a82342fe8d478e484
- **238.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 632dfe7765bd4196adba31301881773b
- **238.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6d055bdfc62946bd9507e86e0150c350
- **238.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1574dc681ef46eb86c84191510e0131
- **238.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6be8c43347d54467804a2791882ab6f9
- **238.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b36d3e5726df48c28fc321d6dd6aaa56
- **238.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bdbccbfb29ee42aeb322b6d7261cd717
- **238.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 969e458f11c742089d294ac27c86bd57
- **238.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cd772afde294f46a6d4e9b2b3a01e72
- **239.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 131a39b196a14239ad897986bc96490f
- **239.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 87a45149887044eba8bd50890fd6f94f
- **239.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8868b08cc0494cfe87d75805391522d9
- **239.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b54c2e3c0ea04ddfa2ad1d30e73b1caf
- **239.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d970dfc808d4b8397af2dd42da391fb
- **239.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2fc13350a9e149b383b80959e2069a3e
- **239.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 611823faf0e0496da51e1b98d2601a6f
- **239.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 627829c52e7b421c8cb827492fefd4e3
- **239.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 419fcc0027734742beaffc2dff729d89
- **239.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 30b632a91ff44e92a8451490bfb60af7
- **240.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 678a59c933ff423995d18cc497e03cea
- **240.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 01b7451c402d4bc7b52c2561a70eac23
- **240.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac3c939573da4a5888e9ec2cc714ed9c
- **240.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bd29f8579f294643ba927deec87eb09f
- **240.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 906abdb3e9cf45d8941fe202d8487b28
- **240.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90fde44bf7ac43b1bb501a55983e6be4
- **240.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d3fcd75c36e04700adadc5893e5394cf
- **240.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 90097b417142413c8b9787a6183cce12
- **240.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 375e2b654ad64786beea081c2a5c1e0f
- **240.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a65bd352f1c4456972b89969d95eadf
- **241.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e865d2952b154280908cb8b2b7da5f39
- **241.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3e38c1596166450581f3cea3654ab5af
- **241.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 882b8310c70e42c5a149a74bc7056103
- **241.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50783dc6b2c24243b8704896a392104a
- **241.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d4005686a314e2da278f92c45ae5a47
- **241.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: eef5090ba010440890eef4f6cc1e1d12
- **241.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 466b5d16d83c47f08b6bd30f262e65bd
- **241.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0950293ec4ed4283adec3860c74d1c64
- **241.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf27cd3fe9474d028595ede8126fe46d
- **241.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 41f8eccd37c046729f517a02ab84794e
- **242.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1a865e205e046e6854b5e41bc9a48bd
- **242.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f43ea84685d54397a99ae305c72c0bf6
- **242.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a6f1d6330094e38b432766d8e179418
- **242.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6e3058acfdec4bc9b41f974d8b77d55b
- **242.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2ed2a446ab840559d73b2250796e70d
- **242.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c852962a7905481c9867c96b48e4ba06
- **242.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d1809b594d14c6388bc3b09b454b506
- **242.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d5252ae55fa64b8798a845c1049dac02
- **242.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a7b99922cde642ecaea42a8e093c0585
- **242.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 29806152fdf643fcbf3072717c7de939
- **243.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5cd4edff78684d0996f1d1751b9db44d
- **243.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8c8db21a58df496dbe174f26328fb51b
- **243.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 174f5b27b90a4dd39b98c4806ff8fa40
- **243.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d20c1b03602c4dd09134220b0af44b9c
- **243.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6dec7c3cc2334316a6359cd5c9ed5136
- **243.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b3fb48f069b7415bbf7e00ca20c00e47
- **243.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ce257e3eb2445ed9267c5cc8e1951ba
- **243.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c19380174aa84595b5b24520f438f541
- **243.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f34114bf9a444efb8b3e2c47fcb79bda
- **243.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fb1c20d2d4e645c28ab84458c40ea3be
- **244.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a32e7c5a274a441ab4e4a6546645a8e1
- **244.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 528ce642348d42519463eadc53cab848
- **244.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6ea738214454420817e0a7b528d96b9
- **244.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 419188d4bb7248949fd53d85327b82f9
- **244.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99e09a9b3f6d40409119ebce75ba3008
- **244.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 556bb81b7c49431788b66e2d4c2d1626
- **244.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 05cfd30c160a4c899d3c493608d46dfe
- **244.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f34033cc6efb432d8f1a11f9bd76f2cd
- **244.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4bfaa741e44a434493dcd0726d456555
- **244.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 619b845241684cabb2614b8cbaf26ce1
- **245.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fd116c0818941df87956e34c35df07c
- **245.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4d673bac1d8f4ea994cf921397b452c6
- **245.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ef267a2715f4d13b8ce6cdd7c4139a1
- **245.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa49401f05a54f47b90a14ebff68a3da
- **245.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 831535540a844ca09b84e81316214bcc
- **245.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cf3db185c4154b6794224cb220ef205d
- **245.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 127e03c07cba477e9787f0e1d2a294f9
- **245.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fce2115073f948a493f6b5114e7795f6
- **245.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d56ab6e8314b42d4ab775e396786d4e1
- **245.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d2faf98985fd47ef9af4080053063382
- **246.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3fa4c3ea807b4875b74a00d2c0a80da8
- **246.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ecc7b83316bd43379fadde84acb1a354
- **246.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04f12ac4460d4f17a503176d455466f6
- **246.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2071708a6ebe4ee2bdeb32c10f1fc64c
- **246.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4732137ea9574ac0b21900dc256c6be4
- **246.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6c928bced5840d6afa2aab36bbcea68
- **246.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6018a2c16dca4763946f576a2f2a17ef
- **246.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f49527b847714dbda44475dc823c4f61
- **246.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb2350e81e2e44d3aae17a74fb350e96
- **246.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: faa5a4628fa14fcba6de83695112702b
- **247.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e87aac3735d4480481e860cd2fd67fc7
- **247.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 882e1f2877464a229d75ceb4b128f5c4
- **247.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8901e2bcd7b4827af6139226e4e7720
- **247.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6293fa2751114918972289012f0c7539
- **247.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a971eb232e18405f8d02e8487d516926
- **247.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a400e63ad14b44fca0b14a48e2ccdbec
- **247.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1b7f9243a004dc79a5e5a81dc87e100
- **247.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92e24c1bf63740d38fdc8edc66f14f89
- **247.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1de19d6f56354776aa7583d594c6b2ca
- **247.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: deeb3a42580942a98ab4ceb94a0b1644
- **248.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d24445f97c1423097c1081ffb0532e6
- **248.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d98f8cd25744c30ac4b485b4d78c576
- **248.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 76e528351fcd4c6cb7d031cbbd0b1cc9
- **248.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b2fcff198f8c46fc8e435438c0d63fb1
- **248.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7281153ed0cd4cc9b60edb97ec698397
- **248.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c14af21a80574b9898971a835db4a184
- **248.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 541ba538b02c4fbfb63be8e3523f135d
- **248.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f2287366ee704341a654a6c2192788ed
- **248.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e85fdc3580e740a89f2c10995f72a08b
- **248.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 427fc75288284155bb27aaeb023ae5b8
- **249.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9eec8501db804020b9b8d789aee91d74
- **249.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6ca3a14cdb2e4d3083aeeb279a388545
- **249.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b9b9148feb04fb3b6934084e6f7dbde
- **249.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6e9c6aa7d0942a1a2a71a84bd42e251
- **249.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7888ff728bc47a88fa848df2d396787
- **249.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 710e2efb3cb3402b905b260161f8e727
- **249.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ff7d55a43e349a6a09d925c6def1115
- **249.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5822ad3396f143968a379c0c61f95788
- **249.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e17381b53805474c9cfc24516167fcac
- **249.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3da041e3d36b485d9cd0e1b27f4a3fde
- **250.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5e9c0f852e346198a2df525bcb9c0f7
- **250.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7384ebe8aebf4f209268fd6cc5c20c55
- **250.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 68696c3e86a446a1aa6136772aa2743d
- **250.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6d0f5952c6f34e79997c93d5dfa1c2d7
- **250.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b1d2c6fa1daf4d54bdb99229fbdb78ad
- **250.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6fa9e75bcefc429cb35a75bd81e18a3e
- **250.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08d0fcfaa4d048f78b90ab55fbe0906f
- **250.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8b91be5625cb4e37923729fdb391f99b
- **250.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0dfb3040035e46829ebf8bcb0043cb93
- **250.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31d670fded5e440fbdc41564b63f3c73
- **251.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09514acb057844c79c410d357a84f6d9
- **251.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d521f696a8cd4ae893db68144034d65e
- **251.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c92186e05282447289f55f1503f71e38
- **251.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 19bcf2d9da644b5a9b4e5d73b4ab2836
- **251.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 231e50b293624d7ab915d6af04518bcd
- **251.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 415b58e9d9da4ab29b74881efed41ca9
- **251.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10ac0a7b39ba442387d87eaf0b2354bc
- **251.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ea734a595234bbb803995b7c590d0e3
- **251.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e624b9257267428b85e6ef4d1398937e
- **251.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 19dbff9e7969463c8c2a7ab3c8677fa4
- **252.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62a74f9a9e0348aaa253bbd90f03ced8
- **252.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c26da7f4ff81405ba44a5f2aa2d63d79
- **252.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4a2679d4a11438e87714da33e6acc87
- **252.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ab65652fec454fd6876ea1beba0627ad
- **252.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50ea49cd5b8d4cb78c56abc7e03aaf32
- **252.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 978110064fa94dd4be4bc2c340406dd5
- **252.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5301080c8c0c4cddbcfc66d8d68dbeb6
- **252.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5052; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b6a3fadf8e094e269f8c4b582183b6c6
- **252.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18de2499061840228ba975b841fae27b
- **252.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21046da573284e36a532c56b54ce4eea
- **253.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33c9898f48184cf78849aed6f948db16
- **253.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0d0f49b09e4e44669a676068adc9779d
- **253.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 434aa203483d4ee987a598c9affa327e
- **253.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0eea68e5851e4760bd6017b916b348e2
- **253.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 68661ccf52ed4c0e9d936f7ade6cb9a3
- **253.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5068; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f283efc7ee11438982578cc1c70824f8
- **253.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3407ccf95e6343b98643f0d19346842e
- **253.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dd464c8cb2bc4f588146d007ec33f0a6
- **253.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af770007e8754dac9be7dbf06488ae1f
- **253.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5076; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5c11bb97d6744c04a62f7fe737dd0f98
- **254.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0469a5b7e2bd4e7ab33fa175fcd1095e
- **254.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4091f6321f2049d7971d2744c1465321
- **254.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1728e3646104a7fa50fcbccb1ebe142
- **254.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4fee7a387fd844aca1de10477edbcfa0
- **254.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc789367ed724b58800f64783b9966ed
- **254.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b0dc0854b28646e39cac3705648df831
- **254.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77f8ec9b9b964ef1a65ec27564a82b4c
- **254.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 480f29d537b94ff2bb381966349590e2
- **254.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94b8f625d6a646b8a9301abd0e738a2f
- **254.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 89727c26b85c4b9eb779d2d015b82304
- **255.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a982de940c7742d7b1b200ad0888f9cf
- **255.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8e484e5ddbcc4ca8942bde51944943a1
- **255.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e46f2396fc924b4e9247c0ff14d505c3
- **255.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 07f9ab92afa44d31ab2f27074ee3a567
- **255.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 447db6fa2401458499aeafbac1faf0cc
- **255.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a11cf3d69c2946cea3984b6afac4357f
- **255.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eaaeaac2a9c9497f8f43b29c95d4c287
- **255.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2226a97b58a74daa8fb050cc12e883cc
- **255.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff0c15329c36445ca849a74e871fb406
- **255.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: af792cb8ba8d43a8b87803e5de4c3c61
- **256.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 695b8ca0887d4b4b9f870d48a6b735a4
- **256.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a032a701a1d44d9ab0e13da941099666
- **256.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9fcc438e9e314141bebc99697b5e5735
- **256.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f3ec6e601de64fc2a4b22a6cf9e506e9
- **256.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69c43f60b7a544d08285b592036dc24f
- **256.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05001f6dc5dc4980aa35a1e3f6195a41
- **256.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86c2b7d89d4e409c903057d67e130ead
- **256.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5132; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2ad2a1f710d143b0a79eacc9d05c461e
- **256.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0007b3c1247542d287efebeb15619815
- **256.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b66685f72c754b7581391445520f3a8b
- **257.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d7c6c4ac03e4aea96700138a2eb6ce8
- **257.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6099ff89f4754cb49d3ef612f8fb29b0
- **257.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76f4cd0a9e11410b986a185d4556a3a0
- **257.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a402afd7975429fbe330ae3262af2e9
- **257.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 808ba421cd8b44369cf53bd91879459c
- **257.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5148; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7774f6af4d554075b48cbffd9dc5df61
- **257.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e71383f1b7be452ab2cea6e8cf933399
- **257.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9cd0fb90c07344afb23da5d46dfe8b06
- **257.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a67fa64a2575447d9f56e558b8d3be38
- **257.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b5974ca687b049a39425fb3b3c39bb48
- **258.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c9d1f91ad2d49c497797dedae27320a
- **258.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 524350cc8bb2498dbe74edcd1d184f03
- **258.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2faee875e8044437982027166af0e705
- **258.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5164; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fbac544238cc4aa289aab3ee7f005bd3
- **258.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ced64c9b2bb74ab28a36513b0c353cc8
- **258.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 527e8b3cd6524e71ad53799e97586a45
- **258.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1718bcbbe3344926a1c7fab2af0325f3
- **258.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6b20bf2a7b8340539b85a7921cc3c5fe
- **258.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5489f0d6714f491592cd9df0c3dba630
- **258.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34ad0dc2ad3f4ec589397c5acbba9f06
- **259.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a79b7d7616ab43b096228e27995c068a
- **259.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5382d7ae6bc74320b77f1b320796cdf2
- **259.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c53a4e939640481c90130c395ca0482c
- **259.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5184; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59942328eb7a4107a67b22cbe1653a06
- **259.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40fe2b4f5fb04665acf50ed961ed6a61
- **259.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5188; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7dc48d3ccd004944bead955ae6490a89
- **259.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18813b6a5118491fb99c02386ed382e5
- **259.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2769b957ee6546c787c345dae9e3ce8c
- **259.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51cf00356531457aa96da6be61d2d38b
- **259.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 78eba2f79601495d9adbc60023495a18
- **260.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a718f6f8a414eee89b6a85c3e840efa
- **260.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bcbdcca0dedc4776b656bd1390a104fb
- **260.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e647c0157f6d4b76bdbcd620bb663144
- **260.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9ec47bea3ee34f22abeba95e9e7dedc9
- **260.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80c1ff9fb0e04416aa03a833fce75af3
- **260.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bd40bda5b6247bba55b906f437e8e64
- **260.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6be6782e316f45d8b3082a74c0a08234
- **260.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5212; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 2d77e014e34d4137888dec7299e90301
- **260.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d9d2ce8f52148c19edf7b55127233ba
- **260.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d4611464f4d343af8e9f3086dd8a96d7
- **261.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e68f6943362482289c4625a18f349ff
- **261.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5220; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0d887ae8e7144f2396d4044aa1577b7f
- **261.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4785f15a4a3f42f1b2522ad6eb31da7a
- **261.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bccdbbb248fc4f22bb75e2a37e4c6c38
- **261.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb6459b151734732a2b1b934ee56d557
- **261.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5228; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 40e42f8a4bec43798dc06d16a6a70c9a
- **261.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d5489de98824aa0874921963733f41e
- **261.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6137d589cb2543569ea4f2c26b0a6ecb
- **261.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca5f29cc050d4efcb7adce1dbf96d787
- **261.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5236; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a14607e6f96a4bb8bc7bb3ad60308d64
- **262.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 715083b4c5af48c6905765ec669e54c6
- **262.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f52d57a2f70f444a907cddfc747ea2f6
- **262.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0da43dc732d14271a30a6c07f25a53e9
- **262.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5244; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0b400eb23d1347f3a815979962bd8274
- **262.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f5436bbffc445f580e7ea252e6a6715
- **262.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a177b27c8b2456d881a4cd576b6a633
- **262.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27261248924c4e45be3936917bb83b72
- **262.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1a1f2f7645dc40428d951235f93f4f42
- **262.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83a2922d20b943b194d7e550ebb32d66
- **262.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e0ae8e331d44d1a93fbbc5e74f1680e
- **263.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 25c3d0eb19ac48809dc9d93abde87efa
- **263.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c531169b1c834aac849e1ac37c527c77
- **263.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17113d2467494bb3abf1693eb7444e3f
- **263.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42dad6cb224a4bcb8a89126faa7d4dfd
- **263.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71d0e2070f6d400aa9fc0753da554496
- **263.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f7dcf68c54a04d3d88fb90ba77362ea6
- **263.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e590678076544a2ba32c60eb51e540fe
- **263.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64462bd756a64e58b4f37ac778300209
- **263.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cdf8cac2887949e99e0de313d6ea0f0b
- **263.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5276; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1177b2899849480595fac02661a4446b
- **264.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b1e453709a04507959bafd66d36b429
- **264.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84da36ae27694850bcc70311fa8e3f85
- **264.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df19993f9acc4d93aefc0aa8503bc7c9
- **264.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5284; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 82b90ce7dc324f69903181d9783c8b93
- **264.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42f92a9417734c34be12e58eb7d1443d
- **264.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e1f0f361c3c4f62b6166767bcca8391
- **264.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8bd436c6467b4bea896c7dc19fa18c7d
- **264.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5292; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0187baa3bee04989ad4fd5d065d7b405
- **264.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 870ef07ac6354e3a90e6a4377382cf97
- **264.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fba1e2981811421d84aa65c1c6e797d1
- **265.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c880f337fdf04aeeaa22f2934cbf1b26
- **265.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 71ee22692a03493b898bcff2ce6e2be7
- **265.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78385096cc134b0cb41a6e5306835995
- **265.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9309e55b5454b9797c6db212c97e232
- **265.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 030276f6d4764cacb6ca064b758ff52c
- **265.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: be7c150d19704802aee74c53538d482f
- **265.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e52bfa5f06bd40c28aa6f3f7668be38d
- **265.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8b0f14d29e764717a2c462fa30cb2334
- **265.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ebc70a614bc48eda5be2c8616e261e6
- **265.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ba71c52c001e4791aabb70583540cad1
- **266.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af6908f2b4994c5f9e7749c41613f72b
- **266.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c9524a84b8d47238a90fca7e63e8fdf
- **266.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01b4a1d41a324e5d8d193d4c5b62764f
- **266.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 19219d652b3e4a3bbcc82922c36fc617
- **266.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49c9770d70ba4685a03a47eec24b1023
- **266.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 945625335adf464492834be64fa9c60f
- **266.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6067296df6c143d9a6d35ebe2b2f5421
- **266.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5332; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f7f361775c474f9886123b99135faf31
- **266.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec9844befffe47fa81bd233dcf821e6d
- **266.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9280e700d6c043cf99255243f17acbe4
- **267.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fba87fd36b294fd49a8d8f8e7b60cb9c
- **267.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5340; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1d532819fc13435780b8450f3c725b66
- **267.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 61bcdab0365541a2881a9d2219a24383
- **267.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa4dae2e2b9a46a581ee9438ed4f074e
- **267.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60b482cf0fab47ca9c43351327d328bd
- **267.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5348; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1376f55f70f54663b45a37866fb1206b
- **267.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a26d3127fbe465ba97951dbc95d58d1
- **267.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 207837d43627469f95794219b0207973
- **267.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef88e1d2f8ae477cb5d1c455f19cf24a
- **267.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5356; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 271d13b6addf472995f5571505936bb3
- **268.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2673090dd56340d4bc4d4a777cb1fe7b
- **268.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd668eab4cb84b37a54009019d59ebd9
- **268.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b59d5bfd6eac494dbf9b34fd261a0e14
- **268.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5364; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4b25605b98fa400e821c3c897150bdab
- **268.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d2385874fb04f3b909d56756e0a2dfe
- **268.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 004be3cc50c84555afea3e91379ced80
- **268.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bcf21631f61d4606a29560121e3383d5
- **268.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5372; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bc41562f54b64af2a0efd66468f34c98
- **268.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0eb9cab409cf45639aa7763ec8d3cf11
- **268.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f49651a2b2b414c8a64dde62d920ebe
- **269.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a0c128f72ea490a9fa6dd7ad805c787
- **269.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5380; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 44598f935a7c4c2b904d70a95349a0e3
- **269.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a310b468025d48bf8f2ae39b5a1ae493
- **269.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 050026ebc74543cabbf0f8d8e0008b9b
- **269.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b3276272520408788db39a331f14b34
- **269.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5388; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8908b951f9ae4863bf8f73231ea12a7b
- **269.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f770d938422845bf9222fdd4eada6e65
- **269.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d90c79bcac44b2a9b984bb8196c7598
- **269.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0c5101df5474513a9dcf63ec4a4f9e1
- **269.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8136e65a1092430c8150d4e74fc51e53
- **270.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05a3cb6d7ef14874932228289e318103
- **270.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68873233b7de455c975a0c87019fed58
- **270.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2dd82e75242c430c937ca45e31eb9d25
- **270.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5404; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0a30e72909614eb19840dd5845c9bddd
- **270.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf52afb4743e4bf4ae730d0216999ad9
- **270.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5408; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ebd4d0470d44de488a6cc1775308d10
- **270.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 048fa10f4b3c45e8b86c1eb35e5ad562
- **270.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5412; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5d6397d4e32641d780ca99aaacab29b0
- **270.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8d7d2a2c55345088045a5a4f66e868a
- **270.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5416; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67d3b70dbc324b57a4dd7971c44fec9b
- **271.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 245138dce3e244bd8c69845749870000
- **271.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3c9b9120022f4f089d4319c437607a59
- **271.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 135cd5d7e4324724bb03db80f3e826bf
- **271.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5424; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 29261741d4a147839c1e0afa11355bde
- **271.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 760f433f52334d07a0addb1659bdb296
- **271.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5428; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 612a64b59cb34745b92b1f5fdb773157
- **271.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7468b0de324142229e969437beba02fb
- **271.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 784cc6fbec564167bb26f7ae8cb489c1
- **271.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27429979b88a4815be31f525b4d2c379
- **271.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5436; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 60c2c650d24441c7956539c1f9fea457
- **272.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 227cb63eb46b45679f54fed2b41d624b
- **272.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65e47f5622a148ed918f66d3fe15d1e2
- **272.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ece08ff02d44d92a58d4712eaa21cd2
- **272.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5444; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 29f3a6f6b0504e878a941dca62144671
- **272.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 845c8717163b46f29e97a0e28ba63b8e
- **272.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71801f0bff8c4bceb293375d3ea8b8d5
- **272.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c837e9ca1e5444908dd7f07b4b2be652
- **272.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5452; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 736f5e00629e44938a16d6b276916c14
- **272.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2fc608917b7474bb9aa579d1ea6a1dc
- **272.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce4ff28fea884742b638c39b4b247b4f
- **273.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 83accc63e4fa44968b58bffe9e3845c3
- **273.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5460; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7a428cbc0276469c82f0015c99442f4c
- **273.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9390b924d5a241a3877fbc9d87fc5ebb
- **273.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63acb8fed1c24fdcb181b1074d574d77
- **273.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b566750ce80345ff8cfe524fbb3b4054
- **273.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6b592e8e39db48a682db1b0d306cbc07
- **273.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 780a1e4feadf41a58b089d77507ce4dc
- **273.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 026c54c7589449d1acb36b46ce0234a8
- **273.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d4ac700ccfda4534bf3269a08267f63d
- **273.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5476; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: baaf85d699464989b06e8d875eee4ea6
- **274.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f2ac217f9325444681fb7f0739da46d6
- **274.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 710e285d976e47d193c7c4724ae26f27
- **274.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b19051a4546344068ad2706af3c03a64
- **274.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5484; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: cb173bde9ce848519cde3dd85c9ac311
- **274.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ef182afed4b4c5b91412187e8e8d815
- **274.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e10a1a7e19e64dc0bc34f6e5a806101e
- **274.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 36db00ca49444c2b92a3cae36d97b756
- **274.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 35fa0516ff6941a5a837396b023da2c2
- **274.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20ec275144cb4747a8fec751217712a5
- **274.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5e39658926f94c5087f4e009822fe406
- **275.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91b3ede70e2d40ce9a3e76b2c75c011c
- **275.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5500; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c4f4dab88ec94ad59551ded4917f9f69
- **275.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40db7d51666a4e77a516fabc5bbe3798
- **275.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aac372ad344e4daca532300151006881
- **275.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c1eea009f164a7f8d208fd5129b3d3b
- **275.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5508; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7b18ea12a9444d06bc8a6f03ab771658
- **275.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03341403289843e48c249ff57b8761cc
- **275.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ccc1802c4a9c46af803728d879e7b79e
- **275.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e5bbc5fa936453fbd2d2f026414533b
- **275.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b861c48ecfeb4358b749764893d62c98
- **276.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd7b6263f1bd49f494a4714c73c5a96d
- **276.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad89b8d12628441f9356baf3e7f42827
- **276.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf11a44b6bc34d0a96610d5ed5c15db8
- **276.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 086d44f2923b40e0aa292177a699e89c
- **276.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d3bb7445f5949949a65e44b55608523
- **276.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 399f875866a1433b93b4bd6a5924767e
- **276.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f87302b2a25b4a58b1fd2d714b5578f1
- **276.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5532; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 11f2183fcb8f4a3189c92f5782a2de64
- **276.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 23cfb7f2f45c4e94bf1c60187a0003ec
- **276.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f73019de0944e4b8b740765f16437d6
- **277.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 992752ae04c341ca9c9af226910316ce
- **277.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5540; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3cbf2dd618804f4e9196c77af84f87b7
- **277.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f47653a3a1c4485802c31b8cb585502
- **277.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: faefb8a7a93c461eb1f59c2f96532e3f
- **277.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 902dd7e29c3a4adeac2d43c9de43267b
- **277.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5548; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a2700f6224c344a2889f2746f2b3548f
- **277.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f383c0bf7c1f4fae93b0e878306fca01
- **277.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62e71cd4a767403796a572e602cc627a
- **277.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b3dc64293dd4e2fa717030266955cf9
- **277.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1f272280521a4ff7a6f1fbce68c57d8c
- **278.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d9ef476124c4cbbaa6d6dd5f057e9f5
- **278.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5166033ec5f14da2862baca34e253222
- **278.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 534c3b5093344f3093542f23e002837f
- **278.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6c2c16606b0c496ebe736a26027b1b81
- **278.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27fcb5506ba64c709d9e6f95550d1a9f
- **278.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f50d448c238d43ee8f3846abef47346b
- **278.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9be6345340c54d6bbb6d0f1e13a7e670
- **278.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 90a25afa64e147f3a23861a4738960a3
- **278.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c53dce46288146f6891560ab8e7f0c8e
- **278.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85edc73c68cd456bbd76c69bf3c5f4ca
- **279.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fada09a0822e4611a8fc01b21fd190a3
- **279.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5580; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7dd07892a3a8460e8dd376577daca0e6
- **279.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a9bcd30d58b4d40aad6178dd332429c
- **279.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 26da059425874e8f8a2407812463eb80
- **279.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2e5c8ee93544fe29c3ba112ac2f8f26
- **279.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5588; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: e6fad18b1e7345139cf543cb13e89057
- **279.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 991fc1c047b5437292f27ab3804370f6
- **279.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a01e6365052486ca359f58660fff4cd
- **279.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b792935bbcaf4337bf82077f02a7e4fd
- **279.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5596; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 045378649bff44dd9151e42393fd9da7
- **280.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3539ff755524bc292213de7e888d1ad
- **280.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 159ce83f8a434ad1a497ee70b2138807
- **280.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52d67d5f919247b8b90e2cbc66a58238
- **280.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5604; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 395b327363fc4abba8340730f44ae5ff
- **280.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 241dd87086d449cb8b1331044f6c2def
- **280.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8974afd389a14e3fa4e521efe5ed48e0
- **280.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12b3b93d318a4fd6added5b48d5d6494
- **280.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5612; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 886e11df8bff4a4d8055b1d325f48d55
- **280.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38e22e04658c4559a946e35efda55e0e
- **280.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5d27617dd3784b44a8fe3f9edd91e56a
- **281.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ae04da8e82f4793b22bcba580cc96ae
- **281.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5620; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fbc37611c1984de4b0dc7c5567c7286d
- **281.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 737c0428852e4b4f8a8111d8d10c31ca
- **281.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5da76f15449f4657b32eeb31aae43a16
- **281.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 872d00a6186341199dc2fceaacfb8b5b
- **281.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5628; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f236cae7622243faadb50a88d28c63dc
- **281.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 990b4f96e2ad4b20acbd410719759ab9
- **281.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 088ef0a6aa434b20a18424971423c2c4
- **281.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e33790c0b54542ec916cc5bf6622829b
- **281.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5636; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 837516a8fee8476abfcb93812b565b86
- **282.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 715103dd6d2640f7a521d46bcb074ff7
- **282.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f9aebcfa2c94952842e73a867fa3e87
- **282.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de0c700959fb4314967cb83585ed60cc
- **282.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5644; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 89a053d107b24c08bd72cf0e22c86408
- **282.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78a0a9e930fa4cd5af809396fbaea86d
- **282.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e955e15aacf44a81aa41630c47bd3f66
- **282.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 183391667efd47cf989c3e225e57e92d
- **282.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 025d27badfdc43148123ae363896ea53
- **282.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ccd2e846174f43f0a62f41cc3fc6d096
- **282.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bacf7589f64f463bb47abc246379405f
- **283.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2b7ce6f0594646a7a10f067364dc81b4
- **283.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0fedb31ab0e84ad3bdf5c6e5b4627bdb
- **283.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3f31347fc144d59a2261d2c5a8063c9
- **283.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a24ea8621f8c490ca00fb5a77543394a
- **283.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a84673d55d9944ecb7699872894d6ada
- **283.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5668; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: b9f09da1fcd3401e9e3ee940e3d98681
- **283.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a3dfcba3c2e423097fa2211e5c790c4
- **283.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2526458b73a14963800ef685a80855aa
- **283.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4246ed8bd034f26a69d2da201dca393
- **283.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5676; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 15189ef30d1e4ff4901189929ae8b962
- **284.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 475d556d5ac44e8bb79de8f6f9cc5626
- **284.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ba30310f678437786924759d98dbeb0
- **284.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd0dfdf56e7b4720929b464938c372f6
- **284.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 559302539f3f475c9f3f9d0d26510b69
- **284.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dbbe63787f2f467c81df0a9a4dc9f2f2
- **284.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39cb3f17c0b043aeaaac6e9b08265f5c
- **284.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a61439218284ec7ab428586a44f3184
- **284.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c654b2a316164d648a0b8153ba9e20d5
- **284.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7888964b2a774d85b5c3e124874c17c3
- **284.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f472210e567c4b869ef52811a58556af
- **285.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7121b828ca3413da80e358d116f93b8
- **285.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 08e4ce64e4b04a86b925cab1f2150c06
- **285.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 779e7236f6844149963d47aab22a407e
- **285.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f7e9932616344bda207e3e63e08acf2
- **285.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1aa88d5da4e54a6fa452fd4b5f8867f0
- **285.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 0e7bd942818f47de8f6c814414244aa2
- **285.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7bff834a8ba74377ad3207b87a239b5b
- **285.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9796ae888ad140ac8b72605c1fc9c9d6
- **285.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e967a6dd59c4dccbf1d517b942c55ff
- **285.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5716; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: fa530a0c0de94433845845f0c1fc4579
- **286.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c63b31c09e6a464a911bf8922d6d3f58
- **286.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08a3053bbaa9490ea3bb7b43a4402b93
- **286.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e23a64e0fe84ac2a8f2f6970b3dee6d
- **286.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5724; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 8f5cc8a0cd114e8895b1d6889732ea15
- **286.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ffe3388ea8224a85b8fb3e1b697bd554
- **286.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23300dfa1900456c86849938c5ccac84
- **286.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 860f36efcb924dd180b980111ad5cdce
- **286.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 85d983fdd93d4483a534dd3ab8f5c87c
- **286.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d797d3a77ab0470981841616777d0de6
- **286.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0eb6c3affab4826a24b09fd7f62e4a2
- **287.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6bfea473bc714f6d96feb7c8be38d090
- **287.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 694d4d9cfe6446d9ad3804e1265d9d13
- **287.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff399a888707483fa938d4969009a875
- **287.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7bfb52ec1db4ac2afad08f0b610af5b
- **287.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33f2b03e7ee040449acdd58e192a0104
- **287.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5748; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ed7976fae624467883285c6f51f7bda5
- **287.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b3fc5c9136c43dfa899f5c7f61fb448
- **287.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b529d64fdc04a6a8e4a4f944084d687
- **287.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 648e7693833a4813aa9c2c19c869c29a
- **287.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 78ad94509eee4c72b7ccd2e92bf895ec
- **288.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4b327e7f4094d62a8c30d9257ec6c47
- **288.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce1196e2e23e40c2b943fae3476035ef
- **288.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d60cc802e1f242a8839e243280b25241
- **288.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 80185c96b3b34e4085d727dcb835f3be
- **288.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d076e162d084f939aca8324ec1a812c
- **288.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db28fd7c1b4c41a28e64c3f08520b589
- **288.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc9dd3ea683d490ea6984bbea44d2af3
- **288.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5772; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 4ff8e5dd7d6141c597f88df0ba270a7a
- **288.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cda0043ce1f040dc8dc47cc17f81229f
- **288.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6cf3689b40cc4ba796b43e33397f72bc
- **289.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 434dc16a99c148f3858adda2b94ecc6b
- **289.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5780; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: bb7393ac29af473db54d426e9353ae55
- **289.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b04ae7dd76094332ba747825629bf6f2
- **289.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1997c1e5de0b4dc987d8ccc2596844e5
- **289.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4879055961c4c0eb839a52afce346e2
- **289.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5788; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3e34d8b9a4a64172b6411285cefecfef
- **289.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 463f5f36cff847fb989866b97220e11e
- **289.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f43ad059e6ef43c991eb16fb8c455ec1
- **289.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d13b4d66dc7341aeb538b91a8ae2834a
- **289.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5796; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 7ac93bce93594cf88c23029dae6824f1
- **290.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1c03e4b5b5d44b2fb398f6965b94c7c4
- **290.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5800; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6504d62041a419ca1600fd46595739d
- **290.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43aca32e22664b24901022b3bfa8c478
- **290.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5804; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d04e742d8cb54efeaddbeb4af3849497
- **290.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93b058bdf3ee463fbc25e0520b5406cb
- **290.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8db16f512264488c8703a1e5e0e6d87b
- **290.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2df8acc665a84fdfa6c7b4c20f58fad1
- **290.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5812; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ea861aa7358e4109bdd91dd6da61c0e8
- **290.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24b4baf091ed403b97d7f9eb795ebbf1
- **290.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0885fb9f82c843d795fe1d9a24259d5b
- **291.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0dab811cc0d9402b8735d136360db9d9
- **291.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5820; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f93435e359c348649a9bfc3fca483dc5
- **291.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8c03ec50bd4473eb358012716773c39
- **291.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cbca20a8ea244d63b1b4b6ad2c0a764e
- **291.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69f4dc5e0f8c4068b815357e3dc3f482
- **291.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 57fbb04433fc4a03a1f465ccbaf0c69e
- **291.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 019c586aec77497a82228586623bdb0b
- **291.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5832; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8af533b7769e463b8ae580b5fcd53b6f
- **291.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ee7baeca9b843e0ba177e62907c8470
- **291.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5836; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 6fcdd2e3542749ada80dc7210d2830bb
- **292.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc10d73bb0374dd1b72f994421ffb73b
- **292.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5840; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e24d416ad1a74c27a840ab7031091982
- **292.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b1fb88aec3048bb9ea9708825db3650
- **292.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5844; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: d60adac439e145e39554afd7c2002047
- **292.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3666ed5ec0b49e7a392dbceea43f1f9
- **292.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dec67ac606814e93a478e6eb21c162bd
- **292.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 356b1884305e4e33a0e80e542971dc36
- **292.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5852; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 3c8331b92d634086929b9a134f159846
- **292.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b7ec3a1b6f04de7aa2deafabba31c5c
- **292.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b51651a62a4c4141afd8bf0eca5153d9
- **293.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af7868d7b99e4f82b1df6e7e3b8f01f1
- **293.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5860; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 48b3b48f04b9415797bd3c5309e62eb4
- **293.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5871ddfc114b4ca6a0aad75e1eff6fa2
- **293.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d880aa59957f437da071a83279aa426e
- **293.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3350494fde1e43c989b11097e9f18712
- **293.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5868; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a7123914d95447b1a24934776f933f8d
- **293.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8485b09b9045458a99e409b3d87bfe7f
- **293.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bd59501d11bc4774819df23045735336
- **293.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 025dfdf0e75347bfad21da081f880fa1
- **293.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5876; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 440717b3bdc0456e9aa0c213d7114508
- **294.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee84170fc2d54632b5b194443feb1116
- **294.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 07cb9d92ed9d4b6e8b871e1574218446
- **294.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26812851df9d48bca83632c2a7dc524d
- **294.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 5bdccb2f86f840a8936b392e39e55d2f
- **294.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c19d071e0044afa9615acc785ba475b
- **294.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f786431b0ac4e7d9d9c28b99520bc82
- **294.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8bac3daa95c4fc5b8d99c7817e9ffee
- **294.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: da1b7e7ffdb6410786c64f041833685e
- **294.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0bb434bf845a41e394ec9522bca4e3ea
- **294.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b47419adf1114593b3ea319313661723
- **295.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e5453d37d3f415f96164eba83d559a6
- **295.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9d5027409a80492fb214646ee7ca7475
- **295.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 100b69148c264e68b7c27eb4e36da089
- **295.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0d3fdc77c1142f08113426210a45ba6
- **295.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8fa72dda4dad4adca4ec07000cd5ebd9
- **295.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5908; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 9147327a3a024376a7e672d1e494773c
- **295.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f89fdd11dd84b4db31e8f664e5f08f3
- **295.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd653b5cf7ca478c9e958c170b1f2a35
- **295.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbffab02bbbc492d86164b23e8c2fea2
- **295.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5916; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 62959855b37a4189aa195267f4718d5f
- **296.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4c812f44d9f487d9c6151a912d5232b
- **296.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af86f0c5ca90457fa1f4733b8d41e895
- **296.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00682d54a5a5428896202a5f566701dd
- **296.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5924; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: c00d64c5c5204b4cbc05a586c4efd6b7
- **296.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: edf41791441e4fba89fd905ec911a112
- **296.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4b240f771b94eba891a60103401d56b
- **296.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d268e7af1c4a46bd9a5027b3fcf28aac
- **296.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5932; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 840049ae54e943888751fc9817c93529
- **296.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16a8d9d73fb44f20b22ad3b7ca6fd04d
- **296.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 831f1710566f413897df398a3f2d9f4d
- **297.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2436f267c27407e9207619ff251db05
- **297.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5940; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: a6747e8a58554ecb82f6a98abde26d03
- **297.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c3e747fcd64486ab85b96fa691c1128
- **297.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 73d35aed4f4347b1a1a5045f17a18516
- **297.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 982beb0af7fa4d7ca617b6d0ef30d516
- **297.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5948; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: ec27a0e392e54d7aa41b85a1a1c18b02
- **297.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b46a8da2af9b45f08d54232782021033
- **297.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 012fe128503d48e1b62e71fa66e70305
- **297.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4571b634dae4e23ae947366bcfaa8b3
- **297.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5956; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 25d8b1f7e90444a68eeb34a677ecf58c
- **298.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 734516d58c1549b385d091be7c597b52
- **298.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ed23334a03b0403cbe12ffdeff3d94a3
- **298.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0116f8f08fc446a68a02717fcfd4e041
- **298.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5964; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 1d898fef945c4f7190da6f446774c981
- **298.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5805ae36b255474b8203abb121e5aec0
- **298.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc777d3094394247843a49dac8ed02a0
- **298.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6ea9483d197b41be9f8c67ac2d0223be
- **298.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5972; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: f9332ec96dd74e9eb1ef76d64b8d758b
- **298.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2e912be33a248c98ba3a79121f7fc3f
- **298.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09b8ebc91ff64d8f9190ebe1e363c14e
- **299.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8a1a00bd9c347c6b5e7d5ede73945af
- **299.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5980; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 77aae736143646378ee42261128f58fa
- **299.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 750619a334864a178dc5ce01cfaf8fe2
- **299.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ed4c4248f704177a2a51966d21f9ca4
- **299.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd7f83d9572f49c7b5bd67593b5c9558
- **299.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5988; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 716c702240f84a9aa3cb25d12c2fb747
- **299.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e440e13b1085472292c3bca8ba5f4ddc
- **299.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9180d310f744e0894caee222492ca1e
- **299.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7ca1c0a6184474195bdcb67a1672929
- **299.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "key; visual=unclear; refs: 81dad3b910494e528e05bb098b16bc6a
- **300.55s | G4** Inputs released during interruption; refs: ae961a6172ca4cc2954f19023d4ef87e

### off_line — 20261216_1619_r01_04_off_line_off_line

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:off_line:4; state="title"; refs: a1cd0d62d0c84f17aa67b8b0ef1ab14c
- **0.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: f084bc769b7c4d2888a731de8c1ba7be
- **0.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69dd43c8ef3a4554a7ca18cfc383766a
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:8; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ca68a4a26e7947f0a978847f5d030514
- **0.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; repeated 38 times through 297.6s; refs: 231bedafe3d945f8816ea86ec6572df0, ba5d006120f44bffb25a6f4a1c6c60a7, 672f6416bd7146eb87fec1484c424ac0, +35 trace refs
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4c552c527932447696aba91e7780ccd2
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:12; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 9.2s; refs: b87910cc2e8a46acb6eb91edab5a32b0, 81d1f9f3841d4b2ab1c36d9b7acf9313, 61697c677649484a94d1c0a236173ed5, +41 trace refs
- **0.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f6481209ead4bbc94478742f1caa25e
- **1.40s | G2** Lifecycle title->active; obs=gga-1:off_line:28; state="active"; refs: 4907e3141df64a7ea870caf2926c9130
- **9.40s | G2** Lifecycle active->title; obs=gga-1:off_line:188; state="title"; refs: 7f9765abc9d44832a2d0deb4b58cfd63
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:188; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e5ae7425200d48a58a4996aa7ab47f51
- **9.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: de9dd1c9dce745f89331245c2edfea87
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:192; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 18.2s; refs: 807ace148b034788a0ff122e24773345, b5a79c41f4474a7a800eb010a3f9a668, 805f3fa72d124ad7aed4725532c6516f, +41 trace refs
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd505bdd7e834a3bb6e97688b34d2d90
- **10.60s | G2** Lifecycle title->active; obs=gga-1:off_line:212; state="active"; refs: 82f5794f178042148d080727da1b02ef
- **18.40s | G2** Lifecycle active->title; obs=gga-1:off_line:368; state="title"; refs: 6f639e73e20c4d7485afd9110faa9824
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:368; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 899ab7dcd1224379a8dd7ed39eed773c
- **18.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d78bbb92dc0e44e8af2b45380409cfe0
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:372; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 27.2s; refs: ab39e423375a4fe9b1cd21ae8ce51a74, 9064095f1fd44fb288acf1cf740206fc, 5dea062d7144409198256a8d9dead96d, +41 trace refs
- **18.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0de4961e42c8456d98d69d544a8e5921
- **19.60s | G2** Lifecycle title->active; obs=gga-1:off_line:392; state="active"; refs: eaaf6082352b46399b7fb5440f0c956b
- **27.40s | G2** Lifecycle active->title; obs=gga-1:off_line:548; state="title"; refs: f095f06bb84d4d50880d0b177242fd3d
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:548; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 23316cd265c7467f9e5fcfa417778aa7
- **27.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0581ad569ae64515a1bfa9ea88a40bb9
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:552; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 36.2s; refs: b40a8ced6ca54ef289c7dbe7fe05376f, 69e56108519f43b9bde5420101f0e489, 240ed73c034b41a2931879c7510229b2, +41 trace refs
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d9d9fbd3a964376b6536fcea225cfc2
- **28.60s | G2** Lifecycle title->active; obs=gga-1:off_line:572; state="active"; refs: dee32a5534274ea584331ffb67b7c187
- **36.40s | G2** Lifecycle active->title; obs=gga-1:off_line:728; state="title"; refs: 971be51368424b4696dee3437a1bbe44
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:728; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 7208f6bc2c814e3eb08a5c02154906dd
- **36.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f04d28aa72994a5e9dbca4b278937b72
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:732; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 45.2s; refs: b39ffcb3a7034e13ba19d2453f893586, 9509d22ce5574761a72ff968e3f11dd0, fbbc3e2bd1554e97b4d1fc4993d3a508, +41 trace refs
- **36.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32dbc25b248540b3a7a69af0a8041e3e
- **37.60s | G2** Lifecycle title->active; obs=gga-1:off_line:752; state="active"; refs: 4746e04b0c5f44a1bd22efa9bdd3c60d
- **45.40s | G2** Lifecycle active->title; obs=gga-1:off_line:908; state="title"; refs: 7bebd61690e344fb87c3d235c5fe6f2e
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:908; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1d6f1bbd973f4ef895efa377b5e282f8
- **45.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c2a8ecb6e9d543dd8c3cd420658900b8
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:912; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 54.2s; refs: 2d885e6d43c74ec48948ae5e28092f8c, 6bf06478b3d348478ab51cc6001dbe02, b4e51279a3dc4ca289cd85f091409e54, +41 trace refs
- **45.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aebe37a955e54ea78938ca95425f1f9d
- **46.60s | G2** Lifecycle title->active; obs=gga-1:off_line:932; state="active"; refs: e55b86a610174473b602c46e19255596
- **54.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1088; state="title"; refs: b31fa74e788e4dee9021784af6384894
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1088; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 94538f12cf054520b195b302132ea6ab
- **54.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: aa7d293d89304cfb8e5e1db881180351
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1092; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 63.2s; refs: e11650fb0e87439090b15a4072ae38ad, 289a42b3f3824cf99d377158afa4bc77, fe9e6e5876a34d93b1d2f4f243642177, +41 trace refs
- **54.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a59694dde14848068fb4306b7d99e351
- **55.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1112; state="active"; refs: eb5b886bd1d544da811ccf3be86c63ea
- **63.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1268; state="title"; refs: 36c4c715a0f24a5fb078acf277712328
- **63.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1268; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: bf8130a77deb43a4b8f0b8825bcee325
- **63.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e2757460e55847c0b2f5d090e6a749af
- **63.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1272; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 72.2s; refs: 17930bcde7f6465891a04f247d1af628, c0a86c9538f04fcc8cfc0a11891e0b81, ad67203a743a431bbf01e5a2c3f78e46, +41 trace refs
- **63.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17874830c46f4de88e62d2cde04a62fa
- **64.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1292; state="active"; refs: 7fdace283f1d4028a196018a3f2bfba6
- **72.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1448; state="title"; refs: 287fbe20647644de852765c45600671c
- **72.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1448; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: c4521669ff344183a0f0a918a34d3230
- **72.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ce19aa36fcd741e782c7b0dec8ace3b9
- **72.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1452; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 81.2s; refs: c5fdfe659a8a4d83b991833f667cd3a5, de109dd725694d24b7fe13363eb736d8, 75068bce3ff34686b15fbcca8416b07a, +41 trace refs
- **72.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24032399ca9a4fc6b4e2193f95383660
- **73.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1472; state="active"; refs: b9612dd8f3fb48c9bed8860f7a179571
- **81.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1628; state="title"; refs: 21e0e3a400984d91b721936b6bf8af01
- **81.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1628; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f9023fb985274e049b4e33a971cf0ca7
- **81.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b11adbc99d7045e79a55224f77e36403
- **81.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1632; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 90.2s; refs: 44b6f5ab8b4a46c5aa1c81bd4683f1ce, a6cb432cbd7d489495ca375e8f920791, 953be0decf5d4d9e91d5482bff1aa760, +41 trace refs
- **81.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4354abe08c324f06a5bbf38f35dbb1f0
- **82.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1652; state="active"; refs: 5593e1ec2fe64a1d892bde2b4f434322
- **90.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1808; state="title"; refs: 9044f76326464b96888758d8417bc9d7
- **90.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1808; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 792e763a5e744032830ee19dc55adf96
- **90.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9693be6d5b04477e95ecfcdac3567e8f
- **90.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1812; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 99.2s; refs: d94516e99b93404f9d1e67d63e773d57, 73798a2f3cfe4f00a07f3c5513a1eb13, f8a2cdd4e5f44eca83ebd78f25f5fd60, +41 trace refs
- **90.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4709dd1419ed40158d068374f2d8b4d8
- **91.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1832; state="active"; refs: 31aee1fcd0dd43c0955dc17ebf423427
- **99.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1988; state="title"; refs: 2830d667bb1d46d3acb718b732545ce9
- **99.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1988; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f46dd97040e147a7bfe2e4bb9ca6ae1f
- **99.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cc2cd0337fe84431b7ab413bb6140181
- **99.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1992; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 108.2s; refs: 6363115df72d4dd095a3b241b699fd69, 2ca70569daf84ee5a982ae716ce01519, d7d38bd4d8424dafbe488fec235fab92, +41 trace refs
- **99.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cabf39ec3c28496e94023621d9041391
- **100.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2012; state="active"; refs: a4b95c0444b241c192fb2857916f67d9
- **108.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2168; state="title"; refs: f5a94c1d3b4f43cda012cedc0b6cb277
- **108.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2168; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ba93b03cfcd34fe7a4efd7e5bf7b8e40
- **108.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 11475628b31c4fe99f68d5b207799324
- **108.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2172; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 117.2s; refs: d4566ec799c64bd8ba9bda221ee6fb31, 973e329b0e6046f9b62667e9c1695c6c, 2f8a4fa806254c41bffab7324044988a, +41 trace refs
- **108.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d52a3f511bb6497e8a0dbb0dc9d2fb68
- **109.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2192; state="active"; refs: c4d80a74b3e3454d8d433e4564ada553
- **117.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2348; state="title"; refs: 5d2225c18f0c4fbc840a5336fb6f917a
- **117.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2348; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8da73c18cb3c4da3a76f126b94254822
- **117.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9ff4d548aa6c4bf985f3cdd872f736e2
- **117.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2352; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 126.2s; refs: 46014e86c69543aa8820b3f8ba14d38e, 1c81161b87b045f7bf7f77b794d61fe4, 5896f6fbf0e14a80a8a858c46a09fc4e, +41 trace refs
- **117.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 869daaeb84eb4e0e896a5b8addb7859d
- **118.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2372; state="active"; refs: 94b7445bf0b84f87a56d720a2f65a97a
- **126.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2528; state="title"; refs: eae23d443d5446f88ae96832aa17775d
- **126.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2528; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: cf6ab806a020436f840f525fbcb3c73b
- **126.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 617a6b5e15364293aa124ec7ccaf1d65
- **126.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2532; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 135.2s; refs: 926838669a9843f1846aeaac3e416412, 3ad085ebff5940549498c3473e0538a9, 86d10b1136dc44a4972e44a4841ddf95, +41 trace refs
- **126.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86f04a5d1f6c4383ad12720e6244a340
- **127.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2552; state="active"; refs: 73deb3b662f84aac8fc2342cc8fab48d
- **135.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2708; state="title"; refs: 1c4ba0ecc2174dcfb6b85340d3a7eea5
- **135.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2708; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 38ff62d68f9c4ce4a50609f5d3806f97
- **135.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8356f9f560cc4d7ebc84c3f081f3c2fb
- **135.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2712; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 144.2s; refs: 6fedf5cb973c47b3919db630749bacdc, aa7dd4c326824f17b454e80adfd38000, e74f10586bd6414a83cda5cdd727c8db, +41 trace refs
- **135.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d6358f5f5e54e74b00f40ebf968ae41
- **136.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2732; state="active"; refs: 4eb751c2d0294874a9207f58336336bc
- **144.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2888; state="title"; refs: b3be96911cb243c38e7f5fa5bb9e81b6
- **144.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2888; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 628ee2c768a6465186de53e964290c11
- **144.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e629ac817076400094705721c47858ed
- **144.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2892; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 153.2s; refs: 10660b52ca2d47678886e6386cc4f863, d49bc503618445649b5155a38c7a2716, ecb79a23163a4a5b9a747df0e8333ebd, +41 trace refs
- **144.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8ac04bba2f94d42b6d97b7e957bce34
- **145.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2912; state="active"; refs: 00d743697e184195aec4ae592636a19b
- **153.40s | G2** Lifecycle active->title; obs=gga-1:off_line:3068; state="title"; refs: b746294316d5434a8f8b874c8d3b771b
- **153.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3068; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e133e28f14de4327acdc70a02c9f028a
- **153.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cbf6ad33c73e47c2a541d34e9fd3507e
- **153.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3072; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 162.2s; refs: 8aa3185cd89d49e1a080d4ddb2a1e89d, 384e2024fcc2495f940c5e1592aad1d9, 2a23d63cc1554cb1bf1c211b30bad22c, +41 trace refs
- **153.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90bad06a087940f08c520f576d713397
- **154.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3092; state="active"; refs: 1b631c68368d4772bd8ed6b44a0c92ae
- **162.40s | G2** Lifecycle active->title; obs=gga-1:off_line:3248; state="title"; refs: 390bdc50315542a5b159153527e15b04
- **162.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3248; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 91a2368eb8754ea7b8336d6f6d4b455c
- **162.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9591e6de81db4f7aa2c71f78192f17ac
- **162.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3252; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 171.2s; refs: fe93d7d731dc4f498d8d2cd73fe85a54, 5ce605c8527148799842f27905026017, 1076a2a76cf946e98d98274c9812b7be, +41 trace refs
- **162.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f2a813debaf44b8a51c7b99807a49c4
- **163.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3272; state="active"; refs: 344d7f8faf4c4121865a7dfe2211b453
- **171.40s | G2** Lifecycle active->title; obs=gga-1:off_line:3428; state="title"; refs: 8852fb7526524709bbff3f3559cc47c5
- **171.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3428; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 0badb575b32e4a0497ae220c0c277349
- **171.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 261b16fcdfb441a880cce9477bf66bc2
- **171.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3432; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 180.2s; refs: 82033f1e63664dab97632fcc9a4b3de8, 3214071f33ef4dd49dfd80d25bf42d77, 49113aa316a7412f8acd6d2cd703e52e, +41 trace refs
- **171.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ee9a5cad2504530b5b4ba706d040c2e
- **172.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3452; state="active"; refs: 0dc30085adfa4da5aa85435bf2fbca30
- **180.40s | G2** Lifecycle active->title; obs=gga-1:off_line:3608; state="title"; refs: f5c6d2676b8342f292eb56b5b271ed60
- **180.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3608; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 3b8425d44e2e4db4aa2c32ea19cde4b9
- **180.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f6e904d11b9546c3865f50e6d021d834
- **180.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3612; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 189.2s; refs: e646191ba6104c2186a65db2019e9887, 949102c255f94154900c3cac1c05becb, 80512b68dc7e425f8718bb7b8abf19e7, +41 trace refs
- **180.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a17716799b924d269a97fffca41d4964
- **181.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3632; state="active"; refs: 55706b709245412a90b6c953359cb75d
- **189.40s | G2** Lifecycle active->title; obs=gga-1:off_line:3788; state="title"; refs: 8637a7bcd97f4fbebc2deeb5f20564d6
- **189.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3788; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5248c88cb76448b1bcbaa455a19bf45b
- **189.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a3b718a97dad499e9b243824ec4332e0
- **189.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3792; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 198.2s; refs: 78194977ba394c3bbd1b75798670a866, 0141a46d6e2b4c7098c5f09d18307185, 73a03f5314da483bb428a9e30eb2caa5, +41 trace refs
- **189.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d4d244047a024f7e8145e1d97975a446
- **190.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3812; state="active"; refs: 89c0b20bb6b14e33bc09a323fedbecb1
- **198.40s | G2** Lifecycle active->title; obs=gga-1:off_line:3968; state="title"; refs: 36a9c0f640284956b615240e5ff0873a
- **198.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3968; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 9269807a983d4600b976df1cd28486d0
- **198.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 78af6ba304594974852fd13f2c57fddf
- **198.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3972; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 207.2s; refs: fcd78ba4320546f88889f944ee8ce801, b211a047a5c9451bacccbac6a1d76bf9, dd21a8f7735b48469d450afda4f09690, +41 trace refs
- **198.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b2ecc477c5f4b82a3ccf3271eeb5be3
- **199.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3992; state="active"; refs: 3327d39507d7409ca9bedd7f49917c47
- **207.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4148; state="title"; refs: a913764b496c4174981e301173267685
- **207.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4148; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: a50ae8649ba04acaa6a7fdb87cea999a
- **207.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 93da8bab42b347f2b223099c4f31fc74
- **207.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4152; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 45 times through 216.4s; refs: fbc078343e0f4906918283ecd086ee6d, d78692b473074c2db8652745b673c650, ff1d3d06d77c44f5bb3083dce1566eb2, +42 trace refs
- **207.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23b053d4d382463aa429ba5b89381f19
- **208.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4172; state="active"; refs: 7e2ada1348234be19b91125b791dcfd5
- **216.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4332; state="title"; refs: ea478ccf1ab04b81a007d423dde5d59f
- **216.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4332; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1ba43cbb8629469cbadb6c2acc5c1c3c
- **216.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1d7d91ae32db480fbd6908ed5e525314
- **216.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4336; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 225.4s; refs: ac7a9dcb7d7041f09eff2bbcaafff4c8, c477907844114173b787007af563d25a, 22dd8a4343884cb197372213d14001ee, +41 trace refs
- **217.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f56327e154b04126a5f81424f1c8caff
- **217.80s | G2** Lifecycle title->active; obs=gga-1:off_line:4356; state="active"; refs: 20277f558c3d4c8d9a4fb54adb626045
- **225.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4512; state="title"; refs: f555e23f4ad24f1f8f48d5aa575d95a3
- **225.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4512; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 6729e63c6dd34715b741f26f45399ebe
- **225.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e697db2d527d447d8e7305a6733d2841
- **225.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4516; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 5 times through 226.6s; refs: 73db6349057a45b3ac2a31d7e60571bb, 018a893d2a88424ea4648f14509a651d, 4466bd7fe8d3447abf72d641105b2115, +2 trace refs
- **226.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7378431078584d2f973531312791de56
- **226.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4536; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5fbdadf387704bdfbdf415e78ea49ea2
- **227.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bba6b3b8169e4aa5b036e2601b194946
- **227.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4540; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 5 times through 227.8s; refs: fe9b8f7d7af04235a0a5facc8c793880, 52bd0e7327e84019bde1724c9185f5da, ee197a6e1b9f4ef49e8f4c441d07aa7b, +2 trace refs
- **227.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ce0310cadfb49e59a1ae21a6e930e6a
- **228.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4560; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b662b03d616d42cb8d644a0d9687d387
- **228.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 51657353b7aa4600b90c48a69592416e
- **228.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4564; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 31 times through 234.2s; refs: 5e9e1ae547f346729f2106472cb860be, 48351e0a66dd482fb81789dfcb5a46ef, 53663d5f830d4f8d84fc375fe6d2a487, +28 trace refs
- **228.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ceef9f0cd8c43cdaf449837575968e6
- **229.00s | G2** Lifecycle title->active; obs=gga-1:off_line:4580; state="active"; refs: 7f10d082690b4e76861b9b1f74f83ff1
- **234.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4688; state="title"; refs: 2a3de58f55084924a0e2aa8885b16060
- **234.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4688; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 67997cde352541608928032e69ecd387
- **234.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d98f2b01e7aa4e6da0261e2ce3ddba5a
- **234.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4692; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 243.2s; refs: ca51b895dc4d44418c027096f6337a58, 6742140778c24879929fa1734865c47b, 6cb49ef1a32d4732ab62eb4889a337da, +41 trace refs
- **234.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d496c2b598c64a3bbb74a584b16db766
- **235.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4712; state="active"; refs: 5a40f61ade674a69884acd5cde29feab
- **243.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4868; state="title"; refs: fff6429dfd1e488d861ec432b11a40d1
- **243.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4868; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f2d0a8547b6149fdb932843e9c2a6776
- **243.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ff31e0f71b254e578658486ea4e8becd
- **243.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4872; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 252.2s; refs: e1f3537ca24c48dab15000f02922dddb, ecf0d89516fe4cf59eab06fc79f8d68f, 5fcc3ae995a845f3928dc5ddfb670a57, +41 trace refs
- **243.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5254c5f54ff44f6b7eda763cf7d2a59
- **244.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4892; state="active"; refs: a865b47ae1274de5920b247ae47df6ab
- **252.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5048; state="title"; refs: d3793998fff745b6ac03b9e308cca05e
- **252.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5048; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: a384b9196c104aeda401497261d1ba87
- **252.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0079a5a792a5408d906a5e47b944f7da
- **252.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5052; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 45 times through 261.4s; refs: 07310db62e4c4d1ba198328fc5c238e8, a826473b1eb743d8a9b61a67a8bca2d8, 6b78bf62c05746759f852fd31887fb94, +42 trace refs
- **252.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a31f88d649474a9a9e9fa9b106f03736
- **253.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5072; state="active"; refs: 142a112dde9745ee98bac29006cc4177
- **261.60s | G2** Lifecycle active->title; obs=gga-1:off_line:5232; state="title"; refs: f356a0802c2e4431a7995d5c0adbf861
- **261.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5232; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b69d7c3595924d5d9e0fa4ccdd12fd02
- **261.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ae70cf222ca34820ad27be471800b043
- **261.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5236; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 270.4s; refs: 8e6e339cfadc466ead37fb6b5e7b3f93, c43d8f05d51b462f969944934a2849b5, b0ff51e0ac634918a8f208b20126f40b, +41 trace refs
- **262.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 382cf5dfb8e04a8e884d23b7ffa79ff2
- **262.80s | G2** Lifecycle title->active; obs=gga-1:off_line:5256; state="active"; refs: 8032aad696fb405bb2d07db628554ae4
- **270.60s | G2** Lifecycle active->title; obs=gga-1:off_line:5412; state="title"; refs: d1e0233c0a024a29b14384663583cb8d
- **270.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5412; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 15562407d9b34b6bbba9888e0a1ec9bd
- **270.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 18f4f6433465497b819f1d10a0ae7b62
- **270.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5416; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 5 times through 271.6s; refs: 857cd21a39dc4f8bb47436e7ab15611a, ef9169610e4b4cbfbb0005748dc61c59, f07fc8419d4a49a5b5ec44b46eee40b1, +2 trace refs
- **271.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 36cc5938922f40888703e33f0c37fb45
- **271.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5436; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 4bba5dc6704f4fceb48400e87f4421aa
- **272.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7f7462dbe0074c7faa4d6ec7569c49c8
- **272.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5440; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 5 times through 272.8s; refs: d317acc9f1d6479bb15004f7f799a477, 85afa1ef5f644c6386fa9d98b50ecd24, 83d8e22849e84711a350f5d4aeba2dc7, +2 trace refs
- **272.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2294afa1aa84ca5bd002bb8f38ff646
- **273.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5460; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f18184ea001f4f04813141dfcc2f688f
- **273.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1a7b95a9dac649f881d1c8f17e5eb54d
- **273.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5464; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 31 times through 279.2s; refs: 0cb86befe1d54ac880325e2dc3b35e92, 8c6b56e19bb1472e91dafdba926248af, bd7e2c5020b2454fbd5e98d58cea5fe6, +28 trace refs
- **273.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d8beb3b2f1a45798d664849c6388e88
- **274.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5480; state="active"; refs: e45de6c040cc474789678def8703f3fc
- **279.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5588; state="title"; refs: cc723faa9bcb4752aa1f977858e93a01
- **279.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5588; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 662d529421c04b45a6aafbb67d7b2ebe
- **279.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 381348b239724016b70a0cba05fa5e24
- **279.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5592; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 288.2s; refs: d4f63c39027e4fc1a2d9ceab3e6fecac, 521969dfe08941e2b35b7712464bf9f1, 37bfd911afcc4a559ef6e30d1589241a, +41 trace refs
- **279.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e9277ae16b854f4d8fe0bc5f52479f3d
- **280.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5612; state="active"; refs: b32c25eb5c2b4d5498e8055cff10ccee
- **288.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5768; state="title"; refs: 233c12b494e0488e80bcc0abdbaa7230
- **288.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5768; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: d963b4cf706a49489b8309f408498433
- **288.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ca00165bbbfd4fa09ea67eaadcf7dd62
- **288.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5772; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 44 times through 297.2s; refs: 7760ef1ba9ab4a1e922f52c003433c0f, 1bf6444918644d4ea2d91f87bfb52de5, 910976246b7446c8a11263fc220ffcdc, +41 trace refs
- **288.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8f3d523e691941e9b8685c6c15013d81
- **289.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5792; state="active"; refs: 266fa6b8ad534828846da7b242e9a509
- **297.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5948; state="title"; refs: 60005790000c4bf6965bb7ef2f929f5c
- **297.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5948; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 24c278381cb8489e95ff3a464883288e
- **297.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b92be9035c91425cb735ba8dc18c02b7
- **297.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5952; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; repeated 12 times through 299.8s; refs: 2f5f0cdd52c146b0ab0ce6c79d412f20, 7de7d0d33a00488ca82018500e7a0d48, b3b2a58f309047ddb88379c848ea62a5, +9 trace refs
- **297.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32146fd792104177ae30da5a2d5d6847
- **298.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5972; state="active"; refs: a5659d97fcf24cf385f57bbeb889423a
- **300.35s | G4** Inputs released during interruption; refs: b3283b7fa5084867b7608d53ce9939f1

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 1, "incomplete": 1, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 1, "incomplete": 1, "timed_out": 1}

Classification freshness: `current`; classification duration: `69.61s`; investigation duration this resume: `424.956s`; cumulative investigation duration: `424.956s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1225.042s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10.2-R09 | incomplete | incomplete | 82.789 | 200.0 |  |
| V10.2-R05 | timed_out | timed_out | 201.223 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| V10.2-R12 | complete | complete | 66.428 | 200.0 |  |
| V10.2-B01 | failed | failed | 74.516 | 200.0 | ValueError: updated_classification.roadmap_milestone 'V10.2' is unresolved or invalid |

Codex reported 4 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


